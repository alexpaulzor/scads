#!/usr/bin/env python3
"""G-code for M's bottom wall section, magnet version (m_magsec.py): inner + outer ply + cup plate, one of each.
    python3 marbles/clock/m_magsec_gcode.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401  (puts quickplate on the path)
import quickplate  # noqa: E402
import ala_carte  # noqa: E402
import m_magsec as MS  # noqa: E402

out = HERE.parent / "parts" / "m_magsec"
out.mkdir(parents=True, exist_ok=True)
parts, mounts, zb = MS.section()
files = [quickplate.save_part(out / f"{nm}.json", g, name=nm) for nm, g in parts.items()]
for p in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "magsec_265", verbose=False):
    print(f"{p.name} ({len(p.name)} ch): ~{ala_carte.cut_time(p):.1f} min")
