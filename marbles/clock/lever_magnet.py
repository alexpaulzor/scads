#!/usr/bin/env python3
"""Magnet holder for a 1515 lever, mountable ANYWHERE along it (Alex 2026-12-25 rev 3: no end dependence, so moving
it needs no recut).
REV 3: the bracket and cup sit BESIDE the arm (cup V_CUP off the arm's centreline), so the bracket never lands on the
1515, wherever the holder is bolted. 2 M3.0 holes on the arm's centreline go into T-nuts in the 1515's face slot;
slide the holder along the arm to set the radius. Spacers: cut SPACERS per holder and stack 0..SPACERS.
TODO (Alex): slanted-magnet variant: the front pole behind 1 ply (grabs through the shelf wall), the behind pole 1 more
ply out with the cup over it, and an ice-cream-cone slot from the strong pole to the cup. Not drawn yet.
Rev 2 text, still true: It holds an HDD magnet bracket (type A, as f77) and
a marble cup, so the ball rides BESIDE the lever's plane, not in its sweep. That is what lets both sides share the
hand-off shelves.

Bolts flat to the 1515's gap-side face:
  - 2 M3 into T-nuts in its slot; slide it along the arm to set the radius;
  - the bracket hangs past the arm's end.

Stack, from the 1515 face out:
  - BASE ply: 6 PLUS-shaped M3 slots on a ring round the cup (Alex: generic, so most bracket variants find 2 holes
    that fit; heads on the ball side, nuts on the bracket);
  - SPACER ply (optional, weakens the pull): head windows, no cup;
  - CUP ply: head windows + the 12 cup (the ball sinks 2.13 and sits 0.5 off the ply below, as f77).

Slide the magnet until its pole is under the cup. For the other side, the same parts turn over (a rotation, not a
mirror).
    python3 marbles/clock/lever_magnet.py [--gcode N]"""
import sys
from pathlib import Path
from shapely.geometry import Point, LineString, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import m_magsec as MS

T = 2.63; M3 = 3.0; CUP = 12.0; HEAD_W = 7.0
BEAM = 20.0                     # rev 5 (Alex): 2020 x 400 arms
MOUNT = 5.0                     # rev 5: M5.0 mount holes into the beam (bracket slots stay M3 for the HDD bracket)
TRAVEL = 8.0
BR_TH = 90                      # bracket long axis along the arm (u), holes at u -22.4 / +28.9 from the magnet
ARM_END = 0.0
U_MAG = 0.0                     # cup u (along the arm) in the holder's own frame
V_CUP = 40.0                    # cup offset across the arm from its centreline (plate centre)
SPACERS = 2
RING_R, N_PLUS, ARM = 24.0, 6, 8.0   # plus slots: on a ring round the cup, each arm +-8

U0, U1, V0, V1 = -50.0, 50.0, -10.0, 90.0    # 100 x 100 (2 units); bottom edge = the 2020's far edge
EDGE_IN = 10.0                  # rule: mount holes half a 2020 width in from the edge


def bracket(du=0.0):
    out, h = MS.bracket(BR_TH, U_MAG + du, V_CUP, pair=(0, 1))
    return out, [(p.x, p.y) for p in h]


def outline():
    return box(U0, V0, U1, V1)


def plus_lines():
    import math
    out = []
    for k in range(N_PLUS):
        a = math.radians(360 / N_PLUS * k)
        cx, cy = U_MAG + RING_R * math.cos(a), V_CUP + RING_R * math.sin(a)
        rx, ry = math.cos(a), math.sin(a)
        out += [LineString([(cx - ARM * rx, cy - ARM * ry), (cx + ARM * rx, cy + ARM * ry)]),
                LineString([(cx + ARM * ry, cy - ARM * rx), (cx - ARM * ry, cy + ARM * rx)])]
    return out


def slots(width):
    return unary_union([l.buffer(width / 2, 32) for l in plus_lines()])


def fits(pair, step_deg=1, offs=tuple(x / 2 for x in range(-8, 9)), want=False):
    """placements of bracket A (this hole pair) with the magnet within +-4 of the cup and both holes on plus centrelines"""
    from shapely.affinity import rotate as rot, translate as tr
    lines = unary_union(plus_lines())
    arm = box(-200, -BEAM / 2 - 1, 200, BEAM / 2 + 1)      # the beam runs right through: holder anywhere along it
    n = 0; found = []
    for th in range(0, 360, step_deg):
        out, h = MS.bracket(th, 0, 0, pair=pair)
        for dx in offs:
            for dy in offs:
                hs = [Point(p.x + U_MAG + dx, p.y + V_CUP + dy) for p in h]
                if all(lines.distance(p) <= 0.35 for p in hs):
                    if not tr(out, U_MAG + dx, V_CUP + dy).intersects(arm):
                        n += 1; found.append((th, dx, dy))
    return (n, found) if want else n


def mount_pts():
    """rule (Alex): a hole at every corner and edge midpoint, EDGE_IN from the edges. The bottom row (v 0) sits on
    the 1515's centreline and bolts into its slot; the rest are spares for later use."""
    us = (U0 + EDGE_IN, (U0 + U1) / 2, U1 - EDGE_IN)
    vs = (V0 + EDGE_IN, (V0 + V1) / 2, V1 - EDGE_IN)
    return [(u, v) for u in us for v in vs if not (u == us[1] and v == vs[1])]


def arm_holes():
    return unary_union([Point(u, v).buffer(MOUNT / 2, 32) for u, v in mount_pts()])


