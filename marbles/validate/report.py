"""Human-readable output for an Assembly check: multi-view PNG (parts coloured + labelled, clashes in red), a motion
GIF from the dynamic run, report.md / report.json, and the registry of validated part files that quickplate reads.
"""
from __future__ import annotations

import datetime
import json
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

REGISTRY_NAME = ".quickplate_validated.json"
VIEWS = {"iso": (28, -55), "front (looking +y)": (0, -90), "side (looking -x)": (0, 0), "top": (90, -90)}
KIND_COLOR = {"cut": "burlywood", "bought": "silver", "ball": "tab:blue", "wire": "0.25", "printed": "tab:orange", "ground": "0.9"}


def _faces(mesh, M=None, clip=None):
    m = mesh if M is None else mesh.copy().apply_transform(M)
    f = m.vertices[m.faces]
    if clip is not None:
        c = f.mean(1)
        f = f[((c >= clip[0]) & (c <= clip[1])).all(1)]
    return f


def _draw(ax, asm, worlds, clashes, elev, azim, label=True, bounds=None, skip_ground=True, clip=False):
    for n, w in worlds.items():
        p = asm.parts[n]
        if p.kind == "ground" and skip_ground:
            continue
        col = p.color if p.color else KIND_COLOR.get(p.kind, "0.6")
        f = _faces(w, clip=bounds if clip else None)
        if len(f):
            pc = Poly3DCollection(f, facecolor=col, edgecolor="none", alpha=0.8 if p.kind != "wire" else 1.0)
            pc.set_zsort("average")
            ax.add_collection3d(pc)
    for c in clashes:
        cm = getattr(asm, "clash_meshes", {}).get((c["a"], c["b"]))
        if cm is not None and len(cm.faces):
            ax.add_collection3d(Poly3DCollection(cm.vertices[cm.faces], facecolor="red", edgecolor="darkred", linewidth=0.3))
        ax.scatter(*c["at"], color="red", s=80, marker="x", depthshade=False)
    if label:
        for n, w in worlds.items():
            p = asm.parts[n]
            if p.kind in ("ground",) or n.startswith("M5_"):
                continue
            pos = w.bounds.mean(0) if bounds is None or not clip else np.clip(w.bounds.mean(0), bounds[0], bounds[1])
            ax.text(*pos, n, fontsize=6 if clip else 5, color="k")
    lo, hi = bounds if bounds is not None else _bounds(asm, worlds)
    c, r = (lo + hi) / 2, (hi - lo).max() / 2 * 1.05
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(elev, azim)
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z"); ax.tick_params(labelsize=5)


def _bounds(asm, worlds):
    b = np.array([w.bounds for n, w in worlds.items() if asm.parts[n].kind != "ground"])
    return b[:, 0].min(0), b[:, 1].max(0)


def views(asm, path, clashes=(), title=""):
    worlds = {n: p.world() for n, p in asm.parts.items()}
    fig = plt.figure(figsize=(16, 13))
    for i, (nm, (el, az)) in enumerate(VIEWS.items()):
        ax = fig.add_subplot(2, 2, i + 1, projection="3d", proj_type="ortho")
        _draw(ax, asm, worlds, clashes, el, az, label=(i == 0))
        ax.set_title(nm, fontsize=9)
    fig.suptitle(title or asm.name, fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=110); plt.close(fig)
    return path


