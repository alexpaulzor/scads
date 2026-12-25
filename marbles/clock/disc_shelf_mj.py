#!/usr/bin/env python3
"""MuJoCo test of Alex's shelf hand-off (2026-12-24). Units m. x across, y along the rods, z up.
2020 (pendulum F) at x -10..10, y -10..10. Rods at x 30 (SK8 on the 2020's +x face), along y. Disc A (lower, z 0)
has its inner face at y -GAP/2; disc B (upper, z H) has its inner face at y +GAP/2; the 2020 sits between them.
Balls ride the inner faces on magnets at RM. A ball on A rides up the far (+x) side, over the top, comes back toward
the 2020 and hits its +x face (centre at x 19.5): the 2020 strips it. It drops onto a shelf bolted to that face,
tilted SHELF_TILT toward B, rolls across to B's face, and B's magnet (PHASE deg behind) carries it on. Both discs
turn the same way (one belt loop). H puts B's pickup point on A's strip point. Magnet force law as in
disc_handoff_mj.py (a guess, F0 swept). Drive: 1/8 rev per 1 s swing (sine), still for the next 1 s.
env: F0 PHASE GAP RM SHELF_TILT SHELF_D SHELF_DROP NB T DBG"""
import os, math
import numpy as np, mujoco

MM = 1e-3
E = lambda k, v: float(os.environ.get(k, v))
R_B = 19.05 / 2 * MM
M_B = 7850 * 4 / 3 * math.pi * R_B ** 3
T_D = 3 * 2.63 * MM
RM, NMAG, DEPTH = E("RM", 85) * MM, 8, 5.1 * MM
F0, PHASE, GAP = E("F0", 4), math.radians(E("PHASE", 22.5)), E("GAP", 40) * MM
TILT, SH_D, SH_DROP = math.radians(E("SHELF_TILT", 5)), E("SHELF_D", 14) * MM, E("SHELF_DROP", 1) * MM
SWX, SWY, SWPH = E("SWAY_X", 0), E("SWAY_Y", 0), math.radians(E("SWAY_PH", 0))
NB, DBG, MU, ROLL = int(E("NB", 3)), int(E("DBG", 0)), 0.4, 0.0003
XR = 30 * MM; XS = 10 * MM + R_B             # rod axis; ball centre when it touches the 2020
DX = XR - XS
H = 2 * math.sqrt(RM ** 2 - DX ** 2)          # disc pitch up the stack
ZS = H / 2                                    # strip / pickup height
ANG_UP = math.pi - math.asin(H / 2 / RM)      # A's strip point, angle from A's centre (about 97 deg)
STEP = 2 * math.pi / NMAG
TEND = E("T", 4 * NB + 14)
FACEA, FACEB = -GAP / 2, GAP / 2

def xml():
    fr = f'friction="{MU} 0.005 {ROLL}"'
    disc = lambda nm, z, yc: (f'<body name="{nm}" pos="{XR} {yc} {z}"><joint name="j{nm}" type="hinge" axis="0 1 0" armature="10"/>'
                              f'<geom type="cylinder" fromto="0 {-T_D / 2} 0 0 {T_D / 2} 0" size="0.1025" mass="0.15" contype="1" conaffinity="0" {fr}/></body>')
    # shelf: plate under the strip point, x 10..10+SH_D, y across the gap less 0.5 each side, top at ZS - R_B - drop, tilted down toward +y
    hs = (SH_D / 2, GAP / 2 - 0.5 * MM, 2 * MM)
    sc = (10 * MM + SH_D / 2, 0, ZS - R_B - SH_DROP - hs[2])
    balls = "".join(f'<body name="b{i}" pos="{0.3 + 0.05 * i} 0.2 -0.3"><freejoint/><geom type="sphere" size="{R_B}" mass="{M_B}" '
                    f'contype="3" conaffinity="3" condim="6" {fr}/></body>' for i in range(NB))
    return f'''<mujoco><default><geom solref="0.004 1"/></default>
<option timestep="0.0004" gravity="0 0 -9.81" integrator="implicitfast" cone="elliptic"/><worldbody>
<geom name="beam" type="box" size="0.01 0.01 0.5" pos="0 0 0.1" contype="1" conaffinity="0" {fr}/>
<geom name="shelf" type="box" size="{hs[0]} {hs[1]} {hs[2]}" pos="{sc[0]} {sc[1]} {sc[2]}" euler="{-math.degrees(TILT)} 0 0" contype="1" conaffinity="0" {fr}/>
{disc("A", 0, FACEA - T_D / 2)}{disc("B", H, FACEB + T_D / 2)}{balls}</worldbody></mujoco>'''

