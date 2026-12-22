#!/usr/bin/env python3
"""Ring lift, RINGS ON THE WALLS (Alex, 2026-12-19): the offset layout's two guide walls (F's on F's front face, its
edge in M's slot; M's on M's back face, its edge in F's slot) carry the rings, facing each other across the lane;
each ring's back wire lies in a void through the wall's inner ply under a strip screwed onto the wall
(wall_rings_sketch.py). World coordinates: x across between the beams, y front (F's wall) to back (M's wall), z up.

(Built from offset_test.py:) Ring lift, OFFSET layout (Alex, 2026-12-19): M set back from F like the sieve lift, 2040 beams, a double-ply guide
from each F into M's lane slot and one from M into each F's lane slot (the guides are the lane's walls), 16 rings.
Built from ring_test.py; the ball is free to move toward the walls (it settles by local descent from where it was).

Ring lift TEST SECTION (2026-12-18), one source of truth for the cut parts, the 3D model, the simulation and the
collision check.

Parts (Alex's layout):
  strip   2 x ply3 on edge in each lane-facing slot. Its body fills the slot (bottom edge on the slot bottom, top edge
          flush with the beam face). Tabs come through the face plate: at each ring a 6-long tab to 3.9 proud, carrying
          the ring notch (2.3 wide, up to the pivot + 1.15) and the bridge in front of it; half-way between rings a
          6-long locating tab flush with the plate's surface.
  plate   one continuous ply3 plate on the face (covering the slot, holding the strip in): slots for the tabs, a window
          per ring (its bottom edge is the ring's rest stop), a centre M5 at each strip joint (no corner brackets:
          the keepers stand just past the narrow wings).
  ring    14ga (2.05) soldered ring, 20 on the wire centreline, its back wire in the notch.
  beam    2020, the slot drawn as a typical 6 mm slot: opening 6.2, lips 1.8, cavity 11 wide, 6.1 deep (ASSUMED).

Every check uses these exact outlines (extruded), rings as 2.05 tubes, balls as 19.05 spheres.

    python3 marbles/clock/ring_test.py                # simulate + step-through collision check -> report
    python3 marbles/clock/ring_test.py --gcode        # + G-code, and a check that the G-code matches the outlines
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import shapely
from shapely.geometry import Point, Polygon, box
from shapely.affinity import translate
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
VIEWS = HERE.parent / "views"

# ---------------------------------------------------------------- the numbers
R = 19.05 / 2
WIRE = 2.05
RW = WIRE / 2
D = 20.0                        # round 20 rings
RHO = D / 2
RX = 10.0
XP = 1.2                        # ring pivot (back wire centre) in front of the face
T = 2.63                        # ply3
OPEN, LIP, CAV_W, DEPTH = 6.2, 1.8, 11.0, 6.1          # 2020 slot (ASSUMED, not measured)
CAV_BOT = 5.8                                           # slot bottom width (ASSUMED)
W, P, S, B = 34.0, 50.0, 75.0, 25.0                    # lane (face to face), pitch, stroke, M ring offset
import os as _os  # noqa: E402
S = float(_os.environ.get("STROKE_SIM", S))             # stroke sweeps (sensitivity runs only)
B = float(_os.environ.get("B_SIM", B))                  # M rings' offset above F's at mid-stroke (sensitivity runs only)
NK = 4                          # rings per face plate: 4 x pitch 50 = a 200 plate, 5 plates to a metre
SCREW_RINGS = (1, 3)            # a centre M5 in the land below these rings: 50 in from each end, 100 apart
NOTCH_CLR = 0.15                # wire to notch end
# the ring's back wire bows forward as it leaves the strip's centreplane: at the strip's faces (y = +-T, two layers)
# its centre is BOW further out, so the notch must reach past that, and when the ring tilts by a that wire rises
# BOW sin a, so the notch must be that much wider each side
BOW = RX * (1 - math.cos(math.asin(T / RHO)))
NOTCH_TOP = XP + BOW + RW + NOTCH_CLR
NOTCH_W = 2 * (RW + BOW + 0.08)
BRIDGE = 4.0                    # ply left above the notch (proud of it)
TAB_UP, TAB_DN = 3.0, 6.0       # ring tab, full height, from the ring's pivot up / down
CHEEK_UP, CHEEK_TOP = 6.0, 4.6  # above that, a cheek near the face (the ball in its cup never comes within 5.2 of it)
CH_DZ = 2.6                     # the step down to the cheek is a slope over this far, inside the ball's tangent
LIGAMENT_MIN = 3.0              # thinnest wood allowed around the notch (fidelity check)
TAB_L = 6.0                     # locating tabs (only where they fit)
STEP_CLR = 0.1                  # end pieces' step to the window's top edge
RING_TAB_TOP = NOTCH_TOP + BRIDGE  # ring tab proud of the face
WIN_HY, WIN_Z0, WIN_Z1 = RHO + RW + 0.4, -RW, 15.94 * RX / 10   # window per ring (z from the ring's pivot)
WING_RIM = 7.0                  # face plate past its windows (spacers >= 9.43: 10 mm and 1/2 in); no corner brackets (the centre M5s hold the plates), so
PLATE_HY = WIN_HY + WING_RIM    # the wings stay narrow and keepers can stand just past them
SLOT_CLR = 0.1                  # plate slots this much bigger than the tabs, each side
# centre screw: an M5 through the plate's land at each strip joint into a T-nut in the gap between strip segments
SCREW_HOLE = 5.4
HEAD_D, HEAD_H = 9.5, 2.75      # ISO 7380 button head: clears the balls by 4.29 at pitch 50 (1.27 at 40, 0.9 at 38; 96-step check)
HEAD_MARGIN = 1.0               # plate wood each side of the head, within the land
NUT_L = 15.0                    # Alex's roll-in T-nuts: 14.9 end to end (photo on a ruler, 2026-12-18)
HOLE_OFFSET = 3.8               # the hole's centre from the nut's nearer end (same photo)
MEAS_TOL = 0.3                  # what a photo against a ruler is good for, each way
NUT_CLR = 0.5                   # strip end to the nut, each side
COVER_MIN = 4.0                 # plate land over each strip end at a screw (the strip is held in the slot only there)
TOL = 0.02
# ---------------------------------------------------------------- the offset layout (y: front -> back)
T2 = 2 * T                      # a double ply
OFF = 10 + T2 / 2               # F is set this far behind M, so each guide sits centred in the other beam's slot
M_Y0, F_Y0 = -10.0, -10.0 + OFF  # the beams' front faces (2040s, 40 deep)
Y_SLOT = {"M": M_Y0 + 30, "F": F_Y0 + 10}    # each beam's ring slot (the other lane slot takes the guide)
GF_Y = (-T2 / 2, T2 / 2)        # front wall: on F's front face, its edge in M's lane slot at y = 0
GM_Y = (M_Y0 + 40, M_Y0 + 40 + T2)  # back wall: on M's back face, its edge in F's lane slot
EDGE_IN = 4.0                   # a guide's edge this deep in the other beam's slot (past the lips)
WALL_CLR = 1.0                  # a part on one beam to a part on the other, across the lane's y
HEX_AF, HEX_WEB, HEX_MARGIN = 12.0, 3.5, 3.0   # honeycomb in the walls over the lane
# ---------------------------------------------------------------- rings on the walls (wall_rings_sketch.py)
XC = 10.0 + W / 2               # the rings' centre line (x), both walls
W_CLR = 0.05
Y_P = RW + W_CLR                # wire centre off the outer ply
OFF_STRIP = T - Y_P - RW - W_CLR
STRIP_W = None                  # set below (_strip_half)
OFF_EXIT = T - Y_P + RW + W_CLR
FOLD_DESIGN = 70.0              # the voids take the ring folded this far (the cycle needs ~62)


def _ring_rel(theta, n=721):
    """a ring's centreline relative to its pivot: (x along the wall, y toward the lane, z up), folded theta"""
    ph = np.linspace(0, 2 * math.pi, n)
    d = RX * (1 - np.cos(ph))
    t = math.radians(theta)
    return RHO * np.sin(ph), d * math.cos(t), d * math.sin(t)


def _void_box():
    """(half-length, height above the pivot) of the void: everything the wire passes through inside the inner ply
    (from -Y_P to T - Y_P off the pivot line) from level to FOLD_DESIGN, plus RW + W_CLR"""
    xs, zs = [], []
    for th in np.arange(0.0, FOLD_DESIGN + 0.01, 0.5):
        x, y, z = _ring_rel(th)
        m = y - RW - W_CLR < T - Y_P
        xs.append(np.abs(x[m]).max())
        zs.append(z[m].max())
    return max(xs) + RW + W_CLR, max(zs) + RW + W_CLR


def _strip_half():
    """the widest the strip can be: the level ring's arc passes under it (its face at T - Y_P off the pivot line)
    with RW + W_CLR to spare, corners included"""
    x, y, _ = _ring_rel(0.0)
    face = T - Y_P
    ws = 0.0
    while True:
        w = ws + 0.02
        dy = np.maximum(0.0, np.maximum(face - y, y - (face + T)))      # to the strip's slab (one ply thick)
        dx = np.maximum(0.0, np.abs(x) - w)
        d = np.hypot(dx, dy)
        if np.min(d) < RW + W_CLR:
            return ws
        ws = w


