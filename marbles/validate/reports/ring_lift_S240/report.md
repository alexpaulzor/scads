# ring_lift_S240: FAIL

2026-12-22T00:17:35. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- **FAIL** interference: floor x M: 3905.6 mm^3 overlap near [0.0, 10.0, -125.0]
- **FAIL** interference: rMR2 x ballR0_0: 61.97 mm^3 overlap near [27.200000762939453, 14.300000190734863, 5.0]
- **FAIL** interference: rMR3 x ballR0_1: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 55.0]
- **FAIL** interference: rMR4 x ballR0_2: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 105.0]
- **FAIL** interference: rMR5 x ballR0_3: 61.97 mm^3 overlap near [27.200000762939453, 14.300000190734863, 155.0]
- **FAIL** interference: rMR6 x ballR1_0: 61.97 mm^3 overlap near [27.200000762939453, 14.300000190734863, 205.0]
- **FAIL** interference: rMR7 x ballR1_1: 61.97 mm^3 overlap near [27.200000762939453, 14.300000190734863, 255.0]
- **FAIL** interference: rMR8 x ballR1_2: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 305.0]
- **FAIL** interference: rMR9 x ballR1_3: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 355.0]
- **FAIL** interference: rMR10 x ballR2_0: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 405.0]
- **FAIL** interference: rMR11 x ballR2_1: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 455.0]
- **FAIL** interference: rMR12 x ballR2_2: 61.971 mm^3 overlap near [27.200000762939453, 14.300000190734863, 505.0]
- **FAIL** interference: rMR13 x ballR2_3: 61.972 mm^3 overlap near [27.200000762939453, 14.300000190734863, 555.0]
- **FAIL** interference: rMR14 x ballR3_0: 61.972 mm^3 overlap near [27.200000762939453, 14.300000190734863, 605.0]
- **FAIL** interference: rMR15 x ballR3_1: 61.972 mm^3 overlap near [27.200000762939453, 14.300000190734863, 655.0]
- **FAIL** interference: rML2 x ballL0_0: 61.97 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 5.0]
- **FAIL** interference: rML3 x ballL0_1: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 55.0]
- **FAIL** interference: rML4 x ballL0_2: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 105.0]
- **FAIL** interference: rML5 x ballL0_3: 61.97 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 155.0]
- **FAIL** interference: rML6 x ballL1_0: 61.97 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 205.0]
- **FAIL** interference: rML7 x ballL1_1: 61.97 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 255.0]
- **FAIL** interference: rML8 x ballL1_2: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 305.0]
- **FAIL** interference: rML9 x ballL1_3: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 355.0]
- **FAIL** interference: rML10 x ballL2_0: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 405.0]
- **FAIL** interference: rML11 x ballL2_1: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 455.0]
- **FAIL** interference: rML12 x ballL2_2: 61.971 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 505.0]
- **FAIL** interference: rML13 x ballL2_3: 61.972 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 555.0]
- **FAIL** interference: rML14 x ballL3_0: 61.972 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 605.0]
- **FAIL** interference: rML15 x ballL3_1: 61.972 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 655.0]
- **FAIL** interference: 186 parts, 29 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 114
  - **ballR0_0 x rMR2**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 3.6]
  - **ballR0_1 x rMR3**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 53.6]
  - **ballR0_2 x rMR4**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 103.6]
  - **ballR0_3 x rMR5**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 153.6]
  - **ballR1_0 x rMR6**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 203.6]
  - **ballR1_1 x rMR7**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 253.6]
  - **ballR1_2 x rMR8**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 303.6]
  - **ballR1_3 x rMR9**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 353.6]
  - **ballR2_0 x rMR10**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 403.6]
  - **ballR2_1 x rMR11**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 453.6]
  - **ballR2_2 x rMR12**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 503.6]
  - **ballR2_3 x rMR13**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 553.6]
  - **ballR3_0 x rMR14**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 603.6]
  - **ballR3_1 x rMR15**: 5.86 mm deep at t 0.0 s near [27.7, 10.3, 653.6]
  - **ballL0_0 x rML2**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 3.6]
  - **ballL0_1 x rML3**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 53.6]
  - **ballL0_2 x rML4**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 103.6]
  - **ballL0_3 x rML5**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 153.6]
  - **ballL1_0 x rML6**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 203.6]
  - **ballL1_1 x rML7**: 5.86 mm deep at t 0.0 s near [-27.7, 10.3, 253.6]
