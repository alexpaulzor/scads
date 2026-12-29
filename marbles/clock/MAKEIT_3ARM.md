# /makeit: 3-arm lever lift, 68T on the middle arm (2026-12-26)

## Verdict
**Don't cut the links yet.** The chain drive, the 68T, the layout and the hand-offs all check out. But the rigid crossed
2020 links between the arms **pass dead centre above ±19.1° of swing** (red team 3, reproduced). Pick one of the two
fixes below. Both have been checked in the sim; neither has been checked mechanically in detail.

## What's made and checked
| Item | Numbers | Check |
|---|---|---|
| Layout | R 266, pitch 510.7, arm pivots 149.4 / 660.1 / 1170.8 below the pendulum pivot | red team reproduced |
| Lift | pickup z −1432.2 → top drop z +100 = **1532 mm** | red team (I had claimed ~1544) |
| Chain | #40, frame chain line r 640, 15T idlers ±16° on F, 68T r 137.5 on the middle arm, left end rigid, right end spring ≥ 25 N | `chain_kin.py`: span 166.0° at ±19.1, 173.8 at ±20, 190.9 at ±22, 208 at ±24; idler wrap ≥ 22.8° (≥ 22.3 at ±24, under 1 tooth); 68T wrap 139.9°; spring take-up ≤ 18 mm |
| 68T part `s68_layer` (f118) | 279.6 square, 120 × M5.0 grid out to r 121.7, 608 seat; caps/hub = the 26T ones (r 35) | all `checks()` pass; G-code X/Y −0.04 … 279.64, inside 300 × 290 |
| Hand-off sims (mirror followers) | 4 N: clean at 19–22°; 8 N: 19–24°; 2 N: 19–20°; all lost at 17–18° | `three_arm_sweep.txt` (inputs: PROF=table RHO 640 CHAIN_H 660.1 DA 16 RS 137.5 Q0 −6.1 PEND=1, pair1 CHAIN=B TPH 0 DPIV 1170.8, pair2 CHAIN=A TPH 1 DPIV 660.1) |
| Fix sims | stops + clutch on the middle arm, followers on the REAL 4-bar: 3/3 at 19.1, 20 and 22 in both pairs; peak F contact 99.9 N (vs 70 mirror) | `redteam3_fix_sims.txt` |

## BLOCKER: the follower drive. Pick one.
| | **A. Crossed cord drums** (recommended) | **B. Stops + elastic clutch on the middle arm** |
|---|---|---|
| How | a ply drum (r 40) on each arm axle, 2 cords per pair crossing → follower = exact mirror of the middle arm | stops on F at 93.6 / 259.4 for the middle arm; 68T free on its 608, bungee loops 68T↔arm; keep the 2020 links |
| Swing window | the sims as they stand: 19–22 (4 N), 19–24 (8 N) | 19.1–22 checked at 4 N; overswing only winds the clutch (~21° per end at ±24) |
| Parts | 4 drums (2 on the middle axle), cord, 2 tensioners; follower axles pass through F to the y+ side | 2 stops, bungees, a crank pin that must get from the arm, PAST the free-turning 68T, out to the link planes (arc slot in the 68T, or a crank outside r 150) |
| Risks | cord stretch/backlash; ~17 N per cord at r 40; each cord needs ≥ 228° of wind | the crank pin is a ~52 mm cantilever M5 (weak); the 68T becomes a custom part; abrupt stop at each end |
| Kills | M1 (the link collisions) | nothing extra |

## Other red-team findings
**Fixed**
- The model header was stale, and the old anchor stub was still drawn.
- The hopper was drawn 43 mm too high (it is now at the pickup, z −1432).
- The caps were drawn r 30 (now r 35).
- The chain plane moves to YC 53, so the tooth face is 9 off the arm and clears it by the rule.
- The catch was drawn on the wrong side of F (see below).

**Open, for you to decide**
1. **Your top catch**: the stripper must be near **world x +12, z +101, inside y ±10**. The top cup crosses there at swing −17.6° and overtravels to x +69 at ±20. The holder face is at y −14.7. In the model, the orange box marks that zone.
2. **Pendulum load (not simulated)**:
   - The chain path shortens 13.6 mm at ±20°. With a 25 N spring that is 1.95 Nm of *destabilising* torque, about the same as a light F's restoring torque.
   - An unbalanced arm reflects ~1.5 Nm onto the pendulum (gain ~4.4). Reflected inertia is ~0.56 kg·m².
   - → **Counterweight the arms**, and weigh F before trusting the 2 s period.
   - Moving the frame anchors off r 640 may null the path-length change (not searched).
