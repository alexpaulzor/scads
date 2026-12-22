# ring_lift_S160: FAIL

2026-12-22T00:15:03. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- ok   interference: 186 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 14
  - **rMR1 x spareR0**: 5.8 mm deep at t 2.34 s near [27.0, 13.5, 2.2]
  - **rML1 x spareL0**: 5.8 mm deep at t 2.34 s near [-27.0, 13.5, 2.2]
  - **rMR1 x spareR1**: 5.8 mm deep at t 4.68 s near [27.0, 13.5, 2.2]
  - **rML1 x spareL1**: 5.8 mm deep at t 4.68 s near [-27.0, 13.5, 2.2]
  - **rMR1 x spareR2**: 5.8 mm deep at t 7.02 s near [27.0, 13.5, 2.2]
  - **rML1 x spareL2**: 5.8 mm deep at t 7.02 s near [-27.0, 13.5, 2.2]
  - **rMR1 x spareR3**: 5.8 mm deep at t 9.36 s near [27.0, 13.5, 2.2]
  - **rML1 x spareL3**: 5.8 mm deep at t 9.36 s near [-27.0, 13.5, 2.2]
  - **rMR1 x spareR4**: 5.8 mm deep at t 11.7 s near [27.0, 13.5, 2.2]
  - **rML1 x spareL4**: 5.8 mm deep at t 11.7 s near [-27.0, 13.5, 2.2]
  - **rMR1 x spareR5**: 5.8 mm deep at t 14.04 s near [27.0, 13.5, 2.2]
  - **rML1 x spareL5**: 5.8 mm deep at t 14.04 s near [-27.0, 13.5, 2.2]
  - **rMR1 x spareR6**: 5.8 mm deep at t 16.38 s near [27.0, 13.5, 2.2]
  - **rML1 x spareL6**: 5.8 mm deep at t 16.38 s near [-27.0, 13.5, 2.2]
