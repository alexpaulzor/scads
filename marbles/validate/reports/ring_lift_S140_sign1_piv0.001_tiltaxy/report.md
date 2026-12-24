# ring_lift_S140_sign1_piv0.001_tiltaxy: FAIL

2026-12-24T09:42:01. Parts: 170, joints: 193, cut part files covered: 6.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 170 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 200 bolt/axle passages checked against real holes and slots
- **FAIL** interference: rMR1 x ballR0_0: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 5.0]
- **FAIL** interference: rMR2 x ballR0_1: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 55.0]
- **FAIL** interference: rMR3 x ballR0_2: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 105.0]
- **FAIL** interference: rMR4 x ballR0_3: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 155.0]
- **FAIL** interference: rMR5 x ballR1_0: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 205.0]
- **FAIL** interference: rMR6 x ballR1_1: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 255.0]
- **FAIL** interference: rMR7 x ballR1_2: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 305.0]
- **FAIL** interference: rMR8 x ballR1_3: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 355.0]
- **FAIL** interference: rMR9 x ballR2_0: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 405.0]
- **FAIL** interference: rMR10 x ballR2_1: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 455.0]
- **FAIL** interference: rMR11 x ballR2_2: 61.974 mm^3 overlap near [27.200000762939453, 14.300000190734863, 505.0]
- **FAIL** interference: rMR12 x ballR2_3: 61.975 mm^3 overlap near [27.200000762939453, 14.300000190734863, 555.0]
- **FAIL** interference: rMR13 x ballR3_0: 61.975 mm^3 overlap near [27.200000762939453, 14.300000190734863, 605.0]
- **FAIL** interference: rMR14 x ballR3_1: 61.975 mm^3 overlap near [27.200000762939453, 14.300000190734863, 655.0]
- **FAIL** interference: rMR15 x ballR3_2: 61.975 mm^3 overlap near [27.200000762939453, 14.300000190734863, 705.0]
- **FAIL** interference: rML1 x ballL0_0: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 5.0]
- **FAIL** interference: rML2 x ballL0_1: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 55.0]
- **FAIL** interference: rML3 x ballL0_2: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 105.0]
- **FAIL** interference: rML4 x ballL0_3: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 155.0]
- **FAIL** interference: rML5 x ballL1_0: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 205.0]
- **FAIL** interference: rML6 x ballL1_1: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 255.0]
- **FAIL** interference: rML7 x ballL1_2: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 305.0]
- **FAIL** interference: rML8 x ballL1_3: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 355.0]
- **FAIL** interference: rML9 x ballL2_0: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 405.0]
- **FAIL** interference: rML10 x ballL2_1: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 455.0]
- **FAIL** interference: rML11 x ballL2_2: 61.974 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 505.0]
- **FAIL** interference: rML12 x ballL2_3: 61.975 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 555.0]
- **FAIL** interference: rML13 x ballL3_0: 61.975 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 605.0]
- **FAIL** interference: rML14 x ballL3_1: 61.975 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 655.0]
- **FAIL** interference: rML15 x ballL3_2: 61.975 mm^3 overlap near [-27.200000762939453, 14.300000190734863, 705.0]
- **FAIL** interference: 170 parts, 30 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 90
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
- ballR0_0: [27.1, 14.8, 8.4] -> [35.0, 12.1, 523.5] (moved 515.1), touching FR2_in, F_R, ballR0_2
- ballR0_1: [27.1, 14.8, 58.4] -> [27.7, 11.6, 504.6] (moved 446.2), touching FR2_in, ballR0_2, rFR10
- ballR0_2: [27.1, 14.8, 108.4] -> [18.7, 19.8, 518.0] (moved 409.7), touching M, ballR0_0, ballR0_1, rMR11
- ballR0_3: [27.1, 14.8, 158.4] -> [27.0, 12.1, 605.6] (moved 447.2), touching FR3_in, rFR12, rMR13
- ballR1_0: [27.1, 14.8, 208.4] -> [27.0, 12.1, 655.6] (moved 447.2), touching FR3_in, rFR13, rMR14
- ballR1_1: [27.1, 14.8, 258.4] -> [250.0, -906.9, -11802.5] (moved 12098.2), touching nothing
- ballR1_2: [27.1, 14.8, 308.4] -> [27.0, 12.1, 755.6] (moved 447.2), touching FR3_in, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [532.3, -8168.3, -179536.5] (moved 180081.6), touching nothing, TUNNEL RISK
- ballR2_0: [27.1, 14.8, 408.4] -> [85.4, -5142.6, -168099.6] (moved 168587.0), touching nothing, TUNNEL RISK
- ballR2_1: [27.1, 14.8, 458.4] -> [314.3, -5777.4, -170155.1] (moved 170712.1), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [27.0, -12856.3, -810536.9] (moved 811147.5), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [2560.2, 4943.7, -1035514.7] (moved 1036088.0), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [5956.0, 6389.1, -1045925.5] (moved 1046570.1), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [1133.4, -10298.3, -1074828.2] (moved 1075536.6), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [10.0, 1409.5, -1644150.6] (moved 1644859.6), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [250.0, -5929.2, -1525049.6] (moved 1525819.6), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-34.8, 12.2, 567.2] (moved 558.8), touching F_L, ballL0_1
- ballL0_1: [-27.1, 14.8, 58.4] -> [-19.2, 20.5, 560.3] (moved 501.9), touching M, M3_in, ballL0_0, rFL11, rML12
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.0, 12.1, 505.6] (moved 397.2), touching FL2_in, rFL10, rML11
- ballL0_3: [-27.1, 14.8, 158.4] -> [-19.2, 18.6, 671.2] (moved 512.9), touching M, ballL1_0, ballL1_1, rML14
- ballL1_0: [-27.1, 14.8, 208.4] -> [-34.9, 12.1, 679.8] (moved 471.5), touching FL3_in, F_L, ballL0_3
- ballL1_1: [-27.1, 14.8, 258.4] -> [-29.2, 11.9, 656.9] (moved 398.5), touching FL3_in, ballL0_3, rFL13
- ballL1_2: [-27.1, 14.8, 308.4] -> [-250.0, -894.2, -12732.4] (moved 13074.4), touching nothing
- ballL1_3: [-27.1, 14.8, 358.4] -> [-250.0, -1687.1, -73831.4] (moved 74209.7), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-250.0, -3170.2, -350509.6] (moved 350932.5), touching nothing, TUNNEL RISK
- ballL2_1: [-27.1, 14.8, 458.4] -> [-26.8, -8198.6, -332583.3] (moved 333143.0), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-26.8, -12855.9, -810536.3] (moved 811146.9), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-5975.0, 6164.6, -1046676.6] (moved 1047270.0), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-2561.9, 4732.7, -1036166.4] (moved 1036788.7), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-29.9, -9178.3, -1435841.3] (moved 1436529.1), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-10.0, 1409.5, -1644150.6] (moved 1644859.6), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-250.0, -5929.2, -1525049.6] (moved 1525819.6), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [150.0, -6187.8, -1530548.1] (moved 1530449.4), touching nothing, TUNNEL RISK
- spareR1: [150.0, -175.0, -110.5] -> [150.0, -6395.1, -1535842.3] (moved 1535744.4), touching nothing, TUNNEL RISK
- spareR2: [150.0, -150.0, -110.5] -> [150.0, -6556.4, -1540982.1] (moved 1540884.9), touching nothing, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [150.0, -6676.3, -1546008.8] (moved 1545912.2), touching nothing, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [150.0, -6757.0, -1550957.5] (moved 1550861.3), touching nothing, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [150.0, -6800.4, -1555856.7] (moved 1555760.8), touching nothing, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [150.0, -6807.5, -1560728.6] (moved 1560632.8), touching nothing, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [150.0, -6778.8, -1565600.1] (moved 1565504.2), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [150.0, -6713.9, -1570493.4] (moved 1570397.3), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [150.0, -6612.4, -1575431.1] (moved 1575334.6), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-150.0, -6187.8, -1530548.1] (moved 1530449.4), touching nothing, TUNNEL RISK
- spareL1: [-150.0, -175.0, -110.5] -> [-150.0, -6395.1, -1535842.3] (moved 1535744.4), touching nothing, TUNNEL RISK
- spareL2: [-150.0, -150.0, -110.5] -> [-150.0, -6556.4, -1540982.1] (moved 1540884.9), touching nothing, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-150.0, -6676.3, -1546008.8] (moved 1545912.2), touching nothing, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-150.0, -6757.0, -1550957.5] (moved 1550861.3), touching nothing, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-150.0, -6800.4, -1555856.7] (moved 1555760.8), touching nothing, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-150.0, -6807.5, -1560728.6] (moved 1560632.8), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-150.0, -6778.8, -1565600.1] (moved 1565504.2), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-150.0, -6713.9, -1570493.4] (moved 1570397.3), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-150.0, -6612.4, -1575431.1] (moved 1575334.6), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 140, gravity tilted across the lane by +1 x asin(-s / 200) (up to 20.5 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 0, 'L': 0}; delivered past the top {'R': 2, 'L': 4}. Largest drive force 1783.0 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 106 | 210 | 321 | 368 | 417 | 469 | 523 | +53.3 |
| ballL0_1 | 58 | 168 | 228 | 311 | 360 | 410 | 460 | 505 | +50.1 |
| ballL0_2 | 108 | 160 | 212 | 256 | 306 | 356 | 406 | 456 | +50.0 |
| ballL0_3 | 158 | 321 | 396 | 418 | 471 | 528 | 576 | 629 | +53.7 |
| ballL1_0 | 208 | 310 | 396 | 411 | 459 | 510 | 572 | 619 | +50.9 |
| ballL1_1 | 258 | 356 | 412 | 435 | 477 | 512 | 559 | 610 | +47.3 |
| ballL1_2 | 308 | 406 | 506 | 556 | 606 | 656 | 706 | 756 | +50.0 |
| ballL1_3 | 358 | 523 | 556 | 606 | 656 | 706 | 756 |  | +50.0 |
| ballL2_0 | 408 | 506 | 610 | 706 | 756 |  |  |  | +96.4 |
| ballL2_1 | 458 | 556 | 617 | 656 | 706 |  |  |  | +55.7 |
| ballL2_2 | 508 | 606 | 706 |  |  |  |  |  | +98.6 |
| ballL2_3 | 558 | 723 |  |  |  |  |  |  | +164.3 |
| ballL3_0 | 608 | 706 |  |  |  |  |  |  | +97.3 |
| ballL3_1 | 658 |  |  |  |  |  |  |  |  |
| ballL3_2 | 708 |  |  |  |  |  |  |  |  |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 110 | 209 | 260 | 321 | 372 | 422 | 472 | +51.4 |
| ballR0_1 | 58 | 116 | 209 | 260 | 310 | 354 | 407 | 454 | +50.8 |
| ballR0_2 | 108 | 156 | 223 | 316 | 329 | 369 | 423 | 469 | +47.3 |
| ballR0_3 | 158 | 260 | 311 | 356 | 406 | 456 | 506 | 556 | +50.0 |
| ballR1_0 | 208 | 271 | 310 | 406 | 456 | 506 | 556 | 606 | +50.0 |
| ballR1_1 | 258 | 356 | 456 | 510 | 606 | 656 | 706 | 756 | +54.7 |
| ballR1_2 | 308 | 406 | 473 | 515 | 556 | 606 | 656 | 706 | +50.0 |
| ballR1_3 | 358 | 524 | 560 | 629 | 679 | 718 |  |  | +50.0 |
| ballR2_0 | 408 | 509 | 567 | 614 | 660 | 705 |  |  | +46.6 |
| ballR2_1 | 458 | 561 | 579 | 610 | 668 | 724 |  |  | +56.3 |
| ballR2_2 | 508 | 580 | 706 |  |  |  |  |  | +98.5 |
| ballR2_3 | 558 | 708 |  |  |  |  |  |  | +149.2 |
| ballR3_0 | 608 | 723 |  |  |  |  |  |  | +115.0 |
| ballR3_1 | 658 | 597 |  |  |  |  |  |  | -61.9 |
| ballR3_2 | 708 |  |  |  |  |  |  |  |  |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
