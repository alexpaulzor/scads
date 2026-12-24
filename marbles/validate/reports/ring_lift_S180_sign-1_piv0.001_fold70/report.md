# ring_lift_S180_sign-1_piv0.001_fold70: FAIL

2026-12-24T18:16:25. Parts: 170, joints: 193, cut part files covered: 6.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 170 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 200 bolt/axle passages checked against real holes and slots
- ok   interference: 170 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 0
- ballR0_0: [27.1, 14.8, 8.4] -> [26.7, 12.2, 455.8] (moved 447.4), touching FR2_in, rFR9
- ballR0_1: [27.1, 14.8, 58.4] -> [26.7, 12.2, 505.8] (moved 447.4), touching FR2_in, rFR10, rMR11
- ballR0_2: [27.1, 14.8, 108.4] -> [26.7, 12.2, 555.8] (moved 447.4), touching FR2_in, rFR11
- ballR0_3: [27.1, 14.8, 158.4] -> [26.7, 12.1, 605.7] (moved 447.3), touching FR3_in, rFR12
- ballR1_0: [27.1, 14.8, 208.4] -> [26.7, 12.2, 655.8] (moved 447.4), touching FR3_in, rFR13, rMR14
- ballR1_1: [27.1, 14.8, 258.4] -> [26.7, 12.2, 705.8] (moved 447.4), touching FR3_in, rFR14, rMR15
- ballR1_2: [27.1, 14.8, 308.4] -> [26.8, 12.1, 755.7] (moved 447.2), touching FR3_in, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [1222.2, -50.0, -12834.7] (moved 13247.3), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [2284.1, -75.0, -74213.2] (moved 74655.8), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [3345.9, -100.0, -186474.8] (moved 186962.7), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [4407.8, -125.0, -349619.6] (moved 350155.5), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [5469.7, -150.0, -563647.7] (moved 564232.4), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [6531.6, -175.0, -828559.0] (moved 829192.9), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [7593.4, -200.0, -1144353.5] (moved 1145036.9), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-21232.4, 3026.3, -1291691.5] (moved 1292578.3), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [8655.3, -225.0, -1511031.1] (moved 1511814.2), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.3, 12.2, 455.8] (moved 447.4), touching FL2_in, rFL9, rML10
- ballL0_1: [-27.1, 14.8, 58.4] -> [-27.3, 12.2, 505.8] (moved 447.4), touching FL2_in, rFL10, rML11
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.3, 12.2, 555.8] (moved 447.4), touching FL2_in, rFL11, rML12
- ballL0_3: [-27.1, 14.8, 158.4] -> [-27.3, 12.2, 605.8] (moved 447.4), touching FL3_in, rFL12
- ballL1_0: [-27.1, 14.8, 208.4] -> [-27.3, 12.2, 655.8] (moved 447.4), touching FL3_in, rFL13, rML14
- ballL1_1: [-27.1, 14.8, 258.4] -> [-27.3, 12.2, 705.8] (moved 447.3), touching FL3_in, rFL14
- ballL1_2: [-27.1, 14.8, 308.4] -> [-27.3, 12.2, 755.8] (moved 447.4), touching FL3_in, rFL15
- ballL1_3: [-27.1, 14.8, 358.4] -> [241.3, -50.0, -21969.1] (moved 22329.3), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [751.8, -75.0, -94566.9] (moved 94978.5), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [1262.4, -100.0, -218047.8] (moved 218510.1), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [1773.0, -125.0, -392412.0] (moved 392924.6), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [2283.5, -150.0, -617659.4] (moved 618222.2), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [2794.1, -175.0, -893790.0] (moved 894402.9), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [3304.7, -200.0, -1220803.9] (moved 1221466.9), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-15892.0, 8531.6, -1287234.5] (moved 1288068.8), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [3815.2, -225.0, -1598700.9] (moved 1599464.0), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [26.7, 12.2, 355.8] (moved 526.9), touching FR1_in, rFR7, rMR8
- spareR1: [150.0, -175.0, -110.5] -> [26.7, 12.2, 305.8] (moved 472.7), touching FR1_in, rFR6
- spareR2: [150.0, -150.0, -110.5] -> [26.7, 12.2, 255.8] (moved 419.1), touching FR1_in, rFR5, rMR6, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [26.7, 12.2, 205.8] (moved 366.1), touching FR1_in, rFR4, rMR5, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [26.7, 12.2, 155.8] (moved 314.1), touching FR0_in, rFR3, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [26.7, 12.2, 105.8] (moved 263.7), touching FR0_in, rFR2, rMR3, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [26.7, 12.2, 55.8] (moved 216.1), touching FR0_in, rFR1, rMR2, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [8838.3, -25.0, -1526287.8] (moved 1526202.0), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [8838.3, 0.0, -1526287.8] (moved 1526202.0), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [8838.3, 25.0, -1526287.8] (moved 1526202.0), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-27.3, 12.2, 355.8] (moved 526.7), touching FL1_in, rFL7, rML8
- spareL1: [-150.0, -175.0, -110.5] -> [-27.3, 12.2, 305.8] (moved 472.6), touching FL1_in, rFL6, rML7
- spareL2: [-150.0, -150.0, -110.5] -> [-27.3, 12.2, 255.8] (moved 418.9), touching FL1_in, rFL5, rML6, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-27.3, 12.2, 205.8] (moved 365.9), touching FL1_in, rFL4, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-27.3, 12.2, 155.8] (moved 313.9), touching FL0_in, rFL3, rML4, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-27.3, 12.2, 105.8] (moved 263.5), touching FL0_in, rFL2, rML3, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-27.3, 12.2, 55.8] (moved 215.8), touching FL0_in, rFL1, rML2, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [6424.9, -25.0, -1575282.0] (moved 1575185.2), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [6424.9, 0.0, -1575282.0] (moved 1575185.2), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [6424.9, 25.0, -1575282.0] (moved 1575185.2), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 180, gravity tilted across the lane by -1 x asin(-s / 200) (up to 26.7 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 8, 'L': 8}. Largest drive force 75.0 N (the pendulum has to supply this through its link).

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
| ballL3_0 | 608 | 706 | 756 |  |  |  |  |  | +73.7 |
| ballL3_1 | 658 | 756 |  |  |  |  |  |  | +97.2 |
| ballL3_2 | 708 | 360 |  |  |  |  |  |  | -348.0 |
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
| ballR3_0 | 608 | 706 | 756 |  |  |  |  |  | +73.7 |
| ballR3_1 | 658 | 756 |  |  |  |  |  |  | +97.4 |
| ballR3_2 | 708 | 315 |  |  |  |  |  |  | -393.0 |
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
