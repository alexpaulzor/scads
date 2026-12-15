# Bottom loading: the options (2026-12-15, written overnight with /makeitso)

**Starting point (Alex, 2026-12-14 night).** The bottom crossbar is gone. F's rails stand on the shelf rails on L
brackets, offset so the rig still sits at 45°. That leaves empty space below and above every rail. Beams can be
offset in Z, with the ply running past their ends. The rig_bottom v3 feeder, split around the KP08, is too brittle and
finicky.

**What the entry has to do.** Put one ball into **station 0**, M's lowest hole, while M is at the bottom of its stroke.
The column above it works and isn't touched by any option here.

Picture: `marbles/views/bottom_loading_options.png` shows side sections through the right lane at M-lowest: today,
A-up and B. To regenerate it: `python3 marbles/clock/bottom_loading_study.py`.

## Verdicts

| | Option | Verdict |
|---|---|---|
| **A-up** | Keep the entry on M's keeper side. Bolt the **KP08 about 20 higher** on M's slot. One straight two-lane tray goes under it. | **Recommended.** Proven direction, smallest change, no split around the KP08. |
| **B** | Enter through **F's keeper** (+y side, fixed). The tray bolts straight onto it. KP08 untouched. | **Strong alternative**, if the +y side is clear and your earlier "F-keeper side isn't reliable" has an answer (Q2). |
| F | Move the KP08 to M's +y face or to M's top. | Only if A-up's raise can't fit (it changes the drive more). |
| C | Feed sideways in the column's own plane, under the F beam ends. | Fallback only: it redesigns four column plates, the moving double sieve included, and adds thin hanging webs to the parts that already crack. |
| G | Mount the tray on the **shelf rails** instead of F. | A mounting choice for A-up or B; see Q5. |
| D | Feed from directly below, up into the column. | Infeasible: lifting the ball to station 0 *is* the lift's job. |
| E | Hopper riding on M, fed by drops from above. | No advantage: adds mass to M, and the column is in the way of a drop. |

## A-up in numbers

All heights are M-relative with M at its lowest, z 0 at M's beam bottom. Today station 0 is at +15. The KP08 base
bottom is at −1.5, its housing bottom at 12 (beyond y −22.6), the shaft bottom at 22, the shaft end plate's bottom at
20, and the SK8's lowest point is 7.8, over x −34…−64, y −67…−97.

- **How much to raise the KP08:** its base has to clear the tray's centre divider by 1 mm. That needs a raise of at
  least 7 + the divider height: no divider 7, 8-tall divider 15, 12-tall divider 19. **Use 20.**
- **Shaft clearance:** after the raise, a ball's top at the entry is about 31 under the shaft. Before the raise, any
  station-0 height between −7 and +5 kept the shaft 3.4 to 17 clear of the balls.
- **What changes:**
  - A **new centre keeper section**, with its KP08 holes 20 higher. The lower T-nut is no longer flush with M's bottom.
  - The **SK8 slides 20 up the link.** The link's working length drops by 20 in about 1 m, so the stroke grows roughly
    2%. Recalibrate the link length as usual (lift_calibration step for M-lowest).
- **What doesn't change:** M's beam, every sieve and keeper above the centre section, F, and the column phasing.
- **The tray:**
  - It's fixed to F, as today, through the side plates with the new F slots.
  - It's **straight across both lanes**: a floor falling about 10° toward M's keeper, with a centre divider splitting
    balls left and right, and the screw landings or pegs at each lane.
  - It stays 1 mm off the moving keeper, as now.
  - The rig_bottom v3 posts, side plates, back walls and screw landings can all stay. The right floor, rail, fence
    beams, crossing and gap wall all go.
- **Keep out:** on the left, the SK8 hangs over x −34…−64, y −67…−97 (lowest 7.8), so anything out there stays below
  about 5.

### A-up is modelled: `ENTRY = "v4"` in rig_bottom.scad

A preview of the parts is ready but not meant for cutting yet. Run `python3 marbles/clock/rig_bottom_parts.py --entry v4`
→ `gcode/rig_bottom_v4_preview_106x231_ply3.gcode`. The renders are at `views/rig_bottom_v4_assembled.png`
(`rig_bottom_motion.py --entry v4`).

**The parts**
- **Side plates:** two of the same part, flipped. Each has M5 slots into F, M5 into its post, and M3 into the crossbeam's end.
- **One 1515×100 crossbeam:** exactly fills the side plates' 100 mm span. It has one screw in each end thread, so it can
  roll to the floor's 10° and then lock.
