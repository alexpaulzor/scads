# Pendulum lift: cut parts inventory (2026-12-16)

All parts are ply3 (2.63 thick), laser cut. The column is 32 positions at a 30 mm pitch, 2 lanes.
- To redraw the pictures and recheck the stagger: `python3 marbles/clock/pendulum_inventory.py`.
- Pictures:
  - `marbles/views/pendulum_parts_column_a.png`
  - `marbles/views/pendulum_parts_column_b.png`
  - `marbles/views/pendulum_parts_entry.png`

A single-layer build is layer A only. A double build is layer A + layer B.

## The four strips, bottom to top (in positions of 30)

| Strip | Where | Layer A (against the beam) | Layer B (outside) |
|---|---|---|---|
| M keeper | M's −y face | CK + 10 + 10 + 8 | CK2 + 4 + 10 + 10 + 4 |
| M sieve (double sieve) | M's +y face, free edge in F's T-slot | 10 + 10 + 9 + IF3 | 4 + 10 + 10 + 4 + IF4 |
| F sieve, ×2 (one per side) | F's −y faces, free edge in M's T-slot | 10 + 10 + 10 + 2 | 4 + 10 + 10 + 8 |
| F keeper | across both F beams, +y | 10 + 10 + 10 + 2 | 4 + 10 + 10 + 8 |

Abbreviations:
- **CK / CK2:** the v4 centre keeper (entry) and its second layer, z −15..110 on M.
- **IF3 / IF4:** the top (exit) interface: positions 29 solid, 30 flange, 31 hole. IF4 has one plain hole before
  them, at 28.

### Stagger rules

- Layer B's joints are 4 positions (120 mm) off layer A's. The offset has to be an even number of positions.
  - The M5 holes sit at 30, 90, 150 … from a section's start (odd multiples of 30).
  - With an odd offset, every layer‑B hole lands on solid layer‑A wood.
  - My first plan (5 positions, 12‑16) had exactly that fault. `pendulum_inventory.py` now checks for it.
- Check result:
  - Every layer‑B piece has at least 2 M5 holes that go through both layers; almost all have all of them.
  - IF4 has 5 of 6.
  - No joint lines up across the layers.
  - The only shared joint is CK's top at 110: both layers of the centre keeper are the same length, and M bridges
    it.
- Odd‑length sections (the 9 and the 3‑position ends) have an extra hole at their last bolt position. Where it lands
  on solid wood in the other layer, leave it empty.

### Hole sizes

- **Ball holes:** 21.2 in layer A. Sieve ball holes in layer B: 22.5.
- **Why 22.5 in layer B:** this sets how far the ball can be tilted and still pass through the two layers,
  H ≥ D/cos a + t·tan a, worked layer by layer.

  | Layers | Passes up to | Web to the plate edge |
  |---|---|---|
  | 21.2 + 21.2 (what you have now; it works) | 15.35° | 4.40 |
  | 21.2 + 22.5 (drawn) | 18.5° | 3.75 |
  | 21.2 + 24 | 19.8° (same as one layer) | 3.0 |
  | One layer, 21.2 | 19.8° | |

  If 21.2 + 21.2 runs clean for you, cut that: `B_HOLE = 21.2` in the script.
- Keepers have no ball holes, so both layers are the same part.
- **M5 holes:** 5.0.

## Column parts list

The 10‑position pieces are the same profile in both layers, so they're counted together.

