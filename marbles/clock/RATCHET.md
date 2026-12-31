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
| Swing, minimum | +-10.5 for 20 cups/min on paper; it's a step, so plan on +-12 |
| Swing, nominal | +-18 to 20 = 34 cups/min (2 s period) |
| Swing, maximum | +-25: cup speed 1.33 m/s, bottom 418 each side. The fabric was only checked at +-20 |
| Load on a pawl edge | 1.8 N (1 ball per cup), 3.7 N (2 balls), before friction and shock |

Tooth count: 72 to 120 give nearly the same feed. 80 keeps the tooth over 3 mm high and divides by 4, so alternate layers can be turned 90 deg to cross the grain.

## Ring: f155, one layer per run
250 x 250. 100 x M5.0 on the 20 grid, all shared with the 68T. 22.2 centre. Start with 2 layers, all the same way up. Flip the stack to reverse its hand.

## Pawl-lever constraints
| # | Constraint | Why |
|---|---|---|
| 1 | The 1515's lower side sits 22-28 deg off the ring's tangent (aim 25) | The square edge only bottoms in the valley inside that range |
| 2 | Lever pivot 35-50 deg above the tangent at the edge | The teeth push along 28 deg. A pivot below that line throws the pawl out; above it, load pulls the pawl in |
| 3 | The pivot is on the side the load pushes toward (pawl in compression) | A trailing hook needs the opposite geometry and tends to let go |
| 4 | Pivot at least 40 from the edge; free travel at least 5 mm at the edge | A click lifts the edge 3.7-4.1: 6 deg of lever at 40, 4 deg at 60 |
| 5 | Edge parallel to the axle | Otherwise only one layer carries the load |
| 6 | Front end of the 1515 no more than ~2 past the ring's front face; the other ~45 goes behind | Chain and cup screws pass in front |
| 7 | Light spring: about 0.5 N at the edge | Every 1 N costs ~0.10 J per swing cycle at +-20, against ~0.35 J of lifting. The top pawl can use its weight; the lower one must also carry its own |
| 8 | Swinging pawl rides an arm turning on the wheel's own axle | On any other centre the 1515's angle to the teeth changes during the stroke and breaks #1 |
| 9 | That arm must move opposite to the frame: frame pin 40, rocker pivot (on the pendulum) 60, arm pin 160 below the axle | Gives 40.3 deg per half swing at +-20, against the frame pawl's 40.0 |
| 10 | Frame pawl's edge within 45 deg of the top | Its 1515 reaches back over the top bar |
| 11 | Swinging pawl's edge 35-45 deg off the pendulum's centreline at mid-swing | Closer hits the pendulum, further hits the bar at +-25. A shorter piece that stays in front of both removes this and #10 |
| 12 | Ring's front face at least ~16 behind the chain's centreplane | Cup screw tails reach ~15.4 (may change with Alex's carrier) |

When one edge wears, turn the 1515: four edges per piece.

## Not checked
Friction, bounce, noise, ply tooth wear; the 1515's real corner radius (a small one still seats); the plate stack at the pivot (needs the rig photo). No red-team pass on the ring.
