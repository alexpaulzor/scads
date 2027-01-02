#!/usr/bin/env python3
"""Hanging cloth catch for the pendulum lift (Alex, 2027-01-02): one uncut rectangle of bedsheet, 4 darts + 4 wall corners.
An upside-down hipped roof: a small flat pool under the pendulum's bottom, 4 flat slopes, short walls. Hung from the 4 legs.
Frame: x along the top bar (the swing), y across, z up from the POOL floor. Cloth coordinates: from the cloth's centre.
Sizes marked * are estimated from IMG_4318 (+-50 on heights); the hanging cords take that up.
    python3 marbles/clock/catch_cloth.py"""
import math, sys
from pathlib import Path
import numpy as np
LEG, SPREAD2, PIV, AXLE = 1219.2, 433.0, 1435.0, 390.0              # leg, half spread*, pivot*, bottom axle* above the floor
RA = PIV-AXLE                                                       # pivot to bottom axle*
PX, PY, H, RX, RY, WALL, LEAN, HEM, GAP = 90.0, 40.0, 90.0, 570.0, 235.0, 100.0, 35.0, 30.0, 10.0
CARR = 30.5+39.0                                                    # 15T pitch radius + Alex's rectangular carrier below the pin line
TOPZ = math.sqrt(LEG**2-SPREAD2**2)
POOL = AXLE-CARR-GAP                                                # pool floor above the room's floor*
ES, SS, WS = math.hypot(RX-PX, H), math.hypot(RY-PY, H), math.hypot(WALL, LEAN)   # slopes of end panel, side panel, wall edge
# one quarter of the flat cloth
Q = dict(A=(PX, PY), B=(PX+ES, RY), C=(RX, PY+SS), D=(PX+ES+WALL, RY-LEAN), E=(RX, PY+SS+WS))
CL = (PX+ES+WALL+HEM, PY+SS+WS+HEM)


def floor(x, y):
    """cloth height above the pool floor"""
    x, y = np.abs(x), np.abs(y); return np.maximum.reduce([0*x, (x-PX)*H/(RX-PX), (y-PY)*H/(RY-PY)])


def leg_half(z): return SPREAD2*(1-z/TOPZ)


def report():
    ok = True
    print(f"cloth {2*CL[0]:.0f} x {2*CL[1]:.0f}; hanging: rim {2*RX:.0f} x {2*RY:.0f}, {H:.0f} above a {2*PX:.0f} x {2*PY:.0f} pool; walls {WALL:.0f} more")
    for k, v in Q.items(): print(f"  {k}: {v[0]:.0f} along, {v[1]:.0f} across")
    d = lambda a, b: math.dist(Q[a], Q[b])
    for a, b in ((("A", "B"), ("A", "C")), (("B", "D"), ("C", "E"))): ok &= abs(d(*a)-d(*b)) < .5; print(f"  seam {a[0]}{a[1]} = {d(*a):.1f}, {b[0]}{b[1]} = {d(*b):.1f}")
    print(f"  dart at the rim: {d('B', 'C'):.0f} mm wide, 0 at the pool")
    print(f"slopes: along the swing {math.degrees(math.atan(H/(RX-PX))):.1f} deg, across {math.degrees(math.atan(H/(RY-PY))):.1f} deg")
    for am in (20, 22, 25):
        m = {"carriers": 1e9, "pendulum ends": 1e9, "axle rod": 1e9}
        for th in np.radians(np.linspace(-am, am, 201)):
            for nm, r, ys, xs in (("carriers", RA+CARR, (-12, 25), (-37, 0, 37)), ("pendulum ends", RA+25, (-90, 90), (-20, 20)), ("axle rod", RA+4, (-150, 150), (0,))):
                for y in ys:
                    for dx in xs: x = r*math.sin(th)+dx*math.cos(th); z = (PIV-POOL)-r*math.cos(th)+dx*math.sin(th); m[nm] = min(m[nm], z-float(floor(np.array(x), np.array(y))))
        print(f"  swing +-{am}: least height over the cloth: "+", ".join(f"{k} {v:.0f}" for k, v in m.items())); ok &= min(m.values()) > 0 or am > 22
    print(f"room: pool floor ~{POOL:.0f} up, rim ~{POOL+H:.0f}, wall tops ~{POOL+H+WALL:.0f}; legs are +-{leg_half(POOL+H):.0f} apart at the rim, +-{leg_half(POOL+H+WALL):.0f} at the wall tops (cloth +-{RY:.0f} / +-{RY-LEAN:.0f})")
    for dz in (-50, 50): print(f"  if it all sits {dz:+d}: legs +-{leg_half(POOL+H+dz):.0f} at the rim")
    n = 200; w = n*.0284*9.81; L = math.hypot(RX-PX, RY-PY); a = math.atan(H/L); print(f"{n} balls = {w:.0f} N; each corner cord pulls ~{w/4/math.sin(a):.0f} N along the {math.degrees(a):.1f} deg hip")
    print(f"one layer of balls in the pool: ~{int(2*PX/19.05)*int(2*PY/19.05)}; straps: 2 diagonals of {2*d('A', 'B')+2*math.hypot(PX, PY):.0f} + loops, wall top {4*(RX+RY-LEAN):.0f}"); return ok


