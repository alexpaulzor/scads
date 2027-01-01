#!/usr/bin/env python3
"""Side plate joining a 2040 top bar to a 2020 rail rising at 45 deg (or 30) (Alex 2027-01-01). ply3, M5.0, 20 mm grid.
x along the bar, z up, origin = the bottom corner hole. Bottom row -> the bar's side slot; the row 20 up fits the bar's
other slot. The rail bolts on the plate's other face, along the 45 deg row that starts 20 above the corner hole.
Flip it for the other hand: one shape does all four feet, 2 layers each (8 plates). Etched lines mark the 30 and 60 deg rows.
60 deg (Alex's idea): the rail keeps the 45 deg row's TOP bolt and only its lower bolts move. The filler hole (40, 40) moves
3 mm onto that line and one hole is added. --f158 rebuilds the version without it.
Two plates make a rectangle, so they share their 45 deg cut.
    python3 marbles/clock/rail_joiner.py [--gcode]"""
import math, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Point, Polygon, LineString
from shapely.affinity import rotate, translate
from shapely.ops import unary_union
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
G, E, D5, T, WOOD = 20.0, 10.0, 5.0, 2.63, 4.0
N = 3                                                  # grid columns 0..N
X1, ZT = N*G+E, N*G+G+E                                # right edge; top, clipped flat
SL = G+E*math.sqrt(2)                                  # sloped edge: z = x + SL (10 off the 45 deg row)
W, TALL, SHORT = X1+E, X1+SL+E, -E+SL+E                # pair rectangle W x (TALL + SHORT)
OUT = Polygon([(-E, -E), (X1, -E), (X1, ZT), (ZT-SL, ZT), (-E, -E+SL)])
GRID_H = [(G*i, G*j) for i in range(N+1) for j in range(N+2) if j <= i+1]
ROW45 = [(G*i, G*i+G) for i in range(N+1)]


def row30():
    """30 deg row from the same first hole: farthest-apart spots that keep WOOD to every grid hole"""
    u = np.array([math.cos(math.radians(30)), .5]); out = [(0.0, G)]; last = 0.0
    for t in np.arange(20, 140, .1):
        q = np.array([0, G])+u*t
        if q[0] <= X1-E and min(math.dist(q, h) for h in GRID_H) >= D5+WOOD and t-last >= 20: out.append((round(float(q[0]), 2), round(float(q[1]), 2))); last = t
    return out


ROW30 = row30(); HOLES = GRID_H+ROW30[1:]
ETCH30 = [(-E+2, G-(E-2)*math.tan(math.radians(30))), (X1-2, G+(X1-2)*math.tan(math.radians(30)))]   # through the whole 30 deg row
SIXTY = "--f158" not in sys.argv
TOP = ROW45[-1]
def on60(t): return (round(TOP[0]-t/2, 2), round(TOP[1]-t*math.sqrt(3)/2, 2))      # t down the 60 deg line from the shared top hole
ROW60 = [TOP, on60(21.0), on60(40/math.sin(math.radians(60)))]
if SIXTY: HOLES = [h for h in HOLES if h != (40.0, 40.0)]+ROW60[1:]
ETCHES = [ETCH30]+([[on60(-8/math.sin(math.radians(60))), on60(56.0)]] if SIXTY else [])
ETCH_POWER = 0.6 if SIXTY else 1.0
def part(): return OUT.difference(unary_union([Point(h).buffer(D5/2, 64) for h in HOLES]))


