#!/usr/bin/env python3
"""D-ring re-forming tool (Alex 2026-12-24): press an existing soldered round ring into a D, flat at the hinge, so it
can't spin behind the wood strip. One ply3 layer each, mounted on a 2020 like the f15 ring jig:

  outer  plate with the D-shaped groove cut through; M5 mount holes at x +-28 on the slot line (y 0)
  core   the D island cut free from the groove; one M5 through its centre into a T-nut in the same slot

The groove's centreline is the D with the same wire length as the round ring (jig centreline 20.05), so the ring
goes in without stretching. Flat on the -x side; the solder pocket on the round side opposite it (+x, on the slot
line, over the slot opening) so the blob has room. Two sizes: 10 mm flat (30 deg corners) and 12 mm flat (36 deg);
the 12 mm outer plate has a second small marker hole.

    python3 marbles/clock/ring_dtool.py      # checks, views/ring_dtool.png, G-code
"""
import math
import sys
from pathlib import Path
from shapely.geometry import Point, box, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))

D_JIG = 20.05                   # the rings' centreline diameter (f15 jig)
WIRE = 2.05                     # design wire (Alex measured ~1.75: the groove is then 0.3 loose)
GROOVE_CLR = 0.05               # outer wall over the wire
CORE_CLR = 0.3                  # core under the wire
M5, M5_CLR = 5.1, 5.4
JIG_W, JIG_L = 40.0, 72.0
MOUNT = [(sx * 28.0, 0.0) for sx in (-1, 1)]
POCKET_R = 4.5
SIZES = {"10": 30.0}              # flat length label -> corner angle (deg); add "12": 36.0 for a 12 mm flat


def d_centreline(beta_deg):
    """D on the wire centreline with the round ring's length: arc radius R, flat at x = -c"""
    b = math.radians(beta_deg)
    P = math.pi * D_JIG
    R = P / (2 * math.sin(b) + 2 * math.pi - 2 * b)
    c = R * math.cos(b)
    circ = Point(0, 0).buffer(R, 512)
    return circ.intersection(box(-c, -R - 1, R + 1, R + 1)), R, c, 2 * R * math.sin(b)


def tool(beta_deg, marks):
    C, R, c, flat = d_centreline(beta_deg)
    outer_hole = C.buffer(WIRE / 2 + GROOVE_CLR, 64)
    core = C.buffer(-(WIRE / 2 + CORE_CLR), join_style=2)
    joint = Point(R, 0)
    pocket = joint.buffer(POCKET_R, 64)
    pry = unary_union([Point(R * math.cos(a), R * math.sin(a)).buffer(2.0, 32) for a in (math.radians(120), math.radians(240))])
    plate = box(-JIG_L / 2, -JIG_W / 2, JIG_L / 2, JIG_W / 2)
    holes = [Point(x, y).buffer(M5_CLR / 2, 48) for x, y in MOUNT]
    holes += [Point(-JIG_L / 2 + 5 + 4 * k, JIG_W / 2 - 5).buffer(1.0, 16) for k in range(marks)]   # size marker
    outer = plate.difference(unary_union([outer_hole, pocket, pry] + holes))
    core = core.difference(unary_union([Point(0, 0).buffer(M5 / 2, 48), pocket]))
    return outer, core, dict(R=R, c=c, flat=flat, depth=R + c, width=2 * R)


def checks(outer, core, g):
    out = []
    out.append((outer.geom_type == "Polygon", "outer plate one piece"))
    out.append((core.geom_type == "Polygon", "core one piece"))
    web = min(Point(x, y).distance(outer.exterior) for x, y in MOUNT)
    gap = min(Point(x, y).buffer(M5_CLR / 2).distance(Point(0, 0).buffer(g["R"] + WIRE / 2 + 1.1)) for x, y in MOUNT)
    out.append((gap > 3.0, f"wood between the groove and the mount holes {gap:.2f}"))
    lost = outer.difference(outer.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
    thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5]
    out.append((not thin, f"no wood under 3 in the outer plate ({len(thin)} spots)"))
    return out


def main():
    from laser_parts import gcode  # noqa: F401  (puts quickplate on the path)
    import quickplate
    import ala_carte
    pdir = HERE.parent / "parts" / "ring_dtool"
    pdir.mkdir(parents=True, exist_ok=True)
    files, views = [], []
    for k, (lab, beta) in enumerate(SIZES.items()):
        outer, core, g = tool(beta, k + 1)
        print(f"D flat {g['flat']:.2f} ({beta:.0f} deg corners): arc R {g['R']:.2f}, flat at {g['c']:.2f}; ring flat-to-tip "
              f"{g['depth']:.2f} (round 20.05), width {g['width']:.2f}  [wire centreline]")
        for ok, t in checks(outer, core, g):
            print("   OK " if ok else "   BAD", t)
        files += [quickplate.save_part(pdir / f"dtool{lab}_outer.json", outer, name=f"dtool{lab}_outer"),
                  quickplate.save_part(pdir / f"dtool{lab}_core.json", core, name=f"dtool{lab}_core")]
        views.append((lab, outer, core, g))
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.5))
    for ax, (lab, outer, core, g) in zip(axs, views):
        for gg in (outer, core):
            ax.fill(*gg.exterior.xy, fc="#d4a373", ec="k", lw=.6)
            for r in gg.interiors:
                ax.fill(*r.xy, fc="w", ec="k", lw=.5)
        C, *_ = d_centreline(SIZES[lab])
        ax.plot(*C.exterior.xy, "b--", lw=.8)
        ax.axhline(0, color="r", lw=.5, ls=":")
        ax.set_title(f"{lab} mm flat (hinge side, left), solder pocket right\nring flat-to-tip {g['depth']:.1f}, "
                     f"width {g['width']:.1f} (centreline); red: 2020 slot line", fontsize=9)
        ax.set_aspect("equal")
    fig.tight_layout(); fig.savefig(HERE.parent / "views" / "ring_dtool.png", dpi=110)
    for pl in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "ring_dtool", verbose=False):
        print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")


if __name__ == "__main__":
    main()