_VH, _VZ = _void_box()
VOID_L = 2 * _VH
VOID_DN = RW + W_CLR            # the void's bottom edge: the ring's rest
VOID_UP = _VZ
STRIP_W = 2 * _strip_half()
STRIP_LAND_W, STRIP_LAND_L = 12.0, 12.0     # the strip widens between rings for an M3
TAB_W = STRIP_W                 # hold-down tab hanging from the void's top, over the back wire (Alex): the strip covers it
TAB_LIFT = 0.10                 # the most the back wire can rise before it meets the tab (on top of W_CLR)


def _tab_rel():
    """the hold-down tab relative to the pivot, in (x, z): a TAB_W strip of the inner ply from the void's top down to
    just over the back wire, its bottom arched to clear the wire through the whole fold (to FOLD_DESIGN)"""
    c = RW + W_CLR + TAB_LIFT
    discs = []
    for th in np.arange(0.0, FOLD_DESIGN + 0.01, 1.0):
        x, y, z = _ring_rel(th, 361)
        dy = np.maximum(0.0, np.maximum(-Y_P - y, y - (T - Y_P)))       # outside the inner ply's slab
        for xi, zi, d in zip(x, z, dy):
            if d < c and abs(xi) < TAB_W / 2 + c:
                discs.append(Point(xi, zi).buffer(math.sqrt(c * c - d * d), 16))
    tab = box(-TAB_W / 2, 0.0, TAB_W / 2, VOID_UP + 1.0).difference(unary_union(discs))
    return max(getattr(tab, "geoms", [tab]), key=lambda g: g.bounds[3])


TAB = _tab_rel()
VIEW_W, VIEW_H, VIEW_GAP = 26.0, 8.0, 4.0   # view window under each ring's void, through both plies (Alex): wider and
                                            # a bit shorter than the void, VIEW_GAP below it (x 14..40: 4 off the beams)
SEC_LEN = NK * P                # 200: a strip / wall section, joints midway between rings
STRIP_SCREWS = (STRIP_LAND_L / 2, SEC_LEN / 2, SEC_LEN - STRIP_LAND_L / 2)   # a screw at each end and one mid-strip


OUTER_BAR = 8.0                 # outer ply: the void's window again for the view, less a bar behind the back wire and tab
                                # (Alex: complementary, not identical, so a ring can't slip through)


def outer_window(xc, r):
    """the outer ply's window behind a void: the void's rectangle split by a OUTER_BAR bar that backs the wire and tab"""
    return box(xc - VOID_L / 2, r - VOID_DN, xc + VOID_L / 2, r + VOID_UP).difference(
        box(xc - OUTER_BAR / 2, r - 99, xc + OUTER_BAR / 2, r + 99))


HEX_W_AF, HEX_W_WEB, HEX_W_GAP = 6.0, 2.4, 4.0   # honeycomb windows where a strip screw was skipped (Alex): whole cells only


def hex_window(xc, z_lo, z_hi):
    """whole hex cells (flat-to-flat HEX_W_AF across, HEX_W_WEB webs) centred in x in [xc -+ VIEW_W/2], z in [z_lo, z_hi]"""
    area = box(xc - VIEW_W / 2, z_lo, xc + VIEW_W / 2, z_hi)
    zc, rv = (z_lo + z_hi) / 2, HEX_W_AF / math.sqrt(3)           # rv: centre to vertex (pointy top)
    px, pz = HEX_W_AF + HEX_W_WEB, (HEX_W_AF + HEX_W_WEB) * math.sqrt(3) / 2
    best = []
    for shift in (0.0, 0.5):                                      # pick the row/column phase that fits most cells
      for zsh in (0.0, 0.5):
        cells = []
        for j in range(-6, 7):
            for i in range(-6, 7):
                c = Point(xc + (i + (shift + 0.5 * (j % 2)) % 1.0) * px, zc + (j + zsh) * pz)
                h = Polygon([(c.x + rv * math.cos(math.radians(90 + 60 * k)), c.y + rv * math.sin(math.radians(90 + 60 * k)))
                             for k in range(6)])
                if area.contains(h):
                    cells.append(h)
        best = cells if len(cells) > len(best) else best  # noqa: E111
    return unary_union(best)


def hex_zones(rings):
    """(z_lo, z_hi) between consecutive rings where no strip screw lands: from HEX_W_GAP over the lower void to
    HEX_W_GAP under the upper ring's view window"""
    zs = screw_zs(rings, rings[0] - P, rings[-1] + P)
    out = []
    for a, b in zip(rings, rings[1:]):
        if all(abs(z - (a + b) / 2) > STRIP_LAND_L for z in zs):
            out.append((a + VOID_UP + HEX_W_GAP, view_rect(XC, b).bounds[1] - HEX_W_GAP))
    return out


def view_rect(xc, r):
    top = r - VOID_DN - VIEW_GAP
    return box(xc - VIEW_W / 2, top - VIEW_H, xc + VIEW_W / 2, top)


def screw_zs(rings, z_lo, z_hi):
    """strip screw heights on a run of sections whose first ring sits 25 up its section"""
    off = rings[0] - P / 2
    return [off + j * SEC_LEN + z for j in range(-3, 4) for z in STRIP_SCREWS if z_lo - 6 < off + j * SEC_LEN + z < z_hi + 6]


def void_shape(xc, r):
    """a ring's void in the inner ply (x, z), the hold-down tab left standing in it"""
    return box(xc - VOID_L / 2, r - VOID_DN, xc + VOID_L / 2, r + VOID_UP).difference(translate(TAB, xc, r))
F_WALL = (-T, T)                # outer ply -T..0, inner ply 0..T
M_WALL = (M_Y0 + 40, M_Y0 + 40 + 2 * T)     # inner ply first, then the outer ply
PIV = {"F": 0.0 + Y_P, "M": M_WALL[0] + T - Y_P}        # wire centre: Y_P off the outer ply, inside the inner ply
SY = {"F": 1, "M": -1}          # which way each wall's rings reach (y)
FACE = {"F": T, "M": M_WALL[0]} # each wall's face to the lane (y)

# segments: two ring positions each; boundaries in the solid band between windows
def m_rings(s=0.0):
    return [k * P + B + s for k in range(NK)]


def f_rings():
    return [k * P for k in range(NK)]


def segments(rings):
    """strip pieces of one plate: (z0, z1, ring zs, locating tab zs). The plate runs from the land below its first
    ring to the land below the next plate's; the strips join at the screws (a T-nut in the gap): 40 / 120 / 40"""
    lm = land_mid()
    cuts = [rings[0] - lm] + [rings[k] - lm + screw_shift() for k in SCREW_RINGS] + [rings[-1] + P - lm]
    out = []
    for z0, z1 in zip(cuts, cuts[1:]):
        rr = tuple(r for r in rings if z0 < r < z1)
        locs = [r - lm for r in rr if r - lm > z0 + 1e-6 and not any(abs(r - rings[k]) < 1e-6 for k in SCREW_RINGS)]
        out.append((z0, z1, rr, locs))
    return out


def land():
    """solid plate below a ring's tab slot, down to the window of the ring below: (from, to) below the pivot"""
    return TAB_DN + SLOT_CLR, P - WIN_Z1


def land_mid():
    return sum(land()) / 2


def loc_tabs_fit():
    """a locating tab (and its plate slot) in the land between rings, with 1.5 of plate each side"""
    a, b = land()
    return b - a >= TAB_L + 2 * SLOT_CLR + 3.0


# ---------------------------------------------------------------- 2D outlines (these go to the laser)
def tnut_gap():
    """(up, down): how far the strips stop above and below a screw: the nut's short side (HOLE_OFFSET) up, its long
    side (NUT_L - HOLE_OFFSET) down, each with the measuring tolerance and a clearance"""
    return HOLE_OFFSET + MEAS_TOL + NUT_CLR, NUT_L - HOLE_OFFSET + MEAS_TOL + NUT_CLR


def screw_shift():
    """the screw sits this far above its land's middle, so the strip ends either side get equal plate land"""
    up, dn = tnut_gap()
    return (dn - up) / 2


def strip_cover():
    """plate land over each strip end at a screw (equal both sides)"""
    a, b = land()
    up, dn = tnut_gap()
    return ((b - a) - up - dn) / 2


