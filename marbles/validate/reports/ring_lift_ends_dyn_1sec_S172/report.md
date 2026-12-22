# ring_lift_ends_dyn_1sec_S172: FAIL

2026-12-22T01:45:55. Parts: 137, joints: 175, cut part files covered: 17.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.
- DYNAMIC end to end: 1 section, f68 entry + f69 exit, and M extension plies/rings (not cut yet: wall_test.wall_plies outlines) so every F ring but the top has an M ring 25 over it.

## Static checks

- ok   pose: 137 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 198 bolt/axle passages checked against real holes and slots
- ok   interference: 137 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 16
  - **ballR0_3 x rextR75**: 2.28 mm deep at t 0.634 s near [25.6, 20.7, 253.0]
  - **rMx_entR1 x rentR75**: 2.02 mm deep at t 0.629 s near [29.8, 9.3, -32.3]
  - **rMx_entL1 x rentL75**: 2.02 mm deep at t 0.629 s near [-24.2, 9.3, -32.3]
  - **ballR0_3 x rextR25**: 2.01 mm deep at t 0.62 s near [30.7, 20.2, 202.1]
  - **rMx_extL0 x rextL25**: 1.78 mm deep at t 0.624 s near [-35.4, 16.3, 200.3]
  - **rMx_entR0 x rentR25**: 1.74 mm deep at t 0.628 s near [22.5, 10.3, -83.7]
  - **rMx_entL0 x rentL25**: 1.74 mm deep at t 0.628 s near [-31.5, 10.3, -83.7]
  - **rFL2 x rML1**: 1.16 mm deep at t 0.698 s near [-34.6, 17.1, 99.7]
  - **rFR1 x rMR0**: 1.09 mm deep at t 0.698 s near [34.5, 17.2, 50.4]
  - **rMx_entR1 x rentR25**: 1.06 mm deep at t 0.614 s near [27.0, 7.1, -81.0]
  - **rMx_entL1 x rentL25**: 1.06 mm deep at t 0.614 s near [-27.0, 7.1, -81.0]
  - **rFL0 x rMx_entL1**: 1.06 mm deep at t 0.696 s near [-35.5, 15.8, 0.4]
  - **rFL1 x rML0**: 1.06 mm deep at t 0.698 s near [-34.5, 17.2, 50.3]
  - **rFR0 x rMx_entR1**: 1.03 mm deep at t 0.696 s near [35.5, 15.8, 0.4]
  - **rMx_entR0 x rentR75**: 0.85 mm deep at t 0.711 s near [32.3, 14.3, -38.1]
  - **rMx_entL0 x rentL75**: 0.85 mm deep at t 0.711 s near [-21.7, 14.3, -38.1]
