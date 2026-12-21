#!/usr/bin/env python3
"""One G-code file per hybrid.scad laser part: etch first, then cut.

Each part comes from hybrid.scad's lz_cut_2d / lz_etch_2d (one shared frame),
exported to SVG by OpenSCAD and converted here. Every file is zeroed at the
bottom-left corner of the part's CUT outline: jog the laser to the corner of
the stock you want, zero X and Y there, and run it.

Cutting (emit_cut below): static M3, interior loops first, outer boundary
last. EVERY cut, closed or open, starts with the warmup wiggle (out half
the 1 s warmup distance along the path and back to the start, as
jigsawzall's cutter does), then cuts the whole path hot; closed loops then
keep going one warmup distance past the start so the seam is cut twice.
Etching uses the material's etch recipe with the settings laser_materials.yaml
records as the fix for etch burn-through: 0.3 mm minimum segments and a short
fixed lead-in (each loop traced once, then followed through etch_lead_in_mm
past its start), not the 1 s cut warmup.

    python3 marbles/laser_parts.py                       # all parts
    python3 marbles/laser_parts.py hook_rib backer       # some parts
    python3 marbles/laser_parts.py --material birch3
"""

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCAD = HERE / "hybrid.scad"
ETCH_LEAD_IN_MM = 3.0
ETCH_MIN_SEG_MM = 0.3


def find_quickcut(arg):
    candidates = [Path(arg)] if arg else []
    candidates += [HERE / "cnc_vibes" / "quickcut",               # own repo: cnc_vibes as a submodule
                   HERE.parent.parent / "cnc_vibes" / "quickcut",  # scads/marbles next to a cnc_vibes checkout
                   Path.home() / "src" / "vibes" / "quickcut",
                   Path.home() / "src" / "cnc_vibes" / "quickcut"]
    for c in candidates:
        if (c / "svg2gcode.py").exists():
            return c
    sys.exit("can't find quickcut/svg2gcode.py; pass --quickcut PATH")


_XY_RE = re.compile(r"\b([XY])(-?[0-9.]+)")


# THE G-code core (cnc_vibes/quickcut/gcode.py): every script here emits and writes through it.
sys.path.insert(0, str(find_quickcut(None)))
import gcode  # noqa: E402,F401

# every .nc written through gcode.write gets a footprint render drawn from its own G-code (<name>_nc.png alongside)
_gcode_write = gcode.write


def _write_and_render(path, lines, *a, **k):
    out = _gcode_write(path, lines, *a, **k)
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import nc_render
        nc_render.render(out)
    except Exception as e:  # a render failure must never lose the G-code
        print(f"  (footprint render failed: {e})")
    return out


gcode.write = _write_and_render

# nesting: quickplate's default 1 mm between parts leaves 0.9 mm slivers of stock along long parallel edges, which
# drop out loose (and can flare). Every plate made from here keeps PLATE_GAP between neighbouring parts' cut edges.
PLATE_GAP = 4.0
try:
    import quickplate as _qp
    _qp_plate = _qp.plate

    def _plate(files, stock, material, out_dir, stem, gap=PLATE_GAP, *a, **k):
        return _qp_plate(files, stock, material, out_dir, stem, max(gap, PLATE_GAP), *a, **k)
    _qp.plate = _plate
except ImportError:
    pass


def cut_extent(lines):
    """(w, h) of the G1 moves in a job: gcode.cut_extent"""
    return gcode.cut_extent(lines)

def std_path(out_dir, base, lines, material):
    """<out_dir>/<base>_<W>x<H>_<material>.gcode: gcode.std_path"""
    return gcode.std_path(out_dir, base, lines, material)

def emit_cut(s2g, motion, pl, i, n, job):
    """one cut: gcode.cut (warmup wiggle on every path, passes, loop overlap)"""
    return gcode.cut(pl, job, i, n)

def preamble(s2g, job):
    """gcode.preamble"""
    return gcode.preamble(job)

def part_names(openscad):
    out = subprocess.run([openscad, "-o", "/dev/null", "--export-format", "csg",
                          "-D", 'hy_part="none"', str(SCAD)],
                         capture_output=True, text=True)
    m = re.search(r'ECHO: lz_parts = \[(.*?)\]', out.stderr)
    if m:
        return re.findall(r'"([^"]+)"', m.group(1))
    sys.exit("hybrid.scad didn't echo lz_parts")


def export_svg(openscad, layer, name, path, sheet_th):
    r = subprocess.run([openscad, "-o", str(path), "-D", f'hy_part="lz_{layer}"',
                        "-D", f"sheet_th={sheet_th}",
                        "-D", f'lz_name="{name}"', str(SCAD)],
                       capture_output=True, text=True)
    if layer == "etch" and ("top level object is empty" in r.stderr
                           or "not a 2D object" in r.stderr):
        return None
    if r.returncode != 0 or not path.exists():
        sys.exit(f"openscad failed on {name} {layer}:\n{r.stderr}")
    return path.read_text()


def part_layers(s2g, openscad, name, sheet_th, tmp):
    """{'cut': [Polyline], 'etch': [Polyline]} in mm, machine y-up, hybrid.scad frame."""
    layers = {}
    for layer in ("cut", "etch"):
        svg = export_svg(openscad, layer, name, Path(tmp) / f"{name}_{layer}.svg", sheet_th)
        lines, u = s2g.parse_svg(svg) if svg else ([], 1.0)
        # OpenSCAD's SVG is y-down (y negated); back to machine y-up
        layers[layer] = [s2g.Polyline([(x * u, -y * u) for x, y in pl.points], pl.closed)
                         for pl in lines]
    return layers


