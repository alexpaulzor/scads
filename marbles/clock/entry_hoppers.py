#!/usr/bin/env python3
"""Entry mini-hopper for the pendulum lift's bottom (Alex, 2026-12-12): ONE set of parts that mounts either way, to try
both entry directions. An open-top tab-and-slot box in ply3 whose BACK PLATE bolts to the rig and has the two lane
entry holes. The back plate carries both M5 patterns (u 10 / 50 / 90 in each row):
  front  bolt it to M's two side beams with the u 10 / 90 holes (the beams' centres, like M's front keeper)
  back   bolt it to F's spine with the u 50 holes (the centre line, like F's double keeper)
Back plate 100 wide; lanes at u 30 / 70 (+-20 about the centre), holes 21.2.

Made to feed whatever the swing does (v2, 2026-12-12):
  * one CHUTE per lane, exactly one ball wide (CH inside): a ball can't sit off its lane (play +-0.575 against the
    hole's +-1.075). The chute's walls are a side wall (outside) and an inner wall (inside).
  * between the chutes a ROOF of two wedge plates (BETA from horizontal) with a single apex: the right plate is cut
    short so it tucks under the left one's corner, so there is no notch or flat a ball could rest in.
  * the FLOOR falls toward the holes at ALPHA (35, more than the swing's effective tilt here: ~17.75 deg in line with
    the swing at 380/380, ~12.75 along these chutes with the rig at 45), so balls go to the holes at either end of the
    swing. A ball touching the back plate on the floor is centred on its hole (the floor meets the plate 18.3 below
    the hole centre, 7.7 under the hole's lower rim, so no lip).
Joints: every slot is a plain (rotated) rectangle for a tab that goes straight through:
  floor -> through both side walls (angled slots); inner walls -> down through the floor, and through the front wall;
  side walls -> into the back plate and through the front wall; wedges -> into the back plate and the front wall.
Four M3 x 45 THROUGH-BOLTS per box (u 10 / 90, outside the side walls, two heights) clamp the front wall to the back
plate, which holds everything: no glue, no friction fit, no captive nuts. On the side beams, u 10 / 90 are the beams'
slot centres, so the nut drops into the slot (M3 nut 5.5 across flats, slot 6.2); on the spine: open air behind the
plate there, plain nuts. The M5 mounting rows are below the floor and above the walls.

Frame: u across (0..100), v up (0 = the back plate's bottom edge), d out from the back plate's box face.

    python3 marbles/clock/entry_hoppers.py   # -> marbles/parts/entry_hoppers/*.json, marbles/gcode/entry_hoppers_*.gcode,
                                             #    marbles/views/entry_hoppers.png
"""
import math
import subprocess
import sys
from pathlib import Path

from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402
import quickplate  # noqa: E402

MAT = "ply3"
T, KERF, EXTRA = gcode.fit(MAT)
BALL, HOLE, M5, WEB = 19.05, 21.2, 5.0, 4.0
R = BALL / 2
W = 100.0
LANES = (30.0, 70.0)
CH = 20.2                          # chute inside width
ALPHA = 35.0                       # floor slope toward the holes
BETA = 60.0                        # roof slope
DI = 35.0                          # inside depth: grip T + DI + T = 40.26 -> M3 x 45 with its nut
TAB = 10.0
ca, sa, ta = math.cos(math.radians(ALPHA)), math.sin(math.radians(ALPHA)), math.tan(math.radians(ALPHA))
cb, sb, tb = math.cos(math.radians(BETA)), math.sin(math.radians(BETA)), math.tan(math.radians(BETA))

