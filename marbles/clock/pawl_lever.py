#!/usr/bin/env python3
"""Pawl-lever END SHAPE (schematic for Alex to build from bought parts): where the 1515, its working edge and the pivot must be.
One shape serves both pawls. In the lever's own axes, square to the 1515: from the 1515's CENTRE the pivot is ALONG 50 and
UP 10 (up = away from the ring). Origin of the placed views: the wheel's axle, x right, z up, seen from the front (cup side).
    python3 marbles/clock/pawl_lever.py"""
import math, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Point, LineString, box
from shapely.affinity import rotate
from shapely.ops import unary_union
sys.path.insert(0, str(Path(__file__).parent))
import ratchet_ring as RR, drive_numbers as D
ALONG, UP, TILT, HALF = 50.0, 10.0, 25.0, 7.5
EDGE_A, EDGE_B = -40.0, 180+40.0                      # edge positions, deg CW from the top (A in the room, B on F at mid-swing)
BOSS = 8.0                                            # half width assumed round the pivot, for the clearance checks only


def placed(deg):
    """seated pawl with its edge at `deg` CW from the top: edge, square, pivot, lever outline"""
    r = RR.ROOT; e = RR.pol(r, deg); n = e/r; c = np.array([-n[1], n[0]])                    # n outward, c = CCW tangent
    t = math.radians(TILT); u = c*math.cos(t)+n*math.sin(t); w = -c*math.sin(t)+n*math.cos(t)
    from shapely.geometry import Polygon
    sq = Polygon([e, e+u*15, e+u*15+w*15, e+w*15]); cen = e+(u+w)*HALF; p = cen+u*ALONG+w*UP
    return dict(edge=e, sq=sq, cen=cen, piv=p, u=u, w=w, lever=unary_union([sq, LineString([cen, p]).buffer(HALF), Point(p).buffer(BOSS)]), n=n, c=c)


def gamma(along=ALONG, up=UP, tilt=TILT): return tilt+math.degrees(math.atan2(up+HALF, along+HALF))
def turn(g, deg): return rotate(g, -deg, origin=(0, 0))                                     # deg CW


def report():
    print(f"pivot to edge {math.hypot(ALONG+HALF, UP+HALF):.1f}; pivot {gamma():.1f} deg above the tangent (window 35-50)")
    print("  tolerance: UP from the 1515's centre for 35..50 deg:", " .. ".join(f"{(ALONG+HALF)*math.tan(math.radians(g-TILT))-HALF:.1f}" for g in (35, 50)), f"; with UP 10, 1515 rolled +-3: {gamma(tilt=22):.1f} .. {gamma(tilt=28):.1f}")
    for nm, d in (("frame pawl A", EDGE_A), ("moving pawl B (on the pendulum, mid-swing)", EDGE_B)):
        q = placed(d); print(f"  {nm}: " + ", ".join(f"{k} ({q[v][0]:.1f}, {q[v][1]:.1f})" for k, v in (("edge", "edge"), ("1515 centre", "cen"), ("pivot", "piv"))) + f"; pivot r {np.hypot(*q['piv']):.1f}")
    A, B = placed(EDGE_A), placed(EDGE_B); barr = box(-610, 30, 610, 70); F = box(-10, -1000, 10, 25)
    print(f"  A: 1515 to the top bar {A['sq'].distance(barr):.1f}, lever to it {A['lever'].distance(barr):.1f}")
    m = {k: 1e9 for k in ("B 1515 - pendulum", "B 1515 - bar", "B lever - pendulum", "B lever - bar", "B lever - A lever", "A 1515 - pendulum")}
    for th in np.linspace(-25, 25, 101):
        onF = -math.degrees(D.arm(math.radians(th)))                # th>0: F turns CCW, the frame turns CW on F, the arm CCW on F
        s, l = turn(B["sq"], onF), turn(B["lever"], onF); room = lambda g: turn(g, -th)
        for k, v in (("B 1515 - pendulum", s.distance(F)), ("B 1515 - bar", room(s).distance(barr)), ("B lever - pendulum", l.distance(F)), ("B lever - bar", room(l).distance(barr)),
                     ("B lever - A lever", room(l).distance(A["lever"])), ("A 1515 - pendulum", A["sq"].distance(room(F)))): m[k] = min(m[k], v)
    print("  least gaps seen from the front over +-25 deg:", "; ".join(f"{k} {v:.1f}" for k, v in m.items())); return m


