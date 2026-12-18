#!/usr/bin/env python3
"""Ring-making tools for the ring lift (ply3), M5 throughout: coil the wire on a mandrel, cut the coil along one
line into single turns, close each turn in the jig, trim the overlap, solder.

Sizes come from the ring (ring_test.py: D = 20 on the wire centreline, 14ga = 2.05 wire):
  jig groove  outer wall D + wire + GROOVE_CLR: the cut turn springs open against it, so this wall sets the ring.
              inner core a little smaller than the ring's ID so the turn drops in.
  mandrel     a turn cut from the coil is pi (Dm + wire) long whatever the spring-back does to its diameter. In the
              jig it needs pi * D_jig plus OVERLAP to trim, so Dm = (pi * D_jig + OVERLAP) / pi - wire.

Parts:
  mandrel disc (x MANDRELS)  Dm, M5 hole: stack on an M5 rod, clamp with a washer and nut each end (the wire's start
                             under one washer), chuck the rod.
  jig top                    40 x 72, straight onto a beam: the ring groove, M5 mount holes at x = +-28 and the solder
                             pocket at the joint, all on the slot's line (y = 0), so the joint sits over the slot opening.
  jig core                   cut free from the groove; one M5 through its centre into a T-nut in the same slot. Drop
                             the ring in, the core inside it, tighten: the ring (springing out against the groove's
                             outer wall) sets the core's place, which only has to stop the ring closing up.

    python3 marbles/clock/ring_tools.py [--gcode]   # -> views/ring_tools.png (+ marbles/gcode/f<N>_ringtools_*.nc)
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
JIG_W, JIG_L = 40.0, 72.0
MOUNT = [(sx * 28.0, 0.0) for sx in (-1, 1)]
JOINT = (D_JIG / 2, 0.0)        # the joint (solder) point, on the slot's line: over the slot opening
POCKET_R = 4.5                  # top layer: iron and cutters reach the joint


def mandrel():
    return Point(0, 0).buffer(DM / 2, 128).difference(Point(0, 0).buffer(M5 / 2, 48))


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
    out.append((all(abs(y) < 1e-9 for _, y in MOUNT) and abs(JOINT[1]) < 1e-9,
                "mount holes, the core's centre and the joint on one line: one beam slot takes them all, the joint "
                f"over the {RT.OPEN} slot opening"))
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
    parts = {"mandrel": mandrel(), "jig_top": top, "jig_core": core}
    pdir = HERE.parent / "parts" / "ring_tools"
    pdir.mkdir(parents=True, exist_ok=True)
    f = {k: quickplate.save_part(pdir / f"{k}.json", g, name=k) for k, g in parts.items()}
    for old in pdir.glob("*.json"):
        if old.stem not in parts:
            old.unlink()
    out = [] if "--gcode" not in sys.argv else quickplate.plate([f["mandrel"]] * MANDRELS + [f["jig_top"], f["jig_core"]],
                           (300, 290), "ply3", HERE.parent / "gcode", "ringtools", verbose=False)
    for p in out:
        print(p)
    preview([(f"mandrel disc (x{MANDRELS})", parts["mandrel"], f"{DM:.2f}: {OVERLAP:.0f} overlap per turn"),
             ("jig top", top, f"groove {CORE:.2f} / {OUTER:.2f}, solder pocket, pry notches"),
             ("jig core", core, "M5 through the centre into the beam slot"),
             ],
            HERE.parent / "views" / "ring_tools.png")
    print(HERE.parent / "views" / "ring_tools.png")


if __name__ == "__main__":
    main()
