#!/usr/bin/env python3
"""Entry mini-hopper for the pendulum lift's bottom (Alex, 2026-12-12), v4. ONE set of parts that mounts either way:
an open-top tab-and-slot box in ply3 whose BACK PLATE bolts to the rig and has the two lane entry holes, with M5 at
u 10 / 50 / 90 in each row:
  side beams  bolt it to M's two side beams with the u 10 / 90 holes (the beams' centres, like M's front keeper)
  spine       bolt it to F's spine with the u 50 holes (the centre line, like F's double keeper)
Back plate 100 wide; lanes at u 30 / 70 (+-20 about the centre), holes 21.2.

How it feeds (the J-funnel idea, turned to face the hole):
  * one CHUTE per lane, one ball wide (CH inside) between a side wall and an inner wall: play +-0.575 vs the hole's
    +-1.075.
  * the ball rides on the cut TOP EDGE of a PROFILE PLATE standing at the lane centre, perpendicular to the back plate
    (like the J funnel's edge between its keepers). The edge is a steep SLOPE (ALPHA) bending on an arc (ARC_R) into a
    LANDING (GAMMA) that meets the back plate just above the hole's lower rim and carries the ball through the hole
    centre. A ball can only pass the hole moving nearly level, so the landing is shallow; the slope behind it is
    steep so queued balls push the front one in at either end of the swing.
  * the script CHECKS the ball's path: its resting height falls all the way to the hole (nowhere to sit), and a ball
    rolling along the edge clears the hole's top rim through the plate (worst lateral offset in the chute).
  * between the chutes a ROOF of two wedge plates (BETA) with a single apex (the right one cut short to tuck under the
    left one's corner): nothing for a ball to sit on.
Joints: plain tabs straight through rectangular (or rotated) slots: profile plates, chute walls and wedges into the
back plate and through the front wall. M3 THROUGH-BOLTS (u 10 / 90, outside the side walls, two heights; length
picked from the grip) clamp the front wall to the back plate: no glue, no friction fit, no captive nuts. On the side
beams the nut drops into the beam's slot (M3 nut 5.5 across flats, slot 6.2); on the spine it's in open air.

Frame: u across (0..100), v up (0 = the back plate's bottom edge), d out from the back plate's box face.

    python3 marbles/clock/entry_hoppers.py   # -> marbles/parts/entry_hoppers/*.json, marbles/gcode/entry_hoppers_*.gcode,
                                             #    marbles/views/entry_hoppers.png, entry_hoppers_cut.png
"""
import math
import subprocess
import sys
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402
import quickplate  # noqa: E402

MAT = "ply3"
T, KERF, EXTRA = gcode.fit(MAT)
BALL, HOLE, M5, WEB = 19.05, 21.2, 5.0, 4.0
R = BALL / 2
HC = math.sqrt(R * R - (T / 2) ** 2)   # a ball on the profile plate's edge: its centre this far from the edge line
W = 100.0
LANES = (30.0, 70.0)
CH = 20.2                          # chute inside width
GAMMA, ALPHA, ARC_R = 15.0, 45.0, 25.0   # landing, slope, the arc between them
D_LAND = 12.0                      # landing length (d): the ball is on it as it enters the hole
DI = 28.0                          # inside depth (back plate face to the front wall)
BETA = 60.0                        # roof slope
TAB, WTAB = 10.0, 6.0              # tab lengths (WTAB: the chute walls' low tabs, squeezed between the holes and the roof)
M3_LENGTHS = (6, 8, 10, 12, 16, 20, 25, 30, 35, 40, 45)
BOLT_HOLE, NUT_H = 3.4, 2.4
BOLT_U = (10.0, 90.0)
M5_U = (10.0, 50.0, 90.0)
cb, sb, tb = math.cos(math.radians(BETA)), math.sin(math.radians(BETA)), math.tan(math.radians(BETA))
rad = math.radians