- ballR0_0: [27.1, 14.8, 8.4] -> [34.8, 13.4, 60.4] (moved 52.5), touching FR0_strip, F_R, rFR1
- ballR0_1: [27.1, 14.8, 58.4] -> [-35514.6, 275.0, -2388995.1] (moved 2389317.9), touching nothing, TUNNEL RISK
- ballR0_2: [27.1, 14.8, 108.4] -> [34.6, 14.3, 160.4] (moved 52.5), touching FR0_strip, F_R, rFR3
- ballR0_3: [27.1, 14.8, 158.4] -> [-44758.4, -82.2, -3423859.1] (moved 3424310.4), touching nothing, TUNNEL RISK
- ballL0_0: [-27.1, 14.8, 8.4] -> [-19.5, 14.3, 160.4] (moved 152.1), touching FL0_strip, M, rFL3
- ballL0_1: [-27.1, 14.8, 58.4] -> [-16861.2, -4849.5, -2330129.0] (moved 2330253.3), touching nothing, TUNNEL RISK
- ballL0_2: [-27.1, 14.8, 108.4] -> [-41166.7, 225.0, -3473511.2] (moved 3473863.3), touching nothing, TUNNEL RISK
- ballL0_3: [-27.1, 14.8, 158.4] -> [-14356.0, 250.0, -3399314.2] (moved 3399502.8), touching nothing, TUNNEL RISK
- spareR0: [200.0, -300.0, -185.5] -> [22916.7, 4948.1, -3067249.2] (moved 3067152.3), touching nothing, TUNNEL RISK
- spareR1: [200.0, -275.0, -185.5] -> [29.8, 13.2, -91.7] (moved 347.6), touching entR_slo, rentR25
- spareR2: [200.0, -250.0, -185.5] -> [27.0, -26.4, -76.1] (moved 303.1), touching nothing
- spareR3: [200.0, -225.0, -185.5] -> [-9815.0, -4346.1, -2993784.9] (moved 2993619.1), touching nothing, TUNNEL RISK
- spareR4: [200.0, -200.0, -185.5] -> [-6327.9, -1832.7, -587513.1] (moved 587366.2), touching nothing, TUNNEL RISK
- spareR5: [200.0, -175.0, -185.5] -> [1457.3, -4107.9, -2016272.2] (moved 2016090.9), touching nothing, TUNNEL RISK
- spareR6: [200.0, -150.0, -185.5] -> [2172.4, -3898.2, -1589971.0] (moved 1589791.2), touching nothing, TUNNEL RISK
- spareR7: [200.0, -125.0, -185.5] -> [-301.5, -2957.4, -1206564.2] (moved 1206382.1), touching nothing, TUNNEL RISK
- spareR8: [200.0, -100.0, -185.5] -> [-785.2, -2457.6, -879478.8] (moved 879297.0), touching nothing, TUNNEL RISK
- spareR9: [200.0, -75.0, -185.5] -> [-5873.9, -1443.0, -364563.0] (moved 364430.7), touching nothing, TUNNEL RISK
- spareR10: [200.0, -50.0, -185.5] -> [1215.5, -1037.2, -92362.4] (moved 92187.9), touching nothing, TUNNEL RISK
- spareR11: [200.0, -25.0, -185.5] -> [235.1, -1332.4, -211400.6] (moved 211219.2), touching nothing, TUNNEL RISK
- spareR12: [200.0, 0.0, -185.5] -> [54.2, -72.8, -145.4] (moved 167.8), touching nothing, TUNNEL RISK
- spareR13: [200.0, 25.0, -185.5] -> [1482.0, -706.5, -22517.0] (moved 22380.3), touching nothing, TUNNEL RISK
- spareL0: [-200.0, -300.0, -185.5] -> [22196.2, 4115.8, -3063248.7] (moved 3063148.3), touching nothing, TUNNEL RISK
- spareL1: [-200.0, -275.0, -185.5] -> [-8049.7, 428.0, -2995366.8] (moved 2995191.8), touching nothing, TUNNEL RISK
- spareL2: [-200.0, -250.0, -185.5] -> [-9045.4, -2850.6, -2462680.6] (moved 2462512.4), touching nothing, TUNNEL RISK
- spareL3: [-200.0, -225.0, -185.5] -> [-8153.6, -4699.9, -2989327.4] (moved 2989155.9), touching nothing, TUNNEL RISK
- spareL4: [-200.0, -200.0, -185.5] -> [-10112.4, -4070.1, -1978799.5] (moved 1978642.7), touching nothing, TUNNEL RISK
- spareL5: [-200.0, -175.0, -185.5] -> [-3351.3, -2637.7, -1573827.6] (moved 1573647.2), touching nothing, TUNNEL RISK
- spareL6: [-200.0, -150.0, -185.5] -> [-9646.4, -3419.6, -1975001.9] (moved 1974841.7), touching nothing, TUNNEL RISK
- spareL7: [-200.0, -125.0, -185.5] -> [-7123.0, -1263.9, -1184014.1] (moved 1183849.4), touching nothing, TUNNEL RISK
- spareL8: [-200.0, -100.0, -185.5] -> [-9275.9, -2991.9, -1548324.2] (moved 1548168.1), touching nothing, TUNNEL RISK
- spareL9: [-200.0, -75.0, -185.5] -> [-6670.7, -2613.4, -859657.6] (moved 859500.2), touching nothing, TUNNEL RISK
- spareL10: [-200.0, -50.0, -185.5] -> [-2938.2, -2985.7, -597724.8] (moved 597552.8), touching nothing, TUNNEL RISK
- spareL11: [-200.0, -25.0, -185.5] -> [-10323.8, 549.1, -309600.2] (moved 309580.8), touching nothing, TUNNEL RISK
- spareL12: [-200.0, 0.0, -185.5] -> [-6747.0, -1821.7, -580472.1] (moved 580326.4), touching nothing, TUNNEL RISK
- spareL13: [-200.0, 25.0, -185.5] -> [-24.3, 14.2, -66.0] (moved 212.8), touching Mx_entL_strip, entL_shi, TUNNEL RISK

## End to end (MuJoCo, contact only)

