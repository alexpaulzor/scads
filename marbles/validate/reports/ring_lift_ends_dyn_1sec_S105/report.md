# ring_lift_ends_dyn_1sec_S105: FAIL

2026-12-22T01:46:20. Parts: 137, joints: 175, cut part files covered: 17.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.
- DYNAMIC end to end: 1 section, f68 entry + f69 exit, and M extension plies/rings (not cut yet: wall_test.wall_plies outlines) so every F ring but the top has an M ring 25 over it.

## Static checks

- ok   pose: 137 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 198 bolt/axle passages checked against real holes and slots
- ok   interference: 137 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 2
  - **rMx_entR0 x rentR25**: 0.55 mm deep at t 10.467 s near [18.9, 11.0, -88.7]
  - **rMx_entL0 x rentL25**: 0.55 mm deep at t 8.087 s near [-18.9, 11.1, -88.8]
- ballR0_0: [27.1, 14.8, 8.4] -> [28.0, 17.8, -19.0] (moved 27.7), touching M0_stripR, rMR0
- ballR0_1: [27.1, 14.8, 58.4] -> [28.0, 17.8, 31.0] (moved 27.7), touching M0_stripR, rMR1
- ballR0_2: [27.1, 14.8, 108.4] -> [28.0, 17.8, 81.0] (moved 27.7), touching M0_stripR, rMR2
- ballR0_3: [27.1, 14.8, 158.4] -> [28.0, 17.8, 131.0] (moved 27.7), touching M0_stripR, rMR3
- ballL0_0: [-27.1, 14.8, 8.4] -> [-19.2, 19.2, -17.3] (moved 27.2), touching M, M0_stripL, rML0
- ballL0_1: [-27.1, 14.8, 58.4] -> [-19.2, 19.2, 32.7] (moved 27.2), touching M, M0_stripL, rML1
- ballL0_2: [-27.1, 14.8, 108.4] -> [-19.2, 19.2, 82.7] (moved 27.2), touching M, M0_stripL, rML2
- ballL0_3: [-27.1, 14.8, 158.4] -> [-26.0, 17.8, 131.0] (moved 27.7), touching M0_stripL, rML3
- spareR0: [200.0, -300.0, -185.5] -> [27.1, 13.6, -92.5] (moved 370.0), touching entR_slo, rentR25, spareR1
- spareR1: [200.0, -275.0, -185.5] -> [27.0, -2.0, -81.5] (moved 339.5), touching rMx_entR1, railR0, railR1, spareR0, spareR2
- spareR2: [200.0, -250.0, -185.5] -> [27.0, -20.6, -77.4] (moved 307.0), touching railR0, railR1, spareR1
- spareR3: [200.0, -225.0, -185.5] -> [-5871.2, -225.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR4: [200.0, -200.0, -185.5] -> [-5871.2, -200.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR5: [200.0, -175.0, -185.5] -> [-5871.2, -175.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR6: [200.0, -150.0, -185.5] -> [-5871.2, -150.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR7: [200.0, -125.0, -185.5] -> [-5871.2, -125.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR8: [200.0, -100.0, -185.5] -> [-5871.2, -100.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR9: [200.0, -75.0, -185.5] -> [-5871.2, -75.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR10: [200.0, -50.0, -185.5] -> [-5871.2, -50.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR11: [200.0, -25.0, -185.5] -> [-5871.2, -25.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR12: [200.0, 0.0, -185.5] -> [-5871.2, -0.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareR13: [200.0, 25.0, -185.5] -> [-5871.2, 25.0, -3709270.9] (moved 3709090.4), touching nothing, TUNNEL RISK
- spareL0: [-200.0, -300.0, -185.5] -> [-26.9, 13.6, -92.5] (moved 370.1), touching entL_slo, rentL25, spareL1
- spareL1: [-200.0, -275.0, -185.5] -> [-27.0, -2.0, -81.5] (moved 339.5), touching rMx_entL1, railL0, railL1, spareL0, spareL2
- spareL2: [-200.0, -250.0, -185.5] -> [-27.0, -20.6, -77.4] (moved 307.0), touching railL0, railL1, spareL1
- spareL3: [-200.0, -225.0, -185.5] -> [-615.9, -225.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL4: [-200.0, -200.0, -185.5] -> [-615.9, -200.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL5: [-200.0, -175.0, -185.5] -> [-615.9, -175.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL6: [-200.0, -150.0, -185.5] -> [-615.9, -150.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL7: [-200.0, -125.0, -185.5] -> [-615.9, -125.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL8: [-200.0, -100.0, -185.5] -> [-615.9, -100.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL9: [-200.0, -75.0, -185.5] -> [-615.9, -75.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL10: [-200.0, -50.0, -185.5] -> [-615.9, -50.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL11: [-200.0, -25.0, -185.5] -> [-615.9, -25.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL12: [-200.0, 0.0, -185.5] -> [-615.9, -0.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK
- spareL13: [-200.0, 25.0, -185.5] -> [-615.9, 25.0, -3511805.8] (moved 3511620.4), touching nothing, TUNNEL RISK

## End to end (MuJoCo, contact only)

12 cycles of 2.34 s, stroke 105, tilt +1 x asin(-s / 200) (up to 15.2 deg); 1 section + entry + exit + M extensions. Fed onto the ramps {'R': 3, 'L': 3}; delivered over M's top {'R': 0, 'L': 0}; largest drive force 1996.6 N.

Fell (dropped > 30 below their highest, inside the lift): [('ballR0_3', np.float64(178.2), 147.3, 2.05), ('ballR0_0', np.float64(28.2), -2.3, 2.06), ('ballR0_1', np.float64(78.2), 47.7, 2.06), ('ballR0_2', np.float64(128.2), 97.6, 2.06), ('ballL0_0', np.float64(28.1), -2.8, 2.07), ('ballL0_1', np.float64(78.1), 47.2, 2.07), ('ballL0_2', np.float64(128.1), 97.2, 2.07), ('ballL0_3', np.float64(178.2), 147.2, 2.07)]

Height of each ball at each bottom of the stroke (mm):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | -17 | -17 | -17 | -17 | -17 | -17 | -17 | -17 | -17 | -17 | -17 |
| ballL0_1 | 58 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 |
| ballL0_2 | 108 | 83 | 83 | 83 | 83 | 83 | 83 | 83 | 83 | 83 | 83 | 83 |
| ballL0_3 | 158 | 133 | 131 | 131 | 131 | 131 | 131 | 131 | 131 | 131 | 131 | 131 |
| ballR0_0 | 8 | -19 | -19 | -19 | -19 | -19 | -19 | -19 | -19 | -19 | -19 | -19 |
| ballR0_1 | 58 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 |
| ballR0_2 | 108 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 81 | 81 |
| ballR0_3 | 158 | 132 | 131 | 131 | 131 | 131 | 131 | 131 | 131 | 131 | 131 | 131 |
| spareL0 |  | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 |
| spareL1 |  | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 |
| spareL2 |  | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 |
| spareR0 |  | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 |
| spareR1 |  | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 |
| spareR2 |  | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 |

![views](views.png)
