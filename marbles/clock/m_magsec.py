#!/usr/bin/env python3
"""M's bottom wall section, magnet version (Alex, 2026-12-23): a drop-in replacement for the bottom 200 M wall
section (2 ply), longer at the bottom; the extra carries one hard-drive magnet bracket per lane behind the wall.

Frame: wall_test's lift frame. x across (lanes +-27), z up, z 0 = the old section's bottom = M 2040's bottom
(plates flush with the beams); seen from the LANE side (the magnet's side faces the wall, like the photo).
Everything above z 0 is the existing section, unchanged (rings 25/75/125/175, M5s at x 0 z 50/150).

REV 2 (Alex): all slots M3 (3.0), heads on the lane side, no windows. A third layer, the cup plate (ply3), sits on
the lane face below z 0 where the ring strip would be; it carries a cup hole at each lane's pitch position (one pitch
below the lowest ring: where M's next ring would carry the ball), so the ball sees 2 ply + the cup's sink.

The magnet bracket ("type A": the 3-hole one, left in the 2026-12-23 photo) is traced from the photo at 8.5 px/mm
(+-1 mm). It bolts through its two long-span holes with M3s into vertical slots: z travel +-Z_TRAVEL, x play
+-X_PLAY. Heads on the magnet side (as in the drive), a washer + nut sits in a window in the inner ply (lane side),
bearing on the outer ply. The ball sits in a socket (inner ply) at the sim-validated spot; slide the magnet to it.
"""
import math
from pathlib import Path
import numpy as np
from shapely.geometry import Point, Polygon, box, LineString
from shapely.affinity import rotate, translate, scale
from shapely.ops import unary_union
import wall_test as w

HERE = Path(__file__).resolve().parent
# ---------------------------------------------------------------- parameters
PXMM = 8.5
SOCKET_D = 12.0                 # cup hole in the cup plate (ball sinks 2.13 of 2.63: it sits on the rim, 0.5 off the ply)
CUP_RING = 8.44                 # a ball in a ring sits this far above the ring (WALLS_CHECK)
Z_BALL = {x: w.SEC_RINGS[0] - w.P + CUP_RING for x in (-27.0, 27.0)}   # pitch position below the lowest ring
HEAD_R = 2.9                    # M3 button head (5.7) on the lane side
HEAD_CUP = 8.5                  # head centre-line keep-out round a cup (a 1.65 head stays clear of the seated ball)
PLATE_SCREWS = 2                # extra M3s just for the cup plate (besides the 4 bracket screws)
Z_TRAVEL = 8.0                  # magnet slide up/down along its slots
SLOT_W = 3.0                    # M3 slots, all three layers (Alex)
X_LIM = 42.0                    # behind M's wall F's 2040 starts at |x| 44 (2 mm clear)
X_OFF_MAX = 3.0                 # magnet centre may sit up to this far inboard of the lane (the ball slides to the pole)
CLR = 1.5                       # bracket to anything / slot window to other cuts
WEB = 3.0                       # thinnest wood allowed
EDGE = 5.0                      # wood under the lowest window
M3 = 3.4

# bracket A traced from the photo (original px), lane-side view; holes: top, bottom, lobe
_PX = lambda pts: [(230 + a / 1.5, 330 + b / 1.5) for a, b in pts]
A_OUT = _PX([(45, 175), (55, 80), (150, 40), (200, 70), (530, 400), (540, 520), (410, 640), (400, 700),
             (260, 905), (125, 830), (120, 790), (170, 730), (100, 610)])
A_HOLES = _PX([(168, 155), (240, 808), (481, 480)])
A_MAG = _PX([(240, 440)])[0]    # magnet centroid (the pole is somewhere on it: slide to suit)


PAIR = (0, 1)                   # which two holes take screws (set by best())


def bracket(theta, xc, zc, pair=None):
    """bracket A outline and its 2 mounting holes, rotated theta (deg, about the magnet centre), magnet at (xc, zc)"""
    mx, my = A_MAG
    f = lambda p: ((p[0] - mx) / PXMM, -(p[1] - my) / PXMM)       # mm, z up, magnet at origin
    out = rotate(Polygon([f(p) for p in A_OUT]), theta, origin=(0, 0))
    holes = [rotate(Point(f(A_HOLES[i])), theta, origin=(0, 0)) for i in (pair or PAIR)]
    return translate(out, xc, zc), [translate(h, xc, zc) for h in holes]


