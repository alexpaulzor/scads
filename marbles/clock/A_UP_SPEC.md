# A-up entry: what each measurement must be (2026-12-16)

All heights are measured from **M's bottom, with M at the bottom of its stroke**. Symbols:

- D 19.05 (radius R 9.525) is the ball; H 21.2 is the hole, so the hole's play is p = (H − D)/2 = 1.075.
- T 2.63 is the ply; pitch 30, stroke 34.
- h₀ is the bottom ball's centre (in M's lowest hole) above M's bottom; 15 on the build now.
- δ is how much M's lowest point wanders with swing amplitude, about 0.66 per 10 mm of swing; ±0.5 is assumed.
- u is the KP08 base's bottom above M's bottom; a flush lower T-nut means u = −1.5.

## Where the ball lands

| What | Rule | Today's numbers |
|---|---|---|
| Floor top at the keeper edge | z_f = h₀ − R, within ±(p − δ) | 5.5, within ±0.57 |
| Floor slope α toward the keeper | lower bound: (rig tilt against you at the M-lowest stop) + 3°. Upper bound: 19.8° for one keeper layer, 15.4° for two plain layers, about 19° for two layers with a 24 mm relief hole | keeper side downhill at that stop: 3–19.8°. Uphill (about 14°): 17–19.8°, and a plain double keeper can't work |
| Gap from fixed parts to M's moving keeper | g from 1 to 3, measured at the top of anything standing up from the floor. A part h tall leans h·sin α toward the keeper | 1 |

## The lanes

| What | Rule | Today's numbers |
|---|---|---|
| Lane width w | from D + 0.3 up to D + 2(p − δ) | 19.35–20.2 |
| Post inner faces | \|x\| = 20 + w/2 | 29.7–30.1 |
| F rail centres | F_c = 30 + w/2. This puts the posts' outer faces flush with F's, so the side plates lie flat on both | 39.7–40.1 |
| Lane guide screws | centre at \|x\| = 20 − w/2 − screw radius | M3: about 8.4 |
| Guide setback from the keeper | at least g + h_guide·sin α + screw radius + 0.5 | 10 tall at 10°: at least 5 |
| Middle strip \|x\| < 20 − w/2 | takes no drops, so any split has to happen upstream | — |

## The KP08

| What | Rule | Today's numbers |
|---|---|---|
| If the floor runs under the KP08 | u ≥ z_f + 1 | u ≥ 6.5, a raise of at least 8 |
| If the floor is notched under the KP08 (\|x\| < 8 near the keeper) | the floor sets no limit | — |
| If its shaft passes over a lane | shaft bottom (u + 23.5) ≥ ball top (h₀ + R) + 2, so u ≥ h₀ + R − 21.5 | u ≥ 3, a raise of at least 4.5 |
| SK8 | its lowest point is about 18 below the shaft's axis at full link tilt. It must stay 1 above any tray part beneath it, or sit outside the tray | — |
| Centre keeper's KP08 holes | u + 6.5 (round) and u + 48.5 (slot) | — |
| Back wall notch | spans the KP08 (±6.5) and the shaft's path, plus 1 each side, from u + 12.5 upward | — |

## Lengths and the space below

| What | Rule | Today's numbers |
|---|---|---|
| Crossbeam | its length is the side plates' inner spacing, 2·F_c + 20 | 100 when F_c is 40; if it's longer, shim with washers |
| Floor depth | at most post depth − T·sin α | 20 − 0.46 = 19.5 |
| Shelf rail top | at least 1 below the lowest fixed tray part, which is the crossbeam's bottom at about z_f − 18.5 ≈ h₀ − 28. It must also be at least 1 below M's keeper bottom at the bottom of the stroke (h₀ − 30, from the one-pitch-solid rule) | at least 16 below M's bottom with M at its lowest |

## The cheapest version

Notch the floor under the KP08. If the shaft crosses over a lane, raise the KP08 at least 4.5; otherwise it can stay
flush.