def draw():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    V = HERE = Path(__file__).resolve().parent.parent/"views"
    fig, a = plt.subplots(figsize=(17, 10.2)); X, Y = CL; a.fill([-X, X, X, -X], [-Y, -Y, Y, Y], fc="#f4efe6", ec="#333", lw=2)
    a.fill([-PX, PX, PX, -PX], [-PY, -PY, PY, PY], fc="#cfe3f5", ec="#1f77b4", lw=1.8)
    for sx in (1, -1):
        for sy in (1, -1):
            p = {k: (v[0]*sx, v[1]*sy) for k, v in Q.items()}; f = lambda *k: list(zip(*[p[i] for i in k]))
            a.fill(*f("A", "B", "C"), fc="#f3b3a6", ec="none"); a.fill(*f("B", "D", "E", "C"), fc="#f8d9a8", ec="none"); a.plot(*f("A", "B", "D"), color="#c0392b", lw=2); a.plot(*f("A", "C", "E"), color="#c0392b", lw=2)
    for s in (1, -1):
        a.plot([s*Q["B"][0]]*2, [-RY, RY], color="#555", ls="--"); a.plot([-RX, RX], [s*Q["C"][1]]*2, color="#555", ls="--"); a.plot([s*Q["D"][0]]*2, [-(RY-LEAN), RY-LEAN], color="#2f855a", ls=":"); a.plot([-RX, RX], [s*Q["E"][1]]*2, color="#2f855a", ls=":")
    to = dict(A=(150, 0), E=(790, 395), C=(790, 330), B=(790, 265), D=(790, 200))
    for k, v in Q.items(): a.plot(*v, "o", color="#c0392b", ms=7, zorder=5); a.annotate(f"{k}  {v[0]:.0f} along, {v[1]:.0f} across", v, to[k], fontsize=13, color="#8a1f12", weight="bold", va="center", arrowprops=dict(arrowstyle="-", color="#c0392b", lw=.9), zorder=6)
    a.plot(0, 0, "+", color="k", ms=14); a.text(0, -18, "centre", ha="center", fontsize=11); a.text(0, 16, "pool", ha="center", fontsize=12, color="#1f77b4")
    for x, y, s in ((-330, 0, "end slope"), (0, 150, "side slope"), (0, Q["C"][1]+50, "side wall"), (-Q["B"][0]-52, 0, "end\nwall")): a.text(x, y, s, ha="center", va="center", fontsize=13, color="#555")
    a.annotate("", (-X, -Y-25), (X, -Y-25), arrowprops=dict(arrowstyle="<->")); a.text(0, -Y-50, f"{2*X:.0f}", ha="center", fontsize=13); a.annotate("", (-X-25, -Y), (-X-25, Y), arrowprops=dict(arrowstyle="<->")); a.text(-X-60, 0, f"{2*Y:.0f}", rotation=90, va="center", fontsize=13)
    a.text(-X, Y+24, "red = sew line to line: A-B onto A-C (a thin dart), then B-D onto C-E (wall corner).   dashed = rim fold   dotted = hem casing", fontsize=12); a.set_title("Catch cloth, flat: mark one corner, mirror it to the other three (mm from the centre)", fontsize=15, loc="left", pad=26); a.set_xlim(-X-90, X+370); a.set_aspect("equal"); a.axis("off"); fig.tight_layout(); fig.savefig(V/"catch_cloth_flat.png", dpi=80); plt.close(fig)
    fig = plt.figure(figsize=(14, 10)); a = fig.add_subplot(projection="3d"); z0 = POOL
    def quad(ps, c, al): a.add_collection3d(Poly3DCollection([ps], fc=c, ec="#8a6d3b", alpha=al, lw=.8))
    P = lambda x, y, z: (x, y, z0+z)
    quad([P(-PX, -PY, 0), P(PX, -PY, 0), P(PX, PY, 0), P(-PX, PY, 0)], "#9cc4e8", .9)
    for s in (1, -1):
        quad([P(s*PX, -PY, 0), P(s*PX, PY, 0), P(s*RX, RY, H), P(s*RX, -RY, H)], "#f1e6cf", .75); quad([P(-PX, s*PY, 0), P(PX, s*PY, 0), P(RX, s*RY, H), P(-RX, s*RY, H)], "#e8d8b5", .75)
        quad([P(s*RX, -RY, H), P(s*RX, RY, H), P(s*RX, RY-LEAN, H+WALL), P(s*RX, -RY+LEAN, H+WALL)], "#f1e6cf", .45); quad([P(-RX, s*RY, H), P(RX, s*RY, H), P(RX, s*(RY-LEAN), H+WALL), P(-RX, s*(RY-LEAN), H+WALL)], "#e8d8b5", .35)
        a.plot([-610, 610], [s*SPREAD2]*2, [10, 10], color="#222", lw=4)
        for e in (1, -1):
            a.plot([e*610]*2, [s*SPREAD2, 0], [0, TOPZ], color="#222", lw=4)
            for zz, yy in ((H, RY), (H+WALL, RY-LEAN)): a.plot([e*RX, e*610], [s*yy, s*leg_half(z0+zz)], [z0+zz]*2, color="#c0392b", lw=2)
            a.plot([e*PX, e*RX], [s*PY, s*RY], [z0-2, z0+H-2], color="#c0392b", lw=2.5)
    a.plot([-610, 610], [0, 0], [TOPZ]*2, color="#222", lw=5)
    for th, al in ((0, 1), (math.radians(20), .35), (math.radians(-20), .35)):
        for y in (-60, 60): a.plot([0, RA*math.sin(th)], [y, y], [PIV, PIV-RA*math.cos(th)], color="#7f8b99", lw=3, alpha=al)
        a.plot([RA*math.sin(th)]*2, [-150, 150], [PIV-RA*math.cos(th)]*2, color="#555", lw=2, alpha=al)
    t = np.linspace(0, 2*np.pi, 60); a.plot(140*np.cos(t), 0*t, PIV+140*np.sin(t), color="#b98b4e", lw=3)
    a.set_box_aspect((1220, 870, 1580)); a.set_xlim(-610, 610); a.set_ylim(-435, 435); a.set_zlim(0, 1580); a.view_init(20, -62); a.set_axis_off(); a.set_title("Hung from the four legs (red = straps and cords)", fontsize=15); fig.subplots_adjust(0, 0, 1, .96); fig.savefig(V/"catch_cloth_hung.png", dpi=80); plt.close(fig)


if __name__ == "__main__":
    ok = report(); draw(); sys.exit(0 if ok else 1)