- ballR0_0: [27.1, 14.8, 8.4] -> [-1516.0, -50.0, -209508.5] (moved 209522.6), touching nothing, TUNNEL RISK
- ballR0_1: [27.1, 14.8, 58.4] -> [-1516.0, -25.0, -209508.5] (moved 209572.6), touching nothing, TUNNEL RISK
- ballR0_2: [27.1, 14.8, 108.4] -> [-2111.2, -75.0, -376147.7] (moved 376262.2), touching nothing, TUNNEL RISK
- ballR0_3: [27.1, 14.8, 158.4] -> [14552.7, 1368.8, -224432.8] (moved 225064.5), touching nothing, TUNNEL RISK
- ballR1_0: [27.1, 14.8, 208.4] -> [12780.3, 5599.0, -412307.3] (moved 412750.6), touching nothing, TUNNEL RISK
- ballR1_1: [27.1, 14.8, 258.4] -> [-2706.4, -125.0, -591223.0] (moved 591487.8), touching nothing, TUNNEL RISK
- ballR1_2: [27.1, 14.8, 308.4] -> [-1388.0, 5515.3, -605029.7] (moved 605364.8), touching nothing, TUNNEL RISK
- ballR1_3: [27.1, 14.8, 358.4] -> [-2706.4, -100.0, -591223.0] (moved 591587.8), touching nothing, TUNNEL RISK
- ballR2_0: [27.1, 14.8, 408.4] -> [-3301.6, -175.0, -854734.3] (moved 855149.2), touching nothing, TUNNEL RISK
- ballR2_1: [27.1, 14.8, 458.4] -> [21768.5, 6066.0, -905055.8] (moved 905795.4), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [-3301.6, -150.0, -854734.3] (moved 855249.2), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-3896.7, -200.0, -1166681.6] (moved 1167246.7), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [26764.7, 6879.4, -1229441.2] (moved 1230359.4), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [12952.7, 7282.7, -1221447.6] (moved 1222196.0), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-5396.6, -2721.4, -1372767.4] (moved 1373489.3), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-4491.9, -225.0, -1527065.0] (moved 1527830.1), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [0.7, -187.0, -291738.0] (moved 291746.5), touching nothing, TUNNEL RISK
- ballL0_1: [-27.1, 14.8, 58.4] -> [4172.2, -76.6, -286542.5] (moved 286631.8), touching nothing, TUNNEL RISK
- ballL0_2: [-27.1, 14.8, 108.4] -> [2887.3, -676.2, -480206.0] (moved 480323.8), touching nothing, TUNNEL RISK
- ballL0_3: [-27.1, 14.8, 158.4] -> [-1678.9, 839.8, -482951.7] (moved 483113.7), touching nothing, TUNNEL RISK
- ballL1_0: [-27.1, 14.8, 208.4] -> [1691.5, -119.1, -482956.3] (moved 483167.8), touching nothing, TUNNEL RISK
- ballL1_1: [-27.1, 14.8, 258.4] -> [6030.9, -713.0, -718368.3] (moved 718652.6), touching nothing, TUNNEL RISK
- ballL1_2: [-27.1, 14.8, 308.4] -> [628.4, 981.2, -720728.2] (moved 721037.6), touching nothing, TUNNEL RISK
- ballL1_3: [-27.1, 14.8, 358.4] -> [7768.7, -126.7, -716829.9] (moved 717230.8), touching nothing, TUNNEL RISK
- ballL2_0: [-27.1, 14.8, 408.4] -> [5997.6, -324.8, -1002298.6] (moved 1002725.2), touching nothing, TUNNEL RISK
- ballL2_1: [-27.1, 14.8, 458.4] -> [1215.3, -346.3, -1015047.9] (moved 1015507.2), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [8064.1, -175.2, -1006639.8] (moved 1007180.7), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [9725.2, -622.6, -1335442.7] (moved 1336036.9), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [2368.9, -611.2, -1352150.7] (moved 1352761.4), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [11178.5, -190.6, -1341111.3] (moved 1341816.5), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-20186.2, 3253.6, -1341818.7] (moved 1342682.3), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-11875.8, -225.0, -1458826.1] (moved 1459632.7), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [28.4, 14.8, 208.7] (moved 403.5), touching FR1_strip, rFR4
- spareR1: [150.0, -175.0, -110.5] -> [-325.7, 25.0, -21538.1] (moved 21433.8), touching nothing
- spareR2: [150.0, -150.0, -110.5] -> [29.2, 14.8, 758.9] (moved 893.1), touching FR3_strip, rFR15, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [28.2, 14.8, 658.7] (moved 791.1), touching FR3_strip, rFR13, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [28.3, 14.8, 508.7] (moved 641.3), touching FR2_strip, rFR10, rMR12, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [28.0, 14.8, 358.6] (moved 492.9), touching FR1_strip, rFR7, rMR9, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [-7665.7, -50.0, -1508660.8] (moved 1508570.5), touching nothing, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-7665.7, -25.0, -1508660.8] (moved 1508570.5), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-7665.7, -0.0, -1508660.8] (moved 1508570.5), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-7665.7, 25.0, -1508660.8] (moved 1508570.5), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-831.3, 214.1, -147983.9] (moved 147875.6), touching nothing, TUNNEL RISK
- spareL1: [-150.0, -175.0, -110.5] -> [-25.1, 14.8, 208.8] (moved 391.9), touching FL1_strip, rFL4, rML6
- spareL2: [-150.0, -150.0, -110.5] -> [-1044.6, -12.4, -4158.1] (moved 4147.6), touching nothing, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-25.2, 14.8, 658.8] (moved 791.8), touching FL3_strip, rFL13, rML15, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-25.2, 14.8, 508.8] (moved 642.1), touching FL2_strip, rFL10, rML12, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-26.0, 14.8, 358.6] (moved 493.4), touching FL1_strip, rFL7, rML9, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-11484.4, -50.0, -1470254.8] (moved 1470188.0), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-11484.4, -25.0, -1470254.8] (moved 1470188.0), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-14615.7, -0.0, -1332095.2] (moved 1332063.3), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-13791.1, 25.0, -1329974.9] (moved 1329934.4), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 240, gravity tilted across the lane by +1 x asin(-s / 199) (up to 37.1 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 11, 'L': 1}. Largest drive force 256.6 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 209 | 359 | 509 | 659 |  |  |  | +150.1 |
| ballL0_1 | 58 | 259 | 409 | 559 | 709 |  |  |  | +150.1 |
| ballL0_2 | 108 | 309 | 459 | 609 |  |  |  |  | +150.2 |
| ballL0_3 | 158 | 359 | 509 | 659 |  |  |  |  | +150.2 |
| ballL1_0 | 208 | 409 | 559 | 709 |  |  |  |  | +150.3 |
| ballL1_1 | 258 | 459 | 609 |  |  |  |  |  | +175.2 |
| ballL1_2 | 308 | 509 | 659 |  |  |  |  |  | +175.1 |
| ballL1_3 | 358 | 559 | 709 |  |  |  |  |  | +175.2 |
| ballL2_0 | 408 | 609 |  |  |  |  |  |  | +200.4 |
| ballL2_1 | 458 | 659 |  |  |  |  |  |  | +200.2 |
| ballL2_2 | 508 | 709 |  |  |  |  |  |  | +200.4 |
| ballL2_3 | 558 |  |  |  |  |  |  |  |  |
| ballL3_0 | 608 |  |  |  |  |  |  |  |  |
| ballL3_1 | 658 |  |  |  |  |  |  |  |  |
| ballL3_2 | 708 |  |  |  |  |  |  |  |  |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 209 | 359 | 509 | 659 | 759 |  |  | +150.0 |
| ballR0_1 | 58 | 259 | 409 | 559 | 709 | 776 |  |  | +150.1 |
| ballR0_2 | 108 | 309 | 459 | 609 | 759 |  |  |  | +150.1 |
| ballR0_3 | 158 | 359 | 509 | 659 | 689 |  |  |  | +150.0 |
| ballR1_0 | 208 | 409 | 559 | 710 | 281 |  |  |  | +150.6 |
| ballR1_1 | 258 | 459 | 609 | 759 |  |  |  |  | +150.1 |
| ballR1_2 | 308 | 509 | 659 | 692 |  |  |  |  | +150.1 |
| ballR1_3 | 358 | 559 | 709 | 776 |  |  |  |  | +150.0 |
| ballR2_0 | 408 | 609 | 759 |  |  |  |  |  | +175.1 |
| ballR2_1 | 458 | 659 | 369 |  |  |  |  |  | -44.6 |
| ballR2_2 | 508 | 709 | 776 |  |  |  |  |  | +134.0 |
| ballR2_3 | 558 | 759 |  |  |  |  |  |  | +200.2 |
| ballR3_0 | 608 | 304 |  |  |  |  |  |  | -304.4 |
| ballR3_1 | 658 | 409 |  |  |  |  |  |  | -249.7 |
| ballR3_2 | 708 |  |  |  |  |  |  |  |  |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 209 | 359 | 509 | 659 |  |  | +149.8 |
| spareL1 |  |  |  | 209 | 359 | 509 | 659 |  | +150.0 |
| spareL2 |  |  |  |  | 209 | 359 | 509 | 659 | +150.0 |
| spareL3 |  |  |  |  |  | 209 | 359 | 509 | +149.9 |
| spareL4 |  |  |  |  |  |  | 209 | 359 | +150.0 |
| spareL5 |  |  |  |  |  |  |  | 209 |  |
| spareR0 |  |  | 209 | 359 | 509 | 659 | 759 |  | +150.0 |
| spareR1 |  |  |  | 209 | 359 | 509 | 659 | 759 | +149.9 |
| spareR2 |  |  |  |  | 209 | 359 | 509 | 659 | +150.0 |
| spareR3 |  |  |  |  |  | 209 | 359 | 509 | +150.0 |
| spareR4 |  |  |  |  |  |  | 209 | 359 | +149.9 |
| spareR5 |  |  |  |  |  |  |  | 209 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
