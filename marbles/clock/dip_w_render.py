#!/usr/bin/env python3
"""Views of the W dip hopper (dip_w.py) with F's bottom and M's magnet section at mid-stroke (faint)."""
import math
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import dip_w as D

prt, p = D.parts()
T = D.T


def slab(poly, to3d, k0, k1):
    """faces of a flat part: outline at thickness k0 and k1 plus side quads"""
    c = np.array(poly.exterior.coords)
    a, b = to3d(c, k0), to3d(c, k1)
    faces = [a, b] + [np.array([a[i], a[i + 1], b[i + 1], b[i]]) for i in range(len(c) - 1)]
    return faces


faces, cols = [], []


def add(fs, col):
    faces.extend(fs); cols.extend([col] * len(fs))


for s in (1, -1):
    add(slab(prt["dw_front"][0], lambda c, k: np.c_[s * c[:, 0], np.full(len(c), p["Y_FRONT"] - k), c[:, 1]], 0, T), "#d8b97a")
    add(slab(prt["dw_lip"][0], lambda c, k: np.c_[s * c[:, 0], np.full(len(c), p["Y_LIPF"] + k), c[:, 1]], 0, T), "#b5651d")
    add(slab(prt["dw_shim"][0], lambda c, k: np.c_[s * c[:, 0], np.full(len(c), p["Y_LIPF"] - k), c[:, 1]], 0, T), "#c9a66b")
    for which in ("inner", "outer"):
        x0, z0, x1, z1, _ = D.strip_geom(p, which)
        L = math.hypot(x1 - x0, z1 - z0); ux, uz = (x1 - x0) / L, (z1 - z0) / L
        nx, nz = uz, -ux
        if nz > 0:
            nx, nz = -nx, -nz
        g = prt[f"dw_{which}"][0]
        add(slab(g, lambda c, k: np.c_[s * (x0 + ux * c[:, 0] + nx * k), p["Y_FRONT"] + c[:, 1], z0 + uz * c[:, 0] + nz * k], 0, T), "#e0c48c")


def boxf(x0, x1, y0, y1, z0, z1):
    c = np.array([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]])
    return [c[i] for i in ([0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6], [1, 2, 6, 5], [0, 3, 7, 4])]


for s in (1, -1):                                   # 2020 posts
    pz0, _ = D.post_z(p)
    add(boxf(s * p["X_END"], s * (p["X_END"] + 20), p["Y_FRONT"], p["Y_FRONT"] + 20, pz0, pz0 + p["POST_L"]), "#9aa")
ctx = []
for s in (1, -1):
    ctx += boxf(s * 44, s * 64, 2.63, 42.63, -25, 60) + boxf(s * 6, s * 64, -2.63, 2.63, -25, 60)
ctx += boxf(-10, 10, -10, 30, 0, 60) + boxf(-42, 42, 27.37, 35.26, -65, 0) + boxf(-48, 48, 30, 35.26, 0, 60)

fig = plt.figure(figsize=(16, 11))
for title, k, v in (("ISO from the viewer's side (F side), above", 1, dict(elev=25, azim=-60)),
                    ("FRONT (x-z), from the viewer's side", 2, dict(elev=0, azim=-90)),
                    ("SIDE (y-z), from +x", 3, dict(elev=0, azim=0)), ("TOP (x-y)", 4, dict(elev=90, azim=-90))):
    ax = fig.add_subplot(2, 2, k, projection="3d")
    ax.add_collection3d(Poly3DCollection(ctx, facecolors="#bbb", edgecolors="#666", linewidths=.3, alpha=.15))
    ax.add_collection3d(Poly3DCollection(faces, facecolors=cols, edgecolors="k", linewidths=.25, alpha=.92))
    u, w = np.mgrid[0:2 * np.pi:12j, 0:np.pi:8j]
    for s in (1, -1):
        xs = [27.0] + [27.0 + (9.525 + 19.05 * i) * math.cos(math.radians(10)) + 1 for i in range(3)]
        for x in xs:
            z = D.wz(x, p) + 9.525 / math.cos(math.radians(10))
            ax.plot_surface(s * x + 9.5 * np.cos(u) * np.sin(w), 9.5 + 9.5 * np.sin(u) * np.sin(w), z + 9.5 * np.cos(w),
                            color="#4682b4", alpha=.85, linewidth=0)
    ax.set_xlim(-120, 120); ax.set_ylim(-60, 60); ax.set_zlim(-100, 140)
    ax.set_box_aspect((240, 120, 240)); ax.view_init(**v); ax.set_title(title, fontsize=10)
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
plt.suptitle("W dip hopper: front plate + ear on F's wall, lip plate, two floor strips per lane, 2020 end post. "
             "8 balls waiting. F and M (mid-stroke) faint.", fontsize=11)
plt.tight_layout(); plt.savefig("../views/dip_w_views.png", dpi=80)
