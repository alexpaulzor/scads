#!/usr/bin/env python3
"""Drill block + mm / inch conversion chart, laser-cut: the flat, two-column successor to drillblock.scad's round one.

A layer is one board with two sections side by side (small sizes, then big ones), a double line between them. In each:
  * a SPINE mm solid strip with an etched centre line. EVERYTHING left of the line is mm, everything right of it is
    inches; metric holes stand on the left, inch holes on the right, inner edges flush against the strip
  * ONE size scale down the centre line, shared by both columns: a hole's height IS its size, so 7/32 (5.56) sits just
    below 5.5. The scale is not linear (big holes need more room): solve_scale() finds the smoothest curve that keeps
    the gaps below
  * a hole's own label is past the hole. Its value in the other unit is on the other side of the line, on a connector
    that starts at the same spot of the centre line and slips between that side's holes (route())
  * a few in-between metric sizes (OVERFLOW) sit in a second column further out, still at their true height
  * bits over FULL_TO have 1/4 in hex shanks and stand head up: an etched circle of their size round a hex hole
Sizes over 1 in are a printed table only, under the 24 mm circle.

Both layers have the same holes; the bottom one is just the top one without etching, so a first cut of the top layer can
serve as the bottom. Stack: top layer / 2020 / bottom layer / floor (or 2020 and then the floor). The 2020 runs down the
double line between the sections (RAIL wide, clear of every hole).

    python3 drillblock_laser.py [--gcode]     # -> marbles/parts/drillblock/*.json, views/drillblock_laser.png
                                              #    (+ marbles/gcode/f<N>_drillblock_top_*.nc and _bottom_*.nc: one file per
                                              #    layer, each at X0 Y0, each under half a 300 x 300 sheet)
"""
import math
import random
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
import shapely
from scipy.optimize import linprog
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "marbles"))

IN = 25.4
STOCK = (300, 150)     # half a sheet: each layer is its own job
MATERIAL = "ply3"
BOARD_H = 299.0
SPINE = 5.0            # solid strip between the two columns
PAD = 0.2              # layout only: spare room round each hole when placing things. Holes are cut EXACTLY the bit's size
GAP = 3.0              # wood between neighbouring holes ...
GAP_SMALL = 2.5        # ... between holes up to SMALL ...
SMALL = 3.5
GAP_BIG = 1.5          # ... and room between bit heads when one of the two is only an etched circle
FULL_TO = 13.0         # bits over this: etched circle + hex shank hole
HEX = 6.35             # hex shank hole across flats: exactly 1/4 in, no clearance
END = 3.0              # wood from the last hole to the board's ends
HEADING = 3.5          # room above the first hole for "mm | in"
SIDE = 7.5             # from the outermost hole or circle to the board's long edges, at least
SEP = 3.5              # from the double line between the sections to the labels
INSET = 1.5            # from any etching to the board's edge
RAIL = 20.0            # 2020 extrusion down the middle
RAIL_CLEAR = 0.5       # from it to the nearest hole
M5 = 5.0
HEAD = 9.5             # M5 button head: no etching under it
SCREW_END = 10.0       # M5 holes on the double line: this far from each end ...
SCREW_N = 5            # ... and evenly spaced between, this many in all
TXT, TXT_S, TXT2 = 3.5, 3.0, 3.0    # label height: a hole's own size, the same up to 4 mm, the converted value
TXT_BIG = 2.8          # the over-1-in table
ROW = 4.8              # least distance between two holes' label rows
HEAD_TXT = 2.8
LEADER = 1.6
LINE_GAP = 0.40        # etching to etching
HOLE_GAP = 0.5         # etching to a hole or circle
TWIN = 0.8             # connectors may cross a tick this close to their start: the two sizes are the same to the eye
SLOPE_MIN = 5.0        # mm of board per mm of size, at least
TAIL = 0.3             # mm of size at the end of a scale whose slope is free
STROKE_MAX = 7.4       # digits only: a longer glyph stroke goes out in two pieces, so all digits burn alike

# metric: every 0.5 to 13, then every 1 to 24; inch: every 64th to 1/2, then every 16th to 1
OVERFLOW = (3.2, 4.2, 4.8)
A_MM = sorted([k / 2 for k in range(2, 25)] + list(OVERFLOW))
A_IN = [Fraction(k, 64) for k in range(1, 31)]
B_MM = [12.5] + [float(k) for k in range(13, 25)]
B_IN = [Fraction(31, 64)] + [Fraction(k, 16) for k in range(8, 17)]
BIG_ONLY = [("27", "1.063"), ("28.58", "1 1/8"), ("30", "1.181"), ("31.75", "1 1/4"), ("32", "1.26"), ("34.93", "1 3/8")]

