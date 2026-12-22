# ring_lift_S220: FAIL

2026-12-22T00:17:32. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- **FAIL** interference: floor x M: 3905.6 mm^3 overlap near [0.0, 10.0, -125.0]
- **FAIL** interference: rMR2 x ballR0_0: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 14.899999618530273]
- **FAIL** interference: rMR3 x ballR0_1: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 64.9000015258789]
- **FAIL** interference: rMR4 x ballR0_2: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 114.9000015258789]
- **FAIL** interference: rMR5 x ballR0_3: 44.292 mm^3 overlap near [27.200000762939453, 13.300000190734863, 164.89999389648438]
- **FAIL** interference: rMR6 x ballR1_0: 44.292 mm^3 overlap near [27.200000762939453, 13.300000190734863, 214.89999389648438]
- **FAIL** interference: rMR7 x ballR1_1: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 264.8999938964844]
- **FAIL** interference: rMR8 x ballR1_2: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 314.8999938964844]
- **FAIL** interference: rMR9 x ballR1_3: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 364.8999938964844]
- **FAIL** interference: rMR10 x ballR2_0: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 414.8999938964844]
- **FAIL** interference: rMR11 x ballR2_1: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 464.8999938964844]
- **FAIL** interference: rMR12 x ballR2_2: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 514.9000244140625]
- **FAIL** interference: rMR13 x ballR2_3: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 564.9000244140625]
- **FAIL** interference: rMR14 x ballR3_0: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 614.9000244140625]
- **FAIL** interference: rMR15 x ballR3_1: 44.293 mm^3 overlap near [27.200000762939453, 13.300000190734863, 664.9000244140625]
- **FAIL** interference: rML2 x ballL0_0: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 14.899999618530273]
- **FAIL** interference: rML3 x ballL0_1: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 64.9000015258789]
- **FAIL** interference: rML4 x ballL0_2: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 114.9000015258789]
- **FAIL** interference: rML5 x ballL0_3: 44.292 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 164.89999389648438]
- **FAIL** interference: rML6 x ballL1_0: 44.292 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 214.89999389648438]
- **FAIL** interference: rML7 x ballL1_1: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 264.8999938964844]
- **FAIL** interference: rML8 x ballL1_2: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 314.8999938964844]
- **FAIL** interference: rML9 x ballL1_3: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 364.8999938964844]
- **FAIL** interference: rML10 x ballL2_0: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 414.8999938964844]
- **FAIL** interference: rML11 x ballL2_1: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 464.8999938964844]
- **FAIL** interference: rML12 x ballL2_2: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 514.9000244140625]
- **FAIL** interference: rML13 x ballL2_3: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 564.9000244140625]
- **FAIL** interference: rML14 x ballL3_0: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 614.9000244140625]
- **FAIL** interference: rML15 x ballL3_1: 44.293 mm^3 overlap near [-27.200000762939453, 13.300000190734863, 664.9000244140625]
- **FAIL** interference: 186 parts, 29 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 62
  - **rMR2 x spareR4**: 3.64 mm deep at t 11.7 s near [27.5, 11.3, 15.5]
  - **rML2 x spareL4**: 3.64 mm deep at t 11.7 s near [-27.5, 11.3, 15.5]
  - **rMR2 x spareR0**: 3.63 mm deep at t 16.38 s near [27.5, 11.3, 15.5]
  - **rML2 x spareL0**: 3.63 mm deep at t 16.38 s near [-27.5, 11.3, 15.5]
  - **rMR2 x spareR5**: 3.63 mm deep at t 14.04 s near [27.5, 11.3, 15.5]
  - **rML2 x spareL5**: 3.63 mm deep at t 14.04 s near [-27.5, 11.3, 15.5]
  - **rMR2 x spareR1**: 3.62 mm deep at t 4.68 s near [27.5, 11.3, 15.5]
  - **rML2 x spareL1**: 3.62 mm deep at t 4.68 s near [-27.5, 11.3, 15.5]
  - **rMR2 x spareR2**: 3.62 mm deep at t 7.02 s near [27.5, 11.3, 15.5]
  - **rML2 x spareL2**: 3.62 mm deep at t 7.02 s near [-27.5, 11.3, 15.5]
  - **rMR2 x spareR3**: 3.62 mm deep at t 9.36 s near [27.5, 11.3, 15.5]
  - **rML2 x spareL3**: 3.62 mm deep at t 9.36 s near [-27.5, 11.3, 15.5]
  - **ballR0_0 x rMR2**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 15.5]
  - **ballR0_1 x rMR3**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 65.5]
  - **ballR0_2 x rMR4**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 115.5]
  - **ballR0_3 x rMR5**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 165.5]
  - **ballR1_0 x rMR6**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 215.5]
  - **ballR1_1 x rMR7**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 265.5]
  - **ballR1_2 x rMR8**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 315.5]
  - **ballR1_3 x rMR9**: 3.26 mm deep at t 0.0 s near [27.5, 11.4, 365.5]
