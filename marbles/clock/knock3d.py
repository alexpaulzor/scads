#!/usr/bin/env python3
"""3D dynamic simulation of pickup2's knock-off nub (penalty contacts, no friction or spin; balls slide):

  balls   : the nub ball + QUEUE_N balls behind it up the chute (all dynamic, ball-ball contacts)
  fixed   : chute floor (tilted CHUTE_SLOPE), its side walls, the nub floor (flat), the end lip with a shallow V-notch
            in plan (two boxes at +-NOTCH deg from x) that the queue presses the nub ball into
  rig     : (exact pendulum rotation about the pivot) finger (padded: its own restitution), the C-plate's lower jaw, each
            cup: two valley floor planes (CUP_SLOPE_Y toward the plate, CUP_SLOPE_X toward x = +-LANE_X), far wall, end
            wall, the pickup plate (a ball reaching its window region counts as delivered to that lane)

Outcome per run: where the knocked ball went (+lane / -lane / LOST / stayed), and whether the next ball took its place
on the nub (centred) without being dragged off.

    python3 marbles/clock/knock3d.py      # sweep swings x restitution
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup2 as P2  # noqa: E402

G = 9810.0
M = 0.028
K_C = 2.0e5
DT = 1e-5
R, T = P2.R, P2.T


def rot(axis, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    if axis == "x":
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == "y":
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


class Box:
    """oriented box: centre, rotation (columns = its axes), half extents; kind for damping"""
    def __init__(self, ctr, half, Rm=None, kind="wall", name=""):
        self.c = np.array(ctr, float)
        self.h = np.array(half, float)
        self.R = np.eye(3) if Rm is None else np.array(Rm, float)
        self.kind, self.name = kind, name
        self.rad = 0.0

    def closest(self, p):
        q = self.R.T @ (p - self.c)
        q = np.clip(q, -self.h, self.h)
        return self.R @ q + self.c


class Seg:
    """a wire (capsule): segment a-b, radius rad"""
    def __init__(self, a, b, rad, kind="wire", name=""):
        self.a, self.b = np.array(a, float), np.array(b, float)
        self.rad, self.kind, self.name = rad, kind, name

    def closest(self, p):
        ab = self.b - self.a
        t = np.clip((p - self.a) @ ab / (ab @ ab), 0.0, 1.0)
        return self.a + t * ab


class Prism:
    """a cut part as a solid: its outline (polygon with holes, in its own u, v) extruded `thick` along n = u x v from
    origin o. closest() = the nearest point of the solid (the point itself if inside). Same frames as pickup2_parts.Part,
    so the sim collides with exactly the outlines the cutter makes."""
    def __init__(self, part, kind="wall"):
        self.o, self.u, self.v, self.n, self.th = part.o, part.u, part.v, part.n, part.thick
        g = part.geom
        rings = [np.array(g.exterior.coords)] + [np.array(r.coords) for r in g.interiors]
        self.a = np.vstack([r[:-1] for r in rings])
        self.b = np.vstack([r[1:] for r in rings])
        self.ab = self.b - self.a
        self.ab2 = (self.ab ** 2).sum(1)
        self.lo, self.hi = np.array(g.bounds[:2]), np.array(g.bounds[2:])
        self.kind, self.name, self.rad = kind, part.name, 0.0

    def closest(self, p):
        q = p - self.o
        uv = np.array([q @ self.u, q @ self.v])
        w = q @ self.n
        m = R + 1.0
        if (uv < self.lo - m).any() or (uv > self.hi + m).any() or w < -m or w > self.th + m:
            return p + np.array([1e3, 0, 0])                 # far: no contact
        # inside the outline? (even-odd crossings)
        ya, yb = self.a[:, 1], self.b[:, 1]
        cr = (ya > uv[1]) != (yb > uv[1])
        xi = self.a[cr, 0] + (uv[1] - ya[cr]) * self.ab[cr, 0] / (yb[cr] - ya[cr])
        inside = (np.count_nonzero(xi > uv[0]) % 2) == 1
        if inside:
            c2 = uv
        else:
            t = np.clip(((uv - self.a) * self.ab).sum(1) / self.ab2, 0.0, 1.0)
            pts = self.a + t[:, None] * self.ab
            k = np.argmin(((pts - uv) ** 2).sum(1))
            c2 = pts[k]
        wc = min(max(w, 0.0), self.th)
        return self.o + c2[0] * self.u + c2[1] * self.v + wc * self.n


def plane_box(p0, p1, p2, thick=T, kind="floor", name=""):
    """a plate whose TOP face is the parallelogram p0, p1 (edge 1), p2 (edge 2 from p0)"""
    p0, p1, p2 = (np.array(v, float) for v in (p0, p1, p2))
    u, v = p1 - p0, p2 - p0
    n = np.cross(u, v)
    n /= np.linalg.norm(n)
    if n[2] < 0:
        n = -n
    uu = u / np.linalg.norm(u)
    vv = np.cross(n, uu)
    Rm = np.column_stack([uu, vv, n])
    ctr = p0 + u / 2 + v / 2 - n * thick / 2
    half = [np.linalg.norm(u) / 2, abs(np.dot(v, vv)) / 2, thick / 2]
    return Box(ctr, half, Rm, kind, name)


def build(p, d):
    """fixed boxes (world coords, rig vertical) and rig boxes (rig coords: x, y, z from F's bottom)"""
    PL = p["PEND_L"]
    ci = d["chute_in"]
    nf = d["nub_floor"] - PL
    fixed = []
    if p.get("NUB") == "2020":
        # the 2020: its top slot's two lips (x 3.1..10 each side) as 20-deep blocks under the sloped top face, the side
        # keepers (behind NUB_Y - 12), and the ply cap on its front end face (CAP_H over the top face)
        L = p["CHUTE_LEN"]
        yf = d["floor_front"]
        tf = lambda y: d["top_face"](y) - PL
        sw = p["SLOT_W"] / 2
        for sx in (-1, 1):
            xa, xb = sx * sw, sx * 10.0
            fixed.append(plane_box((min(xa, xb), yf, tf(yf)), (max(xa, xb), yf, tf(yf)), (min(xa, xb), yf - L, tf(yf - L)),
                                   thick=20.0, name="2020 lip"))
            yN0 = p["NUB_Y"] - 12.0
            Lw = L - (yf - yN0)
        import pickup2_parts as PP                            # cap + keepers: the cut parts themselves (red team:
        for q in PP.fixed_2020(p, d):                         # the cap is square to the sloped beam, not vertical)
            if not q.stock:
                fixed.append(Prism(q))
        return fixed, build_rig(p, d)
    # one flat floor, falling CHUTE_SLOPE toward +y, from its front edge (under the lip piece) back L
    L = 90.0
    s = math.tan(math.radians(p["CHUTE_SLOPE"]))
    yf = d["floor_front"]
    zf = lambda y: d["chute_floor"](y) - PL
    fixed.append(plane_box((-ci - T, yf, zf(yf)), (ci + T, yf, zf(yf)), (-ci - T, yf - L, zf(yf - L)), name="floor"))
    yN0 = p["NUB_Y"] - 12.0
    for sx in (-1, 1):                                       # chute side walls (behind the nub)
        Lw = L - (yf - yN0)
        fixed.append(plane_box((sx * (ci + T / 2), yN0, zf(yN0)), (sx * (ci + T / 2), yN0 - Lw, zf(yN0 - Lw)),
                               (sx * (ci + T / 2) + 0.01, yN0, zf(yN0)), thick=T, name="chute wall"))
        fixed[-1] = Box(fixed[-1].c + np.array([0, 0, p["CHUTE_WALL"] / 2]), [fixed[-1].h[0], T / 2, p["CHUTE_WALL"] / 2 + T / 2],
                        fixed[-1].R, name="chute wall")
    # end lip: a V-notch in plan, deepest at x = 0, y = nub_end (+ the lip's thickness behind)
    a = p.get("NOTCH", 10.0)
    for sx in (-1, 1):
        Rz = rot("z", -sx * a)                               # flank: deepest (+y) at x = 0, receding to -y as |x| grows
        half_len = (ci + T) / math.cos(math.radians(a)) / 2
        ctr = np.array([sx * (ci + T) / 2, d["nub_end"] - sx * 0 + T / 2 - (ci + T) / 2 * math.tan(math.radians(a)),
                        zf(d["nub_end"]) + p["END_LIP"] / 2])
        fixed.append(Box(ctr, (half_len, T / 2, p["END_LIP"] / 2), Rz, name="end lip"))
    return fixed, build_rig(p, d)


def build_rig(p, d):
    rig = []
    fz0, fz1 = d["fin_z0"], d["fin_z1"]
    if p.get("FINGER") == "DOORS":
        # the two hinged doors are dynamic bodies (see run); optional lid (the T's flat lid wires, spike: unsupported)
        rig = []
        if p.get("HOOD"):
            rw = p["GATE_WIRE"] / 2
            zl0, zl1 = d["c"] + R + 1.0 + rw, d["c"] + p["HOOD_Z1"]
            for yh in p["HOOD_Y"]:
                for sx in (-1, 1):
                    x0 = p["DOOR_A"] + 3.0                    # outside the doors only: a folding door sweeps the gap
                    rig.append(Seg((sx * x0, yh, zl0), (sx * p["HOOD_X1"], yh, zl1), rw, kind="Tbare", name="lid"))
        import pickup2_parts as PP
        return rig + [Prism(q) for q in PP.rig_parts(p, d)] + [Prism(q) for q in PP.ramp_parts(p, d)]
    if p.get("FINGER") == "RINGS":
        # the two hinged rings are dynamic bodies (see run); the catch: the funnel's cut parts + the lift's ramp
        if p.get("FUNNEL"):
            import pickup2_parts as PP
            return [Prism(q) for q in PP.rig_parts(p, d)] + [Prism(q) for q in PP.ramp_parts(p, d)]
    elif p.get("FINGER") == "T":
        # Alex's wire T (14ga), horizontal at T_H over the nub ball's centre: the crossbar along x between the nub ball
        # and the next one, the stem along y from the crossbar over the cap to the C-plate
        rw = p["GATE_WIRE"] / 2
        yb = d["yb"]                                           # mid-window between the real queue's balls
        zt = d["zb"]
        rs = p.get("SLEEVE_R", rw)
        # WIRE 1 (music wire, ONE bent piece: the knock's load path, no solder in it): tooth tip up to the stem at the
        # waiting ball, stem along +y to the web, riser up, along the web's top, tie-offs through two web holes.
        # Sleeved where it meets balls (tooth, stem front).
        # WIRE 2 (bare 14ga, soldered; light loads only): the lid's y-bar from the crossbar's drop to the riser's top,
        # the two lid wires across it, the drop at yb and the crossbar (holds the queue: a few grams).
        yn, zn = d["q"][0]
        zl0 = d["c"] + R + 1.0 + rw
        zl1 = d["c"] + p["HOOD_Z1"]
        rig.append(Seg((0, yn, zn - p["T_TOOTH"]), (0, yn, zt), rs, kind="T", name="w1 tooth"))
        rig.append(Seg((0, yn, zt), (0, d["web_y0"], zt), rs, kind="T", name="w1 stem"))
        rig.append(Seg((0, d["web_y0"], zt), (0, d["web_y0"], zl0), rw, kind="T", name="w1 riser"))
        rig.append(Seg((-p["T_HALF"], yb, zt), (p["T_HALF"], yb, zt), rw, kind="Tbare", name="w2 crossbar"))
        rig.append(Seg((0, yb, zt), (0, yb, zl0), rw, kind="Tbare", name="w2 drop"))
        rig.append(Seg((0, yb, zl0), (0, d["web_y0"], zl0), rw, kind="Tbare", name="w2 y-bar"))
        for yh in p["HOOD_Y"]:
            rig.append(Seg((-4.0, yh, zl0), (4.0, yh, zl0), rw, kind="Tbare", name="w2 lid"))
            for sx in (-1, 1):
                rig.append(Seg((sx * 4.0, yh, zl0), (sx * p["HOOD_X1"], yh, zl1), rw, kind="Tbare", name="w2 lid"))
        if p.get("FUNNEL"):                                   # wire 1 on along the spine web's top; lashed through two
            ye_ = d["y_exit"]                                 # 2.4 holes 5 under the top (d["web_holes"])
            xs_ = T / 2 + rw
            rig.append(Seg((0, d["web_y0"], zl0), (0, ye_ - 4.0, zl0), rw, kind="T", name="w1 on web"))
            rig.append(Seg((0, ye_ - 4.0, zl0), (xs_, ye_ - 4.0, zl0), rw, kind="T", name="w1 on web"))
            rig.append(Seg((xs_, ye_ - 4.0, zl0), (xs_, ye_ - 4.0, zl0 - rw - 5.0), rw, kind="T", name="w1 tie-off"))
            rig.append(Seg((xs_, ye_ - 4.0, zl0 - rw - 5.0), (-xs_ - 1.0, ye_ - 4.0, zl0 - rw - 5.0), rw, kind="T",
                           name="w1 tie-off"))
        if p.get("FUNNEL"):                                   # the cut parts (catch, spine, tie, hangers): exactly
            import pickup2_parts as PP                        # the outlines the cutter makes
            for q in PP.rig_parts(p, d):
                rig.append(Prism(q))
            for q in PP.ramp_parts(p, d):                     # the lift's ramp top ends (rails + guards)
                rig.append(Prism(q))
            return rig
    else:
        rig.append(Box((0, (d["fin_tip"] + d["web_y0"]) / 2, (fz0 + fz1) / 2), (T / 2, (d["web_y0"] - d["fin_tip"]) / 2,
                       (fz1 - fz0) / 2), kind="finger", name="finger"))
        if p.get("FUNNEL"):                                   # the rigid finger with the funnel catch + ramp
            import pickup2_parts as PP
            return rig + [Prism(q) for q in PP.rig_parts(p, d)] + [Prism(q) for q in PP.ramp_parts(p, d)]
    zj0 = d["floor"](p["LANE_X"], d["plate_y0"]) - 5
    rig.append(Box((0, (d["cup_far"] + d["plate_y0"]) / 2, (zj0 + d["wall_top"]) / 2),
                   (T / 2, (d["plate_y0"] - d["cup_far"]) / 2, (d["wall_top"] - zj0) / 2), name="jaw"))
    rig.append(Box((0, d["web_y0"] / 2 + d["plate_y0"] / 2, (d["wall_top"] + fz1) / 2),
                   (T / 2, (d["plate_y0"] - d["web_y0"]) / 2, (fz1 - d["wall_top"]) / 2), name="web"))
    fl = d["floor"]
    y0, y1 = d["cup_far"], (d["y_exit"] if p.get("FUNNEL") else d["plate_y0"])
    for sx in (-1, 1):
        xs = [sx * T / 2, sx * p["LANE_X"], sx * p["CUP_LEN"]]
        for xa, xb in ((xs[0], xs[1]), (xs[1], xs[2])):
            rig.append(plane_box((xa, y0, fl(xa, y0)), (xb, y0, fl(xb, y0)), (xa, y1, fl(xa, y1)), name="cup floor"))
        xm = sx * (p["CUP_LEN"] + T / 2)
        zl = fl(xm, y0) - 3
        if p.get("FUNNEL"):
            # no plate: each lane's walls funnel the catch into its ramp's 26 top. Outer: from the far corner (x CUP_LEN)
            # to the ramp's outer edge at the exit; inner: straight at the ramp's inner edge, from FUNNEL_IN_Y0
            ye = d["y_exit"]
            for (xa_, ya_), (xb_, yb_), nm in (((p["CUP_LEN"] + T / 2, y0), (p["LANE_X"] + p["WIN_W"] / 2 + T / 2, ye), "funnel out"),
                                                ((p["LANE_X"] - p["WIN_W"] / 2 - T / 2, p["FUNNEL_IN_Y0"]),
                                                 (p["LANE_X"] - p["WIN_W"] / 2 - T / 2, ye), "funnel in")):
                dx, dy = sx * (xb_ - xa_), yb_ - ya_
                L_ = math.hypot(dx, dy)
                uu = np.array([dx / L_, dy / L_, 0.0])
                Rm = np.column_stack([uu, np.cross([0, 0, 1.0], uu), [0, 0, 1.0]])
                zl_ = min(fl(xa_, ya_), fl(xb_, yb_)) - 3
                rig.append(Box((sx * (xa_ + xb_) / 2, (ya_ + yb_) / 2, (zl_ + d["wall_top"]) / 2),
                               (L_ / 2, T / 2, (d["wall_top"] - zl_) / 2), Rm, name=nm))
        else:
            rig.append(Box((xm, (y0 + y1) / 2, (zl + d["wall_top"]) / 2), (T / 2, (y1 - y0) / 2, (d["wall_top"] - zl) / 2),
                           name="end wall"))
        rig.append(Box((sx * (p["CUP_LEN"] / 2), y0 - T / 2, (zl + d["wall_top"]) / 2),
                       (p["CUP_LEN"] / 2 + T, T / 2, (d["wall_top"] - zl) / 2), name="far wall"))
        # the pickup plate with this cup's window (x LANE_X -+ WIN_W/2, from the floor up 2R + 4)
        yc, hy = (d["plate_y0"] + d["plate_y1"]) / 2, T / 2
        zb, zt = fl(p["LANE_X"], d["plate_y0"]) - 6, d["fin_z1"]
        wz0 = fl(p["LANE_X"], d["plate_y0"]) - 0.5
        wz1 = wz0 + 2 * R + 4
        xa, xb = p["LANE_X"] - p["WIN_W"] / 2, p["LANE_X"] + p["WIN_W"] / 2
        if not p.get("NO_PLATE"):
            for (u0, u1, v0, v1) in ((0, xa, zb, zt), (xb, p["CUP_LEN"] + T, zb, zt), (xa, xb, wz1, zt), (xa, xb, zb, wz0 - T)):
                rig.append(Box((sx * (u0 + u1) / 2, yc, (v0 + v1) / 2), ((u1 - u0) / 2, hy, (v1 - v0) / 2), name="plate"))
    return rig


def hinged_rings(p, d):
    """Alex's snag: two lift rings (D RING_D, 14ga) on the rig at x = -+POCKET_A, hoops across the track (y-z plane),
    each hanging from its top point (axle along y at c + RING_AX), folding INWARD only (outward: stopped at 0)"""
    out = []
    rr = p["RING_D"] / 2
    yn = d["nub_end"] - R
    for sx in (-1, 1):
        out.append(dict(sx=sx, axle=np.array([sx * p["POCKET_A"], yn, d["c"] + p["RING_AX"]]), phi=0.0, om=0.0,
                        pts=[np.array([0.0, rr * math.sin(b), -rr - rr * math.cos(b)])
                             for b in np.linspace(0, 2 * math.pi, 17)]))
    return out


def hinged_doors(p, d):
    """Alex's wood doors: two ply plates (y-z plane, T thick in x) hanging from hinges along y over the waiting ball, at
    x = -+DOOR_A, folding INWARD only (a stop outward; the cone-shaped pivot hole / curved slot sets the fold limit).
    Outline (y, z) relative to the hinge: DOOR_W wide (centred on the waiting ball's y), from the hinge down to
    DOOR_BELOW under the ball's centre."""
    out = []
    yq, zq = d["q"][0]
    zh = zq + p["DOOR_AX"]
    L = p["DOOR_AX"] + p["DOOR_BELOW"]
    from shapely.geometry import box as _box
    w = p["DOOR_W"]
    g = _box(-w / 2, -L, w / 2, 0.0)                          # (y about the ball's y, z down from the hinge)
    # mass properties (ply 0.6 g/cm^3 = 6e-7 kg/mm^3) about the hinge, from a grid
    ys, zs = np.meshgrid(np.linspace(-w / 2, w / 2, 9), np.linspace(-L, 0, 17))
    m = 6e-7 * w * L * T
    I = m * float(np.mean(zs ** 2)) + m * T ** 2 / 12         # rotation about y: x-z distances (x ~ T/2)
    zc = float(np.mean(zs))
    for sx in (-1, 1):
        part = type("Pt", (), {})()
        part.o = np.array([sx * p["DOOR_A"] - T / 2, yq, zh])  # origin on the plate's -x face at the hinge
        part.u, part.v = np.array([0.0, 1.0, 0.0]), np.array([0.0, 0.0, 1.0])
        part.n, part.thick, part.geom, part.name = np.array([1.0, 0.0, 0.0]), T, g, "door"
        out.append(dict(sx=sx, axle=np.array([sx * p["DOOR_A"], yq, zh]), phi=0.0, om=0.0, prism=Prism(part, "door"),
                        m=m, I=I, cm=np.array([0.0, 0.0, zc])))
    return out


def _rot_about(axle, phi, pnt):
    """rotate rig point pnt about the y axis through axle by phi (same sense as ring_seg_pts)"""
    q = pnt - axle
    c, s_ = math.cos(phi), math.sin(phi)
    return axle + np.array([q[0] * c - q[2] * s_, q[1], q[0] * s_ + q[2] * c])


def ring_seg_pts(rg):
    c, s_ = math.cos(rg["phi"]), math.sin(rg["phi"])
    return [rg["axle"] + np.array([q[0] * c - q[2] * s_, q[1], q[0] * s_ + q[2] * c]) for q in rg["pts"]]


def run(p, d, amp, e, e_finger=0.3, n_queue=2, t_end=0.9, dirn=1):
    fixed, rig = build(p, d)
    rings = hinged_rings(p, d) if p.get("FINGER") == "RINGS" else []
    doors = hinged_doors(p, d) if p.get("FINGER") == "DOORS" else []
    QD = [0.0 for _ in doors]
    rw_ = p["GATE_WIRE"] / 2
    m_r = 7.85e-6 * math.pi * rw_ ** 2 * math.pi * p["RING_D"]          # kg (steel, the hoop's wire)
    I_r = 1.5 * m_r * (p["RING_D"] / 2) ** 2                             # about a tangent axis in its plane
    K_S, FOLD = 1.0e7, math.radians(85.0)
    PL = p["PEND_L"]
    th_a = math.asin(amp / PL)
    w = d["w"]

    def damp(ee):
        ln = math.log(max(ee, 1e-3))
        return 2 * (-ln / math.sqrt(math.pi ** 2 + ln ** 2)) * math.sqrt(K_C * M)
    c_w, c_f = damp(e), damp(e_finger)
    c_t = damp(p.get("E_WIRE", 0.6))                          # sleeved wire on a steel ball
    c_d = damp(p.get("E_DOOR", 0.4))                          # ply door face on a steel ball
    c_tb = damp(p.get("E_BARE", 0.6))                         # bare steel wire on a steel ball
    s = math.tan(math.radians(p["CHUTE_SLOPE"]))
    nf = d["nub_floor"] - PL
    # balls: the nub ball pressed into the notch, the queue behind it up the chute
    zf = lambda y: d["chute_floor"](y) - PL
    if "q" in d:                                              # the real queue (on the lips, against the cut cap)
        pos = [np.array([0.0, q_[0], q_[1] - PL]) for q_ in d["q"][:n_queue + 1]]
        while len(pos) < n_queue + 1:
            pos.append(pos[-1] + (pos[-1] - pos[-2]))
    else:
        pos = [np.array([0.0, d["nub_end"] - R, zf(d["nub_end"] - R) + R])]
        for k in range(1, n_queue + 1):
            y = pos[-1][1] - 2 * R
            pos.append(np.array([0.0, y, zf(y) + R]))
    pos = np.array(pos)
    home0 = pos[0].copy()                                     # where the waiting ball rests (the refilled one returns here)
    vel = np.zeros_like(pos)
    x0 = 40.0 + (p["POCKET_A"] if p.get("FINGER") == "RINGS" else 0.0)   # start with everything short of the ball
    t0 = -math.asin(min(1.0, x0 / (PL - d["c"]) / th_a)) / w
    t = t0
    hist = []
    first = None
    nb = len(pos)
    while t < t0 + t_end:
        th = dirn * th_a * math.sin(w * t)                    # dirn -1: the -x pass (the rig sweeps toward -x)
        om = dirn * th_a * w * math.cos(w * t)
        Ry = rot("y", -math.degrees(th))                      # world = Ry @ (rig - pivot): + th = bottom to +x
        F = np.zeros_like(pos)
        F[:, 2] -= M * G
        segs = [ring_seg_pts(rg) for rg in rings]
        Q = [0.0 for _ in rings]
        QD = [0.0 for _ in doors]
        for i in range(nb):
            pnt = pos[i]
            # fixed
            for b in fixed:
                q = b.closest(pnt)
                dv = pnt - q
                dist = np.linalg.norm(dv)
                if 1e-9 < dist < R + b.rad:
                    n = dv / dist
                    vn = vel[i] @ n
                    f = K_C * (R + b.rad - dist) - c_w * vn
                    if f > 0:
                        F[i] += f * n
            # rig (in rig coords)
            pr = Ry.T @ pnt + np.array([0, 0, PL])
            for b in rig:
                q = b.closest(pr)
                dv = pr - q
                dist = np.linalg.norm(dv)
                if 1e-9 < dist < R + b.rad:
                    n = Ry @ (dv / dist)
                    qw = Ry @ (q - np.array([0, 0, PL]))
                    vq = np.array([-om * qw[2], 0.0, om * qw[0]])   # d/dt of the rotation above
                    vn = (vel[i] - vq) @ n
                    f = K_C * (R + b.rad - dist) - (c_f if b.kind == "finger" else c_t if b.kind == "T" else c_tb if b.kind == "Tbare" else c_w) * vn
                    if f > 0:
                        F[i] += f * n
            for k, rg in enumerate(rings):                          # the hinged rings (rig coords + their own swing)
                P_ = segs[k]
                for a_, b_ in zip(P_[:-1], P_[1:]):
                    ab = b_ - a_
                    tt = np.clip((pr - a_) @ ab / (ab @ ab), 0.0, 1.0)
                    q = a_ + tt * ab
                    dv = pr - q
                    dist = np.linalg.norm(dv)
                    if 1e-9 < dist < R + rw_:
                        nr = dv / dist
                        rel = q - rg["axle"]
                        vrig_ring = rg["om"] * np.array([-rel[2], 0.0, rel[0]])          # the ring's own swing (rig frame)
                        n = Ry @ nr
                        qw = Ry @ (q - np.array([0, 0, PL]))
                        vq = np.array([-om * qw[2], 0.0, om * qw[0]]) + Ry @ vrig_ring
                        vn = (vel[i] - vq) @ n
                        f = K_C * (R + rw_ - dist) - c_t * vn
                        if f > 0:
                            F[i] += f * n
                            fr = -f * nr                                  # on the ring (rig frame)
                            Q[k] += fr[0] * (-rel[2]) + fr[2] * rel[0]
            for k, dr in enumerate(doors):                          # the hinged doors (plate solids)
                loc = _rot_about(dr["axle"], -dr["phi"], pr)
                q0 = dr["prism"].closest(loc)
                q = _rot_about(dr["axle"], dr["phi"], q0)
                dv = pr - q
                dist = np.linalg.norm(dv)
                if 1e-9 < dist < R:
                    nr = dv / dist
                    rel = q - dr["axle"]
                    vdoor = dr["om"] * np.array([-rel[2], 0.0, rel[0]])
                    n = Ry @ nr
                    qw = Ry @ (q - np.array([0, 0, PL]))
                    vq = np.array([-om * qw[2], 0.0, om * qw[0]]) + Ry @ vdoor
                    vn = (vel[i] - vq) @ n
                    f = K_C * (R - dist) - c_d * vn
                    if f > 0:
                        F[i] += f * n
                        fr = -f * nr
                        QD[k] += fr[0] * (-rel[2]) + fr[2] * rel[0]
            for j in range(i + 1, nb):
                dv = pos[i] - pos[j]
                dist = np.linalg.norm(dv)
                if dist < 2 * R:
                    n = dv / dist
                    vn = (vel[i] - vel[j]) @ n
                    f = K_C * (2 * R - dist) - c_w * vn
                    if f > 0:
                        F[i] += f * n
                        F[j] -= f * n
        vel += F / M * DT
        pos += vel * DT
        g_r = Ry.T @ np.array([0.0, 0.0, -G])                              # gravity in the rig frame
        al = -dirn * th_a * w * w * math.sin(w * t)                        # the rig's angular acceleration

        def g_eff(pt):
            """gravity minus the rig point's own acceleration (the rig frame swings: near the pendulum's equivalent
            length the sideways part nearly cancels; the old model left all of g sin(theta) acting sideways)"""
            r_ = pt - np.array([0.0, 0.0, PL])
            wv, av = np.array([0.0, -om, 0.0]), np.array([0.0, -al, 0.0])
            return g_r - (np.cross(av, r_) + np.cross(wv, np.cross(wv, r_)))
        for k, dr in enumerate(doors):
            ph = dr["phi"]
            cmr = _rot_about(np.zeros(3), ph, dr["cm"])
            ge = g_eff(dr["axle"] + cmr)
            q_ = QD[k] + dr["m"] * (ge[0] * (-cmr[2]) + ge[2] * cmr[0]) - p.get("DOOR_DAMP", 2e-4) * dr["om"]
            Ks = K_S * dr["I"] / I_r                                        # same stop frequency as the rings
            back = math.radians(p.get("DOOR_BACK", 0.0))                   # free back-swing before the hard stop
            if dr["sx"] * ph > back:                                        # outward past it: the stop
                q_ += -Ks * (ph - math.copysign(back, ph)) - 2 * math.sqrt(Ks * dr["I"]) * 0.5 * dr["om"]
            elif dr["sx"] * ph > 0:                                         # in the back-swing: damped (Alex's choice
                q_ += -p.get("DOOR_BACK_DAMP", 0.0) * dr["om"]              # of material, weight or wire)
            fl = math.radians(p.get("DOOR_FOLD", 80.0))
            if abs(ph) > fl:
                q_ += -Ks * (ph - math.copysign(fl, ph)) - math.sqrt(Ks * dr["I"]) * dr["om"]
            dr["om"] += q_ / dr["I"] * DT
            dr["phi"] += dr["om"] * DT
        for k, rg in enumerate(rings):
            ph = rg["phi"]
            cm = np.array([(p["RING_D"] / 2) * math.sin(ph), 0.0, -(p["RING_D"] / 2) * math.cos(ph)])
            ge = g_eff(rg["axle"] + cm) if p.get("PSEUDO", True) else g_r
            q_ = Q[k] + m_r * (ge[0] * (-cm[2]) + ge[2] * cm[0]) - 2e-4 * rg["om"]
            if rg["sx"] * ph > 0:                                           # outward: the stop
                q_ += -K_S * ph - 2 * math.sqrt(K_S * I_r) * 0.5 * rg["om"]
            if abs(ph) > FOLD:                                              # folded flat: the void's end
                q_ += -K_S * (ph - math.copysign(FOLD, ph)) - math.sqrt(K_S * I_r) * rg["om"]
            rg["om"] += q_ / I_r * DT
            rg["phi"] += rg["om"] * DT
        t += DT
        if len(hist) == 0 or t - hist[-1][0] > 0.005:
            hist.append((t, pos.copy(), th, [math.degrees(rg["phi"]) for rg in rings + doors]))
            prr = rot("y", -math.degrees(th)).T @ pos[0] + np.array([0, 0, PL])
            gate_y = d["ramp_y"] + (25.0 if p.get("FUNNEL") else 2.0) if p.get("NO_PLATE") else d["plate_y1"] + 1
            if first is None and prr[1] > gate_y and abs(prr[0]) < p["CUP_LEN"] and prr[2] < d["wall_top"] + R:
                # FUNNEL: 25 down the ramp, centre between the guards and riding the rails (ball centre within 2 of
                # the ramp line + R); otherwise the old window test
                if p.get("FUNNEL"):
                    import lift_ends_parts as LP
                    zr_ = LP.ramp_line(LP.entry_geometry()[0], prr[1]) + R
                    inwin = abs(abs(prr[0]) - p["LANE_X"]) <= p["WIN_W"] / 2 - R + 0.3 and abs(prr[2] - zr_) < 2.0
                else:
                    inwin = abs(abs(prr[0]) - p["LANE_X"]) <= p["WIN_W"] / 2 - R + 3.0
                first = ("+x" if prr[0] > 0 else "-x") + (" lane (onto its ramp)" if inwin else " lane MISSED THE RAMP")
                first += f" x {prr[0]:+.1f}"
    # outcome
    th = th_a * math.sin(w * t)
    Ry = rot("y", -math.degrees(th))
    pr = Ry.T @ pos[0] + np.array([0, 0, PL])
    delivered = pr[1] > d["plate_y0"] - R - 3 and abs(pr[0]) < p["CUP_LEN"]
    in_cup = (T / 2 < abs(pr[0]) < p["CUP_LEN"]) and d["cup_far"] < pr[1] < d["plate_y0"] and pr[2] < d["wall_top"] + R
    if first:
        where = first
    elif delivered or in_cup:
        where = ("+x" if pr[0] > 0 else "-x") + (" lane (at the window)" if delivered else " cup")
    elif np.linalg.norm(pos[0] - home0) < 5:
        where = "stayed on the nub"
    else:
        where = "LOST"
    nxt = pos[1]
    home = home0
    nub_ok = abs(nxt[0]) < 2.0 and abs(nxt[1] - home[1]) < 2.0 and abs(nxt[2] - home[2]) < 1.0
    return dict(where=where, next_on_nub=nub_ok, next_pos=nxt - home, rig=pr,
                hist=hist)


if __name__ == "__main__":
    p = dict(P2.P)
    d = P2.derived(p)
    for e in (0.6, 0.8):
        for amp in (277, 305, 400, 500, 610):
            r = run(p, d, amp, e)
            print(f"nub {p['NUB']}, finger e 0.3, cups e {e}, swing +-{amp}: knocked ball -> {r['where']:24s} "
                  f"next ball on the nub: {r['next_on_nub']} (off by {np.round(r['next_pos'], 1)})", flush=True)
