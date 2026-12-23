#!/usr/bin/env python3
"""Summary figure of the grab sims: results tables (hand sim vs MuJoCo) + MuJoCo stills (side view across the queue,
world) of the run that shows the remaining failure (swing 360, tipper 0.2 s, socket). -> views/m_magnet_report.png"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_mj as J  # noqa: E402
import m_magnet_parts as MP  # noqa: E402
import m_magnet_sim as S  # noqa: E402

R, PIV = MP.R, MP.PIV
d = MP.derived(); Q = d["Q"]


def score(res):
    fed = int(any("magnet +27" in r for r in res)) + int(any("magnet -27" in r for r in res))
    return fed, sum(r == "gone" for r in res)


cases = [("no tipper", dict()), ("tipper 0.1 s", dict(TIPPER=1, T_REL=0.1)), ("tipper 0.2 s", dict(TIPPER=1, T_REL=0.2))]
swings = (277, 360, 440)
fig = plt.figure(figsize=(19, 11))
for k, (lab, fn) in enumerate((("hand sim (sliding contact, corrected rails), hold 40x", lambda sw, kw: S.run(sw, MAG_F=40, **kw)),
                              ("MuJoCo (rolling contact, socket hole), hold 40x", lambda sw, kw: J.run(sw, MAG_F=40, SOCKET=6, **kw)))):
    a = fig.add_subplot(2, 4, 1 + 4 * k)
    g = np.zeros((len(cases), len(swings)))
    for i, (cl, kw) in enumerate(cases):
        for j, sw in enumerate(swings):
            fed, lost = score(fn(sw, kw)["res"])
            g[i, j] = 0 if (fed == 2 and lost == 0) else (1 if fed == 2 else 2)
            a.text(j, i, f"{fed}/2 fed\n{lost} lost", ha="center", va="center", fontsize=8)
    a.imshow(g, cmap=matplotlib.colors.ListedColormap(["#9fd39f", "#f3d27a", "#ee8f8f"]), vmin=0, vmax=2)
    a.set_xticks(range(3), [f"swing {s}" for s in swings], fontsize=8); a.set_yticks(range(3), [c[0] for c in cases], fontsize=8)
    a.set_title(lab, fontsize=9)
# MuJoCo stills: SIDE view across the queue (y-z) and FRONT (x-z), at moments
r = J.run(360, MAG_F=40, SOCKET=6, TIPPER=1, T_REL=0.2)
H = r["hist"]
want = [(8.6, "out"), (17.0, "out"), (19.9, "turn"), (17.2, "back"), (13.7, "back"), (10.8, "back")]
k = 0
for thw, ph in want:
    half = len(H) // 2
    rng = range(0, half) if ph == "out" else (range(half - 3, half + 3) if ph == "turn" else range(half, len(H)))
    idx = min(rng, key=lambda i: abs(H[i][1] - thw))
    t, th, s, P = H[idx]
    a = fig.add_subplot(2, 4, [2, 3, 4, 6, 7, 8][k]); k += 1
    a.add_patch(Rectangle((30, -80), 5.26, 160, fc="khaki", ec="k", alpha=0.6)); a.text(31, 70, "M", fontsize=8)
    a.add_patch(Rectangle((Q[1] - 150, d["RAIL_TOP"] - 6), 152, 6, fc="silver", ec="k"))
    a.add_patch(Rectangle((Q[1] + 8, d["RAIL_TOP"] - 6), 2.63, d["STOP_TOP"] - d["RAIL_TOP"] + 6, fc="sienna", ec="k"))
    a.add_patch(Rectangle((Q[1] - R - 0.3 - 2.63, Q[2] - 12), 2.63, 10, fc="tab:brown", ec="k", alpha=0.6))
    for i, p in enumerate(P):
        near = abs(p[0] - Q[0]) < 30
        a.add_patch(Circle((p[1], p[2]), R, fc=("steelblue" if near else "none"), ec="k", ls="-" if near else ":", alpha=0.85))
        a.text(p[1] - 2, p[2] - 2, f"{i}" + ("" if near else f"\n(x{p[0] - Q[0]:+.0f})"), fontsize=7)
    a.set_aspect("equal"); a.set_xlim(Q[1] - 70, Q[1] + 45); a.set_ylim(Q[2] - 25, Q[2] + 45); a.grid(alpha=0.3)
    a.set_title(f"theta {th:+.1f} ({'out' if idx < half else 'back'} pass)", fontsize=9)
    a.set_xlabel("y (queue -> M)")
fig.suptitle("Magnet-on-M grab. Top row: my corrected sim. Bottom: MuJoCo. Stills: MuJoCo, swing 360, tipper 0.2 s, "
             "SIDE view across the queue (balls dotted = away from the queue end, with their x offset). Brown thin = pawl, "
             "dark brown = stop post. Ball 1, released by the tipper, rolls in fast and hops the LOW stop post, then is lost.",
             fontsize=9)
fig.tight_layout()
out = HERE.parent / "views" / "m_magnet_report.png"
fig.savefig(out, dpi=90); print(out)
