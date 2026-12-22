# ring_lift_S105: FAIL

2026-12-22T01:31:19. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- ok   interference: 186 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 0
- ballR0_0: [27.1, 14.8, 8.4] -> [28.0, 14.8, 408.6] (moved 400.2), touching FR2_strip, rFR8
- ballR0_1: [27.1, 14.8, 58.4] -> [28.0, 14.8, 458.6] (moved 400.2), touching FR2_strip, rFR9
- ballR0_2: [27.1, 14.8, 108.4] -> [28.0, 14.8, 508.6] (moved 400.2), touching FR2_strip, rFR10
- ballR0_3: [27.1, 14.8, 158.4] -> [28.0, 14.8, 558.6] (moved 400.2), touching FR2_strip, rFR11
- ballR1_0: [27.1, 14.8, 208.4] -> [28.0, 14.8, 608.6] (moved 400.2), touching FR3_strip, rFR12
- ballR1_1: [27.1, 14.8, 258.4] -> [28.0, 14.8, 658.6] (moved 400.2), touching FR3_strip, rFR13
- ballR1_2: [27.1, 14.8, 308.4] -> [28.0, 14.8, 708.6] (moved 400.2), touching FR3_strip, rFR14
- ballR1_3: [27.1, 14.8, 358.4] -> [28.0, 14.8, 758.6] (moved 400.2), touching FR3_strip, rFR15
- ballR2_0: [27.1, 14.8, 408.4] -> [-113.0, -50.0, -21481.3] (moved 21890.3), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-494.8, -75.0, -95361.1] (moved 95821.0), touching nothing
- ballR2_2: [27.1, 14.8, 508.4] -> [-876.5, -100.0, -222018.9] (moved 222529.2), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-1258.3, -125.0, -401454.7] (moved 402015.2), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-1640.1, -150.0, -633668.4] (moved 634279.1), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-2021.8, -175.0, -918660.2] (moved 919320.9), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-2403.6, -200.0, -1256429.9] (moved 1257140.7), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-2785.4, -225.0, -1646977.7] (moved 1647738.5), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-26.0, 14.8, 408.6] (moved 400.2), touching FL2_strip, rFL8
- ballL0_1: [-27.1, 14.8, 58.4] -> [-26.0, 14.8, 458.6] (moved 400.2), touching FL2_strip, rFL9
- ballL0_2: [-27.1, 14.8, 108.4] -> [-26.0, 14.8, 508.6] (moved 400.2), touching FL2_strip, rFL10
- ballL0_3: [-27.1, 14.8, 158.4] -> [-26.0, 14.8, 558.6] (moved 400.2), touching FL2_strip, rFL11
- ballL1_0: [-27.1, 14.8, 208.4] -> [-26.0, 14.8, 608.6] (moved 400.2), touching FL3_strip, rFL12
- ballL1_1: [-27.1, 14.8, 258.4] -> [-26.0, 14.8, 658.6] (moved 400.2), touching FL3_strip, rFL13
- ballL1_2: [-27.1, 14.8, 308.4] -> [-26.0, 14.8, 708.6] (moved 400.2), touching FL3_strip, rFL14
- ballL1_3: [-27.1, 14.8, 358.4] -> [-26.0, 14.8, 758.6] (moved 400.2), touching FL3_strip, rFL15
- ballL2_0: [-27.1, 14.8, 408.4] -> [-249.8, -50.0, -110.5] (moved 568.4), touching floor
- ballL2_1: [-27.1, 14.8, 458.4] -> [-249.6, -75.0, -110.5] (moved 617.4), touching floor
- ballL2_2: [-27.1, 14.8, 508.4] -> [-249.4, -100.0, -110.5] (moved 667.6), touching floor
- ballL2_3: [-27.1, 14.8, 558.4] -> [-249.2, -125.0, -110.5] (moved 718.6), touching floor
- ballL3_0: [-27.1, 14.8, 608.4] -> [-249.0, -150.0, -110.5] (moved 770.2), touching floor
- ballL3_1: [-27.1, 14.8, 658.4] -> [-248.8, -175.0, -110.5] (moved 822.4), touching floor
- ballL3_2: [-27.1, 14.8, 708.4] -> [-248.6, -200.0, -110.5] (moved 875.1), touching floor
- ballL3_3: [-27.1, 14.8, 758.4] -> [-248.4, -225.0, -110.5] (moved 928.2), touching floor
- spareR0: [150.0, -200.0, -110.5] -> [28.0, 14.8, 358.6] (moved 530.1), touching FR1_strip, rFR7
- spareR1: [150.0, -175.0, -110.5] -> [28.0, 14.8, 308.6] (moved 475.9), touching FR1_strip, rFR6
- spareR2: [150.0, -150.0, -110.5] -> [28.0, 14.8, 258.6] (moved 422.2), touching FR1_strip, rFR5, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [28.0, 14.8, 208.6] (moved 369.1), touching FR1_strip, rFR4, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [28.0, 14.8, 158.6] (moved 316.9), touching FR0_strip, rFR3, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [28.0, 14.8, 108.6] (moved 266.3), touching FR0_strip, rFR2, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [28.0, 14.8, 58.6] (moved 218.3), touching FR0_strip, rFR1, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-4477.3, -25.0, -1613266.2] (moved 1613162.4), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-4477.3, 0.0, -1613266.2] (moved 1613162.4), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-4477.3, 25.0, -1613266.2] (moved 1613162.4), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-26.0, 14.8, 358.6] (moved 530.6), touching FL1_strip, rFL7
- spareL1: [-150.0, -175.0, -110.5] -> [-26.0, 14.8, 308.6] (moved 476.5), touching FL1_strip, rFL6
- spareL2: [-150.0, -150.0, -110.5] -> [-26.0, 14.8, 258.6] (moved 422.8), touching FL1_strip, rFL5, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-26.0, 14.8, 208.6] (moved 369.8), touching FL1_strip, rFL4, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-26.0, 14.8, 158.6] (moved 317.7), touching FL0_strip, rFL3, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-26.0, 14.8, 108.6] (moved 267.3), touching FL0_strip, rFL2, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-26.0, 14.8, 58.6] (moved 219.5), touching FL0_strip, rFL1, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-3474.3, -25.0, -1528396.8] (moved 1528290.0), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-3474.3, 0.0, -1528396.8] (moved 1528290.0), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-3474.3, 25.0, -1528396.8] (moved 1528290.0), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 105, gravity tilted across the lane by +1 x asin(-s / 200) (up to 15.2 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 8, 'L': 8}. Largest drive force 50.4 N (the pendulum has to supply this through its link).

Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | per cycle |
|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 59 | 109 | 159 | 209 | 259 | 309 | 359 | +50.0 |
| ballL0_1 | 58 | 109 | 159 | 209 | 259 | 309 | 359 | 409 | +50.0 |
| ballL0_2 | 108 | 159 | 209 | 259 | 309 | 359 | 409 | 459 | +50.0 |
| ballL0_3 | 158 | 209 | 259 | 309 | 359 | 409 | 459 | 509 | +50.0 |
| ballL1_0 | 208 | 259 | 309 | 359 | 409 | 459 | 509 | 559 | +50.0 |
| ballL1_1 | 258 | 309 | 359 | 409 | 459 | 509 | 559 | 609 | +50.0 |
| ballL1_2 | 308 | 359 | 409 | 459 | 509 | 559 | 609 | 659 | +50.0 |
| ballL1_3 | 358 | 409 | 459 | 509 | 559 | 609 | 659 | 709 | +50.0 |
| ballL2_0 | 408 | 459 | 509 | 559 | 609 | 659 | 709 | 759 | +50.0 |
| ballL2_1 | 458 | 509 | 559 | 609 | 659 | 709 | 759 |  | +50.0 |
| ballL2_2 | 508 | 559 | 609 | 659 | 709 | 759 |  |  | +50.0 |
| ballL2_3 | 558 | 609 | 659 | 709 | 759 |  |  |  | +50.0 |
| ballL3_0 | 608 | 659 | 709 | 759 |  |  |  |  | +50.0 |
| ballL3_1 | 658 | 709 | 759 |  |  |  |  |  | +50.1 |
| ballL3_2 | 708 | 759 |  |  |  |  |  |  | +50.2 |
| ballL3_3 | 758 |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 59 | 109 | 159 | 209 | 259 | 309 | 359 | +50.0 |
| ballR0_1 | 58 | 109 | 159 | 209 | 259 | 309 | 359 | 409 | +50.0 |
| ballR0_2 | 108 | 159 | 209 | 259 | 309 | 359 | 409 | 459 | +50.0 |
| ballR0_3 | 158 | 209 | 259 | 309 | 359 | 409 | 459 | 509 | +50.0 |
| ballR1_0 | 208 | 259 | 309 | 359 | 409 | 459 | 509 | 559 | +50.0 |
| ballR1_1 | 258 | 309 | 359 | 409 | 459 | 509 | 559 | 609 | +50.0 |
| ballR1_2 | 308 | 359 | 409 | 459 | 509 | 559 | 609 | 659 | +50.0 |
| ballR1_3 | 358 | 409 | 459 | 509 | 559 | 609 | 659 | 709 | +50.0 |
| ballR2_0 | 408 | 459 | 509 | 559 | 609 | 659 | 709 | 759 | +50.0 |
| ballR2_1 | 458 | 509 | 559 | 609 | 659 | 709 | 759 |  | +50.0 |
| ballR2_2 | 508 | 559 | 609 | 659 | 709 | 759 |  |  | +50.0 |
| ballR2_3 | 558 | 609 | 659 | 709 | 759 |  |  |  | +50.0 |
| ballR3_0 | 608 | 659 | 709 | 759 |  |  |  |  | +50.0 |
| ballR3_1 | 658 | 709 | 759 |  |  |  |  |  | +50.1 |
| ballR3_2 | 708 | 759 |  |  |  |  |  |  | +50.2 |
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
