#!/usr/bin/env python3
"""3D sketch (schematic) of Alex's twisted-rig feeder: lanes one behind the other across the swing (y), F on the -x
side, M on the +x side, a magnet under each lane on an arm from M's bottom, a comb + a channel per lane on F leading
into each lane's entry cup; the fixed queue across the swing under the low point. -> views/twist_feed_3d.png"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

R = 9.5
LANES = (-27.0, 27.0)
out = Path(__file__).resolve().parent.parent / "views" / "twist_feed_3d.png"


def cub(ax, x0, x1, y0, y1, z0, z1, col, a=0.5, M=lambda v: v):
    v = M(np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]))
    f = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]
    ax.add_collection3d(Poly3DCollection([v[i] for i in f], facecolor=col, edgecolor="k", lw=0.3, alpha=a))


def ball(ax, p, col="steelblue", a=0.95):
    u, v = np.mgrid[0:2 * np.pi:14j, 0:np.pi:9j]
    ax.plot_surface(p[0] + R * np.cos(u) * np.sin(v), p[1] + R * np.sin(u) * np.sin(v), p[2] + R * np.cos(v),
                    color=col, alpha=a, lw=0)


def hoop(ax, c, col, M=lambda v: v, lw=2):
    a = np.linspace(0, 2 * math.pi, 50)
    P = M(np.column_stack([c[0] + 10 * np.cos(a), c[1] + 10 * np.sin(a), np.full_like(a, c[2])]))
    ax.plot(P[:, 0], P[:, 1], P[:, 2], color=col, lw=lw)


def draw(ax, th, s, title, queue_dx):
    cs, sn = math.cos(th), math.sin(th)
    M = lambda P: np.column_stack([P[:, 0] * cs - P[:, 2] * sn, P[:, 1], P[:, 0] * sn + P[:, 2] * cs])
    # F wall (x -30..-25) up the lift; M plate (x 25..30) shifted by s; lanes at x 0, y +-27
    cub(ax, -32, -27, -45, 45, 0, 120, "burlywood", 0.35, M)
    cub(ax, 27, 32, -45, 45, 15 + s, 150 + s, "khaki", 0.35, M)
    for ly in LANES:
        hoop(ax, (0, ly, 40), "peru", M)                       # entry cup on F
        hoop(ax, (0, ly, 90), "peru", M, 1)                    # next F cup
        hoop(ax, (0, ly, 25 + s), "darkorange", M)             # M's bottom ring
        # magnet arm down from M's bottom to under the lane, magnet face pointing down
        cub(ax, 22, 27, ly - 3, ly + 3, -8 + s, 15 + s, "khaki", 0.6, M)
        cub(ax, 14, 30, ly - 7, ly + 7, -14 + s, -8 + s, "dimgray", 0.95, M)
        # comb on F (fork straddling the magnet arm), channel from the comb down to the entry cup
        cub(ax, 10, 36, ly - 12, ly - 8, -4, 0, "sienna", 0.9, M)
        cub(ax, 10, 36, ly + 8, ly + 12, -4, 0, "sienna", 0.9, M)
        ch = M(np.array([[30, ly - 10, 2], [30, ly + 10, 2], [-8, ly + 10, 32], [-8, ly - 10, 32]]))
        ax.add_collection3d(Poly3DCollection([ch], facecolor="tan", edgecolor="k", lw=0.4, alpha=0.6))
    # balls
    if queue_dx is not None:                                   # mid-swing: the fixed queue under the magnets
        q = np.array([0.0, 0, 0])
        for k, y in enumerate(np.arange(-27, 110, 19.0)):
            cub(ax, 12, 32, y - 9.5, y + 9.5, -45, -33, "silver", 0.25)
            ball(ax, (22, y, -33 + R), "steelblue" if abs(abs(y) - 27) < 1 else "lightsteelblue",
                 0.95 if abs(abs(y) - 27) < 1 else 0.5)
        ax.text(22, 100, -50, "fixed queue (across the swing)", fontsize=7)
    elif s < 0:                                                # M lowest: balls stripped, rolling to the cups
        for ly in LANES:
            ball(ax, M(np.array([[8, ly, 22 + R]]))[0])
    else:                                                      # M high: balls in M's bottom ring, lifted
        for ly in LANES:
            ball(ax, M(np.array([[0, ly, 25 + s + R - 3]]))[0])
    ax.set_xlim(-70, 70); ax.set_ylim(-70, 110); ax.set_zlim(-60, 150)
    ax.set_box_aspect((140, 180, 210))
    ax.view_init(elev=16, azim=-35)
    ax.set_xlabel("x (swing)"); ax.set_ylabel("y (across)"); ax.set_zlabel("z")
    ax.set_title(title, fontsize=9)


TH = math.asin(300 / 1050)
fig = plt.figure(figsize=(19, 8))
for k, (th, s, t, q) in enumerate((
        (0.0, 0.0, "1. mid-swing: each lane's magnet (under M) skims\nover the fixed queue and snags the ball under it", 0),
        (TH, -40.0, "2. swing end, M LOWEST, rig tilted (M side up):\nM drops past the combs, they strip the balls,\n"
                    "which roll down the channels into the entry cups", None),
        (-TH, 40.0, "3. other end, M highest: on the way up M's bottom\nrings took the balls from the entry cups", None))):
    draw(fig.add_subplot(1, 3, k + 1, projection="3d"), th, s, t, q)
fig.suptitle("Twisted-rig feeder as I understand it (schematic, rig frame; the swing tilt is drawn, its 300 mm sideways "
             "travel is not). Tan = F, khaki = M, dark grey = magnets, brown = combs, tan ramps = channels, "
             "peru = F cups, orange = M's bottom rings.", fontsize=9)
fig.tight_layout()
fig.savefig(out, dpi=95)
print(out)
