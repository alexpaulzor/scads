#!/usr/bin/env python3
"""Pendulum ring lift: M's stroke from a link, for the single-pivot rig (2026-12-21 build).

The rig (F) hangs from one pivot O and swings +-TH. A tee off M puts a pin E across from the rig's centre line (in the
swing plane) and H below O. A link of length L hangs the pin from a fixed anchor straight above it (rig at rest), so it
carries M's weight in tension. As the rig swings, M slides along F by s(theta):

    s(theta) ~= -E theta - (H/2)(1 - H/L) theta^2           (small-angle; theta in rad, s + = M up the rig)

  * the E term is the stroke. Solved exactly (below), with L = H it comes out S = 2 E sin(TH) to within 0.1,
    so E = S / (2 sin TH)
  * the theta^2 term lifts M equally at both ends (M overshoots, then comes back) unless L = H, i.e. the ANCHOR AT THE
    PIVOT'S HEIGHT, E to the side of it. Then M's slide is (nearly) proportional to the swing, monotonic, centred.
  * mid-stroke height (rings midway, B = P/2) is set by the link length / anchor height; stroke by E only.

    python3 marbles/clock/lift_link_math.py [S] [TH] [H] [L]
"""
import math
import sys


def slide(th, e, h, l):
    """exact: s such that the pin (rig coords (e, -h + s), turned th about O) is l from the anchor (e, l - h)"""
    c, s_ = math.cos(th), math.sin(th)
    lo, hi = -0.5 * h - 200, 0.5 * h + 200

    def err(s):
        px, pz = e * c + (h - s) * s_, e * s_ - (h - s) * c
        return math.hypot(px - e, pz - (l - h)) - l
    for _ in range(100):
        m = (lo + hi) / 2
        if err(lo) * err(m) <= 0:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


def profile(e, h, l, th_max, n=200):
    ss = [slide(math.radians(th_max) * (2 * i / n - 1), e, h, l) for i in range(n + 1)]
    end = ss[0] - ss[-1]                         # end to end
    over = max(max(ss) - ss[0], ss[-1] - min(ss))   # M passing its end position and coming back
    return end, max(ss) - min(ss), over


def e_for(S, h, l, th_max):
    lo, hi = 1.0, 500.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if profile(m, h, l, th_max, 60)[0] < S else (lo, m)
    return (lo + hi) / 2


def main():
    a = [float(x) for x in sys.argv[1:]]
    S = a[0] if a else 75.0
    if len(a) >= 4:
        _, th, h, l = a[:4]
        e = e_for(S, h, l, th)
        end, tot, over = profile(e, h, l, th)
        print(f"stroke {S}: swing +-{th} deg, pin {h} below pivot, link {l} -> E = {e:.1f}  (overshoot {over:.2f})")
        return
    print(f"E (pin across from the rig's centre line) for a {S:.0f} stroke, link anchored at the pivot's height (L = H):")
    print("swing +-deg  " + "  ".join(f"{t:>6}" for t in (6, 8, 10, 12, 15, 18, 20)))
    for h in (50, 150, 400):
        print(f"H = L = {h:<4} " + "  ".join(f"{e_for(S, h, h, t):6.1f}" for t in (6, 8, 10, 12, 15, 18, 20)))
    print("\nWhy L = H: overshoot at each end (M goes past its end position and back) with H = 150, E for 75 at +-12:")
    for l in (75, 100, 150, 250, 600):
        e = e_for(S, 150, l, 12)
        end, tot, over = profile(e, 150, l, 12)
        print(f"  L {l:4}: E {e:5.1f}, overshoot {over:5.2f}")


if __name__ == "__main__":
    main()
