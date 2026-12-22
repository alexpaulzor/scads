# ring_lift_S120: FAIL

2026-12-22T00:14:57. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- **FAIL** interference: rMR1 x ballR0_0: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 14.899999618530273]
- **FAIL** interference: rMR2 x ballR0_1: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 64.9000015258789]
- **FAIL** interference: rMR3 x ballR0_2: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 114.9000015258789]
- **FAIL** interference: rMR4 x ballR0_3: 44.292 mm^3 overlap near [27.200000762939453, 13.300000190734863, 164.89999389648438]
- **FAIL** interference: rMR5 x ballR1_0: 44.292 mm^3 overlap near [27.200000762939453, 13.300000190734863, 214.89999389648438]
- **FAIL** interference: rMR6 x ballR1_1: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 264.8999938964844]
- **FAIL** interference: rMR7 x ballR1_2: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 314.8999938964844]
- **FAIL** interference: rMR8 x ballR1_3: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 364.8999938964844]
- **FAIL** interference: rMR9 x ballR2_0: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 414.8999938964844]
- **FAIL** interference: rMR10 x ballR2_1: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 464.8999938964844]
- **FAIL** interference: rMR11 x ballR2_2: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 514.9000244140625]
- **FAIL** interference: rMR12 x ballR2_3: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 564.9000244140625]
- **FAIL** interference: rMR13 x ballR3_0: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 614.9000244140625]
- **FAIL** interference: rMR14 x ballR3_1: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 664.9000244140625]
- **FAIL** interference: rMR15 x ballR3_2: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 714.9000244140625]
- **FAIL** interference: rML1 x ballL0_0: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 14.899999618530273]
- **FAIL** interference: rML2 x ballL0_1: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 64.9000015258789]
- **FAIL** interference: rML3 x ballL0_2: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 114.9000015258789]
- **FAIL** interference: rML4 x ballL0_3: 44.292 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 164.89999389648438]
- **FAIL** interference: rML5 x ballL1_0: 44.292 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 214.89999389648438]
- **FAIL** interference: rML6 x ballL1_1: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 264.8999938964844]
- **FAIL** interference: rML7 x ballL1_2: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 314.8999938964844]
- **FAIL** interference: rML8 x ballL1_3: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 364.8999938964844]
- **FAIL** interference: rML9 x ballL2_0: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 414.8999938964844]
- **FAIL** interference: rML10 x ballL2_1: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 464.8999938964844]
- **FAIL** interference: rML11 x ballL2_2: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 514.9000244140625]
- **FAIL** interference: rML12 x ballL2_3: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 564.9000244140625]
- **FAIL** interference: rML13 x ballL3_0: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 614.9000244140625]
- **FAIL** interference: rML14 x ballL3_1: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 664.9000244140625]
- **FAIL** interference: rML15 x ballL3_2: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 714.9000244140625]
- **FAIL** interference: 186 parts, 30 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 44
  - **rMR1 x spareR0**: 3.7 mm deep at t 2.34 s near [27.5, 11.2, 15.4]
  - **rML1 x spareL0**: 3.7 mm deep at t 2.34 s near [-27.5, 11.2, 15.4]
  - **rMR1 x spareR1**: 3.7 mm deep at t 4.68 s near [27.5, 11.2, 15.4]
  - **rML1 x spareL1**: 3.7 mm deep at t 4.68 s near [-27.5, 11.2, 15.4]
  - **rMR1 x spareR2**: 3.7 mm deep at t 7.02 s near [27.5, 11.2, 15.4]
  - **rML1 x spareL2**: 3.7 mm deep at t 7.02 s near [-27.5, 11.2, 15.4]
  - **rMR1 x spareR3**: 3.7 mm deep at t 9.36 s near [27.5, 11.2, 15.4]
  - **rML1 x spareL3**: 3.7 mm deep at t 9.36 s near [-27.5, 11.2, 15.4]
  - **rMR1 x spareR4**: 3.7 mm deep at t 11.7 s near [27.5, 11.2, 15.4]
  - **rML1 x spareL4**: 3.7 mm deep at t 11.7 s near [-27.5, 11.2, 15.4]
  - **rMR1 x spareR5**: 3.7 mm deep at t 14.04 s near [27.5, 11.2, 15.4]
  - **rML1 x spareL5**: 3.7 mm deep at t 14.04 s near [-27.5, 11.2, 15.4]
  - **rMR1 x spareR6**: 3.7 mm deep at t 16.38 s near [27.5, 11.2, 15.4]
  - **rML1 x spareL6**: 3.7 mm deep at t 16.38 s near [-27.5, 11.2, 15.4]
  - **ballR0_0 x rMR1**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 15.5]
  - **ballR0_1 x rMR2**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 65.5]
  - **ballR0_2 x rMR3**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 115.5]
  - **ballR0_3 x rMR4**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 165.5]
  - **ballR1_0 x rMR5**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 215.5]
  - **ballR1_1 x rMR6**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 265.5]
