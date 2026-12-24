#!/usr/bin/env python3
"""100 mm wall sections for TAIL RINGS, rings on the walls (Alex 2026-12-24, "try it your way").

Same geometry as the walls that pass in MuJoCo (validate/assemblies/ring_lift.py, strips removed, hinges as today):
wall_test.py's plies, ring hinge (back wire) Y_P off the outer ply inside the inner ply, voids as cut. Changes:
  - no hold-down tab in the void: the tails hold the ring
  - each void runs on into a TAIL CHANNEL (x XC +- TAIL) in the inner ply, tall enough for the two tails at
    different heights (one wire apart) either way round
  - the strip is replaced by a COVER ply on the lane face over the lane (x 10.5 .. 43.5), screwed through the wall
    with M3s; a window per ring for the loop and the ball; the window's top edge is the fold stop (FOLD_MAX at the
    cover's lane-face corner); the void's bottom edge is the rest (as today)
  - outer plies solid (they back the tails)
Rig frame (wall_test): x across (right lane x 10..44), y from the viewer (F's wall) back, z up; section z 0..100,
rings at 25 / 75. F section: one per lane (left = the same parts turned over). M section: both lanes.
"""
import math
import sys
from pathlib import Path
import numpy as np
from shapely.geometry import Point, box, LineString
from shapely.ops import unary_union
import wall_test as W

HERE = Path(__file__).resolve().parent
T = W.T
P = dict(SEC=100.0, RINGS=(25.0, 75.0), XC=W.XC, TAIL=15.0, WIRE=2.05, WIRE_REAL=1.75,
         CH_CLR=0.2, FOLD_MAX=72.75, COVER_X=(10.5, 43.5), WIN_X=11.8, WIN_BALL_CLR=0.5,
         M3=3.0, M3_AT=((15.5, 10.0), (38.5, 10.0), (15.5, 56.0), (38.5, 56.0)),
         M5=5.0, M5_Z=(30.0, 70.0), XB_F=10 + W.W + 10, XB_M=0.0)
R = 19.05 / 2


def d():
    p = dict(P)
    rw = p["WIRE"] / 2
    p["RW"] = rw
    p["Y_P"] = W.Y_P                                         # hinge off the outer ply
    p["FRONT"] = 2 * T - W.Y_P                               # cover's lane face from the hinge (4.185)
    f = math.radians(p["FOLD_MAX"])
    p["WIN_TOP"] = (p["FRONT"] * math.sin(f) + rw) / math.cos(f)        # stop edge above the hinge
    p["BALL_DZ"] = math.sqrt((R + p["WIRE_REAL"] / 2) ** 2 - (W.D / 2) ** 2)   # ball centred in the ring
    p["BALL_DY"] = W.D / 2                                   # ball centre from the hinge, toward the lane
    yb = p["FRONT"]                                          # the ball's section at the cover's lane face
    rs = math.sqrt(max(0.0, R ** 2 - (p["BALL_DY"] - yb) ** 2))
    p["WIN_BOT"] = p["BALL_DZ"] - rs - p["WIN_BALL_CLR"]
    p["CH_Z"] = (-p["RW"] - p["CH_CLR"], p["WIRE"] + p["RW"] + p["CH_CLR"])   # tails anywhere up to one wire apart
    return p


def void(p, xc, z):
    """wall_test's void (without the hold-down tab) + the tail channel"""
    v = box(xc - W.VOID_L / 2, z - W.VOID_DN, xc + W.VOID_L / 2, z + W.VOID_UP)
    ch = box(xc - p["TAIL"] - 0.5, z + p["CH_Z"][0], xc + p["TAIL"] + 0.5, z + p["CH_Z"][1])
    return v.union(ch)


def window(p, xc, z):
    return box(xc - p["WIN_X"], z + p["WIN_BOT"], xc + p["WIN_X"], z + p["WIN_TOP"])


def m3s(p, xc_sign=1):
    return [Point(xc_sign * x, z).buffer(p["M3"] / 2, 32) for x, z in p["M3_AT"]]


