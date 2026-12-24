#!/usr/bin/env python3
"""Dip hopper, W floor (Alex 2026-12-24, replaces pit_parts / f79). One hopper per lane hung from F; the -x lane
uses the same parts flipped over. M's magnets (f77) dip into a single layer of balls along the front of the rig.

Rig frame (wall_test): x across (lanes +-27), y from F's wall (0) toward M's wall (30), z up, z 0 = F's lowest
ring. F wall front face y -2.63, bottom end -25, its M5s at x +-54, z 25 / 125. M's cup plate face y 27.37
(button heads 25.72), x +-42; M's 2040 |x| <= 10, y -10..30, drops to z -90 at stroke 180.

Per lane:
  front   x-z plate on y -5.26..-2.63: the pit's front wall + an ear up F's wall (2 M5, the wall's own, longer)
  lip     x-z plate on y 20.00..22.63: the pit's back edge, LIP_H above the floor; holds the pile when M is high
  outer   floor strip, OUT_DEG down toward the magnet column (x 27)
  inner   floor strip, IN_DEG: steep, it is the inner wall too (M's 2040 passes beside it)
  shim    ply spacer between the 2020 post and the lip plate (channel = 20 + 2.63)
  post    2020 x POST_L (bought), the outer end wall; M5 + T-nut through each plate
"""
import math
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon, Point, box, LineString
from shapely.affinity import rotate, translate
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
T = 2.63
R = 19.05 / 2
CLR = 0.15
M5 = 5.0
P = dict(
    X_LOW=27.0, Z_LOW=-75.0,        # the V's bottom: under the magnet column; floor top there
    OUT_DEG=10.0, IN_DEG=45.0,
    X_IN=13.0,                      # inner strip's top end (M's 2040 at |x| 10)
    X_END=95.0,                     # outer strip's end = the post's inner face
    Y_FRONT=-2.63,                  # channel front (front plate's inner face, on F wall's face plane)
    CHAN=20.0 + T,                  # channel width: 2020 + one ply shim
    LIP_H=6.0, FRONT_H=14.0,        # above the floor
    EAR_X=(44.0, 64.0), EAR_TOP=140.0, EAR_M5=((54.0, 25.0), (54.0, 125.0)),
    POST_L=40.0, POST_M5_DZ=(8.0, 28.0),
    TAB=10.0,
)


def d():
    p = dict(P)
    p["Y_LIPF"] = p["Y_FRONT"] + p["CHAN"]           # lip plate front face (20.00)
    p["Y_LIPB"] = p["Y_LIPF"] + T                    # lip plate back face (22.63)
    p["Z_IN"] = p["Z_LOW"] + (p["X_LOW"] - p["X_IN"]) * math.tan(math.radians(p["IN_DEG"]))
    p["Z_END"] = p["Z_LOW"] + (p["X_END"] - p["X_LOW"]) * math.tan(math.radians(p["OUT_DEG"]))
    return p


def wz(x, p):
    """floor top (the W line) at x"""
    if x <= p["X_LOW"]:
        return p["Z_LOW"] + (p["X_LOW"] - x) * math.tan(math.radians(p["IN_DEG"]))
    return p["Z_LOW"] + (x - p["X_LOW"]) * math.tan(math.radians(p["OUT_DEG"]))