def clash_closeups(asm, clashes, path, n=6, pad=25.0):
    """one zoomed view per clashing pair (first n): where exactly, and which parts"""
    if not clashes:
        return None
    worlds = {k: p.world() for k, p in asm.parts.items()}
    cs = clashes[:n]
    fig = plt.figure(figsize=(5 * min(3, len(cs)), 4.6 * ((len(cs) + 2) // 3)))
    for i, c in enumerate(cs):
        ax = fig.add_subplot((len(cs) + 2) // 3, min(3, len(cs)), i + 1, projection="3d", proj_type="ortho")
        at = np.asarray(c["at"])
        sub = {k: w for k, w in worlds.items() if k in (c["a"], c["b"]) or
               ((w.bounds[0] < at + pad).all() and (w.bounds[1] > at - pad).all() and asm.parts[k].kind != "ground")}
        _draw(ax, asm, sub, [c], 25, -50, label=True, bounds=(at - pad, at + pad), clip=True)
        ax.set_title(f"{c['a']} x {c['b']}\n{c.get('volume', c.get('depth'))} {'mm^3' if 'volume' in c else 'mm deep'} "
                     f"at {[round(v) for v in c['at']]}", fontsize=8)
    fig.tight_layout(); fig.savefig(path, dpi=110); plt.close(fig)
    return path


GIF_VIEWS = (("front", 0, -90), ("iso", 25, -55))


def motion_gif(asm, res, path, views_=GIF_VIEWS, every=1, max_frames=60, t_from=0.0, only=None, bounds=None):
    """re-pose every part by its MuJoCo body's motion (bodies start at the world origin, so the body transform applies
    directly to each part's world mesh), draw ball paths so far"""
    import subprocess
    import tempfile
    m, info = res["model"], res["info"]
    worlds = {n: p.world() for n, p in asm.parts.items() if only is None or only(n)}
    body_of = {}
    for n in worlds:
        g = info["gid"][n]
        body_of[n] = 0 if g == info["ground"] else m.body(info["names"][g]).id
    frames = [f for f in res["frames"] if f[0] >= t_from][::every]
    if len(frames) > max_frames:
        frames = frames[:: int(np.ceil(len(frames) / max_frames))]
    lo, hi = (np.asarray(bounds[0]), np.asarray(bounds[1])) if bounds else _bounds(asm, worlds)
    with tempfile.TemporaryDirectory() as td:
        for fi, (t, xpos, xmat) in enumerate(frames):
            fig = plt.figure(figsize=(6 * len(views_), 6.5))
            posed = {}
            for n, w in worlds.items():
                b = body_of[n]
                M = np.eye(4); M[:3, :3] = xmat[b].reshape(3, 3); M[:3, 3] = xpos[b] * 1000
                o = info["org"].get(info["gid"][n])
                if o is not None:                      # free bodies' frames start at their own centre
                    M = M @ np.array([[1, 0, 0, -o[0]], [0, 1, 0, -o[1]], [0, 0, 1, -o[2]], [0, 0, 0, 1]])
                posed[n] = w.copy().apply_transform(M) if b else w
            for k, (nm, el, az) in enumerate(views_):
                ax = fig.add_subplot(1, len(views_), k + 1, projection="3d", proj_type="ortho")
                _draw(ax, asm, posed, [], el, az, label=False, bounds=(lo, hi) if bounds else (lo - 50, hi + 50),
                      clip=bool(bounds))
                ax.set_title(f"{nm}  t {t:.2f} s", fontsize=9)
            fig.tight_layout(); fig.savefig(Path(td) / f"f{fi:04d}.png", dpi=70); plt.close(fig)
        dt = frames[1][0] - frames[0][0] if len(frames) > 1 else 0.1
        subprocess.run(["convert", "-delay", str(max(2, int(dt * 100))), "-loop", "0", *sorted(str(p) for p in Path(td).glob("f*.png")),
                        str(path)], check=True)
    return path


def write(asm, out_dir, clashes, dyn_res=None, notes=(), extra_md=""):
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    ok = asm.ok()
    dyn_ok = True
    if dyn_res is not None:
        dyn_ok = not dyn_res["collisions"] and not any(b["fell"] or b["tunnel_risk"] for b in dyn_res["balls"].values()) \
            and all(v < 2.0 for v in dyn_res["drift"].values()) and not dyn_res.get("notes")
    status = "PASS" if ok and dyn_ok else "FAIL"
    hashes = asm.part_hashes()
    rep = {"assembly": asm.name, "status": status, "date": datetime.datetime.now().isoformat(timespec="seconds"),
           "static": asm.results, "part_files": hashes, "notes": list(notes)}
    if dyn_res is not None:
        rep["dynamic"] = {k: dyn_res[k] for k in ("collisions", "balls", "drift")}
    (out_dir / "report.json").write_text(json.dumps(rep, indent=1, default=float))
    md = [f"# {asm.name}: {status}", "", f"{rep['date']}. Parts: {len(asm.parts)}, joints: {len(asm.joints)}, "
          f"cut part files covered: {len(hashes)}.", ""]
    for n in notes:
        md.append(f"- {n}")
    md += ["", "## Static checks", ""]
    for r in asm.results:
        if r["check"] == "rests" and r["ok"]:
            continue
        md.append(f"- {'ok  ' if r['ok'] else '**FAIL**'} {r['check']}: {r['msg']}")
    if dyn_res is not None:
        md += ["", "## Dynamic (MuJoCo, gravity on)", ""]
        md.append(f"- collisions deeper than the tolerance along the motion: {len(dyn_res['collisions'])}")
        for c in dyn_res["collisions"][:20]:
            md.append(f"  - **{c['a']} x {c['b']}**: {c['depth']} mm deep at t {c['t']} s near {c['at']}")
        for n, b in dyn_res["balls"].items():
            md.append(f"- {n}: {b['start']} -> {b['end']} (moved {b['moved']}), touching {', '.join(b['touching']) or 'nothing'}"
                      f"{', FELL' if b['fell'] else ''}{', TUNNEL RISK' if b['tunnel_risk'] else ''}")
        for n, v in dyn_res["drift"].items():
            md.append(f"- resting part {n.split('__')[0]} moved {v} mm{' **(unsupported?)**' if v >= 2 else ''}")
    md += ["", extra_md, "", "![views](views.png)"]
    if (out_dir / "clashes.png").exists():
        md.append("![clashes](clashes.png)")
    views_gif = Path(__file__).resolve().parent.parent / "views" / f"validate_{asm.name}.gif"
    if views_gif.exists():
        md.append(f"![motion]({os.path.relpath(views_gif, out_dir)})")
    (out_dir / "report.md").write_text("\n".join(md) + "\n")
    return status, rep


def register(rep, report_dir, registry):
    """record each cut part file's hash with this report's status; quickplate looks for this file above its parts"""
    registry = Path(registry)
    reg = json.loads(registry.read_text()) if registry.exists() else {}
    for f, h in rep["part_files"].items():
        e = reg.setdefault(h, {"file": os.path.relpath(f, registry.parent), "assemblies": {}})
        e["file"] = os.path.relpath(f, registry.parent)
        e["assemblies"][rep["assembly"]] = {"status": rep["status"], "date": rep["date"],
                                            "report": os.path.relpath(Path(report_dir) / "report.md", registry.parent)}
    registry.write_text(json.dumps(dict(sorted(reg.items(), key=lambda kv: kv[1]["file"])), indent=1) + "\n")
