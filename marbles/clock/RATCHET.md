# Two-way chain drive: numbers, ratchet ring, pawl-lever constraints (2026-12-31)

Alex: metal on wood; each pawl is a 50 mm piece of 1515 laid across the ring on a spring-loaded lever; layers stack for durability; levers are his design, from bought parts. One thing at a time.
Scripts: `drive_numbers.py`, `ratchet_ring.py`. Pictures: `views/drive_numbers.png`, `ratchet_ring.png`, `ratchet_tooth.png`, `ratchet_zones.png`.

## Numbers
| | |
|---|---|
| Chain | #40, 192 links = 2438 mm |
| Sprockets | 68T top (pitch dia 275.0), 26T bottom (105.4), centres 916.5 |
| Tensioner | 2 links more or less = 12.8 mm of centre distance |
| Cups | 16, one every 12 links (152 mm) |
| Ratchet ring | 250 dia, 80 teeth, step 4.5 deg = 10.8 mm of chain |
| Tooth | pitch 9.81, height 3.3, face 3.7, valley 96 deg |
| Swing, minimum | +-10.5 only with a lucky tooth phase, +-11.5 to 12.25 with play: plan on +-13 |
| Swing, nominal | +-18 to 20 = 34 cups/min (2 s period) |
| Swing, maximum | +-25: cup speed 1.33 m/s, bottom 418 each side. The fabric was only checked at +-20 |
| Load on a pawl edge | 1.8 N (1 ball per cup), 3.7 N (2 balls), before friction and shock |

Tooth count: 72 to 120 give nearly the same feed. 80 keeps the tooth over 3 mm high and divides by 4, so alternate layers can be turned 90 deg to cross the grain.

## Ring: f155, one layer per run
250 x 250. 100 x M5.0 on the 20 grid, all shared with the 68T. 22.2 centre. Start with 2 layers, use 3-4 for running. The face that was UP on the laser goes toward the cups, on every layer. Flipping reverses the hand (then mirror both levers). Set the laser zero ~5 mm in from the stock's corner: the teeth reach the very edge of the file's area.

> **Check first (2027-01-02):** Alex's flipped magnet carrier reaches ~19-23 behind the chain if its magnets face the pendulum. #6, #12 and the 17 / 19 figures then need ~4-8 more. See LINK_CUP.md.

## Pawl-lever constraints
| # | Constraint | Why |
|---|---|---|
| 1 | The 1515's lower side sits 22-28 deg off the ring's tangent (aim 25) | The edge bottoms fully there. At 20 or 30 it rides ~0.3 high but still works |
| 2 | Lever pivot 42-50 deg above the tangent at the edge | The teeth push along 28 deg. A pivot below that line throws the pawl out; above it, load pulls the pawl in, if friction allows: up to 0.25 at 42 deg, 0.33 at 46 |
| 3 | The pivot is on the side the load pushes toward (pawl in compression) | A trailing hook needs the opposite geometry and tends to let go |
| 4 | Pivot at least 40 from the edge; free travel at least 5 mm at the edge | A click lifts the edge 3.7-4.1: 6 deg of lever at 40, 4 deg at 60 |
| 5 | Edge parallel to the axle | Otherwise only one layer carries the load |
| 6 | Nothing on either pawl, bolt heads included, closer than 17 behind the chain's centreplane. Ring front face at 19, so the 1515 may stick out 2 | Cup screw tails reach ~15.4 and pass right over the pawls |
| 7 | Moving pawl: 1-1.5 N at the edge, spring anchored to its ARM. Frame pawl: its own weight (~0.4 N at 50 g) | The moving pawl's weight pulls it off just where it must catch (0.32 N at 50 g). Keep levers light: each 1 N costs ~0.13-0.2 J per cycle on that pawl pair, against ~0.35 J of lifting |
| 8 | Swinging pawl rides an arm turning on the wheel's own axle | On any other centre the 1515's angle to the teeth changes during the stroke and breaks #1 |
| 9 | That arm must move opposite to the frame: frame pin 40, rocker pivot (on the pendulum) 60, arm pin 160 below the axle | Gives 40.3 deg per half swing at +-20, against the frame pawl's 40.0 |
| 10 | Frame pawl's edge within 45 deg of the top | Its 1515 reaches back over the top bar |
| 11 | Swinging pawl's edge 35-45 deg off the pendulum's centreline at mid-swing, on the up-strand (left) side only | Closer hits the pendulum, further hits the bar at +-25; on the right the lever hits the bar. A shorter piece that stays in front of both removes this and #10 |
| 12 | Ring's front face 19 behind the chain's centreplane | Follows from #6; changes if Alex's carrier has shorter screws |
| 13 | Depth order, back to front: pendulum, rocker, frame-pin plate, arm, pawl lever, ring bolt ends, ring | Arm, rocker and lever all cross the pendulum's front. The frame pin must stop behind the arm |
| 14 | Frame-pin plate ends within 50 of the axle; the rocker pivot's head stays behind the arm | The arm sweeps over both |

## Lever end shape (`pawl_lever.py`, `views/pawl_lever_*.png`): same for both pawls
Seen from the cup side with the 1515's sides level: pivot 50 from the 1515's centre and 15 above it (10 to 19 is fine), away from the ring. Working edge: the bottom corner furthest from the pivot.

| mm from the axle | Pivot | Edge |
|---|---|---|
| Frame pawl | (-139.6, 100.1) | (-78.2, 93.2) |
| Moving pawl, mid-swing | (-74.3, -154.8) | (-78.2, -93.2) |

| Rocker | mid-swing | +-20 | +-25 |
|---|---|---|---|
| pivot to frame pin | 20.0 | 26.3 | 29.2 |
| pivot to arm pin | 100.0 | 105.7 | 107.3 |
| tilt | 0 | 31.4 deg | 35.4 deg |

When one edge wears, turn the 1515: four edges per piece.

## Red team (2026-12-31): the ring may be cut as filed
- No blocker, no change to f155. It re-derived the hand, tooth, 90 deg turn, hole match, G-code and that the two pawls never fight.
- Fixed in the schematic and table above: depth rule (cups would have hit the frame pawl), depth order and slot lengths missing, 0.5 N too weak for the moving pawl, pivot raised from 10 to 15.
- Shock (its estimate): 40-170 N peak when a pawl meets a tooth mid-swing, against ~175 N per layer of tooth shear. A rubber washer or some give in the lever helps most. The rocker multiplies it: use a bolt, not ply, for the frame pin.
- The revised lever schematic has not been re-reviewed.

## Not checked
Friction, bounce, noise, tooth wear; the real 1515 profile; the plate stack at the pivot (needs the rig photo).
