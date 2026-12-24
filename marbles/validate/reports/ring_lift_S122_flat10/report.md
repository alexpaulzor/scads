# ring_lift_S122_flat10: FAIL

2026-12-24T05:14:39. Parts: 186, joints: 297, cut part files covered: 7.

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
- **FAIL** interference: rMR1 x ballR0_0: 50.821 mm^3 overlap near [27.0, 14.5, 13.899999618530273]
- **FAIL** interference: rMR2 x ballR0_1: 50.821 mm^3 overlap near [27.0, 14.5, 63.900001525878906]
- **FAIL** interference: rMR3 x ballR0_2: 50.821 mm^3 overlap near [27.0, 14.5, 113.9000015258789]
- **FAIL** interference: rMR4 x ballR0_3: 50.82 mm^3 overlap near [27.0, 14.5, 163.89999389648438]
- **FAIL** interference: rMR5 x ballR1_0: 50.82 mm^3 overlap near [27.0, 14.5, 213.89999389648438]
- **FAIL** interference: rMR6 x ballR1_1: 50.821 mm^3 overlap near [27.0, 14.5, 263.8999938964844]
- **FAIL** interference: rMR7 x ballR1_2: 50.821 mm^3 overlap near [27.0, 14.5, 313.8999938964844]
- **FAIL** interference: rMR8 x ballR1_3: 50.821 mm^3 overlap near [27.0, 14.5, 363.8999938964844]
- **FAIL** interference: rMR9 x ballR2_0: 50.821 mm^3 overlap near [27.0, 14.5, 413.8999938964844]
- **FAIL** interference: rMR10 x ballR2_1: 50.821 mm^3 overlap near [27.0, 14.5, 463.8999938964844]
- **FAIL** interference: rMR11 x ballR2_2: 50.822 mm^3 overlap near [27.0, 14.5, 513.9000244140625]
- **FAIL** interference: rMR12 x ballR2_3: 50.822 mm^3 overlap near [27.0, 14.5, 563.9000244140625]
- **FAIL** interference: rMR13 x ballR3_0: 50.822 mm^3 overlap near [27.0, 14.5, 613.9000244140625]
- **FAIL** interference: rMR14 x ballR3_1: 50.822 mm^3 overlap near [27.0, 14.5, 663.9000244140625]
- **FAIL** interference: rMR15 x ballR3_2: 50.822 mm^3 overlap near [27.0, 14.5, 713.9000244140625]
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
- **FAIL** interference: rML1 x ballL0_0: 50.821 mm^3 overlap near [-27.0, 14.5, 13.899999618530273]
- **FAIL** interference: rML2 x ballL0_1: 50.821 mm^3 overlap near [-27.0, 14.5, 63.900001525878906]
- **FAIL** interference: rML3 x ballL0_2: 50.821 mm^3 overlap near [-27.0, 14.5, 113.9000015258789]
- **FAIL** interference: rML4 x ballL0_3: 50.82 mm^3 overlap near [-27.0, 14.5, 163.89999389648438]
- **FAIL** interference: rML5 x ballL1_0: 50.82 mm^3 overlap near [-27.0, 14.5, 213.89999389648438]
- **FAIL** interference: rML6 x ballL1_1: 50.821 mm^3 overlap near [-27.0, 14.5, 263.8999938964844]
- **FAIL** interference: rML7 x ballL1_2: 50.821 mm^3 overlap near [-27.0, 14.5, 313.8999938964844]
- **FAIL** interference: rML8 x ballL1_3: 50.821 mm^3 overlap near [-27.0, 14.5, 363.8999938964844]
- **FAIL** interference: rML9 x ballL2_0: 50.821 mm^3 overlap near [-27.0, 14.5, 413.8999938964844]
- **FAIL** interference: rML10 x ballL2_1: 50.821 mm^3 overlap near [-27.0, 14.5, 463.8999938964844]
- **FAIL** interference: rML11 x ballL2_2: 50.822 mm^3 overlap near [-27.0, 14.5, 513.9000244140625]
- **FAIL** interference: rML12 x ballL2_3: 50.822 mm^3 overlap near [-27.0, 14.5, 563.9000244140625]
- **FAIL** interference: rML13 x ballL3_0: 50.822 mm^3 overlap near [-27.0, 14.5, 613.9000244140625]
- **FAIL** interference: rML14 x ballL3_1: 50.822 mm^3 overlap near [-27.0, 14.5, 663.9000244140625]
- **FAIL** interference: rML15 x ballL3_2: 50.822 mm^3 overlap near [-27.0, 14.5, 713.9000244140625]
- **FAIL** interference: 186 parts, 62 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 44
  - **rMR1 x spareR0**: 5.07 mm deep at t 2.34 s near [27.3, 12.1, 15.1]
  - **rML1 x spareL0**: 5.07 mm deep at t 2.34 s near [-27.3, 12.1, 15.1]
  - **rMR1 x spareR1**: 5.07 mm deep at t 4.68 s near [27.3, 12.1, 15.1]
  - **rML1 x spareL1**: 5.07 mm deep at t 4.68 s near [-27.3, 12.1, 15.1]
  - **rMR1 x spareR2**: 5.07 mm deep at t 7.02 s near [27.3, 12.1, 15.1]
  - **rML1 x spareL2**: 5.07 mm deep at t 7.02 s near [-27.3, 12.1, 15.1]
  - **rMR1 x spareR3**: 5.07 mm deep at t 9.36 s near [27.3, 12.1, 15.1]
  - **rML1 x spareL3**: 5.07 mm deep at t 9.36 s near [-27.3, 12.1, 15.1]
  - **rMR1 x spareR4**: 5.07 mm deep at t 11.7 s near [27.3, 12.1, 15.1]
  - **rML1 x spareL4**: 5.07 mm deep at t 11.7 s near [-27.3, 12.1, 15.1]
  - **rMR1 x spareR5**: 5.07 mm deep at t 14.04 s near [27.3, 12.1, 15.1]
  - **rML1 x spareL5**: 5.07 mm deep at t 14.04 s near [-27.3, 12.1, 15.1]
  - **rMR1 x spareR6**: 5.07 mm deep at t 16.38 s near [27.3, 12.1, 15.1]
  - **rML1 x spareL6**: 5.07 mm deep at t 16.38 s near [-27.3, 12.1, 15.1]
  - **ballR0_0 x rMR1**: 4.61 mm deep at t 0.0 s near [27.2, 12.2, 15.2]
  - **ballR0_1 x rMR2**: 4.61 mm deep at t 0.0 s near [27.2, 12.2, 65.2]
  - **ballR0_2 x rMR3**: 4.61 mm deep at t 0.0 s near [27.2, 12.2, 115.2]
  - **ballR0_3 x rMR4**: 4.61 mm deep at t 0.0 s near [27.2, 12.2, 165.2]
  - **ballR1_0 x rMR5**: 4.61 mm deep at t 0.0 s near [27.2, 12.2, 215.2]
  - **ballR1_1 x rMR6**: 4.61 mm deep at t 0.0 s near [27.2, 12.2, 265.2]
