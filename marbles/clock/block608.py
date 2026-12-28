#!/usr/bin/env python3
"""Wooden 608 pillow block for the top/bottom lever arms on a 1 m x 2020 F (Alex 2026-12-28): fixed 608, no swivel.

One BLOCK = 4 plies bolted flat to one of F's y faces (the faces square to the axles):
  cap · seat · seat · cap   (Alex's proven stack: 2 seat plies 5.26 for the 7-thick 608, the caps flex to clamp it).
Use one block on EACH y face of F per arm: the two 608s straddle F about 31 apart (like the P08 pair), and the
8 mm rod runs beside F (axis 20 off F's +x face, x 30 from F's centreline = the design pivot), clear of F by 16.
The arm clamps the rod with its SK8 outboard of one block; a shaft collar outboard of the other locates it.

Plate 60 x 50 (3 beams x 50), from F's far (-x) edge to 50 past its centreline. M5.0 holes 10 in from every edge:
  the 3 at x 0 go into F's face slot (M5 x 16 + T-nuts); the rest are spare mount holes. The right-edge midpoint
  would sit on the bearing, so it is left out.
    python3 marbles/clock/block608.py [--alacarte]"""
import math, sys
from pathlib import Path
from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T = 2.63; M5 = 5.0; BEAR = 22.2; RACE = 14.0; ROD = 8.0; WOOD = 4.0
F_HALF = 10.0                         # 2020 F
X0, X1, Z0, Z1 = -10.0, 50.0, -25.0, 25.0
AXIS = (30.0, 0.0)                    # design pivot: x 30 from F's centreline
IN = 10.0                             # half a 2020 width
_c = [(X0 + IN, Z0 + IN), (X0 + IN, Z1 - IN), (X1 - IN, Z0 + IN), (X1 - IN, Z1 - IN)]
_m = [((X0 + X1) / 2, Z0 + IN), ((X0 + X1) / 2, Z1 - IN), (X0 + IN, 0.0), (X1 - IN, 0.0)]
def _clear(p): return math.dist(p, AXIS) - M5 / 2 - BEAR / 2 >= WOOD
HOLES = [p for p in _c + _m if _clear(p)]
DROPPED = [p for p in _c + _m if not _clear(p)]
INTO_F = [p for p in HOLES if abs(p[0]) < 1e-9]


def plate(bore):
    return box(X0, Z0, X1, Z1).difference(unary_union([Point(AXIS).buffer(bore / 2, 128)] + [Point(p).buffer(M5 / 2, 64) for p in HOLES]))


def parts():
    return {"b608_seat": (plate(BEAR), 4, "608 seat ply (2 per block, 2 blocks per arm)"),
            "b608_cap": (plate(RACE), 4, "cap ply (2 per block, 2 blocks per arm)")}


def checks():
    out = []
    w, h = X1 - X0, Z1 - Z0
    out.append((w % 20 == 0 or w % 50 == 0, f"plate {w:.0f} x {h:.0f} (3 x 2020 by 50)"))
    out.append((h % 50 == 0 or h % 20 == 0, "height 50"))
    out.append((M5 == 5.0, "mount holes M5.0 exactly"))
    out.append((len(INTO_F) == 3, f"{len(INTO_F)} holes on F's slot line (x 0)"))
    out.append((all(_clear(p) for p in HOLES), f"min wood hole-to-seat {min(math.dist(p, AXIS) - M5 / 2 - BEAR / 2 for p in HOLES):.2f}"))
    out.append((X1 - AXIS[0] - BEAR / 2 >= WOOD, f"wood seat-to-edge {X1 - AXIS[0] - BEAR / 2:.2f}"))
    ed = min(min(p[0] - X0, X1 - p[0], p[1] - Z0, Z1 - p[1]) for p in HOLES)
    out.append((abs(ed - IN) < 1e-9, f"holes {ed:.0f} in from the nearest edge ({ed - M5 / 2:.1f} wood)"))
    out.append((2 * T >= 5.0 and 2 * T < 7.0, f"seat 2 plies {2 * T:.2f} vs 608 7.0: protrudes {(7 - 2 * T) / 2:.2f} each side into the caps' flex (Alex's stack)"))
    out.append((RACE > 12.0 and RACE < BEAR, f"cap bore {RACE} clears the inner race (~12) and holds the outer"))
    gap = AXIS[0] - F_HALF - ROD / 2
    out.append((gap >= 10, f"rod clears F's +x face by {gap:.1f}"))
    out.append((True, f"608 centres {2 * (F_HALF + T + T):.1f} apart (straddling F); stack {4 * T:.2f} per face; rod from y -{F_HALF + 4 * T:.1f} to the arm"))
    out.append((True, f"dropped (would hit the seat): {DROPPED}"))
    return out


