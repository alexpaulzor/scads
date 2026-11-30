#!/usr/bin/env python3
"""Bending jig for the wire spiral's stair supports: a ply3 plate with a stair-shaped SLOT for 2.05 wire, every step
TREAD across x RISE down (the existing spiral sheet's 12.7 lap pitch, ~10 drop per lap). Press the wire into the slot
step by step (pliers), lift it out: one support. Same shape for every support; cut extra steps off.
    python3 marbles/clock/zigzag_jig.py                  # -> marbles/gcode/spiral_zigzag_jig_<W>x<H>_ply3.gcode
"""
import argparse
import sys
from pathlib import Path

from shapely.geometry import LineString

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tread", type=float, default=12.7)
ap.add_argument("--rise", type=float, default=10.0)
ap.add_argument("--steps", type=int, default=10)
ap.add_argument("--wire", type=float, default=2.05)
ap.add_argument("--slot-clr", type=float, default=0.25, help="slot width = wire + this (as cut)")
ap.add_argument("--lead", type=float, default=12.0, help="straight lead at each end")
ap.add_argument("--margin", type=float, default=10.0, help="wood round the slot")
ap.add_argument("--rotate", default="auto", help="deg CCW, or 'auto' = along the stair's diagonal (smallest stock)")
ap.add_argument("--outline", action="store_true", help="also cut the plate's outline (default: the slot only, on scrap)")
ap.add_argument("--material", default="ply3")
args = ap.parse_args()

pts = [(-args.lead, 0.0)]
x, y = 0.0, 0.0
pts.append((x, y))
for _ in range(args.steps):
    x += args.tread; pts.append((x, y))
    y -= args.rise; pts.append((x, y))
pts.append((x + args.lead, y))
path = LineString(pts)
slot_w = args.wire + args.slot_clr
slot = path.buffer(slot_w / 2, cap_style=1, join_style=1)            # round ends + rounded outer corners
plate = path.buffer(args.margin + slot_w / 2, join_style=2, mitre_limit=3)
part = plate.difference(slot)                                         # clamp it down by its round ends
import math  # noqa: E402
from shapely import affinity  # noqa: E402
diag = math.degrees(math.atan2(args.rise, args.tread))                 # the stair runs down at this angle
ang = diag if args.rotate == "auto" else float(args.rotate)
for a in sorted({0.0, 45.0, round(diag, 1)}):
    b = affinity.rotate(part, a, origin=(0, 0)).bounds
    print(f"  rotated {a:5.1f} deg: {b[2] - b[0]:.1f} x {b[3] - b[1]:.1f}")
part = affinity.rotate(part, ang, origin=(0, 0))

T, kerf, _ = gcode.fit(args.material)
job = gcode.job(args.material)
g = part.buffer(kerf / 2, join_style=2)                               # quickcut convention: part grows kerf/2, holes shrink kerf/2
from shapely.geometry import Polygon  # noqa: E402
if not args.outline:                                                  # the slot alone: zero on it, the scrap is the plate
    g = Polygon(g.interiors[0])
x0, y0, x1, y1 = g.bounds
g = affinity.translate(g, -x0, -y0)
cuts = [gcode.Polyline(list(r.coords), True) for r in g.interiors] + [gcode.Polyline(list(g.exterior.coords), True)]
cuts = gcode.order(cuts)
stem = gcode.name("spiral_zigzag_jig" if args.outline else "spiral_zigzag_slot", x1 - x0, y1 - y0, args.material)
lines = gcode.preamble(job, title=f"{stem} -- marbles/clock/zigzag_jig.py",
                       notes=[f"wire stair-support bending jig: {args.steps} steps {args.tread:g} across x {args.rise:g} down, "
                              f"slot {slot_w:.2f} for {args.wire:g} wire" + ("" if args.outline else
                              f"; SLOT ONLY: leave >= {args.margin:g} of scrap round it"),
                              f"{args.material}: T {T}, kerf {kerf}; X0 Y0 = bottom-left of the " + ("plate" if args.outline else "slot")])
for i, c in enumerate(cuts, 1):
    lines += gcode.cut(c, job, i, len(cuts))
p = gcode.write(HERE.parent / "gcode" / f"{stem}.gcode", lines)
print(f"{p.name}: {len(cuts)} cuts, {x1 - x0:.2f} x {y1 - y0:.2f}; slot {slot_w:.2f} wide (as cut), {args.steps} steps "
      f"{args.tread:g} x {args.rise:g}, wire per support ~{path.length:.0f} mm")

import matplotlib; matplotlib.use("Agg")  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
fig, ax = plt.subplots(figsize=(7, 6))
if args.outline:
    ax.fill(*g.exterior.xy, fc="burlywood", ec="k")
for r in g.interiors:
    ax.fill(*r.xy, fc="w", ec="k")
if not args.outline:
    ax.fill(*g.exterior.xy, fc="w", ec="r")
ax.set_aspect("equal"); ax.set_title(p.stem, fontsize=9)
plt.savefig(HERE.parent / "views" / "spiral_zigzag_jig.png", dpi=80)
