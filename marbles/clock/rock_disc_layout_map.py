#!/usr/bin/env python3
"""Rocking disc: where things can go. Top view (x across, y F -> M) of the lift's bottom with every rig part that
sweeps the region, and the three candidate planes for the disc; side view (y-z) of the same. Lift frame, mm.
-> views/rock_disc_layout_map.png"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

R, T = 9.525, 2.63
out = Path(__file__).resolve().parent.parent / "views" / "rock_disc_layout_map.png"
fig, (a, b) = plt.subplots(1, 2, figsize=(17, 8.5))
# ---- top view
a.add_patch(Rectangle((-10, -10), 20, 40, fc="0.8", ec="k")); a.text(-9, 24, "M 2040\n(must be\nshortened:\nsweeps\ndown 90)", fontsize=7)
a.add_patch(Rectangle((-48, 30), 96, 2 * T, fc="khaki", ec="k")); a.text(-46, 31.2, "M ext plies (lowest M ring)", fontsize=7)
a.add_patch(Rectangle((-48, -T), 96, 2 * T, fc="burlywood", ec="k", alpha=0.5)); a.text(-46, -1.8, "F plies (end at z -25)", fontsize=7)
for sx in (1, -1):
    a.add_patch(Circle((sx * 27, 21.555), 10, fc="none", ec="darkorange", lw=2))
    a.add_patch(Circle((sx * 27, 11.075), 10, fc="none", ec="peru", lw=1.5, ls="--"))
    a.add_patch(Circle((sx * 27, 17.8), R, fc="steelblue", alpha=0.35, ec="k"))
a.text(30, 34.5, "M ring sweep (rises through\nthe delivered ball's spot)", fontsize=7, color="darkorange")
a.text(30, -6.5, "F cup ring (dashed)", fontsize=7, color="peru")
a.add_patch(Circle((0, 14.78), R, fc="lightsteelblue", ec="k")); a.text(-6, 13.5, "nub ball", fontsize=7)
for k in (1, 2):
    a.add_patch(Circle((0, 14.78 - 19.05 * k), R, fc="lightsteelblue", ec="k", alpha=0.5))
a.annotate("old queue direction (-y): runs into B", (0, -30), (-30, -40), fontsize=8, arrowprops=dict(arrowstyle="->"))
bands = [(9.5, 20.0, "tab:red", "A: ball IN the disc plane (notch).\nBlocks the M ring at the lane\n(slab where the hoop must rise)."),
         (0.0, 5.25, "tab:purple", "B (CHOSEN): ball on the disc's F-side face,\nsocket pulls it -y. Clear of every ring\n(M hoop starts at y 10.5). Queue must come\nfrom +y (M side) instead."),
         (24.3, 29.5, "tab:green", "C: ball on the disc's M-side face.\nAlso blocks the M hoop at the lane\n(the hoop's back half is at y 22-32).")]
for y0, y1, col, txt in bands:
    a.add_patch(Rectangle((-40, y0), 80, y1 - y0, fc=col, alpha=0.18, ec=col, ls="--"))
a.text(-75, 9.6, bands[0][3], fontsize=7, color="tab:red")
a.text(-75, -14, bands[1][3], fontsize=7, color="tab:purple")
a.text(-75, 41, bands[2][3], fontsize=7, color="tab:green")
a.set_aspect("equal"); a.set_xlim(-78, 60); a.set_ylim(-50, 52); a.grid(alpha=0.3)
a.set_xlabel("x (across)"); a.set_ylabel("y (F -> M)"); a.set_title("TOP view at the disc's height: what crowds the ball's plane", fontsize=9)
# ---- side view (y-z), x = 0 and x = 27 overlaid
b.add_patch(Rectangle((-T, -25), 2 * T, 80, fc="burlywood", ec="k", alpha=0.5)); b.text(-14, 50, "F plies", fontsize=7)
b.add_patch(Rectangle((30, -40), 2 * T, 95, fc="khaki", ec="k")); b.text(36, -38, "M ext (at mid-stroke;\nmoves +-90 with M)", fontsize=7)
b.add_patch(Rectangle((30, -130), 2 * T, 90, fc="khaki", ec="k", alpha=0.25, ls="--"))
b.add_patch(Rectangle((-10, -20), 40, 75, fc="0.85", ec="k")); b.text(-8, 40, "M 2040 (x 0)", fontsize=7)
b.add_patch(Rectangle((-10, -110), 40, 90, fc="0.85", ec="k", alpha=0.3, ls="--")); b.text(-8, -105, "...reaches z -110 at s -90", fontsize=7)
b.add_patch(Circle((15.3, -87), R, fc="lightsteelblue", ec="k")); b.text(5, -100, "nub ball (x 0)", fontsize=7)
b.add_patch(Circle((17.8, -62), R, fc="steelblue", alpha=0.35, ec="k")); b.text(20, -60, "delivered (x 27)", fontsize=7)
b.plot([11.5, 31.5], [-62 - 9, -62 - 9], color="darkorange", lw=3); b.text(33, -73, "M ring rising (x 27)", fontsize=7, color="darkorange")
b.plot([-5, 30], [-60, -60], "k+", ms=10); b.text(-28, -58, "disc axle z -60", fontsize=7)
b.add_patch(Rectangle((0.5, -97), 5.26, 70, fc="tab:purple", alpha=0.25, ec="tab:purple"))
b.text(0.8, -24, "B disc", color="tab:purple", fontsize=7)
b.add_patch(Rectangle((-T, -90), T, 65, fc="burlywood", ec="k", alpha=0.6)); b.text(-26, -40, "F ext ply\n(axle)", fontsize=7)
b.add_patch(Rectangle((-10, -150), T, 120, fc="0.6", ec="k", alpha=0.5)); b.text(-48, -120, "slot plate on M\n(pin from the disc,\nthrough an arc in F ext)", fontsize=7)
b.annotate("queue from +y (behind, M side)", (24, -87), (25, -118), fontsize=7, arrowprops=dict(arrowstyle="<-"))
b.annotate("low stop, ~45 deg under the equator;\nsocket sits ~2.5 above the ball, so the\nmagnet lifts it up-and-(-y) over the stop", (4, -94), (-48, -140),
           fontsize=7, arrowprops=dict(arrowstyle="->"))
b.annotate("at the lane the M ring lifts the\nball out of the socket (pops it +y\ninto the hoop)", (14, -64), (-48, -10), fontsize=7,
           arrowprops=dict(arrowstyle="->"))
b.set_aspect("equal"); b.set_xlim(-50, 60); b.set_ylim(-155, 60); b.grid(alpha=0.3)
b.set_xlabel("y (F -> M)"); b.set_ylabel("z"); b.set_title("SIDE view (looking along x)", fontsize=9)
fig.suptitle("Rocking disc layout: three places the disc could go, and what each runs into", fontsize=11)
fig.tight_layout(); fig.savefig(out, dpi=100); print(out)
