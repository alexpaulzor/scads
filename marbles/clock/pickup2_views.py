#!/usr/bin/env python3
"""pickup2, one full swing cycle (the +x pass knocks one ball into the +x lane, the return pass knocks the refilled one
into the -x lane), SIMULATED by knock3d on the cut parts, from six static cameras that all show the same instant ->
views/pickup2_views/ (one sprite sheet per camera + index.json + the player page).

    python3 marbles/clock/pickup2_views.py [swing] [catch_e] [every]
"""
import json
import re
import math
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import knock3d as K3  # noqa: E402
import pickup2 as P2  # noqa: E402
import pickup2_render as PR  # noqa: E402

TMP = Path("/tmp/claude-0/s/066910305780/scratchpad/p2v")
OUT = HERE.parent / "views" / "pickup2_views"
W_IMG, H_IMG = 480, 360


def fate(p, d, hist, i):
    """where ball i ended up (rig frame), from the sim history: the first lane gate it crossed"""
    PL = p["PEND_L"]
    for t, pos, th, *_ in hist:
        pr = K3.rot("y", -math.degrees(th)).T @ pos[i] + np.array([0, 0, PL])
        if pr[1] > d["ramp_y"] + 25.0 and abs(pr[0]) < p["CUP_LEN"] and pr[2] < d["wall_top"] + P2.R:
            import lift_ends_parts as LP                     # same gate as knock3d: on the rails between the guards
            zr_ = LP.ramp_line(LP.entry_geometry()[0], pr[1]) + P2.R
            ok = abs(abs(pr[0]) - p["LANE_X"]) <= p["WIN_W"] / 2 - P2.R + 0.3 and abs(pr[2] - zr_) < 2.0
            return f"{'+x' if pr[0] > 0 else '-x'} lane {'(onto its ramp)' if ok else 'MISSED THE RAMP'} at {1000 * t:.0f} ms"
    return "not delivered (yet)"


def main(amp=305.0, e=0.5, every=2):
    TMP.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    p = dict(P2.P)
    txt, d = PR.scene(p)
    scad = TMP / "p2v.scad"
    scad.write_text(txt)
    r = K3.run(p, d, amp, e, n_queue=3, t_end=1.55)
    fates = [fate(p, d, r["hist"], i) for i in range(2)]
    print("ball 0:", fates[0], "| ball 1:", fates[1], flush=True)
    hist = r["hist"][::every]
    hb = PR.hopper_balls(p, d)
    zc = d["c"] - p["PEND_L"]
    yc = -80.0
    cams = [("overview from the frame side", (0, yc, zc - 25), 60, 330, 620, ""),
            ("from the rig side (column hidden)", (0, yc, zc - 25), 55, 155, 430, "COL=0"),
            ("close: T, tooth, lid (hopper hidden)", (0, -78, zc), 52, 305, 230, "HOP=0"),
            ("the catch from above (chute hidden)", (0, -80, zc - 55), 18, 0, 330, "HOP=0;FIX=0;COL=0"),
            ("from +x, low (hopper hidden)", (0, yc, zc - 25), 82, 90, 420, "HOP=0"),
            ("from below, frame side", (0, yc, zc - 25), 122, 330, 430, "")]
    bl = lambda bb: "[" + ",".join(f"[{a:.2f},{b:.2f},{c:.2f}]" for a, b, c in bb) + "]"
    jobs = []
    for ci, (name, ctr, rx, rz, dist, flags) in enumerate(cams):
        fl_ = sum((["-D", f_] for f_ in flags.split(";") if f_), [])
        for i, (t, pos, th, *_) in enumerate(hist):
            out = TMP / f"c{ci}_{i:03d}.png"
            cmd = ["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={ctr[0]},{ctr[1]},{ctr[2]},{rx},0,{rz},{dist}",
                   f"--imgsize={W_IMG},{H_IMG}", "--projection=p", "--colorscheme=Tomorrow", *fl_,
                   "-D", f"TH={math.degrees(th):.3f}", "-D", f"BALLS={bl(list(map(tuple, pos)) + hb)}", str(scad)]
            jobs.append((out, cmd))

    def run(j):
        out, cmd = j
        subprocess.run(cmd, check=True, capture_output=True)

    done = 0
    with ThreadPoolExecutor(4) as ex:
        for _ in ex.map(run, jobs):
            done += 1
            if done % 60 == 0:
                print(f"{done}/{len(jobs)}", flush=True)
    from PIL import Image
    cols = 10
    n = len(hist)
    rows = math.ceil(n / cols)
    t0 = hist[0][0]
    labels = [f"t {1000 * (t - t0):4.0f} ms, rig {math.degrees(th):+.2f} deg" for t, pos, th, *_ in hist]
    meta = {"frames": n, "per_cycle": n, "w": W_IMG, "h": H_IMG, "cols": cols, "views": [], "labels": labels,
            "note": f"swing +-{amp:.0f}, catch e {e}; ball 0: {fates[0]}; ball 1: {fates[1]}"}
    for ci, c in enumerate(cams):
        sheet = Image.new("RGB", (cols * W_IMG, rows * H_IMG), "white")
        for i in range(n):
            sheet.paste(Image.open(TMP / f"c{ci}_{i:03d}.png").convert("RGB"), ((i % cols) * W_IMG, (i // cols) * H_IMG))
        fn = f"view{ci}.jpg"
        sheet.save(OUT / fn, quality=78, optimize=True)
        meta["views"].append({"name": c[0], "file": fn})
    (OUT / "index.json").write_text(json.dumps(meta, indent=1))
    html = (HERE.parent / "views" / "rig_views" / "index.html").read_text()
    html = html.replace("<title>Marble clock rig views</title>", "<title>Pickup knock views</title>")
    html = re.sub(r'<meta name="claude:search" content=".*?">', '<meta name="claude:search" content="A synchronized six-camera player of a simulated marble pickup: a swinging rig with a wire T knocks balls off a fixed chute into two funnel catches, play/pause, stepping and a scrubber.">', html)
    html = html.replace("The whole rig, nine cameras, one clock", "The pickup: one swing cycle, six cameras")

    html = re.sub(r'<p class="sub">.*?</p>',
                  '<p class="sub">SIMULATED (knock3d on the cut parts; penalty contacts, no friction or spin): the +x pass '
                  'knocks the waiting ball into the +x lane, the refilled ball waits behind the T, the return pass knocks '
                  f'it into the -x lane. Swing &plusmn;{amp:.0f} mm, catch e {e}. Ball 0: {fates[0]}; ball 1: {fates[1]}. '
                  'Click a view to enlarge it.</p>', html, flags=re.S)
    (OUT / "index.html").write_text(html)
    print(OUT)
    return fates


if __name__ == "__main__":
    a = sys.argv[1:]
    main(float(a[0]) if a else 305.0, float(a[1]) if len(a) > 1 else 0.5, int(a[2]) if len(a) > 2 else 2)
