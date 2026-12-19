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
       + [P / "keeper/plate.json"] * 2
       + [P / "ring_tools/mandrel.json"] * 8 + [P / "ring_tools/jig_top.json", P / "ring_tools/jig_core.json"])


TOOLS = ("mandrel", "jig_top", "jig_core")


def main():
    kit = KIT
    stem = "ringlift_sheet"
    only = next((a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--only=")), None)
    if only:                                # just the parts that changed since the last cut
        kit = [f for f in KIT if f"{f.parent.name}/{f.stem}" in only or (f.stem in only and "ring_test" in str(f))]
        stem = ("endstrips" if set(only) == {"strip_1_bottom", "strip_1_top"} else
                "keepers" if only == ["keeper/plate"] else "parts")
    elif "--no-tools" in sys.argv:            # Alex has the ring tools already: only the lift's own parts
        kit = [f for f in KIT if f.stem not in TOOLS or "ring_tools" not in str(f)]
        stem = "ringlift_parts"
    out = quickplate.plate(kit, (300, 290), "ply3", HERE.parent / "gcode", stem, verbose=False)
    assert only or len(out) == 1, "the set no longer fits one sheet"
    print(len(kit), "parts")
    for p in out:
        print(p)


if __name__ == "__main__":
    main()