# across (u)
SW = [(LANES[0] - CH / 2 - T, LANES[0] - CH / 2), (LANES[1] + CH / 2, LANES[1] + CH / 2 + T)]    # side walls
IW = [(LANES[0] + CH / 2, LANES[0] + CH / 2 + T), (LANES[1] - CH / 2 - T, LANES[1] - CH / 2)]    # inner walls
U_IN0, U_IN1 = SW[0][1], SW[1][0]                                                                # floor's inside span
# up (v)
HV = 18.0 + R * ta + R / ca       # hole centres (36.30: kept from v2 so the back plate, front wall and wedges stay the same)
V_FRONT = 18.0 + DI * ta           # floor top at the front wall (42.51, likewise)
# The floor is a 35 deg SLOPE (the queue) ending in a shallow LANDING at the back plate. A ball can only pass the 21.2
# hole moving nearly level (moving at 35 deg the opening across its path is ~21.2 cos 35 = 17.4 < 19.05), so the
# landing is GAMMA (12) and placed so a ball rolling along it passes through the hole centre at mid-plate; its top
# meets the plate just above the hole's lower rim (no pocket under the hole).
GAMMA = 12.0
cg, sg, tg = math.cos(math.radians(GAMMA)), math.sin(math.radians(GAMMA)), math.tan(math.radians(GAMMA))
VL0 = HV - R / cg + (T / 2) * tg   # landing top at the back plate's face
DL = (VL0 + DI * ta - V_FRONT) / (ta - tg)   # where the landing meets the slope (d)
VL1 = VL0 + DL * tg
V_IW = V_FRONT + 13.0              # roof's lower edges (inner walls' faces reach up to here); above a ball's centre at the front
IW_TOP = V_IW - 1.6                # inner walls' top: clear of the wedge plates' ends
V_R = V_IW + (W / 2 - IW[0][0]) * tb   # roof apex
V_TOP = V_R + 18.0                 # side walls / front wall top
H = V_TOP + 14.0
M5_ROWS = (8.0, H - 7.0)
M5_U = (10.0, 50.0, 90.0)            # both mountings: side beams (10 / 90) or the spine (50)
BOLT, BOLT_HOLE, NUT_H = 45.0, 3.4, 2.4
BOLT_U = (10.0, 90.0)
BOLT_V = (V_FRONT - 3.0, V_TOP - 7.0)
FW_V0 = V_FRONT - 10.0             # front wall bottom
SW_BOT = 9.0                       # side walls' bottom edge, this far (vertically) under the floor top
IW_TAB = 8.0
SW_BACK_V = (HV + 16.0, V_TOP - 10.0)   # side walls' tabs into the back plate: >= WEB from the lane holes
SW_FRONT_V = (V_FRONT + 4.0, V_TOP - 10.0)
WEDGE_TAB, WEDGE_TAB_A = 8.0, 1.5        # wedge tabs: 8 wide, 1.5 up from the lower edge (keeps the two slots apart near the apex)
IW_FRONT_V = V_FRONT + 4.5          # inner walls' tab through the front wall (clear of the wedge slots)


def rect(a0, b0, a1, b1):
    return box(min(a0, a1), min(b0, b1), max(a0, a1), max(b0, b1))


def piece_xs(p0, ang, s0, s1):
    """(d, v) cross-section of a floor piece whose top surface starts at p0 at angle ang, between s0..s1 along it"""
    c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    a, b = (p0[0] + c * s0, p0[1] + s_ * s0), (p0[0] + c * s1, p0[1] + s_ * s1)
    n = (T * s_, -T * c)
    return Polygon([a, b, (b[0] + n[0], b[1] + n[1]), (a[0] + n[0], a[1] + n[1])])


LAND = dict(p0=(0.0, VL0), ang=GAMMA, len=DL / cg)          # its back end's top corner touches the back plate
_e_lo, _e_hi = 0.0, 3.0
for _ in range(50):                                          # the slope piece starts just past the landing (no overlap)
    m = (_e_lo + _e_hi) / 2
    p0 = (DL + m * ca, VL1 + m * sa)
    if piece_xs(LAND["p0"], GAMMA, 0, LAND["len"]).intersection(piece_xs(p0, ALPHA, 0, 5)).area > 1e-6:
        _e_lo = m
    else:
        _e_hi = m
SLOPE = dict(p0=(DL + _e_hi * ca, VL1 + _e_hi * sa), ang=ALPHA)
SLOPE["len"] = (DI - T * sa - SLOPE["p0"][0]) / ca           # its front end's bottom corner reaches the front wall
LAND["tab"], SLOPE["tab"] = LAND["len"] / 2, 0.4 * SLOPE["len"]
for _f in (LAND, SLOPE):
    _f["iw"] = _f["len"] / 2                                      # inner walls' tabs: mid-piece   # tab positions (slope's pulled back: wood to the side wall's front edge)
FLOORS = (LAND, SLOPE)


def floor_top(d):
    """the floor's top surface height at d (landing, then slope)"""
    return VL0 + d * tg if d <= DL else VL1 + (d - DL) * ta


