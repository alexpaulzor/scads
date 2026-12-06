#!/usr/bin/env python3
"""Rib jig for the wire spiral (drawings + part files; G-code via quickplate when wanted).
The spiral is wound straight into its cone: 8 ply3 RIBS stand in the 8 spoke planes (one layer each), their top edges at
the cone slope with a U-NOTCH at every lap (rib k's notches 1/8 lap on from rib k-1's); a HUB disc and an outer RING,
both slotted, hold the ribs' bottom tabs 45 deg apart. Lay the wire into the notches from the centre ring out, solder the
ladder supports under the spiral between the ribs, lift it off.
ARC COMB: a ply3 strip bolted flat to a 2020's side face (2 x M5 into the slot), notches along its top edge LAP_SLOPE
apart (lap to lap along the cone); one on each face of a loose 2020 laid across the laps between two ribs.
    python3 marbles/clock/spiral_rib_jig.py      # views/spiral_rib_jig.png + views/spiral_rib_jig_3d.png + part files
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
WIRE = 2.05                      # ASSUMED (measure: 14 ga steel wire gauge = 2.03, AWG 14 = 1.63)
P = 12.6 + WIRE + 0.25           # lap pitch in plan (as the spacer jig)
DOWN = math.sqrt(18.0 ** 2 - P ** 2)  # drop per lap (the 18 c-c stair / lap to lap along the slope)
LAP_SLOPE = math.hypot(P, DOWN)
RING_ID = 20.0
R_RING = RING_ID / 2 + WIRE / 2
R_OUT = 143.3                    # outermost lap
NSP = 8
NOTCH_W = WIRE + 0.25
ABOVE = 1.5                      # rib top edge this far above the wire's top
Z_BASE = -16.0                   # ribs' bottom edge (below the centre ring at z 0)
R_IN, R_END = 5.0, R_OUT + 8.0   # rib inner / outer ends
TAB = ((18.0, 34.0), (112.0, 128.0))   # bottom tabs (r ranges): hub, ring
HUB_R, RING_R = (8.0, 42.0), (104.0, 136.0)
SLOT_FIT = 0.15
COMB_L, COMB_W, COMB_NOTCH_D = 170.0, 30.0, 4.0


def laps(k):
    """(r, z) of every wire on rib k: the centre ring (r R_RING, z 0) and the spiral's laps"""
    f = k / NSP
    pts = [(R_RING, 0.0)] if k else []
    n = 0
    while R_RING + P * (f + n) <= R_OUT + 1e-6:
        pts.append((R_RING + P * (f + n), DOWN * (f + n))); n += 1
    return pts


def top_z(r):
    return DOWN * (r - R_RING) / P + WIRE / 2 + ABOVE


def rib(k):
    """rib k in its own (r, z) plane"""
    top = [(r, top_z(r)) for r in (R_IN, R_END)]
    # the centre ring sits at z 0 inside the spiral's start: keep the top at least that high there
    outline = Polygon([(R_IN, Z_BASE), (R_END, Z_BASE), top[1], (R_RING + P, max(top_z(R_RING + P), WIRE / 2 + ABOVE)),
                       (R_IN, WIRE / 2 + ABOVE)])
    tabs = unary_union([box(a, Z_BASE - T, b, Z_BASE + 0.01) for a, b in TAB])
    g = unary_union([outline, tabs])
    notches = []
    for r, z in laps(k):
        notches.append(unary_union([Point(r, z).buffer(NOTCH_W / 2, 24), box(r - NOTCH_W / 2, z, r + NOTCH_W / 2, z + 40)]))
    return g.difference(unary_union(notches))


def slotted(r0, r1):
    disc = Point(0, 0).buffer(r1, 256).difference(Point(0, 0).buffer(r0, 256)) if r0 > 0 else Point(0, 0).buffer(r1, 256)
    slots = []
    for k in range(NSP):
        for a, b in TAB:
            if r0 - 1 <= a and b <= r1 + 1:
                s = box(a - SLOT_FIT, -(T + SLOT_FIT) / 2, b + SLOT_FIT, (T + SLOT_FIT) / 2)
                slots.append(affinity.rotate(s, 45 * k, origin=(0, 0)))
    return disc.difference(unary_union(slots))


def comb():
    n = int((COMB_L - 10) / LAP_SLOPE) + 1
    x0 = (COMB_L - (n - 1) * LAP_SLOPE) / 2                      # symmetric: the same part on both faces of the 2020
    g = box(0, 0, COMB_L, COMB_W)
    notches = [unary_union([Point(x0 + i * LAP_SLOPE, COMB_W - COMB_NOTCH_D + NOTCH_W / 2).buffer(NOTCH_W / 2, 24),
                            box(x0 + i * LAP_SLOPE - NOTCH_W / 2, COMB_W - COMB_NOTCH_D + NOTCH_W / 2, x0 + i * LAP_SLOPE + NOTCH_W / 2, COMB_W + 1)])
               for i in range(n)]
    holes = [Point(x, 10.0).buffer(2.65, 32) for x in (COMB_L * 0.25, COMB_L * 0.75)]   # M5 into the 2020's slot (10 up)
    return g.difference(unary_union(notches + holes)), n, x0


