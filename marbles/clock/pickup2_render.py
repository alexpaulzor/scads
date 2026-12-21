#!/usr/bin/env python3
"""pickup2 in 3D, built ONLY from its cut parts (pickup2_parts.scad()), plus the frame, the hopper, the lift's entry
section and a plain column. The balls are NOT scripted: every frame takes the balls' positions and the pendulum's angle
from a knock3d.py run (the same physics the sweep reports).

    python3 marbles/clock/pickup2_render.py [swing] [e]   # -> views/pickup2_knock.gif + views/pickup2_still.png
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import knock3d as K3  # noqa: E402
import pickup as K  # noqa: E402
import pickup2 as P2  # noqa: E402
import pickup2_parts as PP  # noqa: E402

TMP = Path("/tmp/claude-0/s/066910305780/scratchpad/p2r")


def scene(p=P2.P):
    d = P2.derived(p)
    parts_txt, _ = PP.scad(p)
    PL = p["PEND_L"]
    L = ["TH = 0; BALLS = []; $fn = 20; HOP = 1; FIX = 1; COL = 1;",
         f"R = {P2.R};",
         *K.frame_hopper_scad(p, d),
         parts_txt,
         "module column() {",
         # the column's bottom (plain): F beams + walls, M beam, the entry ramps' footprint as plain blocks
         f"  for (s = [-1, 1]) {{ color(\"silver\") translate([s > 0 ? 44 : -64, 2.63, {-PL}]) cube([20, 40, 260]);",
         f"    color([0.86, 0.72, 0.5]) translate([s > 0 ? 6 : -64, -5.26, {-PL}]) cube([58, 5.26, 260]); }}",
         f"  color(\"silver\") translate([-10, -10, {-PL - 30}]) cube([20, 40, 290]);",
         f"  for (s = [-1, 1]) color(\"teal\") translate([s * 27 - 13, -50.26, {-PL + 25}]) cube([26, 45, 20]);",
         f"  for (s = [-1, 1], z = [30, 80]) color(\"gray\") translate([s * 54, -5.26, {-PL} + z]) rotate([90, 0, 0]) "
         f"cylinder(d = 8, h = {-5.26 - (d['y_exit'] if p.get('FUNNEL') else d['plate_y1']):.2f});",
         "}",
         "module wires() {   // the 14ga T + tooth + lid: the SAME segments knock3d collides with",
         *[f"  color(\"orangered\") hull() {{ translate({[round(float(c_), 3) for c_ in sg.a]}) sphere({sg.rad:.3f}); "
           f"translate({[round(float(c_), 3) for c_ in sg.b]}) sphere({sg.rad:.3f}); }}   // {sg.name}"
           for sg in K3.build_rig(p, d) if isinstance(sg, K3.Seg)],
         "}",
         "if (HOP) { frame(); hopper(); } if (FIX) pk2_fixed();",
         f"rotate([0, -TH, 0]) {{ if (COL) column(); translate([0, 0, {-PL}]) {{ pk2_rig(); wires(); }} }}",
         "for (b = BALLS) color(\"steelblue\") translate(b) sphere(R);"]
    return "\n".join(L) + "\n", d


def hopper_balls(p, d, n=4):
    """static: the gap ball's neighbours on the hopper rails (world)"""
    out = []
    zg = d["chute_floor"](d["hop_y"]) + P2.R - p["PEND_L"]
    for sx in (-1, 1):
        for k in range(n):
            x = sx * (math.sqrt((2 * P2.R) ** 2 - p["HOP_STEP"] ** 2) + 2 * P2.R * k)
            out.append((x, d["hop_y"], d["hop_top"](x) + 9.0))
    return out


