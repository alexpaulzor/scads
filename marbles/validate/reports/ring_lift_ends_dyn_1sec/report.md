# ring_lift_ends_dyn_1sec: PASS

2026-12-22T00:52:06. Parts: 141, joints: 183, cut part files covered: 17.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.
- DYNAMIC end to end: 1 section, f68 entry + f69 exit, and M extension plies/rings (not cut yet: wall_test.wall_plies outlines) so every F ring but the top has an M ring 25 over it.

## Static checks

- ok   pose: 141 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 198 bolt/axle passages checked against real holes and slots
- ok   interference: 141 parts, 0 clashing pairs (> 0.05 mm^3)



![views](views.png)
