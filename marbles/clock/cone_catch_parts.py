#!/usr/bin/env python3
"""One cone stage's ply3 parts -> part files -> quickplate (nest) -> quickcut (G-code).
Parts (cone_catch_sketch.py): top ring (the cone hangs in it by its rim), collar top (notched), collar bottom,
O-ring + chute wall (middle guide), chute floor.
    python3 marbles/clock/cone_catch_parts.py               # one stage: marbles/gcode/cone_stage_<W>x<H>_ply3.gcode
    python3 marbles/clock/cone_catch_parts.py --stages 3    # 3 stages' parts, on as many 300 x 290 plates as it takes
"""
import argparse
import sys
from pathlib import Path

from shapely.geometry import Point
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from laser_parts import gcode  # noqa: E402,F401  (puts quickcut on the path)
import quickplate  # noqa: E402
import cone_catch_sketch as C  # noqa: E402

PARTS_DIR = HERE.parent / "parts" / "cone_stage"


def write_parts():
    floor, ring, posts = C.parts()
    holes = unary_union([Point(q).buffer(C.M3_R, 24) for q in posts])
    top, bottom, lip = C.collar()
    tr, shared, _, _ = C.top_ring()
    named = {"top_ring": (tr, "top ring"), "chute_floor": (floor.difference(holes), "chute floor"),
             "o_ring": (ring.difference(holes), "O-ring + chute wall"), "collar_top": (top, "collar top (notched)"),
             "collar_bottom": (bottom, "collar bottom")}
    return [quickplate.save_part(PARTS_DIR / f"{k}.json", g, name=n) for k, (g, n) in named.items()]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stages", type=int, default=1)
    ap.add_argument("--stock", default="300x290", help="W x H (Y stays under the 292 travel)")
    a = ap.parse_args()
    files = write_parts() * a.stages
    W, H = (float(v) for v in a.stock.split("x"))
    quickplate.plate(files, (W, H), "ply3", HERE.parent / "gcode", "cone_stage" if a.stages == 1 else f"cone_stages{a.stages}")
