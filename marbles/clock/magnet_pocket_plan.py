#!/usr/bin/env python3
"""Plan view (x right, y up = toward M) at the pocket ball's height: the squeeze on the pocket's back wall between
the next queued ball, M's ring wire coming down, the cap and M's plies. Schematic of real numbers. -> views/"""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

R, XC, FF, FM, PIVM, RHO = 9.525, 27.0, 2.63, 30.0, 31.555, 10.0
fig, ax = plt.subplots(figsize=(9, 8.5))
yb = 17.8
ax.add_patch(Rectangle((-5, FF - 5.26), 60, 5.26, fc="burlywood", ec="k", alpha=0.35, ls="--")); ax.text(36, -1.2, "F plies (ABOVE: end at z -25)", fontsize=8)
ax.add_patch(Rectangle((-5, FM), 60, 5.26, fc="khaki", ec="k")); ax.text(40, 32, "M (extension) plies", fontsize=9)
a = [i * 2 * math.pi / 200 for i in range(201)]
ax.plot([XC + RHO * math.cos(t) for t in a], [PIVM - RHO + RHO * math.sin(t) for t in a], color="darkorange", lw=2.5)
ax.plot([XC + (RHO + 1.025) * math.cos(t) for t in a], [PIVM - RHO + (RHO + 1.025) * math.sin(t) for t in a],
        color="darkorange", lw=0.6, ls="--")
ax.text(31, 26.5, "M's ring (seen from above: it comes DOWN\nthrough here, then cups the ball)", fontsize=8,
        color="darkorange")
ax.add_patch(Circle((XC, yb), R, fc="steelblue", ec="k", alpha=0.8)); ax.text(XC - 3, yb - 0.5, "held ball", fontsize=8,
                                                                               color="w")
ax.add_patch(Circle((XC, yb - 2 * R), R, fc="lightsteelblue", ec="k")); ax.text(XC - 4, yb - 2 * R, "next ball\n(queue)",
                                                                                fontsize=8)
ax.add_patch(Rectangle((XC - R - 2 - 2.63, 7.6), 2.63, 15.5 - 7.6, fc="#a3c96f", ec="k"))
ax.add_patch(Rectangle((XC - R - 2, 7.6), 2.0, 15.5 - 7.6, fc="black"))
ax.annotate("back wall + magnet:\nmust reach past the ball's centre\n(y 17.8) to push it straight", (XC - R - 1, 15),
            (-3, 21), fontsize=8, arrowprops=dict(arrowstyle="->"))
ax.add_patch(Rectangle((XC - R - 2.5, 15.6), 3.5, 6, fc="none", ec="crimson", lw=2, ls="--"))
ax.text(1, 12.5, "CONFLICT: the ring wire\npasses through here\n(y 15.6 .. 21.5, x 16..18)", color="crimson", fontsize=8)
ax.add_patch(Rectangle((-10, yb + R + 0.5), 20, 2.63, fc="#b98a4e", ec="k"))
ax.text(-9.5, yb + R + 3.8, "cap (the nub's stop)\nmust stay out of M's plies", fontsize=8)
ax.set_xlim(-12, 50); ax.set_ylim(-6, 38); ax.set_aspect("equal"); ax.grid(alpha=0.3)
ax.set_xlabel("x (mm, lane line at 27)"); ax.set_ylabel("y (mm): F face 2.6, M face 30")
ax.set_title("Pocket at ball height, seen from above (+x lane). The back wall has to cross the ball's centre,\n"
             "and M's ring wire comes down right there. Real numbers, schematic.", fontsize=10)
fig.tight_layout()
out = __import__("pathlib").Path(__file__).resolve().parents[1] / "views" / "magnet_pocket_plan.png"
fig.savefig(out, dpi=100)
print(out)
