#!/usr/bin/env python3
"""Outcome of every knock variant tried in knock3d, per swing (numbers from the logged sweeps) ->
views/pickup2_variants.png"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
swings = [277, 305, 500, 610]
# (variant, [(outcome, landing rel x or None) per swing]); outcome: ok / far / lost
rows = [
    ("ply finger + 110 cups (old)", [("ok", None)] * 4),
    ("T, bare stem at +6", [("far", 96), ("far", 90), ("far", 197), ("far", 228)]),
    ("T + tooth, sleeved", [("ok", 36), ("ok", 39), ("far", 71), ("far", 88)]),
    ("T + tooth + sloped hood", [("lost", None), ("lost", None), ("ok", 10), ("ok", 11)]),
    ("T + tooth + FLAT LID", [("ok", 25), ("ok", 26), ("ok", 34), ("ok", 41)]),
    ("ring snag +-30", [("ok", 32), ("ok", 12), ("lost", None), ("lost", None)]),
    ("ring snag +-40", [("lost", None)] * 4),
]
col = {"ok": "#2e9d57", "far": "#e0a030", "lost": "#d23c3c"}
fig, ax = plt.subplots(figsize=(10, 4.2))
for i, (name, outs) in enumerate(rows):
    for j, (o, x) in enumerate(outs):
        ax.add_patch(plt.Rectangle((j, len(rows) - 1 - i), 0.95, 0.9, color=col[o]))
        ax.text(j + 0.47, len(rows) - 1 - i + 0.45, (f"{o}" + (f"\nx {x}" if x is not None else "")), ha="center",
                va="center", fontsize=8, color="white")
ax.set_xlim(0, 4)
ax.set_ylim(0, len(rows))
ax.set_xticks([j + 0.47 for j in range(4)])
ax.set_xticklabels([f"+-{s}" for s in swings])
ax.set_yticks([len(rows) - 1 - i + 0.45 for i in range(len(rows))])
ax.set_yticklabels([r[0] for r in rows], fontsize=8)
ax.set_title("Knock variants in the 3D contact sim (2020 nub): ok = drops where a compact catch gets it (x = where it "
             "passes the 2020's bottom, rig mm); far = needs a big catch; lost", fontsize=8)
fig.tight_layout()
fig.savefig(HERE.parent / "views" / "pickup2_variants.png", dpi=110)
print("ok")
