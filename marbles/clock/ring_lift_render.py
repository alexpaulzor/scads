#!/usr/bin/env python3
"""Renders of ring_lift.scad: stills from several sides, exploded, a cassette close-up, the cycle from the front,
and animated GIFs (front elevation and 3/4 view) of the simulated cycle.

    python3 marbles/clock/ring_lift_render.py [--anim]   # -> marbles/views/ring_lift_*.png / *.gif
"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SCAD = HERE / "ring_lift.scad"
OUT = HERE.parent / "views"
NF = int(re.search(r"NF = (\d+);", (HERE / "ring_lift_params.scad").read_text()).group(1))
UP_TOP = (NF - 1) // 2

VIEWS = {
    "iso_front": ("3/4 from the front, M lowest", "0,0,55,65,0,30,430", "p", {}),
    "iso_back": ("3/4 from the back: the entry ramps (bottom), the exit ceiling and shelves (top)", "0,0,55,65,0,210,430", "p", {}),
    "exploded": ("Exploded: strips (two layers), face plates, joint screws + T-nuts, rings", "0,0,55,65,0,30,600", "p", {"EX": 1}),
    "front_low": ("From the front (rings seen edge-on), M lowest: every ball in F's rings", "0,0,55,90,0,0,330", "o", {}),
    "front_mid": ("M rising: M's rings carry the balls up, F's rings fold out of their way", "0,0,55,90,0,0,330", "o", {"FRAME": UP_TOP // 2}),
    "front_high": ("M highest: each ball one position up; the top one meets the exit ceiling", "0,0,55,90,0,0,330", "o", {"FRAME": UP_TOP}),
    "front_fall": ("M falling: F's rings hold the balls, M's rings fold past them", "0,0,55,90,0,0,330", "o", {"FRAME": UP_TOP + UP_TOP // 2}),
    "cassette": ("A cassette, exploded: strip segment (2 layers), face plate, 2 rings, joint screws", "24,8,45,62,0,35,260", "p", {"ONLY": '"cassette"'}),
}


def render(out, cam, proj, defs, size="1000,1000"):
    args = []
    for k, v in defs.items():
        args += ["-D", f"{k}={v}"]
    subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={cam}", f"--imgsize={size}",
                    f"--projection={proj}", "--colorscheme=Tomorrow", *args, str(SCAD)], check=True, capture_output=True)
    return out


def font(n):
    try:
        return ImageFont.truetype("DejaVuSans.ttf", n)
    except OSError:
        return ImageFont.load_default()


def sheet(paths, out, cols=3, tile=640):
    f = font(19)
    tiles = []
    for p, title in paths:
        im = Image.open(p).convert("RGB").resize((tile, tile))
        c = Image.new("RGB", (tile, tile + 58), "white")
        c.paste(im, (0, 58))
        words, lines, line = title.split(), [], ""
        for w in words:
            if len(line) + len(w) > 56:
                lines.append(line)
                line = w
            else:
                line = (line + " " + w).strip()
        ImageDraw.Draw(c).multiline_text((10, 6), "\n".join(lines + [line]), fill="black", font=f)
        tiles.append(c)
    rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (tile * cols, (tile + 58) * rows), "white")
    for i, t in enumerate(tiles):
        sh.paste(t, ((i % cols) * tile, (i // cols) * (tile + 58)))
    sh.save(out)
    return out


def anim(name, cam, proj, size, extra=None):
    d = OUT / f"_frames_{name}"
    d.mkdir(exist_ok=True)
    jobs = []
    with ThreadPoolExecutor(4) as ex:
        for i in range(NF):
            defs = {"FRAME": i, **(extra or {})}
            jobs.append(ex.submit(render, d / f"{i:03d}.png", cam, proj, defs, size))
        files = [j.result() for j in jobs]
    f = font(22)
    ims = []
    for i, p in enumerate(files):
        im = Image.open(p).convert("RGB")
        ImageDraw.Draw(im).text((14, 10), "M rising" if i <= UP_TOP else "M falling", fill="black", font=f)
        ims.append(im.convert("P", palette=Image.ADAPTIVE, colors=128))
    out = OUT / f"ring_lift_anim_{name}.gif"
    ims[0].save(out, save_all=True, append_images=ims[1:], duration=110, loop=0, optimize=True)
    for p in files:
        p.unlink()
    d.rmdir()
    return out


def main():
    paths = []
    with ThreadPoolExecutor(4) as ex:
        futs = {n: ex.submit(render, OUT / f"ring_lift_{n}.png", c, pr, dd) for n, (t, c, pr, dd) in VIEWS.items()}
        for n, (t, c, pr, dd) in VIEWS.items():
            paths.append((futs[n].result(), t))
            print(OUT / f"ring_lift_{n}.png")
    print(sheet(paths, OUT / "ring_lift_sheet.png"))
    if "--anim" in sys.argv:
        print(anim("front", "0,0,55,90,0,0,330", "o", "700,760"))
        print(anim("iso", "0,0,55,65,0,30,430", "p", "700,700"))


if __name__ == "__main__":
    main()
