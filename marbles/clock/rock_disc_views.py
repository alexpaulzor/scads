#!/usr/bin/env python3
"""Rocking-disc feeder, the model as it stands (rock_disc_kin.py kinematics), drawn from several sides and at several
moments around the grab, swing 360. The ball sits IN the disc's plane in a notch at the rim (the 'seat'); the magnet
is in the disc just above the notch. Front views are in the WORLD (what you'd see standing in front of the clock).
-> views/rock_disc_views.png"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon as MPoly, Rectangle
from shapely.affinity import rotate, translate
from shapely.geometry import Point, box

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rock_disc_kin as K  # noqa: E402

R, T = 9.525, 2.63
c = dict(K.P)
ZA, RM, RD = c["Z_AX"], c["R_M"], 33.0                     # disc axis, magnet radius, disc rim radius
PIV = c["F_BOT"] + c["PEND_L"]
NUB = (0.0, ZA - RM)                                      # the waiting ball (world = lift frame at theta 0)


def disc_shape():
    """disc (rig/disc frame, axis at 0,0, psi 0): rim RD, notch for the ball at (0,-RM) open downward"""
    g = Point(0, 0).buffer(RD, 128)
    g = g.difference(Point(0, -RM).buffer(R + 0.5, 64)).difference(box(-R - 0.5, -RD - 5, R + 0.5, -RM))
    return g.difference(Point(0, 0).buffer(1.7, 16))


def world_disc(row):
    t, th, s, psi, *_ = row
    g = rotate(disc_shape(), math.degrees(psi), origin=(0, 0))      # psi: magnet swings toward +x for psi > 0
    g = translate(g, 0, ZA)
    # rig -> world: rotate about the pivot (0, PIV) by theta (x_w = cos th x + sin th (PIV - z))
    return rotate(g, math.degrees(th), origin=(0, PIV))


def clash_series(d_pin, swing=360):
    cc = dict(c, D_PIN=d_pin)
    _, rows = K.run(cc, swing)
    ball = Point(*NUB).buffer(R, 64)
    k0 = len(rows) // 2
    out = []
    for r in rows[k0 - 600:k0 + 1]:
        out.append((r[0] - rows[k0][0], world_disc(r).intersection(ball).area))
    return rows, out


fig = plt.figure(figsize=(17, 11))
for j, dp in enumerate((None, 7.0)):
    rows, cl = clash_series(dp)
    k0 = len(rows) // 2
    dt = rows[1][0] - rows[0][0]
    first = next((t for t, a in cl if a > 0.5), None)
    ax = fig.add_subplot(2, 3, 1 + 3 * j)
    ax.add_patch(Circle(NUB, R, fc="lightsteelblue", ec="k", zorder=5))
    ax.text(NUB[0] + 10, NUB[1] - 14, "ball waiting\nat the nub", fontsize=8)
    for k, col in ((-60, "0.75"), (-30, "0.55"), (-12, "tab:orange"), (0, "tab:red")):
        r = rows[k0 + int(round(k / 1000 / dt))]
        g = world_disc(r)
        ax.add_patch(MPoly(np.array(g.exterior.coords), fc="none", ec=col, lw=1.6 if k else 2.4))
        p = r[3]
        mx, mz = r[6], r[7]
        ax.plot(mx, mz + R + 1.5, "s", color=col, ms=6)
        ax.text(mx - 8, mz + RD - RM + 4 + (k / 6), f"{k:+d} ms", fontsize=7, color=col)
    ax.set_aspect("equal"); ax.set_xlim(-90, 60); ax.set_ylim(ZA - 55, ZA + 45); ax.grid(alpha=0.3)
    dlab = f"{K.P['R_M'] * K.P['E'] / (PIV - (ZA - RM)):.1f} (magnet stops dead)" if dp is None else f"{dp:g} (gentler)"
    ax.set_title(f"FRONT, world: pin offset {dlab}\nthe disc arriving (grey -> red = grab)", fontsize=9)
    ax.text(-88, ZA + 38, "rig moving -> (+x)", fontsize=8)
    # clash vs time
    a2 = fig.add_subplot(2, 3, 2 + 3 * j)
    a2.plot([1000 * t for t, a in cl], [a for t, a in cl], "k")
    a2.set_xlabel("ms before the grab"); a2.set_ylabel("disc overlapping the waiting ball (mm^2)")
    a2.set_title(f"notch wall hits the waiting ball from {1000 * first:+.0f} ms" if first else "no clash", fontsize=9)
    a2.grid(alpha=0.3); a2.set_xlim(-120, 0)
    # magnet path near the nub, world, relative to the ball
    a3 = fig.add_subplot(2, 3, 3 + 3 * j)
    pts = rows[k0 - 300:k0 + 300]
    a3.plot([r[6] for r in pts], [r[7] for r in pts], "r-")
    for r in pts[::25]:
        a3.plot(r[6], r[7], "r.", ms=4)
    a3.add_patch(Circle(NUB, R, fc="lightsteelblue", ec="k"))
    a3.plot(*NUB, "k+")
    a3.set_aspect("equal"); a3.set_xlim(-40, 40); a3.set_ylim(NUB[1] - 15, NUB[1] + 45); a3.grid(alpha=0.3)
    a3.set_title("the seat's centre in the world, +-60 ms (dots every 10 ms)", fontsize=9)
fig.suptitle("Rocking disc, swing 360: the seat is a notch in the rim, ball in the disc's plane, magnet just above it.\n"
             "Left: front view in the world as the disc swings in. Middle: how much the notch's LEADING wall would plough "
             "into the waiting ball before the grab. Right: the seat's path past the ball.", fontsize=10)
fig.tight_layout()
out = HERE.parent / "views" / "rock_disc_views.png"
fig.savefig(out, dpi=100)
print(out)
