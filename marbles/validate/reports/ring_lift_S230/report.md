# ring_lift_S230: FAIL

2026-12-22T00:10:12. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- **FAIL** interference: floor x M: 3905.6 mm^3 overlap near [0.0, 10.0, -125.0]
- **FAIL** interference: rMR2 x ballR0_0: 66.616 mm^3 overlap near [27.0, 14.5, 10.0]
- **FAIL** interference: rMR3 x ballR0_1: 66.616 mm^3 overlap near [27.0, 14.5, 60.0]
- **FAIL** interference: rMR4 x ballR0_2: 66.616 mm^3 overlap near [27.0, 14.5, 110.0]
- **FAIL** interference: rMR5 x ballR0_3: 66.615 mm^3 overlap near [27.0, 14.5, 160.0]
- **FAIL** interference: rMR6 x ballR1_0: 66.615 mm^3 overlap near [27.0, 14.5, 210.0]
- **FAIL** interference: rMR7 x ballR1_1: 66.616 mm^3 overlap near [27.0, 14.5, 260.0]
- **FAIL** interference: rMR8 x ballR1_2: 66.616 mm^3 overlap near [27.0, 14.5, 310.0]
- **FAIL** interference: rMR9 x ballR1_3: 66.616 mm^3 overlap near [27.0, 14.5, 360.0]
- **FAIL** interference: rMR10 x ballR2_0: 66.616 mm^3 overlap near [27.0, 14.5, 410.0]
- **FAIL** interference: rMR11 x ballR2_1: 66.616 mm^3 overlap near [27.0, 14.5, 460.0]
- **FAIL** interference: rMR12 x ballR2_2: 66.616 mm^3 overlap near [27.0, 14.5, 510.0]
- **FAIL** interference: rMR13 x ballR2_3: 66.617 mm^3 overlap near [27.0, 14.5, 560.0]
- **FAIL** interference: rMR14 x ballR3_0: 66.617 mm^3 overlap near [27.0, 14.5, 610.0]
- **FAIL** interference: rMR15 x ballR3_1: 66.617 mm^3 overlap near [27.0, 14.5, 660.0]
- **FAIL** interference: rML2 x ballL0_0: 66.616 mm^3 overlap near [-27.0, 14.5, 10.0]
- **FAIL** interference: rML3 x ballL0_1: 66.616 mm^3 overlap near [-27.0, 14.5, 60.0]
- **FAIL** interference: rML4 x ballL0_2: 66.616 mm^3 overlap near [-27.0, 14.5, 110.0]
- **FAIL** interference: rML5 x ballL0_3: 66.615 mm^3 overlap near [-27.0, 14.5, 160.0]
- **FAIL** interference: rML6 x ballL1_0: 66.615 mm^3 overlap near [-27.0, 14.5, 210.0]
- **FAIL** interference: rML7 x ballL1_1: 66.616 mm^3 overlap near [-27.0, 14.5, 260.0]
- **FAIL** interference: rML8 x ballL1_2: 66.616 mm^3 overlap near [-27.0, 14.5, 310.0]
- **FAIL** interference: rML9 x ballL1_3: 66.616 mm^3 overlap near [-27.0, 14.5, 360.0]
- **FAIL** interference: rML10 x ballL2_0: 66.616 mm^3 overlap near [-27.0, 14.5, 410.0]
- **FAIL** interference: rML11 x ballL2_1: 66.616 mm^3 overlap near [-27.0, 14.5, 460.0]
- **FAIL** interference: rML12 x ballL2_2: 66.616 mm^3 overlap near [-27.0, 14.5, 510.0]
- **FAIL** interference: rML13 x ballL2_3: 66.617 mm^3 overlap near [-27.0, 14.5, 560.0]
- **FAIL** interference: rML14 x ballL3_0: 66.617 mm^3 overlap near [-27.0, 14.5, 610.0]
- **FAIL** interference: rML15 x ballL3_1: 66.617 mm^3 overlap near [-27.0, 14.5, 660.0]
- **FAIL** interference: 186 parts, 29 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 91
  - **rMR2 x spareR0**: 7.04 mm deep at t 2.34 s near [27.8, 9.4, 11.2]
  - **rMR2 x spareR1**: 7.04 mm deep at t 4.68 s near [27.8, 9.4, 11.2]
  - **rML2 x spareL1**: 7.04 mm deep at t 4.68 s near [-27.8, 9.4, 11.2]
  - **rMR2 x spareR2**: 7.04 mm deep at t 7.02 s near [27.8, 9.4, 11.2]
  - **rML2 x spareL2**: 7.04 mm deep at t 7.02 s near [-27.8, 9.4, 11.2]
  - **rMR2 x spareR3**: 7.04 mm deep at t 9.36 s near [27.8, 9.4, 11.2]
  - **rML2 x spareL3**: 7.04 mm deep at t 9.36 s near [-27.8, 9.4, 11.2]
  - **rMR2 x spareR6**: 7.04 mm deep at t 16.38 s near [27.8, 9.4, 11.2]
  - **ballR0_0 x rMR2**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 11.1]
  - **ballR0_1 x rMR3**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 61.1]
  - **ballR0_2 x rMR4**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 111.1]
  - **ballR0_3 x rMR5**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 161.1]
  - **ballR1_0 x rMR6**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 211.1]
  - **ballR1_1 x rMR7**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 261.1]
  - **ballR1_2 x rMR8**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 311.1]
  - **ballR1_3 x rMR9**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 361.1]
  - **ballR2_0 x rMR10**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 411.1]
  - **ballR2_1 x rMR11**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 461.1]
  - **ballR2_2 x rMR12**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 511.1]
  - **ballR2_3 x rMR13**: 7.0 mm deep at t 0.0 s near [27.8, 9.4, 561.1]
