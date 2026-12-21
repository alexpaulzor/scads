"""Pendulum lift rig on the leaning four-bar (HANDOFF stream 1, bar48_sweep.py) as an assembly.

REAL (from bar48_sweep / HANDOFF): 4 x 48" (1219.2) 2020 beams as links, axle spacing L 1159.2 (30 overhang each end),
top axles 20 above the frame top, top pivots 160 apart, rig pivots 120 apart and 50 above the rig bottom, 8 mm axles,
rig 3.44 kg with its CoM 500 up, beams 0.5 kg/m + 0.1 kg bearing block each.

PLACEHOLDERS (no cut files exist yet for the stream-1 rig; every one is labelled "ph_" and must be replaced by real
part files before this assembly can gate a cut): the frame crosspieces' layout, SK8 / KP08 blocks as plain boxes,
the beams' offset from the axle line (KP08 centre height, estimate 25), front / back beam spacing (estimate +-45),
the rig's body (2 x 1 m 2020 uprights + yoke + ballast making up 3.44 kg), and three flat 300 mm test trays (ply3 floor, side and end
walls) at 100 / 500 / 950 above the rig bottom with balls on them.

The drive: a pulse torque on one top hinge only while the rig swings that way (like the door-lock actuator), until
the rig bottom swings +-300; then it coasts.
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import box

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
import asm as A  # noqa: E402

BEAM, L, OT = 1219.2, 1159.2, 30.0
ZP = BEAM + 20.0                  # top axle height (frame top at 1219.2, axle 20 above)
B, b = 80.0, 60.0                 # half spacing, top / rig pivots
LV = math.sqrt(L ** 2 - (B - b) ** 2)
Z_RP = ZP - LV                    # rig pivot height at rest
Z_RB = Z_RP - 50.0                # rig bottom
Y_PAIR = 45.0                     # front / back beams at y +-45 (ESTIMATE)
KP_OFF = 25.0                     # beam centreline off the axle line (KP08 centre height + half beam; ESTIMATE)
T3 = 2.63


def tray(name, z0):
    """a flat test tray along x on the rig: ply3 floor 300 x 40, 20 mm side walls, end walls (placeholder)"""
    parts = [A.cut_poly(f"ph_{name}_floor", box(-150, -20, 150, 20), T3, A.T(0, 0, z0), color="tan")]
    for s in (-1, 1):
        parts.append(A.cut_poly(f"ph_{name}_side{'LR'[s > 0]}", box(-150, 0, 150, 22), T3,
                                A.T(0, s * 20 + (0 if s < 0 else T3), z0) @ A.R("x", 90), color="tan"))
        # end wall: outline 40 wide x 22 tall, its sheet thickness along x (local x -> y, local y -> up, local z -> x)
        parts.append(A.cut_poly(f"ph_{name}_end{'LR'[s > 0]}", box(-20, 0, 20, 22), T3,
                                A.frame((150 if s > 0 else -150 - T3, 0, z0), (0, 1, 0), (0, 0, 1)), color="tan"))
    return parts


def build(balls_per_tray=2):
    a = A.Assembly("pendulum_fourbar")
    a.add(A.ground("floor", size=(3000, 3000, 10)))
    # frame top: two 2020 crosspieces along x at y = +-(Y_PAIR + 30), top face at 1219.2 (placeholder layout)
    for s in (-1, 1):
        y = s * (Y_PAIR + 40)
        a.add(A.beam2020(f"ph_frame_x{'FB'[s > 0]}", 400, A.T(-200, y, BEAM - 10) @ A.R("y", 90)))
        a.fixed(f"ph_frame_x{'FB'[s > 0]}", "floor", "frame uprights (not modelled)")
        a.allow(f"ph_frame_x{'FB'[s > 0]}", "floor", "")
    # top axles along y, held in SK8 blocks on the crosspieces
    for sx in (-1, 1):
        ax = f"axle_top{'LR'[sx > 0]}"
        a.add(A.rod(ax, 8.0, 2 * (Y_PAIR + 52), A.T(sx * B, -(Y_PAIR + 52), ZP) @ A.R("x", -90)))
        for s in (-1, 1):
            sk = f"ph_SK8_top{'LR'[sx > 0]}{'FB'[s > 0]}"
            a.add(A.box_part(sk, (42, 14, 33), A.T(sx * B - 21, s * (Y_PAIR + 40) - 7, BEAM), color="0.35"))
            a.fixed(sk, f"ph_frame_x{'FB'[s > 0]}", "SK8 bolted on the crosspiece")
            a.fixed(ax, sk, "axle clamped in the SK8")
            a.allow(ax, sk, "axle in the SK8 bore")
            a.allow(sk, f"ph_frame_x{'FB'[s > 0]}", "SK8 base on the crosspiece")
    # the rig: yoke (2020 along x at the pivot height) + 3 uprights + ballast, bottom axles along y
    a.add(A.beam2020("ph_rig_yoke", 360, A.T(-180, 0, Z_RP - 25) @ A.R("y", 90)))
    for i, x in enumerate((-170, 170)):
        a.add(A.beam2020(f"ph_rig_up{i}", 1000, A.T(x, 0, Z_RB)))
        a.fixed(f"ph_rig_up{i}", "ph_rig_yoke")
        a.allow(f"ph_rig_up{i}", "ph_rig_yoke", "")
    ballast = 3.44 - 2 * 0.5 - 0.36 * 0.5 - 3 * 0.15    # rig 3.44 kg less the drawn 2020s and trays (estimates)
    a.add(A.box_part("ph_rig_ballast", (40, 40, 100), A.T(-20, 30, Z_RB + 450), density=ballast / (40 * 40 * 100)))
    a.fixed("ph_rig_ballast", "ph_rig_yoke", "balls, M5s, wood, lift (lumped)")
    for sx in (-1, 1):
        ax = f"axle_rig{'LR'[sx > 0]}"
        a.add(A.rod(ax, 8.0, 2 * (Y_PAIR + 20), A.T(sx * b, -(Y_PAIR + 20), Z_RP) @ A.R("x", -90)))
        a.fixed(ax, "ph_rig_yoke", "SK8s on the yoke")
        a.allow(ax, "ph_rig_yoke", "")
    for i, z in enumerate((Z_RB + 100, Z_RB + 500, Z_RB + 950)):
        for p in tray(f"tray{i}", z):
            a.add(p)
            a.fixed(p.name, "ph_rig_yoke", "tray on the rig")
            for u in range(2):
                a.allow(p.name, f"ph_rig_up{u}", "tray bolted to the uprights (placeholder)")
        for p in a.parts.values():
            if p.name.startswith(f"ph_tray{i}_"):
                for q in a.parts.values():
                    if q.name.startswith(f"ph_tray{i}_") and q.name < p.name:
                        a.allow(p.name, q.name, "tray corners")
        for k in range(balls_per_tray):
            bn = f"ball_t{i}_{k}"
            a.add(A.ball(bn, (-15 + 30 * k, 0, z + T3 + 19.05 / 2 + 0.01)))
    # the 4 links: beams offset KP_OFF outward from the axle line, rotating on the top axles, carrying the rig axles
    for sx in (-1, 1):
        top = np.array([sx * B, 0, ZP]); bot = np.array([sx * b, 0, Z_RP])
        d = (top - bot) / np.linalg.norm(top - bot)                 # up the link
        n = np.array([sx * d[2], 0, -sx * d[0]])                     # outward, in the swing plane
        for sy in (-1, 1):
            nm = f"beam{'LR'[sx > 0]}{'FB'[sy > 0]}"
            base = bot - d * (BEAM - L - OT) + n * KP_OFF + np.array([0, sy * Y_PAIR, 0])
            a.add(A.beam2020(nm, BEAM, A.frame(base, n, [0, 1, 0]) @ A.R("y", 0) @ _z_along(d, n)))
            a.hinge(nm, f"axle_top{'LR'[sx > 0]}", top + [0, sy * Y_PAIR, 0], (0, 1, 0), why="KP08 on the top axle")
            a.hinge(nm, f"axle_rig{'LR'[sx > 0]}", bot + [0, sy * Y_PAIR, 0], (0, 1, 0), why="KP08 on the rig axle")
    return a


def _z_along(d, n):
    """rotation taking the beam's local z to the link direction d (pose built by frame(base, n, y))"""
    # frame(base, n, y) has local x = n, local y = y, local z = n x y; turn so local z -> d
    zf = np.cross(n, [0, 1, 0])
    ang = math.degrees(math.atan2(np.cross(zf, d) @ np.array([0, 1, 0]), zf @ d))
    return A.R("y", ang)


