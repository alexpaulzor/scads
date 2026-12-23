#!/usr/bin/env python3
"""Animated GIF of a MuJoCo run of the magnet-on-M feeder (final geometry): FRONT view (world, around the queue end:
balls, M's plies, the two magnets) and SIDE view across the queue (rails with the level pan, stop, pawl).
    python3 marbles/clock/m_magnet_anim.py SWING OUT.gif"""
import io
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_mj as J  # noqa: E402
import m_magnet_parts as MP  # noqa: E402

sw, out = float(sys.argv[1]), sys.argv[2]
R, PIV, E = MP.R, MP.PIV, MP.E
c, d = MP.C, MP.derived(); Q = d["Q"]
kw = dict(MAG_F=40, SOCKET=6, TIPPER=1, T_REL=0.2, FLAT_LEN=11)
kw.update({k: float(v) for k, v in (a.split("=") for a in sys.argv[3:])})
GATE = kw.get("TIPPER") == 4
if GATE:
    import m_gate as MG, m_gate_parts as GP
    gpar = GP.gate_params(); gg = GP.derived_gate()
r = J.run(sw, **kw)
H = r["hist"]
frames = []
sl = math.tan(math.radians(3))
for t, thd, s, P in H[::2]:
    th = math.radians(thd); cs, sn = math.cos(th), math.sin(th)
    W = lambda x, z: (sn * (PIV - z) + cs * x, PIV - (cs * (PIV - z) - sn * x))
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 5.2), gridspec_kw=dict(width_ratios=[1.6, 1]))
    # front (world x-z)
    a.add_patch(Polygon([W(x, z) for x, z in ((-48, c["MEXT_Z0"] + s), (48, c["MEXT_Z0"] + s), (48, 40 + s), (-48, 40 + s))],
                        fc="khaki", ec="k", alpha=0.35))
    for xl in (27.0, -27.0):
        zb = d["Z_BALL"][xl] + s
        a.add_patch(Polygon([W(x, z) for x, z in ((xl - 16, zb - 6.5), (xl + 16, zb - 6.5), (xl + 16, zb + 6.5), (xl - 16, zb + 6.5))],
                            fc="dimgray", alpha=0.6))
        a.text(*W(xl - 6, zb + 9), f"{xl:+.0f}", fontsize=7)
    a.add_patch(Rectangle((Q[0] - 6, d["RAIL_TOP"] - 8), 12, 8, fc="silver", ec="k"))
    for i, p in enumerate(P):
        a.add_patch(Circle((p[0], p[2]), R, fc="steelblue", ec="k"))
        a.text(p[0] - 2, p[2] - 2, str(i), fontsize=7, color="w")
    a.set_xlim(Q[0] - 160, Q[0] + 160); a.set_ylim(Q[2] - 40, Q[2] + 110); a.set_aspect("equal"); a.grid(alpha=0.25)
    a.set_title(f"FRONT (world)  swing {sw:g}  theta {thd:+5.1f}  M s {s:+5.1f}", fontsize=9)
    # side (y-z) across the queue: only what's near the queue end in x
    b.add_patch(Rectangle((30, Q[2] - 30), 5.26, 90, fc="khaki", ec="k", alpha=0.5)); b.text(31, Q[2] + 52, "M", fontsize=8)
    ys = [Q[1] - 80, Q[1] - c["PAN_LEN"], Q[1] + 2]
    zs = [d["RAIL_TOP"] + (80 - c["PAN_LEN"]) * sl, d["RAIL_TOP"], d["RAIL_TOP"]]
    b.fill_between(ys, [z - 5 for z in zs], zs, color="silver")
    b.add_patch(Rectangle((Q[1] + c["STOP_DY"], d["RAIL_TOP"] - 5), 2.63, d["STOP_TOP"] - d["RAIL_TOP"] + 5, fc="sienna"))
    if GATE:
        lift = MG.pawl_height(thd, gpar) if thd > 0 else 0.0
        top = gg["PAWL_DN"] + lift * gg["TRAVEL"] / (gpar["STROKE"] * gpar["LEVER_A"] / gpar["LEVER_B"])
        b.add_patch(Rectangle((gg["Y_PAWL"][0], top - 20), gg["Y_PAWL"][1] - gg["Y_PAWL"][0], 20, fc="tab:brown", alpha=0.85))
        b.text(gg["Y_PAWL"][0] - 12, Q[2] + 30, "pawl " + ("UP" if lift > 1 else "down"), fontsize=8, color="tab:brown")
    for i, p in enumerate(P):
        near = abs(p[0] - Q[0]) < 25
        b.add_patch(Circle((p[1], p[2]), R, fc="steelblue" if near else "none", ec="k" if near else "0.6", ls="-" if near else ":"))
        b.text(p[1] - 2, p[2] - 2, str(i), fontsize=7)
    b.set_xlim(Q[1] - 75, Q[1] + 30); b.set_ylim(Q[2] - 25, Q[2] + 45); b.set_aspect("equal"); b.grid(alpha=0.25)
    b.set_title("SIDE across the queue (dotted = away from the queue end)", fontsize=9)
    fig.tight_layout()
    buf = io.BytesIO(); fig.savefig(buf, dpi=70); plt.close(fig)
    frames.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE))
frames[0].save(out, save_all=True, append_images=frames[1:], duration=60, loop=0)
print(out, len(frames), "frames;", "; ".join(f"ball {i}: {w}" for i, w in enumerate(r["res"])))
