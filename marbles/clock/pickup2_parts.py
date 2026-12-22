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
    if p.get("FUNNEL"):
        return out + rig_parts(p, d), d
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


def wall_part(name, P0, P1, prof, color, extra=(), ylim=None):
    """a vertical ply wall whose centre plane runs along plan line P0 -> P1 (x, y); u along it, v = z, n = u x v
    (horizontal); prof: list of (s, z) outline points (s along u from P0); extra: polygons (s, z) unioned in"""
    P0, P1 = np.array(P0, float), np.array(P1, float)
    du = P1 - P0
    L = float(np.hypot(*du))
    u = np.array([du[0] / L, du[1] / L, 0.0])
    v = np.array([0.0, 0.0, 1.0])
    n = np.cross(u, v)
    g = unary_union([Polygon(prof).buffer(0)] + list(extra))
    if ylim is not None and abs(u[1]) > 1e-9:                 # square the body's ends to y planes (an angled wall's
        sh = abs(n[1]) * T / 2 / abs(u[1])                    # corner would poke past them): only its tab passes
        s_lo = (ylim[0] - P0[1]) / u[1] + sh                  # (assumes u_y > 0)
        s_hi = (ylim[1] - P0[1]) / u[1] - sh
        zb_, zt_ = g.bounds[1] - 1, g.bounds[3] + 1
        keep = box(min(s_lo, 0.0) - 50, zb_, s_hi, zt_)
        body = box(s_lo, zb_, s_hi, zt_)
        g = unary_union([g.intersection(body)] + [e.intersection(keep) for e in extra])
    return Part(name, g, np.array([P0[0], P0[1], 0.0]) - n * T / 2, u, v, color=color), L


def footprint(A, B, step=0.25, layers=7, eps=0.05):
    """the slot part A needs in part B: A's solid sampled, the samples inside B's slab (strictly), projected onto B's
    outline plane, convex hull, + SL each side"""
    from shapely import contains_xy
    from shapely.geometry import MultiPoint
    x0, y0, x1, y1 = A.geom.bounds
    X, Y = np.meshgrid(np.arange(x0, x1 + step, step), np.arange(y0, y1 + step, step))
    X, Y = X.ravel(), Y.ravel()
    m = contains_xy(A.geom.buffer(0.01), X, Y)
    X, Y = X[m], Y[m]
    pts = []
    for w in np.linspace(0.0, A.thick, layers):
        P = A.o[None, :] + X[:, None] * A.u + Y[:, None] * A.v + w * A.n
        q = P - B.o
        wb = q @ B.n
        k = (wb > eps) & (wb < B.thick - eps)
        pts.append(np.column_stack([q[k] @ B.u, q[k] @ B.v]))
    pts = np.vstack(pts)
    if len(pts) < 3:
        return Polygon()
    # one slot per separate piece of A in B's slab (two tabs -> two slots, not their hull)
    from scipy import ndimage
    ij = np.floor((pts - pts.min(0)) / step).astype(int)
    grid = np.zeros(ij.max(0) + 1, bool)
    grid[ij[:, 0], ij[:, 1]] = True
    lab, nlab = ndimage.label(ndimage.binary_dilation(grid, iterations=2))
    k = lab[ij[:, 0], ij[:, 1]]
    return unary_union([MultiPoint([tuple(r) for r in pts[k == j]]).convex_hull.buffer(SL, join_style=2)
                        for j in range(1, nlab + 1) if np.count_nonzero(k == j) >= 3])


def edge_tab(g, e0, e1, f, width, dep):
    """a tab on polygon g's edge e0 -> e1 (uv) at fraction f, width along the edge, dep outward (+0.5 overlap in)"""
    e0, e1 = np.array(e0, float), np.array(e1, float)
    t = (e1 - e0) / np.linalg.norm(e1 - e0)
    nn = np.array([-t[1], t[0]])
    c = np.array(g.centroid.coords[0])
    mid = e0 + f * (e1 - e0)
    if (mid - c) @ nn < 0:
        nn = -nn
    a, b = mid - t * width / 2, mid + t * width / 2
    return Polygon([tuple(a - nn * 0.5), tuple(b - nn * 0.5), tuple(b + nn * dep), tuple(a + nn * dep)])


