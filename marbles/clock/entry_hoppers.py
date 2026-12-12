#!/usr/bin/env python3
"""Entry tray for the pendulum lift's bottom (Alex, 2026-12-12), v5: a LONG, LOW, single-layer tray instead of a tall box.

Why this shape:
  * A ball can only pass the 21.2 hole moving nearly level (at 15 deg it clears the rim by ~0.36), so the push THROUGH
    the hole can't come from a steep entry. It comes from the QUEUE: each lane is one ball wide and runs back up a
    30 deg slope, and every queued ball pushes the front one with ~sin(30) of its weight, even at the reverse end of the
    swing (where the push along the lanes is about -13 deg).
  * Single layer, open on top: balls can be dropped in right next to the holes, where the walls are lowest.
  * No roof: one thin FIN between the lanes, taller than the lanes' inner walls. A ball touching the fin has its
    centre over a lane, so nothing can rest in the middle; a ball on the fin's 2.63 top edge falls off.

Each lane (u 30 / 70): a PROFILE PLATE at the lane centre whose cut top edge is the track (15 deg landing into the hole,
an r25 arc, then 30 deg up to the front), between an outer wall and an inner wall CH apart. All of these, and the fin,
are plates in the d-v plane: they tab down through a BASE PLATE and forward through the FRONT WALL (the fin also into
the back plate). Support: a 2020 x DT under the base plate (M5 + T-nuts into its top slot); its near end sits against
the back plate on a CORNER BRACKET whose leg bolts through the back plate's slot into F's slot; the front wall bolts into
the beam's far end (its centre bore, tapped M5 or self-tapped). The back plate bolts to F (spine, u 50 top row + the
bracket bolt) or to M's side beams (u 10 / 90, both rows). Every tab goes straight through a plain rectangular slot.

Frame: u across (0..100), v up (0 = the back plate's bottom edge), d out from the back plate's face.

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
HC = math.sqrt(R * R - (T / 2) ** 2)   # a ball on the profile plate's edge: centre this far from the edge line
W = 100.0
LANES = (30.0, 70.0)
CH = 20.2                          # lane inside width
GAMMA, ALPHA, ARC_R, D_LAND = 15.0, 30.0, 25.0, 12.0   # landing, slope, arc, landing length (d)
DT = 100.0                         # tray depth = the 2020's length
IN_H, OUT_H = 15.0, 26.0           # inner walls / outer walls + fin: this far above the track (vertically)
TAB, DTAB = 10.0, 8.0
rad = math.radians

# across (u)
OW = [(LANES[0] - CH / 2 - T, LANES[0] - CH / 2), (LANES[1] + CH / 2, LANES[1] + CH / 2 + T)]    # outer walls
IW = [(LANES[0] + CH / 2, LANES[0] + CH / 2 + T), (LANES[1] - CH / 2 - T, LANES[1] - CH / 2)]    # inner walls
PP = [(u - T / 2, u + T / 2) for u in LANES]                                                     # profile plates
FIN = (W / 2 - T / 2, W / 2 + T / 2)
U0, U1 = OW[0][0] - 6.0, OW[1][1] + 6.0                                                          # base plate / front wall width
# up (v)
VB = 26.0                          # the 2020's bottom face (the corner bracket hangs below it, on the back plate)
VBASE0, VBASE1 = VB + 20.0, VB + 20.0 + T   # base plate on the beam
TRACK0 = VBASE1 + 6.0              # track at the back plate (6 of profile plate under it)
HV = TRACK0 + HC / math.cos(rad(GAMMA)) - (T / 2) * math.tan(rad(GAMMA))   # a ball along the landing passes the hole centre at mid-plate
RIM = HV - HOLE / 2


def _rail():
    pts = [(0.0, TRACK0), (D_LAND, TRACK0 + D_LAND * math.tan(rad(GAMMA)))]
    cx, cy = pts[-1][0] - ARC_R * math.sin(rad(GAMMA)), pts[-1][1] + ARC_R * math.cos(rad(GAMMA))
    for i in range(1, 41):
        th = rad(GAMMA + (ALPHA - GAMMA) * i / 40)
        pts.append((cx + ARC_R * math.sin(th), cy - ARC_R * math.cos(th)))
    d, v = pts[-1]
    pts.append((DT, v + (DT - d) * math.tan(rad(ALPHA))))
    return pts


RAIL = _rail()
TRACKF = RAIL[-1][1]
FIN_TOP0 = TRACK0 + OUT_H
H = FIN_TOP0 + 14.0
M5_SIDE = [(u, v) for u in (10.0, 90.0) for v in (8.0, H - 7.0)]      # M's side beams
M5_SPINE = [(50.0, H - 7.0)]                                          # F's spine (with the bracket bolt below)
BRACKET_SLOT = (VB - 16.0, VB - 4.0)                                  # the corner bracket's bolt, through to F's slot
FW_V0 = VB - 6.0
FW_TOP = TRACKF + OUT_H
BASE_M5_D = (12.0, DT - 12.0)      # base plate to the beam's top slot
DV_TABS = (0.3 * DT, 0.7 * DT)     # every d-v plate's tabs down through the base plate
FIN_BACK = (TRACK0 + 6.0, TRACK0 + 16.0)
NOTCH_W, NOTCH_H = 13.0, 6.0       # fin's bottom notches over the base plate's bolt heads


def rect(a0, b0, a1, b1):
    return box(min(a0, a1), min(b0, b1), max(a0, a1), max(b0, b1))


def top_at(k):
    """the d-v plates' top edge: the track raised by k (k = 0: the track itself)"""
    return [(d, v + k) for d, v in RAIL]