def run():
    m = mujoco.MjModel.from_xml_string(xml()); d = mujoco.MjData(m)
    ja, jb = (m.joint(n).qposadr[0] for n in ("jA", "jB")); va, vb = (m.joint(n).dofadr[0] for n in ("jA", "jB"))
    bid = [m.body(f"b{i}").id for i in range(NB)]
    bq = [m.jnt_qposadr[m.body_jntadr[b]] for b in bid]; bv = [m.jnt_dofadr[m.body_jntadr[b]] for b in bid]
    # A's magnets: one sits on the strip point after a whole number of steps; B's lag by PHASE (B's pickup = angle -ANG_UP)
    angA = ANG_UP + np.arange(NMAG) * STEP
    angB = -ANG_UP - PHASE + np.arange(NMAG) * STEP
    def mags():
        # hinge about +y: a point at angle phi goes to phi - q. Turning so the angle rises -> q falls
        ta, tb = d.qpos[ja], d.qpos[jb]
        pa = np.stack([XR + RM * np.cos(angA - ta), np.full(NMAG, FACEA - DEPTH), RM * np.sin(angA - ta)], 1)
        pb = np.stack([XR + RM * np.cos(angB - tb), np.full(NMAG, FACEB + DEPTH), H + RM * np.sin(angB - tb)], 1)
        return np.concatenate([pa, pb])
    # load balls on A's magnets that are k steps upstream of the strip point (k = 2.. so they ride the far side first)
    p0 = mags()
    PAIR = int(E("PAIR", 0))     # 1: balls ride in pairs (hopper doubles): ball 2j on magnet, 2j+1 trailing 19.5 mm behind on the track
    for i in range(NB):
        k = (-((i // 2 if PAIR else i) + 2)) % NMAG
        a = angA[k] - (0.0195 / RM if PAIR and i % 2 else 0.0)
        d.qpos[bq[i]:bq[i] + 3] = [XR + RM * math.cos(a), FACEA + R_B + 0.0002, RM * math.sin(a)]; d.qpos[bq[i] + 3:bq[i] + 7] = [1, 0, 0, 0]
    state = ["onA"] * NB; peak = {"beam": 0.0, "shelf": 0.0}
    wpk = STEP * math.pi / 2 * E("ADV", 1.0)   # ADV: advance per stroke as a fraction of one magnet step (swing size)
    for s in range(int(TEND / m.opt.timestep)):
        t = d.time; ph = t % 2.0
        w = -wpk * math.sin(math.pi * ph) if ph < 1.0 and t > 1.0 else 0.0
        d.qvel[va] = d.qvel[vb] = w
        if SWX or SWY:   # pendulum frame: lateral effective gravity, period 2 s (1 m pendulum), in g
            sw = math.sin(math.pi * t + SWPH)
            m.opt.gravity[0] = 9.81 * SWX * sw; m.opt.gravity[1] = 9.81 * SWY * sw
        p = mags(); d.xfrc_applied[:] = 0
        for i in range(NB):
            if state[i] in ("done", "lost"):
                continue
            c = d.xpos[bid[i]]; v = p - c; dist = np.linalg.norm(v, axis=1)
            f = (F0 * ((R_B + DEPTH) / np.maximum(dist, R_B + DEPTH)) ** 4)[:, None] * v / dist[:, None]
            d.xfrc_applied[bid[i], :3] = f.sum(0)
            if c[2] < -0.15:
                state[i] = "lost"
            elif c[2] > H + 0.04 and c[0] > XR + 0.04:
                state[i] = "done"
            elif c[1] > 0 and state[i] == "onA":
                state[i] = "crossed"
            if state[i] in ("done", "lost"):
                d.qpos[bq[i]:bq[i] + 3] = [0.5 + 0.05 * i, 0.3, -0.5]; d.qvel[bv[i]:bv[i] + 6] = 0
                if DBG: print(f"  t {t:.2f} ball {i} {state[i]} at ({c[0]*1e3:.0f},{c[1]*1e3:.0f},{c[2]*1e3:.0f})")
        if DBG and s % int(0.25 / m.opt.timestep) == 0:
            print(f"t {t:5.2f} " + " ".join(f"{state[i][:4]}({d.xpos[bid[i]][0]*1e3:4.0f},{d.xpos[bid[i]][1]*1e3:4.0f},{d.xpos[bid[i]][2]*1e3:4.0f})" for i in range(NB)))
        mujoco.mj_step(m, d)
        for k in range(d.ncon):
            con = d.contact[k]; n1, n2 = m.geom(con.geom1).name, m.geom(con.geom2).name
            for nm in ("beam", "shelf"):
                if nm in (n1, n2):
                    fr = np.zeros(6); mujoco.mj_contactForce(m, d, k, fr); peak[nm] = max(peak[nm], abs(fr[0]))
    print(f"sway x{SWX} y{SWY} ph{math.degrees(SWPH):.0f} F0 {F0} PHASE {math.degrees(PHASE):.1f} GAP {GAP*1e3:.0f} RM {RM*1e3:.0f} tilt {math.degrees(TILT):.0f} shelfD {SH_D*1e3:.0f}"
          f" H {H*1e3:.1f}: {state} peak beam {peak['beam']:.2f} N shelf {peak['shelf']:.2f} N")
    return state

if __name__ == "__main__":
    run()
