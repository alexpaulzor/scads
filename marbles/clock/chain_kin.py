#!/usr/bin/env python3
"""Taut-chain kinematics for the U drive (red team M5). F's frame, pendulum pivot at the origin, z up.
- Chain path, left to right: left anchor (FRAME, rigid) -> over idler 1 (CW) -> under the 26T (CCW) -> over idler 2
  (CW) -> right anchor (FRAME, on a preloaded spring that just takes up length).
- The idlers sit on the circle of radius RHO_L + r_i about the pivot, at +-DA from the 26T's radial line, so their
  tops are on the chain line.
- Because the left end is rigid, the 26T's turn follows from where the chain's material points sit:
    phi = beta_entry - s_entry / r_s   (+ const)
  where s_entry = the chain length from the left anchor to the 26T's entry tangent point, and beta_entry = that
  point's angle on the 26T.
Returns the arm turn vs the pendulum angle, the wraps, and the spring's take-up."""
import math
import numpy as np
import sprocket_parts as SP

RS, RI = SP.pr(SP.N_BIG), SP.pr(SP.N_ID)
XP = 30.0


def cross(a, b): return a[0] * b[1] - a[1] * b[0]


def tangent_pt_circle(P, C, r, cw):
    """tangent from point P to circle (C, r); the chain then wraps the circle cw (True) / ccw. returns the touch point"""
    d = np.subtract(C, P); L = np.hypot(*d)
    a = math.atan2(d[1], d[0]); b = math.asin(r / L); t = math.sqrt(L * L - r * r)
    for ang in (a + b, a - b):
        q = np.array(P) + t * np.array([math.cos(ang), math.sin(ang)])
        c = cross(q - np.array(P), np.subtract(C, q))
        if (c < 0) == cw:                   # circle on the right of travel = turning cw
            return q
    raise ValueError


def tangent_circles(C1, r1, cw1, C2, r2, cw2):
    """tangent segment from circle 1 (leaving it turning cw1) to circle 2 (arriving turning cw2). returns (p1, p2)"""
    C1, C2 = np.array(C1, float), np.array(C2, float)
    d = C2 - C1; L = np.hypot(*d); base = math.atan2(d[1], d[0])
    for s1 in (1, -1):
        for s2 in (1, -1):
            dr = s1 * r1 - s2 * r2
            if abs(dr) > L:
                continue
            phi = math.acos(-dr / L)
            for nn in (base + phi, base - phi):
                n = np.array([math.cos(nn), math.sin(nn)])
                p1 = C1 - s1 * r1 * n; p2 = C2 - s2 * r2 * n
                t = p2 - p1
                if np.hypot(*t) < 1e-9 or abs(np.dot(t, n)) > 1e-6 * np.hypot(*t):
                    continue
                ok1 = (cross(t, C1 - p1) < 0) == cw1
                ok2 = (cross(t, C2 - p2) < 0) == cw2
                if ok1 and ok2:
                    return p1, p2
    raise ValueError


def ang_on(C, p): return math.atan2(p[1] - C[1], p[0] - C[0])


def arc(C, r, p_in, p_out, cw):
    a0, a1 = ang_on(C, p_in), ang_on(C, p_out)
    d = (a0 - a1) if cw else (a1 - a0)
    d %= 2 * math.pi
    return r * d, math.degrees(d)


def rot(p, th):   # world -> F (F turned +th about y: x' = x cos + z sin ...) in the (x, z) plane, matching the SCAD
    t = math.radians(th)
    return np.array([p[0] * math.cos(t) - p[1] * math.sin(t), p[0] * math.sin(t) + p[1] * math.cos(t)])


def layout(rho_l, h, da, anchor_deg):
    S = np.array([XP, -h])
    a_s = math.atan2(XP, h)                                 # 26T radial line, from the down-vertical
    cs = []
    for sg in (-1, 1):
        a = a_s + sg * math.radians(da)
        cs.append(np.array([(rho_l + RI) * math.sin(a), -(rho_l + RI) * math.cos(a)]))
    anchors = [np.array([rho_l * math.sin(a_s + sg * math.radians(anchor_deg)), -rho_l * math.cos(a_s + sg * math.radians(anchor_deg))]) for sg in (-1, 1)]
    return S, cs, anchors


def path(th, S, cs, anchors, rs=None):
    """chain geometry with the pendulum at th (anchors fixed in the world, rotated into F)"""
    rs = rs or RS
    AL, AR = rot(anchors[0], -th), rot(anchors[1], -th)
    C1, C2 = cs
    t1 = tangent_pt_circle(AL, C1, RI, True)
    p1a, ps_in = tangent_circles(C1, RI, True, S, rs, False)
    ps_out, p2a = tangent_circles(S, rs, False, C2, RI, True)
    # last span: from idler 2 to the right anchor (reverse: from AR to idler 2 wrapping ccw when walked backwards)
    t2 = tangent_pt_circle(AR, C2, RI, False)
    a1, w1 = arc(C1, RI, t1, p1a, True)
    a_s, ws = arc(S, rs, ps_in, ps_out, False)
    a2, w2 = arc(C2, RI, p2a, t2, True)
    s_entry = np.hypot(*(t1 - AL)) + a1 + np.hypot(*(ps_in - p1a))
    total = s_entry + a_s + np.hypot(*(p2a - ps_out)) + a2 + np.hypot(*(AR - t2))
    beta = ang_on(S, ps_in)
    return s_entry, beta, total, (w1, ws, w2)


def turn(th_list, rho_l, h, da=20.0, anchor_deg=60.0, rs=None):
    S, cs, anchors = layout(rho_l, h, da, anchor_deg)
    rs = rs or RS
    s0, b0, L0, _ = path(0.0, S, cs, anchors, rs)
    out = []
    for th in th_list:
        s, b, L, w = path(th, S, cs, anchors, rs)
        phi = (b - b0) - (s - s0) / rs            # CCW-positive turn of the sprocket in F's frame (rad)
        out.append((th, math.degrees(phi), L - L0, w))
    return out


if __name__ == "__main__":
    import chain_drive_layout as CL
    for h in (CL.H_ARM,):
        res = turn([-23, -20, -15, -10, -5, 0, 5, 10, 15, 20, 23], CL.RHO_L, h)
        print(f"rho {CL.RHO_L:.1f}, 26T at {h:.1f} below; idlers at +-20 deg on r {CL.RHO_L + RI:.1f}; anchors +-60 deg (left rigid)")
        for th, ph, dl, w in res:
            print(f"  swing {th:+5.1f}: 26T/arm turn {ph:+7.1f} deg (ideal {CL.GAIN * th:+7.1f}); spring takes {dl:+6.1f}; wraps idler1 {w[0]:5.1f} / 26T {w[1]:5.1f} / idler2 {w[2]:5.1f}")
