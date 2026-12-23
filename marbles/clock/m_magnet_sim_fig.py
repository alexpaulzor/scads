#!/usr/bin/env python3
"""Results chart of the queue-position sweep + front/top stills of one run around the queue end.
    python3 m_magnet_sim_fig.py OUT.png SWING key=val ..."""
import glob
import math
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_parts as MP  # noqa: E402
import m_magnet_sim as S  # noqa: E402

out, sw = sys.argv[1], float(sys.argv[2])
kw = {k: float(v) for k, v in (a.split("=") for a in sys.argv[3:])}
fig = plt.figure(figsize=(19, 9))
# --- chart
a = fig.add_subplot(2, 4, 1)
rows = []
for f in sorted(glob.glob("/tmp/claude-0/s/066910305780/scratchpad/mg_*.txt")):
    m = re.search(r"mg_(\d+)_MAG_F_(\d+)_H_GAP_(\d+)_Y_GAP_(\d+)", f)
    l = open(f).readline()
    got = int("magnet +27" in l) + int("magnet -27" in l)
    lost = l.count("gone")
    rows.append((m.group(1), m.group(2), m.group(3), m.group(4), got, lost))
cols = sorted({(r[0], r[1]) for r in rows}); rws = sorted({(r[2], r[3]) for r in rows}, key=lambda t: (int(t[0]), int(t[1])))
grid = np.full((len(rws), len(cols)), np.nan)
for r in rows:
    i, j = rws.index((r[2], r[3])), cols.index((r[0], r[1]))
    grid[i, j] = 0 if (r[4] == 2 and r[5] == 0) else (1 if r[5] <= 1 and r[4] == 2 else 2)
    a.text(j, i, f"{r[4]}/2 fed\n{r[5]} lost", ha="center", va="center", fontsize=7)
a.imshow(grid, cmap=matplotlib.colors.ListedColormap(["#9fd39f", "#f3d27a", "#ee8f8f"]), vmin=0, vmax=2)
a.set_xticks(range(len(cols)), [f"swing {c[0]}\nhold {c[1]}x" for c in cols], fontsize=7)
a.set_yticks(range(len(rws)), [f"{r[0]} lower,\n{r[1]} out" for r in rws], fontsize=7)
a.set_title("queue-end position sweep (one cycle each)\ngreen = both lanes fed, nothing lost", fontsize=9)
# --- one run's stills
r = S.run(sw, **kw)
d = MP.derived(dict(MP.C, **{k: kw[k] for k in ("H_GAP", "Y_GAP") if k in kw}))
Q = d["Q"]
H = r["hist"]
picks = [0] + [int(i) for i in np.linspace(1, len(H) - 1, 6)]
for k, idx in enumerate(picks[1:]):
    t, thd, s, pos = H[idx]
    a = fig.add_subplot(2, 4, 2 + k if k < 3 else 2 + k)
    th = math.radians(thd); cs, sn = math.cos(th), math.sin(th)
    for xl in (27.0, -27.0):
        z = d["Z_BALL"][xl] + s
        px = sn * (MP.PIV - z) + cs * xl; pz = MP.PIV - (cs * (MP.PIV - z) - sn * xl)
        a.add_patch(Rectangle((px - 8, pz - 6.5), 16, 13, fc="dimgray", alpha=0.5))
        a.text(px - 6, pz + 8, f"{xl:+.0f}", fontsize=7)
    a.add_patch(Rectangle((Q[0] - 6, d["RAIL_TOP"] - 10), 12, 10, fc="silver", ec="k"))
    for i, p in enumerate(pos):
        a.add_patch(Circle((p[0], p[2]), MP.R, fc="steelblue" if i == 0 else "lightsteelblue", ec="k", alpha=0.85))
        a.text(p[0] - 2, p[2] - 2, str(i), fontsize=7)
    a.set_aspect("equal"); a.set_xlim(Q[0] - 90, Q[0] + 110); a.set_ylim(Q[2] - 60, Q[2] + 70); a.grid(alpha=0.3)
    a.set_title(f"theta {thd:+.1f} ({'out' if idx < len(H) / 2 else 'back'} pass)", fontsize=8)
fig.suptitle(f"Magnet-on-M grab sim. Stills: swing {sw:g} {kw}, FRONT view (world, around the queue end; magnets dark grey, "
             f"lane labels above). Outcome: " + "; ".join(f"ball {i}: {w}" for i, w in enumerate(r["res"])), fontsize=9)
fig.tight_layout(); fig.savefig(out, dpi=90)
print(out)
