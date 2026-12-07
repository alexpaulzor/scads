#!/usr/bin/env python3
"""Rib jig for the wire spiral, UPSIDE DOWN (a hat: centre high, outer laps low), so the spiral's support side faces up
for soldering. A vertical CENTRE POST: two 50 mm pieces of 2020 stacked on an M5 threaded rod (through their centre bores),
the upper one turned 45 deg. Each piece has 4 ply3 RIBS, one bolted flat to each face (2 x M5 into its slot) and running
out along that face: 8 ribs, 45 deg apart. A rib is a strip RIB_W wide (square to the slope) down the hat, its outer end
standing on the table, its top edge notched where every lap crosses it; the 4 lower ribs reach down to their beam
piece with a tab (the bolt offset). Each rib clears the OTHER beam piece's corners with a cut-out. The rib plane is
offset E = 10 + T/2 from the post's axis line, so each lap's crossing is solved for and each notch is as wide as the
wire's oblique crossing needs. No centre ring on the jig: leave a tail at the start and form the centre by hand after.
ARC COMB: one ply3 strip bolted flat to a loose 2020's side face, notches LAP_SLOPE apart.
    python3 marbles/clock/spiral_rib_jig.py      # views/spiral_rib_jig*.png, spiral_rib_jig.scad, part files, a trial nest
"""
import math
import sys
from pathlib import Path

from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401
import quickplate  # noqa: E402

T = 2.63                         # ply3
WIRE = 2.05                      # Hillman 14 ga galvanised steel (steel wire gauge 14 = 2.03)
P = 12.6 + WIRE + 0.25           # lap pitch in plan
DOWN = math.sqrt(18.0 ** 2 - P ** 2)
LAP_SLOPE = math.hypot(P, DOWN)
SLOPE = math.atan2(DOWN, P)
RING_ID = 20.0
R_RING = RING_ID / 2 + WIRE / 2
R_OUT = 143.3
NSP = 8
BEAM = 20.0                      # 2020 post pieces, standing; z 0 = the table
SEG = 50.0                       # each post piece's height (lower: z 0-50, its 4 ribs k even; upper: 50-100, k odd)
E = BEAM / 2 + T / 2             # rib plane offset from the post's axis line (bolted flat to a face)
TURNS = (R_OUT - R_RING) / P
Z_TOP = 2 * SEG                  # the spiral's (notional) centre at the post's top; the centre itself is formed by hand
Z_LOW = Z_TOP - DOWN * TURNS     # the outer lap
RIB_W = 40.0                     # square to the slope (40: the 8 ribs + comb fit one 300 x 290 sheet)
CLEAR = BEAM / 2 * math.sqrt(2) - (E - T / 2) + 0.5
FILL_S = 40.0                    # lower ribs: solid under the strip out to this far from the axis (joins the bolt tab)
LOW_HOLES = (SEG - 20.0, SEG - 6.0)   # lower ribs' 2 M5, near the top of the lower piece (z 30, 44)
TAB_BOTTOM = LOW_HOLES[0] - 6.0
INNER_CUT_LOW = 17.0             # lower ribs, above their piece: clears the UPPER ribs' M5 heads (socket + washer reach s 16.0)
INNER_CUT = 9.0                  # s below which a rib is cut away over the OTHER piece's height (clears CLEAR and the neighbours)   # the other (45 deg) piece's corner reaches this far along a rib's face
ABOVE = 1.5                      # rib top edge above the wire's top
M5 = 5.3
SPOKE_Z = (10.0, 10.0 + T)       # slot centre of a 2020 spoke lying flat: on the table (10) or on the escape-wheel ring (12.63)
FOOT_MIN_GAP = 25.0              # the two spoke bolts on a rib at least this far apart
FOOT_WOOD = 3.0                  # wood kept round a foot slot
COMB_L, COMB_W, COMB_NOTCH_D, NOTCH_W = 110.0, 30.0, 4.0, WIRE + 0.25


def crossings(k):
    """(s along rib k's face, z, crossing angle) where each lap crosses rib k. Rib k runs out along direction 45k deg,
    its plane offset E to the RIGHT of that line (it lies on the face of the post piece it is bolted to)."""
    phi = 2 * math.pi * k / NSP
    out, n = [], 0
    while n < 40:
        s, ok = R_OUT, True
        for _ in range(60):
            th = phi - math.atan2(E, s) + 2 * math.pi * n
            if th < 0:
                ok = False; break
            r = R_RING + P * th / (2 * math.pi)
            if r <= E + 0.5:
                ok = False; break
            s = math.sqrt(r * r - E * E)
        if ok:
            if r > R_OUT + 1e-6:
                return out
            out.append((s, Z_TOP - DOWN * th / (2 * math.pi), math.atan2(E, s)))
        n += 1
    return out


