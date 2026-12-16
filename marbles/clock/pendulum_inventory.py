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
sys.path.insert(0, str(HERE.parent))
import short_parts as S  # noqa: E402

VIEWS = HERE.parent / "views"
A_HOLE, B_HOLE = 21.2, 21.2      # new pieces match the reused ones (21.2). 22.5 relief on layer B passes to 18.5° (21.2+21.2: 15.35°), web 3.75
# Each strip, bottom to top, in positions of 30. Layer B joints are offset an EVEN number of positions (4 = 120 mm) from
# layer A's: the M5 holes sit at odd multiples of 30 from a section's start, so an odd offset would put every layer-B
# hole over solid layer-A wood (the 5-position offset first proposed on 12-16 did exactly that).
# "CK" = the v4 centre keeper (z -15..110, the same length in both layers); "IF3"/"IF4" = top interface, solid at the very top (see IF_KINDS).
# Reuse plan (2026-12-16, from Alex's photos of the parts on hand). Pieces are "<positions><source>":
#   e = existing piece as cut (21.2 holes), s = existing piece salvaged by knifing off damaged end positions,
#   n = new cut. Salvage cuts go at an EVEN number of positions (60, 120 mm) from the damaged end: the line then runs
#   through the 8.8 web between ball holes and misses the M5 holes, and the piece's holes match a new piece of that
#   length (a 10h cut back by 2 is the same as an 8h). Odd lengths (3, 5, 9, interface) only at a strip's top end.
STACK = {
    "M keeper (double keeper, on M's -y face)": ("dkeeper", {"A": ["CK", "10e", "4e", "8s", "4e", "2e"], "B": ["CK", "8n", "10n", "10n"]}),
    "M sieve (double sieve, on M's +y face)": ("dsieve", {"A": ["10e", "6e", "8s", "5n", "IF3e"], "B": ["4n", "10n", "8n", "6n", "IF4n"]}),
    "F sieve, each side (single sieve, on F's -y faces)": ("ssieve", {"A": ["10e", "10e", "10e", "3e"], "B": ["4e", "10e", "4e", "10e", "4e"]}),
    "F keeper (front keeper across both F beams, +y)": ("fkeeper", {"A": ["10e", "10e", "10e", "2e"], "B": ["4e", "10n", "10n", "8n"]}),
}
CK_TOP = 110.0     # rig_bottom.scad CK_L for v4: plain keepers start here


# The interface as cut, from its SOLID end: solid, flange, hole(, hole). The solid goes at the very top of the column (it
# blocks the lane while M's hole moves away, so other balls can't slip out); the extra IF4 position extends DOWN into
# the column, below IF3's hole. (12-16: the first IF4 put the extra hole beyond the solid; wrong, recut.)
IF_KINDS = {"IF3": ["solid", "flange", "hole"], "IF4": ["solid", "flange", "hole", "hole"]}


def if_cut(n):
    return S.double_sieve(len(IF_KINDS[n]), IF_KINDS[n])[0]


def if_in_column(n):
    """the interface turned solid-end up: x runs bottom -> top along the column like every other section"""
    from shapely import affinity
    g = if_cut(n)
    b = g.bounds
    return affinity.rotate(g, 180, origin=((b[0] + b[2]) / 2, (b[1] + b[3]) / 2))


def section(kind, n):
    """Shape of one plain section; n is an int or a tagged name like "10e" / "IF3n"."""
    if isinstance(n, str) and n != "CK":
        n = n.rstrip("esn")
        n = n if n.startswith("IF") else int(n)
    if n in IF_KINDS:
        return if_in_column(n)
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
        for n, x, h in pieces["A"]:
            m = len(h & holes["B"])
            print(f"   A {str(n):>4} at {x:5.0f}: {m} of {len(h)} M5 holes shared with layer B (bolts through both)")
            ok &= m >= 1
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
    for n in (2, 3, 4, 5, 6, 7, 8, 9, 10):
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


NEW_CUTS = [  # (part name, qty) for the reuse plan; must match STACK's "n" pieces
    ("double_sieve_10h", 1), ("double_sieve_8h", 1), ("double_sieve_6h", 1),
    ("double_sieve_4h", 1), ("double_interface_4h", 1), ("double_sieve_5h", 1),
    ("double_keeper_10h", 2), ("double_keeper_8h", 1), ("front_keeper_10h", 2), ("front_keeper_8h", 1)]


