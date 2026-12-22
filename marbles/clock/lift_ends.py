#!/usr/bin/env python3
"""Ring lift ENDS (2026-12-21): the exit at the top and the entry at the bottom, on the real wall geometry.

Extends wall_test.py's quasi-static simulation with what the ends need:
  * balls rest on balls (a ball settles on the rings, parts AND the balls below it), so a ball can push another up;
  * gravity tilted by the swing: at the top of the lift the balls feel about the full rig angle (they are far from
    the centre of percussion), so each frame tilts gravity across the lane by the angle the link gives that stroke
    position, theta = asin(-s / E) (TILT_K scales it, TILT_SIGN flips which swing end lifts M);
  * balls that roll out through the M wall's top (the exit) are counted and removed; any other fall is a jam.

Exit (Alex): no M ring above the top F ring. Ball A waits on the top F ring; the next ball B, rising on M's top ring,
pushes A up; A leaves toward the viewer (+y) over the M wall's top edge onto a frame-mounted catch track. Variants:
  wedge    a fixed wedge over A (Alex's)                  cfg WEDGE = angle (deg) or None
  spacer   A's cup moved +y by a spacer on the F strip     cfg SPACER = mm (0 = none)
The M wall's top edge (inner ply / outer ply) is set relative to M's top ring (it moves with M).

    python3 marbles/clock/lift_ends.py exit [key=value ...]     # one run, report + frames json
"""
import json
import math
import os
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import Polygon, box

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import wall_test as W  # noqa: E402
from wall_test import (B, BLOCKED, F_Y0, M_Y0, NK, P, PIV, R, SY, T, TOL, XC, Prism, beam2040,  # noqa: E402
                       ring_pts, strip_poly, wall_plies)

E_LINK = float(os.environ.get("E_LINK", 200.0))   # the link offset: stroke = 2 E sin(theta). 200: stroke 105 at
                                                    # swing 277; the lift works 100..180 (MuJoCo, as-built walls)
OUT = HERE.parent / "parts" / "ends"

DEFAULT = dict(S=105.0, TILT_K=1.0, TILT_SIGN=1.0, STEPS=24, CYCLES=3, SILL=8.0, RAMP=12.0, CLR=0.6, STRIP0=3.0, QUEUE=3, FIN_Y=0.0, FIN_DX=3.6, FIN_Z0=2.0, F_TOP_IN=0.0, F_TOP_OUT=0.0,
               WEDGE=40.0, WEDGE_Y0=None, SPACER=0.0,
               M_TOP_IN=16.7, M_TOP_OUT=12.0, M_STRIP_TOP=12.0, F_TOP=80.0)


def fz():
    return [k * P for k in range(NK)]                      # F rings 0, 50, 100, 150: the top one is the exit position


def mz(s):
    return [k * P + B + s for k in range(NK - 1)]          # no M ring above the top F ring


