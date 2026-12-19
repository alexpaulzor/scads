#!/usr/bin/env python3
"""Column keepers (Alex, 2026-12-18): a ply3 plate across the front (and the back) of the three columns, bolted to
both F beams over spacers (yours) that stand it just past the face plates' wings, so a keeper can go anywhere along the lift. Over M, a vertical SLOT_W slot as long as the stroke + the screw: one M5 through it into a
T-nut in M's slot rides up and down in it. The F bolts hold the plate; the M screw only keeps M in line (no load,
not tightened onto anything).

  Spacers at each F bolt, h long: 10 + h >= the face plates' half-width (RT.PLATE_HY) + WING_CLR.
  Screws (M and F): through the plate and the spacer (or the gap, on M) into the T-nut, short of the slot floor:
      T + h + ENGAGE <= L <= T + h + DEPTH.
  Checked: the keeper's solids sampled against every part of the lift (M at every point of its stroke) and the rings
  and balls of the simulated cycle, with the keeper at heights all along the test section.
  F bolts: snug holes into T-nuts; the holes set the F beams' spacing, the slot sets M's: the lane widths.
  Three keepers do any length (one per sheet in ringlift_sheet.py).

    python3 marbles/clock/keeper.py [--gcode]   # -> views/keeper.png, marbles/gcode/f<N>_keeper_*.nc
"""
import math
import sys
from pathlib import Path

import numpy as np

from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import ring_test as RT  # noqa: E402

T = RT.T
M5_SNUG = 5.2                   # F bolt holes
SLOT_W = 5.0                    # over M: the M5 screw's width
SLOT_MARGIN = 2.0
WING_CLR = 1.0
SPACER_MIN = RT.PLATE_HY + WING_CLR - 10.0     # shortest spacer that clears the wings
PAD = SPACER_MIN                # the check uses the shortest: the keeper closest to the wings
ENGAGE = 3.0                    # M5 thread into the T-nut, at least


def screw_range(h):
    return T + h + ENGAGE, T + h + RT.DEPTH
SCREW_DZ = 40.0                 # the two screws into M, apart on M: the upper sets M's top stop, the lower its bottom
STOP_ADJ = 5.0                  # each stop can move this far either way by sliding its screw along M
SLOT_L = RT.S + SCREW_DZ + SLOT_W + 2 * STOP_ADJ
PLATE_H = 200.0                 # the plates tile the lift's front and back (5 a metre, like the face plates)
BOLT_DZ = PLATE_H / 2 - 12.0
HEX_AF, HEX_WEB = 12.0, 3.5     # view honeycomb: hexagons 12 across the flats (a 19 ball can't pass, pokes in <= 2.1)
LANE_MARGIN = 3.0               # solid over the beams: the honeycomb stays this far inside the beams' faces
END_MIN = 6.0                   # solid at the plate's ends
XM, XF = 0.0, 10.0 + RT.W + 10.0
F_OUT = XF + 10.0
N_KEEPERS = 2                   # per face-plate length of lift: one front, one back
WIN_MARGIN = 3.0
CLR_Z = 5.0


def view_slots(x_lane):
    """a honeycomb over one lane (x_lane: the lane's centre): pointy-top hexagons HEX_AF across the flats, HEX_WEB
    webs, clipped to the lane's area (the beams' faces less LANE_MARGIN, the plate's ends less END_MIN); clipped
    pieces narrower than 3 are left solid"""
    from shapely.geometry import Polygon as _Poly
    import math as _m
    x_lo, x_hi = sorted((x_lane - RT.W / 2 + LANE_MARGIN, x_lane + RT.W / 2 - LANE_MARGIN))
    area = box(x_lo, -PLATE_H / 2 + END_MIN, x_hi, PLATE_H / 2 - END_MIN)
    rv = HEX_AF / _m.sqrt(3)                               # centre to vertex
    dx, dz = HEX_AF + HEX_WEB, (HEX_AF + HEX_WEB) * _m.sqrt(3) / 2

    def hexa(cx, cz):
        return _Poly([(cx + rv * _m.cos(_m.radians(90 + 60 * k)), cz + rv * _m.sin(_m.radians(90 + 60 * k))) for k in range(6)])
    best = []
    for ox in np.linspace(0, dx, 7, endpoint=False):           # the offset that fits the most whole cells
        for oz in np.linspace(0, dz, 7, endpoint=False):
            cells = []
            j = 0
            z = -PLATE_H / 2 + oz
            while z < PLATE_H / 2 + dz:
                x = x_lo - dx + ox + (dx / 2 if j % 2 else 0.0)
                while x < x_hi + dx:
                    h = hexa(x, z).intersection(area)        # edge cells clipped to the area, slivers dropped
                    if h.area > 20 and not h.buffer(-1.5).is_empty and h.geom_type == "Polygon":
                        cells.append(h)
                    x += dx
                z += dz
                j += 1
            if sum(c.area for c in cells) > sum(c.area for c in best):
                best = cells
    return best


