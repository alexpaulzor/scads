#!/usr/bin/env python3
"""Disc lift drive numbers (makeitso 2026-12-24). Pure arithmetic, nothing cut.
Stack: discs alternate sides of the 2020 at PITCH; same-side neighbours are 2*PITCH apart.
Coupling: a GT2 loop between same-side neighbours (each middle disc carries 2 pulley tracks); the two sides are
joined by one cross shaft at the top that also carries the clutch + pinion.
Drive: pinion on that shaft rolls on a curved rack fixed to the frame (radius R_RACK about the pendulum pivot)."""
import math
import disc_bench_parts as P

PITCH = P.PITCH
LIFT = 1000.0
N_DISC = math.ceil(LIFT / PITCH)
SWING = 2 * math.asin(305 / 1000)           # rad, peak to peak at +-305 on 1 m
STEP = 2 * math.pi / 8                       # disc advance per drive stroke (one magnet)
T_DISC, T_DRIVE = 80, 20                     # GT2 teeth: disc pulley, drive pulley
pd = lambda n: n * 2 / math.pi

print(f"stack pitch {PITCH:.1f}: {N_DISC} discs for {LIFT:.0f} lift ({N_DISC * PITCH:.0f})")
same = 2 * PITCH
L = 2 * same + math.pi * pd(T_DISC)
print(f"same-side loop: centres {same:.1f}, 80T pulleys (PD {pd(T_DISC):.1f}): belt {L:.0f} mm = {L / 2:.0f} teeth "
      f"-> open belt + clamp/tensioner (no stock closed length needed)")
print(f"loops per side: y- {math.ceil(N_DISC / 2) - 1}, y+ {N_DISC // 2 - 1}; + 1 loop per side to the top cross shaft")
sh = STEP * T_DISC / T_DRIVE
print(f"per stroke the disc turns {math.degrees(STEP):.0f} deg -> the {T_DRIVE}T drive shaft turns {math.degrees(sh):.0f} deg")
for r_rack in (100, 150, 200, 300):
    s = r_rack * SWING
    r_pin = s / sh
    print(f"  rack at r {r_rack} from the pivot: arc {s:.0f} per swing -> pinion PD {2 * r_pin:.0f}"
          f" (m1: {2 * r_pin:.0f}T, m1.5: {2 * r_pin / 1.5:.0f}T)")
ph_tol = math.radians(6.5) * pd(T_DISC) / 2
print(f"phase window +-6.5 deg (sim) = +-{ph_tol:.1f} mm of belt at the disc pulley = +-{ph_tol / 2:.1f} teeth")
m = 7850 * 4 / 3 * math.pi * (19.05e-3 / 2) ** 3
print(f"energy per ball lifted 1 m: {m * 9.81:.2f} J; strip loss per disc ~F0*d0/3 = {4 * 14.6e-3 / 3:.3f} J at F0 4 N")
print("advance scales with swing amplitude; sim (adv.txt): 0.5-1.3 steps per stroke clean, 1.6 + sway loses balls -> gear for ~0.8 step at the nominal swing")
