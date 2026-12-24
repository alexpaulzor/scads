# Clock lift: critical numbers (living reference)

Kept current by Claude: any change to a number here gets an edit to this file in the same commit.
mm and degrees. **Decided** = what the build/parts use now. **Works** = ballpark range expected to work.
Last updated 2026-12-24 (pendulum flipped, pivot moved).

## Pendulum and drive

| Parameter | Decided | Works | Notes |
|---|---|---|---|
| Orientation | **flipped**: M's spine faces the viewer, sliding between F's ring holders; magnet catch faces forward | | 2026-12-24 |
| Pivot | behind F's joiner beams, level with the **top of F's 2040**, centred behind M's spine | | no mechanical limit on M's travel now |
| Pivot to F's bottom end | **1000** (F 2040 length) | fixed by build | was 1050; assumes 1 m F beams |
| Swing at F's bottom, each side (nominal) | **±305** (17.8°) | | |
| Swing band | **250–450** (14.5°–26.7°) | | ends set by the stroke band below, not by any stop |
| Link offset E (anchor beside the pivot, at pivot height) | **200** | 190–210 | link length = pin depth below the pivot; link runs behind F, between the join plates (not hooked up yet) |
| M slide stroke = 2·E·swing/1000 | **122** at ±305 | 100–180 | 111 at 277, 180 at 450; 100–180 lifts 1 pitch/cycle in MuJoCo, ≥200 throws balls back |
| Period | ~1.95 s (estimate) | | simple pendulum, ~0.95 m; never timed on the real rig |
| Feed needed by the clock | ≥ 1 ball per 2 s average | | nominal lift: 1 per lane per cycle = 2 per ~2 s; extras are welcome (overflow toys) |

## Lift column

| Parameter | Decided | Works | Notes |
|---|---|---|---|
| Ball | 19.05 | fixed (200 bought) | |
| Ring | D20 on wire centre, ~1.75 wire | fixed | today: soldered; next: tail rings (one coil turn, straight tails = axle), f83 |
| Ring hinge (axle) y | F 1.075, M 31.555 | keep | moving both 4 mm into the lane jams (MuJoCo) |
| Ring pitch (both F and M) | **50** | fixed by cut walls | |
| M–F phasing at mid-stroke (M rings above F rings) | **25** | ~20–30 | half a pitch |
| Lane width, face to face | 34 | 30–36 | lane centres at x ±27 |
| Section length | 200 (4 rings/lane) | | rings at 25/75/125/175 in each section |
| F rings per lane (as built) | **20** (5 sections) | | |
| M rings per lane (as built) | **20** (5 sections) | | magnet section keeps all 4 of its rings |
| Wall plates vs beam ends | **flush** | adjustable | M5s at 50/150 in each section, into T-nuts in the beam slot |
| F set behind M (y) | 12.63 | fixed by walls | M 2040 y −10..30, F 2040 y 2.63..42.63; M wall on M's back face, F walls on F's front faces |

## Magnet feeder (bottom M section, f77)

| Parameter | Decided | Works | Notes |
|---|---|---|---|
| Bottom M section length | 265 (200 + 65 below the 2040) | | f77, built and working (2026-12-24) |
| Ball seat (cup) | one pitch below M's lowest ring: z −16.56, x ±27 | | z 0 = old section bottom |
| Ply between ball and magnet | 2 × ply3 | | |
| Magnet hold | — | 40–60× ball weight | MuJoCo; 30× drops balls at 440 |
| Magnet z adjust | ±8 | | M3 slots, all layers |

## Dip hopper, W floor (f80) — REJECTED by Alex, do not cut; numbers kept for reference only

| Parameter | Decided | Works | Notes |
|---|---|---|---|
| Floor (W line) | V per lane: bottom z −75 at x ±27; outer side 10° up to x ±95; inner side 45° up to x ±13 | | z 0 = F's lowest ring; centre gap for M's 2040 |
| Channel (front plate to lip plate) | 22.63 (y −2.63..20.00) | | = 2020 post + one ply shim |
| Lip plate | back face y 22.63, 6 above the floor | | 4.74 to the cup plate, 3.09 to its button heads |
| Balls waiting | 8 (4 per lane, single row) | ≥ 8 | |
| Mount | front plate's ear on F's wall, the wall's own M5s at x ±54, z 25 / 125 (longer screws) | | |
| Stroke | cup reaches a parked ball from 86; M's lowest ring folds 51° over it at 180 | 86–~190 | ring fold limit ~72° |

## Next (not designed yet)

- Refilling the on-pendulum hopper (from overflow / the clock's return).

## Corrections

- 2026-12-23: the feeder sims (pocket, magnet, gate) used E 192 with stroke = 2·E·tanθ and a 440 max. That came
  from a mistaken "correction"; the exact linkage gives stroke = 2·E·sinθ, so E 200 is right. Those sims
  overstated the stroke at big swings (177 vs 168 at 440), which is on the safe side for the lift.

## Disc lift (Alex's shelf version, sim only)
| item | value | note |
|---|---|---|
| disc / magnet track | 200 dia (205 OD) / r85, 8 magnets | 3-ply sandwich on a 608 |
| rods | x 30 (SK8 on the 2020's +x face) | discs alternate sides, 40 between the inner faces |
| stack pitch | 168.7 | = 2·sqrt(85² − 10.5²) |
| strip point | x 19.5 (ball touching the 2020), 84.4 above the lower disc | |
| shelf | x 10..24 on the 2020's face, top 1 below the ball, tilted 10° toward the next disc | 7° marginal |
| phase | next disc's magnet 16–29° behind (aim 22.5 = half a pitch) | ±1 belt tooth OK |
