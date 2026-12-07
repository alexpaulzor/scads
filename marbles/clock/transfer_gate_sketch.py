#!/usr/bin/env python3
"""Discussion sketch: bottom-centre load. Two pendulum-mounted channels (walls tabbed into the entry flange) run
along the swing toward a fixed two-pallet gate per lane, each tripped one way only. Schematic; R / swing assumed.
    python3 marbles/clock/transfer_gate_sketch.py   # -> marbles/views/transfer_gate.png"""
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch

T, BALL = 2.63, 19.05
AMP = 900 * math.radians(3)          # ASSUMED +-3 deg at R 900 -> 47.1 mm each way
Y_BACK, Y_FRONT = -10 - T, 20 + T    # rig stack (F keeper .. M keeper) from pendulum_bottom.py
CLR, CATCH = 10.0, 30.0
Y_GATE = Y_FRONT + AMP + CLR + CATCH / 2
Y_END = Y_FRONT + AMP + CLR + CATCH

fig, (ax, bx) = plt.subplots(1, 2, figsize=(15, 7.5))
# plan (looking down): x across, y = swing
for s, a, lab in ((0, 1, "pendulum at bottom centre"), (-AMP, .15, "at the ends of the swing"), (AMP, .15, None)):
    ax.add_patch(Rectangle((-50, Y_BACK + s), 100, Y_FRONT - Y_BACK, color="0.4", alpha=a, label=lab))
    for xl in (-20, 20):
        ax.add_patch(Rectangle((xl - 12, Y_FRONT + s), 24, Y_END - Y_FRONT, fill=False, ec="saddlebrown", alpha=max(a, .3), lw=1.5))
for xl, d, c in ((-20, "+", "crimson"), (20, "-", "navy")):
    ax.add_patch(Rectangle((xl - 13, Y_GATE - 6), 26, 12, color=c, alpha=.6))
    ax.text(xl, Y_GATE + 9, f"gate {'A' if xl < 0 else 'B'}\ntrips on {d}y pass", ha="center", fontsize=8, color=c)
    ax.add_patch(Circle((xl, Y_GATE + 30), BALL / 2, color="lightsteelblue", ec="k"))
    ax.add_patch(Circle((xl, Y_GATE + 50), BALL / 2, color="lightsteelblue", ec="k"))
ax.plot([-20, -20, 0, 0], [Y_GATE + 60, Y_GATE + 80, Y_GATE + 100, Y_GATE + 130], "k--", lw=1)
ax.plot([20, 20, 0], [Y_GATE + 60, Y_GATE + 80, Y_GATE + 100], "k--", lw=1)
ax.text(3, Y_GATE + 120, "from the spiral (4-wire track),\npassive Y split: each queue fills itself", fontsize=8)
ax.text(-48, Y_FRONT + 4, "channel walls tabbed\ninto the entry flange", fontsize=8, color="saddlebrown")
ax.axhline(Y_FRONT + AMP, color="0.6", lw=.8, ls=":")
ax.text(52, Y_FRONT + AMP, f"rig front face at full swing\n(+{AMP:.1f} assumed)", fontsize=7, va="center")
ax.set_aspect("equal"); ax.set_xlim(-90, 130); ax.set_ylim(Y_BACK - AMP - 10, Y_GATE + 140)
ax.set_xlabel("x across (lanes at +-20)"); ax.set_ylabel("y = swing direction")
ax.legend(loc="lower right", fontsize=8); ax.set_title("Plan, looking down (schematic)")

# side (y-z), one lane, pendulum at bottom centre
ax2 = bx
ax2.add_patch(Rectangle((Y_BACK, 0), Y_FRONT - Y_BACK, 160, color="0.5", alpha=.6)); ax2.text(Y_BACK + 2, 150, "rig", fontsize=8)
ax2.add_patch(Circle((5, 45), BALL / 2, color="white", ec="k")); ax2.text(-8, 22, "entry bore\n(z 45)", fontsize=7)
z0, z1 = 45 - BALL / 2, 45 - BALL / 2 + math.tan(math.radians(8)) * (Y_END - Y_FRONT)
ax2.plot([Y_FRONT, Y_END], [z0, z1], color="saddlebrown", lw=3)
ax2.text((Y_FRONT + Y_END) / 2, z0 - 9, "channel floor, sloped toward the bore\n(on the pendulum, swings with it)", fontsize=7, ha="center")
zg = z1 + BALL + 6
ax2.add_patch(Circle((Y_GATE, zg + BALL / 2), BALL / 2, color="lightsteelblue", ec="k"))
for yy in (Y_GATE + BALL + 1, Y_GATE + 2 * BALL + 2):
    ax2.add_patch(Circle((yy, zg + BALL / 2 + (yy - Y_GATE) * .1), BALL / 2, color="lightsteelblue", ec="k"))
ax2.plot([Y_GATE - 12, Y_GATE + 70], [zg - 1, zg + 6], color="tan", lw=4); ax2.text(Y_GATE + 20, zg - 9, "fixed queue", fontsize=7)
ax2.plot([Y_GATE - BALL / 2 - 2] * 2, [zg - 2, zg + 14], color="crimson", lw=3)
ax2.plot([Y_GATE + BALL / 2 + 1.5] * 2, [zg + 25, zg + 12], color="crimson", lw=3)
ax2.plot([Y_GATE - BALL / 2 - 2, Y_GATE + BALL / 2 + 1.5], [zg + 6, zg + 18], color="crimson", lw=1.5, ls="--")
ax2.text(Y_GATE - 40, zg + 32, "two-pallet rocker: front pallet holds ball 1,\ntipped -> front drops, back pallet stops ball 2", fontsize=7, color="crimson")
ax2.add_artist(FancyArrowPatch((Y_GATE, zg), (Y_GATE - 4, z1 + BALL / 2 + 2), arrowstyle="->", mutation_scale=12))
ax2.set_aspect("equal"); ax2.set_xlim(Y_BACK - 5, Y_END + 80); ax2.set_ylim(0, 160)
ax2.set_xlabel("y = swing"); ax2.set_ylabel("z up"); ax2.set_title("Side, one lane, at bottom centre (schematic)")
out = Path(__file__).resolve().parent.parent / "views" / "transfer_gate.png"
fig.tight_layout(); fig.savefig(out, dpi=110)
print(out, f"AMP {AMP:.1f} Y_GATE {Y_GATE:.1f} Y_END {Y_END:.1f} channel length {Y_END - Y_FRONT:.1f}")
