#!/usr/bin/env python3
"""Ply3 G-code for ONE cone catch (a test set): floor (with the curved chute tongue), O-ring (with the chute wall), and
the 2 twist-lock collar layers, from cone_catch_sketch.py's geometry. All 4 go on 3 M3 posts (nuts set the heights:
O-ring 8.21 above the floor's top, collar bottom 21.05 above it, collar top 1.7 over the collar bottom).
    python3 marbles/clock/cone_catch_parts.py           # -> marbles/gcode/cone_catch_set_<W>x<H>_ply3.gcode
"""
import sys
from pathlib import Path

from shapely import affinity

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from laser_parts import gcode  # noqa: E402
import cone_catch_sketch as C  # noqa: E402

MAT, GAP = "ply3", 4.0
floor, ring, posts = C.parts()
from shapely.geometry import Point  # noqa: E402
from shapely.ops import unary_union  # noqa: E402
post_holes = unary_union([Point(x, y).buffer(1.65, 24) for x, y in posts])
floor = floor.difference(post_holes)
ring = ring.difference(post_holes)
top, bottom, lip = C.collar()

# layout: 2 x 2 (floor, O-ring / collar top, collar bottom), each row from x = 0
parts, y = [], 0.0
for row in ((floor, ring), (top, bottom)):
    x = 0.0
    h = max(g.bounds[3] - g.bounds[1] for g in row)
    for g in row:
        b = g.bounds
        parts.append(affinity.translate(g, x - b[0], y - b[1]))
        x += b[2] - b[0] + GAP
    y += h + GAP
T, kerf, _ = gcode.fit(MAT)
job = gcode.job(MAT)
gs = [p.buffer(kerf / 2, join_style=2) for p in parts]
x1 = max(g.bounds[2] for g in gs); y1 = max(g.bounds[3] for g in gs)
assert x1 <= 379 and y1 < 292, (x1, y1)
cuts = []
for g in gs:
    cuts += [gcode.Polyline(list(r.coords), True) for r in g.interiors]
    cuts.append(gcode.Polyline(list(g.exterior.coords), True))
cuts = gcode.order(cuts)
stem = gcode.name("cone_catch_set", x1, y1, MAT)
lines = gcode.preamble(job, title=f"{stem} -- marbles/clock/cone_catch_parts.py",
                       notes=["one cone catch: floor + chute, O-ring + chute wall, collar top (tab notches), collar bottom",
                              f"M3 posts; tabs go under a {lip:.1f} lip; {MAT}: T {T}, kerf {kerf}; X0 Y0 = bottom-left"])
for i, c in enumerate(cuts, 1):
    lines += gcode.cut(c, job, i, len(cuts))
p = gcode.write(HERE.parent / "gcode" / f"{stem}.gcode", lines)
print(f"{p.name}: {len(cuts)} cuts, {x1:.2f} x {y1:.2f}")

import matplotlib; matplotlib.use("Agg")  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
fig, ax = plt.subplots(figsize=(9, 6))
for g, t in zip(parts, ("floor + chute", "O-ring + chute wall", "collar TOP", "collar BOTTOM")):
    ax.fill(*g.exterior.xy, fc="burlywood", ec="k")
    for r in g.interiors:
        ax.fill(*r.xy, fc="w", ec="k")
    c = g.centroid; ax.text(c.x, g.bounds[3] + 3, t, ha="center", fontsize=8)
ax.set_aspect("equal"); ax.set_title(p.stem, fontsize=9)
plt.savefig(HERE.parent / "views" / "cone_catch_set.png", dpi=80, bbox_inches="tight")

# ---- the top ring (the next cone hangs in it by its rim): 2 identical layers, support + clamp -> one file, cut 2
tr, post, bolts, O2 = C.top_ring()
g = tr.buffer(kerf / 2, join_style=2)
bx0, by0, bx1, by1 = g.bounds
g = affinity.translate(g, -bx0, -by0)
cuts = gcode.order([gcode.Polyline(list(r.coords), True) for r in g.interiors] + [gcode.Polyline(list(g.exterior.coords), True)])
stem = gcode.name("cone_top_ring_cut2", bx1 - bx0, by1 - by0, MAT)
lines = gcode.preamble(job, title=f"{stem} -- marbles/clock/cone_catch_parts.py",
                       notes=[f"cut 2: support (under the cone's rim) + clamp (over it), {C.RIM_T:g} rim between (nuts)",
                              "the upper catch's chute floor rests on the clamp; its chute-end post goes through both",
                              f"{MAT}: T {T}, kerf {kerf}; X0 Y0 = bottom-left"])
for i, c in enumerate(cuts, 1):
    lines += gcode.cut(c, job, i, len(cuts))
p2 = gcode.write(HERE.parent / "gcode" / f"{stem}.gcode", lines)
print(f"{p2.name}: {len(cuts)} cuts, {bx1 - bx0:.2f} x {by1 - by0:.2f}")
