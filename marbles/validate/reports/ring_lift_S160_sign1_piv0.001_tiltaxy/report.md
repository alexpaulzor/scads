# ring_lift_S160_sign1_piv0.001_tiltaxy: FAIL

2026-12-24T09:41:39. Parts: 170, joints: 193, cut part files covered: 6.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 170 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 200 bolt/axle passages checked against real holes and slots
- ok   interference: 170 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 0
- ballR0_0: [27.1, 14.8, 8.4] -> [27.0, 12.1, 455.6] (moved 447.2), touching FR2_in, rFR9
- ballR0_1: [27.1, 14.8, 58.4] -> [27.0, 12.1, 505.6] (moved 447.2), touching FR2_in, rFR10
- ballR0_2: [27.1, 14.8, 108.4] -> [27.0, 12.1, 555.6] (moved 447.2), touching FR2_in, rFR11, rMR12
- ballR0_3: [27.1, 14.8, 158.4] -> [27.0, 12.1, 605.6] (moved 447.2), touching FR3_in, rFR12, rMR13
- ballR1_0: [27.1, 14.8, 208.4] -> [27.0, 12.1, 655.6] (moved 447.2), touching FR3_in, rFR13
- ballR1_1: [27.1, 14.8, 258.4] -> [27.0, 12.1, 705.6] (moved 447.2), touching FR3_in, rFR14, rMR15
- ballR1_2: [27.1, 14.8, 308.4] -> [27.0, 12.1, 755.6] (moved 447.2), touching FR3_in, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [250.0, -934.3, -15266.4] (moved 15655.2), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [250.0, -1938.8, -79518.2] (moved 79950.8), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [250.0, -2940.7, -194174.9] (moved 194655.9), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [250.0, -3927.8, -359231.8] (moved 359761.9), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [250.0, -4887.7, -574677.4] (moved 575256.7), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [250.0, -5807.9, -840491.8] (moved 841120.4), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [250.0, -6674.6, -1156645.1] (moved 1157322.9), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [7.0, 21214.8, -1309977.2] (moved 1310857.1), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [250.0, -7473.2, -1523095.8] (moved 1523872.6), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.0, 12.1, 455.6] (moved 447.2), touching FL2_in, rFL9
- ballL0_1: [-27.1, 14.8, 58.4] -> [-27.0, 12.1, 505.6] (moved 447.2), touching FL2_in, rFL10, rML11
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.0, 12.1, 555.6] (moved 447.2), touching FL2_in, rFL11, rML12
- ballL0_3: [-27.1, 14.8, 158.4] -> [-27.0, 12.1, 605.6] (moved 447.2), touching FL3_in, rFL12
- ballL1_0: [-27.1, 14.8, 208.4] -> [-27.0, 12.1, 655.6] (moved 447.2), touching FL3_in, rFL13
- ballL1_1: [-27.1, 14.8, 258.4] -> [-27.0, 12.1, 705.6] (moved 447.2), touching FL3_in, rFL14
- ballL1_2: [-27.1, 14.8, 308.4] -> [-27.0, 12.1, 755.6] (moved 447.2), touching FL3_in, rFL15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-250.0, -934.3, -15266.4] (moved 15655.2), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-250.0, -1938.8, -79518.2] (moved 79950.8), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-250.0, -2940.7, -194174.9] (moved 194655.9), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-250.0, -3927.8, -359231.8] (moved 359761.9), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-250.0, -4887.7, -574677.4] (moved 575256.7), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-250.0, -5807.9, -840491.8] (moved 841120.4), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-250.0, -6674.6, -1156645.1] (moved 1157322.9), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-93.6, 21208.9, -1309960.7] (moved 1310840.5), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-250.0, -7473.2, -1523095.8] (moved 1523872.6), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [150.0, -7610.3, -1527524.0] (moved 1527431.5), touching nothing, TUNNEL RISK
- spareR1: [150.0, -175.0, -110.5] -> [150.0, -7712.8, -1531883.6] (moved 1531791.6), touching nothing, TUNNEL RISK
- spareR2: [150.0, -150.0, -110.5] -> [150.0, -7781.6, -1536194.0] (moved 1536102.5), touching nothing, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [150.0, -7818.0, -1540473.5] (moved 1540382.3), touching nothing, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [150.0, -7822.9, -1544736.0] (moved 1544644.8), touching nothing, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [150.0, -7796.3, -1548996.2] (moved 1548905.0), touching nothing, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [150.0, -7738.4, -1553271.5] (moved 1553180.1), touching nothing, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [150.0, -7648.3, -1557575.2] (moved 1557483.3), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [150.0, -7525.6, -1561925.4] (moved 1561833.0), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [150.0, -7368.5, -1566338.7] (moved 1566245.7), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-150.0, -7610.3, -1527524.0] (moved 1527431.5), touching nothing, TUNNEL RISK
- spareL1: [-150.0, -175.0, -110.5] -> [-150.0, -7712.8, -1531883.6] (moved 1531791.6), touching nothing, TUNNEL RISK
- spareL2: [-150.0, -150.0, -110.5] -> [-150.0, -7781.6, -1536194.0] (moved 1536102.5), touching nothing, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-150.0, -7818.0, -1540473.5] (moved 1540382.3), touching nothing, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-150.0, -7822.9, -1544736.0] (moved 1544644.8), touching nothing, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-150.0, -7796.3, -1548996.2] (moved 1548905.0), touching nothing, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-150.0, -7738.4, -1553271.5] (moved 1553180.1), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-150.0, -7648.3, -1557575.2] (moved 1557483.3), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-150.0, -7525.6, -1561925.4] (moved 1561833.0), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-150.0, -7368.5, -1566338.7] (moved 1566245.7), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 160, gravity tilted across the lane by +1 x asin(-s / 200) (up to 23.6 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 0, 'L': 0}; delivered past the top {'R': 8, 'L': 8}. Largest drive force 69.4 N (the pendulum has to supply this through its link).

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
| ballL3_1 | 658 | 756 |  |  |  |  |  |  | +97.2 |
| ballL3_2 | 708 | 275 |  |  |  |  |  |  | -433.9 |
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
| ballR3_1 | 658 | 756 |  |  |  |  |  |  | +97.2 |
| ballR3_2 | 708 | 274 |  |  |  |  |  |  | -434.2 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
