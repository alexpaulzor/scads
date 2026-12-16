#!/usr/bin/env python3
"""Cut-parts inventory for the pendulum lift (2026-12-16): every distinct ply3 profile, drawn from the real part
generators (short_parts.py at ply3 / 21.2 holes, the v4 entry from rig_bottom.scad), with the quantities for the
column (32 positions) in two STAGGERED layers.

    python3 marbles/clock/pendulum_inventory.py   # -> marbles/views/pendulum_parts_{column_a,column_b,entry}.png
                                                  #    and prints the inventory table (PENDULUM_PARTS.md has it)
"""
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from shapely.geometry import shape  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import short_parts as S  # noqa: E402

VIEWS = HERE.parent / "views"
A_HOLE, B_HOLE = 21.2, 22.5      # layer A: the ball holes; layer B (sieves only): relief, passes to 18.5° (21.2: 15.35°), web 3.75
# Each strip, bottom to top, in positions of 30. Layer B joints are offset an EVEN number of positions (4 = 120 mm) from
# layer A's: the M5 holes sit at odd multiples of 30 from a section's start, so an odd offset would put every layer-B
# hole over solid layer-A wood (the 5-position offset first proposed on 12-16 did exactly that).
# "CK" = the v4 centre keeper (z -15..110, the same length in both layers); "IF3"/"IF4" = top interface (solid, flange, hole).
STACK = {
    "M keeper (double keeper, on M's -y face)": ("dkeeper", {"A": ["CK", 10, 10, 8], "B": ["CK", 4, 10, 10, 4]}),
    "M sieve (double sieve, on M's +y face)": ("dsieve", {"A": [10, 10, 9, "IF3"], "B": [4, 10, 10, 4, "IF4"]}),
    "F sieve, each side (single sieve, on F's -y faces)": ("ssieve", {"A": [10, 10, 10, 2], "B": [4, 10, 10, 8]}),
    "F keeper (front keeper across both F beams, +y)": ("fkeeper", {"A": [10, 10, 10, 2], "B": [4, 10, 10, 8]}),
}
CK_TOP = 110.0     # rig_bottom.scad CK_L for v4: plain keepers start here


def section(kind, n):
    """(shape, length) of one plain section."""
    if n == "IF3":
        return S.double_sieve(3, ["solid", "flange", "hole"])[0]
    if n == "IF4":
        return S.double_sieve(4, ["hole", "solid", "flange", "hole"])[0]
    return {"dkeeper": S.double_keeper, "dsieve": lambda k: S.double_sieve(k)[0], "ssieve": S.sieve,
            "fkeeper": lambda k: S.front_keeper(k, S.FRONT_GAP)}[kind](n)


def small_holes(g, x0):
    from shapely.geometry import Polygon
    out = set()
    for r in g.interiors:
        p = Polygon(r)
        b = p.bounds
        if b[2] - b[0] < 7 and b[3] - b[1] < 7:
            out.add((round(x0 + p.centroid.x, 1), round(p.centroid.y, 1)))
    return out


def check_stagger():
    """Every layer-B piece must have >= 2 M5 holes that line up with layer-A holes (bolts go through both layers);
    no joint may line up across the layers except where both layers share a fixed part (CK top, interface)."""
    S.HOLE_CUT = A_HOLE
    ok = True
    for name, (kind, layers) in STACK.items():
        holes, joints, pieces = {}, {}, {}
        for L, secs in layers.items():
            x = CK_TOP if secs[0] == "CK" else 0.0
            holes[L], joints[L], pieces[L] = set(), [], []
            for n in secs:
                if n == "CK":
                    continue
                g = section(kind, n)
                h = small_holes(g, x)
                holes[L] |= h
                pieces[L].append((n, x, h))
                x += g.bounds[2] - g.bounds[0]
                joints[L].append(x)
        shared_j = sorted(set(joints["A"][:-1]) & set(joints["B"][:-1]))
        print(f"{name}")
        for n, x, h in pieces["B"]:
            m = len(h & holes["A"])
            flag = "" if m >= 2 else "   <-- FEWER THAN 2 THROUGH-BOLTS"
            ok &= m >= 2
            print(f"   B {str(n):>4} at {x:5.0f}: {m} of {len(h)} M5 holes line up with layer A{flag}")
        print(f"   joints A {joints['A'][:-1]}  B {joints['B'][:-1]}  shared {shared_j or 'none'}")
    return ok


