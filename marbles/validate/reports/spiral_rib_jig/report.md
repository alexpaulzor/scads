# spiral_rib_jig: FAIL

2026-12-21T20:32:32. Parts: 53, joints: 84, cut part files covered: 8.

- Ribs are the real part files (marbles/parts/spiral_rib_jig/rib*.json); post, spokes, rod, M5 heads (socket 8.5 x 5 + washer 10 x 1) and the wire are drawn from HANDOFF stream 3 / spiral_rib_jig.py. 2020 is drawn as a solid 20 x 20 box (no slots, sharp corners).
- Spokes: drawn on the table from 25 to 135 from the axis. HANDOFF says ~15..135, but flat spokes 45 deg apart overlap closer than ~24 (try build(spoke_start=15)).

## Static checks

- ok   pose: 53 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 64 bolt/axle passages checked against real holes and slots
- **FAIL** interference: post_hi x wire_spiral: 0.182 mm^3 overlap near [0.10000000149011612, 13.800000190734863, 97.5]
- **FAIL** interference: spoke0 x wire_spiral: 61.481 mm^3 overlap near [130.0, 0.30000001192092896, 19.0]
- **FAIL** interference: spoke1 x wire_spiral: 65.665 mm^3 overlap near [93.30000305175781, 93.19999694824219, 17.899999618530273]
- **FAIL** interference: spoke2 x wire_spiral: 65.663 mm^3 overlap near [-0.0, 133.6999969482422, 16.700000762939453]
- **FAIL** interference: rib3 x wire_spiral: 0.82 mm^3 overlap near [-0.20000000298023224, 16.799999237060547, 95.0999984741211]
- **FAIL** interference: spoke3 x wire_spiral: 7.525 mm^3 overlap near [-94.69999694824219, 95.9000015258789, 15.399999618530273]
- **FAIL** interference: rib5 x wire_spiral: 5.153 mm^3 overlap near [-7.699999809265137, 9.0, 96.0]
- **FAIL** interference: spoke7 x wire_spiral: 14.345 mm^3 overlap near [90.9000015258789, -90.30000305175781, 19.700000762939453]
- **FAIL** interference: 53 parts, 8 clashing pairs (> 0.05 mm^3)



![views](views.png)
![clashes](clashes.png)
