# Marble clock: work streams (split 2026-12-08)

One long design session was split into five parallel sessions. Each reads this file first, then its own section.
**Read `HANDOFF_MEMOIR.md` first (stream 1, 2026-12-24).** **Critical numbers: `PARAMS.md`** (living; update it in the same commit as any change to a number there).
History and lessons are in `NOTES.md`, the roadmap in `ROADMAP.md`, the pickup concept in `PICKUP_LOG.md`.

## Rules for every stream

- **Repos:** `alexpaulzor/scads` (this project, `marbles/clock`) and `alexpaulzor/cnc_vibes` (the laser toolchain:
  `quickcut/gcode.py`, `quickcut/quickplate.py`). Clone cnc_vibes next to scads (`/home/user/cnc_vibes`); the scripts import it.
- **Check the assembly before plating** (`marbles/validate/`, README there): a manifest places the real part files
  plus bought hardware in 3D. `run.py <assembly>` checks holes/slots/clashes (trimesh + manifold3d) and the motion
  with gravity (MuJoCo), and records the part files' hashes. quickplate warns about uncovered part files
  (`--require-validated` refuses). One-off jigs: `save_part(..., validate=False)`.
- **Laser G-code only through quickcut; layouts only through quickplate** (cnc_vibes `CLAUDE.md`): geometry -> part
  files (`quickplate.save_part`) -> `quickplate.plate(files, (300, 290), "ply3", out_dir, stem)` -> `gcode.write`.
  Machine: AnoleX 4030, 10 W diode; safe travel X <= 379, Y < 292; file names <= 57 chars, lines < 255 chars.
- **Stated figures:** every number in prose is copied from a script's output or shown with its arithmetic, never
  restated from memory. Say "estimate" when it can't be checked.
- **Alex's taste** (NOTES §1): bought hardware (2020, M3/M5, 8 mm shafts, KP08/SK8, spacers, rod) and single ply3
  layers; no stacks of cut layers, no glue, no fragile slivers; fiddly bits are hand-formed; don't over-design; 1 mm
  part separation is plenty. Ask, don't guess, when the geometry of something Alex owns is unclear.
- **Alex's part rules (2026-12-25, for every part from now on):**
  - **Extra mount holes on everything:** a hole at each corner and each edge midpoint, half a beam width in from the
    edge (7.5 for 1515, 10 for 2020). They keep a part useful after its design is discarded.
  - **Standard sizes:** plates in 50 mm units, or multiples of the relevant beam's width.
  - **Holes exactly the screw size:** M3 = 3.00, M5 = 5.00. Bigger only when Alex says so ("generous M3").
  - **Holes into beams, slots elsewhere:** what bolts into a beam gets holes, not slots (the beam is the slot). Slots
    go on the thing being mounted TO. A cross-beam slot for rotation adjustment is OK.
  - **No fiddly walls:** tabbed walls only if the end caps' slots are enclosed and the caps hold in tension. Prefer
    beams as the interface between plates over bespoke tab-and-slot parts.
  - **No layers just to recess screw heads** (2027-01-02). Put heads where nothing passes, or ask.
  - **Cutting from scrap:** when Alex says so, give one G-code file per distinct part (a la carte), not a full sheet.
- **Wire:** Hillman 14 ga galvanised steel, 2.03 mm; design with 2.05. Balls: 3/4" steel, 19.05 mm, 28.4 g.
- **Git:** several sessions push to the same branches now. `git pull --rebase` before every push. Push scads to
  `master` and `master:claude/wire-marble-track`; cnc_vibes to `main` and `main:claude/wire-marble-track`.
  No model names in commits. No PRs unless asked. Generated G-code goes in `marbles/gcode/` (gitignored): send it to Alex.

## 1. Pendulum lift (Alex's next focus)

**Problem found:** the hanging rig (pivot 1.1 m above the bottom, 600 mm end to end at the bottom, ~2 s) cancels gravity
at its bottom. At the ends of the swing the tilt pulls balls inward (g sin th) while the stop-and-reverse throws them
outward (r alpha); for a rigid 2 s pendulum the net is about (1 - r / 0.994 m) of the tilt: about -0.25 g at the top
positions, +0.03 g at the bottom, so the bottom sieve positions stick. Balls feel only the **effective tilt**
(gravity minus the rig's acceleration in the rig's frame), never real tilt alone.

