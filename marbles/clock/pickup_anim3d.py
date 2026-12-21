#!/usr/bin/env python3
"""Perspective animation of the entry pickup in its frame, with a moving camera that goes to what matters at each
moment of the cycle: the whole frame, the gate taking the dip's balls, the hand-off to the receiver, the cascade to
the lanes, the side feed refilling the dip (seen from the frame side), then the same at the smallest working swing.

    python3 marbles/clock/pickup_anim3d.py [frames_per_swing]     # -> views/pickup_3d.gif (+ pickup_3d_still.png)

Ball motion is SCRIPTED from the geometry (pickup.anim_frames), not simulated.
"""
import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup as K  # noqa: E402

P = K.P
TMP = Path("/tmp/claude-0/s/066910305780/scratchpad/p3d")


def scene(p=P):
    """pickup.scad's modules + the frame (verticals, bottom 2020, top 2040, SK8s, shaft) + the whole lift column"""
    txt, d = K.scad_text(p)
    body = txt.replace("rotate([0, -TH, 0]) rig();\nfixed();\n", "")
    W, H = p["FRAME_W"], p["FRAME_H"]
    zb = -d["pivot_above_frame"]
    fy = d["frame_y"]
    L = [body.replace("$fn = 24;", "$fn = 16;"),
         "module column() {",
         f"  for (s = [-1, 1]) color(\"burlywood\") translate([s > 0 ? 44 : -64, -5.26, {-p['PEND_L']:.1f}]) cube([20, 47.9, 1000]);",
         f"  color(\"silver\") translate([-10, -10, {-p['PEND_L']:.1f}]) cube([20, 40, 1000]);",
         f"  for (s = [-1, 1]) color(\"#c8b089\") translate([s * 27 - 13, 30, {-p['PEND_L']:.1f}]) cube([26, 5.26, 1000]);",
         f"  for (s = [-1, 1], k = [0 : 18]) color(\"royalblue\") translate([s * 27, 14.8, {-p['PEND_L'] + 60:.1f} + k * 50 + (s > 0 ? 25 : 0)]) sphere(R, $fn = 12);",
         "  color(\"gray\") translate([-12, 4, -50]) cube([24, 22, 50]);                                         // hanger",
         "}",
         "rotate([0, -TH, 0]) { rig(); column(); }",
         "fixed();"]
    return "\n".join(L) + "\n", d


def cameras(frames, d, p=P, per=48):
    """slow, readable camera: cycle 1 a slow dolly from the whole frame in to the pickup; cycle 2 a damped tracking shot
    riding along with the gate (half its travel); cycle 3 a slow pan from the hopper's middle along the ladder to its
    end. All from the frame side and above (the column and the spine hide the pickup from the viewer's side). The whole
    path is then smoothed in time so nothing jumps."""
    import numpy as np
    zl = d["ball_z"] - p["PEND_L"]
    tgt = []
    for i, f in enumerate(frames):
        c, t = divmod(i, per)
        u = t / max(1, per - 1)
        e = u * u * (3 - 2 * u)
        if c == 0:
            ctr = (60 * e, -90.0 - 20 * e, -600 + (zl + 20 + 600) * e)
            tgt.append((ctr, 70 - 20 * e, 342 - 6 * e, 3000 * (900 / 3000) ** e))
        elif c == 1:
            tgt.append(((f["gx"] * 0.5 + 40, -100.0, zl + 10), 48.0, 336.0, 560.0))
        else:
            tgt.append(((-120 + 280 * e, -100.0, zl + 15), 46.0, 336 - 8 * e, 640 - 80 * e))
    arr = np.array([[*c, rx, rz, np.log(dist)] for c, rx, rz, dist in tgt])
    k = np.exp(-0.5 * (np.arange(-15, 16) / 5.0) ** 2)
    k /= k.sum()
    pad = np.vstack([np.repeat(arr[:1], 15, 0), arr, np.repeat(arr[-1:], 15, 0)])
    sm = np.array([np.convolve(pad[:, j], k, mode="valid") for j in range(arr.shape[1])]).T
    return [((r[0], r[1], r[2]), r[3], r[4], float(np.exp(r[5]))) for r in sm]


def render(per_swing=48, cycles=3):
    from PIL import Image, ImageDraw, ImageFont
    TMP.mkdir(parents=True, exist_ok=True)
    txt, d = scene()
    scad = TMP / "pickup_3d.scad"
    scad.write_text(txt)
    frames = K.anim_frames(P, per_swing, [(P["SWING_NOM"], "nominal")] * cycles)
    cams = cameras(frames, d, P, per_swing)
    try:
        fnt = ImageFont.truetype("DejaVuSans.ttf", 13)
    except OSError:
        fnt = ImageFont.load_default()
    bl = lambda bb: "[" + ",".join(f"[{a:.2f},{b:.2f},{c:.2f}]" for a, b, c in bb) + "]"
    what = {"wait": "balls wait at the bowl's bottom (side feed + hopper behind); the gate folds over them going back",
            "push": "the gate's bar takes the dip's balls along the ladder",
            "recv": "off the ladder's end onto the receiver (moving with the gate), down to the cascade channel",
            "refill": "the side feed drops the next balls into the bowl behind the gate"}
    queue = K.hopper_balls(P, d)                              # the side feed + hopper lines (static here)
    imgs = []
    for i, (f, (ctr, rx, rz, dist)) in enumerate(zip(frames, cams)):
        f = dict(f, bf=list(f["bf"]) + queue)
        out = TMP / f"f{i:03d}.png"
        cam = f"{ctr[0]:.1f},{ctr[1]:.1f},{ctr[2]:.1f},{rx:.1f},0,{rz:.1f},{dist:.1f}"
        subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={cam}", "--imgsize=800,500",
                        "--projection=p", "--colorscheme=Tomorrow", "-D", f"TH={f['th']:.3f}", "-D", f"GATE={f['gate']:.1f}",
                        "-D", f"BF={bl(f['bf'])}", "-D", f"BR={bl(f['br'])}", str(scad)], check=True, capture_output=True)
        im = Image.open(out).convert("RGB")
        dr = ImageDraw.Draw(im)
        dr.rectangle((0, 0, 800, 46), fill="white")
        dr.text((8, 4), f"entry pickup in its frame: {f['label']}, rig {f['th']:+.1f} deg", fill="black", font=fnt)
        dr.text((8, 24), what.get(f["state"], f["state"]) + "  (ball motion scripted, not simulated)", fill="#555", font=fnt)
        imgs.append(im)
        print(f"frame {i + 1}/{len(frames)}", flush=True)
    gif = HERE.parent / "views" / "pickup_3d.gif"
    imgs[0].save(gif, save_all=True, append_images=imgs[1:], duration=125, loop=0, optimize=True)
    imgs[len(imgs) // 8].save(HERE.parent / "views" / "pickup_3d_still.png")
    return gif


if __name__ == "__main__":
    print(render(int(sys.argv[1]) if len(sys.argv) > 1 else 48))
