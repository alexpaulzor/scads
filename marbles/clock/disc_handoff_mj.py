#!/usr/bin/env python3
"""MuJoCo hand-off test for the two-disc bench (disc_bench.py). Units m/kg/s.
Discs A (centre z 0, turns +y) and B (z 0.2, turns -y), coplanar, kinematic (qvel set each step). The magnets are
point pulls on the ball F = F0 * (d0/d)^4 toward a point DEPTH behind the face (d0 = ball r + DEPTH, so F0 = pull
with the ball sitting right over it). That law is a GUESS: HDD magnets aren't point sources and strength isn't known,
so F0 is swept. Stripper = a 3-ply block 1 mm off the face, top edge from P1 to P2 (mm, in-plane x,z).
Drive: one-way clutch, so the disc turns 1/8 rev during a 1 s swing (sine speed) and stands still for the next 1 s.
env: F0 (N), PHASE (deg, B's magnets lead), P1, P2 ("x,z"), SWAY (in-plane accel, g units, at the pendulum period),
NB (balls), T (s), MU."""
import os, sys, math
import numpy as np, mujoco

MM = 1e-3
R_B = 19.05 / 2 * MM
M_B = 7850 * 4 / 3 * math.pi * R_B ** 3
T_D = 3 * 2.63 * MM
FACE = T_D / 2
RM, NMAG, DEPTH = float(os.environ.get("RM", 85)) * MM, 8, 5.1 * MM
F0 = float(os.environ.get("F0", 3))
PHASE = math.radians(float(os.environ.get("PHASE", 0)))
P1 = [float(v) * MM for v in os.environ.get("P1", "4,62").split(",")]
P2 = [float(v) * MM for v in os.environ.get("P2", "43,117").split(",")]
SWAY = float(os.environ.get("SWAY", 0))
NB = int(os.environ.get("NB", 4))
TEND = float(os.environ.get("T", 2 * NB + 8))
DBG = int(os.environ.get("DBG", 0)); DBGDT = float(os.environ.get("DBGDT", 0.25))
ROLL = float(os.environ.get("ROLL", 0.0003))
MU = float(os.environ.get("MU", 0.4))
STEP = 2 * math.pi / NMAG
SWING = 1.0

def xml():
    dx, dz = P2[0] - P1[0], P2[1] - P1[1]
    L, a = math.hypot(dx, dz), math.atan2(dz, dx)
    n = (-math.sin(a), math.cos(a))
    hy, hp = T_D / 2, 5 * MM
    c = ((P1[0] + P2[0]) / 2 - hp * n[0], FACE + 1 * MM + hy, (P1[1] + P2[1]) / 2 - hp * n[1])
    balls = "".join(f'<body name="b{i}" pos="{0.3 + 0.05 * i} 0.05 -0.3"><freejoint/>'
                    f'<geom type="sphere" size="{R_B}" mass="{M_B}" contype="3" conaffinity="3" condim="6" friction="{MU} 0.005 {ROLL}"/></body>'
                    for i in range(NB))
    disc = lambda nm, z: (f'<body name="{nm}" pos="0 0 {z}"><joint name="j{nm}" type="hinge" axis="0 1 0" armature="10" damping="0"/>'
                          f'<geom type="cylinder" fromto="0 {-T_D / 2} 0 0 {T_D / 2} 0" size="{0.1025}" mass="0.15" contype="1" conaffinity="0" friction="{MU} 0.005 0.0001"/></body>')
    return f'''<mujoco><default><geom solref="0.004 1"/></default><option timestep="0.0004" gravity="0 0 -9.81" integrator="implicitfast" cone="elliptic"/>
<worldbody>{disc("A", 0)}{disc("B", 0.2)}
<geom name="strip" type="box" size="{L / 2} {hy} {hp}" pos="{c[0]} {c[1]} {c[2]}" euler="0 {-math.degrees(a)} 0" contype="1" conaffinity="0" friction="0.3 0.005 0.0001"/>
{balls}</worldbody></mujoco>'''

