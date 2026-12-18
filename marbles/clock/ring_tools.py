#!/usr/bin/env python3
"""Ring-making tools for the ring lift (ply3), M5 throughout: coil the wire on a mandrel, cut the coil along one
line into single turns, close each turn in the jig, trim the overlap, solder.

Sizes come from the ring (ring_test.py: D = 20 on the wire centreline, 14ga = 2.05 wire):
  jig groove  outer wall D + wire + GROOVE_CLR: the cut turn springs open against it, so this wall sets the ring.
              inner core a little smaller than the ring's ID so the turn drops in.
  mandrel     a turn cut from the coil is pi (Dm + wire) long whatever the spring-back does to its diameter. In the
              jig it needs pi * D_jig plus OVERLAP to trim, so Dm = (pi * D_jig + OVERLAP) / pi - wire.

Parts:
  mandrel disc (x MANDRELS)  Dm, M5 hole: stack on an M5 rod between the flanges, clamp with nuts, chuck the rod.
  flange (x 2)               30, M5 hole, a wire-anchor hole where the wire leaves the mandrel's surface.
  jig top                    40 x 72: ring groove (the core island is cut free and glued to the floor), solder pocket
                             at the joint, two pry notches, M5 mount holes.
  jig floor                  same outline, solid: M5 centre hole (aligns the core at glue-up), hole under the joint,
                             mount holes.
  backplate                  same as the floor (trace it onto scrap if you like).
  Mount holes at x = +-28 on y = -10, 0, +10: one 2020 slot uses the y = 0 pair, a 2040's two slots the y = +-10 four.

    python3 marbles/clock/ring_tools.py   # -> marbles/gcode/f<N>_ringtools_*.nc, views/ring_tools.png
"""
import math
import sys
from pathlib import Path

from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import ring_test as RT  # noqa: E402

D, WIRE = RT.D, RT.WIRE
M5 = 5.1                        # snug on an M5 rod / screw (mandrel, core)
M5_CLR = 5.4                    # mount screws
MANDRELS = 8
OVERLAP = 2.0                   # wire to trim off at the joint
GROOVE_CLR = 0.05               # outer wall over the ring's OD
CORE_CLR = 0.3                  # core under the ring's ID
OUTER = D + WIRE + GROOVE_CLR   # 22.10: the ring's OD in the jig
D_JIG = OUTER - WIRE            # 20.05 on the centreline
CORE = D - WIRE - CORE_CLR      # 17.65
DM = (math.pi * D_JIG + OVERLAP) / math.pi - WIRE
FLANGE = 30.0
ANCHOR_R = DM / 2 + WIRE / 2    # where the wire's centre leaves the mandrel
JIG_W, JIG_L = 40.0, 72.0
MOUNT = [(sx * 28.0, y) for sx in (-1, 1) for y in (-10.0, 0.0, 10.0)]
JOINT = (0.0, D_JIG / 2)        # the joint (solder) point on the ring, toward +y
POCKET_R = 4.5                  # top layer: iron and cutters reach the joint
UNDER_R = 3.5                   # floor and backplate: air under the joint


def mandrel():
    return Point(0, 0).buffer(DM / 2, 128).difference(Point(0, 0).buffer(M5 / 2, 48))


def flange():
    g = Point(0, 0).buffer(FLANGE / 2, 128).difference(Point(0, 0).buffer(M5 / 2, 48))
    return g.difference(Point(ANCHOR_R, 0).buffer(1.3, 32))


def _plate():
    return box(-JIG_L / 2, -JIG_W / 2, JIG_L / 2, JIG_W / 2).difference(
        unary_union([Point(x, y).buffer(M5_CLR / 2, 48) for x, y in MOUNT]))


def jig_top():
    """plate with the ring groove cut through (the core comes out as its own piece, glued to the floor)"""
    pocket = Point(*JOINT).buffer(POCKET_R, 64)
    pry = unary_union([Point(OUTER / 2 * math.cos(a), OUTER / 2 * math.sin(a)).buffer(2.0, 32)
                       for a in (math.radians(210), math.radians(330))])
    hole = unary_union([Point(0, 0).buffer(OUTER / 2, 256), pocket, pry])
    core = Point(0, 0).buffer(CORE / 2, 256).difference(unary_union([Point(0, 0).buffer(M5 / 2, 48), pocket]))
    return _plate().difference(hole), core