# ---------------------------------------------------------------- stroke font (cap height 1)
def _arc(cx, cy, rx, ry, a0, a1, n=10):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


GLYPH = {              # ch: (width, strokes)
    "0": (.56, [_arc(.28, .5, .28, .5, 90, 450, 16)]),
    "1": (.26, [[(0, .78), (.22, 1), (.22, 0)]]),
    "2": (.56, [_arc(.28, .72, .28, .28, 165, -35, 9) + [(0, 0), (.56, 0)]]),
    "3": (.54, [_arc(.26, .76, .25, .24, 150, -90, 9) + _arc(.26, .26, .28, .26, 90, -150, 9)]),
    "4": (.60, [[(.44, 0), (.44, 1), (0, .3), (.60, .3)]]),
    "5": (.54, [[(.50, 1), (.07, 1), (.03, .55)] + _arc(.25, .32, .29, .32, 120, -145, 10)]),
    "6": (.56, [[(.46, 1), (.10, .52)] + _arc(.28, .3, .28, .3, 150, 510, 14)]),
    "7": (.54, [[(0, 1), (.54, 1), (.18, 0)]]),
    "8": (.56, [_arc(.28, .76, .24, .24, -90, 270, 12), _arc(.28, .26, .28, .26, 90, 450, 12)]),
    "9": (.56, [[(.10, 0), (.46, .48)] + _arc(.28, .7, .28, .3, -30, 330, 14)]),
    ".": (.10, [[(0, 0), (.09, 0), (.09, .08), (0, .08)]]),
    "/": (.40, [[(0, -.08), (.40, 1.08)]]),
    " ": (.34, []),
    "m": (.80, [[(0, 0), (0, .66)], [(0, .44)] + _arc(.2, .44, .2, .22, 180, 0, 6) + [(.4, 0)],
                [(.4, .44)] + _arc(.6, .44, .2, .22, 180, 0, 6) + [(.8, 0)]]),
    "i": (.06, [[(.03, 0), (.03, .66)], [(.03, .88), (.03, 1.0)]]),
    "n": (.44, [[(0, 0), (0, .66)], [(0, .44)] + _arc(.22, .44, .22, .22, 180, 0, 8) + [(.44, 0)]]),
}
TRACK = .20


def text_w(s, h):
    return h * (sum(GLYPH[c][0] for c in s) + TRACK * (len(s) - 1))


def text(s, x, y, h, align="l"):
    """strokes for s, vertically centred on y; x = its left ('l') or right ('r') end"""
    x = x - text_w(s, h) if align == "r" else x
    out = []
    for c in s:
        w, strokes = GLYPH[c]
        out += [[(x + h * a, y + h * (b - .5)) for a, b in st] for st in strokes]
        x += h * (w + TRACK)
    halves = []
    for e in out:                                   # a stroke over STROKE_MAX goes out in two pieces
        m = len(e) // 2
        halves += [e[:m + 1], e[m:]] if len(e) > 2 and LineString(e).length > STROKE_MAX - .1 else [e]
    return halves


def line(a, b):
    """a straight etch line: always one stroke"""
    return [[tuple(a), tuple(b)]] if math.dist(a, b) > 1e-6 else []


# ---------------------------------------------------------------- the size scale
def gap(d1, d2):
    if max(d1, d2) > FULL_TO:
        return GAP_BIG
    return GAP_SMALL if max(d1, d2) <= SMALL else GAP


