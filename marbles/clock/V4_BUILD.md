# Entry v4 (A-up): build notes (2026-12-16)

Model: `rig_bottom.scad` with `ENTRY = "v4"`.
- Cut parts: `python3 marbles/clock/rig_bottom_parts.py --entry v4` → `gcode/rig_bottom_v4_*_ply3.gcode`, plus the second
  keeper layer in `rig_bottom_v4_layer2_*`.
- Checks: `python3 marbles/clock/rig_bottom_v4_check.py` (119 geometry checks, plus the ball margins).

## What it's checked against

Every combination of:
- one or two keeper layers;
- the entry at either end of its F-slot travel;
- yaw ±2° (side plates bolted unevenly), pitch ±1°, roll ±1.15° (sides set 2 mm apart in height);
- stroke 34 ± 2 and link tilt ±18.

Results:
- **Geometry:** no overlaps, and at least 1 mm from the KP08 and from the shaft, SK8 and link.
- **The ball at the hole:** it never has to climb (worst margin 1.02) and can't be pinched by the hole's top edge
  (worst 1.60). This also holds with the floor slope anywhere from 8° to 12°.
- **Sideways:** M may wander ±0.7 (worst case) to ±1.6 in x.

## Parts

**Ply3** (main G-code file)
- 2 side plates (the same part; flip one).
- 1 back wall (notched under the KP08 and the shaft).
- 1 floor (60 × 19.6).
- 1 centre keeper section. Its entry holes are 23.2 wide and 2.5 taller, and its KP08 holes are 30 higher.

**Ply3, second layer** (`layer2` file, only when you go double): the centre keeper's outer layer.

**Beams**
- 2 × 2020×50 posts.
- 1 × 1515×100 crossbeam.

**Hardware**
- **Side plates:** M5 × 2 into F (in the slots) and M5 × 2 into the post, per side.
- **Back wall:** M5 × 4 into the posts' back faces.
- **Crossbeam:** M3 × 2 into its end threads, through the side plates.
- **Floor:** M3 × 2 into the crossbeam's top slot (x ±20).
- **Lane guides:** M3 × 16 × 2, up through the floor slots, with a nut on top; about 10 stands above the floor.
- **Post tops:** your 2020 corner brackets.

**On M**
- Move the KP08 up 30 on M's slot. Its lower bolt is now 35 above M's bottom.
- Slide the SK8 30 up the link, then recalibrate the link length.

## Setup (in this order)

1. **Gap to M's keeper**
   - With a single keeper, the F bolts go at the front end of the slots. With a double keeper, slide 2.63 back.
   - Put a 1 mm shim at the top and at the bottom of each post's front face, against M's keeper. This sets the gap and
     keeps the entry square; bolts set unevenly in the slots can tip it up to 6.7°.
2. **Floor slope:** roll the crossbeam to about 10°, then tighten its end screws (anywhere 8–12° is checked).
3. **Height** (F's vertical slots): hold M at its lowest and rest a ball on the floor against the keeper, in each lane.
   The gap above the ball, to the top of the keeper's entry hole, should equal the gap below it, to the bottom: about
   3.3 each. A 3 mm drill bit should slip into both. Set both sides the same.
4. **Lane guides:** put one screw on each side, one near the front of its slot and the other near the back. They must
   be staggered: a ball sitting on two screw tops then has only two contacts and rolls off.
5. **Drops:** aim them into the lanes. A ball that lands in the middle gets shaken into a lane by the swing.