def draw(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 3, figsize=(15, 5.2))
    for a, (nm, (g, k, d)) in zip(axs[:2], parts().items()):
        a.fill(*g.exterior.xy, fc="burlywood", ec="k")
        for i in g.interiors: a.fill(*i.xy, fc="w", ec="k")
        a.axvspan(-10, 10, color="lightsteelblue", alpha=.4, zorder=0); a.text(-9, -24, "F (2020)\nbehind", fontsize=7)
        for p in HOLES: a.text(p[0] + 3, p[1] + 3, "F" if p in INTO_F else "", fontsize=7, color="b")
        a.set_title(f"{nm} x{k}: 60 x 50, {d}\nM5.0 holes 10 in ('F' = into F's slot); bore {BEAR if 'seat' in nm else RACE}", fontsize=8)
        a.set_aspect("equal"); a.set_xlim(-15, 55); a.set_ylim(-30, 30); a.grid(alpha=.3)
    a = axs[2]; a.set_title("SECTION through the axis (looking down F)\n2 blocks straddle F; rod beside F", fontsize=9)
    a.add_patch(plt.Rectangle((-10, -10), 20, 20, fc="lightsteelblue")); a.text(-7, -2, "F", fontsize=9)
    for s in (-1, 1):
        for k, c in enumerate(("saddlebrown", "burlywood", "burlywood", "saddlebrown")):
            y = s * (10 + k * T) if s > 0 else -(10 + (k + 1) * T)
            a.add_patch(plt.Rectangle((-10, y), 60, T, fc=c, ec="k", lw=.4))
        yb = (10 + T + T) * s
        a.add_patch(plt.Rectangle((30 - 11, yb - 3.5), 22, 7, fc="silver", ec="k", lw=.5))
    a.add_patch(plt.Rectangle((26, -45), 8, 95, fc="gainsboro", ec="k")); a.text(36, 40, "8 rod (turns with the arm)", fontsize=7)
    a.add_patch(plt.Rectangle((16, 24), 28, 14, fc="dimgray")); a.text(46, 28, "arm's SK8 (clamps rod)", fontsize=7)
    a.add_patch(plt.Rectangle((22, -30), 16, 6, fc="dimgray")); a.text(40, -29, "collar", fontsize=7)
    a.text(-12, -50, "608 = silver, seat plies tan, caps brown; y up the page, x across", fontsize=7)
    a.set_aspect("equal"); a.set_xlim(-15, 90); a.set_ylim(-55, 50)
    fig.tight_layout(); fig.savefig(path, dpi=100)


if __name__ == "__main__":
    bad = False
    for ok, t in checks():
        print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(HERE.parent / "views" / "block608.png")
    if bad:
        sys.exit(1)
    if "--alacarte" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "block608"; out.mkdir(parents=True, exist_ok=True)
        for nm, (g, _, _) in parts().items():
            f = quickplate.save_part(out / f"{nm}.json", g, name=nm)
            for pl in quickplate.plate([f], (300, 290), "ply3", HERE.parent / "gcode", nm, verbose=False):
                print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