- ballR0_0: [27.1, 14.8, 8.4] -> [27.0, 14.8, 458.5] (moved 450.1), touching FR2_strip, rFR9, rMR10
- ballR0_1: [27.1, 14.8, 58.4] -> [27.0, 14.8, 508.5] (moved 450.1), touching FR2_strip, rFR10, rMR11
- ballR0_2: [27.1, 14.8, 108.4] -> [27.0, 14.8, 558.5] (moved 450.1), touching rFR11
- ballR0_3: [27.1, 14.8, 158.4] -> [27.0, 14.8, 608.5] (moved 450.1), touching FR3_strip, rFR12
- ballR1_0: [27.1, 14.8, 208.4] -> [27.0, 14.8, 658.5] (moved 450.1), touching FR3_strip, rFR13, rMR14
- ballR1_1: [27.1, 14.8, 258.4] -> [27.0, 14.8, 708.5] (moved 450.1), touching rFR14, rMR15
- ballR1_2: [27.1, 14.8, 308.4] -> [27.1, 14.8, 758.5] (moved 450.1), touching FR3_strip, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [-211.7, -25.0, -21970.9] (moved 22330.7), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [-692.7, -50.0, -95140.6] (moved 95551.8), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-1173.6, -75.0, -219785.1] (moved 220246.8), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [-1654.5, -100.0, -395904.3] (moved 396416.3), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-2135.5, -125.0, -623498.2] (moved 624060.4), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-2616.4, -150.0, -902566.8] (moved 903179.2), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-3097.4, -200.0, -1233110.2] (moved 1233772.6), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-3097.4, -175.0, -1233110.2] (moved 1233822.6), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-3578.3, -225.0, -1615128.3] (moved 1615890.8), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.0, 14.8, 458.5] (moved 450.1), touching rFL9, rML10
- ballL0_1: [-27.1, 14.8, 58.4] -> [-27.0, 14.8, 508.5] (moved 450.1), touching FL2_strip, rFL10
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.0, 14.8, 558.5] (moved 450.1), touching FL2_strip, rFL11
- ballL0_3: [-27.1, 14.8, 158.4] -> [-27.0, 14.8, 608.5] (moved 450.1), touching rFL12, rML13
- ballL1_0: [-27.1, 14.8, 208.4] -> [-27.0, 14.8, 658.5] (moved 450.1), touching rFL13, rML14
- ballL1_1: [-27.1, 14.8, 258.4] -> [-27.0, 14.8, 708.5] (moved 450.1), touching FL3_strip, rFL14
- ballL1_2: [-27.1, 14.8, 308.4] -> [-26.9, 14.8, 758.5] (moved 450.1), touching FL3_strip, rFL15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-1082.2, -50.0, -12052.8] (moved 12456.2), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-1978.6, -75.0, -72818.9] (moved 73253.4), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-2875.0, -100.0, -185059.7] (moved 185540.0), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-3771.4, -125.0, -348775.2] (moved 349303.8), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-4667.8, -150.0, -563965.5] (moved 564543.0), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-5564.2, -175.0, -830630.5] (moved 831257.4), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-6460.6, -200.0, -1148770.2] (moved 1149446.7), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [7304.6, 8702.2, -1261589.9] (moved 1262349.5), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-7357.1, -225.0, -1518384.7] (moved 1519160.8), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [27.0, 14.8, 408.5] (moved 575.0), touching FR2_strip, rFR8, rMR9
- spareR1: [150.0, -175.0, -110.5] -> [27.0, 14.8, 358.5] (moved 520.7), touching FR1_strip, rFR7, rMR8
- spareR2: [150.0, -150.0, -110.5] -> [27.0, 14.8, 308.5] (moved 466.7), touching FR1_strip, rFR6, rMR7, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [27.0, 14.8, 258.5] (moved 413.3), touching rFR5, rMR6, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [27.0, 14.8, 208.5] (moved 360.6), touching FR1_strip, rFR4, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [27.0, 14.8, 158.5] (moved 309.1), touching rFR3, rMR4, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [27.0, 14.8, 108.5] (moved 259.4), touching rFR2, rMR3, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-5985.0, -25.0, -1589742.6] (moved 1589644.0), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-5985.0, 0.0, -1589742.6] (moved 1589644.0), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-5985.0, 25.0, -1589742.6] (moved 1589644.0), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-27.0, 14.8, 408.5] (moved 575.0), touching rFL8, rML9
- spareL1: [-150.0, -175.0, -110.5] -> [-27.0, 14.8, 358.5] (moved 520.6), touching FL1_strip, rFL7
- spareL2: [-150.0, -150.0, -110.5] -> [-27.0, 14.8, 308.5] (moved 466.7), touching FL1_strip, rFL6, rML7, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-27.0, 14.8, 258.5] (moved 413.3), touching FL1_strip, rFL5, rML6, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-27.0, 14.8, 208.5] (moved 360.6), touching FL1_strip, rFL4, rML5, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-27.0, 14.8, 158.5] (moved 309.1), touching FL0_strip, rFL3, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-27.0, 14.8, 108.5] (moved 259.4), touching FL0_strip, rFL2, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-7826.9, -25.0, -1535886.4] (moved 1535795.2), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-7826.9, 0.0, -1535886.4] (moved 1535795.2), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-7826.9, 25.0, -1535886.4] (moved 1535795.2), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 160, gravity tilted across the lane by +1 x asin(-s / 199) (up to 23.7 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 9, 'L': 8}. Largest drive force 72.8 N (the pendulum has to supply this through its link).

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
| ballL3_0 | 608 | 709 | 759 |  |  |  |  |  | +75.0 |
| ballL3_1 | 658 | 759 |  |  |  |  |  |  | +100.1 |
| ballL3_2 | 708 | 687 |  |  |  |  |  |  | -21.2 |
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
| ballR3_0 | 608 | 709 | 759 |  |  |  |  |  | +75.0 |
| ballR3_1 | 658 | 759 |  |  |  |  |  |  | +100.1 |
| ballR3_2 | 708 | 775 |  |  |  |  |  |  | +67.0 |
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
