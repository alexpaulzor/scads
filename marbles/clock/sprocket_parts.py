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
ARM MOUNT (26T): M5 standoffs on a grid row (e.g. y +20: x -20, 0, +20; or y 0: x +-20, +-40), >= 9
from the tooth face, so the 2020 clears the chain pins (8.25 from the chain centreline, 9.95 at a clip link) and the
cap-bolt heads.
  - The outer holes (r 40) sit in the link plates' layer: round D8 standoffs, socket heads or washers there are all
    clear (checks).
CAPS hold the 608 (14 hole on the outer race), bolted by the 8 inner grid M5s; no M3 needed on the 26T. The 15T is too
small for M5 on a 20 grid (r 20 would leave 3.9 to the seat bottom), so it keeps its 3 x M3 at r 18 + caps.
608: 7.0 in a 7.89 seat floats 0.9 axially; add a ~0.8 shim on the OUTER race.
26T (rev 3, Alex): solid (no windows) with a full 20 mm grid of M5.0 (12 holes: r 20, 28.3, 40), 4 wood to the seat
  and the true seat bottoms. Generic: bolt it to anything on the grid. The top arm runs on this sprocket's 608 (no
  KP08): its slot line can sit on any grid row (y 0, +-20, +-40). A second identical stack on the far side of the
  beam makes a two-bearing hub.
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
GRID = 20.0                                              # rev 3 (Alex): a full 20 mm grid of M5, no windows; generic part
_lim = 48.71 - 0.2 - WOOD - M5 / 2                       # 4 wood to the true seat bottom
BIG_HOLES = [(GRID * i, GRID * j) for i in range(-3, 4) for j in range(-3, 4)
             if (i, j) != (0, 0) and math.hypot(GRID * i, GRID * j) <= _lim and math.hypot(GRID * i, GRID * j) - M5 / 2 - BEAR / 2 >= WOOD]
def big_layer():
    return teeth(N_BIG).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes(BIG_HOLES, M5)]))


BIG_SPACER_R = 35.0                                      # cap: wraps the 8 inner grid holes (r 20, 28.3) with 4 wood; inside the plates (46.3)
CAP_HOLES = [q for q in BIG_HOLES if math.hypot(*q) < 30]
def big_spacer():
    return Point(0, 0).buffer(BIG_SPACER_R, 256).difference(unary_union([Point(0, 0).buffer(RACE / 2, 96), holes(CAP_HOLES, M5)]))


# ---- 68T drive (3-arm lift, middle arm; same 20 grid, same caps/hub as the 26T)
N_68 = 68
_plate68 = pr(N_68) * math.cos(math.pi / N_68) - PLATE_H2 - SEAT_CLR          # link plates' inner edge, worst case
_lim68 = min(root(N_68) - SEAT_CLR - WOOD - M5 / 2, _plate68 - 5.0 - 1.0)      # 4 wood to the seats AND a D10 washer 1 clear of the plates
HOLES_68 = [(GRID * i, GRID * j) for i in range(-7, 8) for j in range(-7, 8)
            if (i, j) != (0, 0) and math.hypot(GRID * i, GRID * j) <= _lim68]
def s68_layer():
    return teeth(N_68).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes(HOLES_68, M5)]))


# ---- 15T idler
N_ID = 15
ID_M3 = [polar(18.0, 90 + 120 * k) for k in range(3)]
BIG_HUB_R = 35.0
def big_hub():
    return Point(0, 0).buffer(BIG_HUB_R, 256).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes(CAP_HOLES, M5)]))


def id_hub():
    return Point(0, 0).buffer(23.5, 256).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes(ID_M3, M3)]))


def id_layer():
    return teeth(N_ID).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes(ID_M3, M3)]))


ID_SPACER_R = 23.5                                       # red team m2: straight-sided plates come in to r 23.87
def id_spacer():
    return Point(0, 0).buffer(ID_SPACER_R, 256).difference(unary_union([Point(0, 0).buffer(RACE / 2, 96), holes(ID_M3, M3)]))


# ---- 15T arm sprocket (2026-12-29, Alex): bolts to a 2020 lever arm whose slot line is 15.5 off the axle (the flush
# 608 block on the arm's other face). 4 x M5.0 at (+-15.5, +-8.34) = r 17.6: one pair on the slot line, the other pair
# for mounting it the other way round. Seat 22.2 in 2 tooth layers (Alex's 2-ply seat; caps flex). Stack on the arm:
# arm | 4 x s15m_cap (10.5 spacer: #40 clip-link pins reach 9.95 off the chain centre) | 2 x s15m_layer | s15m_cap.
ARM_OFF = 15.5
M15_R = 17.6
M15 = [(sx * ARM_OFF, sz * math.sqrt(M15_R ** 2 - ARM_OFF ** 2)) for sx in (-1, 1) for sz in (-1, 1)]
def s15m_layer():
    return teeth(N_ID).difference(unary_union([Point(0, 0).buffer(BEAR / 2, 128), holes(M15, M5)]))