def plate():
    g = box(-F_OUT, -PLATE_H / 2, F_OUT, PLATE_H / 2)
    half = SLOT_L / 2 - SLOT_W / 2          # the M slot (two screws, the stops)
    cuts = [box(XM - SLOT_W / 2, -half, XM + SLOT_W / 2, half)]
    cuts += [Point(0, sz * half).buffer(SLOT_W / 2, 32) for sz in (-1, 1)]
    for xc in (-XF, XF):
        for sz in (-1, 1):
            cuts.append(Point(xc, sz * BOLT_DZ).buffer(M5_SNUG / 2, 48))
    for sx in (-1, 1):                      # a honeycomb over each lane
        cuts += view_slots(sx * (10.0 + RT.W / 2))
    return g.difference(unary_union(cuts))


def collision(zks=None, step=1.5):
    """smallest gap from the front keeper (plate + pads; the back one is its mirror) to the lift's parts over M's
    whole stroke, and to the rings and balls of the simulated cycle; right lane (the left mirrors it)"""
    sim = RT.Sim()
    plate_g = plate()

    def grid(g, x0=0.0):
        b = g.bounds
        xs, zs = np.meshgrid(np.arange(b[0], b[2] + 1e-9, step), np.arange(b[1], b[3] + 1e-9, step))
        q = np.c_[xs.ravel(), zs.ravel()]
        q = q[np.asarray([g.buffer(1e-6).contains(Point(*c)) for c in q])]
        edge = np.asarray(g.exterior.interpolate(np.arange(0, g.exterior.length, step / 2)).__array__() if False else
                          [g.exterior.interpolate(d).coords[0] for d in np.arange(0, g.exterior.length, step / 2)])
        holes = [np.asarray([r.interpolate(d).coords[0] for d in np.arange(0, r.length, step / 2)]) for r in g.interiors]
        q = np.vstack([q, edge] + holes)
        return q[:, 0] + x0, q[:, 1]

    px, pz = grid(plate_g)
    keep = px >= -1.0                                   # the right half
    px, pz = px[keep], pz[keep]
    frames = json_frames()
    out = []
    for zk in zks:
        pts = []
        for y in (-(10 + PAD), -(10 + PAD + T)):
            pts.append(np.c_[px, np.full_like(px, y), pz + zk])
        pts = np.vstack(pts)
        best = (1e9, "")
        for s in np.linspace(-RT.S / 2, RT.S / 2, 25):
            for p in sim.prisms:
                if p.name == "F beam":
                    continue
                d = float(np.min(p.dist(pts, s)))
                if d < best[0]:
                    best = (d, f"{p.name} (s {s:+.1f})")
        for f in frames:
            for k, (z, a) in f["rings"].items():
                rp = RT.ring_pts(k[0], sim.xface[k[0]], z, a, n=96)
                d = float(np.min(np.linalg.norm(pts[:, None, :] - rp[None, ::4, :], axis=2))) - RT.RW
                if d < best[0]:
                    best = (d, f"ring {k}")
            for bid, x, z in f["balls"]:
                d = float(np.min(np.linalg.norm(pts - [x, 0, z], axis=1))) - RT.R
                if d < best[0]:
                    best = (d, f"ball {bid}")
        out.append((zk, best))
    return out


def json_frames():
    import json
    return json.loads((HERE.parent / "parts" / "ring_test" / "frames.json").read_text())


def z_window():
    """where keepers may go (world z, F ring 0 at 0, M mid-stroke): clear of the ring section's plates (out to
    y +-26), M's moving +-S/2"""
    _, (mz0, mz1, _) = RT.face_outlines(RT.m_rings(0.0))
    _, (fz0, fz1, _) = RT.face_outlines(RT.f_rings())
    return min(fz0, mz0 - RT.S / 2) - CLR_Z, max(fz1, mz1 + RT.S / 2) + CLR_Z


