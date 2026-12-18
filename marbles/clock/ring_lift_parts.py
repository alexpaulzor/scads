#!/usr/bin/env python3
"""Cut parts for a ring lift test section (ply3), from the ring_lift_geom numbers, and their G-code.

A cassette = one strip segment of 2 ring positions (two ply3 layers) + two face-plate combs (one each side of the
strip). The test section: 4 lane-facing faces (M left/right, F left/right inner) x 2 cassettes = 4 ring positions
per face at pitch 30. Pitch 60 later: leave every other ring off and lengthen the stroke (70 .. 92).

Parts (all drawn in their own plane; x across the strip / comb, y along the slot):
  strip   10 x 60: ring notches 2.3 wide from the slot-bottom edge to 8.45 at 15 and 45; corner notches 2.75 x 5 on
          the face-side edge at both ends (the joint screw head sits flush in them).
  comb    from 2.7 off the slot centre to 26: windows 2.7 .. 11.43 from 1.03 below each ring to 15.94 above
          (the bottom edge is the rest stop), a 10.2 cut at each joint for the screw head, an M5 hole in the rail
          for an inside corner bracket to the beam's front / back face.
  mandrel ring-ID disc (17.95) with an M6 hole: stack on a threaded rod to coil the rings.
  ring jig ring groove (OD + 0.3 hole with the ID core cut in place) + iron notch: trim and hold for soldering.

    python3 marbles/clock/ring_lift_parts.py   # -> marbles/gcode/f<N>_ringlift_*.nc + previews, views/ring_lift_parts.png
"""
import math
import sys
from pathlib import Path

from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import ring_lift_geom as G  # noqa: E402
from laser_parts import gcode  # noqa: E402,F401  (puts quickcut on the path)
import quickplate  # noqa: E402

P = 30.0
SEG = 2 * P
STRIP_W = G.SLOT_DEPTH + G.STRIP_TOP            # 10
NOTCH_W, NOTCH_TO = 2.3, G.SLOT_DEPTH + G.XP + 1.15
HEAD_D, HEAD_H, CORNER_L = 9.5, 2.75, 5.0
SLOT_HALF = G.T + 0.07                           # comb's inner edge off the slot centre (strip is 2 x 2.63)
COMB_OUT = 26.0
WY, WZ0, WZ1 = G.plate_window()
RINGS = (P / 2, P / 2 + P)                       # ring positions in a segment (joints at 0 and SEG)
M5, M6 = 5.0, 6.4
RING_ID = G.D - 2 * G.RW                         # 17.95
RING_OD = G.D + 2 * G.RW                         # 22.05


def strip():
    g = box(0, 0, STRIP_W, SEG)
    for z in RINGS:
        g = g.difference(box(-1, z - NOTCH_W / 2, NOTCH_TO, z + NOTCH_W / 2))
    for z0 in (0, SEG - CORNER_L):
        g = g.difference(box(STRIP_W - HEAD_H, z0 - 0.01 if z0 == 0 else z0, STRIP_W + 1, z0 + CORNER_L + (0.01 if z0 else 0)))
    return g


def comb():
    g = box(SLOT_HALF, 0, COMB_OUT, SEG)
    for z in (RINGS[0] - P, *RINGS, RINGS[1] + P):       # windows of this segment's rings and the neighbours'
        g = g.difference(box(SLOT_HALF - 1, z + WZ0 - 0.0, WY, z + WZ1))
    for zj in (0, SEG):
        g = g.difference(Point(0, zj).buffer(10.2 / 2, 64))
    g = g.difference(Point((WY + COMB_OUT) / 2 + 2, SEG / 2).buffer(M5 / 2, 48))
    return g.intersection(box(0, 0, COMB_OUT + 1, SEG))


def mandrel():
    return Point(0, 0).buffer(RING_ID / 2, 128).difference(Point(0, 0).buffer(M6 / 2, 48))


def ring_jig():
    """a 40 x 40 plate: the ring's groove (OD + 0.3 hole, the ID core cut in place) with an iron notch at the top"""
    plate = box(-20, -20, 20, 20)
    hole = Point(0, 0).buffer((RING_OD + 0.3) / 2, 128)
    core = Point(0, 0).buffer((RING_ID - 0.2) / 2, 128).difference(Point(0, 0).buffer(M6 / 2, 48))
    iron = Point(0, G.D / 2).buffer(5.0, 48)
    return unary_union([plate.difference(unary_union([hole, iron])), core.difference(iron)])


def check():
    """the parts agree with the simulated geometry"""
    assert abs(NOTCH_TO - (G.SLOT_DEPTH + G.XP + 1.15)) < 1e-9
    assert STRIP_W - NOTCH_TO >= 1.5, "bridge over the notch too thin"
    c = comb()
    assert c.is_valid and c.area > 0
    # the rail stays clear of the ring's sweep (rings reach |y| = D/2 + RW)
    assert WY >= G.D / 2 + G.RW, (WY, G.D / 2 + G.RW)
    return True


def preview(parts, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, len(parts), figsize=(4.2 * len(parts), 5.2))
    for ax, (name, g, note) in zip(axs, parts):
        for gg in sorted(getattr(g, "geoms", [g]), key=lambda q: -q.area):
            ax.fill(*gg.exterior.xy, fc="#d4a373", ec="k", lw=.6)
            for r in gg.interiors:
                ax.fill(*r.xy, fc="w", ec="k", lw=.5)
        b = g.bounds
        ax.set_title(f"{name}\n{b[2] - b[0]:.1f} x {b[3] - b[1]:.1f}\n{note}", fontsize=8)
        ax.set_aspect("equal")
        ax.tick_params(labelsize=6)
    fig.tight_layout()
    fig.savefig(out, dpi=110)


def main():
    check()
    pdir = HERE.parent / "parts" / "ring_lift"
    pdir.mkdir(parents=True, exist_ok=True)
    for old in pdir.glob("*.json"):
        old.unlink()
    parts = {"strip": strip(), "comb": comb(), "mandrel": mandrel(), "ring_jig": ring_jig()}
    files = {k: quickplate.save_part(pdir / f"{k}.json", g, name=k) for k, g in parts.items()}
    gdir = HERE.parent / "gcode"
    # 4 faces x 2 cassettes: 16 strip layers, 16 combs; 4 mandrel discs and a ring jig
    out = []
    out += quickplate.plate([files["strip"]] * 16 + [files["comb"]] * 16, (300, 290), "ply3", gdir, "ringlift_test", verbose=False)
    out += quickplate.plate([files["mandrel"]] * 4 + [files["ring_jig"]], (300, 290), "ply3", gdir, "ringlift_tools", verbose=False)
    for p in out:
        print(p.name)
    preview([("strip (x16)", parts["strip"], "notch down into the slot"),
             ("comb (x16)", parts["comb"], "flip for the other side"),
             ("mandrel (x4)", parts["mandrel"], "ring ID 17.95, M6 rod"),
             ("ring jig (x1)", parts["ring_jig"], "groove 22.35 / 17.75, iron notch")],
            HERE.parent / "views" / "ring_lift_parts.png")
    print(HERE.parent / "views" / "ring_lift_parts.png")


if __name__ == "__main__":
    main()
