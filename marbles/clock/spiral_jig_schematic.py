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
R0 = 45.0                                   # innermost wire lap, on arm 0
BEAM = 20.0                                 # 2020 (M5)
LONG, SHORT = 400.0, 150.0
ARM_END = {0: LONG / 2, 1: BEAM / 2 + SHORT, 2: LONG / 2, 3: BEAM / 2 + SHORT}
R_MAX = min(ARM_END.values()) - SPACER / 2 - 2          # outermost spacer centre (all arms)
COMB, PEG = 18.0, 3.0
BALL = 19.05


def arm_radii(k):
    """wire lap radii and spacer centre radii on arm k (angle 90k, counter-clockwise from +x)"""
    base = R0 + P * k / 4
    wires, spacers = [], []
    n = 0
    while base + P * n + P / 2 <= R_MAX:
        wires.append(base + P * n); n += 1
    spacers = [w - P / 2 for w in wires] + [wires[-1] + P / 2]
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
    for k in range(4):
        w, s = arm_radii(k)
        allw += w
        print(f"arm {k} ({90 * k:3d} deg): spacer centres " + ", ".join(f"{r:.1f}" for r in s))
    th_end = (max(allw) - R0) / P * 2 * math.pi
    L = sum(math.hypot(P / (2 * math.pi), R0 + P * t / (2 * math.pi)) * 0.001 for t in [i * 0.001 for i in range(int(th_end / 0.001))])
    across, down, along = stair()
    print(f"spiral {R0:g} -> {max(allw):.1f} ({th_end / 2 / math.pi:.2f} turns), wire ~{L / 1000:.2f} m")
    print(f"stair: {across:.2f} across x {down:.2f} down; comb B {along:.2f} c-c along from comb A ({along - PEG:.2f} gap)")

    fig = plt.figure(figsize=(16, 9.5))
    a1 = fig.add_axes([0.02, 0.05, 0.55, 0.88]); a2 = fig.add_axes([0.6, 0.45, 0.38, 0.45]); a3 = fig.add_axes([0.6, 0.04, 0.38, 0.36])
    # --- spiral jig, top view
    a1.add_patch(plt.Circle((0, 0), 119.5, fill=False, ls=":", ec="0.6"))
    a1.text(0, -126, "old escape wheel underneath (centring only; outline not to scale)", ha="center", fontsize=7, color="0.5")
    a1.add_patch(plt.Rectangle((-LONG / 2, -BEAM / 2), LONG, BEAM, fc="0.85", ec="k"))
    a1.add_patch(plt.Rectangle((-BEAM / 2, BEAM / 2), BEAM, SHORT, fc="0.85", ec="k"))
    a1.add_patch(plt.Rectangle((-BEAM / 2, -BEAM / 2 - SHORT), BEAM, SHORT, fc="0.85", ec="k"))
    a1.text(LONG / 2 - 4, BEAM / 2 + 3, "40 cm beam", ha="right", fontsize=8)
    a1.text(BEAM / 2 + 3, BEAM / 2 + SHORT - 10, "15 cm beam", fontsize=8)
    for k in range(4):
        w, s = arm_radii(k)
        c, sn = math.cos(math.radians(90 * k)), math.sin(math.radians(90 * k))
        for r in s:
            a1.add_patch(plt.Circle((r * c, r * sn), SPACER / 2, fc="goldenrod", ec="k", lw=.6, zorder=3))
        lab_r = ARM_END[k] - 4
        a1.text(lab_r * c + (8 if k in (1, 3) else 0), lab_r * sn + (8 if k in (0, 2) else 0), f"arm {k}", fontsize=8,
                ha="center", color="darkred")
    ts = [i / 3000 * th_end for i in range(3001)]
    a1.plot([(R0 + P * t / (2 * math.pi)) * math.cos(t) for t in ts], [(R0 + P * t / (2 * math.pi)) * math.sin(t) for t in ts],
            "k-", lw=1.4, zorder=4, label="wire (laid in the gaps between spacers)")
    a1.plot([0], [0], "k+", ms=14)
    a1.set_aspect("equal"); a1.set_xlim(-210, 210); a1.set_ylim(-175, 175); a1.grid(alpha=.2); a1.legend(loc="lower left", fontsize=8)
    a1.set_title(f"SPIRAL JIG (top view): 12.6 OD spacers on M5 along 4 arms, wire laps {P:.2f} apart (spacer + wire + {CLR:g});\n"
                 f"each arm's spacers {P / 4:.3f} further out than the previous arm's (counter-clockwise). Spiral r {R0:g} -> "
                 f"{max(allw):.1f}, {th_end / 2 / math.pi:.2f} turns", fontsize=9)
    # --- radius table
    a3.axis("off")
    rows = []
    for k in range(4):
        w, s = arm_radii(k)
        rows.append([f"arm {k} ({90 * k} deg)", ", ".join(f"{r:.1f}" for r in s)])
    t = a3.table(cellText=rows, colLabels=["arm", "spacer centres, mm from the middle"], loc="upper center", cellLoc="left",
                 colWidths=[0.18, 0.82])
    t.auto_set_font_size(False); t.set_fontsize(8); t.scale(1, 1.6)
    a3.set_title("spacer positions (measure from the jig's centre along each arm)", fontsize=9)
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
