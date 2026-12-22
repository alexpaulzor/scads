# ring_lift_S180: FAIL

2026-12-22T00:17:50. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- ok   interference: 186 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 1
  - **ballL3_2 x floor**: 2.87 mm deep at t 2.925 s near [206.5, 208.2, -121.4]
- ballR0_0: [27.1, 14.8, 8.4] -> [27.2, 14.8, 458.5] (moved 450.1), touching FR2_strip, rFR9
- ballR0_1: [27.1, 14.8, 58.4] -> [27.1, 14.8, 508.5] (moved 450.1), touching FR2_strip, rFR10, rMR11
- ballR0_2: [27.1, 14.8, 108.4] -> [27.1, 14.8, 558.5] (moved 450.1), touching FR2_strip, rFR11
- ballR0_3: [27.1, 14.8, 158.4] -> [27.1, 14.8, 608.5] (moved 450.1), touching FR3_strip, rFR12
- ballR1_0: [27.1, 14.8, 208.4] -> [27.2, 14.8, 658.5] (moved 450.1), touching FR3_strip, rFR13, rMR14
- ballR1_1: [27.1, 14.8, 258.4] -> [27.1, 14.8, 708.5] (moved 450.1), touching FR3_strip, rFR14
- ballR1_2: [27.1, 14.8, 308.4] -> [27.2, 14.8, 758.5] (moved 450.1), touching FR3_strip, rFR15
- ballR1_3: [27.1, 14.8, 358.4] -> [-242.6, -25.0, -21967.3] (moved 22327.4), touching nothing
- ballR2_0: [27.1, 14.8, 408.4] -> [-754.5, -50.0, -94534.3] (moved 94945.9), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-1266.5, -75.0, -217954.7] (moved 218417.0), touching nothing, TUNNEL RISK
- ballR2_2: [27.1, 14.8, 508.4] -> [-1778.4, -100.0, -392228.5] (moved 392741.1), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-2290.3, -125.0, -617355.7] (moved 617918.5), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-2802.2, -150.0, -893336.3] (moved 893949.3), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-3314.2, -200.0, -1220170.4] (moved 1220833.4), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-3314.2, -175.0, -1220170.4] (moved 1220883.4), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-3826.1, -225.0, -1597857.8] (moved 1598620.9), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-26.9, 14.8, 458.5] (moved 450.1), touching FL2_strip, rFL9
- ballL0_1: [-27.1, 14.8, 58.4] -> [-26.9, 14.8, 508.5] (moved 450.1), touching FL2_strip, rFL10
- ballL0_2: [-27.1, 14.8, 108.4] -> [-26.9, 14.8, 558.5] (moved 450.1), touching FL2_strip, rFL11, rML12
- ballL0_3: [-27.1, 14.8, 158.4] -> [-26.9, 14.8, 608.5] (moved 450.1), touching FL3_strip, rFL12
- ballL1_0: [-27.1, 14.8, 208.4] -> [-26.9, 14.8, 658.5] (moved 450.1), touching FL3_strip, rFL13
- ballL1_1: [-27.1, 14.8, 258.4] -> [-26.9, 14.8, 708.5] (moved 450.1), touching FL3_strip, rFL14, rML15
- ballL1_2: [-27.1, 14.8, 308.4] -> [-26.8, 14.8, 758.5] (moved 450.1), touching FL3_strip, rFL15
- ballL1_3: [-27.1, 14.8, 358.4] -> [-1228.4, -50.0, -12866.0] (moved 13279.1), touching nothing
- ballL2_0: [-27.1, 14.8, 408.4] -> [-2297.5, -75.0, -74262.6] (moved 74705.6), touching nothing
- ballL2_1: [-27.1, 14.8, 458.4] -> [-3366.5, -100.0, -186512.6] (moved 187000.9), touching nothing, TUNNEL RISK
- ballL2_2: [-27.1, 14.8, 508.4] -> [-4435.6, -125.0, -349616.0] (moved 350152.3), touching nothing, TUNNEL RISK
- ballL2_3: [-27.1, 14.8, 558.4] -> [-5504.7, -150.0, -563572.9] (moved 564157.9), touching nothing, TUNNEL RISK
- ballL3_0: [-27.1, 14.8, 608.4] -> [-6573.7, -175.0, -828383.1] (moved 829017.4), touching nothing, TUNNEL RISK
- ballL3_1: [-27.1, 14.8, 658.4] -> [-7642.8, -200.0, -1144046.7] (moved 1144730.5), touching nothing, TUNNEL RISK
- ballL3_2: [-27.1, 14.8, 708.4] -> [-18404.1, 6371.8, -1122240.4] (moved 1123117.2), touching nothing, TUNNEL RISK
- ballL3_3: [-27.1, 14.8, 758.4] -> [-8711.9, -225.0, -1510563.8] (moved 1511347.2), touching nothing, TUNNEL RISK
- spareR0: [150.0, -200.0, -110.5] -> [27.1, 14.8, 358.5] (moved 530.2), touching FR1_strip, rFR7
- spareR1: [150.0, -175.0, -110.5] -> [27.2, 14.8, 308.5] (moved 476.1), touching FR1_strip, rFR6, rMR7
- spareR2: [150.0, -150.0, -110.5] -> [27.1, 14.8, 258.5] (moved 422.4), touching FR1_strip, rFR5, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [27.1, 14.8, 208.5] (moved 369.3), touching FR1_strip, rFR4, rMR5, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [27.1, 14.8, 158.5] (moved 317.2), touching FR0_strip, rFR3, rMR4, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [27.1, 14.8, 108.5] (moved 266.7), touching FR0_strip, rFR2, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [27.1, 14.8, 58.5] (moved 218.7), touching FR0_strip, rFR1, rMR2, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-6445.6, -25.0, -1574525.0] (moved 1574428.4), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-6445.6, 0.0, -1574525.0] (moved 1574428.4), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-6445.6, 25.0, -1574525.0] (moved 1574428.4), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-26.9, 14.8, 358.5] (moved 530.3), touching FL1_strip, rFL7, rML8
- spareL1: [-150.0, -175.0, -110.5] -> [-26.8, 14.8, 308.5] (moved 476.2), touching FL1_strip, rFL6, rML7
- spareL2: [-150.0, -150.0, -110.5] -> [-26.9, 14.8, 258.5] (moved 422.4), touching FL1_strip, rFL5, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-26.9, 14.8, 208.5] (moved 369.4), touching FL1_strip, rFL4, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-26.9, 14.8, 158.5] (moved 317.3), touching FL0_strip, rFL3, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-26.8, 14.8, 108.5] (moved 266.8), touching FL0_strip, rFL2, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-26.9, 14.8, 58.5] (moved 218.9), touching FL0_strip, rFL1, rML2, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-8883.1, -25.0, -1525731.0] (moved 1525645.5), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-8883.1, -0.0, -1525731.0] (moved 1525645.5), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-8883.1, 25.0, -1525731.0] (moved 1525645.5), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 180, gravity tilted across the lane by +1 x asin(-s / 199) (up to 26.9 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 9, 'L': 8}. Largest drive force 80.1 N (the pendulum has to supply this through its link).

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
| ballL3_2 | 708 | 720 |  |  |  |  |  |  | +11.7 |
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
| ballR3_2 | 708 | 776 |  |  |  |  |  |  | +67.6 |
| ballR3_3 | 758 |  |  |  |  |  |  |  |  |
| spareL0 |  |  | 59 | 109 | 159 | 209 | 259 | 309 | +50.0 |
| spareL1 |  |  |  | 59 | 109 | 159 | 209 | 259 | +50.0 |
| spareL2 |  |  |  |  | 59 | 109 | 159 | 209 | +50.0 |
| spareL3 |  |  |  |  |  | 59 | 109 | 159 | +50.0 |
| spareL4 |  |  |  |  |  |  | 59 | 109 | +50.0 |
| spareL5 |  |  |  |  |  |  |  | 59 |  |
| spareR0 |  |  | 59 | 109 | 159 | 209 | 259 | 309 | +50.0 |
| spareR1 |  |  |  | 59 | 109 | 159 | 209 | 259 | +50.0 |
| spareR2 |  |  |  |  | 59 | 109 | 159 | 209 | +50.0 |
| spareR3 |  |  |  |  |  | 59 | 109 | 159 | +50.0 |
| spareR4 |  |  |  |  |  |  | 59 | 109 | +50.0 |
| spareR5 |  |  |  |  |  |  |  | 59 |  |

A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank).

![views](views.png)
