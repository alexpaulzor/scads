# ring_lift_S180_sign1_piv0.001_tiltaxy: FAIL

2026-12-24T09:38:26. Parts: 170, joints: 193, cut part files covered: 6.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 170 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 200 bolt/axle passages checked against real holes and slots
- ok   interference: 170 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 122
  - **ballR0_0 x ballR0_1**: 6.75 mm deep at t 7.166 s near [27.1, 15.1, 205.2]
  - **ballL0_2 x ballL0_3**: 3.81 mm deep at t 17.701 s near [-18.8, 16.6, 498.6]
  - **ballR0_2 x rMR4**: 3.62 mm deep at t 4.784 s near [27.8, 15.7, 211.3]
  - **ballL0_2 x rML4**: 3.59 mm deep at t 4.784 s near [-27.8, 16.1, 211.6]
  - **ballL0_3 x rFL4**: 3.36 mm deep at t 5.38 s near [-26.5, 18.9, 209.4]
  - **ballL0_2 x rFL4**: 3.12 mm deep at t 4.781 s near [-27.7, 20.7, 204.9]
  - **ballR0_2 x rFR4**: 3.09 mm deep at t 4.782 s near [27.6, 19.3, 208.8]
  - **ballL1_1 x ballL1_2**: 2.91 mm deep at t 17.706 s near [-27.7, 16.1, 540.4]
  - **ballR0_0 x rMR4**: 2.9 mm deep at t 7.168 s near [27.3, 26.7, 212.7]
  - **ballR0_0 x rFR9**: 2.89 mm deep at t 12.629 s near [27.5, 17.3, 461.9]
  - **ballR2_1 x ballR2_2**: 2.77 mm deep at t 9.37 s near [23.1, 15.1, 659.1]
  - **ballL1_1 x rML10**: 2.75 mm deep at t 17.706 s near [-28.5, 11.8, 541.8]
  - **ballL0_0 x ballL0_2**: 2.72 mm deep at t 5.367 s near [-20.4, 18.6, 187.4]
  - **ballR0_2 x ballR0_3**: 2.62 mm deep at t 4.783 s near [27.0, 18.9, 211.8]
  - **ballL0_1 x rML4**: 2.58 mm deep at t 7.804 s near [-36.8, 19.4, 233.0]
  - **ballR0_1 x rMR4**: 2.44 mm deep at t 7.787 s near [27.0, 11.6, 198.2]
  - **M3_in x ballR2_0**: 2.43 mm deep at t 12.651 s near [26.1, 31.2, 776.9]
  - **M2_in x ballL1_2**: 2.38 mm deep at t 12.651 s near [-26.9, 31.2, 524.2]
  - **ballL0_3 x rFL10**: 2.36 mm deep at t 17.382 s near [-20.8, 16.6, 508.4]
  - **M2_in x ballR1_3**: 2.26 mm deep at t 8.165 s near [27.4, 31.1, 522.0]
