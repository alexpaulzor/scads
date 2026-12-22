# ring_lift_S172: FAIL

2026-12-22T01:31:36. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- ok   interference: 186 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 14
  - **rMR1 x spareR0**: 4.49 mm deep at t 2.34 s near [27.0, 18.9, 2.6]
  - **rML1 x spareL0**: 4.49 mm deep at t 2.34 s near [-27.0, 18.9, 2.6]
  - **rMR1 x spareR1**: 4.49 mm deep at t 4.68 s near [27.0, 18.9, 2.6]
  - **rML1 x spareL1**: 4.49 mm deep at t 4.68 s near [-27.0, 18.9, 2.6]
  - **rMR1 x spareR2**: 4.49 mm deep at t 7.02 s near [27.0, 18.9, 2.6]
  - **rML1 x spareL2**: 4.49 mm deep at t 7.02 s near [-27.0, 18.9, 2.6]
  - **rMR1 x spareR3**: 4.49 mm deep at t 9.36 s near [27.0, 18.9, 2.6]
  - **rML1 x spareL3**: 4.49 mm deep at t 9.36 s near [-27.0, 18.9, 2.6]
  - **rMR1 x spareR4**: 4.49 mm deep at t 11.7 s near [27.0, 18.9, 2.6]
  - **rML1 x spareL4**: 4.49 mm deep at t 11.7 s near [-27.0, 18.9, 2.6]
  - **rMR1 x spareR5**: 4.49 mm deep at t 14.04 s near [27.0, 18.9, 2.6]
  - **rML1 x spareL5**: 4.49 mm deep at t 14.04 s near [-27.0, 18.9, 2.6]
  - **rMR1 x spareR6**: 4.49 mm deep at t 16.38 s near [27.0, 18.9, 2.6]
  - **rML1 x spareL6**: 4.49 mm deep at t 16.38 s near [-27.0, 18.9, 2.6]