**Direction chosen:** hang the rig on a four-bar linkage instead of a single pivot.
- Parallel links (swing-seat): the rig never rotates; every height gets the same outward pull, 0.302 g at +-300, 2 s.
- **Leaning four-bar:** top pivots wider apart than the rig pivots; the rig leans into the swing, so real tilt and the
  reversal add. Alex wants some real tilt (flat sieves may not push balls across).
- **Hardware decided:** 4 x 48" (1219.2) 2020 beams as the links; KP08 pillow blocks on the beams; fixed 8 mm axles in
  SK8s (top: on the frame; bottom: on the rig's yoke). Pivots are off the beam centreline: only the axle centres matter.
- `bar48_sweep.py`: pivot spacing 1159 (30 mm overhang each end), top axles 20 above the frame top:
  top pivots 160 apart -> period 2.34 s, real tilt +5.3 deg, effective downhill 18.1 / 20.1 / 22.1 deg (rig bottom /
  middle / top); 240 apart falls over. Rig pivots 120 apart, 50 above the rig bottom (z 80).
- Proposal: two short 2020 crosspieces on the frame top carry the SK8s, slidable to set the top spacing 120..220.
- M (the sliding half of the sieve lift) driven by a lever fixed to a back bar at its lower pivot (the bar turns vs the rig).

**Files:** `tilt_link_sweep.py` (model + sweep), `bar48_sweep.py` (48" bars), `tilt_link_rig.scad` + `tilt_link_render.py`
(animated; 48" defaults L 1159.2 / B 80 / b 60, Q0 16.2752), `parallel_link_rig.scad` / `.py`, `parallel_link_render.py`,
`parallel_link_sketch.py`. Existing rig: NOTES §4, "Pendulum v2 in ply3", `short_parts.py`, `pendulum_bottom.py`, `lift_*.py/.scad`,
`pivot_hub.scad`, `wheel_box.py`.

**M lever (2026-12-08):** a 2020 piece fixed to the back-right bar at its lower pivot (outside the bar; inside hits the yoke),
the drop link pinned in its slot. The bar turns +20.46 / -20.56 deg vs the rig at top pivots 160 apart, so the pin sits 48.4 from
the axle for a 34 stroke (33.92). Wider top pivots turn the bar MORE vs the rig: 65.7 (120 apart) .. 34.2 (220 apart).

**Open:** how the 2020 lever joins the bar, and the drop link up to M; the yoke and the frame
crosspieces; the sieve hand-off direction (balls are now thrown OUTWARD at each end, the opposite of today); what keeps the
rig swinging; the period (~2.3 s -> ~0.85 balls/s); the bottom pivots now sit where the feed was going (see stream 4).

## 2. Clock escapement + gear train

Differential-sun planetary train (out/carrier = 1 - ZA*PB/(PA*ZB); minute 59/60, hour 55/60), one shared-pin lantern
planet per stage (16 straight 2.05 pins, 30 mm long, 4 ply layers), counterweight opposite the planet; suns 3-layer ply.
Sheets A-E cut (`clock_train_parts.py --sheets`; sheet E = `clock_sheetE_suns_hands`). Ball escapement + escape wheel:
`escapement_ball.py`. **Files:** `clock_train.scad`, `clock_pins.py`, `clock_lantern.py`, `clock_lantern_profiles.scad`,
`clock_train_drive.py`, `clock_train_parts.py`, `escapement_ball.py`. **Open:** real hands (MVP hands only so far); how the
minute back ring attaches to the escape wheel (Alex saw no matching holes; spoke M5 at r 79.8, 22.5 + 45k); ply3 pallets
are brittle (NOTES "TODO: aluminium pallets"); rocker hub v2 (NOTES, Pendulum v2 list).

## 3. Wire spiral (coming together)

Upside-down "hat" rib jig: a centre post of two 50 mm 2020 pieces on an M5 rod (upper turned 45 deg), 8 single-ply ribs
bolted flat to the faces, notches at every lap crossing; laps 14.90 apart in plan, 10.10 down per lap, cone 34.1 deg,
centre at z 100 (formed by hand), outer lap r 143.3. Latest: lower ribs cut back to 17 from the axis so the upper ribs'
M5 heads clear at 45 deg; two vertical M5 foot slots per rib (z 10..12.63) bolt each rib to the side of a flat 2020 spoke
(spokes ~15..135 from the centre; one escape-wheel ring underneath only aligns them). Sheet:
`spiral_ribs_comb_271x266_ply3.gcode` (8 ribs + arc comb). **Files:** `spiral_rib_jig.py` (+ `.scad`, parts in
`marbles/parts/spiral_rib_jig/`), `wire_spiral.scad`, `spiral_wire_chart.py`, `zigzag_jig.py`, `spiral_peg_comb.py`,
`spiral_comb_drawing.py`, `spiral_jig_schematic.py`; cone cascade `cone_catch_sketch.py`, `cone_catch_parts.py`.
**Open:** Alex is building the jig; supports for the finished spiral (ladder-under supports preferred, laps on stair
corners); cone-catch G-code for 7 sets; the exit (bottom of the 20 mm centre ring) feeds stream 4.

## 4. Pendulum feed + exit

Transfer from the spiral exit into the lift's two lanes, and the exit at the top. Settled so far:
- The spiral backing up is the buffer (and catches jumping balls). Loading is continuous by back pressure: about one
  ball each way of the swing, not a counted mechanical event. Start without a swivel door.
- A **U channel on the rig**, fed from BEHIND (along the pivot axis, outside the swing): its walls are the fingered entry
  flange (`short_parts.py` `double_flange_fingered`), a floor and outer backstop tabbed into it, and a keeper opposite;
  an entry face in the swing plane closes the back end (all three tab into it). Balls roll forward past the inner lane's
  bore to the outer lane's. Channel ~85 long, 20.05 inside (sketch).
- **Not at bottom centre:** at 600 mm end to end the bottom moves ~942 mm/s there (0.021 s within +-10 mm). Load at the
  ENDS of the swing (0.165 s within 10 mm of each end): two fixed track ends behind the rig, one at each end; each has a
  low lip so nothing rolls out while the rig is away, and a ramp on the entry face lifts the front ball over it.
- The rig is being redesigned (stream 1): with the four-bar the bottom pivots/yoke sit at z ~80, where this channel goes.
**Files:** `transfer_concept_sketch.py`, `transfer_gate_sketch.py`, `transfer_u_sketch.py` (latest), `pendulum_bottom.py`,
`feeder2.scad`, `feed_*.py`, `infeed_*.py`, `PICKUP_LOG.md`, NOTES "Two-lane feeder" and "Feed drop at the wheel".

## 5. Ideas to explore (no building yet)

- **Even-split flipper:** a flip-flop vane that alternates balls between two paths (NOTES "Two-lane layout").
- **Loop and/or jump**, with the wire spiral as the catch funnel for a ball jumping off a ramp.
- Everything in NOTES §5 "Ideas raised" (lifts, escapements, gears, display, fun) and the ROADMAP vision (ball display
  rings, rollover, 3-layer rings as gears and lifts, wire switches/flippers made on bending jigs).
- Goal: a short, ranked list with sketches; Alex picks what becomes its own stream.

## 6. Electronics: pendulum drive

The pendulum is kept swinging by a 12 V door-lock actuator (IGDLA-4) pushing through a spring / elastic link
(ROADMAP P410). Driver: IBT-2 (BTS7960) H-bridge. Done so far:
- `marbles/electronics/pendulum_555.py` (+ .png/.svg): 555 pulse timer schematic, ~2 s period (RT trims 1.84..2.22 s),
  duty by P1 (about 11..49 %), driving a DC SSR.
- `marbles/electronics/pendulum_pulse/pendulum_pulse.ino`: Arduino, SSR on pin 8, period and on-time tuned over serial.
- ROADMAP P410 notes for the IBT-2: R_EN + L_EN tied high; RPWM / LPWM with 1k pull-downs; both low = brake; EN-only
  switching can't work (the other half-bridge floats). Limit-switch mode (no microcontroller) was the 2026-11-08 plan.
**Next (Alex):** an Arduino sketch that analogReads two trimpots (pulse period and duty cycle) and pulses the actuator
ONE way only through the IBT-2 (drive one PWM input, hold the other low), plus a wiring diagram.
