#!/usr/bin/env python3
"""Alex's simplest feeder (2026-12-23): a magnet on M in place of M's bottom ring. Its WORLD path, for any swing:
M's slide s = -E tan(theta) depends only on the angle, so the magnet traces the SAME path through the room at every
amplitude (only the speed differs). Find where that path dips lowest (the place for the queue), how far below F's
bottom it is there, and how fast it passes. Lift frame: z 0 = F0, F's bottom -25, pivot 1050 above F's bottom.

    python3 marbles/clock/m_magnet_kin.py [Z_MAG=-25] [X_LANE=27]"""
import math
import sys

P = dict(PEND_L=1050.0, F_BOT=-25.0, E=192.0, Z_MAG=-25.0, X_LANE=27.0, W=2 * math.pi / 2.05)


def world(c, th, x_lane):
    piv = c["F_BOT"] + c["PEND_L"]
    zr = c["Z_MAG"] - c["E"] * math.tan(th)                   # magnet in the rig frame (M slid by s)
    return (math.sin(th) * (piv - zr) + math.cos(th) * x_lane,
            piv - (math.cos(th) * (piv - zr) - math.sin(th) * x_lane), zr)


def main(c):
    for xl in (c["X_LANE"], -c["X_LANE"]):
        ths = [math.radians(a / 100) for a in range(-2500, 2501)]
        pts = [(th,) + world(c, th, xl) for th in ths]
        lo = min(pts, key=lambda p: p[2])
        th, x, z, zr = lo
        mid = world(c, 0.0, xl)
        print(f"lane x {xl:+.0f}: path lowest at theta {math.degrees(th):+.1f} deg, world x {x:+.0f}, z {z:.1f} "
              f"({z - mid[1]:+.1f} vs mid-swing), magnet {zr - c['F_BOT']:+.1f} below.. rig z {zr:.1f} "
              f"(F bottom {c['F_BOT']:.0f}), s {-c['E'] * math.tan(th):+.1f}")
        for A in (277, 360, 440):
            th0 = math.asin(A / c["PEND_L"])
            if abs(th) > th0:
                print(f"   swing {A}: never gets there"); continue
            w = c["W"]
            thd = w * math.sqrt(th0 ** 2 - th ** 2)            # small-angle-ish: theta = th0 sin(wt)
            # speed of the magnet in the world at that angle (finite difference along the path)
            e = 1e-5
            p1, p2 = world(c, th - e, xl), world(c, th + e, xl)
            v = math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / (2 * e) * thd
            print(f"   swing {A}: passes the low point at {v / 1000:.2f} m/s")
        # how long the magnet stays within 2 mm of its lowest height, at 277
        band = [p for p in pts if p[2] < z + 2.0]
        print(f"   within 2 mm of the low point over world x {band[0][1]:+.0f}..{band[-1][1]:+.0f}")


if __name__ == "__main__":
    c = dict(P)
    for a in sys.argv[1:]:
        k, v = a.split("="); c[k] = float(v)
    main(c)
