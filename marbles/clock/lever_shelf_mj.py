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
XP, XB = E("XP", 30) * MM, -10 * MM - RB          # XP: arm pivot from F's centreline (flush block 15.5, packed 21)
CUPF = 13.6 * MM; SINK = math.sqrt(RB ** 2 - (6 * MM) ** 2)       # ball centre off the cup face
YB = CUPF - SINK                                                   # |ball centre y| in a cup
D0 = SINK + 0.5 * MM + 2.63 * MM + 1 * MM                          # ball centre to the magnet point
PHI = math.acos((XP - XB) / R)
A0 = math.radians(E("A0", math.degrees(PHI) + 8))
ZS = R * math.sin(PHI)                                             # strip height above A's pivot
ZC = ZS - DROP                                                     # ball centre in the shelf
PITCH = ZC + R * math.sin(PHI)
NB, TEND, DBG = int(E("NB", 3)), E("T", 8), int(E("DBG", 0))
SWP = E("SW", 20)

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
{lev("A", 0, 1)}{lev("B", PITCH, 1 if SAME else -1)}{balls}</worldbody></mujoco>'''

MID_PSI = 176.5
CHAIN = os.environ.get("CHAIN", "B")      # which arm of the pair the chain drives (A = the lower one)
SAME = int(E("SAME", 0))                  # 2026-12-30 (Alex): both arms on the SAME side of F, moving in unison
TPH = E("TPH", 0.0)                        # phase offset (half periods): 1 = the pair runs half a swing later
if os.environ.get("PROF") == "table":
    import chain_kin as CK
    _ths = list(np.linspace(-30, 30, 121))
    _h = E("CHAIN_H", E("RHO", 250.0) + CK.RI + 30.0)
    _rs = E("CHAIN_RS", 0) or None
    _res = CK.turn(_ths, E("RHO", 250.0), _h, E("CHAIN_DA", 20.0), E("CHAIN_DA", 20.0) + 40.0, _rs)
    TB_TH = np.array(_ths); TB_PHI = np.array([r[1] for r in _res]); TB_DPHI = np.gradient(TB_PHI, TB_TH)
T0 = math.acos((PHI - math.radians(2)) / A0) / math.pi      # A on its way up, 2 deg past the pickup crossing (hopper); sin profile
if os.environ.get("PROF") == "table":
    _tt = np.linspace(0, 1, 2001)
    def _qa(t):
        th = E("SW", 20) * math.cos(math.pi * (t + TPH))
        qc = np.interp(th, TB_TH, TB_PHI) + E("Q0", -3.5)
        return qc if CHAIN == "A" else -qc + 2 * (MID_PSI - 180)
    T0 = next(t for t in _tt if math.radians(_qa(t)) < PHI - math.radians(2))
if os.environ.get("PROF", "sin") == "lin":   # sprocket: A passes the pickup crossing on the way up when GAIN*theta = PHI - 2deg
    # first time A (q = G*theta + Q0) is 2 deg past the pickup crossing on its way up; honours Q0 and TPH (rev 2026-12-29)
    _tt = np.linspace(0, 2, 4001)
    _q = [E("GAIN", 5.9) * math.radians(E("SW", 20)) * math.cos(math.pi * (t + TPH)) + math.radians(E("Q0", 0)) for t in _tt]
    T0 = next(t for t, a, b in zip(_tt[1:], _q[:-1], _q[1:]) if b < PHI - math.radians(2) <= a)


def run():
    m = mujoco.MjModel.from_xml_string(xml()); d = mujoco.MjData(m)
    ja, jb = m.joint("jA").qposadr[0], m.joint("jB").qposadr[0]
    va, vb = m.joint("jA").dofadr[0], m.joint("jB").dofadr[0]
    bid = [m.body(f"b{i}").id for i in range(NB)]
    bq = [m.jnt_qposadr[m.body_jntadr[b]] for b in bid]; bv = [m.jnt_dofadr[m.body_jntadr[b]] for b in bid]
    # hinge axis -y: positive q rotates local -x (the cup) ... cup world angle = 180 deg + q measured CCW in (x,z)
    PROF, GAIN, SW = os.environ.get("PROF", "sin"), E("GAIN", 5.9), E("SW", 20)
    lo, hi = math.radians(180 + math.degrees(PHI) + E("BOT_OVER", 0)) - math.pi, A0      # q limits (cup angle - 180)
    def ang(t, s):
        """q = cup angle - 180 (rad), qdot. sin: A0 cos(pi t). lin: sprocket, q = G * pendulum angle, clipped at the
        stops (bottom = the pickup crossing + BOT_OVER, top = A0 past 180 on the other side), pendulum SW cos(pi t)."""
        if PROF == "sin":
            return s * A0 * math.cos(math.pi * t), -s * A0 * math.pi * math.sin(math.pi * t)
        if PROF == "table":      # chain drive (chain_kin.py): B (top arm) on the chain, A follows as its mirror (rigid link, ends exact)
            ph_ = math.pi * (t + TPH)
            th = SW * math.cos(ph_); thd = -SW * math.pi * math.sin(ph_)
            phi = np.interp(th, TB_TH, TB_PHI); dphi = np.interp(th, TB_TH, TB_DPHI)
            qc = math.radians(phi + E("Q0", -3.5)); qcd = math.radians(dphi * thd)       # the chain-driven arm
            qm, qmd = -qc + math.radians(2 * (MID_PSI - 180)), -qcd                    # its neighbour (crossed link, mirror)
            if CHAIN == "B":
                return (qc, qcd) if s < 0 else (qm, qmd)
            return (qc, qcd) if s > 0 else (qm, qmd)
        th = math.radians(SW) * math.cos(math.pi * (t + TPH)); thd = -math.radians(SW) * math.pi * math.sin(math.pi * (t + TPH))   # TPH: phase in half periods (0 default)
        q = s * GAIN * th + math.radians(E("Q0", 0)); qd = s * GAIN * thd     # Q0: mid-stroke offset (deg)
        qc = min(max(q, -A0), lo)
        return qc, (qd if qc == q else 0.0)
    state = ["wait"] * NB; peak = {"F": 0.0, "floor": 0.0, "lip": 0.0}
    peak.update({k: 0.0 for k in ("keepA", "keepB") if mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, k) >= 0}); loaded = 0; log = []
    for st in range(int(TEND / m.opt.timestep)):
        t = d.time
        qa, wa = ang(t, 1); qb, wb = ang(t, 1 if SAME else -1)
        d.qpos[ja], d.qvel[va], d.qpos[jb], d.qvel[vb] = qa, wa, qb, wb
        # magnets (world): cup at angle 180 + q... computed from the lever geometry
        ca, cb = math.pi + qa, math.pi + qb
        pa = np.array([XP + R * math.cos(ca), -(YB + D0), R * math.sin(ca)])
        pb = np.array([XP + R * math.cos(cb), -(YB + D0) if SAME else (YB + D0), PITCH + R * math.sin(cb)])
        # feed: a ball onto A's cup each time A is at the bottom (t = 0, 2, 4 ...)
        if loaded < NB and t >= T0 + 2 * loaded - 1e-9:
            i = loaded; loaded += 1; state[i] = "onA"
            c = [XP + R * math.cos(ca), -YB, R * math.sin(ca)]
            d.qpos[bq[i]:bq[i] + 3] = c; d.qpos[bq[i] + 3:bq[i] + 7] = [1, 0, 0, 0]; d.qvel[bv[i]:bv[i] + 6] = 0
            mujoco.mj_forward(m, d)
        d.xfrc_applied[:] = 0
        PEND = int(E("PEND", 0)); DPIV = E("DPIV", 517.3 + E("RHO", 246.0) + 30.54 + 30.0) * MM     # lower arm depth: pitch + the top arm's
        if PEND:
            thp = -math.radians(SWP) * math.cos(math.pi * (t + TPH)); w_ = math.radians(SWP) * math.pi * math.sin(math.pi * (t + TPH))   # red team 2 M1: same swing sense as chain_kin
            al_ = -math.pi ** 2 * thp
            m.opt.gravity[:] = [9.81 * math.sin(thp), 0, -9.81 * math.cos(thp)]
        for i, b in enumerate(bid):
            if state[i] not in ("onA", "shelf", "onB"):
                continue
            c = d.xpos[b]; f = np.zeros(3)
            for p in (pa, pb):
                v = p - c; dist = np.linalg.norm(v)
                f += F0 * (D0 / max(dist, D0)) ** 4 * v / dist
            if PEND and state[i] in ("onA", "shelf", "onB"):
                px, pz = c[0], c[2] - DPIV
                vball = d.qvel[bv[i]:bv[i] + 3]
                a_frame = np.array([al_ * pz - w_ ** 2 * px + 2 * w_ * vball[2], 0.0, -al_ * px - w_ ** 2 * pz - 2 * w_ * vball[0]])
                f = f - MB * a_frame
            d.xfrc_applied[b, :3] = f
            if c[2] < -R - 0.05:
                state[i] = "lost"
            elif not SAME and c[1] > 0 and state[i] in ("onA", "shelf"):
                state[i] = "onB"
            elif SAME and state[i] == "shelf" and c[2] > ZC + 0.015:       # lifted off the shelf: by B (good) or A again (re-grab)
                state[i] = "onB" if np.linalg.norm(c - pb) < np.linalg.norm(c - pa) else "regrab"
            elif state[i] == "onA" and abs(c[2] - ZC) < 0.004 and c[0] < -0.01 and np.linalg.norm(d.qvel[bv[i]:bv[i] + 3]) < 0.05:
                state[i] = "shelf"
            if state[i] == "onB" and c[2] > PITCH + ZS - 0.02:
                state[i] = "done"
            if state[i] in ("done", "lost", "regrab"):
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
    keys = ("SAME", "XP", "PROF", "CHAIN", "TPH", "CHAIN_RS", "CHAIN_H", "CHAIN_DA", "SW", "GAIN", "Q0", "RHO", "BOT_OVER", "KA", "KB", "FLOORW", "TILT", "LIP", "DROP", "PEND", "DPIV", "NB", "T", "F0", "R", "A0")
    print("inputs: " + " ".join(f"{k}={os.environ[k]}" for k in keys if k in os.environ))
    print(f"R {R*1e3:.0f} A0 {math.degrees(A0):.1f} F0 {F0} drop {DROP*1e3:.0f} tilt {math.degrees(TILT):.0f} lip {LIP*1e3:.0f} "
          f"pitch {PITCH*1e3:.0f}: {state} peaks " + " ".join(f"{k} {v:.1f}" for k, v in peak.items()) + f" {log}")

if __name__ == "__main__":
    run()
