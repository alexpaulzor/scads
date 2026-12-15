#!/usr/bin/env python3
"""Assembled (not exploded) views of rig_bottom.scad, a colour section through the posts and M's keeper, and an
animation of M's full stroke with the link tilting.

    python3 marbles/clock/rig_bottom_motion.py          # -> marbles/views/rig_bottom_assembled.png, rig_bottom_motion.gif
    python3 marbles/clock/rig_bottom_motion.py --still  # just the stills
"""
import math
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import PathPatch  # noqa: E402
from matplotlib.path import Path as MPath  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

HERE = Path(__file__).resolve().parent
SCAD = HERE / "rig_bottom.scad"
VIEWS = HERE.parent / "views"
STROKE, LINK_TILT = 34.0, 16.52
SEC_Z = 12.0
ENTRY = "v4" if "--entry" in sys.argv and sys.argv[sys.argv.index("--entry") + 1] == "v4" else "v3"
BASE = {"show_sweep": "false", "ENTRY": f'"{ENTRY}"'}
SUF = "_v4" if ENTRY == "v4" else ""
CAMS = {   # gimbal cameras: translate x,y,z, rot x,y,z, distance
    "front-left": "0,-40,20,62,0,-35,620",
    "front-right": "0,-40,20,62,0,35,620",
    "keeper side, low": "0,-20,10,80,0,0,420",
}
# section groups: name -> (colour, label)
GROUPS = {"sec_f": ("#c9c9c9", "F (fixed)"), "sec_entry": ("#e9c46a", "entry plates (fixed)"), "sec_posts": ("#2a9d8f", "2020 posts (fixed)"),
          "sec_m_body": ("#9db4c0", "M + sieve (moving)"), "sec_m_keeper": ("#f4a3c0", "M keeper (moving)"),
          "sec_m_hw": ("#555555", "KP08 / shaft / SK8 / link (moving)")}


def shot(cam, defs, out, size="800,800"):
    args = sum((["-D", f"{k}={v}"] for k, v in {**BASE, **defs}.items()), [])
    subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={cam}", f"--imgsize={size}", "--projection=p",
                    "--colorscheme=Tomorrow", *args, str(SCAD)], check=True, capture_output=True)


def label(src, text, out):
    subprocess.run(["convert", str(src), "-gravity", "north", "-pointsize", "24", "-annotate", "+0+12", text, str(out)], check=True)


def state(phase):
    """M's stroke and the link's tilt through one swing (both follow the swing's sine)"""
    return STROKE / 2 * math.sin(phase), LINK_TILT * math.sin(phase)


def section(group, s, tilt, d):
    svg = Path(d) / f"{group}_{s:.2f}.svg"
    subprocess.run(["openscad", "-D", f'part="{group}"', "-D", f"s={s:.3f}", "-D", f"tilt={tilt:.3f}", "-D", f"sec_z={SEC_Z}", "-D", f'ENTRY="{ENTRY}"',
                    "-D", "show_balls=false", "-o", str(svg), str(SCAD)], capture_output=True)
    if not svg.exists():          # nothing of this group at sec_z (e.g. M's body is above the cut when M is up)
        return []
    m = re.search(r'd="([^"]*)"', svg.read_text(), re.S)
    if not m:
        return []
    rings = []
    for sub in re.findall(r"M([^M]*)", m.group(1)):
        pts = [(x, -y) for x, y in (tuple(map(float, p.split(","))) for p in re.findall(r"-?[\d.]+,-?[\d.e-]+", sub))]   # svg y is down
        if len(pts) >= 3:
            rings.append(pts)
    return rings


def rings_to_patch(rings, col):
    verts, codes = [], []
    for r in rings:
        verts += r + [r[0]]
        codes += [MPath.MOVETO] + [MPath.LINETO] * (len(r) - 1) + [MPath.CLOSEPOLY]
    return PathPatch(MPath(verts, codes), facecolor=col, edgecolor="black", lw=0.4)


def even_odd(rings):
    g = Polygon()
    for r in rings:
        g = g.symmetric_difference(Polygon(r).buffer(0))
    return g


