# ring_lift_S105_sign-1: FAIL

2026-12-22T01:31:27. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- ok   interference: 186 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 1
  - **ballR3_2 x floor**: 2.84 mm deep at t 1.853 s near [295.4, 18.1, -121.4]
- ballR0_0: [27.1, 14.8, 8.4] -> [23.4, 14.8, 409.4] (moved 400.9), touching FR2_strip, rFR8
- ballR0_1: [27.1, 14.8, 58.4] -> [21.0, 14.3, 460.0] (moved 401.7), touching FR2_strip, rFR9
- ballR0_2: [27.1, 14.8, 108.4] -> [19.5, 13.6, 510.3] (moved 402.0), touching rFR10
- ballR0_3: [27.1, 14.8, 158.4] -> [19.5, 14.3, 560.4] (moved 402.0), touching rFR11
- ballR1_0: [27.1, 14.8, 208.4] -> [23.7, 14.8, 609.3] (moved 400.9), touching FR3_strip, rFR12
- ballR1_1: [27.1, 14.8, 258.4] -> [19.5, 13.6, 660.3] (moved 402.0), touching FR3_strip, rFR13
- ballR1_2: [27.1, 14.8, 308.4] -> [25.4, 14.8, 708.8] (moved 400.3), touching FR3_strip, rFR14
- ballR1_3: [27.1, 14.8, 358.4] -> [1103.1, 12.9, -5756.8] (moved 6209.2), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [1757.9, 1.1, -58426.0] (moved 58859.9), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [2377.3, -22.2, -163817.1] (moved 164292.3), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [3049.8, -25.9, -322072.2] (moved 322594.8), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [3579.5, -132.5, -532929.5] (moved 533499.8), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [4317.0, -55.7, -796770.1] (moved 797390.1), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [4830.9, -206.3, -1113191.1] (moved 1113860.0), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-6929.2, -26.9, -1361658.8] (moved 1362385.0), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [248.4, -225.0, -110.5] (moved 928.2), touching floor
- ballL0_0: [-27.1, 14.8, 8.4] -> [-28.0, 14.8, 408.6] (moved 400.2), touching FL2_strip, rFL8
- ballL0_1: [-27.1, 14.8, 58.4] -> [-34.8, 13.4, 460.4] (moved 402.0), touching FL2_strip, F_L, rFL9
- ballL0_2: [-27.1, 14.8, 108.4] -> [-34.8, 13.4, 510.4] (moved 402.0), touching FL2_strip, F_L, rFL10
- ballL0_3: [-27.1, 14.8, 158.4] -> [-34.6, 14.3, 560.4] (moved 402.0), touching FL2_strip, F_L, rFL11
- ballL1_0: [-27.1, 14.8, 208.4] -> [-28.8, 14.8, 608.8] (moved 400.4), touching FL3_strip, rFL12
- ballL1_1: [-27.1, 14.8, 258.4] -> [-33.0, 14.3, 660.1] (moved 401.7), touching FL3_strip, rFL13
- ballL1_2: [-27.1, 14.8, 308.4] -> [-34.8, 13.4, 710.4] (moved 402.0), touching FL3_strip, F_L, rFL14
- ballL1_3: [-27.1, 14.8, 358.4] -> [-34.6, 14.3, 760.4] (moved 402.0), touching FL3_strip, F_L, rFL15
- ballL2_0: [-27.1, 14.8, 408.4] -> [113.0, -50.0, -21481.3] (moved 21890.3), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [494.8, -75.0, -95361.1] (moved 95821.0), touching nothing
- ballL2_2: [-27.1, 14.8, 508.4] -> [876.5, -100.0, -222018.9] (moved 222529.2), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [1258.3, -125.0, -401454.7] (moved 402015.2), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [1640.1, -150.0, -633668.4] (moved 634279.1), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [2021.8, -175.0, -918660.2] (moved 919320.9), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [2403.6, -200.0, -1256429.9] (moved 1257140.7), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [2785.4, -225.0, -1646977.7] (moved 1647738.5), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [19.5, 14.3, 360.4] (moved 533.5), touching FR1_strip, M, rFR7
- spareR1: [150.0, -175.0, -110.5] -> [19.5, 13.6, 310.3] (moved 479.2), touching FR1_strip, rFR6
- spareR2: [150.0, -150.0, -110.5] -> [25.1, 14.8, 258.8] (moved 423.2), touching FR1_strip, rFR5, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [23.6, 14.8, 209.3] (moved 371.2), touching FR1_strip, rFR4, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [19.5, 14.3, 160.4] (moved 321.6), touching FR0_strip, M, rFR3, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [19.5, 13.6, 110.3] (moved 271.3), touching M, rFR2, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [19.5, 13.6, 60.3] (moved 224.2), touching M, rFR1, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [3474.3, -25.0, -1528396.8] (moved 1528290.0), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [3474.3, 0.0, -1528396.8] (moved 1528290.0), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [3474.3, 25.0, -1528396.8] (moved 1528290.0), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-34.6, 14.3, 360.4] (moved 530.1), touching FL1_strip, F_L, rFL7
- spareL1: [-150.0, -175.0, -110.5] -> [-34.8, 13.4, 310.4] (moved 475.3), touching FL1_strip, F_L, rFL6
- spareL2: [-150.0, -150.0, -110.5] -> [-34.8, 13.4, 260.4] (moved 421.3), touching FL1_strip, F_L, rFL5, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-28.9, 14.8, 208.8] (moved 369.0), touching FL1_strip, rFL4, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-34.6, 14.3, 160.4] (moved 315.8), touching FL0_strip, F_L, rFL3, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-34.8, 13.4, 110.4] (moved 264.3), touching FL0_strip, F_L, rFL2, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-34.8, 13.4, 60.4] (moved 215.6), touching FL0_strip, F_L, rFL1, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [4477.3, -25.0, -1613266.2] (moved 1613162.4), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [4477.3, -0.0, -1613266.2] (moved 1613162.4), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [4477.3, 25.0, -1613266.2] (moved 1613162.4), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 105, gravity tilted across the lane by -1 x asin(-s / 200) (up to 15.2 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 1, 'L': 8}. Largest drive force 59.7 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 60 | 110 | 160 | 209 | 259 | 310 | 360 | +50.0 |
| ballL0_1 | 58 | 110 | 160 | 209 | 260 | 310 | 360 | 410 | +50.0 |
| ballL0_2 | 108 | 159 | 210 | 260 | 310 | 360 | 410 | 460 | +50.0 |
| ballL0_3 | 158 | 210 | 260 | 310 | 360 | 409 | 459 | 510 | +50.0 |
| ballL1_0 | 208 | 260 | 310 | 360 | 409 | 460 | 510 | 560 | +50.0 |
| ballL1_1 | 258 | 310 | 360 | 410 | 460 | 510 | 560 | 609 | +50.0 |
| ballL1_2 | 308 | 359 | 409 | 460 | 510 | 560 | 609 | 660 | +50.1 |
| ballL1_3 | 358 | 410 | 460 | 510 | 560 | 609 | 660 | 710 | +50.0 |
| ballL2_0 | 408 | 460 | 510 | 560 | 609 | 660 | 710 | 760 | +50.0 |
| ballL2_1 | 458 | 510 | 560 | 610 | 660 | 710 | 760 |  | +50.0 |
| ballL2_2 | 508 | 559 | 609 | 660 | 710 | 760 |  |  | +50.1 |
| ballL2_3 | 558 | 610 | 660 | 710 | 760 |  |  |  | +50.0 |
| ballL3_0 | 608 | 660 | 710 | 760 |  |  |  |  | +50.0 |
| ballL3_1 | 658 | 710 | 760 |  |  |  |  |  | +51.0 |
| ballL3_2 | 708 | 759 |  |  |  |  |  |  | +50.1 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 60 | 110 | 160 | 209 | 260 | 310 | 360 | +50.0 |
| ballR0_1 | 58 | 110 | 160 | 209 | 259 | 309 | 360 | 409 | +50.0 |
| ballR0_2 | 108 | 160 | 209 | 259 | 310 | 360 | 410 | 459 | +49.8 |
| ballR0_3 | 158 | 210 | 260 | 310 | 360 | 409 | 460 | 510 | +50.0 |
| ballR1_0 | 208 | 260 | 310 | 360 | 409 | 460 | 510 | 560 | +50.0 |
| ballR1_1 | 258 | 310 | 360 | 409 | 459 | 510 | 560 | 609 | +50.0 |
| ballR1_2 | 308 | 360 | 409 | 460 | 510 | 560 | 609 | 659 | +50.0 |
| ballR1_3 | 358 | 410 | 460 | 510 | 560 | 609 | 659 | 710 | +50.0 |
| ballR2_0 | 408 | 460 | 510 | 560 | 609 | 660 | 710 |  | +50.0 |
| ballR2_1 | 458 | 510 | 560 | 609 | 659 | 710 |  |  | +50.3 |
| ballR2_2 | 508 | 560 | 609 | 660 | 710 |  |  |  | +50.9 |
| ballR2_3 | 558 | 610 | 660 | 710 |  |  |  |  | +50.0 |
| ballR3_0 | 608 | 660 | 710 |  |  |  |  |  | +51.0 |
| ballR3_1 | 658 | 710 |  |  |  |  |  |  | +51.9 |
| ballR3_2 | 708 |  |  |  |  |  |  |  |  |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 60 | 110 | 160 | 209 | 260 | 310 | +50.0 |
| spareL1 |  |  |  | 60 | 110 | 160 | 209 | 260 | +50.0 |
| spareL2 |  |  |  |  | 59 | 110 | 160 | 209 | +50.6 |
| spareL3 |  |  |  |  |  | 60 | 110 | 160 | +50.0 |
| spareL4 |  |  |  |  |  |  | 60 | 110 | +50.0 |
| spareL5 |  |  |  |  |  |  |  | 60 |  |
| spareR0 |  |  | 60 | 110 | 160 | 209 | 260 | 310 | +50.0 |
| spareR1 |  |  |  | 60 | 110 | 160 | 209 | 260 | +50.0 |
| spareR2 |  |  |  |  | 60 | 110 | 160 | 209 | +50.0 |
| spareR3 |  |  |  |  |  | 60 | 110 | 160 | +50.0 |
| spareR4 |  |  |  |  |  |  | 60 | 110 | +50.0 |
| spareR5 |  |  |  |  |  |  |  | 60 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