- ballR0_0: [27.1, 14.8, 8.4] -> [8539.3, 3115.6, -235149.6] (moved 235332.5), touching nothing, TUNNEL RISK
- ballR0_1: [27.1, 14.8, 58.4] -> [6370.2, 2883.0, -234208.9] (moved 234370.8), touching nothing, TUNNEL RISK
- ballR0_2: [27.1, 14.8, 108.4] -> [9511.7, 4715.3, -240647.2] (moved 240988.3), touching nothing, TUNNEL RISK
- ballR0_3: [27.1, 14.8, 158.4] -> [-2005.8, -100.0, -382373.4] (moved 382537.2), touching nothing, TUNNEL RISK
- ballR1_0: [27.1, 14.8, 208.4] -> [-2005.8, -75.0, -382373.4] (moved 382587.2), touching nothing, TUNNEL RISK
- ballR1_1: [27.1, 14.8, 258.4] -> [17352.4, 3117.5, -429571.7] (moved 430190.3), touching nothing, TUNNEL RISK
- ballR1_2: [27.1, 14.8, 308.4] -> [-2574.6, -150.0, -601264.8] (moved 601578.9), touching nothing, TUNNEL RISK
- ballR1_3: [27.1, 14.8, 358.4] -> [-2574.6, -125.0, -601264.8] (moved 601628.9), touching nothing, TUNNEL RISK
- ballR2_0: [27.1, 14.8, 408.4] -> [15078.8, -1950.7, -633783.8] (moved 634373.9), touching nothing, TUNNEL RISK
- ballR2_1: [27.1, 14.8, 458.4] -> [15702.4, 5324.0, -914833.4] (moved 915441.4), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [7744.6, 5384.5, -900036.4] (moved 900593.9), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [23278.3, 3020.6, -927222.7] (moved 928077.4), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-3712.2, -200.0, -1187071.3] (moved 1187685.7), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-3712.2, -175.0, -1187071.3] (moved 1187735.7), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [20501.0, 5907.6, -1256483.0] (moved 1257371.9), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-4281.0, -225.0, -1553986.5] (moved 1554750.9), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-1337.5, 2337.9, -219068.9] (moved 219093.6), touching nothing, TUNNEL RISK
- ballL0_1: [-27.1, 14.8, 58.4] -> [7646.6, 3783.6, -233122.7] (moved 233337.8), touching nothing, TUNNEL RISK
- ballL0_2: [-27.1, 14.8, 108.4] -> [4410.2, 4533.1, -226272.1] (moved 226469.1), touching nothing, TUNNEL RISK
- ballL0_3: [-27.1, 14.8, 158.4] -> [-4781.5, -2131.2, -308236.9] (moved 308439.5), touching nothing, TUNNEL RISK
- ballL1_0: [-27.1, 14.8, 208.4] -> [9088.9, 3626.7, -406565.1] (moved 406891.7), touching nothing, TUNNEL RISK
- ballL1_1: [-27.1, 14.8, 258.4] -> [5927.3, 2015.0, -406130.3] (moved 406437.2), touching nothing, TUNNEL RISK
- ballL1_2: [-27.1, 14.8, 308.4] -> [-3920.7, -1605.0, -505625.2] (moved 505951.2), touching nothing, TUNNEL RISK
- ballL1_3: [-27.1, 14.8, 358.4] -> [7611.6, 3774.4, -630454.5] (moved 630870.4), touching nothing, TUNNEL RISK
- ballL2_0: [-27.1, 14.8, 408.4] -> [20245.5, 3139.1, -653019.0] (moved 653749.3), touching nothing, TUNNEL RISK
- ballL2_1: [-27.1, 14.8, 458.4] -> [23801.6, 5543.5, -920491.7] (moved 921275.0), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [25036.6, 14079.0, -923828.9] (moved 924784.0), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [25355.5, 4200.6, -929887.3] (moved 930801.3), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [27893.1, 7586.9, -1248307.9] (moved 1249251.3), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [29158.9, 17024.8, -1253161.4] (moved 1254274.9), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [29130.8, 4626.1, -1249275.0] (moved 1250332.0), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-10923.9, -225.0, -1480342.4] (moved 1481140.9), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [27.4, 14.8, 158.5] (moved 365.4), touching FR0_strip, rFR3, rMR5
- spareR1: [150.0, -175.0, -110.5] -> [-299.3, -25.0, -21746.6] (moved 21641.3), touching nothing
- spareR2: [150.0, -150.0, -110.5] -> [27.7, 14.8, 758.6] (moved 892.9), touching rFR15, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [28.2, 14.8, 608.6] (moved 742.6), touching FR3_strip, rFR12, rMR14, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [27.8, 14.8, 458.6] (moved 593.2), touching FR2_strip, rFR9, rMR11, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [28.1, 14.8, 308.6] (moved 445.6), touching FR1_strip, rFR6, rMR8, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [-7280.9, -50.0, -1534080.4] (moved 1533988.0), touching nothing, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-7280.9, -25.0, -1534080.4] (moved 1533988.0), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-7280.9, 0.0, -1534080.4] (moved 1533988.0), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-7280.9, 25.0, -1534080.4] (moved 1533988.0), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-26.3, 14.8, 158.6] (moved 365.8), touching FL0_strip, rFL3, rML5
- spareL1: [-150.0, -175.0, -110.5] -> [-1476.9, -175.0, -13889.5] (moved 13842.8), touching nothing
- spareL2: [-150.0, -150.0, -110.5] -> [-26.0, 14.8, 758.6] (moved 893.2), touching rFL15, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-25.4, 14.8, 608.8] (moved 743.2), touching FL3_strip, rFL12, rML14, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-26.0, 14.8, 458.6] (moved 593.6), touching FL2_strip, rFL9, rML11, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-25.9, 14.8, 308.6] (moved 446.2), touching FL1_strip, rFL6, rML8, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-10687.5, -50.0, -1492724.6] (moved 1492651.3), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-10687.5, -25.0, -1492724.6] (moved 1492651.3), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-10858.6, -2440.7, -1347502.3] (moved 1347436.6), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-12284.6, 25.0, -1351824.3] (moved 1351768.3), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 220, gravity tilted across the lane by +1 x asin(-s / 199) (up to 33.6 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 9, 'L': 3}. Largest drive force 267.3 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 159 | 309 | 459 | 609 | 698 |  |  | +150.0 |
| ballL0_1 | 58 | 209 | 359 | 509 | 659 | 534 |  |  | +150.0 |
| ballL0_2 | 108 | 259 | 409 | 559 | 709 | 643 |  |  | +150.0 |
| ballL0_3 | 158 | 309 | 459 | 609 | 725 |  |  |  | +150.0 |
| ballL1_0 | 208 | 359 | 509 | 659 | 572 |  |  |  | +150.0 |
| ballL1_1 | 258 | 409 | 559 | 709 | 597 |  |  |  | +150.0 |
| ballL1_2 | 308 | 459 | 609 | 726 |  |  |  |  | +150.0 |
| ballL1_3 | 358 | 509 | 659 | 617 |  |  |  |  | +150.0 |
| ballL2_0 | 408 | 559 | 709 | 194 |  |  |  |  | +150.0 |
| ballL2_1 | 458 | 609 | 443 |  |  |  |  |  | -7.5 |
| ballL2_2 | 508 | 659 | 366 |  |  |  |  |  | -71.2 |
| ballL2_3 | 558 | 709 | 220 |  |  |  |  |  | -169.4 |
| ballL3_0 | 608 | 414 |  |  |  |  |  |  | -194.5 |
| ballL3_1 | 658 | 317 |  |  |  |  |  |  | -341.5 |
| ballL3_2 | 708 | 409 |  |  |  |  |  |  | -299.6 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 159 | 309 | 459 | 609 | 498 |  |  | +150.1 |
| ballR0_1 | 58 | 209 | 359 | 509 | 659 | 547 |  |  | +150.0 |
| ballR0_2 | 108 | 259 | 409 | 559 | 709 | 293 |  |  | +150.0 |
| ballR0_3 | 158 | 309 | 459 | 609 | 760 |  |  |  | +150.1 |
| ballR1_0 | 208 | 359 | 509 | 659 | 772 |  |  |  | +150.0 |
| ballR1_1 | 258 | 409 | 559 | 709 | -48 |  |  |  | +150.0 |
| ballR1_2 | 308 | 459 | 609 | 760 |  |  |  |  | +150.2 |
| ballR1_3 | 358 | 509 | 659 | 773 |  |  |  |  | +150.0 |
| ballR2_0 | 408 | 559 | 709 | 645 |  |  |  |  | +150.1 |
| ballR2_1 | 458 | 609 | 499 |  |  |  |  |  | +20.5 |
| ballR2_2 | 508 | 659 | 630 |  |  |  |  |  | +60.6 |
| ballR2_3 | 558 | 709 | 326 |  |  |  |  |  | -116.3 |
| ballR3_0 | 608 | 760 |  |  |  |  |  |  | +151.9 |
| ballR3_1 | 658 | 772 |  |  |  |  |  |  | +114.0 |
| ballR3_2 | 708 | 254 |  |  |  |  |  |  | -454.5 |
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
