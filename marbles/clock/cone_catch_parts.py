#!/usr/bin/env python3
"""ONE compact ply3 job per cone stage, nested: the top ring (the cone hangs in it by its rim), the notched collar layer,
the bottom collar layer, the O-ring + chute wall (middle guide) and the chute floor, from cone_catch_sketch.py.
Greedy nesting: biggest part first, each tried at every ROT_STEP rotation on a GRID-mm grid (inside other parts' holes
too), kept where the job's bounding box grows least; parts at least GAP apart.
    python3 marbles/clock/cone_catch_parts.py      # -> marbles/gcode/cone_stage_<W>x<H>_ply3.gcode + views/cone_stage.png
"""
import math
import sys
import time
from pathlib import Path

from shapely import affinity, prepared
from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from laser_parts import gcode  # noqa: E402
import cone_catch_sketch as C  # noqa: E402

MAT, GAP, GRID, ROT_STEP = "ply3", 3.0, 3.0, 10
MAX_X, MAX_Y = 379.0, 291.0


def stage_parts():
    floor, ring, posts = C.parts()
    holes = unary_union([Point(q).buffer(C.M3_R, 24) for q in posts])
    top, bottom, lip = C.collar()
    tr, shared, _, _ = C.top_ring()
    return [("top ring", tr), ("chute floor", floor.difference(holes)), ("O-ring + chute wall", ring.difference(holes)),
            ("collar top (notched)", top), ("collar bottom", bottom)], lip


def at_origin(g):
    b = g.bounds
    return affinity.translate(g, -b[0], -b[1])


def nest(parts):
    placed = []                                              # (name, geometry)
    t0 = time.time()
    for name, g in parts:
        best = None
        rots = range(0, 360, ROT_STEP)
        if not placed:                                       # first part: the rotation with the smallest bounding box
            g2 = min((at_origin(affinity.rotate(g, a, origin="centroid")) for a in rots),
                     key=lambda q: (q.bounds[2] * q.bounds[3], q.bounds[3]))
            placed.append((name, g2)); continue
        used = unary_union([q for _, q in placed])
        keep_out = prepared.prep(used.buffer(GAP, join_style=2))
        ub = used.bounds
        for a in rots:
            r = at_origin(affinity.rotate(g, a, origin="centroid"))
            w, h = r.bounds[2], r.bounds[3]
            xs = [ub[0] - w + i * GRID for i in range(int((ub[2] - ub[0] + 2 * w) / GRID) + 1)]
            ys = [ub[1] - h + j * GRID for j in range(int((ub[3] - ub[1] + 2 * h) / GRID) + 1)]
            for x in xs:
                for y in ys:
                    nx0, ny0 = min(ub[0], x), min(ub[1], y)
                    nx1, ny1 = max(ub[2], x + w), max(ub[3], y + h)
                    if nx1 - nx0 > MAX_X or ny1 - ny0 > MAX_Y:
                        continue
                    score = ((nx1 - nx0) * (ny1 - ny0), ny1 - ny0)
                    if best is not None and score >= best[0]:
                        continue
                    if keep_out.intersects(box(x, y, x + w, y + h)):    # cheap reject only if the bbox is fully clear? no:
                        q = affinity.translate(r, x, y)
                        if keep_out.intersects(q):
                            continue
                    else:
                        q = affinity.translate(r, x, y)
                    best = (score, q)
        if best is None:
            raise SystemExit(f"no room for {name}")
        placed.append((name, best[1]))
        print(f"  placed {name}: job {best[0][0] / best[0][1]:.0f} x {best[0][1]:.0f} ({time.time() - t0:.0f} s)")
    return placed


if __name__ == "__main__":
    parts, lip = stage_parts()
    parts.sort(key=lambda p: -p[1].area)
    placed = nest(parts)
    T, kerf, _ = gcode.fit(MAT)
    job = gcode.job(MAT)
    gs = [q.buffer(kerf / 2, join_style=2) for _, q in placed]
    x0 = min(g.bounds[0] for g in gs); y0 = min(g.bounds[1] for g in gs)
    gs = [affinity.translate(g, -x0, -y0) for g in gs]
    x1 = max(g.bounds[2] for g in gs); y1 = max(g.bounds[3] for g in gs)
    gap = min(gs[i].distance(gs[j]) for i in range(len(gs)) for j in range(i + 1, len(gs)))
    assert gap >= GAP - kerf - 1e-6 and y1 < 292 and x1 <= MAX_X, (gap, x1, y1)
    cuts = []
    for g in gs:
        cuts += [gcode.Polyline(list(r.coords), True) for r in g.interiors]
        cuts.append(gcode.Polyline(list(g.exterior.coords), True))
    cuts = gcode.order(cuts)
    stem = gcode.name("cone_stage", x1, y1, MAT)
    lines = gcode.preamble(job, title=f"{stem} -- marbles/clock/cone_catch_parts.py",
                           notes=["one cone stage: top ring, collar top (notched), collar bottom, O-ring + chute wall, chute floor",
                                  f"M3 holes 3.1, cone fits +{C.FIT:g}; {MAT}: T {T}, kerf {kerf}; X0 Y0 = bottom-left"])
    for i, c in enumerate(cuts, 1):
        lines += gcode.cut(c, job, i, len(cuts))
    p = gcode.write(HERE.parent / "gcode" / f"{stem}.gcode", lines)
    print(f"{p.name}: {len(cuts)} cuts, {x1:.2f} x {y1:.2f}, parts >= {gap:.2f} apart")
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 8 * y1 / x1 + 0.5))
    for (name, _), g in sorted(zip(placed, gs), key=lambda t: -t[1].area):
        ax.fill(*g.exterior.xy, fc="burlywood", ec="k")
        for r in g.interiors:
            ax.fill(*r.xy, fc="w", ec="k")
    for (name, _), g in zip(placed, gs):
        c = g.representative_point(); ax.text(c.x, c.y, name, fontsize=7, ha="center")
    ax.set_aspect("equal"); ax.set_title(p.stem, fontsize=9)
    plt.savefig(HERE.parent / "views" / "cone_stage.png", dpi=80, bbox_inches="tight")