def exit_world(c):
    """prisms for one lane at the exit (rig frame, M's parts move with s)"""
    xm, xf = 10.0, 10.0 + W.W
    ftop = fz()[-1] + c["F_TOP"]
    m2 = mz(0.0)[-1]
    pr = [Prism("M beam", beam2040(M_Y0), (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), -60, m2 + 120, True, "beam"),
          Prism("F beam", beam2040(F_Y0), (xf + 10, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), -40, ftop, False, "beam")]
    # F wall: up past the top ring; M wall: ends at the exit (outer ply lower than the inner)
    fin, fout = wall_plies("F", fz(), -40.0, ftop)
    if c.get("F_TOP_IN"):                                 # exit toward the plywood: F's wall ends just over the top ring
        f3 = fz()[-1]
        fin = fin.intersection(box(-99, -99, 99, f3 + c["F_TOP_IN"]))
        fout = fout.intersection(box(-99, -99, 99, f3 + c["F_TOP_OUT"]))
    f = W.FACE["F"]
    pr += [Prism("F wall inner", fin, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), f - T, f, False, "wall"),
           Prism("F wall outer", fout, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), f - 2 * T, f - T, False, "wall"),
           Prism("F strip", strip_poly(fz(), -35.0, (fz()[-1] + c["F_TOP_IN"] - 0.5) if c.get("F_TOP_IN") else ftop - 5),
                 (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), f, f + T, False, "part")]
    min_, _ = wall_plies("M", mz(0.0), -20.0, m2 + c["M_TOP_IN"])
    _, mout = wall_plies("M", mz(0.0), -20.0, m2 + c["M_TOP_OUT"])
    f = W.FACE["M"]
    pr += [Prism("M wall inner", min_, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), f, f + T, True, "wall"),
           Prism("M wall outer", mout, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), f + T, f + 2 * T, True, "wall"),
           Prism("M strip", strip_poly(mz(0.0), -15.0, m2 + c["M_STRIP_TOP"]), (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0),
                 f - T, f, True, "part")]
    if c["SPACER"]:
        f3 = fz()[-1]
        sp = box(XC - W.STRIP_W / 2, f3 + 1.0, XC + W.STRIP_W / 2, ftop - 5)
        f = W.FACE["F"] + T
        pr.append(Prism("F spacer", sp, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), f, f + c["SPACER"], False, "part"))
    if c.get("FIN_Y"):
        # two edge-on fins (y-z profile plates, ply thick in x) at x = XC +- FIN_DX, their lane-side face at y = FIN_Y,
        # from just over the top ring's tab to the guard's top
        f3 = fz()[-1]
        y0 = W.FACE["F"] + T
        prof = box(y0, f3 + c["FIN_Z0"], c["FIN_Y"], ftop - 2)
        for sx in (-1, 1):
            xc = XC + sx * c["FIN_DX"]
            pr.append(Prism("F fin", prof, (0, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), xc - T / 2, xc + T / 2, False, "part"))
    if c["WEDGE"]:
        # underside through A's contact point at rest, rising toward +y at WEDGE deg; stays 1 mm short of M's wall
        f3 = fz()[-1]
        a = math.radians(c["WEDGE"])
        cy, cz = c["_cup"][1], c["_cup"][2] + f3
        py, pz = cy - R * math.sin(a), cz + R * math.cos(a) + 0.3
        y0, y1 = W.FACE["F"] + T + c["SPACER"], W.FACE["M"] - T - 1.0
        z0, z1 = pz + (y0 - py) * math.tan(a), pz + (y1 - py) * math.tan(a)
        poly = Polygon([(y0, z0), (y1, z1), (y1, ftop), (y0, ftop)])
        pr.append(Prism("wedge", poly, (0, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), xm + 0.3, xf - 0.3, False, "part"))
    return pr, xm, xf


# ---------------------------------------------------------------- entry
def fz_e():
    return [k * P for k in range(3)]                      # feed ring 0, then two standard rings


def mz_e(s):
    return [k * P + B + s for k in range(2)]


def ramp_z(c, y):
    """the entry ramp's floor (outside the F wall, y < its outer face) at y: down toward +y at RAMP deg to the sill"""
    return c["SILL"] + (W.FACE["F"] - y) * math.tan(math.radians(c["RAMP"]))      # SILL: at the inner ply's lane face


def ball_sweep(path, y0, y1, clr):
    """the ball's sweep through the slab y0..y1 (an outline in x, z) along the path of centres"""
    from shapely.geometry import Point
    from shapely.ops import unary_union
    discs = []
    for c in path:
        dy = max(0.0, y0 - c[1], c[1] - y1)
        if dy < R:
            discs.append(Point(c[0], c[2]).buffer(math.sqrt(R * R - dy * dy) + clr, 48))
    return unary_union(discs)


def entry_path(c):
    """ball centres: down the ramp, over the sill (rolling round the inner ply's top edge), then down into the feed
    ring's cup (x = XC throughout)"""
    ey, ez = W.FACE["F"], c["SILL"]                                  # the sill's lane-side edge
    pts = [(XC, y, ramp_z(c, y) + R) for y in np.linspace(-60, ey, 40)]
    for a in np.linspace(0, 70, 15):                                 # round the edge
        t = math.radians(a)
        pts.append((XC, ey + R * math.sin(t), ez + R * math.cos(t)))
    cup = np.array(c.get("_cup_guess", (XC, 12.5, 4.5)))
    a = np.array(pts[-1])
    for t in np.linspace(0, 1, 10):
        pts.append(tuple(a + (cup - a) * t))
    return pts


