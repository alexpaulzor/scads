#!/usr/bin/env python3
"""Sketch (top view, right lane) of the offset layout Alex proposed 2026-12-19: M offset from F like the sieve lift,
double-ply guides from each F into M's lane slot and from M into each F's lane slot, 2040 beams, rings offset.

    python3 marbles/clock/offset_sketch.py   # -> marbles/views/offset_sketch.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon as MP, Rectangle
from shapely import affinity

import ring_test as RT

T2 = 2 * RT.T                       # a double layer
OFF = 10 + T2 / 2                   # M's offset from F so each guide lands centred in the other beam's slot
W = RT.W
OUT = Path(__file__).resolve().parent.parent / "views" / "offset_sketch.png"


def beam2040(ax, xc, y0, label):
    s = RT.beam_section()
    for dy in (10, 30):
        g = affinity.translate(s, xc, y0 + dy)
        ax.add_patch(MP(list(g.exterior.coords), fc="#c9ccd1", ec="k", lw=.6))
    ax.text(xc, y0 + 20, label, ha="center", va="center", fontsize=9)


def main():
    fig, ax = plt.subplots(figsize=(13, 8))
    m0, f0 = -10.0, -10.0 + OFF                  # beams' front faces (y)
    beam2040(ax, 0, m0, "M\n2040")
    xf = 10 + W + 10
    beam2040(ax, xf, f0, "F\n2040")
    # guides: G_F on F's front face into M's slot at y = 0; G_M on M's back face into F's slot at y = OFF + 20
    gf = (f0 - T2, f0)
    gm = (m0 + 40, m0 + 40 + T2)
    ax.add_patch(Rectangle((10 - 6.0, gf[0]), xf + 10 - (10 - 6.0), T2, fc="#e9c46a", ec="k", lw=.7))
    ax.add_patch(Rectangle((-10, gm[0]), 10 + W + 6.0 + 10, T2, fc="#f4a261", ec="k", lw=.7))
    ax.text(30, gf[0] - 2.5, f"G_F: double ply on F's front face, edge in M's lane slot (y 0); fixed to F", fontsize=8,
            ha="center")
    ax.text(30, gm[1] + 1.2, f"G_M: double ply on M's back face, edge in F's lane slot (y {OFF + 20:.2f}); moves with M",
            fontsize=8, ha="center")
    # rings: M's in M's other lane slot (y 20), F's in F's other lane slot (y OFF)
    for xface, sx, yc, col, lab in ((10, 1, m0 + 30, "darkorange", "M ring"), (10 + W, -1, f0 + 10, "goldenrod", "F ring")):
        cx = xface + sx * (RT.XP + RT.RHO)
        ax.add_patch(Circle((cx, yc), RT.RHO + RT.RW, fill=False, ec=col, lw=2.2))
        ax.add_patch(Circle((cx, yc), RT.RHO - RT.RW, fill=False, ec=col, lw=1))
        ax.text(cx, yc, f"{lab}\ncentre y {yc:.2f}", ha="center", va="center", fontsize=8, color=col)
    for y, lab in ((gf[1], "front wall"), (gm[0], "back wall")):
        ax.axhline(y, color="k", lw=.5, ls=":")
    ax.annotate("", (40, gf[1]), (40, gm[0]), arrowprops=dict(arrowstyle="<->", lw=.8))
    ax.text(41, (gf[1] + gm[0]) / 2, f"ball space {gm[0] - gf[1]:.2f}", fontsize=9, va="center")
    ax.text(-9, -24, f"M offset {OFF:.2f} = 10 + double ply / 2 (each guide then sits centred in the other beam's slot)",
            fontsize=9)
    ax.text(-9, -28, f"rings {(m0 + 30) - (f0 + 10):.2f} apart in y: a ball moves that far sideways at each hand-over; "
            f"a 20 ring reaches {RT.RHO + RT.RW:.2f} from its slot's centre", fontsize=9)
    over_f = gf[1] - ((f0 + 10) - (RT.RHO + RT.RW))
    over_m = ((m0 + 30) + RT.RHO + RT.RW) - gm[0]
    ax.text(-9, -32, f"F ring into the front wall {over_f:.2f}, M ring into the back wall {over_m:.2f} -> smaller rings "
            "(about 17.5 on the centreline) or notched walls", fontsize=9, color="#c1121f")
    ax.set_xlim(-14, xf + 16)
    ax.set_ylim(-36, 50)
    ax.set_aspect("equal")
    ax.set_title("Offset layout, top view (right lane; the left mirrors it): 2040 beams, guides = the lane's walls",
                 fontsize=10)
    ax.grid(alpha=.25)
    fig.tight_layout()
    fig.savefig(OUT, dpi=110)
    print(OUT)


if __name__ == "__main__":
    main()
