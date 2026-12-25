#!/usr/bin/env python3
"""Two-stage lever drive (Alex 2026-12-25), because one 4-bar can't make 163 deg from a 40 deg swing (lever_linkage.py:
it tops out near 150 deg with 25 deg transmission, and locks at 1.1x swing).
Stage 1: frame pin Q -> link L1 -> arm A1 of an intermediate rocker on F at M (about 2x).
Stage 2: that rocker's arm A2 (at angle G from A1, same hub) -> link L2 -> the lever's crank C at P (about 2x).
F's frame as in lever_linkage.py. The targets are reached at a reduced swing TH_REACH, so a hard stop + a sprung L2
can take up a bigger swing.
    python3 marbles/clock/lever_linkage2.py [D] [TH_REACH]"""
import math, sys
import numpy as np
from scipy.optimize import differential_evolution

D = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
SIDE = int(sys.argv[3]) if len(sys.argv) > 3 else 1      # 1: arm A (theta -TH -> bottom); -1: arm B (antiphase)
THR = float(sys.argv[2]) if len(sys.argv) > 2 else 18.0
PSI_BOT, PSI_TOP = 257.2, 94.3
P = np.array([30.0, -D])


def rot(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def fourbar(piv, arm, other, link, prev, br):
    """angle of an arm (length arm, pivot piv) whose tip sits link away from the point other; continuous branch"""
    d = np.linalg.norm(other - piv)
    if d > arm + link or d < abs(arm - link) or d < 1e-9:
        return None, None
    a = math.acos(max(-1, min(1, (arm * arm + d * d - link * link) / (2 * arm * d))))
    base = math.atan2(other[1] - piv[1], other[0] - piv[0])
    c = [base + a, base - a]
    ang = (c[0] if br > 0 else c[1]) if prev is None else min(c, key=lambda q: abs((q - prev + math.pi) % (2 * math.pi) - math.pi))
    tip = piv + arm * np.array([math.cos(ang), math.sin(ang)])
    u, v = tip - piv, tip - other
    mu = math.degrees(math.acos(min(1, abs(np.dot(u, v)) / (np.linalg.norm(u) * np.linalg.norm(v)))))
    return ang, mu


def solve(x, ths):
    qx, qz, mx, mz, a1, l1, a2, g, l2, c, dl, b1, b2 = x
    Q0, M = np.array([qx, qz]), np.array([mx, mz])
    p1 = p2 = None; ps, mus = [], []
    for th in ths:
        Q = rot(Q0, -th)
        r1, m1 = fourbar(M, a1, Q, l1, p1, b1)
        if r1 is None:
            return None, None
        p1 = r1
        tip2 = M + a2 * np.array([math.cos(r1 + math.radians(g)), math.sin(r1 + math.radians(g))])
        r2, m2 = fourbar(P, c, tip2, l2, p2, b2)
        if r2 is None:
            return None, None
        p2 = r2
        ps.append(math.degrees(r2) - dl); mus.append(min(m1, m2))
    return np.degrees(np.unwrap(np.radians(ps))), np.array(mus)


def cost(x):
    ths = np.linspace(-THR, THR, 37)
    ps, mu = solve(x, ths)
    if ps is None:
        return 1e6
    if SIDE < 0:
        ps = ps[::-1]
    e1 = (ps[0] - PSI_BOT + 180) % 360 - 180
    span = ps[0] - ps[-1]
    e2 = span - (PSI_BOT - PSI_TOP)
    mono = np.sum(np.clip(np.diff(ps), 0, None))
    slope = np.abs(np.diff(ps)) / (2 * THR / 36)
    lin = max(0, slope.max() / (abs(span) / (2 * THR)) - 1.8)
    # keep the intermediate rocker on F between O and P, near F (|x| < 60)
    return e1 ** 2 + e2 ** 2 + 50 * mono + 200 * lin ** 2 + 5 * max(0, 40 - mu.min()) ** 2


if __name__ == "__main__":
    best = None
    for b1 in (1, -1):
        for b2 in (1, -1):
            bounds = [(-250, 250), (-60, 150),      # frame pin up near the pendulum pivot, clear of the lever sweeps
                       (-60, 60), (-D + 60, -40), (20, 80), (30, 400), (20, 80), (0, 360),
                      (30, 400), (20, 70), (0, 360), (b1, b1), (b2, b2)]
            r = differential_evolution(cost, bounds, seed=2, maxiter=250, tol=1e-9, popsize=20, polish=True)
            if best is None or r.fun < best.fun:
                best = r
    x = best.x
    names = "qx qz mx mz a1 l1 a2 g l2 c dl b1 b2".split()
    print(f"D {D}, targets reached at +-{THR}: cost {best.fun:.3f}")
    print("  " + ", ".join(f"{n} {v:.1f}" for n, v in zip(names, x)))
    for th in (-20, -THR, -10, 0, 10, THR, 20):
        ps, mu = solve(x, np.linspace(-THR if th < 0 else 0, th, 30) if th != 0 else [0.0])
        ps2, mu2 = solve(x, np.linspace(-THR, th, 60)) if th > -THR else solve(x, np.linspace(-THR, th, 60))
        if ps2 is None:
            print(f"  theta {th:+5.1f}: locks"); continue
        print(f"  theta {th:+5.1f}: psi {ps2[-1] % 360:6.1f}  min transmission so far {mu2.min():5.1f}")
