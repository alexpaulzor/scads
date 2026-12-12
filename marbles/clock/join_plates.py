#!/usr/bin/env python3
"""Generic 2020 join plates in ply3 (Alex, 2026-12-12), and the entry floor.

Every hole is an M5 (5.0, the repo's fit) on a 2020's centreline, 20 apart, the first 10 from a beam's end, so T-nuts
in any slot line up. Plates go flat on the beams' faces.

  straight_<n>   20 x 20n: joins two beams end to end (or reinforces one).
  L_<n>          two arms of n holes at 90 deg (an outside corner).
  pie_<A>        the PIE SLICE: an upright beam (F) and a beam leaving its face at A deg from it (A = 60: the beam rises
                 30 deg above level). The angled beam's square end touches F's face at its upper corner (the lower
                 corner stands off; a wedge gap below is expected). n_up holes up F, n_beam along the beam. Flip the
                 same plate over for the other side.
  entry_floor    flat floor under the two angled beams: M5 into their bottom slots (40 off the centre line, both
                 sides), and a centre row (20 pitch) for the lane barrier: M5 bolts from below with ~20 mm OD washers
                 stacked on them, or a third 2020 bolted from below. The barrier must be ~20 wide so each lane is one
                 ball wide where it meets the holes (a 5 mm bolt alone leaves 27.5 mm lanes, up to ~4 mm off the holes).

    python3 marbles/clock/join_plates.py   # -> marbles/parts/join_plates/*.json, marbles/gcode/join_plates_*.gcode,
                                           #    marbles/views/join_plates_pie.png
"""
import math
import sys
from pathlib import Path

from shapely import affinity
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401
import quickplate  # noqa: E402

M5, PITCH, HALF, ROUND = 5.0, 20.0, 10.0, 3.0


def holes(pts):
    return unary_union([Point(p).buffer(M5 / 2, 48) for p in pts])


def rounded(g):
    return g.buffer(-ROUND, join_style=1).buffer(ROUND, join_style=1)


def strip(p0, ang, length):
    """a 20-wide strip along a beam's centreline from p0, direction ang (deg)"""
    p1 = (p0[0] + length * math.cos(math.radians(ang)), p0[1] + length * math.sin(math.radians(ang)))
    return LineString([p0, p1]).buffer(HALF, cap_style=2)


def straight(n):
    g = box(0, 0, PITCH * n, 2 * HALF)
    return rounded(g).difference(holes([(HALF + PITCH * i, HALF) for i in range(n)]))


def L_plate(n):
    g = unary_union([box(0, 0, PITCH * n, 2 * HALF), box(0, 0, 2 * HALF, PITCH * n)])
    pts = {(HALF + PITCH * i, HALF) for i in range(n)} | {(HALF, HALF + PITCH * i) for i in range(n)}
    return rounded(g).difference(holes(sorted(pts)))


def pie(angle=60.0, n_up=3, n_beam=3):
    """plate frame: F's centreline is the line s = 0 going up (+t); the angled beam leaves F's -s face"""
    a = math.radians(90.0 + angle)                          # beam direction, measured from +s
    ax, ay = math.cos(a), math.sin(a)
    nx, ny = -ay, ax                                         # the beam's normal toward F's upper side
    if nx < 0:
        nx, ny = -nx, -ny
    # beam end: its upper corner on F's face (s = -10), at t = 0
    c0 = (-HALF - HALF * nx, -HALF * ny)                    # centreline start
    beam_len = HALF + PITCH * (n_beam - 1) + HALF
    beam = strip(c0, math.degrees(a), beam_len)
    upper_t = 0.0                                            # the beam's top edge meets F's face here
    t_first = upper_t + HALF + 6.0                           # first hole up F: clear of the beam by 6
    f_len = t_first + PITCH * (n_up - 1) + HALF
    fbeam = box(-HALF, -HALF * 2.0, HALF, f_len)
    g = unary_union([beam, fbeam]).convex_hull
    pts = [(0.0, t_first + PITCH * i) for i in range(n_up)]
    pts += [(c0[0] + ax * (HALF + PITCH * i), c0[1] + ay * (HALF + PITCH * i)) for i in range(n_beam)]
    return rounded(g).difference(holes(pts)), pts, c0, (ax, ay)


def entry_floor(length=120.0, gap=60.0):
    """floor under the two angled beams (their inside faces `gap` apart): u across, d along the slope"""
    w = gap + 4 * HALF
    g = box(0, 0, w, length)
    side = [(HALF, HALF + PITCH * i) for i in range(int((length - HALF) // PITCH))]
    side += [(w - HALF, y) for _, y in side]
    centre = [(w / 2, HALF + PITCH * i) for i in range(int((length - HALF) // PITCH))]
    return rounded(g).difference(holes(side + centre))


def main():
    parts = {"straight_3": straight(3), "L_3": L_plate(3), "pie_60": pie()[0], "entry_floor": entry_floor()}
    pdir = HERE.parent / "parts" / "join_plates"
    files = {k: quickplate.save_part(pdir / f"{k}.json", g, name=k) for k, g in parts.items()}
    for k, g in parts.items():
        b = g.bounds
        rings = [g.exterior] + list(g.interiors)
        web = min(a.distance(c) for i, a in enumerate(rings) for c in rings[i + 1:])
        print(f"{k:12s} {b[2] - b[0]:6.2f} x {b[3] - b[1]:6.2f}   holes {len(g.interiors)}   thinnest wood {web:.2f}")
    g, pts, c0, (ax, ay) = pie()
    print(f"pie_60: beam leaves F's face rising {90 - 60:g} deg; holes up F at t {[round(p[1], 2) for p in pts[:3]]}, "
          f"along the beam {[tuple(round(c, 2) for c in p) for p in pts[3:]]} (F centreline s = 0; the beam's top corner "
          f"touches F's face at t 0)")
    order = [files["pie_60"]] * 2 + [files["entry_floor"]] + [files["straight_3"]] * 2 + [files["L_3"]] * 2
    for old in (HERE.parent / "gcode").glob("join_plates_*"):
        old.unlink()
    for p in quickplate.plate(order, (300, 290), "ply3", HERE.parent / "gcode", "join_plates", verbose=False):
        print(p)
    # a picture of the pie plate with the two beams drawn on it
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axp = plt.subplots(figsize=(6, 6))
    beam = strip(c0, math.degrees(math.atan2(ay, ax)), 100.0)
    for shp, col, al in ((box(-HALF, -60, HALF, 140), "#2f6690", .25), (beam, "#2f6690", .25), (g, "#d9b77e", .9)):
        for p in getattr(shp, "geoms", [shp]):
            axp.fill(*p.exterior.xy, color=col, alpha=al)
            for r in p.interiors:
                axp.fill(*r.xy, color="white")
    axp.set_aspect("equal"); axp.set_title("pie_60 on F (upright) and the 100 mm beam rising 30 deg")
    out = HERE.parent / "views" / "join_plates_pie.png"
    fig.savefig(out, dpi=110, bbox_inches="tight")
    print(out)


if __name__ == "__main__":
    main()
