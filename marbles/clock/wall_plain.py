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


def through(ax, side):
    """both plies together: white where you can see right through, grey where only one ply is open"""
    gi, go = Wt.wall_part(side, "inner"), Wt.wall_part(side, "outer")
    b = gi.bounds
    full = box(*b)
    oi, oo = full.difference(gi), full.difference(go)
    draw(ax, full, fc="#c9a46e", ec="k", lw=0.8)
    for g, fc in ((oi.symmetric_difference(oo), "#9a8a78"), (oi.intersection(oo), "white")):
        for gg in getattr(g, "geoms", [g]):
            if gg.geom_type == "Polygon" and gg.area > 0.01:
                ax.add_patch(MPoly(list(gg.exterior.coords), closed=True, fc=fc, ec="k", lw=0.4))
    ax.set_xlim(b[0] - 4, b[2] + 4)
    ax.set_ylim(-6, Wt.SEC + 6)
    ax.set_aspect("equal")
    ax.set_title(f"{side} wall, both plies\nwhite: see-through", fontsize=9)
    ax.tick_params(labelsize=6)


def main():
    fig = plt.figure(figsize=(20, 13))
    gs = fig.add_gridspec(2, 8, width_ratios=[66, 66, 66, 104, 104, 104, 20, 1], height_ratios=[4.2, 1])
    panel(fig.add_subplot(gs[0, 0]), "F", "inner")
    panel(fig.add_subplot(gs[0, 1]), "F", "outer")
    through(fig.add_subplot(gs[0, 2]), "F")
    panel(fig.add_subplot(gs[0, 3]), "M", "inner")
    panel(fig.add_subplot(gs[0, 4]), "M", "outer")
    through(fig.add_subplot(gs[0, 5]), "M")
    strip_ax(fig.add_subplot(gs[0, 6]))
    ax = fig.add_subplot(gs[1, 1:5])
    t = Wt.back_tie()
    draw(ax, t, fc="#8fce00", ec="k", lw=0.8)
    b = t.bounds
    ax.set_xlim(b[0] - 4, b[2] + 4)
    ax.set_ylim(-4, b[3] + 4)
    ax.set_aspect("equal")
    ax.set_title(f"F back tie {b[2] - b[0]:.0f} x {b[3] - b[1]:.0f}: M5.0 grid {2 * (10 + Wt.W + 10) / round(2 * (10 + Wt.W + 10) / 20):.1f} x 20, "
                 f"the end columns into the F's; {Wt.TIE_N} along F", fontsize=9)
    ax.tick_params(labelsize=6)
    fig.suptitle("Wall section parts, functional cuts only (seen from the lane).  Blue: where balls pass in front (never touching the "
                 f"panel: {Wt.T:.2f}+ off the face).  Brown dashed: the strip.  Red: where balls touch the strip.\n"
                 f"Inner ply: ring voids with hold-down tabs; outer ply: the same windows split by a {Wt.OUTER_BAR:.0f} bar behind the "
                 f"back wire and tab.  Both: {Wt.VIEW_W:.0f} x {Wt.VIEW_H:.0f} view windows {Wt.VIEW_GAP:.0f} under each void, "
                 "M3s for the strip (each end + middle), M5s into the beam.", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    out = HERE.parent / "views" / "wall_plain.png"
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
