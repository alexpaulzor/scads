#!/usr/bin/env python3
"""Fan side plates: 2040 bar to a 2020 rail at any common angle (Alex 2027-01-01, after f158). ply3, M5.0, 20 mm grid.
  Q90   80 x 100, rails 0..90 deg from a corner hole (30, 45, 60, 90)
  H180 100 x 100, rails 0..180 deg from a centre hole (30, 45, 60, 90, 120, 135, 150): symmetric, never needs flipping
Plain rectangles: an arc only removes wood (weaker, and the scraps are waste); these tile with shared cuts and no waste.
x along the bar, z up; bottom row z 0 -> bar slot; every rail row starts at the pivot hole (0, 20). 2 layers per joint.
    python3 marbles/clock/fan_joiner.py [--gcode]"""
import math, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Point, LineString, box
from shapely.affinity import translate
from shapely.ops import unary_union
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
G, E, D5, WOOD, PIV = 20.0, 10.0, 5.0, 4.0, (0.0, 20.0)
KEEP = 14.0                                          # etch starts this far from the pivot: lines never meet there
ETCH_POWER = 0.6                                     # of the normal etch recipe: a trace, not a groove
VAR = {"Q90": dict(cols=range(0, 4), ang=(30, 45, 60)), "H180": dict(cols=range(-2, 3), ang=(30, 45, 60, 120, 135, 150))}
ROWS = range(0, 5)


def bounds(v): c = VAR[v]["cols"]; return c[0]*G-E, -E, c[-1]*G+E, ROWS[-1]*G+E
def grid(v): return [(G*i, G*j) for i in VAR[v]["cols"] for j in ROWS]


def row(v, a):
    """holes on the ray at a deg: the grid's own at 45, 90, 135; otherwise as many as fit, outermost first"""
    u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); x0, z0, x1, z1 = bounds(v); g = grid(v)
    if a % 45 == 0: return sorted([h for h in g if abs(u[0]*(h[1]-PIV[1])-u[1]*(h[0]-PIV[0])) < 1e-6 and u@np.subtract(h, PIV) > -1e-6], key=lambda h: math.dist(h, PIV))
    if a > 90: return [(-x, z) for x, z in row(v, 180-a)]
    ok = [t for t in np.arange(15, 120, .1) if (q := np.add(PIV, u*t))[0] <= x1-7.5 and q[1] <= z1-7.5 and min(math.dist(q, h) for h in g) >= D5+WOOD]
    out = []
    while ok: t = ok[-1]; out.append(t); ok = [s for s in ok if s <= t-18]
    return [PIV]+[tuple(float(round(c, 2)) for c in np.add(PIV, u*t)) for t in out[::-1]]


def holes(v):
    o = grid(v)
    for a in VAR[v]["ang"]: o += [h for h in row(v, a)[1:] if min(math.dist(h, k) for k in o) > 1]
    return o


def outline(v): return box(*bounds(v))
def part(v): return outline(v).difference(unary_union([Point(h).buffer(D5/2, 64) for h in holes(v)]))


def etch(v):
    out = []
    for a in VAR[v]["ang"]:
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); g = LineString([np.add(PIV, u*KEEP), np.add(PIV, u*300)]).intersection(outline(v).buffer(-2)); out.append(g)
    return out


def checks(v):
    o = []; g = part(v); b = g.bounds; h = holes(v)
    o.append((g.is_valid and g.geom_type == "Polygon", f"{v}: {b[2]-b[0]:.0f} x {b[3]-b[1]:.0f}, {len(h)} x M5.0, {len(VAR[v]['cols'])} along the bar"))
    w = min(math.dist(a, c) for i, a in enumerate(h) for c in h[:i])-D5; e = min(outline(v).exterior.distance(Point(q)) for q in h)-D5/2
    o.append((w >= WOOD-.02 and e >= 4.99, f"  least wood between holes {w:.2f}, hole to edge {e:.2f}"))
    for a in VAR[v]["ang"]+(90,):
        r = row(v, a); u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); s = np.array(PIV); rail = LineString([s-u*10, s+u*200]).buffer(10, cap_style=2)
        m = min(rail.distance(Point(G*i, 0)) for i in VAR[v]["cols"])-4.75
        o.append((len(r) >= 3 and m > 0, f"  {a:3d} deg: {len(r)} holes at {', '.join(f'{math.dist(q, PIV):.0f}' for q in r)} from the pivot; rail clears the bar-bolt heads by {m:.1f}"))
    return o


