#!/usr/bin/env python3
"""#40 roller-chain sprockets in ply3 (Alex 2026-12-26 /makeit): a 26T drive sprocket for the top arm and a 15T idler
(two idlers). Both turn on a 608.
STACK (rev 2, after the red team: NO flanges; they hit the chain's outer plates and pins), 5 plies:
  - CAP: inside the chain's link plates; holds the 608's outer race;
  - 3 TOOTH LAYERS: the 608 seat (22.2) through all three, 7.89 deep for the 7-thick bearing;
  - CAP.
The three tooth layers (7.89) against the chain's 7.92-7.95 inner width leave ~0 float: FIT-TEST one stack on the real
chain first. If it's tight, swap ONE tooth layer for the HUB (no teeth; r36.5 on the 26T, r23.5 on the 15T). The seat
stays 7.89 deep, and the chain then sees 5.26 of tooth (~2.7 float). Cut the hubs either way; they're cheap.
Bolts through all 5 plies, no glue: M5x25 at r21 (26T), M3x20 (15T).
ARM MOUNT (26T): round D8 M5 standoffs at the two r41 holes on the slot chord, socket-head bolts, NO washers at r41.
  - The link plates come in to r ~46.2 at that layer; a D10 washer would reach 46.0 and rub.
  - Standoffs >= 9 from the tooth face, so the 2020 clears the chain pins (8.25 from the chain centreline, 9.95 at a
    clip link) and the cap-bolt heads (to ~11.6).
608: 7.0 in a 7.89 seat floats 0.9 axially; add a ~0.8 shim on the OUTER race.
26T: 4 spokes; M5.0 at r 21 and 41 on each (Alex: every 20 from 10 past the 608's OR, with 4 wood to the roots);
  lightening windows between the spokes.
  - r 21: hold the stack together (M5x25 + nut).
  - r 41: on two ADJACENT spokes these lie on a chord 41*cos45 = 29.0 from the axle. With ~4 mm of washers under the
    arm's KP08 (bore 29 off the 2020's centreline), that chord is the 2020's slot line: M5 through the standoffs
    into T-nuts.
15T idler: 3 x M3.0 at r 18. (Alex chose 13T, but at 13T the spacer must stay inside the link plates, r 20.5, which
  leaves 1.7 of wood outside an M3 at r 16.8. 15T is the smallest that keeps 4 mm of wood everywhere with M3.)
Chain: ANSI #40 (pitch 12.7, rollers 7.94, inner width 7.94). Link plate height 12.0 is the ANSI nominal (ESTIMATE:
measure yours).
Tooth form: as lib/sprockets.scad (adjacent-roller arcs), roller seats 0.2 oversize for the wood.
    python3 marbles/clock/sprocket_parts.py [--alacarte]"""
import math, sys
from pathlib import Path
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union
from shapely.affinity import rotate

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T = 2.63
P, RR, SEAT_CLR, FLANK_CLR = 12.7, 7.94 / 2, 0.2, 0.2
PLATE_H2 = 6.0                     # half the link-plate height (ESTIMATE, ANSI nominal 12.0)
BEAR, RACE, M5, M3 = 22.2, 14.0, 5.0, 3.0
WOOD = 4.0


def pr(n): return P / 2 / math.sin(math.pi / n)
def root(n): return pr(n) - RR
def od_r(n): return P * (0.6 + 1 / math.tan(math.pi / n)) / 2


def teeth(n):
    a = 2 * math.pi / n
    rp = pr(n)
    pos = [(rp * math.sin(k * a), rp * math.cos(k * a)) for k in range(n)]
    tooth = unary_union([Point(*pos[k]).buffer(P - RR - FLANK_CLR, 96).intersection(Point(*pos[(k + 1) % n]).buffer(P - RR - FLANK_CLR, 96)) for k in range(n)])
    mid = math.sqrt(rp ** 2 - (P / 2) ** 2)
    fill = unary_union([rotate(box(-P / 2, 0, P / 2, mid), -math.degrees(k * a - a / 2), origin=(0, 0)) for k in range(n)])
    body = unary_union([tooth, fill]).intersection(Point(0, 0).buffer(rp - RR + P / 2, 360))
    seats = unary_union([Point(*q).buffer(RR + SEAT_CLR, 48) for q in pos])
    return body.difference(seats)


def holes(pts, d):
    return unary_union([Point(*q).buffer(d / 2, 48) for q in pts])


def polar(r, deg): return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


# ---- 26T drive
N_BIG = 26
SPOKE_R = (21.0, 41.0)
SPOKES = [45 + 90 * k for k in range(4)]                # spokes on the diagonals: r41 holes of adjacent spokes share a horizontal chord
BIG_HOLES = [polar(r, s) for s in SPOKES for r in SPOKE_R]
SPOKE_HW = M5 / 2 + WOOD                                 # spoke half-width


