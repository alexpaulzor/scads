#!/usr/bin/env python3
"""Catch + exit under each ceiling-light cone (137 top / 56 hole / 79 tall), concept sketch, no G-code yet.
Ply3 FLOOR (disc + a tangential chute tongue) + ply3 O-RING on 3 M3 spacers at the ball's equator: the ring's inside
continues the cone's hole (R_RING just over the hole radius), so the cone's bottom edge sits on it and the ball, still
circling as it drops out of the hole, lands on the floor and runs round against the ring until the GAP, where it
leaves on the tangent along the chute (the ring carries on as the chute's outer wall).
    python3 marbles/clock/cone_catch_sketch.py      # views/cone_catch_sketch.png
"""
import math
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

R_HOLE, R_TOP, H = 56 / 2, 137 / 2, 79.0
BALL, PLY = 19.05, 2.63
R_RING = R_HOLE + 1.0              # ring inside radius (just over the hole)
RING_W = 8.0                       # ring band
RING_Z = BALL / 2 - PLY / 2        # ring layer centred on the ball's equator (above the floor's top)
ORBIT = R_RING - BALL / 2          # ball centre radius in the catch
GAP = BALL + 3.0                   # exit opening along the tangent
CHUTE_L = 70.0                     # along the exit curve
R_EXIT = 90.0                      # exit curve radius: keeps turning the orbit's way, so the ball is held on the wall
FLOOR_MARGIN = 4.0
CONE_LIFT = 8.0                    # cone's bottom edge this far above the ring (it rests on the 3 posts; nuts set it)


def exit_path(n=60):
    """from the orbit's exit point (0, -ORBIT) heading +x, curving LEFT (the orbit's own turn, CCW) on R_EXIT"""
    th = CHUTE_L / R_EXIT
    return LineString([(R_EXIT * math.sin(th * i / n), -ORBIT + R_EXIT * (1 - math.cos(th * i / n))) for i in range(n + 1)])


