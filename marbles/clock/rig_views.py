#!/usr/bin/env python3
"""The whole rig in its frame, top to bottom, rendered from many STATIC cameras over the same time interval:
frame + hopper + wire ladder + side feed (fixed), the pendulum with the pickup's C-frame, the lift's entry section
(simulated: entry_v2.scad) at the bottom, the exit section (simulated: exit_plywood.scad) at the top, the column's
middle as plain walls with a ball every pitch. One sprite sheet per camera -> views/rig_views/ (+ index.json).

Timing: the pendulum's angle drives everything. The lift sections' frames are picked by M's offset s, which follows
the swing (s = S/2 * theta / theta_a), rising on the +x half-swing; the pickup's balls come from pickup.anim_frames.
Ball motion in the pickup is scripted; in the lift sections it is the quasi-static simulation.

    python3 marbles/clock/rig_views.py [frames_per_cycle] [cycles]
"""
import json
import math
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup as K  # noqa: E402

P = K.P
OUT = HERE.parent / "views" / "rig_views"
TMP = Path("/tmp/claude-0/s/066910305780/scratchpad/rv")
W_IMG, H_IMG = 480, 320
ENTRY_Z0 = 25.0          # the entry sim's ring 0 is the feed ring at stack z 25
EXIT_Z0 = 975.0 - 150.0  # the exit sim's ring at 150 is the top F ring at stack z 975
STACK_TOP = 986.5
NAMES = ["FRAME", "FS", "FZ", "FA", "FB", "NM", "NR", "XC", "PIVM", "PIVF", "RHO", "RW", "R", "DZ", "HIDE_M",
         "HIDE_BEAMS", "CUT", "s", "ring", "prism", "mparts", "fparts"]


def section(path, pre):
    """a lift_ends SCAD with every global renamed pre+name, its top-level scene wrapped as module <pre>show()"""
    t = Path(path).read_text()
    t = re.sub(r"\b(" + "|".join(NAMES) + r")\b", lambda m: pre + m.group(1), t)
    t = t.replace("$fn = 32;", "")
    i = t.index("difference() {")
    return t[:i] + f"module {pre}show() {{\n" + t[i:] + "}\n"


def scene():
    txt, d = K.scad_text(P)
    body = txt.replace("rotate([0, -TH, 0]) rig();\nfixed();\n", "")
    # pickup.scad's rig() has placeholder F walls / M beam / ramps for the lift's bottom: the real section replaces them
    body = "\n".join(l for l in body.split("\n")
                     if not (l.strip().startswith("for (s = [-1, 1]) color(\"burlywood\")") or
                             l.strip().startswith("color(\"silver\") translate([-10, -10,") or
                             l.strip().startswith("for (s = [-1, 1]) color(\"teal\")")))
    PL = P["PEND_L"]
    mid0, mid1 = 175.0, EXIT_Z0 - 40.0
    L = [body, section(HERE / "entry_v2.scad", "E_"), section(HERE / "exit_plywood.scad", "X_"),
         "module middle() {",
         # F walls (both plies + strip) and their beams, M beam and wall, a ball every pitch in each lane
         f"  for (m = [0, 1]) mirror([m, 0, 0]) {{",
         f"    color([0.86, 0.72, 0.5]) translate([6, 0, {mid0}]) cube([58, 2.63, {mid1 - mid0}]);",
         f"    color([0.76, 0.6, 0.42]) translate([6, -2.63, {mid0}]) cube([58, 2.63, {mid1 - mid0}]);",
         f"    color(\"silver\") translate([44, 2.63, {mid0}]) cube([20, 40, {mid1 - mid0}]);",
         f"    color([0.86, 0.72, 0.5]) translate([-10, 30, {mid0}]) cube([58, 5.26, {mid1 - mid0}]);",
         f"    for (k = [0 : {int((mid1 - mid0) // 50)}]) color(\"steelblue\") translate([27, 14.8, {mid0 + 9} + k * 50]) sphere(R, $fn = 16);",
         "  }",
         f"  color(\"silver\") translate([-10, -10, {mid0}]) cube([20, 40, {mid1 - mid0}]);",
         f"  color(\"gray\") translate([-12, 4, {STACK_TOP + 10}]) cube([24, 22, {PL - STACK_TOP - 10}]);   // hanger to the pivot",
         "}",
         "E_FRAME = 0; X_FRAME = 0;",
         "fixed();",
         f"rotate([0, -TH, 0]) {{ rig(); translate([0, 0, {-PL}]) {{",
         f"  translate([0, 0, {ENTRY_Z0}]) {{ E_show(); mirror([1, 0, 0]) E_show(); }}",
         f"  translate([0, 0, {EXIT_Z0}]) {{ X_show(); mirror([1, 0, 0]) X_show(); }}",
         "  middle(); } }"]
    return "\n".join(L) + "\n", d


