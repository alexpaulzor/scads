# ring_lift_S105_sign1_piv0.001_fold70: FAIL

2026-12-24T18:16:20. Parts: 170, joints: 193, cut part files covered: 6.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 170 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 200 bolt/axle passages checked against real holes and slots
- ok   interference: 170 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 0
- ballR0_0: [27.1, 14.8, 8.4] -> [27.1, 12.2, 405.7] (moved 397.3), touching FR2_in, rFR8
- ballR0_1: [27.1, 14.8, 58.4] -> [27.1, 12.2, 455.7] (moved 397.3), touching FR2_in, rFR9
- ballR0_2: [27.1, 14.8, 108.4] -> [27.1, 12.2, 505.7] (moved 397.3), touching FR2_in, rFR10
- ballR0_3: [27.1, 14.8, 158.4] -> [27.1, 12.2, 555.7] (moved 397.3), touching FR2_in, rFR11
- ballR1_0: [27.1, 14.8, 208.4] -> [27.1, 12.2, 605.7] (moved 397.3), touching FR3_in, rFR12
- ballR1_1: [27.1, 14.8, 258.4] -> [27.1, 12.2, 655.7] (moved 397.3), touching FR3_in, rFR13
- ballR1_2: [27.1, 14.8, 308.4] -> [27.1, 12.2, 705.7] (moved 397.3), touching FR3_in, rFR14
- ballR1_3: [27.1, 14.8, 358.4] -> [27.1, 12.2, 755.7] (moved 397.3), touching FR3_in, rFR15
- ballR2_0: [27.1, 14.8, 408.4] -> [-113.0, -50.0, -21481.3] (moved 21890.3), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-494.8, -75.0, -95361.1] (moved 95821.0), touching nothing
- ballR2_2: [27.1, 14.8, 508.4] -> [-876.5, -100.0, -222018.9] (moved 222529.2), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-1258.3, -125.0, -401454.7] (moved 402015.2), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-1640.1, -150.0, -633668.4] (moved 634279.1), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-2021.8, -175.0, -918660.2] (moved 919320.9), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-2403.6, -200.0, -1256429.9] (moved 1257140.7), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-2785.4, -225.0, -1646977.7] (moved 1647738.5), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-26.9, 12.2, 405.7] (moved 397.3), touching FL2_in, rFL8
- ballL0_1: [-27.1, 14.8, 58.4] -> [-26.9, 12.2, 455.7] (moved 397.3), touching FL2_in, rFL9
- ballL0_2: [-27.1, 14.8, 108.4] -> [-26.9, 12.2, 505.8] (moved 397.3), touching FL2_in, rFL10
- ballL0_3: [-27.1, 14.8, 158.4] -> [-26.9, 12.2, 555.7] (moved 397.3), touching FL2_in, rFL11
- ballL1_0: [-27.1, 14.8, 208.4] -> [-26.9, 12.2, 605.7] (moved 397.3), touching FL3_in, rFL12
- ballL1_1: [-27.1, 14.8, 258.4] -> [-26.9, 12.2, 655.7] (moved 397.3), touching FL3_in, rFL13
- ballL1_2: [-27.1, 14.8, 308.4] -> [-26.9, 12.2, 705.7] (moved 397.3), touching FL3_in, rFL14
- ballL1_3: [-27.1, 14.8, 358.4] -> [-26.9, 12.2, 755.7] (moved 397.3), touching FL3_in, rFL15
- ballL2_0: [-27.1, 14.8, 408.4] -> [-249.8, -50.0, -110.5] (moved 568.4), touching floor
- ballL2_1: [-27.1, 14.8, 458.4] -> [-249.6, -75.0, -110.5] (moved 617.4), touching floor
- ballL2_2: [-27.1, 14.8, 508.4] -> [-249.4, -100.0, -110.5] (moved 667.6), touching floor
- ballL2_3: [-27.1, 14.8, 558.4] -> [-249.2, -125.0, -110.5] (moved 718.6), touching floor
- ballL3_0: [-27.1, 14.8, 608.4] -> [-249.0, -150.0, -110.5] (moved 770.2), touching floor
- ballL3_1: [-27.1, 14.8, 658.4] -> [-248.8, -175.0, -110.5] (moved 822.4), touching floor
- ballL3_2: [-27.1, 14.8, 708.4] -> [-248.6, -200.0, -110.5] (moved 875.1), touching floor
- ballL3_3: [-27.1, 14.8, 758.4] -> [-248.4, -225.0, -110.5] (moved 928.2), touching floor
- spareR0: [150.0, -200.0, -110.5] -> [27.1, 12.2, 355.7] (moved 526.8), touching FR1_in, rFR7
- spareR1: [150.0, -175.0, -110.5] -> [27.1, 12.2, 305.7] (moved 472.6), touching FR1_in, rFR6
- spareR2: [150.0, -150.0, -110.5] -> [27.1, 12.2, 255.7] (moved 418.9), touching FR1_in, rFR5, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [27.1, 12.2, 205.7] (moved 365.9), touching FR1_in, rFR4, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [27.1, 12.2, 155.7] (moved 313.9), touching FR0_in, rFR3, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [27.1, 12.2, 105.8] (moved 263.5), touching FR0_in, rFR2, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [27.1, 12.2, 55.7] (moved 215.9), touching FR0_in, rFR1, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-4477.3, -25.0, -1613266.2] (moved 1613162.4), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-4477.3, -0.0, -1613266.2] (moved 1613162.4), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-4477.3, 25.0, -1613266.2] (moved 1613162.4), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-26.9, 12.2, 355.7] (moved 526.8), touching FL1_in, rFL7
- spareL1: [-150.0, -175.0, -110.5] -> [-26.9, 12.2, 305.7] (moved 472.7), touching FL1_in, rFL6
- spareL2: [-150.0, -150.0, -110.5] -> [-26.9, 12.2, 255.8] (moved 419.0), touching FL1_in, rFL5, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-26.9, 12.2, 205.7] (moved 366.0), touching FL1_in, rFL4, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-26.9, 12.2, 155.8] (moved 314.0), touching FL0_in, rFL3, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-26.9, 12.2, 105.7] (moved 263.6), touching FL0_in, rFL2, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-26.9, 12.2, 55.7] (moved 216.0), touching FL0_in, rFL1, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-3474.3, -25.0, -1528396.8] (moved 1528290.0), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-3474.3, 0.0, -1528396.8] (moved 1528290.0), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-3474.3, 25.0, -1528396.8] (moved 1528290.0), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 105, gravity tilted across the lane by +1 x asin(-s / 200) (up to 15.2 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 8, 'L': 8}. Largest drive force 66.7 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 56 | 106 | 156 | 206 | 256 | 306 | 356 | +50.0 |
| ballL0_1 | 58 | 106 | 156 | 206 | 256 | 306 | 356 | 406 | +50.0 |
| ballL0_2 | 108 | 156 | 206 | 256 | 306 | 356 | 406 | 456 | +50.0 |
| ballL0_3 | 158 | 206 | 256 | 306 | 356 | 406 | 456 | 506 | +50.0 |
| ballL1_0 | 208 | 256 | 306 | 356 | 406 | 456 | 506 | 556 | +50.0 |
| ballL1_1 | 258 | 306 | 356 | 406 | 456 | 506 | 556 | 606 | +50.0 |
| ballL1_2 | 308 | 356 | 406 | 456 | 506 | 556 | 606 | 656 | +50.0 |
| ballL1_3 | 358 | 406 | 456 | 506 | 556 | 606 | 656 | 706 | +50.0 |
| ballL2_0 | 408 | 456 | 506 | 556 | 606 | 656 | 706 | 756 | +50.0 |
| ballL2_1 | 458 | 506 | 556 | 606 | 656 | 706 | 756 |  | +50.0 |
| ballL2_2 | 508 | 556 | 606 | 656 | 706 | 756 |  |  | +50.0 |
| ballL2_3 | 558 | 606 | 656 | 706 | 756 |  |  |  | +50.0 |
| ballL3_0 | 608 | 656 | 706 | 756 |  |  |  |  | +50.0 |
| ballL3_1 | 658 | 706 | 756 |  |  |  |  |  | +48.7 |
| ballL3_2 | 708 | 756 |  |  |  |  |  |  | +47.3 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 56 | 106 | 156 | 206 | 256 | 306 | 356 | +50.0 |
| ballR0_1 | 58 | 106 | 156 | 206 | 256 | 306 | 356 | 406 | +50.0 |
| ballR0_2 | 108 | 156 | 206 | 256 | 306 | 356 | 406 | 456 | +50.0 |
| ballR0_3 | 158 | 206 | 256 | 306 | 356 | 406 | 456 | 506 | +50.0 |
| ballR1_0 | 208 | 256 | 306 | 356 | 406 | 456 | 506 | 556 | +50.0 |
| ballR1_1 | 258 | 306 | 356 | 406 | 456 | 506 | 556 | 606 | +50.0 |
| ballR1_2 | 308 | 356 | 406 | 456 | 506 | 556 | 606 | 656 | +50.0 |
| ballR1_3 | 358 | 406 | 456 | 506 | 556 | 606 | 656 | 706 | +50.0 |
| ballR2_0 | 408 | 456 | 506 | 556 | 606 | 656 | 706 | 756 | +50.0 |
| ballR2_1 | 458 | 506 | 556 | 606 | 656 | 706 | 756 |  | +50.0 |
| ballR2_2 | 508 | 556 | 606 | 656 | 706 | 756 |  |  | +50.0 |
| ballR2_3 | 558 | 606 | 656 | 706 | 756 |  |  |  | +50.0 |
| ballR3_0 | 608 | 656 | 706 | 756 |  |  |  |  | +50.0 |
| ballR3_1 | 658 | 706 | 756 |  |  |  |  |  | +48.7 |
| ballR3_2 | 708 | 756 |  |  |  |  |  |  | +47.3 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 56 | 106 | 156 | 206 | 256 | 306 | +50.0 |
| spareL1 |  |  |  | 56 | 106 | 156 | 206 | 256 | +50.0 |
| spareL2 |  |  |  |  | 56 | 106 | 156 | 206 | +50.0 |
| spareL3 |  |  |  |  |  | 56 | 106 | 156 | +50.0 |
| spareL4 |  |  |  |  |  |  | 56 | 106 | +50.0 |
| spareL5 |  |  |  |  |  |  |  | 56 |  |
| spareR0 |  |  | 56 | 106 | 156 | 206 | 256 | 306 | +50.0 |
| spareR1 |  |  |  | 56 | 106 | 156 | 206 | 256 | +50.0 |
| spareR2 |  |  |  |  | 56 | 106 | 156 | 206 | +50.0 |
| spareR3 |  |  |  |  |  | 56 | 106 | 156 | +50.0 |
| spareR4 |  |  |  |  |  |  | 56 | 106 | +50.0 |
| spareR5 |  |  |  |  |  |  |  | 56 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