def strip_outline(z0, z1, rings, locs, cut_lo=None, cut_hi=None):
    """in (a, b): a from the slot bottom (a = DEPTH is the beam face), b = z - z0"""
    up, dn = tnut_gap()
    lo = up if cut_lo is None else cut_lo        # a piece starts above a screw and ends below one
    hi = dn if cut_hi is None else cut_hi
    g = box(0, lo, DEPTH, z1 - z0 - hi)
    for r in rings:
        b = r - z0
        g = g.union(Polygon([(DEPTH - 0.01, b - TAB_DN), (DEPTH + RING_TAB_TOP, b - TAB_DN), (DEPTH + RING_TAB_TOP, b + TAB_UP),
                             (DEPTH + CHEEK_TOP, b + TAB_UP + CH_DZ), (DEPTH + CHEEK_TOP, b + TAB_UP + CHEEK_UP),
                             (DEPTH - 0.01, b + TAB_UP + CHEEK_UP)]))
        g = g.difference(box(-1, r - z0 - NOTCH_W / 2, DEPTH + NOTCH_TOP, r - z0 + NOTCH_W / 2))
    for zl in locs if loc_tabs_fit() else []:
        g = g.union(box(DEPTH - 0.01, zl - z0 - TAB_L / 2, DEPTH + T, zl - z0 + TAB_L / 2))
    if not locs:
        # no locating tab to pin it: the tab slot runs into the ring's window, so the tab is held only at its bottom
        # edge; a step (flush with the plate's face) from the cheek up to the window's top edge holds the other way
        for r in rings:
            b = r - z0
            g = g.union(box(DEPTH - 0.01, b + TAB_UP + CHEEK_UP - 0.01, DEPTH + T, b + WIN_Z1 - STEP_CLR))
    return g


MIN_RIM = 3.0


def plate_span(side):
    """the face plate's y extent about its ring slot: up to the wall on its own beam, WALL_CLR off the other's"""
    if side == "M":
        return GF_Y[1] + WALL_CLR - Y_SLOT["M"], GM_Y[0] - Y_SLOT["M"]
    return GF_Y[1] - Y_SLOT["F"], GM_Y[0] - WALL_CLR - Y_SLOT["F"]


def plate_outline(z0, z1, rings, locs, side="F"):
    """in (y, b): y across the face (about the ring slot), b = z - z0"""
    ylo, yhi = plate_span(side)
    g = box(ylo, 0, yhi, z1 - z0)
    wlo = -WIN_HY if -WIN_HY - ylo >= MIN_RIM else ylo - 1      # too thin a rim: the window opens through the edge
    whi = WIN_HY if yhi - WIN_HY >= MIN_RIM else yhi + 1
    cuts = []
    for r in list(rings) + [rings[0] - P, rings[-1] + P]:
        cuts.append(box(wlo, r - z0 + WIN_Z0, whi, r - z0 + WIN_Z1))
    for r in rings:
        cuts.append(box(-T - SLOT_CLR, r - z0 - TAB_DN - SLOT_CLR, T + SLOT_CLR, r - z0 + TAB_UP + CHEEK_UP + SLOT_CLR))
    for zl in locs if loc_tabs_fit() else []:
        cuts.append(box(-T - SLOT_CLR, zl - z0 - TAB_L / 2 - SLOT_CLR, T + SLOT_CLR, zl - z0 + TAB_L / 2 + SLOT_CLR))
    return g.difference(unary_union(cuts))


def beam_section():
    """2020 about its centre, four slots"""
    g = box(-10, -10, 10, 10)
    voids = []
    for r in range(4):
        # opening through the lips, the cavity under them (CAV_W wide, 1.5 deep), then 45 deg walls to a bottom
        # CAV_BOT wide, so the corners stay tied to the core as in a real profile
        x1, x2, x3 = 10 - LIP, 10 - LIP - 1.5, 10 - DEPTH
        cav = Polygon([(x1, -CAV_W / 2), (x1, CAV_W / 2), (x2, CAV_W / 2), (x3, CAV_BOT / 2), (x3, -CAV_BOT / 2),
                       (x2, -CAV_W / 2)])
        sl = unary_union([box(x1 - 0.01, -OPEN / 2, 10.01, OPEN / 2), cav])
        voids.append(shapely.affinity.rotate(sl, 90 * r, origin=(0, 0)))
    return g.difference(unary_union(voids))


# ---------------------------------------------------------------- 3D placement: extruded polygons
class Prism:
    def __init__(self, name, poly, origin, eu, ev, ew, w0, w1, moves=False, kind="part"):
        self.name, self.poly, self.moves, self.kind = name, poly, moves, kind
        self.o0 = np.array(origin, float)
        self.eu, self.ev, self.ew = (np.array(v, float) for v in (eu, ev, ew))
        self.w0, self.w1 = w0, w1
        shapely.prepare(poly)
        b = poly.bounds
        corners = np.array([self.o0 + u * self.eu + v * self.ev + w * self.ew
                            for u in (b[0], b[2]) for v in (b[1], b[3]) for w in (w0, w1)])
        self.lo, self.hi = corners.min(0), corners.max(0)

    def near(self, c, dz, r):
        """could a sphere of radius r at c touch this solid? (bounding box, M's parts moved dz up)"""
        sh = np.array([0, 0, dz if self.moves else 0.0])
        d = np.maximum(0.0, np.maximum(self.lo + sh - c, c - self.hi - sh))
        return float(np.sqrt((d ** 2).sum())) < r

    def dist(self, pts, dz=0.0):
        """distance from each point to the solid (0 inside)"""
        q = pts - (self.o0 + np.array([0, 0, dz if self.moves else 0.0]))
        u, v, w = q @ self.eu, q @ self.ev, q @ self.ew
        d2 = shapely.distance(self.poly, shapely.points(np.c_[u, v]))
        dw = np.maximum(0.0, np.maximum(self.w0 - w, w - self.w1))
        return np.sqrt(d2 ** 2 + dw ** 2)


def joints(rings):
    """z of the strip joints inside the plate: a centre screw and its T-nut at each"""
    return [z1 for z0, z1, *_ in segments(rings)[:-1]]


def face_outlines(rings, side="F"):
    """(strip segments [(z0, z1, outline)], (plate z0, z1, outline)) for one face"""
    segs = segments(rings)
    js = joints(rings)
    up, dn = tnut_gap()
    near = lambda z: any(abs(z - j) < 1e-6 for j in js)
    strips = [(z0, z1, strip_outline(z0, z1, rr, locs, up if near(z0) else 0.0, dn if near(z1) else 0.0))
              for z0, z1, rr, locs in segs]
    pz0, pz1 = segs[0][0], segs[-1][1]
    # the 2-ring strip across a joint between plates has its locating tab on the joint: half a slot in each plate's end
    plate = plate_outline(pz0, pz1, rings, [z for *_, locs in segs for z in locs] + [pz0, pz1], side)
    plate = plate.difference(unary_union([Point(0, zj - pz0).buffer(SCREW_HOLE / 2, 48) for zj in joints(rings)]))
    return strips, (pz0, pz1, plate)


def face_prisms(tag, xface, sx, rings, moves):
    """strips (two layers) + one continuous plate on a lane-facing face at xface, facing sx (+1: +x)"""
    out = []
    side = tag
    ys = Y_SLOT[side]
    strips, (pz0, pz1, po) = face_outlines(rings, side)
    for z0, z1, so in strips:
        org = (xface - sx * DEPTH, ys, z0)
        for li, (w0, w1) in enumerate(((-T, 0.0), (0.0, T))):
            out.append(Prism(f"{tag} strip{li} z{z0:.0f}", so, org, (sx, 0, 0), (0, 0, 1), (0, 1, 0), w0, w1, moves))
    out.append(Prism(f"{tag} plate", po, (xface, ys, pz0), (0, 1, 0), (0, 0, 1), (sx, 0, 0), 0.0, T, moves))
    for zj in joints(rings):
        out.append(Prism(f"{tag} screw head z{zj:.0f}", Point(0, zj - pz0).buffer(HEAD_D / 2, 48), (xface, ys, pz0),
                         (0, 1, 0), (0, 0, 1), (sx, 0, 0), T, T + HEAD_H, moves))
    return out


def beam2040(y0):
    """a 2040 (two 2020 sections), 40 deep in y from y0, about x = 0"""
    s = beam_section()
    return unary_union([shapely.affinity.translate(s, 0, y0 + 10), shapely.affinity.translate(s, 0, y0 + 30)])


def honeycomb(x_lo, x_hi, z_lo, z_hi):
    """pointy-top hexagons HEX_AF across the flats, HEX_WEB webs, clipped to the area (no slivers under 3)"""
    rv = HEX_AF / math.sqrt(3)
    dx, dz = HEX_AF + HEX_WEB, (HEX_AF + HEX_WEB) * math.sqrt(3) / 2
    area = box(x_lo, z_lo, x_hi, z_hi)
    cells = []
    j, z = 0, z_lo
    while z < z_hi + dz:
        x = x_lo - dx + (dx / 2 if j % 2 else 0.0)
        while x < x_hi + dx:
            h = Polygon([(x + rv * math.cos(math.radians(90 + 60 * k)), z + rv * math.sin(math.radians(90 + 60 * k)))
                         for k in range(6)]).intersection(area)
            if h.area > 20 and h.geom_type == "Polygon" and not h.buffer(-1.5).is_empty:
                cells.append(h)
            x += dx
        z += dz
        j += 1
    return cells


