#!/usr/bin/env python3
"""3D stills of the magnet-on-M feeder layout (m_magnet_parts.py numbers), world frame, around the queue end.
-> views/m_magnet_render.png"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_parts as MP  # noqa: E402

c, d = MP.C, MP.derived()
R, T, E, PIV = MP.R, MP.T, MP.E, MP.PIV
Q = d["Q"]


def W(P, th):
    cs, sn = math.cos(th), math.sin(th)
    P = np.asarray(P, float)
    return np.column_stack([sn * (PIV - P[:, 2]) + cs * P[:, 0], P[:, 1], PIV - (cs * (PIV - P[:, 2]) - sn * P[:, 0])])


def cub(ax, b, col, al, th=None):
    x0, x1, y0, y1, z0, z1 = b
    v = np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float)
    if th is not None:
        v = W(v, th)
    f = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]
    ax.add_collection3d(Poly3DCollection([v[i] for i in f], facecolor=col, edgecolor="k", lw=0.25, alpha=al))


def ball(ax, p, col, al=0.95):
    u, v = np.mgrid[0:2 * np.pi:14j, 0:np.pi:9j]
    ax.plot_surface(p[0] + R * np.cos(u) * np.sin(v), p[1] + R * np.sin(u) * np.sin(v), p[2] + R * np.cos(v),
                    color=col, alpha=al, lw=0)


def draw(ax, thd, carry, title, queue_balls):
    th = math.radians(thd)
    s = -E * math.tan(th)
    for sx in (1, -1):
        cub(ax, (*sorted((sx * 6, sx * 64)), -T, T, -25, 60), "burlywood", 0.25, th)
        cub(ax, (*sorted((sx * 44, sx * 64)), MP.W.F_Y0, MP.W.F_Y0 + 40, -25, 60), "silver", 0.25, th)
        a = np.linspace(0, 2 * np.pi, 40)
        ax.plot(*W(np.column_stack([sx * 27 + 10 * np.sin(a), 1.075 + 10 - 10 * np.cos(a), 0 * a]), th).T, color="peru", lw=1.5)
        ax.plot(*W(np.column_stack([sx * 27 + 10 * np.sin(a), 31.555 - 10 + 10 * np.cos(a), 25 + s + 0 * a]), th).T, color="darkorange", lw=1.5)
        zb = d["Z_BALL"][float(sx * 27)] + s
        cub(ax, (sx * 27 - 16, sx * 27 + 16, 30 + 2 * T, 30 + 2 * T + 5, zb - 6.5, zb + 6.5), "dimgray", 0.95, th)
        if carry.get(sx):
            ball(ax, W([[sx * 27, d["Y_CARRY"], zb]], th)[0], "steelblue")
    cub(ax, (-48, 48, 30, 30 + 2 * T, c["MEXT_Z0"] + s, 60 + s), "khaki", 0.3, th)
    cub(ax, (-10, 10, -10, 30, c["M2040_BOT"] + s, 60 + s), "lightgray", 0.3, th)
    # queue end (fixed)
    for dx in (-c["RAIL_DX"], c["RAIL_DX"]):
        cub(ax, (Q[0] + dx - 1.3, Q[0] + dx + 1.3, Q[1] - c["RAIL_LEN"], Q[1] + 2, d["RAIL_TOP"] - 12, d["RAIL_TOP"]), "silver", 0.8)
    cub(ax, (Q[0] - 3, Q[0] + 3, Q[1] + c["STOP_DY"], Q[1] + c["STOP_DY"] + T, d["RAIL_TOP"] - 12, d["STOP_TOP"]), "sienna", 0.9)
    for k in queue_balls:
        ball(ax, (Q[0], Q[1] - 2 * R * k, Q[2] + 2 * R * k * 0.052), "steelblue" if k == 0 else "lightsteelblue", 0.9 if k == 0 else 0.5)
    ax.set_xlim(Q[0] - 90, Q[0] + 90); ax.set_ylim(-70, 110); ax.set_zlim(-90, 90); ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=16, azim=-58); ax.set_xlabel("x (world)"); ax.set_ylabel("y (F -> M)"); ax.set_zlabel("z")
    ax.set_title(title, fontsize=9)


fig = plt.figure(figsize=(19, 7.5))
draw(fig.add_subplot(1, 3, 1, projection="3d"), 9.0, {}, "out pass, theta 9: +x lane's magnet (dark grey,\n"
     "behind M's plies) reaches the waiting ball: GRAB", (0, 1, 2, 3))
draw(fig.add_subplot(1, 3, 2, projection="3d"), 12.0, {1: True}, "out pass, theta 12 (40-90 ms later): -x lane's\n"
     "magnet passes; the next ball has rolled < 1.4 mm", (1, 2, 3))
draw(fig.add_subplot(1, 3, 3, projection="3d"), 12.0, {1: True, -1: False}, "back pass, theta 12 (0.4-0.7 s later):\n"
     "-x lane grabs the ball that rolled in; +x passes\nwith its ball before the next one arrives", (0, 1, 2))
fig.suptitle("Magnet-on-M feeder layout (world frame, around the queue end at x 194). Tan = F walls, khaki = M walls + "
             "extension, light grey = M 2040 (shortened), silver = F 2040s + queue rails, brown = stop post, "
             "peru/orange = F0 / M rings.", fontsize=9)
fig.tight_layout()
out = HERE.parent / "views" / "m_magnet_render.png"
fig.savefig(out, dpi=95)
print(out)