def solve_scale(mm, inch, length, step=0.1):
    """p(d): distance of size d down the centre line. Its slope is piecewise linear in d (knots every `step` mm); an
    LP picks the slope that changes most gently while every pair of neighbours in a column keeps its gap, labels keep
    ROW, and the first and last holes stay END inside `length`. Returns a function."""
    sizes = sorted(mm + inch)
    lo, hi = sizes[0], sizes[-1]
    K = np.linspace(lo, hi, max(4, math.ceil((hi - lo) / step)) + 1)
    n, h = len(K), K[1] - K[0]

    def upto(d):                                    # row r with r @ slope = integral of slope from lo to d
        r = np.zeros(n)
        for k in range(n - 1):
            t = min(max((d - K[k]) / h, 0), 1)
            r[k] += h * (t - t * t / 2)
            r[k + 1] += h * t * t / 2
        return r
    A, b = [], []

    def least(d1, d2, dist):                        # p(d2) - p(d1) >= dist
        A.append(np.r_[-(upto(d2) - upto(d1)), 0])
        b.append(-dist)
    for col in (mm, inch):
        inner = [d for d in col if d not in OVERFLOW]
        for d1, d2 in zip(inner, inner[1:]):
            least(d1, d2, (d1 + d2) / 2 + PAD + gap(d1, d2) + .005)
        for d1, d2 in zip(col, col[1:]):
            least(d1, d2, ROW)
    for k in range(1, n - 1):                       # |second difference of the slope| <= t
        if K[k] > hi - TAIL:                        # the last 12.5 sits wherever its gap needs
            continue
        r = np.zeros(n + 1)
        r[k - 1], r[k], r[k + 1], r[n] = 1, -2, 1, -1
        A.append(r); b.append(0)
        q = -r; q[n] = -1
        A.append(q); b.append(0)
    first = END + HEADING + (sizes[0] + PAD) / 2
    room = length - first - END - (hi + PAD) / 2
    A.append(np.r_[upto(hi), 0]); b.append(room)
    res = linprog(np.r_[np.zeros(n), 1], A_ub=np.array(A), b_ub=b, bounds=[(SLOPE_MIN, None)] * n + [(0, None)])
    if res.status != 0:
        raise SystemExit(f"no scale fits {length} mm for {lo:g}-{hi:g}: {res.message}")
    s = res.x[:n]
    return (lambda d: first + float(upto(d) @ s)), (K, s)


# ---------------------------------------------------------------- one section
def places(v, n):
    """v (a Fraction) to n decimals, halves up, trailing zeros and a leading 0 dropped: 25.4, 19.05, .5"""
    k = math.floor(v * 10 ** n + Fraction(1, 2))
    t = f"{k // 10 ** n}.{k % 10 ** n:0{n}d}".rstrip("0").rstrip(".")
    return t[1:] if t.startswith("0.") else t


def hexagon(x, y):
    return Polygon([(x + HEX / math.sqrt(3) * math.cos(math.radians(a)), y + HEX / math.sqrt(3) * math.sin(math.radians(a)))
                    for a in range(30, 390, 60)])


def label_box(t, x, y, h):
    return box(x, y - h / 2, x + text_w(t, h), y + h / 2)


def route(y, t, holes, ink, limit=60.0, near=0.0, out=0.0):
    """place the converted value t, whose connector starts at (0, y) on the centre line, in a frame where its side is
    x > 0. near = the least sideways slant to consider and out = the least label x
    (retries vary both). Tries every height yg the connector could run at and every label position along it; returns the cheapest
    (path, text x, text y) clear of `holes` and `ink`. The connector slants to yg inside the solid strip."""
    from shapely.prepared import prep
    for_line = prep(unary_union([holes.buffer(HOLE_GAP), ink.buffer(LINE_GAP)]))
    for_text = prep(unary_union([holes.buffer(HOLE_GAP), ink.buffer(.5)]))
    raw, for_slant = prep(ink), prep(ink.buffer(LINE_GAP - .1))
    w, best = text_w(t, TXT2), None
    open_ = {1, -1}                                 # directions not yet blocked by the next hole's tick
    for k in np.arange(0, 17, .25):
        if k < near:
            continue
        for sgn in ((1,) if k == 0 else tuple(open_)):
            if best and k >= best[0]:
                return best[1:]
            yg = y + sgn * k
            first = [(0, y), (SPINE / 2 - .5, yg)]
            if k:                                   # may start right beside another tick, but not cross one
                slant = LineString(first)
                if raw.intersects(LineString([slant.interpolate(min(.5, TWIN / k), normalized=True), first[1]])):
                    if k > 1.5:
                        open_.discard(sgn)
                    continue
                if for_slant.intersects(LineString([slant.interpolate(.5, normalized=True), first[1]])):
                    continue
            for dl in (0, .5, -.5, 1, -1, 1.5, -1.5, 2, -2):
                for x in np.arange(max(SPINE / 2 + 1.0, out), limit, .5):
                    cost = k + .5 * x + 1.5 * abs(dl)
                    if best and cost >= best[0]:
                        break
                    path = first + ([(x - .6, yg)] if dl == 0 else [(max(x - 2.0, first[1][0] + .1), yg), (x - .6, yg + dl)])
                    if for_line.intersects(LineString(path[1:3])):
                        break                       # the straight run hit something: no longer one can work
                    if for_line.intersects(LineString(path[1:])) or for_text.intersects(label_box(t, x, yg + dl, TXT2)):
                        continue
                    best = (cost, path, x, yg + dl)
                    break
    return best[1:] if best else None


