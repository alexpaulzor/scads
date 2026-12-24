#!/usr/bin/env python3
"""100 mm lift section for TAIL RINGS (Alex 2026-12-24): one coil turn, both ends straightened along the back tangent
as the axle. No strip, no solder. Replaces the 200 ring-on-wall sections, one F section per lane and one M section
for both lanes; the rig's width and the rings' hinge positions are unchanged (MuJoCo: validate/assemblies/ring_lift.py
with the strips removed lifts +50/cycle at strokes 105/122/180, both tilts).

Rig frame (wall_test): x across (lanes +-27), y from the viewer (F side) back to M's wall, z up; section z 0..100,
rings at z 25 and 75. Hinge (tail axle) at y 1.075 on F, 31.555 on M (as today).

F section (right lane; the left lane uses the same parts turned over):
  f_back   P1, y -5.26..-2.63: the backing plate; cheeks and bars tab into it; 2 M5 into F's front slot (x 54)
  f_mid    P2, y -2.63..0: spacer over F's beam + the guide edge into M's lane slot (x 6..10) + bridges
  f_spacer P3, y 0..2.63: spacer over F's beam
M section (both lanes): m_back P1 y 35.26..37.89, m_mid P2 y 32.63..35.26, m_spacer P3 y 30..32.63
  (P2 and P3 both carry the guide edges into F's lane slots, x 42.5..48, like the old M wall), 2 M5 into M's back slot
Per ring: 2 cheeks (vertical slot for the tails: they may sit up to one wire apart in height, the ring finds its
  height on the rest bar), a rest bar under the ring's back (bitten clear of the ball), a top bar (fold stop 75 deg).
"""
import math
import sys
from pathlib import Path
import numpy as np
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
T = 2.63
CLR = 0.15
P = dict(
    SEC=100.0, RINGS=(25.0, 75.0), XC=27.0, D=20.0, WIRE=1.75,
    YH_F=1.075, YH_M=31.555,             # hinge (axle) y, as today
    FACE_F=-2.63, FACE_M=35.26,          # backing plates' lane faces: hinge HOLE_OFF in front of them
    CHEEK_IN=11.8,                       # cheek inner faces at XC +- this (ring OD/2 10.9): tails cut flush, ring play +-0.9
    CHEEK_DEPTH=8.83, CHEEK_Z=(-6.0, 7.0), CHEEK_TABS=(-4.0, 5.0), BAR_TABS=(-5.0, 5.0),
    SLOT_W=2.2, TAB=4.0,
    FOLD_MAX=75.0, TOP_Z=9.5,            # top bar's underside above the hinge
    REST_REACH=8.63,                     # rest bar reaches this far from the backing face
    BALL_CLR=0.3,
    M5=5.0, M5_Z=(30.0, 70.0), XF_SLOT=54.0,
    F_X=(10.5, 64.0), F_GUIDE=(6.0, 11.5), F_BEAM=(44.0, 64.0),
    M_X=43.5, M_GUIDE=(43.0, 48.0), M_BEAM=10.0,
    WIN_X=(11.5, 43.0), WIN_Z=(-7.0, 12.0),
)
R = 19.05 / 2


def d():
    p = dict(P)
    rw = p["WIRE"] / 2
    p["RW"] = rw
    p["HOLE_OFF"] = p["YH_F"] - p["FACE_F"]                  # 3.705: same on M (35.26 - 31.555)
    # top bar front face: the folded ring touches its underside edge at FOLD_MAX
    p["TOP_U"] = p["HOLE_OFF"] - rw + (p["TOP_Z"] - rw) / math.tan(math.radians(p["FOLD_MAX"]))
    # ball in the ring: centred on the ring, its centre this far above the ring's wire centre
    p["BALL_DZ"] = math.sqrt((R + rw) ** 2 - (p["D"] / 2) ** 2)
    p["BALL_U"] = p["HOLE_OFF"] + p["D"] / 2                 # ball centre from the backing face
    return p