3. **Bearings**: RESOLVED by Alex (2026-12-27). F is a sistered 2040, with 2 P08 side by side carrying a 100 × 8 rod, and the arm clamps the rod with one SK8. Consequence: the 68T must now bolt to the arm, because its 608 seat only centres it. The grid rows are at 0 / 20 / 40 from the axis, and the arm's slot line must sit on one of them.
4. **Idler brackets and axial stack are not designed**:
   - The left idler sits inside the arm's sweep.
   - Its bracket must come from y > 63, from the +x side beyond r ~95.
5. **Top arm passes over the pendulum pivot** each stroke. Pendulum pivot hardware must stay at y > −18 or y < −45.
6. **Fit tests**:
   - 68T tooth stack 7.89 vs chain inner width 7.92.
   - #40 plate height is my estimate (12.0).
   - The 15T idler is a deviation from your 13T.
7. **Magnets**: use 4 N or stronger. At 2 N the window is only 19–20°.

## Files
- `marbles/clock/lever_lift.scad` (REV 6), `chain_kin.py`, `lever_shelf_mj.py`, `sprocket_parts.py`
- `marbles/views/still_rev6_overall.png`, `lever_lift_*.gif`, `still_*.png`
- Reports: `marbles/validate/reports/disc_lift/three_arm_sweep.txt`, `redteam3_fix_sims.txt`
- G-code (gitignored, sent): f118 s68_layer (14.6 min), f115/f116/f117 (26T layer/cap/hub, used as 68T caps/hub), f111/f112/f114 (15T idler)

## Middle-arm bearing (Alex, 2026-12-27)
The SK8 on F's +x face holds a fixed rod at x 30. The arm turns on two 608s, with the rod passing beside the arm.
- The arm's slot line sits on grid row 20. Three M5s go into the slot: (0,20) and (±20,20).
- Stack, starting from F (Alex: 2 hubs + caps, the caps flex to clamp the 608; 3 hubs is too loose):
  cap · 2 × s26_hub (608) · cap · ARM · cap · 2 × s26_hub (608) · cap · 3 × s68_layer.
  - The second bearing stack (4 plies, 10.5) doubles as the spacer the chain needs: a #40 clip link's pins reach 9.95 from the chain's centreplane.
  - The 68T's own 22.2 seat stays empty, with the rod passing through it.
  - Bolts: M5 × 16 on the F side, M5 × 25 through the 68T into the arm slot.
- Cut list for the middle arm: f118 × 3 (~44 min), f117 × 4, f116 × 4. Rod use is about 70 of the 100.
- Top and bottom arms: 2 P08 on F. The P08 bore is 15 off its base, which puts the rod at x 25, so shim the P08s 5 mm (2 plies) to reach the design's x 30.

## As built + new direction (Alex, 2026-12-28)
- **Middle axle as built:** cap · 2 × hub · cap · 400 × 2020 lever · cap · **2** × 68T layer · cap. The 68T's 2 layers are its own 608 seat (2 plies + flexing caps). Chain float on 5.26 of tooth is ~2.7.
- **Top/bottom arms (next):** a wooden pillow block that holds a FIXED 608 (cap/2 hub/cap, no swivel) in place of the P08. Then F can be 1 m × 2020 instead of 2040, and both magnets reach the overlap region, so the ball doesn't have to roll 20 mm across.
- **Frame (self-standing, folding):**
  - Top bar: 48" × 2040, horizontal.
  - Legs: 4 × 48" 2020, on off-the-shelf 2020 hinges at its corners (an M5 is the axle).
  - Base: a 48" 2020 under each side's pair of legs, with inside-corner brackets.
  - The pendulum hangs below the centre of the top bar. Vertical posts (~40 cm) for the chain line are TBD.
- **Height budget (computed):**
  - Each side is a triangle, 48" legs on a 48" base: the top is ~1056 above the floor, so the pivot is ~990.
  - Lift = N × pitch = (pickup depth below the pivot) + 100, whatever N is. So the floor caps the lift at about the drop to the hopper + 100: **~1000 mm** with this frame, vs the 1532 drawn now.
  - Shorter base bars raise it: 900 → pivot ~1080; 600 → ~1110. A post raising the pivot above the bar adds 1:1.
- **CORRECTION (Alex, 2026-12-28): the frame is a triangular prism, 48" long.**
  - Its two sloped sides are 48" × 48" rectangular panels: 2 legs plus a bottom bar parallel to the top bar.
  - The panels are hinged to each other along the top bar. The floor is the open third side, and its width (the spread) is set by the hinge angle.
  - Height = √(1219² − (spread/2)²): spread 1219 → 1056, 900 → 1133, 600 → 1182 (pivot ~70 lower).
  - So the lift cap is ~1.0–1.1 m, set by the spread.
- **Stiffness:** across the prism (swing plane ⟂ the top bar) the triangle braces itself. Along the bar the rectangular panels can rack unless braced diagonally.

