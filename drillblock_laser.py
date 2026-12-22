#!/usr/bin/env python3
"""Drill block + mm / inch conversion chart, laser-cut: the flat, two-column successor to drillblock.scad's round one.

A layer is one W x H board with two sections side by side (small sizes, then big ones). In each section:
  * a SPINE mm solid strip with an etched centre line; metric holes on its left, inch holes on its right, every hole's
    inner edge flush against the strip
  * ONE size scale down the centre line, shared by both columns: a hole's height IS its size, so 7/32 (5.56) sits just
    below 5.5 and every connector is a straight horizontal line. The scale is not linear (big holes need more room): it
    is the smoothest curve that keeps the gaps below, solved by solve_scale()
  * a few in-between metric sizes (OVERFLOW) sit in a second column further out, still at their true height
  * label past each hole; inch labels carry the mm value too
Sizes over 1 in are a printed table only (no holes): see BIG_ONLY.

Stack, top to bottom: top layer (etched) / 2020 rail / bottom layer / 2020 rail / scrap floor. The rails run under the three
label strips (left edge, middle, right edge), clear of every hole. The bottom layer leaves out the holes for bits up
to BLIND_TO: those are so short they would drop out of sight, so they stand on the bottom layer instead of the floor.
It also has a second set of M5 holes, LOWER_DY along from the first, for the lower rail pieces: use short offcuts, so
no rail piece sits on a screw head of the other set.

    python3 drillblock_laser.py [--gcode]     # -> marbles/parts/drillblock/*.json, views/drillblock_laser.png
                                              #    (+ marbles/gcode/f<N>_drillblock_*.nc, both layers on one sheet; ordering the
                                              #    ~750 etch strokes takes a few minutes)
"""
import math
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "marbles"))

IN = 25.4
STOCK = (300, 300)
MATERIAL = "ply3"
BOARD_H = 299.0
SPINE = 5.0            # solid strip between the two columns
CLEAR = 0.2            # hole diameter over bit diameter
GAP = 3.0              # wood between neighbouring holes ...
GAP_SMALL = 2.5        # ... and between holes up to SMALL
SMALL = 4.0
END = 3.0              # wood from the last hole to the board's end
RAIL = 20.0            # 2020 extrusion, under each label strip
RAIL_CLEAR = 0.50      # from a rail strip to the nearest hole (keeps a layer under 148 wide: two + laser_parts' 4 mm gap = one 300 sheet)
M5 = 5.2
HEAD = 9.5             # M5 button head: no etching under it
LOWER_DY = 35.0        # lower-rail screw holes: this far along from the upper-rail ones (bottom layer only)
BLIND_TO = 2.1         # bits up to this size stand on the bottom layer
TXT, TXT2 = 2.5, 1.9   # label height, and the small mm value beside inch labels
ROW = 3.1              # least distance between label rows
LEADER = 1.6
TAIL = 0.3             # mm of size at the end of a scale whose slope is free
STROKE_MAX = 7.4       # etch strokes are split to this: quickcut then traces each one the same number of times

# metric: every 0.5 to 12.5, then every 1 from 13 to 24; inch: every 64th to 31/64, then every 16th to 1
OVERFLOW = (3.2, 4.2, 4.8)
A_MM = sorted([k / 2 for k in range(2, 26)] + list(OVERFLOW))
A_IN = [Fraction(k, 64) for k in range(1, 32)]
B_MM = [float(k) for k in range(13, 25)]
B_IN = [Fraction(k, 16) for k in range(8, 17)]
BIG_ONLY = [("27", "1.063"), ("1 1/8", "28.58"), ("30", "1.181"), ("1 1/4", "31.75"), ("32", "1.260"), ("1 3/8", "34.93")]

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
    ".": (.10, [[(-.02, .02), (.12, .02)]]),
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


LABELS = []            # (string, box) of every text() call, for the collision check


def text(s, x, y, h, align="l"):
    """strokes for s, vertically centred on y; x = its left ('l') or right ('r') end"""
    x = x - text_w(s, h) if align == "r" else x
    out = []
    LABELS.append((s, box(x, y - h / 2, x + text_w(s, h), y + h / 2)))
    for c in s:
        w, strokes = GLYPH[c]
        out += [[(x + h * a, y + h * (b - .5)) for a, b in st] for st in strokes]
        x += h * (w + TRACK)
    return out