# across (u)
SW = [(LANES[0] - CH / 2 - T, LANES[0] - CH / 2), (LANES[1] + CH / 2, LANES[1] + CH / 2 + T)]    # side walls
IW = [(LANES[0] + CH / 2, LANES[0] + CH / 2 + T), (LANES[1] - CH / 2 - T, LANES[1] - CH / 2)]    # inner walls
PP = [(u - T / 2, u + T / 2) for u in LANES]                                                     # profile plates

# up (v)
M5_LOW = 8.0
PP_TAB = (M5_LOW + M5 / 2 + WEB, M5_LOW + M5 / 2 + WEB + 8.0)       # profile plates' tab into the back plate (under the hole)
HV = PP_TAB[1] + WEB + HOLE / 2 + 0.5                               # hole centres
RIM = HV - HOLE / 2


def _rail():
    """the profile plate's top edge, (d, v) from the back plate's face to the front wall"""
    v0 = HV - HC / math.cos(rad(GAMMA)) + (T / 2) * math.tan(rad(GAMMA))   # a ball along the landing passes the hole centre at mid-plate
    pts = [(0.0, v0), (D_LAND, v0 + D_LAND * math.tan(rad(GAMMA)))]
    cx, cy = pts[-1][0] - ARC_R * math.sin(rad(GAMMA)), pts[-1][1] + ARC_R * math.cos(rad(GAMMA))
    for i in range(1, 41):
        th = rad(GAMMA + (ALPHA - GAMMA) * i / 40)
        pts.append((cx + ARC_R * math.sin(th), cy - ARC_R * math.cos(th)))
    d, v = pts[-1]
    pts.append((DI, v + (DI - d) * math.tan(rad(ALPHA))))
    return pts


RAIL = _rail()
RAIL_LINE = LineString(RAIL)
V_RAIL0, V_RAILF = RAIL[0][1], RAIL[-1][1]
V_IW = V_RAILF + 17.0              # roof's lower edges (the inner walls' faces reach up to here)
IW_TOP = V_IW - 1.6                # inner walls' top: clear of the wedge plates' ends
V_R = V_IW + (W / 2 - IW[0][0]) * tb   # roof apex
V_TOP = V_R + 18.0                 # side walls / front wall top
H = V_TOP + 14.0
M5_ROWS = (M5_LOW, H - 7.0)
FW_V0 = V_RAILF - 18.0             # front wall bottom
BOLT_V = (FW_V0 + 6.0, V_TOP - 7.0)
GRIP = 2 * T + DI
BOLT = min(l for l in M3_LENGTHS if l >= GRIP + NUT_H + 1.0)
WALL_LOW = 3.0                     # chute walls reach this far under the rail
# the chute walls' tabs into the back plate must clear the lane holes by WEB: a wall face 10.1 off the hole's centre
_wall_clear = HV + math.sqrt((HOLE / 2 + WEB) ** 2 - (CH / 2) ** 2)
SW_BACK = [(_wall_clear, _wall_clear + WTAB), (V_TOP - 10.0 - TAB / 2, V_TOP - 10.0 + TAB / 2)]
IW_BACK = [(_wall_clear, _wall_clear + WTAB)]
SW_FRONT = [(V_RAILF + 2.0, V_RAILF + 2.0 + TAB), (V_TOP - 10.0 - TAB / 2, V_TOP - 10.0 + TAB / 2)]
IW_FRONT = [(V_RAILF + 2.0, V_RAILF + 2.0 + 8.0)]
PP_FRONT = (FW_V0 + 6.0 + 0.0, FW_V0 + 6.0 + 8.0)
WEDGE_TAB, WEDGE_TAB_A = 8.0, 1.5


def rect(a0, b0, a1, b1):
    return box(min(a0, a1), min(b0, b1), max(a0, a1), max(b0, b1))


def rail_v(d):
    """rail height at d (linear between the polyline's points)"""
    for (d0, v0), (d1, v1) in zip(RAIL, RAIL[1:]):
        if d0 <= d <= d1:
            return v0 + (v1 - v0) * (d - d0) / (d1 - d0)
    return RAIL[-1][1] if d > DI else RAIL[0][1]


