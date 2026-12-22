#!/usr/bin/env python3
"""Concept sketch (schematic, mm, not simulated): magnet pockets on F below its lowest ring pick the waiting ball off
a fixed nub as the rig sweeps past; M's lowest ring folds over the held ball at the bottom of its stroke, flops level
under it, and lifts it off the magnet into the lift.  -> views/magnet_entry_sketch.png"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon

R, XC = 9.525, 27.0
ZP = -20.0                 # pocket ball centre (F's lowest ring at 0); lower is fine if F walls are extended
fig, ax = plt.subplots(1, 4, figsize=(20, 8), gridspec_kw=dict(width_ratios=[1.5, 1, 1, 1]))

# ---- A: front view (looking along y) as the +x pass crosses the middle
a = ax[0]
off = -27.0                                    # rig displaced so its +x pocket is at the nub (x = 0)
for k, z in enumerate((0, 50)):
    for sx in (-1, 1):
        a.plot([off + sx * XC - 10, off + sx * XC + 10], [z, z], color="goldenrod", lw=3)
for k, z in enumerate((25, 75)):
    for sx in (-1, 1):
        a.plot([off + sx * XC - 10, off + sx * XC + 10], [z, z], color="darkorange", lw=3)
a.add_patch(Rectangle((off - 10, 5), 20, 110, fc="0.6", ec="k"))
a.text(off, 60, "M 2040\n(shortened:\nends above\nthe pockets)", ha="center", fontsize=8)
a.add_patch(Rectangle((off + 44, -60), 20, 175, fc="0.75", ec="k")); a.add_patch(Rectangle((off - 64, -60), 20, 175, fc="0.75", ec="k"))
a.text(off + 54, -66, "F 2040", ha="center", fontsize=8); a.text(off - 54, -66, "F 2040", ha="center", fontsize=8)
for sx in (-1, 1):
    px = off + sx * XC
    wall = px - sx * (R + 1.5)                 # back wall on the trailing side of each pocket
    a.add_patch(Rectangle((wall - 1.3, ZP - R - 3), 2.6, 2 * R + 4, fc="burlywood", ec="k"))
    a.add_patch(Rectangle((px - R - 2, ZP - R - 4), 2 * R + 4, 2.6, fc="burlywood", ec="k"))
    a.text(px, ZP - R - 10, ("+x" if sx > 0 else "-x") + " pocket\n(open " + ("+x" if sx > 0 else "-x") + " side)",
           ha="center", fontsize=8)
a.add_patch(Circle((off + XC, ZP), R, fc="steelblue", ec="k"))
a.annotate("grabbed: back wall pushes,\nmagnet (behind, on F) holds", (off + XC, ZP), (off + XC + 20, ZP + 40),
           fontsize=8, arrowprops=dict(arrowstyle="->"))
a.add_patch(Rectangle((-3, ZP - R - 30), 6, 30 - 2, fc="0.35", ec="k"))
a.text(0, ZP - R - 36, "fixed nub (queue comes in along y,\nlike the wire-T's 2020)", ha="center", fontsize=8)
a.annotate("", (off + 30, 100), (off - 10, 100), arrowprops=dict(arrowstyle="->", lw=2, color="crimson"))
a.text(off + 10, 104, "rig moving +x", color="crimson", ha="center", fontsize=9)
a.set_title("A. FRONT (along y), +x pass crossing the middle: the leading pocket scoops the ball;\n"
            "M is mid-stroke, its rings 25 over F's (gold: F rings, orange: M rings)", fontsize=9)
a.set_xlim(-105, 55); a.set_ylim(-75, 120); a.set_aspect("equal"); a.grid(alpha=0.3)


# ---- B-D: side views (y-z) at the +x lane line: F wall left, M wall right
def side(a, zring, fold, title, ball_on="pocket"):
    a.add_patch(Rectangle((-2.6, -60), 5.2, 180, fc="burlywood", ec="k")); a.text(0, 112, "F", ha="center")
    a.add_patch(Rectangle((34, -60), 5.2, 180, fc="burlywood", ec="k")); a.text(36.6, 112, "M", ha="center")
    for z in (0, 50):                                       # F rings: hinged at F, reaching into the lane
        a.plot([3.6, 23.6], [z, z], color="goldenrod", lw=3)
    a.add_patch(Rectangle((2.6, ZP - 5), 3, 10, fc="black")); a.text(4, ZP + 7, "magnet", fontsize=7)
    a.add_patch(Rectangle((2.6, ZP - R - 4), 22, 2.6, fc="burlywood", ec="k"))   # pocket floor (open where the ring goes)
    import math
    piv = (31.0, zring)                                     # M ring hinged at M, reaching toward F
    ang = math.radians(fold)
    a.plot([piv[0], piv[0] - 20 * math.cos(ang)], [piv[1], piv[1] + 20 * math.sin(ang)], color="darkorange", lw=3)
    bz = ZP if ball_on == "pocket" else zring + 8.5
    by = 14.8 if ball_on == "pocket" else 17.8
    a.add_patch(Circle((by, bz), R, fc="steelblue", ec="k"))
    a.set_title(title, fontsize=9); a.set_xlim(-10, 45); a.set_ylim(-75, 120); a.set_aspect("equal"); a.grid(alpha=0.3)


side(ax[1], ZP + 12, 60, "B. SIDE, M coming DOWN at the swing's end:\nits lowest ring meets the held ball and folds up past it")
side(ax[2], ZP - 14, 0, "C. SIDE, bottom of the stroke: the ring has\npassed below and flopped level under the ball")
side(ax[3], 30, 0, "D. SIDE, M going UP: the ring lifts the ball off the\nmagnet, through F's lowest ring (which folds up),\nonto the F ring above", ball_on="ring")
fig.suptitle("Magnet-pocket entry (CONCEPT SKETCH, not simulated): pockets on F below its lowest ring do the pickup; "
             "M's lowest ring does the entry. No knock, no catch, no ramp, no feed ring.", fontsize=11)
fig.tight_layout()
out = __import__("pathlib").Path(__file__).resolve().parents[1] / "views" / "magnet_entry_sketch.png"
fig.savefig(out, dpi=90)
print(out)