def jig_floor():
    return _plate().difference(unary_union([Point(0, 0).buffer(M5 / 2, 48), Point(*JOINT).buffer(UNDER_R, 64)]))


def checks():
    out = []
    turn = math.pi * (DM + WIRE)
    need = math.pi * D_JIG
    out.append((abs(turn - need - OVERLAP) < 1e-9, f"a turn off the {DM:.2f} mandrel is {turn:.2f} long; the jig's ring "
                f"(centreline {D_JIG:.2f}) needs {need:.2f}: {turn - need:.2f} overlap to trim"))
    out.append((OUTER - CORE >= 2 * WIRE * 1.0 and (OUTER - CORE) / 2 - WIRE > 0.1,
                f"groove {(OUTER - CORE) / 2:.2f} wide for the {WIRE} wire, {RT.T} deep (one ply layer): the wire sits "
                f"{RT.T - WIRE:.2f} below the surface"))
    top, core = jig_top()
    out.append((core.geom_type == "Polygon", f"core island one piece, {CORE:.2f} across, M5 centre hole"))
    web = min(Point(x, y).distance(Point(0, 0).buffer(OUTER / 2)) - M5_CLR / 2 for x, y in MOUNT)
    out.append((web > 3.0, f"wood between the groove and the nearest mount hole {web:.2f}"))
    out.append((top.geom_type == "Polygon", "jig top one piece"))
    out.append((POCKET_R > WIRE and POCKET_R < (D_JIG / 2 - M5 / 2), f"solder pocket {2 * POCKET_R:.0f} across at the "
                "joint; it bites the core but leaves its centre hole"))
    out.append((abs(ANCHOR_R - (DM / 2 + WIRE / 2)) < 1e-9 and ANCHOR_R + 1.3 < FLANGE / 2 - 2,
                f"flange anchor hole at r {ANCHOR_R:.2f}, the wire's centre as it leaves the mandrel"))
    return out


def preview(parts, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, len(parts), figsize=(3.9 * len(parts), 5.0))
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
    fig.savefig(out, dpi=120)


def main():
    bad = False
    for ok, t in checks():
        print("OK  " if ok else "BAD ", t)
        bad |= not ok
    if bad:
        sys.exit(1)
    from laser_parts import gcode  # noqa: F401  (puts quickcut on the path)
    import quickplate
    top, core = jig_top()
    parts = {"mandrel": mandrel(), "flange": flange(), "jig_top": top, "jig_core": core, "jig_floor": jig_floor(),
             "backplate": jig_floor()}
    pdir = HERE.parent / "parts" / "ring_tools"
    pdir.mkdir(parents=True, exist_ok=True)
    f = {k: quickplate.save_part(pdir / f"{k}.json", g, name=k) for k, g in parts.items()}
    out = quickplate.plate([f["mandrel"]] * MANDRELS + [f["flange"]] * 2 +
                           [f["jig_top"], f["jig_core"], f["jig_floor"], f["backplate"]],
                           (300, 290), "ply3", HERE.parent / "gcode", "ringtools", verbose=False)
    for p in out:
        print(p)
    preview([(f"mandrel disc (x{MANDRELS})", parts["mandrel"], f"{DM:.2f}: {OVERLAP:.0f} overlap per turn"),
             ("flange (x2)", parts["flange"], "wire anchor hole at the coil"),
             ("jig top", top, f"groove {CORE:.2f} / {OUTER:.2f}, solder pocket, pry notches"),
             ("jig core (glue to floor)", core, "align with an M5 bolt"),
             ("jig floor / backplate", parts["jig_floor"], "mount: 2020 y=0 pair, 2040 y=+-10 four")],
            HERE.parent / "views" / "ring_tools.png")
    print(HERE.parent / "views" / "ring_tools.png")


if __name__ == "__main__":
    main()
