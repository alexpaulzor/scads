#!/usr/bin/env python3
"""Jig for a finished TAIL RING (Alex 2026-12-24): one ply3 plate on a 2020, like the f15 ring jig.
The ring lies in a through-cut seat (the 2020's face is the floor), centred on the slot line; its tails lie in two
straight slots along the tangent; the crossing sits in a solder pocket (same 9 mm as the other jigs) that overhangs
the 2020's edge, so there's open air under it for a sloppy blob and room for the iron. Tick marks at +-15 on the tail
slots show where to trim (tails 15 from the crossing); slots run to +-25 so untrimmed 100 mm blanks fit.
Two M5 on the slot line, like f15.     python3 marbles/clock/ring_tail_jig.py"""
import math
import sys
from pathlib import Path
from shapely.geometry import Point, box, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
RING_D = 20.4          # wire centreline: soldered on the 18.64 mandrel with ~1.75 wire
WIRE = 2.05            # cut for the thicker wire; 1.75 sits 0.15 loose each side
CLR = 0.1
POCKET_R = 4.5         # as f15
TAIL_SLOT = 25.0       # slots reach this far from the crossing
TRIM = 15.0            # trim mark
PLATE = (72.0, 40.0)
M5 = 5.4
MOUNT_X = 28.0


def jig():
    r = RING_D / 2
    seat = Point(0, 0).buffer(r + WIRE / 2 + CLR, 256)
    yt = -r                                              # tails along the tangent on the -y side
    slots = box(-TAIL_SLOT, yt - WIRE / 2 - CLR - 0.1, TAIL_SLOT, yt + WIRE / 2 + CLR + 0.1)
    pocket = Point(0, yt).buffer(POCKET_R, 64)
    pry = unary_union([Point((r + WIRE / 2) * math.cos(a), (r + WIRE / 2) * math.sin(a)).buffer(2.0, 32)
                       for a in (math.radians(40), math.radians(140))])
    ticks = unary_union([Polygon([(sx * TRIM - 1.0, yt + WIRE / 2), (sx * TRIM + 1.0, yt + WIRE / 2), (sx * TRIM, yt + WIRE / 2 + 2.0)])
                         for sx in (-1, 1)])
    plate = box(-PLATE[0] / 2, -PLATE[1] / 2, PLATE[0] / 2, PLATE[1] / 2)
    holes = unary_union([Point(sx * MOUNT_X, 0).buffer(M5 / 2, 48) for sx in (-1, 1)])
    return plate.difference(unary_union([seat, slots, pocket, pry, ticks, holes]))


def checks(g):
    out = []
    lost = g.difference(g.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
    thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5]
    out.append((g.geom_type == "Polygon" and not thin, f"one piece, no wood under 3 ({len(thin)} thin)"))
    r = RING_D / 2
    out.append((True, f"seat {2 * (r + WIRE / 2 + CLR):.2f} across for a ring {RING_D} on its centreline "
                f"(OD {RING_D + 1.75:.2f} with 1.75 wire, {RING_D + WIRE:.2f} with 2.05)"))
    out.append((-r - POCKET_R < -10.0, f"solder pocket reaches y {-r - POCKET_R:.1f}, past the 2020's edge (-10): open below"))
    out.append((True, f"trim ticks at +-{TRIM:.0f} from the crossing; slots to +-{TAIL_SLOT:.0f}"))
    return out


if __name__ == "__main__":
    g = jig()
    bad = False
    for ok, t in checks(g):
        print("OK  " if ok else "BAD ", t); bad |= not ok
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.fill(*g.exterior.xy, fc="#d4a373", ec="k", lw=.6)
    for ri in g.interiors:
        ax.fill(*ri.xy, fc="w", ec="k", lw=.5)
    ax.add_patch(plt.Circle((0, 0), RING_D / 2, fill=False, ec="darkorange", lw=1.8))
    ax.plot([-18, 18], [-RING_D / 2, -RING_D / 2], color="darkorange", lw=1.8)
    ax.axhspan(-10, 10, color="0.6", alpha=.15); ax.text(30, 8, "2020 face", fontsize=8)
    ax.set_aspect("equal"); ax.set_title("tail-ring jig: seat, tail slots, solder pocket over the 2020's edge, trim ticks at +-15", fontsize=9)
    fig.tight_layout(); fig.savefig(HERE.parent / "views" / "ring_tail_jig.png", dpi=110)
    if bad:
        sys.exit(1)
    from laser_parts import gcode  # noqa: F401
    import quickplate, ala_carte
    pdir = HERE.parent / "parts" / "ring_tail_jig"; pdir.mkdir(parents=True, exist_ok=True)
    f = quickplate.save_part(pdir / "ring_tail_jig.json", g, name="ring_tail_jig")
    for pl in quickplate.plate([f], (300, 290), "ply3", HERE.parent / "gcode", "ring_tail_jig", verbose=False):
        print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