# ---- roof (u, v cross-section)
def wedge_xs(p0, t, n, length):
    p1 = (p0[0] + t[0] * length, p0[1] + t[1] * length)
    return Polygon([p0, p1, (p1[0] + n[0] * T, p1[1] + n[1] * T), (p0[0] + n[0] * T, p0[1] + n[1] * T)])


WA = dict(p0=(IW[0][0], V_IW), t=(cb, sb), n=(sb, -cb))
WB = dict(p0=(IW[1][1], V_IW), t=(-cb, sb), n=(-sb, -cb))
WA["len"] = (W / 2 - IW[0][0]) / cb
_full = (IW[1][1] - W / 2) / cb
_lo, _hi = 0.0, _full
for _ in range(50):
    m = (_lo + _hi) / 2
    if wedge_xs(WA["p0"], WA["t"], WA["n"], WA["len"]).intersection(wedge_xs(WB["p0"], WB["t"], WB["n"], _full - m)).area > 1e-6:
        _lo = m
    else:
        _hi = m
WB["len"] = _full - _hi


def wedge_slot(w):
    p0 = (w["p0"][0] + w["t"][0] * WEDGE_TAB_A, w["p0"][1] + w["t"][1] * WEDGE_TAB_A)
    return wedge_xs(p0, w["t"], w["n"], WEDGE_TAB)


# ---------------------------------------------------------------- the parts
def back_plate():                  # (u, v)
    cuts = [Point(u, HV).buffer(HOLE / 2, 128) for u in LANES]
    cuts += [Point(u, v).buffer(M5 / 2, 48) for u in M5_U for v in M5_ROWS]
    cuts += [Point(u, v).buffer(BOLT_HOLE / 2, 48) for u in BOLT_U for v in BOLT_V]
    cuts += [rect(w0, a, w1, b) for w0, w1 in SW for a, b in SW_BACK]
    cuts += [rect(w0, a, w1, b) for w0, w1 in IW for a, b in IW_BACK]
    cuts += [rect(p0, PP_TAB[0], p1, PP_TAB[1]) for p0, p1 in PP]
    cuts += [wedge_slot(WA), wedge_slot(WB)]
    return box(0, 0, W, H).difference(unary_union(cuts))


def front_wall():                  # (u, v)
    cuts = [Point(u, v).buffer(BOLT_HOLE / 2, 48) for u in BOLT_U for v in BOLT_V]
    cuts += [rect(w0, a, w1, b) for w0, w1 in SW for a, b in SW_FRONT]
    cuts += [rect(w0, a, w1, b) for w0, w1 in IW for a, b in IW_FRONT]
    cuts += [rect(p0, PP_FRONT[0], p1, PP_FRONT[1]) for p0, p1 in PP]
    cuts += [wedge_slot(WA), wedge_slot(WB)]
    return box(0, FW_V0, W, V_TOP).difference(unary_union(cuts))


def profile_plate():               # (d, v): top edge = the rail
    bot0, botf = PP_TAB[0] - 2.0, FW_V0 + 2.0
    g = Polygon(RAIL + [(DI, botf), (0, bot0)])
    return unary_union([g, rect(-T, PP_TAB[0], 0.01, PP_TAB[1]), rect(DI - 0.01, PP_FRONT[0], DI + T, PP_FRONT[1])])


def chute_wall(top, back, front):  # (d, v): from WALL_LOW under the rail up to `top`
    low = [(d, v - WALL_LOW) for d, v in RAIL]
    g = Polygon(low + [(DI, top), (0, top)])
    return unary_union([g] + [rect(-T, a, 0.01, b) for a, b in back] + [rect(DI - 0.01, a, DI + T, b) for a, b in front])


def side_wall():
    return chute_wall(V_TOP, SW_BACK, SW_FRONT)


def inner_wall():
    return chute_wall(IW_TOP, IW_BACK, IW_FRONT)


