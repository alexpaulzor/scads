#!/usr/bin/env python3
"""MuJoCo check of Alex's LEVER lift (2026-12-25). Units m. x across, y along the rods, z up.
F (pendulum 2020) at x -10..10, y -10..10. Pivots at x 30 (SK8s on F's +x face, same slot). Lever A (y- side, pivot
z 0) and lever B (y+ side, pivot z PITCH) swing in antiphase, prescribed: theta = 180 +- A0*cos(pi t) (deg, from +x).
Each lever carries a holder face (lever_magnet.py) at y = -+CUPF with a 12 cup (modelled as a 12x12 square hole:
the ball rests on 4 edges 6 out, 7.4 off the face, like the round cup) at radius R. Magnet = point pull F0*(d0/d)^4
just behind the face.
The ball rides A up the -x side. At the top the magnet passes F (in its own plane), F keeps the ball, and it drops
DROP into the shelf below. The shelf floor slopes TILT toward B (y+); B is at the bottom of its swing, with its cup
right there.
env: F0 R A0 DROP TILT LIP SHD NB T DBG"""
import os, math
import numpy as np, mujoco
E = lambda k, v: float(os.environ.get(k, v))
MM = 1e-3
RB = 19.05 / 2 * MM; MB = 7850 * 4 / 3 * math.pi * RB ** 3
R, F0, DROP = E("R", 150) * MM, E("F0", 4), E("DROP", 12) * MM
TILT, LIP, SHD = math.radians(E("TILT", 10)), E("LIP", 6) * MM, E("SHD", 24) * MM
XP, XB = 30 * MM, -10 * MM - RB
CUPF = 13.6 * MM; SINK = math.sqrt(RB ** 2 - (6 * MM) ** 2)       # ball centre off the cup face
YB = CUPF - SINK                                                   # |ball centre y| in a cup
D0 = SINK + 0.5 * MM + 2.63 * MM + 1 * MM                          # ball centre to the magnet point
PHI = math.acos((XP - XB) / R)
A0 = math.radians(E("A0", math.degrees(PHI) + 8))
ZS = R * math.sin(PHI)                                             # strip height above A's pivot
ZC = ZS - DROP                                                     # ball centre in the shelf
PITCH = ZC + R * math.sin(PHI)
NB, TEND, DBG = int(E("NB", 3)), E("T", 8), int(E("DBG", 0))

def holder(nm, sign):
    """face plate in the lever frame: the lever body sits at the pivot, the cup at (-R, 0) along the local -x axis;
    4 boxes frame a 12x12 hole; the plate is +-47 round the cup."""
    yf = -sign * CUPF                     # face plane (ball side)
    t = 2.63 * MM; yc = yf - sign * t / 2
    h, P = 6 * MM, 47 * MM
    cx = -R
    boxes = [((cx - (P + h) / 2, 0), ((P - h) / 2, P)), ((cx + (P + h) / 2, 0), ((P - h) / 2, P)),
             ((cx, (P + h) / 2), (h, (P - h) / 2)), ((cx, -(P + h) / 2), (h, (P - h) / 2))]
    return "".join(f'<geom type="box" size="{sx} {t / 2} {sz}" pos="{px} {yc} {pz}" contype="1" conaffinity="0"/>'
                   for (px, pz), (sx, sz) in boxes)

def xml():
    fr = 'friction="0.4 0.005 0.0003"'
    # shelf floor: x from F's face out SHD, y +-12.6, top through the ball's contact point (under its centre), tilted
    # about x so it falls toward +y; plus a front lip
    hw = E("FLOORW", 12.6) * MM
    zf = ZC - RB
    floor_ = (f'<geom name="floor" type="box" size="{SHD / 2} {hw} 0.002" pos="{-0.01 - SHD / 2} 0 {zf - 0.002}" '
              f'euler="{-math.degrees(TILT)} 0 0" {fr}/>')
    lip = f'<geom name="lip" type="box" size="0.0013 {hw} {(LIP + 4 * MM) / 2}" pos="{-0.01 - SHD - 0.0013} 0 {zf - 4 * MM + (LIP + 4 * MM) / 2}" {fr}/>'
    keep = ""
    for nm, k, sg in (("keepA", E("KA", -1), -1), ("keepB", E("KB", -1), 1)):   # side plates on F's y faces (y +-10..12.63), top k above the floor
        if k >= 0:
            h = (k * MM + 0.03) / 2
            keep += (f'<geom name="{nm}" type="box" size="{SHD / 2 + 0.0013} 0.0013 {h}" pos="{-0.01 - SHD / 2 - 0.0013} {sg * 0.01132} '
                     f'{zf + k * MM - h}" {fr}/>')
    beam = keep + f'<geom name="F" type="box" size="0.01 0.01 0.6" pos="0 0 0.2" {fr}/>'
    lev = lambda nm, z, s: (f'<body name="{nm}" pos="{XP} 0 {z}"><joint name="j{nm}" type="hinge" axis="0 -1 0" armature="5"/>'
                            f'{holder(nm, s)}</body>')
    balls = "".join(f'<body name="b{i}" pos="{0.4 + 0.05 * i} 0.3 -0.4"><freejoint/><geom type="sphere" size="{RB}" mass="{MB}" '
                    f'condim="6" contype="3" conaffinity="3" {fr}/></body>' for i in range(NB))
    return f'''<mujoco><default><geom solref="0.004 1" contype="1" conaffinity="0" friction="0.4 0.005 0.0003"/></default>
<option timestep="0.0004" integrator="implicitfast" cone="elliptic"/><worldbody>{beam}{floor_}{lip}
{lev("A", 0, 1)}{lev("B", PITCH, -1)}{balls}</worldbody></mujoco>'''

