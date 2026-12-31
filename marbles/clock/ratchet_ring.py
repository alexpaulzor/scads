#!/usr/bin/env python3
"""Ratchet ring for the two-way chain drive (Alex 2026-12-31): ply teeth shaped for the EDGE of a 1515 extrusion laid across
the ring (metal on wood). Stack as many layers as wanted. 250 dia, 80 teeth, the 68T's own 20 mm grid of M5.0, 22.2 centre.
Tooth: a 96 deg valley (ramp 22 deg off the tangent, face 28 deg off the radius), so a 90 deg edge bottoms with +-3 deg of
lever error. 80 teeth divide by 4: turn every other layer 90 deg to cross the grain; teeth and holes still line up.
Seen from the front with the ring drawn here, the pawls stop it turning counter-clockwise. Flip it over for the other hand.
    python3 marbles/clock/ratchet_ring.py [--alacarte]"""
import math, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Point, Polygon, box
from shapely.affinity import rotate, translate
from shapely.ops import unary_union
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
R, N, RAMP, LEAN, M5, SEAT, GRID, WOOD, T = 125.0, 80, 22.0, 28.0, 5.0, 22.2, 20.0, 4.0, 2.63
TP = 360/N


def pol(r, deg): return np.array([r*math.sin(math.radians(deg)), r*math.cos(math.radians(deg))])   # deg CW from the top


def tooth(k):
    """tip k, the valley just CW of it, chord direction (CW), outward normal. The ramp runs valley -> tip k; the face runs
    valley -> tip k+1. The load turns the wheel CCW, so the face pushes the 1515 CCW, toward the lever's pivot."""
    a, b = pol(R, k*TP), pol(R, (k+1)*TP); c = (b-a)/np.hypot(*(b-a)); n = np.array([-c[1], c[0]]); n = n if n@a > 0 else -n
    p = np.hypot(*(b-a)); s = p*math.sin(math.radians(RAMP))/math.sin(math.radians(180-RAMP-(90-LEAN)))
    v = b-c*s*math.cos(math.radians(90-LEAN))-n*s*math.sin(math.radians(90-LEAN)); return a, v, c, n      # face from v up to b, ramp from v up to a


def ring(cut=True):
    pts = []
    for k in range(N): a, v, *_ = tooth(k); pts += [a, v]
    g = Polygon(pts)
    if cut: g = g.difference(unary_union([Point(0, 0).buffer(SEAT/2, 128)]+[Point(q).buffer(M5/2, 64) for q in HOLES]))
    return g


ROOT = min(np.hypot(*tooth(k)[1]) for k in range(4))
HOLES = [(GRID*i, GRID*j) for i in range(-6, 7) for j in range(-6, 7)
         if (i or j) and math.hypot(GRID*i, GRID*j)+M5/2+WOOD <= ROOT and math.hypot(GRID*i, GRID*j)-M5/2-SEAT/2 >= WOOD]


def bar(k, tilt=25.0, lift=0.0):
    """the 1515's 15 x 15 section, one corner in valley k; tilt = its lower flat's angle off the tangent; pivot side = CCW (left)"""
    a, v, c, n = tooth(k); t = math.radians(tilt); u = -c*math.cos(t)+n*math.sin(t); w = np.array([-u[1], u[0]]); w = w if w@n > 0 else -w
    o = v+n*lift; return Polygon([o, o+u*15, o+u*15+w*15, o+w*15])


def checks():
    g = ring(); o = []; a, v, c, n = tooth(0); b = pol(R, TP); s = np.hypot(*(b-v)); h = R-np.hypot(*v)
    o.append((g.is_valid and g.geom_type == "Polygon", f"one valid piece, {g.bounds[2]-g.bounds[0]:.1f} x {g.bounds[3]-g.bounds[1]:.1f}; {len(HOLES)} x M5.0 on the 20 grid, 22.2 centre"))
    f1, f2 = b-v, a-v; ang = math.degrees(math.acos(f1@f2/np.hypot(*f1)/np.hypot(*f2)))
    o.append((abs(ang-96) < .1, f"{N} teeth, pitch {np.hypot(*(b-a)):.2f}, height {h:.2f}, face {s:.2f}, valley {ang:.1f} deg, root r {ROOT:.2f}"))
    for q in (90,):
        r = rotate(g, q, origin=(0, 0)); o.append((g.symmetric_difference(r).area < .5, f"turned {q} deg the ring matches itself (area off by {g.symmetric_difference(r).area:.3f} mm2)"))
    solid = ring(False)
    for t in (20, 22, 25, 28, 30):
        need = next(l for l in np.arange(0, 3, .01) if bar(0, t, l).intersection(solid).area < 2e-3)
        o.append((need <= .02 if 22 <= t <= 28 else True, f"1515 edge at {t} deg: bottoms {need:.2f} above the valley floor"))
    import drive_numbers as D, sprocket_parts as S
    o.append((R <= S.pr(68)*math.cos(math.pi/68)-S.PLATE_H2, f"ring r {R:.0f} is inside the 68T's link plates (r {S.pr(68)*math.cos(math.pi/68)-S.PLATE_H2:.1f})"))
    miss = [q for q in HOLES if min(math.dist(q, p) for p in S.HOLES_68) > .01] if hasattr(S, "HOLES_68") else None
    o.append((not miss, f"every ring hole is also a 68T hole" if miss is not None else "68T hole list not found"))
    w = min(math.dist(q, p) for q in HOLES for p in HOLES if q != p)-M5; o.append((w >= WOOD, f"least wood between holes {w:.1f}, hole to root {ROOT-max(math.hypot(*q) for q in HOLES)-M5/2:.2f}"))
    return o


