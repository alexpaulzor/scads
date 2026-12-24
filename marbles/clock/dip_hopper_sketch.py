#!/usr/bin/env python3
"""Concept sketch: a dip hopper ON THE PENDULUM (hung from F), feeding the f77 magnet cups.
Rig frame (wall_test): x across (lanes +-27), y from F's wall (0) to M's wall (30), z up, z 0 = F's lowest ring
= old M section bottom at mid-stroke. M slides s = +-S/2 about mid-stroke."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrowPatch

R = 19.05 / 2
CUP_Z = -16.56                 # cup (ball centre) at mid-stroke
RING_M = 25.0                  # M's lowest ring at mid-stroke
FACE = 30.0 - 2.63             # cup plate face (lane side)
CUP_Y = FACE + 2.13 - R        # ball in the cup (sinks 2.13)
STROKES = {100: "#2ca02c", 122: "#1f77b4", 180: "#d62728"}
ZS = -62.0                     # cradle rest height (ball centre)
fig, axs = plt.subplots(1, 2, figsize=(15, 9), gridspec_kw=dict(width_ratios=[1, 1.25]))

ax = axs[0]
ax.set_title("SIDE (y-z) through a lane, x 27: where M's cup and lowest ring get to")
ax.add_patch(Rectangle((-2.63, -25), 5.26, 140, fc="#f3e6b8", ec="k")); ax.text(0, 112, "F wall", ha="center", fontsize=8)
ax.plot([3.8, 23], [0, 0], color="#555", lw=2.5); ax.text(4, 3, "F ring 0", fontsize=8)
ax.add_patch(Rectangle((FACE, -150), 2.63, 260, fc="#e8d9a8", ec="k", alpha=.6))
ax.add_patch(Rectangle((30, -150), 5.26, 260, fc="#f3e6b8", ec="k", alpha=.6))
ax.text(33, 100, "M wall + cup plate\n(moves)", fontsize=8, rotation=90, va="top")
for S, c in STROKES.items():
    zc = CUP_Z - S / 2
    ax.add_patch(Circle((CUP_Y, zc), R, fill=False, ec=c, lw=1.8))
    zr = RING_M - S / 2
    ax.plot([31.55, 31.55 - 21], [zr, zr], color=c, lw=2, ls="--")
    ax.text(-30, zc, f"S {S}: cup low {zc:.0f}", color=c, fontsize=8, va="center")
    ax.text(-30, zr, f"S {S}: M ring low {zr:.0f}", color=c, fontsize=8, va="center")
# cradle
ax.add_patch(Circle((FACE - R - 0.3, ZS), R, fc="#4682b4", ec="k", alpha=.8))
ax.add_patch(Rectangle((FACE - 2 * R - 3, ZS - R - 3), 2 * R, 3, fc="#a0522d"))
ax.annotate("", (FACE - R, CUP_Z - 90 - R - 1), (FACE - R, ZS - R - 1),
            arrowprops=dict(arrowstyle="->", color="#a0522d", lw=2))
ax.text(FACE - 2 * R - 4, ZS - 25, "cradle: rests at -62,\npushed down by the cup\n(0 to 45 mm),\ncounterweight returns it",
        fontsize=8, ha="right", color="#a0522d")
ax.axhline(-25, color="k", ls=":", lw=.8); ax.text(-30, -23, "F bottom -25", fontsize=7)
ax.set_xlim(-35, 50); ax.set_ylim(-150, 115); ax.set_aspect("equal"); ax.grid(alpha=.3)
ax.set_xlabel("y (F wall 0 -> M wall 30)")

ax = axs[1]
ax.set_title("FRONT (x-z), seen from F's side: cradle per lane on a counterweighted lever hung from F")
ax.add_patch(Rectangle((-10, -150), 20, 150, fc="#ddd", ec="k", hatch="//", alpha=.5))
ax.text(0, -152, "M 2040 sweeps\ndown to -90", ha="center", va="top", fontsize=7)
for sx in (-1, 1):
    ax.add_patch(Rectangle((sx * 54 - 10, -25), 20, 140, fc="#ccc", ec="k"))
    ax.add_patch(Circle((sx * 27, ZS), R, fc="#4682b4", ec="k", alpha=.8))
    # lever: pivot outboard, cradle at the lane, counterweight beyond
    px = sx * 75
    ax.plot([sx * 27, px, sx * 100], [ZS - R - 2, ZS - 20, ZS - 32], color="#a0522d", lw=3)
    ax.add_patch(Circle((px, ZS - 20), 2.5, fc="w", ec="k"))
    ax.add_patch(Rectangle((sx * 100 - 6, ZS - 40), 12, 14, fc="#666"))
    # bin: sloped floor feeding the cradle from outboard
    ax.add_patch(Polygon([(sx * 38, ZS + 4), (sx * 70, ZS + 18), (sx * 70, ZS + 40), (sx * 38, ZS + 26)],
                         closed=True, fc="#f7f0d8", ec="#a0522d"))
    for k in range(2):
        ax.add_patch(Circle((sx * (48 + 19.5 * k), ZS + 14 + 8.5 * k), R, fc="#9ecae1", ec="k"))
    ax.plot([sx * 16, sx * 38], [-36, -36], color="m", lw=3)
for z, t in ((ZS, "cradle rest -62"),):
    ax.axhline(z, color="#a0522d", ls=":", lw=.7)
ax.text(0, -33, "stripper fingers (fixed, on F)", color="m", ha="center", fontsize=8)
ax.text(85, -2, "F 2040", fontsize=8)
ax.set_xlim(-115, 115); ax.set_ylim(-150, 115); ax.set_aspect("equal"); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig("../views/dip_hopper_sketch.png", dpi=95)