def checks():
    o = []; g = part(); b = g.bounds
    o.append((g.is_valid and g.geom_type == "Polygon", f"plate {b[2]-b[0]:.0f} x {b[3]-b[1]:.0f}, {len(HOLES)} x M5.0: {N+1} along the bar, {len(ROW45)} on the 45 deg row ({20*math.sqrt(2):.1f} apart)"))
    o.append((len(ROW30) >= 3, f"30 deg row: {ROW30}"))
    w = min(math.dist(a, c) for i, a in enumerate(HOLES) for c in HOLES[:i])-D5; e = min(OUT.exterior.distance(Point(h)) for h in HOLES)-D5/2
    o.append((w >= WOOD-.01 and e >= 7.4, f"least wood between holes {w:.2f}, hole to edge {e:.2f}"))
    for a in (45, 30):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); s = np.array([0, G]); rail = LineString([s-u*10, s+u*200]).buffer(10, cap_style=2)
        m = min(rail.distance(Point(G*i, 0)) for i in range(N+1)); o.append((m > 4.75, f"rail at {a} deg starting at the first hole (end 10 past it) clears the bar-bolt heads by {m-4.75:.2f}"))
    if SIXTY:
        u = np.array([.5, math.sqrt(3)/2]); rail = LineString([np.array(ROW60[-1])-u*10, np.array(TOP)+u*200]).buffer(10, cap_style=2)
        o.append((min(rail.distance(Point(G*i, 0)) for i in range(N+1)) > 4.75, f"60 deg row: {ROW60}, {math.dist(*ROW60[:2]):.0f} and {math.dist(*ROW60[1:]):.0f} apart; rail clears the bar-bolt heads by {min(rail.distance(Point(G*i, 0)) for i in range(N+1))-4.75:.1f}"))
        o.append((ROW60[-1][1]-4.75 >= 30, f"  its lowest bolt head sits {ROW60[-1][1]-4.75-30:.1f} above the bar's top edge (bar upright, bottom row in its lower slot)"))
    return o


def layout(pairs):
    """-> parts placed, open shared cuts, outer loop corner; rectangle W*pairs x (TALL+SHORT)"""
    H = TALL+SHORT; parts, opens = [], []
    for k in range(pairs):
        dx = k*W+E; A = translate(part(), dx, E); B = translate(rotate(part(), 180, origin=(0, 0)), (k+1)*W-E, H-E); parts += [A, B]
        opens.append([(k*W, SHORT), ((k+1)*W, TALL)])                                                        # the shared 45 deg cut
        c = ZT-SL; opens += [[(dx+c, ZT+E), ((k+1)*W, ZT+E)], [(k*W, H-ZT-E), ((k+1)*W-E-c, H-ZT-E)]]           # two tip clips
        if k: opens.append([(k*W, 0), (k*W, H)])
    return parts, opens, H


def etches(pairs):
    H = TALL+SHORT; return [g for L in map(LineString, ETCHES) for k in range(pairs) for g in (translate(L, k*W+E, E), translate(rotate(L, 180, origin=(0, 0)), (k+1)*W-E, H-E))]


def write(pairs):
    from laser_parts import gcode
    import ala_carte
    _, kerf, _ = gcode.fit("ply3"); job = gcode.job("ply3"); parts, opens, H = layout(pairs); s = kerf/2
    PL = gcode.Polyline; sh = lambda pts: [(x+s, y+s) for x, y in pts]
    holes = gcode.order([PL(sh(i.buffer(0).coords if False else Polygon(i).buffer(-s).exterior.coords), True) for g in parts for i in g.interiors])
    cuts = holes+[PL(sh(o), False) for o in opens[::-1]]+[PL([(0, 0), (W*pairs+kerf, 0), (W*pairs+kerf, H+kerf), (0, H+kerf), (0, 0)], True)]
    ej = gcode.job("ply3", recipe="etch"); import quickplate as Q
    if ej.feed_mm_per_min > Q.MAX_FEED: ej = gcode.job("ply3", recipe="etch", feed_mm_per_min=Q.MAX_FEED, power_percent=round(ej.power_percent*Q.MAX_FEED/ej.feed_mm_per_min, 1))
    if ETCH_POWER != 1: ej = gcode.job("ply3", recipe="etch", feed_mm_per_min=ej.feed_mm_per_min, power_percent=round(ej.power_percent*ETCH_POWER, 1))
    n = 2*pairs; L = gcode.preamble(job, etch=ej, title=f"rail_joiner x{n}", notes=[f"{n} plates, shared cuts; kerf {kerf}; 30 deg etch lines, holes, then shared lines, then the outer rectangle"])
    et = etches(pairs)
    for i, g in enumerate(et, 1): L += gcode.etch(PL(sh(g.coords), False), ej, i, len(et))
    for i, c in enumerate(cuts, 1): L += gcode.cut(c, job, i, len(cuts))
    p = gcode.write(HERE.parent/"gcode"/f"{gcode.name(f'joiner{"3060" if SIXTY else "45"}_x{n}', W*pairs+kerf, H+kerf, 'ply3')}{gcode.EXT}", L)
    solo = n*OUT.length; sharedL = 2*(W*pairs+H)+sum(math.dist(*o) for o in opens)
    print(f"{p.name}: ~{ala_carte.cut_time(p):.1f} min; outline cutting {sharedL:.0f} mm against {solo:.0f} cut separately ({100*(1-sharedL/solo):.0f} % less)"); return p