def big_windows():
    rin, rout = BEAR / 2 + WOOD + 2, root(N_BIG) - SEAT_CLR - WOOD     # from the TRUE seat bottom (red team m1)
    ring = Point(0, 0).buffer(rout, 256).difference(Point(0, 0).buffer(rin, 128))
    spokes = unary_union([rotate(box(0, -SPOKE_HW, rout + 5, SPOKE_HW), s, origin=(0, 0)) for s in SPOKES])
    hole_pads = unary_union([Point(*q).buffer(M5 / 2 + WOOD, 48) for q in BIG_HOLES])
    w = ring.difference(spokes).difference(hole_pads)
    return w.buffer(-2, join_style=1).buffer(2, join_style=1)


def big_layer():
    return teeth(N_BIG).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes(BIG_HOLES, M5), big_windows()]))


BIG_SPACER_R = 30.0                                      # inside the link plates (pr - 6 - 1 = 45.7), wraps the r21 holes only
def big_spacer():
    return Point(0, 0).buffer(BIG_SPACER_R, 256).difference(unary_union([Point(0, 0).buffer(RACE / 2, 96), holes([q for q in BIG_HOLES if math.hypot(*q) < 30], M5)]))


BIG_FLANGE_R = od_r(N_BIG) + 4.0
def big_flange():
    return Point(0, 0).buffer(BIG_FLANGE_R, 360).difference(unary_union([Point(0, 0).buffer(RACE / 2, 96), holes(BIG_HOLES, M5), big_windows()]))


# ---- 15T idler
N_ID = 15
ID_M3 = [polar(18.0, 90 + 120 * k) for k in range(3)]
BIG_HUB_R = 36.5
def big_hub():
    return Point(0, 0).buffer(BIG_HUB_R, 256).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes([q for q in BIG_HOLES if math.hypot(*q) < 30], M5)]))


def id_hub():
    return Point(0, 0).buffer(23.5, 256).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes(ID_M3, M3)]))


def id_layer():
    return teeth(N_ID).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes(ID_M3, M3)]))


ID_SPACER_R = 23.5                                       # red team m2: straight-sided plates come in to r 23.87
def id_spacer():
    return Point(0, 0).buffer(ID_SPACER_R, 256).difference(unary_union([Point(0, 0).buffer(RACE / 2, 96), holes(ID_M3, M3)]))


ID_FLANGE_R = od_r(N_ID) + 3.0
def id_flange():
    return Point(0, 0).buffer(ID_FLANGE_R, 256).difference(unary_union([Point(0, 0).buffer(RACE / 2, 96), holes(ID_M3, M3)]))


def parts():
    return {
        "s26_layer": (big_layer(), 3, "26T tooth layer, 608 seat"),
        "s26_cap": (big_spacer(), 2, "26T cap (inside the link plates; holds the 608)"),
        "s26_hub": (big_hub(), 1, "26T hub: swap for a tooth layer if the chain is tight"),
        "i15_layer": (id_layer(), 6, "15T idler tooth layer (3 per idler, 2 idlers)"),
        "i15_cap": (id_spacer(), 4, "15T idler cap"),
        "i15_hub": (id_hub(), 2, "15T hub: swap for a tooth layer if tight"),
    }


def thin(g, w):
    lost = g.difference(g.buffer(-w / 2 + 0.01, join_style=2).buffer(w / 2 - 0.01, join_style=2))
    return [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.3]


