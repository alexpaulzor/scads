#!/usr/bin/env python3
"""Alex's revised idea (2026-12-22), SCHEMATIC: rig twisted ~21 deg so the lanes' paths are one ball apart across the
swing; on F under each lane path a ply3 barrier with a magnet above it on a lever; the passing magnet lifts the
queue's ball against the barrier's underside at mid-swing; near M's lowest, M pulls the lever, the magnet lifts away,
the ball drops onto a fork (its tines straddle the queue's narrow end at the grab) and rolls down a chute into the
lane's entry cup; M's bottom ring lifts it as usual. -> views/twist_lever_sketch.png + twist_lever_3d.png"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

R = 9.525
TW = math.degrees(math.asin(2 * R / 54.0))               # twist so the lane paths are one ball apart
V = Path(__file__).resolve().parent.parent / "views"

# ------------------------------------------------------------------ 2D sketch
fig = plt.figure(figsize=(18, 11))
a = fig.add_subplot(2, 3, 1)
t = math.radians(TW)
lanes = [(-27 * math.cos(t), -27 * math.sin(t)), (27 * math.cos(t), 27 * math.sin(t))]
a.add_patch(Polygon([(x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t))
                     for x, y in ((-45, -25), (45, -25), (45, 25), (-45, 25))], fc="none", ec="0.6", ls="--"))
for (lx, ly), nm in zip(lanes, "AB"):
    a.add_patch(Circle((lx, ly), 10, fc="none", ec="darkorange", lw=2))
    a.add_patch(Rectangle((-150, ly - R), 300, 2 * R, fc="darkorange", alpha=0.07))
    a.text(-148, ly + 1, f"lane {nm}'s path", fontsize=7, color="darkorange")
for ly in (lanes[0][1], lanes[1][1]):
    a.add_patch(Circle((0, ly), R, fc="steelblue", ec="k"))
for k in range(1, 4):
    a.add_patch(Circle((0, lanes[1][1] + 2 * R * k), R, fc="lightsteelblue", ec="k"))
a.text(12, 60, "queue (fixed), across the swing", fontsize=7)
a.annotate("", (100, -60), (-100, -60), arrowprops=dict(arrowstyle="<->")); a.text(-20, -72, "swing", fontsize=8)
a.text(-60, -95, f"rig twisted {TW:.1f} deg: 54 x sin = 19.05, one ball", fontsize=8)
a.set_aspect("equal"); a.set_xlim(-155, 155); a.set_ylim(-100, 100); a.axis("off")
a.set_title("1. TOP view: a small twist puts the lanes' paths one ball apart", fontsize=10)

# 2. end-on section (looking along the swing) at the grab: fork tines straddle the queue end's two narrow rails
a = fig.add_subplot(2, 3, 2)
a.add_patch(Rectangle((-30, 13.5), 60, 2.63, fc="burlywood", ec="k")); a.text(31, 13.6, "ply3 barrier (F)", fontsize=7)
a.add_patch(Rectangle((-8, 16.5), 16, 6, fc="dimgray", ec="k")); a.text(9, 19, "magnet (on the lever)", fontsize=7)
a.add_patch(Circle((0, 0), R, fc="lightsteelblue", ec="k", ls="--")); a.text(-29, -2, "queue ball\non the rails", fontsize=7)
a.add_patch(Circle((0, 13.5 - R), R, fc="steelblue", ec="k", alpha=0.8)); a.text(-30, 7, "lifted to the\nbarrier", fontsize=7)
for x in (-4, 4):
    a.add_patch(Rectangle((x - 1, -8.6 - 20), 2, 20, fc="silver", ec="k"))
a.text(-6, -34, "queue end: 2 narrow rails 8 apart (fixed)", fontsize=7)
for x in (-9.5, 9.5):
    a.add_patch(Rectangle((x - 1.3, -10), 2.6, 4, fc="tan", ec="k"))
a.text(11, -9, "fork tines (F): pass beside the rails;\nthe released ball drops onto them", fontsize=7)
a.set_aspect("equal"); a.set_xlim(-40, 60); a.set_ylim(-40, 30); a.axis("off")
a.set_title("2. END view at the grab (looking along the swing)", fontsize=10)

# 3. timing
a = fig.add_subplot(2, 3, 3)
tt = np.linspace(0, 1, 201)
a.plot(tt, np.sin(2 * np.pi * tt), "k", label="swing")
a.plot(tt, -0.8 * np.sin(2 * np.pi * tt), "tab:orange", label="M rel. F (s)")
lev = np.clip((0.8 * np.sin(2 * np.pi * tt) - 0.55) / 0.25, 0, 1)
a.fill_between(tt, -1.5, -1.5 + 0.4 * lev, color="dimgray", alpha=0.5, label="magnet lifted (lever)")
for x, s in ((0.0, "GRAB"), (0.25, "M lowest:\nlever lifts magnet,\nball drops + rolls\nto the entry cup"), (0.5, "GRAB\n(pole busy: nothing)"),
             (0.75, "M rising: its ring\nlifts the ball")):
    a.axvline(x, color="0.7", ls=":"); a.text(x + 0.01, 1.05 if x in (0, 0.5) else 0.3, s, fontsize=7)
a.set_ylim(-1.6, 1.6); a.legend(fontsize=7, loc="lower right"); a.set_title("3. one cycle", fontsize=10)

# 4-6. side views (along y) of one lane's bottom, rig tilted with the swing
TH = math.asin(300 / 1050)
for k, (th, s, lift, lab) in enumerate((
        (0.0, 0, 0, "mid-swing: rig passes over the queue,\nthe magnet lifts the ball against the barrier"),
        (TH, -45, 8, "swing end, M LOWEST, F side up: M's tab pulls\nthe lever, the magnet lifts away, the ball drops\n"
                     "onto the fork and rolls down the chute"),
        (-TH, 45, 0, "other end, M high: M's ring took the\nball from the entry cup; lever back"))):
    a = fig.add_subplot(2, 3, 4 + k)
    rot = lambda x, z: (x * math.cos(th) - z * math.sin(th), x * math.sin(th) + z * math.cos(th))
    P = lambda pts: [rot(*p) for p in pts]
    a.add_patch(Polygon(P([(-70, 30), (-55, 30), (-55, 160), (-70, 160)]), fc="burlywood", ec="k", alpha=0.6))
    a.text(*rot(-69, 140), "F", fontsize=10)
    a.add_patch(Polygon(P([(5, 30 + s), (20, 30 + s), (20, 170 + s), (5, 170 + s)]), fc="khaki", ec="k", alpha=0.6))
    a.text(*rot(7, 150 + s), "M", fontsize=10)
    # entry cup (F) at the lane, x 0; M's bottom ring
    a.add_patch(Polygon(P([(-12, 60), (12, 60), (12, 62), (-12, 62)]), fc="peru", ec="k")); a.text(*rot(-12, 64), "entry cup", fontsize=7)
    a.add_patch(Polygon(P([(-12, 48 + s), (12, 48 + s), (12, 50 + s), (-12, 50 + s)]), fc="darkorange", ec="k"))
    # pocket on F, offset toward F (uphill when M is lowest): barrier, magnet on a lever, fork + chute to the cup
    bx = -45
    a.add_patch(Polygon(P([(bx - 14, 30), (bx + 14, 30), (bx + 14, 32.6), (bx - 14, 32.6)]), fc="burlywood", ec="k"))
    a.add_patch(Polygon(P([(bx - 8, 33 + lift), (bx + 8, 33 + lift), (bx + 8, 39 + lift), (bx - 8, 39 + lift)]), fc="dimgray", ec="k"))
    piv = (bx + 35, 42)
    a.plot(*zip(rot(bx, 39 + lift), rot(*piv)), color="k", lw=2)
    a.plot(*zip(rot(*piv), rot(piv[0] + 25, piv[1] - lift * 1.5)), color="k", lw=2)
    a.plot(*rot(*piv), "ko")
    a.text(*rot(bx - 10, 46), "lever (F) + magnet", fontsize=7)
    a.add_patch(Polygon(P([(piv[0] + 22, 40 + s), (piv[0] + 30, 40 + s), (piv[0] + 30, 30 + s), (piv[0] + 22, 30 + s)]), fc="khaki", ec="k"))
    a.text(*rot(piv[0] + 31, 32 + s), "tab on M", fontsize=7)
    a.add_patch(Polygon(P([(bx - 14, 30 - 2 * R - 2), (-10, 58), (-10, 61), (bx - 14, 30 - 2 * R + 1)]), fc="tan", ec="k", alpha=0.8))
    a.text(*rot(bx - 10, 30 - 2 * R - 9), "fork + chute (F)", fontsize=7)
    if k == 0:
        a.add_patch(Circle(rot(bx, 30 - R), R, fc="steelblue", ec="k"))
        a.add_patch(Rectangle((bx - 25, -2 * R - 14), 50, 12, fc="silver", ec="k")); a.text(bx - 25, -2 * R - 24, "queue end (fixed)", fontsize=7)
    elif k == 1:
        a.add_patch(Circle(rot(-25, 46 + R), R, fc="steelblue", ec="k"))
        a.annotate("", rot(-14, 55), rot(bx, 18), arrowprops=dict(arrowstyle="->", color="steelblue", lw=2))
    else:
        a.add_patch(Circle(rot(0, 50 + s + R), R, fc="steelblue", ec="k"))
    a.set_aspect("equal"); a.set_xlim(-130, 90); a.set_ylim(-60, 200); a.axis("off")
    a.set_title(lab, fontsize=8)
fig.suptitle("Twisted rig + lever-released magnets on F (schematic, as I understand it)", fontsize=11)
fig.tight_layout(); fig.savefig(V / "twist_lever_sketch.png", dpi=95)


# ------------------------------------------------------------------ 3D
def cub(ax, x0, x1, y0, y1, z0, z1, col, a=0.5, M=lambda v: v):
    v = M(np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float))
    f = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]
    ax.add_collection3d(Poly3DCollection([v[i] for i in f], facecolor=col, edgecolor="k", lw=0.3, alpha=a))


def ball(ax, p, col="steelblue", a=0.95):
    u, v = np.mgrid[0:2 * np.pi:14j, 0:np.pi:9j]
    ax.plot_surface(p[0] + R * np.cos(u) * np.sin(v), p[1] + R * np.sin(u) * np.sin(v), p[2] + R * np.cos(v), color=col, alpha=a, lw=0)


def draw3(ax, th, s, lift, title, grab):
    tw = math.radians(TW)
    cs, sn = math.cos(th), math.sin(th)

    def M(P):                                              # rig frame -> twist about z -> swing tilt about y
        x = P[:, 0] * math.cos(tw) - P[:, 1] * math.sin(tw)
        y = P[:, 0] * math.sin(tw) + P[:, 1] * math.cos(tw)
        z = P[:, 2]
        return np.column_stack([x * cs - z * sn, y, x * sn + z * cs])
    # rig frame here: lanes along local x at +-27 (as now), F at local y < 0, M at local y > 0
    cub(ax, -45, 45, -22, -18, 30, 150, "burlywood", 0.25, M)
    cub(ax, -45, 45, 18, 22, 30 + s, 170 + s, "khaki", 0.25, M)
    for lx in (-27, 27):
        a = np.linspace(0, 2 * np.pi, 40)
        P = M(np.column_stack([lx + 10 * np.cos(a), 10 * np.sin(a), np.full_like(a, 60)])); ax.plot(*P.T, color="peru", lw=2)
        P = M(np.column_stack([lx + 10 * np.cos(a), 10 * np.sin(a), np.full_like(a, 48 + s)])); ax.plot(*P.T, color="darkorange", lw=2)
        # pocket under the lane, offset toward F (local -y): barrier, magnet, lever, fork + chute up to the cup
        py = -40
        cub(ax, lx - 14, lx + 14, py - 14, py + 14, 30, 32.6, "burlywood", 0.8, M)
        cub(ax, lx - 8, lx + 8, py - 8, py + 8, 33 + lift, 39 + lift, "dimgray", 0.95, M)
        cub(ax, lx - 2, lx + 2, py, 30, 39 + lift, 41 + lift, "k", 0.9, M)          # lever arm toward M's tab
        cub(ax, lx - 3, lx + 3, 24, 30, 35 + s, 45 + s, "khaki", 0.9, M)               # tab on M
        for dx in (-9.5, 9.5):
            cub(ax, lx + dx - 1.3, lx + dx + 1.3, py - 14, py + 14, 30 - 2 * R - 2, 30 - 2 * R + 1, "tan", 0.9, M)
        ch = M(np.array([[lx - 10, py + 14, 30 - 2 * R], [lx + 10, py + 14, 30 - 2 * R], [lx + 10, -8, 58], [lx - 10, -8, 58]], float))
        ax.add_collection3d(Poly3DCollection([ch], facecolor="tan", edgecolor="k", lw=0.4, alpha=0.6))
        if grab:
            ball(ax, M(np.array([[lx, py, 30 - R]], float))[0])
        elif lift:
            ball(ax, M(np.array([[lx, -18, 50]], float))[0])
        else:
            ball(ax, M(np.array([[lx, 0, 48 + s + R - 2]], float))[0])
    if grab:                                               # fixed queue (world), across the swing, under the pockets
        centres = M(np.array([[lx, -40, 30 - R] for lx in (-27, 27)], float))
        y0 = min(centres[:, 1]); xq = centres[:, 0].mean()
        for k in range(6):
            yy = y0 + 2 * R * k
            for dx in (-4, 4):
                cub(ax, xq - 60 * 0 - 4 + dx - 1, xq - 4 + dx + 1, yy - R, yy + R, 30 - 2 * R - 22, 30 - 2 * R - 1, "silver", 0.3)
            if k >= 2:
                ball(ax, (xq - 4, yy, 30 - R), "lightsteelblue", 0.5)
    ax.set_xlim(-90, 90); ax.set_ylim(-90, 90); ax.set_zlim(-20, 160); ax.set_box_aspect((180, 180, 180))
    ax.view_init(elev=14, azim=-60); ax.set_xlabel("x (swing)"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_title(title, fontsize=9)


fig = plt.figure(figsize=(19, 8))
draw3(fig.add_subplot(1, 3, 1, projection="3d"), 0.0, 0.0, 0, "mid-swing: magnets lift the two queue\nballs up against the barriers", True)
draw3(fig.add_subplot(1, 3, 2, projection="3d"), TH, -45, 8, "M lowest: M's tabs lift the levers, balls drop\nonto the forks and roll to the entry cups", False)
draw3(fig.add_subplot(1, 3, 3, projection="3d"), -TH, 45, 0, "M high: M's bottom rings lifted the balls", False)
fig.suptitle(f"Twisted ({TW:.1f} deg) rig, lever-released magnets on F (schematic). Tan = F, khaki = M, grey = magnets "
             "(black = lever arm), peru = entry cups, orange = M's bottom rings, silver = fixed queue rails.", fontsize=9)
fig.tight_layout(); fig.savefig(V / "twist_lever_3d.png", dpi=95)
print("ok")
