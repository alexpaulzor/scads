#!/usr/bin/env python3
"""MuJoCo cross-check of the magnet-on-M grab (same scene as m_magnet_sim.py): real rolling contact, the rig and M
driven kinematically (qpos/qvel set every step on a heavy hinge + slide), balls free, rails as sloped capsules, stop
post, tipper pawl on a driven slide, magnets as forces (MAG_F * weight * (r0/r)^4 toward each pole).

    python3 marbles/clock/m_magnet_mj.py SWING [MAG_F=40] [TIPPER=1 T_REL=0.1] [MU=0.3]"""
import math
import sys
from pathlib import Path

import mujoco
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_parts as MP  # noqa: E402

MM = 1e-3
R, E, PIV = MP.R, MP.E, MP.PIV
DEF = dict(MAG_F=40.0, POLE_Y=30 + 2 * 2.63 + 1.0, MU=0.3, SLOPE=3.0, QN=3, TIPPER=0.0, T_REL=0.1, PAWL_T=2.63,
           W=2 * math.pi / 2.05, T0_DEG=3.0, DT=1e-4, SOCKET=0.0, TORS=1e-4, ROLL=1e-5,
           FLAT_LEN=0.0, FLAT_SLOPE=0.0, LIP_LEN=0.0, LIP_SLOPE=0.0,
           ROCK_BACK=11.0, ROCK_FRONT=3.0, PIV_DY=-2.5, PIV_DZ=5.0, TILT=22.0, CW_FRAC=0.5, CW_ARM=8.0, SETTLE=0.4, ROCK_MU=-1.0, THA=7.7, THB=12.0, PAWL_V=1000.0, PAWL_TOP=-2.0)


