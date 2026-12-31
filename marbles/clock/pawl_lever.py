#!/usr/bin/env python3
"""Pawl-lever END SHAPE (schematic for Alex to build from bought parts): where the 1515, its working edge and the pivot must be.
One shape serves both pawls. In the lever's own axes, square to the 1515: from the 1515's CENTRE the pivot is ALONG 50 and
UP 15 (up = away from the ring). Origin of the placed views: the wheel's axle, x right, z up, seen from the front (cup side).
    python3 marbles/clock/pawl_lever.py"""
import math, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Point, LineString, box
from shapely.affinity import rotate
from shapely.ops import unary_union
sys.path.insert(0, str(Path(__file__).parent))
import ratchet_ring as RR, drive_numbers as D
ALONG, UP, TILT, HALF = 50.0, 15.0, 25.0, 7.5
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
    print(f"pivot to edge {math.hypot(ALONG+HALF, UP+HALF):.1f}; pivot {gamma():.1f} deg above the tangent (window 42-50)")
    print("  tolerance: UP from the 1515's centre for 42..50 deg:", " .. ".join(f"{(ALONG+HALF)*math.tan(math.radians(g-TILT))-HALF:.1f}" for g in (42, 50)), f"; with UP 15, 1515 rolled +-3: {gamma(tilt=22):.1f} .. {gamma(tilt=28):.1f}")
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
    print("  least gaps seen from the front over +-25 deg:", "; ".join(f"{k} {v:.1f}" for k, v in m.items()))
    for a_ in (0, 20, 25):
        t_ = math.radians(a_); f_ = math.atan2(D.E1*math.sin(t_), D.Q-D.E1*math.cos(t_)); top = math.hypot(D.E1*math.sin(t_), D.Q-D.E1*math.cos(t_)); ar = D.arm(t_); ft = math.hypot(D.E2*math.sin(ar), D.E2*math.cos(ar)-D.Q)
        print(f"  rocker at +-{a_}: pivot to frame pin {top:.1f}, pivot to arm pin {ft:.1f}, tilt {math.degrees(f_):.1f}")
    from shapely.geometry import LineString as LS
    q = placed(EDGE_B); print(f"  arm's leg from the axle to pivot B: centreline {q['sq'].distance(LS([(0, 0), tuple(q['piv'])])):.1f} from its own 1515, so keep it under twice that wide")
    return m


