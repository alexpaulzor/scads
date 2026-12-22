# ring_lift_S150: FAIL

2026-12-22T00:11:10. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- **FAIL** interference: rFR0 x rMR1: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 0.0]
- **FAIL** interference: rFR1 x rMR2: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 50.0]
- **FAIL** interference: rFR2 x rMR3: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 100.0]
- **FAIL** interference: rFR3 x rMR4: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 150.0]
- **FAIL** interference: rFR4 x rMR5: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 200.0]
- **FAIL** interference: rFR5 x rMR6: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 250.0]
- **FAIL** interference: rFR6 x rMR7: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 300.0]
- **FAIL** interference: rFR7 x rMR8: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 350.0]
- **FAIL** interference: rFR8 x rMR9: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 400.0]
- **FAIL** interference: rFR9 x rMR10: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 450.0]
- **FAIL** interference: rFR10 x rMR11: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 500.0]
- **FAIL** interference: rFR11 x rMR12: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 550.0]
- **FAIL** interference: rFR12 x rMR13: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 600.0]
- **FAIL** interference: rFR13 x rMR14: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 650.0]
- **FAIL** interference: rFR14 x rMR15: 10.988 mm^3 overlap near [27.0, 16.299999237060547, 700.0]
- **FAIL** interference: rMR1 x ballR0_0: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 0.20000000298023224]
- **FAIL** interference: rMR2 x ballR0_1: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 50.20000076293945]
- **FAIL** interference: rMR3 x ballR0_2: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 100.19999694824219]
- **FAIL** interference: rMR4 x ballR0_3: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 150.1999969482422]
- **FAIL** interference: rMR5 x ballR1_0: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 200.1999969482422]
- **FAIL** interference: rMR6 x ballR1_1: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 250.1999969482422]
- **FAIL** interference: rMR7 x ballR1_2: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 300.20001220703125]
- **FAIL** interference: rMR8 x ballR1_3: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 350.20001220703125]
- **FAIL** interference: rMR9 x ballR2_0: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 400.20001220703125]
- **FAIL** interference: rMR10 x ballR2_1: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 450.20001220703125]
- **FAIL** interference: rMR11 x ballR2_2: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 500.20001220703125]
- **FAIL** interference: rMR12 x ballR2_3: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 550.2000122070312]
- **FAIL** interference: rMR13 x ballR3_0: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 600.2000122070312]
- **FAIL** interference: rMR14 x ballR3_1: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 650.2000122070312]
- **FAIL** interference: rMR15 x ballR3_2: 18.147 mm^3 overlap near [27.0, 12.199999809265137, 700.2000122070312]
- **FAIL** interference: rFL0 x rML1: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 0.0]
- **FAIL** interference: rFL1 x rML2: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 50.0]
- **FAIL** interference: rFL2 x rML3: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 100.0]
- **FAIL** interference: rFL3 x rML4: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 150.0]
- **FAIL** interference: rFL4 x rML5: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 200.0]
- **FAIL** interference: rFL5 x rML6: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 250.0]
- **FAIL** interference: rFL6 x rML7: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 300.0]
- **FAIL** interference: rFL7 x rML8: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 350.0]
- **FAIL** interference: rFL8 x rML9: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 400.0]
- **FAIL** interference: rFL9 x rML10: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 450.0]
- **FAIL** interference: rFL10 x rML11: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 500.0]
- **FAIL** interference: rFL11 x rML12: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 550.0]
- **FAIL** interference: rFL12 x rML13: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 600.0]
- **FAIL** interference: rFL13 x rML14: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 650.0]
- **FAIL** interference: rFL14 x rML15: 10.988 mm^3 overlap near [-27.0, 16.299999237060547, 700.0]
- **FAIL** interference: rML1 x ballL0_0: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 0.20000000298023224]
- **FAIL** interference: rML2 x ballL0_1: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 50.20000076293945]
- **FAIL** interference: rML3 x ballL0_2: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 100.19999694824219]
- **FAIL** interference: rML4 x ballL0_3: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 150.1999969482422]
- **FAIL** interference: rML5 x ballL1_0: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 200.1999969482422]
- **FAIL** interference: rML6 x ballL1_1: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 250.1999969482422]
- **FAIL** interference: rML7 x ballL1_2: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 300.20001220703125]
- **FAIL** interference: rML8 x ballL1_3: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 350.20001220703125]
- **FAIL** interference: rML9 x ballL2_0: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 400.20001220703125]
- **FAIL** interference: rML10 x ballL2_1: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 450.20001220703125]
- **FAIL** interference: rML11 x ballL2_2: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 500.20001220703125]
- **FAIL** interference: rML12 x ballL2_3: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 550.2000122070312]
- **FAIL** interference: rML13 x ballL3_0: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 600.2000122070312]
- **FAIL** interference: rML14 x ballL3_1: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 650.2000122070312]
- **FAIL** interference: rML15 x ballL3_2: 18.147 mm^3 overlap near [-27.0, 12.199999809265137, 700.2000122070312]
- **FAIL** interference: 186 parts, 60 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 44
  - **rMR1 x spareR0**: 3.95 mm deep at t 2.34 s near [27.4, 11.4, 1.9]
  - **rML1 x spareL0**: 3.95 mm deep at t 2.34 s near [-27.4, 11.4, 1.9]
  - **rMR1 x spareR1**: 3.95 mm deep at t 4.68 s near [27.4, 11.4, 1.9]
  - **rML1 x spareL1**: 3.95 mm deep at t 4.68 s near [-27.4, 11.4, 1.9]
  - **rMR1 x spareR2**: 3.95 mm deep at t 7.02 s near [27.4, 11.4, 1.9]
  - **rML1 x spareL2**: 3.95 mm deep at t 7.02 s near [-27.4, 11.4, 1.9]
  - **rMR1 x spareR3**: 3.95 mm deep at t 9.36 s near [27.4, 11.4, 1.9]
  - **rML1 x spareL3**: 3.95 mm deep at t 9.36 s near [-27.4, 11.4, 1.9]
  - **rMR1 x spareR4**: 3.95 mm deep at t 11.7 s near [27.4, 11.4, 1.9]
  - **rML1 x spareL4**: 3.95 mm deep at t 11.7 s near [-27.4, 11.4, 1.9]
  - **rMR1 x spareR5**: 3.95 mm deep at t 14.04 s near [27.4, 11.4, 1.9]
  - **rML1 x spareL5**: 3.95 mm deep at t 14.04 s near [-27.4, 11.4, 1.9]
  - **rMR1 x spareR6**: 3.95 mm deep at t 16.38 s near [27.4, 11.4, 1.9]
  - **rML1 x spareL6**: 3.95 mm deep at t 16.38 s near [-27.4, 11.4, 1.9]
  - **rFR0 x rMR1**: 2.05 mm deep at t 0.0 s near [35.5, 16.3, 0.0]
  - **rFR1 x rMR2**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 50.0]
  - **rFR2 x rMR3**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 100.0]
  - **rFR3 x rMR4**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 150.0]
  - **rFR4 x rMR5**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 200.0]
  - **rFR5 x rMR6**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 250.0]
