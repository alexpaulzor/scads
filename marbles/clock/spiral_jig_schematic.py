#!/usr/bin/env python3
"""Schematics (no G-code): the SPIRAL JIG (a 40 cm beam with two 15 cm beams off its sides = 4 arms at 90 deg; 12.6 OD
spacers on M5 along each arm, the wire laid in the gaps; each arm's spacers a quarter lap further out than the last)
and the STAIR SUPPORT JIG (two screw combs, 18 c-c, interleaved).
    python3 marbles/clock/spiral_jig_schematic.py     # views/spiral_jig_schematic.png + the radius table on stdout
"""
import math
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

SPACER, WIRE, CLR = 12.6, 2.05, 0.25
P = SPACER + WIRE + CLR                     # lap pitch (wire centres)
RING_ID = 20.0                              # centre ring: INSIDE diameter (a 19.05 ball must pass)
R_RING = RING_ID / 2 + WIRE / 2             # its wire centre radius; the spiral leaves it at spoke 0
R0 = R_RING
BEAM = 20.0                                 # 2020 (M5)
LONG, SHORT = 400.0, 150.0
# 8 spokes, 45 deg apart, about equal length, all at the same level with the spacers on top (the old escape wheel is
# underneath, on the other side of the beams, for centring only). Reach: the 15 cm arms' (beam / 2 + 150) for all.
REACH = {k: BEAM / 2 + SHORT for k in range(8)}
NSP = 8
R_MAX = min(REACH[k] for k in (0, 2, 4, 6)) - SPACER / 2 - 2      # the spiral's outer spacer limit (beam arms)
COMB, PEG = 18.0, 3.0
BALL = 19.05


def arm_radii(k):
    """wire lap radii and spacer centre radii on spoke k (angle 45k, counter-clockwise from +x). The spiral leaves the
    centre ring at spoke 0 and grows P per turn: on spoke k its laps are at R_RING + P (k / 8 + n). One spacer just
    OUTSIDE each lap (r + P / 2), so every lap has a spacer outside it and the next lap's inside face is that spacer."""
    base = R_RING + P * k / NSP
    reach = min(REACH[k] - SPACER / 2 - 2, R_MAX)
    wires, spacers = [], []
    n = 0
    while base + P * n + P / 2 <= reach:
        wires.append(base + P * n); spacers.append(base + P * n + P / 2); n += 1
    return wires, spacers


def stair():
    across = P
    down = math.sqrt(COMB ** 2 - across ** 2)
    o = PEG / 2 + WIRE / 2
    u = (across / COMB, -down / COMB)
    along = 2 * o * u[0] + (-down + 2 * o) * u[1]
    return across, down, along


