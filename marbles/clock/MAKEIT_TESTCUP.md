# /makeit: magnet test cup on the 2020 pendulum (2026-12-31)

**Question it answers:** does a magnet cup grab 19.05 balls out of a loose bag at ~1.06 m/s, the chain cups' speed (LIFT_CATALOG section 7)?
Files: `test_cup.py`, `test_cup.scad`, `views/test_cup.png`. One-off jig: not run through `validate/`.

| File | Part | Size | Cut |
|---|---|---|---|
| f149 | K carrier | 80 x 80 | 2 |
| f150 | W window + grinding gauge | 80 x 40 | 4 (use 3; the 4th if the magnet is thicker) |
| f151 | S solid | 80 x 40 | 1 |
| f152 | C1 one-ball face | 80 x 40 | 1 |
| f153 | C2 two-ball face | 80 x 40 | 1 |

IDs f149-f153 were assigned by hand: the ledger on cnc_vibes main stops at 72, the docs here reach f148.

## Build
1. Grind the bracket with straight cuts, ~1 inside W's window. Screw it to S to check the position: keep the 51.8 hole pair.
2. Stack K K W W W S C. **Pack card behind the bracket until it stands slightly proud of W**, so the magnet is pressed onto S.
3. 6 x M3 x 25: 4 corners + 2 through the bracket. Heads in front, nuts behind K. Stainless, brass or nylon, at least for the bracket pair. Leave the edge-midpoint holes empty.
   The bracket-hole pair goes toward the beam. K's face grain runs up the beam (it's square: mark it).
4. 2 x M5 x 10 through K's centreline holes into the 2020's slot.
5. To swap faces: tape W + bracket + card + S together first, because all six M3s hold everything. K can stay on the beam.

## Test
- The cup's lowest edge is 1041 below the beam's top end. The frame pivot is ~1063 up, so pivot the beam ~100 down from its top.
- Strap 1-2 kg low on the beam first, or it may stall in the marbles.
- Swing slowly once: it must clear the frame and floor. Foam on anything it could hit.
- Time 10 swings with the weight on. Pull back 169 x period (s) mm: ~304 at 1.8 s.
- Start with a shallow pool. Film it.
- Count balls in the cup and balls stuck elsewhere separately. If C1 misses, take S out (ball-to-magnet 3.13 -> 0.50).

## Red team
- BLOCKER, magnet floated in the window (pull roughly halves by its estimate): card packing.
- MAJOR, two-ball face was turned 90 deg from the chain cup's pickup: carrier redrawn, 140 x 40 -> 80 x 80, cup across the beam.
- MAJOR, floor clearance / 2 s period assumed / light beam stalls / magnetised steel screws: in the steps above.
- Second pass: no objection to cutting; its five minor wording points are in the steps above.
- Open: magnet outline and thickness are not recorded (W is the gauge, card takes up depth). Seven cut layers, for this test only. K has no M5 at two edge midpoints, W none (the window is there).