def ramp_parts(p=P2.P, d=None, length=40.0):
    """the lift's entry ramp top ends (NOT ours to cut: lift_ends_parts rail() / guard() plates), per lane, the first
    `length` from their top end: for the sim (a ball is delivered only on the rails between the guards) and the sweep"""
    import lift_ends_parts as LP
    c = LP.entry_geometry()[0]
    y0 = LP.Y_BASE - LP.RAMP_LEN
    ys = np.linspace(y0, y0 + length, 9)
    lift = math.sqrt(R * R - (LP.RAIL_DX - T / 2) ** 2)    # contact on the rails' inner top edges
    out = []
    for sx in (-1, 1):
        for nm, dx, top_off, h in (("ramp rail", LP.RAIL_DX, R - lift, LP.RAIL_H),
                                   ("ramp guard", LP.GUARD_DX, 2 * R + 4, 2 * R + 14)):
            for sd in (-1, 1):
                x = sx * (p["LANE_X"] + sd * dx)
                prof = [(y - y0, LP.ramp_line(c, y) + top_off) for y in ys] + \
                       [(y - y0, LP.ramp_line(c, y) + top_off - h) for y in ys[::-1]]
                q, _ = wall_part(nm, (x, y0), (x, y0 + length), prof, "teal")
                out.append(q)
    return out