def shapes(hole):
    S.HOLE_CUT = hole
    out = {}
    for n in (2, 3, 4, 5, 7, 8, 9, 10):
        out[f"double_keeper_{n}h"] = S.double_keeper(n)
        out[f"double_sieve_{n}h"] = S.double_sieve(n)[0]
        out[f"single_sieve_{n}h"] = S.sieve(n)
        out[f"front_keeper_{n}h"] = S.front_keeper(n, S.FRONT_GAP)
    out["double_interface_3h"] = S.double_sieve(3, ["solid", "flange", "hole"])[0]
    return out


def entry_parts():
    d = HERE.parent / "parts" / "rig_bottom_v4"
    out = {}
    for f in ("v4_side_plate", "v4_back_wall", "v4_floor", "centre_keeper", "centre_keeper_2"):
        p = d / f"{f}.json"
        if p.exists():
            j = json.loads(p.read_text())
            out[f] = shape(j["geometry"])
    return out


def draw(parts, title, out, cols=4):
    n = len(parts)
    rows = (n + cols - 1) // cols
    fig, axs = plt.subplots(rows, cols, figsize=(5 * cols, 3.2 * rows), squeeze=False)
    for ax in axs.flat:
        ax.axis("off")
    for ax, (k, g) in zip(axs.flat, parts.items()):
        ax.axis("on")
        geoms = getattr(g, "geoms", [g])
        for gg in geoms:
            ax.fill(*gg.exterior.xy, color="#d9b77e", ec="#6b4f2a", lw=0.6)
            for r in gg.interiors:
                ax.fill(*r.xy, color="white", ec="#6b4f2a", lw=0.5)
        b = g.bounds
        ax.set_title(f"{k}\n{b[2] - b[0]:.1f} × {b[3] - b[1]:.1f}, {sum(len(gg.interiors) for gg in geoms)} holes", fontsize=9)
        ax.set_aspect("equal")
        ax.tick_params(labelsize=6)
    fig.suptitle(title, fontsize=12)
    fig.tight_layout()
    fig.savefig(out, dpi=90)
    plt.close(fig)
    print(out)


def main():
    a, b = shapes(A_HOLE), shapes(B_HOLE)
    col_a = {k: a[k] for k in ("double_keeper_10h", "double_keeper_8h", "double_sieve_10h", "double_sieve_9h", "double_interface_3h",
                               "single_sieve_10h", "single_sieve_2h", "front_keeper_10h", "front_keeper_2h")}
    b["double_interface_4h"] = S.double_sieve(4, ["hole", "solid", "flange", "hole"])[0]
    col_b = {k + (" (22.5 relief)" if "sieve" in k or "interface" in k else ""): (b if ("sieve" in k or "interface" in k) else a)[k]
             for k in ("double_keeper_4h", "double_sieve_4h", "double_interface_4h", "single_sieve_4h", "single_sieve_8h",
                       "front_keeper_4h", "front_keeper_8h")}
    VIEWS.mkdir(exist_ok=True)
    draw(col_a, "Column, layer A (ply3, 21.2 ball holes) — the 10-position pieces are shared with layer B", VIEWS / "pendulum_parts_column_a.png")
    draw(col_b, "Column, layer B: the extra lengths for the stagger (sieve holes 22.5 relief)", VIEWS / "pendulum_parts_column_b.png")
    draw(entry_parts(), "Entry v4 (rig_bottom.scad, ENTRY = \"v4\")", VIEWS / "pendulum_parts_entry.png", cols=5)
    for name, (kind, layers) in STACK.items():
        print(name)
        for L, secs in layers.items():
            print(f"   layer {L}: " + " + ".join(str(x) for x in secs))
    print()
    if not check_stagger():
        sys.exit("stagger check FAILED")
    print("stagger check OK")

if __name__ == "__main__":
    main()
