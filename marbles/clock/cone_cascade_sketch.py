#!/usr/bin/env python3
"""Cascade of the ceiling-light cones (137 top / 56 bottom hole / 79 tall), concept sketch, no G-code.
Each cone's bottom hole is PLUGGED (ply3 disc) and the ball leaves through a SIDE GATE cut in the wall at the bottom,
tangent to its orbit, onto a short chute that enters the next cone TANGENTIALLY just under its rim. The ball keeps its
speed from cone to cone (no catcher), so each stage costs about the cone's height + the chute's small drop.
    python3 marbles/clock/cone_cascade_sketch.py     # views/cone_cascade_sketch.png
"""
import math
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

R_TOP, R_BOT, H, BALL = 137 / 2, 56 / 2, 79.0, 19.05
CHUTE_DROP = 12.0          # chute fall from a gate to the next cone's entry (assumed: just enough to keep rolling)
STEP_X = 150.0             # cone centres apart (side by side, alternating)


def cone_side(ax, x0, z0, gate_side):
    ax.plot([x0 - R_TOP, x0 - R_BOT, x0 + R_BOT, x0 + R_TOP], [z0, z0 - H, z0 - H, z0], color="0.2", lw=2)
    ax.plot([x0 - R_BOT, x0 + R_BOT], [z0 - H - 1.5] * 2, color="peru", lw=4)                 # plug
    gx = x0 + gate_side * (R_BOT + 3)
    ax.add_patch(plt.Rectangle((gx - 4, z0 - H), 8, BALL + 3, fc="w", ec="r", lw=1.2))          # side gate
    return gx, z0 - H


fig, (a1, a2) = plt.subplots(1, 2, figsize=(16, 7.5))
z = 0.0
pts = []
for k in range(4):
    x = k * STEP_X
    side = 1
    gx, gz = cone_side(a1, x, z, side)
    if k:
        a1.annotate("", (x - R_TOP + 8, z - 6), (pts[-1][0], pts[-1][1] + 6), arrowprops=dict(arrowstyle="->", color="steelblue", lw=1.5))
    pts.append((gx, gz))
    a1.add_patch(plt.Circle((x - R_TOP + 14, z - 12), BALL / 2, fc="steelblue", alpha=.4))
    z = gz + BALL / 2 - CHUTE_DROP - 6
a1.set_aspect("equal"); a1.grid(alpha=.3)
a1.set_title(f"side: each cone's hole plugged (brown), ball leaves by a SIDE GATE at the bottom (red) onto a chute\n"
             f"(blue) into the next cone, tangent, just under the rim. Per stage ~ {H:.0f} cone + ~{CHUTE_DROP:.0f} chute + gate/entry offsets",
             fontsize=9)
# plan of two cones
for k, (cx, cy) in enumerate(((0, 0), (STEP_X, -40))):
    a2.add_patch(plt.Circle((cx, cy), R_TOP, fill=False, lw=2)); a2.add_patch(plt.Circle((cx, cy), R_BOT, fc="burlywood", alpha=.5))
    t = [i / 50 * 2 * math.pi for i in range(51)]
    rr = [R_TOP - 9 - (R_TOP - R_BOT - 6) * i / 50 for i in range(51)]
    a2.plot([cx + r * math.cos(-a * 3 + math.pi) for r, a in zip(rr, t)], [cy + r * math.sin(-a * 3 + math.pi) for r, a in zip(rr, t)],
            ":", color="steelblue")
gate = (R_BOT - 1, 0)
a2.add_patch(plt.Rectangle((gate[0] - 2, -12), 6, 24, fc="w", ec="r"))
a2.annotate("", (STEP_X - R_TOP + 8, -40 + 30), (gate[0] + 6, 5), arrowprops=dict(arrowstyle="->", color="steelblue", lw=2,
            connectionstyle="arc3,rad=-0.2"))
a2.text(20, 30, "gate: tangent to the\nball's bottom orbit", fontsize=8, color="r")
a2.text(STEP_X - 60, 40, "chute enters tangent,\njust under the rim", fontsize=8, color="steelblue")
a2.set_aspect("equal"); a2.set_xlim(-90, STEP_X + 90); a2.set_ylim(-130, 90); a2.grid(alpha=.3)
a2.set_title("plan: orbit spirals in (dotted), exits through the gate on the same turn direction,\nnext cone spins the same way", fontsize=9)
plt.tight_layout()
out = Path(__file__).resolve().parent.parent / "views" / "cone_cascade_sketch.png"
plt.savefig(out, dpi=75); print(out.name)
