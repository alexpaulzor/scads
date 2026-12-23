#!/usr/bin/env python3
"""M-driven gate: (1) the cam plate on M (rig frame, front view) with the follower's track; (2) side view (y-z) of the
gate at the queue end: M plies, magnets, cam, follower roller, lever, pivot, pawl, rails, balls - pawl up / down;
(3) pawl height vs swing angle with the two magnets' passes. -> views/m_gate.png"""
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
import m_gate as MG  # noqa: E402
import m_magnet_parts as MP  # noqa: E402

g, d, c = MG.G, MP.derived(), MP.C
Q, R, T = d["Q"], MP.R, MP.T
prof = MG.cam_profile()
fig = plt.figure(figsize=(19, 7.5))
# 1. cam plate, rig frame
a = fig.add_subplot(1, 3, 1)
lo, hi = g["THA"] - g["RAMP_UP"] - 0.3, g["THB"] + g["RAMP_DN"] + 0.3
pr = prof[(prof[:, 0] >= lo) & (prof[:, 0] <= hi)]
xs, zs = pr[:, 1], pr[:, 2]
poly = list(zip(xs, zs)) + [(xs[-1], 0.0), (xs[0], 0.0)]
a.add_patch(Polygon(poly, fc="tan", ec="k", alpha=0.8))
a.add_patch(Rectangle((-48, c["MEXT_Z0"]), 96, 40 - 0, fc="khaki", ec="k", alpha=0.35))
for xl in (27.0, -27.0):
    a.add_patch(Rectangle((xl - 16, d["Z_BALL"][xl] - 6.5), 32, 13, fc="dimgray", alpha=0.6))
for t_ in (lo, g["THA"], 10.0, g["THB"], hi):
    i = int(np.argmin(abs(prof[:, 0] - t_)))
    a.plot(prof[i, 1], prof[i, 2], "ro", ms=3); a.text(prof[i, 1], prof[i, 2] - 4, f"{t_:.1f}", fontsize=7, color="r")
a.set_aspect("equal"); a.grid(alpha=0.3); a.set_xlim(-95, 100); a.set_ylim(-75, 10)
a.set_title("cam plate on M (tan, y 44, behind the magnets), rig frame at mid-stroke;\nred: where the follower sits at that swing angle (deg)", fontsize=9)
a.set_xlabel("rig x"); a.set_ylabel("rig z (mid-stroke)")
# 2. side view at the queue end (world y-z), pawl up and down
for k, (up, lab) in enumerate(((True, "in the band (7.2-12.75 deg): cam presses the roller, pawl UP"),)):
    a = fig.add_subplot(1, 3, 2)
    rt = d["RAIL_TOP"]
    a.add_patch(Rectangle((30, -110), 5.26, 90, fc="khaki", ec="k", alpha=0.4)); a.text(30.5, -24, "M plies", fontsize=7)
    a.add_patch(Rectangle((35.5, -80), 6, 20, fc="dimgray", alpha=0.5)); a.text(36, -58, "magnet", fontsize=7)
    a.add_patch(Rectangle((44, -100), 2.63, 60, fc="tan", ec="k", alpha=0.8)); a.text(46.8, -45, "cam (on M)", fontsize=7)
    a.fill_between([Q[1] - 60, Q[1] - c["PAN_LEN"], Q[1] + 2], [rt + 49 * 0.052 - 12, rt - 12, rt - 12], [rt + 49 * 0.052, rt, rt], color="silver")
    a.add_patch(Rectangle((Q[1] + c["STOP_DY"], rt - 12), T, d["STOP_TOP"] - rt + 12, fc="sienna"))
    a.add_patch(Rectangle((Q[1] - 70, rt - 12 - T), 90, T, fc="burlywood", ec="k")); a.text(Q[1] - 68, rt - 12 - T - 4, "queue base", fontsize=7)
    a.add_patch(Circle((Q[1], Q[2]), R, fc="steelblue", ec="k")); a.text(Q[1] - 1, Q[2], "0", color="w")
    a.add_patch(Circle((Q[1] - 22, Q[2] + 0.6), R, fc="lightsteelblue", ec="k")); a.text(Q[1] - 23, Q[2], "1")
    yf, yp = g["CAM_Y"] + 1.3, Q[1] - R - 0.3 - T / 2
    ypiv = yf - g["LEVER_B"]
    zpiv = g["H_REST"] - g["ROLLER_R"] - g["STROKE"]       # lever level when pressed
    for upk, col, ls in ((True, "k", "-"), (False, "0.5", ":")):
        ang = 0.0 if upk else -g["STROKE"] / g["LEVER_B"]
        ca, sa = math.cos(ang), math.sin(ang)
        Pf = (ypiv + g["LEVER_B"] * ca, zpiv - g["LEVER_B"] * sa * -1)
        Pp = (ypiv - g["LEVER_A"] * ca, zpiv - g["LEVER_A"] * sa)
        Pf = (ypiv + g["LEVER_B"] * ca, zpiv + g["LEVER_B"] * sa)
        a.plot([Pp[0], Pf[0]], [Pp[1], Pf[1]], color=col, lw=3, ls=ls)
        a.add_patch(Circle(Pf, g["ROLLER_R"], fc="none", ec=col, ls=ls))
        top = Q[2] + g["PAWL_TOP"] - (0 if upk else 18.4)
        a.add_patch(Rectangle((yp - T / 2, Pp[1]), T, top - Pp[1], fc="tab:brown" if upk else "none", ec=col, ls=ls, alpha=0.8))
    a.plot(ypiv, zpiv, "ko"); a.text(ypiv - 3, zpiv - 6, "pivot (M3)", fontsize=7)
    a.text(yp - 14, Q[2] + 8, "pawl", fontsize=8, color="tab:brown")
    a.text(yf - 6, zpiv + 12, "roller", fontsize=7)
    a.set_aspect("equal"); a.grid(alpha=0.3); a.set_xlim(Q[1] - 60, 60); a.set_ylim(-110, -20)
    a.set_title("SIDE (looking along the swing) at the queue end:\nsolid = pawl up (cam pressing), dotted = pawl down", fontsize=9)
    a.set_xlabel("y (queue -> M)"); a.set_ylabel("world z")
# 3. pawl height vs theta + magnet passes
a = fig.add_subplot(1, 3, 3)
ts, hs = MG.pawl_table()
a.plot(ts, hs, "tab:brown", lw=2, label="pawl lift (mm)")
a.axvspan(8.1, 9.9, color="tab:red", alpha=0.2, label="+x magnet passes the tip")
a.axvspan(11.0, 12.8, color="tab:blue", alpha=0.2, label="-x magnet passes the tip")
a.set_xlim(4, 16); a.set_xlabel("swing angle on the queue side (deg), same in both directions"); a.grid(alpha=0.3)
a.legend(fontsize=8); a.set_title("pawl lift from the cam vs the magnets' passes\n(MuJoCo: clean at 277/360/440 with this motion)", fontsize=9)
fig.suptitle("M-driven queue gate: a cam on M presses a roller lever; the pawl holds the next ball back while either magnet "
             "passes the queue end, and drops between passes so the next ball rolls to the tip", fontsize=10)
fig.tight_layout(); out = HERE.parent / "views" / "m_gate.png"; fig.savefig(out, dpi=95); print(out)