def old_keepout(xc):
    """lane-side features of the existing section this lane's slot windows must miss (z >= 0)"""
    k = [box(xc - w.STRIP_LAND_W / 2, 0, xc + w.STRIP_LAND_W / 2, w.STRIP_LAND_L),
         box(xc - w.STRIP_W / 2, 0, xc + w.STRIP_W / 2, 200), w.view_rect(xc, 25.0), w.void_shape(xc, 25.0)]
    return unary_union(k)


def mount(xc, theta, xoff=0.0):
    """slots (outer ply), windows (inner ply) for this lane at this bracket angle, magnet xoff inboard"""
    out, holes = bracket(theta, xc - math.copysign(xoff, xc), Z_BALL[xc])
    slots, wins = [], []
    for h in holes:
        line = LineString([(h.x, h.y - Z_TRAVEL), (h.x, h.y + Z_TRAVEL)])
        slots.append(line.buffer(SLOT_W / 2, 32))
        wins.append(line.buffer(WIN_W / 2, 32))
    return out, slots, wins, holes


def lane_options(xc):
    """every (theta, pair, xoff) that fits this lane by itself, with its parts"""
    opts = []
    sock = Point(xc, Z_BALL[xc]).buffer(HEAD_CUP)
    keep = unary_union([old_keepout(xc), sock, Point(0, 50).buffer(3)])
    for pair in ((0, 1), (0, 2), (1, 2)):
        for th in np.arange(0, 360, 2.5):
            for xoff in np.arange(0, X_OFF_MAX + 1e-9, 0.25):
                out, holes = bracket(th, xc - math.copysign(xoff, xc), Z_BALL[xc], pair)
                b = out.bounds
                if b[0] >= -X_LIM and b[2] <= X_LIM:
                    break
            else:
                continue
            slots, wins = [], []
            for h in holes:
                line = LineString([(h.x, h.y - Z_TRAVEL), (h.x, h.y + Z_TRAVEL)])
                slots.append(line.buffer(SLOT_W / 2, 32))
                wins.append(line.buffer(HEAD_R, 32))          # where the head can be
            if any(wn.intersects(keep) for wn in wins) or wins[0].buffer(0.5).intersects(wins[1]):
                continue
            zlo = min(wn.bounds[1] for wn in wins) - EDGE
            opts.append(dict(theta=th, pair=pair, xoff=xoff, out=out, holes=holes, slots=slots, wins=wins, zlo=zlo))
    return opts


def best():
    L, R = lane_options(-27.0), lane_options(27.0)
    print(f"lane -27: {len(L)} fits, lane +27: {len(R)} fits")
    res = []
    for a in L:
        for b in R:
            if a["out"].buffer(CLR).intersects(b["out"]):
                continue
            if any(p.buffer(0.5).intersects(q) for p in a["wins"] for q in b["wins"]):
                continue
            res.append((min(a["zlo"], b["zlo"]), a, b))
    res.sort(key=lambda r: -r[0])
    return res


if __name__ == "__main__" and "--part" not in __import__("sys").argv:
    r = best()
    print(len(r), "combinations fit")
    for z, a, b in r[:6]:
        print(f"wood to z {z:7.2f} | -x: th {a['theta']:5.1f} pair {a['pair']} xoff {a['xoff']:.2f} | "
              f"+x: th {b['theta']:5.1f} pair {b['pair']} xoff {b['xoff']:.2f}")


# ---------------------------------------------------------------- the part
CHAMFER = 6.0                   # lead-in where the wall steps in from x 48 (in F's slot) to X_LIM below z 0


def choose():
    """the fitting combination: magnet centred on the cup first (least offset), then highest bottom, then angles
    nearest 0 / 180"""
    r = best()
    r.sort(key=lambda x: (x[1]["xoff"] + x[2]["xoff"], -x[0],
                          min(x[1]["theta"], 360 - x[1]["theta"]) + abs(x[2]["theta"] - 180)))
    return r[0]


def section(sel=None):
    """{name: polygon} for both plies, plus the chosen mounts"""
    z, a, b = sel or choose()
    zb = math.floor(z / 5.0) * 5.0          # round the bottom down to a 5
    ext = unary_union([box(-X_LIM, zb, X_LIM, 0.0)])
    cham = unary_union([Polygon([(s * X_LIM, 0), (s * 48.01, 0), (s * 48.01, CHAMFER)]) for s in (-1, 1)])
    cups = unary_union([Point(x, Z_BALL[x]).buffer(SOCKET_D / 2, 48) for x in (-27.0, 27.0)])
    slots = unary_union(a["slots"] + b["slots"])
    extra = plate_screws(zb, a, b)
    inner = w.wall_part("M", "inner").union(ext).difference(cham).difference(slots).difference(extra)
    outer = w.wall_part("M", "outer").union(ext).difference(cham).difference(slots).difference(extra)
    cup = box(-X_LIM, zb, X_LIM, 0.0).difference(cups).difference(slots).difference(extra)
    return dict(msec_mag_in=inner, msec_mag_out=outer, msec_mag_cup=cup), (a, b), zb


