#!/usr/bin/env python3
"""DeWalt 12V battery holder (battery_mount.scad's dw12v_mount) as a flat ply3 laser part.

The fork from the printed mount: a base with three M5 holes 20 mm apart that bolts flat to a 2020 rail, and two
fingers that point up either side of a slot the battery slides down into. Same footprint as the .scad:
  slot   SLOT_W wide, SLOT_D deep (open at the top)
  finger FINGER_W each side, so the part is SLOT_W + 2 FINGER_W wide
  base   BASE_D below the slot, holes on its midline at x = -20, 0, +20

The print stepped 6.5 -> 5 thick with a 3 deg wedge to grip the battery's rail grooves; ply3 is one flat 3 mm
layer, so it sits looser in those grooves. Glue two layers for 6 mm if it rattles.

    python3 battery_mount_laser.py [--count N] [--gcode]   # -> views/battery_mount_laser.png (+ marbles/gcode/f<N>_dwbatt_*.nc)
"""
import sys
from pathlib import Path

from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "marbles"))

SLOT_W = 36.0          # dw12v_iw
SLOT_D = 32.0          # dw12v_short_h_depth
FINGER_W = 10.0        # finger_w
BASE_D = 20.0          # the base block below the slot
HOLE_D = 5.0           # M5, as asked (kerf-compensated by quickplate, so the hole cuts at this size)
HOLE_X = (-20.0, 0.0, 20.0)
HOLE_Y = -BASE_D / 2
W = SLOT_W + 2 * FINGER_W
COUNT = 4
STOCK = (300, 290)


def holder():
    outline = box(-W / 2, -BASE_D, W / 2, SLOT_D)
    slot = box(-SLOT_W / 2, 0, SLOT_W / 2, SLOT_D + 1)
    holes = unary_union([Point(x, HOLE_Y).buffer(HOLE_D / 2, 64) for x in HOLE_X])
    return outline.difference(slot).difference(holes)


def checks(g):
    out = []
    out.append((g.geom_type == "Polygon" and len(g.interiors) == len(HOLE_X), f"one piece, {len(g.interiors)} holes"))
    lig_y = BASE_D / 2 - HOLE_D / 2
    out.append((lig_y >= 5, f"wood above/below each hole {lig_y:.2f} (base {BASE_D:g} deep, holes on its midline)"))
    edge = W / 2 - max(abs(x) for x in HOLE_X) - HOLE_D / 2
    out.append((edge >= 3, f"wood from the outer holes to the side edges {edge:.2f}"))
    b = g.bounds
    out.append((True, f"part {b[2] - b[0]:g} x {b[3] - b[1]:g}, slot {SLOT_W:g} x {SLOT_D:g}, holes {HOLE_D:g}"))
    return out


def preview(g, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.fill(*g.exterior.xy, color="#d9b98a", ec="k")
    for r in g.interiors:
        ax.fill(*r.xy, color="w", ec="k")
    ax.set_aspect("equal")
    ax.set_title(f"DeWalt 12V holder, ply3: {W:g} x {BASE_D + SLOT_D:g}")
    fig.tight_layout()
    fig.savefig(out, dpi=120)


def main():
    count = int(sys.argv[sys.argv.index("--count") + 1]) if "--count" in sys.argv else COUNT
    g = holder()
    bad = False
    for ok, t in checks(g):
        print("OK  " if ok else "BAD ", t)
        bad |= not ok
    if bad:
        sys.exit(1)
    from laser_parts import gcode  # noqa: F401  (puts quickcut on the path)
    import quickplate
    pdir = HERE / "marbles" / "parts" / "battery_mount"
    pdir.mkdir(parents=True, exist_ok=True)
    f = quickplate.save_part(pdir / "dw12v_holder.json", g, name="dw12v_holder")
    if "--gcode" in sys.argv:
        for p in quickplate.plate([f] * count, STOCK, "ply3", HERE / "marbles" / "gcode", "dwbatt", verbose=False):
            print(p)
    (HERE / "views").mkdir(exist_ok=True)
    preview(g, HERE / "views" / "battery_mount_laser.png")
    print(HERE / "views" / "battery_mount_laser.png")


if __name__ == "__main__":
    main()