def write_gcode():
    """plate the new cuts (21.2 holes) on 300 x 290 ply3 -> marbles/gcode/f<id>_pend_new_*.nc (short name: the laser
    controller rejects long file names)"""
    from laser_parts import gcode  # noqa: F401  (puts cnc_vibes' quickcut on the path)
    import quickplate
    # cross-check NEW_CUTS against the STACK
    want = {}
    for kind, layers in STACK.values():
        reps = 2 if kind == "ssieve" else 1
        for secs in layers.values():
            for n in secs:
                if isinstance(n, str) and n.endswith("n"):
                    k = n[:-1]
                    name = {"IF4": "double_interface_4h"}.get(k) or {"dkeeper": "double_keeper", "dsieve": "double_sieve",
                            "ssieve": "single_sieve", "fkeeper": "front_keeper"}[kind] + f"_{k}h"
                    want[name] = want.get(name, 0) + reps
    assert want == dict(NEW_CUTS), f"NEW_CUTS {dict(NEW_CUTS)} != STACK {want}"
    S.HOLE_CUT = B_HOLE
    g = shapes(B_HOLE)
    g["double_interface_4h"] = if_cut("IF4")
    pdir = HERE.parent / "parts" / "pendulum_new"
    pdir.mkdir(parents=True, exist_ok=True)
    for old in pdir.glob("*.json"):
        old.unlink()
    files = []
    for name, q in NEW_CUTS:
        f = quickplate.save_part(pdir / f"{name}.json", g[name], name=name)
        files += [f] * q
    gdir = HERE.parent / "gcode"
    for old in gdir.glob("pend_new_*"):
        old.unlink()
    for p in quickplate.plate(files, (300, 290), "ply3", gdir, "pend_new", verbose=False):
        print(p, len(Path(p).name), "chars")


def main():
    a, b = shapes(A_HOLE), shapes(B_HOLE)
    col_a = {k: a[k] for k in ("double_keeper_10h", "double_keeper_8h", "double_sieve_10h", "double_sieve_9h", "double_interface_3h",
                               "single_sieve_10h", "single_sieve_2h", "front_keeper_10h", "front_keeper_2h")}
    b["double_interface_4h"] = if_cut("IF4")
    # the NEW cuts for the reuse plan (everything else is on hand); quantities in PENDULUM_PARTS.md
    new = {"single_sieve_10h ×4": b["single_sieve_10h"], "double_sieve_10h": b["double_sieve_10h"],
           "double_sieve_8h": b["double_sieve_8h"], "double_sieve_6h": a.get("double_sieve_6h") or S.double_sieve(6)[0],
           "double_sieve_4h": b["double_sieve_4h"], "double_interface_4h": b["double_interface_4h"],
           "double_sieve_5h (layer A)": a["double_sieve_5h"], "double_keeper_10h ×2": a["double_keeper_10h"],
           "double_keeper_8h": a["double_keeper_8h"], "front_keeper_10h ×2": a["front_keeper_10h"],
           "front_keeper_8h": a["front_keeper_8h"]}
    col_b = new
    VIEWS.mkdir(exist_ok=True)
    draw(col_a, "Column profiles (ply3, 21.2 ball holes): what the parts on hand are", VIEWS / "pendulum_parts_column_a.png")
    draw(col_b, "Column: the NEW cuts for the reuse plan (21.2 holes); everything else is parts on hand", VIEWS / "pendulum_parts_new_cuts.png")
    draw(entry_parts(), "Entry v4 (rig_bottom.scad, ENTRY = \"v4\")", VIEWS / "pendulum_parts_entry.png", cols=5)
    for name, (kind, layers) in STACK.items():
        print(name)
        for L, secs in layers.items():
            print(f"   layer {L}: " + " + ".join(str(x) for x in secs))
    print()
    if not check_stagger():
        sys.exit("stagger check FAILED")
    print("stagger check OK")
    if "--gcode" in sys.argv:
        write_gcode()

if __name__ == "__main__":
    main()
