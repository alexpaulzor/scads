# ring_lift_S180_flat10: FAIL

2026-12-24T05:14:16. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- **FAIL** interference: rFR0 x ballR0_0: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 0.5]
- **FAIL** interference: rFR1 x ballR0_1: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 50.5]
- **FAIL** interference: rFR2 x ballR0_2: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 100.5]
- **FAIL** interference: rFR3 x ballR0_3: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 150.5]
- **FAIL** interference: rFR4 x ballR1_0: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 200.5]
- **FAIL** interference: rFR5 x ballR1_1: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 250.5]
- **FAIL** interference: rFR6 x ballR1_2: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 300.5]
- **FAIL** interference: rFR7 x ballR1_3: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 350.5]
- **FAIL** interference: rFR8 x ballR2_0: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 400.5]
- **FAIL** interference: rFR9 x ballR2_1: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 450.5]
- **FAIL** interference: rFR10 x ballR2_2: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 500.5]
- **FAIL** interference: rFR11 x ballR2_3: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 550.5]
- **FAIL** interference: rFR12 x ballR3_0: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 600.5]
- **FAIL** interference: rFR13 x ballR3_1: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 650.5]
- **FAIL** interference: rFR14 x ballR3_2: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 700.5]
- **FAIL** interference: rFR15 x ballR3_3: 4.184 mm^3 overlap near [27.0, 19.200000762939453, 750.5]
- **FAIL** interference: rFL0 x ballL0_0: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 0.5]
- **FAIL** interference: rFL1 x ballL0_1: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 50.5]
- **FAIL** interference: rFL2 x ballL0_2: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 100.5]
- **FAIL** interference: rFL3 x ballL0_3: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 150.5]
- **FAIL** interference: rFL4 x ballL1_0: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 200.5]
- **FAIL** interference: rFL5 x ballL1_1: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 250.5]
- **FAIL** interference: rFL6 x ballL1_2: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 300.5]
- **FAIL** interference: rFL7 x ballL1_3: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 350.5]
- **FAIL** interference: rFL8 x ballL2_0: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 400.5]
- **FAIL** interference: rFL9 x ballL2_1: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 450.5]
- **FAIL** interference: rFL10 x ballL2_2: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 500.5]
- **FAIL** interference: rFL11 x ballL2_3: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 550.5]
- **FAIL** interference: rFL12 x ballL3_0: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 600.5]
- **FAIL** interference: rFL13 x ballL3_1: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 650.5]
- **FAIL** interference: rFL14 x ballL3_2: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 700.5]
- **FAIL** interference: rFL15 x ballL3_3: 4.184 mm^3 overlap near [-27.0, 19.200000762939453, 750.5]
- **FAIL** interference: 186 parts, 32 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 0
- ballR0_0: [27.1, 14.8, 8.4] -> [34.8, 13.4, 460.4] (moved 452.1), touching FR2_strip, F_R, rFR9
- ballR0_1: [27.1, 14.8, 58.4] -> [34.8, 13.4, 510.4] (moved 452.1), touching FR2_strip, F_R, rFR10
- ballR0_2: [27.1, 14.8, 108.4] -> [34.6, 14.3, 560.5] (moved 452.1), touching FR2_strip, F_R, rFR11
- ballR0_3: [27.1, 14.8, 158.4] -> [34.8, 13.4, 610.4] (moved 452.1), touching FR3_strip, F_R, rFR12
- ballR1_0: [27.1, 14.8, 208.4] -> [34.8, 13.4, 660.4] (moved 452.1), touching FR3_strip, F_R, rFR13
- ballR1_1: [27.1, 14.8, 258.4] -> [34.8, 13.4, 710.4] (moved 452.1), touching FR3_strip, F_R, rFR14
- ballR1_2: [27.1, 14.8, 308.4] -> [34.6, 14.3, 760.5] (moved 452.1), touching FR3_strip, F_R, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [-241.3, -25.0, -21969.1] (moved 22329.2), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [-751.8, -50.0, -94566.9] (moved 94978.5), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-1262.4, -75.0, -218047.8] (moved 218510.1), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [-1773.0, -100.0, -392412.0] (moved 392924.6), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-2283.5, -125.0, -617659.4] (moved 618222.2), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-2794.1, -150.0, -893790.0] (moved 894402.9), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-3304.7, -200.0, -1220803.9] (moved 1221466.9), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-3304.7, -175.0, -1220803.9] (moved 1221516.9), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-3815.2, -225.0, -1598700.9] (moved 1599464.0), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-19.5, 13.6, 460.4] (moved 452.0), touching FL2_strip, rFL9
- ballL0_1: [-27.1, 14.8, 58.4] -> [-19.5, 13.6, 510.4] (moved 452.0), touching FL2_strip, rFL10
- ballL0_2: [-27.1, 14.8, 108.4] -> [-19.5, 14.3, 560.5] (moved 452.1), touching M, rFL11
- ballL0_3: [-27.1, 14.8, 158.4] -> [-19.5, 13.6, 610.4] (moved 452.0), touching FL3_strip, rFL12
- ballL1_0: [-27.1, 14.8, 208.4] -> [-19.5, 13.6, 660.4] (moved 452.0), touching FL3_strip, M, rFL13
- ballL1_1: [-27.1, 14.8, 258.4] -> [-19.5, 13.6, 710.4] (moved 452.0), touching FL3_strip, rFL14
- ballL1_2: [-27.1, 14.8, 308.4] -> [-2993.8, -16.2, -8038.2] (moved 8858.2), touching nothing
- ballL1_3: [-27.1, 14.8, 358.4] -> [-6063.0, -80.4, -63281.8] (moved 63925.9), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-9087.6, -132.8, -169677.6] (moved 170327.2), touching nothing, TUNNEL RISK
- ballL2_1: [-27.1, 14.8, 458.4] -> [-12059.2, -196.3, -327109.3] (moved 327788.7), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-15226.7, -268.0, -534523.5] (moved 535247.8), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-18078.3, -339.4, -794343.6] (moved 795107.0), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-21326.7, -381.9, -1103228.3] (moved 1104042.3), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-23950.9, -599.8, -1466788.2] (moved 1467641.8), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-28895.1, 236.9, -1485558.8] (moved 1486547.6), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-8655.3, -225.0, -1511031.1] (moved 1511814.2), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [34.6, 14.3, 360.5] (moved 530.1), touching FR1_strip, F_R, rFR7
- spareR1: [150.0, -175.0, -110.5] -> [34.8, 13.4, 310.4] (moved 475.3), touching FR1_strip, F_R, rFR6
- spareR2: [150.0, -150.0, -110.5] -> [34.8, 13.4, 260.4] (moved 421.4), touching FR1_strip, F_R, rFR5, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [34.8, 13.4, 210.4] (moved 368.0), touching FR1_strip, F_R, rFR4, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [34.6, 14.3, 160.5] (moved 315.9), touching FR0_strip, F_R, rFR3, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [34.8, 13.4, 110.4] (moved 264.4), touching FR0_strip, F_R, rFR2, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [34.8, 13.4, 60.4] (moved 215.7), touching FR0_strip, F_R, rFR1, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-6424.9, -25.0, -1575282.0] (moved 1575185.2), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-6424.9, -0.0, -1575282.0] (moved 1575185.2), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-6424.9, 25.0, -1575282.0] (moved 1575185.2), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-19.5, 14.3, 360.5] (moved 533.6), touching M, rFL7
- spareL1: [-150.0, -175.0, -110.5] -> [-19.5, 13.6, 310.4] (moved 479.3), touching FL1_strip, M, rFL6
- spareL2: [-150.0, -150.0, -110.5] -> [-19.5, 13.6, 260.4] (moved 425.8), touching FL1_strip, M, rFL5, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-19.5, 13.6, 210.4] (moved 373.1), touching M, rFL4, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-19.5, 14.3, 160.5] (moved 321.7), touching M, rFL3, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-19.5, 13.6, 110.4] (moved 271.4), touching M, rFL2, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-19.5, 13.6, 60.4] (moved 224.2), touching M, rFL1, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-8838.3, -25.0, -1526287.8] (moved 1526202.0), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-8838.3, 0.0, -1526287.8] (moved 1526202.0), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-8838.3, 25.0, -1526287.8] (moved 1526202.0), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 180, gravity tilted across the lane by +1 x asin(-s / 200) (up to 26.7 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 9, 'L': 1}. Largest drive force 71.6 N (the pendulum has to supply this through its link).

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
| ballL3_0 | 608 | 710 |  |  |  |  |  |  | +102.0 |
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
| ballR3_1 | 658 | 760 |  |  |  |  |  |  | +101.8 |
| ballR3_2 | 708 | 773 |  |  |  |  |  |  | +65.0 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 60 | 110 | 160 | 210 | 260 | 310 | +50.0 |
| spareL1 |  |  |  | 60 | 110 | 160 | 210 | 260 | +50.0 |
| spareL2 |  |  |  |  | 60 | 110 | 160 | 210 | +50.0 |
| spareL3 |  |  |  |  |  | 60 | 110 | 160 | +50.0 |
| spareL4 |  |  |  |  |  |  | 60 | 110 | +50.0 |
| spareL5 |  |  |  |  |  |  |  | 60 |  |
| spareR0 |  |  | 60 | 110 | 160 | 210 | 260 | 310 | +50.0 |
| spareR1 |  |  |  | 60 | 110 | 160 | 210 | 260 | +50.0 |
| spareR2 |  |  |  |  | 60 | 110 | 160 | 210 | +50.0 |
| spareR3 |  |  |  |  |  | 60 | 110 | 160 | +50.0 |
| spareR4 |  |  |  |  |  |  | 60 | 110 | +50.0 |
| spareR5 |  |  |  |  |  |  |  | 60 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
