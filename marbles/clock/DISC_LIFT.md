# Disc lift (magnet discs on the pendulum): status 2026-12-24

## Alternatives (ranked)

1. **Shelf hand-off (Alex): RECOMMENDED.**
   - Discs alternate sides of the 2020, 40 mm between the inner faces. The 2020 (the shelf's wall ply) strips the ball, a shelf tilted 10° holds it, and the next disc picks it up.
   - Sim: clean at magnet pull F0 2–8 N and phase 16–29°, and with 0.3 g sway in the disc plane.
   - Advance per stroke can be 0.5–1.3 magnet steps.
   - Bench G-code: f94–f97.
2. **Coplanar meshing gears + ramp stripper.**
   - Needs the magnets at r 90 (in the teeth zone), and works only in a 15° phase window.
   - At r 85 every ball is lost. Shelved.
3. **Swing along the rods.**
   - Fails at 0.2 g. Not needed: rotate the rig so the swing is in the disc plane.

## Numbers (disc_drive_calc.py, PARAMS.md "Disc lift")

- **Disc and magnets:** disc Ø238, 8 HDD magnet brackets at r 85 ±6 (radial slots).
- **Stack:** pitch 169.3, so 6 discs for 1 m. Strip point at x 22.2.
- **Coupling:** a GT2 loop between same-side neighbours (80T, 338.5 between centres, about 837 mm of open belt with a clamp). The two sides join at a top cross shaft with a 20T pulley each side.
- **Drive:**
  - The clutch and pinion sit on that shaft. A curved rack fixed to the frame sits r 100–200 from the pivot.
  - Gear for about 0.8 magnet step per stroke. For a rack at r 100 that means pinion PD ≈ 49.
- **Loads:**
  - 2020/wall peak ≈ 0.7·F0 (+ up to 2.5× with a big swing); shelf ≤ 2 N.
  - Energy 0.28 J per ball per metre.

## Not done / open

- **Real magnets:** the force law is a guess. The bench will tell.
- **Feed in at the bottom:** probably a shelf at disc A's lower crossing, fed from the track and tilted toward A. Not simulated.
- **Exit at the top:** the top shelf's ball would roll onto the y+ disc below, whose magnets then hold it at the wall. The exit needs its own design (e.g. no y+ disc behind the top strip point, or a chute out along +x). See the questions.
- **Clutch:** an HF0812 one-way needle bearing (8 mm) or a laser-cut ratchet.

## Update 2026-12-25 (Alex's answers: swing in the disc plane, onboard hopper, frame-fixed exit at the top, ratchet now, rack anywhere)

- **Ratchet test unit:** f98 (`ratchet_test.py`), with all checks OK. Parts:
  - a 24T wheel clamped between M8 nuts;
  - 2 rubber-band pawls on a 608 carrier, with the second pawl half a tooth out, giving 48 stops/rev;
  - a 60T GT2 input stack;
  - an 80T GT2 test stack, to check the laser-cut teeth against your belt.
- **Hopper** (`hopper_mj.py`):
  - A single-layer pocket (cover 20.5 from the face) at disc A's bottom picks up reliably, as long as the pocket's outer wall sits past the track (x 128) so nothing spills.
  - It picks up doubles above F0 ≈ 2–3 N. Through the first shelf, the second ball always falls off, but it lands on the SK8, not back in the hopper.
  - Fix: weaken the magnets (washers), and/or add a return chute under shelf 1. The bench decides.
- **Top exit, with the top disc coaxial with the pivot:**
  - Its track circle is centred on the pivot, so a frame-fixed stripper only slides along that circle (±26 mm at r 85 for ±17.8°) and never moves off it. The exit point stays fixed in the room.
  - Not simulated yet.
- **Drive without a rack:** a GT2 pulley fixed to the frame on the pivot axis (a "sun").
  - A belt from it to the 60T clutch input on the pendulum turns that input by swing × Nsun/60 relative to the pendulum. The ratchet keeps one direction.
  - With 40T→80T from the clutch shaft to the discs, 0.8 magnet step per stroke needs Nsun ≈ 122T (PD 78).
  - The sun and the top disc can share the pivot axis on opposite sides of the 2020.
