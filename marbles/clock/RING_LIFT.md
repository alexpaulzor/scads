# Ring lift (2026-12-18)

Plain soldered 14ga rings hooked through notched strips in the 2020 slots: Alex's design. Two lanes; M (centre)
moves against the two F beams. Every swing cycle lifts one ball per lane one position.

- `ring_lift_geom.py`: numbers, the cycle simulation; writes `ring_lift_params.scad`.
- `ring_lift.scad`: the model, driven by the simulated cycle.
- `ring_lift_render.py`: stills, sheet and GIFs in `views/ring_lift_*`.
- `ring_lift_sketch.py`: `views/ring_lift_sketch.png`.

## How it works

- **A level ring is a cup.** A ball sits in it, 7.1 above the ring, against the strip of the ring's own beam, so
  nothing rubs while it rides.
- **Passing a ring:** a ball (or a ring) coming from below folds a ring up; one coming from above rests on it.
- **Who gives way:** going up, F's rings give way to M's; coming down, M's give way to F's.
- **Hand‑over:** a ball moves 4 sideways between M's cup and F's cup.
- **Simulated:** the whole cycle, every 1.9 mm of M's travel: where each ball settles, how far each ring has to
  fold, and any jam.

## The parts

| Part | Spec |
|---|---|
| Ring | 14ga galvanized, 20 on the wire centreline (about an 18 mm mandrel), soldered closed |
| Strip | 2 × ply3 on edge in the slot, 10 wide: 6.1 in the slot, 3.9 proud of the face |
| Notch (one per ring) | 2.3 wide, from the strip's bottom edge to 8.45 (the ring's back wire centre is 1.2 in front of the face) |
| Corner notches | 2.75 deep at segment ends: an M5 button head (9.5) sits flush with the strip top and holds both segments |
| Segments | 2 ring positions (60), joints half‑way between rings |
| Face plate (ply3 on the face) | 40 wide (side tabs for inside corner brackets), a slot for the strip, a window per ring: 22.8 wide, from 1.0 below the pivot (its bottom edge is the rest stop) to 15.9 above |
| Cassette | glue each plate to its strip segment: undo two screws to lift out a section with its rings |

## Numbers

| | Value |
|---|---|
| Fold limit (the strip inside the ring) | 79.3° |
| Largest fold in the cycle | 63° |
| Gravity lever at the fold limit | 1.9 mm |
| Lane width (face to face) | 30. Works from 28 to 32+; below 26.9 a ball doesn't fit in a cup |
| Pitch 30: stroke window | 38–52 (model: 45). Your drive gives 34 now. |
| Pitch 60: stroke window | 70–92 (tested to 92). Half the load on the column, same energy per cycle. |
| Clearance at both stroke ends | ≥ 5.4 ring to ring, ≥ 5.4 ball to ring |

## Changes to the rig

- **Put M and F in one plane, so their slots line up.** Today M is 10 in front of F.
  - A ball has to be inside the next ring's hole at hand‑over, so the slots can be at most about 4 mm apart front to
    back.
  - Either move F 10 forward or M 10 back.
- **Move each F out 10 (lane 30).** F's centre goes from x ±40 to ±50.
- **Raise the stroke to about 45** (pitch 30) with the link offset; check it on the calculator.

## Not done

- **Exit:** a 30° ceiling over the top ring pushes the ball back over its ring's rim onto a shelf behind. It's drawn
  but not simulated: the simulation just removes the top ball.
- **Entry:** a ramp from the back onto F's ring 0, which is the entry cup. The simulation places the new ball in the
  cup; the roll in from the ramp isn't simulated.
- **Ring meeting ring:** the giving‑way ring is pushed up wire on wire. That's assumed to slide; the real wire
  friction is untested.
- **Slot dimensions:** typical 2020 numbers; nothing measured.

## Test section, rebuilt (2026-12-18): `ring_test.py`

f10 is withdrawn (its notch was too shallow and too narrow; see below). The test section is now one source of
truth: the shapely outlines that go to the laser also build the 3D model (`ring_test.scad`), the simulation and the
collision check.

