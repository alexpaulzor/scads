#!/usr/bin/env python3
"""Drawings: the peg comb (18 c-c screws, 15 spacers) winding the 15 x 9.95 stair support, and what that stair makes in
the spiral (lap centres 15 apart in plan, 9.95 down, 18 apart along the slope; the ball cradled between two laps).
    python3 marbles/clock/spiral_comb_drawing.py      # views/spiral_comb_drawing.png
"""
import math
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

P, PEG, WIRE, BALL, SPACER = 18.0, 3.0, 2.05, 19.05, 15.0
ACROSS = 15.0
DOWN = math.sqrt(P * P - ACROSS * ACROSS)
o = PEG / 2 + WIRE / 2
rho = BALL / 2 + WIRE / 2
ang = math.atan2(DOWN, ACROSS)                              # rotate the stair so the combs run along x


def rot(p):
    c, s = math.cos(ang), math.sin(ang)
    return (p[0] * c - p[1] * s, p[0] * s + p[1] * c)


fig, (a1, a2) = plt.subplots(2, 1, figsize=(12, 10.5), gridspec_kw=dict(height_ratios=[1, 1.3]))
# ---- 1: the jig, seen looking along the screws
n = 6
stair = [(0.0, 0.0)]
for k in range(n):
    stair += [((k + 1) * ACROSS, -k * DOWN), ((k + 1) * ACROSS, -(k + 1) * DOWN)]
A = [rot(((k + 1) * ACROSS - o, -k * DOWN - o)) for k in range(n)]          # right-turn corners: comb A
B = [rot(((k + 1) * ACROSS + o, -(k + 1) * DOWN + o)) for k in range(n)]    # left-turn corners: comb B
ys_a = sum(p[1] for p in A) / n; ys_b = sum(p[1] for p in B) / n
for pegs, col, yc, lab in ((A, "royalblue", ys_a, "comb A (bottom beam, screws up)"), (B, "firebrick", ys_b, "comb B (top beam, screws down)")):
    for i, p in enumerate(pegs):
        a1.add_patch(plt.Circle(p, PEG / 2, fc=col, ec="k", zorder=4))
        if i < len(pegs) - 1:                                # the 15 spacer you set between screws (then remove)
            a1.add_patch(plt.Rectangle((p[0] + PEG / 2, p[1] - 1.2), SPACER, 2.4, fc=col, alpha=.25, ec=col, ls="--", zorder=2))
    a1.plot([], [], "o", color=col, label=lab)
