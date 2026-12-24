"""Ring lift, rings on the walls (marbles/clock/wall_test.py, RING_LIFT.md), as BUILT from f62-f67 (secs12, secs34:
sections 1-4). Every wall ply, strip, back tie and end cap is the part file the plates were nested from
(marbles/parts/walls/*.json, unchanged since commit e9ba648 which generated f62-f67); placements follow wall_test.world()
and wall_test.wall_part(): x across (M at 0, right F at +54), y front (F's walls) to back (M's wall), z up.

Both lanes. The left F wall is the right one's part turned over (each ply turned about its own vertical centre line),
as wall_parts.py says; the M wall spans both lanes. 4 sections of 200 (4 rings per lane per wall each): 16 F rings and
16 M rings per lane, rings 14 ga soldered, 20 on the centreline, hinged on their back wire in the inner ply's void.

ASSUMED (not in any part file; say if wrong): the 2040s (F: one length from z -25 to 775, M: -20 .. 820 + its offset;
the 2020 profile is wall_test's ASSUMED slot), the back ties' heights (one per section, 55 above its F section start),
M3 strip screws (heads not drawn: which side they go is not recorded), F fixed to the frame (not modelled).
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(ROOT / "clock"))
sys.path.insert(0, str(ROOT))
import asm as A  # noqa: E402

PARTS = ROOT / "parts" / "walls"
import os as _os  # noqa: E402
FLAT = float(_os.environ.get("RING_FLAT", 0.0))
SH = float(_os.environ.get("PIV_SHIFT", 0.0))    # > 0: tail rings, hinge this far into the lane (cheeks on the wall face, no strips)   # > 0: D-rings, a flat this long at the hinge (ring_dtool.py)


def ring_d(name, piv, e, flat, wire=2.05, color="darkorange"):
    """a soldered ring re-formed into a D (same wire length as the round 20.05 ring): the flat along x through the
    pivot (the hinge, behind the strip), the arc reaching along e"""
    import trimesh
    P = math.pi * 20.05
    # solve the arc radius for this flat length with the wire length fixed
    lo, hi = 9.0, 12.0
    for _ in range(60):
        R = (lo + hi) / 2
        b = math.asin(min(1.0, flat / 2 / R))
        lo, hi = (R, hi) if 2 * R * math.sin(b) + R * (2 * math.pi - 2 * b) < P else (lo, R)
    b = math.asin(flat / 2 / R)
    c = R * math.cos(b)
    ts = np.linspace(b, 2 * math.pi - b, 41)
    loc = [(R * math.sin(t), -R * math.cos(t)) for t in ts] + [(-flat / 2 + flat * k / 4, -c) for k in range(1, 4)]
    centre = np.asarray(piv, float) + c * np.asarray(e, float)
    M = A.frame(centre, (1, 0, 0), e)
    pts = A.apply(M, np.c_[[p[0] for p in loc], [p[1] for p in loc], np.zeros(len(loc))])
    pts = np.vstack([pts, pts[:1]])
    segs = []
    for p0, p1 in zip(pts, pts[1:]):
        L = np.linalg.norm(p1 - p0)
        if L < 1e-6:
            continue
        segs.append(trimesh.creation.cylinder(wire / 2, L, sections=8, segment=np.vstack([p0, p1])))
    m = trimesh.util.concatenate(segs)
    m.apply_transform(np.linalg.inv(M))
    p = A.Part(name, "wire", m, M, A.STEEL, color)
    p.prims = [("capsule_world", (wire / 2,), (p0, p1)) for p0, p1 in zip(pts, pts[1:])]
    return p
NSEC = 4


def _wt():
    import importlib.util
    spec = importlib.util.spec_from_file_location("clock_wall_test", ROOT / "clock" / "wall_test.py")
    W = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(W)
    return W


def ply(x0, y_top, z0):
    """an outline (x, z) standing in the x-z plane, occupying y_top - T .. y_top: local x -> x, local y -> z,
    local z -> -y (a proper rotation; the slab is the same whichever way the thickness runs)"""
    return A.frame((x0, y_top, z0), (1, 0, 0), (0, 0, 1))


def turned(M, yc):
    """the part turned over about the vertical line x = 0, y = yc (180 deg about z): x -> -x, y -> 2 yc - y"""
    return A.T(0, yc, 0) @ A.R("z", 180) @ A.T(0, -yc, 0) @ M


def drive():
    """the stroke and the swing's tilt, as the current rig runs it (lift_ends.py DEFAULT: the single-pivot rig,
    stroke 64, gravity tilted across the lane by theta = TILT_SIGN * TILT_K * asin(-s / 110)); STROKE_SIM, TILT_K and
    TILT_SIGN override (TILT_K=0 with STROKE_SIM=75 is wall_test's design point, the one f62-f67 were drawn for)"""
    import os
    return (float(os.environ.get("STROKE_SIM", 64.0)), float(os.environ.get("TILT_K", 1.0)),
            float(os.environ.get("TILT_SIGN", 1.0)), float(os.environ.get("E_LINK", 110.0)))   # E_LINK: the link offset (stroke = 2 E sin theta)


def build(s=None, sections=NSEC, balls=True, ends=False):
    W = _wt()
    S = drive()[0]
    s = -S / 2 if s is None else s                     # M's offset (frame 0 of wall_test: M at the bottom)
    import os
    tag = "".join(f"_{k}{os.environ[v]}" for k, v in (("S", "STROKE_SIM"), ("B", "B_SIM"), ("tilt", "TILT_K"),
                                                       ("sign", "TILT_SIGN"), ("flat", "RING_FLAT"), ("piv", "PIV_SHIFT"), ("tiltax", "TILT_AXIS"), ("fold", "FOLD_LIM")) if v in os.environ)
    a = A.Assembly("ring_lift" + ("" if sections == NSEC else f"_{sections}sec") + tag)
    a.add(A.ground("floor", size=(600, 600, 10), z=-200 if ends else -120))
    T = W.T
    zF = [-25.0 + W.SEC * k for k in range(sections)]           # F wall sections: ring k*P at local 25
    zM = [(W.B - 25.0) + W.SEC * k + s for k in range(sections)]  # M wall sections: rings at k*P + B + s
    xf = 10 + W.W + 10                                         # F centre line, 54
    # beams
    sec2040 = lambda y0: W.beam2040(y0)
    for side, sx in (("R", 1), ("L", -1)):
        sl, bo = A.slots_2040(W.F_Y0)
        f0, f1 = (zF[0] - 100, zF[-1] + W.SEC + 86.5) if ends else (zF[0], zF[-1] + W.SEC)
        a.add(A.beam_profile(f"F_{side}", sec2040(W.F_Y0), f1 - f0, A.T(sx * xf, 0, f0), sl, bo))
        a.fixed(f"F_{side}", "floor", "F on the frame (frame not modelled)")
        a.allow(f"F_{side}", "floor", "")
    slm, bom = A.slots_2040(W.M_Y0)
    LM = zM[-1] - zM[0] + W.SEC + 40
    a.add(A.beam_profile("M", sec2040(W.M_Y0), LM, A.T(0, 0, zM[0] - 20), slm, bom, color="0.55"))
    # M's end caps (mend.json: local x 0..20 = M's x -10..10, local y 0..40 = M's y -10..30), grub screws into the bores
    for end, zc in (("bot", zM[0] - 20 - T), ("top", zM[0] - 20 + LM)):
        a.add(A.cut(f"mend_{end}", PARTS / "mend.json", T, A.T(-10, W.M_Y0, zc)))
        a.fixed(f"mend_{end}", "M")
        for yb in (W.M_Y0 + 10, W.M_Y0 + 30):
            a.bolt([f"mend_{end}", "M"], (0, yb, zc if end == "bot" else zc + T), (0, 0, -1 if end == "bot" else 1),
                   head=False, why="M5 grub screw into the 2020 centre bore")
        a.allow(f"mend_{end}", "M", "cap on M's end")
    # F walls (right: as cut; left: turned over), strips, M5s into F's front slot, M3s through strip + plies
    for k, z0 in enumerate(zF):
        for side, sx in (("R", 1), ("L", -1)):
            plies = {"in": (W.FACE["F"], "fwall_in"), "out": (W.FACE["F"] - T, "fwall_out")}
            for pl, (y_hi, f) in plies.items():
                M = ply(0, y_hi, z0)
                if sx < 0:
                    M = turned(M, y_hi - T / 2)
                a.add(A.cut(f"F{side}{k}_{pl}", PARTS / f"{f}.json", T, M))
            if not SH:
                Ms = ply(W.XC, W.FACE["F"] + T, z0)
                if sx < 0:
                    Ms = turned(Ms, W.FACE["F"] + T / 2)
                a.add(A.cut(f"F{side}{k}_strip", PARTS / "wstrip.json", T, Ms, color="teal"))
            for zz in (W.P, W.SEC - W.P):
                a.bolt([f"F{side}{k}_out", f"F{side}{k}_in", f"F_{side}"], (sx * xf, W.FACE["F"] - 2 * T, z0 + zz),
                       (0, -1, 0), why="M5 into F's front slot")
            for zl in ([] if SH else W.STRIP_SCREWS):
                a.bolt([f"F{side}{k}_strip", f"F{side}{k}_in", f"F{side}{k}_out"], (sx * W.XC, W.FACE["F"] + T, z0 + zl),
                       (0, 1, 0), d=3.0, head=False, why="M3 strip screw")
            a.fixed(f"F{side}{k}_in", f"F_{side}")
            a.allow(f"F{side}{k}_in", f"F{side}{k}_out", "plies face to face")
            if not SH:
                a.allow(f"F{side}{k}_in", f"F{side}{k}_strip", "strip on the inner ply")
        # back tie across both F's backs
        a.add(A.cut(f"ftie{k}", PARTS / "ftie.json", T, A.frame((0, W.F_Y0 + 40 + T, z0 + 55), (1, 0, 0), (0, 0, 1))))
        for sx in (1, -1):
            for zz in (10, 30):
                a.bolt([f"ftie{k}", f"F_{'R' if sx > 0 else 'L'}"], (sx * xf, W.F_Y0 + 40 + T, z0 + 55 + zz), (0, 1, 0),
                       why="M5 into F's back slot")
    # M walls (span both lanes), 2 strips each, M5 into M's back slot
    for k, z0 in enumerate(zM):
        for pl, y_top, f in (("in", W.FACE["M"] + T, "mwall_in"), ("out", W.FACE["M"] + 2 * T, "mwall_out")):
            a.add(A.cut(f"M{k}_{pl}", PARTS / f"{f}.json", T, ply(0, y_top, z0)))
        a.allow(f"M{k}_in", f"M{k}_out", "plies face to face")
        for sx in (() if SH else (1, -1)):
            nm = f"M{k}_strip{'R' if sx > 0 else 'L'}"
            a.add(A.cut(nm, PARTS / "wstrip.json", T, ply(sx * W.XC, W.FACE["M"], z0), color="teal"))
            a.allow(nm, f"M{k}_in", "strip on the inner ply")
            for zl in W.STRIP_SCREWS:
                a.bolt([nm, f"M{k}_in", f"M{k}_out"], (sx * W.XC, W.FACE["M"] - T, z0 + zl), (0, -1, 0), d=3.0, head=False,
                       why="M3 strip screw")
        for zz in (W.P, W.SEC - W.P):
            a.bolt([f"M{k}_out", f"M{k}_in", "M"], (0, W.FACE["M"] + 2 * T, z0 + zz), (0, 1, 0), why="M5 into M's back slot")
    # rings: hinged on the back wire (x axis through the pivot), level at rest, folding up (wall_test's fold range)
    rings = []
    for side, sx in (("R", 1), ("L", -1)):
        for k, z0 in enumerate(zF):
            for j, zr in enumerate(W.SEC_RINGS):
                rings.append((f"rF{side}{4 * k + j}", "F", sx, z0 + zr, f"F{side}{k}_in"))
        for k, z0 in enumerate(zM):
            for j, zr in enumerate(W.SEC_RINGS):
                rings.append((f"rM{side}{4 * k + j}", "M", sx, z0 + zr, f"M{k}_in"))
    for nm, wall, sx, z, parent in rings:
        piv = np.array([sx * W.XC, W.PIV[wall] + W.SY[wall] * SH, z])
        e = (0, W.SY[wall], 0)
        if FLAT > 0:
            a.add(ring_d(nm, piv, e, FLAT, color="darkorange" if wall == "M" else "goldenrod"))
        else:
            a.add(A.ring(nm, piv + W.RHO * np.array(e), e, W.RHO, W.WIRE, color="darkorange" if wall == "M" else "goldenrod"))
        lim = math.radians(float(_os.environ.get("FOLD_LIM", 72.75)))   # fold stop; F folds +x-wise, M the other way
        a.hinge(nm, parent, tuple(piv), (1, 0, 0), range=(0.0, lim) if wall == "F" else (-lim, 0.0),
                why="back wire in the void, under the strip")
    # the slide: M against the frame (wall_test: M moves +-S/2); the drive is in dynamic()
    a.slide("M", "floor", (0, 0, 0), (0, 0, 1), range=(-S / 2 - s - 1, S / 2 - s + 1), why="M rides on the pendulum link")
    # M's group: walls, strips, caps fixed to M
    for k in range(sections):
        for nm in ((f"M{k}_in", f"M{k}_out") if SH else (f"M{k}_in", f"M{k}_out", f"M{k}_stripR", f"M{k}_stripL")):
            a.fixed(nm, "M")
    if balls:
        fr = json.loads((PARTS / "frames.json").read_text())
        f0 = fr[0]                      # M at the bottom, a ball in every F cup (F cups don't depend on the stroke)
        for side, sx in (("R", 1), ("L", -1)):
            for sec in range(sections):
                for b in f0["balls"]:
                    a.add(A.ball(f"ball{side}{sec}_{b[0]}", (sx * b[1], b[2] + SH, b[3] + W.SEC * sec)))
    if ends:
        add_ends(a, W, zF)
    a.meta = {"W": W, "s": s, "zF": zF, "zM": zM, "S": S}
    return a


ENDS = ROOT / "parts" / "ends"


def add_ends(a, W, zF):
    """f68 lift_entry (F entry piece 100 below section 1: feed ring + ring 75; ramp base, rails, guards on the
    outer ply's plywood face) and f69 lift_exit (F exit piece 86.5 above section 4: rings 25, 75, the top one the
    exit), both lanes, from marbles/parts/ends (lift_ends_parts.py, committed with f68/f69)"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("clock_lift_ends_parts", ROOT / "clock" / "lift_ends_parts.py")
    LP = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(LP)
    T, xf = W.T, 10 + W.W + 10
    ze, zx = zF[0] - 100, zF[-1] + W.SEC
    for side, sx in (("R", 1), ("L", -1)):
        turn = (lambda M, yc: turned(M, yc)) if sx < 0 else (lambda M, yc: M)
        for piece, z0, parts, m5, m3, rings in (
                ("ent", ze, (("in", "fent_in"), ("out", "fent_out")), (30.0, 80.0), LP.ENT_SCREWS, (25.0, 75.0)),
                ("ext", zx, (("in", "fext_in"), ("out", "fext_out")), (30.0, 55.0), LP.EXT_SCREWS, LP.X_RINGS)):
            for pl, f in parts:
                y_top = W.FACE["F"] if pl == "in" else W.FACE["F"] - T
                a.add(A.cut(f"{piece}{side}_{pl}", ENDS / f"{f}.json", T, turn(ply(0, y_top, z0), y_top - T / 2)))
            a.fixed(f"{piece}{side}_in", f"F_{side}")
            a.allow(f"{piece}{side}_in", f"{piece}{side}_out", "plies face to face")
            for zz in m5:
                a.bolt([f"{piece}{side}_out", f"{piece}{side}_in", f"F_{side}"], (sx * xf, W.FACE["F"] - 2 * T, z0 + zz),
                       (0, -1, 0), why="M5 into F's front slot")
            strips = ["fent_slo", "fent_shi"] if piece == "ent" else ["fext_s"]
            for st in strips:
                nm = f"{piece}{side}_{st.split('_')[1]}"
                a.add(A.cut(nm, ENDS / f"{st}.json", T, turn(ply(0, W.FACE["F"] + T, z0), W.FACE["F"] + T / 2),
                            color="teal"))
                a.allow(nm, f"{piece}{side}_in", "strip on the inner ply")
                a.fixed(nm, f"{piece}{side}_in")
            for zl in m3:
                st = (f"{piece}{side}_slo" if zl < 30 else f"{piece}{side}_shi") if piece == "ent" else f"{piece}{side}_s"
                chain = [st, f"{piece}{side}_in", f"{piece}{side}_out"]
                if piece == "ent" and zl in LP.BASE_SCREWS:
                    chain.append(f"rbase{side}")
                a.bolt(chain, (sx * W.XC, W.FACE["F"] + T, z0 + zl), (0, 1, 0), d=3.0, head=False, why="M3 strip screw")
            for zr in rings:
                piv = np.array([sx * W.XC, W.PIV["F"], z0 + zr])
                nm = f"r{piece}{side}{int(zr)}"
                a.add(A.ring(nm, piv + W.RHO * np.array([0, 1, 0]), (0, 1, 0), W.RHO, W.WIRE, color="goldenrod"))
                a.hinge(nm, f"{piece}{side}_in", tuple(piv), (1, 0, 0), range=(0.0, math.radians(72.75)), why="back wire in the void")
        # the entry ramp on the outer ply's plywood face: base plate, 2 rails, 2 guards (tabs through the base's slots)
        a.add(A.cut(f"rbase{side}", ENDS / "rbase.json", T, turn(ply(0, LP.Y_BACK, ze), LP.Y_BACK - T / 2)))
        a.fixed(f"rbase{side}", f"ent{side}_out")
        a.allow(f"rbase{side}", f"ent{side}_out", "base on the outer ply")
        for kind, dxs in (("rail", (-LP.RAIL_DX, LP.RAIL_DX)), ("guard", (-LP.GUARD_DX, LP.GUARD_DX))):
            for i, dx in enumerate(dxs):
                nm = f"{kind}{side}{i}"
                xc = sx * (W.XC + dx)
                # outline (y, z) standing in the y-z plane, its thickness along x centred on xc
                a.add(A.cut(nm, ENDS / f"{kind}.json", T, A.frame((xc - T / 2, 0, ze), (0, 1, 0), (0, 0, 1))))
                a.fixed(nm, f"rbase{side}", "tab through the base's slot")
                a.allow(nm, f"ent{side}_out", "tab end on the outer ply")
        # two balls queued on the rails (the ball's floor line is lift_ends.ramp_z + the feed ring height)
        c = LP.entry_geometry()[0]
        for q, y in enumerate((LP.Y_BASE - 14.0, LP.Y_BASE - 34.0)):
            z = LP.ramp_line(c, y) + W.R + ze
            bn = f"queue{side}{q}"
            a.add(A.ball(bn, (sx * W.XC, y, z)))
            for i in range(2):
                a.rests(bn, f"rail{side}{i}", "on the rails")
                a.allow(bn, f"rail{side}{i}", "rolls on the rail edges")


NOTES = [
    "Wall plies, strips, back ties and end caps are the part files behind f62-f67 (marbles/parts/walls, unchanged since "
    "e9ba648). Placements from wall_test.world()/wall_part(). Beam lengths, back-tie heights, M3 head side and the "
    "2020 slot profile are ASSUMED (wall_test's own ASSUMED slot numbers).",
    "Left F walls and strips are the right lane's parts turned over (each about its own vertical centre line): the "
    "lane is the mirror image of the right one, and a ply turned over is that mirror image.",
]


TP = 2.34          # the pendulum period (bar48_sweep, top pivots 160 apart): one lift cycle per swing
NCYC = 8
SPARES = 10        # per lane: balls parked on the floor, fed into the entry cup at each bottom of the stroke


def build_dynamic(sections=NSEC):
    a = build(sections=sections)
    for side, sx in (("R", 1), ("L", -1)):
        for i in range(SPARES):
            a.add(A.ball(f"spare{side}{i}", (sx * 150, -200 + 25 * i, -120 + 19.05 / 2 + 0.01)))
    return a


def dynamic(a):
    """M driven through its stroke (a stiff position servo standing in for the pendulum link), balls fed at the bottom
    and removed at the top; everything else is gravity and contact"""
    W = a.meta["W"]
    S, TK, TS, E = drive()
    nsec = len(a.meta["zF"])
    z_top = a.meta["zF"][-1] + W.SEC_RINGS[-1]          # the top F ring
    entry = {"R": np.array([27.0808, 14.7808 + SH, 8.4414]), "L": np.array([-27.0808, 14.7808 + SH, 8.4414])}
    st = {"fed": {"R": 0, "L": 0}, "out": {"R": 0, "L": 0}, "cyc": -1, "zlog": [], "fmax": 0.0}
    names = [n for n in a.parts if a.parts[n].kind == "ball"]

    def make_control(m, info):
        bid = {n: m.body(info["names"][info["gid"][n]]).id for n in names}
        qadr = {n: m.jnt_qposadr[m.body_jntadr[b]] for n, b in bid.items()}
        dadr = {n: m.jnt_dofadr[m.body_jntadr[b]] for n, b in bid.items()}

        def pos(d, n):
            return d.xipos[bid[n]] * 1000

        def put(d, n, p):
            # a free joint's qpos is its body frame's position; the frame sits at the ball's centre (dyn puts it there)
            d.qpos[qadr[n]:qadr[n] + 3] = np.asarray(p) * 1e-3
            d.qpos[qadr[n] + 3:qadr[n] + 7] = (1, 0, 0, 0)
            d.qvel[dadr[n]:dadr[n] + 6] = 0

        def control(m, d):
            ph = d.time / TP
            q = S / 2 * (1 - math.cos(2 * math.pi * ph))
            d.ctrl[0] = q * 1e-3
            th = TS * TK * math.asin(max(-1.0, min(1.0, -(q - S / 2) / E)))   # the swing tilts gravity across the lane
            if _os.environ.get("TILT_AXIS") == "y":     # tilt about the ring axles (= rings on the beams, swing in x)
                m.opt.gravity[:] = (0.0, 9.81 * math.sin(th), -9.81 * math.cos(th))
            else:
                m.opt.gravity[:] = (9.81 * math.sin(th), 0.0, -9.81 * math.cos(th))
            st["fmax"] = max(st["fmax"], abs(d.actuator_force[0]))
            c = int(ph + 1e-9)
            if c != st["cyc"] and ph - c < 0.02:          # bottom of the stroke: log, remove at the top, feed
                st["cyc"] = c
                live = {n: pos(d, n) for n in names if not n.startswith("spare") or abs(pos(d, n)[0]) < 100}
                st["zlog"].append({n: p.tolist() for n, p in live.items()})
                for n, p in live.items():
                    if p[2] > z_top + 5 and abs(p[0]) < 100:
                        lane = "R" if p[0] > 0 else "L"
                        st["out"][lane] += 1
                        put(d, n, (np.sign(p[0]) * 250, -250 + 25 * st["out"][lane], -120 + 9.6))   # parked on the floor
                for lane, e in entry.items():
                    if not any(np.linalg.norm(pos(d, n) - e) < 12 for n in names):
                        spare = next((n for n in names if n.startswith(f"spare{lane}") and pos(d, n)[2] < -50
                                      and abs(pos(d, n)[1] + 100) < 150), None)
                        if spare:
                            put(d, spare, e + (0, 0, 0.2))
                            st["fed"][lane] += 1
        return control

    def analyse(res, a):
        log = st["zlog"]
        lines = ["## Balls up the lift (MuJoCo, contact only)", "",
                 f"{NCYC} cycles of {TP} s, stroke {S:g}, gravity tilted across the lane by "
                 f"{TS * TK:+g} x asin(-s / {E:g}) (up to {math.degrees(math.asin(min(1, S / 2 / E))) * abs(TK):.1f} deg), "
                 f"pitch {W.P:g}, {nsec} sections ({z_top:g} to the top F ring). "
                 f"Fed {st['fed']}; delivered past the top {st['out']}. Largest drive force {st['fmax']:.1f} N "
                 "(the pendulum has to supply this through its link).", "",
                 "Height of each ball at each bottom of the stroke (mm; one pitch per cycle = +50):", "",
                 "| ball | " + " | ".join(f"c{i}" for i in range(len(log))) + " | per cycle |",
                 "|---|" + "---|" * (len(log) + 1)]
        ok = True
        tracked = sorted({n for row in log for n in row})
        for n in tracked:
            zs = [row.get(n, [None, None, None])[2] for row in log]
            if all(z is None or z < -50 for z in zs):
                continue
            steps = np.diff([z for z in zs if z is not None and z > -50])
            per = f"{np.median(steps):+.1f}" if len(steps) else ""
            if len(steps) and (np.abs(steps - W.P) > 5).any() and not (steps < -100).any():
                ok = False
            lines.append(f"| {n} | " + " | ".join("" if z is None or z < -50 else f"{z:.0f}" for z in zs) + f" | {per} |")
        lines += ["", "A ball that rises 50 every cycle is carried correctly; less = it slipped back or stalled, more = "
                  "it skipped a ring. Balls removed at the top reappear on the floor (z < -50, blank)."]
        return "\n".join(lines), ([] if ok else ["some balls did not advance one pitch per cycle"])

    return {"seconds": NCYC * TP, "make_control": make_control, "analyse": analyse, "gif_from": (NCYC - 2) * TP,
            "actuators": ['<position name="drive" joint="slide_M_floor" kp="30000" kv="400"/>'], "timestep": 1e-4,
            "build": build_dynamic, "ignore_fell": True,
            "gif_only": lambda n: (n.startswith(("FR0", "rFR", "rMR", "M0", "M_", "ballR", "spareR")) or n in ("M", "F_R")),
            "gif_bounds": ((-5, -40, -50), (75, 60, 230)), "gif_views": (("end (looking -x)", 0, 0), ("iso", 20, -60))}