def front_tab(k):
    """(v0, v1) of a d-v plate's tab through the front wall: middle of its front edge"""
    c = (VBASE1 + TRACKF + k) / 2
    return c - DTAB / 2, c + DTAB / 2


# ---------------------------------------------------------------- parts
def dv_plate(k, back=None, notches=False):  # (d, v): bottom on the base plate, top = track + k
    g = Polygon([(0, VBASE1)] + top_at(k) + [(DT, VBASE1)])
    a, b = front_tab(k)
    add = [rect(c - DTAB / 2, VBASE0, c + DTAB / 2, VBASE1 + 0.01) for c in DV_TABS] + [rect(DT - 0.01, a, DT + T, b)]
    if back:
        add.append(rect(-T, back[0], 0.01, back[1]))
    g = unary_union([g] + add)
    if notches:
        g = g.difference(unary_union([rect(c - NOTCH_W / 2, VBASE0 - 1, c + NOTCH_W / 2, VBASE1 + NOTCH_H) for c in BASE_M5_D]))
    return g


def profile_plate():
    return dv_plate(0.0)


def inner_wall():
    return dv_plate(IN_H)


def outer_wall():
    return dv_plate(OUT_H)


def fin():
    return dv_plate(OUT_H, back=FIN_BACK, notches=True)


PLATES = [(PP, 0.0), (IW, IN_H), (OW, OUT_H), ([FIN], OUT_H)]


def back_plate():                  # (u, v)
    cuts = [Point(u, HV).buffer(HOLE / 2, 128) for u in LANES]
    cuts += [Point(p).buffer(M5 / 2, 48) for p in M5_SIDE + M5_SPINE]
    cuts.append(LineString([(50, BRACKET_SLOT[0]), (50, BRACKET_SLOT[1])]).buffer((M5 + 0.2) / 2, 24))
    cuts.append(rect(44.0, VBASE0, 56.0, VBASE1))
    cuts.append(rect(FIN[0], FIN_BACK[0], FIN[1], FIN_BACK[1]))
    return box(0, 0, W, H).difference(unary_union(cuts))


def front_wall():                  # (u, v)
    cuts = [Point(50.0, VB + 10.0).buffer((M5 + 0.2) / 2, 48), rect(44.0, VBASE0, 56.0, VBASE1)]
    for spans, k in PLATES:
        a, b = front_tab(k)
        cuts += [rect(w0, a, w1, b) for w0, w1 in spans]
    return box(U0, FW_V0, U1, FW_TOP).difference(unary_union(cuts))


def base_plate():                  # (u, d)
    g = unary_union([rect(U0, 0, U1, DT), rect(44.0, -T, 56.0, 0.01), rect(44.0, DT - 0.01, 56.0, DT + T)])
    cuts = [Point(50.0, d).buffer((M5 + 0.2) / 2, 48) for d in BASE_M5_D]
    for spans, _ in PLATES:
        cuts += [rect(w0, c - DTAB / 2, w1, c + DTAB / 2) for w0, w1 in spans for c in DV_TABS]
    return g.difference(unary_union(cuts))


def min_web(g):
    out = []
    for p in getattr(g, "geoms", [g]):
        rings = [p.exterior] + list(p.interiors)
        out += [a.distance(b) for i, a in enumerate(rings) for b in rings[i + 1:]]
    return min(out) if out else float("inf")


# ---------------------------------------------------------------- the ball's path along a lane
_EDGE = [LineString(RAIL).interpolate(i / 3000, normalized=True) for i in range(3001)]
_OFF = (CH - BALL) / 2
_HALF = math.sqrt((HOLE / 2) ** 2 - _OFF ** 2)


def centre_v(dc):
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
    ds = [DT - R - i * 0.05 for i in range(int((DT - R + T + R) / 0.05))]
    vs = [centre_v(d) for d in ds]
    falls = all(b <= a + 1e-6 for a, b in zip(vs, vs[1:]))
    clear = min(math.hypot(d - ed, v - (HV + _HALF)) - R for d, v in zip(ds, vs) for ed in (0.0, -T))
    return falls, clear


