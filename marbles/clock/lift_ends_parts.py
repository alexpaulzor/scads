#!/usr/bin/env python3
"""Cut parts for the ring lift's ENTRY (bottom) and EXIT (top), from the geometry lift_ends.py simulates.

Stack after the change (F coords along F, mm):
  F:  entry piece 0..100 (feed ring 25 + standard ring 75) | 4 standard sections 100..900 | exit piece 900..1000
      (one ring at 925 = the top ring, two fins behind its ball, the wall on up to 1000 as the guard; no ring at 975)
  M:  4 standard sections 0..800 (unchanged) | top piece 800..886.5 (rings 825, 875; its top edge 11.5 over 875)

Per F wall (cut twice; the left lane's is the same parts turned over):
  fent_in, fent_out   entry piece plies: window for the ball above the feed ring through both plies; the inner ply's
                      void follows the feed ring's real fold sweep, so a bridge stays over its back wire (hold-down)
  fent_slo, fent_shi  entry strips: one over the feed ring's wire only (to 3 over it), one from 61 up
  fext_in, fext_out   exit piece plies (ring 25, fin slots in the inner ply)
  fext_s              exit strip, 18 wide where it carries the fin slots
  fin (x2)            edge-on backstops: face 9.6 off the F wall's lane face (A sits 1.0 toward the viewer of B)
  rbase, rail (x2), guard (x2)  entry ramp on the plywood side (ASSUMED 45 mm of room beyond the base plate)
Once:
  mtop_in, mtop_out   M top piece plies (both lanes); mtop_s (x2) its strips

    python3 marbles/clock/lift_ends_parts.py [--gcode]   # parts json, views/lift_ends_parts.png, G-code
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.affinity import translate
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import lift_ends as L  # noqa: E402
import wall_test as W  # noqa: E402

XC, T, R = W.XC, W.T, W.R
FX0, FX1 = 10 - W.EDGE_IN, 10 + W.W + 20          # F wall's x extent (6 .. 64)
MX = 10 + W.W + W.EDGE_IN                          # M wall's half width (48)
FB_X = 10 + W.W + 10                               # F wall's bolt line into F's front slot (54)
SLOT_CLR = 0.1                                     # fin slots: ply + 0.2 (a snug push fit; a drop of glue)
C = dict(L.DEFAULT, WEDGE=None, SPACER=0.0, FIN_Y=9.6, FIN_DX=3.6, FIN_Z0=2.0, M_TOP_IN=11.5, M_TOP_OUT=11.5,
         M_STRIP_TOP=11.0)
RAMP_LEN = 45.0                                    # ASSUMED room behind the F wall (plywood side)


def holes(pts, d):
    return unary_union([Point(x, z).buffer(d / 2, 32) for x, z in pts])


def strip_shape(xc, z0, z1, screws, w=W.STRIP_W, land=W.STRIP_LAND_W):
    g = unary_union([box(xc - w / 2, z0, xc + w / 2, z1)] +
                    [box(xc - land / 2, max(z0, z - W.STRIP_LAND_L / 2), xc + land / 2, min(z1, z + W.STRIP_LAND_L / 2))
                     for z in screws])
    return g.difference(holes([(xc, z) for z in screws], W.M3_HOLE))


# ---------------------------------------------------------------- F entry piece (feed ring at 25)
RING_E = 25.0


def entry_geometry():
    sim = L.EndSim(dict(C), "entry")
    c = sim.c
    path = L.entry_path(c)
    f = W.FACE["F"]
    win_in = translate(L.ball_sweep(path, f - T, f, c["CLR"]), 0, RING_E)
    win_out = translate(L.ball_sweep(path, f - 2 * T, f - T, c["CLR"]), 0, RING_E)
    void0 = translate(L.ring_sweep_inner(W.W_CLR), 0, RING_E)
    return c, win_in, win_out, void0


ENT_SCREWS = (6.0, 67.0, 94.0)                     # below the feed ring; above the window (61..73 land); top end


def f_entry(c, win_in, win_out, void0):
    base = box(FX0, 0, FX1, 100)
    m3 = holes([(XC, z) for z in ENT_SCREWS], W.M3_HOLE)
    m5 = holes([(FB_X, 30.0), (FB_X, 80.0)], W.M5_HOLE)
    view = W.view_rect(XC, RING_E)                  # under the feed ring (the one under ring 75 would take the screw)
    inner = base.difference(unary_union([void0, win_in, W.void_shape(XC, 75.0), view, m3, m5]))
    outer = base.difference(unary_union([win_out, W.outer_window(XC, 75.0), view, m3, m5]))
    slo = strip_shape(XC, 0.0, RING_E + c["STRIP0"], [6.0])
    shi = strip_shape(XC, 61.0, 100.0, [67.0, 94.0])
    return inner, outer, slo, shi


# ---------------------------------------------------------------- F exit piece (top ring at 25 local = 925)
RING_X = 25.0
FIN_Z = (RING_X + 2.0, RING_X + 60.0)              # the fin's face (front) part
FIN_TAB = (RING_X + 12.0, RING_X + 55.0)            # its tab, through the strip and the inner ply, above the tab/void
EXT_SCREWS = (6.0, 94.0)


def fin_slots():
    return unary_union([box(XC + sx * C["FIN_DX"] - T / 2 - SLOT_CLR, FIN_TAB[0] - SLOT_CLR,
                            XC + sx * C["FIN_DX"] + T / 2 + SLOT_CLR, FIN_TAB[1] + SLOT_CLR) for sx in (-1, 1)])


def f_exit():
    base = box(FX0, 0, FX1, 100)
    m3 = holes([(XC, z) for z in EXT_SCREWS], W.M3_HOLE)
    m5 = holes([(FB_X, 30.0), (FB_X, 80.0)], W.M5_HOLE)
    view = W.view_rect(XC, RING_X)
    inner = base.difference(unary_union([W.void_shape(XC, RING_X), view, m3, m5, fin_slots()]))
    outer = base.difference(unary_union([W.outer_window(XC, RING_X), view, m3, m5]))
    # strip: standard width over the void, 12 wide above it to carry the fin slots, lands at the screws
    st = unary_union([strip_shape(XC, 0.0, 100.0, list(EXT_SCREWS)), box(XC - 9, RING_X + 8, XC + 9, 100 - 12)])
    st = st.difference(unary_union([fin_slots(), holes([(XC, z) for z in EXT_SCREWS], W.M3_HOLE)]))
    return inner, outer, st


def fin():
    """the fin's profile in (y, z), y = lift y (0 = the outer ply's lane face): a tab through the inner ply and the strip
    (y 0..5.26) and the face part in front of the strip (y 5.26..FIN_Y) that the top ring's ball leans on"""
    ys = W.FACE["F"] + T                                                            # strip face, 5.26
    face = box(ys, FIN_Z[0], C["FIN_Y"], FIN_Z[1])
    tab = box(0.0, FIN_TAB[0], ys + 0.01, FIN_TAB[1])
    return unary_union([face, tab])