def build(c, d):
    Q = d["Q"]
    sl = math.tan(math.radians(c["SLOPE"]))
    p = MP.C
    f = lambda *v: " ".join(f"{x * MM:.6g}" for x in v)
    rails = ""
    rocker = ""
    if c["TIPPER"] == 2:
        # the ROCKER: two plate edges (capsules) at x +-RAIL_DX from y Q-ROCK_BACK to Q+ROCK_FRONT, pivot at
        # (Q + PIV_DY, PIV_DZ under the level pan). Loaded (tilted TILT front-down) its edges pass under the tip ball at
        # RAIL_TOP (so the ball sits where the sims put it); unloaded it is level at h_u and the fixed rails meet it.
        tl = math.radians(c["TILT"])
        y_p = Q[1] + c["PIV_DY"]
        # loaded edge line through (Q, RAIL_TOP) sloping down toward +y; its distance from the pivot = PIV_DZ
        z_p = d["RAIL_TOP"] - 1.3 + (Q[1] - y_p) * math.tan(tl) - c["PIV_DZ"] / math.cos(tl)
        h_u = z_p + c["PIV_DZ"] + 1.3                       # level pan top when unloaded
        rel = lambda y, z: f(0, y - y_p, z - z_p)
        ball_t = 0.028 * 9.81 * (Q[1] - y_p) * MM
        cw_m = c["CW_FRAC"] * ball_t / (9.81 * c["CW_ARM"] * MM)
        rmu = f' friction="{c["ROCK_MU"]} {c["TORS"]} {c["ROLL"]}" priority="1"' if c["ROCK_MU"] >= 0 else ""
        rocker = (f'<body name="rocker" pos="{f(Q[0], y_p, z_p)}"><joint name="rock" type="hinge" axis="1 0 0" limited="true" '
                  f'range="{-c["TILT"]} 0" damping="0.00002"/>'
                  + "".join(f'<geom type="capsule" size="{1.3 * MM}" fromto="{f(dx, -c["ROCK_BACK"] - c["PIV_DY"], c["PIV_DZ"], dx, c["ROCK_FRONT"] - c["PIV_DY"], c["PIV_DZ"])}" mass="0.0003" rgba=".8 .5 .2 1"{rmu}/>'
                            for dx in (-p["RAIL_DX"], p["RAIL_DX"]))
                  + f'<geom type="sphere" size="{2 * MM}" pos="{f(0, -c["CW_ARM"], -2)}" mass="{cw_m:.6g}" contype="0" conaffinity="0" rgba=".2 .2 .2 1"/>'
                  + '</body>')
        d["_h_u"], d["_rock"] = h_u, (y_p, z_p)
    # profile of the rails' top along y (toward the stop at Q): the 3 deg slope, then a pan of FLAT_LEN at FLAT_SLOPE
    # ending at the tip (Q), then a lip of LIP_LEN rising at LIP_SLOPE past the tip
    yb = Q[1] - c["FLAT_LEN"]
    pan = math.tan(math.radians(c["FLAT_SLOPE"]))
    zt = d["RAIL_TOP"]                                     # rail top under the tip ball (unchanged)
    zb_ = zt + c["FLAT_LEN"] * pan
    y0 = Q[1] - 400
    lip = math.tan(math.radians(c["LIP_SLOPE"]))
    pts = [(y0, zb_ + (yb - y0) * sl), (yb, zb_), (Q[1], zt)]
    if c["LIP_LEN"] > 0:
        pts.append((Q[1] + c["LIP_LEN"], zt + c["LIP_LEN"] * lip))
    else:
        pts.append((Q[1] + 2, zt))
    if c["TIPPER"] == 2:                                   # fixed rails end at the rocker's back end, level with it
        ye = Q[1] - c["ROCK_BACK"] - 0.6
        pts = [(y0, d["_h_u"] + (ye - y0) * sl), (ye, d["_h_u"])]
    for dx in (-p["RAIL_DX"], p["RAIL_DX"]):
        for (ya, za), (yb2, zb2) in zip(pts[:-1], pts[1:]):
            if yb2 - ya < 1e-6:
                continue
            rails += (f'<geom type="capsule" size="{1.3 * MM}" fromto="{f(Q[0] + dx, ya, za - 1.3, Q[0] + dx, yb2, zb2 - 1.3)}" '
                      f'rgba=".7 .7 .7 1"/>\n')
    rail_z = lambda y: float(np.interp(y, [q[0] for q in pts], [q[1] for q in pts]))
    st = (Q[0], Q[1] + p["STOP_DY"] + 1.315, (d["STOP_TOP"] + d["RAIL_TOP"] - 30) / 2)
    sth = (3, 1.315, (d["STOP_TOP"] - d["RAIL_TOP"] + 30) / 2)
    y_g = Q[1] - R - 0.3
    pawl = rocker if c["TIPPER"] == 2 else (f'<body name="pawl" pos="{f(Q[0], y_g - c["PAWL_T"] / 2, Q[2] + c["PAWL_TOP"])}"><joint name="pawl_z" type="slide" axis="0 0 1"/>'
            f'<geom type="box" size="{f(8, c["PAWL_T"] / 2, 6 + max(c["PAWL_TOP"] + 2, 0) / 2)}" pos="0 0 {-(6 + max(c["PAWL_TOP"] + 2, 0) / 2) * MM}" mass="50" rgba=".6 .3 .2 1"/></body>') if c["TIPPER"] in (1, 3, 4) else ""
    # rig: hinge about y at the pivot; M slides along the rig's z. Geoms in rig coordinates relative to the pivot.
    mz0 = p["MEXT_Z0"] - PIV
    # M's plies as boxes; with SOCKET > 0 the inner ply has a square hole (side 2*SOCKET) at each pole, so the ball
    # nests in it (the outer ply behind stays whole)
    z0r, z1r = p["MEXT_Z0"], 200.0
    if c["SOCKET"] > 0:
        a = c["SOCKET"]
        holes = sorted((xl, d["Z_BALL"][xl]) for xl in (-27.0, 27.0))
        rects = []
        xs = [-48.0] + [v for xl, _ in holes for v in (xl - a, xl + a)] + [48.0]
        for i in range(len(xs) - 1):
            x0, x1 = xs[i], xs[i + 1]
            hole = [(xl, zb) for xl, zb in holes if abs((x0 + x1) / 2 - xl) < a]
            if hole:
                zb = hole[0][1]
                rects += [(x0, x1, z0r, zb - a), (x0, x1, zb + a, z1r)]
            else:
                rects.append((x0, x1, z0r, z1r))
        m_face = "".join(f'<geom type="box" size="{f((x1 - x0) / 2, 1.315, (zz1 - zz0) / 2)}" '
                         f'pos="{f((x0 + x1) / 2, 30 + 1.315, (zz0 + zz1) / 2 - PIV)}" rgba=".9 .85 .5 .5"/>'
                         for x0, x1, zz0, zz1 in rects)
        m_face += (f'<geom type="box" size="{f(48, 1.315, (z1r - z0r) / 2)}" pos="{f(0, 30 + 2.63 + 1.315, (z0r + z1r) / 2 - PIV)}" '
                   f'rgba=".9 .85 .5 .5"/>')
    else:
        m_face = (f'<geom type="box" size="{f(48, 2.63, (200 - p["MEXT_Z0"]) / 2)}" pos="{f(0, 30 + 2.63, (mz0 + 200 - PIV) / 2)}" '
                  f'rgba=".9 .85 .5 .5"/>')
    balls = ""
    n = 1 + int(c["QN"])
    for k in range(n):
        y = Q[1] - 2 * R * k
        if c["TIPPER"] in (1, 3, 4) and k >= 1:
            y = Q[1] - R - 0.3 - c["PAWL_T"] - R - 0.05 - 2 * R * (k - 1)
        if c["TIPPER"] == 2 and k >= 1:
            y = Q[1] - c["ROCK_BACK"] - R - 2.0 - 2 * R * (k - 1)
        z = rail_z(y) + math.sqrt(R * R - p["RAIL_DX"] ** 2) + 0.05
        balls += (f'<body name="b{k}" pos="{f(Q[0], y, z)}"><freejoint/>'
                  f'<geom type="sphere" size="{R * MM}" mass="0.028" rgba=".3 .5 .8 1"/></body>\n')
    xml = f"""<mujoco><option timestep="{c['DT']}" gravity="0 0 -9.81" cone="elliptic" impratio="10"/>
<default><geom friction="{c['MU']} {c['TORS']} {c['ROLL']}" condim="6" solref="0.002 1" solimp="0.95 0.99 0.0005"/></default>
<worldbody>
{rails}<geom type="box" size="{f(*sth)}" pos="{f(*st)}" rgba=".55 .3 .2 1"/>
{pawl}
<body name="rig" pos="{f(0, 0, PIV)}"><joint name="th" type="hinge" axis="0 1 0"/><inertial pos="0 0 0" mass="1000" diaginertia="100 100 100"/>
  <body name="M"><joint name="s" type="slide" axis="0 0 1"/><inertial pos="0 0 0" mass="1000" diaginertia="100 100 100"/>{m_face}</body>
</body>
{balls}</worldbody></mujoco>"""
    return xml