def queue():
    q, d = [(R, centre_v(R))], R
    while d < DT - R:
        d += 0.05
        if math.hypot(d - q[-1][0], centre_v(d) - q[-1][1]) >= BALL:
            q.append((d, centre_v(d)))
    return q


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
    return f'color("{col}", {a}) multmatrix({M + [[0, 0, 0, 1]]}) linear_extrude({T}) {{ {scad_poly(g)} }}'


def tray3d():
    side = lambda g, u0, col: place(g, [[0, 0, 1, u0], [-1, 0, 0, 0], [0, 1, 0, 0]], col)
    s = [place(back_plate(), [[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], "burlywood")]
    s.append(place(front_wall(), [[1, 0, 0, 0], [0, 0, -1, -DT], [0, 1, 0, 0]], "peru", 0.55))
    s.append(place(base_plate(), [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 1, VBASE0]], "tan"))
    s += [side(profile_plate(), p0, "sandybrown") for p0, _ in PP]
    s += [side(inner_wall(), w0, "wheat") for w0, _ in IW]
    s += [side(outer_wall(), w0, "wheat") for w0, _ in OW]
    s.append(side(fin(), FIN[0], "goldenrod"))
    s.append(f'color("#333") translate([40,{-DT},{VB}]) cube([20,{DT},20]);')                       # the 2020
    s.append(f'color("#999") {{ translate([40.5,-3,{VB - 20}]) cube([19,3,20]); translate([40.5,-20,{VB - 3}]) cube([19,20,3]); }}')   # corner bracket, under the beam
    q = queue()
    s.append('color("LightSteelBlue") ' + " ".join(f"translate([{u},{-d:.2f},{v:.2f}]) sphere(d={BALL},$fn=24);" for u in LANES for d, v in q))
    return "\n".join(s), len(q)


def main():
    parts = {"back_plate": back_plate(), "front_wall": front_wall(), "base_plate": base_plate(), "profile_plate": profile_plate(),
             "inner_wall": inner_wall(), "outer_wall": outer_wall(), "fin": fin()}
    pdir = HERE.parent / "parts" / "entry_hoppers"
    for old in pdir.glob("*.json"):
        old.unlink()
    files = {k: quickplate.save_part(pdir / f"tray_{k}.json", g, name=f"tray_{k}") for k, g in parts.items()}
    for k, g in parts.items():
        b = g.bounds
        print(f"{k:14s} {b[2] - b[0]:6.2f} x {b[3] - b[1]:6.2f}   thinnest wood {min_web(g):.2f}")
    falls, clear = path_check()
    scad_body, nq = tray3d()
    print(f"ply3 T {T}; hole centres v {HV:.2f} (rim {RIM:.2f}); track: {GAMMA:g} deg landing from v {TRACK0:.2f} ({TRACK0 - RIM:.2f} above the rim) "
          f"for {D_LAND:g}, arc r{ARC_R:g}, {ALPHA:g} deg up to v {TRACKF:.2f} at d {DT:g}")
    print(f"ball path: falls all the way to the hole: {falls}; smallest gap to the hole's top rim {clear:.2f}; queue {nq} balls per lane")
    print(f"height: walls top {FIN_TOP0 - HV:.1f} above the hole centres at the back plate, {FW_TOP - HV:.1f} at the front; back plate {W:g} x {H:.2f}")
    print(f"push on the front ball, from {nq - 1} queued at {ALPHA:g} deg: ~{(nq - 1) * math.sin(rad(ALPHA)):.2f} ball weights "
          f"(the landing alone: {math.sin(rad(GAMMA)):.2f})")
    order = [files["back_plate"], files["front_wall"], files["base_plate"]] + [files["profile_plate"]] * 2 \
        + [files["inner_wall"]] * 2 + [files["outer_wall"]] * 2 + [files["fin"]]
    for old in (HERE.parent / "gcode").glob("entry_hoppers_*"):
        old.unlink()
    for p in quickplate.plate(order, (300, 290), MAT, HERE.parent / "gcode", "entry_tray", verbose=False):
        print(p)
    scad = HERE / "entry_hoppers.scad"
    scad.write_text("// generated by entry_hoppers.py: the entry tray (v5)\ncut = false;   // true: cut away u < 27 to show the left lane's profile\n"
                    "module both() {\n" + scad_body + "\n}\nif (cut) intersection() { both(); translate([27, -500, -500]) cube(1000); } else both();\n")
    views = HERE.parent / "views"
    for tag, cam, cut, size in (("", "-170,-330,300,50,-45,55", "false", "1400,900"), ("_cut", "-330,-50,70,30,-50,60", "true", "1000,800")):
        subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(views / f"entry_hoppers{tag}.png"), f"--camera={cam}",
                        f"--imgsize={size}", "--projection=p", "--colorscheme=Tomorrow", "-D", f"cut={cut}", str(scad)],
                       check=True, capture_output=True)
    print(views / "entry_hoppers.png", views / "entry_hoppers_cut.png")


if __name__ == "__main__":
    main()
