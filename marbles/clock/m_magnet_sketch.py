#!/usr/bin/env python3
"""Sketch of Alex's simplest feeder: magnets on M in place of M's bottom rings; the queue end sits where their path
through the room dips lowest. Front view of the paths (world), a side section at the queue, and a 3D view at the grab.
-> views/m_magnet_sketch.png"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_kin as K  # noqa: E402

c = dict(K.P)
R, T = 9.525, 2.63
PIV = c["F_BOT"] + c["PEND_L"]
TH_G = math.radians(10.3)                                    # between the two lanes' low points
fig = plt.figure(figsize=(19, 8.5))

# ---- 1. front view, world: the magnets' paths and the rig at the grab
a = fig.add_subplot(1, 3, 1)
for xl, col in ((27, "tab:red"), (-27, "tab:blue")):
    ths = np.radians(np.linspace(-25, 25, 501))
    P = np.array([K.world(c, th, xl)[:2] for th in ths])
    a.plot(P[:, 0], P[:, 1], color=col, lw=1.5, label=f"magnet in lane x {xl:+d} (on M)")
cs, sn = math.cos(TH_G), math.sin(TH_G)
W = lambda x, z: (sn * (PIV - z) + cs * x, PIV - (cs * (PIV - z) - sn * x))
s = -c["E"] * math.tan(TH_G)
a.add_patch(Polygon([W(*p) for p in ((-48, -25), (48, -25), (48, 60), (-48, 60))], fc="burlywood", ec="k", alpha=0.35))
a.add_patch(Polygon([W(*p) for p in ((-48, -40 + s), (48, -40 + s), (48, 60 + s), (-48, 60 + s))], fc="khaki", ec="k", alpha=0.35))
for xl in (27, -27):
    mx, mz = W(xl, c["Z_MAG"] + s)
    a.add_patch(Circle((mx, mz), 4, fc="dimgray"))
    a.add_patch(Circle((mx, mz), R, fc="steelblue", ec="k", alpha=0.8))
a.text(*W(-46, 45), "F", fontsize=10); a.text(*W(-46, 50 + s), "M (lower part)", fontsize=8)
a.add_patch(Rectangle((185, -69), 30, 8, fc="silver", ec="k")); a.add_patch(Circle((200, -61 + R), R, fc="lightsteelblue", ec="k"))
a.text(140, -100, "queue end here (fixed): where both magnets' paths dip\nlowest at EVERY swing. NB the two lanes pass ~10 apart in height", fontsize=8)
a.plot([0, 0], [-100, 60], color="0.8", ls=":"); a.text(2, -100, "pivot line", fontsize=7)
a.set_aspect("equal"); a.set_xlim(-60, 460); a.set_ylim(-110, 80); a.grid(alpha=0.3); a.legend(fontsize=7, loc="upper left")
a.set_title("1. FRONT (world): the magnets trace the same path at every swing;\nit dips 13-23 below mid-swing around x 195 "
            "(passing at 0.6-1.4 m/s)", fontsize=9)

# ---- 2. side section at the queue (looking along the swing): F above, M's magnet behind 2 ply, the tunnel under F
a = fig.add_subplot(1, 3, 2)
a.add_patch(Rectangle((-T, -25), 2 * T, 80, fc="burlywood", ec="k")); a.text(-14, 45, "F", fontsize=10)
a.add_patch(Rectangle((30, -70), 2 * T, 125, fc="khaki", ec="k")); a.text(37, 45, "M", fontsize=10)
a.add_patch(Rectangle((30 + 2 * T, -48 - 8), 4, 16, fc="dimgray", ec="k")); a.text(41, -60, "magnet behind\n2 x ply3 (on M)", fontsize=7)
a.add_patch(Circle((30 - R, -48), R, fc="steelblue", ec="k")); a.text(4, -40, "grabbed ball:\nwhere M's bottom\nring's ball sits", fontsize=7)
a.add_patch(Polygon([(-60, -68), (16, -64), (16, -60), (-60, -64)], fc="silver", ec="k"))
for k in range(1, 4):
    a.add_patch(Circle((20.5 - 2 * R * k - 1, -60 + R - 1 - k * 1), R, fc="lightsteelblue", ec="k"))
a.text(-60, -80, "queue: a tunnel coming in from the front (-y),\nunder F's bottom; one or two balls exposed at its end", fontsize=7)
a.add_patch(Rectangle((-T, -36), 2 * T, 10, fc="none", ec="tab:green", ls="--", lw=1.5))
a.text(-55, -30, "splitter walls on F (green): knock\nextra balls off as M rises", fontsize=7, color="tab:green")
a.set_aspect("equal"); a.set_xlim(-65, 75); a.set_ylim(-90, 60); a.grid(alpha=0.3)
a.set_title("2. SIDE section at the queue (looking along the swing)", fontsize=9)


# ---- 3. 3D at the grab
def cub(ax, x0, x1, y0, y1, z0, z1, col, al=0.4, M=lambda v: v):
    v = M(np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float))
    f = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]
    ax.add_collection3d(Poly3DCollection([v[i] for i in f], facecolor=col, edgecolor="k", lw=0.3, alpha=al))


def ball(ax, p, col="steelblue", al=0.95):
    u, v = np.mgrid[0:2 * np.pi:14j, 0:np.pi:9j]
    ax.plot_surface(p[0] + R * np.cos(u) * np.sin(v), p[1] + R * np.sin(u) * np.sin(v), p[2] + R * np.cos(v), color=col, alpha=al, lw=0)


a = fig.add_subplot(1, 3, 3, projection="3d")
Mw = lambda P: np.column_stack([sn * (PIV - P[:, 2]) + cs * P[:, 0], P[:, 1], PIV - (cs * (PIV - P[:, 2]) - sn * P[:, 0])])
cub(a, -48, 48, -T, T, -25, 60, "burlywood", 0.3, Mw)
cub(a, -48, 48, 30, 30 + 2 * T, -60 + s, 60 + s, "khaki", 0.3, Mw)
for xl in (27, -27):
    ang = np.linspace(0, 2 * np.pi, 40)
    P = Mw(np.column_stack([xl + 10 * np.cos(ang), 1.075 + 10 + 10 * np.sin(ang), np.zeros_like(ang)])); a.plot(*P.T, color="peru", lw=2)
    P = Mw(np.column_stack([xl + 10 * np.cos(ang), 21.555 + 10 * np.sin(ang), np.full_like(ang, 25 + s)])); a.plot(*P.T, color="darkorange", lw=2)
    cub(a, xl - 8, xl + 8, 30 + 2 * T, 34 + 2 * T, c["Z_MAG"] + s - 8, c["Z_MAG"] + s + 8, "dimgray", 0.95, Mw)
    ball(a, Mw(np.array([[xl, 30 - R, c["Z_MAG"] + s]], float))[0])
gx = 200
cub(a, gx - 10, gx + 10, -80, 16, -61, -57, "silver", 0.5)
for k in range(1, 5):
    ball(a, (gx, 20.5 - 2 * R * k, -57 + R), "lightsteelblue", 0.5)
a.set_xlim(120, 300); a.set_ylim(-90, 90); a.set_zlim(-90, 90); a.set_box_aspect((180, 180, 180))
a.view_init(elev=14, azim=-62); a.set_xlabel("x (world)"); a.set_ylabel("y (F -> M)"); a.set_zlabel("z")
a.set_title("3. 3D at the grab (rig at 10 deg): magnets (dark grey) on M's\nlowest ply hold the balls where its bottom rings "
            "would;\nqueue (silver) comes in under F from the front", fontsize=9)
fig.tight_layout()
out = HERE.parent / "views" / "m_magnet_sketch.png"
fig.savefig(out, dpi=95)
print(out)