def sim_frame(theta_frac, rising, cycle):
    """the lift sections' frame for M's offset s = 32 * theta_frac (their run: -32 -> 32 in 30 frames and back)"""
    k = round((theta_frac + 1) / 2 * 30)
    k = k if rising else 60 - k
    return min(120, (cycle % 2) * 60 + k)


def cameras(d):
    """name, (centre xyz, rx, rz, dist): world coords about the pivot; the rig swings in x. Perspective."""
    zl = d["ball_z"] - P["PEND_L"]
    zt = -P["PEND_L"] + EXIT_Z0 + 120                     # the exit section
    # OpenSCAD's gimbal: rx 90, rz 0 looks along +y from the frame side; rz 180 from the viewer's side
    return [
        ("whole rig, viewer side", ((0, -40, -560), 74, 200, 3300)),
        ("whole rig, frame side", ((0, -40, -560), 72, 20, 3300)),
        ("bottom: hopper, ladder, pickup (frame side, above)", ((40, -90, zl + 20), 55, 345, 950)),
        ("bowl + side feed + gate (close, frame side)", ((0, -100, zl + 5), 50, 345, 330)),
        ("ladder's end + receiver hand-off (close, frame side)", ((240, -95, zl - 5), 55, 10, 380)),
        ("bowl, side feed and hopper gap (frame side, from above)", ((0, -50, zl - 40), 32, 0, 520)),
        ("lift bottom + pickup, diagonal (frame side, +x)", ((20, -50, -P["PEND_L"] + 110), 68, 50, 760)),
        ("top: exit toward the frame (frame side, above)", ((0, -40, zt + 20), 42, 20, 420)),
        ("top: exit, diagonal (frame side, +x)", ((0, -40, zt + 10), 62, 55, 420)),
    ]


def main(per=40, cycles=2):
    TMP.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    txt, d = scene()
    scad = TMP / "rig.scad"
    scad.write_text(txt)
    frames = K.anim_frames(P, per, [(P["SWING_NOM"], "nominal")] * cycles)
    balls = K.hopper_balls(P, d)
    th_a = math.degrees(math.asin(P["SWING_NOM"] / P["PEND_L"]))
    bl = lambda bb: "[" + ",".join(f"[{a:.2f},{b:.2f},{c:.2f}]" for a, b, c in bb) + "]"
    jobs = []
    cams = cameras(d)
    for ci, (name, (ctr, rx, rz, dist)) in enumerate(cams):
        for i, f in enumerate(frames):
            sf = sim_frame(f["th"] / th_a, f["vel"] > 0, i // per)
            out = TMP / f"c{ci}_{i:03d}.png"
            cmd = ["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={ctr[0]},{ctr[1]},{ctr[2]},{rx},0,{rz},{dist}",
                   f"--imgsize={W_IMG},{H_IMG}", "--projection=p", "--colorscheme=Tomorrow",
                   "-D", f"TH={f['th']:.3f}", "-D", f"GATE={f['gate']:.1f}", "-D", f"BF={bl(f['bf'] + balls)}",
                   "-D", f"BR={bl(f['br'])}", "-D", f"E_FRAME={sf}", "-D", f"X_FRAME={sf}", str(scad)]
            jobs.append((ci, i, out, cmd))

    def run(j):
        ci, i, out, cmd = j
        if not out.exists():
            subprocess.run(cmd, check=True, capture_output=True)
        return j

    done = 0
    with ThreadPoolExecutor(6) as ex:
        for _ in ex.map(run, jobs):
            done += 1
            if done % 40 == 0:
                print(f"{done}/{len(jobs)}", flush=True)
    # one sprite sheet per camera: COLS columns
    from PIL import Image
    cols = 10
    n = len(frames)
    rows = math.ceil(n / cols)
    meta = {"frames": n, "per_cycle": per, "w": W_IMG, "h": H_IMG, "cols": cols, "views": [],
            "labels": [f"{f['label']}, rig {f['th']:+.1f} deg: {f['state']}" for f in frames]}
    for ci, (name, _) in enumerate(cams):
        sheet = Image.new("RGB", (cols * W_IMG, rows * H_IMG), "white")
        for i in range(n):
            sheet.paste(Image.open(TMP / f"c{ci}_{i:03d}.png").convert("RGB"), ((i % cols) * W_IMG, (i // cols) * H_IMG))
        fn = f"view{ci}.jpg"
        sheet.save(OUT / fn, quality=78, optimize=True)
        meta["views"].append({"name": name, "file": fn})
    (OUT / "index.json").write_text(json.dumps(meta, indent=1))
    print(OUT)


if __name__ == "__main__":
    a = [int(v) for v in sys.argv[1:]]
    main(*a)
