#!/usr/bin/env python3
"""MuJoCo check of the tine doors (tine_door_sketch.py), one lane. F doors fixed on F's wall, M doors on M (slid
through the stroke by a stiff servo), every door hinged on its wire axle (x), level rest and FOLD_MAX stop = the
arc slot. Gravity tilts across the lane with the swing (theta = asin(s / E)). Balls fed into F's bottom door at
each bottom of the stroke, removed past the top.
    python3 tine_mj.py STROKE [TILT_SIGN] [k=v ...]"""
import math
import sys
import numpy as np
import mujoco

P = dict(GAP=14.0, OFF=4.0, T=2.63, L=15.0, BACK=2.5, ARM=6.0, NOTCH=1.2, NOTCH_W=6.0, AX_IN=4.0,
         FOLD_MAX=80.0, PITCH=50.0, B=25.0, N=6, CYC=6, PERIOD=1.95, E=200.0, MU=0.35, FRLOSS=2e-6,
         S=122.0, SIGN=1.0, PLATE_D=7.0, WASH=0.8)
for a in sys.argv[1:]:
    if "=" in a:
        k, v = a.split("="); P[k] = float(v)
    elif a.lstrip("-").replace(".", "").isdigit():
        if "S_SET" not in P:
            P["S"] = float(a); P["S_SET"] = 1
        else:
            P["SIGN"] = float(a)
R = 19.05 / 2
mm = 1e-3
YF, YM = 2.63, 30.0                        # wall faces
YFA, YMA = YF + P["AX_IN"], YM - P["AX_IN"]
XF, XM = 27.0 - P["OFF"] / 2, 27.0 + P["OFF"] / 2
YC = (YF + YM) / 2                         # cup line


def box(name, c, h, rgba="0.8 0.7 0.5 1", extra=""):
    return (f'<geom name="{name}" type="box" pos="{c[0]*mm} {c[1]*mm} {c[2]*mm}" '
            f'size="{h[0]*mm} {h[1]*mm} {h[2]*mm}" rgba="{rgba}" {extra}/>')


def door(nm, xc, sgn, rgba):
    """geoms of a door in its body frame (origin at the axle): two tines (arm with a cup notch), spacer at the axle"""
    T, L, BK, A = P["T"], P["L"], P["BACK"], P["ARM"]
    yc = abs(YC - (YFA if sgn > 0 else YMA))       # notch centre from the axle
    nw = P["NOTCH_W"] / 2
    g = []
    for i, sx in enumerate((-1, 1)):
        x = sx * (P["GAP"] / 2 + T / 2)
        # lower arm (full length, top at notch depth), and the two raised parts either side of the notch
        y0, y1 = -BK, L
        g.append(box(f"{nm}t{i}a", (x, sgn * (y0 + y1) / 2, (-A / 2 + (A / 2 - P["NOTCH"])) / 2),
                     (T / 2, (y1 - y0) / 2, (A - P["NOTCH"]) / 2), rgba))
        for j, (a0, a1) in enumerate(((-BK, yc - nw), (yc + nw, L))):
            g.append(box(f"{nm}t{i}r{j}", (x, sgn * (a0 + a1) / 2, A / 2 - P["NOTCH"] / 2),
                         (T / 2, (a1 - a0) / 2, P["NOTCH"] / 2), rgba))
    g.append(box(f"{nm}sp", (0, sgn * (-BK + 1.5) / 2, 0), (P["GAP"] / 2, (BK + 1.5) / 2, 2.5), rgba))
    return "\n".join(g)


def plates(nm, xc, ya, sgn, rgba):
    """the two side plates holding a door's axle (fixed to its wall)"""
    T, D = P["T"], P["PLATE_D"]
    out = []
    for i, sx in enumerate((-1, 1)):
        x = xc + sx * (P["GAP"] / 2 + T + P["WASH"] + 0.3 + T / 2)
        out.append(box(f"{nm}pl{i}", (x, ya - sgn * (P["AX_IN"] - D / 2), 0), (T / 2, D / 2, 5.0), rgba))
    return "\n".join(out)