def draw():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon as MP, Rectangle
    from bucket_wheel import VIEWS, R68
    al, gr = "#b9c0c8", "#2f855a"
    dim = lambda a, p, q, s, off=(0, 0), **k: (a.annotate("", p, q, arrowprops=dict(arrowstyle="<->", lw=1.2)), a.text((p[0]+q[0])/2+off[0], (p[1]+q[1])/2+off[1], s, fontsize=13, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1), **k))
    # 1 end shape, square to the 1515
    fig, a = plt.subplots(figsize=(13, 7.4)); a.add_patch(Rectangle((-7.5, -7.5), 15, 15, fc=al, ec="k", lw=2, zorder=4)); a.text(0, 1.2, "1515\nend", ha="center", va="center", fontsize=11, zorder=6)
    P_ = (-ALONG, UP); a.add_patch(Circle(P_, 3, fc="k", zorder=6)); a.plot([-7.5, P_[0]], [0, P_[1]], color=gr, lw=16, alpha=.22, solid_capstyle="round", zorder=1); a.text(-27, 17, "any lever that joins these two", color=gr, fontsize=12, ha="center")
    a.plot([7.5], [-7.5], "o", color="#c0392b", ms=11, zorder=7); a.annotate("working edge", (7.5, -7.5), (15, -13), fontsize=13, color="#c0392b", arrowprops=dict(arrowstyle="-", color="#c0392b"))
    a.annotate("pivot", P_, (-63, 22), fontsize=13, arrowprops=dict(arrowstyle="-")); a.plot([-54, 0], [0, 0], color="#777", lw=.8, ls=":"); a.plot([0, 0], [-7.5, -23], color="#777", lw=.8, ls=":"); a.plot([-50, -50], [13, -23], color="#777", lw=.8, ls=":")
    dim(a, (-50, -21), (0, -21), "50"); dim(a, (-56, 0), (-56, 15), "15", (-4, 0))
    t = math.radians(-TILT); q = np.array([7.5, -7.5]); tg = np.array([-math.cos(t), math.sin(t)]); a.plot(*np.array([q+tg*46, q-tg*18]).T, color="#8a5a2b", lw=1.6, ls="--"); a.text(-40, -31.5, "ring's tangent, 25\u00b0 from the 1515's lower side", color="#8a5a2b", fontsize=12, ha="center")
    r = np.array([q+np.array([-math.sin(t), -math.cos(t)])*0 , q]); a.annotate("", (0, 8), (0, 20), arrowprops=dict(arrowstyle="-|>", lw=2.5, color="#1f77b4")); a.text(4, 18, "spring, at the edge: moving pawl 1\u20131.5 N,\nframe pawl its own weight", color="#1f77b4", fontsize=12, va="center")
    a.set_xlim(-68, 48); a.set_ylim(-36, 28); a.set_aspect("equal"); a.axis("off"); a.set_title("Pawl lever, end shape (mm, both pawls, seen from the cup side)", fontsize=15, loc="left"); fig.tight_layout(); fig.savefig(VIEWS/"pawl_lever_shape.png", dpi=100); plt.close(fig)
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
    # 3 depth: side view through the bottom of the ring, mid-swing; x = distance behind the chain's centreplane
    fig, a = plt.subplots(figsize=(15, 8)); B = lambda x0, x1, z0, z1, c, z=3: a.add_patch(Rectangle((-x1, z0), x1-x0, z1-z0, fc=c, ec="k", lw=1, zorder=z))
    B(-4, 4, -137, 100, "#ecd3b0"); B(19, 24.3, -125, 100, "#e3c492"); B(17, 67, -143, -122, "#b9c0c8", 5); B(30, 38, -172, -122, "#a9cbe6", 6); B(40, 46, -172, 12, "#5b9bd0"); B(48, 54, -50, 100, "#d5d8dc"); B(56, 62, -172, -30, "#e0a030"); B(64, 84, -230, 25, "#7f8b99", 2)
    for x0, x1, z, c in ((47.5, 62, -40, "w"), (56, 74, -60, "k"), (40, 62, -160, "w")): a.add_patch(Rectangle((-x1, z-2.5), x1-x0, 5, fc=c, ec="k", lw=1.2, zorder=8))
    a.plot([4, -100], [0, 0], color="k", lw=6, zorder=1); a.plot([-17, -17], [-235, 135], color="#c0392b", ls="--", lw=1.6, zorder=9)
    a.text(-15, -215, "no pawl part, bolt heads included,\nin front of this line: 17 behind the\nchain's centreline", color="#c0392b", fontsize=12, va="center", bbox=dict(fc="white", ec="none", pad=1), zorder=10)
    for x, s_, zt, tx in ((0, "68T + chain", 116, 22), (21.6, "ring, front face at 19", 150, -48), (51, "frame-pin plate\n(fixed to the frame)", 116, -75)): a.annotate(s_, (-x, 100), (tx, zt), ha="center", fontsize=11, arrowprops=dict(arrowstyle="-"))
    for xy, to, s_ in (((-34, -168), (-12, -178), "pawl lever"), ((-43, 8), (-43, 24), ""), ((-46, -100), (-112, -100), "arm, turns on the axle"), ((-62, -80), (-112, -76), "rocker"), ((-84, -200), (-112, -200), "pendulum"), ((-67, -130), (-112, -130), "1515, 50 long"), ((-62, -40), (-112, -40), "frame pin, 40"), ((-74, -60), (-112, -58), "rocker pivot, 60"), ((-62, -160), (-112, -160), "arm pin, 160"), ((-90, 0), (-112, 0), "axle")):
        if s_: a.annotate(s_, xy, to, fontsize=11, ha="right" if to[0] < -100 else "left", va="center", arrowprops=dict(arrowstyle="-"), zorder=11)
    a.set_xlim(-165, 60); a.set_ylim(-240, 165); a.set_aspect("equal"); a.axis("off"); a.set_title("Depth order at the moving pawl, from the side (thicknesses are examples)", fontsize=14, loc="left"); fig.tight_layout(); fig.savefig(VIEWS/"pawl_lever_depth.png", dpi=95); plt.close(fig)


if __name__ == "__main__": report(); draw()