if __name__ == "__main__":
    print(f"lap pitch {P:.2f}; quarter-lap step {P / 4:.3f}; spacer gap for the wire {P - SPACER:.2f}")
    allw = []
    for k in range(NSP):
        w, s = arm_radii(k)
        allw += w
        print(f"spoke {k} ({45 * k:3d} deg): spacer centres " + ", ".join(f"{r:.1f}" for r in s))
    print(f"spacers on the jig at once if none are moved: {sum(len(arm_radii(k)[1]) for k in range(NSP))}")
    th_end = (max(allw) - R0) / P * 2 * math.pi
    L = sum(math.hypot(P / (2 * math.pi), R0 + P * t / (2 * math.pi)) * 0.001 for t in [i * 0.001 for i in range(int(th_end / 0.001))])
    across, down, along = stair()
    print(f"spiral {R0:g} -> {max(allw):.1f} ({th_end / 2 / math.pi:.2f} turns), wire ~{L / 1000:.2f} m")
    print(f"stair: {across:.2f} across x {down:.2f} down; comb B {along:.2f} c-c along from comb A ({along - PEG:.2f} gap)")

    fig = plt.figure(figsize=(16, 9.5))
    a1 = fig.add_axes([0.02, 0.05, 0.55, 0.88]); a2 = fig.add_axes([0.6, 0.45, 0.38, 0.45]); a3 = fig.add_axes([0.6, 0.04, 0.38, 0.36])
    # --- spiral jig, top view
    a1.add_patch(plt.Circle((0, 0), 119.5, fill=False, ls=":", ec="0.55"))
    a1.text(0, -126, "old escape wheel underneath (centring only)", ha="center", fontsize=7, color="0.45")
    a1.add_patch(plt.Rectangle((-LONG / 2, -BEAM / 2), LONG, BEAM, fc="0.85", ec="k"))
    a1.add_patch(plt.Rectangle((-BEAM / 2, BEAM / 2), BEAM, SHORT, fc="0.85", ec="k"))
    a1.add_patch(plt.Rectangle((-BEAM / 2, -BEAM / 2 - SHORT), BEAM, SHORT, fc="0.85", ec="k"))
    for k in (1, 3, 5, 7):                                   # the 4 diagonal spokes (about the same length)
        a = math.radians(45 * k)
        c, s_ = math.cos(a), math.sin(a)
        r0, r1 = BEAM * 0.75, REACH[k]
        pts = [(r0 * c - BEAM / 2 * -s_, r0 * s_ - BEAM / 2 * c), (r1 * c - BEAM / 2 * -s_, r1 * s_ - BEAM / 2 * c),
               (r1 * c + BEAM / 2 * -s_, r1 * s_ + BEAM / 2 * c), (r0 * c + BEAM / 2 * -s_, r0 * s_ + BEAM / 2 * c)]
        a1.add_patch(plt.Polygon(pts, fc="0.85", ec="k"))
    a1.text(LONG / 2 - 4, BEAM / 2 + 3, "40 cm beam", ha="right", fontsize=8)
    a1.text(BEAM / 2 + 3, BEAM / 2 + SHORT - 10, "15 cm beam", fontsize=8)
    for k in range(NSP):
        w, s = arm_radii(k)
        c, sn = math.cos(math.radians(45 * k)), math.sin(math.radians(45 * k))
        for r in s:
            a1.add_patch(plt.Circle((r * c, r * sn), SPACER / 2, fc="goldenrod", ec="k", lw=.6, zorder=3))
        lab_r = (s[-1] + 14) if s else 30
        a1.text(lab_r * c, lab_r * sn, f"{k}", fontsize=9, ha="center", va="center", color="darkred", weight="bold")
    a1.add_patch(plt.Circle((0, 0), R_RING, fill=False, ec="k", lw=1.4, zorder=4))
    ts = [i / 3000 * th_end for i in range(3001)]
    a1.plot([(R0 + P * t / (2 * math.pi)) * math.cos(t) for t in ts], [(R0 + P * t / (2 * math.pi)) * math.sin(t) for t in ts],
            "k-", lw=1.4, zorder=4, label="wire (laid in the gaps between spacers)")
    a1.plot([0], [0], "k+", ms=14)
    a1.set_aspect("equal"); a1.set_xlim(-210, 210); a1.set_ylim(-175, 175); a1.grid(alpha=.2); a1.legend(loc="lower left", fontsize=8)
    a1.set_title(f"SPIRAL JIG (top view): 8 spokes, 12.6 OD spacers on M5, laps {P:.2f} apart\n"
                 f"each spoke {P / NSP:.4f} further out than the last (counter-clockwise); centre ring {RING_ID:g} ID (wire centre r {R_RING:.3f}), "
                 f"spiral out to r {max(allw):.1f} ({th_end / 2 / math.pi:.2f} turns)", fontsize=8.5)
    # --- radius table
    a3.axis("off")
    rows = []
    for k in range(NSP):
        w, s = arm_radii(k)
        rows.append([f"{k} ({45 * k} deg)", ", ".join(f"{r:.1f}" for r in s)])
    t = a3.table(cellText=rows, colLabels=["spoke", "spacer centres, mm from the middle (one outside each lap)"], loc="upper center",
                 cellLoc="left", colWidths=[0.22, 0.78])
    t.auto_set_font_size(False); t.set_fontsize(7.5); t.scale(1, 1.35)
    a3.set_title("spacer positions: measure from the centre along each spoke; move the inner ones out as you wind", fontsize=9)
    # --- stair support jig
    n = 6
    ang = math.atan2(down, across)
    rot = lambda p: (p[0] * math.cos(ang) - p[1] * math.sin(ang), p[0] * math.sin(ang) + p[1] * math.cos(ang))
    o = PEG / 2 + WIRE / 2
    st = [(0.0, 0.0)]
    for k in range(n):
        st += [((k + 1) * across, -k * down), ((k + 1) * across, -(k + 1) * down)]
    A = [rot(((k + 1) * across - o, -k * down - o)) for k in range(n)]
    B = [rot(((k + 1) * across + o, -(k + 1) * down + o)) for k in range(n)]
    for pegs, col, lab in ((A, "royalblue", "comb A: screws up (bottom beam)"), (B, "firebrick", "comb B: screws down (top beam)")):
        for i, p in enumerate(pegs):
            a2.add_patch(plt.Circle(p, PEG / 2, fc=col, ec="k", zorder=4))
            if i < len(pegs) - 1:
                a2.add_patch(plt.Rectangle((p[0] + PEG / 2, p[1] - 1.2), COMB - PEG, 2.4, fc=col, alpha=.25, ec=col, ls="--"))
        a2.plot([], [], "o", color=col, label=lab)
    xs, ys = zip(*[rot(p) for p in st])
    a2.plot(xs, ys, "-", color="0.15", lw=2, label="wire")
    a2.annotate("", (A[1][0], A[1][1] + 5), (A[0][0], A[0][1] + 5), arrowprops=dict(arrowstyle="<->"))
    a2.text((A[0][0] + A[1][0]) / 2, A[0][1] + 6.5, f"{COMB:g} c-c (15 spacer + 3 screw)", ha="center", fontsize=7)
    a2.annotate("", (B[0][0], B[0][1] - 4), (A[0][0], B[0][1] - 4), arrowprops=dict(arrowstyle="<->", color="firebrick"))
    a2.text((A[0][0] + B[0][0]) / 2, B[0][1] - 9, f"{along:.2f} c-c ({along - PEG:.2f} gap)", ha="center", fontsize=7, color="firebrick")
    a2.set_aspect("equal"); a2.grid(alpha=.2); a2.legend(fontsize=7, loc="lower right")
    a2.set_xlim(-4, B[-1][0] + 6); a2.set_ylim(-16, 16)
    a2.set_title(f"STAIR SUPPORT JIG (looking along the screws): stair {across:.2f} across x {down:.2f} down\n"
                 f"(across = the spiral's lap pitch; 18 = lap to lap along the slope)", fontsize=9)
    out = Path(__file__).resolve().parent.parent / "views" / "spiral_jig_schematic.png"
    fig.savefig(out, dpi=80)
    print(out.name)