def model():
    N, Pt, B = int(P["N"]), P["PITCH"], P["B"]
    zf = [Pt * k for k in range(N)]
    zm = [Pt * k + B for k in range(N - 1)]
    dens = 600
    world = [box("Fwall", (34, YF - 1.3, Pt * N / 2), (21, 1.3, Pt * N / 2 + 60), "0.9 0.85 0.6 0.3"),
             box("Fbeam", (44 + 10, 15.5, Pt * N / 2), (10, 12.5, Pt * N / 2 + 60), "0.6 0.6 0.6 0.3"),
             box("floor", (27, 16, -150), (60, 40, 1), "0.5 0.5 0.5 1")]
    fdoors = []
    for k, z in enumerate(zf):
        world.append(f'<body pos="0 0 {z*mm}">' + plates(f"F{k}", XF, YFA, 1, "0.55 0.4 0.25 1") + "</body>")
        fdoors.append(f'<body name="F{k}" pos="{XF*mm} {YFA*mm} {z*mm}"><joint name="jF{k}" type="hinge" axis="1 0 0" '
                      f'range="0 {P["FOLD_MAX"]}" limited="true" frictionloss="{P["FRLOSS"]}" damping="1e-7" armature="1e-8" solreflimit="0.0005 1" solimplimit="0.99 0.999 0.0001"/>'
                      + door(f"F{k}", XF, 1, "0.82 0.7 0.55 1") + "</body>")
    mdoors = []
    for k, z in enumerate(zm):
        mdoors.append(plates(f"M{k}", XM, YMA, -1, "0.55 0.4 0.25 1").replace('pos="', 'pos="', 1))
    mbody = [f'<body name="M" pos="0 0 0"><joint name="slide" type="slide" axis="0 0 1" damping="0.5"/>',
             box("Mwall", (26.5, YM + 1.3, Pt * N / 2), (16.5, 1.3, Pt * N / 2 + 60), "0.9 0.85 0.6 0.3", 'mass="2"'),
             box("Mbeam", (0, 13, Pt * N / 2), (9.9, 16.9, Pt * N / 2 + 60), "0.6 0.6 0.6 0.3", 'mass="1"')]
    for k, z in enumerate(zm):
        mbody.append(f'<body pos="0 0 {z*mm}">' + plates(f"M{k}", XM, YMA, -1, "0.55 0.4 0.25 1") + "</body>")
        mbody.append(f'<body name="M{k}" pos="{XM*mm} {YMA*mm} {z*mm}"><joint name="jM{k}" type="hinge" axis="1 0 0" '
                     f'range="-{P["FOLD_MAX"]} 0" limited="true" frictionloss="{P["FRLOSS"]}" damping="1e-7" armature="1e-8" solreflimit="0.0005 1" solimplimit="0.99 0.999 0.0001"/>'
                     + door(f"M{k}", XM, -1, "0.95 0.55 0.2 1") + "</body>")
    mbody.append("</body>")
    nb = N + 3
    balls = [f'<body name="b{i}" pos="{(400 + 25 * i)*mm} 0 0"><freejoint/><geom type="sphere" size="{R*mm}" '
             f'density="7850" rgba="0.3 0.4 0.8 1"/></body>' for i in range(nb)]
    xml = f"""<mujoco><option timestep="1e-4" gravity="0 0 -9.81" cone="elliptic" impratio="5"/>
<default><geom density="{dens}" friction="{P['MU']} 0.0001 0.00001" condim="4" solref="0.002 1" solimp="0.95 0.99 0.0005"/></default>
<worldbody>{''.join(world)}{''.join(fdoors)}{''.join(mbody)}{''.join(balls)}</worldbody>
<actuator><position name="drive" joint="slide" kp="3000" kv="40"/></actuator></mujoco>"""
    return xml, zf, zm, nb


