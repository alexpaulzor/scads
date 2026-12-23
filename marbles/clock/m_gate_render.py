#!/usr/bin/env python3
"""3D render of the queue end + M-driven gate (fixed parts in the world, M's parts at a given swing angle), two
moments: pawl down (outside the band) and pawl up (in the band). -> views/m_gate_render.png"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from shapely.affinity import rotate as srot, translate as stra

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_gate as MG  # noqa: E402
import m_gate_parts as GP  # noqa: E402
import m_magnet_parts as MP  # noqa: E402

E, PIV, R, T = MP.E, MP.PIV, MP.R, MP.T
d, c = MP.derived(), MP.C
Q = d["Q"]
COL = {"pk6_cam": "tan", "pk6_plunger": "orchid", "roller (M3 + washers)": "k", "pk6_pguide": "plum",
       "pk6_lever": "tab:green", "pk6_pawl": "tab:brown", "pk6_side_a": "lightgreen", "pk6_side_b": "lightgreen"}


def slab(ax, poly, plane, w0, w1, col, al, M=None):
    if poly.geom_type != "Polygon":
        poly = max(poly.geoms, key=lambda q: q.area)
    ext = np.array(poly.exterior.coords)
    def P3(uv, w):
        if plane == "xz":
            pts = np.column_stack([uv[:, 0], np.full(len(uv), w), uv[:, 1]])
        else:
            pts = np.column_stack([np.full(len(uv), w), uv[:, 0], uv[:, 1]])
        return M(pts) if M else pts
    a, b = P3(ext, w0), P3(ext, w1)
    faces = [a, b] + [np.array([a[i], a[i + 1], b[i + 1], b[i]]) for i in range(len(a) - 1)]
    ax.add_collection3d(Poly3DCollection(faces, facecolor=col, edgecolor="none", alpha=al))
    ax.add_collection3d(Poly3DCollection([a, b], facecolor="none", edgecolor="k", lw=0.3))


def ball(ax, p, col, al=0.9):
    u, v = np.mgrid[0:2 * np.pi:14j, 0:np.pi:9j]
    ax.plot_surface(p[0] + R * np.cos(u) * np.sin(v), p[1] + R * np.sin(u) * np.sin(v), p[2] + R * np.cos(v), color=col, alpha=al, lw=0)


def draw(ax, thd, title):
    th = math.radians(thd); s = -E * math.tan(th); cs, sn = math.cos(th), math.sin(th)
    rig = lambda P: np.column_stack([sn * (PIV - (P[:, 2] + s)) + cs * P[:, 0], P[:, 1], PIV - (cs * (PIV - (P[:, 2] + s)) - sn * P[:, 0])])
    prts, g = GP.parts()
    gp = GP.gate_params()
    dep = MG.pawl_height(thd, gp) * g["B"] / g["A"] if thd > 0 else 0.0
    ang = -GP.lever_angle_from_press(dep)                 # rotation from rest (rad, + = short end down)
    lift = GP.pawl_top(dep) - GP.pawl_top(0.0)
    for nm, plane, poly, (w0, w1), mob in prts:
        if mob == "M":
            slab(ax, poly, plane, w0, w1, COL.get(nm, "tan"), 0.55, rig)
            continue
        pg = poly
        if nm == "pk6_lever":
            pg = srot(poly, -math.degrees(ang), origin=(g["Y_PIV"], GP.P["Z_PIV"]))
        if nm == "pk6_pawl":
            pg = stra(poly, 0, lift)
        if nm in ("pk6_plunger", "roller (M3 + washers)"):
            pg = stra(poly, 0, -dep)
        slab(ax, pg, plane, w0, w1, COL.get(nm, "0.6"), 0.75)
    # M plies + magnets (boxes) and queue end parts
    from shapely.geometry import box as sbox
    slab(ax, sbox(-48, c["MEXT_Z0"], 48, 0), "xz", 30, 35.26, "khaki", 0.35, rig)
    for xl in (27.0, -27.0):
        slab(ax, sbox(xl - 16, d["Z_BALL"][xl] - 6.5, xl + 16, d["Z_BALL"][xl] + 6.5), "xz", 35.5, 41, "dimgray", 0.8, rig)
    for nm, Pp, r in MP.fixed(c, d):
        if nm.startswith("pk5"):
            lo, hi = Pp.min(0), Pp.max(0)
            slab(ax, sbox(lo[1], lo[2], hi[1], hi[2]), "yz", lo[0], hi[0], "silver" if "rail" in nm or "qbase" in nm else "sienna", 0.4)
    ball(ax, Q, "steelblue")
    for k in (1, 2):
        ball(ax, Q - np.array([0, 2 * R * k + 3, 0]), "lightsteelblue", 0.6)
    ax.set_xlim(Q[0] - 60, Q[0] + 60); ax.set_ylim(-40, 80); ax.set_zlim(-110, 10)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(elev=18, azim=-62)
    ax.set_xlabel("x (world)"); ax.set_ylabel("y (queue -> M)"); ax.set_zlabel("z")
    ax.set_title(title, fontsize=9)


fig = plt.figure(figsize=(17, 8.5))
draw(fig.add_subplot(1, 2, 1, projection="3d"), 5.0, "theta 5 (outside the band): pawl DOWN, next ball free to roll to the tip")
draw(fig.add_subplot(1, 2, 2, projection="3d"), 10.0, "theta 10 (in the band): cam on M presses the roller, pawl UP behind the tip ball")
fig.suptitle("M-driven queue gate: tan = cam (on M), orchid = plunger + guide, green = lever + side plates, brown = pawl, "
             "khaki/grey = M's plies + magnets, silver = rails/base", fontsize=9)
fig.tight_layout(); out = HERE.parent / "views" / "m_gate_render.png"; fig.savefig(out, dpi=95); print(out)
