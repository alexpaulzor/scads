#!/usr/bin/env python3
"""Onboard hopper at the bottom of disc A (Alex 2026-12-25), MuJoCo, m. Frame as disc_shelf_mj.
A slab hopper on A's inner face: a cover plate COVER from the face (one ball layer, so balls can't stack outward);
a floor sloping SLOPE deg down toward the 2020 (x 12) from x 12 to X_R; a left wall at x 12; a right lip LIP high.
A's magnets sweep the bottom moving +x and carry balls up the far side. Counts balls carried past z 0 and whether two
ride one magnet. Ball-to-ball magnetism (balls chaining) is NOT modelled.
env: F0 NBALL COVER SLOPE LIP X_R ZF (floor height at x 12 relative to A's track bottom, mm) T"""
import os, math
import numpy as np, mujoco
E = lambda k, v: float(os.environ.get(k, v))
MM = 1e-3
R_B = 19.05 / 2 * MM; M_B = 7850 * 4 / 3 * math.pi * R_B ** 3
T_D = 3 * 2.63 * MM; RM = 85 * MM; DEPTH = 5.1 * MM; NMAG = 8
F0, NBALL, COVER = E("F0", 4), int(E("NBALL", 6)), E("COVER", 20.5) * MM
SLOPE, LIP, X_R, ZF = math.radians(E("SLOPE", 12)), E("LIP", 10) * MM, E("X_R", 80) * MM, E("ZF", -12) * MM
TEND = E("T", 40); XR = 30 * MM; FACE = -20 * MM
STEP = 2 * math.pi / NMAG

def xml():
    fr = 'friction="0.4 0.005 0.0003"'
    yc, hy = FACE + COVER / 2, COVER / 2
    x0, x1 = 12 * MM, X_R
    L = (x1 - x0) / math.cos(SLOPE); zf0 = -RM + ZF                           # floor top at x0
    fc = ((x0 + x1) / 2, zf0 + (x1 - x0) / 2 * math.tan(SLOPE))
    zt = fc[1] + 0.03
    floor_ = f'<geom type="box" size="{L / 2} {hy} 0.002" pos="{fc[0] + 0.002 * math.sin(SLOPE)} {yc} {fc[1] - 0.002 * math.cos(SLOPE)}" euler="0 {-math.degrees(SLOPE)} 0" {fr}/>'
    zr = zf0 + (x1 - x0) * math.tan(SLOPE)
    walls = (f'<geom type="box" size="0.002 {hy} 0.05" pos="{x0 - 0.002} {yc} {zf0 + 0.05}" {fr}/>'
             f'<geom type="box" size="0.002 {hy} {LIP / 2}" pos="{x1 + 0.002} {yc} {zr + LIP / 2}" {fr}/>'
             f'<geom name="cover" type="box" size="0.07 0.0015 0.06" pos="{XR + 0.02} {FACE + COVER + 0.0015} {zf0 + 0.05}" {fr}/>')
    balls = "".join(f'<body name="b{i}" pos="{x0 + R_B + 0.0005 + (i % 3) * (2 * R_B + 0.001)} {FACE + R_B + 0.0007} {zf0 + R_B + 0.004 + (i // 3) * 2 * R_B + 0.002 * (i % 3)}">'
                    f'<freejoint/><geom type="sphere" size="{R_B}" mass="{M_B}" condim="6" contype="3" conaffinity="3" {fr}/></body>' for i in range(NBALL))
    disc = (f'<body name="A" pos="{XR} {FACE - T_D / 2} 0"><joint name="jA" type="hinge" axis="0 1 0" armature="10"/>'
            f'<geom type="cylinder" fromto="0 {-T_D / 2} 0 0 {T_D / 2} 0" size="0.119" mass="0.2" contype="1" conaffinity="0" {fr}/></body>')
    return f'''<mujoco><default><geom solref="0.004 1" contype="1" conaffinity="0"/></default>
<option timestep="0.0004" integrator="implicitfast" cone="elliptic"/><worldbody>{floor_}{walls}{disc}{balls}</worldbody></mujoco>'''

def run():
    m = mujoco.MjModel.from_xml_string(xml()); d = mujoco.MjData(m)
    ja, va = m.joint("jA").qposadr[0], m.joint("jA").dofadr[0]
    bid = [m.body(f"b{i}").id for i in range(NBALL)]
    bq = [m.jnt_qposadr[m.body_jntadr[b]] for b in bid]; bv = [m.jnt_dofadr[m.body_jntadr[b]] for b in bid]
    ang = -math.pi / 2 - 0.6 + np.arange(NMAG) * STEP
    picked, events = [], []
    wpk = STEP * math.pi / 2
    for s in range(int(TEND / m.opt.timestep)):
        t = d.time; ph = t % 2.0
        d.qvel[va] = -wpk * math.sin(math.pi * ph) if ph < 1.0 and t > 1.5 else 0.0
        q = d.qpos[ja]
        p = np.stack([XR + RM * np.cos(ang - q), np.full(NMAG, FACE - DEPTH), RM * np.sin(ang - q)], 1)
        d.xfrc_applied[:] = 0
        for i, b in enumerate(bid):
            if i in picked:
                continue
            c = d.xpos[b]; v = p - c; dist = np.linalg.norm(v, axis=1)
            f = (F0 * ((R_B + DEPTH) / np.maximum(dist, R_B + DEPTH)) ** 4)[:, None] * v / dist[:, None]
            d.xfrc_applied[b, :3] = f.sum(0)
            if c[2] > 0.0 and c[0] > XR:
                k = int(np.argmin(dist)); picked.append(i); events.append((round(t, 2), k))
                d.qpos[bq[i]:bq[i] + 3] = [0.5 + 0.05 * i, 0.3, -0.5]; d.qvel[bv[i]:bv[i] + 6] = 0
            elif c[2] < -0.3:
                picked.append(i); events.append((round(t, 2), "LOST"))
        mujoco.mj_step(m, d)
    left = [i for i in range(NBALL) if i not in picked]
    mags = [e[1] for e in events if e[1] != "LOST"]
    dbl = len(mags) - len(set(mags))
    lost = sum(1 for e in events if e[1] == "LOST")
    print(f"F0 {F0} N{NBALL} slope {math.degrees(SLOPE):.0f} lip {LIP*1e3:.0f} ZF {ZF*1e3:.0f} cover {COVER*1e3:.1f}: "
          f"carried {len(mags)} (doubles {dbl}, lost {lost}, left {len(left)}) events {events}")

if __name__ == "__main__":
    run()
