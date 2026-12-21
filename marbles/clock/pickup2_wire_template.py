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
    "A  lid y-bar + web run (one straight)": [s for s in segs if s.name in ("lid y-bar",)] +
                                            [s for s in segs if s.name == "stem on web" and abs(s.a[0] - s.b[0]) < 1e-6],
    "B  stem": [s for s in segs if s.name == "T stem"],
    "C  riser (stem -> A)": [s for s in segs if s.name == "stem riser"],
    "D  crossbar": [s for s in segs if s.name == "T bar"],
    "E  tooth": [s for s in segs if s.name == "T tooth"],
    "F  lid wire (x2)": [s for s in segs if s.name == "lid" and s.a[1] == p["HOOD_Y"][0]],
}
rows = []
for k, ss in pieces.items():
    L = sum(np.linalg.norm(s.b - s.a) for s in ss)
    rows.append((k, L))
tie = [s for s in segs if s.name in ("tie-off",) or (s.name == "stem on web" and abs(s.a[0] - s.b[0]) > 1e-6)]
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
for (x, y, t) in [(0, -(-79 - d["y_exit"]), "A x F"), (0, -(-72 - d["y_exit"]), "A x F"),
                  (0, -(d["web_y0"] - d["y_exit"]), "B/C/A"), (0, -(-85.02 - d["y_exit"]), "B x D"),
                  (0, -(-75.5 - d["y_exit"]), "E under B")]:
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
txt = ["CUT LIST (14ga, 2.05 mm; straight pieces, solder at the dots):"]
txt += [f"  {k:42s} {L:6.1f} mm" for k, L in rows]
txt += [f"  tie-off tail on A's end (Alex's last mile)  ~{Ltie + 5:5.1f} mm: jog 2.3 to the web's side, down 6,",
        "      through the spine's 2.4 hole, bend over",
        "SLEEVE (heat-shrink) D, E and B's front 10 mm: the sim's wire restitution 0.2 assumes it (UNMEASURED)",
        f"LID F: {p['HOOD_Y'][1] - p['HOOD_Y'][0]:.0f} apart, centred on A; flat (sim rises 0.5 over 41: ignore)",
        f"HEIGHTS over the waiting ball's centre: B, D {p['T_H']:.1f}; A, F {d['c'] + P2.R + 1 + 1.025 - d['c']:.2f}; "
        f"E's tip {-p['T_TOOTH']:.1f}"]
fig.text(0.07, 0.04, "\n".join(txt), family="monospace", fontsize=7.5, va="bottom")
fig.suptitle("pickup2 wire T + tooth + lid: solder template (1:1 on letter, print at 100%)", fontsize=10, y=0.98)
out = HERE.parent / "views" / "pickup2_wire_template"
fig.savefig(str(out) + ".pdf")
fig.savefig(str(out) + ".png", dpi=110)
print(out, rows, Ltie)
