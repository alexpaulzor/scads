# Pendulum lift: assembly and adjustment, in dependency order (2026-12-16)

Each step fixes something that the later steps measure from. If you change a step, redo every step that depends on
it: see the table at the end.

**Where the numbers come from**
- The linkage numbers are from `lift_calibration.html`. Put your real geometry in it first. For v4, raise "Pin above
  the shelf axles" by 30, because the KP08 moved up.
- The entry numbers are from `rig_bottom_v4_check.py`.
- The parts are listed in `PENDULUM_PARTS.md`.

**Names**
- F: the two side 2020s (x ±40), fixed to the rig.
- M: the centre spine, which slides ±17.
- Layer A goes against the beam; layer B goes outside it.

---

## Phase 0: bench prep (depends on nothing)

**0.1 Salvage, sort and label.**
- Knife the two damaged 10h pieces (one double sieve, one double keeper) back to 8 positions, cutting at the 60 mm
  line from the damaged end (see the salvage rule in `PENDULUM_PARTS.md`).
- Pencil each piece's strip, layer and position range on its back, e.g. "F sieve L, B 14–17". Follow the reuse plan
  in `PENDULUM_PARTS.md`, so each piece has one place it goes.

**0.2 Dry-fit the slide fit.** Push a doubled offcut (2 × ply3) into a 2020 T-slot along its length.
- It should slide with a light push.
- If it sticks anywhere, that bar's slot is narrow there. Use a different bar for F, or mark the spot.
- Don't sand the sieve edges thin: the edge is what carries the ball.

## Phase 1: linkage on the bench (lift_calibration steps 1–3)

**1.1 Bars the same length** (calibration step 1).
- Use two loose rods through all four top SK8s and all four bottom SK8s. Tighten with the rods dropping free.
- Everything after this assumes the four-bar is a true parallelogram.

**1.2 Top axles** (calibration step 2).
- Set the spread from the calculator.
- Level each axle, at the same height and centred.
- This sets the tilt, the period and the rest lean.

**1.3 Shelf axles** (calibration step 3).
- Set them symmetric about where F tees off, at the calculator spacing.
- This sets whether the rig hangs centred.

## Phase 2: the column, built on F and M before hanging

The sieves interlock: M's double sieve rides in F's T-slots, and F's sieves ride in M's. So M must go in from the end
with every strip already on.

**2.1 F straight and parallel.**
- Join the two F 2020s at the bottom with the entry's side plates (loosely), and at the top.
- Check that F is parallel along its whole length: tape across the inside faces at the top, middle and bottom, the
  same everywhere, ±0.2.
- This sets how deep each sieve edge sits in the other beam's slot.

**2.2 F sieves, layer A, then layer B** (on F's −y faces).
- Start with layer A. Bolt it finger tight.
- Hole pitch across the joints: put a ball (or a 21 mm dowel) in the last hole of one section and the first hole of
  the next. Push the sections together until both balls sit centred, then snug.
- Lay layer B over it. Each layer-B piece crosses a layer-A joint.
  - Put a ball through both layers at a couple of holes in each piece, then bolt through both layers.
  - The layer that spans the joint now holds the pitch. That's the point of the stagger.
- Tighten all of it.

**2.3 F keeper, A then B**, across both F's +y faces. Same method as 2.2. The ball holes here are views, so use the
bolt holes to line it up.

**2.4 M strips.**
- M keeper on M's −y face: CK at the bottom, then the plain sections from 110 up.
- M double sieve on M's +y face, with the interface at the top.
- Both use the same A-then-B and ball-pitch method as 2.2.
- **Leave M's KP08 off for now.**

**2.5 Slide M in.** Feed M in from the bottom end, sieve edges into the slots.
- Run M through its whole ±17 by hand, plus 5 more each way.
- It must drop under its own weight everywhere.
- If it drags, find where first (pencil marks). The cause is F not parallel there (back to 2.1), or a bolt head
  standing proud in a slot. Don't fight it with force.

**2.6 Pitch check, A against B.**
- With M at centre, drop balls down each lane by hand. Every hop must look the same.
- A hole that hesitates means that section's layers are offset. Loosen that piece, put a ball through it and
  retighten.

## Phase 3: entry hardware, roughly fitted (before hanging, because it changes the rig's weight)

**3.1 Bolt the entry on, unadjusted** (`V4_BUILD.md` parts):
- posts to the side plates;
- side plates on F's slots, mid-slot;
- crossbeam, floor and back wall.

It must be on before 4.2: its weight moves the rig's centre of mass and so the rest lean. The positions are set later.

**3.2 Raise the drive.**
- M's KP08 goes 30 up M's slot. Its lower bolt is 35 above M's bottom; the T-nut stays flush with M's bottom edge by
  slot reference, now +30.
- Slide the SK8 30 up the link.

## Phase 4: hang and settle (calibration steps 4–6)

**4.1 Hang the rig on the bars** with the static link still disconnected.

**4.2 F plumb at rest with a typical ball load** (calibration step 4).
- Slide the rig along the shelf beam until F is plumb.
- Empty it and look again. A big change means the top spread is too near the tipping point: back to 1.2.

**4.3 M guide** (calibration step 5).
- Free the guide rod's SK8s and run M top to bottom so the rod finds its line, then tighten.
- M must still drop its whole travel under its own weight. 2.5 made the sieves free; this makes the guide agree with
  them.

**4.4 Swing ends and stops** (calibration step 6).
- Clamp stop blocks at the real swing ends.
- Every step from here on is done with the rig held against a stop.

## Phase 5: drive (calibration steps 7–8)

**5.1 Link top pivot sideways offset e** (calibration step 7).
- Plumb line from the pivot, at the offset the calculator gives.
- This sets the stroke. Target 34 = pitch 30 + 2 × 2 margin.

**5.2 Link length at the M-lowest stop** (calibration step 8).
- M's hole should sit 2 below the F hole the ball leaves; a 2 mm bit fits between the bottom edges.
- At the other stop, the same 2 above.
- Unequal: change the length by half the difference.
- Both short: more offset (5.1), then repeat 5.2.
- From here on, M's lowest position is fixed. The entry is set to it next.

## Phase 6: entry setup (`V4_BUILD.md` setup, in this order)

**6.1 Gap to M's keeper.**
- F bolts in the side-plate slots: at the front end for one keeper layer; slid 2.63 back for two.
- 1 mm shim at the top and bottom of each post's front face against M's keeper (gap 0.9–1). This also squares the
  entry: bolts at opposite slot ends can tip it 6.7°.
- Tighten, then pull the shims and run M: there must be no rub anywhere in the stroke.

**6.2 Floor slope.** Roll the crossbeam to 10° (8–12° all checked) and tighten its end screws. This comes before 6.3
because rolling moves the floor's front edge up or down.

**6.3 Height.**
- Rig at the M-lowest stop. A ball on the floor against the keeper, in each lane.
- Using F's vertical slots, set the gap above the ball (to the top of the keeper's entry hole) equal to the gap below
  it (to the bottom of the hole): about 3.3 each. A 3 mm bit slips into both.
