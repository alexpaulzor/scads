#!/usr/bin/env python3
"""Views of the dip pit (pit_parts.py) with M at mid-stroke and F's bottom end, rig frame."""
import math
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import pit_parts as pp

prt, plan, p = pp.parts()
T = pp.T


def place(nm, poly, side):
    """3D faces (two polygons) of a part, side +1/-1 lane"""
    a = p["A"]
    rings = [np.array(poly.exterior.coords)]
    out = []
    for r in rings:
        u, v = r[:, 0], r[:, 1]
        if nm == "pit_hanger":
            pts = [np.c_[np.full_like(u, side * (p["X_HANG"] + k)), u, v] for k in (0, 2 * T)]
        elif nm == "pit_front":
            if side < 0:
                return []
            pts = [np.c_[u, np.full_like(u, p["Y_FRONT"] + k), v] for k in (0, T)]
        elif nm == "pit_inner":
            pts = [np.c_[np.full_like(u, side * (p["X_IN"] + k)), u, v] for k in (0, T)]
        elif nm.startswith("pit_lip"):
            if nm != "pit_lip6":
                return []
            pts = [np.c_[side * u, np.full_like(u, p["Y_BACK"] + k), v] for k in (0, T)]
        elif nm == "pit_floor":
            y = p["Y_BACK"] - v * math.cos(a)
            zt = p["Z_BACK"] + v * math.sin(a)
            pts = [np.c_[side * u, y, zt - k] for k in (0, T)]
        elif nm == "pit_guide":
            (gx0, gy0), (gx1, gy1) = pp.guide_line(p)
            L = math.hypot(gx1 - gx0, gy1 - gy0)
            ux, uy = (gx1 - gx0) / L, (gy1 - gy0) / L
            nx, ny = uy, -ux
            if nx < 0:
                nx, ny = -nx, -ny
            pts = [np.c_[side * (gx0 + ux * u + nx * k), gy0 + uy * u + ny * k, v] for k in (0, T)]
        out += pts
    return out


faces, cols = [], []
col = {"pit_hanger": "#8c6d46", "pit_front": "#d8b97a", "pit_floor": "#c9a66b", "pit_inner": "#e0c48c",
       "pit_lip6": "#b5651d", "pit_guide": "#deb887"}
for nm, (g, n, _) in prt.items():
    for side in (1, -1):
        for f in place(nm, g, side):
            faces.append(f); cols.append(col.get(nm, "#ccc"))


def boxf(x0, x1, y0, y1, z0, z1):
    c = np.array([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]])
    idx = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6], [1, 2, 6, 5], [0, 3, 7, 4]]
    return [c[i] for i in idx]


ctx = []                                  # context: F beams + walls, M at mid-stroke (S given)
for s in (1, -1):
    ctx += [(f, "#9aa") for f in boxf(s * 44, s * 64, 2.63, 42.63, -25, 60)]
    ctx += [(f, "#eedd99") for f in boxf(s * 6, s * 64, -2.63, 2.63, -25, 60)]
ctx += [(f, "#aab") for f in boxf(-10, 10, -10, 30, 0, 60)]
ctx += [(f, "#e8d9a8") for f in boxf(-42, 42, 27.37, 35.26, -65, 0)]
ctx += [(f, "#e8d9a8") for f in boxf(-48, 48, 30, 35.26, 0, 60)]

fig = plt.figure(figsize=(16, 11))
views = [("ISO (from F's side, below)", 1, dict(elev=18, azim=-62)), ("FRONT (x-z), from F's side", 2, dict(elev=0, azim=-90)),
         ("SIDE (y-z), from +x", 3, dict(elev=0, azim=0)), ("TOP (x-y)", 4, dict(elev=90, azim=-90))]
for title, k, v in views:
    ax = fig.add_subplot(2, 2, k, projection="3d")
    ax.add_collection3d(Poly3DCollection([f for f, c in ctx], facecolors=[c for f, c in ctx], edgecolors="#555",
                                         linewidths=.3, alpha=.25))
    ax.add_collection3d(Poly3DCollection(faces, facecolors=cols, edgecolors="k", linewidths=.4, alpha=.9))
    # a few balls
    for s in (1, -1):
        for (x, y) in ((27, 13.0), (27, -7), (40, 0)):
            z = pp.z_top(y, p) + 9.525
            u, w = np.mgrid[0:2 * np.pi:12j, 0:np.pi:8j]
            ax.plot_surface(s * x + 9.5 * np.cos(u) * np.sin(w), y + 9.5 * np.sin(u) * np.sin(w), z + 9.5 * np.cos(w),
                            color="#4682b4", alpha=.8, linewidth=0)
    ax.set_xlim(-75, 75); ax.set_ylim(-50, 50); ax.set_zlim(-90, 10)
    ax.set_box_aspect((150, 100, 100)); ax.view_init(**v); ax.set_title(title, fontsize=10)
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
plt.suptitle("Dip pit hung from F (wood colours), F beams/walls and M at mid-stroke (faint). Lip 6 shown.", fontsize=11)
plt.tight_layout(); plt.savefig("../views/pit_views.png", dpi=85)
