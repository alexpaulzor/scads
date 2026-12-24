# ring_lift_S122: FAIL

2026-12-24T05:12:18. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- **FAIL** interference: rMR1 x ballR0_0: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 13.899999618530273]
- **FAIL** interference: rMR2 x ballR0_1: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 63.900001525878906]
- **FAIL** interference: rMR3 x ballR0_2: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 113.9000015258789]
- **FAIL** interference: rMR4 x ballR0_3: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 163.89999389648438]
- **FAIL** interference: rMR5 x ballR1_0: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 213.89999389648438]
- **FAIL** interference: rMR6 x ballR1_1: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 263.8999938964844]
- **FAIL** interference: rMR7 x ballR1_2: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 313.8999938964844]
- **FAIL** interference: rMR8 x ballR1_3: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 363.8999938964844]
- **FAIL** interference: rMR9 x ballR2_0: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 413.8999938964844]
- **FAIL** interference: rMR10 x ballR2_1: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 463.8999938964844]
- **FAIL** interference: rMR11 x ballR2_2: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 513.9000244140625]
- **FAIL** interference: rMR12 x ballR2_3: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 563.9000244140625]
- **FAIL** interference: rMR13 x ballR3_0: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 613.9000244140625]
- **FAIL** interference: rMR14 x ballR3_1: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 663.9000244140625]
- **FAIL** interference: rMR15 x ballR3_2: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 713.9000244140625]
- **FAIL** interference: rML1 x ballL0_0: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 13.899999618530273]
- **FAIL** interference: rML2 x ballL0_1: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 63.900001525878906]
- **FAIL** interference: rML3 x ballL0_2: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 113.9000015258789]
- **FAIL** interference: rML4 x ballL0_3: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 163.89999389648438]
- **FAIL** interference: rML5 x ballL1_0: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 213.89999389648438]
- **FAIL** interference: rML6 x ballL1_1: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 263.8999938964844]
- **FAIL** interference: rML7 x ballL1_2: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 313.8999938964844]
- **FAIL** interference: rML8 x ballL1_3: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 363.8999938964844]
- **FAIL** interference: rML9 x ballL2_0: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 413.8999938964844]
- **FAIL** interference: rML10 x ballL2_1: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 463.8999938964844]
- **FAIL** interference: rML11 x ballL2_2: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 513.9000244140625]
- **FAIL** interference: rML12 x ballL2_3: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 563.9000244140625]
- **FAIL** interference: rML13 x ballL3_0: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 613.9000244140625]
- **FAIL** interference: rML14 x ballL3_1: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 663.9000244140625]
- **FAIL** interference: rML15 x ballL3_2: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 713.9000244140625]
- **FAIL** interference: 186 parts, 30 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 44
  - **rMR1 x spareR0**: 4.57 mm deep at t 2.34 s near [27.6, 11.0, 14.8]
  - **rML1 x spareL0**: 4.57 mm deep at t 2.34 s near [-27.6, 11.0, 14.8]
  - **rMR1 x spareR1**: 4.57 mm deep at t 4.68 s near [27.6, 11.0, 14.8]
  - **rML1 x spareL1**: 4.57 mm deep at t 4.68 s near [-27.6, 11.0, 14.8]
  - **rMR1 x spareR2**: 4.57 mm deep at t 7.02 s near [27.6, 11.0, 14.8]
  - **rML1 x spareL2**: 4.57 mm deep at t 7.02 s near [-27.6, 11.0, 14.8]
  - **rMR1 x spareR3**: 4.57 mm deep at t 9.36 s near [27.6, 11.0, 14.8]
  - **rML1 x spareL3**: 4.57 mm deep at t 9.36 s near [-27.6, 11.0, 14.8]
  - **rMR1 x spareR4**: 4.57 mm deep at t 11.7 s near [27.6, 11.0, 14.8]
  - **rML1 x spareL4**: 4.57 mm deep at t 11.7 s near [-27.6, 11.0, 14.8]
  - **rMR1 x spareR5**: 4.57 mm deep at t 14.04 s near [27.6, 11.0, 14.8]
  - **rML1 x spareL5**: 4.57 mm deep at t 14.04 s near [-27.6, 11.0, 14.8]
  - **rMR1 x spareR6**: 4.57 mm deep at t 16.38 s near [27.6, 11.0, 14.8]
  - **rML1 x spareL6**: 4.57 mm deep at t 16.38 s near [-27.6, 11.0, 14.8]
  - **ballR0_0 x rMR1**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 14.9]
  - **ballR0_1 x rMR2**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 64.9]
  - **ballR0_2 x rMR3**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 114.9]
  - **ballR0_3 x rMR4**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 164.9]
  - **ballR1_0 x rMR5**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 214.9]
  - **ballR1_1 x rMR6**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 264.9]
