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
         "module frame() {",
         f"  color(\"#222\") translate([{-W / 2:.1f}, {fy - 20:.2f}, {zb:.1f}]) cube([{W:.1f}, 20, 20]);          // bottom 2020",
         f"  for (s = [-1, 1]) color(\"#222\") translate([s > 0 ? {W / 2 - 20:.1f} : {-W / 2:.1f}, {fy - 20:.2f}, {zb + 20:.1f}]) "
         f"cube([20, 20, {H:.1f}]);                                                                              // verticals",
         f"  color(\"#222\") translate([{-W / 2:.1f}, {fy - 20:.2f}, {zb + 20 + H:.1f}]) cube([{W:.1f}, 40, 20]);   // top 2040",
         f"  for (y = [{fy - 10:.1f}, {fy + 10:.1f}]) color(\"silver\") translate([-21, y - 7, {zb + 40 + H:.1f}]) cube([42, 14, 26]);  // SK8",
         f"  color(\"lightgray\") translate([0, {fy - 20:.1f}, 0]) rotate([-90, 0, 0]) cylinder(r = 4, h = {60 - fy:.1f}, $fn = 16);  // shaft",
         "}",
         "module column() {",
         f"  for (s = [-1, 1]) color(\"burlywood\") translate([s > 0 ? 44 : -64, -5.26, {-p['PEND_L']:.1f}]) cube([20, 47.9, 1000]);",
         f"  color(\"silver\") translate([-10, -10, {-p['PEND_L']:.1f}]) cube([20, 40, 1000]);",
         f"  for (s = [-1, 1]) color(\"#c8b089\") translate([s * 27 - 13, 30, {-p['PEND_L']:.1f}]) cube([26, 5.26, 1000]);",
         f"  for (s = [-1, 1], k = [0 : 18]) color(\"royalblue\") translate([s * 27, 14.8, {-p['PEND_L'] + 60:.1f} + k * 50 + (s > 0 ? 25 : 0)]) sphere(R, $fn = 12);",
         "  color(\"gray\") translate([-12, 4, -50]) cube([24, 22, 50]);                                         // hanger",
         "}",
         "frame();",
         "rotate([0, -TH, 0]) { rig(); column(); }",
         "fixed();"]
    return "\n".join(L) + "\n", d


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def cameras(frames, d, p=P):
    """one camera per frame: keyframes placed by what the balls are doing, eased between"""
    n = len(frames)
    half = n // 2
    zl = d["ball_z"] - p["PEND_L"]                          # the ladder's height (world z)
    wide = ((0.0, -40.0, -520.0), 72.0, 28.0, 3300.0)
    mid = ((150.0, -70.0, zl + 10), 64.0, 35.0, 1100.0)
    gate_at = lambda f: K.to_world(p["U_C"], d["ball_z"], math.radians(f["th"]), p)[0]

    def first(state, lo, hi):
        return next((i for i in range(lo, hi) if frames[i]["state"] == state), lo)

    keys = []
    for base, lo, hi, swing in ((0, 0, half, 0), (half, half, n, 1)):
        i_push, i_recv = first("push", lo, hi), first("recv", lo, hi)
        i_ref = first("refill", lo, hi)
        i_wait = next((i for i in range(i_ref, hi) if frames[i]["state"] == "wait"), hi - 1)
        rz = 40.0 if swing == 0 else 320.0                   # first swing from the viewer side, second from the frame side
        keys += [(lo, wide if swing == 0 else mid),
                 (max(lo + 1, i_push - 2), ("gate", 58.0, rz, 420.0)),
                 (i_recv, ("gate", 52.0, rz - 15, 360.0)),
                 (min(hi - 1, i_recv + 3), ("recv", 62.0, 20.0 if swing == 0 else 345.0, 330.0)),
                 (max(i_recv + 4, i_ref - 1), ("recv", 66.0, 0.0 if swing == 0 else 10.0, 360.0)),
                 (min(hi - 1, i_ref + 2), ((d["x_dip"], -100.0, zl), 50.0, 330.0, 380.0)),
                 (min(hi - 1, i_wait + 3), ((d["x_dip"], -100.0, zl), 50.0, 300.0, 380.0)),
                 (hi - 1, mid if swing == 0 else wide)]
    keys = sorted({k[0]: k for k in keys}.values())
    cams = []
    for i, f in enumerate(frames):
        a = max((k for k in keys if k[0] <= i), key=lambda k: k[0])
        b = min((k for k in keys if k[0] >= i), key=lambda k: k[0])

        def resolve(c):
            ctr, rx, rz, dist = c
            if ctr == "gate":
                ctr = (gate_at(f) + 15, p["TRACK_Y"] + 10, zl)
            elif ctr == "recv":                              # rides with the rig: the receiver's middle
                wx, wz = K.to_world(p["U_C"] + 35, d["recv_exit_z"] + 10, math.radians(f["th"]), p)
                ctr = (wx, (d["recv_y0"] + d["recv_exit_y"]) / 2, wz)
            return ctr, rx, rz, dist
        ca, cb = resolve(a[1]), resolve(b[1])
        t = 0.0 if b[0] == a[0] else smooth((i - a[0]) / (b[0] - a[0]))
        drz = ((cb[2] - ca[2] + 180) % 360) - 180
        ctr = [ca[0][k] + (cb[0][k] - ca[0][k]) * t for k in range(3)]
        cams.append((ctr, ca[1] + (cb[1] - ca[1]) * t, ca[2] + drz * t, math.exp(math.log(ca[3]) + (math.log(cb[3]) - math.log(ca[3])) * t)))
    return cams


def render(per_swing=60):
    from PIL import Image, ImageDraw, ImageFont
    TMP.mkdir(parents=True, exist_ok=True)
    txt, d = scene()
    scad = TMP / "pickup_3d.scad"
    scad.write_text(txt)
    frames = K.anim_frames(P, per_swing)
    cams = cameras(frames, d)
    try:
        fnt = ImageFont.truetype("DejaVuSans.ttf", 13)
    except OSError:
        fnt = ImageFont.load_default()
    bl = lambda bb: "[" + ",".join(f"[{a:.2f},{b:.2f},{c:.2f}]" for a, b, c in bb) + "]"
    what = {"wait": "balls wait in the dip; the gate folds over them on its way back",
            "push": "the gate's bar takes the dip's balls along the ladder",
            "recv": "off the ladder's end onto the receiver (moving with the gate), down to the cascade channel",
            "refill": "the side feed tips the next balls into the dip behind the gate"}
    # the side feed's queue (the return track's supply): the front ball leans on the dip's first ball
    xq = d["x_dip"] - (P["QUEUE"] - 1) * 2 * K.R
    yq = P["TRACK_Y"] - math.sqrt((2 * K.R) ** 2 - 36.0)
    zq = K.track_center_z(xq, P, d) + 6.0
    queue = [(xq, yq - k * 2 * K.R, zq + k * 2 * K.R * math.tan(math.radians(10))) for k in range(2)]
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
    imgs[0].save(gif, save_all=True, append_images=imgs[1:], duration=110, loop=0, optimize=True)
    imgs[len(imgs) // 8].save(HERE.parent / "views" / "pickup_3d_still.png")
    return gif


if __name__ == "__main__":
    print(render(int(sys.argv[1]) if len(sys.argv) > 1 else 54))