def wline(p, off=0.0, n=60):
    xs = np.r_[np.linspace(p["X_IN"], p["X_LOW"], n // 3), np.linspace(p["X_LOW"], p["X_END"], n)[1:]]
    return [(x, wz(x, p) + off) for x in xs]


def strip_geom(p, which):
    """(x0, z0, x1, z1, deg) of a strip's top surface"""
    if which == "inner":
        return p["X_IN"], p["Z_IN"], p["X_LOW"], p["Z_LOW"], p["IN_DEG"]
    return p["X_LOW"], p["Z_LOW"], p["X_END"], p["Z_END"], p["OUT_DEG"]


def tab_spots(p, which):
    """tab centres along a strip (distance from its upper/inner end... from (x0,z0))"""
    x0, z0, x1, z1, _ = strip_geom(p, which)
    L = math.hypot(x1 - x0, z1 - z0)
    return L, ([L / 2] if which == "inner" else [L * 0.25, L * 0.72])


def plate_slots(p):
    """slots in a plate (x, z) for the strips' tabs: rectangles T thick under the top surface"""
    out = []
    for which in ("inner", "outer"):
        x0, z0, x1, z1, _ = strip_geom(p, which)
        L, spots = tab_spots(p, which)
        ang = math.degrees(math.atan2(z1 - z0, x1 - x0))
        ux, uz = (x1 - x0) / L, (z1 - z0) / L
        nx, nz = uz, -ux                                # downward normal
        if nz > 0:
            nx, nz = -nx, -nz
        for s in spots:
            cx, cz = x0 + ux * s + nx * T / 2, z0 + uz * s + nz * T / 2
            r = rotate(box(-p["TAB"] / 2 - CLR, -T / 2 - CLR, p["TAB"] / 2 + CLR, T / 2 + CLR), ang, origin=(0, 0))
            out.append(translate(r, cx, cz))
    return unary_union(out)


def strip(p, which):
    """floor strip, local (u along the slope, v across the channel): body CHAN wide, tabs T into each plate"""
    L, spots = tab_spots(p, which)
    # the inner strip stops where it meets the outer one's top surface; the outer runs to the post
    body = box(0, 0, L, p["CHAN"])
    tabs = [box(s - p["TAB"] / 2, -T, s + p["TAB"] / 2, 0.01) for s in spots] + \
           [box(s - p["TAB"] / 2, p["CHAN"] - 0.01, s + p["TAB"] / 2, p["CHAN"] + T) for s in spots]
    return unary_union([body] + tabs)


def post_holes(p, zc_list):
    return [Point(p["X_END"] + 10.0, z).buffer(M5 / 2, 32) for z in zc_list]


def post_z(p):
    zb = p["Z_END"] - T - 6.0
    return zb, [zb + dz for dz in p["POST_M5_DZ"]]


def front(p):
    zb = min(z for _, z in wline(p)) - T - 8.0
    top = [(x, z + p["FRONT_H"]) for x, z in wline(p)]
    xe = p["X_END"] + 20.0
    pz0, pzs = post_z(p)
    zt = max(p["Z_END"] + p["FRONT_H"], pz0 + p["POST_L"])
    outline = [(p["X_IN"], zb), (xe, zb), (xe, zt), (p["X_END"], zt)] + top[::-1]
    g = Polygon(outline).buffer(0)
    ear = box(p["EAR_X"][0], zb, p["EAR_X"][1], p["EAR_TOP"])
    g = unary_union([g, ear])
    holes = [Point(*h).buffer(M5 / 2, 32) for h in p["EAR_M5"]] + post_holes(p, pzs)
    return g.difference(plate_slots(p)).difference(unary_union(holes))


def lip(p):
    zb = min(z for _, z in wline(p)) - T - 8.0
    top = [(x, z + p["LIP_H"]) for x, z in wline(p)]
    xe = p["X_END"] + 20.0
    pz0, pzs = post_z(p)
    outline = [(p["X_IN"], zb), (xe, zb), (xe, pz0 + p["POST_L"]), (p["X_END"], pz0 + p["POST_L"])] + top[::-1]
    g = Polygon(outline).buffer(0)
    return g.difference(plate_slots(p)).difference(unary_union(post_holes(p, pzs)))


def shim(p):
    pz0, pzs = post_z(p)
    g = box(p["X_END"], pz0, p["X_END"] + 20.0, pz0 + p["POST_L"])
    return g.difference(unary_union(post_holes(p, pzs)))


def parts(p=None):
    p = p or d()
    return {"dw_front": (front(p), 2, "flip over for the -x lane; ear goes on F's wall with its own M5s (longer)"),
            "dw_lip": (lip(p), 2, "flip over for the -x lane"),
            "dw_outer": (strip(p, "outer"), 2, ""),
            "dw_inner": (strip(p, "inner"), 2, ""),
            "dw_shim": (shim(p), 2, "between the 2020 post and the lip plate")}, p


# ---------------------------------------------------------------- checks
def ring_fold(p, S):
    """largest fold M's lowest ring needs to ride over the hopper at stroke S (deg); 0 = never touches"""
    zr = 25.0 - S / 2                                   # ring wire centre
    piv, rc = 31.55, 21.55
    worst = 0.0
    for t in np.linspace(0, 2 * np.pi, 361):
        x, y = 27.0 + 10 * np.cos(t), rc + 10 * np.sin(t)
        if y < p["Y_FRONT"] or y > p["Y_LIPB"]:
            continue
        h = wz(min(max(x, p["X_IN"]), p["X_END"]), p) + (p["LIP_H"] if y >= p["Y_LIPF"] else 0.0)
        if x < p["X_IN"]:
            continue
        intr = h - (zr - 1.03)
        if intr > 0:
            r = piv - y
            worst = max(worst, math.degrees(math.asin(min(1.0, intr / r))))
    return worst


def capacity(p):
    """balls in a single row per lane: one in the V, the rest up the outer slope (inner slope is too steep to hold)"""
    L = (p["X_END"] - p["X_LOW"]) / math.cos(math.radians(p["OUT_DEG"]))
    return 1 + int((L - R) // 19.05)


def checks(p):
    out = [("lip back face to M's button heads (25.72)", 25.72 - p["Y_LIPB"]),
           ("lip back face to cup plate face (27.37): no ball fits", 27.37 - p["Y_LIPB"]),
           ("inner strip top end to M's 2040 (|x| 10)", p["X_IN"] - 10.0),
           ("channel width (ball 19.05)", p["CHAN"]),
           ("balls waiting, both lanes", 2 * capacity(p))]
    yb = 27.37 - R
    zc = p["Z_LOW"] + p["LIP_H"] + math.sqrt(R ** 2 - (p["Y_LIPF"] - yb) ** 2)
    out.append(("face ball parked on the lip at the V: z", zc))
    out.append(("  -> cup reaches it from stroke", 2 * (-16.56 - zc)))
    dy = math.sqrt(R ** 2 - (R - p["LIP_H"]) ** 2)
    out.append(("pile ball against the lip: gap to the cup plate", 27.37 - (p["Y_LIPF"] - dy + R)))
    for S in (100, 122, 150, 180):
        out.append((f"M's lowest ring fold over the hopper at stroke {S} (deg, limit ~72)", ring_fold(p, S)))
    return out


def fidelity(prt):
    res = []
    for nm, (g, n, _) in prt.items():
        lost = g.difference(g.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
        thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5]
        res.append((nm, g.geom_type == "Polygon", len(thin), [round(v, 1) for v in g.bounds]))
    return res


if __name__ == "__main__":
    prt, p = parts()
    for r in fidelity(prt):
        print(*r)
    for k, v in checks(p):
        print(f"  {k}: {v:.2f}")