def run(swing, **kw):
    c = dict(DEF, **{k: v for k, v in kw.items() if k in DEF})
    d = MP.derived()
    Q = d["Q"]
    m = mujoco.MjModel.from_xml_string(build(c, d))
    dt = mujoco.MjData(m)
    jth, js = m.joint("th").qposadr[0], m.joint("s").qposadr[0]
    vth, vs = m.joint("th").dofadr[0], m.joint("s").dofadr[0]
    bid = [m.body(f"b{k}").id for k in range(1 + int(c["QN"]))]
    th0 = math.asin(swing / 1050.0); w = c["W"]
    t_a = math.asin(math.radians(c["T0_DEG"]) / th0) / w
    t, t_end = t_a, math.pi / w - t_a
    r0 = c["POLE_Y"] - d["Y_CARRY"]
    lanes = (27.0, -27.0)
    gate = {"closed": c["TIPPER"] in (1, 3, 4), "since": None, "log": []}
    pz = m.joint("pawl_z").qposadr[0] if c["TIPPER"] in (1, 3, 4) else None
    pv = m.joint("pawl_z").dofadr[0] if c["TIPPER"] in (1, 3, 4) else None
    if c["TIPPER"] == 4:                                   # the cam's real pawl motion (m_gate.py)
        import m_gate as MG
        gk = {k: kw[k] for k in ("THA", "THB", "RAMP_UP", "RAMP_DN", "STROKE", "LEVER_A", "LEVER_B", "H_REST") if k in kw}
        g_ = dict(MG.G, **gk, PAWL_TOP=c["PAWL_TOP"])
        tab_t, tab_h = MG.pawl_table(g_)
        full = g_["STROKE"] * g_["LEVER_A"] / g_["LEVER_B"]
    rk = m.joint("rock").qposadr[0] if c["TIPPER"] == 2 else None
    rock_log = []
    if rk is not None:
        dt.qpos[rk] = -math.radians(c["TILT"])
    # settle: the rig parked far away while the queue and the rocker come to rest
    dt.qpos[jth] = 0.4; dt.qpos[js] = -E * math.tan(-0.4) * MM
    for _ in range(int(c["SETTLE"] / c["DT"])):
        dt.qvel[vth] = 0; dt.qvel[vs] = 0; dt.qpos[jth] = 0.4
        mujoco.mj_step(m, dt)
    settled = [dt.xpos[b] / MM - Q for b in bid]
    pawl_h = 0.0
    events = {}
    hist = []
    k = 0
    while t < t_end:
        th = th0 * math.sin(w * t); thd = th0 * w * math.cos(w * t)
        s = -E * math.tan(th); sd = -E * thd / math.cos(th) ** 2
        # MuJoCo hinge about +y: positive angle turns +x toward -z; the lift's theta turns the bottom toward +x -> -th
        dt.qpos[jth] = -th; dt.qvel[vth] = -thd
        dt.qpos[js] = s * MM; dt.qvel[vs] = sd * MM
        cs, sn = math.cos(th), math.sin(th)
        dt.xfrc_applied[:] = 0
        P = np.array([dt.xpos[b] / MM for b in bid])
        for i, b in enumerate(bid):
            for xl in lanes:
                zr = d["Z_BALL"][xl] + s
                pw = np.array([sn * (PIV - zr) + cs * xl, c["POLE_Y"], PIV - (cs * (PIV - zr) - sn * xl)])
                dv = pw - P[i]; r = np.linalg.norm(dv)
                if r < 4 * r0:
                    dt.xfrc_applied[b, :3] += c["MAG_F"] * 0.028 * 9.81 * (r0 / max(r, 0.9 * r0)) ** 4 * dv / r
        if c["TIPPER"] == 4:
            hgt = float(np.interp(abs(math.degrees(th)), tab_t, tab_h)) if th > 0 else 0.0
            h2 = float(np.interp(abs(math.degrees(th0 * math.sin(w * (t + c["DT"])))), tab_t, tab_h))
            dt.qpos[pz] = (hgt - full) * MM; dt.qvel[pv] = (h2 - hgt) / c["DT"] * MM
            pawl_h = hgt - full
        if c["TIPPER"] == 3:
            want = c["THA"] <= math.degrees(th) <= c["THB"]
            if want != gate["closed"]:
                gate["closed"] = want; gate["log"].append((round(math.degrees(th), 1), "close" if want else "open"))
            target = 0.0 if gate["closed"] else -(c["PAWL_TOP"] + 12.0)
            vel = max(min((target - pawl_h) / 0.002, c["PAWL_V"]), -c["PAWL_V"])
            pawl_h += vel * c["DT"]
            dt.qpos[pz] = pawl_h * MM; dt.qvel[pv] = vel * MM
        if c["TIPPER"] == 1:
            on_tip = [i for i in range(len(bid)) if np.linalg.norm(P[i] - Q) < 6]
            if on_tip:
                if not gate["closed"]:
                    gate["closed"] = True; gate["log"].append((round(math.degrees(th), 1), "close"))
                gate["since"] = None
            else:
                gate["since"] = gate["since"] if gate["since"] is not None else t
                if gate["closed"] and t - gate["since"] > c["T_REL"]:
                    gate["closed"] = False; gate["log"].append((round(math.degrees(th), 1), "open"))
            target = 0.0 if gate["closed"] else -10.0
            vel = max(min((target - pawl_h) / 0.01, 400.0), -400.0)        # pawl moves <= 0.4 m/s
            pawl_h += vel * c["DT"]
            dt.qpos[pz] = pawl_h * MM; dt.qvel[pv] = vel * MM
        mujoco.mj_step(m, dt)
        t += c["DT"]; k += 1
        if k % 20 == 0:
            P = np.array([dt.xpos[b] / MM for b in bid])
            xr = cs * P[:, 0] - sn * (PIV - P[:, 2]); zr_ = PIV - (sn * P[:, 0] + cs * (PIV - P[:, 2]))
            for i in range(len(bid)):
                for xl in lanes:
                    if (i, xl) not in events and abs(xr[i] - xl) < 6 and abs(zr_[i] - (d["Z_BALL"][xl] + s)) < 8 and P[i, 1] > d["Y_CARRY"] - 3:
                        events[(i, xl)] = (math.degrees(th), "out" if thd > 0 else "back")
                if (i, "fall") not in events and P[i, 2] < d["RAIL_TOP"] - 25:
                    events[(i, "fall")] = (math.degrees(th), "out" if thd > 0 else "back")
        if rk is not None and k % 20 == 0:
            rock_log.append((round(math.degrees(th), 1), round(math.degrees(dt.qpos[rk]), 1)))
        if k % 100 == 0:
            hist.append((t, math.degrees(th), s, np.array([dt.xpos[b] / MM for b in bid])))
    th = th0 * math.sin(w * t); s = -E * math.tan(th); cs, sn = math.cos(th), math.sin(th)
    res = []
    for i, b in enumerate(bid):
        p_ = dt.xpos[b] / MM
        xr = cs * p_[0] - sn * (PIV - p_[2]); zr_ = PIV - (sn * p_[0] + cs * (PIV - p_[2]))
        wh = "gone"
        for xl in lanes:
            if abs(xr - xl) < 6 and abs(zr_ - (d["Z_BALL"][xl] + s)) < 8 and p_[1] > d["Y_CARRY"] - 3:
                wh = f"magnet {xl:+.0f}"
        if wh == "gone" and abs(p_[0] - Q[0]) < 8 and p_[2] > d["RAIL_TOP"] - 5:
            wh = f"rails (y {p_[1] - Q[1]:+.0f} from the stop spot)"
        res.append(wh)
    return dict(res=res, events=events, gate=gate["log"], hist=hist, settled=settled, rock=rock_log)


if __name__ == "__main__":
    sw = float(sys.argv[1])
    kw = {k: float(v) for k, v in (a.split("=") for a in sys.argv[2:])}
    r = run(sw, **kw)
    print(f"MJ swing {sw:g} {kw}: " + "; ".join(f"ball {i}: {w}" for i, w in enumerate(r["res"])))
    if r["gate"]:
        print("   pawl:", r["gate"])
    print("   settled (rel. the tip spot):", [tuple(round(float(v), 1) for v in p) for p in r["settled"]])
    if r["rock"]:
        rl = r["rock"]; ch = [rl[0]] + [b for a, b in zip(rl, rl[1:]) if abs(b[1] - a[1]) > 3]
        print("   rocker angle (theta, deg):", ch[:12])
    for (i, k), (th, ps) in sorted(r["events"].items(), key=lambda kv: kv[1][0] if kv[1][1] == "out" else 99 - kv[1][0]):
        print(f"   ball {i} {'grabbed by ' + format(k, '+.0f') if k != 'fall' else 'FELL'} at theta {th:+.1f} ({ps} pass)")
