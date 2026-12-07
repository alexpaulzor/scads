#!/usr/bin/env python3
"""Discussion sketch v3 (Alex's layout): U channel on the pendulum, fed from BEHIND (along the pivot axis, -x),
balls roll forward past the inner lane bore to the outer lane bore. Schematic; swing assumed +-3 deg at R 900.
    python3 marbles/clock/transfer_u_sketch.py   # -> marbles/views/transfer_u.png"""
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

T, BALL, R = 2.63, 19.05, 19.05 / 2
AMP = 900 * math.radians(3)                 # ASSUMED
Y_BACK, Y_FL = -10 - T, 20.0                 # rig stack; the fingered flange sits at y 20..22.63
Y_IN = Y_FL + T                              # channel inside face (flange side)
Y_KP = Y_IN + BALL + 1.0                     # keeper inside face (1 mm play)
X_RIG = 50.0                                 # rig outside, x +-50
X_END = -X_RIG - 5                           # entry face (in the swing plane), just behind the rig
X_STOP = 20 + R + 1                          # outer backstop, just past the outer lane

fig, (ax, bx) = plt.subplots(1, 2, figsize=(15, 7), gridspec_kw={"width_ratios": [1.5, 1]})
for s, a in ((0, 1.0), (-AMP, .18), (AMP, .18)):
    ax.add_patch(Rectangle((-X_RIG, Y_BACK + s), 2 * X_RIG, Y_FL - Y_BACK, color="0.45", alpha=a))
    for poly, c in (([(X_END - T, Y_FL + s), (X_STOP + T, Y_FL + s), (X_STOP + T, Y_FL + T + s), (X_END - T, Y_FL + T + s)], "peru"),
                    ([(X_END - T, Y_KP + s), (X_STOP + T, Y_KP + s), (X_STOP + T, Y_KP + T + s), (X_END - T, Y_KP + T + s)], "sienna"),
                    ([(X_STOP, Y_IN + s), (X_STOP + T, Y_IN + s), (X_STOP + T, Y_KP + s), (X_STOP, Y_KP + s)], "sienna"),
                    ([(X_END - T, Y_FL - 15 + s), (X_END, Y_FL - 15 + s), (X_END, Y_KP + T + 15 + s), (X_END - T, Y_KP + T + 15 + s)], "darkred")):
        ax.add_patch(Polygon(poly, color=c, alpha=max(a, .25)))
yc = (Y_IN + Y_KP) / 2
for xb in (-20, 20):
    ax.add_patch(Circle((xb, Y_FL + T / 2 - 4), 4, color="white", ec="k", lw=.6))
for xb in (-20, 20, -20 + BALL + 1, -20 - BALL - 1):
    ax.add_patch(Circle((xb, yc), R, color="lightsteelblue", ec="k", lw=.7))
ax.add_patch(Rectangle((X_END - T - 120, yc - 12), 120 - 3, 24, color="tan", alpha=.7))
for k in range(3):
    ax.add_patch(Circle((X_END - T - 3 - R - k * (BALL + .5), yc), R, color="lightsteelblue", ec="k", lw=.7))
ax.annotate("fixed feed track (from the spiral), ends just behind the entry face;\nnothing fixed is ever inside the rig's x range",
            (X_END - 60, yc - 12), (X_END - 120, Y_BACK - AMP - 25), arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate("entry face, in the swing plane (y-z),\ntabbed into by flange, floor, keeper;\nport in line with the channel",
            (X_END - T / 2, Y_KP + 15), (X_END - 115, Y_KP + 55), arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate("keeper (opposite the flange)", (0, Y_KP + T), (5, Y_KP + 40), arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate("outer backstop", (X_STOP + T, Y_KP), (X_STOP + 15, Y_KP + 22), arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.text(-20, Y_FL - 12, "inner bore", ha="center", fontsize=7); ax.text(20, Y_FL - 12, "outer bore", ha="center", fontsize=7)
ax.annotate("", (30, yc + 16), (-45, yc + 16), arrowprops=dict(arrowstyle="->", color="navy"))
ax.text(-10, yc + 18, "floor slopes down this way", color="navy", fontsize=8)
ax.text(X_RIG + 3, Y_BACK - AMP / 2, f"faded = ends of swing\n(+-{AMP:.1f} assumed)", fontsize=7)
ax.set_aspect("equal"); ax.set_xlim(X_END - 125, 90); ax.set_ylim(Y_BACK - AMP - 35, Y_KP + AMP + 40)
ax.set_xlabel("x = along the pivot axis (behind <- -> forward)"); ax.set_ylabel("y = swing")
ax.set_title("Plan, looking down, pendulum at bottom centre (schematic)")

# section across the channel at a bore (looking along x)
bx.add_patch(Rectangle((Y_BACK, 10), Y_FL - Y_BACK, 70, color="0.6")); bx.text(Y_BACK + 1, 75, "rig", fontsize=8)
bx.add_patch(Rectangle((Y_FL, 10), T, 70, color="peru")); bx.text(Y_FL - 3, 82, "fingered flange", fontsize=7, ha="right")
bx.add_patch(Circle((Y_FL + T / 2, 45), 10.6, color="white", ec="k", lw=.6, zorder=0))
bx.add_patch(Rectangle((Y_KP, 10), T, 70, color="sienna")); bx.text(Y_KP + T + 1, 82, "keeper", fontsize=7)
tilt = math.radians(5)
fl = [(Y_IN, 45 - R - 0.2), (Y_KP, 45 - R - 0.2 + math.tan(tilt) * (Y_KP - Y_IN))]
bx.add_patch(Polygon([fl[0], fl[1], (fl[1][0], fl[1][1] - T), (fl[0][0], fl[0][1] - T)], color="sandybrown"))
bx.text(Y_KP + 5, 30, "floor, tabbed into flange + keeper;\nslight tilt toward the flange so a ball\nfalls into an empty bore, else rolls on", fontsize=7)
bx.add_patch(Circle(((Y_IN + Y_KP) / 2, 45), R, color="lightsteelblue", ec="k"))
bx.set_aspect("equal"); bx.set_xlim(Y_BACK - 5, Y_KP + 60); bx.set_ylim(0, 95)
bx.set_xlabel("y = swing"); bx.set_ylabel("z up"); bx.set_title("Section across the channel at a bore")
out = Path(__file__).resolve().parent.parent / "views" / "transfer_u.png"
fig.tight_layout(); fig.savefig(out, dpi=110)
print(out, f"channel x {X_END:.1f}..{X_STOP:.1f} = {X_STOP - X_END:.1f} long; inside width {Y_KP - Y_IN:.2f}")
