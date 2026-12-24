#!/usr/bin/env python3
"""MuJoCo check, one lane: TAIL RINGS ON THE BEAMS (Alex 2026-12-24). Rings hinge on their tails (axis along y)
1.2 in front of their beam's lane face (inside a 2-ply face panel), F's face x 44 (rig width kept), M's x 10, so
the hinge lines are 31.6 apart (the original ring-on-beam lift). Fold stop FOLD_MAX (tail crank on a screw).
The swing tilts gravity across the lane (x), i.e. ABOUT the ring axles. Panels modelled as boxes between the rings'
windows; front/back walls bound the lane in y.
    python3 ringbeam_mj.py STROKE [SIGN] [k=v ...]"""
import math
import sys
import numpy as np
import mujoco

P = dict(D=20.0, WIRE=1.75, XM=10.0, XF=44.0, PANEL=5.26, HOFF=1.2, YC=16.3, YF=2.63, YB=30.0,
         FOLD_MAX=75.0, PITCH=50.0, B=25.0, N=6, CYC=6, PERIOD=1.95, E=200.0, MU=0.35, FRLOSS=1e-5,
         WIN=(-7.5, 13.5), S=122.0, SIGN=1.0, RING_MASS=1.4e-3)
args = [a for a in sys.argv[1:]]
nums = [a for a in args if "=" not in a]
for a in args:
    if "=" in a:
        k, v = a.split("="); P[k] = float(v)
if nums:
    P["S"] = float(nums[0])
if len(nums) > 1:
    P["SIGN"] = float(nums[1])
R = 19.05 / 2
mm = 1e-3
XHF, XHM = P["XF"] - P["HOFF"], P["XM"] + P["HOFF"]


def g(name, t, size, a=None, b=None, pos=None, rgba="0.8 0.6 0.2 1", extra=""):
    if t == "capsule":
        return (f'<geom name="{name}" type="capsule" size="{size*mm}" fromto="{a[0]*mm} {a[1]*mm} {a[2]*mm} '
                f'{b[0]*mm} {b[1]*mm} {b[2]*mm}" rgba="{rgba}" {extra}/>')
    return (f'<geom name="{name}" type="box" pos="{pos[0]*mm} {pos[1]*mm} {pos[2]*mm}" size="{size[0]*mm} '
            f'{size[1]*mm} {size[2]*mm}" rgba="{rgba}" {extra}/>')


def ring(nm, sgn, rgba):
    """in the ring body's frame (origin on the axle at the tangent point, y = YC): loop + tails"""
    rw, Rr = P["WIRE"] / 2, P["D"] / 2
    n = 24
    pts = [(sgn * (Rr - Rr * math.cos(2 * math.pi * i / n)), Rr * math.sin(2 * math.pi * i / n), 0) for i in range(n + 1)]
    out = [g(f"{nm}c{i}", "capsule", rw, pts[i], pts[i + 1], rgba=rgba) for i in range(n)]
    # tails: in the panel's channel (not modelled), so they collide with nothing
    out.append(g(f"{nm}tf", "capsule", rw, (0, -11.5, 0), (0, -0.5, 0), rgba="0.1 0.1 0.1 1", extra='contype="0" conaffinity="0"'))
    out.append(g(f"{nm}tb", "capsule", rw, (0, 0.5, 0), (0, 11.5, 0), rgba="0.1 0.1 0.1 1", extra='contype="0" conaffinity="0"'))
    return "\n".join(out)


def panel_boxes(nm, x0, x1, zs, y0=None, y1=None):
    """a face panel as solid bands between the rings' windows (windows span y YC +-10, z WIN round each ring)"""
    y0 = P["YF"] + 0.05 if y0 is None else y0
    y1 = P["YB"] - 0.05 if y1 is None else y1
    out = []
    zz = sorted(zs)
    lo = zz[0] - 60
    bands = []
    for z in zz:
        bands.append((lo, z + P["WIN"][0])); lo = z + P["WIN"][1]
    bands.append((lo, zz[-1] + 60))
    for i, (a, b) in enumerate(bands):
        if b > a:
            out.append(g(f"{nm}b{i}", "box", ((x1 - x0) / 2, (y1 - y0) / 2, (b - a) / 2), pos=((x0 + x1) / 2, (y0 + y1) / 2, (a + b) / 2),
                         rgba="0.85 0.75 0.55 0.5"))
    # beside the windows (y outside YC +-10), full height
    for j, (a, b) in enumerate(((y0, P["YC"] - 10.2), (P["YC"] + 10.2, y1))):
        out.append(g(f"{nm}s{j}", "box", ((x1 - x0) / 2, (b - a) / 2, (zz[-1] - zz[0] + 120) / 2),
                     pos=((x0 + x1) / 2, (a + b) / 2, (zz[0] + zz[-1]) / 2), rgba="0.85 0.75 0.55 0.5"))
    return out


