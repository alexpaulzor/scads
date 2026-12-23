#!/usr/bin/env python3
"""M-driven queue gate for the magnet-on-M feeder. A cam plate on M (behind the magnets, y CAM_Y, clear of F's 2040)
presses a roller follower on a fixed lever; the lever's long arm lifts the pawl between the tip ball and the next one.
The cam's bottom edge is shaped so that, at the follower (world x XF), it sits at H_PRESS for theta in [THA, THB]
(the band where both magnets pass the queue end) and ramps up to clear the follower (H_REST + CLR) outside it.
Everything in the lift frame / world as m_magnet_parts.py. Outputs the cam outline (rig x-z), the pawl height vs
theta (for m_magnet_mj.py TIPPER=4), and the lever.

    python3 marbles/clock/m_gate.py"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m_magnet_parts as MP  # noqa: E402

E, PIV = MP.E, MP.PIV
G = dict(THA=7.2, THB=12.75, RAMP_DEG=0.9, RAMP_UP=1.5, RAMP_DN=0.6, STROKE=5.0, CLR=2.0, ROLLER_R=3.0,
         CAM_Y=43.0,                # cam plate y (behind M's magnets and F's 2040 back face 42.63)
         H_REST=-58.0,              # follower roller top, unpressed (world z)
         LEVER_B=8.0, LEVER_A=29.5, # follower arm / pawl arm (pivot -> follower, pivot -> pawl)
         PAWL_TOP=5.0)              # pawl top over the tip ball's centre when fully up


def follower_xf():
    return MP.derived()["Q"][0]


def world_of(th, xr, zr):
    return (math.sin(th) * (PIV - zr) + math.cos(th) * xr, PIV - (math.cos(th) * (PIV - zr) - math.sin(th) * xr))


def cam_profile(g=G, n=200):
    """rig-frame (x_r, z_r at mid-stroke) points of the cam's bottom edge, one per theta: the M point that is over the
    follower at that theta sits at the wanted world height (roller top + roller radius handled by H_* directly)"""
    xf = follower_xf()
    out = []
    lo, hi = g["THA"] - g["RAMP_UP"], g["THB"] + g["RAMP_DN"]
    for thd in np.linspace(lo - 1.0, hi + 1.0, n):
        if g["THA"] <= thd <= g["THB"]:
            h = g["H_REST"] - g["STROKE"]
        elif lo <= thd < g["THA"]:
            f = (thd - lo) / g["RAMP_UP"]; h = g["H_REST"] + g["CLR"] - f * (g["STROKE"] + g["CLR"])
        elif g["THB"] < thd <= hi:
            f = (hi - thd) / g["RAMP_DN"]; h = g["H_REST"] + g["CLR"] - f * (g["STROKE"] + g["CLR"])
        else:
            h = g["H_REST"] + g["CLR"]
        th = math.radians(thd); s = -E * math.tan(th)
        # solve for the rig point (xr, zr) with world (xf, h): rotate back
        dx, dz = xf, PIV - h
        xr = math.cos(th) * dx - math.sin(th) * dz
        zr = PIV - (math.sin(th) * dx + math.cos(th) * dz)
        out.append((thd, xr, zr - s))                    # zr - s: the cam point's height at mid-stroke
    return np.array(out)


def pawl_table(g=G):
    ths = np.arange(0.0, 26.0, 0.02)
    return ths, np.array([pawl_height(t, g) for t in ths])


def pawl_height(thd, g=G):
    """pawl top over its fully-down position, from the cam: follower depression d (0..STROKE) x LEVER_A/LEVER_B"""
    prof = cam_profile(g)
    xf = follower_xf()
    th = math.radians(thd); s = -E * math.tan(th)
    # the cam point over the follower now: interpolate the profile's world height at xf
    zs = []
    for _, xr, zr0 in prof:
        x, z = world_of(th, xr, zr0 + s)
        zs.append((x, z))
    zs = sorted(zs)
    xs = [p[0] for p in zs]
    if not xs[0] <= xf <= xs[-1]:
        return 0.0
    hz = float(np.interp(xf, xs, [p[1] for p in zs]))
    dep = min(max(g["H_REST"] - hz, 0.0), g["STROKE"])
    return dep * g["LEVER_A"] / g["LEVER_B"]


if __name__ == "__main__":
    prof = cam_profile()
    print(f"cam edge rig x {prof[:, 1].min():.1f}..{prof[:, 1].max():.1f}, z (mid-stroke) {prof[:, 2].min():.1f}..{prof[:, 2].max():.1f}")
    for thd in (6.0, 6.3, 6.6, 7.0, 7.2, 9.0, 12.0, 12.75, 13.2, 13.65, 14.0):
        print(f"theta {thd:5.2f}: pawl up {pawl_height(thd):5.1f} mm (full {G['STROKE'] * G['LEVER_A'] / G['LEVER_B']:.1f})")
