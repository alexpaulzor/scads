#!/usr/bin/env python3
"""Sketch of the offset layout's walls notched for 20 rings (Alex, 2026-12-19): the ring reaches about 1 into the
wall, so only the wall's inner ply is notched; the notch is what the ring sweeps in that ply as it folds (level to
the fold limit), and its bottom edge is where the level ring rests (it can hold the ring level instead of the face
plate's window edge).

    python3 marbles/clock/notch_sketch.py   # -> marbles/views/notch_sketch.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle
from shapely.geometry import MultiPoint, Point
from shapely.ops import unary_union

import ring_test as RT

T = RT.T
OFF = 10 + T                       # M offset (double ply / 2 = T)
W = RT.W
XF = 10 + W                        # F's lane face
Y_F_RING = -10 + OFF + 10          # F's ring slot (y), = OFF
WALL_IN = T                        # the front wall's inner face (y): wall from -T .. T, inner ply 0 .. T
CLR = 0.3
FOLD_MAX = 81.25
OUT = Path(__file__).resolve().parent.parent / "views" / "notch_sketch.png"


def notch(r):
    """the F ring at height r: what it sweeps in the wall's inner ply (x-z), level to FOLD_MAX, plus clearance"""
    pieces = []
    for th in np.arange(0, FOLD_MAX + 0.01, 1.0):
        p = RT.ring_pts("F", XF, r, th, n=720)
        y = p[:, 1] + Y_F_RING
        m = y - RT.RW < WALL_IN + CLR                      # wire within the inner ply (+ clearance)
        if m.any():
            pieces.append(MultiPoint([(x, z) for x, z in p[m][:, [0, 2]]]).buffer(RT.RW + CLR, 16))
    return unary_union(pieces)


def main():
    fig, axs = plt.subplots(1, 2, figsize=(16, 7.2), gridspec_kw={"width_ratios": [1, 1.5]})
    ax = axs[0]
    # top view, near the F ring's front: the double wall and the ring
    ax.add_patch(Rectangle((0, -T), 64, T, fc="#d4a373", ec="k", lw=.6))
    ax.add_patch(Rectangle((0, 0), 64, T, fc="#e9c46a", ec="k", lw=.6))
    ax.text(2, -T / 2, "outer ply (whole)", fontsize=8, va="center")
    ax.text(2, T / 2, "inner ply (notched)", fontsize=8, va="center")
    cx = XF - RT.XP - RT.RHO
    ax.add_patch(Circle((cx, Y_F_RING), RT.RHO + RT.RW, fill=False, ec="goldenrod", lw=2))
    ax.add_patch(Circle((cx, Y_F_RING), RT.RHO - RT.RW, fill=False, ec="goldenrod", lw=1))
    ax.annotate(f"ring reaches y {Y_F_RING - RT.RHO - RT.RW:.2f}: {T - (Y_F_RING - RT.RHO - RT.RW):.2f} into the inner ply",
                (cx, Y_F_RING - RT.RHO - RT.RW), (cx - 18, -12), fontsize=8, arrowprops=dict(arrowstyle="->", lw=.6))
    ax.set_xlim(5, 50)
    ax.set_ylim(-16, 26)
    ax.set_aspect("equal")
    ax.set_title("From above: an F ring and the front wall (double ply)", fontsize=10)
    ax.grid(alpha=.25)
    # elevation of the inner ply, from inside the lane, with the notches
    ax = axs[1]
    rings = [0.0, RT.P, 2 * RT.P]
    L0, L1 = -RT.P / 2, 2.5 * RT.P
    ax.add_patch(Rectangle((0, L0), 64, L1 - L0, fc="#e9c46a", ec="k", lw=.6))
    for r in rings:
        n = notch(r)
        for g in getattr(n, "geoms", [n]):
            ax.fill(*g.exterior.xy, fc="white", ec="k", lw=.7)
        for th, a in ((0, 1.0), (40, .5), (FOLD_MAX, .3)):
            p = RT.ring_pts("F", XF, r, th, n=360)
            y = p[:, 1] + Y_F_RING
            front = y < Y_F_RING
            ax.plot(p[front][:, 0], p[front][:, 2], ".", ms=1.2, color="goldenrod", alpha=a)
        ax.text(XF + 1, r, f"pivot\nz {r:.0f}", fontsize=7, va="center")
    b = notch(0.0).bounds
    ax.annotate("rest edge: the level ring sits on it", (b[0] + 3, b[1]), (b[0] - 22, b[1] - 9), fontsize=8,
                arrowprops=dict(arrowstyle="->", lw=.6))
    ax.text(1, L1 - 5, f"notch = the ring's sweep in this ply, level to {FOLD_MAX} deg (+{CLR} clearance); "
            f"{b[2] - b[0]:.1f} wide x {b[3] - b[1]:.1f} tall", fontsize=8)
    ax.set_xlim(0, 64)
    ax.set_ylim(L0, L1)
    ax.set_aspect("equal")
    ax.set_xlabel("x (across the lane; F's face at the right)")
    ax.set_ylabel("z")
    ax.set_title("The front wall's inner ply, seen from inside the lane (F rings at pitch 50)", fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT, dpi=110)
    print(OUT, [round(v, 1) for v in b])


if __name__ == "__main__":
    main()