def wall_outlines(z_lo, z_hi):
    """(front wall G_F, back wall G_M) in (x, z), the right lane; honeycomb over the lane"""
    xf = 10.0 + W
    hc = honeycomb(10 + HEX_MARGIN, xf - HEX_MARGIN, z_lo + 6, z_hi - 6)
    gf = box(10 - EDGE_IN, z_lo, xf + 20, z_hi).difference(unary_union(hc))
    gm = box(-10, z_lo, xf + EDGE_IN, z_hi).difference(unary_union(hc))
    return gf, gm


def wall_plies(side, rings, z_lo, z_hi):
    """(inner ply, outer ply) of a wall in (x, z): the inner ply has a void at each ring"""
    x0, x1 = (10 - EDGE_IN, 10 + W + 20) if side == "F" else (-10, 10 + W + EDGE_IN)
    outer = box(x0, z_lo, x1, z_hi)
    voids = [void_shape(XC, r) for r in rings]
    views = unary_union([view_rect(XC, r) for r in rings] + [hex_window(XC, a, b) for a, b in hex_zones(rings)])
    wins = unary_union([outer_window(XC, r) for r in rings])
    return outer.difference(unary_union(voids)).difference(views), outer.difference(views).difference(wins)


def strip_poly(rings, z_lo, z_hi):
    """the retaining strip in (x, z): STRIP_W over the voids, STRIP_LAND_W at the screws (each section end and middle)"""
    pieces = [box(XC - STRIP_W / 2, z_lo, XC + STRIP_W / 2, z_hi)]
    holes = []
    for zl in screw_zs(rings, z_lo, z_hi):
        pieces.append(box(XC - STRIP_LAND_W / 2, zl - STRIP_LAND_L / 2, XC + STRIP_LAND_W / 2, zl + STRIP_LAND_L / 2))
        holes.append(Point(XC, zl).buffer(1.7, 24))
    return unary_union(pieces).intersection(box(-99, z_lo, 99, z_hi)).difference(unary_union(holes))


def world():
    """M's 2040 at x -10..10 (moves), F's at 10+W .. 30+W; F's wall (fixed) and M's wall (moves) with their rings'
    voids and strips"""
    xm, xf = 10.0, 10.0 + W
    pr = [Prism("M beam", beam2040(M_Y0), (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), -60, 220, True, "beam"),
          Prism("F beam", beam2040(F_Y0), (xf + 10, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), -40, 200, False, "beam")]
    for side, rings, moves, (zl, zh) in (("F", f_rings(), False, (-40.0, 200.0)), ("M", m_rings(0.0), True, (-20.0, 220.0))):
        inner, outer = wall_plies(side, rings, zl, zh)
        f = FACE[side]
        sy = SY[side]
        # plies stacked away from the lane: inner ply from the face back T, then the outer ply
        y_in = (f - T, f) if sy > 0 else (f, f + T)
        y_out = (f - 2 * T, f - T) if sy > 0 else (f + T, f + 2 * T)
        pr.append(Prism(f"{side} wall inner", inner, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), *y_in, moves, "wall"))
        pr.append(Prism(f"{side} wall outer", outer, (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), *y_out, moves, "wall"))
        y_st = (f, f + T) if sy > 0 else (f - T, f)
        pr.append(Prism(f"{side} strip", strip_poly(rings, zl + 5, zh - 5), (0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0),
                        *y_st, moves, "part"))
    return pr, xm, xf


# the simulated wire/ring may differ from the one the parts are cut for (WIRE_SIM=1.75 RING_D_SIM=20 python3 wall_test.py):
# a thinner wire sits in the corner of its box, on the rest edge and against the outer ply
import os  # noqa: E402
RWS = float(os.environ.get("WIRE_SIM", WIRE)) / 2
DRW = RW - RWS
D_SIM = float(os.environ.get("RING_D_SIM", D))
PIV_S = {k: PIV[k] - SY[k] * DRW for k in PIV}
D_FLAT_M = float(os.environ.get("D_FLAT_M", 0.0))       # >0: every M ring is a D-ring, flat this far from its centre


def ring_pts(side, _unused, z, theta, n=96):
    """a ring on its wall: back wire through (XC, PIV) along x, reaching SY in y, folded theta up"""
    t = math.radians(theta)
    e = np.array([0.0, SY[side] * math.cos(t), math.sin(t)])
    p = np.array([XC, PIV_S[side], z - DRW])
    ph = np.linspace(0, 2 * math.pi, n, endpoint=False)
    xs = D_SIM / 2 * np.sin(ph)
    if side == "M" and D_FLAT_M > 0:                    # D-ring: squeezed flat on the lane-inward (-x) side
        xs = np.maximum(xs, -D_FLAT_M)
    return p + np.outer(D_SIM / 2 * (1 - np.cos(ph)), e) + np.outer(xs, [1, 0, 0])


# ---------------------------------------------------------------- simulation on the real geometry
BLOCKED = object()


