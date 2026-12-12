#!/usr/bin/env python3
"""Two entry mini-hoppers for the pendulum lift's bottom, to try both entry directions (Alex, 2026-12-12).
Each is an open-top tab-and-slot box in ply3 whose BACK PLATE bolts to the rig and has the two lane entry holes:
  front  bolts to M's two side beams (M5 at the beams' centres, 10 in from each edge, like M's front keeper)
  back   bolts to F's spine (M5 on the centre line, like F's double keeper)
Both back plates are 100 wide (a 71.8 plate leaves only 5.3 of wood outside the lane holes: no room for the walls'
slots). Lanes at 30 / 70 (= +-20 about the centre), holes 21.2. The floor's top is 9.525 below the hole centres, so a
ball on the floor rolls straight in (the hole's lower rim is 1.075 below the floor). The M5 rows sit below the floor
and above the walls, so no bolt head is inside the box. The side and front walls stand on the floor, tabbed into it
and into the back plate, and tab through the front wall; the floor tabs through both the back plate and the front
wall. Two M3 x 45 THROUGH-BOLTS per box (u 10 and 90, outside the side walls, so never across the ball space) clamp
the front wall to the back plate and so hold the whole box: no glue, no friction fit, no captive nuts. On the front
hopper u 10 / 90 are the side beams' slot centres, so the nut drops into the beam's slot (M3 nut 5.5 across flats,
slot 6.2); on the back hopper there is open air behind the plate there, so a plain nut.

Plate frame: u across (0..100), v up (0 = the back plate's bottom edge); d out from the back plate's box face.

    python3 marbles/clock/entry_hoppers.py   # -> marbles/parts/entry_hoppers/*.json, marbles/gcode/entry_hoppers_*.gcode,
                                             #    marbles/views/entry_hoppers.png
"""
import subprocess
import sys
from pathlib import Path

from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402
import quickplate  # noqa: E402

MAT = "ply3"
T, KERF, EXTRA = gcode.fit(MAT)
S = T + EXTRA                      # slot width
BALL, HOLE, M5, WEB = 19.05, 21.2, 5.0, 4.0
W, H = 100.0, 90.0                 # back plate
LANES = (30.0, 70.0)
FB = 15.0                          # floor bottom (v): the M5 row at v 8 + its radius + WEB below it
FT = FB + T                        # floor top
HV = FT + BALL / 2                 # hole centres: a ball on the floor is centred on them
HW = 40.0                          # wall height above the floor
DI = 35.0                          # inside depth: grip T + DI + T = 40.26 -> M3 x 45 with its nut
BOLT, BOLT_HOLE, NUT_H = 45.0, 3.4, 2.4
BOLT_U = (10.0, 90.0)
BOLT_V = FB + T + HW / 2
UL, UR = 15.0, 85.0                # inside faces of the side walls (hole rim 19.4 -> 4.4 of wood to the slot)
MARG = 6.0                         # wood past a slot at the floor's and front wall's edges
U0, U1 = UL - T - MARG, UR + T + MARG
TAB = 10.0
M5_ROWS = (8.0, H - 8.0)
M5_U = {"front": (10.0, 90.0), "back": (50.0,)}
FLOOR_TAB = (44.0, 56.0)           # the floor's one tab into the back plate, between the lanes
WALL_V = (0.2 * HW, 0.8 * HW)      # side walls' tabs into the back plate (v above the floor top), clear of the bolts
FRONT_TAB_V = 0.2 * HW             # side walls' tab through the front wall
WALL_D = (0.3 * DI, 0.7 * DI)      # side walls' tabs into the floor (5.5 of wood to its ends)
WALLS = ((UL - T, UL), (UR, UR + T))


def rect(a0, b0, a1, b1):
    return box(min(a0, a1), min(b0, b1), max(a0, a1), max(b0, b1))


def back_plate(kind):
    cuts = [Point(u, HV).buffer(HOLE / 2, 128) for u in LANES]
    cuts += [Point(u, v).buffer(M5 / 2, 48) for u in M5_U[kind] for v in M5_ROWS]
    cuts.append(rect(FLOOR_TAB[0], FB, FLOOR_TAB[1], FB + S))
    cuts += [Point(u, BOLT_V).buffer(BOLT_HOLE / 2, 48) for u in BOLT_U]
    cuts += [rect(w0 + (T - S) / 2, FT + c - TAB / 2, w0 + (T + S) / 2, FT + c + TAB / 2) for w0, _ in WALLS for c in WALL_V]
    return box(0, 0, W, H).difference(unary_union(cuts))


def floor():                       # (u, d): d = 0 at the back plate's face
    g = unary_union([rect(U0, 0, U1, DI), rect(FLOOR_TAB[0], -T, FLOOR_TAB[1], 0), rect(FLOOR_TAB[0], DI, FLOOR_TAB[1], DI + T)])
    cuts = [rect(w0 + (T - S) / 2, c - TAB / 2, w0 + (T + S) / 2, c + TAB / 2) for w0, _ in WALLS for c in WALL_D]
    return g.difference(unary_union(cuts))


def side_wall():                   # (d, v'): v' = 0 on the floor's top
    return unary_union([rect(0, 0, DI, HW)] + [rect(-T, c - TAB / 2, 0, c + TAB / 2) for c in WALL_V]
                       + [rect(c - TAB / 2, -T, c + TAB / 2, 0) for c in WALL_D] + [rect(DI, FRONT_TAB_V - TAB / 2, DI + T, FRONT_TAB_V + TAB / 2)])