def run(verbose=True):
    m = mujoco.MjModel.from_xml_string(xml()); d = mujoco.MjData(m)
    ja, jb = m.joint("jA").qposadr[0], m.joint("jB").qposadr[0]
    va, vb = m.joint("jA").dofadr[0], m.joint("jB").dofadr[0]
    # magnet local angles (in the disc's xz plane, angle from +x toward +z); B offset by PHASE
    ang = np.arange(NMAG) * STEP
    def mags(theta_a, theta_b):
        # rotation about +y by theta: (x,z) -> (x cos + z sin, -x sin + z cos); a point at angle phi goes to phi - theta
        pa = np.stack([RM * np.cos(ang - theta_a), np.zeros(NMAG), RM * np.sin(ang - theta_a)], 1)
        pb = np.stack([RM * np.cos(ang + PHASE - theta_b + math.pi / 8 * 0), np.zeros(NMAG), 0.2 + RM * np.sin(ang + PHASE - theta_b)], 1)
        p = np.concatenate([pa, pb]); p[:, 1] = FACE - DEPTH
        return p
    # start: A's magnets at 90 deg (top) + k*45; B's at 270 deg (bottom): ang - theta_b = -90 for k=0 -> theta_b = 90 deg
    d.qpos[ja] = 0.0; d.qpos[jb] = -math.pi / 2 * 0 + math.pi / 2 * 0
    # A: ang[2]=90 at top. B: need a magnet at 270: ang[6]=270, fine with theta_b=0. Gear coupling: theta_b = -theta_a.
    bq = [m.jnt_qposadr[m.body_jntadr[m.body(f"b{i}").id]] for i in range(NB)]
    bv = [m.jnt_dofadr[m.body_jntadr[m.body(f"b{i}").id]] for i in range(NB)]
    bid = [m.body(f"b{i}").id for i in range(NB)]
    # load balls on A's magnets on the -x side: angles 180 (k=4) and 225 (k=5), 270 (k=6)... A turns so that
    # angle decreases (phi - theta), so a ball at 180 goes up to 90 (top) after 2 steps. Load k=4,5,6,7 (180..315)
    load = [4, 5, 6, 7, 0][:NB]
    p0 = mags(0, 0)
    for i, k in enumerate(load):
        d.qpos[bq[i]:bq[i] + 3] = [p0[k, 0], FACE + R_B + 0.0002, p0[k, 2] - 0.002]
        d.qpos[bq[i] + 3:bq[i] + 7] = [1, 0, 0, 0]
    state = ["onA"] * NB; t_done = [None] * NB; maxF = 0.0
    wpk = STEP * math.pi / 2 / SWING   # peak omega so one swing = one magnet step
    nstep = int(TEND / m.opt.timestep)
    for s in range(nstep):
        t = d.time
        ph = (t % (2 * SWING))
        w = wpk * math.sin(math.pi * ph / SWING) if ph < SWING and t > 1.0 else 0.0   # 1 s settle first
        d.qvel[va] = w; d.qvel[vb] = -w
        d.qpos[jb] = -d.qpos[ja]
        if SWAY:
            m.opt.gravity[0] = 9.81 * SWAY * math.sin(2 * math.pi * t / (2 * SWING))
        p = mags(d.qpos[ja], d.qpos[jb])
        d.xfrc_applied[:] = 0
        for i in range(NB):
            if state[i] in ("done", "lost"):
                continue
            c = d.xpos[bid[i]]
            v = p - c; dist = np.linalg.norm(v, axis=1)
            f = (F0 * ((R_B + DEPTH) / np.maximum(dist, R_B + DEPTH)) ** 4)[:, None] * v / dist[:, None]
            d.xfrc_applied[bid[i], :3] = f.sum(0)
            if c[2] < -0.15 or c[1] > 0.05:
                state[i] = "lost"; t_done[i] = t
            elif c[2] > 0.27:
                state[i] = "done"; t_done[i] = t        # past B's top-ish on the far side = delivered to the next disc's spot
            if state[i] in ("done", "lost"):
                d.qpos[bq[i]:bq[i] + 3] = [0.5 + 0.05 * i, 0.3, -0.5]; d.qvel[bv[i]:bv[i] + 6] = 0
        if DBG and s % int(DBGDT / m.opt.timestep) == 0:
            print(f"t {t:5.2f} thA {math.degrees(d.qpos[ja]):6.1f} " + " ".join(f"{state[i][:4]}({d.xpos[bid[i]][0]*1e3:5.0f},{d.xpos[bid[i]][1]*1e3:4.0f},{d.xpos[bid[i]][2]*1e3:5.0f})" for i in range(NB)))
        mujoco.mj_step(m, d)
        # stripper load
        for k in range(d.ncon):
            con = d.contact[k]
            if m.geom(con.geom1).name == "strip" or m.geom(con.geom2).name == "strip":
                fr = np.zeros(6); mujoco.mj_contactForce(m, d, k, fr); maxF = max(maxF, abs(fr[0]))
    # balls on B: where?
    res = []
    for i in range(NB):
        c = d.xpos[bid[i]]
        if state[i] == "onA":
            # classify by nearest disc centre
            state[i] = "onB?" if np.hypot(c[0], c[2] - 0.2) < np.hypot(c[0], c[2]) else "onA"
        res.append(state[i])
    if verbose:
        print(f"F0 {F0} PHASE {math.degrees(PHASE):.0f} P1 {P1} P2 {P2} SWAY {SWAY}: {res} strip max {maxF:.2f} N")
    return res, maxF

if __name__ == "__main__":
    run()
