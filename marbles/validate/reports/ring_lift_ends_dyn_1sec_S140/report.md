# ring_lift_ends_dyn_1sec_S140: FAIL

2026-12-22T01:45:30. Parts: 129, joints: 175, cut part files covered: 17.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.
- DYNAMIC end to end: 1 section, f68 entry + f69 exit, and M extension plies/rings (not cut yet: wall_test.wall_plies outlines) so every F ring but the top has an M ring 25 over it.

## Static checks

- ok   pose: 129 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 198 bolt/axle passages checked against real holes and slots
- ok   interference: 129 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 28
  - **rFR0 x rMx_entR1**: 1.88 mm deep at t 5.602 s near [17.8, 14.7, 2.4]
  - **rFL0 x rMx_entL1**: 1.88 mm deep at t 5.602 s near [-36.2, 14.7, 2.4]
  - **rFR1 x rMR0**: 1.86 mm deep at t 5.601 s near [35.2, 16.7, 51.1]
  - **rFR2 x rMR1**: 1.86 mm deep at t 5.601 s near [35.2, 16.7, 101.1]
  - **rFR3 x rMR2**: 1.86 mm deep at t 5.601 s near [35.2, 16.7, 151.1]
  - **rFL1 x rML0**: 1.86 mm deep at t 5.601 s near [-18.8, 16.7, 51.1]
  - **rFL2 x rML1**: 1.86 mm deep at t 5.601 s near [-18.8, 16.7, 101.1]
  - **rFL3 x rML2**: 1.86 mm deep at t 5.601 s near [-18.8, 16.7, 151.1]
  - **rMR3 x rextR25**: 1.86 mm deep at t 5.601 s near [35.2, 16.7, 201.1]
  - **rML3 x rextL25**: 1.86 mm deep at t 5.601 s near [-18.8, 16.7, 201.1]
  - **rMx_extR0 x rextR75**: 1.86 mm deep at t 5.601 s near [35.2, 16.7, 251.1]
  - **rMx_extL0 x rextL75**: 1.86 mm deep at t 5.601 s near [-18.8, 16.7, 251.1]
  - **rFR0 x rMR0**: 1.29 mm deep at t 4.438 s near [34.0, 18.4, 0.3]
  - **rFR1 x rMR1**: 1.29 mm deep at t 4.438 s near [34.0, 18.4, 50.3]
  - **rFR2 x rMR2**: 1.29 mm deep at t 4.438 s near [34.0, 18.4, 100.3]
  - **rFR3 x rMR3**: 1.29 mm deep at t 4.438 s near [34.0, 18.4, 150.3]
  - **rFL0 x rML0**: 1.29 mm deep at t 4.438 s near [-20.0, 18.4, 0.3]
  - **rFL1 x rML1**: 1.29 mm deep at t 4.438 s near [-20.0, 18.4, 50.3]
  - **rFL2 x rML2**: 1.29 mm deep at t 4.438 s near [-20.0, 18.4, 100.3]
  - **rFL3 x rML3**: 1.29 mm deep at t 4.438 s near [-20.0, 18.4, 150.3]
