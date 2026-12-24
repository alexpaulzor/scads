# ring_lift_S122_sign1_piv0.001_tiltaxy: FAIL

2026-12-24T09:38:14. Parts: 170, joints: 193, cut part files covered: 6.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 170 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 200 bolt/axle passages checked against real holes and slots
- **FAIL** interference: rMR1 x ballR0_0: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 13.899999618530273]
- **FAIL** interference: rMR2 x ballR0_1: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 63.900001525878906]
- **FAIL** interference: rMR3 x ballR0_2: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 113.9000015258789]
- **FAIL** interference: rMR4 x ballR0_3: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 163.89999389648438]
- **FAIL** interference: rMR5 x ballR1_0: 51.714 mm^3 overlap near [27.0, 13.600000381469727, 213.89999389648438]
- **FAIL** interference: rMR6 x ballR1_1: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 263.8999938964844]
- **FAIL** interference: rMR7 x ballR1_2: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 313.8999938964844]
- **FAIL** interference: rMR8 x ballR1_3: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 363.8999938964844]
- **FAIL** interference: rMR9 x ballR2_0: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 413.8999938964844]
- **FAIL** interference: rMR10 x ballR2_1: 51.715 mm^3 overlap near [27.0, 13.600000381469727, 463.8999938964844]
- **FAIL** interference: rMR11 x ballR2_2: 51.716 mm^3 overlap near [27.0, 13.600000381469727, 513.9000244140625]
- **FAIL** interference: rMR12 x ballR2_3: 51.716 mm^3 overlap near [27.0, 13.600000381469727, 563.9000244140625]
- **FAIL** interference: rMR13 x ballR3_0: 51.716 mm^3 overlap near [27.0, 13.600000381469727, 613.9000244140625]
- **FAIL** interference: rMR14 x ballR3_1: 51.716 mm^3 overlap near [27.0, 13.600000381469727, 663.9000244140625]
- **FAIL** interference: rMR15 x ballR3_2: 51.716 mm^3 overlap near [27.0, 13.600000381469727, 713.9000244140625]
- **FAIL** interference: rML1 x ballL0_0: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 13.899999618530273]
- **FAIL** interference: rML2 x ballL0_1: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 63.900001525878906]
- **FAIL** interference: rML3 x ballL0_2: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 113.9000015258789]
- **FAIL** interference: rML4 x ballL0_3: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 163.89999389648438]
- **FAIL** interference: rML5 x ballL1_0: 51.714 mm^3 overlap near [-27.0, 13.600000381469727, 213.89999389648438]
- **FAIL** interference: rML6 x ballL1_1: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 263.8999938964844]
- **FAIL** interference: rML7 x ballL1_2: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 313.8999938964844]
- **FAIL** interference: rML8 x ballL1_3: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 363.8999938964844]
- **FAIL** interference: rML9 x ballL2_0: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 413.8999938964844]
- **FAIL** interference: rML10 x ballL2_1: 51.715 mm^3 overlap near [-27.0, 13.600000381469727, 463.8999938964844]
- **FAIL** interference: rML11 x ballL2_2: 51.716 mm^3 overlap near [-27.0, 13.600000381469727, 513.9000244140625]
- **FAIL** interference: rML12 x ballL2_3: 51.716 mm^3 overlap near [-27.0, 13.600000381469727, 563.9000244140625]
- **FAIL** interference: rML13 x ballL3_0: 51.716 mm^3 overlap near [-27.0, 13.600000381469727, 613.9000244140625]
- **FAIL** interference: rML14 x ballL3_1: 51.716 mm^3 overlap near [-27.0, 13.600000381469727, 663.9000244140625]
- **FAIL** interference: rML15 x ballL3_2: 51.716 mm^3 overlap near [-27.0, 13.600000381469727, 713.9000244140625]
- **FAIL** interference: 170 parts, 30 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 30
  - **ballR0_0 x rMR1**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 14.9]
  - **ballR0_1 x rMR2**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 64.9]
  - **ballR0_2 x rMR3**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 114.9]
  - **ballR0_3 x rMR4**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 164.9]
  - **ballR1_0 x rMR5**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 214.9]
  - **ballR1_1 x rMR6**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 264.9]
  - **ballR1_2 x rMR7**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 314.9]
  - **ballR1_3 x rMR8**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 364.9]
  - **ballR2_0 x rMR9**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 414.9]
  - **ballR2_1 x rMR10**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 464.9]
  - **ballR2_2 x rMR11**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 514.9]
  - **ballR2_3 x rMR12**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 564.9]
  - **ballR3_0 x rMR13**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 614.9]
  - **ballR3_1 x rMR14**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 664.9]
  - **ballR3_2 x rMR15**: 4.14 mm deep at t 0.0 s near [27.6, 11.1, 714.9]
  - **ballL0_0 x rML1**: 4.14 mm deep at t 0.0 s near [-27.6, 11.1, 14.9]
  - **ballL0_1 x rML2**: 4.14 mm deep at t 0.0 s near [-27.6, 11.1, 64.9]
  - **ballL0_2 x rML3**: 4.14 mm deep at t 0.0 s near [-27.6, 11.1, 114.9]
  - **ballL0_3 x rML4**: 4.14 mm deep at t 0.0 s near [-27.6, 11.1, 164.9]
  - **ballL1_0 x rML5**: 4.14 mm deep at t 0.0 s near [-27.6, 11.1, 214.9]
