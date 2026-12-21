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
            fixed.append(Box((sx * (10 + T / 2), yN0 - Lw / 2, tf(yN0 - Lw / 2) + p["CHUTE_WALL"] / 2 - 6),
                             (T / 2, Lw / 2, p["CHUTE_WALL"] / 2 + 6), name="keeper"))
        fixed.append(Box((0, yf + T / 2, tf(yf) + (p["CAP_H"] - 20) / 2), (10.0, T / 2, (p["CAP_H"] + 20) / 2), name="cap"))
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
    if p.get("FINGER") == "T":
        # Alex's wire T (14ga), horizontal at T_H over the nub ball's centre: the crossbar along x between the nub ball
        # and the next one, the stem along y from the crossbar over the cap to the C-plate
        rw = p["GATE_WIRE"] / 2
        yb = d["nub_end"] - R - R                              # between the nub ball and the next (their contact)
        zt = d["c"] + p["T_H"]
        rig.append(Seg((-p["T_HALF"], yb, zt), (p["T_HALF"], yb, zt), rw, kind="T", name="T bar"))
        rig.append(Seg((0, yb, zt), (0, d["web_y0"], zt), rw, kind="T", name="T stem"))
        if p.get("T_TOOTH", 0.0) > 0:                         # a tooth down from the stem at the nub ball: pushes it at
            yn = d["nub_end"] - R                             # its equator (no squeeze against the slot lip)
            rig.append(Seg((0, yn, zt), (0, yn, d["c"] - p["T_TOOTH"]), rw, kind="T", name="T tooth"))
    else:
        rig.append(Box((0, (d["fin_tip"] + d["web_y0"]) / 2, (fz0 + fz1) / 2), (T / 2, (d["web_y0"] - d["fin_tip"]) / 2,
                       (fz1 - fz0) / 2), kind="finger", name="finger"))
    zj0 = d["floor"](p["LANE_X"], d["plate_y0"]) - 5
    rig.append(Box((0, (d["cup_far"] + d["plate_y0"]) / 2, (zj0 + d["wall_top"]) / 2),
                   (T / 2, (d["plate_y0"] - d["cup_far"]) / 2, (d["wall_top"] - zj0) / 2), name="jaw"))
    rig.append(Box((0, d["web_y0"] / 2 + d["plate_y0"] / 2, (d["wall_top"] + fz1) / 2),
                   (T / 2, (d["plate_y0"] - d["web_y0"]) / 2, (fz1 - d["wall_top"]) / 2), name="web"))
    fl = d["floor"]
    y0, y1 = d["cup_far"], d["plate_y0"]
    for sx in (-1, 1):
        xs = [sx * T / 2, sx * p["LANE_X"], sx * p["CUP_LEN"]]
        for xa, xb in ((xs[0], xs[1]), (xs[1], xs[2])):
            rig.append(plane_box((xa, y0, fl(xa, y0)), (xb, y0, fl(xb, y0)), (xa, y1, fl(xa, y1)), name="cup floor"))
        xm = sx * (p["CUP_LEN"] + T / 2)
        zl = fl(xm, y0) - 3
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
        for (u0, u1, v0, v1) in ((0, xa, zb, zt), (xb, p["CUP_LEN"] + T, zb, zt), (xa, xb, wz1, zt), (xa, xb, zb, wz0 - T)):
            rig.append(Box((sx * (u0 + u1) / 2, yc, (v0 + v1) / 2), ((u1 - u0) / 2, hy, (v1 - v0) / 2), name="plate"))
    return rig


def run(p, d, amp, e, e_finger=0.3, n_queue=2, t_end=0.9):
    fixed, rig = build(p, d)
    PL = p["PEND_L"]
    th_a = math.asin(amp / PL)
    w = d["w"]

    def damp(ee):
        ln = math.log(max(ee, 1e-3))
        return 2 * (-ln / math.sqrt(math.pi ** 2 + ln ** 2)) * math.sqrt(K_C * M)
    c_w, c_f = damp(e), damp(e_finger)
    c_t = damp(p.get("E_WIRE", 0.6))                          # bare steel wire on a steel ball
    s = math.tan(math.radians(p["CHUTE_SLOPE"]))
    nf = d["nub_floor"] - PL
    # balls: the nub ball pressed into the notch, the queue behind it up the chute
    zf = lambda y: d["chute_floor"](y) - PL
    pos = [np.array([0.0, d["nub_end"] - R, zf(d["nub_end"] - R) + R])]
    for k in range(1, n_queue + 1):
        y = pos[-1][1] - 2 * R
        pos.append(np.array([0.0, y, zf(y) + R]))
    pos = np.array(pos)
    vel = np.zeros_like(pos)
    t0 = -math.asin(min(1.0, 40.0 / (PL - d["c"]) / th_a)) / w
    t = t0
    hist = []
    first = None
    nb = len(pos)
    while t < t0 + t_end:
        th = th_a * math.sin(w * t)
        om = th_a * w * math.cos(w * t)
        Ry = rot("y", -math.degrees(th))                      # world = Ry @ (rig - pivot): + th = bottom to +x
        F = np.zeros_like(pos)
        F[:, 2] -= M * G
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
                    f = K_C * (R + b.rad - dist) - (c_f if b.kind == "finger" else c_t if b.kind == "T" else c_w) * vn
                    if f > 0:
                        F[i] += f * n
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
        t += DT
        if len(hist) == 0 or t - hist[-1][0] > 0.005:
            hist.append((t, pos.copy(), th))
            prr = rot("y", -math.degrees(th)).T @ pos[0] + np.array([0, 0, PL])
            if first is None and prr[1] > d["plate_y1"] + 1 and abs(prr[0]) < p["CUP_LEN"] and prr[2] < d["wall_top"] + R:
                first = ("+x" if prr[0] > 0 else "-x") + " lane (out through its window)"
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
    elif np.linalg.norm(pos[0] - np.array([0, d["nub_end"] - R, zf(d["nub_end"] - R) + R])) < 5:
        where = "stayed on the nub"
    else:
        where = "LOST"
    nxt = pos[1]
    home = np.array([0, d["nub_end"] - R, zf(d["nub_end"] - R) + R])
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
