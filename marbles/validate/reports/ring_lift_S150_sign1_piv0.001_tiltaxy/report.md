# ring_lift_S150_sign1_piv0.001_tiltaxy: FAIL

2026-12-24T09:41:45. Parts: 170, joints: 193, cut part files covered: 6.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 170 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 200 bolt/axle passages checked against real holes and slots
- **FAIL** interference: rFR0 x rMR1: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 0.0]
- **FAIL** interference: rFR1 x rMR2: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 50.0]
- **FAIL** interference: rFR2 x rMR3: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 100.0]
- **FAIL** interference: rFR3 x rMR4: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 150.0]
- **FAIL** interference: rFR4 x rMR5: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 200.0]
- **FAIL** interference: rFR5 x rMR6: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 250.0]
- **FAIL** interference: rFR6 x rMR7: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 300.0]
- **FAIL** interference: rFR7 x rMR8: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 350.0]
- **FAIL** interference: rFR8 x rMR9: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 400.0]
- **FAIL** interference: rFR9 x rMR10: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 450.0]
- **FAIL** interference: rFR10 x rMR11: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 500.0]
- **FAIL** interference: rFR11 x rMR12: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 550.0]
- **FAIL** interference: rFR12 x rMR13: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 600.0]
- **FAIL** interference: rFR13 x rMR14: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 650.0]
- **FAIL** interference: rFR14 x rMR15: 10.989 mm^3 overlap near [27.0, 16.299999237060547, 700.0]
- **FAIL** interference: rMR1 x ballR0_0: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 0.20000000298023224]
- **FAIL** interference: rMR2 x ballR0_1: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 50.20000076293945]
- **FAIL** interference: rMR3 x ballR0_2: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 100.19999694824219]
- **FAIL** interference: rMR4 x ballR0_3: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 150.1999969482422]
- **FAIL** interference: rMR5 x ballR1_0: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 200.1999969482422]
- **FAIL** interference: rMR6 x ballR1_1: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 250.1999969482422]
- **FAIL** interference: rMR7 x ballR1_2: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 300.20001220703125]
- **FAIL** interference: rMR8 x ballR1_3: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 350.20001220703125]
- **FAIL** interference: rMR9 x ballR2_0: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 400.20001220703125]
- **FAIL** interference: rMR10 x ballR2_1: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 450.20001220703125]
- **FAIL** interference: rMR11 x ballR2_2: 18.134 mm^3 overlap near [27.0, 12.199999809265137, 500.20001220703125]
- **FAIL** interference: rMR12 x ballR2_3: 18.135 mm^3 overlap near [27.0, 12.199999809265137, 550.2000122070312]
- **FAIL** interference: rMR13 x ballR3_0: 18.135 mm^3 overlap near [27.0, 12.199999809265137, 600.2000122070312]
- **FAIL** interference: rMR14 x ballR3_1: 18.135 mm^3 overlap near [27.0, 12.199999809265137, 650.2000122070312]
- **FAIL** interference: rMR15 x ballR3_2: 18.135 mm^3 overlap near [27.0, 12.199999809265137, 700.2000122070312]
- **FAIL** interference: rFL0 x rML1: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, -0.0]
- **FAIL** interference: rFL1 x rML2: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 50.0]
- **FAIL** interference: rFL2 x rML3: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 100.0]
- **FAIL** interference: rFL3 x rML4: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 150.0]
- **FAIL** interference: rFL4 x rML5: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 200.0]
- **FAIL** interference: rFL5 x rML6: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 250.0]
- **FAIL** interference: rFL6 x rML7: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 300.0]
- **FAIL** interference: rFL7 x rML8: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 350.0]
- **FAIL** interference: rFL8 x rML9: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 400.0]
- **FAIL** interference: rFL9 x rML10: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 450.0]
- **FAIL** interference: rFL10 x rML11: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 500.0]
- **FAIL** interference: rFL11 x rML12: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 550.0]
- **FAIL** interference: rFL12 x rML13: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 600.0]
- **FAIL** interference: rFL13 x rML14: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 650.0]
- **FAIL** interference: rFL14 x rML15: 10.989 mm^3 overlap near [-27.0, 16.299999237060547, 700.0]
- **FAIL** interference: rML1 x ballL0_0: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 0.20000000298023224]
- **FAIL** interference: rML2 x ballL0_1: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 50.20000076293945]
- **FAIL** interference: rML3 x ballL0_2: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 100.19999694824219]
- **FAIL** interference: rML4 x ballL0_3: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 150.1999969482422]
- **FAIL** interference: rML5 x ballL1_0: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 200.1999969482422]
- **FAIL** interference: rML6 x ballL1_1: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 250.1999969482422]
- **FAIL** interference: rML7 x ballL1_2: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 300.20001220703125]
- **FAIL** interference: rML8 x ballL1_3: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 350.20001220703125]
- **FAIL** interference: rML9 x ballL2_0: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 400.20001220703125]
- **FAIL** interference: rML10 x ballL2_1: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 450.20001220703125]
- **FAIL** interference: rML11 x ballL2_2: 18.134 mm^3 overlap near [-27.0, 12.199999809265137, 500.20001220703125]
- **FAIL** interference: rML12 x ballL2_3: 18.135 mm^3 overlap near [-27.0, 12.199999809265137, 550.2000122070312]
- **FAIL** interference: rML13 x ballL3_0: 18.135 mm^3 overlap near [-27.0, 12.199999809265137, 600.2000122070312]
- **FAIL** interference: rML14 x ballL3_1: 18.135 mm^3 overlap near [-27.0, 12.199999809265137, 650.2000122070312]
- **FAIL** interference: rML15 x ballL3_2: 18.135 mm^3 overlap near [-27.0, 12.199999809265137, 700.2000122070312]
- **FAIL** interference: 170 parts, 60 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 30
  - **rFR0 x rMR1**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, -0.0]
  - **rFR1 x rMR2**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 50.0]
  - **rFR2 x rMR3**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 100.0]
  - **rFR3 x rMR4**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 150.0]
  - **rFR4 x rMR5**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 200.0]
  - **rFR5 x rMR6**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 250.0]
  - **rFR6 x rMR7**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 300.0]
  - **rFR7 x rMR8**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 350.0]
  - **rFR8 x rMR9**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 400.0]
  - **rFR9 x rMR10**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 450.0]
  - **rFR10 x rMR11**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 500.0]
  - **rFR11 x rMR12**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 550.0]
  - **rFR12 x rMR13**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 600.0]
  - **rFR13 x rMR14**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 650.0]
  - **rFR14 x rMR15**: 2.05 mm deep at t 0.0 s near [18.5, 16.3, 700.0]
  - **rFL0 x rML1**: 2.05 mm deep at t 0.0 s near [-35.5, 16.3, -0.0]
  - **rFL1 x rML2**: 2.05 mm deep at t 0.0 s near [-35.5, 16.3, 50.0]
  - **rFL2 x rML3**: 2.05 mm deep at t 0.0 s near [-35.5, 16.3, 100.0]
  - **rFL3 x rML4**: 2.05 mm deep at t 0.0 s near [-35.5, 16.3, 150.0]
  - **rFL4 x rML5**: 2.05 mm deep at t 0.0 s near [-35.5, 16.3, 200.0]