# ---- roof (u, v cross-section); each wedge's top surface runs from its lower edge up toward the apex at u = 50
def wedge_xs(p0, t, n, length):
    p1 = (p0[0] + t[0] * length, p0[1] + t[1] * length)
    return Polygon([p0, p1, (p1[0] + n[0] * T, p1[1] + n[1] * T), (p0[0] + n[0] * T, p0[1] + n[1] * T)])


WA = dict(p0=(IW[0][0], V_IW), t=(cb, sb), n=(sb, -cb))             # left: lower edge flush with the inner wall's face
WB = dict(p0=(IW[1][1], V_IW), t=(-cb, sb), n=(-sb, -cb))           # right, mirrored
WA["len"] = (W / 2 - IW[0][0]) / cb
_full = (IW[1][1] - W / 2) / cb
_lo, _hi = 0.0, _full
for _ in range(50):                                                  # shortest cut-back of the right wedge that clears the left one
    m = (_lo + _hi) / 2
    if wedge_xs(WA["p0"], WA["t"], WA["n"], WA["len"]).intersection(wedge_xs(WB["p0"], WB["t"], WB["n"], _full - m)).area > 1e-6:
        _lo = m
    else:
        _hi = m
WB["len"] = _full - _hi


def wedge_slot(w):
    """the wedge's tab cross-section: the slot in the back plate and the front wall"""
    a = WEDGE_TAB_A
    p0 = (w["p0"][0] + w["t"][0] * a, w["p0"][1] + w["t"][1] * a)
    return wedge_xs(p0, w["t"], w["n"], WEDGE_TAB)


# ---------------------------------------------------------------- the parts (2D, each in its own frame)
def back_plate():                  # (u, v)
    cuts = [Point(u, HV).buffer(HOLE / 2, 128) for u in LANES]
    cuts += [Point(u, v).buffer(M5 / 2, 48) for u in M5_U for v in M5_ROWS]
    cuts += [Point(u, v).buffer(BOLT_HOLE / 2, 48) for u in BOLT_U for v in BOLT_V]
    cuts += [rect(w0, c - TAB / 2, w1, c + TAB / 2) for w0, w1 in SW for c in SW_BACK_V]
    cuts += [wedge_slot(WA), wedge_slot(WB)]
    return box(0, 0, W, H).difference(unary_union(cuts))


def front_wall():                  # (u, v)
    cuts = [Point(u, v).buffer(BOLT_HOLE / 2, 48) for u in BOLT_U for v in BOLT_V]
    cuts += [rect(w0, c - TAB / 2, w1, c + TAB / 2) for w0, w1 in SW for c in SW_FRONT_V]
    cuts += [rect(w0, IW_FRONT_V - IW_TAB / 2, w1, IW_FRONT_V + IW_TAB / 2) for w0, w1 in IW]
    cuts += [wedge_slot(WA), wedge_slot(WB)]
    return box(0, FW_V0, W, V_TOP).difference(unary_union(cuts))


def side_wall():                   # (d, v)
    g = Polygon([(0, VL0 - SW_BOT), (DL, VL1 - SW_BOT), (DI, V_FRONT - SW_BOT), (DI, V_TOP), (0, V_TOP)])
    g = unary_union([g] + [rect(-T, c - TAB / 2, 0, c + TAB / 2) for c in SW_BACK_V]
                    + [rect(DI, c - TAB / 2, DI + T, c + TAB / 2) for c in SW_FRONT_V])
    return g.difference(unary_union([piece_xs(f["p0"], f["ang"], f["tab"] - TAB / 2, f["tab"] + TAB / 2) for f in FLOORS]))


def inner_wall():                  # (d, v): bottom on the floor, tabs down through it and through the front wall
    d_end = DI - T * sa
    g = Polygon([(0, VL0), (DL, VL1), (d_end, floor_top(d_end)), (DI, floor_top(d_end)), (DI, IW_TOP), (0, IW_TOP)])
    g = unary_union([g, rect(DI - 0.01, IW_FRONT_V - IW_TAB / 2, DI + T, IW_FRONT_V + IW_TAB / 2)]
                    + [piece_xs(f["p0"], f["ang"], f["iw"] - IW_TAB / 2, f["iw"] + IW_TAB / 2) for f in FLOORS])
    return g


