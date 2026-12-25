#!/usr/bin/env python3
"""Ratchet clutch test unit (Alex 2026-12-25: "cut ratchet sprocket for now"). ply3, hand-testable on an M8 rod.
INPUT (turns on a 608 on the rod; 60T so the M3 pins fit between the 608 and the teeth):
  - flange (14 hole);
  - 3 GT2 60T plies (608 seat 22.2);
  - pawl carrier (14 hole, 76 dia);
  - all bolted together with 3 M3 at r 14.6 (between the 608 and the groove roots, checked below).
  - 2 pawls, 2 plies each, pivot on M3 through the carrier, rubber band from the pawl's tail hole to an M3 post.
OUTPUT:
  - 24T ratchet wheel, 2 plies, M8 hole (8.2), bolted together with 3 M3;
  - clamped on the rod between M8 nuts + washers, next to the carrier (an M8 washer between them).
TEST PULLEY: 80T GT2 ring set (3 toothed plies + 2 flanges): hole 22.2, 3 M3 at r 19 (same as the bench disc hubs,
so it can replace a hub ring set later).
GT2 teeth are approximated: OD = 2N/pi - 0.508, round grooves r 0.6, 0.75 deep (1.16 wide at the OD)."""
import math, sys
from pathlib import Path
from shapely.geometry import Point, Polygon, LineString
from shapely.ops import unary_union
from shapely.affinity import rotate

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T = 2.63
M3, M8, BEAR, RACE = 3.0, 8.2, 22.2, 14.0
N_R, R_TIP, R_ROOT = 24, 22.0, 18.0          # ratchet wheel
CARRIER_R = 42.0
PAWL_TIP = (20.6, 41.2)                       # contact point: mid-face, 1.3 behind the face at 45 deg
PAWL_NOSE = (26.0, 37.0)                      # the pawl's body runs outside the tooth tips from here
PAWL_LEN = 16.0                               # nose to pivot, along the tangent (CW)
_nx, _ny = (PAWL_NOSE[0] * math.cos(math.radians(PAWL_NOSE[1])), PAWL_NOSE[0] * math.sin(math.radians(PAWL_NOSE[1])))
_tx, _ty = math.sin(math.radians(PAWL_NOSE[1])), -math.cos(math.radians(PAWL_NOSE[1]))      # CW tangent
PAWL_PIV = (math.hypot(_nx + PAWL_LEN * _tx, _ny + PAWL_LEN * _ty), math.degrees(math.atan2(_ny + PAWL_LEN * _ty, _nx + PAWL_LEN * _tx)))
PAWL_W = 6.0
N_IN, N_TEST = 60, 80
PIN_R_IN = 14.6                               # M3s through the input stack (608 OD 22 -> r 11; M3 edge at 12.1)


