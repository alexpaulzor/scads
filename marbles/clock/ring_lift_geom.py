#!/usr/bin/env python3
"""Ring lift (2026-12-18): plain soldered wire rings as gravity pawls, hooked through notches in doubled ply strips
standing in the lane-facing 2020 slots. Alex's design; this file works out the numbers and simulates a cycle.

  - Each lane is the gap between M's side face and an F beam's inner face (M and F slots in one plane, y = 0).
  - Strip: two ply3 layers (5.26) on edge in the slot, 10 wide: 3.9 proud of the face. A 2.3 notch per ring from
    the bottom edge up to the pivot; the ring's back wire sits in it, its centre XP in front of the face.
  - Face plate: ply3 on the face around the strips, with a pocket per ring: the ring's back rests on the pocket's
    bottom edge, so the ring rests level (rest stop). Folding up, the strip's bridge in front of the notch jams
    inside the ring at A_MAX (open stop).
  - A ball sits IN a level ring (a cup), against the strip of the ring's own beam: nothing rubs.
  - Passing: a ball (or a ring) coming from below folds a ring up; one pressing from above rests on it.
    Going up, F's rings give way to M's; coming down, M's give way to F's.

    python3 marbles/clock/ring_lift_geom.py            # numbers, window search, sketches, cycle, SCAD data
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
VIEWS = HERE.parent / "views"
R = 19.05 / 2
RW = 2.05 / 2                 # 14ga galvanized
D = 20.0                      # ring centreline diameter (mandrel ~18)
RHO = D / 2
XP = 1.2                      # ring pivot (back wire centre) in front of the face: the lips need >= RW
T = 2.63
STRIP_TOP = 3.9               # strip proud of the face (10 wide: 6.1 in the slot)
STRIP_HY = T                  # doubled strip: |y| <= 2.63
PLATE = T                     # face plate thickness
SLOT_DEPTH = 6.1
A_MAX = math.degrees(math.acos((STRIP_TOP + RW - XP) / D))   # bridge jams inside the ring
TOL = 0.02


def ring_pts(side, xface, z, theta, n=120):
    """centreline of a ring: side 'M' (reaches +x from the face at xface) or 'F' (reaches -x); pivot z; folded theta"""
    t = math.radians(theta)
    sx = 1 if side == "M" else -1
    e = np.array([sx * math.cos(t), 0.0, math.sin(t)])
    p = np.array([xface + sx * XP, 0.0, z])
    ph = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return p + np.outer(RHO * (1 - np.cos(ph)), e) + np.outer(RHO * np.sin(ph), [0, 1, 0])


class Lane:
    """one lane (the right one): M face at x = 10, F face at x = 10 + W"""

    def __init__(self, W):
        self.W = W
        self.xm, self.xf = 10.0, 10.0 + W

    def walls_ok(self, c):
        """ball centre c clear of both strips and both faces (and their plates)"""
        x, y = c[0], c[1]
        for face, sx in ((self.xm, 1), (self.xf, -1)):
            d = sx * (x - face)                 # distance in front of that face
            if d < R + PLATE - TOL and abs(y) < 10 + R:
                if d < R - TOL:
                    return False
            dx = max(0.0, d - STRIP_TOP)
            dy = max(0.0, abs(y) - STRIP_HY)
            if math.hypot(dx, dy) < R - TOL and d < STRIP_TOP + R:
                return False
        return True

    def ball_ok(self, c, rings):
        if not self.walls_ok(c):
            return False
        for pts in rings:
            if np.min(np.linalg.norm(pts - c, axis=1)) < R + RW - TOL:
                return False
        return True

    def rest(self, x0, z0, supports, span=7.0, step=0.25):
        """where a ball near (x0, z0) settles on these support rings: push up out of any overlap, then drop; the
        lowest such spot within +-span of x0 (a ball rolls downhill, it doesn't jump)"""
        best = None
        for x in np.arange(x0 - span, x0 + span + 1e-9, step):
            z = z0
            if not self.ball_ok(np.array([x, 0, z]), supports):
                zz = z
                while zz < z0 + 40 and not self.ball_ok(np.array([x, 0, zz]), supports):
                    zz += 1.0
                if zz >= z0 + 40:
                    continue
                lo, hi = zz - 1.0, zz
                for _ in range(25):
                    m = (lo + hi) / 2
                    if self.ball_ok(np.array([x, 0, m]), supports):
                        hi = m
                    else:
                        lo = m
                z = hi
            # drop
            lo = z
            while lo > z - 60 and self.ball_ok(np.array([x, 0, lo]), supports):
                lo -= 1.0
            if lo <= z - 60:
                continue                        # nothing under it here
            hi = lo + 1.0
            for _ in range(25):
                m = (lo + hi) / 2
                if self.ball_ok(np.array([x, 0, m]), supports):
                    hi = m
                else:
                    lo = m
            if best is None or hi < best[1] - 1e-6:
                best = (x, hi)
        return best


def cradle(lane, side):
    """a ball's resting place in a level ring at z = 0"""
    xface = lane.xm if side == "M" else lane.xf
    pts = ring_pts(side, xface, 0.0, 0.0)
    guess = xface + (1 if side == "M" else -1) * (XP + RHO)
    return lane.rest(guess, 15.0, [pts], span=8.0, step=0.05)


def simulate(W, P, S, B, nk=4, steps=24, record=False):
    """one full cycle (up then down) for one lane. F rings at k*P (k = 0 .. nk-1; ring 0 is the entry cup),
    M rings at k*P + B + s. A ring that a ball meets from below ("over" that ball) folds out of its way and stays
    so until the ball has fully cleared it; otherwise a ring under a ball holds it. Returns (problems, minimum
    clearances at the stroke ends, frames, M cradle, F cradle)."""
    lane = Lane(W)
    fz = [k * P for k in range(nk)]
    cm = cradle(lane, "M")
    cf = cradle(lane, "F")
    if cm is None or cf is None:
        return [(0.0, "no room for a ball in a ring")], {"ring-ring": -1, "ball-ring": -1}, [], cm, cf, {"M": 0, "F": 0}
    balls = [dict(id=i, x=cf[0], z=cf[1] + z) for i, z in enumerate(fz)]
    nid = len(balls)
    over = set()                     # (ring key, ball id): the ring is above that ball, folded out of its way
    frames, problems = [], []
    min_gap = {"ring-ring": 99.0, "ball-ring": 99.0}
    max_fold = {"M": 0.0, "F": 0.0}
    ss = list(np.linspace(-S / 2, S / 2, steps + 1)) + list(np.linspace(S / 2, -S / 2, steps + 1))[1:]
    xface = {"M": lane.xm, "F": lane.xf}
    for i, s in enumerate(ss):
        up = i <= steps
        if i == steps + 1:
            top = fz[-1] + B + S / 2 + cm[1]
            balls = [b for b in balls if b["z"] < top - 1]          # the top ball leaves (exit)
            balls.append(dict(id=nid, x=cf[0], z=cf[1] + fz[0]))    # a new one onto the entry cup
            nid += 1
        zpiv = {("M", k): k * P + B + s for k in range(nk)}
        zpiv.update({("F", k): fz[k] for k in range(nk)})
        level = {k: ring_pts(k[0], xface[k[0]], zpiv[k], 0) for k in zpiv}

        def hits(pts, b, extra=0.0):
            return np.min(np.linalg.norm(pts - np.array([b["x"], 0, b["z"]]), axis=1)) < R + RW - TOL + extra
        # new contacts: a level ring overlapping a ball whose centre is below the ring -> it is over that ball
        for k, pts in level.items():
            for b in balls:
                if (k, b["id"]) not in over and zpiv[k] >= b["z"] - 1.0 and hits(pts, b):
                    over.add((k, b["id"]))
        # balls settle on the rings they are not under
        for b in balls:
            sup = [level[k] for k in level if (k, b["id"]) not in over and zpiv[k] < b["z"] + 2]
            r = lane.rest(b["x"], b["z"], sup, span=6.0, step=0.25)
            if r is None:
                problems.append((float(s), f"ball {b['id']} falls"))
            else:
                b["x"], b["z"] = r
        # contacts that have ended
        for k, bid in list(over):
            b = next((bb for bb in balls if bb["id"] == bid), None)
            if b is None or not hits(level[k], b, 0.05):
                over.discard((k, bid))

        def fold_for(k, others):
            a = 0.0
            while a <= A_MAX + 1e-9:
                pts = ring_pts(k[0], xface[k[0]], zpiv[k], a)
                bad = any(hits(pts, b) for b in balls if (k, b["id"]) in over)
                if not bad:
                    bad = any(np.min(np.linalg.norm(pts[:, None, :] - o[None, :, :], axis=2)) < 2 * RW - TOL for o in others)
                if not bad:
                    return a, pts
                a += 0.5
            return None, None
        ang = {}
        yielder = "F" if up else "M"
        for k in level:
            if k[0] != yielder:
                a, pts = fold_for(k, [])
                if a is None:
                    problems.append((float(s), f"{k} cannot clear a ball"))
                    a, pts = A_MAX, ring_pts(k[0], xface[k[0]], zpiv[k], A_MAX)
                ang[k] = (a, pts)
        others = [v[1] for v in ang.values()]
        for k in level:
            if k[0] == yielder:
                a, pts = fold_for(k, others)
                if a is None:
                    problems.append((float(s), f"{k} cannot clear"))
                    a, pts = A_MAX, ring_pts(k[0], xface[k[0]], zpiv[k], A_MAX)
                ang[k] = (a, pts)
        for k, (a, _) in ang.items():
            max_fold[k[0]] = max(max_fold[k[0]], a)
        if abs(abs(s) - S / 2) < 1e-9:
            for k, (a, pts) in ang.items():
                if a > 0:
                    problems.append((float(s), f"{k} still folded {a:.1f} at the end of the stroke"))
            keys = list(ang)
            for i1 in range(len(keys)):
                for i2 in range(i1 + 1, len(keys)):
                    if keys[i1][0] != keys[i2][0]:
                        g = np.min(np.linalg.norm(ang[keys[i1]][1][:, None, :] - ang[keys[i2]][1][None, :, :], axis=2)) - 2 * RW
                        min_gap["ring-ring"] = min(min_gap["ring-ring"], float(g))
            for k, (a, pts) in ang.items():
                for b in balls:
                    if zpiv[k] >= b["z"] - 1.0:
                        g = np.min(np.linalg.norm(pts - np.array([b["x"], 0, b["z"]]), axis=1)) - R - RW
                        min_gap["ball-ring"] = min(min_gap["ball-ring"], float(g))
        if record:
            frames.append(dict(s=float(s), up=up, balls=[(b["id"], b["x"], b["z"]) for b in balls],
                               rings={f"{k[0]}{k[1]}": (zpiv[k], ang[k][0]) for k in ang}))
    return problems, min_gap, frames, cm, cf, max_fold


def main():
    lane = Lane(31.0)
    cm = cradle(lane, "M")
    print(f"ring D {D} (centreline), wire {2 * RW}, pivot {XP} in front of the face; folds to {A_MAX:.1f} deg")
    print(f"ball in an M ring: centre {cm[0] - lane.xm:.2f} out from M's face, {cm[1]:.2f} above the ring")
    if "--scan" in sys.argv:
        for P in (30.0, 60.0):
            for W in (29.0, 30.0, 31.0, 32.0):
                for S in (P + 6, P + 10, P + 14, P + 18):
                    B = P / 2
                    pr, mg, _, _, _, mf = simulate(W, P, S, B, nk=3, steps=16)
                    print(f"P {P:.0f} W {W:.0f} S {S:.0f}: {'OK' if not pr else pr[0]}  gaps {mg}")
        return


if __name__ == "__main__":
    main()


def plate_window():
    """the face plate's window around one ring (pivot at z 0): every point of the ring's wire that comes within the
    plate's thickness (+ the wire) while it swings 0 .. A_MAX, as (y half-width, z bottom, z top) + 0.4 clearance.
    The bottom is the rest stop: the level ring's wire bottom."""
    ys, zs = [], []
    for a in np.linspace(0, A_MAX, 80):
        pts = ring_pts("M", 0.0, 0.0, a, n=240)
        near = pts[pts[:, 0] < PLATE + RW + 0.3]
        ys += list(np.abs(near[:, 1]) + RW)
        zs += list(near[:, 2] + RW)
    return max(ys) + 0.4, -RW, max(zs) + 0.4


def write_scad(W, P, S, B, frames, cm, cf, nk, path):
    """parameters + the simulated cycle for pawl-free animation in ring_lift.scad"""
    wy, wz0, wz1 = plate_window()
    keys = [f"M{k}" for k in range(nk)] + [f"F{k}" for k in range(nk)]
    lines = ["// written by ring_lift_geom.py: do not edit",
             f"W = {W}; P = {P}; S = {S}; B = {B}; NK = {nk};",
             f"R = {R}; RW = {RW}; D = {D}; XP = {XP}; T = {T}; STRIP_TOP = {STRIP_TOP}; SLOT_DEPTH = {SLOT_DEPTH};",
             f"A_MAX = {A_MAX:.3f}; PLATE = {PLATE};",
             f"CM = [{cm[0] - 10:.3f}, {cm[1]:.3f}]; CF = [{(10 + W) - cf[0]:.3f}, {cf[1]:.3f}];   // ball in a ring: x from that face, z above the ring",
             f"WIN = [{wy:.2f}, {wz0:.3f}, {wz1:.2f}];   // face plate window: y half-width, z bottom (rest stop), z top",
             f"NF = {len(frames)};",
             "FR_S = [" + ", ".join(f"{f['s']:.3f}" for f in frames) + "];",
             "// ring angles per frame, order " + " ".join(keys),
             "FR_A = [" + ",\n  ".join("[" + ", ".join(f"{f['rings'][k][1]:.1f}" for k in keys) + "]" for f in frames) + "];",
             "// balls per frame: [x from M's face, z]",
             "FR_B = [" + ",\n  ".join("[" + ", ".join(f"[{x - 10:.2f}, {z:.2f}]" for _, x, z in f['balls']) + "]"
                                       for f in frames) + "];"]
    Path(path).write_text("\n".join(lines) + "\n")
    return wy, wz0, wz1
