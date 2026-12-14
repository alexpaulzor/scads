#!/usr/bin/env python3
"""Views of rig_bottom.scad side by side: F's keeper side (KP08, shaft, link), M's keeper side (where the entry goes), and a
plan from above cut at z 60 (all with the sweep ghosts of the KP08 / shaft / SK8 / link).
    python3 marbles/clock/rig_bottom_render.py   # -> marbles/views/rig_bottom.png"""
import subprocess, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
SCAD = HERE / "rig_bottom.scad"
OUT = HERE.parent / "views" / "rig_bottom.png"
OUT_X = HERE.parent / "views" / "rig_bottom_exploded.png"
EXX = {"explode": "1", "show_sweep": "false", "s": "-17", "show_rig": "false", "show_link": "false"}
VIEWS_X = [("exploded, from the front-left", "0,-55,25,62,0,-35,1000", EXX),
           ("exploded, from the front-right", "0,-55,25,62,0,35,1000", EXX),
           ("exploded, from below front-right", "0,-55,20,118,0,30,1000", EXX)]
VIEWS = [("entry v2, from the keeper side, M down", "-330,-560,330,0,-40,30", {"s": "-17", "show_sweep": "false"}),
         ("same, M up (KP08 closes the crossing)", "-330,-560,330,0,-40,30", {"s": "17", "show_sweep": "false"}),
         ("plan from above, cut at z 70, M down", "-10,-45,470,-10,-45,0", {"cut_z": "70", "s": "-17"}),
         ("right rail end-on: floor overhang props it off the side plate", "30,-330,40,30,-60,30", {"s": "-17", "show_sweep": "false"})]
LEGEND = [("#2a9d8f", "2020"), ("#f4a3c0", "centre keeper"), ("#e76f51", "1515"), ("#e9c46a", "side plates"), ("#8ab17d", "back walls"), ("#a8dadc", "fence walls"),
          ("#b5838d", "floor"), ("#264653", "M5"), ("#c9a227", "M5 T-nut"),
          ("#9aa5b1", "M3"), ("#ffd166", "M3 T-nut")]
def render(views, out):
  with tempfile.TemporaryDirectory() as d:
    tiles = []
    for i, (lab, cam, defs) in enumerate(views):
        png = Path(d) / f"v{i}.png"
        args = sum((["-D", f"{k}={v}"] for k, v in defs.items()), [])
        r = subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(png), f"--camera={cam}", "--imgsize=800,900", "--projection=p",
                            "--colorscheme=Tomorrow", *args, str(SCAD)], check=True, capture_output=True, text=True)
        if i == 0:
            print(*[l for l in (r.stderr + r.stdout).splitlines() if "ECHO" in l])
        lp = Path(d) / f"l{i}.png"
        subprocess.run(["convert", str(png), "-gravity", "north", "-pointsize", "26", "-annotate", "+0+14", lab, str(lp)], check=True)
        tiles.append(str(lp))
    row = Path(d) / "row.png"
    subprocess.run(["convert", *tiles, "+append", str(row)], check=True)
    # legend strip: one swatch per part type (colours as in rig_bottom.scad)
    leg = ["-size", "2400x60", "xc:#f8f8f8", "-pointsize", "24"]
    x = 30
    for col, lab in LEGEND:
        leg += ["-fill", col, "-draw", f"rectangle {x},16 {x + 28},44", "-fill", "black", "-annotate", f"+{x + 36}+40", lab]
        x += 70 + 13 * len(lab)
    lp = Path(d) / "legend.png"
    subprocess.run(["convert", *leg, str(lp)], check=True)
    subprocess.run(["convert", str(row), str(lp), "-gravity", "west", "-background", "#f8f8f8", "-append", str(out)], check=True)
  print(out)
render(VIEWS, OUT)
render(VIEWS_X, OUT_X)
