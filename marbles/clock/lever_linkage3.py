#!/usr/bin/env python3
"""Two-stage lever drive with HARD STOPS + a SPRUNG last link (Alex 2026-12-25: "add stops and spring").
Stops on the arm at psi 257.2 (bottom: the cup at F, ready at the shelf) and 94.3 (top: the cup past F, F strips).
The rigid geometry (lever_linkage2.solve) over-drives past both stops from |theta| = TH_REACH on, so a swing between
TH_REACH and 20 always lands the arm on its stops. While the arm sits on a stop, the last link (L2) stretches or
squeezes; that's the spring's travel (reported).
Constraints:
- frame pin near the pendulum pivot height (clear of the arm sweeps);
- the rocker on F between the pivot and the arm;
- transmission >= 35 deg until the stop is reached.
    python3 marbles/clock/lever_linkage3.py [D] [SIDE: 1 = A, -1 = B] [TH_REACH]"""
import math, sys
import numpy as np
from scipy.optimize import differential_evolution
sys.argv += [] if len(sys.argv) > 1 else ["300"]
D = float(sys.argv[1]); SIDE = int(sys.argv[2]) if len(sys.argv) > 2 else 1
THR = float(sys.argv[3]) if len(sys.argv) > 3 else 15.0
sys.argv = [sys.argv[0], str(D), str(THR), str(SIDE)]
import lever_linkage2 as L2

STOP_BOT, STOP_TOP, OVER = 257.2, 94.3, 6.0
P = np.array([30.0, -D])


def run(x, ths):
    ps, mu = L2.solve(x, ths)
    return ps, mu


def stretch(x, ths):
    """L2 length change while the arm is held on its stop"""
    qx, qz, mx, mz, a1, l1, a2, g, l2, c, dl, b1, b2 = x
    ps, _ = run(x, ths)
    out = []
    p1 = None
    for th, p in zip(ths, ps):
        stop = STOP_BOT if (p % 360) > 180 and abs(((p - STOP_BOT + 180) % 360) - 180) < 60 else STOP_TOP
        past = ((p % 360) > STOP_BOT) if stop == STOP_BOT else ((p % 360) < STOP_TOP)
        if not past:
            out.append(0.0); continue
        Q = L2.rot(np.array([qx, qz]), -th)
        r1, _ = L2.fourbar(np.array([mx, mz]), a1, Q, l1, p1, b1); p1 = r1
        tip2 = np.array([mx, mz]) + a2 * np.array([math.cos(r1 + math.radians(g)), math.sin(r1 + math.radians(g))])
        pin = P + c * np.array([math.cos(math.radians(stop + dl)), math.sin(math.radians(stop + dl))])
        out.append(np.linalg.norm(pin - tip2) - l2)
    return np.array(out)


def cost(x):
    ths = np.linspace(-20, 20, 81)
    ps, mu = run(x, ths)
    if ps is None:
        return 1e6
    if SIDE < 0:
        ps, mu = ps[::-1], mu[::-1]
    i0, i1 = np.searchsorted(ths, -THR), np.searchsorted(ths, THR)
    bot, top = ps[i0], ps[i1]
    e = max(0, (STOP_BOT + OVER) - bot) ** 2 + max(0, top - (STOP_TOP - OVER)) ** 2
    mono = np.sum(np.clip(np.diff(ps), 0, None))
    inside = (ps < STOP_BOT) & (ps > STOP_TOP)
    tm = mu[inside].min() if inside.any() else 0
    over = max(0, ps.max() - (STOP_BOT + 40)) + max(0, (STOP_TOP - 40) - ps.min())      # don't over-drive wildly
    return e + 50 * mono + 5 * max(0, 35 - tm) ** 2 + 2 * over ** 2


if __name__ == "__main__":
    best = None
    for b1 in (1, -1):
        for b2 in (1, -1):
            bounds = [(-250, 250), (-60, 150), (-60, 60), (-D + 60, -40), (20, 80), (30, 400), (20, 80), (0, 360),
                      (30, 400), (20, 70), (0, 360), (b1, b1), (b2, b2)]
            r = differential_evolution(cost, bounds, seed=3, maxiter=300, tol=1e-9, popsize=20, polish=True)
            if best is None or r.fun < best.fun:
                best = r
    x = best.x
    names = "qx qz mx mz a1 l1 a2 g l2 c dl b1 b2".split()
    print(f"SIDE {'A' if SIDE > 0 else 'B'}, D {D}, stops reached by +-{THR}: cost {best.fun:.3f}")
    print("  " + ", ".join(f"{n} {v:.1f}" for n, v in zip(names, x)))
    ths = np.linspace(-20, 20, 81)
    ps, mu = run(x, ths)
    st = stretch(x, ths)
    for th in (-20, -16, -THR, -10, 0, 10, THR, 16, 20):
        i = int(np.argmin(abs(ths - th)))
        p = ps[i] % 360
        held = min(max(p, STOP_TOP), STOP_BOT)
        print(f"  theta {th:+5.1f}: free psi {p:6.1f} -> arm {held:6.1f}  transmission {mu[i]:5.1f}  spring {st[i]:+5.1f}")
    print(f"  spring travel: {st.min():+.1f} .. {st.max():+.1f} mm")
