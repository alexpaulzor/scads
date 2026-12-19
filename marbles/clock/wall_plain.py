#!/usr/bin/env python3
"""Plain wall parts (functional cuts only) seen from the lane, shaded with where the balls go (from the sim frames).

    python3 marbles/clock/wall_plain.py   # -> marbles/views/wall_plain.png
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon as MPoly, Rectangle  # noqa: E402
from shapely.geometry import Point, box  # noqa: E402
from shapely.affinity import translate  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import wall_test as Wt  # noqa: E402

FR = json.load(open(HERE.parent / "parts" / "walls" / "frames.json"))
STRIP_FACE = {"F": Wt.FACE["F"] + Wt.T, "M": Wt.FACE["M"] - Wt.T}


def ball_data(side):
    """in the wall's own section coords (x, z): the swept ball silhouette, and where balls touch that wall's strip"""
    sweep, touch = [], []
    for f in FR:
        dz = 25.0 if side == "F" else -f["s"]
        for _, x, y, z in f["balls"]:
            gap = abs(y - STRIP_FACE[side]) - Wt.R
            for k in range(-5, 6):
                zz = z + dz + k * Wt.P
                if -Wt.R < zz < Wt.SEC + Wt.R:
                    sweep.append(Point(x, zz).buffer(Wt.R, 32))
                    if gap < 0.05:
                        touch.append((x, zz))
    return unary_union(sweep), touch


def draw(ax, g, **kw):
    for gg in getattr(g, "geoms", [g]):
        ax.add_patch(MPoly(list(gg.exterior.coords), closed=True, **kw))
        for r in gg.interiors:
            ax.add_patch(MPoly(list(r.coords), closed=True, fc="white", ec="k", lw=0.6))


def panel(ax, side, ply):
    g = Wt.wall_part(side, ply)
    draw(ax, g, fc="#e9d3b4", ec="k", lw=0.8)
    for xc in Wt._lanes(side):
        sw, touch = ball_data(side)
        sw = translate(sw, xoff=xc - Wt.XC).intersection(box(-99, 0, 99, Wt.SEC))
        if ply == "inner":
            draw(ax, sw, fc="#6fa8dc", ec="none", alpha=0.35)
            st = Wt.strip_part(xc=xc)
            for gg in getattr(st, "geoms", [st]):
                ax.add_patch(MPoly(list(gg.exterior.coords), closed=True, fill=False, ec="#a0522d", lw=1.2, ls="--"))
            if touch:
                xs, zs = zip(*[(x + xc - Wt.XC, z) for x, z in touch])
                ax.plot(xs, zs, ".", color="#c00000", ms=3)
    ax.set_xlim(g.bounds[0] - 4, g.bounds[2] + 4)
    ax.set_ylim(-6, Wt.SEC + 6)
    ax.set_aspect("equal")
    b = g.bounds
    ax.set_title(f"{side} wall {ply}\n{b[2] - b[0]:.0f} x {b[3] - b[1]:.0f}", fontsize=9)
    ax.tick_params(labelsize=6)


def strip_ax(ax):
    draw(ax, Wt.strip_part(), fc="#e9d3b4", ec="k", lw=0.8)
    ax.set_xlim(-10, 10)
    ax.set_ylim(-6, Wt.SEC + 6)
    ax.set_aspect("equal")
    ax.set_title(f"strip\n{Wt.STRIP_LAND_W:.0f} x {Wt.SEC:.0f}", fontsize=9)
    ax.tick_params(labelsize=6)


def main():
    fig, axs = plt.subplots(1, 5, figsize=(17, 9), gridspec_kw={"width_ratios": [66, 66, 104, 104, 20]})
    panel(axs[0], "F", "inner")
    panel(axs[1], "F", "outer")
    panel(axs[2], "M", "inner")
    panel(axs[3], "M", "outer")
    strip_ax(axs[4])
    fig.suptitle("Wall section parts, functional cuts only (seen from the lane).  Blue: where balls pass in front of the panel "
                 f"(never touching it: {Wt.T:.2f}+ off the face).\nBrown dashed: the strip.  Red: where balls touch the strip "
                 "(the only wall contact).  White: ring voids (inner ply), M3 strip screws, M5 beam bolts.", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    out = HERE.parent / "views" / "wall_plain.png"
    fig.savefig(out, dpi=110)
    print(out)


if __name__ == "__main__":
    main()
