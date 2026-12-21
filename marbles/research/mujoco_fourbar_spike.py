#!/usr/bin/env python3
"""Spike: the 48" leaning four-bar (bar48_sweep.py, top pivots 160 apart) rebuilt in MuJoCo, to check our energy-method
numbers with an off-the-shelf multibody engine. Same masses and geometry as bar48_sweep.Bar48(B 0.08, b 0.06, L 1.1592,
over-top 0.03). The loop is closed with an equality (connect) constraint. Three 3/4" steel balls sit on flat plates
fixed to the rig at its bottom / middle / top (h 0, 0.5, 1.0 above the rig bottom). Released from rest with the rig
bottom 300 mm out, the balls' first motion relative to the rig gives the effective downhill directly:
tan(eff) = (ball accel along the plate, rig frame) / (normal force per unit mass).
    pip install mujoco
Two traps found on the way (both gave plausible-looking wrong answers): each side of the linkage is a PAIR of beams
(bar48_sweep's factor 2), and MuJoCo's default soft constraint lets ~5-10 % of the open-chain motion leak through the
loop closure (solimp set near-hard here).
Result 2026-12-21 (mujoco 4.2.0): effective downhill at release +17.9 / +19.8 / +21.7 deg vs the energy method's
+18.1 / +20.1 / +22.1; period 2.356 s vs 2.337 s (the 3 test balls add 85 g); real tilt +5.3 both.
    python3 marbles/research/mujoco_fourbar_spike.py [--roll]   # --roll: friction on, balls roll (expect 5/7 accel)"""
import math
import sys
from pathlib import Path

import mujoco
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "clock"))
import bar48_sweep as BS  # noqa: E402
import tilt_link_sweep as K  # noqa: E402

ROLL = "--roll" in sys.argv
B, b, L, OT = 0.08, 0.06, 1.1592, 0.03
fb = BS.Bar48(B, b, L, OT)
OB = fb.ob
R = 0.01905 / 2
H_PIV = fb.h                                   # rig pivots' height above the rig bottom (bar48: 0.05)
HS = (0.0, 0.5, 1.0)

# release pose: rig bottom +0.3 m out (same search as tilt_link_sweep.analyse)
y0 = fb.point(fb.t0, 0)[0][0]
q0 = K.bis(lambda t: fb.point(t, 0)[0][0] - y0 - 0.3, fb.t0, fb.t0 + 1.2)
_, phi0, t1, t2 = fb.pose(q0)

bar_len = BS.BEAM
bar_c = OT - bar_len / 2                       # bar CoM along the bar from the top pivot (+ = up the bar)
# each side is a front+back PAIR of beams (4 x 48" in all), as in bar48_sweep: one body per side, doubled
M_SIDE, BLK_SIDE = 2 * BS.M_BAR, 2 * BS.BLK
I_bar = M_SIDE * bar_len ** 2 / 12
cond = 'condim="3" friction="0.3 0.005 0.0001"' if ROLL else 'condim="1"'
plates = "".join(
    f'<geom type="box" pos="0 0 {h - H_PIV - 0.005:.4f}" size="0.15 0.03 0.005" contype="0" conaffinity="1" {cond}/>'
    for h in HS)
balls = "".join(
    f'<body name="ball{i}" pos="0 0 0"><freejoint/><geom type="sphere" size="{R}" density="7850" contype="1" '
    f'conaffinity="0" {cond}/></body>' for i, _ in enumerate(HS))
xml = f"""
<mujoco>
  <option timestep="0.0002" gravity="0 0 -9.81" integrator="RK4"/>
  <default><joint axis="0 -1 0" damping="0"/><geom rgba=".7 .7 .7 1"/></default>
  <worldbody>
    <body name="bar1" pos="{-B} 0 {BS.ZP}">
      <joint name="j1" type="hinge"/>
      <inertial pos="0 0 {bar_c:.5f}" mass="{M_SIDE:.5f}" diaginertia="{I_bar:.6f} {I_bar:.6f} 1e-6"/>
      <body name="blk1" pos="0 0 {-L}"><inertial pos="0 0 0" mass="{BLK_SIDE}" diaginertia="1e-6 1e-6 1e-6"/>
        <body name="rig" pos="0 0 0">
          <joint name="jr" type="hinge"/>
          <inertial pos="{b} 0 {K.COM_H - H_PIV}" mass="{K.RIG_M}" diaginertia="{K.I_RIG} {K.I_RIG} 1e-4"/>
          <site name="rigR" pos="{2 * b} 0 0"/>
          <body name="plates" pos="{b} 0 0">{plates}
            <site name="h0" pos="0 0 {-H_PIV}"/><site name="h1" pos="0 0 {0.5 - H_PIV}"/><site name="h2" pos="0 0 {1 - H_PIV}"/>
          </body>
        </body>
      </body>
    </body>
    <body name="bar2" pos="{B} 0 {BS.ZP}">
      <joint name="j2" type="hinge"/>
      <inertial pos="0 0 {bar_c:.5f}" mass="{M_SIDE:.5f}" diaginertia="{I_bar:.6f} {I_bar:.6f} 1e-6"/>
      <body name="blk2" pos="0 0 {-L}"><inertial pos="0 0 0" mass="{BLK_SIDE}" diaginertia="1e-6 1e-6 1e-6"/>
        <site name="bar2end" pos="0 0 0"/></body>
    </body>
    {balls}
  </worldbody>
  <equality><connect site1="rigR" site2="bar2end" solref="0.0005 1" solimp="0.9999 0.9999 0.001"/></equality>
</mujoco>"""
m = mujoco.MjModel.from_xml_string(xml)
d = mujoco.MjData(m)
# joint angles: hinge axis -y => + angle turns the body counter-clockwise seen with x right, z up
d.qpos[m.jnt_qposadr[m.joint("j1").id]] = t1
d.qpos[m.jnt_qposadr[m.joint("jr").id]] = phi0 - t1
d.qpos[m.jnt_qposadr[m.joint("j2").id]] = t2
mujoco.mj_forward(m, d)
rig = m.body("plates").id


