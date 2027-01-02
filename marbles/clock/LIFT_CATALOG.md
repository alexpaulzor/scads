# Pendulum + marble lift: catalog of every concept so far (2026-12-31)

A step back, for choosing what to build next. Status words:

| Status | Meaning |
|---|---|
| **BUILT** | Alex built it (and said how it went) |
| **CUT** | parts cut, not reported as assembled |
| **DESIGNED** | parts / G-code exist, not cut |
| **SIM** | simulated only |
| **IDEA** | talked about only |
| **DROPPED** | ruled out (the reason is given) |

I only know what Alex told me. "Unknown" means it was never said.

## 0. Do we need the 68T at the top? (Alex's question)

Short answer: **No, as long as the chain lies on an ARC centred on the pivot.** Not a straight bar.

**Why the 68T works:**
- Relative to F, a frame-fixed sprocket at the pivot turns −θ.
- So the chain carried by F moves exactly R·θ. That gives a linear gain of R/r_arm.
- The loop length never changes, because every sprocket centre is fixed in F's frame and the 68T's centre is the pivot.

**The chain only "sees" the curve it lies on:**
- **Chain anchored at both ends and lying in a curved groove of radius R about the pivot:**
  - **Same gain.** The F-side U wraps it and unwraps it just as it would a sprocket.
  - **Constant length.** No teeth are needed, because the chain never slides on the arc. It only peels on and off.
- **Chain anchored to the straight top bar** (straight runs to idlers on F): this is our earlier "chain line r 640" design (`chain_kin.py`).
  - **Non-linear gain.** Arm span is 166° at ±19.1°, 174° at ±20°, 191° at ±22° and 208° at ±24°.
  - **Length changes.** The path shortens 13.6 mm at ±20°, so it needs a spring take-up.
  - **The spring pushes the pendulum** about 1.95 Nm at 25 N, about as much as a light pendulum's own restoring torque.

**What the arc frees up:**
- **Size.** It is NOT bed-limited: a ply arc cut in segments can have any radius. Only about the wrap angle + 2 × the swing (~100–150°) of it is needed.
- **Gain and sprocket size.** A bigger R gives more gain, or lets the arm sprockets be bigger and nicer looking.
- **Shape.** It can be a sweeping, visible curved rail on the frame: an aesthetic element, not a disc.

## 1. What any lift must do

- **Rate.** Feed the clock **≥ 20 balls/min, evenly spaced**. Earlier target: 30/min = 1 ball per 2 s swing. Extras go to overflow.
- **Height.** Lift ~1 m or more, topping out above the pendulum pivot onto a frame-fixed catch, inside the folding prism frame. The pivot is ~1.0–1.1 m up depending on the floor spread.
- **Energy.** One ball (28.4 g) lifted 1.03 m = **0.29 J**.
  - At 30/min that is 0.29 J per 2 s swing (~0.15 W), plus friction. At 20/min, ~0.1 W.
  - A 1 kg, 1 m pendulum at ±20° only stores ~0.6 J, so **the drive (12 V actuator + spring) does the work**. The pendulum's momentum just smooths it.
  - That is fine: the actuator has plenty of power.
- **Looks.** It must look elegant, not janky.

## 2. Parts Alex has (as told)

**Frame and structure**
- 2020 (T and V slot), 2040.
- 48" 2020 / 2040 for the frame. 40 cm 2020 lever arms. A 1 m 2020 for F.
- 2020 pivot hinges (M5 axle). Corner brackets (they can be skewed).

**Bearings and shafts**
- 608 bearings (cap / 2-ply hub / cap stacks work great).
- SK8 and KP08/P08 pillow blocks. 8 mm smooth rod. LM8UU linear bearings. Collars with grub screws.
- OpenBuilds V-wheels (625 bearings), W-wheels, OpenBuilds plates.

**Fasteners**
- M5 (lots, long ones too), T-nuts (offset-hole type), M3.

**Chain, belt and drive**
- #40 roller chain (plenty). An M3 works in place of a chain pin, so a part can bolt to two pins sharing an outer plate.
- 6 mm GT2 belt and pulleys.
- Drag chain.

**Magnets and balls**
- Hard-drive magnets, brackets A and B. They share a 51.8 mm hole pair. One magnet holds about a bag of balls in a chain.
- 200 × 19.05 steel balls (fixed size).