def front_wall():                  # (u, v) in the back plate's frame: full width, from 8 under the floor slot to the walls' top
    cuts = [rect(FLOOR_TAB[0], FB, FLOOR_TAB[1], FB + S)]
    cuts += [rect(w0 + (T - S) / 2, FT + FRONT_TAB_V - TAB / 2, w0 + (T + S) / 2, FT + FRONT_TAB_V + TAB / 2) for w0, _ in WALLS]
    cuts += [Point(u, BOLT_V).buffer(BOLT_HOLE / 2, 48) for u in BOLT_U]
    return box(0, FB - 8, W, FT + HW).difference(unary_union(cuts))


def min_web(g):
    """thinnest wood: smallest distance between two different boundary pieces is hard in general; report the
    narrowest gap from any hole/slot to the outline or another hole (approximation good for these parts)"""
    rings = [g.exterior] + list(g.interiors)
    return min(a.distance(b) for i, a in enumerate(rings) for b in rings[i + 1:]) if len(rings) > 1 else float("inf")


def scad_poly(g):
    out = []
    for p in getattr(g, "geoms", [g]):
        pts = [[round(x, 3), round(y, 3)] for x, y in p.exterior.coords]
        holes = [[[round(x, 3), round(y, 3)] for x, y in r.coords] for r in p.interiors]
        allp, paths, k = pts + [q for h in holes for q in h], [list(range(len(pts)))], len(pts)
        for h in holes:
            paths.append(list(range(k, k + len(h)))); k += len(h)
        out.append(f"polygon(points={allp}, paths={paths});")
    return " ".join(out)


def scene(kind, x_off):
    """one hopper in 3D: x = u, y = -d (the box toward -y), z = v; the back plate at y 0..T"""
    ex = lambda g: f"linear_extrude({T}) {{ {scad_poly(g)} }}"
    s = [f"translate([{x_off},0,0]) {{"]
    s.append(f'color("burlywood") translate([0,{T},0]) rotate([90,0,0]) {ex(back_plate(kind))}')
    s.append(f'color("tan") translate([0,0,{FB}]) mirror([0,1,0]) {ex(floor())}')
    for w0, _ in WALLS:
        s.append(f'color("wheat") translate([{w0},0,{FT}]) rotate([90,0,90]) mirror([1,0,0]) {ex(side_wall())}')
    s.append(f'color("peru", 0.85) translate([0,{-DI},0]) rotate([90,0,0]) {ex(front_wall())}')
    s.append(f'color("silver") for (u = {list(BOLT_U)}) translate([u,{-DI - T - 2},{BOLT_V}]) rotate([-90,0,0]) {{ cylinder(d=3,h={BOLT}); translate([0,0,-1]) cylinder(d=5.5,h=2,$fn=24); translate([0,0,{2 * T + DI + 2}]) cylinder(d=6.35,h={NUT_H},$fn=6); }}')
    s.append(f'color("#888") for (u = {list(M5_U[kind])}, v = {list(M5_ROWS)}) translate([u,{T},v]) rotate([-90,0,0]) cylinder(d=8,h=4,$fn=6);')
    s.append(f'color("LightSteelBlue") for (u = {list(LANES)}) translate([u,{-BALL / 2 - 1},{HV}]) sphere(d={BALL},$fn=24);')
    s.append(f'color("LightSteelBlue") translate([50,{-DI / 2},{HV}]) sphere(d={BALL},$fn=24);')
    s.append("}")
    return "\n".join(s)


def main():
    parts = {"front_back_plate": back_plate("front"), "back_back_plate": back_plate("back"), "floor": floor(),
             "side_wall": side_wall(), "front_wall": front_wall()}
    pdir = HERE.parent / "parts" / "entry_hoppers"
    files = {k: quickplate.save_part(pdir / f"hopper_{k}.json", g, name=f"hopper_{k}") for k, g in parts.items()}
    for k, g in parts.items():
        b = g.bounds
        print(f"{k:18s} {b[2] - b[0]:6.2f} x {b[3] - b[1]:6.2f}   thinnest wood ~{min_web(g):.2f}")
    print(f"ply3 T {T}, slots {S:.2f}; floor top v {FT:.2f}, hole centres v {HV:.3f}, hole rim v {HV - HOLE / 2:.3f} "
          f"({FT - (HV - HOLE / 2):.3f} below the floor top); inside {UR - UL:g} wide x {DI:g} deep x {HW:g} tall")
    grip = 2 * T + DI
    print(f"through-bolts M3 x {BOLT:g} at u {BOLT_U}, v {BOLT_V:.2f}: grip {grip:.2f} + nut {NUT_H} = {grip + NUT_H:.2f}, "
          f"{BOLT - grip - NUT_H:.2f} of thread past the nut")
    # one of each back plate, two floors, four side walls, two front walls
    order = [files["front_back_plate"], files["back_back_plate"]] + [files["floor"]] * 2 + [files["side_wall"]] * 4 + [files["front_wall"]] * 2
    out = quickplate.plate(order, (300, 290), MAT, HERE.parent / "gcode", "entry_hoppers")
    for p in out:
        print(p)
    scad = HERE / "entry_hoppers.scad"
    scad.write_text("// generated by entry_hoppers.py: the two entry hoppers (left: front / M's side beams, right: back / F's spine)\n"
                    + scene("front", 0) + "\n" + scene("back", 140) + "\n")
    png = HERE.parent / "views" / "entry_hoppers.png"
    subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(png), "--camera=-150,-420,260,120,0,40", "--imgsize=1400,900",
                    "--projection=p", "--colorscheme=Tomorrow", str(scad)], check=True, capture_output=True)
    print(png)


if __name__ == "__main__":
    main()