def write(v, nx=2, nz=2):
    from laser_parts import gcode
    import ala_carte, quickplate as Q
    _, kerf, _ = gcode.fit("ply3"); job = gcode.job("ply3"); s = kerf/2; x0, z0, x1, z1 = bounds(v); w, h = x1-x0, z1-z0; PL = gcode.Polyline
    ej = gcode.job("ply3", recipe="etch"); f = min(ej.feed_mm_per_min, Q.MAX_FEED); pw = round(ej.power_percent*f/ej.feed_mm_per_min*ETCH_POWER, 1); ej = gcode.job("ply3", recipe="etch", feed_mm_per_min=f, power_percent=pw)
    at = [(i*w-x0+s, j*h-z0+s) for j in range(nz) for i in range(nx)]; W, H = nx*w, nz*h
    L = gcode.preamble(job, etch=ej, title=f"fan_joiner {v} x{nx*nz}", notes=[f"{nx*nz} plates, shared cuts; kerf {kerf}; light angle lines, holes, shared lines, outer rectangle"])
    et = [PL(list(translate(g, *d).coords), False) for d in at for g in etch(v)]
    hs = gcode.order([PL(list(Point(q[0]+d[0], q[1]+d[1]).buffer(D5/2-s, 16).exterior.coords), True) for d in at for q in holes(v)])
    cuts = hs+[PL([(i*w+s, 0), (i*w+s, H+kerf)], False) for i in range(1, nx)]+[PL([(0, j*h+s), (W+kerf, j*h+s)], False) for j in range(1, nz)]+[PL([(0, 0), (W+kerf, 0), (W+kerf, H+kerf), (0, H+kerf), (0, 0)], True)]
    for i, e in enumerate(et, 1): L += gcode.etch(e, ej, i, len(et))
    for i, c in enumerate(cuts, 1): L += gcode.cut(c, job, i, len(cuts))
    p = gcode.write(HERE.parent/"gcode"/f"{gcode.name(f'fan{v}_x{nx*nz}', W+kerf, H+kerf, 'ply3')}{gcode.EXT}", L)
    print(f"{p.name}: ~{ala_carte.cut_time(p):.1f} min; etch {pw} % at F{f}"); return p


def draw():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle, Polygon as MP
    from bucket_wheel import VIEWS
    fig, axs = plt.subplots(1, 3, figsize=(19, 7)); col = {30: "#1f77b4", 45: "#c0392b", 60: "#2f855a", 90: "#6b46c1"}
    def pl(a, v):
        g = part(v); a.fill(*g.exterior.xy, fc="#e3c492", ec="#5c3b17", zorder=2); [a.fill(*i.xy, fc="w", ec="#5c3b17", lw=.8, zorder=4) for i in g.interiors]; [a.plot(*e.xy, color="#333", lw=1.3, zorder=3) for e in etch(v)]
    for a, v in zip(axs, VAR):
        pl(a, v); x0, z0, x1, z1 = bounds(v)
        for d in VAR[v]["ang"]+(90,):
            c = col[min(d, 180-d)]; [a.add_patch(Circle(q, 3.7, fill=False, ec=c, lw=1.8, zorder=6)) for q in row(v, d)[1:]]
            u = np.array([math.cos(math.radians(d)), math.sin(math.radians(d))]); t = min((x1+4-PIV[0])/u[0] if u[0] > 1e-6 else (x0-4)/u[0] if u[0] < -1e-6 else 1e9, (z1+4-PIV[1])/u[1]); a.text(*np.add(PIV, u*(t+3)), f"{d}\u00b0", color=c, fontsize=13, ha="center", va="center")
        a.add_patch(Circle(PIV, 4.2, fill=False, ec="k", lw=2, zorder=6)); a.set_title(f"{v}: {x1-x0:.0f} x {z1-z0:.0f}, {'0 to 90' if v == 'Q90' else '0 to 180'}\u00b0", fontsize=15, loc="left", pad=26); a.text((x0+x1)/2, z0-7, "bottom row into the 2040", ha="center", fontsize=11)
    a = axs[2]; a.add_patch(Rectangle((-90, -10), 180, 40, fc="#b9bec4", ec="k", lw=.8)); pl(a, "H180")
    for d, c in ((60, "#7f8b99"), (135, "#7f8b99")):
        u = np.array([math.cos(math.radians(d)), math.sin(math.radians(d))]); n = np.array([-u[1], u[0]]); r = row("H180", d)[1:]; s = np.array(r[0])-u*10
        if d == 60: a.add_patch(MP([s-n*10, s+u*95-n*10, s+u*95+n*10, s+n*10], fc=c, ec="k", lw=.8, alpha=.8, zorder=7)); [a.add_patch(Circle(q, 4.75, fc="#333", zorder=8)) for q in r]
    [a.add_patch(Circle((G*i, 0), 4.75, fc="#333", zorder=8)) for i in range(-2, 3)]; a.set_title("Example: a rail at 60\u00b0 on H180", fontsize=15, loc="left", pad=26); a.text(-87, 14, "2040\n(behind)", fontsize=10, va="center")
    for a in axs: a.set_aspect("equal"); a.axis("off")
    fig.tight_layout(); fig.savefig(VIEWS/"fan_joiner.png", dpi=90)


if __name__ == "__main__":
    bad = False
    for v in VAR:
        for ok, t in checks(v): print("OK  " if ok else "BAD ", t); bad |= not ok
    draw()
    if bad: sys.exit(1)
    if "--gcode" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate
        d = HERE.parent/"parts"/"rail_joiner"
        for v in VAR: quickplate.save_part(d/f"fan{v}.json", part(v), name=f"fan{v}", etch=etch(v), validate=False); write(v)