- ballR0_0: [27.1, 14.8, 8.4] -> [253.4, 0.0, -139502.7] (moved 139511.3), touching nothing
- ballR0_1: [27.1, 14.8, 58.4] -> [253.4, 25.0, -139502.7] (moved 139561.3), touching nothing
- ballR0_2: [27.1, 14.8, 108.4] -> [254.6, -50.0, -247922.4] (moved 248031.0), touching nothing, TUNNEL RISK
- ballR0_3: [27.1, 14.8, 158.4] -> [254.6, -25.0, -247922.4] (moved 248081.0), touching nothing, TUNNEL RISK
- ballR1_0: [27.1, 14.8, 208.4] -> [35803.2, 28.4, -260726.3] (moved 263375.9), touching nothing, TUNNEL RISK
- ballR1_1: [27.1, 14.8, 258.4] -> [255.7, -100.0, -387320.0] (moved 387578.5), touching nothing, TUNNEL RISK
- ballR1_2: [27.1, 14.8, 308.4] -> [255.7, -75.0, -387320.0] (moved 387628.5), touching nothing, TUNNEL RISK
- ballR1_3: [27.1, 14.8, 358.4] -> [43807.9, 1752.5, -402169.3] (moved 404905.4), touching nothing, TUNNEL RISK
- ballR2_0: [27.1, 14.8, 408.4] -> [256.9, -150.0, -557695.4] (moved 558103.9), touching nothing, TUNNEL RISK
- ballR2_1: [27.1, 14.8, 458.4] -> [256.9, -125.0, -557695.4] (moved 558153.9), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [43366.6, 6039.4, -582387.6] (moved 584536.1), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [258.0, -200.0, -759048.7] (moved 759607.2), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [258.0, -175.0, -759048.7] (moved 759657.2), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [53071.9, -8182.9, -756863.5] (moved 759421.1), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-60508.7, -4748.2, -901339.0] (moved 904089.0), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [259.2, -225.0, -991379.7] (moved 992138.2), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-30177.4, -197.7, -196832.3] (moved 199136.5), touching nothing
- ballL0_1: [-27.1, 14.8, 58.4] -> [-16828.0, 2252.7, -243581.1] (moved 244228.4), touching nothing, TUNNEL RISK
- ballL0_2: [-27.1, 14.8, 108.4] -> [-24887.9, 70.0, -313632.9] (moved 314724.8), touching nothing, TUNNEL RISK
- ballL0_3: [-27.1, 14.8, 158.4] -> [-35798.0, -354.7, -320638.0] (moved 322784.9), touching nothing, TUNNEL RISK
- ballL1_0: [-27.1, 14.8, 208.4] -> [-20236.7, 2948.1, -382423.5] (moved 383176.5), touching nothing, TUNNEL RISK
- ballL1_1: [-27.1, 14.8, 258.4] -> [-29686.3, 136.7, -468653.1] (moved 469848.6), touching nothing, TUNNEL RISK
- ballL1_2: [-27.1, 14.8, 308.4] -> [-40504.0, 453.5, -474628.9] (moved 476659.2), touching nothing, TUNNEL RISK
- ballL1_3: [-27.1, 14.8, 358.4] -> [-24105.0, 3587.2, -552030.3] (moved 552924.8), touching nothing, TUNNEL RISK
- ballL2_0: [-27.1, 14.8, 408.4] -> [-34550.9, 114.9, -654720.3] (moved 656037.8), touching nothing, TUNNEL RISK
- ballL2_1: [-27.1, 14.8, 458.4] -> [-53591.0, -558.8, -668593.8] (moved 671193.2), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-30408.4, 3779.0, -751693.7] (moved 752824.8), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-38704.7, 81.4, -871658.7] (moved 873074.3), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-61261.9, -584.2, -887628.3] (moved 890345.2), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-49032.5, -342.8, -875999.7] (moved 878026.8), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-18924.7, -3220.1, -872100.2] (moved 873019.2), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-6817.8, -225.0, -969456.6] (moved 970238.8), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [252.3, 50.0, -62060.8] (moved 61950.9), touching nothing
- spareR1: [150.0, -175.0, -110.5] -> [251.1, 75.0, -15596.7] (moved 15488.5), touching nothing
- spareR2: [150.0, -150.0, -110.5] -> [34.6, 14.3, 760.4] (moved 893.7), touching FR3_strip, F_R, rFR15
- spareR3: [150.0, -125.0, -110.5] -> [34.8, 13.4, 610.4] (moved 743.0), touching FR3_strip, F_R, rFR12, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [34.8, 13.4, 510.4] (moved 641.6), touching FR2_strip, F_R, rFR10, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [34.8, 13.4, 310.4] (moved 445.2), touching FR1_strip, F_R, rFR6, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [34.6, 14.3, 160.4] (moved 301.4), touching FR0_strip, F_R, rFR3, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-734.9, -25.0, -988399.4] (moved 988289.3), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-734.9, -0.0, -988399.4] (moved 988289.3), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-734.9, 25.0, -988399.4] (moved 988289.3), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-19.5, 13.6, 311.0] (moved 490.2), touching M
- spareL1: [-150.0, -175.0, -110.5] -> [-19.5, 14.5, 161.0] (moved 355.9), touching M
- spareL2: [-150.0, -150.0, -110.5] -> [-5484.1, 23.5, -3179.2] (moved 6156.3), touching nothing
- spareL3: [-150.0, -125.0, -110.5] -> [-19.5, 13.8, 610.6] (moved 745.8), touching M, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-19.5, 13.7, 460.9] (moved 597.0), touching M, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-5254.5, -75.0, -974334.1] (moved 974237.0), touching nothing, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-5254.5, -50.0, -974334.1] (moved 974237.0), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-5254.5, -25.0, -974334.1] (moved 974237.0), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-46303.0, -372.1, -871303.8] (moved 872415.0), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-50765.4, -2216.1, -910720.1] (moved 912018.0), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 230, gravity tilted across the lane by +1 x asin(-s / 110) (up to 90.0 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 13, 'L': 1}. Largest drive force 127.1 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 211 | 361 | 511 | 661 |  |  |  | +150.3 |
| ballL0_1 | 58 | 261 | 411 | 561 | 714 |  |  |  | +151.4 |
| ballL0_2 | 108 | 311 | 461 | 611 |  |  |  |  | +150.4 |
| ballL0_3 | 158 | 361 | 511 | 662 |  |  |  |  | +150.8 |
| ballL1_0 | 208 | 411 | 561 | 714 |  |  |  |  | +153.5 |
| ballL1_1 | 258 | 461 | 611 |  |  |  |  |  | +176.5 |
| ballL1_2 | 308 | 512 | 662 |  |  |  |  |  | +176.5 |
| ballL1_3 | 358 | 561 | 714 |  |  |  |  |  | +178.0 |
| ballL2_0 | 408 | 611 |  |  |  |  |  |  | +202.9 |
| ballL2_1 | 458 | 662 |  |  |  |  |  |  | +203.1 |
| ballL2_2 | 508 | 714 |  |  |  |  |  |  | +205.8 |
| ballL2_3 | 558 |  |  |  |  |  |  |  |  |
| ballL3_0 | 608 |  |  |  |  |  |  |  |  |
| ballL3_1 | 658 |  |  |  |  |  |  |  |  |
| ballL3_2 | 708 |  |  |  |  |  |  |  |  |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 210 | 360 | 510 | 660 | 761 |  |  | +150.0 |
| ballR0_1 | 58 | 260 | 410 | 560 | 710 | 792 |  |  | +150.0 |
| ballR0_2 | 108 | 310 | 460 | 610 | 761 |  |  |  | +150.3 |
| ballR0_3 | 158 | 360 | 510 | 660 | 793 |  |  |  | +150.0 |
| ballR1_0 | 208 | 410 | 560 | 710 | 391 |  |  |  | +150.0 |
| ballR1_1 | 258 | 460 | 610 | 761 |  |  |  |  | +150.7 |
| ballR1_2 | 308 | 510 | 660 | 793 |  |  |  |  | +150.0 |
| ballR1_3 | 358 | 560 | 710 | 431 |  |  |  |  | +150.0 |
| ballR2_0 | 408 | 610 | 761 |  |  |  |  |  | +176.3 |
| ballR2_1 | 458 | 631 | 793 |  |  |  |  |  | +167.4 |
| ballR2_2 | 508 | 710 | 234 |  |  |  |  |  | -137.2 |
| ballR2_3 | 558 | 761 |  |  |  |  |  |  | +202.5 |
| ballR3_0 | 608 | 795 |  |  |  |  |  |  | +186.5 |
| ballR3_1 | 658 |  |  |  |  |  |  |  |  |
| ballR3_2 | 708 |  |  |  |  |  |  |  |  |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 161 | 311 | 461 | 611 |  | 161 | +149.8 |
| spareL1 |  |  |  | 161 | 311 | 461 | 611 |  | +150.0 |
| spareL2 |  |  |  |  | 161 | 311 | 461 | 611 | +149.7 |
| spareL3 |  |  |  |  |  | 161 | 311 | 461 | +150.0 |
| spareL4 |  |  |  |  |  |  | 161 | 311 | +150.3 |
| spareR0 |  |  | 160 | 310 | 460 | 610 | 760 |  | +150.0 |
| spareR1 |  |  |  | 160 | 310 | 460 | 610 | 760 | +150.0 |
| spareR2 |  |  |  |  | 160 | 310 | 460 | 610 | +150.0 |
| spareR3 |  |  |  |  |  | 160 | 310 | 460 | +150.0 |
| spareR4 |  |  |  |  |  |  | 210 | 360 | +150.0 |
| spareR5 |  |  |  |  |  |  |  | 160 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
