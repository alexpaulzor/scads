#!/usr/bin/env python3
"""Sketch (2026-12-18) of my reading of Alex's ring pawl: a soldered wire ring squashed into a narrow U finger + a
wider loop; a ply3 strip stands on edge in the 2020 slot, notches down; at each notch the finger's U passes under the
strip (the hinge) and its legs come up both sides of the strip and out of the opening. Here the legs first run DOWN
the slot bottom, then out (an L), so the pawl stops on the slot bottom at rest and its loop lands on the strip / face
when folded: no plugs.

    python3 marbles/clock/ring_pawl_sketch.py   # -> marbles/views/ring_pawl_concept.png
"""
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
T = 2.63
OPEN, LIP, CAV_W, DEPTH = 6.2, 1.8, 11.0, 6.1
D = 1.5                                   # wire (it has to be thin: see the opening fit)
r = D / 2
LEG_Y = T / 2 + 0.1 + r                   # leg centrelines beside the strip
OD = 2 * (LEG_Y + r)
H = (-DEPTH + r, 0.0)                     # hinge: the U's bottom on the slot bottom, under the strip
DOWN = DEPTH - r                          # legs run down the slot bottom this far, then out to the face
BETA = 20.0                               # loop tilted up this much at rest
LOOP_L, LOOP_W = 13.5, 8.0


def pts(theta):
    """the pawl's centreline in the section (x from the face, z from the hinge), turned up by theta"""
    t, b = math.radians(theta), math.radians(BETA)
    raw = [(0, 0), (0, -DOWN), (DOWN, -DOWN), (DOWN + LOOP_L * math.cos(b), -DOWN + LOOP_L * math.sin(b))]
    return [(H[0] + u * math.cos(t) - v * math.sin(t), H[1] + u * math.sin(t) + v * math.cos(t)) for u, v in raw]


def main():
    fig, axs = plt.subplots(1, 2, figsize=(14, 7.5), gridspec_kw={"width_ratios": [1.2, 0.8]})
    ax = axs[0]
    ax.add_patch(Rectangle((-12, -14), 12, 36, fc="#b8bcc2", ec="none"))
    ax.add_patch(Rectangle((-DEPTH, -14), DEPTH, 36, fc="white", ec="none"))
    ax.plot([0, 0], [-14, 22], "k", lw=.8)
    ax.plot([-DEPTH] * 2, [-14, 22], "k", lw=.8)
    ax.plot([-LIP] * 2, [-14, 22], color=".5", lw=.6, ls="--")
    # the strip (hatched: it's in front of / behind the legs, in the slot's middle), its notch at the hinge
    ax.add_patch(Rectangle((-DEPTH, -14), DEPTH, 36, fc="#d4a373", ec="none", alpha=.35))
    ax.add_patch(Rectangle((-DEPTH, -1.6), 2.2, 3.2, fc="white", ec="#a0522d", lw=.6, ls="--"))
    ax.text(-DEPTH / 2, 18, "strip\n(slot middle)", fontsize=7, ha="center", color="#7a4a1e")
    ax.text(-DEPTH + 2.3, 1.9, "notch", fontsize=6.5, color="#7a4a1e")
    for th, a in ((0, 1), (72, .35)):
        p = pts(th)
        ax.plot([q[0] for q in p], [q[1] for q in p], color="#c9553b", lw=D * 4.5, alpha=a, solid_capstyle="round",
                solid_joinstyle="round")
    ax.add_patch(Circle(H, r, fc="k"))
    ax.text(H[0] - 0.6, 0.9, "hinge: the U\nunder the strip", fontsize=7, ha="right")
    ax.text(-DEPTH - 0.4, -DOWN / 2, "rest stop:\nlegs on the\nslot bottom", fontsize=7, ha="right", va="center")
    p = pts(72)
    ax.text(p[-1][0] + 0.8, p[-1][1], "folded: the loop's\nend lands on the\nstrip / face", fontsize=7, color="#c9553b")
    ax.text(8, -3.5, "loop (8 wide) at rest,\n20° up", fontsize=7, color="#c9553b")
    ax.set_xlim(-12, 18)
    ax.set_ylim(-14, 22)
    ax.set_aspect("equal")
    ax.set_title("Section through the slot (lane to the right), at rest and folded", fontsize=9)
    ax.set_xlabel("x from the beam face")
    ax.set_ylabel("z from the hinge")

    ax = axs[1]
    ax.add_patch(Rectangle((-10, -14), 20, 36, fc="#b8bcc2", ec="k", lw=.6))
    ax.add_patch(Rectangle((-OPEN / 2, -14), OPEN, 36, fc="white", ec="k", lw=.6))
    for s in (-1, 1):
        ax.plot([s * CAV_W / 2] * 2, [-14, 22], color=".4", lw=.6, ls="--")
    ax.add_patch(Rectangle((-T / 2, -14), T, 36, fc="#d4a373", ec="k", lw=.6))
    ax.add_patch(Rectangle((-T / 2, 12), T, 0.25, fc="w", ec="none"))
    ax.text(0, 14.5, "strip joint", fontsize=6.5, ha="center", rotation=90, va="bottom")
    ax.add_patch(Circle((0, 12.1), 4.75, fc="#264653", ec="k", lw=.5, alpha=.85))
    ax.text(0, 12.1, "M5\nhead", fontsize=6, ha="center", va="center", color="w")
    for s in (-1, 1):
        ax.add_patch(Rectangle((s * LEG_Y - r, -DOWN), D, DOWN, fc="#c9553b", ec="k", lw=.4, alpha=.6, ls="--"))
    ax.add_patch(Rectangle((-LEG_Y - r, -r), 2 * LEG_Y + D, D, fc="#c9553b", ec="k", lw=.4, alpha=.6, ls="--"))
    ax.add_patch(plt.matplotlib.patches.Ellipse((0, -DOWN), LOOP_W, 2.2, fc="none", ec="#c9553b", lw=2))
    ax.text(0, -DOWN - 2, "loop (comes out at you)", fontsize=6.5, ha="center", va="top")
    ax.annotate("", (-OD / 2, 5), (OD / 2, 5), arrowprops=dict(arrowstyle="<->", lw=.7))
    ax.text(0, 5.6, f"finger {OD:.2f} outside", fontsize=7, ha="center")
    ax.set_xlim(-10, 10)
    ax.set_ylim(-14, 22)
    ax.set_aspect("equal")
    ax.set_title("Face view: the finger's legs either side of the strip\n(dashed: inside the slot)", fontsize=9)
    ax.set_xlabel("y across the slot")
    fig.suptitle(f"My reading of the ring pawl (wire {D}): a typical 6 mm 2020 slot, strip on edge in its middle",
                 fontsize=11)
    fig.tight_layout()
    out = HERE.parent / "views" / "ring_pawl_concept.png"
    fig.savefig(out, dpi=110)
    print(out, f"finger outside width {OD:.2f} for wire {D}; with 2.05 wire: {T + 0.2 + 2 * 2.05:.2f} (opening {OPEN})")


if __name__ == "__main__":
    main()
