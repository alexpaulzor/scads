#!/usr/bin/env python3
"""Lever drive linkage (Alex 2026-12-25). Pure kinematics, in F's frame (F rotates with the pendulum).
O = the pendulum pivot (0, 0); F hangs down -z; the pendulum swings theta = +-TH.
- Lever pivot P = (30, -D): the rod in the SK8 on F's +x face.
- The lever's cup direction psi (deg, CCW from +x in the swing plane).
- Crank: a pin on the sister 1515 at radius C from P, at angle psi + DELTA.
- Drive link L from the crank pin to a pin Q fixed to the FRAME. In F's frame Q circles O by -theta.
That makes a 4-bar O-Q-pin-P: the input is the pendulum's swing, the output is the lever. Same-side levers copy the
master through a parallelogram coupler (equal cranks, a bar between the pins). The other side runs the mirror image
(antiphase) from its own frame pin.
Targets (Alex):
- bottom = the cup next to F, ready at the shelf: psi 257.2;
- top = the cup past F so F strips the ball: psi 94.3 (OK 91.2..97.4);
- uneven stroke, about 163 deg for a 40 deg pendulum swing.
    python3 marbles/clock/lever_linkage.py [D]"""
import math, sys
import numpy as np
from scipy.optimize import differential_evolution

TH = 20.0
PSI_BOT, PSI_TOP = 257.2, 94.3
D = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
P = np.array([30.0, -D])


def rot(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def solve(x, ths):
    """psi along the swing, plus transmission angles (deg). x = (qx, qz, C, L, DELTA, branch)"""
    qx, qz, C, L, dl, br = x
    out, mu = [], []
    prev = None
    for th in ths:
        Q = rot(np.array([qx, qz]), -th)
        d = np.linalg.norm(Q - P)
        if d > C + L or d < abs(C - L) or d == 0:
            return None, None
        a = math.acos((C * C + d * d - L * L) / (2 * C * d))        # angle at P between PQ and the crank
        base = math.atan2(Q[1] - P[1], Q[0] - P[0])
        cands = [base + a, base - a]
        if prev is None:
            ang = cands[0] if br > 0 else cands[1]
        else:
            ang = min(cands, key=lambda c: abs((c - prev + math.pi) % (2 * math.pi) - math.pi))
        prev = ang
        pin = P + C * np.array([math.cos(ang), math.sin(ang)])
        u, v = pin - P, pin - Q
        mu.append(math.degrees(math.acos(abs(np.dot(u, v)) / (np.linalg.norm(u) * np.linalg.norm(v)))))
        out.append(math.degrees(ang) - dl)
    ps = np.unwrap(np.radians(out))
    return np.degrees(ps), np.array(mu)


def cost(x):
    ths = np.linspace(-TH, TH, 41)
    ps, mu = solve(x, ths)
    if ps is None:
        return 1e6
    # A: theta -TH -> bottom, +TH -> top (B is the mirror)
    e1 = ((ps[0] - PSI_BOT + 180) % 360 - 180)
    span = ps[0] - ps[-1]
    e2 = span - (PSI_BOT - PSI_TOP)
    mono = np.sum(np.clip(np.diff(ps), 0, None))                   # psi must only fall as theta rises
    slope = np.abs(np.diff(ps)) / (2 * TH / 40)
    lin = max(0, slope.max() / (abs(span) / (2 * TH)) - 2.0)        # no part faster than 2x the mean rate
    return e1 ** 2 + e2 ** 2 + 50 * mono + 200 * lin ** 2 + 5 * max(0, 30 - mu.min()) ** 2


if __name__ == "__main__":
    best = None
    for br in (1, -1):
        bounds = [(-250, 250), (-D - 250, 150), (20, 70), (30, D + 300), (0, 360), (br, br)]
        r = differential_evolution(cost, bounds, seed=1, maxiter=300, tol=1e-8, polish=True)
        if best is None or r.fun < best.fun:
            best = r
    x = best.x
    ths = np.linspace(-TH, TH, 9)
    ps, mu = solve(x, ths)
    print(f"D {D}: frame pin Q ({x[0]:.1f}, {x[1]:.1f}) from the pendulum pivot (pendulum at rest), crank C {x[2]:.1f} "
          f"at psi+{x[4]:.1f}, link L {x[3]:.1f}; cost {best.fun:.3f}")
    for th, p, m in zip(ths, ps, mu):
        print(f"  theta {th:+5.1f}: psi {p % 360:6.1f}  transmission {m:5.1f}")
    for f in (0.9, 1.1):
        ps2, mu2 = solve(x, np.linspace(-TH * f, TH * f, 41))
        if ps2 is None:
            print(f"  swing x{f}: linkage locks (no solution)")
        else:
            print(f"  swing x{f}: bottom {ps2[0] % 360:.1f}, top {ps2[-1] % 360:.1f}, min transmission {mu2.min():.1f}")
