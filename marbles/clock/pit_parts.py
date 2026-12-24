#!/usr/bin/env python3
"""Dip pit hung from F (Alex 2026-12-24): a small hopper per lane under F's bottom end, in front of M's magnet
section (f77). M's magnets dip through it every stroke; balls ride up on M's face; extras are fine.

Rig frame (wall_test): x across (lanes +-27), y from F's wall (0) to M's wall (30), z up, z 0 = F's lowest ring.
F 2040s at |x| 44..64, y 2.63..42.63, bottom end z -25 (plates flush). M at mid-stroke: old section bottom z 0;
below it the f77 section (cup plate face y 27.37, button heads to 25.72, x +-42) reaches z -65.

Parts (ply3), per lane unless noted, the -x lane uses the same parts (floor and lip flipped over):
  hanger   y-z plate on F's outer face (x 64..), 2 plies laminated per side; 4 M5 into T-nuts in F's two outer slots
  front    x-z plate across both lanes at y -40 (one part), end tabs into the hangers
  floor    sloped SLOPE deg down toward M; tabs into front, hanger, inner wall and lip
  inner    y-z wall at x 13 (M's 2040 needs |x| <= 10 down to z -90)
  lip      x-z, the floor's back edge, LIP_H above the floor; holds the pile in when M is high; cut 4 / 6 / 8 high
  guide    vertical wall angled in plan from the hanger to the lip's outer end: steers balls to x <= 42 (cup plate)
"""
import math
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon, Point, box, LineString
from shapely.affinity import rotate, translate
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
T = 2.63
CLR = 0.15                      # slot clearance each side
TAB = 8.0
LIP_TABS_X = (28.0,)            # floor tab into the lip (one, mid-lip)
LIP_TAB = 4.0                   # the lip's end tab into the inner wall (below the floor)
M5 = 5.0
R = 19.05 / 2
# ---------------------------------------------------------------- parameters
P = dict(
    SLOPE=5.0,                  # floor slope toward M (deg)
    Z_BACK=-75.0,               # floor top at its back edge (lip front face)
    Y_LIP=24.6,                 # lip back face (button heads on the cup plate at 25.72)
    Y_FRONT=-40.0,              # front wall outer face
    X_IN=13.0,                  # inner wall's face toward M's 2040 (2040 at |x| 10)
    X_HANG=64.0,                # F's outer face
    X_GUIDE=42.5,               # guide meets the lip here (cup plate ends at |x| 42)
    Y_GUIDE0=-10.0,             # guide meets the hanger here
    LIP_H=(4.0, 6.0, 8.0),      # lip heights above the floor (cut one pair of each)
    TOP=-52.0,                  # top of front / inner walls: low, so a viewer sees the dip (retains one layer)
    GUIDE_TOP=-50.0,
    HANG_TOP=20.0, HANG_BOT=-86.0, HANG_Y=(3.2, 42.0),   # hanger on F's face: clear of F's wall (y < 2.63) and back ties
    M5_Z=(-15.0, 10.0), M5_Y=(12.63, 32.63),             # F's outer-face slots
)


def d():
    p = dict(P)
    a = math.radians(p["SLOPE"])
    p["A"] = a
    p["Y_BACK"] = p["Y_LIP"] - T                      # floor's back edge = lip front face
    p["Y_FW"] = p["Y_FRONT"] + T                      # front wall inner face
    p["X_IW"] = p["X_IN"] + T                         # inner wall's lane face
    return p


def z_top(y, p):
    """floor top at y"""
    return p["Z_BACK"] + (p["Y_BACK"] - y) * math.tan(p["A"])


def z_bot(y, p):
    return z_top(y, p) - T / math.cos(p["A"])


def guide_line(p):
    """the guide's inner (pit-side) face line in plan, hanger -> lip corner"""
    return (p["X_HANG"], p["Y_GUIDE0"]), (p["X_GUIDE"], p["Y_BACK"])


