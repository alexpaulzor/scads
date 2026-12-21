#!/usr/bin/env python3
"""Where the knocked ball comes down (rig x, y as it passes the 2020's bottom level), per pusher variant and swing,
from knock3d sweeps (numbers copied from the runs logged in makeitso.log.md) -> views/pickup2_landing.png"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup2 as P2  # noqa: E402

d = P2.derived()
runs = {   # variant: [(swing, x, y)]  (knock3d, cups e 0.5, CUP_FAR_M 30)
    "T, bare stem at +6 (sleeved e 0.2)": [(277, 96.5, -67.1), (305, 90.0, -68.6), (500, 197.3, -83.2), (610, 228.3, -74.8)],
    "T + tooth, sleeved (e 0.2)": [(277, 35.6, -64.9), (305, 39.4, -65.2), (500, 71.1, -77.2), (610, 88.3, -71.0)],
    "T + tooth, bare (e 0.5)": [(277, 57.3, -64.2), (305, 64.3, -64.0), (500, 180.5, -85.6), (610, 140.2, -68.2)],
}
fig, ax = plt.subplots(figsize=(12, 5.5))
for sx in (1,):
    ax.add_patch(Rectangle((27 - 13, d["ramp_y"]), 26, 45, fc="teal", alpha=0.35, label="lane +x entry ramp (top end at y -50)"))
ax.add_patch(Rectangle((-10, -166), 20, 100.0, fc="#b0b0b8", alpha=0.6, label="2020 chute (fixed)"))
ax.add_patch(Rectangle((20, -92), 80, 40, fill=False, ec="#d08a3a", lw=2, ls="--", label="proposed wire grate (catch)"))
ax.plot([0], [d["nub_end"] - P2.R], "o", color="steelblue", ms=14, label="waiting ball")
mk = {"T, bare stem at +6 (sleeved e 0.2)": "x", "T + tooth, sleeved (e 0.2)": "o", "T + tooth, bare (e 0.5)": "s"}
for name, pts in runs.items():
    ax.plot([p[1] for p in pts], [p[2] for p in pts], mk[name], ms=8, label=name)
    for s, x, y in pts:
        ax.annotate(f"+-{s}", (x, y), xytext=(3, 3), textcoords="offset points", fontsize=7)
ax.set_xlim(-20, 240)
ax.set_ylim(-170, -40)
ax.set_aspect("equal")
ax.set_xlabel("rig x (mm, along the swing)")
ax.set_ylabel("lift y (mm, frame side down)")
ax.set_title("Where the knocked ball comes down relative to the rig (knock3d, 3D contact sim; no friction/spin)", fontsize=10)
ax.legend(fontsize=7, loc="lower right")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(HERE.parent / "views" / "pickup2_landing.png", dpi=100)
print(HERE.parent / "views" / "pickup2_landing.png")