- Continuous face plate per face (52 x 120): a window per ring (bottom edge = the ring's rest), tab slots, M5
  bracket holes. The plate holds the strips in the slot.
- Strips (2 x ply3 in each slot, 60 segments): body fills the slot, 6-long ring tabs 4.53 proud carry the notch and a
  1.8 bridge; 6-long locating tabs flush with the plate surface.
- Notch derived, not picked: the ring's back wire bows 0.35 forward where it crosses the strip faces, so the notch
  goes to 2.73 past the face (f10: 2.35, which the real-geometry check showed hitting the wire) and 2.91 wide (it
  rises 0.35 at the strip faces as the ring folds; f10's 2.3 stopped the fold at 25 deg).
- Step-through check (`RING_TEST_CHECK.md`): 49 frames, every ring/ball/part pair, exact distances to the extruded
  outlines. No overlaps. Fold limit on the real parts 81.25 deg (window top); largest fold used 62 deg.
- G-code: `gcode/f12_ringtest_293x129_ply3.nc` (16 strips, 4 plates).
- Renders: `views/ring_test_sheet.png`, `views/ring_test_anim_{front,iso,closeup}.gif`.

### Stronger strip (2026-12-18, later): bridge 4.0, long tab, lane 34 -> f13

f12 is withdrawn. The bridge over the notch was 1.8 and the cheeks either side 1.54 (`views/ring_test_strip.png`).
- Bridge 4.0 (ring tab 6.73 proud). The ball in its own cup rests against the tab, so a taller tab pushes it out:
  the cup is now 14.70 out from the face, 8.28 above the ring.
- Tab runs 6 below the ring at full height (the ball never reaches below ring level there) and 9 above it as a
  3.4-proud cheek near the face (the ball never comes within 3.7 of the face). Cheeks now 4.54 and 7.54.
- The long ring tabs leave no room for the locating tabs; the ring tabs locate the strip.
- Lane 34 (each F beam 4 further out than at 30): a passing ball clears the other side's tabs by 2.95 (measured
  over the simulated cycle; at 30 it touched them, at 32 it was 1.05). At 30 with the old tab it was 2.75.
- Step-through check: no overlaps, no hand-over drops (the taller tab holds the ball where the other ring lifts it
  without a roll). Largest fold about 60 deg of 81.25.
- G-code `f13_ringtest_289x134_ply3.nc` (16 strips, 4 plates).

### Corner above the notch (later still) -> f14

f13 is withdrawn. Its square step down above the ring left 1.68 of wood between the notch corner and the step's
inside corner, the support for the bridge's end (Alex caught it). The step was square only to keep wood out of the
ball's way, and its height came from the old cup. Now the step is a slope inside the ball's tangent at its contact
corner, and the lower part is 4.6 proud (the ball in its cup never comes within 5.2 of the face). Thinnest wood
around the notch 4.00 (= the bridge), now a fidelity check (>= 3.0). Cycle: no overlaps; passing ball 2.95 from the
other side's tabs; hand-over drops 0.7 up / 2.7 down (f13 had none, f12 1.3 / 3.3).
G-code `f14_ringtest_288x134_ply3.nc`.

### Centre M5 per plate, pitch 38 (later) -> f17; ring tools f15

- Each plate gets an M5 at its strip joint into a drop-in T-nut in an 11 gap between strip segments. The land
  between ring windows must take the head (9.5) + 1.0 wood each side: pitch >= 6.1 + 15.94 + 11.5 = 33.5.
- The head stands in the lane. A ball rising out of its cup during the up-stroke hand-over passes the head's edge;
  96-step checks, ball to head: pitch 34: 0.10 (2.75 button head) / 0.21 (2.3 head); 36: 0.30 / 0.67; 38: 0.90 /
  1.26. Pitch 38, stroke 57 (B 19) takes an ISO 7380 button head with 0.9 to spare.
- Full check at 38: no overlaps, no hand-over drops, fold limit 74.75 (locating tabs fit again), largest fold ~60.
- `f17_ringtest_166x283_ply3.nc`; f14 and f16 withdrawn.
- Ring tools `ring_tools.py` -> `f15_ringtools_192x79_ply3.nc` (f11 withdrawn): 8 mandrel discs 18.64 on M5
  (= (pi * 20.05 + 2) / pi - 2.05: 2 mm to trim per turn, independent of spring-back), 2 flanges with wire anchor,
  jig top (groove 17.65 / 22.10, solder pocket, pry notches) + core + floor, backplate; mount holes for 2020 (y 0)
  or 2040 (y +-10).