def s15m_cap():
    return Point(0, 0).buffer(ID_SPACER_R, 256).difference(unary_union([Point(0, 0).buffer(RACE / 2, 96), holes(M15, M5)]))


def parts():
    return {
        "s26_layer": (big_layer(), 3, "26T tooth layer, 608 seat"),
        "s26_cap": (big_spacer(), 2, "26T cap (inside the link plates; holds the 608)"),
        "s68_layer": (s68_layer(), 3, "68T tooth layer (middle arm); uses the 26T caps/hub"),
        "s26_hub": (big_hub(), 1, "26T hub: swap for a tooth layer if the chain is tight"),
        "i15_layer": (id_layer(), 6, "15T idler tooth layer (3 per idler, 2 idlers)"),
        "i15_cap": (id_spacer(), 4, "15T idler cap"),
        "i15_hub": (id_hub(), 2, "15T hub: swap for a tooth layer if tight"),
        "s15m_layer": (s15m_layer(), 2, "15T ARM sprocket tooth layer, 4 x M5 (slot line 15.5 off)"),
        "s15m_cap": (s15m_cap(), 5, "15T arm cap: 4 as the 10.5 spacer + 1 outer"),
    }


def thin(g, w):
    lost = g.difference(g.buffer(-w / 2 + 0.01, join_style=2).buffer(w / 2 - 0.01, join_style=2))
    return [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.3]


