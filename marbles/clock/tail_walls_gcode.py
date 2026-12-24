#!/usr/bin/env python3
"""G-code for one 100 mm tail-ring wall set: F (both lanes) + M (both lanes), 8 rings (tail_walls.py)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401  (puts quickplate on the path)
import quickplate  # noqa: E402
import ala_carte  # noqa: E402
import tail_walls as TW  # noqa: E402

prt, p = TW.parts()
bad = [t for ok, t in TW.checks(p, prt) if not ok]
if bad:
    sys.exit("checks failed: " + "; ".join(bad))
out = HERE.parent / "parts" / "tail_walls"
out.mkdir(parents=True, exist_ok=True)
files = []
for nm, (g, n, note) in prt.items():
    files += [quickplate.save_part(out / f"{nm}.json", g, name=nm)] * n
for pl in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "tail_walls100", verbose=False):
    print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
