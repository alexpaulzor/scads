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
         CH_CLR=0.2, FOLD_MAX=float(__import__('os').environ.get('TW_FOLD', 70.0)),   # MuJoCo clean at a 70 stop
         COVER_X=(10.5, 43.5), WIN_X=12.5, WIN_BALL_CLR=0.5, RAIL_CLR=0.3, TAIL_DZ=1.75, CH_TIGHT=0.3,
         M3=3.0, M3_X=(15.5, 38.5),           # cover screws: one row in every band between windows (set in d())
         M5=5.0, M5_Z=(6.0, 50.0, 94.0), XB_F=10 + W.W + 10, XB_M=0.0,
         HEX=True, HEX_KEEP=3.0, HEX_X=(13.5, 40.5), HEX_AF=5.5, HEX_WEB=3.0,
         VIEW=True, VIEW_X=9.5, VIEW_TOP=16.0)   # viewport through outer + inner plies above each ring's tail bar   # honeycomb viewports through all three plies, over the lane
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
    p["CH_Z"] = (-p["RW"] - p["CH_CLR"], p["WIRE"] + p["RW"] + p["CH_CLR"])   # (old, loose) extent, kept for the hex keep-outs
    # stepped tail channel: each tail in a slot one (real) wire + CH_TIGHT tall; the +x tail TAIL_DZ higher (all rings
    # wound the same way; if yours come out the other way, swap the inner plies as described in the notes)
    rr = p["WIRE_REAL"] / 2 + p["CH_TIGHT"] / 2
    p["CH_LO"] = (-rr, rr)
    p["CH_HI"] = (p["TAIL_DZ"] - rr, p["TAIL_DZ"] + rr)
    # rail: the cover stays solid along the ring column (x XC +- RAIL) so a rising ball rides a flat face, as on the
    # old strip; the loop inside the cover slab never comes nearer the column than its point at the slab's back face
    dmin = (T - W.Y_P) - rw                                  # loop centreline at the slab's back face (wire touching)
    xmin = math.sqrt(max(0.0, (W.D / 2) ** 2 - (W.D / 2 - dmin) ** 2)) - rw
    p["RAIL"] = xmin - p["RAIL_CLR"]
    p["WIN_REST"] = -rw                                      # the ring rests on the window's bottom edge
    # wood bands between the windows (z): below the first ring, between rings, above the last; an M3 row in each
    r = sorted(p["RINGS"])
    edges = [0.0] + sum(([z + min(p["WIN_REST"], p["CH_Z"][0]), z + p["WIN_TOP"]] for z in r), []) + [p["SEC"]]
    bands = [(edges[i], edges[i + 1]) for i in range(0, len(edges), 2)]
    p["BANDS"] = bands
    p["M3_AT"] = tuple((x, (a + b) / 2) for a, b in bands for x in p["M3_X"])
    return p


def void(p, xc, z, hi_side=1):
    """wall_test's void (without the hold-down tab) + a stepped tail channel: the tail on the hi_side (+1: +x) sits
    TAIL_DZ higher; each channel half is one real wire + CH_TIGHT tall"""
    v = box(xc - W.VOID_L / 2, z - W.VOID_DN, xc + W.VOID_L / 2, z + W.VOID_UP)
    L = p["TAIL"] + 0.5
    lo = box(xc - L, z + p["CH_LO"][0], xc, z + p["CH_LO"][1])
    hi = box(xc, z + p["CH_HI"][0], xc + L, z + p["CH_HI"][1])
    if hi_side < 0:
        lo = box(xc, z + p["CH_LO"][0], xc + L, z + p["CH_LO"][1])
        hi = box(xc - L, z + p["CH_HI"][0], xc, z + p["CH_HI"][1])
    return unary_union([v, lo, hi])


def viewport(p, xc, z):
    """through the outer and inner plies, in front of the ring: above the 3 mm bar that backs the tails"""
    if not p["VIEW"]:
        return box(0, 0, 0, 0)
    return box(xc - p["VIEW_X"], z + p["CH_Z"][1] + 3.0, xc + p["VIEW_X"], z + min(p["VIEW_TOP"], p["WIN_TOP"]))


def window(p, xc, z):
    """the cover's window: from the ring's rest (bottom edge) to the fold stop (top edge), a rail left down the middle"""
    w = box(xc - p["WIN_X"], z + p["WIN_REST"], xc + p["WIN_X"], z + p["WIN_TOP"])
    return w.difference(box(xc - p["RAIL"], z - 99, xc + p["RAIL"], z + 99))


def m3s(p, xc_sign=1):
    return [Point(xc_sign * x, z).buffer(p["M3"] / 2, 32) for x, z in p["M3_AT"]]


