#!/usr/bin/env python3
"""Grab + return pass of the magnet-on-M feeder (m_magnet_parts.py layout), penalty-contact sim in the WORLD frame.
Balls: the waiting ball + QN queued balls on the two rails (sloped SLOPE deg down toward the stop), the stop post.
Rig: theta(t) = th0 sin(w t), M slid by s = -E tan(theta). M's face (rig y 30, x +-48, z >= MEXT_Z0 + s) is a wall with
friction; each lane's magnet pulls a ball toward its pole point (behind M's 2 plies, rig (x_lane, POLE_Y, z_ball + s))
with F = MAG_F * weight * (r0 / r)^4 (r0 = the distance when the ball touches the face square on the pole).
Runs from theta 3 deg (out pass) to theta 3 deg (back pass).

    python3 marbles/clock/m_magnet_sim.py SWING [MAG_F=20] [key=val ...]"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_parts as MP  # noqa: E402

R, E, PIV = MP.R, MP.E, MP.PIV
G, M, K_C, DT = 9810.0, 0.028, 2.0e5, 1e-5
DEF = dict(MAG_F=20.0, POLE_Y=30 + 2 * 2.63 + 1.0, MU=0.3, MU_RAIL=0.0, E_BALL=0.5, E_WALL=0.4, SLOPE=3.0, QN=3,
           RAIL_R=1.3, W=2 * math.pi / 2.05, T0_DEG=3.0,
           TIPPER=0.0, T_REL=0.15, PAWL_T=2.63, PAWL_FMAX=3.0)


def run(swing, **kw):
    c = dict(DEF, **{k: v for k, v in kw.items() if k in DEF})
    p = dict(MP.C, **{k: kw[k] for k in ("H_GAP", "Y_GAP", "STOP_DY") if k in kw})
    d = MP.derived(p)
    Q = d["Q"]
    sl = math.tan(math.radians(c["SLOPE"]))
    damp = lambda e: 2 * (-math.log(e) / math.sqrt(math.pi ** 2 + math.log(e) ** 2)) * math.sqrt(K_C * M)
    cb, cw = damp(c["E_BALL"]), damp(c["E_WALL"])
    # rails: top edge lines (capsules), sloping up going -y (away from the stop)
    rail_top = lambda y: d["RAIL_TOP"] + (Q[1] - y) * sl - c["RAIL_R"]
    y_lo, y_hi = Q[1] - 150.0, Q[1] + 2.0
    rails = [(Q[0] + dx) for dx in (-p["RAIL_DX"], p["RAIL_DX"])]
    stop = (Q[0] - 3, Q[0] + 3, Q[1] + p["STOP_DY"], Q[1] + p["STOP_DY"] + 2.63, d["RAIL_TOP"] - 30, d["STOP_TOP"])
    n = 1 + int(c["QN"])
    # balls settled on the rails: waiting ball at Q, the rest behind it
    pos = np.array([[Q[0], Q[1] - 2 * R * k, 0.0] for k in range(n)])
    for k in range(n):
        y = pos[k, 1]
        pos[k, 2] = rail_top(y) + c["RAIL_R"] + math.sqrt((R + 0) ** 2 - p["RAIL_DX"] ** 2) - c["RAIL_R"] + 0.0
    if c["TIPPER"]:                                        # the queue rests on the pawl, not on the tip ball
        for k in range(1, n):
            pos[k, 1] = Q[1] - R - 0.3 - c["PAWL_T"] - R - 0.05 - 2 * R * (k - 1)
    pos[:, 2] = [d["RAIL_TOP"] + (Q[1] - y) * sl + math.sqrt(R * R - p["RAIL_DX"] ** 2) for y in pos[:, 1]]
    vel = np.zeros_like(pos)
    th0 = math.asin(swing / 1050.0)
    w = c["W"]
    t_a = math.asin(math.radians(c["T0_DEG"]) / th0) / w
    t, t_end = t_a, math.pi / w - t_a
    lanes = (27.0, -27.0)
    zb = d["Z_BALL"]
    r0 = c["POLE_Y"] - d["Y_CARRY"]
    hist = []
    k_out = 0
    events = {}
    # tipper: a pawl across the rails just behind the tip ball (y_g); closed while a ball sits on the tip,
    # opens T_REL after the tip empties, closes again when a ball arrives on the tip
    y_g = Q[1] - R - 0.3
    gate = {"closed": bool(c["TIPPER"]), "empty_since": None, "log": []}
    while t < t_end:
        th = th0 * math.sin(w * t)
        thd = th0 * w * math.cos(w * t)
        s = -E * math.tan(th)
        sd = -E * thd / math.cos(th) ** 2
        cs, sn = math.cos(th), math.sin(th)
        F = np.zeros_like(pos)
        F[:, 2] -= M * G
        # rig frame coordinates of the balls
        xr = cs * pos[:, 0] - sn * (PIV - pos[:, 2])
        zr = PIV - (sn * pos[:, 0] + cs * (PIV - pos[:, 2]))
        for i in range(n):
            # M's face (world y = rig y = 30): wall on the -y side of the plies, where the plies are
            if abs(xr[i]) < 48 and zr[i] > p["MEXT_Z0"] + s - R:
                pen = pos[i, 1] + R - 30.0
                if pen > 0:
                    vface = np.array([thd * (PIV - pos[i, 2]) - sd * sn, 0.0, thd * pos[i, 0] + sd * cs])
                    vr = vel[i] - vface
                    f = K_C * pen + cw * vr[1]
                    if f > 0:
                        F[i, 1] -= f
                        vt = vr.copy(); vt[1] = 0.0
                        sp = np.linalg.norm(vt)
                        F[i] -= c["MU"] * f * vt / max(sp, 5.0)
            # magnets
            for xl in lanes:
                pr = np.array([xl, c["POLE_Y"], zb[xl] + s])
                pw = np.array([sn * (PIV - pr[2]) + cs * pr[0], pr[1], PIV - (cs * (PIV - pr[2]) - sn * pr[0])])
                dv = pw - pos[i]
                r = np.linalg.norm(dv)
                if r < 4 * r0:
                    F[i] += c["MAG_F"] * M * G * (r0 / max(r, r0 * 0.9)) ** 4 * dv / r
            # rails (capsules along y)
            for xrl in rails:
                A = np.array([xrl, Q[1], rail_top(Q[1])])
                u = np.array([0.0, 1.0, -sl]) / math.sqrt(1 + sl * sl)       # down the slope toward the stop
                tt = min(max((pos[i] - A) @ u, (y_lo - Q[1]) * u[1] / u[1] ** 2 * u[1]), (y_hi - Q[1]))
                q = A + tt * u
                dv = pos[i] - q
                dist = np.linalg.norm(dv)
                if dist < R + c["RAIL_R"]:
                    nn = dv / dist
                    f = K_C * (R + c["RAIL_R"] - dist) - cw * (vel[i] @ nn)
                    if f > 0:
                        F[i] += f * nn
                        vt = vel[i] - (vel[i] @ nn) * nn
                        F[i] -= c["MU_RAIL"] * f * vt / max(np.linalg.norm(vt), 5.0)
            # stop post (box)
            lo, hi = np.array(stop[0::2]), np.array(stop[1::2])
            qn = np.minimum(np.maximum(pos[i], lo), hi)
            dv = pos[i] - qn
            dist = np.linalg.norm(dv)
            if 1e-9 < dist < R:
                nn = dv / dist
                f = K_C * (R - dist) - cw * (vel[i] @ nn)
                if f > 0:
                    F[i] += f * nn
            for j in range(i + 1, n):
                dv = pos[i] - pos[j]
                dist = np.linalg.norm(dv)
                if dist < 2 * R:
                    nn = dv / dist
                    f = K_C * (2 * R - dist) - cb * ((vel[i] - vel[j]) @ nn)
                    if f > 0:
                        F[i] += f * nn; F[j] -= f * nn
        if c["TIPPER"]:
            on_tip = [i for i in range(n) if abs(pos[i, 0] - Q[0]) < 6 and abs(pos[i, 1] - Q[1]) < 6 and abs(pos[i, 2] - Q[2]) < 6]
            if on_tip:
                if not gate["closed"]:                     # the pawl rises into the V behind the tip ball
                    gate["closed"] = True; gate["log"].append((round(math.degrees(th), 1), "close"))
                gate["empty_since"] = None
            else:
                if gate["empty_since"] is None:
                    gate["empty_since"] = t
                if gate["closed"] and t - gate["empty_since"] > c["T_REL"]:
                    gate["closed"] = False; gate["log"].append((round(math.degrees(th), 1), "open"))
            if gate["closed"]:
                for i in range(n):
                    if abs(pos[i, 0] - Q[0]) < 12 and pos[i, 1] < y_g:
                        pen = pos[i, 1] + R - (y_g - c["PAWL_T"])
                        if pen > 0 and pos[i, 2] < Q[2] + 6:
                            f = min(K_C * pen + cw * vel[i, 1], c["PAWL_FMAX"] * M * G)   # a rising pawl: limited push
                            if f > 0:
                                F[i, 1] -= f
        vel += F / M * DT
        pos += vel * DT
        t += DT
        k_out += 1
        if k_out % 100 == 0:
            xr_ = cs * pos[:, 0] - sn * (PIV - pos[:, 2]); zr_ = PIV - (sn * pos[:, 0] + cs * (PIV - pos[:, 2]))
            for i in range(n):
                for xl in lanes:
                    if (i, xl) not in events and abs(xr_[i] - xl) < 6 and abs(zr_[i] - (zb[xl] + s)) < 8 and pos[i, 1] > d["Y_CARRY"] - 3:
                        events[(i, xl)] = (math.degrees(th), "out" if thd > 0 else "back")
                if (i, "fall") not in events and pos[i, 2] < d["RAIL_TOP"] - 25:
                    events[(i, "fall")] = (math.degrees(th), "out" if thd > 0 else "back")
        if k_out % 500 == 0:
            hist.append((t, math.degrees(th), s, pos.copy()))
    # outcome per ball: on a magnet (rig coords near a pole), on the rails, or gone
    th = th0 * math.sin(w * t); s = -E * math.tan(th); cs, sn = math.cos(th), math.sin(th)
    res = []
    for i in range(n):
        xr = cs * pos[i, 0] - sn * (PIV - pos[i, 2]); zr = PIV - (sn * pos[i, 0] + cs * (PIV - pos[i, 2]))
        where = "gone"
        for xl in lanes:
            if abs(xr - xl) < 6 and abs(zr - (zb[xl] + s)) < 8 and pos[i, 1] > d["Y_CARRY"] - 3:
                where = f"magnet {xl:+.0f}"
        if where == "gone" and abs(pos[i, 0] - Q[0]) < 8 and pos[i, 1] > y_lo and pos[i, 2] > d["RAIL_TOP"] - 5:
            where = f"rails (y {pos[i, 1] - Q[1]:+.0f} from the stop spot)"
        res.append(where)
    return dict(res=res, hist=hist, events=events, gate=gate["log"])


if __name__ == "__main__":
    sw = float(sys.argv[1])
    kw = {k: float(v) for k, v in (a.split("=") for a in sys.argv[2:])}
    r = run(sw, **kw)
    print(f"swing {sw:g} {kw}: " + "; ".join(f"ball {i}: {w}" for i, w in enumerate(r["res"])))
    if r["gate"]:
        print("   pawl:", r["gate"])
    for (i, k), (th, ps) in sorted(r["events"].items(), key=lambda kv: kv[1][0] if kv[1][1] == "out" else 99 - kv[1][0]):
        print(f"   ball {i} {'grabbed by ' + format(k, '+.0f') if k != 'fall' else 'FELL'} at theta {th:+.1f} ({ps} pass)")
