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

from shapely import affinity
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

R_HOLE, R_TOP, H = 57 / 2, 137 / 2, 79.0       # measured: hole ID 57
BALL, PLY = 19.05, 2.63
R_RING = R_HOLE + 1.0              # ring inside radius (just over the hole)
RING_W = 15.5                      # ring band (out past the posts' circle)
RING_Z = BALL / 2 - PLY / 2        # ring layer centred on the ball's equator (above the floor's top)
ORBIT = R_RING - BALL / 2          # ball centre radius in the catch
GAP = BALL + 3.0                   # exit opening along the tangent
CHUTE_L = 70.0                     # along the exit curve
R_EXIT = 90.0                      # exit curve radius: keeps turning the orbit's way, so the ball is held on the wall
FLOOR_MARGIN = 4.0
# the cone's bottom (measured): OD 61 at the edge, NO straight neck (it flares from the edge), 2 opposite tabs 18.25
# wide, out to 69 across, 1.5 thick, 1 up from the edge. The outside widens FLARE in radius per mm up.
NECK_OD, TAB_W, TAB_OUT, TAB_T, TAB_UP = 61.0, 18.25, 69.0, 1.5, 1.0
FIT = 0.4                          # clearance on the neck hole / notches / pocket (each side)
COLLAR_R = 45.0                    # collar layers' outside radius (the posts go through them)
POST_R = 41.0
COLLAR_Z = BALL + 2.0              # collar's bottom layer this far above the floor's top (the ball runs under it)
FLARE = (R_TOP - R_HOLE) / H       # 0.506 mm of radius per mm up
TAB_GAP = TAB_T + 0.2              # bottom layer top to top layer bottom (nuts on the posts): the tabs turn in it
CONE_LIFT = COLLAR_Z + PLY - TAB_UP - (RING_Z + PLY)   # the cone's bottom edge above the ring's top (tabs sit on the collar's bottom layer)


def exit_path(n=60):
    """from the orbit's exit point (0, -ORBIT) heading +x, curving LEFT (the orbit's own turn, CCW) on R_EXIT"""
    th = CHUTE_L / R_EXIT
    return LineString([(R_EXIT * math.sin(th * i / n), -ORBIT + R_EXIT * (1 - math.cos(th * i / n))) for i in range(n + 1)])