class Sim:
    def __init__(self):
        self.prisms, self.xm, self.xf = world()
        self.xface = {"M": self.xm, "F": self.xf}

    def min_part(self, pts, s):
        """smallest distance from points to any part, and which part"""
        best, who = 1e9, None
        for p in self.prisms:
            d = float(np.min(p.dist(pts, s)))
            if d < best:
                best, who = d, p.name
        return best, who

    def ball_ok(self, c, s, rings):
        c = np.asarray(c, float)
        for p in self.prisms:
            if p.near(c, s, R) and p.dist(c[None, :], s)[0] < R - TOL:
                return False
        c = c[None, :]
        for pts in rings:
            if np.min(np.linalg.norm(pts - c, axis=1)) < R + RWS - TOL:
                return False
        return True

    def settle(self, x, y, z0, s, sup):
        """lowest free height for a ball at (x, y), starting from z0: pushed up out of anything, then dropped;
        None if it drops more than 60 (it falls); BLOCKED if pushing up 30 doesn't free it (a wall in the way)"""
        z = z0
        if not self.ball_ok((x, y, z), s, sup):
            zz = z
            while zz < z0 + 30 and not self.ball_ok((x, y, zz), s, sup):
                zz += 0.5
            if zz >= z0 + 30:
                return BLOCKED
            lo, hi = zz - 0.5, zz
            for _ in range(16):
                m = (lo + hi) / 2
                lo, hi = (lo, m) if self.ball_ok((x, y, m), s, sup) else (m, hi)
            z = hi
        lo = z
        while lo > z - 60 and self.ball_ok((x, y, lo), s, sup):
            lo -= 0.5
        if lo <= z - 60:
            return None
        hi = lo + 0.5
        for _ in range(16):
            m = (lo + hi) / 2
            lo, hi = (lo, m) if self.ball_ok((x, y, m), s, sup) else (m, hi)
        return hi

    def rest(self, x0, y0, z0, s, sup, step=1.0):
        """where the ball comes to rest from (x0, y0, z0): settle, then roll downhill in x and y (local descent, so
        it stays in the cup it is in, as a real ball would); (x, y, z) or None if it falls"""
        z = self.settle(x0, y0, z0, s, sup)
        if z is None or z is BLOCKED:
            return None
        x, y = x0, y0
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1), (0.7071, 0.7071), (0.7071, -0.7071), (-0.7071, 0.7071), (-0.7071, -0.7071)]
        it = 0
        while step > 0.04 and it < 80:
            it += 1
            best = None
            for dx, dy in dirs:
                zn = self.settle(x + dx * step, y + dy * step, z, s, sup)
                if zn is BLOCKED:
                    continue                    # something solid that way: the ball can't go there
                if zn is None:
                    if step <= 0.25:            # it really rolls off this way
                        return None
                    continue                    # a coarse step jumped past a rim: look closer
                if zn < z - 1e-4 and (best is None or zn < best[2]):
                    best = (x + dx * step, y + dy * step, zn)
            if best:
                x, y, z = best
            else:
                step /= 2
        return x, y, z

    def ring_world_ok(self, pts, s):
        return all(float(np.min(p.dist(pts, s))) >= RWS - TOL for p in self.prisms)

    def a_max(self):
        """the real fold limit of a ring on M (against the real strip, plate, beam)"""
        z = m_rings(0.0)[1]
        a = 0.0
        while a < 95 and self.ring_world_ok(ring_pts("M", self.xm, z, a + 0.25), 0.0):
            a += 0.25
        return a

    def cup(self, side):
        """where a ball rests in a ring of this side: (x, y, height above the ring)"""
        z = (m_rings(0.0) if side == "M" else f_rings())[1]
        pts = ring_pts(side, self.xface[side], z, 0)
        r = self.rest(XC, PIV[side] + SY[side] * (RX + 4), z + 15, 0.0, [pts], step=1.0)
        return (r[0], r[1], r[2] - z) if r else None

    def run(self, steps=24, log=print):
        """quasi-static: each frame, rings fold the least that clears what drives them (the other side's rings on
        this stroke, a ball they are over) and balls settle on the rings as they now stand; repeat until still"""
        cf = self.cup("F")
        fz = f_rings()
        balls = [dict(id=i, x=cf[0], y=cf[1], z=cf[2] + z) for i, z in enumerate(fz)]
        nid, over, frames = len(balls), set(), []
        ss = list(np.linspace(-S / 2, S / 2, steps + 1)) + list(np.linspace(S / 2, -S / 2, steps + 1))[1:]
        amax = self.a_max()
        ang = {}
        for i, s in enumerate(ss):
            up = i <= steps
            if i == steps + 1:
                top = m_rings(S / 2)[-1] + 5
                balls = [b for b in balls if b["z"] < top]
                balls.append(dict(id=nid, x=cf[0], y=cf[1], z=cf[2] + fz[0]))   # by hand in the test
                nid += 1
            zpiv = {("M", k): z for k, z in enumerate(m_rings(s))}
            zpiv.update({("F", k): z for k, z in enumerate(fz)})
            ang = {k: ang.get(k, 0.0) for k in zpiv}
            pts_of = lambda k, a: ring_pts(k[0], self.xface[k[0]], zpiv[k], a)

            def hits(pts, b, extra=0.0):
                return np.min(np.linalg.norm(pts - np.array([b["x"], b["y"], b["z"]]), axis=1)) < R + RWS - TOL + extra
            yielder = "F" if up else "M"
            jam = []
            for it in range(8):
                cur = {k: pts_of(k, ang[k]) for k in zpiv}
                # a ring meeting a ball whose centre is below the ring's pivot is over it
                for k in zpiv:
                    for b in balls:
                        if (k, b["id"]) not in over and zpiv[k] >= b["z"] - 1.0 and hits(pts_of(k, 0.0), b):
                            over.add((k, b["id"]))
                # rings: least fold (from level) clear of what drives them
                new = {}
                order = [k for k in zpiv if k[0] != yielder] + [k for k in zpiv if k[0] == yielder]
                for k in order:
                    others = [pts_of(o, new[o]) for o in new if o[0] != k[0]] if k[0] == yielder else []
                    a = 0.0
                    while True:
                        p = pts_of(k, a)
                        bad = any(hits(p, b) for b in balls if (k, b["id"]) in over) or any(
                            np.min(np.linalg.norm(p[:, None, :] - o[None, :, :], axis=2)) < 2 * RWS - TOL for o in others)
                        if not bad:
                            break
                        if a >= amax:
                            jam.append(f"{k[0]}{k[1]} can't fold clear")
                            break
                        a = min(amax, a + 0.5)
                    # a ring only falls back by SWINGING: from where it stands, down toward that least fold, stopping
                    # at the first angle its path would hit a ball (the old solve jumped 58.5 -> 0 through the ball:
                    # the validation session's MuJoCo run, confirmed here, ring F1 path -10.2 mm at s +28)
                    a_prev = ang[k]
                    if a < a_prev:
                        aa = a_prev
                        while aa > a:
                            nxt = max(a, aa - 0.5)
                            if any(hits(pts_of(k, nxt), b) for b in balls):
                                break
                            aa = nxt
                        a = aa
                    new[k] = a
                moved = max(abs(new[k] - ang[k]) for k in zpiv)
                ang = new
                cur = {k: pts_of(k, ang[k]) for k in zpiv}
                # balls settle on the rings they are not under, as the rings stand now
                bm = 0.0
                for b in balls:
                    sup = [cur[k] for k in zpiv if (k, b["id"]) not in over and zpiv[k] < b["z"] - 0.5]
                    r = self.rest(b["x"], b["y"], b["z"], s, sup)
                    if r is None:
                        jam.append(f"ball {b['id']} falls")
                        continue
                    bm = max(bm, abs(r[0] - b["x"]) + abs(r[1] - b["y"]) + abs(r[2] - b["z"]))
                    b["x"], b["y"], b["z"] = r
                for k, bid in list(over):
                    b = next((bb for bb in balls if bb["id"] == bid), None)
                    if b is None or not hits(pts_of(k, 0.0), b, 0.05):
                        over.discard((k, bid))
                if moved < 1e-9 and bm < 0.05:
                    break
            else:
                jam.append("did not settle")
            # final ring angles for the settled balls
            cur = {k: (ang[k], pts_of(k, ang[k])) for k in zpiv}
            frames.append(dict(i=i, s=float(s), up=up, balls=[(b["id"], b["x"], b["y"], b["z"]) for b in balls],
                               rings={f"{k[0]}{k[1]}": (zpiv[k], ang[k]) for k in ang}, jam=sorted(set(jam)),
                               over=sorted(f"{k[0]}{k[1]}>{bid}" for k, bid in over),
                               checks=self.check(s, cur, balls)))
            log(f"frame {i:2d} s {s:+6.2f} {'up' if up else 'dn'} it {it}  worst {frames[-1]['checks'][0]} "
                f"{' '.join(frames[-1]['jam'])}")
        return frames, amax, cf

    def check(self, s, ang, balls):
        """every pair, real geometry: returns (worst [clearance, what], all minima)"""
        res = []
        for k, (a, pts) in ang.items():
            d, who = self.min_part(pts, s)
            res.append((d - RWS, f"ring {k[0]}{k[1]} - {who}"))
        keys = list(ang)
        for i1 in range(len(keys)):
            for i2 in range(i1 + 1, len(keys)):
                if keys[i1][0] != keys[i2][0]:
                    d = np.min(np.linalg.norm(ang[keys[i1]][1][:, None, :] - ang[keys[i2]][1][None, :, :], axis=2))
                    res.append((d - 2 * RWS, f"ring {keys[i1][0]}{keys[i1][1]} - ring {keys[i2][0]}{keys[i2][1]}"))
        for b in balls:
            c = np.array([[b["x"], b["y"], b["z"]]])
            d, who = self.min_part(c, s)
            res.append((d - R, f"ball {b['id']} - {who}"))
            for k, (a, pts) in ang.items():
                d = np.min(np.linalg.norm(pts - c, axis=1))
                res.append((d - R - RWS, f"ball {b['id']} - ring {k[0]}{k[1]}"))
        for i1 in range(len(balls)):
            for i2 in range(i1 + 1, len(balls)):
                d = math.dist((balls[i1]["x"], balls[i1]["y"], balls[i1]["z"]), (balls[i2]["x"], balls[i2]["y"], balls[i2]["z"]))
                res.append((d - 2 * R, f"ball {balls[i1]['id']} - ball {balls[i2]['id']}"))
        res.sort()
        worst = res[0]
        cats = {}
        for c, w in res:
            a, b = w.split(" - ")
            cat = a.split()[0] + "-" + ("ring" if b.startswith("ring") else "ball" if b.startswith("ball") else "part")
            key = cat + (" (contact)" if c < 0.05 else " (gap)")
            if key not in cats or c < cats[key][0]:
                cats[key] = (round(float(c), 2), w)
        return [round(float(worst[0]), 2), worst[1]], [(round(float(c), 2), w) for c, w in res if c < 0.5], cats


def report(frames, amax, cf, sim):
    lines = ["# Ring lift, offset layout: step-through collision check", "",
             f"Real geometry (the cut outlines, a 2020 with ASSUMED slot {OPEN}/{LIP}/{CAV_W}/{DEPTH}), lane {W}, pitch {P}, "
             f"stroke {S}, ring {D} x {WIRE}. Fold limit on the real parts: {amax:.2f} deg. A ball in a ring: "
             f"{cf[1] - FACE['F']:.2f} off F's wall, {cf[0] - XC:+.2f} across from the rings' line, "
             f"{cf[2]:.2f} above the ring.", "",
             "A clearance is the gap between surfaces; contacts that carry load (a ball in its ring, a ring on its "
             "rest edge, a ring's wire in its notch) read about 0. Negative = overlap.", "",
             "| frame | s | M | worst clearance | between | largest fold | jams |", "|---|---|---|---|---|---|---|"]
    for f in frames:
        fold = max(a for (z, a) in f["rings"].values())
        lines.append(f"| {f['i']} | {f['s']:+.1f} | {'up' if f['up'] else 'down'} | {f['checks'][0][0]:+.2f} | "
                     f"{f['checks'][0][1]} | {fold:.1f} | {'; '.join(f['jam']) or '-'} |")
    cat = {}
    for f in frames:
        for k, (c, w) in f["checks"][2].items():
            if k not in cat or c < cat[k][0]:
                cat[k] = (c, w, f["i"])
    lines += ["", "Smallest clearance over the whole cycle, by kind (contact = under 0.05, a part carrying load or "
              "resting on a stop; gap = nothing touching, the near misses):", "", "| kind | clearance | between | frame |",
              "|---|---|---|---|"]
    for k in sorted(cat):
        lines.append(f"| {k} | {cat[k][0]:+.2f} | {cat[k][1]} | {cat[k][2]} |")
    drops = []
    for f0, f1 in zip(frames, frames[1:]):
        b0 = {b[0]: b for b in f0["balls"]}
        for b in f1["balls"]:
            if b[0] in b0:
                dz = b[3] - b0[b[0]][3]
                exp = (m_rings(f1["s"])[0] - m_rings(f0["s"])[0])
                if dz < -0.5 and abs(dz - exp) > 0.5:          # not just riding M down
                    drops.append(f"- frame {f0['i']} to {f1['i']}: ball {b[0]} drops {-dz:.1f}, moves {b[1] - b0[b[0]][1]:+.1f} "
                                 f"across and {b[2] - b0[b[0]][2]:+.1f} front-back")
    lines += ["", "Hand-over drops (a ball rolling off a tilting ring into the other cup):", ""] + (drops or ["- none"])
    bad = [(f["i"], c) for f in frames for c in f["checks"][1] if c[0] < -0.05]
    lines += ["", f"Overlaps below -0.05 mm: {len(bad)}"]
    for i, c in bad[:40]:
        lines.append(f"- frame {i}: {c[1]} {c[0]:+.2f}")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- fidelity: do the cut parts fit each other and the beam?