# ---------------------------------------------------------------- M top piece (rings 25, 75 local = 825, 875)
M_TOP = 75.0 + C["M_TOP_IN"]                        # 86.5
MT_SCREWS = (6.0, 50.0)


def m_top():
    base = box(-MX, 0, MX, M_TOP)
    m3 = holes([(sx * XC, z) for sx in (-1, 1) for z in MT_SCREWS], W.M3_HOLE)
    m5 = holes([(0.0, 50.0)], W.M5_HOLE)
    views = unary_union([W.view_rect(sx * XC, r) for sx in (-1, 1) for r in (25.0, 75.0)])
    voids = unary_union([W.void_shape(sx * XC, r) for sx in (-1, 1) for r in (25.0, 75.0)])
    outw = unary_union([W.outer_window(sx * XC, r) for sx in (-1, 1) for r in (25.0, 75.0)])
    inner = base.difference(unary_union([voids, views, m3, m5]))
    outer = base.difference(unary_union([outw, views, m3, m5]))
    st = strip_shape(0.0, 0.0, 75.0 + C["M_STRIP_TOP"], list(MT_SCREWS))
    return inner, outer, st


# ---------------------------------------------------------------- entry ramp (plywood side), per lane
RAIL_DX, RAIL_H = 7.0, 14.0
GUARD_DX = R + 2.5 + T / 2                          # guard plates' centre lines, x = XC +- this
Y_BACK = W.FACE["F"] - 2 * T                        # the outer ply's plywood-side face (lift y -5.26)
Y_BASE = Y_BACK - T                                 # the base plate's plywood-side face
BASE_SCREWS = (6.0, 67.0)                           # shared with the strips' screws (longer M3s)


def ramp_line(c, y):
    return L.ramp_z(c, y) + RING_E                  # the ball's floor line, piece coords


def plate_profile(c, top_off, height, tab_z):
    """a ramp plate in (y, z): its top edge = floor line + top_off, height down from there; a tab into the base plate
    (y Y_BASE..Y_BACK) over tab_z"""
    ys = np.linspace(Y_BASE - RAMP_LEN, Y_BASE, 12)
    top = [(y, ramp_line(c, y) + top_off) for y in ys]
    bot = [(y, z - height) for y, z in top[::-1]]
    tab = box(Y_BASE - 0.01, tab_z[0], Y_BACK, tab_z[1])
    return unary_union([Polygon(top + bot), tab])


def rail(c):
    lift = math.sqrt(R * R - RAIL_DX ** 2)          # ball centre over the rail edges
    zt = ramp_line(c, Y_BASE) + R - lift
    return plate_profile(c, R - lift, RAIL_H, (zt - RAIL_H + 0.8, zt - 7.0))


