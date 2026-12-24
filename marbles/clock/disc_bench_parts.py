#!/usr/bin/env python3
"""Two-disc bench for Alex's shelf hand-off (2026-12-24). Hand-cranked: no belt yet, so turn each disc by hand.
Frame on the bench: a 2020 upright; on its +x face two SK8s (both their M5s in the one slot), rods along y.
Disc A hangs on the y- end of the lower rod, disc B on the y+ end of the upper rod; the inner faces are 40 apart.
The shelf stack bolts to the same +x face between the SK8s.

DISC (per disc, 5 ply, M3-bolted, no glue):
  - face ply (ball side, toward the 2020): 14 hole, so it holds the 608's outer race;
  - back ply: 22.2;
  - 2 hub rings: 22.2;
  - a hub cap: 14.
  The 608 (7 thick) sits in back + 2 hubs (7.89) and is caught by the face ply and the cap.
  8 HDD magnet brackets (type A, as m_magsec/f77) bolt to the back ply, magnet facing the ball:
    - their two long-span holes take M3s in RADIAL slots, so the magnet radius slides 85 +-6;
    - both holes sit well off the ball track, so the nuts on the ball face never touch a ball;
    - to weaken a magnet, put washers under the bracket.
  Crank: an M5 bolt in the hole at r 38.
SPACERS: 6 ply washers per disc, OD 13 ID 8.2, between the SK8 and the 608's inner race, set the face 20 off the
  2020's centre. Hold the outside with a shaft collar (or tape) on the rod end.
SHELF STACK: 1 wall ply against the 2020 (the strip wall, wider than the 2020 so the ball hits flat wood, not the
  extrusion's rounded edge) + 5 shelf plies.
  - Their top edge is the shelf, 1 below the ball, sloping 10 deg down toward disc B.
  - 2 M5 into the 2020's slot.
  - Strip point: ball centre x 10 + 2.63 + 9.525.
  - Set the SK8 spacing to PITCH (they slide in the slot)."""
import math, sys
from pathlib import Path
from shapely.geometry import Point, box, Polygon, LineString
from shapely.affinity import rotate, translate
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import m_magsec as MS

T = 2.63; RB = 19.05 / 2
M3, M5, BEAR, RACE = 3.0, 5.0, 22.2, 14.0
R_DISC = 119.0
RM, TRAVEL, NMAG = 85.0, 6.0, 8
HUB_R, HUB_BOLT_R = 25.0, 19.0
CRANK_R = 32.0
BR_TH = -math.degrees(math.atan2(5.6, 51.3))     # bracket turned so both holes sit on one radial line: a flipped ply only shifts the magnet sideways
SPACER = (13.0, 8.2); N_SPACER = 6
XS = 10 + T + RB                                   # ball centre at the strip point
PITCH = 2 * math.sqrt(RM ** 2 - (30 - XS) ** 2)    # rod spacing up the 2020
ZS = PITCH / 2
SHELF_W, SHELF_PLIES, TILT = 25.0, 5, 10.0       # +-12.5: ball centres sit at +-10.5; nuts on the disc faces stick 4.5 in from +-20
WALL_UP, SHELF_DOWN = 25.0, 36.0
SH_M5_Z = (-10.0, -26.0)                           # below the shelf top at the 2020's centre line


def holes_local():
    """bracket A's two long-span holes and outline, magnet at the origin, long axis radial (theta 0): +y = outward"""
    out, h = MS.bracket(BR_TH, 0, 0, pair=(0, 1))
    return out, [(p.x, p.y) for p in h]


def place(g, phi_deg, r):
    """local (x tangential, y radial out) -> disc frame, magnet at radius r, angle phi"""
    return rotate(translate(g, 0, r), phi_deg - 90, origin=(0, 0))


def disc_ply(centre_d):
    g = Point(0, 0).buffer(R_DISC, 512)
    cut = [Point(0, 0).buffer(centre_d / 2, 128)]
    out, hl = holes_local()
    for k in range(NMAG):
        phi = 90 + 45 * k
        for hx, hy in hl:
            slot = LineString([(hx, hy - TRAVEL), (hx, hy + TRAVEL)]).buffer(M3 / 2, 32)
            cut.append(place(slot, phi, RM))
    cut += [Point(HUB_BOLT_R * math.cos(math.radians(a)), HUB_BOLT_R * math.sin(math.radians(a))).buffer(M3 / 2, 32) for a in (30, 150, 270)]
    a = math.radians(90 + 22.5)
    cut.append(Point(CRANK_R * math.cos(a), CRANK_R * math.sin(a)).buffer(M5 / 2, 48))
    return g.difference(unary_union(cut))


