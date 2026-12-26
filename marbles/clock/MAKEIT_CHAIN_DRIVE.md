# /makeit: #40 chain drive for the lever lift (2026-12-26)

## Verdict on the premise ("only if genuinely better than the 2020 linkage")
Yes, but only as a RIGID drive: the 26T bolted to the top arm, no end stops.
- With hard stops, the arm starts and stops abruptly, and balls are dropped (sprocket1.txt). The 2020 rod linkage is worse: near its dead centres it slams into the stops (~22 rad/s by analysis).
- Rigid, the arm angle follows the swing smoothly (zero speed at the swing ends).
- Sim with the real taut-chain mapping and the pendulum-frame accelerations (rho 246, 2 arms, F0 4 and 8 N): 3/3 delivered for swings of 18–23° (17° and 24° lost). That's −10%/+15% around a nominal 20° (chain_grid_signfix.txt).

## Parts (ply3, a la carte)
| file | part | per set | size | time |
|---|---|---|---|---|
| f109 | 26T tooth layer | 3 | 111x110 | ~4.2 min |
| f110 | 26T cap | 2 | 61x61 | ~1.2 |
| f113 | 26T hub (spare, swap for a tooth layer if tight) | 1 | 74x74 | ~1.4 |
| f111 | 15T tooth layer | 6 (2 idlers) | 66x66 | ~1.4 |
| f112 | 15T cap | 4 | 48x48 | ~0.9 |
| f114 | 15T hub (spare) | 2 | 48x48 | ~1.0 |

- **Stacks:** cap + 3 tooth layers + cap, around a 608.
- **Bolts:** M5x25 at r21 on the 26T; M3x20 on the 15T.
- **26T to the arm:** round D8 M5 standoffs at the two r41 holes on the slot chord, ≥ 9 mm from the tooth face, socket-head bolts, NO washers at r41. The KP08 needs ~4 mm of washers so its bore sits 29 off the 2020's centreline.

## Layout (chain_drive_layout.py, chain_kin.py)
- **Chain line:** held by the frame at r 246 from the pendulum pivot.
- **Ends:** left end bolted rigidly; right end on a spring preloaded ≥ 25 N, which takes up ≤ 7.2 mm. Both ends must swivel (±12°).
- **26T (= top arm pivot):** x 30, 306.5 below the pivot.
- **15T idlers:** on F at (−68.8, −267.8) and (119.4, −249.4) (r 276.5, ±20° from the 26T's line).
- **Arm turn:** +89.9 / −84.0° at ∓20° swing. Wraps: 30–49° on the idlers, 157° on the 26T.
- **Lift:** ~1047 with 2 arms (pitch 517.3). The top drop is ~54 below the pivot; the hopper is ~1088 below.

## Unresolved (ruthless)
1. **Fit test first:** 3 tooth layers = 7.89 vs the chain's 7.92–7.95 inner width (~0 float; ply ±0.1).
   - Cut one 15T stack and try it on your chain.
   - If it's tight, swap a tooth layer for the hub (5.26 of tooth, ~2.7 float).
2. **Axial stack-up NOT designed/checked:** idler brackets, chain plane (y ~+51, on the top arm's side), crossed link (~y 80).
   - The left idler sits INSIDE the top arm's sweep, so its bracket must come from outboard, through the arm's clear zone (+x side beyond ~110 from the arm pivot).
3. **Bearing:** KP08 + 608 on one rod, bolted together, is over-constrained. Pick one. Recommendation: keep the KP08 and leave the 608 out of the 26T (its seat just clears the rod), so the standoffs locate it.
4. **Magnet strength:** the sim needs F0 ≥ ~4 N; at 2 N only 20° works. Fewer spacer plies = stronger.
5. **Energy:**
   - The chain spring (~0.135 J out and back per half-swing) and chain friction (~0.1 J per half-swing) load the pendulum, vs 0.29 J per ball lifted.
   - The arm's inertia reflected to the pendulum is ~19× (gain²).
   - None of this is in the sim: the arm motion is prescribed.
6. **Swing amplitude** must stay within 18–23°. Nothing yet regulates it.
7. **Estimates:** chain plate height 12.0 (ANSI nominal); KP08 dims.
8. **Idler 13T → 15T:** at 13T the caps can't keep 4 mm of wood around an M3 inside the chain plates. 14T fails too.
9. **The lower arm follows by a rigid crossed link** (exact at the ends, ~13° off mid-stroke). Its parts aren't designed yet.

## Red team
- **Pass 1:** found the flanges hitting the chain, the two-bungee non-rigidity, mis-placed idlers, the missing pendulum forces. All fixed.
- **Pass 2:** found a pendulum sign error (fixed, window re-swept), the r41 hardware clearance (rule added), the no-float risk (spare hubs added).
- **Open disagreements:** none on the parts. Items 1–6 above are open by nature (they need your hardware, or the stack-up design).

## Rev 3 (Alex, after the report)
- **26T:** solid (no windows), with a full 20 mm grid of M5.0 (12 holes at r 20 / 28.3 / 40). New G-code: f115 layer (~3.0 min), f116 cap (r 35, ~1.6), f117 hub (~1.6). They supersede f109, f110 and f113.
- **The caps hold the 608:** 14 mm bore on the outer race, bolted by the 8 inner grid M5s. The 26T needs no M3s.
- **The 15T is too small for a 20 mm M5 grid:** a hole at r 20 would leave 3.9 mm to the seat bottom. It keeps its 3 × M3 + caps (f111, f112, f114 unchanged).
- **Bearing:** the top arm runs on the 26T's own 608 (no KP08). Bolt the 2020 to any grid row on M5 standoffs ≥ 9 mm. A second identical stack on the far side of the beam gives a two-bearing hub, if needed.
- **Hardware at r 40:** washers / socket heads / round standoffs all clear the link plates by ≥ 1.1 (checks).
