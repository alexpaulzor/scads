#!/usr/bin/env python3
"""Assembled views of the tail-ring section (tail_section.py): F section (right lane) and the M section's right half,
rings level, one ring folded to the 75 deg stop."""
import math
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.patches import Rectangle, Circle, Polygon as MPoly
import tail_section as TS

prt, p, _ = TS.parts()
T = TS.T


def slab(poly, f):
    c = np.array(poly.exterior.coords)
    a, b = f(c, 0.0), f(c, T)
    return [a, b] + [np.array([a[i], a[i + 1], b[i + 1], b[i]]) for i in range(len(c) - 1)]


faces, cols = [], []
def add(fs, c):
    faces.extend(fs); cols.extend([c] * len(fs))


fb = p["FACE_F"]
add(slab(prt["tf_back"][0], lambda c, k: np.c_[c[:, 0], np.full(len(c), fb - T + k - T * 0), c[:, 1]]), "#c9a66b")
add(slab(prt["tf_mid"][0], lambda c, k: np.c_[c[:, 0], np.full(len(c), fb + k), c[:, 1]]), "#e0c48c")
add(slab(prt["tf_spacer"][0], lambda c, k: np.c_[c[:, 0], np.full(len(c), fb + T + k), c[:, 1]]), "#d8b97a")
mb = p["FACE_M"]
for nm, y0, col in (("tm_back", mb, "#c9a66b"), ("tm_mid", mb - T, "#e0c48c"), ("tm_spacer", mb - 2 * T, "#d8b97a")):
    add(slab(prt[nm][0], lambda c, k, y0=y0: np.c_[c[:, 0], np.full(len(c), y0 + k), c[:, 1] + 25.0]), col)
rings = []
for wall, face, sgn, dz in (("F", fb, 1, 0.0), ("M", mb, -1, 25.0)):
    for xc in ((p["XC"],) if wall == "F" else (-p["XC"], p["XC"])):
        for zr in p["RINGS"]:
            z = zr + dz
            for sx in (-1, 1):
                x0 = xc + sx * (p["CHEEK_IN"] + (T if sx > 0 else 0)) - (0 if sx > 0 else 0)
                xx = xc + sx * p["CHEEK_IN"] + (0 if sx > 0 else -T)
                add(slab(prt["t_cheek"][0], lambda c, k, xx=xx: np.c_[np.full(len(c), xx + k), face + sgn * c[:, 0], z + c[:, 1]]), "#8c6d46")
            add(slab(prt["t_rest"][0], lambda c, k: np.c_[xc + c[:, 0], face + sgn * c[:, 1], np.full(len(c), z - p["RW"] - T + k)]), "#a0522d")
            add(slab(prt["t_top"][0], lambda c, k: np.c_[xc + c[:, 0], face + sgn * c[:, 1], np.full(len(c), z + p["TOP_Z"] + k)]), "#a0522d")
            rings.append((xc, face + sgn * p["HOLE_OFF"], z, sgn))


def ring_line(xc, yh, z, sgn, fold=0.0):
    th = np.linspace(0, 2 * np.pi, 120)
    Rr = p["D"] / 2
    x = xc + Rr * np.sin(th)
    d = Rr * (1 - np.cos(th))
    f = math.radians(fold)
    y = yh + sgn * d * math.cos(f)
    zz = z + d * math.sin(f) + p["WIRE"] * th / (2 * np.pi)
    tails = [((xc - p["CHEEK_IN"] - T, xc), (yh, yh), (z, z)), ((xc, xc + p["CHEEK_IN"] + T), (yh, yh), (z + p["WIRE"], z + p["WIRE"]))]
    return (x, y, zz), tails


fig = plt.figure(figsize=(16, 9))
ax = fig.add_subplot(1, 2, 1, projection="3d")
ax.add_collection3d(Poly3DCollection(faces, facecolors=cols, edgecolors="k", linewidths=.2, alpha=.85))
for i, (xc, yh, z, sgn) in enumerate(rings):
    (x, y, zz), tails = ring_line(xc, yh, z, sgn, fold=75.0 if i == 1 else 0.0)
    ax.plot(x, y, zz, color="darkorange" if sgn < 0 else "goldenrod", lw=2.2)
    for tx, ty, tz in tails:
        ax.plot(tx, ty, tz, color="k", lw=2)
ax.set_xlim(-45, 65); ax.set_ylim(-25, 55); ax.set_zlim(-5, 130)
ax.set_box_aspect((110, 80, 135)); ax.view_init(elev=22, azim=-55)
ax.set_title("F section (right lane, front) and M section (back, both lanes, 25 up),\nrings with tails; one F ring at the 75 deg stop", fontsize=10)

ax = fig.add_subplot(1, 2, 2)
ax.set_title("Section through the right lane's ring column (x 27), y-z", fontsize=10)
for y0, w, c in ((fb - T, T, "#c9a66b"), (fb, T, "#e0c48c")):
    ax.add_patch(Rectangle((y0, -5), w, 110, fc=c, ec="k", lw=.5))
for y0, w, c in ((mb, T, "#c9a66b"), (mb - T, T, "#e0c48c"), (mb - 2 * T, T, "#d8b97a")):
    ax.add_patch(Rectangle((y0, -5), w, 110, fc=c, ec="k", lw=.5, alpha=.6))
for wall, face, sgn, dz in (("F", fb, 1, 0.0), ("M", mb, -1, 25.0)):
    for zr in p["RINGS"]:
        z = zr + dz
        ax.add_patch(Rectangle((min(face, face + sgn * p["REST_REACH"]), z - p["RW"] - T), p["REST_REACH"], T, fc="#a0522d"))
        ax.add_patch(Rectangle((min(face, face + sgn * p["TOP_U"]), z + p["TOP_Z"]), p["TOP_U"], T, fc="#a0522d"))
        yh = face + sgn * p["HOLE_OFF"]
        for fold, ls in ((0, "-"), (75, ":")):
            f = math.radians(fold)
            ax.plot([yh, yh + sgn * p["D"] * math.cos(f)], [z, z + p["D"] * math.sin(f)], color="darkorange", lw=2, ls=ls)
        ax.add_patch(Circle((yh, z), p["RW"], fc="k"))
        bc = yh + sgn * p["D"] / 2
        ax.add_patch(Circle((bc, z + p["BALL_DZ"]), 19.05 / 2, fill=False, ec="b", lw=1))
ax.text(fb - 6, 102, "F (viewer)", fontsize=8); ax.text(mb - 4, 102, "M", fontsize=8)
ax.set_xlim(-10, 42); ax.set_ylim(-8, 110); ax.set_aspect("equal"); ax.grid(alpha=.3)
ax.set_xlabel("y"); ax.set_ylabel("z")
plt.tight_layout(); plt.savefig("../views/tail_section_views.png", dpi=90)
