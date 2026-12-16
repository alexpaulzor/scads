# Pendulum lift: cut parts inventory and reuse plan (2026-12-16)

All parts are ply3 (2.63 thick). The column is 32 positions at a 30 mm pitch, 2 lanes, built in two staggered layers:
layer A goes against the beam, layer B outside it.

The plan reuses the parts on hand (from Alex's floor photos, 12‑16) wherever they fit the stagger. It cuts only what
is missing.

- To recheck and redraw: `python3 marbles/clock/pendulum_inventory.py`. It checks that every layer‑B piece has at
  least 2 M5 holes through layer A, that every reused piece is clamped by at least one layer‑B bolt, and that no joints
  line up across the layers.
- Pictures:
  - `views/pendulum_parts_column_a.png`: profiles of the parts on hand.
  - `views/pendulum_parts_new_cuts.png`: what to cut.
  - `views/pendulum_parts_entry.png`: the v4 entry.

## Parts on hand (my read of the photos)

| Part | Count | Notes | Used? |
|---|---|---|---|
| Single sieve 10h (300 × 46) | 10 | On the F rails, stacked in pairs; all undamaged (your count) | All 10: 6 in layer A, 4 in layer B |
| Single sieve 4h (120 × 46, M5 at 30/90) | 7 | 6 clean; 1 has pencil over its end hole | The 6 clean ones, layer B |
| Single sieve 3h (90 × 46) | 2 | | Both, layer A top |
| Single sieve 5h (150 × 46) | 2 | | Spare |
| Single sieve 2h, one M5 | 3 | You said these are silly | No |
| Double sieve 10h (300 × 71.8) | 2 | One has pencil over its end positions (the top piece on the loose rail) | One as is; one cut to 8 |
| Double sieve 6h (180 × 71.8) | 1 | | Layer A |
| Double interface 3h (solid, flange, hole) | 1–2 | The piece with T‑nuts on the loose rail | 1, layer A top |
| Double keeper 10h (300 × 71.8, slotted, centre bolts) | 2 | One has pencil near one end | One as is; one cut to 8 |
| Double keeper 4h | 2 | | Both, layer A |
| Double keeper 2h | 1 | One bolt, but in a double build layer B's bolt goes through it | Layer A top |
| Double keeper 3h | 1 | | Spare |
| Front keeper (100 wide) 10, 10, 10, 2 | 4 | Under the F rails. Count from the 11‑15 cut list. | All, layer A |
| Front keeper 4h (4 T‑nuts) | 1 | | Layer B bottom |
| Small plates, 2 slots + 2 holes | 4 | Join plates, not column parts | – |
| Centre keeper (double, with the long bolt) and the 2‑hole plate | | Entry | Entry |

**My weakest reads.**
- The F keeper under the F rails I counted from the 11‑15 cut list. The single sieves are your count: 10.
- The two slotted pieces butted together with a notch and pencil across the joint: I took them to be the damaged 10h
  double keeper.
- If any count is off, change the `STACK` line in `pendulum_inventory.py` and rerun it. The check will say whether
  the new mix still bolts through.

## Salvage rule (knife cuts)

Cut a damaged piece back by an **even** number of positions, at 60 or 120 mm from the damaged end:
- That line runs through the 8.8 mm web between ball holes and misses every M5 hole.
- The piece left has its holes exactly where a new piece of that length would have them; a 10h cut back by 2 is an 8h.
- An odd cut (30, 90) goes through an M5 hole and puts the rest of the holes out of step with the other layer.

Both salvages in this plan cut 2 positions (60 mm) off the damaged end:
- double sieve 10h → 8h;
- double keeper 10h → 8h.

## The plan, bottom to top (positions; e = on hand, s = salvaged, n = new)

| Strip | Layer A (against the beam) | Layer B (outside) |
|---|---|---|
| M keeper (M's −y face, from CK's top at 110) | CK + 10e + 4e + 8s + 4e + 2e | CK2 + 8n + 10n + 10n |
| M sieve, double (M's +y face) | 10e + 6e + 8s + 5n + IF3e | 4n + 10n + 8n + 6n + IF4n |
| F sieve, each side (F's −y faces) | 10e + 10e + 10e + 3e | 4e + 10e + 4e + 10e + 4e |
| F keeper (across both F, +y) | 10e + 10e + 10e + 2e | 4e + 10n + 10n + 8n |

Joints, in mm from the strip's start:

| Strip | Layer A | Layer B |
|---|---|---|
| M keeper | 410, 530, 770, 890 | 350, 650 |
| M sieve | 300, 480, 720, 870 | 120, 420, 660, 840 |
| F sieve | 300, 600, 900 | 120, 420, 540, 840 |
| F keeper | 300, 600, 900 | 120, 420, 720 |

- No joint lines up across the layers. The exception is the centre keeper's top at 110, where both layers are the
  same length.
- Every piece bolts through both layers:
  - Every layer‑B piece has all of its M5 holes over layer A, except IF4 (5 of 6).
  - The short top pieces (the 2h keeper and the 3h sieve) each get at least one bolt through both layers.
- The F sieve's layer‑A top 3h runs one position (30 mm) past the top. That is harmless; trim it at the 60 line if it
  gets in the way. It then keeps one bolt, which goes through layer B.
- Odd‑length pieces (5n, 3e, the interfaces) sit only at a strip's top end. An odd piece lower down puts every piece
  above it out of step.

## What to cut (picture: `views/pendulum_parts_new_cuts.png`)

| Part | Size | Qty | Layer |
|---|---|---|---|
| double_sieve_10h | 300 × 71.8 | 1 | B |
| double_sieve_8h | 240 × 71.8 | 1 | B |
| double_sieve_6h | 180 × 71.8 | 1 | B |
| double_sieve_4h | 120 × 71.8 | 1 | B |
| double_interface_4h, from the solid end: solid, flange, hole, hole (the first cut on f3 was wrong; recut as f6) | 120 × 71.8 | 1 | B |
| double_sieve_5h | 150 × 71.8 | 1 | A (top, under IF3) |
| double_keeper_10h | 300 × 71.8 | 2 | B |
| double_keeper_8h | 240 × 71.8 | 1 | B |
| front_keeper_10h | 300 × 100 | 2 | B |
| front_keeper_8h | 240 × 100 | 1 | B |

That's 12 pieces:
- `gcode/f1_pend_new_p1_301x274_ply3.nc`, `f2_…p2_301x246…` and `f3_…p3_272x266…`: 3 sheets of 300 × 290.
- `f4_pend_new_p4_241x72_ply3.nc`: the double sieve 8h alone, 241 × 72, so it fits an offcut.

File ids: every G-code file now starts with a running id, `f<N>_`, from `cnc_vibes/gcode_ids.tsv`. A higher number
means a newer file; regenerating identical content keeps its number.
The F sieves need nothing new.
- The entry's CK2 is already cut: `gcode/rb_v4_layer2_126x72_ply3.gcode`.
- The ball holes are 21.2, the same as the parts on hand. That keeps every hole in a strip the same, and you've
  found 21.2 + 21.2 runs.
- That pair passes a ball tilted up to 15.35°. If balls hesitate at the swing ends, recut layer B's sieves with
  22.5 holes: they pass up to 18.5° and leave 3.75 of wood at the edge.

## Spares left over

- Single sieves: 5h × 2, 2h × 3, and the damaged 4h.
- Double keeper 3h.
- The second IF3 interface, if it exists.
- The 60 mm offcuts.

## Entry v4 parts (`rig_bottom.scad`, `ENTRY = "v4"`)

| Part | Size | Qty | File |
|---|---|---|---|
| v4_side_plate (flip one) | 53.6 × 75 | 2 | `gcode/rig_bottom_v4_180x142_ply3.gcode` |
| v4_back_wall | 100 × 47.6 | 1 | same |
| v4_floor | 60 × 19.6 | 1 | same |
| centre_keeper (CK) | 71.8 × 125 | 1 | same |
| centre_keeper_2 (CK2) | 71.8 × 125 | 1 | `gcode/rb_v4_layer2_126x72_ply3.gcode` |

The centre keeper's top is at 110, off the 30 grid. The plain keepers above it therefore sit 10 off the lane pitch,
which only moves their view slots and bolts. A future recut at 120 would put them back on the grid.

## Hardware

- **Column:** M5 × 10 + T‑nut at every hole that goes through both layers; M5 × 8 where a hole goes through one layer
  only.
- **Entry:** see `V4_BUILD.md`.
- **Drive:** M's KP08 goes 30 up M's slot (lower bolt 35 above M's bottom). The SK8 goes 30 up the link.

## Fit notes from your build

- ply3 + ply3 (5.26) in a 6.0–6.2 T‑slot slides fine. mdf3 (old 3.2 batch) + ply3 binds.
- If a doubled strip drags, check M for running off centre before blaming the thickness.
