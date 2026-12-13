#!/usr/bin/env python3
"""Three views of rig_bottom.scad side by side (M at mid-stroke; the keeper-side view with M's keeper hidden).
    python3 marbles/clock/rig_bottom_render.py   # -> marbles/views/rig_bottom.png"""
import subprocess, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
SCAD = HERE / "rig_bottom.scad"
OUT = HERE.parent / "views" / "rig_bottom.png"
VIEWS = [("from the keeper side (-y), M's keeper on", "-330,-620,300,0,0,110", "true"),
         ("same, M's keeper hidden", "-330,-620,300,0,0,110", "false"),
         ("from F's keeper side (+y)", "330,620,300,0,0,110", "true")]
with tempfile.TemporaryDirectory() as d:
    tiles = []
    for i, (lab, cam, keep) in enumerate(VIEWS):
        png = Path(d) / f"v{i}.png"
        subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(png), f"--camera={cam}", "--imgsize=800,900", "--projection=p",
                        "--colorscheme=Tomorrow", "-D", f"show_keeper_m={keep}", str(SCAD)], check=True, capture_output=True)
        lp = Path(d) / f"l{i}.png"
        subprocess.run(["convert", str(png), "-gravity", "north", "-pointsize", "26", "-annotate", "+0+14", lab, str(lp)], check=True)
        tiles.append(str(lp))
    subprocess.run(["convert", *tiles, "+append", str(OUT)], check=True)
print(OUT)