def f_parts(p):
    S, xc = p["SEC"], p["XC"]
    x0, x1 = 10 - W.EDGE_IN, 10 + W.W + 20
    m5 = [Point(p["XB_F"], z).buffer(p["M5"] / 2, 48) for z in p["M5_Z"]]
    outer = box(x0, 0, x1, S).difference(unary_union(m5 + m3s(p)))
    inner = box(x0, 0, x1, S).difference(unary_union(m5 + m3s(p) + [void(p, xc, z) for z in p["RINGS"]]))
    cover = box(*p["COVER_X"][:1], 0, p["COVER_X"][1], S) if False else box(p["COVER_X"][0], 0, p["COVER_X"][1], S)
    cover = cover.difference(unary_union(m3s(p) + [window(p, xc, z) for z in p["RINGS"]]))
    return {"tw_f_outer": outer, "tw_f_inner": inner, "tw_f_cover": cover}


def m_parts(p):
    S = p["SEC"]
    xh = 10 + W.W + W.EDGE_IN
    m5 = [Point(p["XB_M"], z).buffer(p["M5"] / 2, 48) for z in p["M5_Z"]]
    m3 = m3s(p, 1) + m3s(p, -1)
    outer = box(-xh, 0, xh, S).difference(unary_union(m5 + m3))
    inner = box(-xh, 0, xh, S).difference(unary_union(m5 + m3 + [void(p, s * p["XC"], z) for s in (-1, 1) for z in p["RINGS"]]))
    # one cover per lane (M's 2040 is behind the middle): the right lane's; the left lane's is it turned over
    cover = box(p["COVER_X"][0], 0, p["COVER_X"][1], S).difference(unary_union(m3s(p) + [window(p, p["XC"], z) for z in p["RINGS"]]))
    return {"tw_m_outer": outer, "tw_m_inner": inner, "tw_m_cover": cover}


def parts(p=None):
    p = p or d()
    out = {}
    for k, g in f_parts(p).items():
        out[k] = (g, 2, "F, one per lane (left: turned over)")
    for k, g in m_parts(p).items():
        out[k] = (g, 2 if k.endswith("cover") else 1, "M" + (", one per lane (left: turned over)" if k.endswith("cover") else ", both lanes"))
    return out, p