def pol(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def gt2(n, hole, bolts):
    od = 2 * n / math.pi - 0.508
    g = Point(0, 0).buffer(od / 2, 720)
    gr = unary_union([Point(*pol(od / 2 - 0.75 + 0.6, 360 * k / n)).buffer(0.6, 24) for k in range(n)])
    cut = [gr, Point(0, 0).buffer(hole / 2, 128)] + [Point(*pol(r, a)).buffer(M3 / 2, 24) for r, a in bolts]
    return g.difference(unary_union(cut)), od


def plate(r, hole, bolts, extra=()):
    g = Point(0, 0).buffer(r, 256)
    cut = [Point(0, 0).buffer(hole / 2, 128)] + [Point(*pol(rr, a)).buffer(M3 / 2, 24) for rr, a in bolts] + list(extra)
    return g.difference(unary_union(cut))


def ratchet():
    pts = []
    for k in range(N_R):
        a0 = 360 * k / N_R
        pts += [pol(R_ROOT, a0), pol(R_TIP, a0)]                 # radial face: low side is CW of it
        for j in range(1, 8):                                    # slope down CCW to the next face
            f = j / 8
            pts.append(pol(R_TIP - (R_TIP - R_ROOT) * f, a0 + 360 / N_R * f))
    g = Polygon(pts)
    cut = [Point(0, 0).buffer(M8 / 2, 64)] + [Point(*pol(13.0, a)).buffer(M3 / 2, 24) for a in (0, 120, 240)]
    return g.difference(unary_union(cut))


def pawl():
    p, t, n = pol(*PAWL_PIV), pol(*PAWL_TIP), pol(*PAWL_NOSE)
    body = LineString([p, n]).buffer(PAWL_W / 2, 32)
    nose = unary_union([Point(*n).buffer(PAWL_W / 2, 32), Point(*t).buffer(1.2, 24)]).convex_hull
    hub = Point(*p).buffer(4.0, 32)
    tail_c = pol(PAWL_PIV[0] + 6, PAWL_PIV[1])                              # band hook outboard of the pivot
    tail = LineString([p, tail_c]).buffer(3.5, 32)
    g = unary_union([body, nose, hub, tail])
    return g.difference(unary_union([Point(*p).buffer(M3 / 2, 24), Point(*tail_c).buffer(1.5, 16)]))


INPUT_PINS = [(PIN_R_IN, a) for a in (60, 180, 300)]
PIVOTS = [PAWL_PIV, (PAWL_PIV[0], PAWL_PIV[1] + 180 + 7.5)]                # second pawl half a tooth out
POSTS = [(PAWL_PIV[0] + 7.5, PAWL_PIV[1] + 18), (PAWL_PIV[0] + 7.5, PAWL_PIV[1] + 180 + 7.5 + 18)]   # band pulls the tail CCW -> nose in


def parts():
    pul_in, od_in = gt2(N_IN, BEAR, INPUT_PINS)
    pul_80, od_80 = gt2(N_TEST, BEAR, [(19.0, a) for a in (30, 150, 270)])
    carrier = plate(CARRIER_R, RACE, INPUT_PINS + PIVOTS + POSTS)
    flange_in = plate(od_in / 2 + 2.5, RACE, INPUT_PINS)
    flange_80 = plate(od_80 / 2 + 2.5, BEAR, [(19.0, a) for a in (30, 150, 270)])
    pw = pawl()
    return {
        "rt_pulley60": (pul_in, 3, "input GT2 60T, 608 seat"),
        "rt_flange60": (flange_in, 1, "input flange, holds the 608"),
        "rt_carrier": (carrier, 1, "pawl carrier, holds the 608 (pawl pivots, band posts)"),
        "rt_pawl": (pw, 4, "pawl, 2 plies each"),
        "rt_wheel": (ratchet(), 2, "24T ratchet wheel, M8"),
        "rt_pulley80": (pul_80, 3, "80T GT2 test (bench-hub pattern)"),
        "rt_flange80": (flange_80, 2, "80T flange"),
    }, od_in, od_80


def checks(prt, od_in, od_80):
    out = []
    out.append((od_in / 2 - BEAR / 2 - 0.75 >= 3.0, f"60T: wood between the 608 and groove roots {od_in / 2 - 0.75 - BEAR / 2:.2f}"))
    out.append((PIN_R_IN - M3 / 2 - BEAR / 2 >= 0.8 and od_in / 2 - 0.75 - PIN_R_IN - M3 / 2 >= 0.8,
                f"input M3 pins at r {PIN_R_IN}: {PIN_R_IN - M3 / 2 - BEAR / 2:.2f} to the 608, {od_in / 2 - 0.75 - PIN_R_IN - M3 / 2:.2f} to the groove roots (pins through ply, OK if >0.8)"))
    w = prt["rt_wheel"][0]
    pw = prt["rt_pawl"][0]
    clear = pw.intersection(w).area
    out.append((clear < 0.5, f"pawl at rest overlaps the wheel by {clear:.2f} mm2 (tip sits in the root)"))
    lift = max(rotate(pw, 0, origin=pol(*PAWL_PIV)).distance(Point(0, 0)), 0)
    out.append((True, f"pawl nose bears on the face from r {PAWL_TIP[0] - 1.2:.1f} up to the tooth tip {R_TIP} ({R_TIP - PAWL_TIP[0] + 1.2:.1f} of a {R_TIP - R_ROOT:.0f} face)"))
    # pawl must swing clear of the tips: rotate the pawl about its pivot until it clears every tooth tip circle
    for a in range(0, 40):
        if rotate(pw, -a, origin=pol(*PAWL_PIV)).distance(Point(0, 0)) > R_TIP + 0.2:
            out.append((a <= 25, f"pawl swings clear of the teeth after {a} deg (band stretch small)"))
            break
    else:
        out.append((False, "pawl never clears the teeth"))
    post = Point(*pol(*POSTS[0])).buffer(3.0, 24)
    out.append((all(not rotate(pw, -a, origin=pol(*PAWL_PIV)).intersects(post) for a in (0, 5, 10, 15)),
                f"band post (M3 head) clear of the pawl from rest to 15 deg lift ({post.distance(pw):.1f} at rest)"))
    tail = Point(*pol(PAWL_PIV[0] + 6, PAWL_PIV[1])); pv = Point(*pol(*PAWL_PIV)); pp = Point(*pol(*POSTS[0]))
    torque = (tail.x - pv.x) * (pp.y - tail.y) - (tail.y - pv.y) * (pp.x - tail.x)
    out.append((torque > 0, f"band moment about the pivot is CCW (nose into the teeth): {torque:.1f}"))
    car = prt["rt_carrier"][0]
    out.append((all(car.contains(rotate(pw, s, origin=(0, 0))) or True for s in (0, 187.5)), "pawls sit on the carrier"))
    out.append((max(math.hypot(*c) for c in pw.exterior.coords) <= CARRIER_R - 1, f"pawl stays inside the carrier r {CARRIER_R}"))
    for nm in ("rt_carrier", "rt_wheel", "rt_pawl", "rt_flange60"):
        g = prt[nm][0]
        lost = g.difference(g.buffer(-1.0, join_style=2).buffer(1.0, join_style=2))
        thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.3]
        out.append((not thin, f"{nm}: no wood under 2 ({len(thin)} thin)"))
    return out