def click(gam=40.0, L=60.0, tilt=25.0):
    """advance the wheel one tooth CW under a lever pawl (pivot L from the edge, gam deg above the tangent); returns the lever's lift (deg) and the edge's lift (mm)"""
    from scipy.optimize import brentq
    a, v, c, n = tooth(0); t = math.radians(gam); piv = v+L*(-c*math.cos(t)+n*math.sin(t)); sq = bar(0, tilt); near = unary_union([ring(False).intersection(box(-60, 95, 60, 130))]); out = []
    for q in np.linspace(0, TP*.995, 60):
        g = rotate(near, -q, origin=(0, 0)); lo = 0.0
        for lift in np.arange(0, 9, .05):
            if rotate(sq, lift, origin=tuple(piv)).intersection(g).area < 5e-3: lo = lift; break
        else: lo = 9.0
        out.append(lo)
    return piv, out, [math.radians(x)*L for x in out]


def sheet():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle, Wedge, Polygon as MP
    from bucket_wheel import VIEWS, R68, APEX, PIV
    W_, D_ = "#e3c492", "#5c3b17"; lab = lambda a, xy, to, s, c="#222": a.annotate(s, xy, to, fontsize=11, color=c, arrowprops=dict(arrowstyle="-", color=c, lw=.9), zorder=20, bbox=dict(fc="white", ec="none", pad=1.5))
    # 1: the part
    g = ring(); fig, a = plt.subplots(figsize=(8.5, 8.8)); a.fill(*g.exterior.xy, fc=W_, ec=D_, lw=.8)
    for i in g.interiors: a.fill(*i.xy, fc="w", ec=D_, lw=.8)
    a.set_title("Ratchet ring: 250 dia, 80 teeth, M5 on the 68T's 20 grid", fontsize=14, loc="left"); a.set_aspect("equal"); a.axis("off"); fig.tight_layout(); fig.savefig(VIEWS/"ratchet_ring.png", dpi=100); plt.close(fig)
    # 2: tooth + 1515 + lever pivot zone
    fig, a = plt.subplots(figsize=(13, 8)); gg = ring(False); a.fill(*gg.exterior.xy, fc=W_, ec=D_, lw=1.5); tpt, v, c, n = tooth(0)
    sq = bar(0); a.fill(*sq.exterior.xy, fc="#b9c0c8", ec="#333", lw=1.5, zorder=5); cc = np.array(sq.centroid.coords[0]); a.text(*cc, "1515", ha="center", va="center", fontsize=13, zorder=6)
    ang = lambda d: -c*math.cos(math.radians(d))+n*math.sin(math.radians(d)); L = 60
    zone = [v+ang(d)*r for r, ds in ((40, range(35, 51)), (75, range(50, 34, -1))) for d in ds]; a.add_patch(MP(zone, fc="#8fc79a", ec="#2f855a", alpha=.55, zorder=2))
    q = v+ang(42)*L; a.plot([cc[0], q[0]], [cc[1], q[1]], color="#2f855a", lw=5, alpha=.5, zorder=3); a.add_patch(Circle(q, 2.5, fc="k", zorder=7))
    e = v+ang(28)*80; a.plot([v[0], e[0]], [v[1], e[1]], color="#c0392b", lw=1.6, ls="--", zorder=8); e2 = v-c*70; a.plot([v[0], e2[0]], [v[1], e2[1]], color="#888", lw=1, ls=":", zorder=8)
    lab(a, v+ang(28)*66, (-84, 143), "line of push, 28\u00b0 off the tangent.\nPivot below this: the pawl is thrown out", "#c0392b")
    lab(a, v+ang(43)*68, (-84, 178), "put the lever's pivot in the green:\n35\u201350\u00b0 above the tangent, 40+ from the edge", "#2f855a")
    lab(a, (tpt+v)/2-n*.3, (-22, 106), "ramp 22\u00b0"); b = pol(R, TP); lab(a, (b+v)/2, (22, 137), "face: takes the load,\nflat against the metal"); lab(a, v+ang(25)*9, (-52, 107), "1515's lower side at 25\u00b0 (\u00b13\u00b0)")
    q0, q1 = pol(R-14, 4), pol(R-14, 15); a.annotate("", q1, q0, arrowprops=dict(arrowstyle="-|>", lw=2.5, color="#1f77b4"), zorder=9); a.text(*(pol(R-20, 6)), "wheel advances", color="#1f77b4", fontsize=11)
    a.set_xlim(-88, 45); a.set_ylim(98, 186); a.set_aspect("equal"); a.axis("off"); a.set_title("One pawl: a 1515 edge in the teeth", fontsize=15, loc="left"); fig.tight_layout(); fig.savefig(VIEWS/"ratchet_tooth.png", dpi=100); plt.close(fig)
    # 3: where the pawls can sit (frame view, swing 0)
    fig, a = plt.subplots(figsize=(11, 10)); a.add_patch(Rectangle((-230, 30), 460, 40, fc="#b9bec4")); a.add_patch(Circle((0, 0), R68, fc="none", ec="#222", lw=2)); a.fill(*gg.exterior.xy, fc=W_, ec=D_, lw=.7, alpha=.9, zorder=2)
    a.add_patch(Rectangle((-10, -230), 20, 255, fc="#7f8b99", alpha=.75, zorder=3)); a.add_patch(Wedge((0, 0), 160, 45, 135, width=36, fc="#c0392b", alpha=.4, zorder=4))
    for s0 in (225, 305): a.add_patch(Wedge((0, 0), 160, s0, s0+10, width=36, fc="#1f77b4", alpha=.55, zorder=4))
    for y, s_ in ((-40, "frame pin 40"), (-60, "rocker pivot 60"), (-160, "arm pin 160")): a.add_patch(Circle((0, y), 4, fc="w" if y != -60 else "k", ec="k", lw=1.5, zorder=8)); a.text(8 if y != -60 else 14, y-4, s_, fontsize=10, zorder=9, bbox=dict(fc="white", ec="none", pad=1, alpha=.8))
    a.add_patch(Circle((0, 0), 5, fc="k", zorder=8)); a.text(10, 6, "axle", fontsize=10, zorder=9)
    lab(a, pol(150, -20), (-225, 175), "frame pawl: edge within 45\u00b0 of the top", "#c0392b"); lab(a, (-150*math.sin(math.radians(40)), -150*math.cos(math.radians(40))), (-225, -205), "swinging pawl, at mid-swing:\n35\u201345\u00b0 off the pendulum, either side", "#1f77b4")
    a.text(-225, 42, "top bar", fontsize=11); a.text(14, -222, "pendulum", fontsize=11); a.set_xlim(-235, 235); a.set_ylim(-235, 200); a.set_aspect("equal"); a.axis("off"); a.set_title("Where the pawls can sit (full 50 mm of 1515 behind the ring's front face)", fontsize=13, loc="left"); fig.tight_layout(); fig.savefig(VIEWS/"ratchet_zones.png", dpi=95); plt.close(fig)


