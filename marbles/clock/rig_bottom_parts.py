#!/usr/bin/env python3
"""Cut parts (ply3) for the entry in rig_bottom.scad: flattens each ply part with OpenSCAD (part=..., a cut at
mid-thickness), turns it into shapely, swaps OpenSCAD's polygon holes for true M3 / M5 circles, then plates it.

    python3 marbles/clock/rig_bottom_parts.py   # -> marbles/parts/rig_bottom/*.json, marbles/gcode/rig_bottom_*.gcode,
                                                #    marbles/views/rig_bottom_parts.png
"""
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401
import quickplate  # noqa: E402

SCAD = HERE / "rig_bottom.scad"
ENTRY = "v4" if "--entry" in sys.argv and sys.argv[sys.argv.index("--entry") + 1] == "v4" else "v3"
PARTS = (["v4_side_plate", "v4_side_plate", "v4_back_wall", "v4_floor"] + ["centre_keeper"] if ENTRY == "v4" else
         ["side_plate_r", "side_plate_l", "back_wall_r", "back_wall_l", "floor", "gap_wall", "far_wall", "centre_keeper"])
STEM = "rig_bottom_v4" if ENTRY == "v4" else "rig_bottom"


def flat(name, d):
    svg = Path(d) / f"{name}.svg"
    subprocess.run(["openscad", "-D", f'part="{name}"', "-D", f'ENTRY="{ENTRY}"', "-o", str(svg), str(SCAD)], check=True, capture_output=True)
    txt = svg.read_text()
    rings = []
    for sub in re.findall(r"M([^M]*)", re.search(r'd="([^"]*)"', txt, re.S).group(1)):
        pts = [tuple(map(float, p.split(","))) for p in re.findall(r"-?[\d.]+,-?[\d.e-]+", sub)]
        rings.append([(x, -y) for x, y in pts])               # svg y is down
    polys = sorted((Polygon(r) for r in rings), key=lambda p: -p.area)
    outer, holes = polys[0], polys[1:]
    cut = []
    for h in holes:
        c = h.centroid
        circ = h.length ** 2 / (4 * math.pi * h.area)          # 1 for a circle
        dia = 2 * math.sqrt(h.area / math.pi)
        if circ < 1.06 and dia < 6.5:                          # a round hole: make it a true M3 / M5
            cut.append(Point(c.x, c.y).buffer((5.0 if dia > 4 else 3.0) / 2, 48))
        elif circ < 1.06 and min(abs(dia - 21.2), abs(dia - 24)) < 0.5:   # a marble hole / a 2nd layer's relief
            cut.append(Point(c.x, c.y).buffer((21.2 if abs(dia - 21.2) < 0.5 else 24.0) / 2, 96))
        else:
            cut.append(h)
    g = outer.difference(unary_union(cut)) if cut else outer
    # notches cut through the outline arrive as part of it already; normalise to the origin
    b = g.bounds
    from shapely import affinity
    return affinity.translate(g, -b[0], -b[1])


def main():
    pdir = HERE.parent / "parts" / ("rig_bottom_v4" if ENTRY == "v4" else "rig_bottom")
    pdir.mkdir(parents=True, exist_ok=True)
    for old in pdir.glob("*.json"):
        old.unlink()
    with tempfile.TemporaryDirectory() as d:
        parts = {k: flat(k, d) for k in dict.fromkeys(PARTS)}
    files = {}
    for k, g in parts.items():
        files[k] = quickplate.save_part(pdir / f"{k}.json", g, name=k)
        b = g.bounds
        rings = [g.exterior] + list(g.interiors)
        web = min(a.distance(c) for i, a in enumerate(rings) for c in rings[i + 1:]) if len(rings) > 1 else float("nan")
        print(f"{k:13s} {b[2] - b[0]:6.2f} x {b[3] - b[1]:6.2f}   holes {len(g.interiors):2d}   thinnest wood {web:.2f}")
    gdir = HERE.parent / "gcode"
    for old in gdir.glob(f"{STEM}_[0-9]*"):
        old.unlink()
    for p in quickplate.plate([files[k] for k in PARTS], (300, 290), "ply3", gdir, STEM, verbose=False):
        print(p)
    if ENTRY == "v4":
        with tempfile.TemporaryDirectory() as d:
            g2 = flat("centre_keeper_2", d)
        f2 = quickplate.save_part(pdir / "centre_keeper_2.json", g2, name="centre_keeper_2")
        for old in gdir.glob("rig_bottom_v4_layer2_*"):
            old.unlink()
        for p in quickplate.plate([f2], (300, 290), "ply3", gdir, "rig_bottom_v4_layer2", verbose=False):
            print(p)
        return plot(parts, "rig_bottom_v4_parts.png")
    # the 2nd layer of the centre keeper section (for KEEPER_LAYERS = 2): RELIEF marble holes, same bolt holes
    with tempfile.TemporaryDirectory() as d:
        g2 = flat("centre_keeper_2", d)
    f2 = quickplate.save_part(pdir / "centre_keeper_2.json", g2, name="centre_keeper_2")
    b = g2.bounds
    print(f"centre_keeper_2 {b[2] - b[0]:6.2f} x {b[3] - b[1]:6.2f}   holes {len(g2.interiors):2d}")
    for old in gdir.glob("rig_bottom_layer2_*"):
        old.unlink()
    for p in quickplate.plate([f2], (300, 290), "ply3", gdir, "rig_bottom_layer2", verbose=False):
        print(p)
    plot(parts, "rig_bottom_parts.png")


def plot(parts, name):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, len(parts), figsize=(4 * len(parts), 5))
    for ax, (k, g) in zip(axs, parts.items()):
        ax.fill(*g.exterior.xy, color="#d9b77e")
        for r in g.interiors:
            ax.fill(*r.xy, color="white")
        ax.set_title(k)
        ax.set_aspect("equal")
    fig.tight_layout()
    out = HERE.parent / "views" / name
    fig.savefig(out, dpi=110)
    print(out)


if __name__ == "__main__":
    main()
