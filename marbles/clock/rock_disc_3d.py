#!/usr/bin/env python3
"""3D sketch of the rocking-disc feeder (layout B) at three moments, from rock_disc_parts.py's numbers. Lift frame
(no swing tilt drawn). -> views/rock_disc_3d.png"""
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
import rock_disc_parts as RP  # noqa: E402

c, d = RP.C, RP.derived()
R, T = RP.R, RP.T


def cuboid(ax, x0, x1, y0, y1, z0, z1, col, a=0.35, M=None):
    v = np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)])
    if M is not None:
        v = M(v)
    f = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]
    ax.add_collection3d(Poly3DCollection([v[i] for i in f], facecolor=col, edgecolor="k", lw=0.3, alpha=a))


def sphere(ax, p, col, a=0.9):
    u, v = np.mgrid[0:2 * np.pi:16j, 0:np.pi:10j]
    ax.plot_surface(p[0] + R * np.cos(u) * np.sin(v), p[1] + R * np.sin(u) * np.sin(v), p[2] + R * np.cos(v),
                    color=col, alpha=a, lw=0)


def hoop(ax, xc, hy, z, sy, col):
    a = np.linspace(0, 2 * math.pi, 60)
    ly = 10 - 10 * np.cos(a)
    ax.plot(xc + 10 * np.sin(a), hy + sy * ly, np.full_like(a, z), color=col, lw=2)


def draw(ax, s, title):
    psi = d["psi"](s)
    cs, sn = math.cos(psi), math.sin(psi)
    turn = lambda P: np.column_stack([P[:, 0] * cs - (P[:, 2] - c["ZA"]) * sn, P[:, 1],
                                      c["ZA"] + P[:, 0] * sn + (P[:, 2] - c["ZA"]) * cs])
    y0, y1 = d["DISC_Y"]
    # disc ply: arm + C around the socket (drawn as a polygon slab)
    th = np.linspace(0, 2 * math.pi, 40)
    ring_o = [(11 * math.cos(t), c["ZA"] - c["R_S"] + 11 * math.sin(t)) for t in np.linspace(0, math.pi, 20)]
    outline = [(-7, c["ZA"] + 11), (7, c["ZA"] + 11), (7, c["ZA"] - c["R_S"] + 8)] + ring_o[::-1][::-1] + [(-7, c["ZA"] - c["R_S"] + 8)]
    outline = [(-9, c["ZA"] + 9), (9, c["ZA"] + 9), (9, c["ZA"] - c["R_S"] + 6), (11, c["ZA"] - c["R_S"]),
               (6, c["ZA"] - c["R_S"]), (0, c["ZA"] - c["R_S"] + 7.5), (-6, c["ZA"] - c["R_S"]), (-11, c["ZA"] - c["R_S"]),
               (-9, c["ZA"] - c["R_S"] + 6)]
    for yy in (y0, y1):
        P = turn(np.array([[x, yy, z] for x, z in outline]))
        ax.add_collection3d(Poly3DCollection([P], facecolor="burlywood", edgecolor="k", lw=0.5, alpha=0.85))
    # magnet (radial, on the disc's back)
    cuboid(ax, -c["MAG_W"] / 2, c["MAG_W"] / 2, *d["MAG_Y"], c["ZA"] - c["R_S"] - c["MAG_L"] / 2,
           c["ZA"] - c["R_S"] + c["MAG_L"] / 2, "dimgray", 0.9, M=turn)
    # pin
    p = turn(np.array([[0, -12.6, c["ZA"] - c["PIN_R"]], [0, y1 + 2, c["ZA"] - c["PIN_R"]]]))
    ax.plot(p[:, 0], p[:, 1], p[:, 2], color="red", lw=3)
    # axle
    ax.plot([0, 0], [-6, y1 + 2], [c["ZA"]] * 2, color="k", lw=3)
    # hanger (F, in front of the F walls)
    cuboid(ax, -40, 40, -2 * T, -T, c["ZA"] + 0, c["F_WALL_BOT"] + 12, "peru", 0.3)
    # F walls (trimmed) + F0 rings
    for sx in (1, -1):
        cuboid(ax, min(sx * 12, sx * 64), max(sx * 12, sx * 64), -T, T, c["F_WALL_BOT"], 25, "tan", 0.12)
        hoop(ax, sx * 27, 1.075, 0.0, +1, "peru")
    # M side: slot plate, M ext plies, entry rings
    cuboid(ax, -16, 16, -12.63, -10, c["ZA"] - 95 + s, c["M2040_BOT"] - 40 + s, "lightgray", 0.12)
    sl = RP.slot_curve()
    ax.plot(sl[:, 0], np.full(len(sl), -12.7), sl[:, 1] + s, color="k", lw=1.5)
    cuboid(ax, -48, 48, 30, 30 + 2 * T, -70 + s, 0 + s, "khaki", 0.1)
    for sx in (1, -1):
        hoop(ax, sx * 27, 31.555, d["RING_E"][sx] + s, -1, "darkorange")
    # fixed: chute (from +y), stop, queue
    nub = d["NUB"]
    cuboid(ax, -10, 10, d["STOP_Y"], 110, nub[2] - 9 - 20, nub[2] - 9, "silver", 0.5)
    cuboid(ax, -8, 8, d["STOP_Y"] - T, d["STOP_Y"], nub[2] - 29, d["STOP_TOP"], "sienna", 0.8)
    for k in range(1, 4):
        sphere(ax, nub + np.array([0, 2 * R * k, 2 * R * k * 0.052]), "lightsteelblue", 0.6)
    # the ball: in the socket (carried) or waiting at the nub
    if abs(s) < 1:
        sphere(ax, nub, "steelblue")
    else:
        sphere(ax, turn(np.array([[0, c["SEAT_Y"], c["ZA"] - c["R_S"]]]))[0], "steelblue")
        sphere(ax, nub, "lightsteelblue", 0.6)
    ax.set_xlim(-50, 50); ax.set_ylim(-20, 80); ax.set_zlim(-90, 10)
    ax.set_box_aspect((100, 100, 100))
    ax.set_xlabel("x"); ax.set_ylabel("y (F->M)"); ax.set_zlabel("z")
    ax.view_init(elev=18, azim=-112)
    ax.set_title(title, fontsize=9)


fig = plt.figure(figsize=(18, 7))
for k, (s, t) in enumerate(((0.0, "mid-stroke: socket hovers over the nub ball\n(magnet lifts it up and toward F)"),
                            (30.0, "M up (s +30): disc swung to +x lane,\nM's +x entry ring (orange) rising to lift it out"),
                            (-30.0, "M down (s -30): next ball to the -x lane,\nM's -x entry ring rising"))):
    draw(fig.add_subplot(1, 3, k + 1, projection="3d"), s, t)
fig.suptitle("Rocking-disc feeder, layout B (sketch, lift frame). Red = M3 pin on the disc, running in the S-slot (black) "
             "of the grey plate on M. Brown = disc ply with the socket; dark grey = magnet behind it; tan = F walls "
             "(trimmed); peru = axle hanger; khaki = M extension. Queue (light blue) comes in from the M side on a 2020.",
             fontsize=9)
fig.tight_layout()
out = HERE.parent / "views" / "rock_disc_3d.png"
fig.savefig(out, dpi=100)
print(out)
