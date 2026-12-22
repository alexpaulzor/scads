#!/usr/bin/env python3
"""The resolved magnet pocket (D-ring entry), from the real parameters: plan view at the ball's height and a side
section through the nub (x = 0). Lift frame, mm. -> views/magnet_pocket_plan2.png"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import magnet_entry_parts as ME  # noqa: E402
import magnet_entry_sweep as MS  # noqa: E402
import wall_test as W  # noqa: E402

C, R, T, XC, FM = ME.C, W.R, W.T, W.XC, W.FACE["M"]
yb, zb = C["YB"], C["ZB"]
fx, balls = ME.fixed()
fig, (a1, a2) = plt.subplots(1, 2, figsize=(15, 7.5))
# plan
a1.add_patch(Rectangle((-5, FM), 55, 2 * T, fc="khaki", ec="k"))
a1.text(30, FM + 1.5, "M extension plies (sweep past)", fontsize=8)
for fold, ls in ((0, "-"), (72.75, ":")):
    P = MS.dring_pts(1, 0.0, C["D_FLAT"], fold)
    a1.plot(P[:, 0], P[:, 1], color="darkorange", lw=2.5 if fold == 0 else 1.2, ls=ls)
a1.text(31, 27.5, f"M's two lowest rings: D-rings\n(flat {C['D_FLAT']:g} from hoop centre)\ndotted: folded 73 deg",
        fontsize=8, color="darkorange")
a1.add_patch(Circle((XC, yb), R, fc="steelblue", ec="k", alpha=0.85))
a1.text(XC - 4, yb - 0.5, "held ball", fontsize=8, color="w")
a1.add_patch(Circle((XC, balls[1][1]), R, fc="lightsteelblue", ec="k", alpha=0.6))
a1.text(XC - 4, balls[1][1], "next ball\n(drawn in lane)", fontsize=7)
a1.add_patch(Rectangle((XC - R - T, C["WALL_Y0"]), T, C["WALL_Y1"] - C["WALL_Y0"], fc="#a3c96f", ec="k"))
a1.add_patch(Rectangle((XC - R - T - C["MAG_T"], C["WALL_Y0"] + 0.5), C["MAG_T"],
                       C["WALL_Y1"] - C["WALL_Y0"] - 1, fc="black"))
a1.annotate("pocket wall (ply) crosses the ball's centre;\nmagnet BEHIND the ply", (XC - R - T, yb - 2), (-4, 5),
            fontsize=8, arrowprops=dict(arrowstyle="->"))
a1.annotate("D flat 1.5 clear of the wall", (XC - C["D_FLAT"] - 1, 24), (0, 40), fontsize=8, color="darkorange",
            arrowprops=dict(arrowstyle="->", color="darkorange"))
a1.add_patch(Rectangle((-10, C["CAP_Y"]), 20, T, fc="#b98a4e", ec="k"))
a1.text(-9.5, C["CAP_Y"] - 2.5, "cap (at the nub, x 0)", fontsize=8)
a1.set_xlim(-12, 45); a1.set_ylim(-12, 45); a1.set_aspect("equal"); a1.grid(alpha=0.3)
a1.set_xlabel("x (across)"); a1.set_ylabel("y (toward M)"); a1.set_title(f"plan at the ball's height (z {zb:.1f})")
# side section x = 0 (the nub)
a2.add_patch(Rectangle((FM, zb - 100), 2 * T, 160, fc="khaki", ec="k", alpha=0.5))
a2.text(FM + 0.3, zb + 40, "M ext plies\n(full stroke)", fontsize=8, rotation=90)
for q in fx:
    if q.name == "pk3_cap":
        lo, hi = ME.PP.extent3d(q)
        a2.add_patch(Rectangle((lo[1], lo[2]), hi[1] - lo[1], hi[2] - lo[2], fc="#b98a4e", ec="k"))
        a2.text(lo[1] - 8, lo[2] - 4, f"cap: top {hi[2]:.1f}, back y {hi[1]:.1f}", fontsize=8)
sl = math.radians(C["SLOPE"])
yf, top = C["CAP_Y"], zb - math.sqrt(R * R - 3.1 ** 2)
L = 80
a2.add_patch(Polygon([(yf, top), (yf - L * math.cos(sl), top + L * math.sin(sl)),
                      (yf - L * math.cos(sl), top + L * math.sin(sl) - 20), (yf, top - 20)], fc="#b0b0b8", ec="k"))
a2.text(yf - 60, top - 12, "2020 chute (3 deg)", fontsize=8)
for k, b in enumerate(balls[:3]):
    a2.add_patch(Circle((b[1], b[2]), R, fc="steelblue" if k == 0 else "lightsteelblue", ec="k"))
dy = C["CAP_Y"] - yb
a2.annotate(f"cap catches the ball {math.degrees(math.acos(dy / R)):.0f} deg under its equator",
            (C["CAP_Y"], zb - math.sqrt(R * R - dy * dy)), (-30, zb + 20), fontsize=8,
            arrowprops=dict(arrowstyle="->"))
a2.set_xlim(-50, 45); a2.set_ylim(zb - 40, zb + 35); a2.set_aspect("equal"); a2.grid(alpha=0.3)
a2.set_xlabel("y (toward M)"); a2.set_ylabel("z"); a2.set_title("side section at the nub (x 0)")
fig.suptitle("Magnet pocket, D-ring entry: sims lift at swing 277 / 360 / 440 (+63 / +78 / +95); sweep all clear "
             "(tightest 0.50 M ext vs cap)", fontsize=10)
fig.tight_layout()
out = HERE.parent / "views" / "magnet_pocket_plan2.png"
fig.savefig(out, dpi=110)
print(out)