if __name__ == "__main__":
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    print(f"wire {WIRE} (assumed); lap pitch {P:.2f} in plan, {DOWN:.2f} down, {LAP_SLOPE:.2f} along the slope; "
          f"cone {math.degrees(math.atan2(DOWN, P)):.1f} deg")
    parts = {}
    fig = plt.figure(figsize=(17, 11))
    for k in range(NSP):
        ax = fig.add_axes([0.03 + 0.24 * (k % 4), 0.55 - 0.27 * (k // 4), 0.22, 0.24])
        g = rib(k); parts[f"rib{k}"] = g
        ax.fill(*g.exterior.xy, fc="burlywood", ec="k", lw=.6)
        for r, z in laps(k):
            ax.add_patch(plt.Circle((r, z), WIRE / 2, fc="0.3"))
        ax.set_aspect("equal"); ax.set_xlim(0, R_END + 4); ax.set_ylim(Z_BASE - 6, top_z(R_END) + 6)
        ax.set_title(f"rib {k} ({45 * k} deg): {len(laps(k))} notches, first at r {laps(k)[0][0]:.2f}", fontsize=8)
        ax.tick_params(labelsize=6)
    hub, ring = slotted(0, HUB_R[1]), slotted(*RING_R)
    hub = hub.difference(Point(0, 0).buffer(4.0, 32))
    parts["hub"], parts["ring"] = hub, ring
    ax = fig.add_axes([0.03, 0.02, 0.26, 0.26])
    for g, col in ((ring, "burlywood"), (hub, "tan")):
        ax.fill(*g.exterior.xy, fc=col, ec="k", lw=.6)
        for r in g.interiors:
            ax.fill(*r.xy, fc="w", ec="k", lw=.6)
    ax.set_aspect("equal"); ax.set_title(f"hub (r {HUB_R[1]:g}) + outer ring (r {RING_R[0]:g}-{RING_R[1]:g}): slots for the rib tabs",
                                         fontsize=8); ax.tick_params(labelsize=6)
    c, ncomb, x0 = comb(); parts["comb"] = c
    ax = fig.add_axes([0.33, 0.06, 0.64, 0.16])
    ax.fill(*c.exterior.xy, fc="burlywood", ec="k")
    for r in c.interiors:
        ax.fill(*r.xy, fc="w", ec="k")
    ax.add_patch(plt.Rectangle((0, 0), COMB_L, 20, fc="0.6", alpha=.25, ec="0.4", ls="--"))
    ax.text(3, 2, "2020 face behind (dashed)", fontsize=7, color="0.3")
    ax.set_aspect("equal"); ax.set_xlim(-3, COMB_L + 3); ax.set_ylim(-3, COMB_W + 4)
    ax.set_title(f"arc comb (make 2, one each side of a loose 2020): {ncomb} notches {LAP_SLOPE:.2f} apart (lap to lap along the "
                 f"slope), symmetric; 2 x M5 into the slot", fontsize=8)
    fig.suptitle(f"Spiral rib jig: 8 ribs (ply3, one layer), notches at every lap ({P:.2f} apart, {DOWN:.2f} down; each rib 1/8 lap on), "
                 f"hub + ring, arc comb.  Wire {WIRE} ASSUMED", fontsize=11)
    out = HERE.parent / "views" / "spiral_rib_jig.png"
    fig.savefig(out, dpi=75)
    for name, g in parts.items():
        quickplate.save_part(HERE.parent / "parts" / "spiral_rib_jig" / f"{name}.json", g, name=name)
    # 3D assembly (OpenSCAD)
    scad = ["// generated by spiral_rib_jig.py", "$fn = 24;"]
    def poly(g):
        return "polygon(" + str([[round(x, 3), round(y, 3)] for x, y in list(g.exterior.coords)[:-1]]) + ");"
    for k in range(NSP):
        scad.append(f'color("burlywood") rotate([0, 0, {45 * k}]) rotate([90, 0, 0]) translate([0, 0, {-T / 2}]) linear_extrude({T}) {poly(parts[f"rib{k}"])}')
    for name, z in (("hub", Z_BASE - T), ("ring", Z_BASE - T)):
        g = parts[name]
        holes = "".join(f"polygon({[[round(x, 3), round(y, 3)] for x, y in list(r.coords)[:-1]]});" for r in g.interiors)
        scad.append(f'color("tan") translate([0, 0, {z}]) linear_extrude({T}) difference() {{ {poly(g)} {holes} }}')
    turns = (R_OUT - R_RING) / P
    sp = [[round((R_RING + P * t) * math.cos(2 * math.pi * t), 2), round((R_RING + P * t) * math.sin(2 * math.pi * t), 2), round(DOWN * t, 2)]
          for t in [i / 64 for i in range(int(turns * 64) + 1)]]
    scad.append(f"sp = {sp};")
    scad.append('color("silver") for (i = [0:len(sp) - 2]) hull() { translate(sp[i]) sphere(d = %g); translate(sp[i + 1]) sphere(d = %g); }' % (WIRE, WIRE))
    scad.append('color("silver") rotate_extrude($fn = 48) translate([%g, 0]) circle(d = %g);' % (R_RING, WIRE))
    (HERE / "spiral_rib_jig.scad").write_text("\n".join(scad) + "\n")
    print(out.name, "spiral_rib_jig.scad")
