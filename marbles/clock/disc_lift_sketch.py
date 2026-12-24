#!/usr/bin/env python3
"""Sketch (Alex 2026-12-24): a lift of magnet discs geared in a vertical stack. Neighbouring discs mesh, so they turn
opposite ways; each carries a ball half a turn up one side and hands it to the disc above, which carries it half a
turn up the other side. One ratchet step per swing = 1/N turn of every disc."""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

D, N, K = 100.0, 4, 4          # pitch diameter, magnets per disc, discs drawn
R = D / 2
rm = R - 12                    # magnet radius (inside the teeth)
fig, ax = plt.subplots(figsize=(7, 10))
ax.add_patch(plt.Rectangle((-10, -R - 30), 20, K * D + 60, fc="0.85", ec="k", zorder=0))
ax.text(12, K * D - 20, "2020 spine\n(axles on it)", fontsize=8)
for k in range(K):
    cz = k * D
    cw = k % 2 == 0
    ax.add_patch(Circle((0, cz), R, fc="#e8c98a", ec="k", alpha=.85, zorder=1))
    ax.add_patch(Circle((0, cz), R + 3, fill=False, ec="#8b5a2b", ls=":", zorder=1))
    for i in range(N):
        a = math.radians(90 + 360 * i / N + 45)
        ax.add_patch(plt.Rectangle((rm * math.cos(a) - 5, cz + rm * math.sin(a) - 3), 10, 6, fc="#555", zorder=2))
    ax.add_patch(FancyArrowPatch((R * 0.55, cz + 0.3 * R), (R * 0.55, cz - 0.3 * R) if cw else (R * 0.55, cz + 0.3 * R),
                                 connectionstyle="arc3,rad=-0.6" if cw else "arc3,rad=0.6", arrowstyle="->", lw=1.2, zorder=3))
    ax.text(-R + 5, cz - 5, ("turns CW" if cw else "turns CCW"), fontsize=7, zorder=3)
    side = -1 if cw else 1     # the side whose rim moves up
    th = [math.radians(-90 + side * 0) + side * math.radians(t) * -1 for t in range(0, 181, 10)]
    xs = [side * rm * abs(math.sin(math.radians(t))) for t in range(0, 181, 10)]
    zs = [cz - rm * math.cos(math.radians(t)) for t in range(0, 181, 10)]
    ax.plot(xs, zs, color="b", lw=2.2, zorder=4)
    ax.add_patch(Circle((side * rm, cz), 9.525, fc="#4682b4", ec="k", zorder=5))
for k in range(K - 1):
    ax.add_patch(Circle((0, k * D + R), 4, fc="m", zorder=6))
ax.text(14, R + 2, "hand-off (mesh point):\nstripper finger here", color="m", fontsize=7)
ax.text(-70, -R - 22, "pickup: bottom disc's magnet\nsweeps the queue", fontsize=7, color="b")
ax.add_patch(plt.Polygon([(-25, -R - 8), (25, -R - 8), (0, -R + 2)], fc="#a0522d"))
ax.text(28, -R - 10, "ratchet pawl from the pendulum:\n1/N turn per swing", fontsize=7)
ax.set_xlim(-90, 110); ax.set_ylim(-R - 40, K * D - 20); ax.set_aspect("equal"); ax.axis("off")
ax.set_title(f"Magnet-disc lift (sketch): discs {D:.0f} pitch, {N} magnets each, geared in a stack\n"
             "ball (blue) rides half a turn up one side, then the next disc's half turn up the other side", fontsize=9)
plt.tight_layout(); plt.savefig("../views/disc_lift_sketch.png", dpi=95)