def ring_sweep_inner(clr):
    """the feed ring's sweep through the inner ply (x, z about the ring), level to FOLD_DESIGN, + clr"""
    from shapely.geometry import Point
    from shapely.ops import unary_union
    discs = []
    for th in np.arange(0.0, W.FOLD_DESIGN + 0.01, 2.0):
        x, y, z = W._ring_rel(th, 241)
        dy = np.maximum(0.0, np.maximum(-W.Y_P - y, y - (T - W.Y_P)))
        for xi, zi, d in zip(x, z, dy):
            rr = W.RW + clr
            if d < rr:
                discs.append(Point(XC + xi, zi).buffer(math.sqrt(rr * rr - d * d), 12))
    return unary_union(discs)


def entry_world(c):
    """one lane's bottom: the feed ring (F ring 0) with an entry window through both F plies, its void cut to the
    ring's real sweep (so the ply over the back wire stays joined to the wall: the hold-down), a strip only over the
    back wire, and a ramp outside the F wall"""
    from shapely.ops import unary_union
    xm, xf = 10.0, 10.0 + W.W
    F = fz_e()
    top = F[-1] + 40
    pr = [Prism("M beam", beam2040(M_Y0), (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), -80, top + 60, True, "beam"),
          Prism("F beam", beam2040(F_Y0), (xf + 10, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), -60, top, False, "beam")]
    path = entry_path(c)
    f = W.FACE["F"]
    fin, fout = wall_plies("F", F[1:], -60.0, top)                   # standard voids for rings 1, 2
    win_in = ball_sweep(path, f - T, f, c["CLR"])
    win_out = ball_sweep(path, f - 2 * T, f - T, c["CLR"])
    void0 = ring_sweep_inner(W.W_CLR)
    fin = fin.difference(unary_union([win_in, void0]))
    fout = fout.difference(win_out)
    pr += [Prism("F wall inner", fin, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), f - T, f, False, "wall"),
           Prism("F wall outer", fout, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), f - 2 * T, f - T, False, "wall")]
    st = strip_poly(F[1:], -55.0, top - 5).union(box(XC - W.STRIP_W / 2, -55.0, XC + W.STRIP_W / 2, F[1] - 10))
    st = st.difference(box(XC - 12, c["STRIP0"], XC + 12, F[1] - 14))     # the feed ring's strip: over the wire only
    pr.append(Prism("F strip", st, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), f, f + T, False, "part"))
    mi, mo = wall_plies("M", mz_e(0.0), -60.0, top + 40)
    fm = W.FACE["M"]
    pr += [Prism("M wall inner", mi, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), fm, fm + T, True, "wall"),
           Prism("M wall outer", mo, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), fm + T, fm + 2 * T, True, "wall"),
           Prism("M strip", strip_poly(mz_e(0.0), -55.0, top + 35), (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), fm - T, fm,
                 True, "part")]
    # ramp: floor (a profile in y, z across the lane) and its two side walls
    y_end = f - 2 * T - 0.5
    ys = np.linspace(-90, y_end, 20)
    floor = Polygon([(y, ramp_z(c, y)) for y in ys] + [(y_end, ramp_z(c, y_end) - 4), (-90, ramp_z(c, -90) - 4)])
    pr.append(Prism("ramp", floor, (0, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), XC - R - 1.5, XC + R + 1.5, False, "part"))
    for sx in (-1, 1):
        x0 = XC + sx * (R + 1.5)
        side = Polygon([(y, ramp_z(c, y) - 4) for y in ys] + [(y, ramp_z(c, y) + 14) for y in ys[::-1]])
        pr.append(Prism("ramp side", side, (0, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), min(x0, x0 + sx * T),
                        max(x0, x0 + sx * T), False, "part"))
    return pr, xm, xf


