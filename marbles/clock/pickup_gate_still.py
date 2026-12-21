#!/usr/bin/env python3
"""close-up stills of the pickup gate: pushing (at its stop) and folded over a waiting ball -> views/pickup_gate.png"""
import sys, math, subprocess
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import pickup as K
from PIL import Image, ImageDraw, ImageFont
p = K.P; txt, d = K.scad_text(p)
scad = K.HERE / "pickup.scad"; scad.write_text(txt)
R = K.R
xq = d["x_dip"] - (p["QUEUE"] - 1) * 2 * R
feed = (xq, p["TRACK_Y"] - math.sqrt((2 * R) ** 2 - 36), K.track_center_z(xq, p, d) + 6)
dip = [(d["x_dip"] - (p["QUEUE"] - 1 - k) * 2 * R, p["TRACK_Y"], K.track_center_z(d["x_dip"] - (p["QUEUE"] - 1 - k) * 2 * R, p, d)) for k in range(p["QUEUE"])]
bl = lambda bb: "[" + ",".join(f"[{a:.2f},{b:.2f},{c:.2f}]" for a, b, c in bb) + "]"
fnt = ImageFont.truetype("DejaVuSans.ttf", 14)
panels = []
cases = [("pushing: gate behind the dip's first ball, at its stop", dip[0][0] - R - 1.1, 0.0, dip + [feed]),
         ("returning: folded over a waiting ball", dip[0][0], d["fold_need"] + 4, dip + [feed])]
for lab, xg, fold, balls in cases:
    th = math.degrees(math.asin((xg - p["U_C"]) / d["r_ball"]))
    out = f"/tmp/pickup_gate_{fold:.0f}.png"
    cam = f"{xg:.1f},{p['TRACK_Y'] + 8:.1f},{d['ball_z'] + 5 - p['PEND_L']:.1f},48,0,335,170"
    subprocess.run(["xvfb-run", "-a", "openscad", "-o", out, f"--camera={cam}", "--imgsize=640,560", "--projection=o", "--colorscheme=Tomorrow",
                    "-D", f"TH={th:.3f}", "-D", f"GATE={fold:.1f}", "-D", f"BF={bl(balls)}", "-D", "BR=[]", str(scad)],
                   check=True, capture_output=True)
    im = Image.open(out).convert("RGB"); dr = ImageDraw.Draw(im); dr.text((8, 8), lab, fill="black", font=fnt)
    panels.append(im)
row = Image.new("RGB", (1280, 600), "white"); row.paste(panels[0], (0, 40)); row.paste(panels[1], (640, 40))
dr = ImageDraw.Draw(row)
dr.text((8, 10), f"pickup gate: one bent 14ga wire on an axle through spine + doubler; crank in the doubler's arc slot = stop. "
                 f"Fold to pass a ball {d['fold_need']:.0f} deg (slot {p['GATE_FOLD']:.0f}).", fill="black", font=fnt)
row.save(str(K.HERE.parent / "views" / "pickup_gate.png"))
