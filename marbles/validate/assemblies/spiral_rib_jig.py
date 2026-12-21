"""Spiral rib jig (marbles/clock/spiral_rib_jig.py) as an assembly: the 8 rib part files that get cut, the 2 x 50 mm
2020 post pieces (upper turned 45 deg) on the M5 rod, an M5 socket head + washer at every rib bolt, the flat 2020
spokes under the ribs' feet, and the 14 ga wire spiral lying in the notches.

build(inner_cut_low=None)  -> the real part files (marbles/parts/spiral_rib_jig/rib*.json)
build(inner_cut_low=9.0)   -> ribs regenerated with the OLD cut-back (commit before 9e161d6): must FAIL on the upper
                              ribs' M5 heads. Regression test for the validator.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent                       # marbles/
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(ROOT / "clock"))
sys.path.insert(0, str(ROOT))
import asm as A  # noqa: E402

PARTS = ROOT / "parts" / "spiral_rib_jig"


def _jig():
    """marbles/clock/spiral_rib_jig.py, loaded fresh (its module constants get patched for the regression build)"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("clock_spiral_rib_jig", ROOT / "clock" / "spiral_rib_jig.py")
    J = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(J)
    return J


def build(inner_cut_low=None, spoke_start=25.0, spokes=True, wire=True):
    J = _jig()
    a = A.Assembly("spiral_rib_jig" + ("" if inner_cut_low is None else f"_inner_cut_low_{inner_cut_low:g}"))
    a.add(A.ground("table"))
    a.add(A.beam2020("post_lo", J.SEG, A.T(0, 0, 0)))
    a.add(A.beam2020("post_hi", J.SEG, A.R("z", 45) @ A.T(0, 0, J.SEG)))
    a.add(A.rod("rod_M5", 5.0, 2 * J.SEG + 10, A.T(0, 0, -2)))
    a.rests("post_lo", "table", "lower post piece stands on the table")
    a.fixed("post_lo", "rod_M5", "M5 rod through the centre bores, nuts both ends")
    a.fixed("post_hi", "rod_M5")
    a.fixed("post_lo", "post_hi", "clamped together on the rod")
    for p in ("post_lo", "post_hi"):
        a.allow("rod_M5", p, "rod in the 2020 centre bore (the 20 x 20 box is drawn solid)")
    a.allow("rod_M5", "table", "rod end / nut below the post (estimate)")
    a.allow("post_lo", "post_hi", "end faces touch")

    if inner_cut_low is not None:
        J.INNER_CUT_LOW = inner_cut_low
    for k in range(J.NSP):
        pose = A.R("z", 45 * k) @ A.T(0, -J.E + J.T / 2, 0) @ A.R("x", 90)
        name = f"rib{k}"
        if inner_cut_low is None:
            rib = a.add(A.cut(name, PARTS / f"{name}.json", J.T, pose))
        else:
            g, *_ = J.rib(k)
            rib = a.add(A.cut_poly(name, g, J.T, pose))
        post = "post_lo" if k % 2 == 0 else "post_hi"
        out = pose[:3, :3] @ np.array([0, 0, 1.0])          # the rib's outer face (away from the post)
        for ring in rib.poly.interiors:
            from shapely.geometry import Polygon
            h = Polygon(ring)
            x0, y0, x1, y1 = h.bounds
            cx, cy = h.centroid.x, h.centroid.y
            if abs(cx) < 1 and x1 - x0 < 6:                 # M5 into the post face's slot
                a.bolt([name, post], A.apply(pose, (cx, cy, J.T)), out, why=f"{name} to {post}")
            elif spokes and y1 - y0 > 6:                    # foot slot: M5 into the spoke's side slot (spoke on the table)
                a.bolt([name, f"spoke{k}"], A.apply(pose, (cx, J.SPOKE_Z[0], J.T)), out, why=f"{name} foot")
        if spokes:
            L = 135.0 - spoke_start
            a.add(A.beam2020(f"spoke{k}", L, A.R("z", 45 * k) @ A.T(spoke_start, 0, 10) @ A.R("y", 90)))
            a.rests(f"spoke{k}", "table", "spoke lies flat on the table")
            a.allow(name, f"spoke{k}", "rib bolted flat to the spoke's side face")
        a.allow(name, post, "rib bolted flat to the post face")
        a.allow(name, "table", "rib's outer end stands on the table")
    if wire:
        cr = [J.crossings(k) for k in range(J.NSP)]
        # the centre is formed by hand (a tail): start the wire just after the last rib's FIRST notch minus one lap, so
        # every rib crossing from there on has a notch
        t0 = max((J.Z_TOP - c[0][1]) / J.DOWN for c in cr if c) - 1 + 1e-3
        ts = np.linspace(t0, J.TURNS, int((J.TURNS - t0) * 256))
        r = J.R_RING + J.P * ts
        pts = np.c_[r * np.cos(2 * np.pi * ts), r * np.sin(2 * np.pi * ts), J.Z_TOP - J.DOWN * ts]
        a.add(A.wire("wire_spiral", pts, J.WIRE))
        for k in range(J.NSP):
            a.rests("wire_spiral", f"rib{k}", "wire lies in the notches")
    return a


# the validator's own regression tests: (build kwargs, expected status, why)
REGRESSIONS = [
    ({"inner_cut_low": 9.0, "spokes": False, "wire": False}, "FAIL",
     "old cut-back (before commit 9e161d6): lower ribs hit the upper ribs' M5 heads"),
    ({"spokes": False, "wire": False}, "PASS", "current rib files, post and bolts only"),
]
NOTES = [
    "Ribs are the real part files (marbles/parts/spiral_rib_jig/rib*.json); post, spokes, rod, M5 heads (socket 8.5 x 5 "
    "+ washer 10 x 1) and the wire are drawn from HANDOFF stream 3 / spiral_rib_jig.py. 2020 is drawn as a solid "
    "20 x 20 box (no slots, sharp corners).",
    "Spokes: drawn on the table from 25 to 135 from the axis. HANDOFF says ~15..135, but flat spokes 45 deg apart "
    "overlap closer than ~24 (try build(spoke_start=15)).",
]