def model():
    N, Pt, B = int(P["N"]), P["PITCH"], P["B"]
    zf = [Pt * k for k in range(N)]
    zm = [Pt * k + B for k in range(N - 1)]
    H = Pt * N
    lim = P["FOLD_MAX"]
    world = [g("front", "box", ((P["XF"] + 20 - P["XM"] - P["PANEL"] - 0.5) / 2, 1.3, H / 2 + 80), pos=((P["XF"] + 20 + P["XM"] + P["PANEL"] + 0.5) / 2, P["YF"] - 1.3, H / 2), rgba="0.9 0.85 0.6 0.25"),
             g("floor", "box", (80, 60, 1), pos=(27, 16, -150), rgba="0.5 0.5 0.5 1")]
    world += panel_boxes("PF", P["XF"] - P["PANEL"], P["XF"] + 20, zf)
    fr = []
    for k, z in enumerate(zf):
        fr.append(f'<body name="F{k}" pos="{XHF*mm} {P["YC"]*mm} {z*mm}"><joint name="jF{k}" type="hinge" axis="0 1 0" '
                  f'range="0 {lim}" limited="true" frictionloss="{P["FRLOSS"]}" armature="1e-8" solreflimit="0.0005 1" '
                  f'solimplimit="0.99 0.999 0.0001"/>' + ring(f"F{k}", -1, "0.85 0.65 0.15 1") + "</body>")
    mb = ['<body name="M" pos="0 0 0"><joint name="slide" type="slide" axis="0 0 1" damping="0.5"/>',
          g("back", "box", ((P["XF"] - P["PANEL"] - 0.5 - P["XM"] + 20) / 2, 1.3, H / 2 + 80), pos=((P["XF"] - P["PANEL"] - 0.5 + P["XM"] - 20) / 2, P["YB"] + 1.3, H / 2), rgba="0.9 0.85 0.6 0.25", extra='mass="2"')]
    mb += [s.replace("/>", ' mass="0.1"/>') for s in panel_boxes("PM", P["XM"] - 20, P["XM"] + P["PANEL"], zm)]
    for k, z in enumerate(zm):
        mb.append(f'<body name="M{k}" pos="{XHM*mm} {P["YC"]*mm} {z*mm}"><joint name="jM{k}" type="hinge" axis="0 1 0" '
                  f'range="-{lim} 0" limited="true" frictionloss="{P["FRLOSS"]}" armature="1e-8" solreflimit="0.0005 1" '
                  f'solimplimit="0.99 0.999 0.0001"/>' + ring(f"M{k}", 1, "0.95 0.45 0.1 1") + "</body>")
    mb.append("</body>")
    nb = N + 3
    balls = [f'<body name="b{i}" pos="{(400 + 25 * i)*mm} 0 0"><freejoint/><geom type="sphere" size="{R*mm}" '
             f'density="7850" rgba="0.3 0.4 0.8 1"/></body>' for i in range(nb)]
    # ring mass: 14ga steel ~ 63 mm + 2 x 11 mm tails ~ 1.4 g
    xml = f"""<mujoco><option timestep="1e-4" gravity="0 0 -9.81" cone="elliptic" impratio="5"/>
<default><geom density="7850" friction="{P['MU']} 0.0001 0.00001" condim="4" solref="0.002 1" solimp="0.95 0.99 0.0005"/></default>
<worldbody>{''.join(world)}{''.join(fr)}{''.join(mb)}{''.join(balls)}</worldbody>
<actuator><position name="drive" joint="slide" kp="3000" kv="40"/></actuator></mujoco>"""
    return xml, zf, zm, nb


