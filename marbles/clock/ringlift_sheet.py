#!/usr/bin/env python3
"""One ply3 sheet (300 x 290) that carries a complete ring-lift set, so the first sheet validates the whole design
and every further sheet is the same: more length, one more keeper, a spare set of ring tools.

  ring test section  4 face plates (M and F, both lanes; 200 long, 5 rings each) + their strips   (ring_test.py)
  keeper             1 plate, M's slide guide (3 keepers do any length)                   (keeper.py)
  ring tools         8 mandrel discs, jig top, jig core                                    (ring_tools.py)

Run those scripts first (they write the part files), then:

    python3 marbles/clock/ringlift_sheet.py   # -> marbles/gcode/f<N>_ringlift_sheet_*.nc
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401  (puts quickcut on the path)
import quickplate  # noqa: E402

P = HERE.parent / "parts"
FACE = json.loads((P / "ring_test/kit.json").read_text())        # parts per face (both strip layers)
KIT = ([P / f"ring_test/{k}.json" for k, n in FACE.items() for _ in range(4 * n)]
       + [P / "keeper/plate.json"]
       + [P / "ring_tools/mandrel.json"] * 8 + [P / "ring_tools/jig_top.json", P / "ring_tools/jig_core.json"])


def main():
    out = quickplate.plate(KIT, (300, 290), "ply3", HERE.parent / "gcode", "ringlift_sheet", verbose=False)
    assert len(out) == 1, "the set no longer fits one sheet"
    print(out[0])


if __name__ == "__main__":
    main()
