#!/usr/bin/env python3
"""G-code for the dip pit (pit_parts.py).   python3 marbles/clock/pit_gcode.py"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401  (puts quickplate on the path)
import quickplate  # noqa: E402
import ala_carte  # noqa: E402
import pit_parts as PP  # noqa: E402

out = HERE.parent / "parts" / "pit"
out.mkdir(parents=True, exist_ok=True)
prt, plan, p = PP.parts()
files = []
for nm, (g, n, note) in prt.items():
    files += [quickplate.save_part(out / f"{nm}.json", g, name=nm)] * n
for pl in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "dip_pit", verbose=False):
    print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