def run():
    xml, zf, zm, nb = model()
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    S, Tp = P["S"], P["PERIOD"]
    rw = P["WIRE"] / 2
    cupz = math.sqrt((R + rw) ** 2 - (P["D"] / 2) ** 2)
    cup = lambda z: np.array([XHF - P["D"] / 2, P["YC"], z + cupz + 0.2]) * mm
    bq = [m.jnt_qposadr[m.body_jntadr[m.body(f"b{i}").id]] for i in range(nb)]
    bd = [m.jnt_dofadr[m.body_jntadr[m.body(f"b{i}").id]] for i in range(nb)]
    jF = [m.jnt_qposadr[m.joint(f"jF{k}").id] for k in range(len(zf))]
    jM = [m.jnt_qposadr[m.joint(f"jM{k}").id] for k in range(len(zm))]
    parked = list(range(nb))

    def put(i, p):
        d.qpos[bq[i]:bq[i] + 3] = p; d.qpos[bq[i] + 3:bq[i] + 7] = (1, 0, 0, 0); d.qvel[bd[i]:bd[i] + 6] = 0

    def bpos(i):
        return d.qpos[bq[i]:bq[i] + 3] / mm
    for k in range(len(zf) - 1):
        put(parked.pop(0), cup(zf[k]))
    d.qpos[m.jnt_qposadr[m.joint("slide").id]] = S / 2 * mm
    log, fmax, frc, stuck = [], [0.0, 0.0], 0.0, []
    n = int((P["CYC"] + 0.5) * Tp / m.opt.timestep)
    cyc = -1
    for step in range(n):
        t = step * m.opt.timestep
        s = S / 2 * math.cos(2 * math.pi * t / Tp)
        ph = t / Tp - 0.5
        d.ctrl[0] = s * mm
        th = P["SIGN"] * math.asin(max(-1, min(1, s / P["E"])))
        m.opt.gravity[:] = (9.81 * math.sin(th), 0, -9.81 * math.cos(th))
        c = math.floor(ph + 1e-9)
        if c >= 0 and c != cyc and ph - c < 1e-3:
            cyc = c
            live = {i: bpos(i) for i in range(nb) if i not in parked}
            log.append({i: p.copy() for i, p in live.items()})
            op = [f"F{k}:{math.degrees(d.qpos[q]):.0f}" for k, q in enumerate(jF) if abs(d.qpos[q]) > math.radians(5)]
            op += [f"M{k}:{-math.degrees(d.qpos[q]):.0f}" for k, q in enumerate(jM) if abs(d.qpos[q]) > math.radians(5)]
            if op and c > 0:
                stuck.append((c, op))
            for i, p in live.items():
                if p[2] > zf[-1] + 20 or p[2] < -100:
                    put(i, np.array([400 + 25 * i, 0, 0]) * mm); parked.append(i)
            if parked and not any(np.linalg.norm(bpos(i) - cup(zf[0]) / mm) < 8 for i in range(nb) if i not in parked):
                put(parked.pop(0), cup(zf[0]))
        mujoco.mj_step(m, d)
        fmax[0] = max(fmax[0], max(abs(math.degrees(d.qpos[q])) for q in jF))
        fmax[1] = max(fmax[1], max(abs(math.degrees(d.qpos[q])) for q in jM))
        frc = max(frc, abs(d.actuator_force[0]))
    return log, fmax, frc, stuck, zf


if __name__ == "__main__":
    log, fm, frc, stuck, zf = run()
    print(f"stroke {P['S']:g} sign {P['SIGN']:+g}: largest fold F {fm[0]:.0f} M {fm[1]:.0f} (stop {P['FOLD_MAX']:g}); drive {frc:.1f} N")
    ids = sorted({i for row in log for i in row})
    for i in ids:
        zs = [row[i][2] if i in row else None for row in log]
        print(f"  ball {i}: z " + " ".join("   -  " if z is None else f"{z:6.1f}" for z in zs))
    print("  rings not back at rest at a bottom of stroke:", stuck[:4] if stuck else "none")
