#!/usr/bin/env python3
"""Yoke plates (Alex 2026-12-30): carry the TOP lever arm's drive across F to its 15T on the chain side.

An SK8 on F's +x face holds a FIXED 8 rod 20 off the face (axle x 30 from F's centreline = the sims' XP 30).
On each side of F a yoke stack turns on its own 608 on that rod:
  y- (arm side), from F out:   capP · capP · seat · seat · cap  -> bolts into the top arm's slot (3 x M5 on the slot line)
  y+ (chain side), from F out: capP · capP · seat · seat · cap  -> 10 x s15m_cap spacer -> 2 x s15m_layer (15T) -> s15m_cap
ONE crossing M5 at (0, -34) (straight behind the axle, opposite the cup) joins the two yokes through the gap beside F,
with a jam nut on each inner face. Heads/nuts that face F sit in the capP hex pockets, so nothing sticks out toward F.

Plate frame: z along the arm (+ toward the cup), x across; the arm's slot line is x -15.5 (the arm runs beside the rod,
1.5 clear of it). The pattern is symmetric in x, so the same plates flip for the other side.
    python3 marbles/clock/yoke_plates.py [--alacarte]"""
import math, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Point, Polygon, MultiPolygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T = 2.63; M5 = 5.0; BEAR = 22.2; RACE = 14.0; ROD = 8.0; WOOD = 4.0
HEX_R = 4.7                                   # hex pocket circumradius: an M5 nut (AF 8, corners 4.62) or a socket head (r 4.25)
ARM_OFF = 15.5; R_IN = 17.6; R_X = 34.0
INNER = [(sx * ARM_OFF, sz * math.sqrt(R_IN ** 2 - ARM_OFF ** 2)) for sx in (-1, 1) for sz in (-1, 1)]   # = the 15T arm sprocket's M5s
SLOT_OUT = [(sx * ARM_OFF, -math.sqrt(R_X ** 2 - ARM_OFF ** 2)) for sx in (-1, 1)]                     # 3rd bolt on the slot line
CROSS = (0.0, -R_X)                                                                                    # the crossing bolt
POCKET = INNER + SLOT_OUT
RAD = 43.0
G = 68 / 15; MID = 176.45; SPAN_NEED = 165.7
SK8 = dict(x0=-20.0, x1=12.8, zh=21.0, yh=7.0)          # SK8 body round the rod (rel. axle): base on F's face at x -20
F_FACE = -20.0; GAP = 1.0                                # yokes run 1 off F's y faces
N_SPACER = 10; CHAIN_BOTTOM = 41.0 + 4 * T + T           # bottom arm: face 41, 4 caps, chain centre mid 2 layers


def hexagon(c, r):
    return Polygon([(c[0] + r * math.cos(math.radians(30 + 60 * k)), c[1] + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)])


def disc(bore, pockets=False, washer=False):
    g = Point(0, 0).buffer(RAD, 256)
    cut = [Point(0, 0).buffer(bore / 2, 128), Point(CROSS).buffer(M5 / 2, 64)]
    cut += [hexagon(p, HEX_R) if pockets else Point(p).buffer(M5 / 2, 64) for p in POCKET]
    g = g.difference(unary_union(cut))
    if washer:
        g = MultiPolygon([g, Point(0, 0).buffer(bore / 2 - 0.3, 128).difference(Point(0, 0).buffer(ROD / 2, 64))])
    return g


def ring():
    return Point(0, 0).buffer(6.0, 96).difference(Point(0, 0).buffer(ROD / 2, 64))


def parts():
    return {"yoke_capP": (disc(RACE, pockets=True), 4, "F-side cap with hex pockets (2 per side)"),
            "yoke_seat": (disc(BEAR, washer=True), 4, "608 seat (2 per side) + free 21.6/8 washer"),
            "yoke_cap": (disc(RACE), 2, "outer cap (1 per side)"),
            "yoke_ring": (ring(), 6, "8/12 inner-race spacer between the SK8 and each 608 (3 per side)")}


def _world(p, psi, hand):
    a = math.radians(psi); u = np.array([math.cos(a), math.sin(a)]); v = np.array([math.cos(a - hand * math.pi / 2), math.sin(a - hand * math.pi / 2)])
    return p[1] * u + p[0] * v


def free_span(rr):
    """symmetric arm span (deg) about MID for which the crossing bolt (+ jam nut, radius rr) misses F and the SK8."""
    def ok(psi):
        w = _world(CROSS, psi, 1)
        if w[0] - rr < F_FACE: return False
        if SK8["x0"] - rr < w[0] < SK8["x1"] + rr and abs(w[1]) < SK8["zh"] + rr: return False
        return True
    lo = hi = 0.0
    while ok(MID - lo - 0.25) and lo < 180: lo += 0.25
    while ok(MID + hi + 0.25) and hi < 180: hi += 0.25
    return 2 * min(lo, hi)