def draw():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon as MP, Rectangle
    from bucket_wheel import VIEWS, R68
    al, gr = "#b9c0c8", "#2f855a"
    dim = lambda a, p, q, s, off=(0, 0), **k: (a.annotate("", p, q, arrowprops=dict(arrowstyle="<->", lw=1.2)), a.text((p[0]+q[0])/2+off[0], (p[1]+q[1])/2+off[1], s, fontsize=13, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1), **k))
    # 1 end shape, square to the 1515
    fig, a = plt.subplots(figsize=(13, 7.4)); a.add_patch(Rectangle((-7.5, -7.5), 15, 15, fc=al, ec="k", lw=2, zorder=4)); a.text(0, 1.2, "1515\nend", ha="center", va="center", fontsize=11, zorder=6)
    P_ = (-ALONG, UP); a.add_patch(Circle(P_, 3, fc="k", zorder=6)); a.plot([-7.5, P_[0]], [0, P_[1]], color=gr, lw=16, alpha=.22, solid_capstyle="round", zorder=1); a.text(-30, 14.5, "any lever that joins these two", color=gr, fontsize=12, ha="center")
    a.plot([7.5], [-7.5], "o", color="#c0392b", ms=11, zorder=7); a.annotate("working edge", (7.5, -7.5), (15, -13), fontsize=13, color="#c0392b", arrowprops=dict(arrowstyle="-", color="#c0392b"))
    a.annotate("pivot", P_, (-62, 16), fontsize=13, arrowprops=dict(arrowstyle="-")); a.plot([-54, 0], [0, 0], color="#777", lw=.8, ls=":"); a.plot([0, 0], [-7.5, -23], color="#777", lw=.8, ls=":"); a.plot([-50, -50], [8, -23], color="#777", lw=.8, ls=":")
    dim(a, (-50, -21), (0, -21), "50"); dim(a, (-56, 0), (-56, 10), "10", (-4, 0))
    t = math.radians(-TILT); q = np.array([7.5, -7.5]); tg = np.array([-math.cos(t), math.sin(t)]); a.plot(*np.array([q+tg*46, q-tg*18]).T, color="#8a5a2b", lw=1.6, ls="--"); a.text(-40, -31.5, "ring's tangent, 25\u00b0 from the 1515's lower side", color="#8a5a2b", fontsize=12, ha="center")
    r = np.array([q+np.array([-math.sin(t), -math.cos(t)])*0 , q]); a.annotate("", (0, 8), (0, 20), arrowprops=dict(arrowstyle="-|>", lw=2.5, color="#1f77b4")); a.text(4, 16, "spring: ~0.5 N\nat the edge", color="#1f77b4", fontsize=12, va="center")
    a.set_xlim(-68, 48); a.set_ylim(-36, 24); a.set_aspect("equal"); a.axis("off"); a.set_title("Pawl lever, end shape (mm, both pawls, seen from the cup side)", fontsize=15, loc="left"); fig.tight_layout(); fig.savefig(VIEWS/"pawl_lever_shape.png", dpi=100); plt.close(fig)
    # 2 both placed
    fig, a = plt.subplots(figsize=(12, 11)); a.add_patch(Rectangle((-240, 30), 420, 40, fc="#d5d8dc")); a.text(120, 45, "top bar", fontsize=11); a.add_patch(Rectangle((-10, -250), 20, 275, fc="#7f8b99", alpha=.5)); a.text(14, -245, "pendulum", fontsize=11)
    for d, frac in ((EDGE_A, 0), (EDGE_B, 0)): pass
    k = EDGE_A/RR.TP; v0 = RR.tooth(0)[1]; base = math.degrees(math.atan2(v0[0], v0[1])); g = turn(RR.ring(False), (EDGE_A-base) % RR.TP); a.fill(*g.exterior.xy, fc="#e3c492", ec="#5c3b17", lw=.8, alpha=.85); a.add_patch(Circle((0, 0), R68, fc="none", ec="#222", lw=1.2, ls=":"))
    for nm, d, col in (("Frame pawl", EDGE_A, "#c0392b"), ("Moving pawl (mid-swing)", EDGE_B, "#1f77b4")):
        q = placed(d); a.plot([q["cen"][0], q["piv"][0]], [q["cen"][1], q["piv"][1]], color=col, lw=12, alpha=.3, solid_capstyle="round", zorder=4); a.fill(*q["sq"].exterior.xy, fc=al, ec="k", lw=1.5, zorder=5); a.add_patch(Circle(q["piv"], 4, fc="k", zorder=6)); a.plot(*q["edge"], "o", color=col, ms=8, zorder=7)
        f = lambda p: f"({p[0]:.0f}, {p[1]:.0f})"; up = d == EDGE_A
        a.annotate(f"{nm}\npivot {f(q['piv'])}", q["piv"], (-235, 135 if up else -225), fontsize=13, color=col, arrowprops=dict(arrowstyle="-", color=col)); a.annotate(f"edge {f(q['edge'])}", q["edge"], (-45, 40+50) if up else (-140, -45), fontsize=12, color=col, zorder=9, arrowprops=dict(arrowstyle="-", color=col), bbox=dict(fc="white", ec="none", pad=1))
    a.plot([0, placed(EDGE_B)["piv"][0]], [0, placed(EDGE_B)["piv"][1]], color="#1f77b4", lw=6, alpha=.25); a.plot([0, 0], [0, -160], color="#1f77b4", lw=6, alpha=.25)
    for y, s, fc in ((-40, "frame pin 40", "w"), (-60, "rocker pivot 60", "k"), (-160, "arm pin 160", "w")): a.add_patch(Circle((0, y), 4, fc=fc, ec="k", lw=1.5, zorder=8)); a.text(14, y-4, s, fontsize=11, zorder=9)
    a.add_patch(Circle((0, 0), 5, fc="k", zorder=8)); a.text(12, 4, "axle (0, 0)", fontsize=12, zorder=9); a.annotate("arm: turns on the axle,\ncarries pawl pivot + pin", (-59, -129), (30, -225), fontsize=11, color="#1f77b4", zorder=9, arrowprops=dict(arrowstyle="-", color="#1f77b4"), bbox=dict(fc="white", ec="none", pad=1))
    q0, q1 = RR.pol(108, 20), RR.pol(108, 55); a.annotate("", q1, q0, arrowprops=dict(arrowstyle="-|>", lw=3, color="#444", connectionstyle="arc3,rad=-.15")); a.text(52, 88, "advances", fontsize=11, color="#444", ha="center")
    a.set_xlim(-245, 185); a.set_ylim(-255, 175); a.set_aspect("equal"); a.axis("off"); a.set_title("Both levers in place (mm from the axle, seen from the cup side)", fontsize=15, loc="left"); fig.tight_layout(); fig.savefig(VIEWS/"pawl_lever_placed.png", dpi=95); plt.close(fig)
    # 3 depth
    fig, a = plt.subplots(figsize=(12, 5.2)); 
    for x0, w_, y0, h, c, s in ((0, 7.9, -45, 25, "#ecd3b0", "68T + chain"), (-22, 5.3, -45, 25, "#e3c492", "ring"), (-68, 50, -19, 15, al, "1515, 50 long"), (-37, 10, -10, 50, "#bfe0c8", "lever"), (-78, 20, -58, 34, "#7f8b99", "pendulum")):
        a.add_patch(Rectangle((x0, y0), w_, h, fc=c, ec="k", lw=1.2, alpha=.95 if s != "lever" else .8, zorder=3 if s != "lever" else 4))
    for x, y, s in ((4, -52, "68T + chain"), (-19, -52, "ring"), (-55, -11.5, "1515, 50 long"), (-32, 44, "lever: here, between\nring and pendulum"), (-68, -64, "pendulum"), (28, 20, "cup side")): a.text(x, y, s, ha="center", va="center", fontsize=12, zorder=6)
    a.annotate("", (40, 12), (18, 12), arrowprops=dict(arrowstyle="-|>", lw=2)); a.annotate("no more than 2 past\nthe ring's front face", (-18, -8), (6, -4), fontsize=12, color="#c0392b", va="center", arrowprops=dict(arrowstyle="->", color="#c0392b"))
    a.set_xlim(-90, 52); a.set_ylim(-68, 52); a.set_aspect("equal"); a.axis("off"); a.set_title("Depth, looking along the ring's edge (not to scale)", fontsize=14, loc="left"); fig.tight_layout(); fig.savefig(VIEWS/"pawl_lever_depth.png", dpi=95); plt.close(fig)


if __name__ == "__main__": report(); draw()