def floor(f):                      # (u, s): s along the piece from its back end; one tab each side, one inner-wall slot each
    c = f["tab"]
    g = unary_union([rect(U_IN0, 0, U_IN1, f["len"])] + [rect(w0, c - TAB / 2, w1, c + TAB / 2) for w0, w1 in SW])
    return g.difference(unary_union([rect(w0, f["iw"] - IW_TAB / 2, w1, f["iw"] + IW_TAB / 2) for w0, w1 in IW]))


def passage_clearance():
    """smallest gap between a ball rolling along the landing (centre R/cos(GAMMA) above it) and the hole's rim edges
    (both faces of the plate, top and bottom, at the chute's worst lateral offset)"""
    off = (CH - BALL) / 2
    half = math.sqrt((HOLE / 2) ** 2 - off ** 2)               # the hole's half height at that lateral offset
    worst = 1e9
    for i in range(401):
        d = -T - 2 * R + i * (4 * R + T) / 400
        cv = VL0 + d * tg + R / cg
        for ed in (0.0, -T):
            for ev in (HV - half, HV + half):
                worst = min(worst, math.hypot(d - ed, cv - ev) - R)
    return worst


def wedge(w):                      # (d, along the slope from the lower edge)
    a = WEDGE_TAB_A
    return unary_union([rect(0, 0, DI, w["len"]), rect(-T, a, 0, a + WEDGE_TAB), rect(DI, a, DI + T, a + WEDGE_TAB)])


def min_web(g):
    """narrowest wood between two different rings (outline / holes) of a part"""
    out = []
    for p in getattr(g, "geoms", [g]):
        rings = [p.exterior] + list(p.interiors)
        out += [a.distance(b) for i, a in enumerate(rings) for b in rings[i + 1:]]
    return min(out) if out else float("inf")


# ---------------------------------------------------------------- 3D preview (OpenSCAD)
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


def place(g, M, col, a=1.0):
    """extrude the 2D part by T along its z and map (x, y, z) with the 3 x 4 matrix M into the world
    (world X = u, Y = -d, Z = v)"""
    return f'color("{col}", {a}) multmatrix({M + [[0, 0, 0, 1]]}) linear_extrude({T}) {{ {scad_poly(g)} }}'