**Making**
- Laser: ply3 (2.63), bed 300 × 290.
- Wire bending with jigs (14ga D20 rings).

**Motors and drive**
- 12 V linear actuator + Arduino (planned pendulum drive).
- F150 wiper motor.
- Microwave turntable motor.

## 3. The catalog

### A. Reciprocating column lifts (the pendulum slides one beam past another)

| # | Concept | Who / when | Status | Result and why |
|---|---|---|---|---|
| A1 | **Sieve/keeper column**: F and M beams with 20 mm-hole sieves, balls hop up one 30 pitch per rock; the rig rocks on a cam (r 10) | Alex, 2026-11 | **BUILT** (11-08 photos); then a ply v2 | Worked in part. The entry/bottom loading was the pain (feeders v1–v4, keepers). Superseded by A3 |
| A2 | **Pawl lift**: gravity pawls carry each ball up 30 per cycle, two lanes | Claude, 12-17 | DESIGNED (`pawl_lift*`) | Not built, replaced by A3 (Alex's simpler rings) |
| A3 | **Ring lift**: soldered 14ga D20 rings hooked in notched strips in the 2020 slots, M sliding between two Fs, pitch 50, 5 × 200 sections | **Alex**, 12-18 | **BUILT, WORKS** ("ring lift works") | One pitch per cycle in a 100–180 stroke band. Driven by the lift link (stroke = 2·E·sin θ). |
| A3a | **f77 magnet bottom section** of M (HDD magnet behind 2 ply feeds each lane) | 12-23 | **BUILT, WORKS GREAT** | Solved getting balls into the column |
| A3b | Dip pit / W hopper on F (f79, f80), gates (f73, f75) | Claude | CUT/DESIGNED, **DROPPED** | Clever but unmountable or finicky. Lesson: say what each part bolts to first |
| A3c | Feed source onto the pendulum (dip hopper on F, ≥ 8 balls in one layer) | Alex | IDEA (open) | Never finished. This is the missing piece for A3 |

**Verdict on A:**
- **The only family that has fully worked on the real rig.**
- Its look: a column of rings is mechanical and repetitive. Fine, but it hides the pendulum's swing in a vertical shuffle.
- It also needs ±300 mm of link travel.

### B. Rotating magnet carriers on the pendulum

| # | Concept | Who / when | Status | Result and why |
|---|---|---|---|---|
| B1 | **Disc lift**: magnet discs on alternate sides of F; F strips the ball onto a shelf; the next disc grabs it through the wall | Alex, 12-24 | SIM (clean at 2–8 N), bench G-code f94–f97 | Unknown if cut or built. Drive by belt/ratchet was the open problem |
| B2 | Coplanar meshing gear discs + ramp stripper | Claude | SIM, **DROPPED** | Works only in a 15° phase window; magnet in the tooth zone |
| B3 | **Lever lift**: 2020 arms with magnet cups flip ~170° each half swing, alternating sides; shelf hand-off | **Alex**, 12-25 | Magnet holders f106–f108 cut; tested "tonight" (result unknown) | Hand-off works in the sim. Driving it is the hard part (below) |
| B3a | Linkages: anchor rod, crossed rigid links, springs, stops, threaded-rod spring anchor | both | SIM | **Dead centres.** A rigid 4-bar can't follow past ~180°, and stops are abrupt |
| B3b | Chain: 26T on the arm + frame chain line r 640 + idlers on F | Claude, 12-26 | DESIGNED (sprockets cut?) | Works in the sim (19–22° at 4 N). Non-linear, needs a spring, pushes the pendulum |
| B3c | **Chain: frame 68T at the pivot + 15T on each arm** (linear 4.53) | **Alex**, 12-29 | 68T **CUT** (2 layers); middle axle **BUILT** (cap · 2 hub · cap · lever · cap · 2 × 68T · cap) | Sim 18–22° at 4 N, any phase. Mechanically awkward: the arms are on alternating sides, so it needs yokes/rods across F |
| B3d | 3 arms, **same side, in unison**; balls wait on shelves on the down-stroke | **Alex**, 12-30 | SIM (just started) | Narrow window: the next arm meets the ball heading toward F and its overswing knocks it into F. Fix ideas: deeper drop, a basket or shelf magnet |
| B3e | 2-ball end cap (f145–f148, both brackets, guard + comb for basket dip) | 12-30 | DESIGNED + red-teamed | Not cut |
| B4 | **Ratcheted continuous rotation**: double-ended arms, the swing ratchets the train one way | Claude, 12-30 | IDEA | Amplitude-independent hand-off timing, balanced arms. Throughput 1 ball/period needs G ≥ 5 (half-wave) |
| B5 | Gear train up the whole pendulum instead of chain | Alex, 12-30 | IDEA | Gears big enough to carry balls exceed the bed. Every mesh adds loss and backlash; chain is better over 1 m |

**Verdict on B:**
- Every variant gets close after a lot of iteration. The pain is always **timing tied to swing amplitude** (oscillating arms must hit both ends) and **crossing F** (alternate sides).
- Its look: big flipping arms on a swinging pendulum is dramatic. The chain+yoke bits make it look janky.

### C. Chain as the lift itself (continuous conveyors). New direction, Alex 12-31

| # | Concept | Notes |
|---|---|---|
| C1 | **Bucket chain on the pendulum.** A #40 loop runs the length of F (top sprocket near the pivot, bottom sprocket at the basket). Small ply baskets bolt to the chain with an M3 through two pins that share an outer plate. They scoop balls from a basket at the bottom and tip them over the top sprocket onto the frame catch. **The swing advances the chain through a ratchet** (one-way). | **No magnets needed** (scoop pickup). Rate set by spacing. **Amplitude-independent.** The chain is the featured, visible element going up the pendulum. See §4 |
| C2 | **Frame loop with a pivot transfer.** A coaxial double sprocket ON the pivot axis links a loop on the pendulum to a loop around the frame (up a leg, along the bar). The pivot is the only point whose distance to both is fixed, so the frame loop's length never changes. | Lets the chain + baskets travel around the frame's outline (up a 48" leg, across the bar): showcase. The pendulum only powers it |
| C3 | **Anchored arc ("virtual sprocket")**, §0. A fixed curved rail on the frame with the chain bolted to it drives the loop on F. | Any radius, any look: a big visible arc on the frame echoes the swing |
| C4 | Drag chain with a top pulley scoop | Early idea, **abandoned** (reason not recorded) |
| C5 | GT2 belt with cups (lighter, quieter) | Alex has belt + pulleys. Cups would need clamping; less chunky than #40 |

### D. Wheels, gears and cams (from the early ideas list, all IDEA)

- **Ferris wheel / gear Ferris lift / balls riding inside a gear.**
  - **One ratcheted wheel** (r ≤ ~140 on the bed, or segmented) lifts only ~2r per stage, so 1 m needs 3–4 stages and the hand-offs between them.
  - Elegant to look at, but it's B1 again.
- **Motorised toothed gear / wooden camshaft lift** (microwave motor, 60 × 300 pieces, opposed assemblies): a motor-driven stair lift. Not pendulum-powered.
- **1:10 centre-driven wooden gear.**

### E. From research / worth considering with these parts

- **E1 Archimedes screw.** A wire or ply helix around an 8 mm rod, ratcheted round by the swing. Balls climb continuously in the thread; very sculptural.
  - Its load is the balls on it at once (~10–20 balls).
  - It needs a ratchet and a long rod: lift height = rod length.
- **E2 Staircase (stepper) lift.** Two interleaved sets of slanted steps, one fixed on the frame and one carried by F. Each swing lifts every ball one step, and it rolls onto the next fixed step.
  - Classic marble-machine look, very robust.
  - It is A1/A3 in a more legible, sculptural form: visible steps instead of rings.
  - It runs on the same lift link (2·E·sin θ).
- **E3 Pendulum-tipped seesaw ladder.** A zig-zag of short seesaws on the frame, tipped by F as it passes, each handing a ball up. Fragile tuning.
- **E4 Bob-as-bucket.** The pendulum's bob scoops one ball at the bottom of the swing and drops it at the top, at ±θ, onto a frame ramp.
  - Lift is tiny (L·(1 − cos θ) ≈ 60 mm at 1 m, ±20°).
  - Only useful as a first stage or a show piece.

## 4. Lessons across all of it

1. **Things that worked were Alex's simple ideas built modularly:** the ring lift, f77, the 2-ply 608 stacks. Clever multi-part mechanisms (gates, pits, linkages) failed or toiled.
2. **Coupling hand-off timing to swing amplitude is the recurring trap.** Linkages, stops, the sim windows (18–23°) and overswing knocks all come from it. Things that are **one-way and continuous** (ratchet, conveyor, screw) don't have it.
3. **Crossing F** (things on alternate sides of the pendulum) costs yokes, long rods and clearance. Designs that live on one side are much cleaner.
4. **Magnets are great but finicky:** chains of extra balls, pole positions, magnetized screw heads. A **scoop or basket** pickup is gravity-simple.
5. **The energy is mostly the drive's job.** The actuator pumps the pendulum; the lift's load is ~0.1–0.15 W. A ratchet lets the drive's work go into lifting without timing constraints.

## 5. My shortlist (for the fresh session to develop with Alex)

1. **C1 bucket chain on the pendulum**, ratcheted by the swing. The chain becomes the feature: baskets climbing the pendulum.
   - **Drive.** The anchored arc on the frame (§0, C3), or a frame 68T, drives the pendulum loop through a one-way clutch or pawl. A holding pawl stops back-drive.
   - **Rate.** At ±20° the chain advances R·2θ per period: 96 mm with R 137.5, more with a bigger arc. Baskets every ~96 mm give 1 ball per swing = 30/min, with no timing to tune.
   - **Pickup.** The baskets scoop from a trough at the bottom (no magnets).
   - **Drop-off.** They tip over the top sprocket onto Alex's frame catch.
2. **C2**, the same with the pivot transfer to a frame loop, if the chain should travel the frame's outline for show.
3. **A3/E2 ring or staircase lift**, the proven family, if chain stays out. Finish the one missing piece (feed from a dip hopper) and dress it as visible steps.

## 6. Fresh-session additions (2026-12-31)

**C6 (new): bucket wheel on the pendulum's axle.** `bucket_wheel.py`, `views/bucket_wheel_options.png`, `views/bucket_wheel.gif`. SKETCH only.
- The 68T turns freely on the pendulum's own axle. The frame carries it, a chain and a 16T 895 below it. A pawl on F turns it once per cycle; a holding pawl on the frame stops it running back.
- The chain does not swing, so the hopper and the exit are fixed to the frame. That removes the feed-onto-the-pendulum problem (A3c), which C1 still has.
- 184 pitches, 23 baskets, one per 8 pitches; the chain runs from ~136 above the floor to 1201.
- A pawl advances whole teeth, so rate comes in steps: +-14.5 deg = 5 teeth = 18.8 balls/min, +-16 = 6 = 22.5, +-20 = 7 = 26.2 (2 s period).
- Load on F: 0.40 Nm during the driving half, before friction. 6 teeth of lift = 0.22 J per cycle.

**C1 with the lift link (E 200) and a pawl on the chain:** +-11 deg = 22.5 balls/min, +-17.8 = 33.8. Its hopper rides on F; refilling it is open.

**Section 0 with numbers for POINT anchors** (`chain_anchor.py`, the 2-arm layout, r 137.5, no arc). The 68T gives +-90 deg of arm at +-20:

| Anchors | Bottom arm | Top arm | Chain path change over the swing |
|---|---|---|---|
| at pivot height | +86 / -90 | +68 / -55 | 28 mm |
| 50 above the pivot (at the bar) | +72 / -85 | +54 / -38 | 35 mm |

The arms need ~163 deg in total (MAKEIT_3ARM), so point anchors on the bar are out; an arc is needed.

## 7. C7: magnet cups on the pendulum's chain (Alex, 2026-12-31, relayed): CURRENT DIRECTION

**BUILT 2027-01-02, "works quite well"** (Alex): pivot above the top bar on 45 deg rails, two 1 m pendulum beams, 68T + ratchet ring, two 1515 pawls on bungee, 2-ball carriers. Period ~1.9 s (from his video). Next: bottom catch (`CATCH_CLOTH.md`), exit scoop, overflow splitter to the clock, a/b flipper cascade.

Alex: ~20 hard-drive magnets, each on a cup adapter screwed to one chain link, carrying 1-2 balls; a sewn fabric catch under the whole swing, with the cups slicing through a loose bag of marbles. `magnet_chain.py`, `views/magnet_chain.png`, `.gif`. SKETCH only.
- **Drive.** The top 68T sits on the pivot, with a pawl to the frame and a holding pawl on F. The chain climbs in one half of the swing. In the other half wheel, chain and F turn together, and each cup passes a frame-fixed stripper: the drop-off point is fixed in the room.
- **Ball on the plate's face, toward the viewer** (plate parallel to the swing): the plate bolts straight to the chain, slices edge-on, and matches the f77 cup that works.
- **Size.** 24 cups every 8 pitches: loop 2438, 26T 917 below the pivot, lift ~1035. 20 cups: 26T only 712 below, so a 1 m F would poke through the fabric (cut F, or run 24 positions with 4 empty).
- **Rate.** 7 teeth per cycle at +-20 (from +-18.6) = 26 cups/min; 6 at +-16 = 22.5.
- **Plate.** 80 x 40 or 60 x 60 clears its neighbours on both sprockets; 100 x 50 collides.
- **Load.** 0.35 Nm and 0.22 J per cycle with 1 ball per cup, 0.69 Nm and 0.45 J with 2, before friction.
- **Cup part:** `LINK_CUP.md` (f170 / f172), one shape x 2 plies, balls in the chain's own plane, 2 x M3 on the 12.7 pitch. Replaces `MAKEIT_CHAINCUP.md` (f150-f154).
- **Main risk: pickup speed.** The cups cross the bottom at ~1.06 m/s. A slow pool at the swing's end doesn't work: the cups cut ~55 lower mid-swing, through any lip that would hold the balls there. Test before building.
- **Open:** how the 68T, its two pawls and the pendulum bearing share the axle; the stripper; magnet dimensions; a guard against extra balls (MAKEIT_ENDCAP2).

## 8. Two-way chain drive (2026-12-31): `double_ratchet.py`, `views/double_ratchet.png`, `.gif`. SKETCH + kinematics

**Updated in `RATCHET.md`:** 1515-edge pawls (metal on wood), 80-tooth ring f155, and pawl B on an arm turning about the wheel's own axle. The 120-tooth ring below is superseded.

Alex: advance the chain on both halves of the swing; err toward more space between cups; no jams; allow concave corners. He owns the magnet carrier.
- **Ratchet ring** r 125, 120 teeth (6.5 mm), bolted behind the free-turning 68T on the pendulum's axle.
- **Pawl A** on the frame, on top of the ring (gravity). Drives while the pendulum swings right: the wheel stands still in the room.
- **Pawl B** on a straight rocker pivoted on F. A fixed frame pin in the rocker's top slot makes its foot move opposite to the frame. Drives while swinging left. Needs a rubber band or tail weight.
- Below the axle: frame pin 40, rocker pivot 60, pawl B's pivot 160. All on the 20 grid.
- At +-20: A sweeps 40 deg, B 39.4; the chain advances 78 deg = 187 mm = 14.7 links per cycle (one pawl: 39 deg).
- One pawl always holds the load; slip back at a reversal is under one tooth (3 deg).

| Swing | Links per cycle | 24 cups every 8 | 16 cups every 12 | 12 cups every 16 (cups/min, 2 s) |
|---|---|---|---|---|
| +-10 | 7.9 | 30 | 20 | 15 |
| +-15 | 11.3 | 43 | 28 | 21 |
| +-20 | 14.7 | 55 | 37 | 28 |

- Gap between 80 x 40 plates round a 180 deg bend, convex or concave: 26T 7 / 47 / 65 mm, 15T 10 / 21 / 21 mm (every 8 / 12 / 16).
- Load, 16 cups, 1 ball: 0.23 Nm; pawl 1.8 N; frame pin up to 9 N.
- The ring must sit further behind the chain than the cup screws' tails (~15.4 from the chain's centreplane).
- Open: axle, F's bearing and plate stack (needs the rig photo); quasi-static only, no friction, bounce or noise; nothing cut.

## Files

`MAKEIT_3ARM.md` (B3 chain work, frame layout), `MAKEIT_ENDCAP2.md` (B3e), `DISC_LIFT.md` (B1), `RING_LIFT.md` (A3), `HANDOFF_MEMOIR.md` (A3 lessons), `PAWL_LIFT.md` (A2), `NOTES.md` §5 (early ideas), `chain_kin.py` / `chain_loop.py` (chain geometry), `lever_shelf_mj.py` (hand-off sim; `SAME=1` for unison).
