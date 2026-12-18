#!/usr/bin/env python3
"""Sketches of the ring lift (numbers from ring_lift_geom.py): section through one lane, plan, and the strip with
its notches, corner notches and joint screw.

    python3 marbles/clock/ring_lift_sketch.py [W] [P]   # -> marbles/views/ring_lift_sketch.png
"""
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Ellipse, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ring_lift_geom as G  # noqa: E402

W = float(sys.argv[1]) if len(sys.argv) > 1 else 31.0
P = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
C_AL, C_STRIP, C_PLATE, C_RING, C_BALL = "#b8bcc2", "#d4a373", "#e9c46a", "#c9553b", "#dcdcdc"


def ring_side(ax, xface, sx, z, a, **kw):
    """a ring seen side-on (section plane y = 0): a line from the pivot, length D, at angle a"""
    t = math.radians(a)
    x0 = xface + sx * G.XP
    ax.plot([x0, x0 + sx * G.D * math.cos(t)], [z, z + G.D * math.sin(t)], color=C_RING, lw=G.RW * 2 * 3.0,
            solid_capstyle="round", **kw)
    ax.add_patch(Circle((x0, z), G.RW, fc="k"))


def main():
    lane = G.Lane(W)
    cm, cf = G.cradle(lane, "M"), G.cradle(lane, "F")
    fig = plt.figure(figsize=(17, 9))
    gs = fig.add_gridspec(2, 3, width_ratios=[1.25, 1.1, 0.9], height_ratios=[1, 1])

    # ---- section, right lane: M (left) and F (right), two ring positions, one ball in each kind of cup
    ax = fig.add_subplot(gs[:, 0])
    xm, xf = lane.xm, lane.xf
    ax.add_patch(Rectangle((xm - 20, -20), 20, 90, fc=C_AL, ec="k", lw=.6))
    ax.add_patch(Rectangle((xf, -20), 20, 90, fc=C_AL, ec="k", lw=.6))
    for face, sx in ((xm, 1), (xf, -1)):
        ax.add_patch(Rectangle((face if sx > 0 else face - G.PLATE, -20), G.PLATE, 90, fc=C_PLATE, ec="k", lw=.5, alpha=.8))
        x0 = face - sx * G.SLOT_DEPTH
        ax.add_patch(Rectangle((min(x0, face + sx * G.STRIP_TOP), -20), G.SLOT_DEPTH + G.STRIP_TOP, 90, fc=C_STRIP,
                               ec="k", lw=.5, alpha=.55))
    zM, zF = P / 2, 0.0
    ring_side(ax, xm, 1, zM, 0)
    ring_side(ax, xm, 1, zM + P, 60, alpha=.45)
    ring_side(ax, xf, -1, zF, 0)
    ring_side(ax, xf, -1, zF + P, 0)
    ax.add_patch(Circle((cm[0], zM + cm[1]), G.R, fc=C_BALL, ec="k", lw=1))
    ax.add_patch(Circle((cf[0], zF + cf[1]), G.R, fc=C_BALL, ec="k", lw=1))
    ax.text(cm[0], zM + cm[1], "in M's\nring", ha="center", va="center", fontsize=8)
    ax.text(cf[0], zF + cf[1], "in F's\nring", ha="center", va="center", fontsize=8)
    ax.text(xm + G.XP + 9, zM + P + 21, "folded by a ball\ngoing by (up to\n60° of the 79° it can)", fontsize=7.5,
            color=C_RING)
    ax.annotate("", (xm, -14), (xf, -14), arrowprops=dict(arrowstyle="<->", lw=.7))
    ax.text((xm + xf) / 2, -13, f"lane {W:.0f} (face to face)", ha="center", fontsize=8)
    ax.text(xm - 10, 66, "M", fontsize=13, ha="center")
    ax.text(xf + 10, 66, "F", fontsize=13, ha="center")
    ax.text(xm + 2, -18.5, "strip (10 wide, 3.9 proud) + face plate", fontsize=7, color="#7a4a1e")
    ax.set_xlim(xm - 14, xf + 14)
    ax.set_ylim(-20, 70)
    ax.set_aspect("equal")
    ax.set_title(f"Section through a lane at the slots (y = 0). Ring {G.D:.0f} (14ga), pivot {G.XP} out from the face.\n"
                 f"A ball sits in a level ring {cm[1]:.1f} above it, against that beam's strip", fontsize=9)
    ax.set_xlabel("x (mm)")

    # ---- plan: both lanes; M and F in one plane
    ax = fig.add_subplot(gs[0, 1])
    for x0 in (-10, xf, -xf - 20):
        ax.add_patch(Rectangle((x0, -10), 20, 20, fc=C_AL, ec="k", lw=.6))
    for sgn in (1, -1):
        for face, sx in ((10 * sgn, sgn), (xf * sgn, -sgn)):
            ax.add_patch(Rectangle((face if sx > 0 else face - G.STRIP_TOP, -G.STRIP_HY), G.STRIP_TOP, 2 * G.STRIP_HY,
                                   fc=C_STRIP, ec="k", lw=.5))
        # rings: M's (level) and F's (level) drawn as circles in plan
        xcM = sgn * (10 + G.XP + G.RHO)
        xcF = sgn * (xf - G.XP - G.RHO)
        ax.add_patch(Circle((xcM, 0), G.RHO, fc="none", ec=C_RING, lw=G.RW * 2 * 2.2))
        ax.add_patch(Circle((xcF, 0), G.RHO, fc="none", ec="#8a2f1d", lw=G.RW * 2 * 2.2, ls="--"))
        ax.add_patch(Circle((sgn * cm[0], 0), G.R, fc=C_BALL, ec="k", lw=.8, alpha=.7))
    ax.text(0, 0, "M", ha="center", va="center", fontsize=11)
    ax.text(xf + 10, 0, "F", ha="center", va="center", fontsize=11)
    ax.text(-xf - 10, 0, "F", ha="center", va="center", fontsize=11)
    ax.set_xlim(-xf - 24, xf + 24)
    ax.set_ylim(-16, 16)
    ax.set_aspect("equal")
    ax.set_title("Plan, both lanes: M and F in ONE plane (their slots line up). Solid: M's ring, dashed: F's ring\n"
                 "(at different heights). A ball over the overlap is in reach of both", fontsize=9)

    # ---- the strip: side view along the slot (z up), one ring position and a joint
    ax = fig.add_subplot(gs[1, 1])
    x_bot, x_top = -G.SLOT_DEPTH, G.STRIP_TOP
    ax.add_patch(Rectangle((-14, -16), 14 - G.SLOT_DEPTH + 0, 0, fc="none"))
    ax.add_patch(Rectangle((x_bot - 8, -16), 8, 62, fc=C_AL, ec="none"))
    ax.add_patch(Rectangle((x_bot, -16), 0 - x_bot, 62, fc="white", ec="none"))
    ax.plot([0, 0], [-16, 46], color="k", lw=.8)
    ax.text(0.3, 44, "beam face", fontsize=7)
    seg = Rectangle((x_bot, -16), x_top - x_bot, 62, fc=C_STRIP, ec="k", lw=.6)
    ax.add_patch(seg)
    notch_top = G.XP + 1.15
    ax.add_patch(Rectangle((x_bot - .01, -1.15), notch_top - x_bot, 2.3, fc="white", ec="k", lw=.6))
    ax.add_patch(Circle((G.XP, 0), G.RW, fc=C_RING, ec="k", lw=.4))
    ax.plot([G.XP, G.XP + 6], [0, 0], color=C_RING, lw=G.RW * 2 * 3, solid_capstyle="round")
    zj = P / 2
    ax.add_patch(Rectangle((x_top - 2.75, zj - 5.0), 2.76, 10.0, fc="white", ec="k", lw=.6))
    ax.plot([x_bot, x_top], [zj, zj], color="k", lw=.8, ls=":")
    ax.add_patch(Rectangle((x_top - 2.75, zj - 4.75), 2.75, 9.5, fc="#264653", ec="k", lw=.5))
    ax.add_patch(Rectangle((-5.5, zj - 2.5), 0.01 + 5.5 + x_top - 2.75, 5.0, fc="#555", ec="none", alpha=.6))
    ax.add_patch(Rectangle((x_bot, zj - 5), 4.0, 10, fc="#7f8c8d", ec="k", lw=.5))
    ax.text(x_top + 0.4, zj, "M5 head flush in the\ncorner notches\n(holds both segments)", fontsize=7, va="center")
    ax.text(x_bot + 2, zj - 6.5, "T-nut", fontsize=7, ha="center", va="top")
    ax.text(notch_top + 0.3, -3.2, f"notch 2.3 wide, to {notch_top - x_bot:.2f}\nfrom the strip's edge", fontsize=7)
    ax.text(x_bot + 0.3, -14.5, "segment joint ·····", fontsize=6.5)
    ax.set_xlim(-14, 14)
    ax.set_ylim(-16, 46)
    ax.set_aspect("equal")
    ax.set_title("The strip (2 × ply3, 10 wide) seen along the slot:\na ring notch and a joint between two segments", fontsize=9)
    ax.set_xlabel("x from the beam face")

    # ---- face view of one ring position: face plate window + ledge
    ax = fig.add_subplot(gs[:, 2])
    ax.add_patch(Rectangle((-20, -22), 40, 58, fc=C_PLATE, ec="k", lw=.6))
    ax.add_patch(Rectangle((-10, -22), 20, 58, fc="none", ec="k", lw=.6, ls="--"))
    ax.add_patch(Rectangle((-11.6, -G.RW), 23.2, 14.5, fc="white", ec="k", lw=.6))
    ax.add_patch(Rectangle((-G.STRIP_HY, -22), 2 * G.STRIP_HY, 58, fc=C_STRIP, ec="k", lw=.6))
    ax.add_patch(Ellipse((0, 0), 2 * G.RHO + 2 * G.RW, 2.2, fc="none", ec=C_RING, lw=2.2))
    ax.text(0, -3.5, "ring (level, coming out at you)\nrests on the window's bottom edge", ha="center", fontsize=7, va="top")
    ax.text(0, 9, "window: room for the\nring's back to swing up", ha="center", fontsize=7)
    ax.text(15, 30, "face\nplate", ha="center", fontsize=8)
    ax.text(0, 33, "beam (dashed)", ha="center", fontsize=7)
    ax.set_xlim(-22, 22)
    ax.set_ylim(-22, 36)
    ax.set_aspect("equal")
    ax.set_title("Face plate around one ring (from the lane):\nthe window's bottom edge is the rest stop", fontsize=9)
    ax.set_xlabel("y (along the face's width)")
    fig.suptitle(f"Ring lift: plain soldered rings, notched strips, face plates (lane {W:.0f}, pitch {P:.0f}). Sketch.",
                 fontsize=12)
    fig.tight_layout()
    out = HERE.parent / "views" / "ring_lift_sketch.png"
    fig.savefig(out, dpi=105)
    print(out)


if __name__ == "__main__":
    main()
