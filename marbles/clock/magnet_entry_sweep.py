#!/usr/bin/env python3
"""Clearance over the swing (+-SWING, M on the link: s = -E tan(theta)): every rig part of the magnet-pocket entry and
the lift's bottom (F's lowest plies + beams + ring, M's 2040 + extension + rings) against the fixed nub (2020, cap,
keepers) and the queued balls behind the waiting one. Lift frame; pivot 1050 over F's bottom (z -25, ASSUMED)."""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import knock3d as K3  # noqa: E402
import magnet_entry_parts as ME  # noqa: E402
import pickup2_parts as PP  # noqa: E402
import pickup2_sweep_check as SC  # noqa: E402
import wall_test as W  # noqa: E402

SWING, E, PIVZ = 440.0, 192.0, -25.0 + 1050.0


def box_pts(x0, x1, y0, y1, z0, z1, d=1.5):
    xs, ys, zs = (np.arange(a, b + d, d) for a, b in ((x0, x1), (y0, y1), (z0, z1)))
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    P = np.column_stack([X.ravel(), Y.ravel(), Z.ravel()])
    on = (np.isclose(P[:, 0], xs[0]) | np.isclose(P[:, 0], xs[-1]) | np.isclose(P[:, 1], ys[0]) |
          np.isclose(P[:, 1], ys[-1]) | np.isclose(P[:, 2], zs[0]) | np.isclose(P[:, 2], zs[-1]))
    return P[on]


def ring_pts(xc, yc, z, n=60):
    a = np.linspace(0, 2 * math.pi, n)
    return np.column_stack([xc + W.RHO * np.cos(a), yc + W.RHO * np.sin(a), np.full(n, z)])


def dring_pts(sx, z, d_flat, fold=0.0, n=97):
    """M ring (hinged on its back wire at y PIV_M) squeezed flat on its lane-inward side, d_flat from the hoop centre
    (d_flat 0: round); folded up by `fold` deg about the hinge (x stays put, so the flat stays at the same x)."""
    a = np.linspace(0, 2 * math.pi, n)
    lx, ly = W.RHO * np.cos(a), -W.RHO + W.RHO * np.sin(a)       # hoop rel. the hinge
    if d_flat > 0:
        lx = -sx * np.minimum(-sx * lx, d_flat)
    f = math.radians(fold)
    return np.column_stack([sx * W.XC + lx, W.PIV["M"] + ly * math.cos(f), z - ly * math.sin(f)])


def ring_vs_pocket(d_flat, smax=90.0):
    """rig vs rig: M's low rings (round or D) against the pocket walls + magnets, over M's whole stroke and fold."""
    walls = [(q.name, SC.samples(q)) for q in ME.parts() if q.name == "pk3_wall"]
    for sx in (1, -1):
        xw = sx * (W.XC - W.R - W.T - ME.C["MAG_T"] / 2)
        walls.append(("magnet", box_pts(xw - 1, xw + 1, ME.C["WALL_Y0"], ME.C["WALL_Y1"],
                                        ME.C["ZB"] + ME.C["MAG_DZ"] - ME.C["MAG_H"] / 2,
                                        ME.C["ZB"] + ME.C["MAG_DZ"] + ME.C["MAG_H"] / 2, d=0.5)))
    out = {}
    for z0 in (ME.C["M_RING"], 25.0, 75.0):
        df = d_flat if z0 < 50 else 0.0                        # only the two lowest are D-rings
        for s in np.arange(-smax, smax + 0.5, 1.0):
            if not -75.0 < z0 + s < 5.0:                       # nowhere near the pocket (z -48..-20)
                continue
            for fold in (0.0, 30.0, 60.0, 72.75):
                P = np.vstack([dring_pts(sx, z0 + s, df, fold) for sx in (1, -1)])
                for nm, Q in walls:
                    dm = float(np.min(np.linalg.norm(P[:, None, :] - Q[None, :, :], axis=2))) - 1.025
                    if dm < out.get((z0, nm), (1e9,))[0]:
                        out[(z0, nm)] = (dm, s, fold)
    for (z0, nm), (dm, s, fold) in sorted(out.items()):
        print(f"M ring {z0:+5.0f} (D {d_flat if z0 < 50 else 0:g}) vs {nm:8s}: least {dm:6.2f} mm at s {s:+.0f}, fold {fold:g}")


