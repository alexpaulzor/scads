"""Red-team: ring_lift dynamics with the ACTUAL tail_walls part files (100 mm sections, cover ply, no strips).
MODE=hinge : rings on ideal hinges (as ring_lift) -> tests balls / other wall's rings vs the cover and new plies
MODE=free  : rings are free bodies with straight tails (capsules), held only by contact in the channel -> tests capture
"""
import json, math, os, sys
from pathlib import Path
import numpy as np
ROOT = Path("/home/user/scads/marbles")
sys.path.insert(0, str(ROOT / "validate")); sys.path.insert(0, str(ROOT / "clock")); sys.path.insert(0, str(ROOT / "validate/assemblies"))
import asm as A
import ring_lift as RL

TW = ROOT / "parts" / "tail_walls"
MODE = os.environ.get("MODE", "hinge")
NS = int(os.environ.get("NSEC100", "8"))
TAILZ = float(os.environ.get("TAILZ", "0"))      # second tail this far above the first (coil helix)
WIRE = float(os.environ.get("WIRE_RT", "2.05"))


def tail_ring(name, piv, sy, wire=WIRE, tail=float(os.environ.get("TAIL_L","14.0")), n=32):
    """circle D20 tangent to the x axis at the hinge point, reaching sy*y; tails along -x and +x from the tangent point"""
    piv = np.asarray(piv, float)
    c = piv + np.array([0, sy * 10.0, 0])
    caps = []
    ph = np.linspace(0, 2 * math.pi, n + 1)
    pts = [c + np.array([10 * math.sin(t), -sy * 10 * math.cos(t), 0]) for t in ph]
    for a_, b_ in zip(pts, pts[1:]):
        caps.append(("capsule_world", (wire / 2,), (a_, b_)))
    caps.append(("capsule_world", (wire / 2,), (piv, piv + np.array([-tail, 0, 0]))))
    p2 = piv + np.array([0, 0, TAILZ])
    caps.append(("capsule_world", (wire / 2,), (p2, p2 + np.array([tail, 0, 0]))))
    import trimesh
    m = trimesh.creation.torus(10, wire / 2)
    m.apply_transform(A.frame(c, (1, 0, 0), (0, sy, 0)))
    p = A.Part(name, "wire", m, np.eye(4), A.STEEL, "darkorange")
    p.prims = caps
    return p


def build(s=None, sections=None, balls=True, ends=False):
    W = RL._wt()
    S = RL.drive()[0]
    s = -S / 2 if s is None else s
    T = W.T
    a = A.Assembly(f"tw_{MODE}")
    a.add(A.ground("floor", size=(600, 600, 10), z=-120))
    zF = [-25.0 + 100 * k for k in range(NS)]
    zM = [(W.B - 25.0) + 100 * k + s for k in range(NS)]
    xf = 54
    for side, sx in (("R", 1), ("L", -1)):
        sl, bo = A.slots_2040(W.F_Y0)
        a.add(A.beam_profile(f"F_{side}", W.beam2040(W.F_Y0), zF[-1] + 100 - zF[0], A.T(sx * xf, 0, zF[0]), sl, bo))
        a.fixed(f"F_{side}", "floor")
    slm, bom = A.slots_2040(W.M_Y0)
    LM = zM[-1] - zM[0] + 100 + 40
    a.add(A.beam_profile("M", W.beam2040(W.M_Y0), LM, A.T(0, 0, zM[0] - 20), slm, bom, color="0.55"))
    for k, z0 in enumerate(zF):
        for side, sx in (("R", 1), ("L", -1)):
            for pl, y_hi, f in (("in", T, "tw_f_inner"), ("out", 0.0, "tw_f_outer"), ("cov", 2 * T, "tw_f_cover"))[:2 if os.environ.get("NOCOV") else 3]:
                M = RL.ply(0, y_hi, z0)
                if sx < 0:
                    M = RL.turned(M, y_hi - T / 2)
                ff = f
                a.add(A.cut(f"F{side}{k}_{pl}", TW / f"{ff}.json", T, M))
                if pl != "in":
                    a.fixed(f"F{side}{k}_{pl}", f"F{side}{k}_in")
            a.fixed(f"F{side}{k}_in", f"F_{side}")
    for k, z0 in enumerate(zM):
        for pl, y_top, f in (("in", 30 + T, "tw_m_inner"), ("out", 30 + 2 * T, "tw_m_outer")):
            a.add(A.cut(f"M{k}_{pl}", TW / f"{f}.json", T, RL.ply(0, y_top, z0)))
            a.fixed(f"M{k}_{pl}", "M")
        for side, sx in (() if os.environ.get("NOCOV") else (("R", 1), ("L", -1))):
            M = RL.ply(0, 30.0, z0)
            if sx < 0:
                M = RL.turned(M, 30.0 - T / 2)
            a.add(A.cut(f"M{k}_cov{side}", TW / "tw_m_cover.json", T, M))
            a.fixed(f"M{k}_cov{side}", "M")
    rings = []
    for side, sx in (("R", 1), ("L", -1)):
        for k, z0 in enumerate(zF):
            for j, zr in enumerate((25.0, 75.0)):
                rings.append((f"rF{side}{2 * k + j}", "F", sx, z0 + zr, f"F{side}{k}_in"))
        for k, z0 in enumerate(zM):
            for j, zr in enumerate((25.0, 75.0)):
                rings.append((f"rM{side}{2 * k + j}", "M", sx, z0 + zr, f"M{k}_in"))
    for nm, wall, sx, z, parent in rings:
        piv = np.array([sx * W.XC, W.PIV[wall], z])
        e = (0, W.SY[wall], 0)
        if MODE == "free":
            a.add(tail_ring(nm, piv, W.SY[wall]))
        else:
            a.add(A.ring(nm, piv + W.RHO * np.array(e), e, W.RHO, W.WIRE, color="darkorange"))
            lim = math.radians(72.75)
            a.hinge(nm, parent, tuple(piv), (1, 0, 0), range=(0.0, lim) if wall == "F" else (-lim, 0.0))
    a.slide("M", "floor", (0, 0, 0), (0, 0, 1), range=(-S / 2 - s - 1, S / 2 - s + 1))
    if balls:
        fr = json.loads((ROOT / "parts/walls/frames.json").read_text())
        for side, sx in (("R", 1), ("L", -1)):
            for sec in range(NS // 2):
                for b in fr[0]["balls"]:
                    a.add(A.ball(f"ball{side}{sec}_{b[0]}", (sx * b[1], b[2], b[3] + 200 * sec)))
    a.meta = {"W": W, "s": s, "zF": [-25.0 + 200 * k for k in range(NS // 2)], "zM": zM, "S": S}
    return a


RL.build = build
