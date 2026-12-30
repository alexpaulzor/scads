#!/usr/bin/env python3
"""Two-ball magnet END CAP for a 2020 lever arm (Alex /makeit 2026-12-30).

Fits the very end of the 2020. All plies lie flat, parallel to the beam's two faces that face toward/away from F:
  C  front ply on the beam's F-side face (2 x M5.0 into its slot)   <- the balls sit in its two 12 cups
  S  0..3 solid spacer plies, past the beam end only (U round the beam end): set the magnet gap
  W  window plies (the rest of the 20 mm beside/past the beam end): room for the bracket, magnet, nuts, tabs
  C  the same ply again on the beam's far face (2 x M5.0 into that slot)
  -> 2 x M5.0 into each of 2 faces of the 2020; tie M5s through the whole block beside and past the beam end.
Everything behind the front ply stays inside the beam's own 20 mm: the cap costs ONE ply (2.63) toward F.
The cup hole is in EVERY layer (a ball sits on the rim of the first 12 hole and never reaches the next layer).

Magnet: either HDD bracket (A, 3 holes, no tabs; B, with end tabs). Both measured from Alex's photos (2026-12-22):
their long-span hole pair is 51.8 apart on BOTH (A 51.8, B 51.8; old trace 51.5). Holes 6.0 for M5 (Alex drills
the brackets out to 5.0): +-0.5 each covers 50.8..52.8. The hole pair runs ACROSS the arm, so the two balls (19.05
apart, touching) lie across the arm, one on each half (pole) of the arc magnet, and F strips both into a 2-deep row.
The magnet arc's centre sits 3.1..6.2 off the hole line toward the 3rd hole (A 3.1 trace / 4.3 photo, B 6.2):
cups at 4.7, +-1.5 either way is still on the 15 mm band.

Frame: u along the beam (+ past the end; the beam end is u 0), v across (beam centreline v 0).
    python3 marbles/clock/endcap2.py [--alacarte]"""
import math, sys
from pathlib import Path
from shapely.geometry import Point, Polygon, box, MultiPolygon
from shapely.affinity import rotate, translate, scale
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T = 2.63; M5 = 5.0; BR_HOLE = 6.0; CUP = 12.0; RB = 19.05 / 2; WOOD = 4.0; IN = 10.0
BEAM = 20.0; BEAM_CLR = 0.3
U0, U1, V0, V1 = -30.0, 90.0, -40.0, 40.0          # rev 3: 120 x 80 (red team: the window must be CLOSED, B needs the width)
SPAN = 51.8
U_H = 23.0                                          # bracket hole line before ROT (layout frame)
ROT = 40.0                                          # rev 2 (Alex: any angle is fine): magnet + ball row turned 40 deg -> 60 wide
CUP_OFF = 4.7                                       # cups off the hole line toward the 3rd hole
BEAM_M5 = [(-20.0, 0.0), (-6.0, 0.0)]                # rev 3: 14 apart so two 10-11 mm T-nuts fit one slot
N_FILL = 7                                          # 7 x 2.63 = 18.41 in the beam's 20 (shim 1.6 on the ties)
K_DEFAULT = 0


def tie_candidates():
    us = (U0 + IN, (U0 + U1) / 2, U1 - IN); vs = (V0 + IN, 0.0, V1 - IN)
    pts = [(u, v) for u in us for v in vs if not (u == us[1] and v == 0.0)]   # corners + edge midpoints
    pts += [(BEAM_M5[1][0], V0 + IN), (BEAM_M5[1][0], V1 - IN)]                # beside the beam, by the end
    return pts


def _ok_tie(p):
    if abs(p[1]) < BEAM / 2 + M5 / 2 + 1 and p[0] < 0: return False          # on the beam: those are BEAM_M5
    if WIN[0] - M5 / 2 - WOOD < p[0] < WIN[1] + M5 / 2 + WOOD: return False  # in/near the window
    return True


