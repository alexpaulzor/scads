#!/usr/bin/env python3
"""Rocking-disc feeder, layout B (Alex OK'd 2026-12-22: queue from the M side, M's 2040 shortened, F walls trimmed).
Lift frame, mm: x across (lanes +-27), y F -> M (F walls y -2.63..5.26 incl. strip, M ext plies y 30..35.3), z 0 = F0.

The disc (one ply, y 6.28..8.91, on an M3 axle at (0, ZA)) rocks psi = atan(s / D), D = R_S * E / Ln, so its socket
hovers over the nub at mid-stroke and ends at the lanes (psi -> +-85..87). The ball sits in the socket (a 15 hole) on the
disc's F-side face, pulled -y by a hard-drive magnet on the disc's back (radial, gap stack tunable). The disc is driven
by an M3 pin at radius PIN_R straight below the axle, running in an S-shaped slot in a plate on M (in front of
M's 2040). The axle hangs from a plate screwed to the F walls' outer faces. M's lowest rings pick the ball out of the
socket at the lanes (asymmetric heights: +x lane picks at s +PICK_S, -x lane at s -PICK_S).

    python3 marbles/clock/rock_disc_parts.py          # derived numbers + clearance sweep"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

R, T, RW = 9.525, 2.63, 1.025
E, PEND_L, F_BOT0 = 192.0, 1050.0, -25.0
PIV = F_BOT0 + PEND_L
C = dict(
    ZA=-24.0,             # disc axle z (x 0); above F's old bottom, between the F walls (M's 2040 shortened above)
    R_S=27.1,             # socket centre radius: x 27.0..27.06 at the lane ends for swings 277..440
    LIFT=2.5,             # the nub ball sits this far under the hovering socket: the magnet lifts it up and -y
    HOLE=7.5,             # socket hole radius (one ply): ball seats 3.65 deep, centre y SEAT_Y
    SEAT_Y=14.78,         # seated ball centre y = the F cup's (M's rings pick it as they pick from F cups)
    PIN_R=10.0, SLOT_W=3.4,
    MAG_L=32.0, MAG_W=13.0, MAG_T=5.3,       # hard-drive arc magnet + its trimmed bracket, laid RADIALLY behind the socket
    F_WALL_BOT=-16.0,     # F walls trimmed up to here (were -25): clears the magnet at the lane ends
    PICK_S=13.0,          # M's entry rings meet the delivered ball at s +-PICK_S
    STOP_ANG=45.0,        # the nub's stop touches the ball this far under its equator
    M2040_BOT=80.0,       # M's 2040 bottom at mid-stroke (was ~-20)
    SWING_MIN=277.0, SWING_MAX=440.0,
)


def derived(c=C):
    d = {}
    face = c["SEAT_Y"] - math.sqrt(R * R - c["HOLE"] ** 2)
    d["FACE_Y"] = face                                  # disc's ball-side face
    d["DISC_Y"] = (face - T, face)
    d["MAG_Y"] = (0.5, 0.5 + c["MAG_T"])                # back of the disc: bracket + magnet (gap stack goes between)
    d["NUB"] = np.array([0.0, face + R, c["ZA"] - c["R_S"] - c["LIFT"]])     # waiting ball: touching the face
    ln = PIV - (c["ZA"] - c["R_S"])
    d["D"] = c["R_S"] * E / ln
    d["S_MIN"] = E * math.tan(math.asin(c["SWING_MIN"] / PEND_L))
    d["S_MAX"] = E * math.tan(math.asin(c["SWING_MAX"] / PEND_L))
    psi = lambda s: math.atan2(s, d["D"])
    d["psi"] = psi
    pe = psi(d["S_MIN"])
    d["ZB"] = c["ZA"] - c["R_S"] * math.cos(pe)         # delivered ball z (277; higher swings ~0.5 higher)
    pk = psi(c["PICK_S"])
    zpick = c["ZA"] - c["R_S"] * math.cos(pk)
    d["X_PICK"] = c["R_S"] * math.sin(pk)
    d["RING_E"] = {+1: zpick - 8.44 - c["PICK_S"], -1: zpick - 8.44 + c["PICK_S"]}   # entry ring z at mid-stroke
    d["TOP_277"] = zpick + d["S_MIN"] - c["PICK_S"]     # +x ball's highest at 277 (needs > F0 cup 8.44 + 3)
    d["TOP_277_m"] = zpick + d["S_MIN"] + c["PICK_S"]
    d["STOP_TOP"] = d["NUB"][2] - R * math.sin(math.radians(c["STOP_ANG"]))
    d["STOP_Y"] = d["NUB"][1] - R * math.cos(math.radians(c["STOP_ANG"]))
    return d


def slot_curve(c=C, n=400):
    """the slot in M's plate (M frame at mid-stroke): pin at radius PIN_R straight below the axle at psi 0"""
    d = derived(c)
    ps = np.linspace(-math.radians(87.5), math.radians(87.5), n)
    x = c["PIN_R"] * np.sin(ps)
    z = c["ZA"] - c["PIN_R"] * np.cos(ps) - d["D"] * np.tan(ps)
    return np.column_stack([x, z])


