#!/usr/bin/env python3
"""every pickup2 cut part's outline (as cut, mm), one panel each -> views/pickup2_parts_sheet.png"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup2_parts as PP  # noqa: E402

ps, d = PP.parts()
seen, uniq = set(), []
for q in ps:
    if q.stock or (q.name in seen and q.name not in ("pk2_keeper",)):
        continue
    if q.name in seen:
        continue
    seen.add(q.name)
    uniq.append((q, sum(1 for r in ps if r.name == q.name)))
n = len(uniq)
cols = 4
rows = (n + cols - 1) // cols
fig, axs = plt.subplots(rows, cols, figsize=(4.2 * cols, 3.6 * rows))
for ax, (q, cnt) in zip(axs.ravel(), uniq):
    g = q.geom
    x, y = g.exterior.xy
    ax.fill(x, y, color=q.color, ec="k", lw=0.7)
    for ring in g.interiors:
        x, y = ring.xy
        ax.fill(x, y, color="white", ec="k", lw=0.7)
    b = g.bounds
    ax.set_title(f"{q.name} x{cnt}  ({b[2] - b[0]:.1f} x {b[3] - b[1]:.1f} mm, {q.thick:.2f} thick)", fontsize=8)
    ax.set_aspect("equal")
    ax.tick_params(labelsize=6)
    ax.grid(alpha=0.3)
for ax in axs.ravel()[n:]:
    ax.axis("off")
fig.suptitle("pickup2 cut parts (mm, as cut; slots from where the parts actually cross)", fontsize=10)
fig.tight_layout()
out = HERE.parent / "views" / "pickup2_parts_sheet.png"
fig.savefig(out, dpi=130)
print(out)