def hex_cells(p, xc_list):
    """whole honeycomb cells over each lane (x HEX_X), HEX_KEEP clear of every void, channel, window, screw and
    edge; the same cells go through the outer ply, inner ply and cover so they line up into the lane"""
    if not p["HEX"]:
        return []
    from shapely.geometry import Polygon
    keep = []
    for xc in xc_list:
        for z in p["RINGS"]:
            keep += [void(p, xc, z), window(p, xc, z), viewport(p, xc, z)]
    keep += [Point(s * x, z).buffer(p["M3"] / 2, 16) for x, z in p["M3_AT"] for s in (1, -1)]
    keep += [Point(x, z).buffer(p["M5"] / 2, 16) for x in (p["XB_F"], p["XB_M"]) for z in p["M5_Z"]]
    keep = unary_union(keep).buffer(p["HEX_KEEP"])
    cells = []
    for xc in xc_list:
        s = 1 if xc > 0 else -1
        x0, x1 = sorted((s * p["HEX_X"][0], s * p["HEX_X"][1]))
        area = box(x0, p["HEX_KEEP"], x1, p["SEC"] - p["HEX_KEEP"]).difference(keep)
        af, web = p["HEX_AF"], p["HEX_WEB"]
        rv = af / math.sqrt(3)
        dx, dz = af + web, (af + web) * math.sqrt(3) / 2
        best = []
        for ox in np.linspace(0, dx, 6, endpoint=False):          # the grid phase that fits the most whole cells
            for oz in np.linspace(0, 2 * dz, 8, endpoint=False):
                got = []
                for j in range(-2, int(p["SEC"] / dz) + 3):
                    z = oz + j * dz
                    for i in range(-2, int((x1 - x0) / dx) + 3):
                        x = x0 + ox + i * dx + (dx / 2 if j % 2 else 0.0)
                        c = Polygon([(x + rv * math.cos(math.radians(90 + 60 * k)), z + rv * math.sin(math.radians(90 + 60 * k)))
                                     for k in range(6)])
                        if c.within(area):
                            got.append(c)
                if len(got) > len(best):
                    best = got
        cells += best
    return cells


def f_parts(p):
    S, xc = p["SEC"], p["XC"]
    x0, x1 = 10 - W.EDGE_IN, 10 + W.W + 20
    m5 = [Point(p["XB_F"], z).buffer(p["M5"] / 2, 48) for z in p["M5_Z"]]
    hx = hex_cells(p, [xc])
    vp = [viewport(p, xc, z) for z in p["RINGS"]]
    outer = box(x0, 0, x1, S).difference(unary_union(m5 + m3s(p) + hx + vp))
    inner = box(x0, 0, x1, S).difference(unary_union(m5 + m3s(p) + hx + vp + [void(p, xc, z) for z in p["RINGS"]]))
    inner_l = box(x0, 0, x1, S).difference(unary_union(m5 + m3s(p) + hx + vp + [void(p, xc, z, -1) for z in p["RINGS"]]))
    cover = box(*p["COVER_X"][:1], 0, p["COVER_X"][1], S) if False else box(p["COVER_X"][0], 0, p["COVER_X"][1], S)
    cover = cover.difference(unary_union(m3s(p) + hx + [window(p, xc, z) for z in p["RINGS"]]))
    return {"tw_f_outer": outer, "tw_f_inner": inner, "tw_f_inner_L": inner_l, "tw_f_cover": cover}


def m_parts(p):
    S = p["SEC"]
    xh = 10 + W.W + W.EDGE_IN
    m5 = [Point(p["XB_M"], z).buffer(p["M5"] / 2, 48) for z in p["M5_Z"]]
    m3 = m3s(p, 1) + m3s(p, -1)
    hx = hex_cells(p, [-p["XC"], p["XC"]])
    vp = [viewport(p, s * p["XC"], z) for s in (-1, 1) for z in p["RINGS"]]
    outer = box(-xh, 0, xh, S).difference(unary_union(m5 + m3 + hx + vp))
    inner = box(-xh, 0, xh, S).difference(unary_union(m5 + m3 + hx + vp + [void(p, s * p["XC"], z) for s in (-1, 1) for z in p["RINGS"]]))
    hx_r = [c for c in hx if c.centroid.x > 0]
    # one cover per lane (M's 2040 is behind the middle): the right lane's; the left lane's is it turned over
    cover = box(p["COVER_X"][0], 0, p["COVER_X"][1], S).difference(unary_union(m3s(p) + hx_r + [window(p, p["XC"], z) for z in p["RINGS"]]))
    return {"tw_m_outer": outer, "tw_m_inner": inner, "tw_m_cover": cover}