def fidelity():
    """checks on the outlines themselves (not the simulation); returns [(ok, text)]"""
    out = []
    strips, (pz0, pz1, plate) = face_outlines(f_rings())
    j = max(range(len(strips)), key=lambda i: strips[i][1] - strips[i][0])
    z0, z1, so = strips[j]
    rr = segments(f_rings())[j][2]
    # strip body in the slot: two layers in the opening, body depth = slot depth
    out.append((2 * T <= OPEN - 0.3, f"two strip layers {2 * T:.2f} thick in a {OPEN} slot opening ({OPEN - 2 * T:.2f} play)"))
    out.append((CAV_BOT >= 2 * T + 0.2, f"slot bottom {CAV_BOT} wide (assumed) takes both layers {2 * T:.2f}: the strip reaches the bottom"))
    out.append((beam_section().geom_type == "Polygon", "2020 outline is one piece (corners tied to the core)"))
    body = so.intersection(box(0, 0, DEPTH, z1 - z0))
    out.append((abs(body.bounds[2] - DEPTH) < 1e-6, f"strip body {body.bounds[2]:.2f} deep for a {DEPTH} slot: bottom edge on the slot bottom, top flush with the face"))
    # every tab passes through a plate slot with clearance, and only tabs reach past the face
    proud = so.intersection(box(DEPTH + 0.01, -1, 99, 999))
    for g in getattr(proud, "geoms", [proud]):
        zc = (g.bounds[1] + g.bounds[3]) / 2 + z0 - pz0
        hole = [h for h in plate.interiors if Polygon(h).contains(Point(0, zc))]
        if not hole:
            out.append((False, f"tab at z {zc + pz0:.1f}: no plate opening"))
            continue
        hp = Polygon(hole[0])
        need = box(-T, g.bounds[1] + z0 - pz0, T, g.bounds[3] + z0 - pz0)
        clr = hp.exterior.distance(need) if hp.contains(need) else -need.difference(hp).area
        out.append((clr > 0.05, f"tab {g.bounds[3] - g.bounds[1]:.2f} long, {g.bounds[2] - DEPTH:.2f} proud at z {zc + pz0:.1f} "
                    f"through the plate: {clr:.2f} clearance"))
    # the locating tab is flush with the plate surface, the ring tabs stand proud; plate holds the strip:
    # solid plate over the slot opening between tabs
    cover = box(-OPEN / 2, 0, OPEN / 2, pz1 - pz0).difference(plate)
    open_len = sum(c.bounds[3] - c.bounds[1] for c in getattr(cover, "geoms", [cover])) if not cover.is_empty else 0.0
    out.append((True, f"plate covers the slot except at the tab slots and windows: {open_len:.1f} of {pz1 - pz0:.1f} open"))
    # notch measured on the cut outline: the wire at the strip faces must clear the bridge
    r = rr[0] - z0
    notch = box(0, r - 5, DEPTH + RING_TAB_TOP + 1, r + 5).difference(so)
    ntop = max(g.bounds[2] for g in getattr(notch, "geoms", [notch]) if g.bounds[1] > r - 2 and g.bounds[3] < r + 2) - DEPTH
    wire = XP + BOW + RW
    out.append((ntop - wire > 0.1, f"notch reaches {ntop:.2f} past the face; the wire at the strip faces reaches {wire:.2f} "
                f"({ntop - wire:.2f} clear); bridge {RING_TAB_TOP - ntop:.2f}"))
    a, b = land()
    out.append((b - a >= HEAD_D + 2 * HEAD_MARGIN, f"land between ring windows {b - a:.2f} for a {HEAD_D} head + "
                f"{HEAD_MARGIN} each side (pitch {P}): centre M5 at the strip joint"))
    up, dn = tnut_gap()
    c = strip_cover()
    out.append((c >= COVER_MIN, f"at each screw the strips stop {up:.2f} above and {dn:.2f} below it (a {NUT_L:.0f} T-nut, "
                f"its hole {HOLE_OFFSET} +- {MEAS_TOL} from an end, short side up); the screw sits {screw_shift():.2f} above the land's "
                f"middle, leaving {c:.2f} of plate land over each strip end (want >= {COVER_MIN})"))
    for (pz_0, pz_1, sp), sg in zip(strips, segments(f_rings())):
        proud = sp.intersection(box(DEPTH + 0.01, -1, 99, 999))
        pins = []
        for g in getattr(proud, "geoms", [proud]):
            lo_z, hi_z = g.bounds[1] + pz_0, g.bounds[3] + pz_0
            for rr_ in sg[2]:
                if lo_z <= rr_ - TAB_DN + 0.01 and hi_z >= rr_ + WIN_Z1 - STEP_CLR - 0.01:
                    pins.append(rr_)
        pinned = bool(pins) or bool(sg[3])
        out.append((pinned, f"strip piece z {pz_0:.1f}..{pz_1:.1f} ({len(sg[2])} ring): pinned along the beam by "
                    + ("its locating tab" if sg[3] else "its tab and step between the tab slot's bottom edge and the "
                       f"window's top edge ({SLOT_CLR} / {STEP_CLR} clear)" if pins else "NOTHING")))
    lig = ligament(so, r)
    out.append((lig >= LIGAMENT_MIN, f"thinnest wood around the notch {lig:.2f} (from the notch to the tab's free edge; "
                f"want >= {LIGAMENT_MIN})"))
    out.append((NOTCH_W / 2 - RW - BOW * math.sin(math.radians(81)) > 0.03,
                f"notch {NOTCH_W:.2f} wide for a {WIRE} wire that rises {BOW * math.sin(math.radians(81)):.2f} at the strip faces when folded"))
    # ring sits on the window's bottom edge, which is the plate (not the strip): the rest stop
    out.append((True, f"ring rests on the window's bottom edge (the plate), {abs(WIN_Z0):.3f} below the pivot = wire radius"))
    return out


def ligament(so, r):
    """smallest distance from the notch (in the proud tab) to the strip's free edge, the face line excluded"""
    from shapely.geometry import LineString
    notch = box(DEPTH, r - NOTCH_W / 2, DEPTH + NOTCH_TOP, r + NOTCH_W / 2)
    edge = so.exterior.difference(notch.buffer(0.01))
    edge = edge.intersection(box(DEPTH + 0.05, r - 20, 99, r + 20))       # free edges above the face, near this ring
    return float(notch.distance(edge))


def strip_kinds(rings):
    """the distinct strip outlines of a plate: [(name, outline, count per layer)]; named by their rings and, for the
    plate's end pieces, which end they sit at"""
    kinds = []
    strips = face_outlines(rings)[0]
    segs = segments(rings)
    for i, ((z0, z1, so), sg) in enumerate(zip(strips, segs)):
        for k in kinds:
            if k[1].symmetric_difference(so).area < 1e-6:
                k[2] += 1
                break
        else:
            end = "_bottom" if i == 0 else "_top" if i == len(strips) - 1 else ""
            kinds.append([f"strip_{len(sg[2])}{end}", so, 1])
    return [tuple(k) for k in kinds]


def gcode_parts(check_roundtrip=True, write=True):
    sys.path.insert(0, str(HERE.parent))
    from laser_parts import gcode  # noqa: F401  (puts quickcut on the path)
    import quickplate
    _, (pz0, pz1, plate) = face_outlines(f_rings())
    kinds = strip_kinds(f_rings())
    km = strip_kinds(m_rings(0.0))
    _, (_, _, pm) = face_outlines(m_rings(0.0))
    assert len(km) == len(kinds) and all(a[1].symmetric_difference(b[1]).area < 1e-6 for a, b in zip(kinds, km)), "M and F strips differ"
    assert pm.symmetric_difference(plate).area < 1e-6, "M and F plates differ"
    pdir = HERE.parent / "parts" / "ring_test"
    pdir.mkdir(parents=True, exist_ok=True)
    for old in pdir.glob("strip*.json"):
        old.unlink()
    files = {"plate": quickplate.save_part(pdir / "plate.json", plate, name="plate")}
    counts = {"plate": 1}
    for name, g, n in kinds:
        files[name] = quickplate.save_part(pdir / f"{name}.json", g, name=name)
        counts[name] = 2 * n                         # two ply layers
    if check_roundtrip:
        for k, f in files.items():
            g = plate if k == "plate" else next(g for nm, g, _ in kinds if nm == k)
            assert quickplate.load_part(f).geom.symmetric_difference(g).area < 1e-6, f"{k} part file differs from the outline"
    (pdir / "kit.json").write_text(json.dumps({k: counts[k] for k in files}))      # per face
    out = []
    if write:                                        # the test section: 4 faces (M both sides, F x 2)
        lst = [files[k] for k in files for _ in range(4 * counts[k])]
        out = quickplate.plate(lst, (300, 290), "ply3", HERE.parent / "gcode", "ringtest", verbose=False)
    return out, files, counts