- ballR0_0: [27.1, 14.8, 8.4] -> [27.0, 12.1, 405.6] (moved 397.2), touching FR2_in, rFR8, rMR9
- ballR0_1: [27.1, 14.8, 58.4] -> [27.0, 12.1, 455.6] (moved 397.2), touching FR2_in, rFR9, rMR10
- ballR0_2: [27.1, 14.8, 108.4] -> [27.0, 12.1, 505.6] (moved 397.2), touching FR2_in, rFR10, rMR11
- ballR0_3: [27.1, 14.8, 158.4] -> [27.0, 12.1, 555.6] (moved 397.2), touching FR2_in, rFR11, rMR12
- ballR1_0: [27.1, 14.8, 208.4] -> [27.0, 12.1, 605.6] (moved 397.2), touching FR3_in, rFR12, rMR13
- ballR1_1: [27.1, 14.8, 258.4] -> [27.0, 12.1, 655.6] (moved 397.2), touching FR3_in, rFR13, rMR14
- ballR1_2: [27.1, 14.8, 308.4] -> [27.0, 12.1, 705.6] (moved 397.2), touching FR3_in, rFR14, rMR15
- ballR1_3: [27.1, 14.8, 358.4] -> [27.0, 12.1, 755.6] (moved 397.2), touching FR3_in, rFR15
- ballR2_0: [27.1, 14.8, 408.4] -> [250.0, -718.1, -13730.8] (moved 14160.0), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [250.0, -1451.0, -76462.7] (moved 76935.5), touching nothing
- ballR2_2: [27.1, 14.8, 508.4] -> [250.0, -2139.3, -190127.5] (moved 190648.3), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [250.0, -2763.4, -354650.0] (moved 355219.4), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [250.0, -3300.2, -569915.5] (moved 570533.6), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [250.0, -3721.0, -835748.3] (moved 836415.2), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [250.0, -3987.2, -1151872.9] (moved 1152588.3), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [250.0, -4040.3, -1517813.9] (moved 1518577.8), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.0, 12.1, 405.6] (moved 397.2), touching FL2_in, rFL8, rML9
- ballL0_1: [-27.1, 14.8, 58.4] -> [-27.0, 12.1, 455.6] (moved 397.2), touching FL2_in, rFL9, rML10
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.0, 12.1, 505.6] (moved 397.2), touching FL2_in, rFL10, rML11
- ballL0_3: [-27.1, 14.8, 158.4] -> [-27.0, 12.1, 555.6] (moved 397.2), touching FL2_in, rFL11, rML12
- ballL1_0: [-27.1, 14.8, 208.4] -> [-27.0, 12.1, 605.6] (moved 397.2), touching FL3_in, rFL12, rML13
- ballL1_1: [-27.1, 14.8, 258.4] -> [-27.0, 12.1, 655.6] (moved 397.2), touching FL3_in, rFL13, rML14
- ballL1_2: [-27.1, 14.8, 308.4] -> [-27.0, 12.1, 705.6] (moved 397.2), touching FL3_in, rFL14, rML15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-27.0, 12.1, 755.6] (moved 397.2), touching FL3_in, rFL15
- ballL2_0: [-27.1, 14.8, 408.4] -> [-250.0, -718.1, -13730.8] (moved 14160.0), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-250.0, -1451.0, -76462.7] (moved 76935.5), touching nothing
- ballL2_2: [-27.1, 14.8, 508.4] -> [-250.0, -2139.3, -190127.5] (moved 190648.3), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-250.0, -2763.4, -354650.0] (moved 355219.4), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-250.0, -3300.2, -569915.5] (moved 570533.6), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-250.0, -3721.0, -835748.3] (moved 836415.2), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-250.0, -3987.2, -1151872.9] (moved 1152588.3), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-250.0, -4040.3, -1517813.9] (moved 1518577.8), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [150.0, -4528.2, -1525663.2] (moved 1525558.9), touching nothing, TUNNEL RISK
- spareR1: [150.0, -175.0, -110.5] -> [150.0, -4909.4, -1532738.9] (moved 1532635.7), touching nothing, TUNNEL RISK
- spareR2: [150.0, -150.0, -110.5] -> [150.0, -5210.9, -1539312.5] (moved 1539210.4), touching nothing, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [150.0, -5447.4, -1545539.3] (moved 1545438.0), touching nothing, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [150.0, -5628.3, -1551522.0] (moved 1551421.4), touching nothing, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [150.0, -5759.8, -1557333.5] (moved 1557233.4), touching nothing, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [150.0, -5846.1, -1563027.4] (moved 1562927.6), touching nothing, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [150.0, -5889.1, -1568648.6] (moved 1568549.1), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [150.0, -5890.7, -1574240.9] (moved 1574141.5), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [150.0, -5851.1, -1579833.7] (moved 1579734.2), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-150.0, -4528.2, -1525663.2] (moved 1525558.9), touching nothing, TUNNEL RISK
- spareL1: [-150.0, -175.0, -110.5] -> [-150.0, -4909.4, -1532738.9] (moved 1532635.7), touching nothing, TUNNEL RISK
- spareL2: [-150.0, -150.0, -110.5] -> [-150.0, -5210.9, -1539312.5] (moved 1539210.4), touching nothing, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-150.0, -5447.4, -1545539.3] (moved 1545438.0), touching nothing, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-150.0, -5628.3, -1551522.0] (moved 1551421.4), touching nothing, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-150.0, -5759.8, -1557333.5] (moved 1557233.4), touching nothing, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-150.0, -5846.1, -1563027.4] (moved 1562927.6), touching nothing, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-150.0, -5889.1, -1568648.6] (moved 1568549.1), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-150.0, -5890.7, -1574240.9] (moved 1574141.5), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-150.0, -5851.1, -1579833.7] (moved 1579734.2), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 122, gravity tilted across the lane by +1 x asin(-s / 200) (up to 17.8 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 0, 'L': 0}; delivered past the top {'R': 8, 'L': 8}. Largest drive force 70.5 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 56 | 106 | 156 | 206 | 256 | 306 | 356 | +50.0 |
| ballL0_1 | 58 | 106 | 156 | 206 | 256 | 306 | 356 | 406 | +50.0 |
| ballL0_2 | 108 | 156 | 206 | 256 | 306 | 356 | 406 | 456 | +50.0 |
| ballL0_3 | 158 | 206 | 256 | 306 | 356 | 406 | 456 | 506 | +50.0 |
| ballL1_0 | 208 | 256 | 306 | 356 | 406 | 456 | 506 | 556 | +50.0 |
| ballL1_1 | 258 | 306 | 356 | 406 | 456 | 506 | 556 | 606 | +50.0 |
| ballL1_2 | 308 | 356 | 406 | 456 | 506 | 556 | 606 | 656 | +50.0 |
| ballL1_3 | 358 | 406 | 456 | 506 | 556 | 606 | 656 | 706 | +50.0 |
| ballL2_0 | 408 | 456 | 506 | 556 | 606 | 656 | 706 | 756 | +50.0 |
| ballL2_1 | 458 | 506 | 556 | 606 | 656 | 706 | 756 |  | +50.0 |
| ballL2_2 | 508 | 556 | 606 | 656 | 706 | 756 |  |  | +50.0 |
| ballL2_3 | 558 | 606 | 656 | 706 | 756 |  |  |  | +50.0 |
| ballL3_0 | 608 | 656 | 706 | 756 |  |  |  |  | +50.0 |
| ballL3_1 | 658 | 706 | 756 |  |  |  |  |  | +48.6 |
| ballL3_2 | 708 | 756 |  |  |  |  |  |  | +47.2 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 56 | 106 | 156 | 206 | 256 | 306 | 356 | +50.0 |
| ballR0_1 | 58 | 106 | 156 | 206 | 256 | 306 | 356 | 406 | +50.0 |
| ballR0_2 | 108 | 156 | 206 | 256 | 306 | 356 | 406 | 456 | +50.0 |
| ballR0_3 | 158 | 206 | 256 | 306 | 356 | 406 | 456 | 506 | +50.0 |
| ballR1_0 | 208 | 256 | 306 | 356 | 406 | 456 | 506 | 556 | +50.0 |
| ballR1_1 | 258 | 306 | 356 | 406 | 456 | 506 | 556 | 606 | +50.0 |
| ballR1_2 | 308 | 356 | 406 | 456 | 506 | 556 | 606 | 656 | +50.0 |
| ballR1_3 | 358 | 406 | 456 | 506 | 556 | 606 | 656 | 706 | +50.0 |
| ballR2_0 | 408 | 456 | 506 | 556 | 606 | 656 | 706 | 756 | +50.0 |
| ballR2_1 | 458 | 506 | 556 | 606 | 656 | 706 | 756 |  | +50.0 |
| ballR2_2 | 508 | 556 | 606 | 656 | 706 | 756 |  |  | +50.0 |
| ballR2_3 | 558 | 606 | 656 | 706 | 756 |  |  |  | +50.0 |
| ballR3_0 | 608 | 656 | 706 | 756 |  |  |  |  | +50.0 |
| ballR3_1 | 658 | 706 | 756 |  |  |  |  |  | +48.6 |
| ballR3_2 | 708 | 756 |  |  |  |  |  |  | +47.2 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
![clashes](clashes.png)