- ballR0_0: [27.1, 14.8, 8.4] -> [27.0, 12.1, 455.6] (moved 447.2), touching FR2_in, rFR9, rMR10
- ballR0_1: [27.1, 14.8, 58.4] -> [27.0, 12.1, 505.6] (moved 447.2), touching FR2_in, rFR10, rMR11
- ballR0_2: [27.1, 14.8, 108.4] -> [27.0, 12.1, 555.6] (moved 447.2), touching FR2_in, rFR11, rMR12
- ballR0_3: [27.1, 14.8, 158.4] -> [27.0, 12.1, 605.6] (moved 447.2), touching FR3_in, rFR12
- ballR1_0: [27.1, 14.8, 208.4] -> [27.0, 12.1, 655.6] (moved 447.2), touching FR3_in, rFR13, rMR14
- ballR1_1: [27.1, 14.8, 258.4] -> [27.0, 12.1, 705.6] (moved 447.2), touching FR3_in, rFR14
- ballR1_2: [27.1, 14.8, 308.4] -> [27.0, 12.1, 755.6] (moved 447.2), touching FR3_in, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [250.0, -882.0, -14949.1] (moved 15335.4), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [250.0, -1822.7, -78975.1] (moved 79405.1), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [250.0, -2752.2, -193606.0] (moved 194084.3), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [250.0, -3657.5, -358829.8] (moved 359357.1), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [250.0, -4524.9, -574624.0] (moved 575200.4), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [250.0, -5339.8, -840954.2] (moved 841579.7), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [250.0, -6086.4, -1157771.9] (moved 1158446.5), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [11.1, 19125.9, -1313553.6] (moved 1314401.0), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [250.0, -6746.3, -1525008.4] (moved 1525781.8), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.0, 12.1, 455.6] (moved 447.2), touching FL2_in, rFL9, rML10
- ballL0_1: [-27.1, 14.8, 58.4] -> [-27.0, 12.1, 505.6] (moved 447.2), touching FL2_in, rFL10, rML11
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.0, 12.1, 555.6] (moved 447.2), touching FL2_in, rFL11, rML12
- ballL0_3: [-27.1, 14.8, 158.4] -> [-27.0, 12.1, 605.6] (moved 447.2), touching FL3_in, rFL12, rML13
- ballL1_0: [-27.1, 14.8, 208.4] -> [-27.0, 12.1, 655.6] (moved 447.2), touching FL3_in, rFL13, rML14
- ballL1_1: [-27.1, 14.8, 258.4] -> [-27.0, 12.1, 705.6] (moved 447.2), touching FL3_in, rFL14, rML15
- ballL1_2: [-27.1, 14.8, 308.4] -> [-27.0, 12.1, 755.6] (moved 447.2), touching FL3_in, rFL15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-250.0, -882.0, -14949.1] (moved 15335.4), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-250.0, -1822.7, -78975.1] (moved 79405.1), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-250.0, -2752.2, -193606.0] (moved 194084.3), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-250.0, -3657.5, -358829.8] (moved 359357.1), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-250.0, -4524.9, -574624.0] (moved 575200.4), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-250.0, -5339.8, -840954.2] (moved 841579.7), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-250.0, -6086.4, -1157771.9] (moved 1158446.5), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-29.6, 19138.6, -1313604.0] (moved 1314451.6), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-250.0, -6746.3, -1525008.4] (moved 1525781.8), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [150.0, -6936.3, -1529883.3] (moved 1529787.7), touching nothing, TUNNEL RISK
- spareR1: [150.0, -175.0, -110.5] -> [150.0, -7084.8, -1534639.1] (moved 1534544.2), touching nothing, TUNNEL RISK
- spareR2: [150.0, -150.0, -110.5] -> [150.0, -7195.4, -1539309.4] (moved 1539215.0), touching nothing, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [150.0, -7269.8, -1543916.7] (moved 1543822.7), touching nothing, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [150.0, -7309.3, -1548483.7] (moved 1548390.0), touching nothing, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [150.0, -7315.2, -1553030.9] (moved 1552937.3), touching nothing, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [150.0, -7287.6, -1557576.7] (moved 1557483.1), touching nothing, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [150.0, -7226.5, -1562139.6] (moved 1562045.7), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [150.0, -7131.2, -1566738.6] (moved 1566644.3), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [150.0, -7000.4, -1571394.6] (moved 1571299.8), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-150.0, -6936.3, -1529883.3] (moved 1529787.7), touching nothing, TUNNEL RISK
- spareL1: [-150.0, -175.0, -110.5] -> [-150.0, -7084.8, -1534639.1] (moved 1534544.2), touching nothing, TUNNEL RISK
- spareL2: [-150.0, -150.0, -110.5] -> [-150.0, -7195.4, -1539309.4] (moved 1539215.0), touching nothing, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-150.0, -7269.8, -1543916.7] (moved 1543822.7), touching nothing, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-150.0, -7309.3, -1548483.7] (moved 1548390.0), touching nothing, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-150.0, -7315.2, -1553030.9] (moved 1552937.3), touching nothing, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-150.0, -7287.6, -1557576.7] (moved 1557483.1), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-150.0, -7226.5, -1562139.6] (moved 1562045.7), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-150.0, -7131.2, -1566738.6] (moved 1566644.3), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-150.0, -7000.4, -1571394.6] (moved 1571299.8), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 150, gravity tilted across the lane by +1 x asin(-s / 200) (up to 22.0 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 0, 'L': 0}; delivered past the top {'R': 8, 'L': 8}. Largest drive force 130.2 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 106 | 156 | 206 | 256 | 306 | 356 | 406 | +50.0 |
| ballL0_1 | 58 | 156 | 206 | 256 | 306 | 356 | 406 | 456 | +50.0 |
| ballL0_2 | 108 | 206 | 256 | 306 | 356 | 406 | 456 | 506 | +50.0 |
| ballL0_3 | 158 | 256 | 306 | 356 | 406 | 456 | 506 | 556 | +50.0 |
| ballL1_0 | 208 | 306 | 356 | 406 | 456 | 506 | 556 | 606 | +50.0 |
| ballL1_1 | 258 | 356 | 406 | 456 | 506 | 556 | 606 | 656 | +50.0 |
| ballL1_2 | 308 | 406 | 456 | 506 | 556 | 606 | 656 | 706 | +50.0 |
| ballL1_3 | 358 | 456 | 506 | 556 | 606 | 656 | 706 | 756 | +50.0 |
| ballL2_0 | 408 | 506 | 556 | 606 | 656 | 706 | 756 |  | +50.0 |
| ballL2_1 | 458 | 556 | 606 | 656 | 706 | 756 |  |  | +50.0 |
| ballL2_2 | 508 | 606 | 656 | 706 | 756 |  |  |  | +50.0 |
| ballL2_3 | 558 | 656 | 706 | 756 |  |  |  |  | +50.0 |
| ballL3_0 | 608 | 706 | 756 |  |  |  |  |  | +73.6 |
| ballL3_1 | 658 | 756 |  |  |  |  |  |  | +97.2 |
| ballL3_2 | 708 | 337 |  |  |  |  |  |  | -371.2 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 106 | 156 | 206 | 256 | 306 | 356 | 406 | +50.0 |
| ballR0_1 | 58 | 156 | 206 | 256 | 306 | 356 | 406 | 456 | +50.0 |
| ballR0_2 | 108 | 206 | 256 | 306 | 356 | 406 | 456 | 506 | +50.0 |
| ballR0_3 | 158 | 256 | 306 | 356 | 406 | 456 | 506 | 556 | +50.0 |
| ballR1_0 | 208 | 306 | 356 | 406 | 456 | 506 | 556 | 606 | +50.0 |
| ballR1_1 | 258 | 356 | 406 | 456 | 506 | 556 | 606 | 656 | +50.0 |
| ballR1_2 | 308 | 406 | 456 | 506 | 556 | 606 | 656 | 706 | +50.0 |
| ballR1_3 | 358 | 456 | 506 | 556 | 606 | 656 | 706 | 756 | +50.0 |
| ballR2_0 | 408 | 506 | 556 | 606 | 656 | 706 | 756 |  | +50.0 |
| ballR2_1 | 458 | 556 | 606 | 656 | 706 | 756 |  |  | +50.0 |
| ballR2_2 | 508 | 606 | 656 | 706 | 756 |  |  |  | +50.0 |
| ballR2_3 | 558 | 656 | 706 | 756 |  |  |  |  | +50.0 |
| ballR3_0 | 608 | 706 | 756 |  |  |  |  |  | +73.6 |
| ballR3_1 | 658 | 756 |  |  |  |  |  |  | +97.2 |
| ballR3_2 | 708 | 338 |  |  |  |  |  |  | -370.3 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
