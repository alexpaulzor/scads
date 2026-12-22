#!/usr/bin/env python3
"""Magnet-pocket entry, the bottom of the lift only (Alex, 2026-12-22): knock3d's fixed nub + queue (2020, cut cap,
keepers), two FLOORLESS pockets on the rig (a back wall + a magnet modelled as a pull), and one M ring per lane: hinged on
M's side (+y), folding UP only, riding M's stroke from the link (s = -E tan(theta), E 192), so M is at the bottom of its
stroke at the +x end of the swing. Gravity + contact only; hinged rings feel the rig's pseudo-forces and M's slide.

One +x pass and back: the +x pocket should scoop the waiting ball, hold it to the +x end, where M's ring folds over it,
flops under it, and lifts it off the magnet on the way back.

    python3 marbles/clock/pocket_sim.py SWING [key=value ...]
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import knock3d as K3  # noqa: E402
import pickup2 as P2  # noqa: E402

R, T, G, M, K_C, DT = K3.R, K3.T, K3.G, K3.M, K3.K_C, K3.DT
DEF = dict(LANE=27.0, E_LINK=192.0, MAG_F=3.0, MAG_G0=1.5, MAG_RANGE=6.0, WALL_Z0=-6.0, WALL_Z1=12.0, WALL_W=16.0,
           RING_MID=16.6, RHO=10.0, RING_HY=15.0, LID=0.0, LID_X=20.0, WALL_TILT=0.0, MAG_R=8.0, MU=0.3, WALL_Y0=None, WALL_Y1=None, POCKET_DX=0.0, D_FLAT=0.0, E_WALL=0.4, E_BALL=0.5, T_END=1.4, DIRN=1.0)


def run(amp, **kw):
    p = dict(P2.P)
    p["FINGER"] = "NONE"
    c = dict(DEF, **kw)
    d = P2.derived(p)
    fixed, _ = K3.build(p, d)
    PL = p["PEND_L"]
    yq, zq = d["q"][0]                                         # the waiting ball's home (rig y, z)
    th_a = math.asin(amp / PL)
    w = d["w"]
    dirn = c["DIRN"]
    S = 2 * c["E_LINK"] * math.tan(th_a)
    damp = lambda ee: 2 * (-math.log(ee) / math.sqrt(math.pi ** 2 + math.log(ee) ** 2)) * math.sqrt(K_C * M)
    c_w, c_b = damp(c["E_WALL"]), damp(c["E_BALL"])
    # pockets: back wall on each pocket's trailing side (+x pocket: wall at its -x side), magnet in the wall
    walls, mags = [], []
    for sx in (-1, 1):
        xw = sx * (c["LANE"] + c["POCKET_DX"]) - sx * (R + T / 2)   # POCKET_DX < 0: the ball held nearer the centre
        # tilted WALL_TILT about y through the ball's centre height: its top leans over the pocket, so the push at
        # the equator points forward and a little down (no lid: the lift's ring comes straight up through the pocket)
        a_ = math.radians(sx * c["WALL_TILT"])
        hz = (c["WALL_Z1"] - c["WALL_Z0"]) / 2
        zc_ = (c["WALL_Z0"] + c["WALL_Z1"]) / 2
        Rm = np.array([[math.cos(a_), 0, math.sin(a_)], [0, 1, 0], [-math.sin(a_), 0, math.cos(a_)]])
        # its y span: centred on the ball (WALL_W), or WALL_Y0..WALL_Y1 relative to the ball's centre (the real lift:
        # -8.5..+0.8, between the next queued ball and M's ring sweep). The queue runs -y from the nub here, as there.
        wy0, wy1 = ((c["WALL_Y0"], c["WALL_Y1"]) if c["WALL_Y0"] is not None else (-c["WALL_W"] / 2, c["WALL_W"] / 2))
        walls.append(K3.Box((xw + math.sin(a_) * zc_, yq + (wy0 + wy1) / 2, zq + math.cos(a_) * zc_),
                            (T / 2, (wy1 - wy0) / 2, hz), Rm, name="pocket wall"))
        wyc = yq + ((c["WALL_Y0"] + c["WALL_Y1"]) / 2 if c["WALL_Y0"] is not None else 0.0)
        mags.append(np.array([xw + sx * T / 2, wyc, zq]))      # the wall's pocket-side face, mid-span
        if c["LID"]:                                           # a lid over the pocket, 1 over the ball's top
            walls.append(K3.Box((xw + sx * c["LID_X"] / 2, yq, zq + R + 1.0 + T / 2),
                                (c["LID_X"] / 2, c["WALL_W"] / 2, T / 2), name="pocket lid"))
    # M rings: hoop (radius RHO) hinged on its +y edge, level at psi = 0, folding up (its -y edge rises)
    rw = p["GATE_WIRE"] / 2
    m_r = 7.85e-6 * math.pi * rw ** 2 * 2 * math.pi * c["RHO"]
    I_r = m_r * c["RHO"] ** 2 * 1.5
    loc = np.array([[c["RHO"] * math.sin(b), -c["RHO"] * (1 - math.cos(b)), 0.0] for b in np.linspace(0, 2 * math.pi, 25)])
    # hinge RING_HY on the +y side of the held ball's centre (the lift: M's back wire ~15 from its cupped ball)
    rings = [dict(sx=sx, hy=yq + c["RING_HY"], psi=0.0, om=0.0) for sx in (-1, 1)]
    # D-ring: the hoop squeezed flat on its lane-inward (pocket wall) side, the flat D_FLAT from the hoop centre
    loc = np.array([[c["RHO"] * math.sin(b), -c["RHO"] * (1 - math.cos(b)), 0.0] for b in np.linspace(0, 2 * math.pi, 49)])
    for rg in rings:
        lc = loc.copy()
        if c["D_FLAT"] > 0:
            lc[:, 0] = -rg["sx"] * np.minimum(-rg["sx"] * lc[:, 0], c["D_FLAT"])
        rg["loc"] = lc
    K_S, FOLD = 1.0e7, math.radians(72.75)

    def ring_pts(rg, zh):
        cs, sn = math.cos(rg["psi"]), math.sin(rg["psi"])
        lc = rg["loc"]
        y = lc[:, 1] * cs + lc[:, 2] * sn
        z = -lc[:, 1] * sn + lc[:, 2] * cs
        return np.column_stack([rg["sx"] * c["LANE"] + lc[:, 0], rg["hy"] + y, zh + z])

    # balls: the real queue
    pos = np.array([[0.0, q[0], q[1] - PL] for q in d["q"][:3]])
    vel = np.zeros_like(pos)
    x0 = 70.0
    t0 = -math.asin(min(1.0, x0 / (PL - zq) / th_a)) / w
    t, hist, s_prev = t0, [], None
    zmid = zq + c["RING_MID"]
    while t < t0 + c["T_END"]:
        th = dirn * th_a * math.sin(w * t)
        om = dirn * th_a * w * math.cos(w * t)
        al = -dirn * th_a * w * w * math.sin(w * t)
        Ry = K3.rot("y", -math.degrees(th))
        s = -c["E_LINK"] * math.tan(th)
        sd = -c["E_LINK"] * om / math.cos(th) ** 2
        sdd = -c["E_LINK"] * (al / math.cos(th) ** 2 + 2 * om * om * math.tan(th) / math.cos(th) ** 2)
        zh = zmid + s
        F = np.zeros_like(pos)
        F[:, 2] -= M * G
        Q = [0.0, 0.0]
        pts = [ring_pts(rg, zh) for rg in rings]
        for i in range(len(pos)):
            pnt = pos[i]
            for b in fixed:
                q = b.closest(pnt)
                dv = pnt - q
                dist = np.linalg.norm(dv)
                if 1e-9 < dist < R + b.rad:
                    n = dv / dist
                    f = K_C * (R + b.rad - dist) - c_w * (vel[i] @ n)
                    if f > 0:
                        F[i] += f * n
            pr = Ry.T @ pnt + np.array([0, 0, PL])
            F0 = F[i].copy()
            for b in walls:
                q = b.closest(pr)
                dv = pr - q
                dist = np.linalg.norm(dv)
                if 1e-9 < dist < R:
                    n = Ry @ (dv / dist)
                    qw = Ry @ (q - np.array([0, 0, PL]))
                    vq = np.array([-om * qw[2], 0.0, om * qw[0]])
                    vr = vel[i] - vq
                    f = K_C * (R - dist) - c_w * (vr @ n)
                    if f > 0:
                        F[i] += f * n
                        vt = vr - (vr @ n) * n                  # Coulomb friction at the wall (regularized)
                        sp = np.linalg.norm(vt)
                        F[i] -= c["MU"] * f * vt / max(sp, 5.0)
            Fw = F[i] - F0
            for k_, mg in enumerate(mags):                     # the magnet: a flat patch (radius MAG_R) behind the
                sxm = -1 if k_ == 0 else 1                     # wall face, pulling the ball NORMAL to the face
                gap = (pr[0] - mg[0]) * sxm - R
                rho = math.hypot(pr[1] - mg[1], pr[2] - mg[2])
                if -2.0 < gap < c["MAG_RANGE"]:
                    fall = 1.0 if rho < c["MAG_R"] else math.exp(-(rho - c["MAG_R"]) / 3.0)
                    fm = c["MAG_F"] * M * G / (1 + max(gap, 0.0) / c["MAG_G0"]) ** 2 * fall
                    F[i] += Ry @ np.array([-sxm * fm, 0.0, 0.0])
            Fm = F[i] - F0 - Fw
            if i == 0 and c.get("DEBUG") and abs((t - t0) - c["DEBUG"]) < DT / 2:
                print("DEBUG t", round(t - t0, 4), "ball rig", np.round(pr, 2), "vel world", np.round(vel[0], 1),
                      "F fixed+grav", np.round(F0, 1), "walls", np.round(Fw, 1), "magnet", np.round(Fm, 1),
                      "theta", round(math.degrees(th), 2))
            for k, rg in enumerate(rings):
                P_ = pts[k]
                for a_, b_ in zip(P_[:-1], P_[1:]):
                    ab = b_ - a_
                    tt = np.clip((pr - a_) @ ab / (ab @ ab), 0.0, 1.0)
                    q = a_ + tt * ab
                    dv = pr - q
                    dist = np.linalg.norm(dv)
                    if 1e-9 < dist < R + rw:
                        nr = dv / dist
                        rel = q - np.array([rg["sx"] * c["LANE"], rg["hy"], zh])
                        # psi is MINUS the right-hand angle about x (psi > 0 lifts the hoop's -y edge)
                        v_r = np.array([0.0, rg["om"] * rel[2], -rg["om"] * rel[1]]) + np.array([0, 0, sd])
                        n = Ry @ nr
                        qw = Ry @ (q - np.array([0, 0, PL]))
                        vq = np.array([-om * qw[2], 0.0, om * qw[0]]) + Ry @ v_r
                        f = K_C * (R + rw - dist) - c_w * ((vel[i] - vq) @ n)
                        if f > 0:
                            F[i] += f * n
                            fr = -f * nr
                            Q[k] -= rel[1] * fr[2] - rel[2] * fr[1]
            for j in range(i + 1, len(pos)):
                dv = pos[i] - pos[j]
                dist = np.linalg.norm(dv)
                if dist < 2 * R:
                    n = dv / dist
                    f = K_C * (2 * R - dist) - c_b * ((vel[i] - vel[j]) @ n)
                    if f > 0:
                        F[i] += f * n
                        F[j] -= f * n
        if c.get("DEBUG") and i == 0 and abs((t - t0) - c["DEBUG"]) < DT / 2:
            pass
        vel += F / M * DT
        pos += vel * DT
        g_r = Ry.T @ np.array([0.0, 0.0, -G])
        for k, rg in enumerate(rings):
            cmr = np.array([rg["sx"] * c["LANE"], rg["hy"] - c["RHO"] * math.cos(rg["psi"]),
                            zh + c["RHO"] * math.sin(rg["psi"])])
            r_ = cmr - np.array([0.0, 0.0, PL])
            wv, av = np.array([0.0, -om, 0.0]), np.array([0.0, -al, 0.0])
            ge = g_r - (np.cross(av, r_) + np.cross(wv, np.cross(wv, r_))) - np.array([0, 0, sdd])
            rel = cmr - np.array([rg["sx"] * c["LANE"], rg["hy"], zh])
            q_ = Q[k] - m_r * (rel[1] * ge[2] - rel[2] * ge[1]) - 2e-4 * rg["om"]
            if rg["psi"] < 0:
                q_ += -K_S * rg["psi"] - 2 * math.sqrt(K_S * I_r) * 0.5 * rg["om"]
            if rg["psi"] > FOLD:
                q_ += -K_S * (rg["psi"] - FOLD) - math.sqrt(K_S * I_r) * rg["om"]
            rg["om"] += q_ / I_r * DT
            rg["psi"] += rg["om"] * DT
        t += DT
        if not hist or t - hist[-1][0] > 0.005:
            hist.append((t, pos.copy(), th, s, [math.degrees(rg["psi"]) for rg in rings]))
    # outcome: ball 0 in the rig frame
    rows = []
    for (tt, ps, th, s, ang) in hist:
        b = K3.rot("y", -math.degrees(th)).T @ ps[0] + np.array([0, 0, PL])
        rows.append((tt - t0, b, s, ang))
    lifted = max(r[1][2] - zq for r in rows)
    grabbed = next((r[0] for r in rows if abs(r[1][0] - c["LANE"]) < 4 and r[0] > 0.02), None)
    return dict(S=S, rows=rows, lifted=lifted, grabbed=grabbed, next=pos[1] - np.array([0, yq, zq - PL]),
                end=rows[-1][1] - np.array([0, yq, zq]))


if __name__ == "__main__":
    amp = float(sys.argv[1])
    kw = {k: float(v) for k, v in (a.split("=") for a in sys.argv[2:])}
    r = run(amp, **kw)
    print(f"swing {amp:g} (stroke {r['S']:.0f}): ball 0 in the +x pocket at {r['grabbed']} s; highest over home "
          f"{r['lifted']:+.1f}; end rel. home {np.round(r['end'], 1)}; next ball rel. home {np.round(r['next'], 1)}")
    for tt, b, s, ang in r["rows"][::12]:
        print(f"  t {tt:5.3f}  M s {s:+6.1f}  ball rig {np.round(b, 1)}  rings {np.round(ang, 0)}")
