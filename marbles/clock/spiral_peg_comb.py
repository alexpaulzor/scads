#!/usr/bin/env python3
"""Peg comb for winding the wire spiral's stair supports (replaces the slot jig): a ply3 strip as wide as a 1515 beam,
M3 holes on its centre line. Screw a long M3 up through each hole into a T-nut in the beam: a comb of pegs.
Two strips, two beams, the combs FACING each other (one beam turned over above the other) and the second strip turned
END FOR END with its ends flush with the first: the two combs' screws interleave in one row, alternately OFF_AB and
PITCH - OFF_AB apart. Wind the wire round them alternately: the stair comes out STEP x RISE every time.

The pegs sit INSIDE each bend, set back (peg + wire) / 2 from both runs, so the wire's runs land on the stair's lines.
The two combs' rows are SKEW apart (0.77 for M3 + 2.05 wire): close enough to share the beam's centre line.
    python3 marbles/clock/spiral_peg_comb.py      # part file -> quickplate (2 copies) -> quickcut
"""
import math
import sys
from pathlib import Path

from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401
import quickplate  # noqa: E402

STEP, RISE = 12.7, 10.0          # the stair (across x down per lap)
PEG, WIRE = 3.0, 2.05            # M3 screw shank, wire
W, L = 15.0, 200.0               # strip = a 1515 beam's width
HOLE = 3.1
MARGIN = 5.0

PITCH = math.hypot(STEP, RISE)                                   # along each comb
o = PEG / 2 + WIRE / 2
u = (STEP / PITCH, -RISE / PITCH)
a0 = (STEP - o) * u[0] + (-o) * u[1]                             # first right-turn peg, along the diagonal
b0 = (STEP + o) * u[0] + (-RISE + o) * u[1]                      # first left-turn peg
OFF_AB = b0 - a0                                                  # comb B's pegs this far along from comb A's
SKEW = abs(((STEP + o) * RISE / PITCH + (-RISE + o) * STEP / PITCH) - ((STEP - o) * RISE / PITCH + (-o) * STEP / PITCH))

# holes x0 + k*PITCH; turned end for end (ends flush) they sit at L - x0 - k*PITCH: make that x0 + OFF_AB (mod PITCH)
n = math.floor((L - OFF_AB - 2 * MARGIN) / PITCH)
x0 = (L - OFF_AB - n * PITCH) / 2
xs = [x0 + k * PITCH for k in range(int((L - MARGIN - x0) / PITCH) + 1)]
assert xs[0] >= MARGIN - 1e-9 and xs[-1] <= L - MARGIN + 1e-9

strip = box(0, 0, L, W).difference(unary_union([Point(x, W / 2).buffer(HOLE / 2, 32) for x in xs]))
arrow = [[(2.0, W / 2), (x0 - 2.5, W / 2)], [(x0 - 4.5, W / 2 + 2.5), (x0 - 2.5, W / 2), (x0 - 4.5, W / 2 - 2.5)]]   # etched at the x0 end

if __name__ == "__main__":
    turned = sorted(L - x for x in xs)
    print(f"pitch {PITCH:.3f}; comb B {OFF_AB:.3f} along from comb A (then {PITCH - OFF_AB:.3f}); rows {SKEW:.3f} apart")
    print(f"{len(xs)} holes from {xs[0]:.3f} to {xs[-1]:.3f}; strip turned end for end: holes at {turned[0]:.3f} .. -> "
          f"interleaved gaps {sorted(set(round((t - x) % PITCH, 3) for t in turned for x in xs[:1]))}")
    part = quickplate.save_part(HERE.parent / "parts" / "spiral_peg_comb.json", strip, name="peg comb", etch=arrow)
    quickplate.plate([part, part], (300, 290), "ply3", HERE.parent / "gcode", "spiral_peg_combs", rot_step=90)
