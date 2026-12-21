#!/usr/bin/env python3
"""parts vs parts over the whole swing: every cut RIG part (and the wire T/lid) sampled (1 mm on edges, 2 mm on faces,
both faces), carried through the pendulum's arc (-SWING_MAX..+SWING_MAX at F's bottom), against the FIXED bodies the
sim uses (the 2020's two slot lips as 20-deep blocks, the keepers, the cap). Prints the least clearance per rig part and
where it happens. (The frame and hopper sit at y <= frame_y; the rig's backmost part is checked against that in y.)"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely import contains_xy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import knock3d as K3  # noqa: E402
import pickup2 as P2  # noqa: E402
import pickup2_parts as PP  # noqa: E402


def samples(q, de=1.0, df=2.0):
    g = q.geom
    pts = []
    for ring in [g.exterior] + list(g.interiors):
        L = ring.length
        for s in np.arange(0, L, de):
            pts.append(ring.interpolate(s).coords[0])
    x0, y0, x1, y1 = g.bounds
    X, Y = np.meshgrid(np.arange(x0, x1, df), np.arange(y0, y1, df))
    m = contains_xy(g, X.ravel(), Y.ravel())
    pts += list(zip(X.ravel()[m], Y.ravel()[m]))
    uv = np.array(pts)
    out = []
    for w in (0.0, q.thick):
        out.append(q.o + uv[:, :1] * q.u + uv[:, 1:2] * q.v + w * q.n)
    return np.vstack(out)


def sdist(fb, W):
    """signed distance (negative = inside) from points W to a fixed body: oriented Box or cut-part Prism"""
    if isinstance(fb, K3.Prism):
        q = W - fb.o
        uv = np.column_stack([q @ fb.u, q @ fb.v])
        w = q @ fb.n
        ya, yb = fb.a[:, 1], fb.b[:, 1]
        cr = (ya[None, :] > uv[:, 1:2]) != (yb[None, :] > uv[:, 1:2])
        with np.errstate(divide="ignore", invalid="ignore"):
            xi = fb.a[None, :, 0] + (uv[:, 1:2] - ya[None, :]) * fb.ab[None, :, 0] / (yb - ya)[None, :]
        inside = (np.count_nonzero(cr & (xi > uv[:, :1]), axis=1) % 2) == 1
        t = np.clip(((uv[:, None, :] - fb.a[None]) * fb.ab[None]).sum(2) / fb.ab2[None], 0, 1)
        pts = fb.a[None] + t[..., None] * fb.ab[None]
        de = np.sqrt(((pts - uv[:, None, :]) ** 2).sum(2)).min(1)       # to the outline, in plane
        dw_out = np.maximum(np.maximum(-w, w - fb.th), 0.0)
        out_d = np.where(inside, dw_out, np.hypot(de, dw_out))
        in_d = np.minimum(de, np.minimum(w, fb.th - w))
        return np.where(inside & (w >= 0) & (w <= fb.th), -in_d, out_d)
    q = (W - fb.c) @ fb.R
    qc = np.clip(q, -fb.h, fb.h)
    out_d = np.linalg.norm(q - qc, axis=1)
    in_d = np.min(fb.h - np.abs(q), axis=1)
    return np.where(out_d > 0, out_d, -in_d)


def main():
    p = dict(P2.P)
    d = P2.derived(p)
    PL = p["PEND_L"]
    fixed, rig = K3.build(p, d)
    bodies = [(q.name, samples(q)) for q in PP.rig_parts(p, d)]
    for b in rig:
        if isinstance(b, K3.Seg):
            n = max(2, int(np.linalg.norm(b.b - b.a) / 0.5))
            pts = np.array([b.a + (b.b - b.a) * t for t in np.linspace(0, 1, n)])
            bodies.append((b.name + " (wire, r %.2f)" % b.rad, pts, b.rad))
    th_max = math.asin(p["SWING_MAX"] / PL)
    ths = np.concatenate([np.linspace(-th_max, th_max, 241), np.linspace(-0.08, 0.08, 321)])
    worst = {}
    for item in bodies:
        name, P = item[0], item[1]
        rad = item[2] if len(item) > 2 else 0.0
        best = (1e9, None)
        for th in ths:
            Ry = K3.rot("y", -math.degrees(th))
            W = (P - np.array([0, 0, PL])) @ Ry.T
            for fb in fixed:
                dist = sdist(fb, W) - rad
                k = int(np.argmin(dist))
                if dist[k] < best[0]:
                    best = (float(dist[k]), (fb.name, math.degrees(th), W[k].round(1)))
        worst[name] = best
        print(f"{name:34s} least clearance {best[0]:7.2f} mm  to {best[1][0]:10s} at rig {best[1][1]:+.2f} deg, "
              f"world {best[1][2]}", flush=True)
    rig_y_min = min(P[:, 1].min() for _, P, *r in bodies)
    print(f"rig's backmost point y {rig_y_min:.1f}; the frame's face y {d['frame_y']:.1f}: "
          f"{rig_y_min - d['frame_y']:.1f} mm clear (rotation about y keeps y)")
    return worst


if __name__ == "__main__":
    main()