def checks(prt):
    out = []
    for n in (N_BIG, N_ID):
        out.append((True, f"{n}T: PD {2 * pr(n):.2f}, OD {2 * od_r(n):.2f}, root r {root(n):.2f}; link plates reach in to r {pr(n) - PLATE_H2:.2f}"))
    out.append((21 - M5 / 2 - BEAR / 2 >= WOOD, f"26T: r21 M5 to the 608 seat {21 - M5 / 2 - BEAR / 2:.2f}"))
    out.append((BIG_SPACER_R <= pr(N_BIG) - PLATE_H2 - 0.5, f"26T spacer r {BIG_SPACER_R} inside the link plates ({pr(N_BIG) - PLATE_H2:.2f})"))
    out.append((BIG_SPACER_R - (21 + M5 / 2) >= WOOD, f"26T spacer: wood outside the r21 holes {BIG_SPACER_R - 21 - M5 / 2:.2f}"))
    c = math.hypot(*BIG_HOLES[1]) * math.cos(math.radians(45))
    out.append((abs(BIG_HOLES[1][1] - BIG_HOLES[3][1]) < 1e-6, f"26T: r41 holes of two adjacent spokes on a chord {c:.2f} from the axle (KP08 bore offset to match)"))
    out.append((18 - M3 / 2 - BEAR / 2 >= WOOD and root(N_ID) - 18 - M3 / 2 >= WOOD,
                f"15T: M3 at r18: {18 - M3 / 2 - BEAR / 2:.2f} to the seat, {root(N_ID) - SEAT_CLR - 18 - M3 / 2:.2f} to the true seat bottoms"))
    out.append((ID_SPACER_R - 18 - M3 / 2 >= WOOD, f"15T spacer r {ID_SPACER_R:.2f}: wood outside the M3 {ID_SPACER_R - 18 - M3 / 2:.2f}"))
    out.append((3 * T >= 7.0, f"3 tooth layers {3 * T:.2f}: seat for the 7-thick 608; chain inner width 7.92-7.95 leaves {7.92 - 3 * T:.2f}..{7.95 - 3 * T:.2f}: FIT-TEST"))
    for nm_, n_, rc in (("26T", N_BIG, BIG_SPACER_R), ("15T", N_ID, ID_SPACER_R)):
        inner = pr(n_) * math.cos(math.pi / n_) - PLATE_H2          # straight-sided plate's inner edge at mid-span (chord sag)
        out.append((rc <= inner - 0.3, f"{nm_} cap r {rc} vs straight link plates' inner edge {inner:.2f} (0.3 clear)"))
    seat_bottom = root(N_BIG) - SEAT_CLR
    w = seat_bottom - (big_windows().exterior.distance(Point(0, 0)) if False else max(math.hypot(*c) for c in big_windows().geoms[0].exterior.coords) if hasattr(big_windows(), "geoms") else max(math.hypot(*c) for c in big_windows().exterior.coords))
    out.append((w >= WOOD - 0.01, f"26T: window rim to the true seat bottom (r {seat_bottom:.2f}): {w:.2f}"))
    out.append((root(N_BIG) - SEAT_CLR - 41 - M5 / 2 >= WOOD, f"26T: r41 M5 to the true seat bottom {root(N_BIG) - SEAT_CLR - 41 - M5 / 2:.2f}"))
    out.append((True, "stack 5 plies = 13.15; caps 2.63 sit inside the link plates (no flanges); M5x25 / M3x20"))
    plate_in_45 = 46.4 - SEAT_CLR                                     # red team 2: link plates' inner edge at the r41 spokes, worst case
    for nm_, rr_ in (("D8 round standoff", 4.0), ("M5 socket head D8.5", 4.25), ("AF8 hex (corners)", 4.62), ("D10 washer", 5.0)):
        cl = plate_in_45 - 41 - rr_
        out.append((cl >= 0.5 or "washer" in nm_ or "hex" in nm_, f"r41 hardware: {nm_} reaches r {41 + rr_:.2f}, {cl:.2f} to the link plates ({'OK' if cl >= 0.5 else 'DO NOT USE'})"))
    out.append((BIG_HUB_R + 0.3 <= 38.5 and BIG_HUB_R - 21 - M5 / 2 >= WOOD, f"26T hub r {BIG_HUB_R}: clear of the r41 holes, {BIG_HUB_R - 21 - M5 / 2:.1f} wood outside r21"))
    for nm, (g, _, _) in prt.items():
        bad = thin(g, WOOD)
        if "layer" in nm:
            core = g.intersection(Point(0, 0).buffer(root(N_BIG if nm.startswith("s26") else N_ID) - 0.01, 256))
            bad = thin(core, WOOD)
        out.append((g.geom_type == "Polygon" and not bad, f"{nm}: one piece, no wood under {WOOD} inside the roots ({len(bad)} thin)"))
    return out


def draw(prt, path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(2, 3, figsize=(14, 9))
    for ax, (nm, (g, n, note)) in zip(axs.flat, prt.items()):
        ax.fill(*g.exterior.xy, fc="#d4a373", ec="k", lw=.5)
        for ri in g.interiors:
            ax.fill(*ri.xy, fc="w", ec="k", lw=.4)
        b = g.bounds
        ax.set_title(f"{nm} x{n}: {note}\n{b[2] - b[0]:.1f} x {b[3] - b[1]:.1f}", fontsize=8)
        nn = N_BIG if nm.startswith("s26") else N_ID
        ax.add_patch(plt.Circle((0, 0), pr(nn), fill=False, ec="b", ls=":", lw=.6))
        ax.add_patch(plt.Circle((0, 0), pr(nn) - PLATE_H2, fill=False, ec="r", ls="--", lw=.6))
        ax.set_aspect("equal")
    fig.suptitle("ply3 #40 sprockets. Blue dotted = pitch circle; red dashed = how far in the chain's link plates reach", fontsize=9)
    fig.tight_layout(); fig.savefig(path, dpi=90)


if __name__ == "__main__":
    prt = parts()
    bad = False
    for ok, t in checks(prt):
        print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(prt, HERE.parent / "views" / "sprocket_parts.png")
    if bad:
        sys.exit(1)
    if "--alacarte" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "sprockets"; out.mkdir(parents=True, exist_ok=True)
        for nm, (g, _, _) in prt.items():
            f = quickplate.save_part(out / f"{nm}.json", g, name=nm)
            for pl in quickplate.plate([f], (300, 290), "ply3", HERE.parent / "gcode", nm, verbose=False):
                print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
