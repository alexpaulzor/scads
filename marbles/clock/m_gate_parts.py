#!/usr/bin/env python3
"""M-driven queue gate: parts, linkage, clearance sweep, outlines (layout for m_magnet_parts.py's queue end).

  on M:     pk6_cam (x-z plate at y CAM_Y0.., its bottom edge from m_gate.cam_profile; windows round the magnets),
            pk6_cspacer x4 (between the magnets, y 35.26 -> CAM_Y0), 2 x M3 through M's extension plies
  fixed:    pk6_plunger (x-z plate; M3 + washer roller on top, under the cam; slides on 2 pins in pk6_pguide)
            pk6_lever (y-z plate beside the pawl; pivot M3; short end under the plunger, long end drives the pawl pin)
            pk6_pawl (y-z strip between the rails, slides vertically: base slot + guide pin in its vertical slot;
                      the lever's pin rides in its horizontal slot)
            pk6_side_a, pk6_side_b (y-z plates either side: pivot bolt, pawl guide pin)
World = lift frame at theta 0 (the gate is fixed); see m_magnet_parts.py.

    python3 marbles/clock/m_gate_parts.py"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.affinity import rotate as srot
from shapely.geometry import Point, Polygon, box as sbox
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_gate as MG  # noqa: E402
import m_magnet_parts as MP  # noqa: E402

T = 2.63
E, PIV = MP.E, MP.PIV
d, c = MP.derived(), MP.C
Q, R = d["Q"], MP.R
X0 = Q[0]
P = dict(
    N_SPACER=4,                      # cam spacer plies (cam 3.1 clear of F's 2040 back face, y 42.63)
    PAWL_TOP=4.0,                    # pawl top over the tip ball's centre when up (MuJoCo: 3..8 ok)
    PAWL_DOWN=-0.7,                  # pawl top under the next ball's bottom when down
    PAWL_W=3.0,                      # pawl width along y at the top (MuJoCo: 4 lifts the next ball with a long queue)
    ROLLER_R=3.3,                    # M3 washer stack (OD 6.6)
    H_REST=-58.0, STROKE=4.9,        # roller top at rest; cam presses it down by STROKE
    Z_PIV=-76.0,                     # lever pivot height (below M's plies' sweep, -66.7, by > 5)
    LEVER_H=8.0,
    GAP=1.2,
)


def derived_gate(p=P):
    g = {}
    g["CAM_Y0"] = W_M = 35.26 + p["N_SPACER"] * T
    g["ROLL_Y"] = (g["CAM_Y0"], g["CAM_Y0"] + T)                    # washer roller under the cam plate
    g["PLUNGER_Y"] = (g["CAM_Y0"] - p["GAP"] - T, g["CAM_Y0"] - p["GAP"])
    g["PGUIDE_Y"] = (g["PLUNGER_Y"][0] - p["GAP"] - T, g["PLUNGER_Y"][0] - p["GAP"])
    g["Y_PAWL"] = (Q[1] - R - 0.3 - p["PAWL_W"], Q[1] - R - 0.3)     # pawl's y extent at the top
    y_pin = sum(g["Y_PAWL"]) / 2
    y_push = sum(g["PLUNGER_Y"]) / 2                                 # where the plunger's bottom edge meets the lever
    rail_top = d["RAIL_TOP"]
    g["PAWL_UP"] = Q[2] + p["PAWL_TOP"]
    g["PAWL_DN"] = rail_top - math.sqrt(R * R - c["RAIL_DX"] ** 2) + 0 - (R - math.sqrt(R * R - c["RAIL_DX"] ** 2)) * 0 \
        + (Q[2] - R - (Q[2] - math.sqrt(R * R - c["RAIL_DX"] ** 2) - rail_top + rail_top)) * 0
    g["PAWL_DN"] = (Q[2] - R) + p["PAWL_DOWN"] - 0.0                 # under the tip-level ball's bottom
    travel = g["PAWL_UP"] - g["PAWL_DN"]
    ratio = travel / p["STROKE"]
    span = y_push - y_pin
    b = span / (1 + ratio)
    a = span - b
    g.update(TRAVEL=travel, RATIO=ratio, A=a, B=b, Y_PIN=y_pin, Y_PUSH=y_push, Y_PIV=y_pin + a)
    phi = p["STROKE"] / b                                            # total lever rotation (rad), +-phi/2 about level
    g["PHI"] = phi
    g["PIN_UP"] = p["Z_PIV"] + a * math.sin(phi / 2)
    g["PIN_DN"] = p["Z_PIV"] - a * math.sin(phi / 2)
    g["PIN_TO_TOP"] = g["PAWL_UP"] - g["PIN_UP"]
    g["PUSH_REST"] = p["Z_PIV"] + p["LEVER_H"] / 2 + b * math.sin(phi / 2)   # lever top at the plunger, unpressed
    g["ROLL_AX_REST"] = p["H_REST"] - p["ROLLER_R"]
    return g


def lever_angle_from_press(dep, p=P, g=None):
    g = g or derived_gate(p)
    # plunger depression dep (0..STROKE) -> lever angle from the unpressed position
    return math.asin(max(min((g["B"] * math.sin(g["PHI"] / 2) - dep) / g["B"], 1), -1)) - g["PHI"] / 2


def pawl_top(dep, p=P, g=None):
    g = g or derived_gate(p)
    ang = lever_angle_from_press(dep, p, g)                         # ang: 0 at rest ... -PHI pressed (short end down)
    a0 = -g["PHI"] / 2 * -1                                         # rest: long end down
    pin_z = p["Z_PIV"] - g["A"] * math.sin(g["PHI"] / 2 + ang)       # pin height
    return pin_z + g["PIN_TO_TOP"]


def side_x(p=P):
    return [(X0 - 1.315 - p["GAP"] - T, X0 - 1.315 - p["GAP"]), (X0 + 1.315 + 2 * p["GAP"] + T, X0 + 1.315 + 2 * p["GAP"] + 2 * T)]


def gate_params(p=P, g=None):
    g = g or derived_gate(p)
    return dict(MG.G, CAM_Y=g["CAM_Y0"], H_REST=p["H_REST"], STROKE=p["STROKE"], LEVER_A=g["A"], LEVER_B=g["B"],
                PAWL_TOP=p["PAWL_TOP"])


# ---------------------------------------------------------------- parts as (name, plane, poly(u, v), (w0, w1), mobile)
def parts(p=P):
    g = derived_gate(p)
    out = []
    # --- on M: cam plate (rig x, rig z at mid-stroke) at y CAM_Y0.., windows round the magnets
    gp = gate_params(p, g)
    prof = MG.cam_profile(gp)
    lo, hi = gp["THA"] - gp["RAMP_UP"] - 0.4, gp["THB"] + gp["RAMP_DN"] + 0.4
    pr = prof[(prof[:, 0] >= lo) & (prof[:, 0] <= hi)]
    xs, zs = list(pr[:, 1]), list(pr[:, 2])
    cam = Polygon(list(zip(xs, zs)) + [(xs[-1], 4.0), (xs[0], 4.0)]).buffer(0)
    wins = [sbox(xl - 19, d["Z_BALL"][xl] - 10, xl + 19, d["Z_BALL"][xl] + 10) for xl in (27.0, -27.0)]
    holes = [Point(x, -22.0).buffer(1.7) for x in (-4.0, 4.0)]
    cam = cam.difference(unary_union(wins + holes))
    if cam.geom_type != "Polygon":
        cam = max(cam.geoms, key=lambda q: q.area)
    out.append(("pk6_cam", "xz", cam, (g["CAM_Y0"], g["CAM_Y0"] + T), "M"))
    sp = sbox(-8, -30, 8, -14).difference(unary_union(holes))
    for k in range(p["N_SPACER"]):
        out.append((f"pk6_cspacer{k}", "xz", sp, (35.26 + k * T, 35.26 + (k + 1) * T), "M"))
    # --- fixed, world. Plunger: x-z plate, bottom edge on the lever top at rest, roller axle on top
    zb = g["PUSH_REST"]
    za = g["ROLL_AX_REST"]
    pl = sbox(X0 - 6, zb, X0 + 6, za + 4).union(Point(X0, za).buffer(4.5)).difference(Point(X0, za).buffer(1.7))
    slot_v = lambda x, z0, z1: sbox(x - 1.7, z0, x + 1.7, z1).union(Point(x, z0).buffer(1.7)).union(Point(x, z1).buffer(1.7))
    pl = pl.difference(slot_v(X0, zb + 3.5, zb + 3.5 + p["STROKE"] + 0.6))
    out.append(("pk6_plunger", "xz", pl, g["PLUNGER_Y"], None))
    out.append(("roller (M3 + washers)", "xz", Point(X0, za).buffer(p["ROLLER_R"]), g["ROLL_Y"], None))
    pg = sbox(X0 - 9, zb - 12, X0 + 9, za - 6).difference(unary_union([Point(X0, zb + 3.5 + p["STROKE"] + 0.3).buffer(1.7),
                                                                     Point(X0 - 5.5, zb - 8).buffer(1.7), Point(X0 + 5.5, zb - 8).buffer(1.7)]))
    out.append(("pk6_pguide", "xz", pg, g["PGUIDE_Y"], None))
    # lever (y-z), at rest (long end down): a bar through pin -> pivot -> push point
    ang_r = -g["PHI"] / 2                                       # rest: long (pawl) end down, short end up
    bar = sbox(g["Y_PIN"] - 4, p["Z_PIV"] - p["LEVER_H"] / 2, g["Y_PUSH"] + 4, p["Z_PIV"] + p["LEVER_H"] / 2)
    bar = bar.difference(unary_union([Point(g["Y_PIV"], p["Z_PIV"]).buffer(1.7), Point(g["Y_PIN"], p["Z_PIV"]).buffer(1.7)]))
    lev = srot(bar, math.degrees(ang_r) * -1, origin=(g["Y_PIV"], p["Z_PIV"]))
    out.append(("pk6_lever", "yz", lev, (X0 + 1.315 + p["GAP"], X0 + 1.315 + p["GAP"] + T), None))
    # pawl (y-z strip between the rails), at rest (down)
    top_dn = g["PAWL_DN"]
    pin_dn = top_dn - g["PIN_TO_TOP"]
    y0, y1 = g["Y_PAWL"]
    pw = sbox(y0, pin_dn - 6, y1, top_dn).union(sbox(y1 - 3 - 8.4, pin_dn - 6 - 22, y1 + 4, pin_dn + 4.5))
    pw = pw.union(sbox(y1 - 6, pin_dn, y1, top_dn - 15.0))          # 6 wide below the balls' level (front face flush)
    shift = g["A"] * (1 - math.cos(g["PHI"] / 2)) + 0.3
    pw = pw.difference(sbox(g["Y_PIN"] - 1.7 - shift, pin_dn - 1.7, g["Y_PIN"] + 1.7 + shift, pin_dn + 1.7)
                       .union(Point(g["Y_PIN"] - shift, pin_dn).buffer(1.7)).union(Point(g["Y_PIN"] + shift, pin_dn).buffer(1.7)))   # drive slot
    gz = pin_dn - 6 - 22 + 5
    pw = pw.difference(slot_v(g["Y_PIN"], gz, gz + g["TRAVEL"] + 0.5))                                     # guide slot
    out.append(("pk6_pawl", "yz", pw, (X0 - 1.315, X0 + 1.315), None))
    g["GUIDE_PIN"] = (g["Y_PIN"], gz)
    # side plates: pivot bolt + pawl guide pin + lever stop
    for nm, (w0, w1) in zip(("pk6_side_a", "pk6_side_b"), side_x(p)):
        sd = sbox(g["Y_PIN"] - 8, gz - 8, g["Y_PIV"] + 6, p["Z_PIV"] - 10).union(sbox(g["Y_PIV"] - 6, gz - 8, g["Y_PIV"] + 6, p["Z_PIV"] + 4))
        base_bot = d["RAIL_TOP"] - 12 - T
        sd = sd.union(sbox(g["Y_PIN"] + 9, p["Z_PIV"] - 10, g["Y_PIN"] + 15, base_bot)).union(
            sbox(g["Y_PIN"] + 9.1, base_bot, g["Y_PIN"] + 14.9, base_bot + T))          # tab up into the base
        sd = sd.difference(unary_union([Point(g["Y_PIV"], p["Z_PIV"]).buffer(1.7), Point(*g["GUIDE_PIN"]).buffer(1.7),
                                        Point(g["Y_PIN"] + 14, gz - 3).buffer(1.7), Point(g["Y_PIV"] - 2, gz - 3).buffer(1.7)]))
        out.append((nm, "yz", sd, (w0, w1), None))
    return out, g


def solid_points(part, dd=1.2):
    nm, plane, poly, (w0, w1), mob = part
    bx = poly.bounds
    us, vs = np.arange(bx[0], bx[2] + dd, dd), np.arange(bx[1], bx[3] + dd, dd)
    U, V = np.meshgrid(us, vs)
    from shapely import vectorized
    inside = vectorized.contains(poly, U.ravel(), V.ravel())
    uv = np.column_stack([U.ravel()[inside], V.ravel()[inside]])
    pts = []
    for w in (w0, (w0 + w1) / 2, w1):
        if plane == "xz":
            pts.append(np.column_stack([uv[:, 0], np.full(len(uv), w), uv[:, 1]]))
        else:
            pts.append(np.column_stack([np.full(len(uv), w), uv[:, 0], uv[:, 1]]))
    return np.vstack(pts)


def sweep(p=P):
    prts, g = parts(p)
    fixed = [(q[0], solid_points(q)) for q in prts if q[4] is None]
    # queue end parts + balls too
    fx_q = [(n, P_) for n, P_, r in MP.fixed(c, d) if not n.startswith("queued") and n != "waiting ball"]
    mob = [(q[0], solid_points(q)) for q in prts if q[4] == "M"]
    th_m = math.asin(440 / 1050)
    res = {}
    # M's other parts: plies + magnets (boxes)
    boxes = [("M plies", (-48, 48, 30, 35.26, c["MEXT_Z0"], 0)),
             ("magnet+gap stack", (11, 43, 35.26, 43.0, d["Z_BALL"][27.0] - 8, d["Z_BALL"][27.0] + 8)),
             ("magnet+gap stack", (-43, -11, 35.26, 43.0, d["Z_BALL"][-27.0] - 8, d["Z_BALL"][-27.0] + 8))]
    lo, hi = np.array, None
    for th in np.linspace(-th_m, th_m, 2401):
        s = -E * math.tan(th); cs, sn = math.cos(th), math.sin(th)
        for fn, F in fixed + fx_q:
            # fixed points -> rig frame (then M frame: z - s)
            x, zz = F[:, 0], PIV - F[:, 2]
            xr = cs * x - sn * zz
            zr = PIV - (sn * x + cs * zz) - s
            Fr = np.column_stack([xr, F[:, 1], zr])
            for bn, b in boxes:
                bl, bh = np.array(b[0::2]), np.array(b[1::2])
                q_ = np.abs(Fr - (bl + bh) / 2) - (bh - bl) / 2
                dist = np.linalg.norm(np.maximum(q_, 0), axis=1) + np.minimum(np.max(q_, axis=1), 0)
                v = float(dist.min())
                if v < res.get((bn, fn), (1e9,))[0]:
                    res[(bn, fn)] = (v, math.degrees(th))
            for mn, Mp in mob:
                near = Mp[(np.abs(Mp[:, 0] - xr.mean()) < 80)]
                if not len(near):
                    continue
                dd_ = np.min(np.linalg.norm(Fr[:, None, :] - near[None, ::2, :], axis=2)) if len(Fr) * len(near) < 4e6 else 1e9
                if dd_ < res.get((mn, fn), (1e9,))[0]:
                    res[(mn, fn)] = (float(dd_), math.degrees(th))
    return g, res


if __name__ == "__main__":
    prts, g = parts()
    for k in ("CAM_Y0", "Y_PAWL", "Y_PIN", "Y_PIV", "Y_PUSH", "A", "B", "RATIO", "TRAVEL", "PHI", "PIN_UP", "PIN_DN", "PUSH_REST"):
        v = g[k]
        print(f"{k:10s} {np.round(v, 2) if not isinstance(v, float) else round(v, 2)}")
    print("pawl top at plunger depression 0 / 2.45 / 4.9:", [round(pawl_top(x), 2) for x in (0, 2.45, 4.9)],
          "(want", round(g["PAWL_DN"], 2), "..", round(g["PAWL_UP"], 2), ")")
    for q in prts:
        gm = q[2]
        thin = gm.difference(gm.buffer(-1.0, join_style=2).buffer(1.0, join_style=2)).area
        print(f"{q[0]:14s} {gm.geom_type:8s} {gm.bounds[2] - gm.bounds[0]:6.1f} x {gm.bounds[3] - gm.bounds[1]:6.1f} thin {thin:5.2f}")
