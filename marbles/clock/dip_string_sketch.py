#!/usr/bin/env python3
"""Concept sketch (Alex 2026-12-24): magnet poles stacked vertically in the lane, dip into a pit hung from F with a
slot in its floor. Down stroke: balls on the face hit the floor and get shoved up into the cup. Up stroke: a fixed
stripper under F's ring 0 knocks off everything not seated in the cup. Rig frame as wall_test (z 0 = F ring 0)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

R = 19.05 / 2
CUP_Z, RING_M = -16.56, 25.0
FACE = 30.0 - 2.63                       # cup plate face
CUP_D = 13.1                             # cup through the plate, ball seats on the inner ply
CUP_Y = 30.0 - R                         # seated ball centre
FLAT_Y = FACE - R                        # a ball on the flat face
POLE_DZ = 22.0                           # lower pole below the cup (HDD magnet halves, ~22 apart: estimate)
ZF = -75.0                               # pit floor (top)
Y_STRIP = 9.6                            # stripper edge: seated front 10.95, flat front 8.32, M ring tip ~10.5
fig, axs = plt.subplots(1, 3, figsize=(16, 8.5), sharey=True)
for ax, (S, ph, title) in zip(axs, ((120, "top", "1. top of stroke: cup ball over F ring 0\n(lower balls stripped on the way up)"),
                                    (120, "bot", "2. bottom of stroke: face balls hit the floor,\nshoved up into the empty cup"),
                                    (160, "bot", "3. widest stroke this floor allows (160):\nM ring low just over the pile"))):
    s = S / 2 if ph == "top" else -S / 2
    ax.set_title(title, fontsize=10)
    ax.add_patch(Rectangle((-2.63, -25), 5.26, 140, fc="#f3e6b8", ec="k"))
    ax.plot([3.8, 23], [0, 0], color="#555", lw=2.5); ax.text(4, 3, "F ring 0", fontsize=8)
    ax.add_patch(Rectangle((FACE, -200), 2.63, 320, fc="#e8d9a8", ec="k", alpha=.6))
    ax.add_patch(Rectangle((30, -200), 5.26, 320, fc="#f3e6b8", ec="k", alpha=.6))
    for z, c in ((CUP_Z + s, "r"), (CUP_Z - POLE_DZ + s, "b")):
        ax.add_patch(Rectangle((35.3, z - 6), 4, 12, fc=c, alpha=.5))
    ax.text(40, CUP_Z + s, "top pole\n(cup)", fontsize=7, va="center"); ax.text(40, CUP_Z - POLE_DZ + s, "lower\npole", fontsize=7, va="center")
    zr = RING_M + s
    ax.plot([31.55, 31.55 - 21], [zr, zr], color="#555", lw=2, ls="--"); ax.text(12, zr + 2, "M ring", fontsize=7)
    # stripper and pit
    ax.add_patch(Rectangle((-30, -32), 30 + Y_STRIP, 2.63, fc="m"))
    ax.text(-29, -28, f"stripper, edge y {Y_STRIP}", color="m", fontsize=7)
    ax.add_patch(Rectangle((-40, ZF - 2.63), 40 + FACE - 2.5, 2.63, fc="#a0522d"))
    ax.text(-39, ZF - 9, f"pit floor {ZF:.0f}, slot 2.5 off the plate", color="#a0522d", fontsize=7)
    for k in range(3):
        ax.add_patch(Circle((FLAT_Y - 19.2 * k, ZF + R), R, fc="#9ecae1", ec="k"))
    if ph == "top":
        ax.add_patch(Circle((CUP_Y, CUP_Z + s), R, fc="#4682b4", ec="k"))
    else:
        zc = CUP_Z + s
        ax.add_patch(Circle((CUP_Y, max(zc, ZF + R)), R, fc="#4682b4", ec="k"))
        ax.annotate("", (FLAT_Y, ZF + R + 3), (FLAT_Y, ZF + R - 18), arrowprops=dict(arrowstyle="->", lw=1.5))
    ax.axhline(-25, color="k", ls=":", lw=.6)
    ax.set_xlim(-40, 50); ax.set_ylim(-200, 80); ax.set_aspect("equal"); ax.grid(alpha=.3)
    ax.set_xlabel("y: F wall 0 -> M wall 30")
plt.tight_layout(); plt.savefig("../views/dip_string_sketch.png", dpi=95)