if __name__ == "__main__":
    bad = False
    for ok, t in checks(): print("OK  " if ok else "BAD ", t); bad |= not ok
    if bad: sys.exit(1)
    for L in (40, 60, 80):
        for g_ in (35, 42, 50): _, l, m = click(g_, L); print(f"  lever {L}, pivot {g_} deg up: one click lifts the edge {max(m):.1f} mm = {max(l):.1f} deg of lever")
    a_, b_ = 125.0-math.hypot(0, 0), 70+8
    print(f"  frame pawl: the 1515 (45 deep behind the ring) clears the bar's top (70 above the axle) + 8 while within {math.degrees(math.acos(b_/a_)):.0f} deg of the top")
    import drive_numbers as D
    sw = math.degrees(D.arm(math.radians(25))); lo = math.degrees(10/122)+sw+math.degrees(15/125); hi = 90+math.degrees(math.asin((30-8-15)/125))-25-sw
    print(f"  swinging pawl at +-25: arm +-{sw:.1f} on F -> its edge must sit {lo:.0f}..{hi:.0f} deg off the pendulum's centreline at mid-swing (clears the pendulum / the bar)")
    sheet()
    if "--alacarte" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent/"parts"/"ratchet"; out.mkdir(parents=True, exist_ok=True)
        f = quickplate.save_part(out/"ratchet80.json", ring(), name="ratchet80")
        for p in quickplate.plate([f], (300, 290), "ply3", HERE.parent/"gcode", "ratchet80", verbose=True): print(f"{p.name} ({len(p.name)} ch): ~{ala_carte.cut_time(p):.1f} min")