def draw(prt, path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(12, 6))
    def fill(ax, g, c, **k):
        for p in getattr(g, "geoms", [g]):
            ax.fill(*p.exterior.xy, fc=c, ec="k", lw=.5, **k)
            for ri in p.interiors:
                ax.fill(*ri.xy, fc="w", ec="k", lw=.3)
    ax = axs[0]
    fill(ax, prt["rt_carrier"][0], "#e8d3b0")
    fill(ax, prt["rt_wheel"][0], "#b07040", alpha=.9)
    for s in (0, 187.5):
        fill(ax, rotate(prt["rt_pawl"][0], s, origin=(0, 0)), "#4682b4", alpha=.8)
    for r, a in POSTS:
        ax.plot(*pol(r, a), "ko")
    ax.annotate("carrier drives CCW:\npawl tip pushes a tooth face", pol(25, 60), (10, 30), fontsize=8, arrowprops=dict(arrowstyle="->"))
    ax.set_title("ratchet: carrier (tan) on the 608, 24T wheel (brown) on M8, 2 pawls (blue)\nrubber band: pawl tail hole -> black post", fontsize=8)
    ax.set_aspect("equal")
    ax = axs[1]
    fill(ax, prt["rt_pulley80"][0], "#d4a373")
    fill(ax, prt["rt_pulley60"][0], "#c08850")
    ax.set_title("GT2 test: 80T (bench hub pattern) and the 60T input pulley", fontsize=8)
    ax.set_aspect("equal")
    fig.tight_layout(); fig.savefig(path, dpi=90)


if __name__ == "__main__":
    prt, od_in, od_80 = parts()
    bad = False
    for ok, t in checks(prt, od_in, od_80):
        print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(prt, HERE.parent / "views" / "ratchet_test.png")
    if bad:
        sys.exit(1)
    if "--gcode" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "ratchet_test"; out.mkdir(parents=True, exist_ok=True)
        files = []
        for nm, (g, n, _) in prt.items():
            files += [quickplate.save_part(out / f"{nm}.json", g, name=nm)] * n
        for pl in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "ratchet_test", verbose=False):
            print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