def box(x0, x1, y0, y1, z0, z1, dd=1.5):
    g = [np.arange(a, b + dd / 2, dd) if b - a > dd else np.array([a, b]) for a, b in ((x0, x1), (y0, y1), (z0, z1))]
    X, Y, Z = np.meshgrid(*g, indexing="ij")
    P = np.column_stack([X.ravel(), Y.ravel(), Z.ravel()])
    on = np.zeros(len(P), bool)
    for k, a in enumerate(g):
        on |= np.isclose(P[:, k], a[0]) | np.isclose(P[:, k], a[-1])
    return P[on]


def ring(xc, hy, z, sy=-1, fold=0.0, n=72):
    """hoop of radius 10 hinged at (., hy, z) reaching sy in y, folded up by fold deg"""
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    ly = 10 - 10 * np.cos(a)
    f = math.radians(fold)
    return np.column_stack([xc + 10 * np.sin(a), hy + sy * ly * math.cos(f), z + ly * math.sin(f)])


def disc_parts(c, d, psi):
    """rig-F parts that turn with the disc: (name, points, radius)"""
    rot = lambda P: np.column_stack([P[:, 0] * math.cos(psi) - (P[:, 2] - c["ZA"]) * math.sin(psi) * -1 * -1
                                     if False else P[:, 0], P[:, 1], P[:, 2]])
    cs, sn = math.cos(psi), math.sin(psi)

    def turn(P):                                        # psi > 0 swings the socket toward +x
        x, z = P[:, 0], P[:, 2] - c["ZA"]
        return np.column_stack([x * cs - z * sn, P[:, 1], c["ZA"] + x * sn + z * cs])
    y0, y1 = d["DISC_Y"]
    out = []
    # disc ply: an arm from the axle boss down to a C around the socket (open below the socket's centre)
    pts = []
    for zz in np.arange(-c["R_S"], 10.1, 1.5):
        for xx in np.arange(-12, 12.1, 1.5):
            r = math.hypot(xx, zz + c["R_S"])
            if (zz >= -c["R_S"] and r >= c["HOLE"] and (abs(xx) <= 7 or r <= c["HOLE"] + 3.5)
                    and math.hypot(xx, zz) <= 12.5 + (0 if zz > -8 else 99)):
                pts += [(xx, y0, c["ZA"] + zz), (xx, y1, c["ZA"] + zz)]
    out.append(("disc ply", turn(np.array(pts)), 0.0))
    m0, m1 = d["MAG_Y"]
    out.append(("magnet+bracket", turn(box(-c["MAG_W"] / 2 - 1.5, c["MAG_W"] / 2 + 1.5, m0, m1,
                                            c["ZA"] - c["R_S"] - c["MAG_L"] / 2, c["ZA"] - c["R_S"] + c["MAG_L"] / 2)), 0.0))
    pin = np.array([(0.0, yy, c["ZA"] - c["PIN_R"]) for yy in np.arange(-12.0, y1 + 0.1, 0.5)])
    out.append(("pin (M3)", turn(pin), 1.5))
    ball = np.array([[0.0, c["SEAT_Y"], c["ZA"] - c["R_S"]]])
    out.append(("carried ball", turn(ball), R))
    return out


def rig_f(c, d):
    out = []
    for sx in (1, -1):
        out.append(("F wall (trimmed)", box(sx * 12 if sx > 0 else -64, 64 if sx > 0 else -12, -T, T,
                                            c["F_WALL_BOT"], 20), 0.0))
        out.append(("F strip", box(sx * 24.1 if sx > 0 else -29.9, 29.9 if sx > 0 else -24.1, T, 2 * T,
                                   c["F_WALL_BOT"], 20), 0.0))
        out.append(("F0 ring", ring(sx * 27, 1.075, 0.0, sy=+1), RW))
    # axle hanger: in front of the F walls (y -5.26..-2.63): boss r 8 + bridge up to the walls (z F_WALL_BOT..+?)
    hz0 = c["ZA"] - 8
    hang = [p for p in box(-40, 40, -2 * T, -T, hz0, c["F_WALL_BOT"] + 12)
            if p[2] >= c["ZA"] or math.hypot(p[0], p[2] - c["ZA"]) <= 8]
    out.append(("axle hanger", np.array(hang), 0.0))
    return out


