#!/usr/bin/env python3
"""Sketch: a drop-in replacement for M's bottom 200 wall section, 50 longer, the extra hanging below for the magnets.
Lift frame, mid-stroke: x across, y F->M (lane y 2.63..30), z 0 = M's bottom section bottom = F0. Stroke 75 (+-37.5)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import wall_test as w

EXT = 50.0                     # extra length below the old section (parameter)
R = 19.05 / 2
S2 = w.S / 2                   # half stroke
fig, axs = plt.subplots(1, 2, figsize=(13, 7.5), gridspec_kw=dict(width_ratios=[1.5, 1]))
ax = axs[0]
ax.set_title(f"FRONT, looking from behind M (x-z), mid-stroke\nnew section = old 200 + {EXT:.0f} below, top joint unchanged")
for sx in (-1, 1):
    ax.add_patch(Rectangle((sx * 44 - (20 if sx > 0 else 0) + (20 if sx > 0 else 0) - (0 if sx > 0 else 20), -25), 20, 260,
                           fc="#ccc", ec="k", lw=.8))
ax.text(54, -32, "F 2040\nbottom -25", ha="center", va="top", fontsize=8)
ax.add_patch(Rectangle((-10, 0), 20, 240, fc="#ddd", ec="k", lw=.8, hatch="//"))
ax.text(0, 205, "M 2040\n(unchanged)", ha="center", fontsize=8)
ax.add_patch(Rectangle((-48, -EXT), 96, 200 + EXT, fc="#f3e6b8", ec="k", lw=1.2, alpha=.8))
ax.add_patch(Rectangle((-48, 200), 96, 40, fc="#f3e6b8", ec="k", lw=.6, alpha=.4))
ax.text(-47, 230, "next M section", fontsize=7)
for z in w.SEC_RINGS:
    for xc in (-27, 27):
        ax.add_patch(Circle((xc, z), 10, fill=False, ec="#555", lw=1.4))
for z in (50, 150):
    ax.add_patch(Circle((0, z), 2.6, fc="w", ec="r", lw=1.5))
ax.text(4, 150, "M5 (same holes\nas today)", color="r", fontsize=8, va="center")
for xc in (-27, 27):
    ax.add_patch(Rectangle((xc - 15, -EXT + 3), 30, 40, fc="#9ecae1", ec="b", lw=1, alpha=.6))
    ax.add_patch(Circle((xc, 25 + 8.4 - 50), R, fc="#4682b4", ec="k", alpha=.8))
ax.text(0, -EXT - 6, "magnet zone (blue): behind the wall, a pitch below the lowest ring\n"
        "hole pattern + slots TBD from your magnet", ha="center", va="top", fontsize=8, color="b")
ax.axhline(0, color="k", ls=":", lw=.8); ax.text(-75, 1, "old section bottom", fontsize=7)
ax.annotate("", (-60, -EXT), (-60, 0), arrowprops=dict(arrowstyle="<->"))
ax.text(-62, -EXT / 2, f"+{EXT:.0f}", ha="right", va="center")
ax.axvline(42, color="m", ls="--", lw=.8); ax.axvline(-42, color="m", ls="--", lw=.8)
ax.text(42.5, -70, "x 42: past here a magnet\nbehind M hits F's 2040\n(they overlap in y 35-43)", color="m", fontsize=7)
ax.set_xlim(-80, 90); ax.set_ylim(-110, 245); ax.set_aspect("equal"); ax.grid(alpha=.3)

ax = axs[1]
ax.set_title("SIDE (y-z) through a lane, x 27")
ax.add_patch(Rectangle((2.63, -25), 40, 260, fc="#ccc", ec="k", lw=.6, alpha=.5)); ax.text(22, 180, "F 2040\n(at x 44+)", ha="center", fontsize=8)
ax.add_patch(Rectangle((30, -EXT), 5.26, 200 + EXT, fc="#f3e6b8", ec="k"))
ax.text(32.6, 120, "M wall\n2 ply", rotation=90, ha="center", va="center", fontsize=8)
ax.add_patch(Rectangle((-2.63, -25), 5.26, 260, fc="#f3e6b8", ec="k", alpha=.5)); ax.text(0, 230, "F wall", ha="center", fontsize=8)
for z in w.SEC_RINGS:
    ax.plot([30, 30 - 20], [z, z], color="#555", lw=2)
zb = 25 + 8.4 - 50
ax.add_patch(Circle((30 - R, zb), R, fc="#4682b4", ec="k"))
ax.add_patch(Rectangle((35.26, zb - 20), 5, 40, fc="#9ecae1", ec="b"))
ax.text(41, zb, "magnet\n(+ bracket)", fontsize=8, va="center")
ax.annotate("", (30, 70), (35.26, 70), arrowprops=dict(arrowstyle="<->", color="g"))
ax.text(32, 75, "2 ply = gap", color="g", fontsize=7, ha="center")
ax.axhspan(-25 - S2 * 0, -25, color="none")
ax.text(-20, -100, f"M travels +-{S2:.1f} about this (stroke {w.S:.0f})", fontsize=8)
ax.set_xlim(-25, 60); ax.set_ylim(-110, 245); ax.set_aspect("equal"); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig("../views/m_magsec_sketch.png", dpi=90)
