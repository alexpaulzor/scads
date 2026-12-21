#!/usr/bin/env python3
"""1:1 solder template for pickup2's wire T + tooth + lid (14ga, the segments knock3d collides with), as STRAIGHT
pieces soldered together (no jig radii needed), plus the tie-off end through the spine's 2.4 hole.
-> views/pickup2_wire_template.pdf (print at 100%, check the 50 mm bar) + .png preview"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import knock3d as K3  # noqa: E402
import pickup2 as P2  # noqa: E402

p = dict(P2.P)
d = P2.derived(p)
segs = [b for b in K3.build_rig(p, d) if isinstance(b, K3.Seg)]
# cut list: merge collinear touching segments of the same family into straight pieces
pieces = {
    "1  MUSIC WIRE, one bent piece: tooth+stem+riser+web run": [x for x in segs if x.name in
                                                              ("w1 tooth", "w1 stem", "w1 riser", "w1 on web")],
    "2a y-bar + drop (bare)": [x for x in segs if x.name in ("w2 y-bar", "w2 drop")],
    "2b crossbar (bare)": [x for x in segs if x.name == "w2 crossbar"],
    "2c lid wire (x2, bare)": [x for x in segs if x.name == "w2 lid" and x.a[1] == p["HOOD_Y"][0]],
}
rows = []
for k, ss in pieces.items():
    L = sum(np.linalg.norm(s.b - s.a) for s in ss)
    rows.append((k, L))
tie = [s for s in segs if s.name == "w1 tie-off"]
Ltie = sum(np.linalg.norm(s.b - s.a) for s in tie)

MM = 1 / 25.4
fig = plt.figure(figsize=(8.5, 11))
# top view (x right, -y up = toward the frame up the page), 1:1
ax = fig.add_axes([0.07, 0.62, 150 * MM / 8.5, 53 * MM / 11])
ax.set_xlim(-75, 75)
ax.set_ylim(-8, 45)
for s in segs:
    ax.plot([s.a[0], s.b[0]], [-(s.a[1] - d["y_exit"]), -(s.b[1] - d["y_exit"])], color="orangered",
            lw=72 * 2.05 * MM, solid_capstyle="round")
ax.set_title("TOP VIEW 1:1 (mm; y = 0 at the spine's exit end, up = toward the frame)", fontsize=8)
ax.set_aspect("equal")
ax.grid(alpha=0.3)
ax.tick_params(labelsize=6)
ax.plot([-70, -20], [40, 40], "k-", lw=2)
ax.text(-45, 41.5, "50 mm: check after printing", ha="center", fontsize=7)
for (x, y, t) in [(0, -(p["HOOD_Y"][0] - d["y_exit"]), "2a x 2c"), (0, -(p["HOOD_Y"][1] - d["y_exit"]), "2a x 2c"),
                  (0, -(d["web_y0"] - d["y_exit"]), "2a on 1 (riser top)"), (0, -(d["yb"] - d["y_exit"]), "2a drop x 2b"),
                  (0, -(d["q"][0][0] - d["y_exit"]), "1: tooth bend")]:
    ax.plot(x, y, "ko", ms=3)
    ax.annotate(t, (x, y), (x + 6, y + 2), fontsize=6)
# side view (y right toward the column, z up), 1:1
ax2 = fig.add_axes([0.07, 0.40, 90 * MM / 8.5, 20 * MM / 11])
for s in segs:
    ax2.plot([s.a[1] - d["y_exit"], s.b[1] - d["y_exit"]], [s.a[2] - d["c"], s.b[2] - d["c"]], color="orangered",
             lw=72 * 2.05 * MM, solid_capstyle="round")
ax2.add_patch(plt.Circle((d["nub_end"] - P2.R - d["y_exit"], 0), P2.R, color="steelblue", alpha=0.4))
ax2.set_xlim(-70, 20)
ax2.set_ylim(-5, 15)
ax2.set_aspect("equal")
ax2.grid(alpha=0.3)
ax2.tick_params(labelsize=6)
ax2.set_title("SIDE VIEW 1:1 (y, z from the waiting ball's centre; blue: the ball)", fontsize=8)
txt = ["CUT LIST (14ga, 2.05 mm; dots: joints on wire 2 and where 2 meets 1):"]
txt += [f"  {k:42s} {L:6.1f} mm" for k, L in rows]
txt += [f"  1's tie-off tail ~{Ltie + 5:5.1f} mm: lash 1 through BOTH 2.4 web holes (5 under its top) + epoxy",
        "  wire 1 carries the knock (~30 N at swing 610): MUSIC WIRE, bent, no solder in it (red team)",
        "  wire 2 carries only the queue (grams): silver-solder its joints, and to 1 at the riser's top",
        f"SLEEVE (heat-shrink, r {p['SLEEVE_R']}) wire 1's tooth and stem only; crossbar 2b stays BARE",
        f"CROSSBAR at y {d['yb']:.2f} (mid-window {d['yb_win'][0]:.2f}..{d['yb_win'][1]:.2f}): +-{(d['yb_win'][1] - d['yb_win'][0]) / 2:.1f} each way",
        f"HEIGHTS over the waiting ball's centre: 1's stem, 2b {d['zb'] - d['q'][0][1]:.2f}; lid, y-bar "
        f"{d['c'] + P2.R + 1 + p['GATE_WIRE'] / 2 - d['q'][0][1]:.2f}; tooth tip {-p['T_TOOTH']:.1f}"]
fig.text(0.07, 0.04, "\n".join(txt), family="monospace", fontsize=7.5, va="bottom")
fig.suptitle("pickup2 wire T + tooth + lid: solder template (1:1 on letter, print at 100%)", fontsize=10, y=0.98)
out = HERE.parent / "views" / "pickup2_wire_template"
fig.savefig(str(out) + ".pdf")
fig.savefig(str(out) + ".png", dpi=110)
print(out, rows, Ltie)