- ballR0_0: [27.1, 14.8, 8.4] -> [34.8, 13.4, 410.4] (moved 402.1), touching FR2_strip, F_R, rFR8, rMR9
- ballR0_1: [27.1, 14.8, 58.4] -> [34.8, 13.4, 460.4] (moved 402.1), touching FR2_strip, F_R, rFR9, rMR10
- ballR0_2: [27.1, 14.8, 108.4] -> [34.8, 13.4, 510.4] (moved 402.1), touching FR2_strip, F_R, rFR10, rMR11
- ballR0_3: [27.1, 14.8, 158.4] -> [34.6, 14.3, 560.5] (moved 402.1), touching FR2_strip, F_R, rFR11, rMR12
- ballR1_0: [27.1, 14.8, 208.4] -> [34.8, 13.4, 610.4] (moved 402.1), touching FR3_strip, F_R, rFR12, rMR13
- ballR1_1: [27.1, 14.8, 258.4] -> [34.8, 13.4, 660.4] (moved 402.1), touching FR3_strip, F_R, rFR13, rMR14
- ballR1_2: [27.1, 14.8, 308.4] -> [34.8, 13.4, 710.4] (moved 402.1), touching FR3_strip, F_R, rFR14, rMR15
- ballR1_3: [27.1, 14.8, 358.4] -> [34.6, 14.3, 760.5] (moved 402.1), touching FR3_strip, F_R, rFR15
- ballR2_0: [27.1, 14.8, 408.4] -> [-145.5, -50.0, -21726.9] (moved 22136.1), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-560.0, -75.0, -95559.4] (moved 96019.7), touching nothing
- ballR2_2: [27.1, 14.8, 508.4] -> [-974.5, -100.0, -221835.6] (moved 222346.3), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-1389.0, -125.0, -400555.6] (moved 401116.5), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-1803.5, -150.0, -631719.3] (moved 632330.4), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-2218.0, -175.0, -915326.7] (moved 915987.9), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-2632.5, -200.0, -1251377.8] (moved 1252089.1), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-3046.9, -225.0, -1639872.7] (moved 1640634.1), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-19.5, 13.6, 410.4] (moved 402.0), touching FL2_strip, rFL8
- ballL0_1: [-27.1, 14.8, 58.4] -> [-19.5, 13.6, 460.4] (moved 402.0), touching FL2_strip, rFL9, rML10
- ballL0_2: [-27.1, 14.8, 108.4] -> [-19.5, 13.6, 510.4] (moved 402.0), touching FL2_strip, M, rFL10, rML11
- ballL0_3: [-27.1, 14.8, 158.4] -> [-19.5, 16.3, 560.5] (moved 402.2), touching M, rFL11
- ballL1_0: [-27.1, 14.8, 208.4] -> [-19.5, 13.6, 610.4] (moved 402.0), touching rFL12, rML13
- ballL1_1: [-27.1, 14.8, 258.4] -> [-19.5, 13.6, 660.4] (moved 402.0), touching FL3_strip, rFL13, rML14
- ballL1_2: [-27.1, 14.8, 308.4] -> [-19.5, 13.6, 710.4] (moved 402.0), touching rFL14, rML15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-1705.0, -5.2, -7134.1] (moved 7678.1), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-3213.7, -53.7, -62176.4] (moved 62666.0), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-4739.7, -86.0, -169689.4] (moved 170213.1), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-6085.7, -165.3, -329232.0] (moved 329796.2), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-7569.6, -205.0, -541525.1] (moved 542136.1), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-9025.0, -268.8, -806220.6] (moved 806879.3), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-10349.8, -324.7, -1123025.8] (moved 1123731.7), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-11714.8, -392.3, -1492375.2] (moved 1493129.4), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-3390.5, -225.0, -1508627.5] (moved 1509389.7), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [34.6, 14.3, 360.5] (moved 530.1), touching FR1_strip, F_R, rFR7, rMR8
- spareR1: [150.0, -175.0, -110.5] -> [34.8, 13.4, 310.4] (moved 475.3), touching FR1_strip, F_R, rFR6, rMR7
- spareR2: [150.0, -150.0, -110.5] -> [34.8, 13.4, 260.4] (moved 421.4), touching FR1_strip, F_R, rFR5, rMR6, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [34.8, 13.4, 210.4] (moved 368.0), touching FR1_strip, F_R, rFR4, rMR5, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [34.6, 14.3, 160.5] (moved 315.9), touching FR0_strip, F_R, rFR3, rMR4, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [34.8, 13.4, 110.4] (moved 264.4), touching FR0_strip, F_R, rFR2, rMR3, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [34.8, 13.4, 60.4] (moved 215.7), touching FR0_strip, F_R, rFR1, rMR2, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-4983.3, -25.0, -1609309.7] (moved 1609207.5), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-4983.3, -0.0, -1609309.7] (moved 1609207.5), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-4983.3, 25.0, -1609309.7] (moved 1609207.5), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-19.5, 16.2, 360.5] (moved 534.4), touching rFL7, rML8
- spareL1: [-150.0, -175.0, -110.5] -> [-19.5, 13.6, 310.4] (moved 479.3), touching M, rFL6, rML7
- spareL2: [-150.0, -150.0, -110.5] -> [-19.5, 13.6, 260.4] (moved 425.8), touching M, rFL5, rML6, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-19.5, 13.6, 210.4] (moved 373.1), touching FL1_strip, rFL4, rML5, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-19.5, 16.3, 160.5] (moved 322.5), touching M, rFL3, rML4, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-19.5, 13.6, 110.4] (moved 271.4), touching M, rFL2, rML3, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-19.5, 13.6, 60.4] (moved 224.2), touching FL0_strip, rFL1, rML2, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-5210.9, -25.0, -1539312.5] (moved 1539210.4), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-5210.9, -0.0, -1539312.5] (moved 1539210.4), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-5210.9, 25.0, -1539312.5] (moved 1539210.4), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 122, gravity tilted across the lane by +1 x asin(-s / 200) (up to 17.8 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 8, 'L': 1}. Largest drive force 57.8 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 60 | 110 | 161 | 210 | 260 | 310 | 361 | +50.0 |
| ballL0_1 | 58 | 110 | 161 | 210 | 260 | 310 | 361 | 410 | +50.0 |
| ballL0_2 | 108 | 161 | 210 | 260 | 310 | 361 | 410 | 460 | +50.0 |
| ballL0_3 | 158 | 210 | 260 | 310 | 361 | 410 | 460 | 510 | +50.0 |
| ballL1_0 | 208 | 260 | 310 | 361 | 410 | 460 | 510 | 561 | +50.0 |
| ballL1_1 | 258 | 310 | 361 | 410 | 460 | 510 | 561 | 610 | +50.0 |
| ballL1_2 | 308 | 361 | 410 | 460 | 510 | 561 | 610 | 660 | +50.0 |
| ballL1_3 | 358 | 410 | 460 | 510 | 561 | 610 | 660 | 710 | +50.0 |
| ballL2_0 | 408 | 460 | 510 | 561 | 610 | 660 | 710 |  | +50.0 |
| ballL2_1 | 458 | 510 | 561 | 610 | 660 | 710 |  |  | +50.0 |
| ballL2_2 | 508 | 561 | 610 | 660 | 710 |  |  |  | +50.0 |
| ballL2_3 | 558 | 610 | 660 | 710 |  |  |  |  | +50.0 |
| ballL3_0 | 608 | 660 | 710 |  |  |  |  |  | +51.0 |
| ballL3_1 | 658 | 710 |  |  |  |  |  |  | +52.0 |
| ballL3_2 | 708 |  |  |  |  |  |  |  |  |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 60 | 110 | 160 | 210 | 260 | 310 | 360 | +50.0 |
| ballR0_1 | 58 | 110 | 160 | 210 | 260 | 310 | 360 | 410 | +50.0 |
| ballR0_2 | 108 | 160 | 210 | 260 | 310 | 360 | 410 | 460 | +50.0 |
| ballR0_3 | 158 | 210 | 260 | 310 | 360 | 410 | 460 | 510 | +50.0 |
| ballR1_0 | 208 | 260 | 310 | 360 | 410 | 460 | 510 | 560 | +50.0 |
| ballR1_1 | 258 | 310 | 360 | 410 | 460 | 510 | 560 | 610 | +50.0 |
| ballR1_2 | 308 | 360 | 410 | 460 | 510 | 560 | 610 | 660 | +50.0 |
| ballR1_3 | 358 | 410 | 460 | 510 | 560 | 610 | 660 | 710 | +50.0 |
| ballR2_0 | 408 | 460 | 510 | 560 | 610 | 660 | 710 | 760 | +50.0 |
| ballR2_1 | 458 | 510 | 560 | 610 | 660 | 710 | 760 |  | +50.0 |
| ballR2_2 | 508 | 560 | 610 | 660 | 710 | 760 |  |  | +50.0 |
| ballR2_3 | 558 | 610 | 660 | 710 | 760 |  |  |  | +50.0 |
| ballR3_0 | 608 | 660 | 710 | 760 |  |  |  |  | +50.0 |
| ballR3_1 | 658 | 710 | 760 |  |  |  |  |  | +51.0 |
| ballR3_2 | 708 | 760 |  |  |  |  |  |  | +52.0 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 60 | 110 | 161 | 210 | 260 | 310 | +50.0 |
| spareL1 |  |  |  | 60 | 110 | 161 | 210 | 260 | +50.0 |
| spareL2 |  |  |  |  | 60 | 110 | 161 | 210 | +50.0 |
| spareL3 |  |  |  |  |  | 60 | 110 | 161 | +50.1 |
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
