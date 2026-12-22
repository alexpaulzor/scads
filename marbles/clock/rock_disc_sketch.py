#!/usr/bin/env python3
"""Concept sketch of the rocking-disc magnet feeder from rock_disc_kin.py: the disc in the lift frame (left) and the
magnet's path in the WORLD for three swings (right). -> views/rock_disc_sketch.png"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rock_disc_kin as K  # noqa: E402

c = dict(K.P)
R = 9.525
fig, (a1, a2) = plt.subplots(1, 2, figsize=(15, 7))
za, rm = c["Z_AX"], c["R_M"]
d, _ = K.run(c, 277)
a1.add_patch(Circle((0, za), rm + 8, fc="burlywood", ec="k", alpha=0.6))
a1.plot([0], [za], "k+", ms=12)
for psi, lab in ((0, "snatch\n(mid-stroke)"), (85, ""), (-85, "")):
    p = math.radians(psi)
    x, z = rm * math.sin(p), za - rm * math.cos(p)
    a1.add_patch(Circle((x, z), 3.5, fc="k"))
    a1.add_patch(Circle((x, z), R, fc="none", ec="steelblue", lw=2))
    if lab:
        a1.text(x + 11, z - 12, lab, fontsize=8)
a1.annotate("", (-rm, za + 2), (0, za - rm - 2), arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=-0.4"))
a1.annotate("", (rm, za + 2), (0, za - rm - 2), arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0.4"))
for s, ls in ((0, "-"), (30, "--"), (-30, "--")):
    a1.plot([d], [za + s], "ro")
a1.plot([d, d], [za - 90, za + 90], "r:", lw=1)
a1.plot([0, d * 6], [za, za], "r-", lw=1)
a1.text(d + 2, za + 35, f"pin on M, {d:.1f} off the disc axis,\nin a radial slot: psi = atan(s / {d:.1f})", fontsize=8,
        color="r")
for sx in (1, -1):
    a1.add_patch(Circle((sx * 27, za + 8.4), 10, fc="none", ec="darkorange", lw=2, ls="--"))
a1.text(14, za + 22, "lane cups (F, fixed)\nat x +-27", fontsize=8, color="darkorange")
a1.add_patch(Circle((0, za - rm), R, fc="lightsteelblue", ec="k", alpha=0.5))
a1.text(-30, za - rm - 20, "nub (fixed to the frame): ball waits against the disc face", fontsize=8)
a1.set_aspect("equal"); a1.set_xlim(-60, 60); a1.set_ylim(za - 60, za + 50); a1.grid(alpha=0.3)
a1.set_title("disc on F (lift frame, seen along y)"); a1.set_xlabel("x"); a1.set_ylabel("z")
for sw, col in ((277, "tab:green"), (360, "tab:blue"), (440, "tab:red")):
    d, rows = K.run(c, sw)
    a2.plot([r[6] for r in rows], [r[7] for r in rows], color=col, label=f"swing {sw}")
    k0 = len(rows) // 2
    for r in rows[::200]:
        a2.plot(r[6], r[7], ".", color=col, ms=4)
a2.plot([0], [za - rm], "ko")
a2.text(3, za - rm - 4, "the magnet stops dead over the nub at mid-stroke,\nwhatever the swing", fontsize=8)
a2.set_title("magnet path in the WORLD, one half swing (dots every 51 ms)")
a2.set_xlabel("x (world)"); a2.set_ylabel("z (world)"); a2.grid(alpha=0.3); a2.legend(fontsize=8)
fig.suptitle("Rocking-disc magnet feeder: kinematics only (no parts, no dynamics yet)", fontsize=11)
fig.tight_layout()
out = HERE.parent / "views" / "rock_disc_sketch.png"
fig.savefig(out, dpi=110)
print(out)
