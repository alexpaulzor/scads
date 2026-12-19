#!/usr/bin/env python3
"""Sketch of rings hung on the guide walls (Alex, 2026-12-19): the offset layout's walls (2040 beams, M 12.63 off F)
carry the rings, facing each other across the lane; each ring's back wire lies in a void cut through the wall's inner
ply, held there by a vertical strip screwed onto the wall. All the numbers below are derived here.

    python3 marbles/clock/wall_rings_sketch.py   # -> marbles/views/wall_rings_sketch.png
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon as MP, Rectangle
from shapely import affinity

import ring_test as RT

T, RW, R = RT.T, RT.RW, RT.R
RHO = 10.0                         # 20 rings
OFF = 10 + T                       # M set back from F (each guide centred in the other beam's slot)
W = RT.W                           # M face to F face (x)
XC = 10 + W / 2                    # the rings' centre line across the lane: both walls' rings on it
CLR = 0.05
Y_P = RW + CLR                     # wire centre from the outer ply (inside the inner ply)
OFF_STRIP = T - Y_P - RW - CLR     # how far the arc may bow out and still pass under the strip
STRIP_W = 2 * RHO * math.sin(math.acos(1 - OFF_STRIP / RHO))
OFF_EXIT = T - Y_P + RW + CLR      # the arc is clear of the inner ply once it has bowed out this far
VOID_L = 2 * RHO * math.sin(math.acos(1 - OFF_EXIT / RHO)) + 0.3
FOLD = 81.0
VOID_DN, VOID_UP = RW + CLR, RW + OFF_EXIT * math.sin(math.radians(FOLD)) + 0.15
STRIP_LAND_W = 12.0                # the strip widens between rings for an M3
OUT = Path(__file__).resolve().parent.parent / "views" / "wall_rings_sketch.png"

# y: front (F's wall) -> back (M's wall)
F_WALL = (-T, T)                   # outer ply -T..0, inner ply 0..T (on F's front face, edge in M's slot at y 0)
M_WALL = (-10 + 40, -10 + 40 + 2 * T)   # inner ply 30..30+T, outer ply beyond (on M's back face, edge in F's slot)
F_PIV = F_WALL[0] + T + Y_P        # F rings' pivot (y)
M_PIV = M_WALL[1] - T - Y_P        # M rings' pivot (y)


def beam2040(ax, xc, y0, label):
    s = RT.beam_section()
    for dy in (10, 30):
        g = affinity.translate(s, xc, y0 + dy)
        ax.add_patch(MP(list(g.exterior.coords), fc="#c9ccd1", ec="k", lw=.5))
    ax.text(xc, y0 + 20, label, ha="center", va="center", fontsize=9)


def ring(ax, piv_y, sgn, col, lab):
    cy = piv_y + sgn * RHO
    ax.add_patch(Circle((XC, cy), RHO + RW, fill=False, ec=col, lw=2))
    ax.add_patch(Circle((XC, cy), RHO - RW, fill=False, ec=col, lw=.8))
    ax.text(XC + RHO + 2, cy, lab, fontsize=8, color=col, va="center")


def main():
    fig = plt.figure(figsize=(17, 10))
    ax = fig.add_axes([0.03, 0.08, 0.45, 0.86])
    beam2040(ax, 0, -10, "M\n2040")
    beam2040(ax, 10 + W + 10, -10 + OFF, "F\n2040")
    ax.add_patch(Rectangle((10 - 4, F_WALL[0]), W + 24, T, fc="#d4a373", ec="k", lw=.6))
    ax.add_patch(Rectangle((10 - 4, 0), W + 24, T, fc="#e9c46a", ec="k", lw=.6))
    ax.add_patch(Rectangle((-10, M_WALL[0]), W + 24, T, fc="#e9c46a", ec="k", lw=.6))
    ax.add_patch(Rectangle((-10, M_WALL[0] + T), W + 24, T, fc="#d4a373", ec="k", lw=.6))
    for y0 in (T, M_WALL[0] - T):
        ax.add_patch(Rectangle((XC - STRIP_W / 2, y0), STRIP_W, T, fc="#2a9d8f", ec="k", lw=.6))
    ring(ax, F_PIV, 1, "goldenrod", "F ring\n(on F's wall)")
    ring(ax, M_PIV, -1, "darkorange", "M ring\n(on M's wall)")
    ax.add_patch(Circle((XC, T * 2 + R + 0.0), R, fc="#89c2d9", ec="k", lw=.6, alpha=.7))
    ax.text(XC, T * 2 + R, "ball, against\nF's strip", ha="center", va="center", fontsize=7)
    ax.text(XC, F_WALL[0] - 3.5, "F's wall: double ply on F's front face, its edge in M's slot (fixed)", ha="center", fontsize=8)
    ax.text(XC - 6, M_WALL[1] + 1.5, "M's wall: double ply on M's back face, its edge in F's slot (moves with M)",
            ha="center", fontsize=8)
    ax.annotate("strip (screwed on)", (XC + STRIP_W / 2, T * 1.5), (XC + 13, 7), fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.text(-9, -22, f"pivot lines {M_PIV - F_PIV:.2f} apart (old test section 31.6); rings on one line, x {XC:.0f}",
            fontsize=9)
    ax.set_xlim(-13, 70)
    ax.set_ylim(-25, 52)
    ax.set_aspect("equal")
    ax.set_title("From above: rings hung on the two walls, facing across the lane", fontsize=10)
    ax.grid(alpha=.25)

    # detail from above: one ring's back wire in the void, under the strip
    ax = fig.add_axes([0.52, 0.55, 0.46, 0.4])
    ax.add_patch(Rectangle((-14, -T), 28, T, fc="#d4a373", ec="k", lw=.6))
    ax.add_patch(Rectangle((-14, 0), 14 - VOID_L / 2, T, fc="#e9c46a", ec="k", lw=.6))
    ax.add_patch(Rectangle((VOID_L / 2, 0), 14 - VOID_L / 2, T, fc="#e9c46a", ec="k", lw=.6))
    ax.add_patch(Rectangle((-STRIP_W / 2, T), STRIP_W, T, fc="#2a9d8f", ec="k", lw=.6))
    ph = [math.radians(a) for a in range(-60, 61)]
    xs = [RHO * math.sin(p) for p in ph]
    ys = [Y_P + RHO * (1 - math.cos(p)) for p in ph]
    ax.plot(xs, ys, color="goldenrod", lw=5.5, solid_capstyle="round", alpha=.85)
    ax.annotate("", (-STRIP_W / 2, 2 * T + 0.8), (STRIP_W / 2, 2 * T + 0.8), arrowprops=dict(arrowstyle="<->", lw=.7))
    ax.text(0, 2 * T + 1.2, f"strip <= {STRIP_W:.1f} wide (the wire passes under it)", ha="center", fontsize=8)
    ax.annotate("", (-VOID_L / 2, -T - 0.8), (VOID_L / 2, -T - 0.8), arrowprops=dict(arrowstyle="<->", lw=.7))
    ax.text(0, -T - 2.2, f"void {VOID_L:.1f} long through the inner ply (the wire is out of the ply past its ends)",
            ha="center", fontsize=8)
    ax.text(-13.5, -T / 2, "outer ply (solid)", fontsize=7, va="center")
    ax.text(-13.5, T / 2, "inner ply", fontsize=7, va="center")
    ax.text(5, 6.5, "ring", color="goldenrod", fontsize=8)
    ax.set_xlim(-15, 15)
    ax.set_ylim(-6, 9)
    ax.set_aspect("equal")
    ax.set_title(f"From above, close: the back wire in its void (centre {Y_P:.3f} off the outer ply), under the strip",
                 fontsize=9)

    # the wall's inner ply and the strip, seen from the lane
    ax = fig.add_axes([0.55, 0.05, 0.42, 0.42])
    P = RT.P
    ax.add_patch(Rectangle((-20, -P / 2), 40, 2.5 * P, fc="#e9c46a", ec="k", lw=.6))
    for k in range(2):
        r = k * P
        ax.add_patch(Rectangle((-VOID_L / 2, r - VOID_DN), VOID_L, VOID_DN + VOID_UP, fc="white", ec="k", lw=.7))
        ax.plot([-RHO - RW, RHO + RW], [r, r], color="goldenrod", lw=3, alpha=.6)
    zs = [-P / 2 + 2, 2 * P - 2]
    strip = [(-STRIP_W / 2, zs[0])]
    for k in range(2):
        r = k * P
        zl = r + P / 2
        strip += [(-STRIP_W / 2, zl - 8), (-STRIP_LAND_W / 2, zl - 6), (-STRIP_LAND_W / 2, zl + 6), (-STRIP_W / 2, zl + 8)]
    strip += [(-STRIP_W / 2, zs[1]), (STRIP_W / 2, zs[1])]
    for k in (1, 0):
        r = k * P
        zl = r + P / 2
        strip += [(STRIP_W / 2, zl + 8), (STRIP_LAND_W / 2, zl + 6), (STRIP_LAND_W / 2, zl - 6), (STRIP_W / 2, zl - 8)]
    strip += [(STRIP_W / 2, zs[0])]
    ax.add_patch(MP(strip, fc="#2a9d8f", ec="k", lw=.6, alpha=.85))
    for k in range(2):
        ax.add_patch(Circle((0, k * P + P / 2), 1.7, fc="white", ec="k", lw=.6))
    ax.text(10.5, P / 2, "M3 between rings", fontsize=8, va="center")
    ax.text(-19.5, -P / 2 + 3, f"void {VOID_L:.1f} x {VOID_DN + VOID_UP:.1f} per ring: its bottom edge is the ring's rest "
            f"(droop ~{math.degrees(CLR / OFF_EXIT):.1f} deg), room above for the fold", fontsize=7.5)
    ax.set_xlim(-21, 21)
    ax.set_ylim(-P / 2, 2 * P)
    ax.set_aspect("equal")
    ax.set_title("The wall's inner ply and the strip, from the lane", fontsize=9)
    fig.savefig(OUT, dpi=105)
    print(OUT)
    print(f"strip <= {STRIP_W:.2f}, void {VOID_L:.2f} x {VOID_DN + VOID_UP:.2f}, pivots {M_PIV - F_PIV:.2f} apart, "
          f"wall gap {M_WALL[0] - T:.2f}, XC {XC}")


if __name__ == "__main__":
    main()