def rib(k):
    """rib k in its own plane: s along the face (0 = the post's axis line, the face spans s -10 .. 10), z up"""
    cr = crossings(k)
    s0, s1 = -BEAM / 2 + 0.5, cr[-1][0] + 8.0
    top = lambda s: Z_TOP - DOWN * ((math.hypot(max(s, 0.0), E) - R_RING) / P) + WIRE / 2 + ABOVE
    pts_top = [(s, top(s)) for s in [s0 + (s1 - s0) * i / 60 for i in range(61)]]
    dz = RIB_W / math.cos(SLOPE)
    pts_bot = [(s, max(0.0, z - dz)) for s, z in reversed(pts_top)]
    g = Polygon(pts_top + pts_bot).buffer(0)
    lower = k % 2 == 0                                   # bolted to the lower piece (z 0-50)
    zb0, zb1 = (0.0, SEG) if lower else (SEG, 2 * SEG)
    # the bolt tab over its own piece's face; the lower ribs bolt near the TOP of the lower piece (holes at LOW_HOLES),
    # so their tab only reaches down to TAB_BOTTOM, joined to the strip by solid wood out to FILL_S (full tab height)
    tab_z0 = TAB_BOTTOM if lower else zb0 + 3
    g = unary_union([g, box(s0, tab_z0, BEAM / 2, zb1 - 3)])
    if lower:
        g = unary_union([g, Polygon(pts_top + [(s1, -10.0), (s0, -10.0)]).intersection(box(s0, tab_z0, FILL_S, 500))])
    # near the post, a rib keeps its inner end only over its own piece: the neighbouring ribs (45 deg away, on the other
    # piece) cross its plane at s = +-0.414 E, and the other piece's corners reach CLEAR along its face
    g = g.difference(box(-50, SEG - 2, INNER_CUT_LOW, 400) if lower else box(-50, -1, INNER_CUT, SEG + 2))
    notches = []
    for s, z, a in cr:
        w = WIRE / math.cos(a) + T * math.tan(a) + 0.25
        notches.append(unary_union([Point(s, z).buffer(w / 2, 24), box(s - w / 2, z, s + w / 2, z + 40)]))
    g = g.difference(unary_union(notches))
    holes = [Point(0.0, z).buffer(M5 / 2, 32) for z in (LOW_HOLES if lower else (zb0 + 13, zb1 - 13))]   # M5 into the face's slot
    g = g.difference(unary_union(holes))
    g = max(getattr(g, "geoms", [g]), key=lambda q: q.area)
    # FEET: 2 vertical M5 slots near the outer end, bolting the rib flat to the side of a 2020 spoke lying on the table
    # (the spoke on rib k's line, so its side face is the rib's plane, like the post's face). The slots cover the
    # spoke's slot height whether it lies on the table or on the escape-wheel ring.
    slot = lambda c: LineString([(c, SPOKE_Z[0]), (c, SPOKE_Z[1])]).buffer(M5 / 2, 32)
    feet, c = [], g.bounds[2] - 4.0
    while c > 40.0 and len(feet) < 2:
        if g.contains(slot(c).buffer(FOOT_WOOD)) and (not feet or feet[0] - c >= FOOT_MIN_GAP):
            feet.append(c)
        c -= 0.25
    g = g.difference(unary_union([slot(c) for c in feet]))
    return g, cr, len(holes), feet


def comb():
    n = int((COMB_L - 10) / LAP_SLOPE) + 1
    x0 = (COMB_L - (n - 1) * LAP_SLOPE) / 2
    g = box(0, 0, COMB_L, COMB_W)
    notches = [unary_union([Point(x0 + i * LAP_SLOPE, COMB_W - COMB_NOTCH_D + NOTCH_W / 2).buffer(NOTCH_W / 2, 24),
                            box(x0 + i * LAP_SLOPE - NOTCH_W / 2, COMB_W - COMB_NOTCH_D + NOTCH_W / 2, x0 + i * LAP_SLOPE + NOTCH_W / 2, COMB_W + 1)])
               for i in range(n)]
    holes = [Point(x, 10.0).buffer(M5 / 2, 32) for x in (COMB_L * 0.25, COMB_L * 0.75)]
    return g.difference(unary_union(notches + holes)), n