- Both sides the same.
- It depends on 5.2 (where M's lowest is) and 6.2 (the floor's front edge).

**6.4 Lane guides.** One M3 per side in its floor slot, one near the front and the other near the back (staggered),
about 10 standing above the floor.

**6.5 Run the entry.**
- Swing slowly by hand with one ball per lane, then two, then a ball dropped in the middle.
- Each must reach a lane and go up into M's hole at the M-lowest end.

## Phase 7: top exit and feeds (last: they meet holes that everything above has placed)

**7.1 Exit track at the interface flange (position 30).** With the rig at the stop where balls leave, bolt the track
to the flange pattern so a ball rolls straight out.

**7.2 Drops into the entry** (and any hopper: calibration step 9). Aim them into the lanes at the stop where loading
happens.

## Phase 8: run-in

**8.1** Hand-cycle with one ball per lane all the way up, then a quarter load, then a full load.

**8.2** Watch each hop at both ends. If a hop hesitates:
- at the same hole every time: its pitch (2.6);
- at every hole at one end only: margin (5.2);
- everywhere: stroke (5.1) or swing (4.4).

**8.3** After an hour of running, retighten every bolt. Ply beds in, and the doubled strips are what keep the pitch.

---

## If you change one thing

| You changed | Redo | Because |
|---|---|---|
| Bar SK8 spacing (1.1) | 1.2 → end | Period, swing ends and stroke all scale with it |
| Top axle spread (1.2) | 4.2 → end | Rest lean, M's travel and the tilt at the ends change |
| Shelf axle spacing (1.3) | 4.2 → end | The rig hangs differently |
| A column strip (re-bolted, recut, layer added) | 2.5, 2.6; with a keeper layer added or removed, also 6.1 → 6.5 | Slide fit and pitch; a second keeper layer moves the keeper face 2.63 |
| F re-squared (2.1) | 2.5, 4.3 | Sieve depth in the slots, then the guide line |
| Ball load or anything bolted to the rig | 4.2, then check 5.2 | Centre of mass, so the rest lean and both ends move |
| How far it swings / the stops (4.4) | 5.1 → end | Stroke follows the swing |
| Link offset e (5.1) | 5.2 → end | Stroke changes, so both margins change |
| Link length (5.2) | 6.3 → end | M's lowest point moves the entry height |
| KP08 or SK8 moved on M or the link | 5.1 → end; also update the calculator's pin height | Pin height feeds the stroke |
| Entry F-slot position (6.1) | 6.3 → 6.5 | Keeper gap, and the hole moves relative to the floor |
| Crossbeam roll (6.2) | 6.3 → 6.5 | The floor's front edge moves |
| Entry height (6.3) | 6.5 | |
| Exit track or drops | only themselves | Nothing depends on them |

## Tolerances that matter most

| What | Set to | OK range | Fails as |
|---|---|---|---|
| Hop margin each end (5.2) | 2 | ≥ 1 at the smallest real swing | Ball stays behind (margin < 0) |
| Keeper gap (6.1) | 1 | 0.5–1.5 | Rub (low) / the check ran at 0.9; above 1.5 is unchecked |
| Entry height (6.3) | gaps equal, 3.3 each | Each gap ≥ 1 | Climb fails (low) / pinch at the hole top (high) |
| Floor slope (6.2) | 10° | 8–12° | Slow feed / ball over the front |
| Side plates level with each other | equal | ±1 mm (1.15° roll) | Lanes uneven |
| F parallel (2.1) | equal | ±0.2 | M drags |
| Sliding strip thickness | 2 × ply3 | 5.26 works (yours) | mdf3 + ply3 ≈ 5.8 binds |
