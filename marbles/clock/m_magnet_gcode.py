#!/usr/bin/env python3
"""G-code for the magnet-on-M feeder bench kit (validated parts only; the tipper is NOT in it yet).
    python3 marbles/clock/m_magnet_gcode.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401
import quickplate  # noqa: E402
import ala_carte  # noqa: E402
import m_magnet_parts as MP  # noqa: E402

out = HERE.parent / "parts" / "m_magnet"
out.mkdir(parents=True, exist_ok=True)
files = []
for nm, (g, n, note) in MP.outlines().items():
    f = quickplate.save_part(out / f"{nm}.json", g, name=nm)
    files += [f] * n
for p in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "f70_magfeed_bench", verbose=False):
    print(f"{p.name} ({len(p.name)} ch): ~{ala_carte.cut_time(p):.1f} min")