MISSING = []           # converted values route() found no room for


def section(H, mm, inch, avoid=lambda side: []):
    """one section with its centre line on x = 0: dict of holes [(label, d, x, y)], etch strokes and label extents.
    avoid(side) = shapes (in that side's x > 0 frame) that etching must keep clear of"""
    fl = lambda f: float(f) * IN  # noqa: E731
    p, curve = solve_scale(mm, [fl(f) for f in inch], H)
    out = dict(holes=[], etch=[], curve=curve, ext={}, lab=[])
    own = {-1: [[f"{d:g}", d, 0, H - p(d)] for d in mm],
           1: [["1" if f == 1 else f"{f.numerator}/{f.denominator}", fl(f), 0, H - p(fl(f))] for f in inch]}
    conv = {-1: [(places(f * Fraction(254, 10), 2), fl(f)) for f in inch],
            1: [(places(Fraction(str(d)) / Fraction(254, 10), 3), d) for d in mm]}
    ys = [r[3] for c in own.values() for r in c]
    top = H - END - HEADING + .7 + HEAD_TXT / 2
    out["etch"] += line((0, top + HEAD_TXT / 2), (0, min(ys)))
    tick, conn = {}, {}                             # (side of the hole, size): hole -> centre line, centre line -> value
    for side in (-1, 1):
        rows = own[side]
        inner = [r for r in rows if not (side < 0 and r[1] in OVERFLOW)]
        for r in rows:
            x = SPINE / 2 + (r[1] + PAD) / 2
            if r not in inner:                      # overflow: as close in as the gaps to the inner column allow
                for q in inner:
                    need, dy = (r[1] + q[1]) / 2 + PAD + GAP + .01, abs(r[3] - q[3])
                    if dy < need:
                        x = max(x, SPINE / 2 + (q[1] + PAD) / 2 + math.sqrt(need ** 2 - dy ** 2))
            r[2] = x
        holes = unary_union([Point(x, y).buffer((d + PAD) / 2) for _, d, x, y in rows])
        strokes, ticks, lab, extra = [], [], [], unary_union(avoid(side))
        for t, d, x, y in rows:
            r, h = (d + PAD) / 2, TXT_S if d <= 4 else TXT
            start = x + r + LEADER
            for _, d2, x2, y2 in rows:              # start the label past any hole its row runs into
                if x2 > x and abs(y2 - y) < (d2 + PAD) / 2 + h / 2 + HOLE_GAP:
                    start = max(start, x2 + (d2 + PAD) / 2 + .8)
            ticks += line((x - r, y), (0, y))
            tick[side, d] = [(side * (x - r), y), (0, y)]
            strokes += line((x + r, y), (start, y))
            lab.append((t, start + .6, y, h))
            if d > FULL_TO:                         # etched circle, drawn on the wood just inside the size
                c = _arc(x, y, d / 2, d / 2, 0, 360, math.ceil(math.pi * d / .6))
                strokes.append(c[:-1] + c[:1])      # one closed loop
            out["holes"].append((t + (" mm" if side < 0 else " in"), d, side * x, y))
        lab.append(({-1: "mm", 1: "in"}[side], 1.1, top, HEAD_TXT))
        ink = unary_union([LineString(e) for e in strokes + ticks] + [label_box(*q) for q in lab] + ([extra] if not extra.is_empty else [])
                          + [box(-1, -9, 90, INSET - .5), box(-1, H - INSET + .5, 90, H + 9)])
        todo, base, best, rng = sorted(conv[side], key=lambda c: c[1]), ink, None, random.Random(1)
        nudge = {}
        for n in range(60):                         # retry in another order while a value finds no room
            ink, placed, failed = base, [], []
            for t, d in todo:
                y0 = H - p(d)
                near = box(-1, y0 - 22, 60, y0 + 22)
                got = route(y0, t, shapely.intersection(holes, near), shapely.intersection(ink, near),
                            **nudge.get(t, {}))
                if got is None:
                    failed.append((t, d))
                    continue
                placed.append((t, *got))
                ink = shapely.union(ink, unary_union([LineString(got[0]), label_box(t, got[1], got[2], TXT2)]))
            if best is None or len(failed) < len(best[1]):
                best = (placed, failed)
            if not failed:
                break
            for c in failed:                        # shuffle it with the values around it
                at = [i for i, q in enumerate(todo) if abs(q[1] - c[1]) < 1.0]
                mix = rng.sample([todo[i] for i in at], len(at))
                for i, q in zip(at, mix):
                    todo[i] = q
                    nudge[q[0]] = dict(near=rng.choice((0, 0, 0, 1, 2)), out=rng.choice((0, 0, 7, 9, 12, 15)))
        placed, failed = best
        MISSING.extend(f"{t} ({'mm' if side < 0 else 'in'} side)" for t, _ in failed)
        for t, path, x, y in placed:
            conn[-side, dict(conv[side])[t]] = [(side * a, b) for a, b in path]
            lab.append((t, x, y, TXT2))
        out["etch"] += [[(side * x, y) for x, y in e] for e in strokes]
        for t, x, y, h in lab:                      # left-hand labels: mirror the box, not the glyphs
            out["etch"] += text(t, side * x, y, h, "l" if side > 0 else "r")
        out["lab"] += [(t, affinity.scale(label_box(t, x, y, h), side, 1, origin=(0, 0))) for t, x, y, h in lab]
        out["ext"][side] = max([x + text_w(t, h) for t, x, y, h in lab])
        out["ext"][side, "hole"] = max(x + (d + PAD) / 2 for _, d, x, _ in rows)
        out["ext"][side, "full"] = max(x + ((d + PAD) / 2 if d <= FULL_TO else HEX / math.sqrt(3)) for _, d, x, _ in rows)
    for k, e in tick.items():                       # hole edge -> centre line -> converted value: one stroke
        out["etch"].append(e + conn.get(k, [])[1:])
    return out


