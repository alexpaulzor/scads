#!/usr/bin/env python3
"""Dynamic simulation of pickup2's knock (a slice in x-z through the nub's ball, y = NUB_Y): the ball waits on the
fixed nub; the rig's finger (on the real pendulum: theta(t) = theta_a sin(w t)) sweeps through, hits it; the ball hops
the nub's side lip (or not) and either lands in the cup ahead of the finger, or doesn't. Penalty contacts (spring +
damper set from a restitution e), gravity, no friction, no spin (a ball can't roll in this model: it slides).

Bodies (rig ones move with the pendulum, exactly, via pickup.to_world):
  fixed : nub floor (top at nub_floor), side lips (rectangles LIP high, T thick, at x = +-chute_in)
  rig   : finger (rect, x +-T/2, z fin_z0..fin_z1), lower jaw (rect, x +-T/2, below wall_top), each cup's floor (segment
          at the nub's y) and outer end wall (rect at x = +-CUP_LEN)

    python3 marbles/clock/knock_sim.py            # sweep: swing x restitution x LIP -> where the ball ends up
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup2 as P2  # noqa: E402

G = 9810.0                    # mm/s^2
M = 0.028                     # kg (19.05 steel ball)
K_C = 2.0e5                   # N/m contact stiffness (= kg/s^2); in mm units below
DT = 5e-6


def rects(p, d):
    """rig parts as (x0, x1, z0, z1) rectangles in rig coords; fixed parts in world coords (rig vertical)"""
    T = P2.T
    zf = d["floor"](p["LANE_X"], p["NUB_Y"])                 # cup floor at the valley (slice); the floor varies in x:
    rig = [(-T / 2, T / 2, d["fin_z0"], d["fin_z1"]),        # finger
           (-T / 2, T / 2, zf - 3, d["wall_top"])]          # lower jaw (both cups' inner wall)
    for s in (-1, 1):
        rig.append((s * p["CUP_LEN"], s * (p["CUP_LEN"] + T), zf - 3, d["wall_top"]) if s > 0 else
                   (s * (p["CUP_LEN"] + T), s * p["CUP_LEN"], zf - 3, d["wall_top"]))
    floors = []                                              # cup floors along x (the valley profile at this y)
    for s in (-1, 1):
        xs = np.linspace(T / 2, p["CUP_LEN"], 30) * s
        floors.append([(x, d["floor"](x, p["NUB_Y"])) for x in xs])
    PL = p["PEND_L"]
    ci, h = d["chute_in"], p["LIP"]
    fixed = [(-ci - T, ci + T, d["nub_floor"] - T - PL, d["nub_floor"] - PL)]     # nub floor (flat)
    hole = p.get("NUB_HOLE", 0.0)
    if hole > 0:                                                                    # a round hole the ball sits in
        fixed = [(-ci - T, -hole / 2, d["nub_floor"] - T - PL, d["nub_floor"] - PL),
                 (hole / 2, ci + T, d["nub_floor"] - T - PL, d["nub_floor"] - PL)]
    v = 0.0 if hole > 0 else math.tan(math.radians(p.get("NUB_V", 0.0)))
    if v > 0:                                                                       # a shallow V across x instead
        fixed = []
        fsegs = [((-ci - T, d["nub_floor"] + (ci + T) * v - PL), (0.0, d["nub_floor"] - PL)),
                 ((0.0, d["nub_floor"] - PL), (ci + T, d["nub_floor"] + (ci + T) * v - PL))]
        p["_fsegs"] = fsegs
    if h > 0:
        fixed += [(-ci - T, -ci, d["nub_floor"] - PL, d["nub_floor"] + h - PL),
                  (ci, ci + T, d["nub_floor"] - PL, d["nub_floor"] + h - PL)]
    return rig, floors, fixed


def closest_rect(px, pz, r):
    x0, x1, z0, z1 = r
    return min(max(px, x0), x1), min(max(pz, z0), z1)


def closest_seg(px, pz, a, b):
    ax, az = a
    bx, bz = b
    vx, vz = bx - ax, bz - az
    t = max(0.0, min(1.0, ((px - ax) * vx + (pz - az) * vz) / (vx * vx + vz * vz)))
    return ax + t * vx, az + t * vz


def run(p, d, amp, e, t_end=0.6, record=False, e_finger=None):
    R = P2.R
    th_a = math.asin(amp / p["PEND_L"])
    w = d["w"]
    rig, floors, fixed = rects(p, d)
    k = K_C                                                   # N/m = kg/s^2; with mm and s: force in kg*mm/s^2 -> scale
    kk = k                                                    # (kg/s^2) acts on mm penetration -> kg*mm/s^2
    lne = math.log(max(e, 1e-3))
    zeta = -lne / math.sqrt(math.pi ** 2 + lne ** 2)
    c = 2 * zeta * math.sqrt(kk * M)
    ef = e if e_finger is None else e_finger                  # a padded finger (felt) is deader than the cups
    lnf = math.log(max(ef, 1e-3))
    c_f = 2 * (-lnf / math.sqrt(math.pi ** 2 + lnf ** 2)) * math.sqrt(kk * M)
    # start: finger 30 mm before the ball (rig going +x), at the time it is there
    t0 = -math.asin(min(1.0, 30.0 / (p["PEND_L"] - d["c"]) / th_a)) / w
    bx, bz = 0.0, d["c"] - p["PEND_L"]
    rig_peak = 0.0
    vx = vz = 0.0
    t = t0
    peak, hit_v = bz, None
    path = []
    while t < t0 + t_end:
        th = th_a * math.sin(w * t)
        om = th_a * w * math.cos(w * t)
        cs, sn = math.cos(th), math.sin(th)
        fx, fz = 0.0, -M * G
        # ball in rig coords (inverse rotation about the pivot), for rig contacts
        rx = bx * cs + bz * sn
        rz = -bx * sn + bz * cs + p["PEND_L"]

        def contact(qx, qz, vqx, vqz, nx_w, nz_w, dist, cc=None):
            nonlocal fx, fz
            pen = R - dist
            if pen <= 0:
                return
            vn = (vx - vqx) * nx_w + (vz - vqz) * nz_w
            f = kk * pen - (c if cc is None else cc) * vn
            if f > 0:
                fx += f * nx_w
                fz += f * nz_w
        # rig rectangles and floors (closest point in rig coords -> world; its velocity = om x r)
        cands = [closest_rect(rx, rz, r) for r in rig]
        for pts in floors:
            for a_, b_ in zip(pts[:-1], pts[1:]):
                cands.append(closest_seg(rx, rz, a_, b_))
        for ic, (qx_r, qz_r) in enumerate(cands):
            dx, dz = rx - qx_r, rz - qz_r
            dist = math.hypot(dx, dz)
            if dist >= R or dist < 1e-9:
                continue
            nxr, nzr = dx / dist, dz / dist
            nx_w, nz_w = nxr * cs - nzr * sn, nxr * sn + nzr * cs           # rotate back to world
            qzz = qz_r - p["PEND_L"]
            qx_w, qz_w = qx_r * cs - qzz * sn, qx_r * sn + qzz * cs
            vqx, vqz = -om * qz_w, om * qx_w                                 # omega (about y, + = bottom to +x)
            contact(qx_w, qz_w, vqx, vqz, nx_w, nz_w, dist, c_f if ic == 0 else None)
            if hit_v is None and abs(qx_r) < 2 and qz_r > d["fin_z0"] - 0.1:
                hit_v = -om * qz_w
        for a_, b_ in p.get("_fsegs", []):
            qx, qz = closest_seg(bx, bz, a_, b_)
            dx, dz = bx - qx, bz - qz
            dist = math.hypot(dx, dz)
            if 1e-9 < dist < R:
                contact(qx, qz, 0.0, 0.0, dx / dist, dz / dist, dist)
        for r in fixed:
            qx, qz = closest_rect(bx, bz, r)
            dx, dz = bx - qx, bz - qz
            dist = math.hypot(dx, dz)
            if dist >= R or dist < 1e-9:
                continue
            contact(qx, qz, 0.0, 0.0, dx / dist, dz / dist, dist)
        vx += fx / M * DT
        vz += fz / M * DT
        bx += vx * DT
        bz += vz * DT
        peak = max(peak, bz)
        rig_peak = max(rig_peak, (-bx * sn + bz * cs + p["PEND_L"]) - d["c"])
        t += DT
        if record and int(round((t - t0) / DT)) % 400 == 0:
            path.append((t - t0, bx, bz, rx, rz, th))
    th = th_a * math.sin(w * t)
    cs, sn = math.cos(th), math.sin(th)
    rx = bx * cs + bz * sn
    rz = -bx * sn + bz * cs + p["PEND_L"]
    inside = (P2.T / 2 < abs(rx) < p["CUP_LEN"]) and rz < d["wall_top"] + R and rz > d["floor"](rx, p["NUB_Y"]) - 1
    where = ("+x cup" if rx > 0 else "-x cup") if inside else ("on the nub" if abs(bx) < 15 and abs(bz - (d["c"] - p["PEND_L"])) < 3 else "LOST")
    return dict(amp=amp, e=e, where=where, rise=rig_peak, hit_v=hit_v, rig_x=rx, rig_z=rz,
                path=path)


def sweep(lips=(0.0, 1.0, 2.0, 3.0), es=(0.3, 0.6), amps=None, vees=(0.0,)):
    """rise = the ball's highest point over its rest height, measured in the RIG's frame (over the cups)"""
    rows = []
    for lip, vee in [(a, b) for a in lips for b in vees]:
        p = dict(P2.P, LIP=lip, NUB_V=vee)
        d = P2.derived(p)
        for amp in amps or (p["SWING_MIN"], p["SWING_NOM"], p["SWING_MAX"]):
            for e in es:
                r = run(p, d, amp, e)
                rows.append((lip, amp, e, r["where"], r["rise"], (r["hit_v"] or 0) / 1000, r["rig_x"], r["rig_z"] - d["wall_top"]))
                print(f"LIP {lip:3.1f} V {vee:3.1f}  swing +-{amp:3.0f}  e {e:.1f}: {r['where']:10s} rise {r['rise']:5.1f} mm  "
                      f"finger {(r['hit_v'] or 0) / 1000:4.2f} m/s  ends at rig x {r['rig_x']:6.1f}, "
                      f"{r['rig_z'] - d['wall_top']:6.1f} vs wall top", flush=True)
    return rows


if __name__ == "__main__":
    sweep()
