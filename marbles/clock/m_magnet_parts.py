#!/usr/bin/env python3
"""Magnet-on-M feeder (Alex, 2026-12-23): a hard-drive magnet behind M's 2 wall plies in place of M's bottom ring,
per lane; a fixed queue end where the magnets' path through the room dips lowest; M carries the grabbed ball up to F0.
Lift frame (rig): x across (lanes +-27), y F -> M (F plies -2.63..2.63, M plies 30..35.26), z 0 = F0, F bottom -25.
World = rig turned by theta about the pivot (1050 over F's bottom), M slid by s = -E tan(theta).

Parts (rig):  pk5_mext_in / pk5_mext_out  M's wall plies extended down (no ring), M3 slots for each magnet's bracket
              pk5_splice                  behind M's walls, across the joint
              (M's 2040 shortened to M2040_BOT: it sweeps through the queue otherwise)
Parts (frame): pk5_rail x2, pk5_stop      the queue's exposed end: two narrow rails (open sideways, so the magnet can
                                           carry the ball off along x) and a low stop post
Checks: every rig part vs the queue end over the whole swing (+-24.8 deg = swing 440); the carried balls vs the
waiting ball on the return pass (reported separately: that is the known issue).

    python3 marbles/clock/m_magnet_parts.py"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_kin as K  # noqa: E402
import wall_test as W  # noqa: E402

R, T = W.R, W.T
E, PEND_L, F_BOT = 192.0, 1050.0, -25.0
PIV = F_BOT + PEND_L
C = dict(
    Z_BALL=-25.0 + 8.44 - 9.8,   # +x lane (lowered 9.8 so the -x lane can sit at the old bottom-ring height): the grabbed ball's centre (rig, mid-stroke) = where M's bottom ring held its ball
    Y_GAP=5.13,            # waiting ball this far off the carried ball's y (seated in the socket): 17.48, as simulated
    H_GAP=5.0,             # ... and this far under it: the magnet lifts it ~6 mm (strong magnet, 2 ply)
    RAIL_DX=4.0, RAIL_W=2.63, RAIL_LEN=60.0,
    STOP_DY=7.5,           # stop post: touches the waiting ball this far +y of its centre
    MEXT_Z0=-40.0,         # M's walls extended down to here (mid-stroke)
    SOCKET_D=12.0,         # hole through M's inner ply at each magnet: the ball nests ~2.1 deep (MuJoCo: a ball on a
                           # flat face orbits the pole +-12 mm; in the socket it stays put)
    PAN_LEN=11.0,          # the rails' last stretch before the stop is LEVEL (MuJoCo: 10-12 ok; 8 and 15 fail at 440)
    SLOPE=3.0,
    M2040_BOT=20.0,        # M's 2040 bottom at mid-stroke (shortened: was ~-20)
    SWING_MAX=440.0,
)


def derived(c=C):
    a = c["SOCKET_D"] / 2
    d = {"Y_CARRY": W.FACE["M"] - math.sqrt(R * R - a * a)}       # seated in the socket
    c_k = dict(K.P, Z_MAG=c["Z_BALL"])
    lows = {}
    for xl in (27.0, -27.0):
        pts = [K.world(c_k, math.radians(a / 100), xl) for a in range(-2500, 2501)]
        lows[xl] = min(pts, key=lambda p: p[1])
    # raise the -x lane's magnet so both lanes dip to the same height (slots let Alex set it)
    d["DZ_MINUS"] = lows[27.0][1] - lows[-27.0][1]
    d["Z_BALL"] = {27.0: c["Z_BALL"], -27.0: c["Z_BALL"] + d["DZ_MINUS"]}
    d["LOW"] = lows[27.0]                                  # world (x, z) of the low point
    d["Q"] = np.array([lows[27.0][0], d["Y_CARRY"] - c["Y_GAP"], lows[27.0][1] - c["H_GAP"]])   # waiting ball (world)
    d["RAIL_TOP"] = d["Q"][2] - math.sqrt(R * R - c["RAIL_DX"] ** 2)
    d["STOP_TOP"] = d["Q"][2] - math.sqrt(R * R - c["STOP_DY"] ** 2)
    d["S_MIN_277"] = E * math.tan(math.asin(277 / PEND_L))
    d["TOP_277"] = {xl: d["Z_BALL"][xl] + d["S_MIN_277"] for xl in (27.0, -27.0)}
    return d


def box(x0, x1, y0, y1, z0, z1, dd=1.5):
    g = [np.arange(a, b + dd / 2, dd) if b - a > dd else np.array([a, b]) for a, b in ((x0, x1), (y0, y1), (z0, z1))]
    X, Y, Z = np.meshgrid(*g, indexing="ij")
    P = np.column_stack([X.ravel(), Y.ravel(), Z.ravel()])
    on = np.zeros(len(P), bool)
    for k, a in enumerate(g):
        on |= np.isclose(P[:, k], a[0]) | np.isclose(P[:, k], a[-1])
    return P[on]


def hoop(xc, hy, z, sy, n=60):
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.column_stack([xc + 10 * np.sin(a), hy + sy * (10 - 10 * np.cos(a)), np.full(n, z)])


def rig(c, d, s):
    """(name, kind, geometry, radius) in the rig frame: kind 'box' -> (x0,x1,y0,y1,z0,z1); 'pts' -> Nx3"""
    out = []
    for sx in (1, -1):
        out += [("F wall", "box", (*sorted((sx * 6, sx * 64)), -T, T, F_BOT, 200), 0.0),
                ("F strip", "box", (*sorted((sx * 24.1, sx * 29.9)), T, 2 * T, F_BOT, 200), 0.0),
                ("F 2040", "box", (*sorted((sx * 44, sx * 64)), W.F_Y0, W.F_Y0 + 40, F_BOT, 200), 0.0),
                ("F0 ring", "pts", hoop(sx * 27, W.PIV["F"], 0.0, +1), 1.025),
                ("M ring 25", "pts", hoop(sx * 27, W.PIV["M"], 25 + s, -1), 1.025),
                ("carried ball", "pts", np.array([[sx * 27, d["Y_CARRY"], d["Z_BALL"][float(sx * 27)] + s]]), R)]
    out += [("M walls + ext", "box", (-48, 48, 30, 30 + 2 * T, c["MEXT_Z0"] + s, 200 + s), 0.0),
            ("M 2040", "box", (-10, 10, -10, 30, c["M2040_BOT"] + s, 200 + s), 0.0)]
    return out


def box_sdf(P, b):
    lo, hi = np.array(b[0::2]), np.array(b[1::2])
    c, h = (lo + hi) / 2, (hi - lo) / 2
    q = np.abs(P - c) - h
    return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(np.max(q, axis=1), 0)


def fixed(c, d):
    q = d["Q"]
    y0 = q[1] - c["RAIL_LEN"]
    out = []
    for dx in (-c["RAIL_DX"], c["RAIL_DX"]):
        out.append(("pk5_rail", box(q[0] + dx - 1.3, q[0] + dx + 1.3, y0, q[1] + 2, d["RAIL_TOP"] - 20, d["RAIL_TOP"]), 0.0))
    out.append(("pk5_qbase", box(q[0] - 15, q[0] + 15, q[1] - c["RAIL_LEN"] - 10, q[1] + c["STOP_DY"] + 2.63 + 0.5,
                                 d["RAIL_TOP"] - 12 - 2.63, d["RAIL_TOP"] - 12), 0.0))
    out.append(("pk5_stop", box(q[0] - 3, q[0] + 3, q[1] + c["STOP_DY"], q[1] + c["STOP_DY"] + T,
                                d["RAIL_TOP"] - 20, d["STOP_TOP"]), 0.0))
    sl = math.tan(math.radians(c["SLOPE"]))
    for k in range(1, 4):
        dy = 2 * R * k
        out.append((f"queued ball {k}", np.array([[q[0], q[1] - dy, q[2] + max(dy - c["PAN_LEN"], 0) * sl]]), R))
    return out


def to_rig(P, th):
    """world -> rig frame (inverse of the swing rotation)"""
    cs, sn = math.cos(th), math.sin(th)
    x, z = P[:, 0], PIV - P[:, 2]                         # z measured down from the pivot
    xr = cs * x - sn * z
    zr = PIV - (sn * x + cs * z)
    return np.column_stack([xr, P[:, 1], zr])


def sweep(c=C):
    d = derived(c)
    res, back = {}, []
    Fx = fixed(c, d) + [("waiting ball", d["Q"][None, :], R)]
    th_m = math.asin(c["SWING_MAX"] / PEND_L)
    for th in np.linspace(-th_m, th_m, 1601):
        s = -E * math.tan(th)
        for nf, Q, q in Fx:
            Qr = to_rig(Q, th)
            for nm, kind, g, r in rig(c, d, s):
                if kind == "box":
                    v = float(np.min(box_sdf(Qr, g))) - q - r
                else:
                    v = float(np.min(np.linalg.norm(Qr[:, None, :] - g[None, :, :], axis=2))) - q - r
                if nm == "carried ball" and nf == "waiting ball":
                    back.append((math.degrees(th), v, g[0, 0]))
                    continue
                key = f"{nm} vs {nf}"
                if v < res.get(key, (1e9,))[0]:
                    res[key] = (v, math.degrees(th))
    return d, res, back


if __name__ == "__main__":
    d = derived()
    print(f"low point (world) x {d['LOW'][0]:.1f} z {d['LOW'][1]:.1f}; -x lane magnet raised {d['DZ_MINUS']:.1f}")
    print(f"waiting ball (world) {np.round(d['Q'], 2)}; rails top {d['RAIL_TOP']:.2f}; stop top {d['STOP_TOP']:.2f}")
    print(f"ball top at 277 (needs > F0 cup 8.44 + 3): +x {d['TOP_277'][27.0]:.1f}, -x {d['TOP_277'][-27.0]:.1f}")
    d, res, back = sweep()
    for k, (v, th) in sorted(res.items(), key=lambda kv: kv[1][0]):
        print(f"  {k:36s} {v:7.2f}  (theta {th:+.2f})")
    for xl in (27.0, -27.0):
        b = [(th, v) for th, v, x in back if x == xl]
        hit = [th for th, v in b if v < 0]
        print(f"  carried ball (lane {xl:+.0f}) vs waiting ball: least {min(v for _, v in b):.2f}"
              + (f", overlapping for theta {min(hit):+.1f}..{max(hit):+.1f}" if hit else ""))


# ---------------------------------------------------------------- cut outlines (flat, mm)
def outlines(c=C):
    """{name: (shapely polygon in its own (u, v) plane, count, note)}"""
    from shapely.geometry import Point, box as sbox
    from shapely.ops import unary_union
    d = derived(c)
    slot = lambda x, z0, z1: sbox(x - 1.7, z0, x + 1.7, z1).union(Point(x, z0).buffer(1.7)).union(Point(x, z1).buffer(1.7))
    hole = lambda x, z, r=1.7: Point(x, z).buffer(r)
    out = {}
    # M extension plies: x -48..48, z MEXT_Z0..0 (mid-stroke frame), butt-jointed under M's walls
    g = sbox(-48, c["MEXT_Z0"], 48, 0)
    cut = []
    for xl in (27.0, -27.0):
        zb = d["Z_BALL"][xl]
        for dx in (-14, 14):                               # magnet bracket: two vertical M3 slots per lane (+-12)
            cut.append(slot(xl + dx, max(zb - 12, c["MEXT_Z0"] + 4), min(zb + 12, -4)))
    for x in (-5.0, 5.0):
        cut.append(hole(x, -4))                            # splice screws (ext side)
    for x in (-4.0, 4.0):
        cut.append(hole(x, -22))                           # cam spacer screws (m_gate_parts.py)
    g = g.difference(unary_union(cut))
    sock = unary_union([Point(xl, d["Z_BALL"][xl]).buffer(c["SOCKET_D"] / 2, 64) for xl in (27.0, -27.0)])
    out["pk5_mext_in"] = (g.difference(sock), 1, "M wall inner-ply extension (y 30..32.63), socket hole at each magnet")
    out["pk5_mext_out"] = (g, 1, "M wall outer-ply extension (y 32.63..35.26); magnets go behind it")
    # one splice behind M's outer ply across the joint (z 0), between the magnets: 2 screws each side of the joint
    sp = sbox(-10, -8, 10, 20).difference(unary_union([hole(x, z) for x in (-5, 5) for z in (-4, 12)]))
    out["pk5_splice"] = (sp, 1, "behind M's outer ply across the joint: 2 screws into the ext, 2 into M's wall")
    # queue end (frame): two rails on edge, a stop post, a base with slots
    from shapely.geometry import Polygon as SP
    sl = math.tan(math.radians(c["SLOPE"]))
    L = c["RAIL_LEN"] + 2                                  # u 0 = upstream end, u L = 2 past the tip ball
    u_pan = L - 2 - c["PAN_LEN"]
    top = lambda u: 12.0 + max(u_pan - u, 0) * sl
    rail = SP([(0, 0), (L, 0), (L, top(L)), (u_pan, top(u_pan)), (0, top(0))])
    rail = rail.union(sbox(8, -2.63, 14, 0)).union(sbox(L - 32, -2.63, L - 26, 0))
    out["pk5_rail"] = (rail, 2, f"on edge; level pan {c['PAN_LEN']:g} at the tip end, 3 deg upstream; tip top at world z {d['RAIL_TOP']:.2f}")
    stop = sbox(0, 0, 6, d["STOP_TOP"] - (d["RAIL_TOP"] - 12)).union(sbox(1.5, -2.63, 4.5, 0))
    out["pk5_stop"] = (stop, 1, f"on edge, top at world z {d['STOP_TOP']:.2f}")
    base_end = c["STOP_DY"] + 2.63 + 0.5                   # ends just past the stop (its tab sits in an open notch): M's plies sweep y >= 30
    base = sbox(-15, -c["RAIL_LEN"] - 10, 15, base_end)
    tabs = []
    for dx in (-c["RAIL_DX"], c["RAIL_DX"]):
        for v0 in (8, c["RAIL_LEN"] + 2 - 32):
            yy = -c["RAIL_LEN"] + v0
            tabs.append(sbox(dx - 1.4, yy, dx + 1.4, yy + 6))
    tabs.append(sbox(-1.6, c["STOP_DY"] - 0.05, 1.6, base_end + 1))     # open notch for the stop's tab
    tabs += [slot(-10, -c["RAIL_LEN"], -c["RAIL_LEN"] + 12), slot(10, -c["RAIL_LEN"], -c["RAIL_LEN"] + 12),
             slot(-10, -24, -12), slot(10, -24, -12)]
    try:
        import m_gate_parts as GP
        gg = GP.derived_gate()
        q = d["Q"]
        py0, py1 = gg["Y_PAWL"][1] - 3 - 8.4 - 0.4 - q[1], gg["Y_PAWL"][1] + 4 + 0.4 - q[1]
        tabs.append(sbox(-1.315 - 0.25, py0, 1.315 + 0.25, py1))
        for xs_ in GP.side_x():
            tabs.append(sbox(xs_[0] - 0.1 - q[0], gg["Y_PIN"] + 9 - q[1], xs_[1] + 0.1 - q[0], gg["Y_PIN"] + 15 - q[1]))
    except Exception as e:
        print("gate slots not added:", e)
    out["pk5_qbase"] = (base.difference(unary_union(tabs)), 1, "queue end base (x across rails, y along the queue); "
                        "M3 slots to the frame for x/y trim, shim under it for height")
    return out


def draw_outlines(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MP
    o = outlines()
    fig, axs = plt.subplots(1, len(o), figsize=(4 * len(o), 4.5))
    for ax, (nm, (g, n, note)) in zip(axs, o.items()):
        ax.add_patch(MP(np.array(g.exterior.coords), fc="burlywood", ec="k"))
        for h in g.interiors:
            ax.add_patch(MP(np.array(h.coords), fc="white", ec="k"))
        b = g.bounds
        ax.set_xlim(b[0] - 5, b[2] + 5); ax.set_ylim(b[1] - 5, b[3] + 5); ax.set_aspect("equal"); ax.grid(alpha=0.3)
        ax.set_title(f"{nm} x{n}\n{b[2] - b[0]:.1f} x {b[3] - b[1]:.1f}", fontsize=8)
        ax.text(b[0], b[1] - 4, note[:60], fontsize=6, va="top")
    fig.tight_layout(); fig.savefig(path, dpi=90)
