# /makeit: magnet chain cup, #40 link mount (2026-12-31)

One cup of LIFT_CATALOG section 7 (C7). It bolts to one chain link with 2 x M3 on the 12.7 pitch. The first one also answers: does it grab 19.05 balls out of a loose bag at ~1.06 m/s? **Alex's rule: no test-only parts.** He sorts out what holds it for the test.
Files: `chain_cup.py`, `chain_cup.scad`, `views/chain_cup.png`.

| File | Part (all 80 x 40) | Cut per cup |
|---|---|---|
| f154 | K back: chain holes +-6.35 | 1 |
| f150 | W window + grinding gauge | 3 (+1 spare for a thicker magnet) |
| f151 | S solid | 1 |
| f152 | C1 one-ball face | 1, or C2 |
| f153 | C2 two-ball face | 1, or C1 |

f149 (80 x 80 carrier for the 2020) is WITHDRAWN: single-use. f150-f153 are unchanged. IDs f149-f154 were assigned by hand: the ledger on cnc_vibes main stops at 72.

## Build
1. Grind the bracket with straight cuts, ~1 inside W's window. Screw it to S to check: keep the 51.8 hole pair.
2. 2 x M3 x 30 through K's middle holes, heads on the window side, two plain nuts on each behind K. Tighten: they're now fixed studs, and the nuts hold K clear of the neighbouring chain pins.
3. Stack K W W W S C with the bracket inside. The stud heads and card behind the bracket press the magnet onto S; card slightly proud of W.
4. 6 x M3 x 20 (x 25 with the 4th W): 4 corners + 2 through the bracket. **Heads on the chain side**, nuts on the ball side. Stainless, brass or nylon, at least the bracket pair. Leave the edge-midpoint holes empty.
5. The studs replace two pins of one outer link. Nyloc on the far side, snug, so the link still turns freely.

## Test
- Pull back 169 x period (s) mm at the cup for 1.06 m/s (~304 at 1.8 s). Time 10 swings first. 80 side along the swing.
- Shallow pool to start. Count balls in the cup and balls stuck elsewhere separately. If C1 misses, take S out (ball-to-magnet 3.13 -> 0.50).

## Open
- K and the chain mount came after the two red-team passes; checked only by `chain_cup.py`'s own checks.
- Chain plate face at 7.3 from the centreplane is an ANSI-based estimate. M3 in a #40 bushing (pin ~3.97) has ~1 of slop, so the cup can rock a little.
- The M3 x 30 tails end up to ~15.4 from the chain centreplane on the far side: the pendulum and sprocket hardware must stay clear of that.
- Magnet outline and thickness are not recorded: 6.24 of depth with 3 W, 8.87 with 4.