def render(amp=305.0, e=0.6, every=6):
    from PIL import Image, ImageDraw, ImageFont
    TMP.mkdir(parents=True, exist_ok=True)
    p = dict(P2.P)
    txt, d = scene(p)
    scad = TMP / "p2.scad"
    scad.write_text(txt)
    r = K3.run(p, d, amp, e, n_queue=3, t_end=0.9)
    hb = hopper_balls(p, d)
    fnt = ImageFont.truetype("DejaVuSans.ttf", 14)
    zc = d["c"] - p["PEND_L"]
    cams = [("from the frame side, above", f"0,-80,{zc - 10:.1f},50,0,340,420"),
            ("from +x, along the swing", f"0,-70,{zc - 10:.1f},70,0,70,380")]
    frames = []
    hist = r["hist"][::max(1, every // 5)] if every > 5 else r["hist"]
    for i, (t, pos, th, *_) in enumerate(hist):
        row = Image.new("RGB", (1000, 400), "white")
        for k, (lab, cam) in enumerate(cams):
            out = TMP / f"f{k}_{i:03d}.png"
            balls = "[" + ",".join(f"[{a:.2f},{b:.2f},{c:.2f}]" for a, b, c in list(map(tuple, pos)) + hb) + "]"
            subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={cam}", "--imgsize=500,360",
                            "--projection=p", "--colorscheme=Tomorrow", "-D", f"TH={math.degrees(th):.3f}",
                            "-D", f"BALLS={balls}", str(scad)], check=True, capture_output=True)
            row.paste(Image.open(out), (k * 500, 40))
        dr = ImageDraw.Draw(row)
        dr.text((8, 4), f"pickup2 knock, SIMULATED (knock3d: penalty contacts, no friction/spin): swing +-{amp:.0f}, "
                        f"catch e {e}, sleeved wire T e {p.get('E_WIRE', 0.6)};  t {1000 * (t - hist[0][0]):4.0f} ms, rig {math.degrees(th):+.1f} deg",
                fill="black", font=fnt)
        dr.text((8, 22), f"left: {cams[0][0]}   right: {cams[1][0]}   outcome: {r['where']}; next ball on the nub: "
                         f"{r['next_on_nub']}", fill="#555", font=fnt)
        frames.append(row)
    gif = HERE.parent / "views" / "pickup2_knock.gif"
    frames[0].save(gif, save_all=True, append_images=frames[1:], duration=90, loop=0)
    frames[len(frames) // 6].save(HERE.parent / "views" / "pickup2_still.png")
    return gif, r


def stills(amp=305.0, e=0.5, dirn=1):
    """one simulated instant (the tooth ~6 mm short of the waiting ball) from six perspective cameras, plus the rig at
    rest with no balls (parts only) -> views/pickup2_stills.png"""
    from PIL import Image, ImageDraw, ImageFont
    TMP.mkdir(parents=True, exist_ok=True)
    p = dict(P2.P)
    txt, d = scene(p)
    scad = TMP / "p2s.scad"
    scad.write_text(txt)
    r = K3.run(p, d, amp, e, n_queue=3, t_end=0.35, dirn=dirn)
    PL = p["PEND_L"]
    # the frame where the rig's x at the nub ball's height is ~6 mm short of it (before contact)
    xr = lambda th: -(d["c"] - PL) * math.sin(th)              # rig x = 0 line, world x at the nub's height
    k = min(range(len(r["hist"])), key=lambda i: abs(abs(xr(r["hist"][i][2])) - 6.0 - 0.0) if
            dirn * xr(r["hist"][i][2]) < 0 else 1e9)
    t, pos, th, *_ = r["hist"][k]
    hb = hopper_balls(p, d)
    zc = d["c"] - PL
    yc = -80.0
    cams = [("overview, from the frame side", f"0,{yc:.0f},{zc - 25:.1f},60,0,330,620", ""),
            ("from the rig side (column hidden)", f"0,{yc:.0f},{zc - 25:.1f},55,0,155,430", "COL=0"),
            ("close: T, tooth, lid (frame + hopper hidden)", f"0,-78,{zc:.1f},52,0,305,210", "HOP=0"),
            ("the catch from above (fixed chute hidden)", f"25,-80,{zc - 55:.1f},18,0,340,300", "HOP=0;FIX=0;COL=0"),
            ("from +x, low (hopper hidden)", f"0,{yc:.0f},{zc - 25:.1f},82,0,90,420", "HOP=0"),
            ("from below, frame side", f"0,{yc:.0f},{zc - 25:.1f},122,0,330,430", "")]
    fnt = ImageFont.truetype("DejaVuSans.ttf", 15)
    W, H = 640, 480
    sheet = Image.new("RGB", (3 * W, 2 * H + 50), "white")
    balls = "[" + ",".join(f"[{a:.2f},{b:.2f},{c:.2f}]" for a, b, c in list(map(tuple, pos)) + hb) + "]"
    for i, (lab, cam, flags) in enumerate(cams):
        out = TMP / f"s{i}.png"
        fl_ = sum((["-D", f_] for f_ in flags.split(";") if f_), [])
        subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={cam}", f"--imgsize={W},{H}", *fl_,
                        "--projection=p", "--colorscheme=Tomorrow", "-D", f"TH={math.degrees(th):.3f}",
                        "-D", f"BALLS={balls}", str(scad)], check=True, capture_output=True)
        im = Image.open(out)
        ImageDraw.Draw(im).text((8, 6), lab, fill="black", font=fnt)
        sheet.paste(im, ((i % 3) * W, 50 + (i // 3) * H))
    dr = ImageDraw.Draw(sheet)
    dr.text((8, 6), f"pickup2, built only from its cut parts + the wire segments the sim uses. Simulated instant: swing "
                    f"+-{amp:.0f}, rig {math.degrees(th):+.2f} deg (tooth ~6 mm short of the waiting ball).", fill="black",
            font=fnt)
    dr.text((8, 26), "orange: 14ga wire T + tooth + lid (sleeved);  greens: ply3 catch (floors, walls, spine, tie, "
                     "hangers, far wall);  tan: fixed keepers/cap;  grey: 2020 chute", fill="#555", font=fnt)
    o = HERE.parent / "views" / "pickup2_stills.png"
    sheet.save(o)
    return o, r["where"]


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "stills":
        print(stills())
    else:
        print(render(float(a[0]) if a else 305.0, float(a[1]) if len(a) > 1 else 0.6, int(a[2]) if len(a) > 2 else 6))