if __name__ == "__main__":
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    print(f"wire {WIRE}; laps {P:.2f} apart in plan, {DOWN:.2f} per lap, {LAP_SLOPE:.2f} along the slope, "
          f"cone {math.degrees(SLOPE):.1f} deg; spiral centre at z {Z_TOP:.1f} (formed by hand), outer lap at z {Z_LOW:.1f}; rib plane {E:.3f} off "
          f"the spoke centre line")
    parts = {}
    fig = plt.figure(figsize=(17, 10.5))
    for k in range(NSP):
        g, cr, nh, _ = rib(k); parts[f"rib{k}"] = g
        ax = fig.add_axes([0.03 + 0.24 * (k % 4), 0.55 - 0.27 * (k // 4), 0.22, 0.24])
        ax.fill(*g.exterior.xy, fc="burlywood", ec="k", lw=.6)
        for r in g.interiors:
            ax.fill(*r.xy, fc="w", ec="k", lw=.6)
        for s, z, a in cr:
            ax.add_patch(plt.Circle((s, z), WIRE / 2, fc="0.3"))
        zb0 = 0.0 if k % 2 == 0 else SEG
        ax.add_patch(plt.Rectangle((-BEAM / 2, zb0), BEAM, SEG, fc="0.6", alpha=.3, ec="0.4", ls="--"))
        ax.set_aspect("equal"); ax.set_xlim(-14, 162); ax.set_ylim(-4, Z_TOP + 8); ax.tick_params(labelsize=6)
        ax.set_title(f"rib {k} ({45 * k} deg, {'lower' if k % 2 == 0 else 'upper'} piece): {len(cr)} notches, {nh} M5", fontsize=8)
    c, ncomb = comb(); parts["comb"] = c
    ax = fig.add_axes([0.03, 0.04, 0.6, 0.18])
    ax.fill(*c.exterior.xy, fc="burlywood", ec="k")
    for r in c.interiors:
        ax.fill(*r.xy, fc="w", ec="k")
    ax.add_patch(plt.Rectangle((0, 0), COMB_L, BEAM, fc="0.6", alpha=.25, ec="0.4", ls="--"))
    ax.set_aspect("equal"); ax.set_xlim(-3, COMB_L + 3); ax.set_ylim(-3, COMB_W + 4)
    ax.set_title(f"arc comb (make 1, bolted to a loose 2020): {ncomb} notches {LAP_SLOPE:.2f} apart, symmetric; 2 x M5", fontsize=8)
    fig.suptitle(f"UPSIDE-DOWN rib jig on a centre post (2 x 50 mm 2020, 45 deg apart, M5 rod): 8 ribs {RIB_W:g} wide bolted to the faces "
                 f"(post face dashed); spiral centre at z {Z_TOP:.1f} (formed by hand), outer lap z {Z_LOW:.1f}; wire {WIRE}", fontsize=10)
    fig.savefig(HERE.parent / "views" / "spiral_rib_jig.png", dpi=75)
    for name, g in parts.items():
        quickplate.save_part(HERE.parent / "parts" / "spiral_rib_jig" / f"{name}.json", g, name=name)
    # 3D (OpenSCAD): the post, the ribs on its faces, the inverted spiral
    poly = lambda g: "polygon(" + str([[round(x, 3), round(y, 3)] for x, y in list(g.exterior.coords)[:-1]]) + ");"
    scad = ["// generated by spiral_rib_jig.py (upside-down rib jig)", "$fn = 20;"]
    for piece, z0 in ((0, 0.0), (1, SEG)):
        scad.append(f'color("silver") translate([0, 0, {z0}]) rotate([0, 0, {45 * piece}]) translate([{-BEAM / 2}, {-BEAM / 2}, 0]) cube([{BEAM}, {BEAM}, {SEG}]);')
    scad.append(f'color("dimgray") cylinder(d = 5, h = {2 * SEG + 4});')
    for k in range(NSP):
        g = parts[f"rib{k}"]
        holes = "".join("polygon(" + str([[round(x, 3), round(y, 3)] for x, y in list(r.coords)[:-1]]) + ");" for r in g.interiors)
        # rib plane: through E to the right of direction 45k: local x = s along the direction, z up, thickness outward
        scad.append(f'color("burlywood") rotate([0, 0, {45 * k}]) translate([0, {-E + T / 2}, 0]) rotate([90, 0, 0]) linear_extrude({T}) '
                    f'difference() {{ {poly(g)} {holes} }}')
    sp = [[round((R_RING + P * t) * math.cos(2 * math.pi * t), 2), round((R_RING + P * t) * math.sin(2 * math.pi * t), 2), round(Z_TOP - DOWN * t, 2)]
          for t in [i / 64 for i in range(int(TURNS * 64) + 1)]]
    scad.append(f"sp = {sp};")
    scad.append('color("dimgray") for (i = [0:len(sp) - 2]) hull() { translate(sp[i]) sphere(d = %g); translate(sp[i + 1]) sphere(d = %g); }' % (WIRE, WIRE))
    (HERE / "spiral_rib_jig.scad").write_text("\n".join(scad) + "\n")
    print("views/spiral_rib_jig.png, spiral_rib_jig.scad")
    for k in range(NSP):
        g, cr, nh, feet = rib(k)
        b = g.bounds
        print(f"  rib {k}: {len(cr)} notches (widest {max(WIRE / math.cos(a) + T * math.tan(a) + 0.25 for _, _, a in cr):.2f}), "
              f"{nh} M5, {b[2] - b[0]:.0f} x {b[3] - b[1]:.0f}; spoke slots at {[round(f, 1) for f in feet]} from the post axis "
              f"({[round(f - b[0], 1) for f in feet]} from the rib's inner end), z {SPOKE_Z[0]:g}-{SPOKE_Z[1]:.2f}")