def _holes(pts, d): return [Point(p).buffer(d / 2, 64) for p in pts]


def ply_c():
    return box(U0, V0, U1, V1).difference(unary_union(_holes(CUPS, CUP) + _holes(BR, BR_HOLE) + _holes(BEAM_M5, M5) + _holes(TIES, M5)))


GUARD_W = 19.6                                       # red team: stadium slot round the 2 cups, 2 guard plies
POCKET = 10.0                                        # over the bracket-screw button heads (9.5)


def ply_g():
    a, b = CUPS
    slot = unary_union([Point(a).buffer(GUARD_W / 2, 96), Point(b).buffer(GUARD_W / 2, 96),
                        Polygon([(a[0] + (b[1] - a[1]) / math.dist(a, b) * GUARD_W / 2 * sg, a[1] - (b[0] - a[0]) / math.dist(a, b) * GUARD_W / 2 * sg) for sg in (1, -1)] +
                                [(b[0] + (b[1] - a[1]) / math.dist(a, b) * GUARD_W / 2 * sg, b[1] - (b[0] - a[0]) / math.dist(a, b) * GUARD_W / 2 * sg) for sg in (-1, 1)])])
    return box(U0, V0, U1, V1).difference(unary_union([slot] + _holes(BR, POCKET) + _holes(BEAM_M5, M5) + _holes(TIES, M5)))


def _beam(): return box(U0 - 1, -BEAM / 2 - BEAM_CLR, 0.0 + BEAM_CLR, BEAM / 2 + BEAM_CLR)


def ply_s():
    return box(U0, V0, U1, V1).difference(unary_union([_beam()] + _holes(CUPS, CUP) + _holes(BR, BR_HOLE) + _holes(TIES, M5)))


def ply_w():
    g = box(U0, V0, U1, V1).difference(unary_union([_beam(), box(WIN[0], WINV[0], WIN[1], WINV[1])] + _holes(TIES, M5) + _holes(CUPS, CUP)))
    return g


# ---- bracket outlines in this frame (for the drawing and the window check)
PX14, PY14 = 14.95, 15.0          # photo 14 (bracket A), px/mm from its inch grid
PX15, PY15 = 14.45, 14.25         # photo 15 (bracket B), px/mm (red team: local grid 14.25, not 13.8)
A_PTS = [(742, 567), (728, 1344), (1067, 981)]                  # top, bottom, lobe hole centres (px)
B_PTS = [(563, 1033), (1312, 1038), (958, 583)]                 # left, right, top
B_OUT = [(895, 560), (955, 522), (1010, 560), (1030, 640), (1290, 880), (1440, 1035), (1545, 1140), (1505, 1185),
         (1400, 1180), (1395, 1240), (1380, 1250), (1260, 1110), (1160, 1080), (960, 1010), (810, 1160), (640, 1120),
         (600, 1150), (475, 1265), (375, 1150), (490, 1050), (560, 970), (700, 880), (830, 720), (860, 620)]


