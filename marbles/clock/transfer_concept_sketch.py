#!/usr/bin/env python3
"""Concept sketch (discussion only, not to scale): spiral exit -> curved queue -> anchor wall on the pendulum.
    python3 marbles/clock/transfer_concept_sketch.py   # -> marbles/views/transfer_concept.png"""
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge, Polygon

R, A, BR = 900.0, math.radians(12), 9.525      # assumed pivot radius / swing; drawn exaggerated below
fig, (ax, bx) = plt.subplots(1, 2, figsize=(15, 7), gridspec_kw={"width_ratios": [1.7, 1]})

# --- elevation in the swing plane (looking along the pivot axis) -------------------------
S = 0.35                                   # draw the arc with a smaller radius so it fits
r = R * S
th = 0.30                                  # pendulum angle in this frame (on its way across)
def p(rad, ang): return (rad * math.sin(ang), -rad * math.cos(ang))
ax.plot(*zip(p(0, 0), p(r + 20, th)), color="0.3", lw=6, solid_capstyle="round")
ax.plot(0, 0, "ko"); ax.text(8, 4, "pivot (top)", fontsize=9)
# fixed queue track: concentric arc, just outside the swing radius
for ang0, ang1, c, lab in ((-2 * A, 2 * A, "tan", "fixed queue track, concentric with the pivot"),):
    a = [ang0 + (ang1 - ang0) * i / 200 for i in range(201)]
    ax.plot([ (r + 12) * math.sin(t) for t in a], [-(r + 12) * math.cos(t) for t in a], color=c, lw=10, alpha=.8, label=lab)
# anchor wall: arc on the pendulum, +-2A around the pendulum, notch (pocket) at its centre
for s0, s1 in ((-2 * A, -0.035), (0.035, 2 * A)):
    a = [th + s0 + (s1 - s0) * i / 100 for i in range(101)]
    ax.plot([(r + 3) * math.sin(t) for t in a], [-(r + 3) * math.cos(t) for t in a], color="steelblue", lw=4,
            label="anchor wall on the pendulum (moves)" if s0 < 0 else None)
ax.add_patch(Circle(p(r + 12, th), 5.5, color="crimson", zorder=5))
ax.annotate("pocket / notch at the fingered intake:\nthe ball in front of it rolls in", p(r + 12, th), (60, -380),
            arrowprops=dict(arrowstyle="->"), fontsize=9)
# balls sit along the queue (they gather round the low middle)
for k in range(-6, 7):
    t = k * 0.07
    if abs(t - th) > 0.05:
        ax.add_patch(Circle(p(r + 12, t), 5.5, color="lightsteelblue", ec="k", lw=.5, zorder=4))
ax.annotate("spiral exit (20 mm ring)\ndrops in at one end", p(r + 12, -0.42), (-330, -230), arrowprops=dict(arrowstyle="->"), fontsize=9)
ax.plot(*zip(p(r + 12, -0.42), (p(r + 12, -0.42)[0], p(r + 12, -0.42)[1] + 60)), "k--", lw=1)
ax.set_aspect("equal"); ax.axis("off"); ax.legend(loc="upper left", fontsize=9)
ax.set_title("A. Swing plane (schematic, not to scale)\nwall must cover the queue at every swing angle: half-length ~ 2 x swing arc")

# --- section across the queue -------------------------------------------------------------
sl = math.radians(6)
def rot(x, y): return (x * math.cos(sl) - y * math.sin(sl), x * math.sin(sl) + y * math.cos(sl))
floor = [rot(-5, -BR), rot(45, -BR), rot(45, -BR - 3), rot(-5, -BR - 3)]
bx.add_patch(Polygon(floor, color="tan"))
c = rot(BR + 2, 0)
bx.add_patch(Circle(c, BR, color="lightsteelblue", ec="k"))
wx = rot(2, 0)[0] - 2
bx.add_patch(Polygon([(wx - 3, -BR - 6), (wx, -BR - 6), (wx, 4), (wx - 3, 4)], color="steelblue"))
bx.text(wx - 26, 7, "anchor wall\n(on pendulum)", fontsize=9)
bx.text(20, -BR - 13, "floor slants ~5 deg toward the wall:\nballs lean on it, nothing rolls out", fontsize=9)
bx.add_patch(Polygon([(wx - 40, -BR - 2), (wx - 3, -BR - 2), (wx - 3, -BR - 5), (wx - 40, -BR - 8)], color="0.75"))
bx.text(wx - 40, -BR - 18, "behind the notch:\npocket floor, lower", fontsize=9)
bx.set_xlim(-50, 50); bx.set_ylim(-35, 25); bx.set_aspect("equal"); bx.axis("off")
bx.set_title("B. Section across the queue\n(one option for 'outward slant')")
out = Path(__file__).resolve().parent.parent / "views" / "transfer_concept.png"
fig.tight_layout(); fig.savefig(out, dpi=110); print(out)