- ballR0_0: [27.1, 14.8, 8.4] -> [28.1, 14.8, 408.6] (moved 400.2), touching FR2_strip, rFR8, rMR9
- ballR0_1: [27.1, 14.8, 58.4] -> [28.1, 14.8, 458.6] (moved 400.2), touching FR2_strip, rFR9, rMR10
- ballR0_2: [27.1, 14.8, 108.4] -> [28.1, 14.8, 508.6] (moved 400.2), touching FR2_strip, rFR10, rMR11
- ballR0_3: [27.1, 14.8, 158.4] -> [28.1, 14.8, 558.6] (moved 400.2), touching FR2_strip, rFR11, rMR12
- ballR1_0: [27.1, 14.8, 208.4] -> [28.1, 14.8, 608.6] (moved 400.2), touching FR3_strip, rFR12, rMR13
- ballR1_1: [27.1, 14.8, 258.4] -> [28.1, 14.8, 658.6] (moved 400.2), touching FR3_strip, rFR13, rMR14
- ballR1_2: [27.1, 14.8, 308.4] -> [28.1, 14.8, 708.6] (moved 400.2), touching FR3_strip, rFR14, rMR15
- ballR1_3: [27.1, 14.8, 358.4] -> [28.4, 14.8, 758.7] (moved 400.3), touching FR3_strip, rFR15
- ballR2_0: [27.1, 14.8, 408.4] -> [-145.5, -50.0, -21726.9] (moved 22136.1), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-560.0, -75.0, -95559.4] (moved 96019.7), touching nothing
- ballR2_2: [27.1, 14.8, 508.4] -> [-974.5, -100.0, -221835.6] (moved 222346.3), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-1389.0, -125.0, -400555.6] (moved 401116.5), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-1803.5, -150.0, -631719.3] (moved 632330.4), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-2218.0, -175.0, -915326.7] (moved 915987.9), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-2632.5, -200.0, -1251377.8] (moved 1252089.1), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-3046.9, -225.0, -1639872.7] (moved 1640634.1), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-25.9, 14.8, 408.6] (moved 400.2), touching FL2_strip, rFL8, rML9
- ballL0_1: [-27.1, 14.8, 58.4] -> [-25.9, 14.8, 458.6] (moved 400.2), touching FL2_strip, rFL9, rML10
- ballL0_2: [-27.1, 14.8, 108.4] -> [-24.9, 14.8, 508.9] (moved 400.4), touching FL2_strip, rFL10, rML11
- ballL0_3: [-27.1, 14.8, 158.4] -> [-25.9, 14.8, 558.6] (moved 400.2), touching FL2_strip, rFL11
- ballL1_0: [-27.1, 14.8, 208.4] -> [-25.9, 14.8, 608.6] (moved 400.2), touching FL3_strip, rFL12, rML13
- ballL1_1: [-27.1, 14.8, 258.4] -> [-25.9, 14.8, 658.6] (moved 400.2), touching FL3_strip, rFL13, rML14
- ballL1_2: [-27.1, 14.8, 308.4] -> [-25.9, 14.8, 708.6] (moved 400.2), touching FL3_strip, rFL14, rML15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-25.6, 14.8, 758.7] (moved 400.3), touching FL3_strip, rFL15
- ballL2_0: [-27.1, 14.8, 408.4] -> [-695.7, -50.0, -9081.6] (moved 9513.8), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-1080.7, -75.0, -65971.3] (moved 66438.1), touching nothing
- ballL2_2: [-27.1, 14.8, 508.4] -> [-1465.7, -100.0, -175304.6] (moved 175819.0), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-1850.6, -125.0, -337081.7] (moved 337645.1), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-2235.6, -150.0, -551302.6] (moved 551915.5), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-2620.6, -175.0, -817967.1] (moved 818629.7), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-3005.6, -200.0, -1137075.4] (moved 1137787.8), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-3390.5, -225.0, -1508627.5] (moved 1509389.7), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [28.1, 14.8, 358.6] (moved 530.1), touching FR1_strip, rFR7, rMR8
- spareR1: [150.0, -175.0, -110.5] -> [28.1, 14.8, 308.6] (moved 475.9), touching FR1_strip, rFR6, rMR7
- spareR2: [150.0, -150.0, -110.5] -> [28.2, 14.8, 258.6] (moved 422.2), touching FR1_strip, rFR5, rMR6, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [28.1, 14.8, 208.6] (moved 369.1), touching FR1_strip, rFR4, rMR5, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [28.1, 14.8, 158.6] (moved 316.9), touching FR0_strip, rFR3, rMR4, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [28.1, 14.8, 108.6] (moved 266.3), touching FR0_strip, rFR2, rMR3, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [28.1, 14.8, 58.6] (moved 218.3), touching FR0_strip, rFR1, rMR2, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-4983.3, -25.0, -1609309.7] (moved 1609207.5), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-4983.3, -0.0, -1609309.7] (moved 1609207.5), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-4983.3, 25.0, -1609309.7] (moved 1609207.5), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-25.9, 14.8, 358.6] (moved 530.6), touching FL1_strip, rFL7, rML8
- spareL1: [-150.0, -175.0, -110.5] -> [-25.9, 14.8, 308.6] (moved 476.5), touching FL1_strip, rFL6, rML7
- spareL2: [-150.0, -150.0, -110.5] -> [-24.9, 14.8, 258.9] (moved 423.3), touching FL1_strip, rFL5, rML6, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-24.9, 14.8, 208.9] (moved 370.4), touching FL1_strip, rFL4, rML5, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-25.9, 14.8, 158.6] (moved 317.8), touching FL0_strip, rFL3, rML4, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-25.9, 14.8, 108.6] (moved 267.3), touching FL0_strip, rFL2, rML3, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-24.9, 14.8, 58.9] (moved 220.3), touching FL0_strip, rFL1, rML2, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-5210.9, -25.0, -1539312.5] (moved 1539210.4), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-5210.9, -0.0, -1539312.5] (moved 1539210.4), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-5210.9, 25.0, -1539312.5] (moved 1539210.4), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 122, gravity tilted across the lane by +1 x asin(-s / 200) (up to 17.8 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 8, 'L': 8}. Largest drive force 57.1 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 59 | 109 | 159 | 209 | 259 | 309 | 359 | +50.0 |
| ballL0_1 | 58 | 109 | 159 | 209 | 259 | 309 | 359 | 409 | +50.0 |
| ballL0_2 | 108 | 159 | 209 | 259 | 309 | 359 | 409 | 459 | +50.1 |
| ballL0_3 | 158 | 209 | 259 | 309 | 359 | 409 | 459 | 509 | +50.0 |
| ballL1_0 | 208 | 259 | 309 | 359 | 409 | 459 | 509 | 559 | +50.0 |
| ballL1_1 | 258 | 309 | 359 | 409 | 459 | 509 | 559 | 609 | +50.0 |
| ballL1_2 | 308 | 359 | 409 | 459 | 509 | 559 | 609 | 659 | +50.0 |
| ballL1_3 | 358 | 409 | 459 | 509 | 559 | 609 | 659 | 709 | +50.0 |
| ballL2_0 | 408 | 459 | 509 | 559 | 609 | 659 | 709 | 759 | +50.0 |
| ballL2_1 | 458 | 509 | 559 | 609 | 659 | 709 | 759 |  | +50.0 |
| ballL2_2 | 508 | 559 | 609 | 659 | 709 | 759 |  |  | +50.1 |
| ballL2_3 | 558 | 609 | 659 | 709 | 759 |  |  |  | +50.1 |
| ballL3_0 | 608 | 659 | 709 | 759 |  |  |  |  | +50.2 |
| ballL3_1 | 658 | 709 | 759 |  |  |  |  |  | +50.2 |
| ballL3_2 | 708 | 759 |  |  |  |  |  |  | +50.3 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 59 | 109 | 159 | 209 | 259 | 309 | 359 | +50.0 |
| ballR0_1 | 58 | 109 | 159 | 209 | 259 | 309 | 359 | 409 | +50.0 |
| ballR0_2 | 108 | 159 | 209 | 259 | 309 | 359 | 409 | 459 | +50.0 |
| ballR0_3 | 158 | 209 | 259 | 309 | 359 | 409 | 459 | 509 | +50.0 |
| ballR1_0 | 208 | 259 | 309 | 359 | 409 | 459 | 509 | 559 | +50.0 |
| ballR1_1 | 258 | 309 | 359 | 409 | 459 | 509 | 559 | 609 | +50.0 |
| ballR1_2 | 308 | 359 | 409 | 459 | 509 | 559 | 609 | 659 | +50.0 |
| ballR1_3 | 358 | 409 | 459 | 509 | 559 | 609 | 659 | 709 | +50.0 |
| ballR2_0 | 408 | 459 | 509 | 559 | 609 | 659 | 709 | 759 | +50.0 |
| ballR2_1 | 458 | 509 | 559 | 609 | 659 | 709 | 759 |  | +50.0 |
| ballR2_2 | 508 | 559 | 609 | 659 | 709 | 759 |  |  | +50.1 |
| ballR2_3 | 558 | 609 | 659 | 709 | 759 |  |  |  | +50.1 |
| ballR3_0 | 608 | 659 | 709 | 759 |  |  |  |  | +50.1 |
| ballR3_1 | 658 | 709 | 759 |  |  |  |  |  | +50.1 |
| ballR3_2 | 708 | 759 |  |  |  |  |  |  | +50.4 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 59 | 109 | 159 | 209 | 259 | 309 | +50.0 |
| spareL1 |  |  |  | 59 | 109 | 159 | 209 | 259 | +50.0 |
| spareL2 |  |  |  |  | 59 | 109 | 159 | 209 | +50.0 |
| spareL3 |  |  |  |  |  | 59 | 109 | 159 | +50.0 |
| spareL4 |  |  |  |  |  |  | 59 | 109 | +50.0 |
| spareL5 |  |  |  |  |  |  |  | 59 |  |
| spareR0 |  |  | 59 | 109 | 159 | 209 | 259 | 309 | +50.0 |
| spareR1 |  |  |  | 59 | 109 | 159 | 209 | 259 | +50.0 |
| spareR2 |  |  |  |  | 59 | 109 | 159 | 209 | +50.0 |
| spareR3 |  |  |  |  |  | 59 | 109 | 159 | +50.0 |
| spareR4 |  |  |  |  |  |  | 59 | 109 | +50.0 |
| spareR5 |  |  |  |  |  |  |  | 59 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