class EndSim(W.Sim):
    def __init__(self, c, mode="exit"):
        self.c, self.mode = c, mode
        self.prisms, self.xm, self.xf = [], 10.0, 10.0 + W.W
        if mode == "exit":
            self.F, self.M = fz, mz
            self.prisms = exit_world(dict(c, WEDGE=None))[0]
            c["_cup"] = self.cup_f()
            self.prisms, self.xm, self.xf = exit_world(c)
        else:
            self.F, self.M = fz_e, mz_e
            self.prisms = entry_world(c)[0]
            c["_cup"] = self.cup_f(0)                     # the feed ring's cup, as the entry leaves it
            c["_cup_guess"] = tuple(np.array(c["_cup"]) + np.array([0, 0, self.F()[0]]))
            self.prisms = entry_world(c)[0]                  # window cut along the path into the real cup
            c["_cup"] = self.cup_f(0)
            c["_cup_std"] = self.cup_f(1)                 # a standard ring's cup
            c["_wait"] = (XC, W.FACE["F"] - 2 * T - 0.5 + R, 0.0)
            self.prisms, self.xm, self.xf = entry_world(c)
        self.xface = {"M": self.xm, "F": self.xf}
        self.d = np.array([0.0, 0.0, -1.0])
        self.others = np.zeros((0, 3))

    def set_tilt(self, deg):
        t = math.radians(deg)
        self.d = np.array([math.sin(t), 0.0, -math.cos(t)])          # gravity, rig frame
        self.e1 = np.array([math.cos(t), 0.0, math.sin(t)])
        self.e2 = np.array([0.0, 1.0, 0.0])

    def cup_f(self, k=-1):
        """where a ball rests in F ring k (no tilt): (x, y, height above the ring)"""
        self.set_tilt(0.0)
        self.others = np.zeros((0, 3))
        z = self.F()[k]
        pts = ring_pts("F", None, z, 0)
        back = max(W.FACE["F"] + T + (self.c.get("SPACER") or 0.0),
                   (self.c.get("FIN_Y") or 0.0) - R + math.sqrt(R * R - (self.c.get("FIN_DX") or 0.0) ** 2))
        y0 = back + R + 0.2                                                  # just off the backstop
        r = self.rest_p(np.array([XC, y0, z + 15]), 0.0, [pts])
        return (r[1][0], r[1][1], r[1][2] - z)

    def ball_ok(self, c, s, rings):
        if not W.Sim.ball_ok(self, c, s, rings):
            return False
        if len(self.others):
            if np.min(np.linalg.norm(self.others - np.asarray(c, float)[None, :], axis=1)) < 2 * R - TOL:
                return False
        return True

    def settle_p(self, p, s, sup):
        """move p along gravity to rest: pushed 'up' out of anything first; None if it drops 60 (falls); BLOCKED"""
        q = p.copy()
        if not self.ball_ok(q, s, sup):
            # squeezed: find the shortest way out, straight up or up-and-sideways (a ball slides along what holds it)
            up = -self.d
            best = None
            k = 0.25                                           # a ring rising in the rig pushes straight up the rig
            zup = np.array([0.0, 0.0, 1.0])
            while k < 30 and not self.ball_ok(p + zup * k, s, sup):
                k += 0.25
            if k < 30:
                best = (k, zup)
            for side in (self.e2, -self.e2, self.e1, -self.e1):
                for ang in (0, 10, 20, 30, 40, 50, 60, 70, 80):
                    if ang == 0 and side is not self.e2:
                        continue
                    a = math.radians(ang)
                    v = up * math.cos(a) + side * math.sin(a)
                    k = 0.25
                    lim = (30.0 if ang == 0 else SQUEEZE / math.sin(a))  # sideways part small: no jumping through walls
                    lim = lim if best is None else min(lim, best[0])
                    while k < lim and not self.ball_ok(p + v * k, s, sup):
                        k += 0.25
                    if k < lim and self.ball_ok(p + v * k, s, sup):
                        lo, hi = k - 0.25, k
                        for _ in range(12):
                            m = (lo + hi) / 2
                            lo, hi = (lo, m) if self.ball_ok(p + v * m, s, sup) else (m, hi)
                        if best is None or hi < best[0]:
                            best = (hi, v)
            if best is None:
                return BLOCKED
            q = p + best[1] * best[0]
        lo = 0.0
        while lo < 60 and self.ball_ok(q + self.d * lo, s, sup):
            lo += 0.5
        if lo >= 60:
            return None
        hi = lo - 0.5
        lo2 = lo
        for _ in range(16):
            m = (hi + lo2) / 2
            hi, lo2 = (m, lo2) if self.ball_ok(q + self.d * m, s, sup) else (hi, m)
        return q + self.d * hi

    def rest_p(self, p0, s, sup, step=1.0):
        """('rest', p) or ('fall', p): settle, then roll down-slope across the gravity direction (local descent)"""
        p = self.settle_p(np.asarray(p0, float), s, sup)
        if p is None:
            return ("fall", np.asarray(p0, float))
        if p is BLOCKED:
            return ("blocked", np.asarray(p0, float))
        h = lambda q: float(-(q @ self.d))
        dirs = [self.e1, -self.e1, self.e2, -self.e2, (self.e1 + self.e2) / 2 ** .5, (self.e1 - self.e2) / 2 ** .5,
                (-self.e1 + self.e2) / 2 ** .5, (-self.e1 - self.e2) / 2 ** .5]
        it = 0
        while step > 0.04 and it < 120:
            it += 1
            best = None
            for d in dirs:
                qn = self.settle_p(p + d * step, s, sup)
                if qn is BLOCKED:
                    continue
                if qn is None:
                    if step <= 0.25:
                        return ("fall", p + d * step)
                    continue
                if h(qn) < h(p) - 1e-4 and (best is None or h(qn) < h(best)):
                    best = qn
            if best is not None:
                p = best
            else:
                step /= 2
        return ("rest", p)

    def run_ends(self, log=print):
        c = self.c
        S, steps = c["S"], c["STEPS"]
        F = self.F()
        if self.mode == "exit":
            cupz = c["_cup"][2]
            balls = [dict(id=i, p=np.array([c["_cup"][0], c["_cup"][1], cupz + z])) for i, z in enumerate(F)]
        else:
            cs = c["_cup_std"]
            balls = [dict(id=0, p=np.array([c["_cup"][0], c["_cup"][1], c["_cup"][2] + F[0]]))]
            balls += [dict(id=i, p=np.array([cs[0], cs[1], cs[2] + z])) for i, z in enumerate(F) if i > 0]
        nid, over, frames, exits, jams = len(balls), set(), [], [], []
        one = list(np.linspace(-S / 2, S / 2, steps + 1)) + list(np.linspace(S / 2, -S / 2, steps + 1))[1:-1]
        ss = one * c["CYCLES"] + [-S / 2]
        amax = self.a_max()
        ang = {}
        for i, s in enumerate(ss):
            j = i % (2 * steps)
            up = j < steps
            tilt = c["TILT_SIGN"] * c["TILT_K"] * math.degrees(math.asin(max(-1, min(1, -s / E_LINK))))
            self.set_tilt(tilt)
            if self.mode == "exit" and j == steps:           # M at the top: a new ball into the bottom ring, by hand
                balls.append(dict(id=nid, p=np.array([c["_cup"][0], c["_cup"][1], cupz + F[0]])))
                nid += 1
            if self.mode == "entry" and j == 0:              # M at the bottom: take the top ring's ball away (by hand),
                balls = [b for b in balls if b["p"][2] < F[-1] - 2]       # keep the ramp's queue topped up
                while sum(1 for b in balls if b["p"][1] < W.FACE["F"] - T - 3) < int(c["QUEUE"]):
                    ys = [b["p"][1] for b in balls if b["p"][1] < W.FACE["F"] - T - 3]
                    y = (min(ys) if ys else c["_wait"][1]) - 2 * R - 0.5
                    balls.append(dict(id=nid, p=np.array([XC, y, ramp_z(c, y) + R + 0.5])))
                    nid += 1
            zpiv = {("M", k): z for k, z in enumerate(self.M(s))}
            zpiv.update({("F", k): z for k, z in enumerate(F)})
            ang = {k: ang.get(k, 0.0) for k in zpiv}
            pts_of = lambda k, a: ring_pts(k[0], None, zpiv[k], a)

            def hits(pts, b, extra=0.0):
                return np.min(np.linalg.norm(pts - b["p"][None, :], axis=1)) < R + W.RWS - TOL + extra
            yielder = "F" if up else "M"
            jam = []
            for it in range(10):
                for k in zpiv:
                    for b in balls:
                        if (k, b["id"]) not in over and zpiv[k] >= b["p"][2] - 1.0 and hits(pts_of(k, 0.0), b):
                            over.add((k, b["id"]))
                new = {}
                order = [k for k in zpiv if k[0] != yielder] + [k for k in zpiv if k[0] == yielder]
                for k in order:
                    others = [pts_of(o, new[o]) for o in new if o[0] != k[0]] if k[0] == yielder else []
                    a = 0.0
                    while True:
                        p = pts_of(k, a)
                        bad = any(hits(p, b) for b in balls if (k, b["id"]) in over) or any(
                            np.min(np.linalg.norm(p[:, None, :] - o[None, :, :], axis=2)) < 2 * W.RWS - TOL for o in others)
                        if not bad:
                            break
                        if a >= amax:
                            jam.append(f"{k[0]}{k[1]} can't fold clear")
                            break
                        a = min(amax, a + 0.5)
                    # a ring only falls back by SWINGING, stopping at the first ball on its path (as wall_test.run;
                    # the old solve jumped back through the ball: MuJoCo validation, 2026-12-21)
                    if a < ang[k]:
                        aa = ang[k]
                        while aa > a:
                            nxt = max(a, aa - 0.5)
                            if any(hits(pts_of(k, nxt), b) for b in balls):
                                break
                            aa = nxt
                        a = aa
                    new[k] = a
                moved = max(abs(new[k] - ang[k]) for k in zpiv)
                ang = new
                cur = {k: pts_of(k, ang[k]) for k in zpiv}
                bm = 0.0
                for b in sorted(balls, key=lambda b: -(b["p"] @ self.d)):        # lowest first
                    self.others = np.array([o["p"] for o in balls if o is not b and -(o["p"] @ self.d) < -(b["p"] @ self.d)]
                                           ).reshape(-1, 3)
                    sup = [cur[k] for k in zpiv if (k, b["id"]) not in over and zpiv[k] < b["p"][2] - 0.5]
                    kind, r = self.rest_p(b["p"], s, sup)
                    if kind == "fall":
                        out = r[1] > W.FACE["M"] + 2 * T or (c.get("F_TOP_IN") and r[1] < W.FACE["F"] - 2 * T
                                                              and r[2] > F[-1] - 30)
                        b["gone"] = "exit" if (self.mode == "exit" and out) else "fell"
                        b["p"] = r
                        continue
                    if kind == "blocked":
                        jam.append(f"ball {b['id']} blocked")
                        continue
                    bm = max(bm, float(np.abs(r - b["p"]).sum()))
                    b["p"] = r
                for b in [b for b in balls if b.get("gone")]:
                    (exits if b["gone"] == "exit" else jams).append((i, b["id"], b["gone"], [round(v, 1) for v in b["p"]]))
                    if b["gone"] != "exit":
                        jam.append(f"ball {b['id']} fell at {[round(v, 1) for v in b['p']]}")
                balls = [b for b in balls if not b.get("gone")]
                for k, bid in list(over):
                    b = next((bb for bb in balls if bb["id"] == bid), None)
                    if b is None or not hits(pts_of(k, 0.0), b, 0.05):
                        over.discard((k, bid))
                if moved < 1e-9 and bm < 0.05:
                    break
            else:
                jam.append("did not settle")
            self.others = np.zeros((0, 3))
            cur = {k: (ang[k], pts_of(k, ang[k])) for k in zpiv}
            chk = self.check(s, cur, [dict(id=b["id"], x=b["p"][0], y=b["p"][1], z=b["p"][2]) for b in balls])
            frames.append(dict(i=i, s=float(s), up=up, tilt=round(tilt, 2),
                               balls=[(b["id"], *[round(float(v), 3) for v in b["p"]]) for b in balls],
                               rings={f"{k[0]}{k[1]}": (zpiv[k], ang[k]) for k in ang}, jam=sorted(set(jam)),
                               worst=chk[0], exits=[e for e in exits if e[0] == i]))
            log(f"frame {i:3d} s {s:+6.1f} tilt {tilt:+5.1f} {'up' if up else 'dn'} worst {chk[0]} "
                f"{' '.join(sorted(set(jam)))} {'EXIT ' + str([e[1] for e in exits if e[0] == i]) if any(e[0] == i for e in exits) else ''}")
        return frames, exits, jams


