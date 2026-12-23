#!/usr/bin/env python3
"""G-code for the magnet-on-M feeder with the M-driven gate (all cut parts: pk5 queue end + M extension, pk6 gate).
    python3 marbles/clock/m_gate_gcode.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401
import quickplate  # noqa: E402
import ala_carte  # noqa: E402
import m_gate_parts as GP  # noqa: E402
import m_magnet_parts as MP  # noqa: E402

out = HERE.parent / "parts" / "m_magnet"
out.mkdir(parents=True, exist_ok=True)
files = []
for nm, (g, n, note) in MP.outlines().items():
    files += [quickplate.save_part(out / f"{nm}.json", g, name=nm)] * n
prts, _ = GP.parts()
for nm, plane, poly, w, mob in prts:
    if nm.startswith("roller"):
        continue
    stem = "pk6_cspacer" if nm.startswith("pk6_cspacer") else nm
    f = out / f"{stem}.json"
    if stem == "pk6_cspacer" and f.exists() and nm != "pk6_cspacer0":
        files.append(files[-1]); continue
    files.append(quickplate.save_part(f, poly, name=stem))
for p in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "magfeed_gate", verbose=False):
    print(f"{p.name} ({len(p.name)} ch): ~{ala_carte.cut_time(p):.1f} min")