def guard(c):
    zb = ramp_line(c, Y_BASE) - 6
    return plate_profile(c, 2 * R + 4, 2 * R + 14, (zb - 6.0, zb + 2.0))


def ramp_base(c, win_back):
    """plate on the outer ply's plywood face (x, z): window for the ball, slots for the plates' tabs, the strips' M3s"""
    g = box(XC - 18, 0.0, XC + 18, 72.0)
    lift = math.sqrt(R * R - RAIL_DX ** 2)
    zt = ramp_line(c, Y_BASE) + R - lift
    zb = ramp_line(c, Y_BASE) - 6
    slots = [box(XC + sx * RAIL_DX - T / 2 - SLOT_CLR, zt - RAIL_H + 0.8 - SLOT_CLR, XC + sx * RAIL_DX + T / 2 + SLOT_CLR,
                 zt - 7.0 + SLOT_CLR) for sx in (-1, 1)]
    slots += [box(XC + sx * GUARD_DX - T / 2 - SLOT_CLR, zb - 6.0 - SLOT_CLR, XC + sx * GUARD_DX + T / 2 + SLOT_CLR,
                  zb + 2.0 + SLOT_CLR) for sx in (-1, 1)]
    return g.difference(unary_union([win_back] + slots + [holes([(XC, z) for z in BASE_SCREWS], W.M3_HOLE)]))


def all_parts():
    c, win_in, win_out, void0 = entry_geometry()
    ei, eo, slo, shi = f_entry(c, win_in, win_out, void0)
    xi, xo, xs = f_exit()
    mi, mo, ms = m_top()
    path = L.entry_path(c)
    win_back = translate(L.ball_sweep(path, Y_BASE, Y_BACK, c["CLR"]), 0, RING_E)
    return dict(fent_in=ei, fent_out=eo, fent_slo=slo, fent_shi=shi, rbase=ramp_base(c, win_back), rail=rail(c),
                guard=guard(c), fext_in=xi, fext_out=xo, fext_s=xs, fin=fin(), mtop_in=mi, mtop_out=mo, mtop_s=ms), c


def draw(parts, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MP
    names = list(parts)
    fig, axs = plt.subplots(2, 7, figsize=(22, 11))
    for ax, n in zip(axs.flat, names):
        g = parts[n]
        for gg in getattr(g, "geoms", [g]):
            ax.add_patch(MP(list(gg.exterior.coords), fc="#e9d3b4", ec="k", lw=0.6))
            for r in gg.interiors:
                ax.add_patch(MP(list(r.coords), fc="white", ec="k", lw=0.5))
        b = g.bounds
        ax.set_xlim(b[0] - 3, b[2] + 3)
        ax.set_ylim(b[1] - 3, b[3] + 3)
        ax.set_aspect("equal")
        ax.set_title(f"{n}  {b[2] - b[0]:.1f} x {b[3] - b[1]:.1f}", fontsize=9)
        ax.tick_params(labelsize=6)
    for ax in list(axs.flat)[len(names):]:
        ax.axis("off")
    fig.suptitle("Ring lift entry + exit parts (ply3). F pieces: cut 2 (left lane: turned over). Fins, rails, guards: "
                 "2 per lane. M top: 1 (+2 strips).", fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=90)


KITS = {   # one kit per file; counts for BOTH lanes
    "lift_entry": [("fent_in", 2), ("fent_out", 2), ("fent_slo", 2), ("fent_shi", 2), ("rbase", 2), ("rail", 4),
                   ("guard", 4)],
    "lift_exit": [("fext_in", 2), ("fext_out", 2), ("fext_s", 2), ("fin", 4), ("mtop_in", 1), ("mtop_out", 1),
                  ("mtop_s", 2)],
}


def main():
    parts, c = all_parts()
    out = HERE.parent / "parts" / "ends"
    out.mkdir(parents=True, exist_ok=True)
    draw(parts, HERE.parent / "views" / "lift_ends_parts.png")
    for n, g in parts.items():
        print(f"{n:10s} {g.geom_type:12s} {g.bounds[2] - g.bounds[0]:6.1f} x {g.bounds[3] - g.bounds[1]:6.1f}  "
              f"area {g.area:7.0f}  holes {len(getattr(g, 'interiors', []))}")
    if "--gcode" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate
        import ala_carte
        files = {n: quickplate.save_part(out / f"{n}.json", g, name=n) for n, g in parts.items()}
        for kit, items in KITS.items():
            for p in quickplate.plate([files[n] for n, k in items for _ in range(k)], (300, 290), "ply3",
                                      HERE.parent / "gcode", kit, verbose=False):
                print(f"{p.name} ({len(p.name)} ch): ~{ala_carte.cut_time(p):.1f} min")


if __name__ == "__main__":
    main()
