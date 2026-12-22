# ring_lift_S140: FAIL

2026-12-22T00:15:20. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- **FAIL** interference: rMR1 x ballR0_0: 61.97 mm^3 overlap near [27.200000762939453, 14.300000190734863, 5.0]
- **FAIL** interference: rMR2 x ballR0_1: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 55.0]
- **FAIL** interference: rMR3 x ballR0_2: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 105.0]
- **FAIL** interference: rMR4 x ballR0_3: 61.97 mm^3 overlap near [27.200000762939453, 14.300000190734863, 155.0]
- **FAIL** interference: rMR5 x ballR1_0: 61.97 mm^3 overlap near [27.200000762939453, 14.300000190734863, 205.0]
- **FAIL** interference: rMR6 x ballR1_1: 61.97 mm^3 overlap near [27.200000762939453, 14.300000190734863, 255.0]
- **FAIL** interference: rMR7 x ballR1_2: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 305.0]
- **FAIL** interference: rMR8 x ballR1_3: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 355.0]
- **FAIL** interference: rMR9 x ballR2_0: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 405.0]
- **FAIL** interference: rMR10 x ballR2_1: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 455.0]
- **FAIL** interference: rMR11 x ballR2_2: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 505.0]
- **FAIL** interference: rMR12 x ballR2_3: 61.972 mm^3 overlap near [27.200000762939453, 14.300000190734863, 555.0]
- **FAIL** interference: rMR13 x ballR3_0: 61.972 mm^3 overlap near [27.200000762939453, 14.300000190734863, 605.0]
- **FAIL** interference: rMR14 x ballR3_1: 61.972 mm^3 overlap near [27.200000762939453, 14.300000190734863, 655.0]
- **FAIL** interference: rMR15 x ballR3_2: 61.972 mm^3 overlap near [27.200000762939453, 14.300000190734863, 705.0]
- **FAIL** interference: rML1 x ballL0_0: 61.97 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 5.0]
- **FAIL** interference: rML2 x ballL0_1: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 55.0]
- **FAIL** interference: rML3 x ballL0_2: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 105.0]
- **FAIL** interference: rML4 x ballL0_3: 61.97 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 155.0]
- **FAIL** interference: rML5 x ballL1_0: 61.97 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 205.0]
- **FAIL** interference: rML6 x ballL1_1: 61.97 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 255.0]
- **FAIL** interference: rML7 x ballL1_2: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 305.0]
- **FAIL** interference: rML8 x ballL1_3: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 355.0]
- **FAIL** interference: rML9 x ballL2_0: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 405.0]
- **FAIL** interference: rML10 x ballL2_1: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 455.0]
- **FAIL** interference: rML11 x ballL2_2: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 505.0]
- **FAIL** interference: rML12 x ballL2_3: 61.972 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 555.0]
- **FAIL** interference: rML13 x ballL3_0: 61.972 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 605.0]
- **FAIL** interference: rML14 x ballL3_1: 61.972 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 655.0]
- **FAIL** interference: rML15 x ballL3_2: 61.972 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 705.0]
- **FAIL** interference: 186 parts, 30 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 46
  - **ballR0_0 x rMR1**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 3.6]
  - **ballR0_1 x rMR2**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 53.6]
  - **ballR0_2 x rMR3**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 103.6]
  - **ballR0_3 x rMR4**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 153.6]
  - **ballR1_0 x rMR5**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 203.6]
  - **ballR1_1 x rMR6**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 253.6]
  - **ballR1_2 x rMR7**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 303.6]
  - **ballR1_3 x rMR8**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 353.6]
  - **ballR2_0 x rMR9**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 403.6]
  - **ballR2_1 x rMR10**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 453.6]
  - **ballR2_2 x rMR11**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 503.6]
  - **ballR2_3 x rMR12**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 553.6]
  - **ballR3_0 x rMR13**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 603.6]
  - **ballR3_1 x rMR14**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 653.6]
  - **ballR3_2 x rMR15**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 703.6]
  - **ballL0_0 x rML1**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 3.6]
  - **ballL0_1 x rML2**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 53.6]
  - **ballL0_2 x rML3**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 103.6]
  - **ballL0_3 x rML4**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 153.6]
  - **ballL1_0 x rML5**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 203.6]