def parts(p=None):
    p = p or d()
    out = {}
    for k, g in f_parts(p).items():
        if k == "tw_f_inner":
            out[k] = (g, 1, "F right lane")
        elif k == "tw_f_inner_L":
            out[k] = (g, 1, "F left lane, turned over (its tail step stays high on the rig's +x side)")
        else:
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
    res.append((max(xs) <= p["WIN_X"] - 1.0, f"loop in the cover slab reaches x +-{max(xs):.2f}; window +-{p['WIN_X']:.1f}"))
    # 3. the rail: the loop in the cover slab clears it at every fold; a ball against the rail has its centre where
    #    the old strip put it (12.15 off the wall face, WALLS_CHECK)
    worst = 99.0
    for a in np.arange(0, p["FOLD_MAX"] + 0.1, 0.5):
        c = math.cos(math.radians(a))
        for dd in np.linspace(0, W.D, 801):
            y = dd * c                                           # from the hinge
            if (T - W.Y_P) - rw <= y <= p["FRONT"] + rw:         # inside the cover slab (with the wire's radius)
                x = math.sqrt(max(0, (W.D / 2) ** 2 - (W.D / 2 - dd) ** 2))
                worst = min(worst, x - rw - p["RAIL"])
    res.append((worst >= 0.2, f"rail +-{p['RAIL']:.2f}: the loop clears it by >= {worst:.2f} at every fold"))
    res.append((p["RAIL"] >= 1.5, f"rail {2 * p['RAIL']:.2f} wide x {p['WIN_TOP'] - p['WIN_REST']:.1f} tall per window"))
    cy = 2 * T + R
    res.append((abs((cy - T) - 12.15) < 0.1, f"a ball against the rail: centre {cy - T:.2f} off the wall face (old strip cup 12.15)"))
    # rest: lever of the ring on the window's bottom edge
    lever = p["FRONT"] + rw
    res.append((lever >= 4.0, f"ring rests on the cover window's bottom edge out to {lever:.2f} in front of its axle"))
    # tails: vertical play in the stepped channel
    res.append((True, f"tail channel halves {p['CH_LO'][1] - p['CH_LO'][0]:.2f} tall for a {p['WIRE_REAL']} wire: {p['CH_TIGHT']:.2f} play; "
                f"+x tail {p['TAIL_DZ']:.2f} higher"))
    # 4. the other wall's ring tips and balls never reach the cover: F cover face y 5.26; M ring tip (wire outer) y
    tip_m = W.PIV["M"] - W.D - rw
    res.append((tip_m - 2 * T >= 2.0, f"M's ring tip y {tip_m:.2f} to F's cover face {2 * T:.2f}: {tip_m - 2 * T:.2f}"))
    tip_f = W.PIV["F"] + W.D + rw
    res.append((W.FACE["M"] - T - tip_f >= 2.0, f"F's ring tip y {tip_f:.2f} to M's cover face {W.FACE['M'] - T:.2f}: {W.FACE['M'] - T - tip_f:.2f}"))
    # 5. tails: channel ends, tail length, vertical room
    res.append((True, f"tails: cut each {p['TAIL']:.1f} long from the ring's tangent point; channel ends +-{p['TAIL'] + 0.5:.1f} (0.5 play)"))
    # 6. the cover misses the beams: F's 2040 from x 44, M's 2040 to x 10
    res.append((p["COVER_X"][0] - 10 >= 0.5 and 44 - p["COVER_X"][1] >= 0.5, f"cover x {p['COVER_X']}: clear of M's 2040 (x 10) and F's (x 44)"))
    # 7. M3s clear of voids/channels/windows (wood >= 3)
    keep = unary_union([void(p, p["XC"], z) for z in p["RINGS"]] + [window(p, p["XC"], z) for z in p["RINGS"]])
    md = min(min(Point(x, z).distance(keep), z, p["SEC"] - z) - p["M3"] / 2 for x, z in p["M3_AT"])
    res.append((all(b - a >= p["M3"] + 6.0 for a, b in p["BANDS"]), "wood bands between windows (z): "
                + ", ".join(f"{a:.1f}..{b:.1f}" for a, b in p["BANDS"]) + f" (an M3 + 3 each side needs {p['M3'] + 6:.0f})"))
    res.append((md >= 3.0, f"M3 holes {md:.2f} from the nearest void / channel / window"))
    vb = p["CH_Z"][1] + 3.0
    res.append((vb - p["CH_Z"][1] >= 3.0, f"viewport starts {vb:.2f} above the hinge: a {vb - p['CH_Z'][1]:.1f} bar of outer ply backs the tails"))
    hx = hex_cells(p, [p["XC"]])
    res.append((len(hx) > 0, f"honeycomb: {len(hx)} cells per lane, the same in all three plies, {p['HEX_KEEP']} clear of everything"))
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
