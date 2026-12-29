"""Chain loop on F for the frame-fixed 68T drive (2026-12-29). Sprockets in F's frame (x across, z up, origin at the
pendulum pivot = the frame 68T's centre). dir +1 = chain runs CCW round it, -1 = CW. Computes the tangent spans, wrap
angles, loop length (in pitches) and span-to-sprocket clearances.
    python3 marbles/clock/chain_loop.py"""
import math
import numpy as np

P = 12.7
def pr(n): return P / (2 * math.sin(math.pi / n))
TIP = 3.6                                   # tip above the pitch circle (approx.)


def tangent(c1, r1, d1, c2, r2, d2):
    """outgoing point on 1, incoming point on 2, for the chain leaving 1 and arriving at 2."""
    c1, c2 = np.array(c1, float), np.array(c2, float)
    v = c2 - c1; L = np.linalg.norm(v); a1, a2 = d1 * r1, d2 * r2
    k = (a1 - a2) / L
    if abs(k) > 1: raise ValueError("overlap")
    base = math.atan2(v[1], v[0]); off = math.acos(k)
    for s in (1, -1):
        n = np.array([math.cos(base + s * off), math.sin(base + s * off)])
        p1, p2 = c1 + a1 * n, c2 + a2 * n
        t = p2 - p1
        if np.dot(t, np.array([-n[1], n[0]])) > 0:     # travel = rot90(n) for either sense (outward normal = d*n)
            return p1, p2
    raise ValueError("no tangent")


def loop(sp):
    """sp: list of (name, centre, radius, dir). Returns spans, wraps (deg), length (mm)."""
    n = len(sp); spans = []
    for i in range(n):
        a, b = sp[i], sp[(i + 1) % n]
        spans.append(tangent(a[1], a[2], a[3], b[1], b[2], b[3]))
    wraps, length = {}, 0.0
    for i in range(n):
        nm, c, r, d = sp[i]
        pin, pout = spans[i - 1][1], spans[i][0]
        a_in = math.atan2(pin[1] - c[1], pin[0] - c[0]); a_out = math.atan2(pout[1] - c[1], pout[0] - c[0])
        w = (a_out - a_in) * d % (2 * math.pi)
        wraps[nm] = math.degrees(w); length += w * r + np.linalg.norm(spans[i][1] - spans[i][0])
    return spans, wraps, length


def seg_dist(p, a, b):
    p, a, b = map(np.array, (p, a, b)); t = np.clip(np.dot(p - a, b - a) / np.dot(b - a, b - a), 0, 1)
    return np.linalg.norm(p - (a + t * (b - a)))


if __name__ == "__main__":
    import sys
    XP = float(sys.argv[1]) if len(sys.argv) > 1 else 15.5
    R68, R15 = pr(68), pr(15)
    zs = math.sqrt(266 ** 2 - (XP + 19.5) ** 2); pitch = 2 * zs - 12; DT = 185.0
    T, B = (XP, -DT), (XP, -DT - pitch)
    print(f"XP {XP}: pitch {pitch:.1f}, top arm at {DT}, bottom at {DT + pitch:.1f}; 68T pr {R68:.2f}, 15T pr {R15:.2f}")
    print(f"68T-to-top-15T tip gap {math.dist((0, 0), T) - R68 - R15 - 2 * TIP:.1f}")
    # candidate: 68T CW over its top; right strand down to B (CW, round its bottom); up to T wrapped CCW (opposite
    # sense = the other side's arm), via idler I under-left of T, back to the 68T's left side.
    for ix, iz in [(-60, -260), (-70, -300), (-50, -330), (-80, -240)]:
        I = (ix, iz)
        sp = [("68T", (0, 0), R68, -1), ("B", B, R15, -1), ("I", I, R15, -1), ("T", T, R15, 1)]
        try:
            spans, wraps, L = loop(sp)
        except ValueError as e:
            print(I, e); continue
        cl = min(seg_dist(c, *s) - r - TIP - 6 for nm, c, r, d in sp for s in spans
                 if not (np.allclose(s[0], 0) and False) and all(np.linalg.norm(np.array(q) - c) > r + 1 for q in s))
        print(f"idler {I}: wraps " + ", ".join(f"{k} {v:.0f}" for k, v in wraps.items()) + f"; length {L:.0f} = {L / P:.1f} pitches; min span-to-other-sprocket clearance {cl:.1f}")