RX4 = W.RX + 4
SQUEEZE = 3.0                   # most a squeezed ball may move in one settle (frames are fine enough for this)


def parse(argv):
    c = dict(DEFAULT)
    for a in argv:
        if "=" in a:
            k, v = a.split("=", 1)
            c[k] = None if v == "None" else float(v)
    c["STEPS"], c["CYCLES"] = int(c["STEPS"]), int(c["CYCLES"])
    return c


def tag_of(c, keys=("S", "TILT_K", "TILT_SIGN", "WEDGE", "SPACER", "FIN_Y", "F_TOP_IN", "M_TOP_IN", "M_TOP_OUT",
                    "M_STRIP_TOP")):
    return "_".join(f"{k}{c[k]:g}" if c[k] is not None else f"{k}N" for k in keys).replace("-", "m")


def main():
    mode = sys.argv[1]
    c = parse(sys.argv[2:])
    sim = EndSim(c, mode)
    frames, exits, jams = sim.run_ends(log=(print if os.environ.get("VERBOSE") else (lambda *a: None)))
    OUT.mkdir(parents=True, exist_ok=True)
    tag = tag_of(c) if mode == "exit" else tag_of(c, ("S", "TILT_K", "TILT_SIGN", "SILL", "RAMP", "CLR"))
    worst = min(frames, key=lambda f: f["worst"][0])
    res = dict(cfg={k: v for k, v in c.items() if not k.startswith("_")}, cup=c["_cup"], exits=exits, jams=jams,
               jam_frames=[(f["i"], f["jam"]) for f in frames if f["jam"]], worst=[worst["i"], worst["worst"]])
    (OUT / f"{mode}_{tag}.json").write_text(json.dumps(dict(res, frames=frames)))
    print(json.dumps(res)[:1500])