def build():
    H = BOARD_H
    a, b = section(H, A_MM, A_IN), section(H, B_MM, B_IN)
    ca = max(a["ext"][-1, "hole"] + SIDE, a["ext"][-1] + INSET)
    sep = ca + a["ext"][1] + SEP                    # the double line between the sections
    cb = sep + 1.0 + SEP + b["ext"][-1]
    W = cb + max(b["ext"][1, "hole"] + SIDE, b["ext"][1] + INSET)
    shift = lambda e, dx: [[(x + dx, y) for x, y in s] for s in e]  # noqa: E731
    holes = [(n, d, x + ca, y) for n, d, x, y in a["holes"]] + [(n, d, x + cb, y) for n, d, x, y in b["holes"]]
    etch = shift(a["etch"], ca) + shift(b["etch"], cb)
    lab = [(t, affinity.translate(q, ca)) for t, q in a["lab"]] + [(t, affinity.translate(q, cb)) for t, q in b["lab"]]
    # over 1 in: the same mm | in arrangement, under the biggest metric circle
    bx, by = min(((y - (d + PAD) / 2, x) for n, d, x, y in holes if n.endswith("mm") and x > sep))[::-1]
    top, h = by - 1.0, TXT_BIG
    row = (top - INSET - .3 - h) / (len(BIG_ONLY) - 1)
    clear = min(q.bounds[0] for t, q in lab if q.bounds[0] > sep and q.bounds[1] < top)      # the 25.4 label
    tx = min(bx, clear - 1.2 - max(text_w(i, h) for _, i in BIG_ONLY) - 1.0)
    for k, (m, i) in enumerate(BIG_ONLY):
        y = top - h / 2 - row * k
        etch += text(m, tx - 1.0, y, h, "r") + text(i, tx + 1.0, y, h)
        lab += [(m, label_box(m, tx - 1.0 - text_w(m, h), y, h)), (i, label_box(i, tx + 1.0, y, h))]
    etch += line((tx, top), (tx, top - h - row * (len(BIG_ONLY) - 1)))
    # the 2020 strip: anywhere between the two sections' through holes; its screws where their heads clear the etching
    screw_y = [SCREW_END + (H - 2 * SCREW_END) * k / (SCREW_N - 1) for k in range(SCREW_N)]
    lo = ca + a["ext"][1, "full"] + RAIL_CLEAR + RAIL / 2
    hi = cb - b["ext"][-1, "full"] - RAIL_CLEAR - RAIL / 2
    ink = unary_union([LineString(e) for e in etch])
    room = {x: min(ink.distance(Point(x, y)) for y in screw_y) for x in [sep + .5, *np.arange(lo, hi, .1)] if lo <= x <= hi}
    fits = [x for x, g in room.items() if g >= HEAD / 2 + .3]
    if not fits:
        raise SystemExit(f"2020 strip: x {lo:.1f}..{hi:.1f} (line at {sep + .5:.1f}), screw heads get {max(room.values(), default=0):.2f}")
    rx = min(fits, key=lambda x: abs(x - sep - .5))
    near = min(ink.distance(Point(rx, y)) for y in screw_y)
    for x in (sep, sep + 1.0):                      # straight through under the screw heads
        etch += line((x, INSET), (x, H - INSET))
    return dict(W=W, H=H, lab=lab, holes=holes, etch=etch, rail=rx, screws=[(rx, y) for y in screw_y], near=near,
                curves=(a["curve"], b["curve"]))


