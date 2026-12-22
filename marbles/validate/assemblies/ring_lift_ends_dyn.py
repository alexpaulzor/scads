"""The ring lift END TO END, dynamic: one built section (f62-f67 parts) with the f68 entry piece below it and the f69
exit piece above it, both lanes, AND the M rings the ends need (an M ring 25 over every F ring except the top one):
the 4 standard M sections carry 16 rings for F's 20 (2 entry + 16 + 2 exit), so this adds an M entry extension (2
rings, 25 over the entry's two) and an M exit extension (1 ring, 25 over the exit's lower ring; its plies end 11.5 over
it, lift_ends_parts C M_TOP_IN / M_TOP_OUT). Those extensions are NOT cut parts yet: outlines from wall_test.wall_plies.

Balls arrive the way the pickup delivers them: onto the entry ramp's rails at its top end (one per lane whenever the
ramp holds fewer than QUEUE_MIN). A ball is delivered when it leaves over M's top edge toward +y (lift_ends: "A leaves
toward the viewer (+y) over the M wall's top edge onto a frame-mounted catch track"); it is then parked on the floor.
A ball whose height drops more than DROP below the highest it has been (once inside the lift) FELL.

    STROKE_SIM=105 E_LINK=200 python3 marbles/validate/run.py ring_lift_ends_dyn --no-gif
"""
import importlib.util
import math
from pathlib import Path

import numpy as np
from shapely.affinity import scale

_spec = importlib.util.spec_from_file_location("assembly_ring_lift_base2", Path(__file__).with_name("ring_lift.py"))
RL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RL)
A = RL.A

NSEC_D = 1
NCYC = 12
QUEUE_MIN = 2
MX_ENT_DY = float(__import__("os").environ.get("MX_ENT_DY", 0.0))   # M entry extension stands this much nearer F:
# TRIED 4: its rings then met the F entry rings by their hinge wire (y 7.4) and locked (1467 N): reverted to 0.
# its rings then cup at the feed ring's cup (13.8) instead of M's 17.8, so lifting the fed ball does not shove it
# back out through the entry window (MuJoCo, torsion 0.1 mm: it wedged under the window's top edge, drive 1948 N)
DROP = 30.0
SPARES = 14