def min_web(g):
    from shapely.geometry import LineString
    rings = [LineString(r.coords) for r in g.interiors]
    ext = LineString(g.exterior.coords)
    best = 1e9
    for i, r in enumerate(rings):
        for o in [ext] + rings[i + 1:]:
            best = min(best, r.distance(o))
    return best


def checks():
    out = []
    out.append((True, f"M slot {SLOT_W} x {SLOT_L:.0f} = stroke {RT.S:.0f} + the two screws {SCREW_DZ:.0f} apart + "
                f"{SLOT_W} + {STOP_ADJ:.0f} each end: the upper screw meets the top end at M's top, the lower the bottom "
                f"end at M's bottom; slide either screw along M to move that stop (+-{STOP_ADJ:.0f})"))
    p = plate()
    cells = view_slots(10.0 + RT.W / 2)
    open_frac = sum(c.area for c in cells) / (RT.W * PLATE_H)
    sag = RT.R - math.sqrt(RT.R ** 2 - (HEX_AF / 2) ** 2)
    out.append((min_web(p) >= 3.0 and HEX_AF < 2 * RT.R - 4, f"honeycomb over each lane: {len(cells)} cells, {HEX_AF:.0f} "
                f"across the flats, {HEX_WEB} webs, {open_frac:.0%} of the lane open; a ball pokes in at most {sag:.1f}; "
                f"thinnest wood in the plate {min_web(p):.2f}"))
    sp = []
    for h in (5.0, 10.0, 12.7):
        lo, hi = screw_range(h)
        stock = [L for L in (8, 10, 12, 14, 16, 18, 20, 22, 25) if lo <= L <= hi]
        sp.append(f"{h:g} mm: " + (f"M5 x {stock[0]}" if h >= SPACER_MIN and stock else "too short"))
    out.append((True, f"spacers at least {SPACER_MIN:.2f} long (wings to {RT.PLATE_HY:.2f}, beam faces at 10, + "
                f"{WING_CLR} clear); screws {T:.2f} + h + {ENGAGE:.0f} .. {T:.2f} + h + {RT.DEPTH}: " + "; ".join(sp)))
    out.append((plate().geom_type == "Polygon", f"plate {2 * F_OUT:.0f} x {PLATE_H:.0f}, one piece"))
    return out