# ---------------------------------------------------------------- SCAD from the same outlines and the simulated frames
def _poly(g):
    pts, paths = [], []
    for ring in [g.exterior] + list(g.interiors):
        c = list(ring.coords)[:-1]
        paths.append(list(range(len(pts), len(pts) + len(c))))
        pts += [[round(x, 4), round(y, 4)] for x, y in c]
    return f"polygon({json.dumps(pts)}, {json.dumps(paths)});"


def write_scad(frames, path):
    prisms, xm, xf = world()
    L = ["// ring lift TEST SECTION, generated by ring_test.py from the cut outlines and the simulated frames. Do not edit.",
         "FRAME = 0;  // -D FRAME=n",
         "HIDE_PLATES = 0; HIDE_BEAMS = 0; HIDE_BALLS = 0; LEFT = 1;", f"$fn = 40;"]
    L.append(f"NF = {len(frames)};")
    L.append("FS = " + json.dumps([round(f["s"], 3) for f in frames]) + ";")
    keys = [f"M{k}" for k in range(NK)] + [f"F{k}" for k in range(NK)]
    L.append("FA = " + json.dumps([[round(f["rings"][k][1], 2) for k in keys] for f in frames]) + ";")
    L.append("FB = " + json.dumps([[[b[0], round(b[1], 3), round(b[2], 3)] for b in f["balls"]] for f in frames]) + ";")
    bad = []
    for f in frames:
        names = set()
        for c, w in f.get("near", []):
            if c < -0.05:
                names.update(x.strip() for x in w.split(" - "))
        bad.append(sorted(names))
    L.append("FBAD = " + json.dumps(bad) + ";  // parts in an overlap this frame (red)")
    L.append(f"MZ = [{', '.join(f'{z:.3f}' for z in m_rings(0.0))}]; FZ = [{', '.join(f'{z:.3f}' for z in f_rings())}];")
    L.append(f"XM = {xm}; XF = {xf}; XP = {XP}; RHO = {RHO}; RW = {RW}; R = {R};")
    L.append("""
function s() = FS[FRAME];
function isbad(n) = len(search([n], FBAD[FRAME])) > 0 && search([n], FBAD[FRAME])[0] != [];
module ring(xface, sx, z, a, name) {
    color(isbad(name) ? "red" : (sx > 0 ? "goldenrod" : "darkorange"))
    translate([xface + sx * XP, 0, z]) rotate([0, -sx * a, 0]) scale([sx, 1, 1])
        translate([RHO, 0, 0]) rotate_extrude($fn = 64) translate([RHO, 0]) circle(RW, $fn = 16);
}
module prism(m, w0, w1) { multmatrix(m) translate([0, 0, w0]) linear_extrude(w1 - w0) children(); }
""")
    mods = {"mpart": [], "fpart": []}
    for p in prisms:
        if p.kind == "beam" and False:
            continue
        m = [[float(p.eu[i]), float(p.ev[i]), float(p.ew[i]), float(p.o0[i])] for i in range(3)]
        col = {"beam": '"silver"', "part": '"burlywood"'}[p.kind]
        if "plate" in p.name:
            col = '[0.85, 0.7, 0.5, 0.85]'
        hide = "HIDE_BEAMS" if p.kind == "beam" else "HIDE_PLATES" if "plate" in p.name else "0"
        mods["mpart" if p.moves else "fpart"].append(
            f"  if (!{hide}) color({col}) prism({json.dumps(m)}, {p.w0}, {p.w1}) {_poly(p.poly)}  // {p.name}")
    L.append("module mparts() {\n" + "\n".join(mods["mpart"]) + "\n}")
    L.append("module fparts() {\n" + "\n".join(mods["fpart"]) + "\n}")
    L.append("""
module lane() {   // the right lane; M's beam is shared, drawn once outside
    translate([0, 0, s()]) children(0);
    children(1);
    for (k = [0:len(MZ) - 1]) ring(XM, 1, MZ[k] + s(), FA[FRAME][k], str("ring M", k));
    for (k = [0:len(FZ) - 1]) ring(XF, -1, FZ[k], FA[FRAME][len(MZ) + k], str("ring F", k));
    if (!HIDE_BALLS) for (b = FB[FRAME]) color(isbad(str("ball ", b[0])) ? "red" : (b[0] >= 4 ? "deepskyblue" : "steelblue"))
        translate([b[1], 0, b[2]]) sphere(R, $fn = 32);
}
lane() { mparts(); fparts(); }
if (LEFT) mirror([1, 0, 0]) lane() { mparts(); fparts(); }
""")
    Path(path).write_text("\n".join(L) + "\n")


def main():
    out_dir = HERE.parent / "parts" / "walls"
    out_dir.mkdir(parents=True, exist_ok=True)
    sim = Sim()
    steps = next((int(a.split("=")[1]) for a in sys.argv if a.startswith("--steps=")), 24)
    frames, amax, cf = sim.run(steps=steps)
    rep = report(frames, amax, cf, sim)
    if any(k in os.environ for k in ("WIRE_SIM", "RING_D_SIM", "STROKE_SIM", "B_SIM", "D_FLAT_M")):     # a sensitivity run: parts as cut, another wire/ring
        tag = f"_w{2 * RWS:.2f}_d{D_SIM:.2f}" + (f"_s{S:.0f}" if "STROKE_SIM" in os.environ else "") + (f"_b{B:.1f}" if "B_SIM" in os.environ else "") + (f"_D{D_FLAT_M:g}" if D_FLAT_M else "")
        (HERE.parent / "parts" / "walls" / f"frames{tag}.json").write_text(json.dumps(
            [dict(i=f["i"], s=f["s"], balls=f["balls"], jam=f["jam"]) for f in frames]))
        (HERE / f"WALLS_CHECK{tag}.md").write_text(f"Sensitivity: parts cut for a {WIRE} wire and {D} ring; simulated with a "
                                                   f"{2 * RWS:.2f} wire, ring {D_SIM:.2f} on its centreline.\n\n" + rep)
        print(rep.splitlines()[2])
        print("\n".join(l for l in rep.splitlines() if l.startswith("- ") or l.startswith("Overlaps")))
        return
    (HERE / "WALLS_CHECK.md").write_text(rep)
    (out_dir / "frames.json").write_text(json.dumps(
        [dict(i=f["i"], s=f["s"], up=f["up"], balls=f["balls"], rings=f["rings"], worst=f["checks"][0], jam=f["jam"],
              cats=f["checks"][2], near=f["checks"][1]) for f in frames]))
    write_scad_walls(json.loads((out_dir / "frames.json").read_text()), HERE / "wall_lift.scad")
    print(rep.splitlines()[2])
    print("\n".join(l for l in rep.splitlines() if l.startswith("- ") or l.startswith("Overlaps")))




