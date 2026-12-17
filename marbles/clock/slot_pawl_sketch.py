#!/usr/bin/env python3
"""Sketch (2026-12-17): T-shaped gravity pawls hinged in the 2020 side slots (Alex's idea), with the M/F stagger
kept. Three panels: plan of one lane, section through a slot (pawl at rest / opened), face view of the slot.

Slot numbers are a typical 6 mm 2020 slot (opening 6.2, lips 1.8, cavity 11 wide, 6.1 deep): the requirements are
given as formulas in the panel notes.

    python3 marbles/clock/slot_pawl_sketch.py   # -> marbles/views/slot_pawl_concept.png
"""
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
T, R = 2.63, 19.05 / 2
OPEN, LIP, CAV_W, DEPTH = 6.2, 1.8, 11.0, 6.1      # slot: opening, lip thickness, cavity width, depth from face
AX = -(LIP + (DEPTH - LIP) / 2)                     # hinge axis, x from the face (middle of the cavity)
ARM, TIP_R = 16.5, 1.5
BAR_H = 3.0                                         # crossbar height: its diagonal must turn inside the cavity
PLUG_LO = -1.55                                     # lower plug top (z from the axis): rest stop, clear of the crossbar
BACK_Z = (10.0, 17.0)                               # backstop: a ply3 strip on the slot bottom above the hinge (z range)
TNUT_LO = BACK_Z[1]                                 # a T-nut + flush screw right above it holds it (and the pawl) down
TONGUE = 4.0                                        # width (y) of the part that reaches into the lane
STEM = 5.8                                          # width in the slot opening (< OPEN)
BAR_W = 10.0                                        # crossbar width (y): > OPEN, < CAV_W


def arm_poly(a_deg, ax0=(AX, 0.0)):
    a = math.radians(a_deg)
    d, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    pts = []
    for s, o in ((0, -T / 2), (ARM, -T / 2), (ARM, T / 2), (0, T / 2)):
        pts.append((ax0[0] + d[0] * s + n[0] * o, ax0[1] + d[1] * s + n[1] * o))
    return pts


def rest_angle():
    """the pawl turns down until its lower face sits on the lower plug's outer top corner (face, PLUG_LO)"""
    a = 0.0
    while a > -30:
        r = math.radians(a)
        z = (0 - AX) * math.tan(r) - (T / 2) / math.cos(r)
        if z <= PLUG_LO:
            return a
        a -= 0.05
    return a


def open_stop():
    """largest angle before the arm meets the upper plug"""
    from shapely.geometry import Polygon as SP, box
    from shapely.ops import unary_union
    plug = unary_union([box(-DEPTH, BACK_Z[0], -DEPTH + T, BACK_Z[1]), box(-DEPTH, TNUT_LO, 0, TNUT_LO + 10)])
    a = 45.0
    while a < 95 and not SP(arm_poly(a + 0.1)).intersects(plug):
        a += 0.1
    return a