def rig_frame():
    Rm = d.xmat[rig].reshape(3, 3)
    return Rm[:, 0], Rm[:, 2]                    # along the plate (+x of rig), plate normal


# place each ball on its plate, just touching, on the rig centreline
along, up = rig_frame()
for i, h in enumerate(HS):
    site = d.site_xpos[m.site(f"h{i}").id]
    adr = m.jnt_qposadr[m.body(f"ball{i}").jntadr[0]]
    d.qpos[adr:adr + 3] = site + up * (R + 1e-6)
    d.qpos[adr + 3:adr + 7] = [1, 0, 0, 0]
mujoco.mj_forward(m, d)
print(f"closure error at release: {np.linalg.norm(d.site_xpos[m.site('rigR').id] - d.site_xpos[m.site('bar2end').id])*1000:.3f} mm")
ref = K.analyse(fb)

# 0) the rig's own acceleration at the three heights at release: MuJoCo's constrained joint accelerations (qacc) mapped
#    through each site's Jacobian (exact at zero velocity), then the energy method's formula: g minus that acceleration,
#    resolved in the rig frame
along, up = rig_frame()
jac = np.zeros((3, m.nv))
print("rig acceleration at release (qacc) -> effective downhill:")
for i, h in enumerate(HS):
    mujoco.mj_jacSite(m, d, jac, None, m.site(f"h{i}").id)
    ge = np.array([0, 0, -9.81]) - jac @ d.qacc
    print(f"  h {h:3.1f}: {math.degrees(math.atan2(ge @ along, -(ge @ up))):+5.1f} deg (energy method {ref[2][i]:+5.1f})")


def rel(i):
    along, up = rig_frame()
    p = d.xpos[m.body(f"ball{i}").id] - d.site_xpos[m.site(f"h{i}").id]
    return p @ along


# 1) the balls themselves: slide along the plate over the first T_FIT s vs. normal force (shorter windows are spoiled by
#    the soft contacts settling; longer ones average over the rig slowing down)
T_FIT = 0.02
x0 = [rel(i) for i in range(3)]
nf = [[] for _ in HS]
while d.time < T_FIT:
    mujoco.mj_step(m, d)
    for c in range(d.ncon):
        con = d.contact[c]
        f = np.zeros(6)
        mujoco.mj_contactForce(m, d, c, f)
        bb = m.geom_bodyid[con.geom1], m.geom_bodyid[con.geom2]
        for i in range(3):
            if m.body(f"ball{i}").id in bb:
                nf[i].append(f[0])
mb = m.body_mass[m.body("ball0").id]
Rm0 = d.xmat[rig].reshape(3, 3)
print(f"{'friction, rolling' if ROLL else 'frictionless, sliding'}; released with the rig bottom +300 mm; real tilt "
      f"{-math.degrees(math.atan2(Rm0[2, 0], Rm0[0, 0])):+.1f} deg at {T_FIT} s (energy method {-math.degrees(phi0):+.1f} at release)")
for i, h in enumerate(HS):
    a_par = 2 * (rel(i) - x0[i]) / T_FIT ** 2
    a_n = np.mean(nf[i][len(nf[i]) // 2:]) / mb if nf[i] else float("nan")
    if ROLL:
        a_par *= 7 / 5                           # a rolling solid sphere accelerates at 5/7 of the sliding value
    print(f"  h {h:3.1f}: ball accel along plate {a_par:+6.3f} m/s2, normal {a_n:5.2f} m/s2 -> effective downhill "
          f"{math.degrees(math.atan2(a_par, a_n)):+5.1f} deg (energy method {ref[2][i]:+5.1f})")

# 2) period: let it swing (balls removed from the loop by just ignoring them) and time the rig-bottom x crossings
xs, ts = [], []
while d.time < 6.0:
    mujoco.mj_step(m, d)
    xs.append(d.site_xpos[m.site("h0").id][0]); ts.append(d.time)
xs = np.array(xs) - y0
cross = [ts[k] for k in range(1, len(xs)) if xs[k - 1] > 0 >= xs[k]]
T = cross[1] - cross[0] if len(cross) > 1 else float("nan")
print(f"period {T:.3f} s (energy method {ref[0]:.3f} s); amplitude after 6 s {xs[-int(T / m.opt.timestep):].max()*1000:.0f} mm")