def run():
    xml, zf, zm, nb = model()
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    S, Tp = P["S"], P["PERIOD"]
    yc_f = YC
    cup = lambda z: np.array([XF, yc_f, z + P["ARM"] / 2 - P["NOTCH"] + math.sqrt(R ** 2 - (P["GAP"] / 2) ** 2) + 0.3]) * mm
    bq = [m.jnt_qposadr[m.body_jntadr[m.body(f"b{i}").id]] for i in range(nb)]
    bd = [m.jnt_dofadr[m.body_jntadr[m.body(f"b{i}").id]] for i in range(nb)]
    jF = [m.jnt_qposadr[m.joint(f"jF{k}").id] for k in range(len(zf))]
    jM = [m.jnt_qposadr[m.joint(f"jM{k}").id] for k in range(len(zm))]
    parked = list(range(nb))

    def put(i, p):
        d.qpos[bq[i]:bq[i] + 3] = p; d.qpos[bq[i] + 3:bq[i] + 7] = (1, 0, 0, 0); d.qvel[bd[i]:bd[i] + 6] = 0

    def bpos(i):
        return d.qpos[bq[i]:bq[i] + 3] / mm
    for k in range(len(zf) - 1):                    # a ball in every F door but the top one
        put(parked.pop(0), cup(zf[k]))
    d.qpos[m.jnt_qposadr[m.joint("slide").id]] = S / 2 * mm     # start at the top: M doors clear of the balls
    log, fmaxF, fmaxM, frc, stuck = [], 0.0, 0.0, 0.0, []
    n = int((P["CYC"] + 0.5) * Tp / m.opt.timestep)
    cyc = -1
    for step in range(n):
        t = step * m.opt.timestep
        ph = t / Tp
        s = S / 2 * math.cos(2 * math.pi * ph)
        ph = ph - 0.5                                  # cycles counted from each bottom of the stroke
        d.ctrl[0] = s * mm
        th = P["SIGN"] * math.asin(max(-1, min(1, s / P["E"])))
        m.opt.gravity[:] = (9.81 * math.sin(th), 0, -9.81 * math.cos(th))
        c = math.floor(ph + 1e-9)
        if c >= 0 and c != cyc and ph - c < 1e-3:                # bottom of the stroke
            cyc = c
            live = {i: bpos(i) for i in range(nb) if i not in parked}
            log.append({i: p.copy() for i, p in live.items()})
            # door angles at the bottom: every door should be back at rest
            open_ = [f"F{k}:{math.degrees(d.qpos[q]):.0f}" for k, q in enumerate(jF) if abs(d.qpos[q]) > math.radians(5)]
            open_ += [f"M{k}:{math.degrees(-d.qpos[q]):.0f}" for k, q in enumerate(jM) if abs(d.qpos[q]) > math.radians(5)]
            if open_ and c > 0:
                stuck.append((c, open_))
            for i, p in live.items():
                if p[2] > zf[-1] + 20 or p[2] < -100:
                    put(i, (np.array([400 + 25 * i, 0, 0]) * mm)); parked.append(i)
            if not any(np.linalg.norm(bpos(i) - cup(zf[0]) / mm) < 8 for i in range(nb) if i not in parked) and parked:
                put(parked.pop(0), cup(zf[0]))
        mujoco.mj_step(m, d)
        fmaxF = max(fmaxF, max(abs(math.degrees(d.qpos[q])) for q in jF))
        fmaxM = max(fmaxM, max(abs(math.degrees(d.qpos[q])) for q in jM))
        frc = max(frc, abs(d.actuator_force[0]))
    return log, fmaxF, fmaxM, frc, stuck, zf


if __name__ == "__main__":
    log, fF, fM, frc, stuck, zf = run()
    ids = sorted({i for row in log for i in row})
    print(f"stroke {P['S']:g} tilt sign {P['SIGN']:+g}: largest fold F {fF:.0f} M {fM:.0f} deg (stop {P['FOLD_MAX']:g}); "
          f"drive {frc:.2f} N")
    for i in ids:
        zs = [row[i][2] if i in row else None for row in log]
        xs = [row[i][0] if i in row else None for row in log]
        print(f"  ball {i}: z " + " ".join("   -  " if z is None else f"{z:6.1f}" for z in zs)
              + "   x " + " ".join("  -  " if x is None else f"{x:5.1f}" for x in xs))
    print("  doors not back at rest at a bottom of stroke:", stuck if stuck else "none")
