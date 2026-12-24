# Disc lift: hand-off sims (2026-12-24)

Magnet force is a guessed point-pull law, F0 * (d0/d)^4, with F0 swept from 2 to 8 N (the pull with the ball sitting on the magnet). Drive: 1/8 rev per 1 s swing, then still for 1 s. Bench only: no pendulum motion yet.

## Coplanar meshing discs (disc_handoff_mj.py, disc_bench.py)

- At RM 85 the two magnet tracks are 30 mm apart at the mesh. Every ball was lost, with or without a ramp stripper.
- At RM 90 (20 mm apart) with a ramp stripper, it works only in a phase window (upper disc 5–20° behind) and only at F0 ≥ 2–4 N.
- To reach RM 90 the magnets have to sit in the teeth zone. Shelved.

## Alex's shelf version (disc_shelf_mj.py, disc_shelf_layout.py)

The layout:
- discs sit on alternate sides of the 2020, with 40 mm between the inner faces;
- the 2020 face strips the ball, and a shelf holds it;
- the next disc picks it up;
- the stack pitch is 168.7, the strip point is at x 19.5, and all discs turn the same way.

Results:
- shelf_sweep1.txt: phase 0, 11 or 33°, or a level shelf, mostly fails. Phase 22.5° with the shelf tilted 5–10° toward the next disc works.
- shelf_sweep2.txt: with a 10° tilt, phase 16–29° is clean at F0 2, 4 and 8 N (3/3 balls in every run). With a 7° tilt it fails at 16° and 2–4 N.
- Peak load on the 2020 face is ≈ 0.7·F0; on the shelf it is ≤ 2 N.

Not yet tested:
- pendulum sway;
- the real magnet field (HDD magnet pairs);
- the gear-tooth or belt-tooth phase steps.
