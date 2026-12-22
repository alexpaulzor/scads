#!/usr/bin/env python3
"""Pack every image version ever committed under marbles/ (plus local G-code footprints) into a browsable gallery:
per-family JSON bundles (base64 JPEG; GIFs as frame lists), a thumbnail bundle and an index. No rendering: only
re-encoding what exists.   python3 marbles/clock/gallery_build.py OUTDIR"""
import base64, collections, io, json, re, subprocess, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, check=True).stdout

ALIAS = {"pend": "pendulum", "esc": "escapement", "ct": "clock", "thumbs": "views", "photo1": "photos", "photo2": "photos",
         "photo3": "photos", "pickup2": "pickup", "lift": "lift", "entry": "lift_ends", "exit": "lift_ends",
         "wall": "ring_lift", "ring": "ring_lift", "rig": "rig", "validate": "validate"}
CUT = {i: "cut and built" for i in range(62, 68)}
CUT.update({i: "withdrawn (deleted)" for i in (70, 71, 72)})


def family(path):
    b = Path(path).stem.lower()
    if "/gcode/" in path or re.match(r"f\d+_", b):
        return "gcode"
    if "rig_views" in path: return "rig"
    if "pickup2_views" in path: return "pickup"
    t = re.split(r"[_\-\d]", b)[0] or b
    if b.startswith("lift_ends") or b.startswith("lift_entry") or b.startswith("lift_exit"): return "lift_ends"
    return ALIAS.get(t, t)


def enc(im, w):
    im = im.convert("RGB")
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=70, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


# versions from history (added/modified), deletions
log = git("log", "--format=C %H %ad %s", "--date=iso-strict", "--name-status", "--", "marbles/*.png", "marbles/*.gif",
          "marbles/*.jpg").decode(errors="replace").splitlines()
vers, deleted, cur = [], {}, None
for ln in log:
    if ln.startswith("C "):
        _, h, d, *s = ln.split(" ", 3)
        cur = (h, d, s[0] if s else "")
        continue
    p = ln.split("\t")
    if len(p) < 2: continue
    st, path = p[0], p[-1]
    if st.startswith("D"):
        deleted.setdefault(path, cur)
    elif not path.startswith("marbles/validate/reports"):
        vers.append(dict(path=path, commit=cur[0], date=cur[1], msg=cur[2]))
vers.sort(key=lambda v: v["date"])
# local G-code footprints (gitignored) with the ledger's dates
ledger = {}
lp = Path("/home/user/cnc_vibes/gcode_ids.tsv")
if lp.exists():
    for ln in lp.read_text().splitlines():
        if ln.startswith("#") or not ln.strip(): continue
        i, stem, _, t = ln.split("\t")[:4]
        ledger[stem] = (int(i), t)
for f in sorted((ROOT / "marbles" / "gcode").glob("*.png")):
    m = re.match(r"f(\d+)_(.*?)(_nc)?$", f.stem)
    if not m: continue
    i, stem = int(m.group(1)), m.group(2)
    t = ledger.get(stem, (i, ""))[1]
    vers.append(dict(path=str(f.relative_to(ROOT)), commit="", date=t or "2026-12-16T00:00:00Z", local=True,
                     msg=("footprint rendered from the G-code itself" if m.group(3) else "plate layout") + f" (f{i})"))
vers.sort(key=lambda v: v["date"])

latest = {}
for v in vers: latest[v["path"]] = v["commit"]
bundles = collections.defaultdict(dict)
thumbs, index = {}, []
for k, v in enumerate(vers):
    sid = f"s{k}"
    try:
        raw = (ROOT / v["path"]).read_bytes() if v.get("local") else git("show", f"{v['commit']}:{v['path']}")
        im = Image.open(io.BytesIO(raw))
    except Exception as e:
        print("skip", v["path"], e); continue
    fam = family(v["path"])
    nfr = getattr(im, "n_frames", 1)
    if nfr > 1:
        step = max(1, -(-nfr // 40))
        frames, durs = [], []
        for i in range(0, nfr, step):
            im.seek(i); frames.append(enc(im.copy(), 480)); durs.append(im.info.get("duration", 100) * step)
        bundles[fam][sid] = dict(frames=frames, durs=durs)
        im.seek(0)
    else:
        bundles[fam][sid] = dict(img=enc(im, 1000))
    thumbs[sid] = enc(im, 220)
    fm = re.search(r"\bf(\d{1,3})_", Path(v["path"]).name)
    fid = int(fm.group(1)) if fm else None
    status = []
    if fid is not None:
        status.append(CUT.get(fid, "G-code issued (cut status not recorded)"))
    if v["path"] in deleted and latest[v["path"]] == v["commit"]:
        status.append("file later deleted")
    if not v.get("local") and latest[v["path"]] != v["commit"]:
        status.append("superseded (overwritten later)")
    index.append(dict(id=sid, path=v["path"], name=Path(v["path"]).name, date=v["date"][:16].replace("T", " "),
                      commit=v["commit"][:8], msg=v["msg"], fam=fam, frames=nfr, status=status, fid=fid))
where = {}
for fam, b in bundles.items():                   # chunks of ~10 MB (the host's per-file limit is 32)
    part, size, n = {}, 0, 0
    items = list(b.items())
    for j, (sid, val) in enumerate(items):
        part[sid] = val; size += len(json.dumps(val))
        if size > 10e6 or j == len(items) - 1:
            fn = f"b_{fam}_{n}.json"
            (OUT / fn).write_text(json.dumps(part))
            for k_ in part: where[k_] = fn
            part, size, n = {}, 0, n + 1
for it in index:
    it["bundle"] = where.get(it["id"])
(OUT / "thumbs.json").write_text(json.dumps(thumbs))
(OUT / "index.json").write_text(json.dumps(index))
print(len(index), "slides", len(bundles), "families")