def section_png(s, tilt, out, d, title=""):
    secs = {g: section(g, s, tilt, d) for g in GROUPS}
    keeper = even_odd(secs["sec_m_keeper"])
    fixed = unary_union([even_odd(secs["sec_entry"]), even_odd(secs["sec_posts"])])
    hw = even_odd(secs["sec_m_hw"])
    gap_k = keeper.distance(fixed) if not keeper.is_empty else float("nan")
    gap_h = hw.distance(fixed) if not hw.is_empty else float("nan")
    fig = plt.figure(figsize=(12, 6))
    axs = [fig.add_axes([0.03, 0.08, 0.5, 0.82]), fig.add_axes([0.56, 0.5, 0.2, 0.4]), fig.add_axes([0.78, 0.5, 0.2, 0.4])]
    for ax in axs:
        for g, (col, _) in GROUPS.items():
            if secs[g]:
                ax.add_patch(rings_to_patch(secs[g], col))
        ax.set_aspect("equal")
    axs[0].set_xlim(-62, 62); axs[0].set_ylim(-110, 25)
    axs[0].set_title(f"section at z {SEC_Z:g} from above (+y = toward F){title}", fontsize=10)
    for ax, x0, nm in ((axs[1], -40, "left post"), (axs[2], 40, "right post")):
        ax.set_xlim(x0 - 9, x0 + 9); ax.set_ylim(-19, -7)
        ax.set_title(f"{nm} vs M keeper (zoom)", fontsize=9)
        ax.axhline(-10 - 2.63, color="#d62828", lw=0.6, ls=":")
        ax.axhline(-13.63, color="#d62828", lw=0.6, ls=":")
    gh_txt = f"{gap_h:.2f} mm" if gap_h == gap_h else "none at this height"
    fig.text(0.56, 0.36, f"M keeper to nearest fixed part: {gap_k:.2f} mm\nKP08 / shaft / SK8 / link to fixed parts: {gh_txt}\n"
             f"(s {s:+.1f}, link tilt {tilt:+.1f})", fontsize=11)
    handles = [plt.Rectangle((0, 0), 1, 1, fc=c, ec="black", lw=0.4) for c, _ in GROUPS.values()]
    fig.legend(handles, [lab for _, lab in GROUPS.values()], loc="lower right", fontsize=9, ncol=2, frameon=False)
    fig.savefig(out, dpi=100)
    plt.close(fig)
    return gap_k, gap_h


def main():
    VIEWS.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        rows = []
        for tag, s in (("M down (s -17)", -17.0), ("M up (s +17)", 17.0)):
            tilt = LINK_TILT * s / 17
            tiles = []
            for i, (name, cam) in enumerate(CAMS.items()):
                raw, lab = d / f"r{i}.png", d / f"{tag[2:4]}{i}.png"
                shot(cam, {"s": f"{s}", "tilt": f"{tilt}"}, raw, size="700,700")
                label(raw, f"{name}, {tag}", lab)
                tiles.append(str(lab))
            sec = d / f"sec{len(rows)}.png"
            gk, gh = section_png(s, tilt, sec, d, f", {tag}")
            print(f"{tag}: keeper gap {gk:.2f}, hardware gap {gh:.2f}")
            secr = d / f"secr{len(rows)}.png"
            subprocess.run(["convert", str(sec), "-resize", "x700", str(secr)], check=True)
            row = d / f"row{len(rows)}.png"
            subprocess.run(["convert", *tiles, str(secr), "+append", str(row)], check=True)
            rows.append(str(row))
        out = VIEWS / f"rig_bottom{SUF}_assembled.png"
        subprocess.run(["convert", *rows, "-append", str(out)], check=True)
        print(out)
        if "--still" in sys.argv:
            return
        # animation: one full swing; each frame = front-left view + the section
        n = 24

        def make(k):
            s, tilt = state(2 * math.pi * k / n)
            raw, lab, sec, secr = (d / f"{x}{k:02d}.png" for x in ("fa", "fb", "fc", "fd"))
            shot(CAMS["front-left"], {"s": f"{s:.3f}", "tilt": f"{tilt:.3f}"}, raw, size="600,600")
            label(raw, f"front-left   s {s:+5.1f}  tilt {tilt:+5.1f}", lab)
            gk, gh = section_png(s, tilt, sec, d)
            subprocess.run(["convert", str(sec), "-resize", "x600", str(secr)], check=True)
            fr = d / f"frame{k:02d}.png"
            subprocess.run(["convert", str(lab), str(secr), "+append", str(fr)], check=True)
            return str(fr), gk, gh

        with ThreadPoolExecutor(4) as ex:
            res = list(ex.map(make, range(n)))
        print(f"over the swing: keeper gap min {min(r[1] for r in res):.2f}, hardware gap min {min(r[2] for r in res):.2f}")
        gif = VIEWS / f"rig_bottom{SUF}_motion.gif"
        subprocess.run(["convert", "-delay", "12", "-loop", "0", *[r[0] for r in res], "-layers", "Optimize", str(gif)], check=True)
        print(gif)


if __name__ == "__main__":
    main()