def rect(cx, cy, w, h):
    return box(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


# ---------------------------------------------------------------- floor (local x, w: w along the slope from the back)
def floor(p):
    a = p["A"]
    wy = lambda y: (p["Y_BACK"] - y) / math.cos(a)
    (gx0, gy0), (gx1, gy1) = guide_line(p)
    w_front = wy(p["Y_FW"])
    # plan polygon (x, y) of the floor body, then map y -> w
    nx, ny = gy1 - gy0, -(gx1 - gx0)                  # normal to the guide line
    n = math.hypot(nx, ny); nx, ny = nx / n, ny / n   # pointing outboard/back (away from the pit)
    if nx * 1 + ny * 0 < 0:
        nx, ny = -nx, -ny
    off = T + 5.0                                     # floor reaches under the guide + 5
    plan = Polygon([(p["X_IW"], p["Y_BACK"]), (gx1 + nx * off, p["Y_BACK"]),
                    (gx0 + nx * off, gy0 + ny * off), (p["X_HANG"], gy0 + ny * off),
                    (p["X_HANG"], p["Y_FW"]), (p["X_IW"], p["Y_FW"])])
    plan = plan.intersection(box(p["X_IW"], p["Y_FW"], p["X_HANG"], p["Y_BACK"]))
    tabs = []
    for x in (22.0, 50.0):                            # into the front wall
        tabs.append(box(x - TAB / 2, p["Y_FRONT"], x + TAB / 2, p["Y_FW"] + 0.01))
    for x in LIP_TABS_X:                              # into the lip
        tabs.append(box(x - TAB / 2, p["Y_BACK"] - 0.01, x + TAB / 2, p["Y_LIP"]))
    for y in (-30.0, -18.0):                          # into the hanger (2 plies)
        tabs.append(box(p["X_HANG"] - 0.01, y - TAB / 2, p["X_HANG"] + 2 * T, y + TAB / 2))
    for y in (-20.0, 8.0):                            # into the inner wall
        tabs.append(box(p["X_IN"], y - TAB / 2, p["X_IW"] + 0.01, y + TAB / 2))
    plan = unary_union([plan] + tabs)
    # guide slots (the guide's tabs come down through the floor)
    L = math.hypot(gx1 - gx0, gy1 - gy0)
    ux, uy = (gx1 - gx0) / L, (gy1 - gy0) / L
    slots = []
    for u in (12.0, L - 12.0):
        cx, cy = gx0 + ux * u + nx * T / 2, gy0 + uy * u + ny * T / 2
        s = rotate(rect(0, 0, TAB + 2 * CLR, T + 2 * CLR), math.degrees(math.atan2(uy, ux)), origin=(0, 0))
        slots.append(translate(s, cx, cy))
    plan = plan.difference(unary_union(slots))
    # map (x, y) -> (x, w)
    from shapely.ops import transform
    import shapely
    return shapely.transform(plan, lambda c: np.column_stack([c[:, 0], wy(c[:, 1])])), plan


# ---------------------------------------------------------------- walls
def inner(p):
    """y-z plate at x X_IN..X_IW: (y, z)"""
    zb = z_bot(p["Y_BACK"], p) - 8.0
    body = box(p["Y_FW"], zb, p["Y_LIP"], p["TOP"])
    tab = box(p["Y_FRONT"], -66.0, p["Y_FW"] + 0.01, -58.0)          # into the front wall
    g = body.union(tab)
    slots = []
    for y in (-20.0, 8.0):                                           # floor tabs (sloped: + allowance)
        zc = (z_top(y, p) + z_bot(y, p)) / 2
        slots.append(rect(y, zc, TAB + 2 * CLR, T / math.cos(p["A"]) + TAB * math.tan(p["A"]) + 2 * CLR))
    zt = z_bot(p["Y_BACK"], p) - 4.0
    slots.append(box(p["Y_BACK"] - CLR, zt, p["Y_LIP"] + CLR, zt + LIP_TAB))
    return g.difference(unary_union(slots))


def lip(p, h):
    """x-z plate at y Y_BACK..Y_LIP: (x, z); its inner end tabs into the inner wall"""
    zb = z_bot(p["Y_BACK"], p) - 5.0
    body = box(p["X_IW"], zb, p["X_GUIDE"], p["Z_BACK"] + h)
    zt = z_bot(p["Y_BACK"], p) - 4.0
    tab = box(p["X_IN"], zt + CLR, p["X_IW"] + 0.01, zt + LIP_TAB - CLR)
    slots = [rect(x, (p["Z_BACK"] + z_bot(p["Y_BACK"], p)) / 2, TAB + 2 * CLR, T / math.cos(p["A"]) + 2 * CLR)
             for x in LIP_TABS_X]
    return body.union(tab).difference(unary_union(slots))


def front(p):
    """x-z plate at y Y_FRONT..Y_FW across both lanes: (x, z)"""
    zb = z_bot(p["Y_FW"], p) - 6.0
    body = box(-p["X_HANG"], zb, p["X_HANG"], p["TOP"])
    tabs = [box(s * p["X_HANG"] - (2 * T if s < 0 else 0), -66.0, s * p["X_HANG"] + (2 * T if s > 0 else 0), -58.0)
            for s in (-1, 1)]
    slots = []
    zc = (z_top(p["Y_FRONT"] + T / 2, p) + z_bot(p["Y_FRONT"] + T / 2, p)) / 2
    for s in (-1, 1):
        for x in (22.0, 50.0):
            slots.append(rect(s * x, zc, TAB + 2 * CLR, T / math.cos(p["A"]) + T * math.tan(p["A"]) + 2 * CLR))
        slots.append(box(s * p["X_IN"] - (T if s > 0 else 0) * 0 + (0 if s > 0 else -T) - CLR, -66.0 - CLR,
                         s * p["X_IN"] + (T if s > 0 else 0) + CLR, -58.0 + CLR))
    return unary_union([body] + tabs).difference(unary_union(slots))


def hanger(p):
    """y-z plate on F's outer face: (y, z); 2 plies per side"""
    y0, y1 = p["HANG_Y"]
    g = unary_union([box(y0, -25.0, y1, p["HANG_TOP"]), box(p["Y_FRONT"], p["HANG_BOT"], y1, -25.0)])
    holes = [Point(y, z).buffer(M5 / 2, 32) for y in p["M5_Y"] for z in p["M5_Z"]]
    slots = []
    for y in (-30.0, -18.0):                                         # floor tabs
        zc = (z_top(y, p) + z_bot(y, p)) / 2
        slots.append(rect(y, zc, TAB + 2 * CLR, T / math.cos(p["A"]) + TAB * math.tan(p["A"]) + 2 * CLR))
    slots.append(box(p["Y_FRONT"] - CLR, -66.0 - CLR, p["Y_FW"] + CLR, -58.0 + CLR))   # front wall end tab
    return g.difference(unary_union(holes + slots))


def guide(p, ):
    """vertical plate along the guide line: (u, z), u from the hanger end; tabs down into the floor"""
    (gx0, gy0), (gx1, gy1) = guide_line(p)
    L = math.hypot(gx1 - gx0, gy1 - gy0)
    ys = lambda u: gy0 + (gy1 - gy0) * u / L
    us = np.linspace(0, L, 41)
    bottom = [(u, z_top(ys(u), p)) for u in us]
    g = Polygon(bottom + [(L, p["GUIDE_TOP"]), (0, p["GUIDE_TOP"])])
    # start where the guide's outer face meets the hanger face (x X_HANG), so it doesn't run into the hanger
    nxo = (gy1 - gy0) / L                              # outboard normal's x component
    nxo = abs(nxo)
    u0 = (T * nxo) / abs((gx1 - gx0) / L)
    g = g.intersection(box(u0, -999, L, 999))
    tabs = []
    for u in (12.0, L - 12.0):
        zt = z_top(ys(u), p)
        tabs.append(box(u - TAB / 2, zt - T / math.cos(p["A"]) - 0.3, u + TAB / 2, zt + 0.01))
    return unary_union([g] + tabs), L, u0


def parts(p=None):
    p = p or d()
    fl, plan = floor(p)
    gd, L, u0 = guide(p)
    p["GUIDE_U0"] = u0
    out = {"pit_hanger": (hanger(p), 4, "2 plies per side, glued; 4 M5 into T-nuts in F's outer slots"),
           "pit_front": (front(p), 1, "across both lanes"),
           "pit_floor": (fl, 2, "flip over for the -x lane"),
           "pit_inner": (inner(p), 2, ""),
           "pit_guide": (gd, 2, "")}
    for h in p["LIP_H"]:
        out[f"pit_lip{h:.0f}"] = (lip(p, h), 2, f"lip {h:.0f} above the floor; dry-fit, glue the one that works")
    return out, plan, p


# ---------------------------------------------------------------- checks
def checks(p):
    out = []
    heads = 27.37 - 1.65
    out.append(("lip back face to M's button heads", heads - p["Y_LIP"]))
    out.append(("lip back face to cup plate face (no ball fits)", 27.37 - p["Y_LIP"]))
    out.append(("inner wall to M's 2040 (|x| 10)", p["X_IN"] - 10.0))
    out.append(("hanger to M's plies (|x| 48)", p["X_HANG"] - 48.0))
    out.append(("front wall to M's 2040 front (y -10)", -10.0 - p["Y_FW"]))
    out.append(("pit top below F's bottom end (-25)", -25.0 - max(p["TOP"], p["GUIDE_TOP"])))
    for h in p["LIP_H"]:
        smax = 2 * (25.0 - 1.03 - (p["Z_BACK"] + h) - 1.0)
        out.append((f"lip {h:.0f}: M's lowest ring clears it (>=1 mm) up to stroke", smax))
    # pickup reach: a ball on the face (centre y 17.85) lands on the lip edge at:
    yb = 27.37 - R
    for h in p["LIP_H"]:
        zc = p["Z_BACK"] + h + math.sqrt(R ** 2 - (p["Y_BACK"] - yb) ** 2)
        out.append((f"lip {h:.0f}: face ball parked at z (cup reaches it from stroke)", 2 * (-16.56 - zc)))
    # a pile ball resting against the lip: gap to the cup plate face
    for h in p["LIP_H"]:
        dy = math.sqrt(R ** 2 - (R - h) ** 2) if h < R else R
        out.append((f"lip {h:.0f}: pile ball's gap to the cup plate", 27.37 - (p["Y_BACK"] - dy + R)))
    return out


def _is_tab(q):
    """the guide's tabs are 2.9 deep by design (one floor thickness): not a web"""
    b = q.bounds
    return abs((b[2] - b[0]) - TAB) < 0.2 and (b[3] - b[1]) < T / math.cos(math.radians(P["SLOPE"])) + 0.5


def fidelity(parts_):
    res = []
    for nm, (g, n, _) in parts_.items():
        single = g.geom_type == "Polygon"
        lost = g.difference(g.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
        thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5 and not _is_tab(q)]
        res.append((nm, single, len(thin), [round(v, 1) for v in g.bounds]))
    return res


if __name__ == "__main__":
    prt, plan, p = parts()
    for nm, single, thin, b in fidelity(prt):
        print(f"{nm:12s} single {single}  thin {thin}  bounds {b}")
    for k, v in checks(p):
        print(f"  {k}: {v:.2f}")