def cutout(n, d, x, y):
    """the hole itself: exactly the bit's size (a drill block is a gauge); quickplate takes the kerf off the cut path"""
    return Point(x, y).buffer(d / 2, 64) if d <= FULL_TO else hexagon(x, y)


def layer(B):
    cut = [cutout(*h) for h in B["holes"]]
    cut += [Point(q).buffer(M5 / 2, 32) for q in B["screws"]]
    return box(0, 0, B["W"], B["H"]).difference(unary_union(cut))


def checks(B):
    out, hs = [], B["holes"]
    out.append((not MISSING, f"converted values without room: {', '.join(MISSING) or 'none'}"))
    worst = {}
    for i, (n1, d1, x1, y1) in enumerate(hs):
        for n2, d2, x2, y2 in hs[i + 1:]:
            g = math.dist((x1, y1), (x2, y2)) - (d1 + d2) / 2 - PAD
            k = gap(d1, d2)
            if k not in worst or g < worst[k][0]:
                worst[k] = (g, n1, n2)
    what = {GAP_SMALL: f"holes up to {SMALL:g} mm", GAP: "larger holes", GAP_BIG: "bits when one is over 13 mm"}
    for k, (g, a, b) in sorted(worst.items()):
        out.append((g >= k - 1e-6, f"least gap between {what[k]}: {g:.2f} ({a} / {b}), wanted {k:g}"))
    e = min(min(y, B["H"] - y) - (d + PAD) / 2 for _, d, x, y in hs)
    out.append((e >= END - 1e-6, f"hole or circle to the board's ends: {e:.2f}"))
    e = min(min(x, B["W"] - x) - (d + PAD) / 2 for _, d, x, y in hs)
    out.append((e >= SIDE - 1e-6, f"hole or circle to the board's long edges: {e:.2f}"))
    strip = box(B["rail"] - RAIL / 2, 0, B["rail"] + RAIL / 2, B["H"])
    r = min(strip.distance(cutout(*h)) for h in hs)
    out.append((r >= RAIL_CLEAR - 1e-6, f"2020 strip to the nearest hole: {r:.2f}"))
    ink = unary_union([LineString(s) for s in B["etch"]])
    out.append((B["near"] >= HEAD / 2, f"labels to the nearest screw centre: {B['near']:.2f} (head radius {HEAD / 2:g})"))
    out.append((B["W"] <= STOCK[1] - 1, f"layer width {B['W']:.2f}, half a sheet is {STOCK[1]:g}"))
    H = unary_union([cutout(*h) for h in hs])
    over = ink.intersection(H.buffer(-.05)).length
    out.append((over < .01, f"etching that falls in a hole: {over:.2f} mm"))
    g, a, b = min((p.distance(q), t, u) for i, (t, p) in enumerate(B["lab"]) for u, q in B["lab"][i + 1:])
    out.append((g >= .45, f"closest two labels: {g:.2f} ({a} / {b})"))
    circ = unary_union([Point(x, y).buffer((d + PAD) / 2) for _, d, x, y in hs])
    g, a = min((q.distance(circ), t) for t, q in B["lab"])
    out.append((g >= .45, f"closest label to a hole or circle: {g:.2f} ({a})"))
    out.append((True, f"{len(B['etch'])} etch strokes, {ink.length:.0f} mm of line"))
    off = max(abs((lambda b: (b[3] - b[1] if d > FULL_TO else b[2] - b[0]))(cutout(n, d, x, y).bounds) -
                  (2 * HEX / math.sqrt(3) if d > FULL_TO else d)) for n, d, x, y in hs)
    out.append((off < .002, f"hole size minus bit size: at most {off:.4f}"))
    x0, y0, x1, y1 = ink.bounds
    m = min(x0, y0, B["W"] - x1, B["H"] - y1)
    out.append((m >= INSET - .1, f"etching to the board's edge: {m:.2f}"))
    m = min(H.distance(Point(q)) - M5 / 2 for q in B["screws"])
    out.append((m >= 3, f"M5 holes: {m:.2f} wood to the nearest bit hole, at Y {', '.join(f'{y:g}' for _, y in B['screws'])}"))
    return out