- **Floor:** 60×19.6, screwed down into the crossbeam.
- **Posts:** two 2020×50, which are also the lanes' outer walls.
- **Back wall:** one piece across, bolted to both posts, notched under the KP08 housing and the shaft.
- **Lane guides:** two M3 screws per lane at x ±8.4, standing up through the floor.
- **Centre keeper section:** its KP08 holes are 20 higher.

**Checks** (overlap volume, output deleted before each run)
- Clear of the KP08, shaft, SK8, link, M's keeper and M's body at both stroke ends and both link tilts.
- M's keeper is 1.0 from the posts.
- The fixed parts only touch each other.
- The thinnest wood is 3.5, in the floor at the front lane guide. That guide has to stay 5 off the keeper because,
  standing square to the 10° floor, it leans 1.7 toward it.

**Lesson: no centre divider under the KP08.**
- A Λ of screws can't centre the ball on the hole: it leaves x 15…20.5 where ±1 is needed.
- Fixing that opens a pocket where a ball perches on the screw tops, and the KP08 base comes down on it.
- A 2020 with screw heads, or a fin, has the same crush or trap problem.

So the middle (|x| < 10) takes **no drops**. If one stream has to feed both lanes, it splits **before** the entry
(Q9, Q10).

## B in numbers

- **F's keeper (fixed)** gets a **slot** at station 0 on each lane. The slot is 21.2 wide, starts at the tray floor,
  and runs about 14 higher than a plain hole. The ball waits in the slot against M's moving sieve and rolls into M's
  hole when it comes down. The slot's extra height makes this forgiving of where M's lowest point lands (M's lowest
  point moves 1.32 per 10 mm of swing).
- **The tray** bolts straight onto F's keeper, through the keeper's own M5s into the side beams' +y slots. There's no
  gap to a moving part at the interface.
- **The KP08, its shaft and the link** are all on the −y side, so B never meets them, assuming the +y side is
  otherwise clear (Q4).
- **Mechanically, A and B are mirror images.** The ball's centre crosses one fixed plane and one moving plane on the
  way in:
  - A: M's keeper moves, F's sieve is fixed.
  - B: F's keeper is fixed, M's sieve moves.

  In both, the ball waits against a moving face until M's hole comes by. So whatever made B unreliable for you before
  matters here (Q2).

## Which side, and timing

At the swing ends the effective downhill is about 13–15° along the sieves. It's the same across the layers (y),
because the rig sits at 45°.

M is lowest at **one** stop, so at the moment of pickup a tray running in y is either helped by about 14° or fighting
about 14°:

- **On the helped side,** a 10° tray works.
- **On the fighting side,** it needs a ball queue behind it to push the front ball in, as in the v5 tray, or a
  steeper approach that levels off right at the hole. A ball can only pass a single-layer hole at up to about 19.8°.

Q1 decides this.

## Double layers (from 2026-12-14)

- **Keepers:** a second layer goes on the outside and is harmless, except at holes the ball passes through. Those get
  the 24 mm relief.
- **Sieves:** a doubled sieve with plain 21.2 holes only lets a ball through at up to 15.4°, against 19.8° for a single
  layer. At 15° the rim clearance is 0.03 mm. A second layer with **24 mm relief holes** restores about 19°.
- **A-up and B both** pass the ball through exactly one keeper hole, and the same relief rule covers that hole.

## Questions (each answerable in a word or two)

1. At the stop where **M is lowest**, which side is downhill: **M's keeper side (−y)** or **F's keeper side (+y)**?
   Hold the rig at that stop and see which way a loose ball rolls.
2. What made entry through **F's keeper** unreliable when you judged it on 12-13? Is it still true with a tall slot in
   F's keeper and the tray bolted straight to it?
3. Is it OK to **bolt the KP08 about 20 higher** on M, so its lower T-nut is no longer flush with M's bottom? And to
   slide the SK8 20 up the link?
4. Is anything on the **+y (F keeper) side** at the bottom: the guide post, the link, wiring?
5. Where are the **shelf rails** relative to F's feet: z of their top, and which x and y they cover? How far below
   station 0 is clear? This decides whether the tray can hang lower or mount to the shelf rails (G).
6. ~~Centre divider: screw heads in a 1515, or a ply ridge?~~ Superseded: no divider can sit under the KP08 (see the lesson above). The split has to happen upstream (Q9).
7. A **photo or section of the column's bottom**: in my model the F sieve plates reach x 4, where M's 2020 is. I don't
   understand how it clears, and the column works, so I haven't touched it.
8. Where should the **append-only log** live long-term? It's at `marbles/clock/makeitso.log.md`, outside git, and is
   lost when this cloud container is reclaimed.
9. How do balls **arrive**? One stream or two, and from where (straight down from a chute, rolling in)? A-up's middle
   can't take drops.
10. Are **both lanes** needed, or would one lane be enough for now?