def rig_m(c, d, s, folds=(0.0,)):
    out = [("M 2040 (shortened)", box(-10, 10, -10, 30, c["M2040_BOT"] + s, c["M2040_BOT"] + 60 + s), 0.0),
           ("M ext plies", box(-48, 48, 30, 30 + 2 * T, -70 + s, 0 + s), 0.0),
           ("slot plate", box(-16, 16, -12.63 - 0.0, -10, c["ZA"] - 95 + s, c["M2040_BOT"] + 20 + s), 0.0)]
    for sx in (1, -1):
        for zr in (d["RING_E"][sx], 25.0):
            for f in folds:
                out.append((f"M ring {'+x' if sx > 0 else '-x'} {zr:.0f} f{f:g}", ring(sx * 27, 31.555, zr + s, sy=-1, fold=f), RW))
    return out


def fixed(c, d):
    nub = d["NUB"]
    hc = 9.0
    top = nub[2] - hc
    out = [("chute 2020", box(-10, 10, d["STOP_Y"], 200, top - 20, top), 0.0),
           ("nub stop", box(-8, 8, d["STOP_Y"] - T, d["STOP_Y"], top - 20, d["STOP_TOP"]), 0.0)]
    for k in range(4):
        out.append((f"ball {k}", np.array([[0, nub[1] + 2 * R * k, nub[2] + 2 * R * k * math.tan(math.radians(3))]]), R))
    return out


def mind(A, ra, B, rb):
    best = 1e9
    for i in range(0, len(A), 400):
        dd = np.min(np.linalg.norm(A[i:i + 400, None, :] - B[None, :, :], axis=2))
        best = min(best, dd)
    return best - ra - rb


def sweep(c=C):
    d = derived(c)
    res = {}

    def note(k, v, at):
        if v < res.get(k, (1e9,))[0]:
            res[k] = (v, at)
    F = rig_f(c, d)
    for s in np.concatenate([np.linspace(-d["S_MAX"], d["S_MAX"], 61), np.linspace(-20, 20, 21)]):
        psi = d["psi"](s)
        D_ = disc_parts(c, d, psi)
        M = rig_m(c, d, s, folds=(0.0, 72.75))
        for nd, P, r in D_:
            for nf, Q, q in F + [m for m in M if not (nd == "pin (M3)" and m[0] == "slot plate")]:
                if nd == "carried ball" and ("M ring" in nf):
                    continue                              # the rings are meant to take it
                if nd == "carried ball" and nf == "F0 ring":
                    continue
                note(f"{nd} vs {nf.split(' f')[0]}", mind(P, r, Q, q), f"s {s:+.0f}")
        for nf, Q, q in F:
            if nf in ("axle hanger", "F wall (trimmed)", "F strip"):
                for nm, P, r in M:
                    if nm.startswith("M ext") or nm.startswith("M 2040") or nm.startswith("slot"):
                        note(f"{nm} vs {nf}", mind(P, r, Q, q), f"s {s:+.0f}")
    # rig vs fixed near mid-swing (the rig is far from the nub otherwise)
    Fx = fixed(c, d)
    for th in np.linspace(-0.05, 0.05, 41):
        s = -E * math.tan(th)
        psi = d["psi"](s)
        cs, sn = math.cos(th), math.sin(th)

        def world(P):
            return np.column_stack([cs * P[:, 0] + sn * (PIV - P[:, 2]), P[:, 1],
                                    PIV - (cs * (PIV - P[:, 2]) - sn * P[:, 0])])
        parts = [(n, world(P), r) for n, P, r in disc_parts(c, d, psi) if n != "carried ball"] + \
                [(n, world(P), r) for n, P, r in rig_m(c, d, s)] + [(n, world(P), r) for n, P, r in F]
        for nf, Q, q in Fx:
            for nr, P, r in parts:
                if nf == "ball 0" and nr in ("disc ply",):
                    continue                              # the socket is meant to take it (separate check)
                note(f"{nr.split(' f')[0]} vs {nf}", mind(P, r, Q, q), f"th {math.degrees(th):+.2f}")
    return d, res


if __name__ == "__main__":
    d = derived()
    print(f"D {d['D']:.2f}  face y {d['FACE_Y']:.2f}  disc y {d['DISC_Y'][0]:.2f}..{d['DISC_Y'][1]:.2f}  nub ball "
          f"{np.round(d['NUB'], 2)}  delivered z {d['ZB']:.2f}  pick at x {d['X_PICK']:.2f}")
    print(f"entry rings (mid-stroke): +x {d['RING_E'][1]:.2f}  -x {d['RING_E'][-1]:.2f}   +x ball top at 277: "
          f"{d['TOP_277']:.1f} (F0 cup 8.44 + 3 = 11.44)  -x: {d['TOP_277_m']:.1f}")
    print(f"nub stop: face y {d['STOP_Y']:.2f}, top z {d['STOP_TOP']:.2f}")
    sl = slot_curve()
    print(f"slot on M: x {sl[:, 0].min():.1f}..{sl[:, 0].max():.1f}, z {sl[:, 1].min():.1f}..{sl[:, 1].max():.1f}")
    _, res = sweep()
    for k, (v, at) in sorted(res.items(), key=lambda kv: kv[1][0]):
        print(f"  {k:45s} {v:7.2f}  ({at})")
