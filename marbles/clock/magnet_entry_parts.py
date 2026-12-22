#!/usr/bin/env python3
"""Magnet-pocket entry (Alex, 2026-12-22): the parts, placed in the LIFT frame (x across, y: F wall face 2.63 .. M wall
face 30, z: F's lowest built ring = 0, M at mid-stroke), plus the fixed nub (2020 chute + cap + keepers) moved under the
lift. pocket_sim.py simulated this geometry (wall span y 8.2..15.5, ring hinge 14.8 from the ball, magnet 20x ball
weight, 8 mm patch): 277 / 360 / 440 all lift the ball past F's ring above.

  pk3_hanger x2   F side: x-z plate on F's lane face under section 1, M3 slots into F's plies
  pk3_wall x2     the pocket's back wall (y-z plate), tabbed through the hanger; magnet glued on its pocket face
  pk3_mext_in/out + pk3_mext_strip x2   M extension below M's section 1: ONE more M ring per lane (z -25 at mid)
  fixed: 2020 chute along y (top face 9.0 under the waiting ball), cap (stop), keepers ending 12 behind the ball

    python3 marbles/clock/magnet_entry_parts.py          # parts check + sweep + SCAD -> views/magnet_entry_stills.png
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from shapely.affinity import scale
from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup2_parts as PP  # noqa: E402
import wall_test as W  # noqa: E402

R, T, XC = W.R, W.T, W.XC
FF, FM, PIV_M = W.FACE["F"], W.FACE["M"], W.PIV["M"]
C = dict(
    YB=PIV_M - 13.755,                  # the waiting ball's y: M's cup (13.755 in front of M's ring hinge), as in the
                                        # pocket sims that lift (D-ring entry); the cap must clear M's plies (y 30)
    ZB=-W.P + 8.44,                     # the pocket ball's centre: the cup height of an F ring one pitch under F0
    MAG_T=2.0,                          # magnet thickness: glued BEHIND the wall ply (Alex: grabs well through ply,
                                        # and a ring can still roll the ball off), so the ball touches only ply
    MAG_H=16.0, MAG_W=7.0, MAG_DZ=2.5,  # its size as drawn and its centre over the ball's (stays above the wall's
                                        # bottom edge, 3 over the 2020); any hard-drive magnet
    WALL_Y0=PIV_M - 13.755 - 8.0, WALL_Y1=PIV_M - 13.755 + 0.8,   # spans the ball's centre (sims: -8.5..+0.8 lifts at
                                        # 277/360/440); clear of M's low rings only because they are D-rings (D_FLAT)
    D_FLAT=7.0,                         # M's two lowest rings squeezed flat on the lane-inward side, 7 from the hoop centre
    WALL_DZ0=-6.0,                      # wall bottom under the ball's centre (3 over the 2020's top face)
    BRIDGE=(-28.0, -20.0),              # where the wall reaches back to the hanger (over the next ball's top, -31)
    HANG_X=(12.9, 23.0), HANG_Z=(-28.0, -3.0),   # x0 inside the wall tab: its slot is an open notch (no 1.7 sliver; M's 2040 ends at x 10)
    MEXT_Z0=-40.0, M_RING=-25.0, MEXT_STRIP=(-31.0, -1.0),   # strip clear of the cap as M sweeps past        # the M extension (mid-stroke): its one ring
    CAP_Y=FM - 0.5 - T,                 # the cap's front face: its back 0.5 clear of M's extension plies (y FM), so the
                                        # ball (y 17.8; 17.15 lost balls in the sim) is caught ~18 deg under its equator
    CHUTE_LEN=160.0, SLOPE=3.0, CAP_H=11.0, KEEP_BACK=12.0, CHUTE_WALL=14.0,
)


def parts(c=C):
    yb, zb = c["YB"], c["ZB"]
    out = []
    for sx in (1, -1):
        mir = (lambda g: g) if sx > 0 else (lambda g: scale(g, -1, 1, origin=(0, 0)))
        # hanger: x-z plate on F's lane face (y FF .. FF+T), M3 slots (vertical, 6 long) in F-ply material
        hx0, hx1 = c["HANG_X"]
        hz0, hz1 = c["HANG_Z"]
        g = box(hx0, hz0, hx1, hz1)
        fi, _ = W.wall_plies("F", [0, 50, 100, 150], -25.0, 175.0)
        slots = []
        for x in (19.5,):                                     # the only solid F ply here: z -22..-16 (windows above)
            sl = box(x - 1.7, -22.0, x + 1.7, -16.0).union(Point(x, -22).buffer(1.7)).union(Point(x, -16).buffer(1.7))
            if fi.contains(sl.buffer(1.0)):
                slots.append(sl)
        g = g.difference(unary_union(slots)) if slots else g
        hang = PP.Part("pk3_hanger", mir(g), (0, FF + T, 0), (1, 0, 0), (0, 0, 1), color="#c9a46a")
        # the back wall: y-z plate at x = XC - R - T/2 (+x pocket: on its -x side; open +x); magnet behind it
        xw = sx * (XC - R - T / 2)
        y0, y1 = c["WALL_Y0"], c["WALL_Y1"]
        lower = box(y0, zb + c["WALL_DZ0"], y1, c["BRIDGE"][0] + 0.5)
        bridge = box(FF + T, c["BRIDGE"][0], y1, c["BRIDGE"][1])
        tab = box(FF - 0.4, c["BRIDGE"][0] + 2, FF + T + 0.5, c["BRIDGE"][1] - 2)
        prof_g = unary_union([lower, bridge, tab])
        # wall_part takes (s, z) outlines along P0 -> P1; here P0 = (xw, 0) -> P1 = (xw, 100): s = y
        wall, _ = PP.wall_part("pk3_wall", (xw, 0.0), (xw, 100.0), list(prof_g.exterior.coords), "#a3c96f")
        hang.geom = hang.geom.difference(PP.footprint(wall, hang))
        out += [hang, wall]
    # M extension (spans both lanes like M's walls): one ring per lane at M_RING (mid-stroke), M5 into M's back slot
    rings = [c["M_RING"]]
    mi, mo = W.wall_plies("M", rings, c["MEXT_Z0"], 0.0)
    both = lambda g: unary_union([g, scale(g, -1, 1, origin=(0, 0))])
    mi, mo = both(mi), both(mo)
    m5 = Point(0.0, -10.0).buffer(2.7)
    mi, mo = mi.difference(m5), mo.difference(m5)
    st = W.strip_poly(rings, *c["MEXT_STRIP"])
    out.append(PP.Part("pk3_mext_in", mi, (0, FM, 0), (1, 0, 0), (0, 0, -1), color="khaki"))   # n = +y: FM..FM+T
    out.append(PP.Part("pk3_mext_out", mo, (0, FM + T, 0), (1, 0, 0), (0, 0, -1), color="khaki"))
    for sx in (1, -1):
        out.append(PP.Part("pk3_mext_strip", st if sx > 0 else scale(st, -1, 1, origin=(0, 0)), (0, FM - T, 0),
                           (1, 0, 0), (0, 0, -1), color="teal"))
    for q in out:
        if q.name.startswith("pk3_mext"):
            # these frames have v = -z: flip their outlines so z reads up
            q.geom = scale(q.geom, 1, -1, origin=(0, 0))
    return out


def fixed(c=C):
    """the nub under the lift: 2020 along y (front end face at the ball's +y side), cap, keepers (world = lift frame
    at theta 0; they do not move)"""
    yb, zb = c["YB"], c["ZB"]
    hc = math.sqrt(R * R - (6.2 / 2) ** 2)
    sl = math.radians(c["SLOPE"])
    yf = c["CAP_Y"]                                           # the 2020's front end face = the cap's front face
    top = zb - hc                                             # its top face at the front end
    up = np.array([0.0, math.sin(sl), math.cos(sl)])
    back = np.array([0.0, -math.cos(sl), math.sin(sl)])
    o = np.array([0.0, yf, top])
    out = [PP.Part("2020 chute (stock)", box(-10, 0, 10, c["CHUTE_LEN"]), o, (1, 0, 0), back, color="#b0b0b8",
                   thick=20.0, stock=True)]
    fwd = -back
    dz = math.sqrt(max(R * R - (yf - yb) ** 2, 0.0))          # the cap's top edge touches the ball dz under its centre
    cap_h = (zb - dz) - top                                   # (replaces CAP_H: a taller cap would reach y FM)
    cap = box(-10.0, 0.0, 10.0, 20.0 + cap_h).difference(Point(0.0, 10.0).buffer(2.7))
    # UPRIGHT (not square to the slope): its back face stays at yf + T, clear of M's extension plies (y >= FM)
    vert = np.array([0.0, 0.0, 1.0])
    out.append(PP.Part("pk3_cap", cap, np.array([0.0, yf + T, top - 20.0]), (1, 0, 0), vert, color="#b98a4e"))
    u0 = c["KEEP_BACK"] + R                                   # keepers start this far back from the front face
    keep = box(u0, -17.0, c["CHUTE_LEN"], c["CHUTE_WALL"]).difference(
        unary_union([Point(u, -10.0).buffer(2.7) for u in (u0 + 10, c["CHUTE_LEN"] - 10)]))
    for sx in (1, -1):
        out.append(PP.Part("pk3_keeper", keep, np.array([10.0 + T if sx > 0 else -10.0, yf, top]), back, up,
                           color="#d9b77e"))
    balls = [np.array([0.0, yb, zb])] + [o + up * hc + back * (R + 2 * R * k) - np.array([0, 0, 0]) for k in (1, 2, 3)]
    return out, balls


if __name__ == "__main__":
    ps = parts()
    fx, balls = fixed()
    bad = [q.name for q in ps + fx if q.geom.geom_type != "Polygon"]
    print("multi-piece:", bad or "none")
    for q in ps + fx:
        if q.stock:
            continue
        g = q.geom
        thin = g.difference(g.buffer(-1.0, join_style=2).buffer(1.0, join_style=2)).area
        lo, hi = PP.extent3d(q)
        print(f"{q.name:16s} {g.bounds[2]-g.bounds[0]:6.1f} x {g.bounds[3]-g.bounds[1]:6.1f}  thin {thin:5.1f} mm^2  "
              f"x {lo[0]:6.1f}..{hi[0]:6.1f} y {lo[1]:6.1f}..{hi[1]:6.1f} z {lo[2]:6.1f}..{hi[2]:6.1f}")
    print("balls", [np.round(b, 1).tolist() for b in balls])
