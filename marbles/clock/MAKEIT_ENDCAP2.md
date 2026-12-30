# /makeit: 2-ball magnet end cap for a 2020 arm (2026-12-30)

## What's made (`endcap2.py`, `views/endcap2.png`)
**Plate and stack.** 120 × 80, all plies parallel to the beam's faces toward and away from F. Front to back:

| Ply | Count | What it does |
|---|---|---|
| G guard (f148) | 2 | **only on the arm that dips into the basket.** Stadium slot (19.6 × 38.7) that holds exactly the 2 balls; 10.0 pockets over the bracket-screw heads |
| C front (f145) | 1 | on the F-side face, 2 × M5.0 into the slot; the two 12 cups; the 6.0 bracket holes |
| S spacer (f146) | 0–2 | sets the magnet gap. **k=3 is too weak** |
| W window (f147) | 7 − k | CLOSED window that holds the bracket, magnet, nuts and B's tabs |
| C back (f145) | 1 | the same part again on the far face, 2 × M5.0 |

- **Ties.** 7 tie M5s (beside the beam end and at the tip) clamp the block. Put a ~1.6 mm shim under the tie nuts: 7 fillers are 18.41 mm against the beam's 20.
- **Clearance toward F.** One ply (2.63) plus the heads, or 3 plies (7.9) with the guard. Everything else sits inside the beam's own 20 mm.
- **Both brackets fit.**
  - Measured from your photos, the long-span hole pair is 51.8 on A and 51.8 on B (the red team got 51.75 / 51.93). The 6.0 holes cover 50.8–52.8.
  - The magnet and the ball row are turned 40° from square-across (you said any angle is fine). That's what lets 80 wide hold B in a closed window. Square-across would need 100.
  - Both balls sit over the magnet arc on A and on B (red-team overlays).
- **Gap and cup numbers.**

  | Spacers k | Ball-to-magnet gap (mm) |
  |---|---|
  | 0 | 0.50 |
  | 1 | 3.13 |
  | 2 | 5.76 |

  - A seated ball sticks out 16.92 from C.
  - The cup hole is in every layer except W, whose window already covers it.
- **Cut times** (one file per part):

  | File | Part | Cut time |
  |---|---|---|
  | f145 | C | ~2.5 min |
  | f146 | S | ~2.5 min |
  | f147 | W | ~2.8 min |
  | f148 | G | ~2.6 min |

  Per cap: 2 × C, k × S, (7 − k) × W, plus 2 × G for the dip arm. Rev 1/2 files f139–f144 are deleted (superseded).

## Red team found, and what I changed
- **BLOCKER, dip pickup: magnetized steel becomes pickup points.**
  - The bracket screws carry the magnet's flux, so their heads grab balls.
  - Use **A2 stainless (or brass/nylon) M5 for the 2 bracket screws and the 3 tip ties**.
  - The guard also covers the bracket heads.
- **BLOCKER: the open-sided window exposed the bracket.** The window is now closed, with 7.1 of wood at the sides. That forced the plate back to 80 wide.
- **BLOCKER: nothing limited the pickup to 2 balls.**
  - The guard slot fits exactly 2 balls, so nothing can sit between or beside the cups.
  - It also widens the comb window from 2.1 to 7.4 mm: a seated ball's top is at 16.92, a stray lying on the guard at 24.31.
  - **Put a fixed comb ~20 mm off the C face where the cup leaves the basket.** It scrapes chains and strays and passes the two seated balls.
- **MAJOR: the bracket has no standoff.** The magnet (~4 mm) sits between the bracket plate and C/S. **Put a jam nut (4.0) on each bracket screw against C/S as the standoff** before the bracket, or tightening bends the bracket.
- **MAJOR: the two beam T-nuts collided.** They're now 14 apart (u −20 / −6); the end one stops 0.5 short of the beam end.
- **MAJOR: strip edge.** F or the shelf lip must stay ≥ 3.5 off the C face (head height) if there's no guard. With the guard the face is flush except for the tie and beam heads.
- **MINOR.** The photo-15 scale is fixed (14.25 px/mm). k=3 is flagged as too weak (~0.65 N needed per ball at 1.9 g).

## Unresolved, ruthlessly
1. **Not simulated.** There's no model of a basket dip, chaining, or 2-ball strip/pickup. Fit-test with real balls: dip into a pile, then pass the comb.
2. **B's tabs.** The bend angle is unverified. They must fit the window depth: 18.4 at k=0, 13.1 at k=2. Check on the real bracket.
3. **Magnet pole position is estimated (±1.5).** The arc's centre sits 3.1–6.2 off the hole line; the cups are at 4.7. If a ball sits on the pole line instead of a pole, try k=0 first.
4. **The beam's M6 end hole is unused.** These plies lie parallel to the beam's axis; using it would need a tabbed end ply.
5. **The cap is bigger than you asked for (120 × 80).** It's set by B's 81 mm span in a closed window. An A-only cap could be about 100 × 80.
6. **Shelf for 2 balls (yours).** It needs to be 2 balls deep along the swing direction. With the row turned 40°, the two balls land offset by about 12 mm along the arm direction.