# ---------------------------------------------------------------- SCAD + animation of a run
def write_scad(prisms, frames, path):
    keys_m = sorted({k for f in frames for k in f["rings"] if k[0] == "M"})
    keys_f = sorted({k for f in frames for k in f["rings"] if k[0] == "F"})
    keys = keys_m + keys_f
    L = ["// generated by lift_ends.py from the cut outlines and the simulated frames. Do not edit.",
         "FRAME = 0; HIDE_M = 0; HIDE_BEAMS = 0; CUT = 0; $fn = 32;",
         "FS = " + json.dumps([round(f["s"], 3) for f in frames]) + ";",
         "FZ = " + json.dumps([[round(f["rings"][k][0], 3) for k in keys] for f in frames]) + ";",
         "FA = " + json.dumps([[round(f["rings"][k][1], 2) for k in keys] for f in frames]) + ";",
         "FB = " + json.dumps([[list(b) for b in f["balls"]] for f in frames]) + ";",
         f"NM = {len(keys_m)}; NR = {len(keys)};",
         f"XC = {XC}; PIVM = {W.PIV_S['M']}; PIVF = {W.PIV_S['F']}; RHO = {W.D_SIM / 2}; RW = {W.RWS}; R = {R}; DZ = {-W.DRW};",
         """
function s() = FS[FRAME];
module ring(piv, sy, z, a, col) {
    e = [0, sy * cos(a), sin(a)];
    n = [0, -e[2], e[1]];
    c = [XC, piv, z + DZ] + RHO * e;
    color(col) multmatrix([[1, e[0], n[0], c[0]], [0, e[1], n[1], c[1]], [0, e[2], n[2], c[2]]])
        rotate_extrude($fn = 48) translate([RHO, 0]) circle(RW, $fn = 12);
}
module prism(m, w0, w1) { multmatrix(m) translate([0, 0, w0]) linear_extrude(w1 - w0) children(); }
"""]
    cols = {"beam": '"silver"', "wall": "[0.86, 0.72, 0.5]", "part": '"teal"'}
    mods = {True: [], False: []}
    for p in prisms:
        m = [[float(p.eu[i]), float(p.ev[i]), float(p.ew[i]), float(p.o0[i])] for i in range(3)]
        col = cols[p.kind] if "outer" not in p.name else "[0.76, 0.6, 0.42]"
        if p.name == "wedge":
            col = '"crimson"'
        hide = "HIDE_BEAMS" if p.kind == "beam" else ("HIDE_M" if p.moves else "0")
        for g in getattr(p.poly, "geoms", [p.poly]):
            mods[p.moves].append(f"  if (!{hide}) color({col}) prism({json.dumps(m)}, {p.w0}, {p.w1}) {W._poly(g)}  // {p.name}")
    L.append("module mparts() {\n" + "\n".join(mods[True]) + "\n}")
    L.append("module fparts() {\n" + "\n".join(mods[False]) + "\n}")
    L.append("""
difference() {
    union() {
        translate([0, 0, s()]) mparts();
        fparts();
        for (k = [0:NR - 1]) ring(k < NM ? PIVM : PIVF, k < NM ? -1 : 1, FZ[FRAME][k], FA[FRAME][k],
                                  k < NM ? "darkorange" : "goldenrod");
        for (b = FB[FRAME]) color("steelblue") translate([b[1], b[2], b[3]]) sphere(R, $fn = 28);
    }
    if (CUT) translate([-100, -100, -500]) cube([100 + CUT, 300, 1500]);   // cut away x < CUT to see the lane
}
""")
    Path(path).write_text("\n".join(L) + "\n")
    return path


