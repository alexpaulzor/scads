#!/usr/bin/env python3
"""Footprint render of a laser .nc file, drawn FROM THE G-CODE ITSELF (not from the part outlines that made it):
laser-on moves coloured by power (full power = cut, lower = etch), rapids as thin dashed grey, the stock outline
from the header, the origin. Writes <file>_nc.png next to the .nc.

    python3 marbles/nc_render.py marbles/gcode/f70_*.nc ...   # render these
    python3 marbles/nc_render.py --missing                      # every .nc in marbles/gcode without a render
"""
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORD = re.compile(r"([GMXYZIJFSP])\s*(-?\d*\.?\d+)")


def parse(path):
    """-> (segments [(x0, y0, x1, y1, kind, power)], stock (w, h) or None, max power)"""
    x = y = 0.0
    on, power, smax, modal = False, 0.0, 1000.0, 0
    segs, stock = [], None
    for raw in Path(path).read_text().splitlines():
        line, _, comment = raw.partition(";")
        m = re.search(r"stock\s+(\d+\.?\d*)\s*x\s*(\d+\.?\d*)", comment)
        if m and stock is None:
            stock = (float(m.group(1)), float(m.group(2)))
        m = re.search(r"of\s+(\d+)\)", comment)
        if m:
            smax = float(m.group(1))
        w = {}
        for k, v in WORD.findall(line.upper()):
            if k in ("G", "M"):
                c = int(float(v))
                if k == "M":
                    on = c in (3, 4) if c in (3, 4, 5) else on
                elif c in (0, 1, 2, 3):
                    modal = c
            else:
                w[k] = float(v)
        if "S" in w:
            power = w["S"]
        if "X" not in w and "Y" not in w:
            continue
        nx, ny = w.get("X", x), w.get("Y", y)
        kind = "rapid" if modal == 0 or not on or power <= 0 else "burn"
        if modal in (2, 3) and kind == "burn":          # arcs: centre offset I J
            cx, cy = x + w.get("I", 0.0), y + w.get("J", 0.0)
            a0, a1 = math.atan2(y - cy, x - cx), math.atan2(ny - cy, nx - cx)
            if modal == 2 and a1 >= a0:
                a1 -= 2 * math.pi
            if modal == 3 and a1 <= a0:
                a1 += 2 * math.pi
            r = math.hypot(x - cx, y - cy)
            n = max(4, int(abs(a1 - a0) * r / 0.5))
            px, py = x, y
            for i in range(1, n + 1):
                a = a0 + (a1 - a0) * i / n
                qx, qy = cx + r * math.cos(a), cy + r * math.sin(a)
                segs.append((px, py, qx, qy, kind, power))
                px, py = qx, qy
        else:
            segs.append((x, y, nx, ny, kind, power))
        x, y = nx, ny
    return segs, stock, smax


def render(path, out=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection
    path = Path(path)
    out = Path(out) if out else path.with_name(path.stem + "_nc.png")
    segs, stock, smax = parse(path)
    burn = [s for s in segs if s[4] == "burn"]
    cut = [((a, b), (c, d)) for a, b, c, d, _, p in burn if p >= 0.9 * smax]
    etch = [((a, b), (c, d)) for a, b, c, d, _, p in burn if p < 0.9 * smax]
    rap = [((a, b), (c, d)) for a, b, c, d, k, _ in segs if k == "rapid"]
    xs = [v for s in burn for v in (s[0], s[2])] or [0]
    ys = [v for s in burn for v in (s[1], s[3])] or [0]
    W, H = stock if stock else (max(xs) + 5, max(ys) + 5)
    fig, ax = plt.subplots(figsize=(8, 8 * min(1.6, max(0.4, H / max(W, 1)))))
    ax.add_patch(plt.Rectangle((0, 0), W, H, fc="#f3e6cf", ec="#b49a70", lw=0.8))
    ax.add_collection(LineCollection(rap, colors="#9a9a9a", linewidths=0.35, linestyles=(0, (2, 2)), alpha=0.6))
    ax.add_collection(LineCollection(etch, colors="#1f6fd1", linewidths=0.9))
    ax.add_collection(LineCollection(cut, colors="#202020", linewidths=0.7))
    ax.plot([0], [0], "o", color="#d11f1f", ms=4)
    lcut = sum(math.dist(*s) for s in cut)
    letch = sum(math.dist(*s) for s in etch)
    ax.set_xlim(-5, W + 5)
    ax.set_ylim(-5, H + 5)
    ax.set_aspect("equal")
    ax.set_title(f"{path.name} (from the G-code)\njob {min(xs):.1f}..{max(xs):.1f} x {min(ys):.1f}..{max(ys):.1f} mm; "
                 f"cut (black) {lcut / 1000:.2f} m, etch (blue) {letch / 1000:.2f} m, rapids dashed, origin red",
                 fontsize=8)
    ax.tick_params(labelsize=7)
    fig.tight_layout()
    fig.savefig(out, dpi=110)
    plt.close(fig)
    return out


def render_missing(folder=HERE / "gcode"):
    done = []
    for nc in sorted(folder.glob("*.nc")):
        png = nc.with_name(nc.stem + "_nc.png")
        if not png.exists() or png.stat().st_mtime < nc.stat().st_mtime:
            done.append(render(nc, png))
    return done


if __name__ == "__main__":
    if "--missing" in sys.argv:
        for p in render_missing():
            print(p)
    else:
        for a in sys.argv[1:]:
            print(render(a))
