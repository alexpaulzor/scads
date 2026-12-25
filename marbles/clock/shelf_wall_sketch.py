#!/usr/bin/env python3
"""End view (looking along x into F) of the lever hand-off: why the shelf's side walls must stay low."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 5))
ax.add_patch(plt.Rectangle((-10, -20), 20, 20, fc="0.7", ec="k")); ax.text(-4, -12, "stub", fontsize=8)
for s, c, nm in ((-1, "r", "delivering"), (1, "b", "picking")):
    ax.add_patch(plt.Rectangle((s * 13.6 - (2.63 * 3 if s > 0 else 0) * 0 - (0 if s > 0 else 7.9), -30), 7.9, 70, fc=c, alpha=.15))
    ax.text(s * 22 - 6, 33, f"{nm} arm's\ncup plate", color=c, fontsize=7)
    ax.add_patch(plt.Circle((s * 6.2, 9.525), 9.525, fc="#4682b4", alpha=.45, ec="k"))
ax.add_patch(plt.Rectangle((-12.63, -20), 2.63, 30, fc="none", ec="m", ls="--", lw=1.5))
ax.add_patch(plt.Rectangle((10, -20), 2.63, 30, fc="none", ec="m", ls="--", lw=1.5))
ax.text(-34, 12, "a tall wall here\nis INSIDE the ball", color="m", fontsize=8)
ax.annotate("", (-15.7, 4), (-10, 4), arrowprops=dict(arrowstyle="<->", color="k")); ax.text(-17, 1, "5.7 overhang", fontsize=7)
ax.set_title("End view, looking into F. Each cup holds its ball beside the arm's plane, so the ball overhangs\n"
             "the shelf edge; only F (back) and a low front lip can be walls. The two cup plates close the sides for the ~0.2 s the ball is there.", fontsize=8)
ax.set_aspect("equal"); ax.set_xlim(-38, 38); ax.set_ylim(-25, 40); ax.set_xlabel("y (mm, along the rods)")
fig.tight_layout(); fig.savefig("../views/shelf_wall_sketch.png", dpi=90)
