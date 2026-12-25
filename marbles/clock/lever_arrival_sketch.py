#!/usr/bin/env python3
"""Why a lever that stays on the -x side can't drop its ball onto a shelf (2026-12-25). Pivot x 30 (SK8 on the 2020's
+x face), R 150. The ball's path meets the wall at the top crossing while still RISING, so any floor under the
resting ball is in the way. Alternative: the arc goes over the top (the ball crosses above the 2020, so it has to ride
outside the 2020's thickness), and the ball comes DOWN onto a shelf on the far side."""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R, XP, RB, XW = 150, 30, 9.525, -22.2
fig, axs = plt.subplots(1, 2, figsize=(12, 6))
for ax, title in zip(axs, ("AS I READ IT: up the -x side. The ball reaches the wall still rising,\nso a floor under it gets hit from below",
                           "OVER THE TOP: the ball crosses above the 2020 (riding outside its thickness)\nand comes down onto a shelf on the far side")):
    ax.add_patch(plt.Rectangle((-10, -200), 20, 420, fc="0.8", ec="k")); ax.text(-9, 200, "2020", fontsize=7)
    ax.add_patch(plt.Rectangle((10, -21), 33.5, 42, fc="#888")); ax.plot(XP, 0, "ko")
    ax.set_title(title, fontsize=8); ax.set_aspect("equal"); ax.set_xlim(-160, 200); ax.set_ylim(-170, 200); ax.grid(alpha=.3)
phi = math.acos((XP - XW) / R)
th = [math.radians(t) for t in range(int(180 + math.degrees(phi)), int(180 - math.degrees(phi)) - 1, -3)]
ax = axs[0]
ax.plot([XP + R * math.cos(t) for t in th], [R * math.sin(t) for t in th], "b-", lw=2)
zc = R * math.sin(math.pi - phi)
ax.add_patch(plt.Circle((XW, zc), RB, fc="#4682b4", alpha=.6))
ax.add_patch(plt.Rectangle((-40, zc - RB - 3), 27.4, 3, fc="m")); ax.text(-75, zc - 25, "floor: the rising\nball hits it", color="m", fontsize=7)
ax.add_patch(plt.Circle((XW, -zc), RB, fc="#4682b4", alpha=.3))
th2 = [math.radians(t) for t in range(225, 40, -3)]
ax = axs[1]
R2 = 110
ax.plot([XP + R2 * math.cos(t) for t in th2], [R2 * math.sin(t) for t in th2], "b-", lw=2)
xe, ze = XP + R2 * math.cos(math.radians(43)), R2 * math.sin(math.radians(43))
ax.add_patch(plt.Circle((xe, ze), RB, fc="#4682b4", alpha=.6))
ax.add_patch(plt.Rectangle((xe - 14, ze - RB - 3), 28, 3, fc="m")); ax.add_patch(plt.Rectangle((xe + RB, ze - RB - 3), 3, 22, fc="m"))
ax.text(xe - 10, ze - 30, "shelf + stop:\nthe ball lands from above", color="m", fontsize=7)
ax.annotate("crosses above the 2020", (0, R2 * 0.92), (-120, 160), fontsize=7, arrowprops=dict(arrowstyle="->"))
fig.tight_layout(); fig.savefig("../views/lever_arrival_sketch.png", dpi=80)