- ballR0_0: [27.1, 14.8, 8.4] -> [32.9, 14.3, 460.0] (moved 451.6), touching rFR9
- ballR0_1: [27.1, 14.8, 58.4] -> [30.3, 14.8, 509.3] (moved 450.9), touching rFR10
- ballR0_2: [27.1, 14.8, 108.4] -> [32.0, 14.6, 559.8] (moved 451.4), touching rFR11
- ballR0_3: [27.1, 14.8, 158.4] -> [29.8, 14.8, 609.1] (moved 450.7), touching rFR12, rMR13
- ballR1_0: [27.1, 14.8, 208.4] -> [33.1, 14.3, 660.1] (moved 451.7), touching rFR13
- ballR1_1: [27.1, 14.8, 258.4] -> [30.4, 14.8, 709.3] (moved 450.9), touching rFR14
- ballR1_2: [27.1, 14.8, 308.4] -> [34.6, 14.6, 760.5] (moved 452.1), touching F_R
- ballR1_3: [27.1, 14.8, 358.4] -> [-364.7, -25.0, -21080.9] (moved 21442.9), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [-999.0, -50.0, -88757.4] (moved 89171.8), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-1633.3, -75.0, -203218.8] (moved 203684.0), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [-2267.6, -100.0, -364465.0] (moved 364980.6), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-2901.9, -125.0, -572496.0] (moved 573061.9), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-3536.2, -150.0, -827311.8] (moved 827928.0), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-4170.5, -200.0, -1128912.5] (moved 1129578.8), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-4170.5, -175.0, -1128912.5] (moved 1129628.8), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-4804.8, -225.0, -1477298.0] (moved 1478064.4), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-20.8, 14.2, 460.1] (moved 451.7), touching rFL9
- ballL0_1: [-27.1, 14.8, 58.4] -> [-24.0, 14.8, 509.2] (moved 450.8), touching rFL10, rML11
- ballL0_2: [-27.1, 14.8, 108.4] -> [-22.9, 14.7, 559.6] (moved 451.1), touching rFL11
- ballL0_3: [-27.1, 14.8, 158.4] -> [-23.9, 14.8, 609.2] (moved 450.8), touching rFL12, rML13
- ballL1_0: [-27.1, 14.8, 208.4] -> [-24.2, 14.8, 659.1] (moved 450.7), touching rFL13, rML14
- ballL1_1: [-27.1, 14.8, 258.4] -> [-23.3, 14.7, 709.4] (moved 451.0), touching FL3_strip, rFL14
- ballL1_2: [-27.1, 14.8, 308.4] -> [-2772.7, 63.1, -5638.6] (moved 6550.4), touching nothing
- ballL1_3: [-27.1, 14.8, 358.4] -> [-4417.6, 146.4, -53536.2] (moved 54073.4), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-5782.9, 226.5, -147931.2] (moved 148451.5), touching nothing, TUNNEL RISK
- ballL2_1: [-27.1, 14.8, 458.4] -> [-5164.1, 299.2, -287051.2] (moved 287555.6), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-6256.0, 391.6, -474720.7] (moved 475270.1), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-10261.8, 477.3, -712225.3] (moved 712857.3), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-11056.7, 550.2, -993155.3] (moved 993825.1), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-9062.0, 598.4, -1318055.4] (moved 1318744.9), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-6351.7, -295.2, -1315568.2] (moved 1316291.9), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-13231.0, -225.0, -1416495.2] (moved 1417315.2), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [30.3, 14.8, 409.3] (moved 575.0), touching rFR8
- spareR1: [150.0, -175.0, -110.5] -> [32.7, 14.4, 360.0] (moved 520.5), touching rFR7
- spareR2: [150.0, -150.0, -110.5] -> [30.3, 14.8, 309.3] (moved 466.6), touching rFR6, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [32.9, 14.4, 260.0] (moved 412.8), touching rFR5, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [29.7, 14.8, 209.1] (moved 360.2), touching rFR4, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [32.7, 14.4, 160.0] (moved 308.0), touching rFR3, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [30.4, 14.8, 109.3] (moved 258.5), touching rFR2, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-8232.8, -25.0, -1461090.5] (moved 1461004.1), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-8232.8, 0.0, -1461090.5] (moved 1461004.1), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-8232.8, 25.0, -1461090.5] (moved 1461004.1), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-24.0, 14.8, 409.2] (moved 576.2), touching FL2_strip, rFL8
- spareL1: [-150.0, -175.0, -110.5] -> [-22.3, 14.6, 359.8] (moved 522.8), touching rFL7
- spareL2: [-150.0, -150.0, -110.5] -> [-23.3, 14.8, 309.4] (moved 468.5), touching FL1_strip, rFL6, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-22.2, 14.6, 259.8] (moved 415.8), touching rFL5, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-24.1, 14.8, 209.2] (moved 362.2), touching rFL4, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-21.5, 14.4, 160.0] (moved 312.5), touching rFL3, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-23.3, 14.7, 109.4] (moved 261.9), touching rFL2, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-12633.7, -25.0, -1426724.6] (moved 1426668.7), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-12633.7, 0.0, -1426724.6] (moved 1426668.7), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-12633.7, 25.0, -1426724.6] (moved 1426668.7), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 150, gravity tilted across the lane by +1 x asin(-s / 110) (up to 43.0 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 9, 'L': 1}. Largest drive force 156.6 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 109 | 160 | 209 | 259 | 309 | 360 | 409 | +50.3 |
| ballL0_1 | 58 | 159 | 209 | 260 | 309 | 360 | 409 | 460 | +50.3 |
| ballL0_2 | 108 | 209 | 260 | 309 | 359 | 409 | 460 | 509 | +50.0 |
| ballL0_3 | 158 | 260 | 309 | 359 | 409 | 460 | 509 | 560 | +50.0 |
| ballL1_0 | 208 | 309 | 360 | 409 | 460 | 509 | 560 | 609 | +50.2 |
| ballL1_1 | 258 | 360 | 409 | 460 | 510 | 560 | 609 | 660 | +50.0 |
| ballL1_2 | 308 | 409 | 459 | 509 | 561 | 609 | 659 | 709 | +50.2 |
| ballL1_3 | 358 | 459 | 509 | 560 | 609 | 659 | 709 |  | +50.1 |
| ballL2_0 | 408 | 509 | 560 | 609 | 659 | 709 |  |  | +50.2 |
| ballL2_1 | 458 | 561 | 609 | 661 | 709 |  |  |  | +50.1 |
| ballL2_2 | 508 | 609 | 660 | 709 |  |  |  |  | +50.8 |
| ballL2_3 | 558 | 659 | 709 |  |  |  |  |  | +75.5 |
| ballL3_0 | 608 | 709 |  |  |  |  |  |  | +100.9 |
| ballL3_1 | 658 |  |  |  |  |  |  |  |  |
| ballL3_2 | 708 |  |  |  |  |  |  |  |  |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 110 | 160 | 209 | 260 | 309 | 360 | 409 | +49.5 |
| ballR0_1 | 58 | 160 | 209 | 260 | 309 | 360 | 409 | 460 | +50.4 |
| ballR0_2 | 108 | 209 | 260 | 309 | 360 | 409 | 460 | 509 | +50.6 |
| ballR0_3 | 158 | 260 | 309 | 360 | 410 | 460 | 509 | 560 | +50.1 |
| ballR1_0 | 208 | 309 | 360 | 409 | 460 | 509 | 560 | 610 | +50.8 |
| ballR1_1 | 258 | 360 | 409 | 460 | 509 | 560 | 609 | 660 | +50.5 |
| ballR1_2 | 308 | 409 | 460 | 509 | 560 | 609 | 660 | 709 | +50.2 |
| ballR1_3 | 358 | 460 | 509 | 560 | 609 | 660 | 710 | 761 | +50.2 |
| ballR2_0 | 408 | 509 | 560 | 609 | 660 | 709 | 760 |  | +50.7 |
| ballR2_1 | 458 | 559 | 609 | 660 | 709 | 760 |  |  | +50.9 |
| ballR2_2 | 508 | 609 | 660 | 709 | 760 |  |  |  | +50.9 |
| ballR2_3 | 558 | 660 | 709 | 760 |  |  |  |  | +51.2 |
| ballR3_0 | 608 | 709 | 760 |  |  |  |  |  | +76.0 |
| ballR3_1 | 658 | 759 |  |  |  |  |  |  | +101.0 |
| ballR3_2 | 708 | 775 |  |  |  |  |  |  | +66.4 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 109 | 160 | 209 | 260 | 309 | 360 | +50.2 |
| spareL1 |  |  |  | 109 | 160 | 209 | 260 | 309 | +50.0 |
| spareL2 |  |  |  |  | 109 | 160 | 209 | 260 | +50.5 |
| spareL3 |  |  |  |  |  | 109 | 160 | 209 | +49.9 |
| spareL4 |  |  |  |  |  |  | 109 | 159 | +49.9 |
| spareL5 |  |  |  |  |  |  |  | 109 |  |
| spareR0 |  |  | 109 | 160 | 209 | 260 | 309 | 360 | +50.4 |
| spareR1 |  |  |  | 110 | 160 | 209 | 260 | 309 | +50.0 |
| spareR2 |  |  |  |  | 111 | 159 | 209 | 260 | +49.8 |
| spareR3 |  |  |  |  |  | 109 | 160 | 209 | +50.0 |
| spareR4 |  |  |  |  |  |  | 109 | 160 | +50.6 |
| spareR5 |  |  |  |  |  |  |  | 109 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
