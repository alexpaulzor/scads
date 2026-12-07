#!/usr/bin/env python3
"""Discussion sketch: hang the 1 m lift rig from parallel links (swing-seat style) so it translates without
tilting. Side view in the swing plane, to scale (mm). Frame 48" (1219.2), rig 1000 (silver beams), links 994
(2 s period). Pivot height and attachment height are ASSUMED.
    python3 marbles/clock/parallel_link_sketch.py   # -> marbles/views/parallel_link.png"""
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle

G = 9810.0
T_PER = 2.0
L = G * (T_PER / 2 / math.pi) ** 2         # 994 mm
FRAME = 1219.2
Z_PIV = FRAME - 30.0                         # ASSUMED: pivots 30 below the frame top
A = 60.0                                     # links at y = +-A (front / back), outside the rig in x
ATT = 150.0                                  # ASSUMED: links attach 150 above the rig bottom
RIG, DEPTH = 1000.0, 36.0
SWING = 300.0                                # 600 mm end to end (Alex)
th_max = math.asin(SWING / L)
STROKE = 34.0
LEVER = STROKE / 2 / math.sin(th_max)

fig, ax = plt.subplots(figsize=(9, 11))
ax.plot([-700, 700], [FRAME, FRAME], color="k", lw=3); ax.text(-690, FRAME + 12, 'frame top (48" = 1219.2)', fontsize=8)
ax.plot([-700, 700], [0, 0], color="k", lw=3); ax.text(-690, 12, "frame bottom", fontsize=8)
for th, alpha in ((0, 1.0), (th_max, .25), (-th_max, .25)):
    dy, dz = L * math.sin(th), L * (1 - math.cos(th))
    zb = Z_PIV - L + dz                       # attachment height
    for s in (-A, A):
        ax.plot([s, s + dy], [Z_PIV, zb], color="steelblue", lw=2.5, alpha=alpha)
        ax.add_patch(Circle((s + dy, zb), 6, color="steelblue", alpha=alpha))
    z0 = zb - ATT
    ax.add_patch(Polygon([(dy - DEPTH / 2, z0), (dy + DEPTH / 2, z0), (dy + DEPTH / 2, z0 + RIG), (dy - DEPTH / 2, z0 + RIG)],
                         color="silver", ec="0.3", alpha=alpha))
    ax.plot([dy - A, dy + A], [zb, zb], color="peru", lw=4, alpha=alpha)          # bottom cross plate
    # M lever on the back link: fixed to the link, turns with it relative to the rig
    lx, lz = A + dy + LEVER * math.cos(math.pi - th) * -1, zb + LEVER * math.sin(-th) * -1
    tip = (A + dy - LEVER * math.cos(th), zb - LEVER * math.sin(th) * -1)
    ax.plot([A + dy, tip[0]], [zb, tip[1]], color="crimson", lw=2.5, alpha=alpha)
for s in (-A, A):
    ax.add_patch(Circle((s, Z_PIV), 8, color="k"))
ax.annotate(f"pivots (stubs each side of the rig,\noutside it along the pivot axis)", (A, Z_PIV), (120, Z_PIV - 120),
            arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate(f"links {L:.0f} long (2 s), front and back,\nparallel: the rig never tilts", (A + 150, Z_PIV - 500), (230, Z_PIV - 420),
            arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate("rig 1000 (silver), stands ON the link ends:\nfine, every point moves on the same arc", (DEPTH / 2, Z_PIV - L + 500), (-680, 650),
            arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate(f"M lever {LEVER:.1f} on the back link:\nturns +-{math.degrees(th_max):.2f} vs the rig -> M +-{STROKE / 2:g}", (A - LEVER, Z_PIV - L), (-680, 120),
            arrowprops=dict(arrowstyle="->"), fontsize=8)
rise = L * (1 - math.cos(th_max))
ax.text(250, 1140, f"rises {rise:.1f} at each end", fontsize=8)
ax.set_aspect("equal"); ax.set_xlim(-720, 720); ax.set_ylim(-40, FRAME + 120)
ax.set_xlabel("y = swing (mm)"); ax.set_ylabel("z (mm)")
ax.set_title(f"Parallel-link rig, side view in the swing plane, to scale\nswing +-{SWING:g} -> links +-{math.degrees(th_max):.2f} deg, "
             f"outward pull at the ends {(2 * math.pi / T_PER) ** 2 * SWING / G:.3f} g everywhere")
out = Path(__file__).resolve().parent.parent / "views" / "parallel_link.png"
fig.tight_layout(); fig.savefig(out, dpi=110)
print(out, f"L {L:.1f} th {math.degrees(th_max):.2f} rise {rise:.1f} lever {LEVER:.1f} rig bottom at rest {Z_PIV - L - ATT:.1f} top {Z_PIV - L - ATT + RIG:.1f}")
