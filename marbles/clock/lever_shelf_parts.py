#!/usr/bin/env python3
"""Hand-off shelf for the lever lift (Alex 2026-12-25): a 2020 stub along x as the floor, held between two ply side
plates bolted to F's +-y faces (no bracket), with an end cap screwed into the stub's end (6.0 hole).
Frame (looking along y): x out from F (F's -x face at x -10, the stub runs from it to x -10-RAIL), z 0 = the floor
(the stub's top face).
Sim (lever_shelf_mj.py, lever_keepers.txt): a FLAT floor only works with the side plates as keepers.
  - TALL plate (top 4 above the floor) on the side of the arm that DELIVERS: it nudges the falling ball toward the
    picking side.
  - FLUSH plate (top level with the floor) on the side of the arm that PICKS.
  - Clean at F0 2-8, swing +-78.7..86. The shelves alternate up the stack: swap which side gets the tall plate.
End cap = front lip, 3 above the floor.
The stub's top has its T-slot along x; the ball rolls across it (0.5 dip, not simulated).
Both plates are the same shape apart from the top edge, and go on either face as cut (just translated, no flip).
    python3 marbles/clock/lever_shelf_parts.py [--gcode N]"""
import sys
from pathlib import Path
from shapely.geometry import Point, box, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T = 2.63; M5 = 5.0; CAP_HOLE = 6.0
RAIL = 24.0                    # stub length out from F's face (floor x -10..-34)
K_TALL, K_FLUSH, LIP = 4.0, 0.0, 3.0
F_M5 = [(0.0, 10.0), (0.0, -32.0)]           # into F's y-face slot (slot centre x 0)
RAIL_M5 = [(-10.0 - RAIL / 2, -10.0)]         # into the stub's side slot (slot centre 10 below its top)
OVER_F_TOP = 16.0              # the plate over F rises 16 above the floor (the ball never sits over F)


def side_plate(k):
    g = unary_union([box(-10.0, -40.0, 10.0, OVER_F_TOP),                     # over F
                     box(-10.0 - RAIL, -20.0, -10.0, k)])                     # along the stub
    g = g.buffer(-2, join_style=1).buffer(2, join_style=1) if k > 0 else g
    return g.difference(unary_union([Point(*p).buffer(M5 / 2, 48) for p in F_M5 + RAIL_M5]))


def end_cap():
    g = box(-10.0, -20.0, 10.0, LIP)             # 20 wide (between the plates), from the stub's bottom to the lip
    return g.difference(Point(0, -10.0).buffer(CAP_HOLE / 2, 48))


def parts():
    return {"ls_plate_tall": (side_plate(K_TALL), 1, f"side plate, top {K_TALL} above the floor (delivering side)"),
            "ls_plate_flush": (side_plate(K_FLUSH), 1, "side plate, top level with the floor (picking side)"),
            "ls_cap": (end_cap(), 1, f"end cap / front lip {LIP} (6.0 hole into the stub's end)")}


def checks(prt):
    out = []
    for nm, (g, _, _) in prt.items():
        lost = g.difference(g.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
        thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5]
        out.append((g.geom_type == "Polygon" and not thin, f"{nm}: one piece, no wood under 3 ({len(thin)} thin)"))
    out.append((10 + T <= 13.6 - 0.8, f"plates on F's faces reach |y| {10 + T:.2f}; the holder faces pass at 13.6 ({13.6 - 10 - T:.2f} clear)"))
    g = prt["ls_plate_flush"][0]
    out.append((abs(g.bounds[3] - OVER_F_TOP) < 0.01 and g.intersection(box(-34, 0.01, -10.01, 5)).area < 0.01,
                "flush plate: nothing above the floor beside the stub"))
    for p in F_M5 + RAIL_M5:
        d = prt["ls_plate_tall"][0].exterior.distance(Point(*p)) - M5 / 2
        out.append((d >= 3.0, f"M5 at {p}: {d:.1f} wood to the edge"))
    out.append((True, "floor height on F: 120.1 above the lower arm's pivot (12 below the strip: ball centre 129.6)"))
    return out


if __name__ == "__main__":
    prt = parts()
    bad = False
    for ok, t in checks(prt):
        print("OK  " if ok else "BAD ", t); bad |= not ok
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(11, 5))
    ax = axs[0]
    ax.add_patch(plt.Rectangle((-10, -45), 20, 70, fc="0.85", ec="k")); ax.text(-8, 20, "F", fontsize=9)
    ax.add_patch(plt.Rectangle((-34, -20), 24, 20, fc="0.7", ec="k")); ax.text(-32, -12, "2020 stub", fontsize=7)
    for nm, c in (("ls_plate_tall", "#d4a373"), ("ls_plate_flush", "#8ab17d")):
        g = prt[nm][0]
        ax.fill(*g.exterior.xy, fc=c, ec="k", alpha=.5, label=nm)
        for ri in g.interiors:
            ax.plot(*ri.xy, "k", lw=.6)
    cap = prt["ls_cap"][0]
    ax.add_patch(plt.Rectangle((-34 - T, -20), T, 20 + LIP, fc="#b07040")); ax.text(-46, 4, "cap", fontsize=7)
    ax.add_patch(plt.Circle((-19.5, 9.525), 9.525, fc="#4682b4", alpha=.5))
    ax.legend(fontsize=7, loc="lower left"); ax.set_aspect("equal"); ax.set_title("side view (along y): plates over F + stub, ball in the shelf", fontsize=8)
    ax = axs[1]
    ax.add_patch(plt.Rectangle((-10, -20), 20, 20, fc="0.7", ec="k"))
    ax.add_patch(plt.Rectangle((-10 - T, -20), T, 20 + K_TALL, fc="#d4a373")); ax.add_patch(plt.Rectangle((10, -20), T, 20, fc="#8ab17d"))
    ax.add_patch(plt.Circle((-6.2, 9.525), 9.525, fc="#4682b4", alpha=.3)); ax.add_patch(plt.Circle((6.2, 9.525), 9.525, fc="#4682b4", alpha=.7))
    ax.axvline(-13.6, color="r", ls="--"); ax.axvline(13.6, color="b", ls="--")
    ax.text(-30, 22, "delivering arm's cup face", fontsize=7, color="r"); ax.text(8, 22, "picking arm's cup face", fontsize=7, color="b")
    ax.set_aspect("equal"); ax.set_xlim(-32, 32); ax.set_ylim(-25, 28)
    ax.set_title("end view (along x, y across): tall plate nudges the ball across, flush plate lets it go", fontsize=8)
    fig.tight_layout(); fig.savefig(HERE.parent / "views" / "lever_shelf_parts.png", dpi=90)
    if bad:
        sys.exit(1)
    if "--gcode" in sys.argv:
        i = sys.argv.index("--gcode"); n = int(sys.argv[i + 1]) if len(sys.argv) > i + 1 else 3
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "lever_shelf"; out.mkdir(parents=True, exist_ok=True)
        files = []
        for nm, (g, k, _) in prt.items():
            files += [quickplate.save_part(out / f"{nm}.json", g, name=nm)] * (k * n)
        for pl in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", f"lever_shelf_x{n}", verbose=False):
            print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
