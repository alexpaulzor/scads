#!/usr/bin/env python3
"""Animate exit_concept.scad: the rig swings (nominal, then the smallest working swing), M slides, and balls queued at
the exit tray's mouth leave onto the back track only while the mouth is past the wall's edge. Ball motion is SCRIPTED
(one ball leaves every ~0.17 s while the mouth is open, then rolls along the track at ~300 mm/s), not simulated.

    python3 marbles/clock/exit_concept_render.py   # -> marbles/views/exit_concept.gif, exit_concept_still.png
"""
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SCAD = HERE / "exit_concept.scad"
OUT = HERE.parent / "views"
TMP = Path("/tmp/claude-0/s/066910305780/scratchpad/exitf")
L, E, R = 1050.0, 110.0, 19.05 / 2
R_MOUTH, EDGE_X, Y0, MOUTH_Y = 200.0, 25.0, -20.0, -60.0
WALL_Y = MOUTH_Y - 1
T, NF = 2.05, 40
CAMS = {"oblique": ("160,-330,40,40,-45,-200", "560,500", {}), "top": ("40,-45,200,40,-45,-200", "560,500", {"HIDE_BAR": 1}),
        "wide": ("0,3000,-560,0,0,-560", "300,500", {})}


def floor_z(y):
    """tray floor (rig coords) at y: from (Y0-3, -R_MOUTH+8 +2) to (MOUTH_Y, -R_MOUTH-4 +2)"""
    y1, z1, y2, z2 = Y0 - 3, -R_MOUTH + 10, MOUTH_Y, -R_MOUTH - 2
    return z1 + (z2 - z1) * (y - y1) / (y2 - y1)


def to_world(p, th):
    t = math.radians(th)
    return (p[0] * math.cos(t) - p[2] * math.sin(t), p[1], p[0] * math.sin(t) + p[2] * math.cos(t))


def frames():
    out, queue, gone, cool = [], 3, [], 0
    for amp_mm, label in ((305.0, "nominal swing, bottom ±305 mm"), (249.0, "smallest working swing, bottom ±249 mm")):
        a = math.degrees(math.asin(amp_mm / L))
        for i in range(NF):
            th = a * math.sin(2 * math.pi * i / NF)
            mouth_x = to_world((0, 0, -R_MOUTH), th)[0]
            open_ = mouth_x - 11 > EDGE_X
            cool -= 1
            if open_ and queue and cool <= 0:
                queue -= 1
                cool = 4
                gone.append([mouth_x, 0.0])
            for g in gone:
                g[1] += T / NF
            if not open_ and queue < 3 and i % 10 == 0:
                queue += 1                      # the lift keeps feeding the tray
            rig = []
            for k in range(queue):
                y = WALL_Y + R + 0.3 + k * 2 * R
                rig.append((0.0, y, floor_z(y) + R))
            fix = []
            for x0, t in gone:
                x = x0 + 300 * t
                if x < EDGE_X + 255:
                    fix.append((x, WALL_Y - 13, -R_MOUTH - 5 - (x - EDGE_X) * math.tan(math.radians(6)) + R))
            out.append(dict(th=th, s=-E * math.sin(math.radians(th)), rig=rig, fix=fix, open=open_, mx=mouth_x,
                            label=label))
    return out


def scad_list(pts):
    return "[" + ",".join(f"[{x:.2f},{y:.2f},{z:.2f}]" for x, y, z in pts) + "]"


def render(f, cam, path, size, extra):
    args = sum((["-D", f"{k}={v}"] for k, v in extra.items()), []) + ["-D", f"TH={f['th']:.3f}", "-D", f"S={f['s']:.2f}", "-D", f"BALLS_RIG={scad_list(f['rig'])}",
            "-D", f"BALLS_FIX={scad_list(f['fix'])}"]
    subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(path), f"--camera={cam}", f"--imgsize={size}",
                    "--projection=p", "--colorscheme=Tomorrow", *args, str(SCAD)], check=True, capture_output=True)


def main():
    TMP.mkdir(parents=True, exist_ok=True)
    try:
        fnt = ImageFont.truetype("DejaVuSans.ttf", 15)
    except OSError:
        fnt = ImageFont.load_default()
    imgs = []
    fs = frames()
    for i, f in enumerate(fs):
        im = Image.new("RGB", (1420, 560), "white")
        x = 0
        for k, (cam, size, extra) in CAMS.items():
            p = TMP / f"{k}{i}.png"
            render(f, cam, p, size, extra)
            im.paste(Image.open(p), (x, 55))
            x += int(size.split(",")[0])
        d = ImageDraw.Draw(im)
        d.text((10, 6), f"{f['label']}   rig {f['th']:+.1f}°   M {f['s']:+.0f} mm   mouth at X {f['mx']:+.0f} mm "
                        f"(wall ends at {EDGE_X:.0f})   {'OPEN: balls leave' if f['open'] else 'held by the wall'}",
               fill="black", font=fnt)
        d.text((10, 26), "Left: from the plywood side, above. Middle: from above (wall: thin line; back track below it). "
                         "Right: whole rig, from the viewer. "
                         "Ball motion scripted, not simulated.", fill="gray", font=fnt)
        imgs.append(im)
    imgs[0].save(OUT / "exit_concept.gif", save_all=True, append_images=imgs[1:], duration=int(1000 * T / NF), loop=0)
    best = max(range(len(fs)), key=lambda k: fs[k]["th"] if k < NF else -99)
    imgs[best].save(OUT / "exit_concept_still.png")
    print(OUT / "exit_concept.gif")


if __name__ == "__main__":
    main()
