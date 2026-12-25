#!/usr/bin/env python3
"""Lever hub (Alex 2026-12-25): a 608 sandwich that bolts to a face of a 1515 lever arm, like the escapement anchor's
hub plates.
- The 608 sits BESIDE the extrusion (no drilling): its centre is OFFSET from the 1515's centreline, so the 8 mm rod
  passes alongside the arm.
- One stack per face: use one face, or both faces for a 2-bearing sandwich, 15 apart.
- Stack (5 ply, 13.15), from the 1515 face out:
    - keeper (14 hole);
    - 3 seat plies (22.2), holding the 7-thick 608;
    - keeper (14 hole).
- 4 M3 into T-nuts in the 1515's face slot, on the centreline at u = ±12, ±24. The hub can't slide along the arm
  once bolted, but the arm slides through it before tightening, which sets where the pivot falls on the arm.
- Plate outline: u along the arm, v across it.
    python3 marbles/clock/lever_hub.py [--gcode N]   (N = number of stacks, default 2)"""
import math, sys
from pathlib import Path
from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T = 2.63
M3, BEAR, RACE = 3.0, 22.2, 14.0
W1515 = 15.0
OFF = W1515 / 2 + BEAR / 2 + 3.0 + 0.4        # bearing centre from the arm centreline: 3 wood + 0.4 past the arm edge
U_HALF = 30.0
M3_U = (-24.0, -12.0, 12.0, 24.0)
R_OUT = BEAR / 2 + 4.0


def plate(centre_d):
    g = unary_union([box(-U_HALF, -W1515 / 2 - 2.5, U_HALF, OFF), Point(0, OFF).buffer(R_OUT, 128)])
    g = g.buffer(3, join_style=1).buffer(-3, join_style=1)
    cut = [Point(0, OFF).buffer(centre_d / 2, 128)] + [Point(u, 0).buffer(M3 / 2, 32) for u in M3_U]
    return g.difference(unary_union(cut))


def checks():
    out = []
    edge = OFF - BEAR / 2 - W1515 / 2
    out.append((edge >= 3.0, f"608 seat edge is {edge:.1f} past the arm edge (wood between pocket and arm line)"))
    out.append((OFF - BEAR / 2 - M3 / 2 >= 3.0, f"wood between the M3 row and the seat: {OFF - BEAR / 2 - M3 / 2:.1f}"))
    out.append((5 * T >= 7.0 + 2 * T, f"stack {5 * T:.2f}: seat {3 * T:.2f} for the 7-thick 608, keepers each side"))
    g = plate(BEAR)
    lost = g.difference(g.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
    thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5]
    out.append((not thin, f"no wood under 3 ({len(thin)} thin)"))
    out.append((True, f"rod axis is {OFF:.1f} off the arm's centreline; M3x16 + T-nut (1515 slot) per hole"))
    return out


if __name__ == "__main__":
    bad = False
    for ok, t in checks():
        print("OK  " if ok else "BAD ", t); bad |= not ok
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.add_patch(plt.Rectangle((-70, -W1515 / 2), 140, W1515, fc="0.75", ec="k")); ax.text(-68, -3, "1515 arm", fontsize=8)
    g = plate(BEAR)
    ax.fill(*g.exterior.xy, fc="#d4a373", ec="k", alpha=.85)
    for ri in g.interiors:
        ax.fill(*ri.xy, fc="w", ec="k")
    ax.add_patch(plt.Circle((0, OFF), RACE / 2, fill=False, ec="r", ls="--")); ax.add_patch(plt.Circle((0, OFF), 4, fc="k"))
    ax.set_title(f"lever hub plate (seat ply shown; keepers have the 14 hole, red dashed): 608 {OFF:.1f} off the arm's centreline\n"
                 "stack per face: keeper, 3 seats, keeper (13.15). 4 M3 into the 1515's slot.", fontsize=8)
    ax.set_aspect("equal"); ax.set_xlim(-70, 70); ax.set_ylim(-20, 45)
    fig.tight_layout(); fig.savefig(HERE.parent / "views" / "lever_hub.png", dpi=100)
    if bad:
        sys.exit(1)
    if "--gcode" in sys.argv:
        n = int(sys.argv[sys.argv.index("--gcode") + 1]) if len(sys.argv) > sys.argv.index("--gcode") + 1 else 2
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "lever_hub"; out.mkdir(parents=True, exist_ok=True)
        files = ([quickplate.save_part(out / "lever_hub_seat.json", plate(BEAR), name="lever_hub_seat")] * (3 * n) +
                 [quickplate.save_part(out / "lever_hub_keep.json", plate(RACE), name="lever_hub_keep")] * (2 * n))
        for pl in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", f"lever_hub_x{n}", verbose=False):
            print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