def render_gif(scad, frames, out_gif, views, title, every=1, size=(520, 620)):
    import subprocess
    from PIL import Image, ImageDraw, ImageFont
    tmp = Path("/tmp/claude-0/s/066910305780/scratchpad/endsf")
    tmp.mkdir(parents=True, exist_ok=True)
    try:
        fnt = ImageFont.truetype("DejaVuSans.ttf", 14)
    except OSError:
        fnt = ImageFont.load_default()
    imgs = []
    for i in range(0, len(frames), every):
        f = frames[i]
        row = Image.new("RGB", (size[0] * len(views), size[1] + 46), "white")
        for v, (cam, defs) in enumerate(views):
            p = tmp / f"v{v}_{i}.png"
            args = sum((["-D", f"{k}={val}"] for k, val in dict(defs, FRAME=i).items()), [])
            subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(p), f"--camera={cam}", f"--imgsize={size[0]},{size[1]}",
                            "--projection=o", "--colorscheme=Tomorrow", *args, str(scad)], check=True, capture_output=True)
            row.paste(Image.open(p), (v * size[0], 46))
        d = ImageDraw.Draw(row)
        ex = f"  EXIT ball {[e[1] for e in f['exits']]}" if f.get("exits") else ""
        d.text((8, 4), f"{title}", fill="black", font=fnt)
        d.text((8, 24), f"frame {i}  M {'up' if f['up'] else 'down'}  s {f['s']:+.1f} mm  gravity tilted {f['tilt']:+.1f} deg"
                        f"{ex}  {' '.join(f['jam'])}", fill="crimson" if f["jam"] else "black", font=fnt)
        imgs.append(row)
    imgs[0].save(out_gif, save_all=True, append_images=imgs[1:], duration=120, loop=0)
    return imgs


