#!/usr/bin/env python3
"""How much wire a WIRE marble spiral takes (no G-code: sizing only).
Two shapes, same track:
  STEPPED SPIRAL (Alex's stair-zigzag idea): a flat Archimedean spiral that drops STEP_H per lap; laps P apart in plan
    (they can't nest under each other in wire), from the outer radius in to R_IN (the exit). Supports: K radial
    stair-zigzags, every step the same (P across, STEP_H down), so one zigzag bending jig serves every level.
  HELIX TOWER: constant diameter, rising HELIX_H per turn; supports: K straight vertical posts.
Track (assumed): 3 wires per lap = 2 rails under the ball + 1 guard wire on the outside (the ball is pushed out).
    python3 marbles/clock/spiral_wire_chart.py      # table on stdout + views/spiral_wire_chart.png
"""
import math
from pathlib import Path

BALL, WIRE = 19.05, 2.05
WIRES_PER_LAP = 3
P_MIN = 24.0          # lap to lap in plan: ball 19.05 + wire + ~3 clearance (assumed)
R_IN = 45.0           # innermost lap radius (the exit)
STEP_H = 15.0         # drop per lap, stepped spiral (as the current stairs' RISE)
HELIX_H = 32.0        # rise per turn, helix tower: ball + wire + rails + clearance (assumed)
K = 4                 # supports
EXTRA = 1.15          # +15 % for solder overlaps, tails, offcuts
G_PER_M = math.pi * (WIRE / 2) ** 2 * 7.85        # steel g per m of 2.05 wire


def stepped(d_out, n):
    """(wire m, lap pitch) for a stepped spiral of outer diameter d_out with n laps, or None if laps < P_MIN apart"""
    r_out = d_out / 2
    p = (r_out - R_IN) / max(n - 1, 1) if n > 1 else 0
    if n > 1 and p < P_MIN:
        return None
    rails = WIRES_PER_LAP * sum(2 * math.pi * (r_out - k * p) for k in range(n))
    sup = K * n * (p + STEP_H)
    return (rails + sup) * EXTRA / 1000, p


def helix(d, n):
    rails = WIRES_PER_LAP * n * math.hypot(math.pi * d, HELIX_H)
    sup = K * (n * HELIX_H + 50)
    return (rails + sup) * EXTRA / 1000


DIAS = (200, 250, 300, 350, 400, 500)
LEVELS = (3, 4, 5, 6, 8, 10)

if __name__ == "__main__":
    print(f"2.05 steel wire: {G_PER_M:.1f} g per m")
    print("STEPPED SPIRAL: wire m (lap pitch mm); '-' = laps closer than", P_MIN)
    print("D \\ levels " + "".join(f"{n:>13}" for n in LEVELS))
    rows_s = []
    for d in DIAS:
        cells = []
        for n in LEVELS:
            r = stepped(d, n)
            cells.append("-" if r is None else f"{r[0]:.1f} ({r[1]:.0f})")
        rows_s.append(cells)
        print(f"{d:>10} " + "".join(f"{c:>13}" for c in cells))
    print(f"HELIX TOWER: wire m (height {HELIX_H:g} per turn)")
    rows_h = []
    for d in DIAS:
        cells = [f"{helix(d, n):.1f}" for n in LEVELS]
        rows_h.append(cells)
        print(f"{d:>10} " + "".join(f"{c:>13}" for c in cells))

    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(2, 1, figsize=(11, 8.5))
    for ax, rows, title in ((axs[0], rows_s, f"STEPPED SPIRAL (flat, {STEP_H:g} drop per lap, laps >= {P_MIN:g} apart, exit r {R_IN:g}, "
                                             f"{K} stair-zigzag supports): wire in m (lap pitch mm)"),
                            (axs[1], rows_h, f"HELIX TOWER (constant diameter, {HELIX_H:g} rise per turn, {K} straight posts): wire in m")):
        ax.axis("off")
        t = ax.table(cellText=rows, rowLabels=[f"D {d}" for d in DIAS], colLabels=[f"{n} levels" for n in LEVELS], loc="center", cellLoc="center")
        t.scale(1, 1.6); t.set_fontsize(10)
        for (i, j), c in t.get_celld().items():
            if i > 0 and j >= 0 and rows[i - 1][j] == "-":
                c.set_facecolor("0.88")
        ax.set_title(title, fontsize=10)
    fig.suptitle(f"Wire for a wire marble spiral: {WIRES_PER_LAP} wires per lap (2 rails + outer guard), +{(EXTRA - 1) * 100:.0f}% for "
                 f"overlaps; 2.05 steel = {G_PER_M:.1f} g/m", fontsize=11)
    plt.tight_layout()
    out = Path(__file__).resolve().parent.parent / "views" / "spiral_wire_chart.png"
    plt.savefig(out, dpi=80); print(out.name)
