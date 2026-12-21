#!/usr/bin/env python3
"""Cut parts (ply3) for pickup2 (the knock-off nub), each with its PLACEMENT in 3D, so the SCAD model is made by
extruding exactly these outlines in place: the model cannot show a part the cutter won't make (the red team's green-
spine finding). Every part: name, count, 2D outline (shapely, mm) in its own (u, v) plane, and a frame (origin, u axis,
v axis, normal) in rig coordinates (x, lift y, z from F's bottom) or world coordinates for the fixed ones (rig hanging
straight: world z = rig z - PEND_L).

FIXED (hang on the hopper; no other support):
  pk2_floor   one flat plate, chute and nub alike, CHUTE_SLOPE toward the rig; slots for the walls' and lip's tabs;
              narrowed between the walls where the walls' ears reach down to the hopper rails' ends
  pk2_wall x2 stand on the floor (tabs), 2 mm over it under the hopper's gap, CHUTE_WALL in front, ending NUB_Y - 12
              (no side lips at the nub); an ear down to each hopper rail's end, M5 into its centre bore (tap M5)
  pk2_lip     lies on the floor's front end: its V-notch (NOTCH deg flanks) is the nub's end stop
RIG (on the pickup plate, standoffs to the F walls' M5s):
  pk2_plate   x-z; 4 M5 (x +-54, z 30 / 80), a window per cup (the floor runs out through it onto the lane's ramp),
              slots for the C-plate's and end walls' tabs
  pk2_c       y-z at x = 0: the finger (top; rubber both faces), the web, the jaw (both cups' inner wall); tabs into the
              plate; slots the inner floors tab into
  pk2_fin x2, pk2_fout x2   cup floors (valley: inner / outer plane per cup), tabs into the jaw / end wall
  pk2_end x2  y-z at x = +-CUP_LEN: the cups' outer walls; tabs into the plate; slots for the outer floors
  pk2_far x2  x-z at the cups' far side: stand on the floors (tabs)
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup2 as P2  # noqa: E402

T, R = P2.T, P2.R
SL = 0.1                      # slot clearance each side
M5 = 2.7                      # M5 clearance radius


class Part:
    def __init__(self, name, geom, origin, u, v, count=1, world=False, color="burlywood", thick=T, stock=False):
        self.name, self.geom, self.count, self.world, self.color = name, geom, count, world, color
        self.thick, self.stock = thick, stock                 # stock: bought (2020), drawn, not cut
        self.o, self.u, self.v = (np.array(a, float) for a in (origin, u, v))
        self.n = np.cross(self.u, self.v)

    def to3d(self, uv):
        return self.o + uv[0] * self.u + uv[1] * self.v


def slot_uv(uc, v0, v1, w=T):
    return box(uc - w / 2 - SL, v0, uc + w / 2 + SL, v1)


def parts(p=P2.P):
    d = P2.derived(p)
    PL = p["PEND_L"]
    out = []
    sl = math.radians(p["CHUTE_SLOPE"])
    ci = d["chute_in"]
    # ---------------- fixed: floor. Its plane: origin at its front edge, x = 0, on its TOP face; u = -x (so the cut
    # outline reads x across), v = up the slope toward the hopper (-y, rising)
    yf, yb = d["floor_front"], d["frame_y"] - 20.0
    zf = lambda y: d["chute_floor"](y)                         # top face (rig z)
    o = np.array([0.0, yf, zf(yf) - PL])
    vdir = np.array([0.0, -math.cos(sl), math.sin(sl)])
    udir = np.array([1.0, 0.0, 0.0])
    Lv = (yf - yb) / math.cos(sl)
    vy = lambda y: (yf - y) / math.cos(sl)                    # y -> v along the floor
    w = ci + T
    ear0, ear1 = d["hop_y"] - 8.0, d["hop_y"] + 8.0           # the walls' ears (y range)
    floor = box(-w, 0, w, Lv).difference(unary_union([box(-w - 1, vy(ear1), -ci, vy(ear0)), box(ci, vy(ear1), w + 1, vy(ear0))]))
    wall_tabs = [p["NUB_Y"] - 20.0, (p["NUB_Y"] - 12 + d["frame_y"]) / 2, d["frame_y"] + 4.0]
    floor = floor.difference(unary_union([box(sx * (ci + T / 2) - T / 2 - SL, vy(y) - 4 - SL, sx * (ci + T / 2) + T / 2 + SL, vy(y) + 4 + SL)
                                          for sx in (-1, 1) for y in wall_tabs]))
    nf = np.cross(udir, vdir)                                 # = DOWN for these axes: extruding from the top face fills
    assert nf[2] < 0                                          # the floor's thickness below it
    out.append(Part("pk2_floor", floor, o, udir, vdir, world=True, color="#c9a46a"))
    # ---------------- fixed: walls (y-z planes at x = +-(ci + T/2)): u = -y (toward the hopper), v = z; origin y = 0
    for sx in (-1, 1):
        def top_z(y):
            if y < d["frame_y"]:
                return zf(y) + p["CHUTE_WALL_GAP"]
            return zf(y) + p["CHUTE_WALL"]
        ys = np.linspace(yb, p["NUB_Y"] - 12.0, 60)
        prof = [(-y, top_z(y) - PL) for y in ys] + [(-y, zf(y) - PL) for y in ys[::-1]]
        g = Polygon(prof).buffer(0)
        for y in wall_tabs:                                   # tabs down through the floor
            g = g.union(Polygon([(-(y - 4), zf(y - 4) - PL + 0.5), (-(y + 4), zf(y + 4) - PL + 0.5),   # overlap: no hairline
                                 (-(y + 4), zf(y + 4) - T - PL), (-(y - 4), zf(y - 4) - T - PL)]))
        zc = d["hop_top"](0) - 10.0                           # the hopper rail's centre bore (world z)
        ear = box(-ear1, zc - 7.0, -ear0, zf(ear0) - PL + 0.1)
        g = g.union(ear).difference(Point(-d["hop_y"], zc).buffer(M5, 24))
        # (the floor's narrowed part between the two ears is glued to them)
        # u = -y, v = z: normal -x, so the part runs from its origin's x toward -x
        out.append(Part(f"pk2_wall", g, (sx * (ci + T / 2) + T / 2, 0, 0), (0, -1, 0), (0, 0, 1), count=1, world=True,
                        color="#d9b77e"))
    # ---------------- fixed: lip (lies on the floor's front end; in the floor's plane, raised by T)
    a = math.radians(p.get("NOTCH", 10.0))
    vn = vy(d["nub_end"])                                     # the notch's deepest point (v along the floor)
    lip = Polygon([(-w, 0), (w, 0), (w, vn + w * math.tan(a)), (0, vn), (-w, vn + w * math.tan(a))])
    out.append(Part("pk2_lip", lip, o - 2 * T * nf, udir, vdir, world=True,             # 2nd layer (END_LIP = 2T)
                    color="#b98a4e"))
    out.append(Part("pk2_lip", lip, o - T * nf, udir, vdir, world=True,
                    color="#b98a4e"))                         # glued on the floor's top face
    if p["NUB"] == "2020":
        out = [q for q in out if not q.world] + fixed_2020(p, d)
    # ---------------- rig: plate (x-z at y = plate_y0 .. plate_y1): u = x, v = z, origin y = plate_y0
    fl = d["floor"]
    x_out = p["CUP_LEN"] + T
    z0 = p["PLATE_Z0"]
    zt = d["fin_z1"] + 6.0
    plate = box(-x_out, z0, x_out, zt)
    holes = unary_union([Point(sx * 54.0, z).buffer(M5, 24) for sx in (-1, 1) for z in (30.0, 80.0)])
    wins = []
    for sx in (-1, 1):
        xa, xb = sx * (p["LANE_X"] - p["WIN_W"] / 2), sx * (p["LANE_X"] + p["WIN_W"] / 2)
        wz0 = fl(p["LANE_X"], d["plate_y0"]) - T * 1.02 - SL      # the floor's underside through the window
        wins.append(box(min(xa, xb), wz0, max(xa, xb), wz0 + T + 2 * R + 4))
    zj0 = fl(0.0, d["plate_y0"]) - 6.0
    slots = [box(-T / 2 - SL, zj0 + 4, T / 2 + SL, zt - 4)]                       # the C-plate's tab
    for sx in (-1, 1):
        slots.append(box(sx * (p["CUP_LEN"] + T / 2) - T / 2 - SL, fl(p["CUP_LEN"], d["plate_y0"]) - 2,
                         sx * (p["CUP_LEN"] + T / 2) + T / 2 + SL, d["wall_top"] - 3))
    plate = plate.difference(unary_union([holes] + wins + slots))
    out.append(Part("pk2_plate", plate, (0, d["plate_y1"], 0), (1, 0, 0), (0, 0, 1), color="#8fbf5a"))   # normal -y
    # ---------------- rig: C-plate (y-z at x = 0 -+ T/2): u = -y (toward the frame), v = z
    yP = d["plate_y0"]
    zb_j = lambda y: fl(0.0, y) - 6.0
    ys = np.linspace(d["cup_far"] - T, yP, 20)
    jaw = Polygon([(-y, zb_j(y)) for y in ys] + [(-yP, d["wall_top"]), (-(d["cup_far"] - T), d["wall_top"])])
    web = box(-yP, d["wall_top"] - 1, -d["web_y0"], d["fin_z1"])
    finger = box(-d["web_y0"], d["fin_z0"], -d["fin_tip"], d["fin_z1"])
    tab = box(-(yP + T + 1.0), zj0 + 4 + SL, -yP + 0.1, zt - 4 - SL)
    cpl = unary_union([jaw, web, finger, tab])
    # slots for the inner floors' tabs (each side's inner floor tabs into the jaw: a slot along its line)
    out.append(Part("pk2_c", cpl, (T / 2, 0, 0), (0, -1, 0), (0, 0, 1), color="#6f9f3a"))
    # ---------------- rig: cup floors (planar quads; their own plane), far walls, end walls
    y0, y1 = d["cup_far"], d["y_exit"]
    for sx in (-1, 1):
        for nm, xa, xb in (("pk2_fin", T / 2, p["LANE_X"]), ("pk2_fout", p["LANE_X"], p["CUP_LEN"])):
            A = np.array([sx * xa, y1, fl(xa, y1)])
            B = np.array([sx * xb, y1, fl(xb, y1)])
            C = np.array([sx * xb, y0, fl(xb, y0)])
            D = np.array([sx * xa, y0, fl(xa, y0)])
            uu = (B - A) / np.linalg.norm(B - A)
            nrm = np.cross(B - A, D - A)
            nrm /= np.linalg.norm(nrm)
            if nrm[2] < 0:
                nrm = -nrm
            vv = np.cross(nrm, uu)
            pts = [((q - A) @ uu, (q - A) @ vv) for q in (A, B, C, D)]
            out.append(Part(nm, Polygon(pts).buffer(0), A - nrm * T, uu, vv, color="#a3c96f"))
        xm = sx * (p["CUP_LEN"] + T / 2)
        ys = np.linspace(d["cup_far"] - T, d["plate_y0"], 12)
        end = Polygon([(-y, fl(p["CUP_LEN"], y) - 5) for y in ys] + [(-d["plate_y0"], d["wall_top"]),
                                                                    (-(d["cup_far"] - T), d["wall_top"])])
        end = end.union(box(-(d["plate_y0"] + T + 1.0), fl(p["CUP_LEN"], d["plate_y0"]) - 2 + SL, -d["plate_y0"] + 0.1,
                            d["wall_top"] - 3 - SL))
        out.append(Part("pk2_end", end, (xm + T / 2, 0, 0), (0, -1, 0), (0, 0, 1), color="#6f9f3a"))
        xs = np.linspace(T / 2, p["CUP_LEN"] + T, 12)
        far = Polygon([(sx * x, fl(x, d["cup_far"]) - 3) for x in xs] + [(sx * (p["CUP_LEN"] + T), d["wall_top"]),
                                                                          (sx * T / 2, d["wall_top"])]).buffer(0)
        out.append(Part("pk2_far", far, (0, d["cup_far"], 0), (1, 0, 0), (0, 0, 1), color="#6f9f3a"))
    return out, d


def fixed_2020(p, d):
    """Alex's 2020 nub: the chute is a 2020 (stock, CHUTE_LEN) whose top slot carries the queue, sloped CHUTE_SLOPE,
    its front end face at the nub's stop; a ply cap screwed to its end bore (tap M5); ply keepers on its side slots
    (M5 + T-nuts), low under the hopper's gap, CHUTE_WALL tall in front of the hopper, ending NUB_Y - 12"""
    PL = p["PEND_L"]
    sl = math.radians(p["CHUTE_SLOPE"])
    c, s_ = math.cos(sl), math.sin(sl)
    yf = d["floor_front"]                                     # the 2020's front end face
    top = lambda y: d["top_face"](y) - PL                     # its top face (world z)
    up = np.array([0.0, s_, c])                               # the top face's normal
    back = np.array([0.0, -c, s_])                            # along the beam, toward the hopper (rising)
    o = np.array([0.0, yf, top(yf)])                          # front end, top face, centre line
    out = []
    beam = box(-10.0, 0.0, 10.0, p["CHUTE_LEN"])
    out.append(Part("2020 x %.0f (stock)" % p["CHUTE_LEN"], beam, o, (1, 0, 0), back, world=True, color="#b0b0b8",
                    thick=20.0, stock=True))                  # normal = x cross back = down: fills 20 under the top
    cap = box(-10.0, 0.0, 10.0, 20.0 + p["CAP_H"]).difference(Point(0.0, 10.0).buffer(M5, 24))
    fwd = np.array([0.0, c, -s_])
    out.append(Part("pk2_cap", cap, o - up * 20.0 + fwd * T - np.array([10.0, 0, 0]) * 0, (1, 0, 0), up, world=True,
                    color="#b98a4e"))                         # normal = x cross up = -fwd: from T in front back to the face
    u_of_y = lambda y: (yf - y) / c
    u0, u1 = u_of_y(p["NUB_Y"] - 12.0), p["CHUTE_LEN"]
    u_gap = u_of_y(d["frame_y"])                              # where the hopper's gap begins (behind it: low)
    keep = Polygon([(u0, -14.0), (u1, -14.0), (u1, p["CHUTE_WALL_GAP"]), (u_gap, p["CHUTE_WALL_GAP"]),
                    (u_gap, p["CHUTE_WALL"]), (u0, p["CHUTE_WALL"])])
    holes = unary_union([Point(u, -10.0).buffer(M5, 24) for u in (u0 + 8, (u0 + u_gap) / 2, u1 - 8)])
    keep = keep.difference(holes)
    for sx in (-1, 1):
        ox = 10.0 + T if sx > 0 else -10.0                    # normal = back cross up = -x: runs from ox toward -x
        out.append(Part("pk2_keeper", keep, np.array([ox, yf, top(yf)]), back, up, world=True, color="#d9b77e"))
    return out


