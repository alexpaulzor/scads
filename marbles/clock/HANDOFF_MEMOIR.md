# Handoff memoir: ring lift and magnet feed (stream 1, to 2026-12-24)

What I learned that is true, what is only assumed, and where I went wrong. Numbers live in `PARAMS.md`.

## Works on the real rig (Alex built and confirmed)

- **The ring lift**: soldered 14ga D20 rings on ply walls, pitch 50, 5 × 200 sections per beam, M sliding between
  the two Fs. Alex: "ring lift works".
- **f77, the magnet bottom section of M** (`m_magsec.py`): a 265 drop-in for M's bottom 200 wall section. One
  hard-drive magnet per lane behind 2 ply, on M3 slots (±8 up/down). A cup plate on the lane face has a 12 mm cup at
  each lane's pitch position (one pitch below M's lowest ring). Alex: "works GREAT".
- **Rig flipped** (2026-12-24): M's spine faces the viewer; the pivot sits behind F's joiner beams, level with the
  top of F's 2040. M has no travel limit now.
- A hard-drive magnet holds about 2–3 balls in a chain.

## True from analysis (checked, not built)

- **Lift link**: anchor at pivot height, E sideways; link length = the pin's depth below the pivot. Stroke =
  2·E·sin θ (exact solve; the correction to 2·E·tan θ I made on 12-22 was wrong). E 200 on the 1000 pendulum gives
  stroke 122 at swing ±305.
- **Stroke band**: 100–180 lifts one pitch per cycle (MuJoCo, real wall geometry); 200+ throws balls back.
- **A hopper fixed to F sees a moving dip depth.** The cup's low point moves with swing size: −67 at stroke 100,
  −78 at 122, −107 at 180 (z 0 = F's lowest ring). Alex's answer, "it can just dip deeper", is right: the magnet
  face is flat and slides past balls.
- **M's rings fold up only.** Fixed things below a ring are harmless; it folds over them (limit ~72°). Fixed things
  above a rising ring jam it.
- **Extra balls are fine.** The clock needs ≥ 1 ball per 2 s on average; extras go to the overflow toys.
- **When M is high, nothing sits behind a pit's back edge.** A pit hung from F needs its own low lip in front of the
  cup plate. Button heads on the cup plate stand to y 25.72; the cup plate face is at y 27.37.

## Only assumed (never measured)

- Pendulum period (~1.95 s is a simple-pendulum estimate).
- F beam length 1000. Rings per lane 20 (from my log, not counted on the rig).
- The 2020 slot dimensions (6.2 opening, 6.1 deep).
- The magnet outline: traced from a photo at about ±1 mm.
- Magnet strength through ply (sims wanted 40–60× ball weight).

## Where I went wrong (so the next session doesn't)

- **f73 and f75**: parts that couldn't mount. The magnet plate had nothing on M to bolt to; the gate was finicky,
  with lever, cam, pawl and long tabs with nothing holding the base. I designed whole mechanisms in sims and red
  team passes, never asking how each part attaches to what Alex has built.
- **f79 and f80 (dip pit / W hopper)**: same mistake. Clever geometry (sloped tabs, angled guides, a tall thin
  ear up F's wall) with no sense of how it hangs, how stiff it is, or how Alex would tune it. Don't cut either one.
- **I kept asking for measurements of things that are adjustable.** Alex: everything is adjustable; stop.
- **I kept proposing whole systems.** Alex wants one part at a time, and modular, tinkerable pieces (slots, bolt
  patterns, extrusion) to experiment with. Not finished mechanisms.
- **I reasoned from old design files instead of the built rig.** Ask for a photo of the area first, or look at the
  ones already sent.

## How Alex works (follow this)

- Simple and modular beats clever. Use 2020/1515 extrusion, plates with M3/M5 slots and stock hardware. Build
  nondestructively so every piece can be moved and re-tried.
- One part at a time. Before laying anything out, say in a sentence what it bolts to, then sketch.
- mm only. M3 holes and slots 3.0, M5 5.0. Ply3 (2.63). Laser area 400 × 300, stock 300 × 300. G-code names ≤ 40 characters.
  `marbles/gcode` is gitignored, so send `.nc` files to Alex directly.
- Visuals over prose. Short status every ≤ 5 minutes on long tasks.
- Never ask about magnet strength. Ball size (19.05, 200 bought) and the D20 ring are fixed.

## Open, for whoever picks it up

- **A feed source onto the pendulum.** Alex's direction: a small dip hopper carried on the pendulum (on F), with
  the magnets dipping into a single layer of balls along the front of the rig, ≥ 8 waiting. Build it as modular
  tinker parts (extrusion plus slotted plates), not a finished design.
- Hook up the lift link on the flipped rig (behind F, between the join plates).
- Refilling the onboard hopper from overflow or the clock's return.

## Files

- `PARAMS.md`: critical numbers (kept current).
- `m_magsec.py`, `m_magsec_gcode.py`: f77 (works).
- `wall_test.py`: the lift's real geometry and cycle sim. `lift_ends.py`: link math (`E_LINK`).
- `m_magnet_mj.py`: MuJoCo magnet/queue model (it uses the wrong E 192 / tan; fix it before reuse).
- Not recommended: `m_gate*.py` (f75), `pit_parts.py` (f79), `dip_w*.py` (f80).
- Log: `makeitso.log.md` (gitignored, local only).