T0 = math.acos((PHI - math.radians(2)) / A0) / math.pi      # A on its way up, 2 deg past the pickup crossing (hopper)


def run():
    m = mujoco.MjModel.from_xml_string(xml()); d = mujoco.MjData(m)
    ja, jb = m.joint("jA").qposadr[0], m.joint("jB").qposadr[0]
    va, vb = m.joint("jA").dofadr[0], m.joint("jB").dofadr[0]
    bid = [m.body(f"b{i}").id for i in range(NB)]
    bq = [m.jnt_qposadr[m.body_jntadr[b]] for b in bid]; bv = [m.jnt_dofadr[m.body_jntadr[b]] for b in bid]
    # hinge axis -y: positive q rotates local -x (the cup) ... cup world angle = 180 deg + q measured CCW in (x,z)
    def ang(t, s):          # A: 180 + A0 cos(pi t) (bottom at t 0); B: 180 - A0 cos(pi t)
        return s * A0 * math.cos(math.pi * t), -s * A0 * math.pi * math.sin(math.pi * t)
    state = ["wait"] * NB; peak = {"F": 0.0, "floor": 0.0, "lip": 0.0}
    peak.update({k: 0.0 for k in ("keepA", "keepB") if mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, k) >= 0}); loaded = 0; log = []
    for st in range(int(TEND / m.opt.timestep)):
        t = d.time
        qa, wa = ang(t, 1); qb, wb = ang(t, -1)
        d.qpos[ja], d.qvel[va], d.qpos[jb], d.qvel[vb] = qa, wa, qb, wb
        # magnets (world): cup at angle 180 + q... computed from the lever geometry
        ca, cb = math.pi + qa, math.pi + qb
        pa = np.array([XP + R * math.cos(ca), -(YB + D0), R * math.sin(ca)])
        pb = np.array([XP + R * math.cos(cb), (YB + D0), PITCH + R * math.sin(cb)])
        # feed: a ball onto A's cup each time A is at the bottom (t = 0, 2, 4 ...)
        if loaded < NB and t >= T0 + 2 * loaded - 1e-9:
            i = loaded; loaded += 1; state[i] = "onA"
            c = [XP + R * math.cos(ca), -YB, R * math.sin(ca)]
            d.qpos[bq[i]:bq[i] + 3] = c; d.qpos[bq[i] + 3:bq[i] + 7] = [1, 0, 0, 0]; d.qvel[bv[i]:bv[i] + 6] = 0
            mujoco.mj_forward(m, d)
        d.xfrc_applied[:] = 0
        for i, b in enumerate(bid):
            if state[i] not in ("onA", "shelf", "onB"):
                continue
            c = d.xpos[b]; f = np.zeros(3)
            for p in (pa, pb):
                v = p - c; dist = np.linalg.norm(v)
                f += F0 * (D0 / max(dist, D0)) ** 4 * v / dist
            d.xfrc_applied[b, :3] = f
            if c[2] < -0.25:
                state[i] = "lost"
            elif c[1] > 0 and state[i] in ("onA", "shelf"):
                state[i] = "onB"
            elif state[i] == "onA" and abs(c[2] - ZC) < 0.004 and c[0] < -0.01 and np.linalg.norm(d.qvel[bv[i]:bv[i] + 3]) < 0.05:
                state[i] = "shelf"
            if state[i] == "onB" and c[2] > PITCH + ZS - 0.02:
                state[i] = "done"
            if state[i] in ("done", "lost"):
                log.append((round(t, 2), i, state[i], tuple(round(v * 1e3) for v in c)))
                d.qpos[bq[i]:bq[i] + 3] = [0.5 + 0.05 * i, 0.3, -0.5]; d.qvel[bv[i]:bv[i] + 6] = 0
        if DBG and st % int(0.1 / m.opt.timestep) == 0:
            print(f"t {t:4.1f} A {180 + math.degrees(qa):5.1f} B {180 + math.degrees(qb):5.1f} " +
                  " ".join(f"{state[i][:4]}({d.xpos[b][0]*1e3:4.0f},{d.xpos[b][1]*1e3:4.0f},{d.xpos[b][2]*1e3:4.0f})" for i, b in enumerate(bid) if state[i] in ("onA", "shelf", "onB")))
        mujoco.mj_step(m, d)
        for k in range(d.ncon):
            con = d.contact[k]
            for nm in peak:
                g = m.geom(nm).id
                if g in (con.geom1, con.geom2):
                    fr6 = np.zeros(6); mujoco.mj_contactForce(m, d, k, fr6); peak[nm] = max(peak[nm], abs(fr6[0]))
    print(f"R {R*1e3:.0f} A0 {math.degrees(A0):.1f} F0 {F0} drop {DROP*1e3:.0f} tilt {math.degrees(TILT):.0f} lip {LIP*1e3:.0f} "
          f"pitch {PITCH*1e3:.0f}: {state} peaks " + " ".join(f"{k} {v:.1f}" for k, v in peak.items()) + f" {log}")

if __name__ == "__main__":
    run()