def hopper3d():
    s = [place(back_plate(), [[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], "burlywood")]
    s.append(place(front_wall(), [[1, 0, 0, 0], [0, 0, -1, -DI], [0, 1, 0, 0]], "peru", 0.55))
    for w0, _ in SW:
        s.append(place(side_wall(), [[0, 0, 1, w0], [-1, 0, 0, 0], [0, 1, 0, 0]], "wheat"))
    for w0, _ in IW:
        s.append(place(inner_wall(), [[0, 0, 1, w0], [-1, 0, 0, 0], [0, 1, 0, 0]], "tan"))
    for f in FLOORS:
        c, s_ = math.cos(math.radians(f["ang"])), math.sin(math.radians(f["ang"]))
        s.append(place(floor(f), [[1, 0, 0, 0], [0, -c, -s_, -f["p0"][0]], [0, s_, -c, f["p0"][1]]], "sandybrown"))
    for w, g in ((WA, wedge(WA)), (WB, wedge(WB))):
        (pu, pv), (tu, tv), (nu, nv) = w["p0"], w["t"], w["n"]
        s.append(place(g, [[0, tu, nu, pu], [-1, 0, 0, 0], [0, tv, nv, pv]], "goldenrod"))
    s.append(f'color("silver") for (u = {list(BOLT_U)}, v = {list(BOLT_V)}) translate([u,{-DI - T - 2},v]) rotate([-90,0,0]) '
             f'{{ cylinder(d=3,h={BOLT},$fn=16); translate([0,0,-1]) cylinder(d=5.5,h=2,$fn=24); '
             f'translate([0,0,{2 * T + DI + 2}]) cylinder(d=6.35,h={NUT_H},$fn=6); }}')
    s.append(f'color("#777") for (u = {list(M5_U)}, v = {list(M5_ROWS)}) translate([u,{T},v]) rotate([-90,0,0]) cylinder(d=8,h=4,$fn=6);')
    balls = []
    cen = lambda d: max(VL0 + d * tg + R / cg, VL1 + (d - DL) * ta + R / ca)   # a ball's centre resting on the floor
    q = [(R, cen(R))]              # a queue down each chute, the first at the hole
    d = R
    while True:
        while math.hypot(d - q[-1][0], cen(d) - q[-1][1]) < BALL and d < DI:
            d += 0.02
        if d > DI - R:
            break
        q.append((d, cen(d)))
    for u in LANES:
        balls += [(u, -dd, vv) for dd, vv in q]
    s.append('color("LightSteelBlue") ' + " ".join(f"translate([{u:.2f},{y:.2f},{z:.2f}]) sphere(d={BALL},$fn=24);" for u, y, z in balls))
    return "\n".join(s)


def main():
    parts = {"back_plate": back_plate(), "front_wall": front_wall(),
             "side_wall": side_wall(), "inner_wall": inner_wall(), "floor_landing": floor(LAND), "floor_slope": floor(SLOPE), "wedge_a": wedge(WA), "wedge_b": wedge(WB)}
    pdir = HERE.parent / "parts" / "entry_hoppers"
    for old in pdir.glob("*.json"):
        old.unlink()
    files = {k: quickplate.save_part(pdir / f"hopper_{k}.json", g, name=f"hopper_{k}") for k, g in parts.items()}
    for k, g in parts.items():
        b = g.bounds
        print(f"{k:18s} {b[2] - b[0]:6.2f} x {b[3] - b[1]:6.2f}   thinnest wood {min_web(g):.2f}")
    print(f"ply3 T {T}; hole centres v {HV:.2f}, lower rim {HV - HOLE / 2:.2f}; landing {GAMMA:g} deg from v {VL0:.2f} at the plate "
          f"({VL0 - (HV - HOLE / 2):.2f} above the rim) to d {DL:.2f}, v {VL1:.2f}; slope {ALPHA:g} deg up to v {V_FRONT:.2f} at the front wall")
    print(f"ball through the hole along the landing: smallest gap to the rim {passage_clearance():.2f} (worst lateral offset in the chute)")
    print(f"chutes {CH:g} inside: ball play +-{(CH - BALL) / 2:.3f} vs hole +-{(HOLE - BALL) / 2:.3f}; roof {BETA:g} deg, apex v {V_R:.2f}, "
          f"right wedge cut back {_full - WB['len']:.2f} ({WA['len']:.2f} / {WB['len']:.2f} wide); box top v {V_TOP:.2f}, back plate {W:g} x {H:.2f}")
    grip = 2 * T + DI
    print(f"through-bolts M3 x {BOLT:g} at u {BOLT_U}, v ({BOLT_V[0]:.2f}, {BOLT_V[1]:.2f}): grip {grip:.2f} + nut {NUT_H} = {grip + NUT_H:.2f}, "
          f"{BOLT - grip - NUT_H:.2f} of thread past the nut")
    order = [files["back_plate"], files["front_wall"]] + [files["side_wall"]] * 2 + [files["inner_wall"]] * 2 \
        + [files["floor_landing"], files["floor_slope"], files["wedge_a"], files["wedge_b"]]
    for old in (HERE.parent / "gcode").glob("entry_hoppers_*"):
        old.unlink()
    for p in quickplate.plate(order, (300, 290), MAT, HERE.parent / "gcode", "entry_hoppers", verbose=False):
        print(p)
    scad = HERE / "entry_hoppers.scad"
    scad.write_text("// generated by entry_hoppers.py: the entry hopper (one set of parts; mounts on M's side beams or F's spine)\n"
                    "cut = false;   // true: cut through the left chute (u > 30) to show the floor slope\n"
                    "module both() {\n" + hopper3d() + "\n}\n"
                    "if (cut) intersection() { both(); translate([30, -500, -500]) cube(1000); } else both();\n")
    views = HERE.parent / "views"
    with_cut = [("", "-150,-300,330,50,-15,50", "false"), ("_cut", "-260,-30,60,30,-15,55", "true")]
    for tag, cam, cut in with_cut:
        subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(views / f"entry_hoppers{tag}.png"), f"--camera={cam}",
                        "--imgsize=1400,900" if not tag else "--imgsize=900,900", "--projection=p", "--colorscheme=Tomorrow",
                        "-D", f"cut={cut}", str(scad)], check=True, capture_output=True)
    print(views / "entry_hoppers.png", views / "entry_hoppers_cut.png")


if __name__ == "__main__":
    main()