def build():
    a = RL.build(sections=NSEC_D, ends=True)                # M at the bottom of its stroke (cycle phase as ring_lift)
    a.name = "ring_lift_ends_dyn" + a.name[len("ring_lift"):]
    W = a.meta["W"]
    s, zF, zM = a.meta["s"], a.meta["zF"], a.meta["zM"]
    T = W.T
    z_exit_lo = zF[-1] + W.SEC + 25.0                      # the exit piece's lower ring (F)
    ext = (("Mx_ent", [zF[0] + 25.0 - 100 + 25.0, zF[0] + 25.0 - 50 + 25.0], zM[0] - 110.0, zM[0], 0.0),
           ("Mx_ext", [z_exit_lo + 25.0], zM[-1] + W.SEC, z_exit_lo + 25.0 + 11.5, 11.5))
    for nm, rings_f, zlo, zhi, _ in ext:
        rings = [r + s for r in rings_f]                    # M rings move with M (s at build time)
        zlo_s, zhi_s = zlo, zhi + (s if nm == "Mx_ext" else 0.0)
        if nm == "Mx_ent":
            zlo_s, zhi_s = zlo, zhi                         # zM already includes s
        inner, outer = W.wall_plies("M", rings, zlo_s, zhi_s)
        strip = W.strip_poly(rings, zlo_s + 2, zhi_s - 0.5)
        for side, sx in (("R", 1), ("L", -1)):
            mir = (lambda g: g) if sx > 0 else (lambda g: scale(g, -1, 1, origin=(0, 0)))
            clip = (lambda g: g.intersection(A_box(0.01, 999))) if sx > 0 else (lambda g: g.intersection(A_box(-999, -0.01)))
            dy = -MX_ENT_DY if nm == "Mx_ent" else 0.0
            for pl, poly, y_top in (("in", inner, W.FACE["M"] + T + dy), ("out", outer, W.FACE["M"] + 2 * T + dy)):
                g = clip(mir(poly))
                if nm == "Mx_ent" and MX_ENT_DY:               # nearer F it would meet F's 2040s (x 44..64): trim
                    g = g.intersection(A_box(-42.5, 42.5))
                a.add(A.cut_poly(f"{nm}{side}_{pl}", g, T, RL.ply(0, y_top, 0), color="khaki"))
                a.fixed(f"{nm}{side}_{pl}", "M")
                a.allow(f"{nm}{side}_{pl}", "M", "M extension (not cut yet)")
            a.allow(f"{nm}{side}_in", f"{nm}{side}_out", "plies face to face")
            a.add(A.cut_poly(f"{nm}{side}_strip", mir(strip), T, RL.ply(0, W.FACE["M"] + dy, 0), color="teal"))
            a.fixed(f"{nm}{side}_strip", "M")
            a.allow(f"{nm}{side}_strip", f"{nm}{side}_in", "strip on the inner ply")
            for k, z in enumerate(rings):
                piv = np.array([sx * W.XC, W.PIV["M"] + dy, z])
                e = (0, W.SY["M"], 0)
                rn = f"r{nm}{side}{k}"
                a.add(A.ring(rn, piv + W.RHO * np.array(e), e, W.RHO, W.WIRE, color="darkorange"))
                lim = math.radians(72.75)
                a.hinge(rn, f"{nm}{side}_in", tuple(piv), (1, 0, 0), range=(-lim, 0.0), why="back wire in the void")
        # neighbouring M section plies touch these end to end
    # at the bottom of a long stroke an M ring can stand where a pre-placed ball sits (wall_test's frame 0 is for its
    # own stroke): leave those balls out; the ramp feed fills the lift
    mz = [p.world().centroid[2] for n, p in a.parts.items() if n.startswith(("rM", "rMx"))]
    for n in [n for n in a.parts if n.startswith("ball")]:
        zb = a.parts[n].world().centroid[2]
        if any(-14.0 < zr - zb < 14.0 for zr in mz):
            del a.parts[n]
            for k in [k for k in a.allowed if n in k]:
                del a.allowed[k]
    # start with the ramps EMPTY (pre-queued balls rolled in just as M's entry ring rose through the feed level at
    # t ~0.4: a start-up jam, not the cycle); the feed starts after M's first rise (dynamic)
    for n in [n for n in a.parts if n.startswith("queue")]:
        del a.parts[n]
        for k in [k for k in a.allowed if n in k]:
            del a.allowed[k]
    a.joints = [j for j in a.joints if not any(str(getattr(j, f, "")).startswith("queue") for f in ("a", "b", "child", "parent"))] \
        if hasattr(a, "joints") else a.joints if hasattr(a, "joints") else None
    # add_ends declares the queued balls "allowed" on the rails, which in the dynamics EXCLUDES their contact (they
    # fell through): let them touch
    for k in [k for k in a.allowed if any(n.startswith("queue") for n in k)]:
        del a.allowed[k]
    for side in ("R", "L"):
        for pl in ("in", "out"):
            a.allow(f"Mx_ent{side}_{pl}", f"M0_{pl}", "end to end")
            a.allow(f"Mx_ext{side}_{pl}", f"M{len(zM) - 1}_{pl}", "end to end")
        for i in range(SPARES):
            sx = 1 if side == "R" else -1
            a.add(A.ball(f"spare{side}{i}", (sx * 200, -300 + 25 * i, -200 + 19.05 / 2 + 5.01)))
    return a


def A_box(x0, x1):
    from shapely.geometry import box
    return box(x0, -9999, x1, 9999)