- ballR0_0: [27.1, 14.8, 8.4] -> [26.1, 14.8, 408.6] (moved 400.1), touching FR2_strip, rFR8, rMR9
- ballR0_1: [27.1, 14.8, 58.4] -> [26.2, 14.8, 458.6] (moved 400.1), touching FR2_strip, rFR9, rMR10
- ballR0_2: [27.1, 14.8, 108.4] -> [26.2, 14.8, 508.6] (moved 400.1), touching FR2_strip, rFR10, rMR11
- ballR0_3: [27.1, 14.8, 158.4] -> [26.2, 14.8, 558.6] (moved 400.1), touching FR2_strip, rFR11, rMR12
- ballR1_0: [27.1, 14.8, 208.4] -> [26.1, 14.8, 608.6] (moved 400.1), touching FR3_strip, rFR12, rMR13
- ballR1_1: [27.1, 14.8, 258.4] -> [26.2, 14.8, 658.6] (moved 400.1), touching FR3_strip, rFR13, rMR14
- ballR1_2: [27.1, 14.8, 308.4] -> [26.3, 14.8, 708.6] (moved 400.1), touching FR3_strip, rFR14, rMR15
- ballR1_3: [27.1, 14.8, 358.4] -> [26.2, 14.8, 758.6] (moved 400.1), touching FR3_strip, rFR15
- ballR2_0: [27.1, 14.8, 408.4] -> [-143.0, -50.0, -21710.3] (moved 22119.5), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-555.0, -75.0, -95552.6] (moved 96012.9), touching nothing
- ballR2_2: [27.1, 14.8, 508.4] -> [-967.0, -100.0, -221868.2] (moved 222378.9), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-1378.9, -125.0, -400657.0] (moved 401217.9), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-1790.9, -150.0, -631919.0] (moved 632530.1), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-2202.9, -175.0, -915654.3] (moved 916315.4), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-2614.8, -200.0, -1251862.7] (moved 1252574.0), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-3026.8, -225.0, -1640544.4] (moved 1641305.7), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.9, 14.8, 408.6] (moved 400.1), touching FL2_strip, rFL8, rML9
- ballL0_1: [-27.1, 14.8, 58.4] -> [-27.8, 14.8, 458.6] (moved 400.1), touching FL2_strip, rFL9, rML10
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.8, 14.8, 508.6] (moved 400.1), touching FL2_strip, rFL10, rML11
- ballL0_3: [-27.1, 14.8, 158.4] -> [-27.7, 14.8, 558.6] (moved 400.1), touching FL2_strip, rFL11, rML12
- ballL1_0: [-27.1, 14.8, 208.4] -> [-27.9, 14.8, 608.6] (moved 400.1), touching FL3_strip, rFL12, rML13
- ballL1_1: [-27.1, 14.8, 258.4] -> [-27.8, 14.8, 658.6] (moved 400.1), touching FL3_strip, rFL13, rML14
- ballL1_2: [-27.1, 14.8, 308.4] -> [-27.6, 14.8, 708.6] (moved 400.1), touching FL3_strip, rFL14, rML15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-27.8, 14.8, 758.6] (moved 400.1), touching FL3_strip, rFL15
- ballL2_0: [-27.1, 14.8, 408.4] -> [-674.6, -50.0, -8880.5] (moved 9311.7), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-1027.7, -75.0, -65448.6] (moved 65914.7), touching nothing
- ballL2_2: [-27.1, 14.8, 508.4] -> [-1380.8, -100.0, -174490.0] (moved 175003.7), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-1733.9, -125.0, -336004.6] (moved 336567.4), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-2087.0, -150.0, -549992.4] (moved 550604.7), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-2440.1, -175.0, -816453.4] (moved 817115.4), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-2793.2, -200.0, -1135387.6] (moved 1136099.5), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-3146.3, -225.0, -1506795.1] (moved 1507556.8), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [26.2, 14.8, 358.6] (moved 530.5), touching FR1_strip, rFR7, rMR8
- spareR1: [150.0, -175.0, -110.5] -> [26.3, 14.8, 308.6] (moved 476.3), touching FR1_strip, rFR6, rMR7
- spareR2: [150.0, -150.0, -110.5] -> [26.3, 14.8, 258.6] (moved 422.7), touching FR1_strip, rFR5, rMR6, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [26.1, 14.8, 208.6] (moved 369.7), touching FR1_strip, rFR4, rMR5, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [26.2, 14.8, 158.6] (moved 317.6), touching FR0_strip, rFR3, rMR4, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [26.3, 14.8, 108.6] (moved 267.1), touching FR0_strip, rFR2, rMR3, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [26.2, 14.8, 58.6] (moved 219.3), touching FR0_strip, rFR1, rMR2, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-4943.6, -25.0, -1609752.2] (moved 1609649.8), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-4943.6, 0.0, -1609752.2] (moved 1609649.8), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-4943.6, 25.0, -1609752.2] (moved 1609649.8), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-27.7, 14.8, 358.6] (moved 530.2), touching FL1_strip, rFL7, rML8
- spareL1: [-150.0, -175.0, -110.5] -> [-27.7, 14.8, 308.6] (moved 476.0), touching FL1_strip, rFL6, rML7
- spareL2: [-150.0, -150.0, -110.5] -> [-27.8, 14.8, 258.6] (moved 422.2), touching FL1_strip, rFL5, rML6, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-27.9, 14.8, 208.6] (moved 369.1), touching FL1_strip, rFL4, rML5, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-27.8, 14.8, 158.6] (moved 317.0), touching FL0_strip, rFL3, rML4, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-27.7, 14.8, 108.6] (moved 266.4), touching FL0_strip, rFL2, rML3, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-27.8, 14.8, 58.6] (moved 218.4), touching FL0_strip, rFL1, rML2, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-5091.4, -25.0, -1538855.7] (moved 1538753.2), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-5091.4, 0.0, -1538855.7] (moved 1538753.2), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-5091.4, 25.0, -1538855.7] (moved 1538753.2), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 120, gravity tilted across the lane by +1 x asin(-s / 199) (up to 17.5 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 8, 'L': 8}. Largest drive force 59.5 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 59 | 109 | 159 | 209 | 259 | 309 | 359 | +50.0 |
| ballL0_1 | 58 | 109 | 159 | 209 | 259 | 309 | 359 | 409 | +50.0 |
| ballL0_2 | 108 | 159 | 209 | 259 | 309 | 359 | 409 | 459 | +50.0 |
| ballL0_3 | 158 | 209 | 259 | 309 | 359 | 409 | 459 | 509 | +50.0 |
| ballL1_0 | 208 | 259 | 309 | 359 | 409 | 459 | 509 | 559 | +50.0 |
| ballL1_1 | 258 | 309 | 359 | 409 | 459 | 509 | 559 | 609 | +50.0 |
| ballL1_2 | 308 | 359 | 409 | 459 | 509 | 559 | 609 | 659 | +50.0 |
| ballL1_3 | 358 | 409 | 459 | 509 | 559 | 609 | 659 | 709 | +50.0 |
| ballL2_0 | 408 | 459 | 509 | 559 | 609 | 659 | 709 | 759 | +50.0 |
| ballL2_1 | 458 | 509 | 559 | 609 | 659 | 709 | 759 |  | +50.0 |
| ballL2_2 | 508 | 559 | 609 | 659 | 709 | 759 |  |  | +50.0 |
| ballL2_3 | 558 | 609 | 659 | 709 | 759 |  |  |  | +50.0 |
| ballL3_0 | 608 | 659 | 709 | 759 |  |  |  |  | +50.0 |
| ballL3_1 | 658 | 709 | 759 |  |  |  |  |  | +50.1 |
| ballL3_2 | 708 | 759 |  |  |  |  |  |  | +50.1 |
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
| ballR2_2 | 508 | 559 | 609 | 659 | 709 | 759 |  |  | +50.0 |
| ballR2_3 | 558 | 609 | 659 | 709 | 759 |  |  |  | +50.0 |
| ballR3_0 | 608 | 659 | 709 | 759 |  |  |  |  | +50.0 |
| ballR3_1 | 658 | 709 | 759 |  |  |  |  |  | +50.1 |
| ballR3_2 | 708 | 759 |  |  |  |  |  |  | +50.1 |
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
