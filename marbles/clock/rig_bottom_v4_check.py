#!/usr/bin/env python3
"""Worst-case checks for the v4 entry (rig_bottom.scad, ENTRY = "v4"). Every combination of:
  keeper layers 1 / 2; the entry at both ends of its F-slot travel (single: 0 / 3.5 back; double: 2.63 / 3.5 back);
  stroke 34 ± 2 (s = ±18); link tilt ±18.
  + skew: yaw ±2° (single) / ±0.5° (double), pitch ±1°, roll ±1.15°, all sign combinations.
Checks (overlap VOLUME; the output file is deleted first, "no file" = clear, face contact = "touch only"):
  * every moving part (KP08, shaft, SK8 + link, M keeper + centre section, M body) vs the whole entry;
  * M's keeper grown 0.9 toward the entry (the 1 mm gap);
  * the KP08, and the shaft + SK8 + link, grown 1 mm all round (1 mm margin);
  * every pair of fixed entry parts (only face contact allowed);
  * the ball: climb margin (its bottom over the hole's bottom rim) and pinch margin (the slotted hole's top rim over
    its top) at M's lowest, for every layout, with the height re-set on install or not, slope 8–12°.

    python3 marbles/clock/rig_bottom_v4_check.py      # prints a summary; non-zero exit if anything fails
"""
import math
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SRC = (HERE / "rig_bottom.scad").read_text()
T = 2.63


def run(scad):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "c.scad"
        o = Path(d) / "c.stl"
        f.write_text(scad)
        subprocess.run(["openscad", "--export-format", "asciistl", "-o", str(o), str(f)], capture_output=True)
        if not o.exists() or o.stat().st_size == 0:
            return 0.0
        v = [list(map(float, l.split()[1:])) for l in o.read_text().splitlines() if l.split()[:1] == ["vertex"]]
        if not v:
            return 0.0
        t = np.array(v).reshape(-1, 3, 3)
        return abs(np.einsum("ij,ij->i", t[:, 0], np.cross(t[:, 1], t[:, 2])).sum() / 6)