def parts():
    base = outline().difference(unary_union([slots(M3), arm_holes()]))
    spacer = outline().difference(unary_union([slots(HEAD_W), arm_holes()]))
    cup = spacer.difference(Point(U_MAG, V_CUP).buffer(CUP / 2, 96))
    return {"lm_base": (base, 1, "base ply: bracket slots +-8"),
            "lm_spacer": (spacer, SPACERS, f"spacer ply: stack 0..{SPACERS} (each adds 2.63 between magnet and ball)"),
            "lm_cup": (cup, 1, "cup ply: 12 cup over the magnet")}


def checks(prt):
    out = []
    out.append((V_CUP - CUP / 2 - BEAM / 2 >= 8.5, f"cup edge {V_CUP - CUP / 2 - BEAM / 2:.1f} from the arm's edge"))
    for pr in ((0, 1), (0, 2), (1, 2)):
        n = fits(pr)
        out.append((n > 0 if pr == (0, 1) else True, f"bracket A holes {pr}: {n} placements (1 deg / 0.5 mm search, magnet within +-4 of the cup, clear of the arm)"))
    win = slots(HEAD_W)
    g = list(win.geoms) if hasattr(win, "geoms") else [win]
    gaps = [a.distance(b) for i, a in enumerate(g) for b in g[i + 1:]]
    out.append((len(g) == N_PLUS and min(gaps) >= 3.0, f"head windows: {len(g)} separate, wood between them {min(gaps):.1f}"))
    cup = Point(U_MAG, V_CUP).buffer(CUP / 2)
    win = slots(HEAD_W)
    out.append((cup.distance(win) >= 3.0, f"wood between the cup and the head windows {cup.distance(win):.1f}"))
    out.append((slots(M3).distance(arm_holes()) >= 3.0, f"mount holes {slots(M3).distance(arm_holes()):.1f} from the bracket slots"))
    w = slots(HEAD_W).distance(arm_holes())
    out.append((w >= 1.5, f"mount holes {w:.1f} from the head windows (spacer/cup plies)"))
    out.append((cup.distance(arm_holes()) >= 8.5, f"arm-bolt heads {cup.distance(arm_holes()):.1f} from the cup (8.5 keeps a 1.65 head off the ball)"))
    for nm, (g, _, _) in prt.items():
        lost = g.difference(g.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
        thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5]
        out.append((not thin, f"{nm}: no wood under 3 ({len(thin)} thin)"))
    out.append((True, f"ball centre {9.525 - 2.13 + 0:.1f} off the cup ply face (2.13 sunk); 1 ply + 0.5 between the ball and the bracket face"
                      f" (+{T} per spacer); arm bolts M5x12 + T-nut"))
    return out


def draw(prt, path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.5))
    for ax, nm in zip(axs, ("lm_base", "lm_cup")):
        g = prt[nm][0]
        ax.add_patch(plt.Rectangle((-80, -BEAM / 2), 160, BEAM, fc="0.75", ec="k", zorder=0)); ax.text(-78, -3, "2020 arm (holder bolts anywhere along it)", fontsize=7)
        ax.fill(*g.exterior.xy, fc="#d4a373", ec="k", alpha=.85)
        for ri in g.interiors:
            ax.fill(*ri.xy, fc="w", ec="k", lw=.5)
        n, found = fits((0, 1), want=True)
        th, dx, dy = found[len(found) // 2]
        from shapely.affinity import translate as tr
        b, hh = MS.bracket(th, 0, 0, pair=(0, 1))
        b = tr(b, U_MAG + dx, V_CUP + dy)
        ax.plot(*b.exterior.xy, "k--", lw=.8)
        for q in hh:
            ax.plot(q.x + U_MAG + dx, q.y + V_CUP + dy, "ko", ms=4)
        ax.plot(U_MAG, V_CUP, "r+", ms=10)
        if nm == "lm_cup":
            ax.add_patch(plt.Circle((U_MAG, V_CUP), 9.525, fc="#4682b4", alpha=.4))
        ax.set_aspect("equal"); ax.set_xlim(-80, 80); ax.set_ylim(-22, 92)
    axs[0].set_title("BASE ply: 6 plus slots round the cup; bracket A dashed (one fit); 8 M5.0 at corners + midpoints, 10 in (bottom 3 into the 2020)", fontsize=8)
    axs[1].set_title("CUP ply (ball side): 12 cup over the magnet, head windows; spacer ply = same without the cup", fontsize=8)
    fig.tight_layout(); fig.savefig(path, dpi=90)


if __name__ == "__main__":
    prt = parts()
    bad = False
    for ok, t in checks(prt):
        print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(prt, HERE.parent / "views" / "lever_magnet.png")
    if bad:
        sys.exit(1)
    if "--alacarte" in sys.argv:          # one file per distinct part (Alex: cutting from scrap)
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "lever_magnet"; out.mkdir(parents=True, exist_ok=True)
        for nm, (g, _, _) in prt.items():
            f = quickplate.save_part(out / f"{nm}.json", g, name=nm)
            for pl in quickplate.plate([f], (300, 290), "ply3", HERE.parent / "gcode", nm, verbose=False):
                print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
    if "--gcode" in sys.argv:
        i = sys.argv.index("--gcode"); n = int(sys.argv[i + 1]) if len(sys.argv) > i + 1 else 2
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "lever_magnet"; out.mkdir(parents=True, exist_ok=True)
        files = []
        for nm, (g, k, _) in prt.items():
            files += [quickplate.save_part(out / f"{nm}.json", g, name=nm)] * (k * n)
        for pl in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", f"lever_magnet_x{n}", verbose=False):
            print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