def main():
    fx, balls = ME.fixed()
    fixed = [(q.name, K3.Prism(q)) for q in fx]
    queue = balls[1:]
    rigF, rigM = [], []                                       # (name, points, radius); M ones move with s
    for q in ME.parts():
        (rigM if q.name.startswith("pk3_mext") else rigF).append((q.name, SC.samples(q), 0.0))
    for sx in (1, -1):
        xw = sx * (W.XC - W.R - W.T - ME.C["MAG_T"] / 2)
        rigF.append(("magnet", box_pts(xw - 1, xw + 1, ME.C["WALL_Y0"] + 0.5, ME.C["WALL_Y1"] - 0.5,
                                       ME.C["ZB"] + ME.C["MAG_DZ"] - ME.C["MAG_H"] / 2,
                                       ME.C["ZB"] + ME.C["MAG_DZ"] + ME.C["MAG_H"] / 2), 0.0))
        rigF.append(("F ring 0", ring_pts(sx * W.XC, W.PIV["F"] + W.RHO, 0.0), W.RWS if hasattr(W, "RWS") else 1.025))
        rigF.append(("F 2040", box_pts(sx * 54 - 10, sx * 54 + 10, W.F_Y0, W.F_Y0 + 40, -25, 40), 0.0))
        for zr in (ME.C["M_RING"], 25.0, 75.0):
            rigM.append((f"M ring {zr:g}", dring_pts(sx, zr, ME.C["D_FLAT"] if zr < 50 else 0.0), 1.025))
    fi, fo = W.wall_plies("F", [0, 50, 100, 150], -25.0, 40.0)
    for nm, g, y0 in (("F inner ply", fi, -W.T), ("F outer ply", fo, -2 * W.T)):
        for sx in (1, -1):
            q = PP.Part(nm, g if sx > 0 else __import__("shapely.affinity", fromlist=["scale"]).scale(g, -1, 1, origin=(0, 0)),
                        (0, y0 + W.T, 0), (1, 0, 0), (0, 0, -1))
            q.geom = __import__("shapely.affinity", fromlist=["scale"]).scale(q.geom, 1, -1, origin=(0, 0))
            rigF.append((nm, SC.samples(q), 0.0))
    rigM.append(("M 2040", box_pts(-10, 10, W.M_Y0, W.M_Y0 + 40, -20, 60), 0.0))
    th_m = math.asin(SWING / 1050.0)
    piv = np.array([0, 0, PIVZ])
    res = {}
    for th in np.concatenate([np.linspace(-th_m, th_m, 301), np.linspace(-0.06, 0.06, 241)]):
        Ry = K3.rot("y", -math.degrees(th))
        s = -E * math.tan(th)
        for group, sh in ((rigF, 0.0), (rigM, s)):
            for nm, P, rad in group:
                Wp = (P + np.array([0, 0, sh]) - piv) @ Ry.T + piv
                for fn, fb in fixed:
                    dmin = float(np.min(SC.sdist(fb, Wp))) - rad
                    if dmin < res.get(nm, (1e9,))[0]:
                        res[nm] = (dmin, fn, math.degrees(th))
                for k, b in enumerate(queue):
                    dmin = float(np.min(np.linalg.norm(Wp - b, axis=1))) - W.R - rad
                    if dmin < res.get(nm, (1e9,))[0]:
                        res[nm] = (dmin, f"queued ball {k + 1}", math.degrees(th))
    for nm, (dm, fn, th) in sorted(res.items(), key=lambda kv: kv[1][0]):
        print(f"{nm:18s} least clearance {dm:7.2f} mm  to {fn:20s} at {th:+.2f} deg")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "rings":
        ring_vs_pocket(float(sys.argv[2]) if len(sys.argv) > 2 else 0.0)
    else:
        main()