def hub(centre_d):
    g = Point(0, 0).buffer(HUB_R, 256)
    cut = [Point(0, 0).buffer(centre_d / 2, 128)]
    cut += [Point(HUB_BOLT_R * math.cos(math.radians(a)), HUB_BOLT_R * math.sin(math.radians(a))).buffer(M3 / 2, 32) for a in (30, 150, 270)]
    return g.difference(unary_union(cut))


def spacer():
    return Point(0, 0).buffer(SPACER[0] / 2, 128).difference(Point(0, 0).buffer(SPACER[1] / 2, 64))


def shelf_ply(wall):
    """seen from +x: u = y (toward disc B +), v = z relative to the shelf top at u 0. Top slopes down toward +u."""
    s = math.tan(math.radians(TILT))
    w = SHELF_W / 2
    if wall:
        g = box(-w, -SHELF_DOWN, w, WALL_UP)
    else:
        g = Polygon([(-w, -SHELF_DOWN), (w, -SHELF_DOWN), (w, -w * s), (-w, w * s)])
    return g.difference(unary_union([Point(0, z).buffer(M5 / 2, 48) for z in SH_M5_Z]))


def parts():
    return {
        "dlb_face": (disc_ply(RACE), 2, "disc face ply (ball side), 14 centre"),
        "dlb_back": (disc_ply(BEAR), 2, "disc back ply, 608 seat, brackets bolt here"),
        "dlb_hub": (hub(BEAR), 4, "hub ring, 608 seat (2 per disc)"),
        "dlb_cap": (hub(RACE), 2, "hub cap, holds the 608"),
        "dlb_spacer": (spacer(), 2 * N_SPACER + 2, "spacer washer (6 per disc + 2 for the outside)"),
        "dlb_wall": (shelf_ply(True), 1, "shelf wall ply, against the 2020"),
        "dlb_shelf": (shelf_ply(False), SHELF_PLIES, "shelf ply"),
    }


def checks(prt):
    out = []
    face = prt["dlb_face"][0]
    bo, hl = holes_local()
    br = [place(bo, 90 + 45 * k, RM + d) for k in range(NMAG) for d in (-TRAVEL, TRAVEL)]
    ok = all(not place(bo, 90 + 45 * k, RM + d1).intersects(place(bo, 90 + 45 * (k + 1), RM + d2))
             for k in range(NMAG) for d1 in (-TRAVEL, 0, TRAVEL) for d2 in (-TRAVEL, 0, TRAVEL))
    out.append((ok, "neighbouring brackets never touch over the full slide"))
    rr = [math.hypot(hx, hy + RM) for hx, hy in hl]
    off = min(abs(r - RM) for r in rr) - TRAVEL
    out.append((off >= 8.0, f"bracket holes at r {rr[0]:.1f} / {rr[1]:.1f}: nuts stay {off:.1f} off the track (need 8: a 5.5 nut clears a 19 ball)"))
    edge = R_DISC - (max(rr) + TRAVEL + M3 / 2)
    out.append((edge >= 3.0, f"wood outside the outer slot {edge:.1f}"))
    inner = min(rr) - TRAVEL - M3 / 2 - HUB_R
    out.append((inner >= 3.0, f"inner slot clears the hub by {inner:.1f}"))
    lost = face.difference(face.buffer(-1.49, join_style=2).buffer(1.49, join_style=2))
    thin = [q for q in getattr(lost, "geoms", [lost]) if q.area > 0.5]
    out.append((not thin, f"disc ply: no wood under 3 ({len(thin)} thin)"))
    _, hl2 = holes_local()
    out.append((abs(hl2[0][0] - hl2[1][0]) < 0.2, f"bracket holes on one radial line (x {hl2[0][0]:.1f}): a flipped ply moves the magnet {2 * abs(hl2[0][0]):.1f} sideways, not off its slots"))
    out.append((SHELF_W / 2 <= 20 - 4.5 - 1, f"shelf +-{SHELF_W / 2} clears nuts/bolt tips on the disc faces (they reach +-{20 - 4.5})"))
    out.append((3 * T >= 7.0, f"608 pocket {3 * T:.2f} deep for a 7 bearing (back + 2 hubs)"))
    out.append((2 * R_DISC <= 285, f"disc {2 * R_DISC:.0f} fits the 300x290 bed"))
    sh = 10 + (SHELF_PLIES + 1) * T
    out.append((sh >= XS + 3, f"shelf reaches x {sh:.1f}, past the ball's contact at x {XS:.1f}"))
    out.append((True, f"rod spacing (SK8 to SK8) {PITCH:.1f}; shelf top at the 2020 centre {ZS - RB - 1:.1f} above the lower rod"))
    return out


