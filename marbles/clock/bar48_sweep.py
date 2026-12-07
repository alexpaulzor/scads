#!/usr/bin/env python3
"""Four-bar lift rig on Alex's 4 x 48" (1219.2) 2020 beams: the pivot spacing L is chosen, the rest of each beam
overhangs above the top pivot (OT) and below the bottom pivot (OB). Same model as tilt_link_sweep.py, with the bars as
offset uniform rods (0.5 kg/m) + a bearing block (0.1 kg) at the bottom pivot. Top axles 20 above the frame top
(SK8 on the top bar, as the current pivot). Rig bottom 30 at rest.
    python3 marbles/clock/bar48_sweep.py"""
import math
import tilt_link_sweep as K

BEAM, KG_M, BLK = 1.2192, 0.5, 0.10
ZP = 1.2192 + 0.020
M_BAR = BEAM * KG_M


class Bar48(K.FB):
    def __init__(s, B, b, L, ot):
        s.ot, s.ob = ot, BEAM - L - ot
        Lv = math.sqrt(L * L - (B - b) ** 2)
        super().__init__(B, b, L, ZP, ZP - Lv - 0.03)
        s.c = M_BAR * (L + s.ob - s.ot) / 2 + BLK * L                       # first moment about the top pivot
        s.I = M_BAR * ((L + s.ob) ** 3 + s.ot ** 3) / (3 * BEAM) + BLK * L * L

    def U(s, t1):
        p, phi, t2 = s.point(t1, K.COM_H)
        return K.RIG_M * K.g * p[1] - 2 * K.g * s.c * (math.cos(t1) + math.cos(t2))

    def M(s, t1, e=1e-5):
        a = s.point(t1 - e, K.COM_H); c = s.point(t1 + e, K.COM_H)
        vx = (c[0][0] - a[0][0]) / (2 * e); vz = (c[0][1] - a[0][1]) / (2 * e)
        w = (c[1] - a[1]) / (2 * e); w2 = (c[2] - a[2]) / (2 * e)
        return K.RIG_M * (vx * vx + vz * vz) + K.I_RIG * w * w + 2 * s.I * (1 + w2 * w2)


def show(L, ot, B, b=0.06):
    fb = Bar48(B, b, L, ot)
    r = K.analyse(fb)
    tag = f"L {L*1000:4.0f} over top {ot*1000:3.0f} bottom {fb.ob*1000:3.0f} | top pivots {2*B*1000:3.0f} apart"
    if r is None:
        print(f"{tag} | unstable"); return
    T, ph, o, lo, hi = r
    print(f"{tag} | T {T:4.2f} s | tilt {ph:+5.1f} | eff {o[0]:+5.1f} {o[1]:+5.1f} {o[2]:+5.1f} | rig z {lo*1000:4.0f}..{hi*1000:4.0f}"
          f" | beam z {(ZP - L - fb.ob)*1000:4.0f}..{(ZP + ot)*1000:4.0f} | rig pivots {1000*(fb.Zp - math.sqrt(L*L-(B-b)**2) - 0.03):3.0f} above rig bottom")


if __name__ == "__main__":
    print("eff = effective downhill at the ends of the swing, rig bottom / middle / top, deg (+ = outward end down)")
    for L, ot in ((1.1592, 0.03), (1.0, 0.1892), (0.9, 0.2892)):
        for B in (0.06, 0.07, 0.08, 0.09, 0.10, 0.11, 0.12):
            show(L, ot, B)
        print()