def line(a, b):
    """a straight etch line as pieces of at most STROKE_MAX"""
    n = max(1, math.ceil(math.dist(a, b) / STROKE_MAX - 1e-9))
    P = [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
    return [[p, q] for p, q in zip(P, P[1:])]


# ---------------------------------------------------------------- the size scale
def gap(d1, d2):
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
            least(d1, d2, (d1 + d2) / 2 + CLEAR + gap(d1, d2) + .005)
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
    first = max(END + (sizes[0] + CLEAR) / 2, *(END + (c[0] + CLEAR) / 2 for c in (mm, inch)))
    room = length - first - END - (hi + CLEAR) / 2
    A.append(np.r_[upto(hi), 0]); b.append(room)
    res = linprog(np.r_[np.zeros(n), 1], A_ub=np.array(A), b_ub=b, bounds=[(1, None)] * n + [(0, None)])
    if res.status != 0:
        raise SystemExit(f"no scale fits {length} mm for {lo:g}-{hi:g}: {res.message}")
    s = res.x[:n]
    return (lambda d: first + float(upto(d) @ s)), (K, s)


# ---------------------------------------------------------------- one section
def mm2(f):
    """inch fraction as mm, two decimals, halves rounded up (1/8 = 3.175 -> 3.18)"""
    return f"{math.floor(f * Fraction(254, 10) * 100 + Fraction(1, 2)) / 100:.2f}"


def frac(f):
    return "1" if f == 1 else f"{f.numerator}/{f.denominator}"


def section(cx, H, mm, inch):
    """holes [(label, d, x, y)] and etch strokes of one section whose centre line is at x = cx"""
    p, curve = solve_scale(mm, [float(f) * IN for f in inch], H)
    holes, rows = [], []
    for side, items in ((-1, [(f"{d:g}", "", d) for d in mm]), (1, [(frac(f), mm2(f), float(f) * IN) for f in inch])):
        own = [[t, t2, d, side * (SPINE / 2 + (d + CLEAR) / 2), H - p(d)] for t, t2, d in items]
        inner = [r for r in own if not (side < 0 and r[2] in OVERFLOW)]
        for r in own:
            if r not in inner:                      # overflow: as close in as the gaps to the inner column allow
                x = SPINE / 2
                for q in inner:
                    need, dy = (r[2] + q[2]) / 2 + CLEAR + GAP + .01, abs(r[4] - q[4])
                    if dy < need:
                        x = max(x, abs(q[3]) + math.sqrt(need ** 2 - dy ** 2))
                r[3] = side * x
        for t, t2, d, x, y in own:
            start = abs(x) + (d + CLEAR) / 2 + LEADER
            for _, _, d2, x2, y2 in own:            # start the label past any hole its row runs into
                if abs(y2 - y) < (d2 + CLEAR) / 2 + TXT / 2 + .6 and abs(x2) > abs(x):
                    start = max(start, abs(x2) + (d2 + CLEAR) / 2 + .8)
            rows.append((side, t, t2, d, x, y, start))
            holes.append((t + (" mm" if side < 0 else " in"), d, cx + x, y))
    etch = line((cx, max(r[5] for r in rows)), (cx, min(r[5] for r in rows)))
    for side, t, t2, d, x, y, start in rows:
        r = (d + CLEAR) / 2
        etch += line((cx, y), (cx + side * (abs(x) - r), y))
        etch += line((cx + side * (abs(x) + r), y), (cx + side * start, y))
        a = "r" if side < 0 else "l"
        etch += text(t, cx + side * (start + .6), y, TXT, a)
        if t2:
            etch += text(t2, cx + start + .6 + text_w(t, TXT) + 1.1, y, TXT2, a)
    return holes, etch, curve


def build():
    H = BOARD_H
    big = lambda s: max(s) + CLEAR  # noqa: E731
    half = SPINE / 2 + RAIL_CLEAR
    inch = lambda s: [float(f) * IN for f in s]  # noqa: E731
    ca = RAIL + half + big(A_MM)
    mid0 = ca + half + big(inch(A_IN))              # the middle rail strip starts here
    cb = mid0 + RAIL + 0.6 + half + big(B_MM)            # + 0.6: room for both sections' labels on the strip
    W = cb + half + big(inch(B_IN)) + RAIL
    ha, ea, ka = section(ca, H, A_MM, A_IN)
    hb, eb, kb = section(cb, H, B_MM, B_IN)
    etch = ea + eb
    # over 1 in: a table in the free corner left of the smallest sizes
    ty = H - 16.5
    for k, (a, b) in enumerate(BIG_ONLY):
        etch += text(a, 9.2, ty - 3.3 * k, TXT, "r") + text(b, 10.7, ty - 3.3 * k, TXT2)
    ink = unary_union([LineString(e) for e in etch])
    rails = [RAIL / 2, mid0 + RAIL / 2, W - RAIL / 2]
    # screws: near each end and the middle of every rail, wherever the head clears the labels best
    screws = []
    for rx in rails:
        for want in (8.0, H / 2, H - 8.0):
            ys = [y for y in np.arange(6.5, H - 6.4, .5) if abs(y - want) <= 70 and ink.distance(Point(rx, y)) >= HEAD / 2 + .3]
            if not ys:
                raise SystemExit(f"no room for a screw at x {rx:.1f}, y ~{want:.0f}")
            screws.append((rx, float(min(ys, key=lambda y: abs(y - want)))))
    # headings: big text in the first clear spot of the strip
    keep = unary_union([ink] + [Point(s).buffer(HEAD / 2) for s in screws] + [Point(x, y).buffer((d + CLEAR) / 2) for _, d, x, y in ha + hb])
    for s, x0, x1 in (("mm", 1.5, ca), ("in", ca, mid0 + RAIL / 2 + 4), ("mm", mid0 + RAIL / 2 + 5, cb), ("in", cb, W - 1.5)):
        w = text_w(s, 4.0)
        spots = [(H - y, x, y) for y in np.arange(H - 4.5, H - 90, -.5) for x in np.arange(x0, x1 - w, .5)
                 if box(x, y - 2, x + w, y + 2).distance(keep) >= 1.0]
        if not spots:
            raise SystemExit(f"no room for heading {s!r} in {x0:.0f}..{x1:.0f}")
        _, x, y = min(spots)
        etch += text(s, x, y, 4.0)
        keep = unary_union([keep, box(x, y - 2, x + w, y + 2)])
    return dict(W=W, H=H, holes=ha + hb, etch=etch, screws=screws, curves=(ka, kb), rails=rails, spines=(ca, cb))


def lower_screws(B):
    return [(x, y + (LOWER_DY if y < B["H"] / 2 + 40 else -LOWER_DY)) for x, y in B["screws"]]


def layer(B, bottom=False):
    disc = lambda x, y, d: Point(x, y).buffer(d / 2, 32)  # noqa: E731
    cut = [disc(x, y, d + CLEAR) for _, d, x, y in B["holes"] if not (bottom and d <= BLIND_TO)]
    cut += [disc(x, y, M5) for x, y in B["screws"] + (lower_screws(B) if bottom else [])]
    return box(0, 0, B["W"], B["H"]).difference(unary_union(cut))


def checks(B):
    out, hs = [], B["holes"]
    worst = {}
    for i, (n1, d1, x1, y1) in enumerate(hs):
        for n2, d2, x2, y2 in hs[i + 1:]:
            g = math.dist((x1, y1), (x2, y2)) - (d1 + d2) / 2 - CLEAR
            k = gap(d1, d2)
            if k not in worst or g < worst[k][0]:
                worst[k] = (g, n1, n2)
    for k, (g, a, b) in sorted(worst.items()):
        out.append((g >= k - 1e-6, f"least wood between holes{' up to %g mm' % SMALL if k == GAP_SMALL else ''}: {g:.2f} ({a} / {b}), wanted {k:g}"))
    e = min(min(x, B["W"] - x, y, B["H"] - y) - (d + CLEAR) / 2 for _, d, x, y in hs)
    out.append((e >= END - 1e-6, f"least wood from a hole to the board's edge: {e:.2f}"))
    r = min(abs(x - rx) - RAIL / 2 - (d + CLEAR) / 2 for _, d, x, _ in hs for rx in B["rails"])
    out.append((r >= .3, f"least distance from a hole to a 2020 rail strip: {r:.2f}"))
    H = unary_union([Point(x, y).buffer((d + CLEAR) / 2) for _, d, x, y in hs])
    ink = unary_union([LineString(s) for s in B["etch"]])
    over = ink.intersection(H.buffer(-.05)).length
    out.append((over < .01, f"etching that falls in a hole: {over:.2f} mm"))
    s = min(ink.distance(Point(p)) for p in B["screws"])
    out.append((s >= HEAD / 2, f"etching to the nearest screw centre: {s:.2f} (head radius {HEAD / 2:g})"))
    g, a, b = min((p.distance(q), s, t) for i, (s, p) in enumerate(LABELS) for t, q in LABELS[i + 1:])
    out.append((g >= .55, f"closest two labels: {g:.2f} ({a} / {b})"))
    longest = max(LineString(s).length for s in B["etch"])
    out.append((longest <= 7.5, f"longest etch stroke {longest:.2f}, {len(B['etch'])} strokes, {ink.length:.0f} mm"))
    x0, y0, x1, y1 = ink.bounds
    out.append((x0 > .8 and y0 > .8 and x1 < B["W"] - .8 and y1 < B["H"] - .8, f"etching spans X {x0:.1f}..{x1:.1f}, Y {y0:.1f}..{y1:.1f}"))
    ls = lower_screws(B)
    m = min([math.dist(a, b) - M5 for a in ls for b in B["screws"]] + [min(y, B["H"] - y) - M5 / 2 for _, y in ls])
    out.append((m >= 3, f"lower-rail screw holes: {m:.2f} wood to anything else"))
    return out


def preview(B, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(16, 16.4))
    for ax, bottom in zip(axs, (False, True)):
        g = layer(B, bottom)
        ax.fill(*g.exterior.xy, fc="#e3c898", ec="k", lw=.8)
        for r in g.interiors:
            ax.fill(*r.xy, fc="w", ec="k", lw=.7)
        for rx in B["rails"]:
            ax.add_patch(plt.Rectangle((rx - RAIL / 2, 0), RAIL, B["H"], fc="#5b84b1", alpha=.13, ec="none"))
        if not bottom:
            for s in B["etch"]:
                ax.plot(*zip(*s), color="#5a2d0c", lw=.9, solid_capstyle="round")
        ax.set_aspect("equal"); ax.set_xlim(-1, B["W"] + 1); ax.set_ylim(-1, B["H"] + 1); ax.axis("off")
        ax.set_title(f"{'bottom layer' if bottom else 'top layer (etched)'}: {B['W']:.1f} x {B['H']:.0f} mm; blue = 2020 rail strips")
    fig.tight_layout()
    fig.savefig(out, dpi=130)


def write_gcode(files):
    """both layers on one sheet. Same steps as quickplate.plate(), but the layout is moved in by half the kerf so that
    no cut goes below X0 / Y0: the work zero is now the machine's home corner"""
    from laser_parts import PLATE_GAP, gcode
    import quickplate
    plates = quickplate.nest([quickplate.load_part(f) for f in files], STOCK, gap=PLATE_GAP, rot_step=90, tries=2)
    if len(plates) != 1:
        raise SystemExit(f"both layers should fit one sheet, got {len(plates)}")
    half = gcode.fit(MATERIAL)[1] / 2
    for pl in plates[0]:
        pl.dx, pl.dy = pl.dx + half, pl.dy + half
    lines = quickplate.plate_lines(plates[0], MATERIAL, title="drillblock -- top + bottom layer",
                                   notes=[f"stock {STOCK[0]:g} x {STOCK[1]:g}"])
    out = HERE / "marbles" / "gcode"
    gcode.clear(out, "drillblock")
    return gcode.write(out / f"{gcode.name('drillblock', *STOCK, MATERIAL)}{gcode.EXT}", lines)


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
             quickplate.save_part(pdir / "bottom.json", layer(B, True), name="bottom", validate=False)]
    if "--gcode" in sys.argv:
        print(write_gcode(files))


if __name__ == "__main__":
    main()
