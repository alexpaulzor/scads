#!/usr/bin/env python3
"""G-code for one 100 mm tail-ring section set: F (both lanes) + M (both lanes), 8 rings (tail_section.py)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401  (puts quickplate on the path)
import quickplate  # noqa: E402
import ala_carte  # noqa: E402
import tail_section as TS  # noqa: E402

prt, p, r = TS.parts()
bad = [t for ok, t in TS.checks(p, prt, r) if not ok]
if bad:
    sys.exit("checks failed: " + "; ".join(bad))
out = HERE.parent / "parts" / "tail_section"
out.mkdir(parents=True, exist_ok=True)
files = []
for nm, (g, n, note) in prt.items():
    files += [quickplate.save_part(out / f"{nm}.json", g, name=nm)] * n
for pl in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "tail_sec100", verbose=False):
    print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
