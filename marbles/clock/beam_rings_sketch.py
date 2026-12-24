#!/usr/bin/env python3
"""Plan sketch (Alex 2026-12-24): tail rings back on the beams. Each ring hinges on a horizontal axle along y (its
two tails) next to its own beam's lane face; the tails poke into holes in plates owned by the SAME beam.
Rig frame: x across (right lane x 10..44), y from the viewer (F's wall) back to M's wall, z up."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

T = 2.63
fig, ax = plt.subplots(figsize=(11, 8))
ax.set_title("PLAN, right lane: tail rings on the beams, tails into holes in plates on the SAME beam\n"
             "tan = on F (fixed), orange = on M (moves). Holes: black dots.", fontsize=10)
ax.add_patch(Rectangle((-10, -10), 20, 40, fc="#ccc", ec="k")); ax.text(-8, 12, "M 2040", fontsize=9)
ax.add_patch(Rectangle((44, 2.63), 20, 40, fc="#ccc", ec="k")); ax.text(48, 22, "F 2040", fontsize=9)
# F's front wall (trimmed clear of M's front strip), F's strip in its own lane slot (y 32.63)
ax.add_patch(Rectangle((16, -T), 48, 2 * T, fc="#d2b48c", ec="k")); ax.text(50, -6, "F front wall", fontsize=8)
ax.add_patch(Rectangle((38, 32.63 - T / 2), 10, T, fc="#d2b48c", ec="k")); ax.text(36, 36, "F strip in F's slot", fontsize=8)
# M's back wall (trimmed clear of F's strip), M's strip in its own side slot (y 0)
ax.add_patch(Rectangle((-10, 30), 46, 2 * T, fc="#e8913a", ec="k")); ax.text(0, 37, "M back wall", fontsize=8)
ax.add_patch(Rectangle((6, -T / 2), 8, T, fc="#e8913a", ec="k")); ax.text(2, -7, "M strip in M's slot", fontsize=8)
# rings: F ring hinged at x 42.9, reaching -x; M ring hinged at x 11.1, reaching +x; tails along y
for xh, sgn, col, y0, y1, nm in ((42.9, -1, "goldenrod", -T, 32.63, "F ring"), (11.1, 1, "darkorange", 0.0, 30 + 2 * T, "M ring")):
    ax.add_patch(Circle((xh + sgn * 10, 16.3), 10, fill=False, ec=col, lw=2.5))
    ax.plot([xh, xh], [y0, y1], color="k", lw=2.2)
    ax.text(xh + sgn * 10, 16.3, nm, ha="center", fontsize=8)
for x, y in ((42.9, 0), (42.9, 32.63), (11.1, 0), (11.1, 31.3)):
    ax.add_patch(Circle((x, y), 1.1, fc="k"))
ax.add_patch(Circle((32.9, 16.3), 9.525, fill=False, ec="b", ls="--")); ax.text(32.9, 5, "ball on F", color="b", fontsize=7, ha="center")
ax.annotate("crank on the front tail, rests on an M3\nin a slot in F's wall (rest + fold stops,\nadjustable)", (42.9, -T - 1), (48, -14),
            arrowprops=dict(arrowstyle="->"), fontsize=7)
ax.set_xlim(-12, 66); ax.set_ylim(-18, 42); ax.set_aspect("equal"); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig("../views/beam_rings_sketch.png", dpi=95)