def anim(json_path, out_stem, every=2):
    d = json.loads(Path(json_path).read_text())
    c = dict(DEFAULT, **d["cfg"])
    mode = "entry" if Path(json_path).name.startswith("entry") else "exit"
    sim = EndSim(c, mode)
    scad = HERE / f"{out_stem}.scad"
    write_scad(sim.prisms, d["frames"], scad)
    t = (f"entry: stroke {c['S']:g} mm, sill {c['SILL']:g}, ramp {c['RAMP']:g} deg (quasi-static sim, real outlines)"
         if mode == "entry" else (f"exit toward the plywood: stroke {c['S']:g} mm, F wall top +{c['F_TOP_IN']:g} over the top ring "
                                  "(quasi-static sim, real outlines)") if c.get("F_TOP_IN") else f"exit: stroke {c['S']:g} mm, wedge {c['WEDGE']}, spacer {c['SPACER']:g} mm, M wall top +{c['M_TOP_IN']:g}/"
         f"+{c['M_TOP_OUT']:g} over M's top ring (quasi-static sim, real outlines)")
    f3 = fz()[-1] if mode == "exit" else 5.0
    views = [(f"27,20,{f3 + 5},90,0,90,330", {"CUT": 27, "HIDE_BEAMS": 1}),        # along x, cut at the lane centre
             (f"27,20,{f3 + 5},65,0,{205 if (mode == 'exit' and not c.get('F_TOP_IN')) else 335},420", {})]   # exit: viewer's side; entry: plywood
    render_gif(scad, d["frames"], HERE.parent / "views" / f"{out_stem}.gif", views, t, every=every)
    return HERE.parent / "views" / f"{out_stem}.gif"


if __name__ == "__main__":
    if sys.argv[1] == "anim":
        print(anim(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 2))
    else:
        main()