def scad(p=P2.P):
    """modules pk2_fixed() (world) and pk2_rig() (rig coords, translated by -PEND_L in z) from the cut outlines"""
    ps, d = parts(p)
    L = []
    for kind, flag in (("pk2_fixed", True), ("pk2_rig", False)):
        L.append(f"module {kind}() {{")
        for q in ps:
            if q.world != flag:
                continue
            rings = [list(q.geom.exterior.coords)[:-1]] + [list(r.coords)[:-1] for r in q.geom.interiors]
            pts, paths, k = [], [], 0
            for r_ in rings:
                pts += r_
                paths.append(list(range(k, k + len(r_))))
                k += len(r_)
            m = [[q.u[i], q.v[i], q.n[i], q.o[i] - (0 if flag else 0)] for i in range(3)]
            L.append(f"  color(\"{q.color}\") multmatrix({[[round(float(a), 5) for a in row] for row in m]}) linear_extrude({q.thick}) "
                     f"polygon({[[round(float(a), 3), round(float(b), 3)] for a, b in pts]}, {paths});   // {q.name}")
        L.append("}")
    return "\n".join(L) + "\n", d


def extent3d(q):
    """the part's 3D bounding box (both faces of every outline vertex)"""
    pts = []
    for uv in q.geom.exterior.coords:
        b = q.to3d(uv)
        pts += [b, b + q.n * q.thick]
    a = np.array(pts)
    return a.min(0), a.max(0)


if __name__ == "__main__":
    ps, d = parts()
    bad = [q.name for q in ps if q.geom.geom_type != "Polygon"]
    assert not bad, f"parts in more than one piece: {bad}"
    for q in ps:
        g = q.geom
        lo, hi = extent3d(q)
        print(f"{q.name:9s} {g.geom_type:8s} {g.bounds[2] - g.bounds[0]:6.1f} x {g.bounds[3] - g.bounds[1]:6.1f}   "
              f"x {lo[0]:7.1f}..{hi[0]:7.1f}  y {lo[1]:7.1f}..{hi[1]:7.1f}  z {lo[2]:7.1f}..{hi[2]:7.1f}"
              + ("  (world)" if q.world else "  (rig)"))