def checks():
    out = []
    out.append((R_IN - M5 / 2 - BEAR / 2 >= WOOD, f"inner M5 (r {R_IN}) to the 608 seat {R_IN - M5 / 2 - BEAR / 2:.2f}"))
    out.append((R_IN - HEX_R - RACE / 2 >= 3.0, f"hex pocket (capP, bore 14) to the bore {R_IN - HEX_R - RACE / 2:.2f}"))
    out.append((RAD - R_X - HEX_R >= WOOD, f"outer pockets/holes (r {R_X}) to the rim {RAD - R_X - HEX_R:.2f}"))
    dmin = min(math.dist(a, b) - 2 * HEX_R for i, a in enumerate(POCKET) for b in POCKET[i + 1:])
    out.append((dmin >= 3.0, f"wood between hex pockets {dmin:.2f}"))
    out.append((min(math.dist(CROSS, p) for p in SLOT_OUT) - HEX_R - M5 / 2 >= WOOD, f"crossing hole to the slot-line pockets {min(math.dist(CROSS, p) for p in SLOT_OUT) - HEX_R - M5 / 2:.2f}"))
    out.append((2 * T >= 5.0, f"2 capP plies {2 * T:.2f} deep: a socket head (5) or nut (4) sits flush"))
    out.append((R_X - 2.5 > math.hypot(SK8['x0'], SK8['zh']) + 1, f"crossing bolt orbit r {R_X} clears the SK8 corners (r {math.hypot(SK8['x0'], SK8['zh']):.1f}) by {R_X - 2.5 - math.hypot(SK8['x0'], SK8['zh']):.1f}"))
    for rr, what in ((3.5, "bare shank + 1"), (5.6, "jam nut + 1")):
        S = free_span(rr)
        out.append((S >= SPAN_NEED + 20, f"{what}: arm span free of F/SK8 {S:.0f} deg = swing +-{S / 2 / G:.1f} (needs {SPAN_NEED:.0f} = +-{SPAN_NEED / 2 / G:.1f}; sim window to +-23)"))
    arm_edge = -ARM_OFF + 10
    out.append((CROSS[0] - 5.0 >= arm_edge, f"crossing bolt's nut/washer on the arm side clears the arm by {CROSS[0] - 5.0 - arm_edge:.1f}"))
    yfx = 10 + GAP + 5 * T
    chain_top = yfx + N_SPACER * T + T
    out.append((abs(chain_top - CHAIN_BOTTOM) <= 1.5, f"chain plane: top arm 15T at y {chain_top:.1f}, bottom arm's at {CHAIN_BOTTOM:.1f} ({chain_top - CHAIN_BOTTOM:+.1f} over a 515 span)"))
    out.append((True, f"bolts: 3 x M5x12 yoke- -> arm slot (heads in the pockets); 4 x M5x45 15T -> yoke+ (nuts in the pockets); 1 x M5x55 crossing + 2 jam nuts; arm face moves out to y {-(yfx):.1f} (was -20): the cup sits {yfx - 20:.1f} further from F"))
    out.append((True, f"rod ~{2 * (yfx) + 10:.0f} long; the 8/12 rings (3 per side) set each 608's inner race off the SK8"))
    for nm, (g, _, _) in parts().items():
        out.append((all(gg.is_valid for gg in getattr(g, "geoms", [g])), f"{nm}: valid"))
    return out


def draw(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 4, figsize=(18, 5.2))
    for a, (nm, (g, k, d)) in zip(axs, parts().items()):
        for gg in getattr(g, "geoms", [g]):
            a.fill(*gg.exterior.xy, fc="burlywood", ec="k")
            for i in gg.interiors: a.fill(*i.xy, fc="w", ec="k")
        if nm != "yoke_ring":
            a.axvspan(-ARM_OFF - 10, -ARM_OFF + 10, color="silver", alpha=.35, zorder=0); a.text(-25, 36, "top arm\n(y- side)", fontsize=6)
            a.annotate("crossing M5", CROSS, (8, -42), fontsize=7, arrowprops=dict(arrowstyle="->"))
            a.annotate("to the cup", (0, 40), (0, 30), fontsize=7, ha="center", arrowprops=dict(arrowstyle="->"))
            a.set_xlim(-48, 48); a.set_ylim(-48, 48)
        b = g.bounds
        a.set_title(f"{nm} x{k} per top arm: {b[2] - b[0]:.0f} x {b[3] - b[1]:.0f}\n{d}", fontsize=8)
        a.set_aspect("equal"); a.grid(alpha=.3)
    fig.tight_layout(); fig.savefig(path, dpi=95)


if __name__ == "__main__":
    bad = False
    for ok, t in checks():
        print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(HERE.parent / "views" / "yoke_plates.png")
    if bad:
        sys.exit(1)
    if "--alacarte" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "yoke"; out.mkdir(parents=True, exist_ok=True)
        for nm, (g, _, _) in parts().items():
            f = quickplate.save_part(out / f"{nm}.json", g, name=nm)
            for pl in quickplate.plate([f], (300, 290), "ply3", HERE.parent / "gcode", nm, verbose=False):
                print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
