#!/usr/bin/env python3
"""Validate an assembly before its parts are plated: static checks (trimesh + manifold3d), then a MuJoCo run with
gravity if the manifest defines dynamic(). Writes marbles/validate/reports/<assembly>/ (report.md, report.json,
views.png, clashes.png, motion.gif) and records each cut part file's hash + status in marbles/.quickplate_validated.json,
which quickplate checks before nesting.

    python3 marbles/validate/run.py spiral_rib_jig              # manifest: marbles/validate/assemblies/<name>.py
    python3 marbles/validate/run.py spiral_rib_jig --regress    # also the manifest's REGRESSIONS (expected PASS / FAIL)
    python3 marbles/validate/run.py pendulum_fourbar --no-gif

A manifest defines build() -> asm.Assembly, and optionally NOTES, REGRESSIONS and dynamic(asm) -> {seconds,
make_control, analyse, gif_from}. See README.md.
"""
import argparse
import importlib.util
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import report  # noqa: E402

REGISTRY = HERE.parent / report.REGISTRY_NAME


def load(name):
    spec = importlib.util.spec_from_file_location(f"assembly_{name}", HERE / "assemblies" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check(mod, kwargs=None, dynamic=True, gif=True, out_root=HERE / "reports", register=True, quiet=False):
    t = time.time()
    a = mod.build(**(kwargs or {}))
    clashes = a.check_static()
    out = out_root / a.name
    out.mkdir(parents=True, exist_ok=True)
    report.views(a, out / "views.png", clashes, title=f"{a.name}: {'static PASS' if a.ok() else 'static FAIL'}")
    report.clash_closeups(a, clashes, out / "clashes.png")
    if not clashes and (out / "clashes.png").exists():
        (out / "clashes.png").unlink()
    res, extra = None, ""
    if dynamic and hasattr(mod, "dynamic") and not kwargs:
        import dyn
        ad = a
        spec = mod.dynamic(a)
        if spec.get("build"):                   # the dynamic run may need extras (spare balls to feed)
            ad = spec["build"]()
            spec = mod.dynamic(ad)
        res = dyn.run(ad, spec["seconds"], make_control=spec.get("make_control"), init=spec.get("init"),
                      actuators=spec.get("actuators", ()), timestep=spec.get("timestep", 2e-4))
        if spec.get("ignore_fell"):            # balls parked off the lift on purpose (spares, delivered)
            for b in res["balls"].values():
                b["fell"] = False
        if spec.get("analyse"):
            extra, dnotes = spec["analyse"](res, ad)
            res["notes"] = dnotes
        if gif:
            report.motion_gif(ad, res, out / "motion.gif", t_from=spec.get("gif_from", 0.0),
                              only=spec.get("gif_only"), bounds=spec.get("gif_bounds"), views_=spec.get("gif_views", report.GIF_VIEWS))
            if not kwargs:   # a small copy that is committed with the other views (reports/**/motion.gif is gitignored)
                import subprocess
                subprocess.run(["convert", str(out / "motion.gif"), "-layers", "Optimize", "-colors", "64",
                                str(HERE.parent / "views" / f"validate_{a.name}.gif")], check=True)
    status, rep = report.write(a, out, clashes, res, notes=getattr(mod, "NOTES", []), extra_md=extra)
    import os
    if register and not kwargs and not any(k.endswith("_SIM") for k in os.environ):   # sensitivity runs don't register
        report.register(rep, out, REGISTRY)
    if not quiet:
        print(f"{a.name}: {status}  ({time.time() - t:.0f} s)  -> {out / 'report.md'}")
        for r in a.results:
            if not r["ok"]:
                print(f"   FAIL {r['check']}: {r['msg']}")
        if res is not None:
            for c in res["collisions"][:10]:
                print(f"   FAIL motion: {c['a']} x {c['b']} {c['depth']} mm deep at t {c['t']}")
    return status


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("assembly")
    ap.add_argument("--regress", action="store_true")
    ap.add_argument("--no-dynamic", action="store_true")
    ap.add_argument("--no-gif", action="store_true")
    args = ap.parse_args()
    mod = load(args.assembly)
    check(mod, dynamic=not args.no_dynamic, gif=not args.no_gif)
    bad = 0
    if args.regress:
        for kw, want, why in getattr(mod, "REGRESSIONS", []):
            got = check(mod, kw, out_root=HERE / "reports" / "regress", register=False, quiet=True)
            ok = got == want
            bad += not ok
            print(f"   regression {kw}: {got} (expected {want}) {'ok' if ok else 'WRONG'}: {why}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