- ballR0_0: [27.1, 14.8, 8.4] -> [19.5, 17.1, 560.5] (moved 552.2), touching ballR0_3, rFR11, rMR12
- ballR0_1: [27.1, 14.8, 58.4] -> [19.5, 12.8, 610.3] (moved 551.9), touching ballR0_2, rFR12
- ballR0_2: [27.1, 14.8, 108.4] -> [34.5, 20.5, 619.2] (moved 510.9), touching F_R, M3_in, ballR0_1
- ballR0_3: [27.1, 14.8, 158.4] -> [34.5, 15.2, 572.2] (moved 413.8), touching F_R, ballR0_0
- ballR1_0: [27.1, 14.8, 208.4] -> [27.0, -866.2, -2111.2] (moved 2481.3), touching nothing
- ballR1_1: [27.1, 14.8, 258.4] -> [27.0, -501.0, -1736.4] (moved 2060.5), touching nothing
- ballR1_2: [27.1, 14.8, 308.4] -> [78.7, -7070.8, -67529.6] (moved 68207.1), touching nothing
- ballR1_3: [27.1, 14.8, 358.4] -> [-219.6, -5909.2, -64618.4] (moved 65246.8), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [-422.2, -9446.6, -149815.5] (moved 150522.3), touching nothing, TUNNEL RISK
- ballR2_1: [27.1, 14.8, 458.4] -> [1589.7, -13934.6, -322464.3] (moved 323227.6), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [1762.1, -16219.0, -305528.9] (moved 306472.5), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [865.5, -2689.2, -494018.7] (moved 494585.2), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [9.1, -4071.6, -493010.3] (moved 493635.7), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [26.0, -14549.1, -1094527.8] (moved 1095283.0), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [29.7, 24141.3, -1288109.8] (moved 1289044.0), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [250.0, -8744.6, -1514881.3] (moved 1515665.0), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.0, 12.1, 455.6] (moved 447.2), touching FL2_in, rFL9
- ballL0_1: [-27.1, 14.8, 58.4] -> [-35.4, 12.8, 510.1] (moved 451.8), touching F_L, ballL0_2, ballL0_3, rFL10
- ballL0_2: [-27.1, 14.8, 108.4] -> [-35.0, 12.1, 528.9] (moved 420.5), touching FL2_in, F_L, ballL0_1, ballL1_1
- ballL0_3: [-27.1, 14.8, 158.4] -> [-18.9, 17.9, 515.0] (moved 356.7), touching M, ballL0_1
- ballL1_0: [-27.1, 14.8, 208.4] -> [-121.3, -760.2, -1589.0] (moved 1959.7), touching nothing
- ballL1_1: [-27.1, 14.8, 258.4] -> [-35.5, 17.8, 546.7] (moved 288.4), touching F_L, ballL0_2, ballL1_2, rFL11, rML12
- ballL1_2: [-27.1, 14.8, 308.4] -> [-18.4, 18.2, 546.7] (moved 238.4), touching M, ballL1_1, rML12
- ballL1_3: [-27.1, 14.8, 358.4] -> [-259.5, -501.8, -2385.4] (moved 2801.7), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-19.2, -15500.4, -316902.2] (moved 317689.7), touching nothing, TUNNEL RISK
- ballL2_1: [-27.1, 14.8, 458.4] -> [235.5, -11043.9, -318483.8] (moved 319134.0), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-461.5, -11822.7, -317827.8] (moved 318556.5), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [215.2, -2930.1, -494285.3] (moved 494852.5), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-533.4, -4140.0, -492689.9] (moved 493316.1), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-26.5, -15836.3, -1096393.5] (moved 1097166.4), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-50.9, 24136.1, -1288116.3] (moved 1289050.4), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-250.0, -8744.6, -1514881.3] (moved 1515665.0), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [150.0, -8804.1, -1518699.9] (moved 1518613.8), touching nothing, TUNNEL RISK
- spareR1: [150.0, -175.0, -110.5] -> [150.0, -8835.2, -1522500.9] (moved 1522415.0), touching nothing, TUNNEL RISK
- spareR2: [150.0, -150.0, -110.5] -> [150.0, -8838.3, -1526287.8] (moved 1526202.0), touching nothing, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [150.0, -8813.4, -1530077.0] (moved 1529991.2), touching nothing, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [150.0, -8760.7, -1533869.4] (moved 1533783.4), touching nothing, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [150.0, -8679.7, -1537687.1] (moved 1537600.7), touching nothing, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [150.0, -8569.8, -1541534.1] (moved 1541447.2), touching nothing, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [150.0, -8429.9, -1545420.2] (moved 1545332.6), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [150.0, -8259.0, -1549363.8] (moved 1549275.3), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [150.0, -8054.8, -1553377.2] (moved 1553287.7), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-150.0, -8804.1, -1518699.9] (moved 1518613.8), touching nothing, TUNNEL RISK
- spareL1: [-150.0, -175.0, -110.5] -> [-150.0, -8835.2, -1522500.9] (moved 1522415.0), touching nothing, TUNNEL RISK
- spareL2: [-150.0, -150.0, -110.5] -> [-150.0, -8838.3, -1526287.8] (moved 1526202.0), touching nothing, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-150.0, -8813.4, -1530077.0] (moved 1529991.2), touching nothing, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-150.0, -8760.7, -1533869.4] (moved 1533783.4), touching nothing, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-150.0, -8679.7, -1537687.1] (moved 1537600.7), touching nothing, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-150.0, -8569.8, -1541534.1] (moved 1541447.2), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-150.0, -8429.9, -1545420.2] (moved 1545332.6), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-150.0, -8259.0, -1549363.8] (moved 1549275.3), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-150.0, -8054.8, -1553377.2] (moved 1553287.7), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 180, gravity tilted across the lane by +1 x asin(-s / 200) (up to 26.7 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 0, 'L': 0}; delivered past the top {'R': 1, 'L': 1}. Largest drive force 2997.9 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 103 | 158 | 217 | 256 | 256 | 306 | 356 | +50.0 |
| ballL0_1 | 58 | 119 | 160 | 210 | 275 | 329 | 428 | 474 | +54.8 |
| ballL0_2 | 108 | 161 | 176 | 259 | 277 | 310 | 408 | 454 | +46.3 |
| ballL0_3 | 158 | 206 | 219 | 259 | 291 | 317 | 421 | 468 | +39.7 |
| ballL1_0 | 208 | 261 | 269 | 272 | 460 | 522 | 568 | 660 | +52.1 |
| ballL1_1 | 258 | 311 | 319 | 314 | 307 | 342 | 440 | 504 | +35.0 |
| ballL1_2 | 308 | 361 | 369 | 364 | 468 | 456 | 506 | 520 | +14.7 |
| ballL1_3 | 358 | 406 | 419 | 414 | 506 | 510 | 560 | 670 | +47.2 |
| ballL2_0 | 408 | 461 | 469 | 464 | 656 |  |  |  | +30.4 |
| ballL2_1 | 458 | 511 | 519 | 514 | 710 |  |  |  | +30.4 |
| ballL2_2 | 508 | 561 | 569 | 564 | 722 |  |  |  | +30.4 |
| ballL2_3 | 558 | 606 | 619 | 614 |  |  |  |  | +13.6 |
| ballL3_0 | 608 | 661 | 669 | 664 |  |  |  |  | +8.7 |
| ballL3_1 | 658 | 711 |  |  |  |  |  |  | +52.1 |
| ballL3_2 | 708 | 377 |  |  |  |  |  |  | -331.1 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 103 | 158 | 219 | 363 | 455 | 477 | 520 | +60.8 |
| ballR0_1 | 58 | 119 | 160 | 203 | 363 | 410 | 460 | 560 | +49.9 |
| ballR0_2 | 108 | 161 | 176 | 260 | 399 | 477 | 570 | 567 | +77.7 |
| ballR0_3 | 158 | 206 | 219 | 268 | 384 | 422 | 461 | 504 | +42.9 |
| ballR1_0 | 208 | 261 | 269 | 279 | 381 | 470 | 561 | 656 | +89.1 |
| ballR1_1 | 258 | 311 | 319 | 314 | 506 | 623 | 579 | 706 | +52.1 |
| ballR1_2 | 308 | 361 | 369 | 364 | 556 | 607 | 710 |  | +51.4 |
| ballR1_3 | 358 | 406 | 419 | 414 | 573 | 628 | 720 |  | +51.4 |
| ballR2_0 | 408 | 461 | 469 | 464 | 672 | 706 |  |  | +34.0 |
| ballR2_1 | 458 | 511 | 519 | 514 | 654 |  |  |  | +30.4 |
| ballR2_2 | 508 | 561 | 569 | 564 | 665 |  |  |  | +30.4 |
| ballR2_3 | 558 | 606 | 619 | 614 |  |  |  |  | +13.6 |
| ballR3_0 | 608 | 661 | 669 | 664 |  |  |  |  | +8.7 |
| ballR3_1 | 658 | 711 |  |  |  |  |  |  | +52.1 |
| ballR3_2 | 708 | 378 |  |  |  |  |  |  | -330.9 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