| Part (generator) | Size | Layer A | Layer B | Total |
|---|---|---|---|---|
| double_keeper_10h | 300 × 71.8 | 2 | 2 | 4 |
| double_keeper_8h | 240 × 71.8 | 1 | – | 1 |
| double_keeper_4h | 120 × 71.8 | – | 2 | 2 |
| double_sieve_10h, 21.2 holes | 300 × 71.8 | 2 | – | 2 |
| double_sieve_9h, 21.2 holes | 270 × 71.8 | 1 | – | 1 |
| double_interface_3h (solid, flange, hole), 21.2 | 90 × 71.8 | 1 | – | 1 |
| double_sieve_10h, 22.5 holes | 300 × 71.8 | – | 2 | 2 |
| double_sieve_4h, 22.5 holes | 120 × 71.8 | – | 1 | 1 |
| double_interface_4h (hole, solid, flange, hole), 22.5 | 120 × 71.8 | – | 1 | 1 |
| single_sieve_10h, 21.2 (both sides) | 300 × 46 | 6 | – | 6 |
| single_sieve_2h, 21.2 | 60 × 46 | 2 | – | 2 |
| single_sieve_10h, 22.5 | 300 × 46 | – | 4 | 4 |
| single_sieve_4h, 22.5 | 120 × 46 | – | 2 | 2 |
| single_sieve_8h, 22.5 | 240 × 46 | – | 2 | 2 |
| front_keeper_10h | 300 × 100 | 3 | 2 | 5 |
| front_keeper_2h | 60 × 100 | 1 | – | 1 |
| front_keeper_4h | 120 × 100 | – | 1 | 1 |
| front_keeper_8h | 240 × 100 | – | 1 | 1 |

All of these come from `short_parts.py`: `sieve(n)`, `double_sieve(n, kinds)`, `double_keeper(n)` and
`front_keeper(n, FRONT_GAP)`, with `HOLE_CUT` set per layer.

The single‑layer pieces you already cut on 2026‑11‑15 are layer A, except the bottom ends: the M sieve's bottom
interface is gone (the v4 entry replaced it).

## Entry v4 parts (`rig_bottom.scad`, `ENTRY = "v4"`)

| Part | Size | Qty | File |
|---|---|---|---|
| v4_side_plate (flip one) | 53.6 × 75 | 2 | `gcode/rig_bottom_v4_180x142_ply3.gcode` |
| v4_back_wall | 100 × 47.6 | 1 | same |
| v4_floor | 60 × 19.6 | 1 | same |
| centre_keeper (CK, layer A) | 71.8 × 125 | 1 | same |
| centre_keeper_2 (CK2, layer B) | 71.8 × 125 | 1 | `gcode/rb_v4_layer2_126x72_ply3.gcode` |

- Command: `python3 marbles/clock/rig_bottom_parts.py --entry v4`.
- Checks: `python3 marbles/clock/rig_bottom_v4_check.py` (119 geometry checks plus the ball margins, for 1 or 2
  layers).
- The centre keeper's top is at 110, not on the 30 grid. The plain keepers above it are therefore 10 off the lane
  pitch, which only moves their view slots and bolt holes. Next time the centre keeper is recut, 120 would put them
  back on the grid.

## Hardware

**Column**
- M5 bolt + T‑nut at every through hole that lines up. Length: 8 for one layer, 10 for two.
- Per strip (double build):
  - M keeper: 14.
  - M sieve: 19.
  - Each F sieve: 16.
  - F keeper: 32 (2 rows).
- Flange bolts at position 30 (exit track): per the flange.

**Entry** (see `V4_BUILD.md`)
- 2 × 2020×50 posts.
- 1 × 1515×100 crossbeam.
- M5: 4 side plate to F + 4 side plate to post + 4 back wall.
- M3: 2 crossbeam ends + 2 floor + 2 lane guides (M3×16 + nut).
- Your 2020 corner brackets on the post tops.

**Drive** (moved for v4)
- M's KP08 goes 30 up M's slot (lower bolt 35 above M's bottom).
- The SK8 goes 30 up the link.

## Fit notes from your build

- ply3 + ply3 (5.26) in a 6.0–6.2 T‑slot opening slides fine.
- mdf3 from the old 3.2 batch + ply3 is too tight. Don't mix them in a sliding strip.
- If a doubled strip drags, look first at M running off centre between the F's (the lifter). The thickness is less
  likely to be the cause.