def draw():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Polygon as MP, Circle
    from bucket_wheel import VIEWS
    fig, axs = plt.subplots(1, 3, figsize=(20, 7.6)); w_, d_ = "#e3c492", "#5c3b17"
    def pl(a, g, **k): a.fill(*g.exterior.xy, fc=w_, ec=d_, zorder=3, **k); [a.fill(*i.xy, fc="w", ec=d_, lw=.8, zorder=4) for i in g.interiors]
    a = axs[0]; pl(a, part()); a.set_title("The plate: 80 x 100, all holes M5.0", fontsize=14, loc="left")
    for r, c, s, at in ([(ROW60, "#2f855a", "60\u00b0 rail", (46, 97))] if SIXTY else [])+[(ROW45, "#c0392b", "45\u00b0 rail", (-8, 62)), (ROW30, "#1f77b4", "30\u00b0 rail", (73, 52))]:
        a.plot(*np.array([r[0], r[-1]]).T, color=c, lw=1.5, zorder=5); [a.add_patch(Circle(q, 3.6, fill=False, ec=c, lw=1.6, zorder=6)) for q in r]; a.text(*at, s, color=c, fontsize=13)
    [a.plot(*np.array(e).T, color="#222", lw=1.6, zorder=4.5) for e in ETCHES]; a.annotate("etched lines", ETCH30[1], (73, 68), fontsize=12, arrowprops=dict(arrowstyle="-"))
    a.text(30, -17, "this row into the 2040's side slot", ha="center", fontsize=12)
    a = axs[1]; a.add_patch(Rectangle((-60, -10), 190, 40, fc="#b9bec4", ec="k", lw=.8)); pl(a, part(), alpha=.85); u = np.array([.5, math.sqrt(3)/2]); n = np.array([-u[1], u[0]]); s0 = np.array(ROW60[-1])-u*10
    a.add_patch(MP([s0-n*10, s0+u*120-n*10, s0+u*120+n*10, s0+n*10], fc="#7f8b99", ec="k", lw=.8, alpha=.8, zorder=7)); [a.add_patch(Circle(q, 4.75, fc="#333", zorder=8)) for q in ROW60+[(G*i, 0) for i in range(N+1)]]
    a.text(-55, 6, "2040 top\nbar (behind)", fontsize=11, zorder=9); a.text(*(s0+u*85+n*14), "2020 rail (in front)", fontsize=11, ha="right"); a.set_title("Rail at 60\u00b0: same top bolt as 45\u00b0", fontsize=14, loc="left"); a.set_ylim(-20, 150)
    a = axs[2]; parts, opens, H = layout(2); [pl(a, g) for g in parts]
    for g in etches(2): a.plot(*np.array(g.coords).T, color="#222", lw=1, zorder=5)
    for o in opens: a.plot(*np.array(o).T, color="#c0392b", lw=2, zorder=6)
    a.set_title(f"Four from one {2*W:.0f} x {H:.0f} rectangle (red = shared or tip cuts)", fontsize=14, loc="left")
    for a in axs: a.set_aspect("equal"); a.axis("off")
    fig.tight_layout(); fig.savefig(VIEWS/"rail_joiner.png", dpi=90)


if __name__ == "__main__":
    bad = False
    for ok, t in checks(): print("OK  " if ok else "BAD ", t); bad |= not ok
    p4, op, H = layout(2); u_ = unary_union(p4)
    print(f"  pair overlap {max(p4[i].intersection(p4[j]).area for i in range(4) for j in range(i)):.4f} mm2; four fill {100*sum(Polygon(p.exterior).area for p in p4)/(2*W*H):.1f} % of {2*W:.0f} x {H:.1f}")
    for k in (0, 1, 2):                              # lean from centres 2*(10+2T+10) apart to 100, rail 400 along 45 deg
        h = (400+14-28.28*k)*math.sin(math.radians(45)); lean = math.atan((50-20-2*T)/h); free = 20+20*k-4.75-4.75
        print(f"  rail from hole {k+1}: lean {math.degrees(lean):.1f} deg over ~{free:.0f} mm of free ply -> surface strain ~{100*T/2*lean/free:.2f} % if the two layers can slide, {100*T*lean/free:.2f} % if they can't")
    draw()
    if bad: sys.exit(1)
    if "--gcode" in sys.argv: write(2)