NOTES = [
    "Links, axle positions, masses: real (bar48_sweep.py, top pivots 160 apart). Everything named ph_* is a "
    "PLACEHOLDER (no cut files for the stream-1 rig yet): this assembly can't gate a cut until they are real part files.",
    "Drive: 3 N m on one top hinge, only within +-0.04 rad of hanging and in the direction of motion (like the "
    "door-lock actuator's push), until the rig bottom first swings 300 out; then it coasts.",
]


def dynamic(a):
    """spec for run.py: pump up, coast, and follow the balls in the rig's frame"""
    state = {"hit": False}

    def make_control(m, info):
        j = m.joint("hinge_beamLF_axle_topL").id
        dof, qa = m.jnt_dofadr[j], m.jnt_qposadr[j]
        rig = m.body(info["names"][info["gid"]["ph_rig_yoke"]]).id

        def control(m, d):
            d.qfrc_applied[dof] = 0.0
            xb = (d.xmat[rig].reshape(3, 3) @ np.array([0, 0, Z_RB * 1e-3]) + d.xpos[rig])[0]
            if abs(xb) >= 0.300:
                state["hit"] = True
            if not state["hit"] and abs(d.qpos[qa]) < 0.04:
                d.qfrc_applied[dof] = 3.0 * np.sign(d.qvel[dof])
        return control

    def analyse(res, a):
        m, info = res["model"], res["info"]
        rig = m.body(info["names"][info["gid"]["ph_rig_yoke"]]).id
        ts = np.array([f[0] for f in res["frames"]])
        xb = np.array([(f[2][rig].reshape(3, 3) @ np.array([0, 0, Z_RB * 1e-3]) + f[1][rig])[0] * 1000 for f in res["frames"]])
        t_hit = next((t for t, x in zip(ts, xb) if abs(x) >= 299), None)
        lines = ["## Balls on the flat test trays (rig frame)", "",
                 f"Rig bottom first reached 300 out at t {t_hit} s; peak swing after that "
                 f"{np.abs(xb[ts >= (t_hit or 0)]).max():.0f} mm." if t_hit else
                 f"Rig bottom never reached 300 (peak {np.abs(xb).max():.0f} mm): pump longer or harder.", "",
                 "| ball | tray height | local x range while coasting (mm) | end-to-end crossings | final local x |", "|---|---|---|---|---|"]
        notes = []
        for n, pts in res["paths"].items():
            P = np.array(pts)
            loc = np.array([f[2][rig].reshape(3, 3).T @ (p - f[1][rig] * 1000) for f, p in zip(res["frames"], P)])
            sel = ts >= (t_hit or ts[-1])
            x = loc[sel, 0] if sel.any() else loc[-1:, 0]
            side, cross = 0, 0
            for v in x:
                s = 1 if v > 100 else (-1 if v < -100 else 0)
                if s and side and s != side:
                    cross += 1
                if s:
                    side = s
            lines.append(f"| {n} | {loc[0, 2] - Z_RB:.0f} | {x.min():+.0f} .. {x.max():+.0f} | {cross} | {loc[-1, 0]:+.0f} |")
        lines += ["", "Ends of the trays are at +-150 (a ball touching an end wall sits at +-140.5). A crossing = the ball "
                  "went from beyond -100 to beyond +100 or back."]
        return "\n".join(lines), notes

    return {"seconds": 30.0, "make_control": make_control, "analyse": analyse, "gif_from": 24.0}