def main():
    head0 = SRC[:SRC.index('if (part == "v4_post_cap_stl")')].replace('ENTRY = "v3";', 'ENTRY = "v4";').replace("show_balls = true;", "show_balls = false;")
    jobs = []
    for L, E in [(1, 0.0), (1, -3.5), (2, 0.0), (2, -(3.5 - T))]:
        head = head0.replace("KEEPER_LAYERS = 1;", f"KEEPER_LAYERS = {L};").replace("E_EXTRA = 0;", f"E_EXTRA = {E};")
        tag = f"layers {L}, slid {-E + (L - 1) * T:.2f} back"
        for s in (-18, 18):
            for tl in (-18, 18):
                jobs.append((f"moving parts, {tag}, s {s:+d}, tilt {tl:+d}",
                             head + f"intersection() {{ union() {{ entry_v4(); translate([0, V4_Y0, V4_ZF]) rotate([V4_PITCH, V4_ROLL, V4_YAW]) translate([0, -V4_Y0, -V4_ZF]) LF4() for (x = [-V4_GUIDE_X, V4_GUIDE_X], y = V4_GUIDE_ROWS) translate([x, y, 0]) cylinder(d = 3, h = V4_GUIDE_H, $fn = 12); }} translate([0,0,{s}]) {{ m_hardware({tl}); m_keeper(); m_body(); }} }}"))
            jobs.append((f"keeper gap ≥ 0.9, {tag}, s {s:+d}",
                         head + f"intersection() {{ entry_v4(); translate([0,-0.9,{s}]) translate([-35.9, -10 - KT, CK_Z0]) cube([71.8, KT, SHOW_H - CK_Z0]); }}"))
            jobs.append((f"KP08 +1 mm, {tag}, s {s:+d}",
                         head + f"intersection() {{ entry_v4(); translate([0,0,{s}]) minkowski() {{ kp08(); cube(2, center = true); }} }}"))
            jobs.append((f"shaft/SK8/link +1 mm, {tag}, s {s:+d}",
                         head + f"intersection() {{ entry_v4(); translate([0,0,{s}]) minkowski() {{ union() {{ shaft(); sk8_link(-18); sk8_link(18); }} cube(2, center = true); }} }}"))
    # SKEW: the side plates bolted unevenly in their slots / at different heights (yaw ±2° single, ±0.5° double; pitch ±1°
    # after the shim setup; roll ±1.15° = 2 mm across), every sign combination, both stroke ends, both link tilts
    import itertools
    for L, E, Y in [(1, -1.75, 2.0), (2, -0.435, 0.5)]:
        for ys, ps, rs in itertools.product((-1, 1), (-1, 1), (-1, 1)):
            head = (head0.replace("KEEPER_LAYERS = 1;", f"KEEPER_LAYERS = {L};").replace("E_EXTRA = 0;", f"E_EXTRA = {E};")
                    .replace("V4_YAW = 0; V4_ROLL = 0; V4_PITCH = 0;", f"V4_YAW = {ys * Y}; V4_ROLL = {rs * 1.15}; V4_PITCH = {ps * 1.0};"))
            for s in (-18, 18):
                for tl in (-18, 18):
                    jobs.append((f"skew L{L} yaw {ys * Y:+.1f} pitch {ps:+d} roll {rs * 1.15:+.2f}, s {s:+d}, tilt {tl:+d}",
                                 head + f"intersection() {{ union() {{ entry_v4(); translate([0, V4_Y0, V4_ZF]) rotate([V4_PITCH, V4_ROLL, V4_YAW]) translate([0, -V4_Y0, -V4_ZF]) LF4() for (x = [-V4_GUIDE_X, V4_GUIDE_X], y = V4_GUIDE_ROWS) translate([x, y, 0]) cylinder(d = 3, h = V4_GUIDE_H, $fn = 12); }} translate([0,0,{s}]) {{ m_hardware({tl}); m_keeper(); m_body(); }} }}"))
    parts = {"floor": "LF4() v4_floor_lf();", "crossbeam": "LF4() translate([-50, V4_XB_Y, -T - 7.5]) rotate([0, 90, 0]) ext15(100);",
             "guide screws (all 4 holes)": "LF4() for (x = [-V4_GUIDE_X, V4_GUIDE_X], y = V4_GUIDE_ROWS) translate([x, y, 0]) cylinder(d = 3, h = V4_GUIDE_H, $fn = 12);",
             "posts": "for (sx = [-1, 1]) translate([sx > 0 ? 30 : -50, V4_WALL_Y, V4_POST_Z0]) cube([20, 20, V4_POST_L]);",
             "back wall": "v4_back_wall();", "side plates": "v4_side_plate(1); v4_side_plate(-1);"}
    k = list(parts)
    for i in range(len(k)):
        for j in range(i + 1, len(k)):
            jobs.append((f"fixed pair {k[i]} / {k[j]}", head0 + f"intersection() {{ union() {{ {parts[k[i]]} }} union() {{ {parts[k[j]]} }} }}"))
    with ThreadPoolExecutor(6) as ex:
        vols = list(ex.map(lambda j: run(j[1]), jobs))
    bad = [(n, v) for (n, _), v in zip(jobs, vols) if v >= 0.01]
    print(f"geometry: {len(jobs)} checks, {len(bad)} overlaps")
    for n, v in bad:
        print(f"  OVERLAP {v:.3f} mm3: {n}")
    # the ball at the hole (M lowest): climb / pinch margins
    D, H = 19.05, 23.2      # H: the centre keeper's entry hole (CK_HOLE_W): the rims the ball meets
    R = D / 2
    UP, ANG, OV = 2.5, 10, 1.2

    def zc(g, a):
        a = math.radians(a)
        return (R - g) * math.tan(a) + R / math.cos(a)

    zf0 = -2 + OV - zc(1, ANG)
    mc = mp = 99.0
    ROLL_DZ = 20 * math.sin(math.radians(1.15))    # a lane's height error from roll (2 mm across the 100 sides)
    for g in (1.0, 1.87, 2.75, 4.5):
        for reset in (False, True):
            zf = (-2 + OV - zc(g, ANG)) if reset else zf0
            for a in (8, 10, 12):
                for slow in (-18, -16):
                    h = 15 + slow
                    for rz in (-ROLL_DZ, ROLL_DZ):
                        c = zf + zc(g, a) + rz
                        mc = min(mc, (c - R) - (h - H / 2))
                        mp = min(mp, (h + H / 2 + UP) - (c + R))
    ok_ball = mc >= 0 and mp >= 0.3
    lat = (H - D) / 2 - (20 - D) / 2
    print(f"sideways: ball ±{(20 - D) / 2:.3f} in its lane; the keeper hole takes ±{(H - D) / 2:.3f} → M may wander ±{lat:.2f} in x")
    print(f"ball at the hole: worst climb margin {mc:.2f} (≥ 0), worst pinch margin {mp:.2f} (≥ 0.3) → {'OK' if ok_ball else 'FAIL'}")
    sys.exit(1 if bad or not ok_ball else 0)


if __name__ == "__main__":
    main()