def rect(cx, cy, w, h):
    return box(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


# ---------------------------------------------------------------- per-ring parts (local: u from the backing face)
def cheek(p):
    """(u, v): u from the backing face into the lane, v from the ring's hinge height; tabs into the backing"""
    z0, z1 = p["CHEEK_Z"]
    g = box(0, z0, p["CHEEK_DEPTH"], z1)
    tabs = [box(-T, v - p["TAB"] / 2, 0.01, v + p["TAB"] / 2) for v in p["CHEEK_TABS"]]
    slot = box(p["HOLE_OFF"] - p["SLOT_W"] / 2, -p["RW"] - 0.1, p["HOLE_OFF"] + p["SLOT_W"] / 2,
               p["WIRE"] + p["RW"] + 0.3)
    return unary_union([g] + tabs).difference(slot)


def rest_bar(p):
    """(x, u), x from the ring's centre line: under the ring's back, a bite round the ball; top at -RW"""
    half = p["CHEEK_IN"] - 0.5
    g = box(-half, 0, half, p["REST_REACH"])
    # the ball's section at the bar's top face (z -RW rel. the ring) and at its bottom: bite the larger, + clearance
    zt = -p["RW"] - p["BALL_DZ"]
    r_sec = math.sqrt(max(0.0, R ** 2 - zt ** 2))
    bite = Point(0, p["BALL_U"]).buffer(r_sec + p["BALL_CLR"], 128)
    tabs = [box(x - p["TAB"] / 2 - 0.5, -T, x + p["TAB"] / 2 + 0.5, 0.01) for x in p["BAR_TABS"]]
    return unary_union([g.difference(bite)] + tabs), r_sec


def top_bar(p):
    half = p["CHEEK_IN"] - 0.5
    g = box(-half, 0, half, p["TOP_U"])
    tabs = [box(x - p["TAB"] / 2 - 0.5, -T, x + p["TAB"] / 2 + 0.5, 0.01) for x in p["BAR_TABS"]]
    return unary_union([g] + tabs)


def ring_slots(p, xc, zr):
    """slots in a backing plate (x, z) for one ring's cheeks and bars"""
    s = []
    for sx in (-1, 1):
        xcen = xc + sx * (p["CHEEK_IN"] + T / 2)
        for v in p["CHEEK_TABS"]:
            s.append(rect(xcen, zr + v, T + 2 * CLR, p["TAB"] + 2 * CLR))
    for x in p["BAR_TABS"]:
        s.append(rect(xc + x, zr - p["RW"] - T / 2, p["TAB"] + 1 + 2 * CLR, T + 2 * CLR))
        s.append(rect(xc + x, zr + p["TOP_Z"] + T / 2, p["TAB"] + 1 + 2 * CLR, T + 2 * CLR))
    return s


def windows(p, xcs):
    return [box(xc - (p["XC"] - p["WIN_X"][0]), zr + p["WIN_Z"][0], xc + (p["WIN_X"][1] - p["XC"]), zr + p["WIN_Z"][1])
            for xc in xcs for zr in p["RINGS"]]


def open_near_edge(plate, slots, x_edges, gap=3.0):
    """a slot closer than `gap` to a side edge of the plate becomes an open notch to that edge (no thin web)"""
    out = []
    for s in slots:
        b = s.bounds
        for xe in x_edges:
            if 0 <= b[0] - xe < gap:
                s = s.union(box(xe - 1, b[1], b[2], b[3]))
            elif 0 <= xe - b[2] < gap:
                s = s.union(box(b[0], b[1], xe + 1, b[3]))
        out.append(s)
    return out


def m5s(p, x):
    return [Point(x, z).buffer(p["M5"] / 2, 48) for z in p["M5_Z"]]


# ---------------------------------------------------------------- plates
def f_plates(p):
    S = p["SEC"]
    xc = p["XC"]
    plate = box(p["F_X"][0], 0, p["F_X"][1], S)
    sl = open_near_edge(plate, sum((ring_slots(p, xc, zr) for zr in p["RINGS"]), []), p["F_X"])
    back = plate.difference(unary_union(sl + m5s(p, p["XF_SLOT"])))
    mid = box(p["F_GUIDE"][0], 0, p["F_BEAM"][1], S).difference(unary_union(windows(p, [xc]) + m5s(p, p["XF_SLOT"])))
    # the mid ply over the lane only needs bridges: drop the part between the windows' x range that isn't a bridge
    spacer = box(p["F_BEAM"][0], 0, p["F_BEAM"][1], S).difference(unary_union(m5s(p, p["XF_SLOT"])))
    return {"tf_back": back, "tf_mid": mid, "tf_spacer": spacer}


def m_plates(p):
    S = p["SEC"]
    xcs = (-p["XC"], p["XC"])
    plate = box(-p["M_X"], 0, p["M_X"], S)
    sl = open_near_edge(plate, sum((ring_slots(p, x, zr) for x in xcs for zr in p["RINGS"]), []), (-p["M_X"], p["M_X"]))
    back = plate.difference(unary_union(sl + m5s(p, 0.0)))
    full = box(-p["M_GUIDE"][1], 0, p["M_GUIDE"][1], S).difference(unary_union(windows(p, xcs) + m5s(p, 0.0)))
    return {"tm_back": back, "tm_mid": full, "tm_spacer": full}


def parts(p=None):
    p = p or d()
    rb, r_sec = rest_bar(p)
    out = {}
    for k, g in f_plates(p).items():
        out[k] = (g, 2, "F, one per lane (left lane: turned over)")
    for k, g in m_plates(p).items():
        out[k] = (g, 1, "M, both lanes")
    n_rings = 2 * len(p["RINGS"]) * 2                     # F (2 lanes) + M (2 lanes), per section pair
    out["t_cheek"] = (cheek(p), 2 * n_rings, "2 per ring")
    out["t_rest"] = (rb, n_rings, "1 per ring, bite toward the lane")
    out["t_top"] = (top_bar(p), n_rings, "1 per ring")
    return out, p, r_sec


# ---------------------------------------------------------------- checks
def checks(p, prt, r_sec):
    res = []
    for nm, (g, n, _) in prt.items():
        lost = g.difference(g.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
        thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5]
        if nm == "t_cheek":      # the 2.6 behind the tail slot is the cheek's back edge, glued flat on the backing plate
            thin = [q for q in thin if q.bounds[2] > p["HOLE_OFF"] - p["SLOT_W"] / 2 + 0.05]
        res.append((g.geom_type == "Polygon" and not thin, f"{nm}: one piece, no wood under 3 ({len(thin)} thin)"))
    rw = p["RW"]
    # cheek: wood round the tail slot
    res.append((p["HOLE_OFF"] - p["SLOT_W"] / 2 >= 2.5, f"cheek: {p['HOLE_OFF'] - p['SLOT_W'] / 2:.2f} wood behind the tail slot"))
    # ring OD vs cheeks
    res.append((p["CHEEK_IN"] - (p["D"] / 2 + rw) >= 0.8, f"ring OD to cheek (the ring's side play) {p['CHEEK_IN'] - p['D'] / 2 - rw:.2f}"))
    # ball clearances (ball centred in the ring)
    bu, bz = p["BALL_U"], p["BALL_DZ"]
    # top bar: the ball's section at the bar's underside height
    zz = p["TOP_Z"] - bz
    rs = math.sqrt(max(0, R ** 2 - zz ** 2)) if abs(zz) < R else 0
    res.append((bu - rs - p["TOP_U"] >= 1.0, f"ball to top bar {bu - rs - p['TOP_U']:.2f} (ball section r {rs:.2f} at its underside)"))
    zb = -rw - T - bz
    rs2 = math.sqrt(max(0, R ** 2 - zb ** 2)) if abs(zb) < R else 0
    res.append((r_sec >= rs2, f"rest bar bite r {r_sec + p['BALL_CLR']:.2f} covers the ball at the bar's top (r {r_sec:.2f}) and bottom (r {rs2:.2f})"))
    res.append((bu - rs >= 0, f"ball back from the backing face {bu - R:.2f} at its centre"))
    # rest bar supports the ring: where the bite leaves wood under the wire
    x = np.linspace(-p["D"] / 2, p["D"] / 2, 401)
    yb = p["HOLE_OFF"] + p["D"] / 2 - np.sqrt(np.maximum(0, (p["D"] / 2) ** 2 - x ** 2))   # back arc of the ring (u)
    on = [(xx, yy) for xx, yy in zip(x, yb) if yy <= p["REST_REACH"] and math.hypot(xx, yy - bu) > r_sec + p["BALL_CLR"]]
    lever = max(yy for _, yy in on) - p["HOLE_OFF"] if on else 0
    res.append((lever >= 2.0, f"ring rests on the bar up to {lever:.2f} in front of its axle (the rest stop's lever)"))
    # fold stop
    res.append((True, f"top bar front face {p['TOP_U'] - p['HOLE_OFF']:+.2f} from the axle, underside {p['TOP_Z']:.1f} above: stops the fold at {p['FOLD_MAX']:.0f} deg"))
    # gravity return at the stop: the ring's centre (D/2 in front of the axle) at FOLD_MAX
    res.append((True, f"return lever at the stop {p['D'] / 2 * math.cos(math.radians(p['FOLD_MAX'])):.2f} mm (today's rings: ~3 at 72.75)"))
    # opposite ring's reach (y): F's parts end at FACE_F + CHEEK_DEPTH; M's ring tip today at y 10.5
    f_end = p["FACE_F"] + p["CHEEK_DEPTH"]
    res.append((10.5 - 1.03 - f_end >= 2.0, f"F's cheeks end at y {f_end:.2f}; M's ring tip reaches y 10.5: {10.5 - 1.03 - f_end:.2f} clear"))
    m_end = p["FACE_M"] - p["CHEEK_DEPTH"]
    res.append((m_end - (22.1 + 1.03) >= 2.0, f"M's cheeks end at y {m_end:.2f}; F's ring tip reaches 22.1: {m_end - 23.13:.2f} clear"))
    play = p["CHEEK_IN"] - (p["D"] / 2 + rw)
    res.append((T - play >= 1.5, f"tails cut flush with the cheeks: ring play +-{play:.2f}, each tail keeps >= {T - play:.2f} in its slot"))
    tin = p["XC"] - p["CHEEK_IN"] - T - play
    res.append((tin - 10 >= 1.0, f"F's inner tail end at x >= {tin:.2f}: {tin - 10:.2f} from M's 2040 (moves)"))
    tout = p["XC"] + p["CHEEK_IN"] + T + play
    res.append((p["M_GUIDE"][0] - tout >= 0.3, f"M's outer tail end at x <= {tout:.2f}: {p['M_GUIDE'][0] - tout:.2f} from M's guide edge ply"))
    res.append((p["F_X"][0] - 10 >= 0.5, f"F back plate to M's 2040 (x 10) {p['F_X'][0] - 10:.2f}"))
    res.append((44 - p["M_X"] >= 0.5, f"M back plate to F's 2040 (x 44) {44 - p['M_X']:.2f}"))
    return res


def draw(prt, p, path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    names = list(prt)
    fig, axs = plt.subplots(2, 5, figsize=(18, 8))
    for ax, nm in zip(axs.flat, names):
        g = prt[nm][0]
        for gg in getattr(g, "geoms", [g]):
            ax.fill(*gg.exterior.xy, fc="#d4a373", ec="k", lw=.6)
            for r in gg.interiors:
                ax.fill(*r.xy, fc="w", ec="k", lw=.5)
        b = g.bounds
        ax.set_title(f"{nm} x{prt[nm][1]}\n{b[2] - b[0]:.1f} x {b[3] - b[1]:.1f}", fontsize=8)
        ax.set_aspect("equal"); ax.tick_params(labelsize=6)
    for ax in list(axs.flat)[len(names):]:
        ax.axis("off")
    fig.tight_layout(); fig.savefig(path, dpi=110)


if __name__ == "__main__":
    prt, p, r_sec = parts()
    bad = False
    for ok, t in checks(p, prt, r_sec):
        print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(prt, p, HERE.parent / "views" / "tail_section_parts.png")
