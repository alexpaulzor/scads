#!/usr/bin/env python3
"""Static stills of the EXACT assembly a simulation runs (same manifest, same env: STROKE_SIM, E_LINK, ...), right lane
only, spares and floor left out: a whole-lane view plus close-ups of the entry and the exit, so what is tested can be
seen before (and alongside) its results.

    STROKE_SIM=105 E_LINK=200 python3 marbles/validate/stills.py ring_lift_ends_dyn
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import report  # noqa: E402
from run import load  # noqa: E402


def section_panel(ax, a, worlds, origin, normal, axes, title, lims, label_prefixes=()):
    """every part cut by the plane (origin, normal), drawn in the plane's 2D axes (indices into xyz), coloured by part"""
    from matplotlib.patches import Polygon as MPoly
    for n, w in worlds.items():
        try:
            sec = w.section(plane_origin=origin, plane_normal=normal)
        except Exception:
            sec = None
        if sec is None:
            continue
        p = a.parts[n]
        col = p.color if p.color else report.KIND_COLOR.get(p.kind, "0.6")
        for ent in sec.discrete:
            pts = np.asarray(ent)[:, axes]
            ax.add_patch(MPoly(pts, closed=True, fc=col, ec="k", lw=0.3, alpha=0.9))
        if any(n.startswith(pf) for pf in label_prefixes):
            c = np.asarray(sec.vertices)[:, axes].mean(0)
            ax.annotate(n, c, fontsize=6, ha="center")
    ax.set_xlim(*lims[0]); ax.set_ylim(*lims[1]); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_title(title, fontsize=9); ax.tick_params(labelsize=6)


def main(name):
    mod = load(name)
    a = mod.build()
    W = a.meta["W"]
    worlds = {n: p.world() for n, p in a.parts.items() if p.kind != "ground" and not n.startswith("spare")}
    zF = a.meta.get("zF", [0])
    ze, zx = zF[0] - 100, zF[-1] + 200
    S = a.meta.get("S")
    lab = ("ent", "ext", "Mx_", "rbase", "rail", "guard", "queue", "rFR", "rMR", "rM", "rent", "rext", "M0", "FR0")
    fig, axs = plt.subplots(1, 3, figsize=(20, 13), gridspec_kw=dict(width_ratios=[1, 1, 1.1]))
    lo = min(w.bounds[0][2] for w in worlds.values()); hi = max(w.bounds[1][2] for w in worlds.values())
    section_panel(axs[0], a, worlds, (W.XC, 0, 0), (1, 0, 0), [1, 2],
                  f"SIDE SECTION along the right lane's ball path (x = {W.XC:g}), M at s = {a.meta.get('s', 0):+g}\n"
                  "left: the ramp (plywood side); F walls; M walls on the right", ((-70, 60), (lo - 5, hi + 5)), lab)
    section_panel(axs[1], a, worlds, (0, W.PIV["F"] + 4, 0), (0, 1, 0), [0, 2],
                  f"FRONT SECTION across both lanes through the F rings' line (y = {W.PIV['F'] + 4:.1f})",
                  ((-75, 75), (lo - 5, hi + 5)), ("rFR", "rFL", "rent", "rext"))
    if not any(n.startswith("rbase") for n in worlds):
        axs[2].axis("off")
    else:
      section_panel(axs[2], a, worlds, (0, 0, ze + 25.5), (0, 0, 1), [0, 1],
                  f"PLAN SECTION at the entry's feed ring (z = {ze + 25.5:g}): ramp, guards, rails, M beam",
                  ((-75, 75), (-70, 60)), ("rbase", "rail", "guard", "queue", "M"))
    fig.suptitle(f"{a.name}: the assembly as simulated (stroke {S}). tan: cut ply; khaki: M extensions (NOT cut yet); "
                 "teal: strips/rails; gold: F rings; orange: M rings; blue: balls; grey: 2040s", fontsize=10)
    fig.tight_layout()
    out = HERE / "reports" / a.name / "assembly_stills.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=95)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
