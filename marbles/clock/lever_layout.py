#!/usr/bin/env python3
"""Lever lift layout from the sim (lever_shelf_mj.py): 4 arms, R 150, swing +-83 (window +-78.7..88), shelves 12 below
the strip point, sloped 10 deg toward the picking lever, 3 lip."""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R, XP, XB, RB, DROP = 150, 30, -19.525, 9.525, 12
PHI = math.degrees(math.acos((XP - XB) / R)); ZS = R * math.sin(math.radians(PHI)); P = 2 * ZS - DROP
fig, ax = plt.subplots(figsize=(7, 11))
ax.add_patch(plt.Rectangle((-10, -200), 20, 4 * P + 250, fc="0.8", ec="k")); ax.text(-9, 4 * P + 30, "F", fontsize=9)
for k in range(4):
    z = k * P; c = "#c0392b" if k % 2 == 0 else "#2471a3"
    ax.add_patch(plt.Rectangle((10, z - 21), 33.5, 42, fc="#888")); ax.plot(XP, z, "ko")
    th = [math.radians(t) for t in range(int(180 - 83), int(180 + 83) + 1, 2)]
    ax.plot([XP + R * math.cos(t) for t in th], [z + R * math.sin(t) for t in th], color=c, ls=":", lw=1)
    th = [math.radians(t) for t in range(int(180 - PHI), int(180 + PHI) + 1, 2)]
    ax.plot([XP + R * math.cos(t) for t in th], [z + R * math.sin(t) for t in th], color=c, lw=2.5)
    ax.plot([XP, XP + 200 * math.cos(math.radians(180 + 30))], [z, z + 200 * math.sin(math.radians(180 + 30))], color=c, lw=5, alpha=.35)
    ax.text(XP + 50, z - 5, f"arm {k + 1} ({'y-' if k % 2 == 0 else 'y+'} side)", fontsize=7, color=c)
    zc = z + ZS - DROP
    ax.add_patch(plt.Rectangle((-34, zc - RB - 3), 24, 3, fc="m")); ax.add_patch(plt.Rectangle((-36.6, zc - RB - 3), 2.6, 6, fc="m"))
    ax.add_patch(plt.Circle((XB, zc), RB, fc="#4682b4", alpha=.7))
ax.add_patch(plt.Rectangle((-80, -R - 30), 80, 25, fc="#e9c46a", alpha=.6)); ax.text(-78, -R - 22, "hopper", fontsize=7)
ax.set_title(f"lever lift: 4 arms, pitch {P:.0f} (lift {4 * P:.0f}), R {R} pivot to cup, swing +-83 (sim window +-78.7..88)\n"
             "solid = ball path (stays on F's -x side); dotted = magnet overshoot past F; magenta = shelf (12 drop, 3 lip, 10 deg toward the next arm)",
             fontsize=7)
ax.set_aspect("equal"); ax.set_xlim(-200, 260); ax.set_ylim(-220, 4 * P + 60); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig("../views/lever_layout.png", dpi=80)
print(f"pitch {P:.1f}, 4 arms {4 * P:.0f}")
