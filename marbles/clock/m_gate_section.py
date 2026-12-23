#!/usr/bin/env python3
"""Side section (y-z, looking along the swing) through the gate at the queue x, from the real outlines: pawl down
(theta 5) and up (theta 10). -> views/m_gate_section.png"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon as MPoly, Rectangle
from shapely.affinity import rotate as srot, translate as stra

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_gate as MG  # noqa: E402
import m_gate_parts as GP  # noqa: E402
import m_magnet_parts as MP  # noqa: E402

E, PIV, R, T = MP.E, MP.PIV, MP.R, MP.T
d, c = MP.derived(), MP.C
Q = d["Q"]
prts, g = GP.parts()
gp = GP.gate_params()
fig, axs = plt.subplots(1, 2, figsize=(17, 8))
for ax, thd in zip(axs, (5.0, 10.0)):
    th = math.radians(thd); s = -E * math.tan(th)
    dep = MG.pawl_height(thd, gp) * g["B"] / g["A"]
    ang = -GP.lever_angle_from_press(dep)
    lift = GP.pawl_top(dep) - GP.pawl_top(0.0)
    def poly(ax_, gm, **kw):
        gm = gm if gm.geom_type == "Polygon" else max(gm.geoms, key=lambda q: q.area)
        ax_.add_patch(MPoly(np.array(gm.exterior.coords), **kw))
        for h in gm.interiors:
            ax_.add_patch(MPoly(np.array(h.coords), fc="white", ec=kw.get("ec", "k"), lw=0.5))
    for nm, plane, pg, (w0, w1), mob in prts:
        if plane == "yz":
            if nm == "pk6_lever":
                pg = srot(pg, -math.degrees(ang), origin=(g["Y_PIV"], GP.P["Z_PIV"]))
            if nm == "pk6_pawl":
                pg = stra(pg, 0, lift)
            col = {"pk6_lever": "tab:green", "pk6_pawl": "tab:brown"}.get(nm, "lightgreen")
            poly(ax, pg, fc=col, ec="k", alpha=0.45 if "side" in nm else 0.85, lw=0.6)
        elif mob is None:                                     # x-z parts: show their y slab over their z range
            gm = stra(pg, 0, -dep) if nm in ("pk6_plunger", "roller (M3 + washers)") else pg
            zlo, zhi = gm.bounds[1], gm.bounds[3]
            col = {"pk6_plunger": "orchid", "pk6_pguide": "plum", "roller (M3 + washers)": "k"}[nm]
            if nm.startswith("roller"):
                ax.add_patch(Circle(((w0 + w1) / 2, (zlo + zhi) / 2), (zhi - zlo) / 2, fc="none", ec="k"))
            else:
                ax.add_patch(Rectangle((w0, zlo), w1 - w0, zhi - zlo, fc=col, ec="k", alpha=0.8, lw=0.6))
    # cam bottom over the follower now
    prof = MG.cam_profile(gp)
    pts = []
    for _, xr, zr0 in prof:
        cs, sn = math.cos(th), math.sin(th)
        zr = zr0 + s
        pts.append((math.sin(th) * (PIV - zr) + cs * xr, PIV - (cs * (PIV - zr) - sn * xr)))
    pts.sort()
    hz = float(np.interp(Q[0], [p[0] for p in pts], [p[1] for p in pts]))
    ax.add_patch(Rectangle((g["CAM_Y0"], hz), T, 20, fc="tan", ec="k", alpha=0.8)); ax.text(g["CAM_Y0"] + 3, hz + 12, "cam (on M)", fontsize=8)
    # M plies + magnet sweep limits near the queue
    ax.add_patch(Rectangle((30, -66.7), 5.26, 50, fc="khaki", alpha=0.25, ec="khaki", ls="--")); ax.text(30.2, -16, "M plies\n(lowest)", fontsize=7)
    ax.add_patch(Rectangle((35.26, -50.9), 7.7, 30, fc="0.6", alpha=0.25, ec="0.5", ls="--")); ax.text(35.5, -22, "magnets\n(lowest)", fontsize=7)
    rt = d["RAIL_TOP"]
    ax.fill_between([Q[1] - 50, Q[1] - c["PAN_LEN"], Q[1] + 2], [rt + 39 * 0.052 - 12, rt - 12, rt - 12], [rt + 39 * 0.052, rt, rt], color="silver", alpha=0.7)
    ax.add_patch(Rectangle((Q[1] - 50, rt - 12 - T), 50 + c["STOP_DY"] + T + 0.5, T, fc="burlywood", ec="k", alpha=0.8))
    ax.add_patch(Rectangle((Q[1] + c["STOP_DY"], rt - 12), T, d["STOP_TOP"] - rt + 12, fc="sienna"))
    ax.add_patch(Circle((Q[1], Q[2]), R, fc="steelblue", ec="k", alpha=0.8))
    ax.add_patch(Circle((Q[1] - 2 * R - 3, Q[2] + 0.2), R, fc="lightsteelblue", ec="k", alpha=0.8))
    ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.set_xlim(-35, 60); ax.set_ylim(-125, -10)
    ax.set_title(f"theta {thd:g}: pawl {'UP' if lift > 1 else 'DOWN'} (lift {lift:.1f} mm), plunger pressed {dep:.1f} mm", fontsize=10)
    ax.set_xlabel("y (queue -> M)"); ax.set_ylabel("world z")
fig.suptitle("M-driven gate, side section at the queue's x from the cut outlines (green = lever + side plates, brown = pawl, "
             "orchid = plunger + guide, ring = washer roller, tan = cam's edge over the roller; dashed = M's lowest sweep here)", fontsize=9)
fig.tight_layout(); out = HERE.parent / "views" / "m_gate_section.png"; fig.savefig(out, dpi=95); print(out)
