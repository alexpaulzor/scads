#!/usr/bin/env python3
"""Rocker tipper: side views (loaded / unloaded) of the geometry tried in MuJoCo + the back-length x counterweight
results. -> views/rocker_tipper.png"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon

HERE = Path(__file__).resolve().parent
R, rc = 9.525, 1.3
TILT, PDZ, PDY, BACK, FRONT = 18.0, 5.0, -2.5, 14.0, 3.0
S = "/tmp/claude-0/s/066910305780/scratchpad"
zc0 = -math.sqrt((R + rc) ** 2 - 16)
tl = math.radians(TILT)
zline = lambda y: zc0 - y * math.tan(tl)
n = np.array([math.sin(tl), math.cos(tl)])
P = np.array([PDY, zline(PDY)]) - PDZ * n
zu = P[1] + PDZ
fig = plt.figure(figsize=(17, 6.5))
for k, (lab, ang) in enumerate((("LOADED: tip ball on the rocker; its back end rises = the pawl", 0.0),
                                ("UNLOADED: counterweight levels it; the next ball rolls on", TILT))):
    a = fig.add_subplot(1, 3, 1 + k)
    rot = lambda p: P + np.array([[math.cos(math.radians(ang)), -math.sin(math.radians(ang))],
                                  [math.sin(math.radians(ang)), math.cos(math.radians(ang))]]) @ (p - P)
    e0, e1 = rot(np.array([-BACK, zline(-BACK)])), rot(np.array([FRONT, zline(FRONT)]))
    a.plot([e0[0], e1[0]], [e0[1], e1[1]], color="peru", lw=2 * rc * 2.2, solid_capstyle="round")
    body = [rot(np.array(q)) for q in ((-BACK, zline(-BACK)), (FRONT, zline(FRONT)), (FRONT, zline(FRONT) - 8), (-BACK, zline(-BACK) - 8))]
    a.add_patch(Polygon(body, fc="burlywood", ec="k", alpha=0.5))
    cw = rot(P + np.array([-8.0, -2.0]) - P + P)
    a.plot(*P, "ko"); a.text(P[0] + 0.8, P[1] - 2.5, "pivot (M3)", fontsize=7)
    a.add_patch(Circle(rot(np.array([P[0] - 8, P[1] - 2])), 2, fc="k")); a.text(*(rot(np.array([P[0] - 8, P[1] - 2])) + [-6, -5]), "washers", fontsize=7)
    a.plot([-60, -BACK - 0.6], [zu, zu + 0], color="silver", lw=5); a.text(-58, zu - 4, "fixed rails", fontsize=7)
    a.add_rectangle = None
    a.add_patch(Polygon([(7.5, zc0 - 8), (10.1, zc0 - 8), (10.1, -4.5), (7.5, -4.5)], fc="sienna"))
    if ang == 0.0:
        a.add_patch(Circle((0, 0), R, fc="steelblue", ec="k", alpha=0.8)); a.text(-2, -1, "0", color="w")
        dd = math.sqrt((R + rc) ** 2 - 16); zb1 = zu - zc0; dz = zb1 - e0[1]
        c1 = (e0[0] - math.sqrt(max(dd * dd - dz * dz, 0)), zb1)
        a.add_patch(Circle(c1, R, fc="lightsteelblue", ec="k")); a.text(c1[0] - 2, c1[1] - 1, "1")
        a.annotate("next ball pushes here:\nthe push line runs ~through\nthe pivot (no leverage)", e0, (-60, 22), fontsize=7,
                   arrowprops=dict(arrowstyle="->"))
    else:
        a.add_patch(Circle((-12, zu - zc0), R, fc="lightsteelblue", ec="k")); a.text(-14, zu - zc0 - 1, "1")
    a.set_aspect("equal"); a.set_xlim(-62, 22); a.set_ylim(zc0 - 14, 22); a.grid(alpha=0.3)
    a.set_title(lab, fontsize=9); a.set_xlabel("y (toward the stop), mm from the tip spot")
a = fig.add_subplot(1, 3, 3)
backs, cws = (13.75, 14.0, 14.25, 14.5), (0.5, 0.7, 0.85)
g = np.zeros((len(backs) * len(cws), 3)); labels = []
for i, (b, cw) in enumerate([(b, c) for b in backs for c in cws]):
    labels.append(f"back {b}, cw {cw}")
    for j, sw in enumerate((277, 360, 440)):
        l = open(f"{S}/rk_{b}_{cw}_{sw}.txt").readline()
        fed = int("magnet +27" in l) + int("magnet -27" in l); lost = l.count("gone")
        g[i, j] = 0 if (fed == 2 and lost == 0) else (1 if lost == 0 else 2)
        a.text(j, i, f"{fed}/2, {lost} lost", ha="center", va="center", fontsize=7)
a.imshow(g, cmap=matplotlib.colors.ListedColormap(["#9fd39f", "#f3d27a", "#ee8f8f"]), vmin=0, vmax=2, aspect="auto")
a.set_xticks(range(3), ["277", "360", "440"]); a.set_yticks(range(len(labels)), labels, fontsize=7)
a.set_title("MuJoCo: red = queue overruns the pawl (balls lost)\nyellow = rocker LOCKS (friction), next ball never fed", fontsize=9)
fig.suptitle("Rocker tipper (tilt 18, pivot 2.5 behind / 5 under the tip ball): a 0.5 mm window between overrun and "
             "friction lock - too sharp for hand-cut ply", fontsize=10)
fig.tight_layout(); out = HERE.parent / "views" / "rocker_tipper.png"; fig.savefig(out, dpi=95); print(out)
