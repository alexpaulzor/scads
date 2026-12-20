#!/usr/bin/env python3
"""Rings-on-walls cut parts, one 200 section (4 rings a lane): kits sized for scrap.

    fwall: F wall inner + outer + 1 strip   (two per section, one per F: the left one is the same part turned over)
    mwall: M wall inner + outer + 2 strips  (one per section, both lanes)
    ties:  2 back ties + M's 2 end caps    (back ties: 4 along a 400 F, so this file twice; the caps only need one set)

    python3 marbles/clock/wall_parts.py   # -> marbles/gcode/f<N>_{fwall,mwall}_*.nc (+ cut time)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401
import quickplate  # noqa: E402
import ala_carte  # noqa: E402
import wall_test as Wt  # noqa: E402

KITS = {"fwall": [("fwall_in", 1), ("fwall_out", 1), ("wstrip", 1)],          # cut twice per section (one per F)
        "mwall": [("mwall_in", 1), ("mwall_out", 1), ("wstrip", 2)],          # once per section
        "ties": [("ftie", 2), ("mend", 2)]}                                   # 2 back ties a section + M's 2 end caps


def main():
    ps = Wt.wall_parts()
    d = HERE.parent / "parts" / "walls"
    f = {k: quickplate.save_part(d / f"{k}.json", g, name=k) for k, g in ps.items()}
    if "--parts-only" in sys.argv:
        return
    only = next((a.split("=")[1].split(",") for a in sys.argv if a.startswith("--only=")), None)
    for kit, items in KITS.items():
        if only and kit not in only:
            continue
        for p in quickplate.plate([f[k] for k, n in items for _ in range(n)], (300, 290), "ply3",
                                  HERE.parent / "gcode", kit, verbose=False):
            print(f"{p.name} ({len(p.name)} ch): ~{ala_carte.cut_time(p):.1f} min")


if __name__ == "__main__":
    main()