## New drive idea (Alex, 2026-12-29): a 68T fixed to the frame on the pendulum axle, a 15T on each arm, one chain loop
Relative to F, the frame 68T turns −θ. A chain loop carried by F (68T + three arm 15Ts + idlers) therefore drives
every arm by exactly G = 68/15 = **4.53** × θ.
- **Exact mirror, no links, no dead centre.** The chain wraps consecutive arm sprockets on opposite sides (serpentine), so neighbours turn in opposite directions. This kills the B1 blocker and M1.
- **No chain path-length change with swing.** Every sprocket centre is fixed in F's frame, and the 68T centre IS the pivot. So there is no tension torque on the pendulum, which kills the 1.95 Nm term in M3, and no spring take-up beyond a plain tensioner.
- **Sim** (`frame_sprocket_sweep.txt`; PROF=lin GAIN 4.53, PEND=1, both phase senses, both pairs):

  | Magnet pull | Swing range where all 3 balls arrive |
  |---|---|
  | 2 N | 18–19° |
  | 4 N | 18–22° |
  | 8 N | 18–24° |

  Below 18° every run lost all 3 balls. The span is 163° at ±18 and 199° at ±22, so 68/15 centres the window on ±20.
- **Costs and open points:**
  - The 68T (r 137.5, tips ~141) and the top arm's 15T (tips ~34) share one plane, so the top pivot must be ≥ ~185 below the pendulum pivot (was 149.4). The top drop then lands at ~+64 above the pivot, still above it.
  - The chain plane (y ~+50…60) runs beside the 2040 bar and through the open middle of a panel. The diagonal braces cross x 0 around half height, below the 68T.
  - Each arm's 15T must be FIXED to its arm/rod, and the y− arms reach it through the rod.
  - A serpentine of in-line sprockets wraps them only ~15° unless 15T idlers on F force the wrap. Plan ≥ 120° per arm sprocket.
  - Chain needed: ~2 × (depth of the bottom arm) + wraps ≈ 2.6–3 m of #40.
  - The middle arm as built carries the 68T. It would swap to a 15T, and the 68T moves to the frame.
  - Arm unbalance still reflects ×4.5 onto the pendulum: counterweights stay.
  - Height: the depths now exceed the ~1.0–1.1 m under the frame pivot, so the layout must be redone for the frame anyway.
- **Sim fix:** the PROF=lin pickup time ignored TPH and Q0. Fixed; the sin/table runs are unchanged.

## Frame layout, 2 arms (2026-12-29): `frame_lift_layout.py`, `chain_loop.py`, `views/frame_lift_layout.png`
- **Why 2 arms:** lift = N × pitch, and pickup depth = D_TOP + (N − ½) × pitch + 6. Under a ~1.06 m pivot, with D_TOP ≥ 185 forced by the 68T, two arms of R 266 give the MOST lift. Three arms would have to shrink to zs ≤ 156, which is 900 of lift with the drop below the pivot.
- **Geometry, at XP 15.5 (flush 608 block):**
  - Pitch 515.4; arms 185 and 700.4 below the pivot.
  - Top drop +67 (frame catch); pickup −964. **Lift 1031.**
  - The pivot must be ≥ ~1024 above the floor, so the spread must be ≤ ~1076.
- **Chain loop** (in F's frame): 68T CW over its top → right strand down to the bottom 15T (CW, round its bottom) → idler I (−60, −260) → top 15T (CCW = the opposite sense) → back to the 68T's left side.
  - Wraps: 68T 257°, bottom 163°, idler 90°, top 150°.
  - 2137 mm ≈ 168 pitches. Slot the idler to tension it.
- **Sim** (`frame_layout_2arm_sweep.txt`, R 266, G 4.53, PEND, both phase senses). Swing ranges where all 3 balls arrive:

  | Pivot offset | 2 N | 4 N | 8 N |
  |---|---|---|---|
  | XP 15.5 (flush) | 19–20 | 19–23 | 19–26 |
  | XP 21 (packed) | 19–20 | 19–23 | 19–24 |
  | XP 30 | — | 18–23 | — |

  So the flush block's pivot needs ±19° minimum: run the pendulum at ~±21.
- **Planes:**
  - Top arm y−, bottom arm y+, chain + 68T + idler at y ~+60. That leaves 9 clear of the bottom arm's outer face, past the clip-link pins.
  - The top arm's rod crosses beside F to its 15T at y +60: ~115–120 mm of rod (more than the 100s).
  - The idler hangs on F's y+ face, so it is outside the top arm's plane.
- **Open:**
  - How the 68T fixes to the frame (it sits beside the bar, its top ~70 above the bar top).
  - The pendulum's own pivot bearing.
  - Counterweights.
  - Your catch at ~(+12, +67).