def dynamic(a):
    import importlib.util as iu
    W = a.meta["W"]
    S, TK, TS, E = RL.drive()
    TP = RL.TP
    spec = iu.spec_from_file_location("clock_lift_ends_parts2", RL.ROOT / "clock" / "lift_ends_parts.py")
    LP = iu.module_from_spec(spec)
    spec.loader.exec_module(LP)
    ze = a.meta["zF"][0] - 100
    c = LP.entry_geometry()[0]
    y_feed = LP.Y_BASE - 34.0
    feed = {sd: np.array([sx * W.XC, y_feed, LP.ramp_line(c, y_feed) + W.R + ze + 0.3]) for sd, sx in (("R", 1), ("L", -1))}
    y_out = W.FACE["M"] + 2 * W.T + W.R                    # past M's outer ply: delivered
    z_exit = a.meta["zF"][-1] + W.SEC                      # the exit piece's bottom
    st = {"fed": {"R": 0, "L": 0}, "out": {"R": 0, "L": 0}, "fell": [], "zmax": {}, "cyc": -1, "zlog": [], "fmax": 0.0,
          "parked": set()}
    names = [n for n in a.parts if a.parts[n].kind == "ball"]

    def make_control(m, info):
        bid = {n: m.body(info["names"][info["gid"][n]]).id for n in names}
        qadr = {n: m.jnt_qposadr[m.body_jntadr[b]] for n, b in bid.items()}
        dadr = {n: m.jnt_dofadr[m.body_jntadr[b]] for n, b in bid.items()}
        pos = lambda d, n: d.xipos[bid[n]] * 1000

        def put(d, n, p):
            d.qpos[qadr[n]:qadr[n] + 3] = np.asarray(p) * 1e-3
            d.qpos[qadr[n] + 3:qadr[n] + 7] = (1, 0, 0, 0)
            d.qvel[dadr[n]:dadr[n] + 6] = 0

        def control(m, d):
            ph = d.time / TP
            q = S / 2 * (1 - math.cos(2 * math.pi * ph))       # from the bottom, as ring_lift
            d.ctrl[0] = q * 1e-3
            th = TS * TK * math.asin(max(-1.0, min(1.0, -(q - S / 2) / E)))
            m.opt.gravity[:] = (9.81 * math.sin(th), 0.0, -9.81 * math.cos(th))
            st["fmax"] = max(st["fmax"], abs(d.actuator_force[0]))
            # every 10 ms: deliveries, falls
            if int(d.time * 100) != st.get("tick"):
                st["tick"] = int(d.time * 100)
                for n in names:
                    if n in st["parked"] or n.startswith("spare") and n not in st["zmax"]:
                        continue
                    p = pos(d, n)
                    if p[1] > y_out and p[2] > z_exit - 20:
                        lane = "R" if p[0] > 0 else "L"
                        st["out"][lane] += 1
                        st["parked"].add(n)
                        put(d, n, (np.sign(p[0]) * 300, 200 + 25 * len(st["parked"]), -200 + 9.6 + 5))
                        continue
                    if p[1] > W.FACE["F"] - 2 * W.T:            # inside the lift (past the F wall's plywood face)
                        zm = st["zmax"].get(n, p[2])
                        st["zmax"][n] = max(zm, p[2])
                        if p[2] < st["zmax"][n] - DROP and n not in [f[0] for f in st["fell"]]:
                            st["fell"].append((n, round(st["zmax"][n], 1), round(float(p[2]), 1), round(d.time, 2)))
            c_ = int(ph + 1e-9)
            if c_ != st["cyc"] and ph - c_ < 0.02:
                st["cyc"] = c_
                st["zlog"].append({n: pos(d, n).tolist() for n in names if n not in st["parked"]})
            # feed: keep QUEUE_MIN balls on each ramp
            if d.time > 0.5 * TP and int(d.time * 20) != st.get("ftick"):
                st["ftick"] = int(d.time * 20)
                for lane, e in feed.items():
                    on_ramp = [n for n in names if n not in st["parked"] and pos(d, n)[1] < W.FACE["F"] - 2 * W.T
                               and abs(pos(d, n)[0] - e[0]) < 20 and abs(pos(d, n)[2] - e[2]) < 30]
                    near = any(np.linalg.norm(pos(d, n) - e) < 20 for n in names)
                    if len(on_ramp) < QUEUE_MIN and not near:
                        sp = next((n for n in names if n.startswith(f"spare{lane}") and n not in st["zmax"]
                                   and n not in st["parked"]), None)
                        if sp:
                            put(d, sp, e)
                            st["zmax"][sp] = e[2]
                            st["fed"][lane] += 1
        return control

    def analyse(res, a):
        lines = ["## End to end (MuJoCo, contact only)", "",
                 f"{NCYC} cycles of {TP} s, stroke {S:g}, tilt {TS * TK:+g} x asin(-s / {E:g}) "
                 f"(up to {math.degrees(math.asin(min(1, S / 2 / E))):.1f} deg); 1 section + entry + exit + M extensions. "
                 f"Fed onto the ramps {st['fed']}; delivered over M's top {st['out']}; largest drive force "
                 f"{st['fmax']:.1f} N.", "", f"Fell (dropped > {DROP:g} below their highest, inside the lift): "
                 f"{st['fell'] if st['fell'] else 'none'}", "",
                 "Height of each ball at each bottom of the stroke (mm):", "",
                 "| ball | " + " | ".join(f"c{i}" for i in range(len(st["zlog"]))) + " |",
                 "|---|" + "---|" * len(st["zlog"])]
        for n in sorted({k for row in st["zlog"] for k in row}):
            zs = [row.get(n, [0, 0, None])[2] for row in st["zlog"]]
            if all(z is None or z < -150 for z in zs):
                continue
            lines.append(f"| {n} | " + " | ".join("" if z is None or z < -150 else f"{z:.0f}" for z in zs) + " |")
        bad = []
        if st["fell"]:
            bad.append(f"{len(st['fell'])} balls fell")
        if min(st["out"].values()) < 3:
            bad.append(f"too few delivered {st['out']}")
        return "\n".join(lines), bad

    return {"seconds": NCYC * TP, "make_control": make_control, "analyse": analyse, "gif_from": (NCYC - 2) * TP,
            "actuators": ['<position name="drive" joint="slide_M_floor" kp="30000" kv="400"/>'], "timestep": 1e-4,
            "build": build, "ignore_fell": True}


NOTES = RL.NOTES + ["DYNAMIC end to end: 1 section, f68 entry + f69 exit, and M extension plies/rings (not cut yet: "
                    "wall_test.wall_plies outlines) so every F ring but the top has an M ring 25 over it."]