12 cycles of 2.34 s, stroke 172, tilt +1 x asin(-s / 200) (up to 25.5 deg); 1 section + entry + exit + M extensions. Fed onto the ramps {'R': 14, 'L': 14}; delivered over M's top {'R': 0, 'L': 3}; largest drive force 1843.6 N.

Fell (dropped > 30 below their highest, inside the lift): [('ballL0_0', np.float64(213.1), 178.6, 0.85), ('ballR0_3', np.float64(841.0), 805.3, 1.08), ('spareR0', np.float64(-73.3), -106.0, 1.6), ('ballR0_0', np.float64(151.1), 120.7, 1.61), ('spareL0', np.float64(-73.3), -108.3, 1.61), ('ballR0_2', np.float64(262.9), 231.9, 1.63), ('ballR0_1', np.float64(244.9), 212.1, 1.65), ('ballL0_1', np.float64(236.9), 206.7, 2.01), ('spareL1', np.float64(-72.6), -107.3, 2.28), ('spareL2', np.float64(-73.3), -110.4, 4.64), ('spareL4', np.float64(-72.6), -110.1, 6.96), ('spareL5', np.float64(-72.4), -108.8, 9.3), ('spareL7', np.float64(-73.3), -105.5, 11.63), ('spareL9', np.float64(-73.3), -110.2, 13.98), ('spareL10', np.float64(-73.3), -104.9, 16.31), ('spareL11', np.float64(-68.2), -98.8, 18.64), ('spareL13', np.float64(-23.9), -54.8, 22.92)]

Height of each ball at each bottom of the stroke (mm):

| ball | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 | c9 | c10 | c11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ballL0_0 | 8 | 160 | 110 | 110 | 110 | 110 | 110 | 110 | 110 | 110 | 160 | 160 |
| ballL0_1 | 58 | 181 | 179 |  |  |  |  |  |  |  |  |  |
| ballL0_2 | 108 |  |  |  |  |  |  |  |  |  |  |  |
| ballL0_3 | 158 |  |  |  |  |  |  |  |  |  |  |  |
| ballR0_0 | 8 | 110 | 60 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 60 | 60 |
| ballR0_1 | 58 | 161 | 166 |  |  |  |  |  |  |  |  |  |
| ballR0_2 | 108 | 172 | 160 | 160 | 111 | 111 | 111 | 111 | 111 | 111 | 160 | 160 |
| ballR0_3 | 158 |  |  |  |  |  |  |  |  |  |  |  |
| spareL10 |  |  |  |  |  | -72 | -76 |  |  |  |  |  |
| spareL11 |  |  |  |  |  |  | -72 | -76 | -128 |  |  |  |
| spareL12 |  |  |  |  |  |  |  | -71 |  |  |  |  |
| spareL13 |  |  |  |  |  |  |  |  | -76 | -67 | -66 | -66 |
| spareL2 |  | -74 | -144 |  |  |  |  |  |  |  |  |  |
| spareL3 |  | -82 |  |  |  |  |  |  |  |  |  |  |
| spareL4 |  |  | -76 |  |  |  |  |  |  |  |  |  |
| spareL5 |  |  | -72 | -75 |  |  |  |  |  |  |  |  |
| spareL6 |  |  |  | -73 |  |  |  |  |  |  |  |  |
| spareL7 |  |  |  |  | -75 |  |  |  |  |  |  |  |
| spareL8 |  |  |  |  | -72 |  |  |  |  |  |  |  |
| spareL9 |  |  |  |  |  | -76 | -147 |  |  |  |  |  |
| spareR1 |  | -92 | -90 | -92 | -91 | -90 | -92 | -91 | -92 | -92 | -91 | -91 |
| spareR10 |  |  |  |  |  |  |  |  |  | -75 |  |  |
| spareR12 |  |  |  |  |  |  |  |  |  |  | -74 | -74 |
| spareR2 |  | -75 | -76 | -78 | -77 | -79 | -79 | -75 | -75 | -79 | -79 | -78 |
| spareR3 |  | -75 |  |  |  |  |  |  |  |  |  |  |
| spareR4 |  |  | -72 | -74 | -73 | -75 | -75 | -71 |  |  |  |  |
| spareR7 |  |  |  |  |  | -138 |  |  |  |  |  |  |
| spareR8 |  |  |  |  |  |  | -128 |  |  |  |  |  |
| spareR9 |  |  |  |  |  |  |  |  | -71 |  |  |  |

![views](views.png)