def preview(B, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(20, 20.6))
    for ax, bottom in zip(axs, (False, True)):
        g = layer(B)
        ax.fill(*g.exterior.xy, fc="#e3c898", ec="k", lw=.8)
        for r in g.interiors:
            ax.fill(*r.xy, fc="w", ec="k", lw=.7)
        ax.add_patch(plt.Rectangle((B["rail"] - RAIL / 2, 0), RAIL, B["H"], fc="#5b84b1", alpha=.13, ec="none"))
        if not bottom:
            for s in B["etch"]:                  # about the real line width, 0.2 mm
                ax.plot(*zip(*s), color="#5a2d0c", lw=1.2, solid_capstyle="round")
        ax.set_aspect("equal"); ax.set_xlim(-1, B["W"] + 1); ax.set_ylim(-1, B["H"] + 1); ax.axis("off")
        ax.set_title(f"{'bottom layer' if bottom else 'top layer (etched)'}: {B['W']:.1f} x {B['H']:.0f} mm; blue = 2020 strip")
    fig.tight_layout()
    fig.savefig(out, dpi=130)


def write_gcode(files):
    """one file per layer. Same steps as quickplate.plate(), but the layout is moved in by half the kerf so that no cut
    goes below X0 / Y0: the work zero is now the machine's home corner"""
    from laser_parts import gcode
    import quickplate
    half, out = gcode.fit(MATERIAL)[1] / 2, HERE / "marbles" / "gcode"
    gcode.clear(out, "drillblock")                  # the older two-layers-in-one file
    for f in files:
        stem = f"drillblock_{Path(f).stem}"
        (plate,), = [quickplate.nest([quickplate.load_part(f)], STOCK, rot_step=90, tries=1, verbose=False)]
        for pl in plate:
            pl.dx, pl.dy = pl.dx + half, pl.dy + half
        lines = quickplate.plate_lines(plate, MATERIAL, title=stem, notes=[f"stock {STOCK[0]:g} x {STOCK[1]:g}"],
                                       etch_twice=True)
        gcode.clear(out, stem)
        print(gcode.write(out / f"{gcode.name(stem, *STOCK, MATERIAL)}{gcode.EXT}", lines))


def main():
    B = build()
    bad = False
    print(f"board {B['W']:.2f} x {B['H']:.2f}; {len(B['holes'])} holes")
    for ok, t in checks(B):
        print("OK  " if ok else "BAD ", t)
        bad |= not ok
    for (K, s), n in zip(B["curves"], "AB"):
        print(f"section {n} scale, mm of board per mm of size:", " ".join(f"{k:.1f}:{v:.1f}" for k, v in list(zip(K, s))[::10]))
    (HERE / "views").mkdir(exist_ok=True)
    preview(B, HERE / "views" / "drillblock_laser.png")
    if bad:
        sys.exit(1)
    from laser_parts import gcode  # noqa: F401  (puts quickcut on the path)
    import quickplate
    pdir = HERE / "marbles" / "parts" / "drillblock"
    files = [quickplate.save_part(pdir / "top.json", layer(B), name="top", etch=B["etch"], validate=False),
             quickplate.save_part(pdir / "bottom.json", layer(B), name="bottom", validate=False)]
    if "--gcode" in sys.argv:
        write_gcode(files)


if __name__ == "__main__":
    main()
