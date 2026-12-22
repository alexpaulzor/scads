#!/usr/bin/env python3
"""Rocking-disc magnet feeder (Alex, 2026-12-22): KINEMATICS ONLY. A disc on F (axis along y, below the lift), a magnet
near its rim; M's slide turns it through a pin in a radial slot: psi = atan(s / D_PIN) (pin offset D_PIN from the disc
axis, the pin moving with M). The magnet: psi 0 = straight down (the snatch, at mid-stroke, over the fixed nub);
psi -> +-90 = level with the axis at x +-R_M (a lane). Lift frame (z 0 = F0, F's bottom -25, pivot PEND_L above it).

Key relation: world velocity of the magnet at the snatch = rig velocity - R_M * dpsi/dt. They cancel for EVERY swing
when D_PIN = R_M * E / Ln (Ln = pivot to magnet): the magnet hovers over the nub while the rig sweeps past.

    python3 marbles/clock/rock_disc_kin.py [key=val ...]"""
import math
import sys

P = dict(PEND_L=1050.0, F_BOT=-25.0, E=192.0, R_M=27.0, Z_AX=-60.0, D_PIN=None, W=2 * math.pi / 2.05)


def run(c, swing, n=4001):
    piv = c["F_BOT"] + c["PEND_L"]
    ln = piv - (c["Z_AX"] - c["R_M"])
    d = c["D_PIN"] or c["R_M"] * c["E"] / ln
    th0 = math.asin(swing / c["PEND_L"])
    T = 2 * math.pi / c["W"]
    rows = []
    for i in range(n):
        t = -T / 4 + T / 2 * i / (n - 1)                      # one half swing: theta -th0 .. +th0
        th = th0 * math.sin(c["W"] * t)
        s = -c["E"] * math.tan(th)
        psi = math.atan2(s, d)
        xr, zr = c["R_M"] * math.sin(psi), c["Z_AX"] - c["R_M"] * math.cos(psi)
        # rig -> world: rotate by theta about the pivot (y axis); world x = sin(th)*(piv - z) + cos(th)*x
        xw = math.cos(th) * xr + math.sin(th) * (piv - zr)
        zw = piv - (math.cos(th) * (piv - zr) - math.sin(th) * xr)
        rows.append((t, th, s, psi, xr, zr, xw, zw))
    return d, rows


def summary(c, swing):
    d, rows = run(c, swing)
    dt = rows[1][0] - rows[0][0]
    v = [((b[6] - a[6]) / dt, (b[7] - a[7]) / dt) for a, b in zip(rows, rows[1:])]
    acc = [math.hypot(q[0] - p[0], q[1] - p[1]) / dt for p, q in zip(v, v[1:])]
    k0 = len(rows) // 2
    hover = [r for r in rows if abs(r[6] - rows[k0][6]) < 1.0 and abs(r[7] - rows[k0][7]) < 1.0]
    rig_v = c["W"] * math.asin(swing / c["PEND_L"]) * (c["F_BOT"] + c["PEND_L"] - (c["Z_AX"] - c["R_M"]))
    print(f"swing {swing:3.0f}: stroke {2 * c['E'] * math.tan(math.asin(swing / c['PEND_L'])):5.1f}  D_PIN {d:4.2f}  "
          f"rig speed at the nub {rig_v / 1000:4.2f} m/s  magnet speed at snatch {math.hypot(*v[k0]) / 1000:5.3f} m/s  "
          f"within 1 mm of the snatch point for {1000 * (hover[-1][0] - hover[0][0]):4.0f} ms  "
          f"end: psi {math.degrees(rows[-1][3]):5.1f} x {rows[-1][4]:5.2f} z {rows[-1][5]:6.1f}  "
          f"max accel {max(acc) / 9810:4.1f} g")
    return d, rows


if __name__ == "__main__":
    c = dict(P)
    for a in sys.argv[1:]:
        k, v = a.split("=")
        c[k] = float(v)
    for sw in (277, 360, 440):
        summary(c, sw)