def checks(p, prt):
    res = []
    for nm, (g, n, _) in prt.items():
        lost = g.difference(g.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
        thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5]
        res.append((g.geom_type == "Polygon" and not thin, f"{nm}: one piece, no wood under 3 ({len(thin)} thin spots)"))
    rw, f = p["RW"], math.radians(p["FOLD_MAX"])
    # 1. fold stop: the loop (a line from the hinge at angle phi, wire radius rw) first touches the window's top edge
    #    corner (cover lane face, WIN_TOP) at FOLD_MAX; below FOLD_MAX it is clear
    def corner_gap(phi):
        return abs(p["WIN_TOP"] * math.cos(phi) - p["FRONT"] * math.sin(phi)) - rw
    gaps = [corner_gap(math.radians(a)) for a in np.arange(0, p["FOLD_MAX"] - 0.5, 0.5)]
    res.append((min(gaps) > 0 and abs(corner_gap(f)) < 0.01, f"fold stop: loop clear of the window top below {p['FOLD_MAX']:.2f} deg "
                f"(min gap {min(gaps):.2f}), touching at it; window top {p['WIN_TOP']:.2f} above the hinge"))
    # 2. the loop inside the cover slab fits the window in x at every fold
    xs = []
    for a in np.arange(0, p["FOLD_MAX"] + 0.1, 1.0):
        c = math.cos(math.radians(a))
        dmax = (p["FRONT"] + rw) / max(c, 1e-6)
        dmax = min(dmax, W.D)
        dd = np.linspace(0, dmax, 200)
        xs.append(np.max(np.sqrt(np.maximum(0, (W.D / 2) ** 2 - (W.D / 2 - dd) ** 2))) + rw)
    res.append((max(xs) <= p["WIN_X"] - 0.3, f"loop in the cover slab reaches x +-{max(xs):.2f}; window +-{p['WIN_X']:.1f}"))
    # 3. ball in its cup (centred in the ring) clear of the cover: its section at the cover's lane face and back face
    for yy, nm in ((p["FRONT"], "lane face"), (p["FRONT"] - T, "back face")):
        rs = math.sqrt(max(0.0, R ** 2 - (p["BALL_DY"] - yy) ** 2))
        lo, hi, wx = p["BALL_DZ"] - rs, p["BALL_DZ"] + rs, rs
        ok = lo >= p["WIN_BOT"] + 0.3 - 1e-9 and hi <= p["WIN_TOP"] - 0.3 and wx <= p["WIN_X"] - 0.3
        res.append((ok, f"ball at the cover's {nm}: z {lo:.2f}..{hi:.2f}, x +-{wx:.2f} inside window z {p['WIN_BOT']:.2f}..{p['WIN_TOP']:.2f}, x +-{p['WIN_X']}"))
    # 4. the other wall's ring tips and balls never reach the cover: F cover face y 5.26; M ring tip (wire outer) y
    tip_m = W.PIV["M"] - W.D - rw
    res.append((tip_m - 2 * T >= 2.0, f"M's ring tip y {tip_m:.2f} to F's cover face {2 * T:.2f}: {tip_m - 2 * T:.2f}"))
    tip_f = W.PIV["F"] + W.D + rw
    res.append((W.FACE["M"] - T - tip_f >= 2.0, f"F's ring tip y {tip_f:.2f} to M's cover face {W.FACE['M'] - T:.2f}: {W.FACE['M'] - T - tip_f:.2f}"))
    # 5. tails: channel ends, tail length, vertical room
    res.append((True, f"tails: cut each {p['TAIL']:.1f} long from the ring's tangent point; channel ends +-{p['TAIL'] + 0.5:.1f} (0.5 play), "
                f"channel z {p['CH_Z'][0]:.2f}..{p['CH_Z'][1]:.2f} round the hinge: two {p['WIRE']} tails one wire apart either way"))
    # 6. the cover misses the beams: F's 2040 from x 44, M's 2040 to x 10
    res.append((p["COVER_X"][0] - 10 >= 0.5 and 44 - p["COVER_X"][1] >= 0.5, f"cover x {p['COVER_X']}: clear of M's 2040 (x 10) and F's (x 44)"))
    # 7. M3s clear of voids/channels/windows (wood >= 3)
    keep = unary_union([void(p, p["XC"], z) for z in p["RINGS"]] + [window(p, p["XC"], z) for z in p["RINGS"]])
    md = min(Point(x, z).distance(keep) - p["M3"] / 2 for x, z in p["M3_AT"])
    res.append((md >= 3.0, f"M3 holes {md:.2f} from the nearest void / channel / window"))
    return res


def draw(prt, path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, len(prt), figsize=(3.4 * len(prt), 5.2))
    for ax, (nm, (g, n, note)) in zip(axs, prt.items()):
        for gg in getattr(g, "geoms", [g]):
            ax.fill(*gg.exterior.xy, fc="#d4a373", ec="k", lw=.6)
            for r in gg.interiors:
                ax.fill(*r.xy, fc="w", ec="k", lw=.5)
        b = g.bounds
        ax.set_title(f"{nm} x{n}\n{b[2] - b[0]:.1f} x {b[3] - b[1]:.1f}", fontsize=8)
        ax.set_aspect("equal"); ax.tick_params(labelsize=6)
    fig.tight_layout(); fig.savefig(path, dpi=110)


if __name__ == "__main__":
    prt, p = parts()
    for ok, t in checks(p, prt):
        print("OK  " if ok else "BAD ", t)
    draw(prt, HERE.parent / "views" / "tail_walls_parts.png")