- spareR0: [200.0, -300.0, -185.5] -> [26280.2, -46314.4, -2758378.5] (moved 2758700.1), touching nothing, TUNNEL RISK
- spareR1: [200.0, -275.0, -185.5] -> [25674.5, -58635.6, -2760619.1] (moved 2761168.1), touching nothing, TUNNEL RISK
- spareR2: [200.0, -250.0, -185.5] -> [26941.1, -61317.8, -2764398.2] (moved 2765016.5), touching nothing, TUNNEL RISK
- spareR3: [200.0, -225.0, -185.5] -> [26.9, 14.4, -28.5] (moved 334.6), touching Mx_entR_strip, entR_shi
- spareR4: [200.0, -200.0, -185.5] -> [27.0, 13.6, -92.5] (moved 290.2), touching entR_slo, rentR25, spareR5
- spareR5: [200.0, -175.0, -185.5] -> [27.0, -2.0, -81.5] (moved 265.8), touching railR0, railR1, spareR4, spareR6
- spareR6: [200.0, -150.0, -185.5] -> [27.0, -20.6, -77.4] (moved 241.6), touching railR0, railR1, spareR5
- spareR7: [200.0, -125.0, -185.5] -> [-7019.9, -125.0, -3670367.9] (moved 3670189.6), touching nothing, TUNNEL RISK
- spareR8: [200.0, -100.0, -185.5] -> [-7019.9, -100.0, -3670367.9] (moved 3670189.6), touching nothing, TUNNEL RISK
- spareR9: [200.0, -75.0, -185.5] -> [-7019.9, -75.0, -3670367.9] (moved 3670189.6), touching nothing, TUNNEL RISK
- spareR10: [200.0, -50.0, -185.5] -> [-7019.9, -50.0, -3670367.9] (moved 3670189.6), touching nothing, TUNNEL RISK
- spareR11: [200.0, -25.0, -185.5] -> [-7019.9, -25.0, -3670367.9] (moved 3670189.6), touching nothing, TUNNEL RISK
- spareR12: [200.0, 0.0, -185.5] -> [-7019.9, 0.0, -3670367.9] (moved 3670189.6), touching nothing, TUNNEL RISK
- spareR13: [200.0, 25.0, -185.5] -> [-7019.9, 25.0, -3670367.9] (moved 3670189.6), touching nothing, TUNNEL RISK
- spareL0: [-200.0, -300.0, -185.5] -> [18650.9, -4327.9, -2574823.5] (moved 2574710.2), touching nothing, TUNNEL RISK
- spareL1: [-200.0, -275.0, -185.5] -> [27391.6, -16125.8, -2694868.6] (moved 2694871.0), touching nothing, TUNNEL RISK
- spareL2: [-200.0, -250.0, -185.5] -> [27373.6, -17435.0, -2711856.1] (moved 2711865.2), touching nothing, TUNNEL RISK
- spareL3: [-200.0, -225.0, -185.5] -> [-27.0, 13.6, -92.5] (moved 309.1), touching entL_slo, rentL25, spareL4
- spareL4: [-200.0, -200.0, -185.5] -> [-27.0, -2.0, -81.5] (moved 282.7), touching railL0, railL1, spareL3, spareL5
- spareL5: [-200.0, -175.0, -185.5] -> [-27.0, -20.6, -77.4] (moved 255.9), touching railL0, railL1, spareL4
- spareL6: [-200.0, -150.0, -185.5] -> [-9216.6, -150.0, -3543297.7] (moved 3543123.7), touching nothing, TUNNEL RISK
- spareL7: [-200.0, -125.0, -185.5] -> [-9216.6, -125.0, -3543297.7] (moved 3543123.7), touching nothing, TUNNEL RISK
- spareL8: [-200.0, -100.0, -185.5] -> [-9216.6, -100.0, -3543297.7] (moved 3543123.7), touching nothing, TUNNEL RISK
- spareL9: [-200.0, -75.0, -185.5] -> [-9216.6, -75.0, -3543297.7] (moved 3543123.7), touching nothing, TUNNEL RISK
- spareL10: [-200.0, -50.0, -185.5] -> [-9216.6, -50.0, -3543297.7] (moved 3543123.7), touching nothing, TUNNEL RISK
- spareL11: [-200.0, -25.0, -185.5] -> [-9216.6, -25.0, -3543297.7] (moved 3543123.7), touching nothing, TUNNEL RISK
- spareL12: [-200.0, 0.0, -185.5] -> [-9216.6, -0.0, -3543297.7] (moved 3543123.7), touching nothing, TUNNEL RISK
- spareL13: [-200.0, 25.0, -185.5] -> [-9216.6, 25.0, -3543297.7] (moved 3543123.7), touching nothing, TUNNEL RISK

## End to end (MuJoCo, contact only)

12 cycles of 2.34 s, stroke 140, tilt +1 x asin(-s / 200) (up to 20.5 deg); 1 section + entry + exit + M extensions. Fed onto the ramps {'R': 7, 'L': 6}; delivered over M's top {'R': 0, 'L': 0}; largest drive force 2509.7 N.

Fell (dropped > 30 below their highest, inside the lift): [('spareR3', np.float64(0.0), -30.0, 8.91)]

Height of each ball at each bottom of the stroke (mm):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| spareL0 |  | -92 |  |  |  |  |  |  |  |  |  |  |
| spareL1 |  | -82 |  |  |  |  |  |  |  |  |  |  |
| spareL2 |  | -77 |  |  |  |  |  |  |  |  |  |  |
| spareL3 |  |  | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 |
| spareL4 |  |  | -81 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 |
| spareL5 |  |  | -75 | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 |
| spareR0 |  | -92 |  |  |  |  |  |  |  |  |  |  |
| spareR1 |  | -82 |  |  |  |  |  |  |  |  |  |  |
| spareR2 |  | -77 |  |  |  |  |  |  |  |  |  |  |
| spareR3 |  |  | -67 | -37 | -30 | -30 | -30 | -30 | -30 | -29 | -29 | -29 |
| spareR4 |  |  | -84 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 | -92 |
| spareR5 |  |  | -77 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 | -82 |
| spareR6 |  |  |  | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 | -77 |

![views](views.png)