def wedge(w):                      # (d, along the slope from the lower edge)
    a = WEDGE_TAB_A
    return unary_union([rect(0, 0, DI, w["len"]), rect(-T, a, 0, a + WEDGE_TAB), rect(DI, a, DI + T, a + WEDGE_TAB)])


def min_web(g):
    out = []
    for p in getattr(g, "geoms", [g]):
        rings = [p.exterior] + list(p.interiors)
        out += [a.distance(b) for i, a in enumerate(rings) for b in rings[i + 1:]]
    return min(out) if out else float("inf")


# ---------------------------------------------------------------- the ball's path
_EDGE = [RAIL_LINE.interpolate(i / 2000, normalized=True) for i in range(2001)]
_OFF = (CH - BALL) / 2                                     # worst lateral offset in the chute
_HALF = math.sqrt((HOLE / 2) ** 2 - _OFF ** 2)              # the hole's half height at that offset


def centre_v(dc):
    """height of a ball's centre resting at d = dc: on the profile edge (centre HC off it) or, once past the plate's
    face, on the hole's lower rim edges (centre R off them)"""
    best = -1e9
    for p in _EDGE:
        dx = dc - p.x
        if abs(dx) <= HC:
            best = max(best, p.y + math.sqrt(HC * HC - dx * dx))
    for ed in (0.0, -T):
        dx = dc - ed
        if abs(dx) <= R:
            best = max(best, HV - _HALF + math.sqrt(R * R - dx * dx))
    return best


def path_check():
    """(lowest point d, min clearance to the hole's top rim edges, whether the resting height only falls toward the hole)"""
    ds = [DI - R - i * 0.05 for i in range(int((DI - R + T + R) / 0.05))]
    vs = [centre_v(d) for d in ds]
    falls = all(b <= a + 1e-6 for a, b in zip(vs, vs[1:]))
    clear = min(math.hypot(d - ed, v - (HV + _HALF)) - R for d, v in zip(ds, vs) for ed in (0.0, -T))
    return falls, clear, min(zip(vs, ds))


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
    """extrude by T along the part's z, map (x, y, z) with M into the world (X = u, Y = -d, Z = v)"""
    return f'color("{col}", {a}) multmatrix({M + [[0, 0, 0, 1]]}) linear_extrude({T}) {{ {scad_poly(g)} }}'


def side_plate(g, u0, col):
    return place(g, [[0, 0, 1, u0], [-1, 0, 0, 0], [0, 1, 0, 0]], col)