def plate_screws(zb, a, b):
    """PLATE_SCREWS M3 holes for the cup plate: low and wide, clear of the brackets (their nuts go behind), slots, cups"""
    keep = unary_union([a["out"], b["out"]] + [s.buffer(HEAD_R + 1) for s in a["slots"] + b["slots"]]
                       + [Point(x, Z_BALL[x]).buffer(HEAD_CUP + 1) for x in (-27.0, 27.0)])
    best = []
    for x in np.arange(-X_LIM + 6, X_LIM - 6 + 1e-9, 1.0):
        for z in np.arange(zb + 6, -6 + 1e-9, 1.0):
            if not Point(x, z).buffer(HEAD_R + 1).intersects(keep):
                best.append((x, z))
    L = [p for p in best if p[0] < 0]; R = [p for p in best if p[0] > 0]
    pick = [min(L, key=lambda p: (p[1], p[0])), min(R, key=lambda p: (p[1], -p[0]))] if L and R else []
    return unary_union([Point(p).buffer(3.0 / 2, 24) for p in pick])


def fidelity(parts):
    """thinnest wood: open each ply by WEB/2 and see what disappears"""
    out = []
    for nm, g in parts.items():
        lost = g.difference(g.buffer(-WEB / 2 + 0.01, join_style=2).buffer(WEB / 2 - 0.01, join_style=2))
        bad = [p for p in getattr(lost, "geoms", [lost]) if p.area > 0.5]
        nparts = len(getattr(g, "geoms", [g])) if g.geom_type == "MultiPolygon" else 1
        out.append((nm, nparts, len(bad), g.bounds))
    return out


def draw(parts, mounts, zb, path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle
    fig, axs = plt.subplots(1, 2, figsize=(14, 9))
    for ax, nm, title in ((axs[0], "msec_mag_cup", "CUP PLATE on the inner ply's lane face (z 0 = old section bottom)"),
                          (axs[1], "msec_mag_out", "OUTER ply + magnets, seen from the lane (bracket behind, dashed)")):
        g = parts[nm]
        for p in getattr(g, "geoms", [g]):
            ax.fill(*p.exterior.xy, fc="#f3e6b8", ec="k", lw=.8)
            for r in p.interiors:
                ax.fill(*r.xy, fc="w", ec="k", lw=.6)
        for m in mounts:
            if nm == "msec_mag_out":
                ax.plot(*m["out"].exterior.xy, "b--", lw=1.2)
            for h in m["holes"]:
                ax.plot(h.x, h.y, "r+", ms=10)
            xc = -27.0 if m["holes"][0].x < 0 else 27.0
            ax.add_patch(Circle((xc, Z_BALL[xc]), 19.05 / 2, fc="#4682b4", alpha=.45, ec="k"))
            mx = xc - math.copysign(m["xoff"], xc)
            ax.plot(mx, Z_BALL[xc], "bx", ms=9)
        ax.axhline(0, color="k", ls=":", lw=.7)
        ax.set_title(title, fontsize=10); ax.set_aspect("equal"); ax.grid(alpha=.3)
        ax.set_xlim(-55, 55); ax.set_ylim(zb - 8, 60)
    axs[0].text(0, zb - 6, f"plies {200 - zb:.0f} long (200 + {-zb:.0f}); cup plate {2 * X_LIM:.0f} x {-zb:.0f}; cups at pitch position z {Z_BALL[27.0]:.2f}",
                ha="center", fontsize=9)
    axs[1].text(0, zb - 6, f"M3 slots {SLOT_W} wide (all 3 layers), travel +-{Z_TRAVEL:.0f}; red + = bracket holes at nominal",
                ha="center", fontsize=9)
    plt.tight_layout(); plt.savefig(path, dpi=110)


if __name__ == "__main__" and "--part" in __import__("sys").argv:
    parts, mounts, zb = section()
    for nm, n, bad, bd in fidelity(parts):
        print(f"{nm}: pieces {n}, thin spots {bad}, bounds {[round(v, 1) for v in bd]}")
    for m in mounts:
        print("mount", m["theta"], m["pair"], m["xoff"], [(round(h.x, 2), round(h.y, 2)) for h in m["holes"]],
              "bracket x", [round(v, 1) for v in m["out"].bounds])
    draw(parts, mounts, zb, HERE.parent / "views" / "m_magsec_part.png")