- ballR0_0: [27.1, 14.8, 8.4] -> [26.2, 14.8, 458.6] (moved 450.1), touching FR2_strip, rFR9, rMR10
- ballR0_1: [27.1, 14.8, 58.4] -> [26.2, 14.8, 508.6] (moved 450.1), touching FR2_strip, rFR10, rMR11
- ballR0_2: [27.1, 14.8, 108.4] -> [26.2, 14.8, 558.6] (moved 450.1), touching FR2_strip, rFR11, rMR12
- ballR0_3: [27.1, 14.8, 158.4] -> [26.2, 14.8, 608.6] (moved 450.1), touching FR3_strip, rFR12, rMR13
- ballR1_0: [27.1, 14.8, 208.4] -> [26.2, 14.8, 658.6] (moved 450.1), touching FR3_strip, rFR13, rMR14
- ballR1_1: [27.1, 14.8, 258.4] -> [26.2, 14.8, 708.6] (moved 450.1), touching FR3_strip, rFR14, rMR15
- ballR1_2: [27.1, 14.8, 308.4] -> [26.2, 14.8, 758.6] (moved 450.1), touching FR3_strip, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [-178.7, -25.0, -21891.1] (moved 22250.6), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [-626.5, -50.0, -95491.5] (moved 95902.2), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-1074.3, -75.0, -221105.3] (moved 221566.5), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [-1522.1, -100.0, -398732.4] (moved 399243.9), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-1969.9, -125.0, -628372.8] (moved 628934.5), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-2417.7, -150.0, -910026.6] (moved 910638.3), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-2865.5, -200.0, -1243693.7] (moved 1244355.5), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-2865.5, -175.0, -1243693.7] (moved 1244405.5), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-3313.3, -225.0, -1629374.2] (moved 1630136.0), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.8, 14.8, 458.6] (moved 450.1), touching FL2_strip, rFL9, rML10
- ballL0_1: [-27.1, 14.8, 58.4] -> [-27.8, 14.8, 508.6] (moved 450.1), touching FL2_strip, rFL10, rML11
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.8, 14.8, 558.6] (moved 450.1), touching FL2_strip, rFL11, rML12
- ballL0_3: [-27.1, 14.8, 158.4] -> [-27.8, 14.8, 608.6] (moved 450.1), touching FL3_strip, rFL12, rML13
- ballL1_0: [-27.1, 14.8, 208.4] -> [-27.7, 14.8, 658.6] (moved 450.1), touching FL3_strip, rFL13
- ballL1_1: [-27.1, 14.8, 258.4] -> [-27.8, 14.8, 708.6] (moved 450.1), touching FL3_strip, rFL14, rML15
- ballL1_2: [-27.1, 14.8, 308.4] -> [-27.8, 14.8, 758.6] (moved 450.1), touching FL3_strip, rFL15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-909.9, -50.0, -10883.5] (moved 11276.8), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-1591.2, -75.0, -70345.8] (moved 70771.6), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-2272.6, -100.0, -181821.4] (moved 182293.7), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-2953.9, -125.0, -345310.3] (moved 345831.2), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-3635.3, -150.0, -560812.6] (moved 561382.7), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-4316.6, -175.0, -828328.2] (moved 828947.8), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-4998.0, -200.0, -1147857.2] (moved 1148526.4), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-17084.7, -1247.0, -1489016.1] (moved 1489822.7), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-5679.3, -225.0, -1519399.5] (moved 1520168.4), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [26.2, 14.8, 408.6] (moved 575.2), touching rFR8
- spareR1: [150.0, -175.0, -110.5] -> [26.2, 14.8, 358.6] (moved 520.9), touching FR1_strip, rFR7, rMR8
- spareR2: [150.0, -150.0, -110.5] -> [26.2, 14.8, 308.6] (moved 467.0), touching FR1_strip, rFR6, rMR7, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [26.2, 14.8, 258.6] (moved 413.6), touching FR1_strip, rFR5, rMR6, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [26.2, 14.8, 208.6] (moved 361.0), touching FR1_strip, rFR4, rMR5, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [26.2, 14.8, 158.6] (moved 309.5), touching FR0_strip, rFR3, rMR4, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [26.2, 14.8, 108.6] (moved 259.8), touching FR0_strip, rFR2, rMR3, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-5488.1, -25.0, -1601565.6] (moved 1601465.1), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-5488.1, 0.0, -1601565.6] (moved 1601465.1), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-5488.1, 25.0, -1601565.6] (moved 1601465.1), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-27.8, 14.8, 408.6] (moved 574.9), touching FL2_strip, rFL8
- spareL1: [-150.0, -175.0, -110.5] -> [-27.8, 14.8, 358.6] (moved 520.5), touching FL1_strip, rFL7, rML8
- spareL2: [-150.0, -150.0, -110.5] -> [-27.8, 14.8, 308.6] (moved 466.6), touching FL1_strip, rFL6, rML7, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-27.8, 14.8, 258.6] (moved 413.1), touching FL1_strip, rFL5, rML6, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-27.8, 14.8, 208.6] (moved 360.4), touching FL1_strip, rFL4, rML5, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-27.8, 14.8, 158.6] (moved 308.8), touching FL0_strip, rFL3, rML4, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-27.8, 14.8, 108.6] (moved 259.1), touching FL0_strip, rFL2, rML3, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-6603.4, -25.0, -1540916.8] (moved 1540819.8), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-6603.4, 0.0, -1540916.8] (moved 1540819.8), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-6603.4, 25.0, -1540916.8] (moved 1540819.8), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 140, gravity tilted across the lane by +1 x asin(-s / 199) (up to 20.6 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 9, 'L': 8}. Largest drive force 268.2 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 109 | 159 | 209 | 259 | 309 | 359 | 409 | +50.0 |
| ballL0_1 | 58 | 159 | 209 | 259 | 309 | 359 | 409 | 459 | +50.0 |
| ballL0_2 | 108 | 209 | 259 | 309 | 359 | 409 | 459 | 509 | +50.0 |
| ballL0_3 | 158 | 259 | 309 | 359 | 409 | 459 | 509 | 559 | +50.0 |
| ballL1_0 | 208 | 309 | 359 | 409 | 459 | 509 | 559 | 609 | +50.0 |
| ballL1_1 | 258 | 359 | 409 | 459 | 509 | 559 | 609 | 659 | +50.0 |
| ballL1_2 | 308 | 409 | 459 | 509 | 559 | 609 | 659 | 709 | +50.0 |
| ballL1_3 | 358 | 459 | 509 | 559 | 609 | 659 | 709 | 759 | +50.0 |
| ballL2_0 | 408 | 509 | 559 | 609 | 659 | 709 | 759 |  | +50.0 |
| ballL2_1 | 458 | 559 | 609 | 659 | 709 | 759 |  |  | +50.0 |
| ballL2_2 | 508 | 609 | 659 | 709 | 759 |  |  |  | +50.0 |
| ballL2_3 | 558 | 659 | 709 | 759 |  |  |  |  | +50.0 |
| ballL3_0 | 608 | 709 | 759 |  |  |  |  |  | +75.1 |
| ballL3_1 | 658 | 759 |  |  |  |  |  |  | +100.1 |
| ballL3_2 | 708 |  |  |  |  |  |  |  |  |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 109 | 159 | 209 | 259 | 309 | 359 | 409 | +50.0 |
| ballR0_1 | 58 | 159 | 209 | 259 | 309 | 359 | 409 | 459 | +50.0 |
| ballR0_2 | 108 | 209 | 259 | 309 | 359 | 409 | 459 | 509 | +50.0 |
| ballR0_3 | 158 | 259 | 309 | 359 | 409 | 459 | 509 | 559 | +50.0 |
| ballR1_0 | 208 | 309 | 359 | 409 | 459 | 509 | 559 | 609 | +50.0 |
| ballR1_1 | 258 | 359 | 409 | 459 | 509 | 559 | 609 | 659 | +50.0 |
| ballR1_2 | 308 | 409 | 459 | 509 | 559 | 609 | 659 | 709 | +50.0 |
| ballR1_3 | 358 | 459 | 509 | 559 | 609 | 659 | 709 | 759 | +50.0 |
| ballR2_0 | 408 | 509 | 559 | 609 | 659 | 709 | 759 |  | +50.0 |
| ballR2_1 | 458 | 559 | 609 | 659 | 709 | 759 |  |  | +50.0 |
| ballR2_2 | 508 | 609 | 659 | 709 | 759 |  |  |  | +50.0 |
| ballR2_3 | 558 | 659 | 709 | 759 |  |  |  |  | +50.0 |
| ballR3_0 | 608 | 709 | 759 |  |  |  |  |  | +75.1 |
| ballR3_1 | 658 | 759 |  |  |  |  |  |  | +100.1 |
| ballR3_2 | 708 | 776 |  |  |  |  |  |  | +67.1 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 109 | 159 | 209 | 259 | 309 | 359 | +50.0 |
| spareL1 |  |  |  | 109 | 159 | 209 | 259 | 309 | +50.0 |
| spareL2 |  |  |  |  | 109 | 159 | 209 | 259 | +50.0 |
| spareL3 |  |  |  |  |  | 109 | 159 | 209 | +50.0 |
| spareL4 |  |  |  |  |  |  | 109 | 159 | +50.0 |
| spareL5 |  |  |  |  |  |  |  | 109 |  |
| spareR0 |  |  | 109 | 159 | 209 | 259 | 309 | 359 | +50.0 |
| spareR1 |  |  |  | 109 | 159 | 209 | 259 | 309 | +50.0 |
| spareR2 |  |  |  |  | 109 | 159 | 209 | 259 | +50.0 |
| spareR3 |  |  |  |  |  | 109 | 159 | 209 | +50.0 |
| spareR4 |  |  |  |  |  |  | 109 | 159 | +50.0 |
| spareR5 |  |  |  |  |  |  |  | 109 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