def arc_band(c, r0, r1, a0, a1, n=80):
    """annular sector round c, radii r0..r1, angles a0..a1 (deg)"""
    o = [(c[0] + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    i_ = [(c[0] + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), c[1] + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
    return Polygon(o + i_)


def collar():
    """the twist lock, 2 layers spaced TAB_GAP apart on the posts: BOTTOM (hole just round the cone's bottom; the tabs
    sit on it: the cone stands on the catch) and TOP (hole just round the flare at its top face + 2 tab notches: drop the
    cone in, turn it, the tabs go under the top layer's lip: it can't lift or turn loose). Returns (top, bottom, lip)."""
    disc = Point(0, 0).buffer(COLLAR_R, 128)
    posts = unary_union([Point(POST_R * math.cos(math.radians(a)), POST_R * math.sin(math.radians(a))).buffer(1.65, 24) for a in (30, 150, 270)])
    r_bot = NECK_OD / 2 + FLARE * TAB_UP + FIT                          # the cone's outside just under the tabs
    z_top = TAB_UP + TAB_GAP + PLY                                     # the top layer's top face, above the cone's edge
    r_top = NECK_OD / 2 + FLARE * z_top + FIT
    r_t = TAB_OUT / 2 + FIT
    half = math.degrees(math.asin((TAB_W / 2 + FIT) / r_t))
    def sector(a0, a1, r):
        return Polygon([(0, 0)] + [(r * math.cos(math.radians(a0 + (a1 - a0) * i / 40)), r * math.sin(math.radians(a0 + (a1 - a0) * i / 40))) for i in range(41)])
    notches = unary_union([sector(a - half, a + half, r_t) for a in (90, 270)])
    top = disc.difference(unary_union([Point(0, 0).buffer(r_top, 128), notches, posts]))
    bottom = disc.difference(unary_union([Point(0, 0).buffer(r_bot, 128), posts]))
    return top, bottom, TAB_OUT / 2 - r_top


RIM_OD, RIM_W, RIM_T = 137.0, 4.0, 1.5   # the cone's top rim (OD measured; width / thickness ASSUMED like the tabs)
R_WALL = RIM_OD / 2 - RIM_W             # the cone's outside just under the rim
R_E, R_END = 50.0, 54.0                 # next cone: the ball's line passes R_E from its axis; the chute ends R_END from it
RING_OUT = 80.0                         # top ring outside radius
CLAMP_R = 73.5                          # clamp bolts' circle (outside the rim)


def next_axis():
    """the next (lower) cone's axis, in this catch's frame: the chute's end is R_END from it, the ball's line passes R_E
    from it on the LEFT (so the ball circles CCW in it, as the catch under it expects)"""
    path = exit_path()
    (ex, ey), (px, py) = path.coords[-1], path.coords[-2]
    L = math.hypot(ex - px, ey - py); d = ((ex - px) / L, (ey - py) / L); n = (-d[1], d[0])
    t = math.sqrt(R_END ** 2 - R_E ** 2)
    return (ex + d[0] * t + n[0] * R_E, ey + d[1] * t + n[1] * R_E)


def top_ring():
    """the ring the NEXT cone hangs in by its rim (2 identical layers: support under the rim, clamp over it, nuts between),
    centred on the next axis; the upper catch's chute floor rests on the clamp and its chute-end post bolts through both.
    Returns (ring, chute_post (in ring frame), clamp bolts, offset (next axis in the upper catch's frame))."""
    O2 = next_axis()
    floor, _, posts = parts()
    post = (posts[-1][0] - O2[0], posts[-1][1] - O2[1])
    fl = affinity.translate(floor, -O2[0], -O2[1])
    ring = unary_union([Point(0, 0).buffer(RING_OUT, 128), Point(post).buffer(7.0, 48)]).difference(Point(0, 0).buffer(R_WALL + FIT, 128))
    cands = [a for a in range(0, 360, 5) if Point(CLAMP_R * math.cos(math.radians(a)), CLAMP_R * math.sin(math.radians(a))).distance(fl) > 6]
    # 3 clamp bolts, spread as evenly as the free arc allows
    best = max(((a, b, c) for a in cands for b in cands for c in cands if a < b < c),
               key=lambda t3: min((t3[1] - t3[0]), (t3[2] - t3[1]), (360 - t3[2] + t3[0])))
    bolts = [(CLAMP_R * math.cos(math.radians(a)), CLAMP_R * math.sin(math.radians(a))) for a in best]
    ring = ring.difference(unary_union([Point(q).buffer(1.65, 24) for q in bolts + [post]]))
    assert R_END + BALL / 2 + 1.0 < R_WALL + FIT, "the ball would clip the ring as it leaves the chute"
    return ring, post, bolts, O2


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
    spacers = [(POST_R * math.cos(math.radians(a_)), POST_R * math.sin(math.radians(a_))) for a_ in (30, 150, 270)]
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
    for zz in (PLY + COLLAR_Z, PLY + COLLAR_Z + PLY + TAB_GAP):   # collar: bottom, top
        for sx in (-1, 1):
            r0 = NECK_OD / 2 + FIT
            a2.add_patch(plt.Rectangle((r0 if sx > 0 else -COLLAR_R, zz), COLLAR_R - r0, PLY, fc="peru", ec="k"))
    a2.annotate(f"twist lock (2 layers); the cone's edge {CONE_LIFT:.1f} above the ring", (R_HOLE + 3, zc), (40, 60), fontsize=8,
                arrowprops=dict(arrowstyle="->"))
    a2.set_aspect("equal"); a2.set_xlim(-120, 140); a2.set_ylim(-10, 110); a2.grid(alpha=.3)
    a2.set_title(f"section: floor (ply3), O-ring on spacers {RING_Z:.1f} above the floor's top, collar {COLLAR_Z:g} above the floor.\n"
                 f"stage height = cone {H:.0f} + catch {zc:.1f} (+ the chute's fall to the next cone)", fontsize=9)
    plt.tight_layout()
    fig2, axs = plt.subplots(1, 2, figsize=(11, 5.5))
    top_, bot_, lip = collar()
    for ax, g, t in zip(axs, (top_, bot_), (f"TOP: tab notches; turn the cone, the tabs go under a {lip:.1f} lip",
                                            "BOTTOM: the tabs sit on it (the cone stands here)")):
        ax.fill(*g.exterior.xy, fc="peru", ec="k")
        for r in g.interiors:
            ax.fill(*r.xy, fc="w", ec="k")
        ax.add_patch(plt.Circle((0, 0), NECK_OD / 2, fill=False, ls=":", ec="0.3"))
        ax.set_aspect("equal"); ax.set_title(t, fontsize=10); ax.grid(alpha=.3)
    fig2.suptitle(f"Twist lock (2 ply3 layers, {TAB_GAP:.1f} apart on the posts' nuts): cone {NECK_OD:g} at the edge, flaring "
                  f"{FLARE:.3f}/mm; 2 tabs {TAB_W:g} wide to {TAB_OUT:g}; fit +{FIT:g}", fontsize=10)
    fig2.tight_layout(); fig2.savefig(Path(__file__).resolve().parent.parent / "views" / "cone_collar_sketch.png", dpi=75)
    fig3, ax3 = plt.subplots(figsize=(9, 8))
    tr, post, bolts, O2 = top_ring()
    trw = affinity.translate(tr, *O2)
    ax3.fill(*trw.exterior.xy, fc="lightsteelblue", ec="k", alpha=.6, label="top ring (next cone hangs in it by its rim)")
    for r in trw.interiors:
        ax3.fill(*r.xy, fc="w", ec="k")
    ax3.add_patch(plt.Circle(O2, RIM_OD / 2, fill=False, ec="navy", ls="--", label="next cone's rim"))
    for g, col in ((floor, "burlywood"), (ring, "peru")):
        ax3.fill(*g.exterior.xy, fc=col, ec="k", alpha=.85)
    ep = exit_path()
    ax3.plot(*ep.xy, color="steelblue", lw=2)
    (ex, ey) = ep.coords[-1]
    tdx, tdy = ep.coords[-1][0] - ep.coords[-2][0], ep.coords[-1][1] - ep.coords[-2][1]
    k = 40 / math.hypot(tdx, tdy)
    ax3.annotate("", (ex + tdx * k, ey + tdy * k), (ex, ey), arrowprops=dict(arrowstyle="->", color="steelblue", lw=2))
    ax3.add_patch(plt.Circle((0, 0), R_HOLE, fill=False, ls=":", ec="0.3"))
    ax3.plot(*O2, "k+", ms=12)
    ax3.set_aspect("equal"); ax3.grid(alpha=.3); ax3.legend(fontsize=8, loc="lower left")
    ax3.set_title(f"upper catch (brown) + the next cone's top ring (blue): the chute floor rests on the ring's clamp layer,\n"
                  f"its end post bolts through both ring layers; the ball leaves {R_END:g} from the next axis "
                  f"(line {R_E:g} from it) and circles CCW. Next axis {math.hypot(*O2):.1f} from this one", fontsize=9)
    fig3.tight_layout(); fig3.savefig(Path(__file__).resolve().parent.parent / "views" / "cone_top_ring_sketch.png", dpi=75)
    out = Path(__file__).resolve().parent.parent / "views" / "cone_catch_sketch.png"
    fig.savefig(out, dpi=75)
    zb = PLY + BALL / 2                                       # ball centre height
    ze = PLY + RING_Z + PLY + CONE_LIFT                       # cone edge height
    reach = ORBIT + math.sqrt(max(0.0, (BALL / 2) ** 2 - (ze - zb) ** 2)) if ze - zb < BALL / 2 else ORBIT
    print(f"ring inside r {R_RING}, ball orbit r {ORBIT:.2f}, gap {GAP:.2f}, ring layer {RING_Z:.2f} above the floor top; "
          f"cone edge at {ze:.2f}: the circling ball reaches r {reach:.2f} there (hole r {R_HOLE}) -> clearance {R_HOLE - reach:.2f}; "
          f"catch height {ze:.2f}; exit curve r {R_EXIT:g} over {CHUTE_L:g} ({math.degrees(CHUTE_L / R_EXIT):.1f} deg); {out.name}")
