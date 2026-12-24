# ring_lift_S180_sign-1_piv0.001_tiltaxy: FAIL

2026-12-24T09:38:14. Parts: 170, joints: 193, cut part files covered: 6.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 170 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 200 bolt/axle passages checked against real holes and slots
- ok   interference: 170 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 0
- ballR0_0: [27.1, 14.8, 8.4] -> [27.0, 12.1, 455.6] (moved 447.2), touching FR2_in, rFR9, rMR10
- ballR0_1: [27.1, 14.8, 58.4] -> [27.0, 12.1, 505.6] (moved 447.2), touching FR2_in, rFR10, rMR11
- ballR0_2: [27.1, 14.8, 108.4] -> [27.0, 12.1, 555.6] (moved 447.2), touching FR2_in, rFR11, rMR12
- ballR0_3: [27.1, 14.8, 158.4] -> [27.0, 12.1, 605.6] (moved 447.2), touching FR3_in, rFR12, rMR13
- ballR1_0: [27.1, 14.8, 208.4] -> [27.0, 12.1, 655.6] (moved 447.2), touching FR3_in, rFR13, rMR14
- ballR1_1: [27.1, 14.8, 258.4] -> [27.0, 12.1, 705.6] (moved 447.2), touching FR3_in, rFR14, rMR15
- ballR1_2: [27.1, 14.8, 308.4] -> [27.0, 12.1, 755.6] (moved 447.2), touching FR3_in, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [250.0, 911.9, -16979.0] (moved 17362.1), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [250.0, 1857.6, -84767.2] (moved 85195.9), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [250.0, 2734.6, -204530.6] (moved 205007.2), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [250.0, 3525.4, -376321.4] (moved 376846.2), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [250.0, 4211.6, -600213.6] (moved 600786.7), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [250.0, 4768.0, -876306.6] (moved 876927.9), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [250.0, 4659.2, -1209482.0] (moved 1210149.4), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [250.0, 5164.8, -1204741.9] (moved 1205461.3), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [250.0, 4670.9, -1591749.8] (moved 1592515.1), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.0, 12.1, 455.6] (moved 447.2), touching FL2_in, rFL9, rML10
- ballL0_1: [-27.1, 14.8, 58.4] -> [-27.0, 12.1, 505.6] (moved 447.2), touching FL2_in, rFL10, rML11
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.0, 12.1, 555.6] (moved 447.2), touching FL2_in, rFL11, rML12
- ballL0_3: [-27.1, 14.8, 158.4] -> [-27.0, 12.1, 605.6] (moved 447.2), touching FL3_in, rFL12, rML13
- ballL1_0: [-27.1, 14.8, 208.4] -> [-27.0, 12.1, 655.6] (moved 447.2), touching FL3_in, rFL13, rML14
- ballL1_1: [-27.1, 14.8, 258.4] -> [-27.0, 12.1, 705.6] (moved 447.2), touching FL3_in, rFL14, rML15
- ballL1_2: [-27.1, 14.8, 308.4] -> [-27.0, 12.1, 755.6] (moved 447.2), touching FL3_in, rFL15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-250.0, 911.9, -16979.0] (moved 17362.1), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-250.0, 1857.6, -84767.2] (moved 85195.9), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-250.0, 2734.6, -204530.6] (moved 205007.2), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-250.0, 3525.4, -376321.4] (moved 376846.2), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-250.0, 4211.6, -600213.6] (moved 600786.7), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-250.0, 4768.0, -876306.6] (moved 876927.9), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-250.0, 4659.2, -1209482.0] (moved 1210149.4), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-250.0, 5164.8, -1204741.9] (moved 1205461.3), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-250.0, 4670.9, -1591749.8] (moved 1592515.1), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [150.0, 5358.9, -1585737.2] (moved 1585636.5), touching nothing, TUNNEL RISK
- spareR1: [150.0, -175.0, -110.5] -> [150.0, 5934.3, -1580308.5] (moved 1580209.9), touching nothing, TUNNEL RISK
- spareR2: [150.0, -150.0, -110.5] -> [150.0, 6424.9, -1575282.0] (moved 1575185.2), touching nothing, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [150.0, 6849.4, -1570544.5] (moved 1570449.6), touching nothing, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [150.0, 7217.8, -1566027.9] (moved 1565934.5), touching nothing, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [150.0, 7538.4, -1561684.3] (moved 1561592.4), touching nothing, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [150.0, 7815.7, -1557475.1] (moved 1557384.5), touching nothing, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [150.0, 8054.8, -1553377.2] (moved 1553287.7), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [150.0, 8259.0, -1549363.8] (moved 1549275.3), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [150.0, 8429.9, -1545420.2] (moved 1545332.6), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-150.0, 5358.9, -1585737.2] (moved 1585636.5), touching nothing, TUNNEL RISK
- spareL1: [-150.0, -175.0, -110.5] -> [-150.0, 5934.3, -1580308.5] (moved 1580209.9), touching nothing, TUNNEL RISK
- spareL2: [-150.0, -150.0, -110.5] -> [-150.0, 6424.9, -1575282.0] (moved 1575185.2), touching nothing, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-150.0, 6849.4, -1570544.5] (moved 1570449.6), touching nothing, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-150.0, 7217.8, -1566027.9] (moved 1565934.5), touching nothing, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-150.0, 7538.4, -1561684.3] (moved 1561592.4), touching nothing, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-150.0, 7815.7, -1557475.1] (moved 1557384.5), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-150.0, 8054.8, -1553377.2] (moved 1553287.7), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-150.0, 8259.0, -1549363.8] (moved 1549275.3), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-150.0, 8429.9, -1545420.2] (moved 1545332.6), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 180, gravity tilted across the lane by -1 x asin(-s / 200) (up to 26.7 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 0, 'L': 0}; delivered past the top {'R': 9, 'L': 9}. Largest drive force 114.8 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 106 | 156 | 206 | 256 | 306 | 356 | 406 | +50.0 |
| ballL0_1 | 58 | 156 | 206 | 256 | 306 | 356 | 406 | 456 | +50.0 |
| ballL0_2 | 108 | 206 | 256 | 306 | 356 | 406 | 456 | 506 | +50.0 |
| ballL0_3 | 158 | 256 | 306 | 356 | 406 | 456 | 506 | 556 | +50.0 |
| ballL1_0 | 208 | 306 | 356 | 406 | 456 | 506 | 556 | 606 | +50.0 |
| ballL1_1 | 258 | 356 | 406 | 456 | 506 | 556 | 606 | 656 | +50.0 |
| ballL1_2 | 308 | 406 | 456 | 506 | 556 | 606 | 656 | 706 | +50.0 |
| ballL1_3 | 358 | 456 | 506 | 556 | 606 | 656 | 706 | 756 | +50.0 |
| ballL2_0 | 408 | 506 | 556 | 606 | 656 | 706 | 756 |  | +50.0 |
| ballL2_1 | 458 | 556 | 606 | 656 | 706 | 756 |  |  | +50.0 |
| ballL2_2 | 508 | 606 | 656 | 706 | 756 |  |  |  | +50.0 |
| ballL2_3 | 558 | 656 | 706 | 756 |  |  |  |  | +50.0 |
| ballL3_0 | 608 | 706 | 756 |  |  |  |  |  | +73.6 |
| ballL3_1 | 658 | 757 |  |  |  |  |  |  | +98.4 |
| ballL3_2 | 708 | 757 |  |  |  |  |  |  | +48.9 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 106 | 156 | 206 | 256 | 306 | 356 | 406 | +50.0 |
| ballR0_1 | 58 | 156 | 206 | 256 | 306 | 356 | 406 | 456 | +50.0 |
| ballR0_2 | 108 | 206 | 256 | 306 | 356 | 406 | 456 | 506 | +50.0 |
| ballR0_3 | 158 | 256 | 306 | 356 | 406 | 456 | 506 | 556 | +50.0 |
| ballR1_0 | 208 | 306 | 356 | 406 | 456 | 506 | 556 | 606 | +50.0 |
| ballR1_1 | 258 | 356 | 406 | 456 | 506 | 556 | 606 | 656 | +50.0 |
| ballR1_2 | 308 | 406 | 456 | 506 | 556 | 606 | 656 | 706 | +50.0 |
| ballR1_3 | 358 | 456 | 506 | 556 | 606 | 656 | 706 | 756 | +50.0 |
| ballR2_0 | 408 | 506 | 556 | 606 | 656 | 706 | 756 |  | +50.0 |
| ballR2_1 | 458 | 556 | 606 | 656 | 706 | 756 |  |  | +50.0 |
| ballR2_2 | 508 | 606 | 656 | 706 | 756 |  |  |  | +50.0 |
| ballR2_3 | 558 | 656 | 706 | 756 |  |  |  |  | +50.0 |
| ballR3_0 | 608 | 706 | 756 |  |  |  |  |  | +73.6 |
| ballR3_1 | 658 | 757 |  |  |  |  |  |  | +98.4 |
| ballR3_2 | 708 | 757 |  |  |  |  |  |  | +48.9 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
