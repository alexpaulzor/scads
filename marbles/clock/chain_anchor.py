"""Does the 68T need to exist? (Alex 2026-12-30: anchor the chain to the top bar instead.)
Chain on F: right frame anchor -> bottom 15T (CW) -> idler (CW) -> top 15T (CCW) -> left frame anchor; layout as in
chain_loop.py. Compares: ARC (chain lies on a frame arc r137.5 = the 68T) with POINT anchors at height zA above the pivot
on the same radius. Tight right strand sets the bottom arm's turn, the left strand sets the slack to take up.
    python3 chain_anchor.py"""
import math
import numpy as np
import chain_loop as CL
R, r = CL.pr(68), CL.pr(15)
XP, DT, DB, I = 15.5, 185.0, 700.4, (-60.0, -260.0)


def rot(p, th):
    c, s = math.cos(th), math.sin(th); return np.array([p[0]*c - p[1]*s, p[0]*s + p[1]*c])


def strand(A, C, d, out):
    """free length + wrapped arc change: chain from fixed point A onto sprocket C (radius r, sense d)"""
    p = CL.tangent(A, 1e-9, 1, C, r, d) if out else CL.tangent(C, r, d, A, 1e-9, 1)
    q = p[1] if out else p[0]
    return np.linalg.norm(np.array(A) - q), math.atan2(q[1]-C[1], q[0]-C[0])


def run(zA):
    x = math.sqrt(R*R - zA*zA)
    def Ls(th):
        AR, AL = rot((x, zA), -th), rot((-x, zA), -th)   # frame points seen from F
        lr, ar = strand(AR, (XP, -DB), -1, True)
        ll, al = strand(AL, (XP, -DT), +1, False)
        return lr + r*ar, ll + r*al, lr, ll             # right: wrap CW from ar; left: wrap CCW ends at al
    z = Ls(0.0); out = []
    for deg in (-22, -20, -15, -10, -5, 0, 5, 10, 15, 20, 22):
        v = Ls(math.radians(deg)); dr, dl = v[0]-z[0], v[1]-z[1]
        out.append((deg, math.degrees(dr/r), math.degrees(-dl/r), dr+dl))
    return x, out


if __name__ == "__main__":
    print(f"68T r {R:.1f}, 15T r {r:.2f}, exact gain {R/r:.3f}")
    for zA in (0, 20, 50):
        x, o = run(zA); print(f"\npoint anchors at x +-{x:.1f}, {zA} above the pivot")
        for d, a, b, s in o:
            print(f"  swing {d:+4d}: bottom arm {a:+7.1f}, top arm {b:+7.1f} (68T gives {d*R/r:+7.1f}), path change {s:+6.2f} mm")