# ---------------------------------------------------------------- SCAD of the walls layout, from the same outlines and frames
def write_scad_walls(frames, path):
    prisms, xm, xf = world()
    keys = [f"M{k}" for k in range(NK)] + [f"F{k}" for k in range(NK)]
    L = ["// rings on the walls: generated by wall_test.py from the cut outlines and the simulated frames. Do not edit.",
         "FRAME = 0;", "HIDE_WALLS = 0; HIDE_FRONT = 0; HIDE_BACK = 0; HIDE_STRIPS = 0; HIDE_BEAMS = 0; HIDE_BALLS = 0; LEFT = 1;", "$fn = 40;",
         f"NF = {len(frames)};",
         "FS = " + json.dumps([round(f["s"], 3) for f in frames]) + ";",
         "FA = " + json.dumps([[round(f["rings"][k][1], 2) for k in keys] for f in frames]) + ";",
         "FB = " + json.dumps([[[b[0], round(b[1], 3), round(b[2], 3), round(b[3], 3)] for b in f["balls"]]
                               for f in frames]) + ";",
         f"MZ = {json.dumps(m_rings(0.0))}; FZ = {json.dumps(f_rings())};",
         f"XC = {XC}; PIVM = {PIV['M']}; PIVF = {PIV['F']}; RHO = {RHO}; RW = {RW}; R = {R};",
         """
function s() = FS[FRAME];
module ring(piv, sy, z, a, col) {   // back wire along x through (XC, piv, z), reaching sy in y, folded a up
    e = [0, sy * cos(a), sin(a)];
    n = [0, -e[2], e[1]];
    c = [XC, piv, z] + RHO * e;
    color(col) multmatrix([[1, e[0], n[0], c[0]], [0, e[1], n[1], c[1]], [0, e[2], n[2], c[2]]])
        rotate_extrude($fn = 64) translate([RHO, 0]) circle(RW, $fn = 16);
}
module prism(m, w0, w1) { multmatrix(m) translate([0, 0, w0]) linear_extrude(w1 - w0) children(); }
"""]
    cols = {"beam": '"silver"', "wall": "[0.86, 0.72, 0.5]", "part": '"teal"'}
    mods = {True: [], False: []}
    for p in prisms:
        m = [[float(p.eu[i]), float(p.ev[i]), float(p.ew[i]), float(p.o0[i])] for i in range(3)]
        hide = ("HIDE_BEAMS" if p.kind == "beam" else "HIDE_STRIPS" if p.kind == "part" else
                "(HIDE_WALLS || HIDE_FRONT)" if p.name.startswith("F wall") else "(HIDE_WALLS || HIDE_BACK)")
        col = cols[p.kind]
        if "outer" in p.name:
            col = "[0.76, 0.6, 0.42]"
        mods[p.moves].append(f"  if (!{hide}) color({col}) prism({json.dumps(m)}, {p.w0}, {p.w1}) {_poly(p.poly)}  // {p.name}")
    L.append("module mparts() {\n" + "\n".join(mods[True]) + "\n}")
    L.append("module fparts() {\n" + "\n".join(mods[False]) + "\n}")
    L.append("""
module lane() {
    translate([0, 0, s()]) mparts();
    fparts();
    for (k = [0:len(MZ) - 1]) ring(PIVM, -1, MZ[k] + s(), FA[FRAME][k], "darkorange");
    for (k = [0:len(FZ) - 1]) ring(PIVF, 1, FZ[k], FA[FRAME][len(MZ) + k], "goldenrod");
    if (!HIDE_BALLS) for (b = FB[FRAME]) color(b[0] >= 4 ? "deepskyblue" : "steelblue") translate([b[1], b[2], b[3]]) sphere(R, $fn = 32);
}
lane();
if (LEFT) mirror([1, 0, 0]) lane();
""")
    Path(path).write_text("\n".join(L) + "\n")
    return path


# ---------------------------------------------------------------- cut parts, one 200 section (the walls tile the lift)
SEC = NK * P                    # 200: 4 rings
SEC_RINGS = [P / 2 + k * P for k in range(NK)]     # rings 25, 75, 125, 175 up a section: joints midway between rings
M3_HOLE, M5_HOLE = 3.4, 5.2
HC_CLR = 3.0                    # honeycomb this far off voids, the strip, holes and the wall's edges


def _lanes(side):
    """ring column x for each lane this wall carries (F's: its own lane; M's: both)"""
    return [XC] if side == "F" else [-XC, XC]


def wall_part(side, ply, hc=False):
    """one ply of one wall section in (x, z): voids (inner ply), M3s for the strip, M5s into the beam (+ honeycomb if hc)"""
    x0, x1 = (10 - EDGE_IN, 10 + W + 20) if side == "F" else (-(10 + W + EDGE_IN), 10 + W + EDGE_IN)
    g = box(x0, 0, x1, SEC)
    voids, keep = [], []
    for xc in _lanes(side):
        for r in SEC_RINGS:
            v = void_shape(xc, r)
            keep.append(v.buffer(HC_CLR, join_style=2))
            voids.append(v if ply == "inner" else outer_window(xc, r))
            voids.append(view_rect(xc, r))
        voids += [hex_window(xc, a, b) for a, b in hex_zones(SEC_RINGS)]
        keep.append(strip_part(local=False, xc=xc).buffer(HC_CLR, join_style=2))
    holes = [Point(xc, zl).buffer(M3_HOLE / 2, 24) for xc in _lanes(side) for zl in _strip_screws()]
    xb = 10 + W + 10 if side == "F" else 0.0
    holes += [Point(xb, z).buffer(M5_HOLE / 2, 32) for z in (P, SEC - P)]
    keep += [h.buffer(HC_CLR) for h in holes]
    cells = []
    for xc in (_lanes(side) if hc else []):
        area = box(xc - W / 2 + HC_CLR, HC_CLR, xc + W / 2 - HC_CLR, SEC - HC_CLR).difference(unary_union(keep))
        for c in honeycomb(xc - W / 2, xc + W / 2, -10, SEC + 10):
            c = c.intersection(area)
            c = c.buffer(-1.5, join_style=2).buffer(1.5, join_style=2)     # opening: no tails or slivers under 3 wide
            for piece in getattr(c, "geoms", [c]):
                if piece.geom_type == "Polygon" and piece.area > 20:
                    cells.append(piece)
    return g.difference(unary_union(voids + holes + cells))


def _strip_screws():
    return list(STRIP_SCREWS)


def strip_part(local=True, xc=0.0):
    """the retaining strip for one section in (x, z): STRIP_W at the rings, STRIP_LAND_W at the screws"""
    pieces = [box(xc - STRIP_W / 2, 0, xc + STRIP_W / 2, SEC)]
    holes = []
    for zl in _strip_screws():
        pieces.append(box(xc - STRIP_LAND_W / 2, zl - STRIP_LAND_L / 2, xc + STRIP_LAND_W / 2, zl + STRIP_LAND_L / 2))
        holes.append(Point(xc, zl).buffer(M3_HOLE / 2, 24))
    g = unary_union(pieces).intersection(box(-99, 0, 99, SEC))
    return g.difference(unary_union(holes)) if local else g


def wall_parts():
    return {"fwall_in": wall_part("F", "inner"), "fwall_out": wall_part("F", "outer"),
            "mwall_in": wall_part("M", "inner"), "mwall_out": wall_part("M", "outer"), "wstrip": strip_part(),
            "ftie": back_tie(), "mend": m_end()}



TIE_W, TIE_HOLE, TIE_N = 40.0, 5.0, 4      # Alex: 40 wide strips across F's backs, 2 M5 into each F, ~4 along F


def back_tie():
    """a strip across both F's back faces (x, z): 2 M5s into each F's back slot (at F's centre line),
    20 apart; keeps the F's from pulling apart. Clears M's wall by F's back - M's wall back"""
    xf = 10 + W + 10                       # F's centre line (its back slot)
    n = round(2 * xf / 20.0)               # ~20 grid (Alex: a leftover's worth of utility), hitting both F slots
    holes = [Point(-xf + i * 2 * xf / n, z).buffer(TIE_HOLE / 2, 48) for i in range(n + 1) for z in (10.0, 30.0)]
    return box(-(xf + 10), 0, xf + 10, TIE_W).difference(unary_union(holes))


# cap notches. A wall edged into one of M's slots rides on a slot side and, whenever M shifts across, on the slot floor
# (the F walls' edges on M's floors are what locate M across), so anything of the cap inside the slot's channel, or
# past the cap's face in it, catches. So:
#   width: the slot opening (OPEN, ASSUMED 6.2; 6.0-6.5 on common 2020) + 0.9 each side for the cap's registration on
#          its screws, kerf and profile tolerance: 8.0. That and the depth cut the cap's four corners off; they
#          carried nothing.
#   depth: the slot floor (DEPTH, ASSUMED 6.1) + 0.4: 6.5. That leaves each M5 hole a 1.0 ring on its three outside
#          sides; the load (the two 2020s parting or sliding) goes hole to hole through the middle, which is solid.
#   screws: no head fits: the floor is 3.9 from the bore's centre, an M5 socket head reaches 4.25, a nut 4.6. So M5
#          grub screws, M5 x 8 (5.4 in the bore, flush with the cap): pins that hold the 2020s in line, the cap a snug
#          fit on them (a drop of glue keeps it on).
CAP_NOTCH_W = 8.0
CAP_NOTCH_D = DEPTH + 0.4


def m_end():
    """M's end cap (Alex): 20 x 40 on each end of M's 2040, an M5 into each 2020's centre bore, so the two 2020s
    stay together without drilling (the bores are tapped, or take a thread-forming screw). A notch at each of the six
    outside slots, so a double-ply wall edged into one can slide past the cap"""
    holes = [Point(10.0, y).buffer(TIE_HOLE / 2, 48) for y in (10.0, 30.0)]
    w, d = CAP_NOTCH_W / 2, CAP_NOTCH_D
    notches = [box(-1, y - w, d, y + w) for y in (10.0, 30.0)] + [box(20 - d, y - w, 21, y + w) for y in (10.0, 30.0)]
    notches += [box(10 - w, -1, 10 + w, d), box(10 - w, 40 - d, 10 + w, 41)]
    g = box(0, 0, 20, 40).difference(unary_union(notches))
    g = max(getattr(g, "geoms", [g]), key=lambda p: p.area)     # notches this deep cut the four corners off: drop them
    return g.difference(unary_union(holes))


TIE_CLR = (F_Y0 + 40) - (M_WALL[1])      # F's back face to M wall's back face


if __name__ == "__main__":
    main()