def main():
    a0 = rest_angle()
    a_open = open_stop()
    # a passing ball leans on the OTHER beam (centre 10.475 from this face); its section 5 off centre reaches
    # 10.475 - 8.1 = 2.4 from this face: the tip (r 1.5) must come back to 0.9 from the face
    near = (30 - R) - math.sqrt(R * R - 25) - 10      # 2.37 from M's face
    a_need = math.degrees(math.acos((near - TIP_R - AX) / ARM))
    com = (ARM / 2) * math.cos(math.radians(a_open))
    reach = AX + ARM * math.cos(math.radians(a0))
    diag = math.hypot(T, BAR_H)
    fig, axs = plt.subplots(1, 3, figsize=(17, 7.2), gridspec_kw={"width_ratios": [1.35, 1, 0.75]})

    # ---- plan of the right lane (absolute coordinates)
    ax = axs[0]
    rect = lambda a, x0, y0, x1, y1, fc, **k: a.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, ec="k", lw=.6, **k))
    rect(ax, -10, -10, 10, 10, "#b8bcc2")
    rect(ax, 30, 0, 50, 20, "#b8bcc2")
    for (x, y, sgn) in ((10, 0, -1), (30, 10, 1)):           # the side slots that face the lane
        ax.add_patch(Rectangle((x if sgn > 0 else x - DEPTH, y - OPEN / 2), DEPTH, OPEN, fc="white", ec="k", lw=.5))
    # F front wall (2 spacer layers on F's front face + the wall reaching over the lane), M back wall likewise
    rect(ax, 30, -2 * T, 50, 0, "#a9d6e5")
    rect(ax, 10.6, -3 * T, 50, -2 * T, "#8ecae6")
    rect(ax, -10, 10, 10, 10 + 2 * T, "#f6bd60")
    rect(ax, -29.4, 10 + 2 * T, 29.4, 10 + 3 * T, "#f4a261")
    yc = (-2 * T + 10 + 2 * T) / 2
    ax.add_patch(Circle((20, yc), R, fc="#e6e6e6", ec="k", lw=1))
    # tongues (resting), seen from above
    rect(ax, 10 + AX, -TONGUE / 2, 10 + reach + TIP_R, TONGUE / 2, "#e76f51")
    rect(ax, 30 - reach - TIP_R, 10 - TONGUE / 2, 30 - AX, 10 + TONGUE / 2, "#126782")
    ax.text(0, 0, "M", ha="center", va="center", fontsize=12)
    ax.text(40, 10, "F", ha="center", va="center", fontsize=12)
    ax.text(16, -1.2, "M pawl", fontsize=8, color="w", ha="center")
    ax.text(24, 8.8, "F pawl", fontsize=8, color="w", ha="center")
    ax.text(30, -3.8 * T + 0.6, "F front wall (2 spacers + plate, on F)", fontsize=8, ha="center", va="top")
    ax.text(0, 10 + 3 * T + 0.6, "M back wall (2 spacers + plate, on M)", fontsize=8, ha="center", va="bottom")
    ax.annotate("", (10, 23.5), (30, 23.5), arrowprops=dict(arrowstyle="<->", lw=.7))
    ax.text(20, 24.2, "lane 20 (unchanged)", ha="center", fontsize=8)
    ax.annotate("", (52, -2 * T), (52, 10 + 2 * T), arrowprops=dict(arrowstyle="<->", lw=.7))
    ax.text(52.6, yc, f"{10 + 4 * T:.2f}", fontsize=8, va="center")
    ax.set_xlim(-14, 58)
    ax.set_ylim(-12, 27)
    ax.set_aspect("equal")
    ax.set_title("Plan, right lane. M's pawls in M's side slot (y 0), F's in F's (y 10):\nthey never meet. "
                 "A ball on M's pawl leans on M's face + M's back wall; on F's, on F's face + F's front wall",
                 fontsize=9)
    ax.set_xlabel("x")
    ax.set_ylabel("y: front (-) .. back (+)")

    # ---- section through M's slot, in the pawl's plane (x from M's face, z from the hinge)
    ax = axs[1]
    ax.add_patch(Rectangle((-12, -12), 12, 42, fc="#b8bcc2", ec="none"))
    ax.add_patch(Rectangle((-DEPTH, -12), DEPTH, 42, fc="white", ec="none"))
    ax.plot([0, 0], [-12, 30], color="k", lw=.8)
    ax.plot([-DEPTH, -DEPTH], [-12, 30], color="k", lw=.8)
    ax.plot([-LIP, -LIP], [-12, 30], color="0.5", lw=.6, ls="--")
    ax.text(-LIP / 2, 27, "lips\n(behind)", fontsize=7, ha="center", va="top", color="0.4")
    ax.add_patch(Rectangle((-T, PLUG_LO - 7), T, 7, fc="#d4a373", ec="k", lw=.6))
    ax.add_patch(Rectangle((-DEPTH, TNUT_LO), DEPTH, 10, fc="#7f8c8d", ec="k", lw=.6))
    ax.add_patch(Rectangle((-DEPTH, BACK_Z[0]), T, BACK_Z[1] - BACK_Z[0], fc="#d4a373", ec="k", lw=.6))
    ax.text(-DEPTH - 0.4, (BACK_Z[0] + BACK_Z[1]) / 2, "backstop\nstrip (open\nstop)", fontsize=7, ha="right", va="center")
    ax.text(-T - 0.4, PLUG_LO - 3.5, "plug\n(rest stop)", fontsize=7, ha="right", va="center")
    ax.text(-DEPTH - 0.4, TNUT_LO + 5, "T-nut\n(open stop,\nflush screw)", fontsize=7, ha="right", va="center")
    ax.add_patch(Polygon(arm_poly(a_open), closed=True, fc="none", ec="#e76f51", lw=1, ls="--"))
    ax.add_patch(Polygon(arm_poly(a0), closed=True, fc="#e76f51", ec="k", lw=.6))
    ax.add_patch(Circle((AX, 0), diag / 2, fc="#c9553b", ec="k", lw=.6))
    ax.add_patch(Circle((AX, 0), 0.4, fc="k"))
    # a ball resting on the tip (its section in this plane: 5 off the ball centre in y)
    rs = math.sqrt(R * R - 25)
    tipx, tipz = AX + ARM * math.cos(math.radians(a0)), ARM * math.sin(math.radians(a0))
    xc = R                                           # ball leans on M's face
    zc = tipz + math.sqrt((rs + T / 2) ** 2 - (xc - tipx) ** 2)
    ax.add_patch(Circle((xc, zc), rs, fc="#e6e6e6", ec="k", lw=1))
    ax.text(xc, zc, "ball\n(section 5 off\nits centre)", fontsize=7, ha="center", va="center")
    ax.text(AX + 6, 13, f"open stop {a_open:.0f}°\n(needs {a_need:.0f}° to\nclear a ball)", fontsize=7, color="#c9553b")
    ax.set_xlim(-12, 22)
    ax.set_ylim(-12, 30)
    ax.set_aspect("equal")
    ax.set_title(f"Section through M's slot: resting at {a0:.0f}° on the lower plug,\ntip {reach:.1f} out from the face "
                 f"(ball centre at {R:.1f}). Lane is to the right", fontsize=9)
    ax.set_xlabel("x from M's side face")
    ax.set_ylabel("z from the hinge")

    # ---- face view of the slot (looking at M's side face from the lane)
    ax = axs[2]
    ax.add_patch(Rectangle((-10, -12), 20, 42, fc="#b8bcc2", ec="k", lw=.6))
    ax.add_patch(Rectangle((-OPEN / 2, -12), OPEN, 42, fc="white", ec="k", lw=.6))
    ax.plot([-CAV_W / 2] * 2, [-12, 30], color="0.4", lw=.6, ls="--")
    ax.plot([CAV_W / 2] * 2, [-12, 30], color="0.4", lw=.6, ls="--")
    ax.add_patch(Rectangle((-BAR_W / 2, -BAR_H / 2), BAR_W, BAR_H, fc="#c9553b", ec="k", lw=.6, ls="--", alpha=.8))
    ax.add_patch(Rectangle((-STEM / 2, BAR_H / 2), STEM, 4, fc="#e76f51", ec="k", lw=.6))
    ax.add_patch(Rectangle((-TONGUE / 2, BAR_H / 2 + 4), TONGUE, ARM - BAR_H / 2 - 4 + TIP_R, fc="#e76f51", ec="k", lw=.6))
    ax.add_patch(Rectangle((-OPEN / 2 - .05, PLUG_LO - 7), OPEN + .1, 7, fc="#d4a373", ec="k", lw=.6))
    ax.add_patch(Rectangle((-OPEN / 2 - .05, TNUT_LO), OPEN + .1, 10, fc="#7f8c8d", ec="k", lw=.6))
    ax.add_patch(Circle((0, TNUT_LO + 5), 2.5, fc="#264653", ec="k", lw=.5))
    ax.text(0, -BAR_H / 2 - 0.6, "crossbar (behind the lips)", fontsize=7, ha="center", va="top")
    ax.text(0, 10, "pawl\nfolded\nflat", fontsize=7, ha="center", va="center", color="w")
    ax.set_xlim(-10, 10)
    ax.set_ylim(-12, 30)
    ax.set_aspect("equal")
    ax.set_title("M's side face, from the lane: the T (folded).\nCrossbar wider than the opening, "
                 "narrower than the cavity", fontsize=9)
    ax.set_xlabel("y (across the slot)")
    fig.suptitle("T-pawls hinged in the 2020 side slots (typical 6 mm slot drawn; the requirements are in the reply)",
                 fontsize=11)
    fig.tight_layout()
    out = HERE.parent / "views" / "slot_pawl_concept.png"
    fig.savefig(out, dpi=110)
    print(f"open stop {a_open:.1f} deg, needs {a_need:.1f}, gravity lever at the stop {com:.2f} mm")
    print(out, f"rest {a0:.1f} deg, reach {reach:.2f}, crossbar diagonal {diag:.2f} (cavity depth {DEPTH - LIP})")


if __name__ == "__main__":
    main()