def rig_parts(p=P2.P, d=None):
    """no plate. Per lane a funnel catch: two valley floors, an inner wall on the ramp's inner edge, an outer wall angled
    from the far corner (x CUP_LEN) to the ramp's outer edge, a far wall across both lanes; the spine (x = 0) carries
    the wire T + lid on its web; a tie across the inner walls at the exit; a hanger per side on F's M5s (standoffs)."""
    d = d or P2.derived(p)
    fl = d["floor"]
    ye, yfar = d["y_exit"], d["cup_far"]
    wt = d["wall_top"]
    x_wi = p["LANE_X"] - p["WIN_W"] / 2 - T / 2                # inner walls' centre planes
    x_o0, x_o1 = p["CUP_LEN"] + T / 2, p["LANE_X"] + p["WIN_W"] / 2 + T / 2   # outer wall centre: at the far wall / exit
    alpha = math.atan2(x_o0 - x_o1, ye - yfar)                # the outer wall's angle off y
    x_oc = lambda y: x_o1 + (ye - y) / (ye - yfar) * (x_o0 - x_o1)
    x_of = lambda y: x_oc(y) - T / 2 / math.cos(alpha)        # its inner (lane-side) face
    GAP = 0.4                                                 # floors stop this short of the walls' faces (glue gap):
    dep_w = GAP + T * 1.06 + 1.0                              # only their tabs enter the walls
    out = []
    # ---------------- floors (planar quads on the valley planes, top face = d["floor"])
    floors = []
    for sx in (-1, 1):
        x_in = x_wi + T / 2 + GAP
        for nm, A, B, C, D in (
                ("pk2_fin", (x_in, ye), (p["LANE_X"], ye), (p["LANE_X"], yfar + GAP), (x_in, yfar + GAP)),
                ("pk2_fout", (p["LANE_X"], ye), (x_of(ye) - GAP, ye), (x_of(yfar + GAP) - GAP, yfar + GAP),
                 (p["LANE_X"], yfar + GAP))):
            P3 = [np.array([sx * x, y, fl(x, y)]) for x, y in (A, B, C, D)]
            uu = (P3[1] - P3[0]) / np.linalg.norm(P3[1] - P3[0])
            nrm = np.cross(P3[1] - P3[0], P3[3] - P3[0])
            nrm /= np.linalg.norm(nrm)
            if nrm[2] < 0:
                nrm = -nrm
            vv = np.cross(nrm, uu)
            uv = [((q - P3[0]) @ uu, (q - P3[0]) @ vv) for q in P3]
            g = Polygon(uv)
            wall_edge = (uv[0], uv[3]) if nm == "pk2_fin" else (uv[1], uv[2])
            far_edge = (uv[2], uv[3])
            tabs = [edge_tab(g, *wall_edge, f, 8.0, dep_w) for f in (0.3, 0.75)]
            tabs.append(edge_tab(g, *far_edge, 0.5, 8.0, GAP + T / math.cos(math.radians(p["CUP_SLOPE_Y"])) + 1.0))
            g = unary_union([g] + tabs)
            q = Part(nm, g, P3[0] - nrm * T, uu, vv, color="#a3c96f")
            floors.append(q)
    # ---------------- walls (inner straight, outer angled), the spine
    walls = []
    tabL = lambda a: T / math.cos(a) + 1.5
    for sx in (-1, 1):
        for nm, P0, P1, a in (("pk2_win", (sx * x_wi, yfar), (sx * x_wi, ye), 0.0),
                              ("pk2_wout", (sx * x_o0, yfar), (sx * x_o1, ye), alpha)):
            L = math.hypot(P1[0] - P0[0], P1[1] - P0[1])
            ss = np.linspace(0, L, 30)
            xy = lambda s_: (abs(P0[0] + (P1[0] - P0[0]) * s_ / L), P0[1] + (P1[1] - P0[1]) * s_ / L)
            zb = [fl(*xy(s_)) - T * 1.06 - 4.0 for s_ in ss]
            prof = [(s_, z) for s_, z in zip(ss, zb)] + [(L, wt), (0, wt)]
            zm = (fl(*xy(0)) + wt) / 2
            tab = box(-tabL(a), zm - 4, 2.0, zm + 4)
            q, _ = wall_part(nm, P0, P1, prof, "#6f9f3a", [tab], ylim=(yfar, ye))
            walls.append(q)
    # return lips: flat strips in a rebate along each outer wall's top (z wall_top - T .. wall_top), reaching
    # OUT_LIP_W inward past its inner face: a ball bouncing up along the wall meets the underside and goes back down
    # (the walls cannot be taller: the whole rig passes under the nub)
    lips = []
    if p.get("OUT_LIP_W", 0) > 0:
        for sx in (-1, 1):
            yy = np.array([yfar + 0.0, ye])
            inner = [(sx * (x_of(y) - p["OUT_LIP_W"]), y) for y in yy]
            outer = [(sx * (x_oc(y) + T / 2 / math.cos(alpha) - 0.3), y) for y in yy[::-1]]
            ang = math.radians(p.get("OUT_LIP_ANG", 0.0))
            if ang == 0.0:
                g = Polygon(inner + outer).buffer(0)
                lips.append(Part("pk2_olip", g, (0, 0, wt - T), (1, 0, 0), (0, 1, 0), color="#8fbf5a"))
            else:
                # an EAVE: a strip along the wall, its outer edge in the wall's top, sloping DOWN toward the lane at
                # OUT_LIP_ANG (a ball landing on it rolls back in; one rising under it is turned down). Plane: u
                # along the wall (y), v inward-down; top face through the wall's outer face at the wall top
                xw0, xw1 = x_oc(yfar) + T / 2 / math.cos(alpha) - 0.3, x_oc(ye) + T / 2 / math.cos(alpha) - 0.3
                A = np.array([sx * xw0, yfar, wt])
                B = np.array([sx * xw1, ye, wt])
                uu = (B - A) / np.linalg.norm(B - A)
                inward = np.cross([0, 0, 1.0], uu) * (-sx if np.cross([0, 0, 1.0], uu)[0] * sx > 0 else sx)
                inward = inward / np.linalg.norm(inward)
                if inward[0] * sx > 0:
                    inward = -inward
                vv = inward * math.cos(ang) - np.array([0, 0, 1.0]) * math.sin(ang)
                W_ = (p["OUT_LIP_W"] + T / math.cos(alpha)) / math.cos(ang)
                Lw = np.linalg.norm(B - A)
                g = box(-5, 0, Lw + 5, W_)
                # square its ends to y = yfar .. ye (both faces): half-planes in (u, v)
                ay, uy, vy = A[1], uu[1], vv[1]
                nrm = np.cross(uu, vv)
                big = 500.0
                for w_ in (0.0, -T if nrm[2] > 0 else T):
                    y_of = lambda u_, v_: ay + u_ * uy + v_ * vy + w_ * nrm[1]
                    # keep y_of >= yfar and <= ye: u bounds as functions of v (uy > 0 here)
                    g = g.intersection(Polygon([((yfar - ay - w_ * nrm[1] - v_ * vy) / uy, v_) for v_ in (-big, big)] +
                                               [((ye - T - 1.0 - ay - w_ * nrm[1] - v_ * vy) / uy, v_)
                                                for v_ in (big, -big)]))   # (stops short of the hanger)
                o = A if nrm[2] < 0 else A - nrm * T          # the solid lies under its top face
                if nrm[2] < 0:
                    lips.append(Part("pk2_olip", g, A, uu, vv, color="#8fbf5a"))
                else:
                    lips.append(Part("pk2_olip", g, A - nrm * T, uu, vv, color="#8fbf5a"))
    # spine: x = 0, from the far wall to the exit; its web (y web_y0 -> exit) carries the wire T + lid on its top edge
    rw = p["GATE_WIRE"] / 2
    zl0 = d["c"] + R + 1.0 + rw                               # the lid's y-bar (the T's riser joins it at web_y0)
    web_top = zl0 - rw
    zs0 = fl(p["LANE_X"], ye) - 8.0
    L = ye - yfar
    prof = [(0, zs0), (L, zs0), (L, web_top), (d["web_y0"] + rw + 0.3 - yfar, web_top),
            (d["web_y0"] + rw + 0.3 - yfar, wt), (0, wt)]
    zm = (zs0 + wt) / 2
    spine, _ = wall_part("pk2_spine", (0, yfar), (0, ye), prof, "#4f7f2a", [box(-tabL(0), zm - 4, 0.5, zm + 4)])
    # the wire's end: through a 2.4 hole 5 under the web's top, 4 from the exit end
    # two lashing holes (2.4) 5 under the web's top: by the riser and 4 from the exit end (wire 1 can't turn)
    spine.geom = spine.geom.difference(unary_union([Point(s_, web_top - 5.0).buffer(1.2, 16) for s_ in
                                                    (L - 4.0, d["web_y0"] + rw + 0.3 - yfar + 4.0)]))
    # ---------------- tie (x-z at the exit: y ye - T .. ye) across the inner walls, the spine through it
    xt = x_wi + T / 2
    zb_t = fl(xt, ye) - T * 1.06 - 4.0 - 6.0
    tie = Part("pk2_tie", box(-xt, zb_t, xt, wt + 8.0), (0, ye, 0), (1, 0, 0), (0, 0, 1), color="#4f7f2a")
    # ---------------- hangers (x-z at the exit, outboard of the outer walls), M5s at F's
    hangers = []
    for sx in (-1, 1):
        wo = [w_ for w_ in walls if w_.name == "pk2_wout" and np.sign(w_.o[0]) == sx][0]
        probe = Part("probe", box(-100, 0, 100, 150), (0, ye, 0), (1, 0, 0), (0, 0, 1))
        fp = footprint(wo, probe)
        xs0 = (fp.bounds[0] if sx > 0 else -fp.bounds[2]) + 0.3   # inside the wall's slot: the notch opens to the
        x1 = p["CUP_LEN"] + T + 6.0
        z0, z1 = min(p["HANGER_Z"]) - 6.0, max(p["HANGER_Z"]) + 8.0
        g = box(min(sx * xs0, sx * x1), z0, max(sx * xs0, sx * x1), z1)
        g = g.difference(unary_union([Point(sx * p["HANGER_X"], z).buffer(M5, 24) for z in p["HANGER_Z"]]))
        hangers.append(Part("pk2_hanger", g, (0, ye, 0), (1, 0, 0), (0, 0, 1), color="#8fbf5a"))
    # ---------------- far wall (x-z at y cup_far - T .. cup_far) across both lanes
    X = p["CUP_LEN"] + T + 6.0                               # (red team: +4 left a 3 mm web by the lip slots)
    zb_f = min(fl(x, yfar) for x in np.linspace(0, X, 40)) - T - 7.0
    far = Part("pk2_far", box(-X, zb_f, X, wt), (0, yfar, 0), (1, 0, 0), (0, 0, 1), color="#6f9f3a")
    # ---------------- slots: every part that passes through another
    def cut(B, As):
        g = B.geom.difference(unary_union([footprint(A, B) for A in As]))
        if g.geom_type == "MultiPolygon":                     # crumbs a slot leaves (< 2 mm^2) fall out: drop them
            big = [h for h in g.geoms if h.area >= 2.0]
            g = big[0] if len(big) == 1 else g
        B.geom = g
    cut(far, walls + floors + [spine])
    for w_ in walls:
        cut(w_, [f_ for f_ in floors] + lips)
    cut(tie, [w_ for w_ in walls if w_.name == "pk2_win"] + [spine])
    for h in hangers:
        cut(h, walls + floors)
    cut(far, lips)
    for h in hangers:
        cut(h, lips)
    out = floors + walls + lips + [spine, tie] + hangers + [far]
    return out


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
    keep = Polygon([(u0, -17.0), (u1, -17.0), (u1, p["CHUTE_WALL_GAP"]), (u_gap, p["CHUTE_WALL_GAP"]),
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
    if p.get("FUNNEL"):                                       # the lift's ramp top ends (not ours; drawn in teal)
        for q in ramp_parts(p, d):
            q.color = "teal"
            ps.append(q)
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
    for q in ps:                                              # thin bits (< 2 mm wide) would snap
        if q.stock:
            continue
        thin = q.geom.difference(q.geom.buffer(-1.0, join_style=2).buffer(1.0, join_style=2))
        a_ = sum(g_.area for g_ in getattr(thin, "geoms", [thin]) if g_.area > 0.3)
        if a_ > 0.3:
            print(f"  THIN: {q.name} has {a_:.1f} mm^2 narrower than 2 mm", list(thin.bounds) if not thin.is_empty else "")
    for q in ps:
        g = q.geom
        lo, hi = extent3d(q)
        print(f"{q.name:9s} {g.geom_type:8s} {g.bounds[2] - g.bounds[0]:6.1f} x {g.bounds[3] - g.bounds[1]:6.1f}   "
              f"x {lo[0]:7.1f}..{hi[0]:7.1f}  y {lo[1]:7.1f}..{hi[1]:7.1f}  z {lo[2]:7.1f}..{hi[2]:7.1f}"
              + ("  (world)" if q.world else "  (rig)"))
