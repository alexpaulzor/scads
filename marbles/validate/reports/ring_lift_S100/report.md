# ring_lift_S100: FAIL

2026-12-22T00:15:09. Parts: 186, joints: 297, cut part files covered: 7.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.

## Static checks

- ok   pose: 186 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 392 bolt/axle passages checked against real holes and slots
- ok   interference: 186 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 0
- ballR0_0: [27.1, 14.8, 8.4] -> [26.5, 14.8, 408.5] (moved 400.1), touching FR2_strip, rFR8
- ballR0_1: [27.1, 14.8, 58.4] -> [26.7, 14.8, 458.5] (moved 400.1), touching FR2_strip, rFR9
- ballR0_2: [27.1, 14.8, 108.4] -> [26.6, 14.8, 508.5] (moved 400.1), touching FR2_strip, rFR10
- ballR0_3: [27.1, 14.8, 158.4] -> [26.8, 14.8, 558.5] (moved 400.1), touching FR2_strip, rFR11
- ballR1_0: [27.1, 14.8, 208.4] -> [26.4, 14.8, 608.6] (moved 400.1), touching FR3_strip, rFR12
- ballR1_1: [27.1, 14.8, 258.4] -> [26.7, 14.8, 658.5] (moved 400.1), touching FR3_strip, rFR13
- ballR1_2: [27.1, 14.8, 308.4] -> [26.7, 14.8, 708.5] (moved 400.1), touching FR3_strip, rFR14
- ballR1_3: [27.1, 14.8, 358.4] -> [26.8, 14.8, 758.5] (moved 400.1), touching FR3_strip, rFR15
- ballR2_0: [27.1, 14.8, 408.4] -> [-103.8, -50.0, -21397.7] (moved 21806.7), touching nothing
- ballR2_1: [27.1, 14.8, 458.4] -> [-476.4, -75.0, -95260.3] (moved 95720.1), touching nothing
- ballR2_2: [27.1, 14.8, 508.4] -> [-848.9, -100.0, -221980.4] (moved 222490.6), touching nothing, TUNNEL RISK
- ballR2_3: [27.1, 14.8, 558.4] -> [-1221.4, -125.0, -401558.1] (moved 402118.5), touching nothing, TUNNEL RISK
- ballR3_0: [27.1, 14.8, 608.4] -> [-1593.9, -150.0, -633993.3] (moved 634603.9), touching nothing, TUNNEL RISK
- ballR3_1: [27.1, 14.8, 658.4] -> [-1966.4, -175.0, -919286.2] (moved 919946.8), touching nothing, TUNNEL RISK
- ballR3_2: [27.1, 14.8, 708.4] -> [-2339.0, -200.0, -1257436.5] (moved 1258147.2), touching nothing, TUNNEL RISK
- ballR3_3: [27.1, 14.8, 758.4] -> [-2711.5, -225.0, -1648444.5] (moved 1649205.2), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-27.6, 14.8, 408.6] (moved 400.1), touching FL2_strip, rFL8
- ballL0_1: [-27.1, 14.8, 58.4] -> [-27.3, 14.8, 458.5] (moved 400.1), touching FL2_strip, rFL9
- ballL0_2: [-27.1, 14.8, 108.4] -> [-27.4, 14.8, 508.5] (moved 400.1), touching FL2_strip, rFL10
- ballL0_3: [-27.1, 14.8, 158.4] -> [-27.3, 14.8, 558.5] (moved 400.1), touching FL2_strip, rFL11
- ballL1_0: [-27.1, 14.8, 208.4] -> [-27.6, 14.8, 608.6] (moved 400.1), touching FL3_strip, rFL12
- ballL1_1: [-27.1, 14.8, 258.4] -> [-27.2, 14.8, 658.5] (moved 400.1), touching FL3_strip, rFL13
- ballL1_2: [-27.1, 14.8, 308.4] -> [-27.3, 14.8, 708.5] (moved 400.1), touching FL3_strip, rFL14
- ballL1_3: [-27.1, 14.8, 358.4] -> [-27.4, 14.8, 758.5] (moved 400.1), touching FL3_strip, rFL15
- ballL2_0: [-27.1, 14.8, 408.4] -> [-249.8, -50.0, -110.5] (moved 568.4), touching floor
- ballL2_1: [-27.1, 14.8, 458.4] -> [-249.6, -75.0, -110.5] (moved 617.5), touching floor
- ballL2_2: [-27.1, 14.8, 508.4] -> [-249.4, -100.0, -110.5] (moved 667.6), touching floor
- ballL2_3: [-27.1, 14.8, 558.4] -> [-249.2, -125.0, -110.5] (moved 718.6), touching floor
- ballL3_0: [-27.1, 14.8, 608.4] -> [-249.0, -150.0, -110.5] (moved 770.2), touching floor
- ballL3_1: [-27.1, 14.8, 658.4] -> [-248.8, -175.0, -110.5] (moved 822.5), touching floor
- ballL3_2: [-27.1, 14.8, 708.4] -> [-248.6, -200.0, -110.5] (moved 875.1), touching floor
- ballL3_3: [-27.1, 14.8, 758.4] -> [-248.5, -225.0, -110.5] (moved 928.2), touching floor
- spareR0: [150.0, -200.0, -110.5] -> [26.6, 14.8, 358.5] (moved 530.4), touching FR1_strip, rFR7
- spareR1: [150.0, -175.0, -110.5] -> [26.7, 14.8, 308.5] (moved 476.2), touching FR1_strip, rFR6
- spareR2: [150.0, -150.0, -110.5] -> [26.6, 14.8, 258.5] (moved 422.5), touching FR1_strip, rFR5, TUNNEL RISK
- spareR3: [150.0, -125.0, -110.5] -> [26.4, 14.8, 208.6] (moved 369.6), touching FR1_strip, rFR4, TUNNEL RISK
- spareR4: [150.0, -100.0, -110.5] -> [26.7, 14.8, 158.5] (moved 317.4), touching FR0_strip, rFR3, TUNNEL RISK
- spareR5: [150.0, -75.0, -110.5] -> [26.7, 14.8, 108.5] (moved 266.9), touching FR0_strip, rFR2, TUNNEL RISK
- spareR6: [150.0, -50.0, -110.5] -> [26.7, 14.8, 58.5] (moved 219.0), touching FR0_strip, rFR1, TUNNEL RISK
- spareR7: [150.0, -25.0, -110.5] -> [-4334.0, -25.0, -1613750.8] (moved 1613646.6), touching nothing, TUNNEL RISK
- spareR8: [150.0, 0.0, -110.5] -> [-4334.0, -0.0, -1613750.8] (moved 1613646.6), touching nothing, TUNNEL RISK
- spareR9: [150.0, 25.0, -110.5] -> [-4334.0, 25.0, -1613750.8] (moved 1613646.6), touching nothing, TUNNEL RISK
- spareL0: [-150.0, -200.0, -110.5] -> [-27.4, 14.8, 358.5] (moved 530.2), touching FL1_strip, rFL7
- spareL1: [-150.0, -175.0, -110.5] -> [-27.3, 14.8, 308.5] (moved 476.1), touching FL1_strip, rFL6
- spareL2: [-150.0, -150.0, -110.5] -> [-27.6, 14.8, 258.6] (moved 422.3), touching FL1_strip, rFL5, TUNNEL RISK
- spareL3: [-150.0, -125.0, -110.5] -> [-27.6, 14.8, 208.5] (moved 369.2), touching FL1_strip, rFL4, TUNNEL RISK
- spareL4: [-150.0, -100.0, -110.5] -> [-27.3, 14.8, 158.5] (moved 317.1), touching FL0_strip, rFL3, TUNNEL RISK
- spareL5: [-150.0, -75.0, -110.5] -> [-27.3, 14.8, 108.5] (moved 266.6), touching FL0_strip, rFL2, TUNNEL RISK
- spareL6: [-150.0, -50.0, -110.5] -> [-27.3, 14.8, 58.5] (moved 218.7), touching FL0_strip, rFL1, TUNNEL RISK
- spareL7: [-150.0, -25.0, -110.5] -> [-2830.3, -25.0, -1522255.8] (moved 1522147.6), touching nothing, TUNNEL RISK
- spareL8: [-150.0, 0.0, -110.5] -> [-2830.3, 0.0, -1522255.8] (moved 1522147.6), touching nothing, TUNNEL RISK
- spareL9: [-150.0, 25.0, -110.5] -> [-2830.3, 25.0, -1522255.8] (moved 1522147.6), touching nothing, TUNNEL RISK

## Balls up the lift (MuJoCo, contact only)

8 cycles of 2.34 s, stroke 100, gravity tilted across the lane by +1 x asin(-s / 199) (up to 14.6 deg), pitch 50, 4 sections (750 to the top F ring). Fed {'R': 7, 'L': 7}; delivered past the top {'R': 8, 'L': 8}. Largest drive force 50.4 N (the pendulum has to supply this through its link).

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
| ballL3_1 | 658 | 709 | 759 |  |  |  |  |  | +50.0 |
| ballL3_2 | 708 | 759 |  |  |  |  |  |  | +50.1 |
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
| ballR3_1 | 658 | 709 | 759 |  |  |  |  |  | +50.0 |
| ballR3_2 | 708 | 759 |  |  |  |  |  |  | +50.1 |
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