def hopper3d():
    s = [place(back_plate(), [[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], "burlywood")]
    s.append(place(front_wall(), [[1, 0, 0, 0], [0, 0, -1, -DI], [0, 1, 0, 0]], "peru", 0.55))
    s += [side_plate(side_wall(), w0, "wheat") for w0, _ in SW]
    s += [side_plate(inner_wall(), w0, "tan") for w0, _ in IW]
    s += [side_plate(profile_plate(), p0, "sandybrown") for p0, _ in PP]
    for w, g in ((WA, wedge(WA)), (WB, wedge(WB))):
        (pu, pv), (tu, tv), (nu, nv) = w["p0"], w["t"], w["n"]
        s.append(place(g, [[0, tu, nu, pu], [-1, 0, 0, 0], [0, tv, nv, pv]], "goldenrod"))
    s.append(f'color("silver") for (u = {list(BOLT_U)}, v = {list(BOLT_V)}) translate([u,{-DI - T - 2},v]) rotate([-90,0,0]) '
             f'{{ cylinder(d=3,h={BOLT},$fn=16); translate([0,0,-1]) cylinder(d=5.5,h=2,$fn=24); '
             f'translate([0,0,{2 * T + DI + 2}]) cylinder(d=6.35,h={NUT_H},$fn=6); }}')
    s.append(f'color("#777") for (u = {list(M5_U)}, v = {list(M5_ROWS)}) translate([u,{T},v]) rotate([-90,0,0]) cylinder(d=8,h=4,$fn=6);')
    q = [(R, centre_v(R))]         # the first ball at the hole, the next queued up the slope
    d = R
    while d < DI - R:
        d += 0.05
        if math.hypot(d - q[-1][0], centre_v(d) - q[-1][1]) >= BALL:
            q.append((d, centre_v(d)))
    s.append('color("LightSteelBlue") ' + " ".join(f"translate([{u},{-dd:.2f},{vv:.2f}]) sphere(d={BALL},$fn=24);" for u in LANES for dd, vv in q))
    return "\n".join(s)


def main():
    parts = {"back_plate": back_plate(), "front_wall": front_wall(), "side_wall": side_wall(), "inner_wall": inner_wall(),
             "profile_plate": profile_plate(), "wedge_a": wedge(WA), "wedge_b": wedge(WB)}
    pdir = HERE.parent / "parts" / "entry_hoppers"
    for old in pdir.glob("*.json"):
        old.unlink()
    files = {k: quickplate.save_part(pdir / f"hopper_{k}.json", g, name=f"hopper_{k}") for k, g in parts.items()}
    for k, g in parts.items():
        b = g.bounds
        print(f"{k:14s} {b[2] - b[0]:6.2f} x {b[3] - b[1]:6.2f}   thinnest wood {min_web(g):.2f}")
    falls, clear, low = path_check()
    print(f"ply3 T {T}; hole centres v {HV:.2f}, lower rim {RIM:.2f}; rail: landing {GAMMA:g} deg from v {V_RAIL0:.2f} at the plate "
          f"({V_RAIL0 - RIM:.2f} above the rim) for {D_LAND:g}, arc r {ARC_R:g}, slope {ALPHA:g} deg up to v {V_RAILF:.2f} at the front wall")
    print(f"ball path: resting height only falls toward the hole: {falls}; lowest centre v {low[0]:.2f} at d {low[1]:.2f}; "
          f"smallest gap to the hole's top rim {clear:.2f} (lateral offset {_OFF:.3f})")
    print(f"chutes {CH:g} inside: play +-{_OFF:.3f} vs hole +-{(HOLE - BALL) / 2:.3f}; roof {BETA:g} deg, apex v {V_R:.2f}; "
          f"box {W:g} x {DI:g} inside depth, top v {V_TOP:.2f}; back plate {W:g} x {H:.2f}")
    print(f"through-bolts M3 x {BOLT} at u {BOLT_U}, v ({BOLT_V[0]:.2f}, {BOLT_V[1]:.2f}): grip {GRIP:.2f} + nut {NUT_H} = "
          f"{GRIP + NUT_H:.2f}, {BOLT - GRIP - NUT_H:.2f} of thread past the nut")
    order = [files["back_plate"], files["front_wall"]] + [files["side_wall"]] * 2 + [files["inner_wall"]] * 2 \
        + [files["profile_plate"]] * 2 + [files["wedge_a"], files["wedge_b"]]
    for old in (HERE.parent / "gcode").glob("entry_hoppers_*"):
        old.unlink()
    for p in quickplate.plate(order, (300, 290), MAT, HERE.parent / "gcode", "entry_hoppers", verbose=False):
        print(p)
    scad = HERE / "entry_hoppers.scad"
    scad.write_text("// generated by entry_hoppers.py: the entry hopper (mounts on M's side beams or F's spine)\n"
                    "cut = false;   // true: cut away u < 27 to show the left chute's profile plate\n"
                    "module both() {\n" + hopper3d() + "\n}\n"
                    "if (cut) intersection() { both(); translate([27, -500, -500]) cube(1000); } else both();\n")
    views = HERE.parent / "views"
    for tag, cam, cut, size in (("", "-150,-300,330,50,-15,50", "false", "1400,900"), ("_cut", "-260,-14,40,30,-14,45", "true", "900,900")):
        subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(views / f"entry_hoppers{tag}.png"), f"--camera={cam}",
                        f"--imgsize={size}", "--projection=p", "--colorscheme=Tomorrow", "-D", f"cut={cut}", str(scad)],
                       check=True, capture_output=True)
    print(views / "entry_hoppers.png", views / "entry_hoppers_cut.png")


if __name__ == "__main__":
    main()
