#!/usr/bin/env python3
"""Four perspective views of pendulum_apparatus.scad (whole apparatus, at different points of the swing), 2 x 2.
    python3 marbles/clock/pendulum_apparatus_render.py   # -> marbles/views/pendulum_apparatus.png"""
import subprocess, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
SCAD = HERE / "pendulum_apparatus.scad"
OUT = HERE.parent / "views" / "pendulum_apparatus.png"
# (label, t, eye, centre)
VIEWS = [("front, at rest", 0.0, (3900, 250, 900), (0, 0, 620)),
         ("front-left, at the +Y end", 0.25, (2700, -2500, 1900), (0, 60, 600)),
         ("back-right (wall side), at the -Y end", 0.75, (-2500, 2700, 1600), (0, -60, 600)),
         ("bottom close-up from the front-right, at rest", 0.0, (560, 760, 430), (-20, 0, 150))]
with tempfile.TemporaryDirectory() as d:
    d = Path(d); tiles = []
    for i, (lab, t, eye, c) in enumerate(VIEWS):
        png = d / f"v{i}.png"
        r = subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(png), "--camera=" + ",".join(map(str, eye + c)),
                            "--imgsize=1000,1150", "--projection=p", "--colorscheme=Tomorrow", "-D", f"t_fixed={t}", str(SCAD)],
                           check=True, capture_output=True, text=True)
        if i == 0:
            print(*[l for l in (r.stderr + r.stdout).splitlines() if "ECHO" in l])
        lp = d / f"l{i}.png"
        subprocess.run(["convert", str(png), "-gravity", "north", "-pointsize", "34", "-annotate", "+0+18", lab, str(lp)], check=True)
        tiles.append(str(lp))
    subprocess.run(["montage", *tiles, "-tile", "2x2", "-geometry", "+6+6", "-background", "#ddd", str(OUT)], check=True)
print(OUT)