- ballR0_0: [27.1, 14.8, 8.4] -> [34.8, 13.4, 460.4] (moved 452.0), touching FR2_strip, F_R, rFR9
- ballR0_1: [27.1, 14.8, 58.4] -> [34.8, 13.4, 510.4] (moved 452.0), touching FR2_strip, F_R, rFR10
- ballR0_2: [27.1, 14.8, 108.4] -> [34.6, 14.3, 560.4] (moved 452.0), touching FR2_strip, F_R, rFR11
- ballR0_3: [27.1, 14.8, 158.4] -> [34.8, 13.4, 610.4] (moved 452.0), touching FR3_strip, F_R, rFR12
- ballR1_0: [27.1, 14.8, 208.4] -> [34.8, 13.4, 660.4] (moved 452.0), touching FR3_strip, F_R, rFR13
- ballR1_1: [27.1, 14.8, 258.4] -> [34.8, 13.4, 710.4] (moved 452.0), touching FR3_strip, F_R, rFR14, rMR15
- ballR1_2: [27.1, 14.8, 308.4] -> [34.6, 14.3, 760.4] (moved 452.0), touching FR3_strip, F_R, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [-229.2, -50.0, -21978.4] (moved 22338.4), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [-727.6, -75.0, -94833.0] (moved 95244.5), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-1226.0, -100.0, -218826.8] (moved 219288.9), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [-1724.5, -125.0, -393959.8] (moved 394472.1), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-2222.9, -150.0, -620231.8] (moved 620794.4), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-2721.4, -175.0, -897643.1] (moved 898255.8), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-3219.8, -200.0, -1226193.5] (moved 1226856.3), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [25185.6, -1713.3, -1303601.0] (moved 1304553.2), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-3718.3, -225.0, -1605883.1] (moved 1606645.9), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-19.5, 13.6, 460.3] (moved 452.0), touching rFL9, rML10
- ballL0_1: [-27.1, 14.8, 58.4] -> [-19.5, 13.6, 510.3] (moved 452.0), touching M, rFL10
- ballL0_2: [-27.1, 14.8, 108.4] -> [-19.5, 14.3, 560.4] (moved 452.0), touching M, rFL11, rML12
- ballL0_3: [-27.1, 14.8, 158.4] -> [-19.5, 13.6, 610.3] (moved 452.0), touching rFL12
- ballL1_0: [-27.1, 14.8, 208.4] -> [-19.5, 13.6, 660.3] (moved 452.0), touching M, rFL13
- ballL1_1: [-27.1, 14.8, 258.4] -> [-19.5, 13.6, 710.3] (moved 452.0), touching FL3_strip, M, rFL14, rML15
- ballL1_2: [-27.1, 14.8, 308.4] -> [-2935.8, -33.8, -8418.1] (moved 9198.7), touching nothing
- ballL1_3: [-27.1, 14.8, 358.4] -> [-5972.7, -127.6, -64501.9] (moved 65132.5), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-8985.7, -217.7, -171983.2] (moved 172624.4), touching nothing, TUNNEL RISK
- ballL2_1: [-27.1, 14.8, 458.4] -> [-12010.0, -323.7, -330530.3] (moved 331205.8), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-15016.8, -402.3, -540160.6] (moved 540876.9), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-18106.9, -448.4, -800509.7] (moved 801272.3), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-21059.5, -593.0, -1112633.7] (moved 1113441.0), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-21803.5, -650.6, -1470016.2] (moved 1470836.0), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-27042.4, 392.1, -1492075.3] (moved 1493028.2), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-8140.2, -225.0, -1514717.1] (moved 1515497.3), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [34.8, 13.4, 410.4] (moved 574.6), touching FR2_strip, F_R, rFR8, rMR9
- spareR1: [150.0, -175.0, -110.5] -> [34.6, 14.3, 360.4] (moved 520.5), touching FR1_strip, F_R, rFR7, rMR8
- spareR2: [150.0, -150.0, -110.5] -> [34.8, 13.4, 310.4] (moved 465.9), touching FR1_strip, F_R, rFR6, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [34.8, 13.4, 260.4] (moved 412.3), touching FR1_strip, F_R, rFR5, rMR6, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [34.8, 13.4, 210.4] (moved 359.3), touching FR1_strip, F_R, rFR4, rMR5, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [34.6, 14.3, 160.4] (moved 307.7), touching FR0_strip, F_R, rFR3, rMR4, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [34.8, 13.4, 110.4] (moved 257.1), touching FR0_strip, F_R, rFR2, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-6245.5, -25.0, -1581676.7] (moved 1581579.1), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-6245.5, -0.0, -1581676.7] (moved 1581579.1), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-6245.5, 25.0, -1581676.7] (moved 1581579.1), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-19.5, 13.6, 410.3] (moved 577.8), touching M, rFL8, rML9
- spareL1: [-150.0, -175.0, -110.5] -> [-19.5, 14.3, 360.4] (moved 524.0), touching rFL7
- spareL2: [-150.0, -150.0, -110.5] -> [-19.5, 13.6, 310.3] (moved 470.0), touching FL1_strip, M, rFL6, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-19.5, 13.6, 260.3] (moved 416.8), touching rFL5, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-19.5, 13.6, 210.3] (moved 364.5), touching FL1_strip, M, rFL4, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-19.5, 14.3, 160.4] (moved 313.6), touching M, rFL3, rML4, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-19.5, 13.6, 110.3] (moved 264.2), touching FL0_strip, rFL2, rML3, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-8431.5, -25.0, -1530798.2] (moved 1530710.1), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-8431.5, 0.0, -1530798.2] (moved 1530710.1), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-8431.5, 25.0, -1530798.2] (moved 1530710.1), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 172, gravity tilted across the lane by +1 x asin(-s / 200) (up to 25.5 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 8, 'L': 1}. Largest drive force 57.4 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 110 | 160 | 210 | 260 | 310 | 360 | 410 | +50.0 |
| ballL0_1 | 58 | 160 | 210 | 260 | 310 | 360 | 410 | 460 | +50.0 |
| ballL0_2 | 108 | 210 | 260 | 310 | 360 | 410 | 460 | 510 | +50.0 |
| ballL0_3 | 158 | 260 | 310 | 360 | 410 | 460 | 510 | 560 | +50.0 |
| ballL1_0 | 208 | 310 | 360 | 410 | 460 | 510 | 560 | 610 | +50.0 |
| ballL1_1 | 258 | 360 | 410 | 460 | 510 | 560 | 610 | 660 | +50.0 |
| ballL1_2 | 308 | 410 | 460 | 510 | 560 | 610 | 660 | 710 | +50.0 |
| ballL1_3 | 358 | 460 | 510 | 560 | 610 | 660 | 710 |  | +50.0 |
| ballL2_0 | 408 | 510 | 560 | 610 | 660 | 710 |  |  | +50.0 |
| ballL2_1 | 458 | 560 | 610 | 660 | 710 |  |  |  | +50.0 |
| ballL2_2 | 508 | 610 | 660 | 710 |  |  |  |  | +50.0 |
| ballL2_3 | 558 | 660 | 710 |  |  |  |  |  | +76.0 |
| ballL3_0 | 608 | 710 |  |  |  |  |  |  | +101.9 |
| ballL3_1 | 658 |  |  |  |  |  |  |  |  |
| ballL3_2 | 708 |  |  |  |  |  |  |  |  |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 110 | 160 | 210 | 260 | 310 | 360 | 410 | +50.0 |
| ballR0_1 | 58 | 160 | 210 | 260 | 310 | 360 | 410 | 460 | +50.0 |
| ballR0_2 | 108 | 210 | 260 | 310 | 360 | 410 | 460 | 510 | +50.0 |
| ballR0_3 | 158 | 260 | 310 | 360 | 410 | 460 | 510 | 560 | +50.0 |
| ballR1_0 | 208 | 310 | 360 | 410 | 460 | 510 | 560 | 610 | +50.0 |
| ballR1_1 | 258 | 360 | 410 | 460 | 510 | 560 | 610 | 660 | +50.0 |
| ballR1_2 | 308 | 410 | 460 | 510 | 560 | 610 | 660 | 710 | +50.0 |
| ballR1_3 | 358 | 460 | 510 | 560 | 610 | 660 | 710 | 760 | +50.0 |
| ballR2_0 | 408 | 510 | 560 | 610 | 660 | 710 | 760 |  | +50.0 |
| ballR2_1 | 458 | 560 | 610 | 660 | 710 | 760 |  |  | +50.0 |
| ballR2_2 | 508 | 610 | 660 | 710 | 760 |  |  |  | +50.0 |
| ballR2_3 | 558 | 660 | 710 | 760 |  |  |  |  | +50.0 |
| ballR3_0 | 608 | 710 | 760 |  |  |  |  |  | +76.0 |
| ballR3_1 | 658 | 760 |  |  |  |  |  |  | +102.0 |
| ballR3_2 | 708 | 246 |  |  |  |  |  |  | -462.6 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 110 | 160 | 210 | 260 | 310 | 360 | +50.0 |
| spareL1 |  |  |  | 110 | 160 | 210 | 260 | 310 | +50.0 |
| spareL2 |  |  |  |  | 110 | 160 | 210 | 260 | +50.0 |
| spareL3 |  |  |  |  |  | 110 | 160 | 210 | +50.0 |
| spareL4 |  |  |  |  |  |  | 110 | 160 | +50.0 |
| spareL5 |  |  |  |  |  |  |  | 110 |  |
| spareR0 |  |  | 110 | 160 | 210 | 260 | 310 | 360 | +50.0 |
| spareR1 |  |  |  | 110 | 160 | 210 | 260 | 310 | +50.0 |
| spareR2 |  |  |  |  | 110 | 160 | 210 | 260 | +50.0 |
| spareR3 |  |  |  |  |  | 110 | 160 | 210 | +50.0 |
| spareR4 |  |  |  |  |  |  | 110 | 160 | +50.0 |
| spareR5 |  |  |  |  |  |  |  | 110 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