def checks(prt):
    out = []
    for n in (N_BIG, N_ID):
        out.append((True, f"{n}T: PD {2 * pr(n):.2f}, OD {2 * od_r(n):.2f}, root r {root(n):.2f}; link plates reach in to r {pr(n) - PLATE_H2:.2f}"))
    rs_ = sorted({round(math.hypot(*q), 2) for q in BIG_HOLES})
    out.append((len(BIG_HOLES) == 12, f"26T: {len(BIG_HOLES)} M5 on a {GRID:.0f} grid, at r {rs_}"))
    out.append((min(math.hypot(*q) for q in BIG_HOLES) - M5 / 2 - BEAR / 2 >= WOOD, f"26T: grid M5 to the 608 seat {min(math.hypot(*q) for q in BIG_HOLES) - M5 / 2 - BEAR / 2:.2f}"))
    out.append((GRID - M5 >= WOOD, f"26T: wood between grid holes {GRID - M5:.1f}"))
    out.append((BIG_SPACER_R <= pr(N_BIG) - PLATE_H2 - 0.5, f"26T spacer r {BIG_SPACER_R} inside the link plates ({pr(N_BIG) - PLATE_H2:.2f})"))
    out.append((BIG_SPACER_R - max(math.hypot(*q) for q in CAP_HOLES) - M5 / 2 >= WOOD, f"26T cap r {BIG_SPACER_R}: {len(CAP_HOLES)} grid holes, wood outside {BIG_SPACER_R - max(math.hypot(*q) for q in CAP_HOLES) - M5 / 2:.2f}"))
    out.append((18 - M3 / 2 - BEAR / 2 >= WOOD and root(N_ID) - 18 - M3 / 2 >= WOOD,
                f"15T: M3 at r18: {18 - M3 / 2 - BEAR / 2:.2f} to the seat, {root(N_ID) - SEAT_CLR - 18 - M3 / 2:.2f} to the true seat bottoms"))
    out.append((ID_SPACER_R - 18 - M3 / 2 >= WOOD, f"15T spacer r {ID_SPACER_R:.2f}: wood outside the M3 {ID_SPACER_R - 18 - M3 / 2:.2f}"))
    out.append((3 * T >= 7.0, f"3 tooth layers {3 * T:.2f}: seat for the 7-thick 608; chain inner width 7.92-7.95 leaves {7.92 - 3 * T:.2f}..{7.95 - 3 * T:.2f}: FIT-TEST"))
    for nm_, n_, rc in (("26T", N_BIG, BIG_SPACER_R), ("15T", N_ID, ID_SPACER_R)):
        inner = pr(n_) * math.cos(math.pi / n_) - PLATE_H2          # straight-sided plate's inner edge at mid-span (chord sag)
        out.append((rc <= inner - 0.3, f"{nm_} cap r {rc} vs straight link plates' inner edge {inner:.2f} (0.3 clear)"))
    rmax = max(math.hypot(*q) for q in BIG_HOLES)
    out.append((root(N_BIG) - SEAT_CLR - rmax - M5 / 2 >= WOOD, f"26T: outermost grid M5 (r {rmax:.0f}) to the true seat bottom {root(N_BIG) - SEAT_CLR - rmax - M5 / 2:.2f}"))
    out.append((True, "stack 5 plies = 13.15; caps inside the link plates; the caps are bolted by the grid M5s (no M3 needed on the 26T); M5x25 / M3x20"))
    plate_in = 46.3 - SEAT_CLR                                        # link plates' inner edge, straight plates, worst case
    for nm_, rr_ in (("D8 round standoff", 4.0), ("M5 socket head D8.5", 4.25), ("AF8 hex (corners)", 4.62), ("D10 washer", 5.0)):
        cl = plate_in - rmax - rr_
        out.append((cl >= 0.5, f"r{rmax:.0f} grid hardware: {nm_} reaches r {rmax + rr_:.2f}, {cl:.2f} to the link plates"))
    out.append((BIG_HUB_R - max(math.hypot(*q) for q in CAP_HOLES) - M5 / 2 >= WOOD, f"26T hub r {BIG_HUB_R} (spare, replaces one tooth layer if tight)"))
    r68 = max(math.hypot(*q) for q in HOLES_68)
    out.append((root(N_68) - SEAT_CLR - r68 - M5 / 2 >= WOOD, f"68T: {len(HOLES_68)} M5 on the 20 grid out to r {r68:.1f}; {root(N_68) - SEAT_CLR - r68 - M5 / 2:.2f} to the true seat bottom"))
    out.append((_plate68 - r68 - 5.0 >= 1.0, f"68T: a D10 washer at the outermost hole is {_plate68 - r68 - 5.0:.2f} from the link plates (r {_plate68:.1f})"))
    b68 = s68_layer().bounds
    out.append((b68[2] - b68[0] <= 290 - 6 and b68[3] - b68[1] <= 290 - 6, f"68T as cut {b68[2] - b68[0]:.1f} x {b68[3] - b68[1]:.1f}: fits the 300x290 bed with >= 3 margin"))
    out.append((all(q in HOLES_68 for q in CAP_HOLES), "68T: the 26T caps/hub (r 35, 8 inner grid holes) fit it as-is"))
    out.append((M15_R - M5 / 2 - BEAR / 2 >= WOOD, f"15T arm: M5 at r {M15_R} {M15_R - M5 / 2 - BEAR / 2:.2f} to the 608 seat, {root(N_ID) - SEAT_CLR - M15_R - M5 / 2:.2f} to the true seat bottoms"))
    out.append((ID_SPACER_R - M15_R - M5 / 2 >= 3.0, f"15T arm cap r {ID_SPACER_R}: {ID_SPACER_R - M15_R - M5 / 2:.2f} wood outside the M5 (UNDER the 4 used elsewhere; the cap is clamped, not pulled)"))
    out.append((min(math.dist(a, b) for a in M15 for b in M15 if a != b) - M5 >= WOOD, f"15T arm: wood between M5s {min(math.dist(a, b) for a in M15 for b in M15 if a != b) - M5:.1f}"))
    pl15 = pr(N_ID) * math.cos(math.pi / N_ID) - PLATE_H2
    for nm_, rr_ in (("M5 socket head D8.5", 4.25), ("D10 washer", 5.0)):
        out.append((pl15 - M15_R - rr_ >= 0.5, f"15T arm: {nm_} reaches r {M15_R + rr_:.2f}, {pl15 - M15_R - rr_:.2f} to the link plates"))
    out.append((True, f"15T arm: slot-line pair at x {-ARM_OFF} (z +-{M15[0][1]:.2f}, {2 * abs(M15[0][1]):.1f} apart); a PACKED (21 off) arm block would need r > 21: doesn't fit a 15T"))
    for nm, (g, _, _) in prt.items():
        bad = thin(g, WOOD) if nm != "s15m_cap" else thin(g, 3.0)
        if "layer" in nm:
            core = g.intersection(Point(0, 0).buffer(root(N_BIG if nm.startswith("s26") else (N_68 if nm.startswith("s68") else N_ID)) - 0.01, 256))
            bad = thin(core, WOOD)
        out.append((g.geom_type == "Polygon" and not bad, f"{nm}: one piece, no wood under {WOOD} inside the roots ({len(bad)} thin)"))
    return out


def draw(prt, path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(3, 3, figsize=(14, 13))
    for ax, (nm, (g, n, note)) in zip(axs.flat, prt.items()):
        ax.fill(*g.exterior.xy, fc="#d4a373", ec="k", lw=.5)
        for ri in g.interiors:
            ax.fill(*ri.xy, fc="w", ec="k", lw=.4)
        b = g.bounds
        ax.set_title(f"{nm} x{n}: {note}\n{b[2] - b[0]:.1f} x {b[3] - b[1]:.1f}", fontsize=8)
        nn = N_BIG if nm.startswith("s26") else (N_68 if nm.startswith("s68") else N_ID)
        if nm.startswith("s15m"): ax.axhline(0, color="none"); ax.axvspan(-ARM_OFF - 10, -ARM_OFF + 10, color="lightsteelblue", alpha=.35, zorder=0); ax.text(-ARM_OFF - 9, -30, "arm\n(2020)", fontsize=6)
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
