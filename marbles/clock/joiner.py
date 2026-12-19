#!/usr/bin/env python3
"""Joiner plates: two 2020s into a 2040 (Alex, 2026-12-19). 40 x 60 ply3, a 2 x 3 grid of 5.0 holes on 20 centres,
10 in from the edges. 2 per beam, 3 beams (M and both F's): 6.

    python3 marbles/clock/joiner.py   # -> marbles/gcode/f<N>_joiners_*.nc (+ cut time)
"""
import sys
from pathlib import Path

from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401
import quickplate  # noqa: E402
import ala_carte  # noqa: E402

W, L, PITCH, EDGE, HOLE, N = 40.0, 60.0, 20.0, 10.0, 5.0, 6


def joiner():
    holes = [Point(EDGE + i * PITCH, EDGE + j * PITCH).buffer(HOLE / 2, 48) for i in range(2) for j in range(3)]
    return box(0, 0, W, L).difference(unary_union(holes))


def main():
    f = quickplate.save_part(HERE.parent / "parts" / "joiner.json", joiner(), name="joiner")
    for p in quickplate.plate([f] * N, (300, 290), "ply3", HERE.parent / "gcode", "joiners", verbose=False):
        print(f"{p.name}: ~{ala_carte.cut_time(p):.1f} min")


if __name__ == "__main__":
    main()
