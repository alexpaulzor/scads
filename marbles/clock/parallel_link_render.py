#!/usr/bin/env python3
"""Render parallel_link_rig.scad as an animated GIF (iso + side view side by side).
    python3 marbles/clock/parallel_link_render.py   # -> marbles/views/parallel_link_rig.gif"""
import subprocess, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
SCAD = HERE / "parallel_link_rig.scad"
OUT = HERE.parent / "views" / "parallel_link_rig.gif"
N = 24
CAMS = {"iso": "0,0,600,62,0,35,3900", "side": "0,0,600,90,0,90,3600"}
with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    for i in range(N):
        for k, cam in CAMS.items():
            subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(d / f"{k}{i:03d}.png"), f"--camera={cam}",
                            "--imgsize=600,800", "--projection=o" if k == "side" else "--projection=p",
                            "--colorscheme=Tomorrow", "-D", f"t_fixed={i / N}", str(SCAD)], check=True, capture_output=True)
        subprocess.run(["convert", str(d / f"iso{i:03d}.png"), str(d / f"side{i:03d}.png"), "+append", str(d / f"f{i:03d}.png")], check=True)
    subprocess.run(["convert", "-delay", str(int(200 / N)), "-loop", "0", *sorted(str(p) for p in d.glob("f*.png")), str(OUT)], check=True)
print(OUT)
