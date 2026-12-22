# ring_lift_S200: FAIL

2026-12-22T00:17:29. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- **FAIL** interference: floor x mend_bot: 804.088 mm^3 overlap near [-0.0, 10.0, -121.30000305175781]
- **FAIL** interference: 186 parts, 1 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 6
  - **rFR2 x rMR3**: 0.54 mm deep at t 2.075 s near [35.5, 16.3, 100.8]
  - **rFR1 x rMR0**: 0.54 mm deep at t 3.031 s near [18.5, 16.3, 49.7]
  - **rFR14 x rMR14**: 0.54 mm deep at t 18.236 s near [35.5, 16.3, 700.8]
  - **rFL4 x rML3**: 0.53 mm deep at t 12.395 s near [-18.5, 16.2, 200.9]
  - **rFR13 x rMR12**: 0.52 mm deep at t 14.735 s near [35.5, 16.2, 650.9]
  - **rFR10 x rMR9**: 0.5 mm deep at t 14.73 s near [18.5, 16.3, 499.6]
- ballR0_0: [27.1, 14.8, 8.4] -> [-1354.0, 0.0, -215633.8] (moved 215646.7), touching nothing, TUNNEL RISK
- ballR0_1: [27.1, 14.8, 58.4] -> [-1354.0, 25.0, -215633.8] (moved 215696.7), touching nothing, TUNNEL RISK
- ballR0_2: [27.1, 14.8, 108.4] -> [5577.3, 4032.2, -240406.6] (moved 240612.6), touching nothing, TUNNEL RISK
- ballR0_3: [27.1, 14.8, 158.4] -> [-1895.1, -50.0, -387722.0] (moved 387885.2), touching nothing, TUNNEL RISK
- ballR1_0: [27.1, 14.8, 208.4] -> [-1895.1, -25.0, -387722.0] (moved 387935.2), touching nothing, TUNNEL RISK
- ballR1_1: [27.1, 14.8, 258.4] -> [10778.9, 6274.5, -422461.6] (moved 422903.1), touching nothing, TUNNEL RISK
- ballR1_2: [27.1, 14.8, 308.4] -> [-2436.2, -100.0, -609954.5] (moved 610267.9), touching nothing, TUNNEL RISK
- ballR1_3: [27.1, 14.8, 358.4] -> [-2436.2, -75.0, -609954.5] (moved 610317.9), touching nothing, TUNNEL RISK
- ballR2_0: [27.1, 14.8, 408.4] -> [-1582.2, 4333.7, -623613.9] (moved 624039.3), touching nothing, TUNNEL RISK
- ballR2_1: [27.1, 14.8, 458.4] -> [-2977.3, -150.0, -882331.3] (moved 882794.9), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [-2977.3, -125.0, -882331.3] (moved 882844.9), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [19855.9, 3440.8, -938872.8] (moved 939646.7), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-3518.4, -200.0, -1204852.6] (moved 1205466.2), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-3518.4, -175.0, -1204852.6] (moved 1205516.2), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [9352.3, 6435.7, -1246329.9] (moved 1247089.7), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-4059.6, -225.0, -1577518.1] (moved 1578281.9), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-5647.4, 598.4, -61936.0] (moved 62201.7), touching nothing
- ballL0_1: [-27.1, 14.8, 58.4] -> [5164.6, 4592.5, -234706.2] (moved 234866.7), touching nothing, TUNNEL RISK
- ballL0_2: [-27.1, 14.8, 108.4] -> [9923.0, 2001.4, -238501.7] (moved 238825.8), touching nothing, TUNNEL RISK
- ballL0_3: [-27.1, 14.8, 158.4] -> [-4646.3, -1509.5, -313852.4] (moved 314048.5), touching nothing, TUNNEL RISK
- ballL1_0: [-27.1, 14.8, 208.4] -> [-4836.2, 4102.2, -393070.2] (moved 393329.3), touching nothing, TUNNEL RISK
- ballL1_1: [-27.1, 14.8, 258.4] -> [9874.7, 5074.3, -422213.6] (moved 422618.4), touching nothing, TUNNEL RISK
- ballL1_2: [-27.1, 14.8, 308.4] -> [-5816.4, -1908.4, -517141.9] (moved 517486.3), touching nothing, TUNNEL RISK
- ballL1_3: [-27.1, 14.8, 358.4] -> [11693.9, 5830.5, -644711.1] (moved 645202.3), touching nothing, TUNNEL RISK
- ballL2_0: [-27.1, 14.8, 408.4] -> [16729.1, -2292.3, -655995.1] (moved 656621.4), touching nothing, TUNNEL RISK
- ballL2_1: [-27.1, 14.8, 458.4] -> [20244.1, 6188.2, -933045.4] (moved 933744.3), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [21584.1, 13247.7, -935874.7] (moved 936725.9), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [24023.4, 10788.8, -934338.5] (moved 935268.3), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-9917.6, 3418.8, -1211837.7] (moved 1212491.2), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [19855.9, 5370.3, -1261230.6] (moved 1262057.1), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-2841.2, 6318.5, -1226543.6] (moved 1227271.5), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-9880.5, -225.0, -1497666.7] (moved 1498457.5), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [-812.8, 50.0, -93690.0] (moved 93584.8), touching nothing
- spareR1: [150.0, -175.0, -110.5] -> [-271.7, 75.0, -21890.6] (moved 21785.6), touching nothing
- spareR2: [150.0, -150.0, -110.5] -> [27.3, 14.8, 758.5] (moved 892.9), touching FR3_strip, rFR15, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [28.0, 14.8, 608.6] (moved 742.6), touching FR3_strip, rFR12, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [27.9, 14.8, 458.6] (moved 593.2), touching FR2_strip, rFR9, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [28.1, 14.8, 308.6] (moved 445.6), touching FR1_strip, rFR6, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [27.3, 14.8, 158.5] (moved 302.7), touching FR0_strip, rFR3, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-6875.1, -25.0, -1555987.2] (moved 1555892.6), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-6875.1, -0.0, -1555987.2] (moved 1555892.6), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-6875.1, 25.0, -1555987.2] (moved 1555892.6), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-26.7, 14.8, 158.5] (moved 365.6), touching FL0_strip, rFL3
- spareL1: [-150.0, -175.0, -110.5] -> [-1358.4, -175.0, -13457.8] (moved 13401.9), touching nothing
- spareL2: [-150.0, -150.0, -110.5] -> [-26.8, 14.8, 758.5] (moved 893.0), touching FL3_strip, rFL15, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-26.0, 14.8, 608.6] (moved 742.9), touching FL3_strip, rFL12, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-25.8, 14.8, 458.6] (moved 593.7), touching FL2_strip, rFL9, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-26.1, 14.8, 308.6] (moved 446.1), touching FL1_strip, rFL6, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-9826.6, -50.0, -1511244.8] (moved 1511165.3), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-9826.6, -25.0, -1511244.8] (moved 1511165.3), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-9826.6, -0.0, -1511244.8] (moved 1511165.3), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-9826.6, 25.0, -1511244.8] (moved 1511165.3), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 200, gravity tilted across the lane by +1 x asin(-s / 199) (up to 30.2 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 13, 'L': 3}. Largest drive force 271.0 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 159 | 309 | 459 | 609 | 717 | 709 |  | +150.0 |
| ballL0_1 | 58 | 209 | 359 | 509 | 659 | 595 |  |  | +150.0 |
| ballL0_2 | 108 | 259 | 409 | 559 | 709 | 550 |  |  | +150.0 |
| ballL0_3 | 158 | 309 | 459 | 609 | 730 |  |  |  | +150.0 |
| ballL1_0 | 208 | 359 | 509 | 659 | 709 |  |  |  | +150.1 |
| ballL1_1 | 258 | 409 | 559 | 709 | 448 |  |  |  | +150.0 |
| ballL1_2 | 308 | 459 | 609 | 728 |  |  |  |  | +150.0 |
| ballL1_3 | 358 | 509 | 659 | 568 |  |  |  |  | +150.0 |
| ballL2_0 | 408 | 559 | 709 | 412 |  |  |  |  | +150.1 |
| ballL2_1 | 458 | 609 | 485 |  |  |  |  |  | +13.5 |
| ballL2_2 | 508 | 659 | 425 |  |  |  |  |  | -41.6 |
| ballL2_3 | 558 | 709 | 470 |  |  |  |  |  | -44.2 |
| ballL3_0 | 608 | 726 |  |  |  |  |  |  | +117.3 |
| ballL3_1 | 658 | 504 |  |  |  |  |  |  | -154.3 |
| ballL3_2 | 708 | 718 |  |  |  |  |  |  | +10.0 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 159 | 309 | 459 | 609 | 759 |  |  | +150.1 |
| ballR0_1 | 58 | 209 | 359 | 509 | 659 | 775 |  |  | +150.0 |
| ballR0_2 | 108 | 259 | 409 | 559 | 709 | 411 |  |  | +150.0 |
| ballR0_3 | 158 | 309 | 459 | 609 | 760 |  |  |  | +150.1 |
| ballR1_0 | 208 | 359 | 509 | 659 | 774 |  |  |  | +150.0 |
| ballR1_1 | 258 | 409 | 559 | 709 | 375 |  |  |  | +150.0 |
| ballR1_2 | 308 | 459 | 609 | 760 |  |  |  |  | +150.2 |
| ballR1_3 | 358 | 509 | 659 | 774 |  |  |  |  | +150.0 |
| ballR2_0 | 408 | 559 | 709 | 704 |  |  |  |  | +150.1 |
| ballR2_1 | 458 | 609 | 759 |  |  |  |  |  | +150.2 |
| ballR2_2 | 508 | 659 | 775 |  |  |  |  |  | +133.4 |
| ballR2_3 | 558 | 709 | 413 |  |  |  |  |  | -72.5 |
| ballR3_0 | 608 | 760 |  |  |  |  |  |  | +151.5 |
| ballR3_1 | 658 | 774 |  |  |  |  |  |  | +115.5 |
| ballR3_2 | 708 | 639 |  |  |  |  |  |  | -69.5 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 159 | 309 | 459 | 609 | 759 |  | +150.0 |
| spareL1 |  |  |  | 159 | 309 | 459 | 609 | 759 | +150.0 |
| spareL2 |  |  |  |  | 159 | 309 | 459 | 609 | +150.0 |
| spareL3 |  |  |  |  |  | 159 | 309 | 459 | +150.0 |
| spareL4 |  |  |  |  |  |  | 159 | 309 | +150.1 |
| spareL5 |  |  |  |  |  |  |  | 159 |  |
| spareR0 |  |  | 159 | 309 | 459 | 609 | 759 |  | +150.0 |
| spareR1 |  |  |  | 159 | 309 | 459 | 609 | 759 | +150.0 |
| spareR2 |  |  |  |  | 159 | 309 | 459 | 609 | +150.0 |
| spareR3 |  |  |  |  |  | 159 | 309 | 459 | +150.0 |
| spareR4 |  |  |  |  |  |  | 159 | 309 | +150.1 |
| spareR5 |  |  |  |  |  |  |  | 159 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