xs, ys = zip(*[rot(p) for p in stair])
a1.plot(xs, ys, "-", color="0.15", lw=2, label="wire (wound round the pegs)")
a1.annotate("", (A[1][0], ys_a + 4), (A[0][0], ys_a + 4), arrowprops=dict(arrowstyle="<->"))
a1.text((A[0][0] + A[1][0]) / 2, ys_a + 5, f"{P:g} c-c (15 spacer + 3 screw)", ha="center", fontsize=8)
a1.annotate("", (B[0][0], ys_b - 3), (A[0][0], ys_b - 3), arrowprops=dict(arrowstyle="<->", color="firebrick"))
a1.text((A[0][0] + B[0][0]) / 2, ys_b - 7, f"{B[0][0] - A[0][0]:.2f} c-c\n({B[0][0] - A[0][0] - PEG:.2f} gap)", ha="center", fontsize=8, color="firebrick")
p0, p1, p2 = rot(stair[2]), rot(stair[3]), rot(stair[4])
a1.text((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + 2, f"tread {ACROSS:g}", fontsize=8, rotation=math.degrees(ang), ha="center")
a1.text((p1[0] + p2[0]) / 2 + 2, (p1[1] + p2[1]) / 2, f"riser {DOWN:.2f}", fontsize=8, rotation=math.degrees(ang) - 90, va="center")
a1.plot([], [], "s", color="0.6", alpha=.4, label="15 spacers between screws (set, tighten, remove)")
a1.set_aspect("equal"); a1.grid(alpha=.25); a1.legend(loc="lower right", fontsize=8, ncol=2)
a1.set_xlim(-5, B[-1][0] + 8); a1.set_ylim(-22, 16)
a1.set_title(f"THE JIG (looking along the screws): two combs, screws {P:g} c-c, comb B {B[0][0] - A[0][0]:.2f} along from A.\n"
             f"Wind the wire round the pegs alternately: a {ACROSS:g} x {DOWN:.2f} stair (the combs run along its diagonal)", fontsize=10)
a1.text(0, -11, f"spiral laps: space them with a 13 mm block (e.g. 5 x ply3) -> centres {ACROSS:g} apart.\nA 15 mm block makes "
        f"them 17.05 apart: too flat for this comb", fontsize=8, color="0.25")
# ---- 2: the spiral cross-section the stair makes
laps = [(-k * ACROSS, -k * DOWN) for k in range(5)]
for k, (x, y) in enumerate(laps):
    a2.add_patch(plt.Circle((x, y), WIRE / 2, fc="k", zorder=4))
    a2.text(x + 1.5, y - 3.5, f"lap {k}", fontsize=8)
# ball between lap 2 (support, below/inside) and lap 1 (guard, one step out and up)
sx, sy = laps[2]; gx, gy = laps[1]
mx, my = (sx + gx) / 2, (sy + gy) / 2
d = math.hypot(gx - sx, gy - sy); h = math.sqrt(rho * rho - (d / 2) ** 2)
nx, ny = -(gy - sy) / d, (gx - sx) / d
if ny < 0: nx, ny = -nx, -ny
cx, cy = mx + nx * h, my + ny * h
a2.add_patch(plt.Circle((cx, cy), BALL / 2, fc="steelblue", alpha=.45))
a2.plot([cx, sx], [cy, sy], "r-", lw=1); a2.plot([cx, gx], [cy, gy], "g-", lw=1)
a2.plot([cx - 12, cx + 12], [cy, cy], ":", color="0.4", lw=.8)
x3, y3 = laps[3]; x2, y2 = laps[2]
a2.annotate("", (x2, y3 - 6), (x3, y3 - 6), arrowprops=dict(arrowstyle="<->"))
a2.text((x2 + x3) / 2, y3 - 10, f"{ACROSS:g} c-c in plan  ({ACROSS - WIRE:.2f} gap between wires)", ha="center", fontsize=8)
a2.annotate("", (x2 + 4, y2), (x2 + 4, y3), arrowprops=dict(arrowstyle="<->"))
a2.text(x2 + 5, (y2 + y3) / 2, f"{DOWN:.2f}\ndown", fontsize=8, va="center")
a2.annotate("", (laps[4][0], laps[4][1]), (laps[3][0], laps[3][1]), arrowprops=dict(arrowstyle="<->", color="purple"))
a2.text((laps[3][0] + laps[4][0]) / 2 - 2, (laps[3][1] + laps[4][1]) / 2 + 3, f"{P:g} c-c along the slope\n(= the comb's screw pitch)",
        fontsize=8, color="purple", ha="right")
a2.set_aspect("equal"); a2.grid(alpha=.25)
a2.set_xlim(-5 * ACROSS - 20, 25); a2.set_ylim(-5 * DOWN - 15, 22)
a2.set_xlabel("radius (mm; the spiral's centre is to the left)")
a2.set_title(f"THE SPIRAL (section through the laps): each wire lap is the support (red) under one ball and the guard (green) "
             f"beside the next.\nLap CENTRES {ACROSS:g} apart in plan (the flat spiral's pitch), {DOWN:.2f} down per lap, "
             f"cone {math.degrees(ang):.1f} deg", fontsize=10)
plt.tight_layout()
out = Path(__file__).resolve().parent.parent / "views" / "spiral_comb_drawing.png"
plt.savefig(out, dpi=80)
print(out.name, f"down {DOWN:.3f}, offset {B[0][0] - A[0][0]:.3f}, rows {ys_b - ys_a:.3f}")