def drawing(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MP, Rectangle
    fig, axs = plt.subplots(1, 2, figsize=(16, 7.5), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axs[0]
    beam = RT.beam_section()
    for xc in (-XF, XM, XF):
        g = beam
        xs, ys = g.exterior.xy
        ax.add_patch(MP(list(zip([x + xc for x in xs], ys)), fc="#c9ccd1", ec="k", lw=.6))
        ax.text(xc, 0, "M" if xc == XM else "F", ha="center", va="center", fontsize=10)
    for sy in (-1, 1):
        y0 = sy * 10
        a, b = sorted((y0 + sy * PAD, y0 + sy * (PAD + T)))
        ax.add_patch(Rectangle((-F_OUT, a), 2 * F_OUT, b - a, fc="#d4a373", ec="k", lw=.6, alpha=.9))
        for xc in (-XF, XF):
            a2, b2 = sorted((y0, y0 + sy * PAD))
            ax.add_patch(Rectangle((xc - 4, a2), 8, b2 - a2, fc="#a3b18a", ec="k", lw=.6))
            ax.plot([xc, xc], [y0 - sy * 5, y0 + sy * (PAD + T + 3)], color="k", lw=1.6)
        ax.plot([0, 0], [y0 + sy * (PAD + T - 12.0), y0 + sy * (PAD + T)], color="#264653", lw=3.5)
        ax.add_patch(Rectangle((-4.25, min(y0 + sy * (PAD + T), y0 + sy * (PAD + T + 3))), 8.5, 3, fc="#264653", ec="k", lw=.5))
    for xw in (10.0, -10.0 - T, 10.0 + RT.W - T, -10.0 - RT.W):     # the face plates' wings
        ax.add_patch(Rectangle((xw, -RT.PLATE_HY), T, 2 * RT.PLATE_HY, fc="#e9c46a", ec="k", lw=.6))
    ax.annotate(f"face plates: wings to +-{RT.PLATE_HY:.2f}", (10 + T, RT.PLATE_HY - 1), (16, 30), fontsize=8,
                arrowprops=dict(arrowstyle="-", lw=.5))
    ax.annotate(f"spacers >= {SPACER_MIN:.2f}", (54, -10 - PAD / 2), (64, -32), fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.annotate(f"M5 (length from the spacer) in the {SLOT_W} slot, into a T-nut in M\n(not tightened onto anything)", (0, -12),
                (-62, -34), fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.annotate("plate, bolted to both F", (30, -10 - PAD - T / 2), (20, -34), fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.text(27, 3, f"lane {RT.W:.0f}\n(set by the plate)", ha="center", fontsize=8)
    ax.set_xlim(-F_OUT - 6, F_OUT + 20)
    ax.set_ylim(-40, 40)
    ax.set_aspect("equal")
    ax.set_title("Section through a front and a back keeper, from above", fontsize=10)
    ax.grid(alpha=.25)
    ax = axs[1]
    p = plate()
    ax.fill(*p.exterior.xy, fc="#d4a373", ec="k", lw=.7)
    for r in p.interiors:
        ax.fill(*r.xy, fc="w", ec="k", lw=.6)
    for sz, lab in ((-1, "lower screw at M's bottom stop"), (1, "upper screw at M's top stop")):
        zc = sz * (SCREW_DZ / 2 + RT.S / 2)
        ax.add_patch(plt.Circle((0, zc), 2.5, fc="#495057"))
        ax.text(5, zc, lab, fontsize=7, va="center")
    ax.set_aspect("equal")
    ax.set_title(f"Keeper plate {2 * F_OUT:.0f} x {PLATE_H:.0f} (x{N_KEEPERS}); slot {SLOT_W} x {SLOT_L:.1f}", fontsize=10)
    ax.grid(alpha=.25)
    fig.tight_layout()
    fig.savefig(out, dpi=110)


def main():
    bad = False
    for ok, t in checks():
        print("OK  " if ok else "BAD ", t)
        bad |= not ok
    if bad:
        sys.exit(1)
    if "--check" in sys.argv:
        _, (fz0, fz1, _) = RT.face_outlines(RT.f_rings())
        zks = np.arange(fz0 - 40, fz1 + 41, 10.0)
        res = collision(zks)
        for zk, (d, w) in res:
            print(f"  keeper centred at z {zk:6.1f}: nearest {d:+.2f} ({w})")
        worst = min(r[1][0] for r in res)
        print(("OK  " if worst > 0.5 else "BAD ") + f"keeper anywhere from z {zks[0]:.0f} to {zks[-1]:.0f}: nearest {worst:+.2f}")
    drawing(HERE.parent / "views" / "keeper.png")
    print(HERE.parent / "views" / "keeper.png")
    if "--render" in sys.argv:
        render()
    if "--gcode" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate
        parts = {"plate": plate()}
        pdir = HERE.parent / "parts" / "keeper"
        for old in pdir.glob("*.json"):
            old.unlink()
        pdir.mkdir(parents=True, exist_ok=True)
        f = {k: quickplate.save_part(pdir / f"{k}.json", g, name=k) for k, g in parts.items()}
        n = N_KEEPERS
        files = [f["plate"]] * n
        for p in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "keeper", verbose=False):
            print(p)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------- SCAD: the keepers on the ring test section
def write_scad(path, h=12.7, zk=None):
    """keeper_on_lift.scad: ring_test.scad (lift, rings, balls, frames) + a front and a back keeper on h spacers"""
    if zk is None:
        _, (fz0, fz1, _) = RT.face_outlines(RT.f_rings())
        zk = (fz0 + fz1) / 2
    poly = RT._poly(plate())
    m_lo, m_hi = screw_range(h)
    L = [f"// generated by keeper.py: the keepers on the ring lift test section. Do not edit.",
         "include <ring_test.scad>",
         "HIDE_KEEPER = 0;",
         f"KH = {h}; KT = {T}; KZ = {zk:.3f}; BOLT_DZ = {BOLT_DZ}; XFC = {XF}; SCREW_DZ = {SCREW_DZ};",
         f"SCREW_M = {math.floor(m_hi)}; SCREW_F = {math.floor(m_hi)};",
         f"module kplate() {{ {poly} }}",
         """
module keeper(sy) {   // sy -1: front, +1: back
    y0 = sy * (10 + KH);
    color([0.83, 0.64, 0.45]) translate([0, y0 + sy * KT, KZ]) rotate([sy > 0 ? 90 : -90, 0, 0])
        linear_extrude(KT) kplate_xz();      // from the spacers' ends out by one ply
    for (xc = [-XFC, XFC]) for (dz = [-BOLT_DZ, BOLT_DZ]) {
        color("silver") translate([xc, sy * 10, KZ + dz]) rotate([-sy * 90, 0, 0]) cylinder(d = 8, h = KH, $fn = 24);
        color("dimgray") translate([xc, sy * (10 - 6), KZ + dz]) rotate([-sy * 90, 0, 0]) cylinder(d = 5, h = SCREW_F, $fn = 16);
        color("dimgray") translate([xc, sy * (10 + KH + KT), KZ + dz]) rotate([-sy * 90, 0, 0]) cylinder(d = 8.5, h = 5, $fn = 24);
    }
    // the two screws into M: ride in the slot with M (the slot's ends are M's stops)
    for (dz = [-SCREW_DZ / 2, SCREW_DZ / 2]) {
        color("darkslategray") translate([0, sy * (10 + KH + KT - SCREW_M), KZ + s() + dz]) rotate([-sy * 90, 0, 0]) cylinder(d = 5, h = SCREW_M, $fn = 16);
        color("darkslategray") translate([0, sy * (10 + KH + KT), KZ + s() + dz]) rotate([-sy * 90, 0, 0]) cylinder(d = 9.5, h = 2.75, $fn = 24);
    }
}
// the plate's outline is drawn in (x, z); lay it in the x-z plane
module kplate_xz() { kplate(); }
if (!HIDE_KEEPER) { keeper(-1); keeper(1); }
"""]
    Path(path).write_text("\n".join(L))
    return path


def render(out_dir=None, anim=True):
    """stills and a cycle animation of keeper_on_lift.scad"""
    import json as _json
    import subprocess
    from concurrent.futures import ThreadPoolExecutor
    from PIL import Image, ImageDraw
    scad = write_scad(HERE / "keeper_on_lift.scad")
    out_dir = out_dir or HERE.parent / "views"
    nf = len(_json.loads((HERE.parent / "parts" / "ring_test" / "frames.json").read_text()))
    _, (fz0, fz1, _) = RT.face_outlines(RT.f_rings())
    zc = (fz0 + fz1) / 2

    def r(out, cam, proj, defs, size="900,900"):
        args = sum((["-D", f"{k}={v}"] for k, v in defs.items()), [])
        subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={cam}", f"--imgsize={size}",
                        f"--projection={proj}", "--colorscheme=Tomorrow", *args, str(scad)], check=True, capture_output=True)
        return out
    views = {
        "iso": (f"0,0,{zc:.0f},62,0,32,520", "p", {}, "3/4 front: the keeper across all three columns, mid-section"),
        "gap": (f"14,-18,{zc:.0f},0,0,0,70", "o", {"LEFT": 0},
                "From above, close: M's face plate wing ends at 18.43, the keeper starts at 22.7 (1/2 in spacers)"),
        "top": (f"0,0,{zc:.0f},0,0,0,260", "o", {}, f"From above: keepers on {12.7} spacers stand past the face plates' wings"),
        "side": (f"0,0,{zc:.0f},90,0,90,420", "o", {"FRAME": (nf - 1) // 2}, "From the side, M highest: the M screw at the slot's top"),
    }
    with ThreadPoolExecutor(4) as ex:
        res = {k: ex.submit(r, out_dir / f"keeper_on_lift_{k}.png", *v[:3]) for k, v in views.items()}
        files = {k: f.result() for k, f in res.items()}
    tiles = []
    for k, v in views.items():
        im = Image.open(files[k]).convert("RGB").resize((640, 640))
        c = Image.new("RGB", (640, 680), "white")
        c.paste(im, (0, 40))
        ImageDraw.Draw(c).text((10, 12), v[3], fill="black")
        tiles.append(c)
    sheet = Image.new("RGB", (1280, 1360), "white")
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % 2) * 640, (i // 2) * 680))
    sheet.save(out_dir / "keeper_on_lift_sheet.png")
    print(out_dir / "keeper_on_lift_sheet.png")
    if anim:
        import tempfile
        tmp = Path(tempfile.mkdtemp(prefix="keeper_anim_"))
        with ThreadPoolExecutor(4) as ex:
            pngs = list(ex.map(lambda i: r(tmp / f"{i:03d}.png", f"0,0,{zc:.0f},62,0,32,460", "p", {"FRAME": i}, "560,560"),
                               range(nf)))
        ims = [Image.open(p).convert("P", palette=Image.ADAPTIVE) for p in pngs]
        ims[0].save(out_dir / "keeper_on_lift_anim.gif", save_all=True, append_images=ims[1:], duration=140, loop=0)
        print(out_dir / "keeper_on_lift_anim.gif")
