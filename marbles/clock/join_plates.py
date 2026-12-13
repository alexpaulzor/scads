#!/usr/bin/env python3
"""Generic 2020 join plates in ply3 (Alex, 2026-12-12), and the entry floor.

Every hole is an M5 (5.0, the repo's fit) on a 2020's centreline, 20 apart, the first 10 from a beam's end, so T-nuts
in any slot line up. Plates go flat on the beams' faces.

  L_<n>          two beams at 90 deg: a quarter disc (inside corner filled with the arc), n holes along each beam.
  angle_join     beam B pivots on one bolt and is set at 30 / 45 / 60 / 90 deg to beam A by a second bolt in the arc
                 (40 from the pivot). Flip it over for the other side. The _entry version puts the pivot 47 from F's
                 centreline so B's end clears F, the keeper and the 20 mm cross floor at every angle.
  entry_floor    flat floor under the two angled beams: M5 into their bottom slots, and the lane barrier as a Y of
                 M5 posts (bolts up from below with nuts): two rows +-8.56 from the centre every 10 at the entry end, so
                 each lane stays one ball wide at the holes; one centre row every 20 further up to split the balls.
                 Its low end rests on a 2020 cross floor whose top is the level landing into the holes.

    python3 marbles/clock/join_plates.py   # -> marbles/parts/join_plates/*.json, marbles/gcode/join_plates_*.gcode,
                                           #    marbles/views/join_plates.png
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


def L_plate(n):
    """two beams at 90 deg on one face: a quarter disc (the inside corner filled with the arc), n holes along each beam"""
    r = PITCH * n
    g = Point(0, 0).buffer(r, 256).intersection(box(0, 0, r, r))
    pts = sorted({(HALF + PITCH * i, HALF) for i in range(n)} | {(HALF, HALF + PITCH * i) for i in range(n)})
    return rounded(g).difference(holes(pts)), pts


ANGLES = (30.0, 45.0, 60.0, 90.0)
ARC_R = 40.0                       # second bolt this far along beam B from its pivot bolt (at 20 the holes would touch)


XB_S = 30.0                        # entry plate: a second column of holes 30 from A's (room for the keeper and screw heads), for a cross beam's tapped end


def angle_plate(pivot_s=25.0, n_a=3, xb_slots=False):
    """beam A along the plate's +t axis (centreline s = 0); beam B pivots on the hole P = (pivot_s, 0) and is set by a
    second bolt in one of the arc holes at ANGLES from A (leaning toward +s). Curved side = the arc."""
    P = (pivot_s, 0.0)
    arc = [(P[0] + ARC_R * math.sin(math.radians(a)), P[1] + ARC_R * math.cos(math.radians(a))) for a in ANGLES]
    a_pts = [(0.0, PITCH * (i - (n_a - 1) / 2)) for i in range(n_a)]
    extra = [Point(XB_S, t).buffer(HALF, 64) for _, t in a_pts] if xb_slots else []
    shape = unary_union([box(-HALF, a_pts[0][1] - HALF, HALF, a_pts[-1][1] + HALF), Point(P).buffer(HALF + 2, 64)]
                        + [Point(q).buffer(HALF, 64) for q in arc] + extra).convex_hull
    cut = holes(a_pts + [P] + arc)
    if xb_slots:
        cut = unary_union([cut, holes([(XB_S, t) for _, t in a_pts])])
    return rounded(shape).difference(cut), a_pts, P, arc


def b_end_clearance(pivot_s):
    """closest approach (s) of beam B's square end to A's centreline over the angles (B's pivot hole 10 from its end)"""
    out = []
    for a in ANGLES:
        d = (math.sin(math.radians(a)), math.cos(math.radians(a)))
        perp = (d[1], -d[0])
        e = (pivot_s - HALF * d[0], -HALF * d[1])
        out.append(min(e[0] + HALF * perp[0], e[0] - HALF * perp[0]))
    return min(out)


LANE_X = 8.56                      # entry-end post rows, each side of the centre: a ball nested between two posts (10 apart)
                                   # sits at 19.5 from the centre, one touching a post at 20.6, one on the beam at 20.475


NOTCH_R = 8.0                      # floor: half-circle notch in the low edge at each lane centre: the ball sits on its two edges,
                                   # centred on the lane (and the hole), 9.525 - sqrt(9.525^2 - 8^2) = 4.35 lower than on the flat
EDGE_SLOT = (-5.0, 15.0)          # floor: the low edge's bolts into the cross beam: open slots from the edge, so the floor can stand off it


def entry_floor(length=120.0, gap=60.0, rows_from=20.0, rows_to=60.0, centre_from=25.0):
    """floor under the two angled beams (their inside faces `gap` apart): u across (centre w/2), d up the slope from its
    low end (which rests on the 2020 cross floor). Holes: the beams' bottom slots (u 10 / w-10, every 20); the lane
    barrier: holes to choose posts from (screws up from below, their length sets the post height): two columns at
    +-LANE_X every 10 from `rows_from` to `rows_to`, and the centre column every 10 from `centre_from` all the way up,
    checkerboarded half a pitch off them (no three in a row). Posts in the centre column down to the entry + one pair at
    the entry puts the split right at the hole; a slot at the low edge on the centre line like the others."""
    w = gap + 4 * HALF
    g = box(0, 0, w, length)
    side = [(u, 30.0 + PITCH * i) for u in (HALF, w - HALF) for i in range(int((length - HALF - 30.0) // PITCH) + 1)]
    ends = [(HALF + PITCH * i, length - HALF) for i in range(int((w - HALF) // PITCH) + 1) if abs(HALF + PITCH * i - w / 2) > 1]
    lanes = (w / 2 - 20.0, w / 2 + 20.0)
    low = [u for u in (HALF + PITCH * i for i in range(int((w - HALF) // PITCH) + 1)) if min(abs(u - l) for l in lanes) > 1]   # not in the lanes
    rows = [(w / 2 + sx * LANE_X, d) for sx in (-1, 1) for d in [rows_from + 10.0 * i for i in range(int((rows_to - rows_from) // 10.0) + 1)]]
    stem = [(w / 2, centre_from + 10.0 * i) for i in range(20) if centre_from + 10.0 * i <= length - 15.0]   # every 10, half a pitch off the post columns
    pts = sorted(set(side + ends + rows + stem))
    slots = [LineString([(u, EDGE_SLOT[0]), (u, EDGE_SLOT[1])]).buffer(M5 / 2, 24) for u in low]
    notches = [Point(l, 0.0).buffer(NOTCH_R, 128) for l in lanes]
    return rounded(g).difference(unary_union([holes(pts)] + slots + notches)), side + ends, rows, stem


def main():
    entry_ps = 10.0 + 2.63 + 20.0 + 14.15          # F's half + keeper + the 20 mm cross floor + B's end at 45 deg
    parts = {"L_3": L_plate(3)[0], "angle_join": angle_plate(25.0)[0], "angle_join_entry": angle_plate(entry_ps, xb_slots=True)[0],
             "entry_floor": entry_floor()[0]}
    pdir = HERE.parent / "parts" / "join_plates"
    for old in pdir.glob("*.json"):
        old.unlink()
    files = {k: quickplate.save_part(pdir / f"{k}.json", g, name=k) for k, g in parts.items()}
    for k, g in parts.items():
        b = g.bounds
        rings = [g.exterior] + list(g.interiors)
        web = min(a.distance(c) for i, a in enumerate(rings) for c in rings[i + 1:])
        print(f"{k:17s} {b[2] - b[0]:6.2f} x {b[3] - b[1]:6.2f}   holes {len(g.interiors):2d}   thinnest wood {web:.2f}")
    for ps in (25.0, entry_ps):
        print(f"angle plate, pivot {ps:.2f} from beam A's centreline: beam B's end comes within {b_end_clearance(ps):.2f} of it "
              f"(A's face is at 10; the entry needs {10 + 2.63 + 20:.2f} for the keeper + cross floor)")
    _, side, rows, stem = entry_floor()
    print(f"entry floor: low edge: open slots from the edge to d {EDGE_SLOT[1]} at u 10/50/90, half-circle notches r {NOTCH_R} at the lanes (u 30/70); holes 10 in along the sides (from d 30) and the far end; "
          f"post rows at +-{LANE_X} from the centre, d {[r[1] for r in rows[:len(rows) // 2]]}; centre column (checkerboard, every 10) d {[p[1] for p in stem]}")
    print(f"entry plate: holes in a 2 x 3 grid: s 0 and {XB_S} from F's centreline, t {[p[1] for p in angle_plate(entry_ps)[1]]}")
    order = [files["angle_join_entry"]] * 2 + [files["entry_floor"]] + [files["angle_join"]] * 2 + [files["L_3"]] * 2
    for old in (HERE.parent / "gcode").glob("join_plates_*"):
        old.unlink()
    for p in quickplate.plate(order, (300, 290), "ply3", HERE.parent / "gcode", "join_plates", verbose=False):
        print(p)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 3, figsize=(15, 6))
    def draw(ax, shp, col, al):
        for p in getattr(shp, "geoms", [shp]):
            ax.fill(*p.exterior.xy, color=col, alpha=al)
            for r in p.interiors:
                ax.fill(*r.xy, color="white")
    g, a_pts, P, arc = angle_plate(entry_ps, xb_slots=True)
    ax = axs[0]
    draw(ax, box(-HALF, -80, HALF, 90), "#2f6690", .2)
    d = (math.sin(math.radians(60)), math.cos(math.radians(60)))
    draw(ax, strip((P[0] - HALF * d[0], P[1] - HALF * d[1]), math.degrees(math.atan2(d[1], d[0])), 100), "#2f6690", .2)
    draw(ax, box(HALF + 2.63, -45, HALF + 2.63 + 20, -25), "#888888", .5)
    draw(ax, g, "#d9b77e", .9)
    for q, a in zip(arc, ANGLES):
        ax.annotate(f"{a:g}", q, xytext=(6, 4), textcoords="offset points", fontsize=9)
    ax.set_title("angle_join_entry on F, beam at 60 (grey: cross floor)"); ax.set_aspect("equal")
    draw(axs[1], angle_plate(25.0)[0], "#d9b77e", .9); axs[1].set_title("angle_join (generic, pivot 25)"); axs[1].set_aspect("equal")
    gf = entry_floor()[0]
    draw(axs[2], gf, "#d9b77e", .9); axs[2].set_title("entry_floor: Y of barrier posts, low end at the bottom"); axs[2].set_aspect("equal")
    out = HERE.parent / "views" / "join_plates.png"
    fig.savefig(out, dpi=100, bbox_inches="tight")
    print(out)


if __name__ == "__main__":
    main()
