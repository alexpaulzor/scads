#!/usr/bin/env python3
"""Views of rig_bottom.scad side by side: F's keeper side (KP08, shaft, link), M's keeper side (where the entry goes), and a
plan from above cut at z 60 (all with the sweep ghosts of the KP08 / shaft / SK8 / link).
    python3 marbles/clock/rig_bottom_render.py   # -> marbles/views/rig_bottom.png"""
import subprocess, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
SCAD = HERE / "rig_bottom.scad"
OUT = HERE.parent / "views" / "rig_bottom.png"
VIEWS = [("F's keeper side (+y): KP08, shaft, link", "300,520,230,0,20,50", {"show_keeper_m": "true"}),
         ("M's keeper side (-y): clear for the entry", "-300,-520,230,0,-20,50", {"show_keeper_m": "true"}),
         ("plan from above, cut at z 60", "0,15,420,0,15,0", {"cut_z": "60"})]
with tempfile.TemporaryDirectory() as d:
    tiles = []
    for i, (lab, cam, defs) in enumerate(VIEWS):
        png = Path(d) / f"v{i}.png"
        args = sum((["-D", f"{k}={v}"] for k, v in defs.items()), [])
        r = subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(png), f"--camera={cam}", "--imgsize=800,900", "--projection=p",
                            "--colorscheme=Tomorrow", *args, str(SCAD)], check=True, capture_output=True, text=True)
        if i == 0:
            print(*[l for l in (r.stderr + r.stdout).splitlines() if "ECHO" in l])
        lp = Path(d) / f"l{i}.png"
        subprocess.run(["convert", str(png), "-gravity", "north", "-pointsize", "26", "-annotate", "+0+14", lab, str(lp)], check=True)
        tiles.append(str(lp))
    subprocess.run(["convert", *tiles, "+append", str(OUT)], check=True)
print(OUT)