def material_fit(material, quickcut=None):
    """(thickness_mm, kerf_mm, slot_extra_mm): gcode.fit"""
    return gcode.fit(material)

def load_profile(material, s_full_power, quickcut):
    """(s2g module, motion module, material dict, CutJob) for a material id: built on gcode.job"""
    sys.path.insert(0, str(find_quickcut(quickcut)))
    import svg2gcode as s2g  # noqa: E402
    import motion  # noqa: E402
    return s2g, motion, gcode.material(material), gcode.job(material, s_full_power=s_full_power)

def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("parts", nargs="*", help="part names (default: all)")
    ap.add_argument("--material", default="ply3")
    ap.add_argument("--s-full-power", type=int, default=1000, help="GRBL $30")
    ap.add_argument("--quickcut", help="path to cnc_vibes/quickcut")
    ap.add_argument("--openscad", default="openscad")
    ap.add_argument("-o", "--out", type=Path, default=HERE / "gcode")
    a = ap.parse_args()

    qc = find_quickcut(a.quickcut)
    sys.path.insert(0, str(qc))
    import svg2gcode as s2g  # noqa: E402
    from materials import SHARED_MATERIALS  # noqa: E402
    import motion  # noqa: E402
    from motion import decimate, follow_through  # noqa: E402
    import yaml  # noqa: E402

    materials = {m["id"]: m for m in yaml.safe_load(Path(SHARED_MATERIALS).read_text())}
    if a.material not in materials:
        sys.exit(f"unknown material {a.material}")
    mat = materials[a.material]
    cut_r, etch_r = mat["laser"], mat.get("etch")
    if not etch_r:
        sys.exit(f"{a.material} has no etch recipe")
    cut_job = s2g.CutJob(feed_mm_per_min=cut_r["feed_mm_per_min"],
                         power_percent=cut_r["power_percent"],
                         passes=cut_r.get("passes", 1), material_id=a.material,
                         s_full_power=a.s_full_power)
    # slot and tab sizes follow the stock: the profile's measured thickness
    sheet_th = mat["thickness_mm"]
    etch_s = round(etch_r["power_percent"] / 100 * a.s_full_power)
    etch_f = etch_r["feed_mm_per_min"]
    etch_on = "M3" if etch_r.get("mode", "static") == "static" else "M4"

    names = a.parts or part_names(a.openscad)
    a.out.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    for name in names:
        layers = part_layers(s2g, a.openscad, name, sheet_th, tmp)
        pts = [p for pl in layers["cut"] for p in pl.points]
        x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts)
        x1, y1 = max(p[0] for p in pts), max(p[1] for p in pts)
        for layer in layers:
            for pl in layers[layer]:
                pl.points = [(x - x0, y - y0) for x, y in pl.points]
                if pl.closed and pl.points[0] != pl.points[-1]:
                    pl.points.append(pl.points[0])
        epts = [p for pl in layers["etch"] for p in pl.points]
        ex = (min(p[0] for p in epts), min(p[1] for p in epts),
              max(p[0] for p in epts), max(p[1] for p in epts)) if epts else None

        g = [f"; {name} -- hybrid.scad / laser_parts.py, {a.material} ({sheet_th} mm thick)",
             f"; X0 Y0 = bottom-left corner of the cut outline; part is "
             f"{x1 - x0:.2f} x {y1 - y0:.2f} mm",
             f"; etch first ({etch_r['power_percent']}% F{etch_f}, "
             f"{ETCH_LEAD_IN_MM}mm lead-in), then cut",
             ]
        if ex:
            g.append(f"; etch extent X{ex[0]:.2f}..{ex[2]:.2f} Y{ex[1]:.2f}..{ex[3]:.2f}")
        g += preamble(s2g, cut_job)
        g += ["; ===== ETCH ====="]
        for i, pl in enumerate(layers["etch"], 1):
            p = decimate(pl.points, ETCH_MIN_SEG_MM)
            if len(p) < 2:
                continue
            g += [f"; --- etch {i}/{len(layers['etch'])} ---",
                  f"G0 X{p[0][0]:.3f} Y{p[0][1]:.3f}", f"{etch_on} S{etch_s}", f"F{etch_f}"]
            g += [f"G1 X{x:.3f} Y{y:.3f}" for x, y in p[1:]]
            if pl.closed:
                g += [f"G1 X{x:.3f} Y{y:.3f}" for x, y in follow_through(p, ETCH_LEAD_IN_MM)]
            g += ["M5", ""]
        g += ["; ===== CUT ====="]
        cuts = s2g.order_cuts(layers["cut"])
        for i, pl in enumerate(cuts, 1):
            g += emit_cut(s2g, motion, pl, i, len(cuts), cut_job)
        out = std_path(a.out, name, g, a.material)
        gcode.write(out, g)
        print(f"{out.name}: {x1 - x0:.2f} x {y1 - y0:.2f} mm, "
              f"{len(layers['etch'])} etch loops, {len(cuts)} cuts")


if __name__ == "__main__":
    main()