def arc_band(c, r0, r1, a0, a1, n=80):
    """annular sector round c, radii r0..r1, angles a0..a1 (deg)"""
    o = [(c[0] + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    i_ = [(c[0] + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), c[1] + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
    return Polygon(o + i_)


def parts():
    path = exit_path()
    face = R_RING - ORBIT                                    # ball centre to the wall face: the SAME in the ring and the chute
    floor = unary_union([Point(0, 0).buffer(R_RING + RING_W, 128), path.buffer(face + RING_W, cap_style=2)])
    ring = Point(0, 0).buffer(R_RING + RING_W, 128).difference(Point(0, 0).buffer(R_RING, 128))
    # the chute wall: an arc round the exit curve's centre, its face R_EXIT + face out: it meets the ring's inside face at
    # (0, -R_RING), on the same tangent, so the wall runs on without a step
    c = (0.0, -ORBIT + R_EXIT)
    th = math.degrees(CHUTE_L / R_EXIT)
    wall = arc_band(c, R_EXIT + face, R_EXIT + face + RING_W, -90, -90 + th)
    # open the ring where the ball leaves: everything of it on the ball's side of that wall, past the exit point
    lane = path.buffer(face - 0.01, cap_style=2)
    ring = unary_union([ring.difference(lane), wall])
    ring = max(getattr(ring, "geoms", [ring]), key=lambda q: q.area)    # drop slivers inside the curve
    clr = face
    b = path.offset_curve(-(face + RING_W))
    end = b.interpolate(b.length - 8)
    mid = path.offset_curve(-(clr + RING_W / 2))
    spacers = [(r * math.cos(math.radians(a_)), r * math.sin(math.radians(a_))) for a_, r in ((90, R_RING + RING_W / 2),
               (210, R_RING + RING_W / 2), (150, R_RING + RING_W / 2))]
    q = mid.interpolate(mid.length - 8); spacers.append((q.x, q.y))
    for sx, sy in spacers:                                   # every post clear of the ball's lane
        assert Point(sx, sy).distance(path) > clr + 1.65, (sx, sy)
    return floor, ring, spacers


if __name__ == "__main__":
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    floor, ring, spacers = parts()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(16, 7))
    for g, col in ((floor, "burlywood"), (ring, "peru")):
        for q in getattr(g, "geoms", [g]):
            a1.fill(*q.exterior.xy, fc=col, ec="k", alpha=.8)
    for x, y in spacers:
        a1.add_patch(plt.Circle((x, y), 1.65, fc="w", ec="k"))
    a1.add_patch(plt.Circle((0, 0), R_HOLE, fill=False, ls="--", ec="0.3"))
    t = [i / 60 * 1.75 * math.pi for i in range(61)]
    a1.plot([ORBIT * math.cos(a + math.pi / 2) for a in t], [ORBIT * math.sin(a + math.pi / 2) for a in t], ":", color="steelblue")
    ep = exit_path()
    a1.plot(*ep.xy, "-", color="steelblue", lw=2)
    bp = ep.interpolate(ep.length * 0.6)
    a1.add_patch(plt.Circle((bp.x, bp.y), BALL / 2, fc="steelblue", alpha=.35))
    a1.text(-R_HOLE + 2, R_HOLE + 2, "cone's hole (dashed)", fontsize=8)
    a1.set_aspect("equal"); a1.grid(alpha=.3)
    a1.set_title(f"plan: floor (light) + O-ring (dark) on 3 M3 spacers; ball circles at r {ORBIT:.1f} (dotted),\n"
                 f"leaves through the gap onto a chute curving the same way (r {R_EXIT:g}): it rides the outer wall", fontsize=9)
    # side section
    zc = PLY + RING_Z + PLY + CONE_LIFT
    a2.plot([-R_TOP, -R_HOLE], [zc + H, zc], "k-", lw=2)
    a2.plot([R_HOLE, R_TOP], [zc, zc + H], "k-", lw=2)
    a2.add_patch(plt.Rectangle((-R_RING - RING_W, 0), 2 * (R_RING + RING_W) + CHUTE_L, PLY, fc="burlywood", ec="k"))
    for s in (-1, 1):
        a2.add_patch(plt.Rectangle((s * R_RING if s > 0 else -R_RING - RING_W, PLY + RING_Z), RING_W, PLY, fc="peru", ec="k"))
    a2.add_patch(plt.Circle((-ORBIT, PLY + BALL / 2), BALL / 2, fc="steelblue", alpha=.4))
    a2.annotate("ring at the ball's equator", (-R_RING - RING_W / 2, PLY + RING_Z + PLY), (-110, 45), fontsize=8,
                arrowprops=dict(arrowstyle="->"))
    a2.annotate(f"cone rests on the 3 posts, its edge {CONE_LIFT:g} above the ring", (R_HOLE, zc), (40, 60), fontsize=8, arrowprops=dict(arrowstyle="->"))
    a2.set_aspect("equal"); a2.set_xlim(-120, 140); a2.set_ylim(-10, 110); a2.grid(alpha=.3)
    a2.set_title(f"section: floor (ply3), O-ring on spacers {RING_Z:.1f} above the floor's top, cone {CONE_LIFT:g} above the ring.\n"
                 f"stage height = cone {H:.0f} + catch {zc:.1f} (+ the chute's fall to the next cone)", fontsize=9)
    plt.tight_layout()
    out = Path(__file__).resolve().parent.parent / "views" / "cone_catch_sketch.png"
    plt.savefig(out, dpi=75)
    zb = PLY + BALL / 2                                       # ball centre height
    ze = PLY + RING_Z + PLY + CONE_LIFT                       # cone edge height
    reach = ORBIT + math.sqrt(max(0.0, (BALL / 2) ** 2 - (ze - zb) ** 2)) if ze - zb < BALL / 2 else ORBIT
    print(f"ring inside r {R_RING}, ball orbit r {ORBIT:.2f}, gap {GAP:.2f}, ring layer {RING_Z:.2f} above the floor top; "
          f"cone edge at {ze:.2f}: the circling ball reaches r {reach:.2f} there (hole r {R_HOLE}) -> clearance {R_HOLE - reach:.2f}; "
          f"catch height {ze:.2f}; exit curve r {R_EXIT:g} over {CHUTE_L:g} ({math.degrees(CHUTE_L / R_EXIT):.1f} deg); {out.name}")