def _frame(p, q, third, sx, sy):
    """px -> mm in the cap frame: hole pair p,q on v (centred), third hole on +u."""
    P = [((x) / sx, -(y) / sy) for x, y in (p, q, third)]
    mid = ((P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2)
    dv = (P[1][0] - P[0][0], P[1][1] - P[0][1]); L = math.hypot(*dv); ev = (dv[0] / L, dv[1] / L)
    eu = (-ev[1], ev[0])
    t = (P[2][0] - mid[0], P[2][1] - mid[1])
    if t[0] * eu[0] + t[1] * eu[1] < 0: eu = (-eu[0], -eu[1])
    def f(x, y):
        X, Y = x / sx - mid[0], -y / sy - mid[1]
        return (U_H + X * eu[0] + Y * eu[1], X * ev[0] + Y * ev[1])
    return f, L


def _raw_brackets():
    fa, la = _frame(A_PTS[0], A_PTS[1], A_PTS[2], PX14, PY14)
    fb, lb = _frame(B_PTS[0], B_PTS[1], B_PTS[2], PX15, PY15)
    import m_magsec as MS
    out, h = MS.bracket(0, 0, 0, pair=(0, 1)); _, h3 = MS.bracket(0, 0, 0, pair=(2,))
    # trace frame -> cap frame: holes 0,1 onto (U_H, -+SPAN/2), lobe to +u
    a0, a1, a2 = (h[0].x, h[0].y), (h[1].x, h[1].y), (h3[0].x, h3[0].y)
    mid = ((a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2); dv = (a1[0] - a0[0], a1[1] - a0[1]); L = math.hypot(*dv)
    ev = (dv[0] / L, dv[1] / L); eu = (-ev[1], ev[0])
    if (a2[0] - mid[0]) * eu[0] + (a2[1] - mid[1]) * eu[1] < 0: eu = (-eu[0], -eu[1])
    A = Polygon([(U_H + (x - mid[0]) * eu[0] + (y - mid[1]) * eu[1], ((x - mid[0]) * ev[0] + (y - mid[1]) * ev[1]) * SPAN / L) for x, y in out.exterior.coords])
    mag_a = (U_H + (0 - mid[0]) * eu[0] + (0 - mid[1]) * eu[1], (0 - mid[0]) * ev[0] + (0 - mid[1]) * ev[1])
    B = Polygon([fb(x, y) for x, y in B_OUT])
    return A, B, la, lb, mag_a


_A0, _B0, LA, LB, MAG_A = _raw_brackets()
_un = rotate(_A0, ROT, origin=(U_H, 0)).union(rotate(_B0, ROT, origin=(U_H, 0)))
DU = 5.0 + 1.5 - _un.bounds[0]                       # window plies start 5 past the beam end
DV = -(_un.bounds[1] + _un.bounds[3]) / 2              # rev 3: centre the brackets across the cap (closed window)


def place(p):
    """layout frame (hole line at u U_H, unrotated) -> cap frame"""
    t = math.radians(ROT); x, y = p[0] - U_H, p[1]
    return (U_H + DU + x * math.cos(t) - y * math.sin(t), DV + x * math.sin(t) + y * math.cos(t))


WIN = (_un.bounds[0] + DU - 1.5, _un.bounds[2] + DU + 1.5)
WINV = (_un.bounds[1] + DV - 1.5, _un.bounds[3] + DV + 1.5)
CUPS = [place((U_H + CUP_OFF, -RB)), place((U_H + CUP_OFF, RB))]
BR = [place((U_H, -SPAN / 2)), place((U_H, SPAN / 2))]
HOLE_MID = place((U_H, 0.0))
TIES = [p for p in tie_candidates() if _ok_tie(p)]


def brackets():
    return (translate(rotate(_A0, ROT, origin=(U_H, 0)), DU, DV), translate(rotate(_B0, ROT, origin=(U_H, 0)), DU, DV), LA, LB, MAG_A)


def checks():
    out = []
    A, B, la, lb, mag_a = brackets()
    out.append((abs(la - SPAN) <= 0.5 and abs(lb - SPAN) <= 0.5, f"long-span hole pair from the photos: A {la:.2f}, B {lb:.2f} (design {SPAN}; 6.0 holes take +-0.5 each)"))
    w, h = U1 - U0, V1 - V0
    out.append((w % 20 == 0 and h % 20 == 0, f"plate {w:.0f} x {h:.0f} (beam multiples)"))
    out.append((M5 == 5.0 and BR_HOLE == 6.0, "M5.0 into the beam / ties; 6.0 for the bracket (Alex)"))
    out.append((math.dist(*CUPS) >= 2 * RB - 1e-9, f"cups {math.dist(*CUPS):.2f} apart: balls touching; wood between cups {math.dist(*CUPS) - CUP:.2f}"))
    dcb = min(math.dist(c, b) for c in CUPS for b in BR) - CUP / 2 - BR_HOLE / 2
    out.append((dcb >= WOOD, f"cup to bracket hole wood {dcb:.2f}"))
    head = min(math.dist(c, b) for c in CUPS for b in BR) - RB - 4.25
    out.append((head >= 1.0, f"M5 button head (front) clears a seated ball by {head:.1f} (in the ply's plane)"))
    out.append((True, f"cups {CUP_OFF} off the hole line toward the 3rd hole (magnet arc centre: A trace {mag_a[0] - U_H:.1f} / photo 4.3, B 6.2); row turned {ROT:.0f} deg from square-across: {[tuple(round(v, 1) for v in c) for c in CUPS]}"))
    out.append((WIN[0] - BEAM_CLR >= WOOD, f"window starts {WIN[0]:.1f} past the beam end: {WIN[0] - BEAM_CLR:.1f} wood bridging the U"))
    for nm, g in (("A", A), ("B", B)):
        bu = g.bounds
        out.append((bu[0] >= WIN[0] - 0.01 and bu[2] <= WIN[1] + 0.01 and bu[1] >= WINV[0] - 0.01 and bu[3] <= WINV[1] + 0.01,
                    f"bracket {nm} u {bu[0]:.1f}..{bu[2]:.1f}, v {bu[1]:.1f}..{bu[3]:.1f} inside the CLOSED window u {WIN[0]:.1f}..{WIN[1]:.1f}, v {WINV[0]:.1f}..{WINV[1]:.1f}"))
    out.append((min(WINV[0] - V0, V1 - WINV[1]) >= WOOD, f"window side wood {min(WINV[0] - V0, V1 - WINV[1]):.1f} (no magnetized steel exposed at the sides)"))
    g = ply_g(); slot_len = math.dist(*CUPS) + GUARD_W
    out.append((g.is_valid and GUARD_W - 2 * RB > 0.2 and GUARD_W - 2 * RB < 1.0, f"guard G (2 plies): stadium slot {GUARD_W} x {slot_len:.2f}: 2 balls fill it ({GUARD_W - 2 * RB:.2f} play), nothing sits between/beside the cups"))
    out.append((2 * T > 2.75 + 1, f"guard {2 * T:.2f} deep: covers the bracket-screw button heads (2.75) in 10.0 pockets"))
    prot = 2 * RB - (RB - math.sqrt(RB ** 2 - (CUP / 2) ** 2))
    out.append((True, f"comb/wiper window above C: seated ball top {prot:.2f}, a ball lying on the guard {2 * T + 2 * RB:.2f} -> set a comb ~20 off C ({2 * T + 2 * RB - prot:.1f} window; was 2.1 without G)"))
    pk = min(math.dist(b, c) for b in BR for c in CUPS) - POCKET / 2 - GUARD_W / 2
    out.append((pk >= 2.0, f"guard: wood between a head pocket and the slot {pk:.1f}"))
    out.append((BEAM_M5[1][0] - BEAM_M5[0][0] >= 12 and BEAM_M5[1][0] + 5.5 <= -0.3, f"beam M5s {BEAM_M5[1][0] - BEAM_M5[0][0]:.0f} apart: two 11 mm T-nuts fit; the end one stops {-(BEAM_M5[1][0] + 5.5):.1f} short of the beam end"))
    out.append((all(_ok_tie(p) for p in TIES) and len(TIES) >= 6, f"{len(TIES)} tie M5s: {TIES}"))
    for nm, g in (("C", ply_c()), ("S", ply_s()), ("W", ply_w()), ("G", ply_g())):
        out.append((g.is_valid and len(getattr(g, 'geoms', [g])) == 1, f"ply {nm}: valid, {len(getattr(g, 'geoms', [g]))} piece(s)"))
    # edge wood
    allh = [(p, M5) for p in TIES + BEAM_M5] + [(p, BR_HOLE) for p in BR] + [(p, CUP) for p in CUPS]
    ew = min(min(p[0] - U0, U1 - p[0], p[1] - V0, V1 - p[1]) - d / 2 for p, d in allh)
    out.append((ew >= WOOD, f"min hole-to-edge wood {ew:.1f}"))
    farbar = U1 - WIN[1]
    out.append((farbar - M5 >= 2 * WOOD, f"far bar of the window plies {farbar:.1f} wide (tie at u {U1 - IN:.0f})"))
    for k in (0, 1, 2, 3):
        gap = (1 + k) * T - (RB - math.sqrt(RB ** 2 - (CUP / 2) ** 2))
        out.append((k < 3, f"k={k} spacer(s): ball-to-magnet-face gap {gap:.2f}; window depth {(N_FILL - k) * T:.1f}" + ("  (DON'T: ~0.65 N needed per ball at 1.9 g)" if k == 3 else "")) if k < 3 else (True, f"k=3: gap {gap:.2f}: too weak for 1.9 g (red team), don't use"))
    out.append((N_FILL * T <= BEAM, f"fillers {N_FILL} x {T} = {N_FILL * T:.2f} in the beam's {BEAM:.0f}: shim {BEAM - N_FILL * T:.2f} on the ties"))
    out.append((True, "the beam's M6 end hole is NOT used: these plies lie parallel to its axis (an end ply would need tabs)"))
    return out


def draw(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    A, B, *_ = brackets()
    fig, axs = plt.subplots(2, 2, figsize=(14, 11)); axs = axs.flat
    for a, (nm, g, note) in zip(axs, (("C (front + back) x2", ply_c(), "cups, 6.0 bracket holes, 2 M5 into the beam, ties"),
                                      ("S spacer x0..3", ply_s(), "past the beam end; sets the magnet gap"),
                                      (f"W window x{N_FILL}-k", ply_w(), "closed window: bracket + magnet + nuts + B's tabs"),
                                      ("G guard x2 (dip arm)", ply_g(), "slot fits exactly 2 balls; pockets over the bracket heads"))):
        for gg in getattr(g, "geoms", [g]):
            a.fill(*gg.exterior.xy, fc="burlywood", ec="k")
            for i in gg.interiors: a.fill(*i.xy, fc="w", ec="k")
        a.add_patch(plt.Rectangle((U0 - 5, -BEAM / 2), -U0 + 5, BEAM, fc="silver", alpha=.45, ec="gray")); a.text(U0 + 2, -3, "2020", fontsize=8)
        a.plot(*A.exterior.xy, color="b", lw=1, ls="--"); a.plot(*B.exterior.xy, color="m", lw=1, ls="--")
        for c in CUPS: a.add_patch(plt.Circle(c, RB, fill=False, ec="steelblue", lw=1.2))
        a.set_title(f"{nm}: {U1 - U0:.0f} x {V1 - V0:.0f}\n{note}", fontsize=9)
        a.set_aspect("equal"); a.set_xlim(U0 - 8, U1 + 5); a.set_ylim(V0 - 8, V1 + 8); a.grid(alpha=.3)
    list(fig.axes)[0].text(U0, V0 - 6, "blue dashed = bracket A, magenta = bracket B (from your photos); circles = the 2 balls", fontsize=8)
    fig.tight_layout(); fig.savefig(path, dpi=90)


if __name__ == "__main__":
    bad = False
    for ok, t in checks():
        print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(HERE.parent / "views" / "endcap2.png")
    if bad:
        sys.exit(1)
    if "--alacarte" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "endcap2"; out.mkdir(parents=True, exist_ok=True)
        for nm, g in (("ec2_C", ply_c()), ("ec2_S", ply_s()), ("ec2_W", ply_w()), ("ec2_G", ply_g())):
            f = quickplate.save_part(out / f"{nm}.json", g, name=nm)
            for pl in quickplate.plate([f], (300, 290), "ply3", HERE.parent / "gcode", nm, verbose=False):
                print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
