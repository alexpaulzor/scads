# ring_lift_ends: PASS

2026-12-21T20:56:52. Parts: 230, joints: 381, cut part files covered: 17.

- Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the 2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).
- Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the lane is the mirror image of the right one, and a ply turned over is that mirror image.
- Entry (f68) and exit (f69) pieces from marbles/parts/ends (committed with f68/f69, a43e43c). The entry piece sits 100 below section 1 and the exit piece on top of section 4, as lift_ends_parts.py's stack says; the left lane's parts are turned over.

## Static checks

- ok   pose: 230 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 480 bolt/axle passages checked against real holes and slots
- ok   interference: 230 parts, 0 clashing pairs (> 0.05 mm^3)



![views](views.png)
