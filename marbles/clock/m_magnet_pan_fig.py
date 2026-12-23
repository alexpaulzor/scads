#!/usr/bin/env python3
"""Flat-pan result: robustness table + MuJoCo side-view stills of the clean case. -> views/m_magnet_pan.png"""
import glob
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_mj as J  # noqa: E402
import m_magnet_parts as MP  # noqa: E402

R = MP.R; d = MP.derived(); Q = d["Q"]
S = "/tmp/claude-0/s/066910305780/scratchpad"
fig = plt.figure(figsize=(19, 10))
a = fig.add_subplot(2, 4, 1)
rows = [("baseline: pan 10, release 0.2 s,\nhold 40x, mu 0.3, slope 3", None)] + [(v.replace("_", " ", 1).replace("_", " "), v) for v in
        ("MAG_F_20", "MAG_F_80", "MU_0.2", "MU_0.5", "FLAT_LEN_8", "FLAT_LEN_12", "T_REL_0.15", "T_REL_0.25", "SLOPE_2", "SLOPE_5")]
g = np.zeros((len(rows), 3))
for i, (lab, v) in enumerate(rows):
    for j, sw in enumerate((277, 360, 440)):
        f = (f"{S}/fp_10_0_LIP_LEN_0_0.2_{sw}.txt" if v is None else f"{S}/rb_{v}_{sw}.txt")
        l = open(f).readline()
        fed = int("magnet +27" in l) + int("magnet -27" in l); lost = l.count("gone")
        g[i, j] = 0 if (fed == 2 and lost == 0) else 2
        a.text(j, i, "ok" if g[i, j] == 0 else f"{fed}/2, {lost} lost", ha="center", va="center", fontsize=7)
a.imshow(g, cmap=matplotlib.colors.ListedColormap(["#9fd39f", "#f3d27a", "#ee8f8f"]), vmin=0, vmax=2, aspect="auto")
a.set_xticks(range(3), ["277", "360", "440"]); a.set_yticks(range(len(rows)), [r[0] for r in rows], fontsize=7)
a.set_title("MuJoCo: one change at a time from the baseline", fontsize=9)
r = J.run(360, MAG_F=40, SOCKET=6, TIPPER=1, T_REL=0.2, FLAT_LEN=10)
H = r["hist"]; half = len(H) // 2
want = [(8.6, 0), (13.0, 0), (19.0, 0), (17.0, 1), (12.3, 1), (9.0, 1), (5.0, 1)]
for k, (thw, back) in enumerate(want):
    rng = range(0, half) if not back else range(half, len(H))
    idx = min(rng, key=lambda i: abs(H[i][1] - thw))
    t, th, s, P = H[idx]
    a = fig.add_subplot(2, 4, 2 + k)
    a.add_patch(Rectangle((30, Q[2] - 40), 5.26, 120, fc="khaki", ec="k", alpha=0.6))
    ys = [Q[1] - 150, Q[1] - 10, Q[1], Q[1] + 2]
    zs = [d["RAIL_TOP"] + 140 * 0.0524, d["RAIL_TOP"], d["RAIL_TOP"], d["RAIL_TOP"]]
    a.fill_between(ys, [z - 5 for z in zs], zs, color="silver")
    a.add_patch(Rectangle((Q[1] + 8, d["RAIL_TOP"] - 5), 2.63, d["STOP_TOP"] - d["RAIL_TOP"] + 5, fc="sienna"))
    pawl_up = any(e[1] == "close" for e in r["gate"])
    a.add_patch(Rectangle((Q[1] - R - 0.3 - 2.63, Q[2] - 12), 2.63, 10, fc="tab:brown", alpha=0.5))
    for i, p in enumerate(P):
        near = abs(p[0] - Q[0]) < 30
        a.add_patch(Circle((p[1], p[2]), R, fc="steelblue" if near else "none", ec="k", ls="-" if near else ":"))
        a.text(p[1] - 2, p[2] - 2, f"{i}" + ("" if near else f"\n(x{p[0] - Q[0]:+.0f})"), fontsize=7)
    a.set_aspect("equal"); a.set_xlim(Q[1] - 70, Q[1] + 45); a.set_ylim(Q[2] - 25, Q[2] + 45); a.grid(alpha=0.3)
    a.set_title(f"theta {th:+.1f} ({'back' if back else 'out'} pass)", fontsize=9); a.set_xlabel("y (queue -> M)")
fig.suptitle("Flat last pan (10 mm level before the stop) + tipper (release 0.2 s) + socket hole: MuJoCo, swing 360, "
             "SIDE view across the queue. Both lanes fed, nothing lost. Dotted balls = carried away (x offset).", fontsize=10)
fig.tight_layout()
out = HERE.parent / "views" / "m_magnet_pan.png"
fig.savefig(out, dpi=90); print(out)