def draw(prt, path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 3, figsize=(16, 6.5), gridspec_kw=dict(width_ratios=[2.2, 1, 1]))
    def fill(ax, g, c="#d4a373", **k):
        for p in getattr(g, "geoms", [g]):
            ax.fill(*p.exterior.xy, fc=c, ec="k", lw=.5, **k)
            for ri in p.interiors:
                ax.fill(*ri.xy, fc="w", ec="k", lw=.4)
    ax = axs[0]
    fill(ax, prt["dlb_back"][0])
    bo, _ = holes_local()
    for k in range(NMAG):
        b = place(bo, 90 + 45 * k, RM)
        ax.plot(*b.exterior.xy, color="0.3", ls="--", lw=.8)
        mp = place(Point(0, 0), 90 + 45 * k, RM)
        ax.plot(mp.x, mp.y, "r+", ms=8)
    ax.add_patch(plt.Circle((0, 0), RM, fill=False, ec="b", ls=":"))
    fill(ax, prt["dlb_hub"][0], "#c08850", alpha=.7)
    ax.set_title("disc BACK ply (face ply same, 14 centre) + bracket A outlines (dashed), magnet + at r85, slots +-6\n"
                 "blue = ball track; hub rings on the back; M5 crank hole at r38", fontsize=8)
    ax.set_aspect("equal")
    ax = axs[1]
    fill(ax, prt["dlb_wall"][0], "#b07040")
    fill(ax, prt["dlb_shelf"][0])
    ax.add_patch(plt.Circle((-SHELF_W / 2 + RB + 0.5, RB + 1 + (SHELF_W / 2 - RB) * math.tan(math.radians(TILT))), RB, fc="#4682b4", alpha=.4))
    ax.add_patch(plt.Circle((SHELF_W / 2 - RB - 0.5, RB + 1 - (SHELF_W / 2 - RB) * math.tan(math.radians(TILT))), RB, fc="#4682b4"))
    ax.axvspan(-10, 10, color="0.6", alpha=.2); ax.text(-9, -34, "2020", fontsize=7)
    ax.text(-19, 27, "A side", fontsize=7); ax.text(10, 27, "B side", fontsize=7)
    ax.set_title(f"SHELF from +x: wall ply (dark) + {SHELF_PLIES} shelf plies,\n{TILT:.0f} deg down toward B, 2 M5 into the slot", fontsize=8)
    ax.set_aspect("equal")
    ax = axs[2]
    ax.axis("off")
    txt = [f"{n}: x{v[1]}  {v[2]}" for n, v in prt.items()]
    txt += ["", "hardware per disc:", "  1x 608, 8 mm rod 100, SK8 + 2 M5/T-nuts", "  3x M3x16 through hub stack",
            "  2x M3 per magnet bracket (+ nuts)", "  1x M5 crank bolt", "  shaft collar (or tape) on the rod end",
            "shelf: 2x M5x20 + T-nuts", "", f"SK8 spacing (rod to rod) {PITCH:.1f}",
            "disc A on the lower rod's y- end,", "disc B on the upper rod's y+ end"]
    ax.text(0, 1, "\n".join(txt), va="top", fontsize=8, family="monospace")
    fig.tight_layout(); fig.savefig(path, dpi=90)


if __name__ == "__main__":
    prt = parts()
    bad = False
    for ok, t in checks(prt):
        print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(prt, HERE.parent / "views" / "disc_bench_parts.png")
    if bad:
        sys.exit(1)
    if "--gcode" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "disc_bench"; out.mkdir(parents=True, exist_ok=True)
        files = []
        for nm, (g, n, _) in prt.items():
            files += [quickplate.save_part(out / f"{nm}.json", g, name=nm)] * n
        for pl in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "disc_bench", verbose=False):
            print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
