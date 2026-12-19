#!/usr/bin/env python3
"""Single parts, each as its own G-code file, with a cut-time estimate (cnc_vibes' grbl_model: the controller's
motion planner at the job's feeds, beam-on dwell included; the machine and sender defaults there are unverified, so
take it as +- a few minutes).

    python3 marbles/clock/ala_carte.py                        # every part below, one file each
    python3 marbles/clock/ala_carte.py keeper faceplate       # just these
    python3 marbles/clock/ala_carte.py section                # one rail's 200 section: plate + its strips
    python3 marbles/clock/ala_carte.py --time f40_keepers...nc   # estimate an existing file

Run ring_test.py / keeper.py / ring_tools.py first: they write the part files.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from laser_parts import gcode  # noqa: E402,F401  (puts quickcut on the path)
import quickplate  # noqa: E402

P = HERE.parent / "parts"
OUT = HERE.parent / "gcode"
PARTS = {   # stem in the file name: the part file
    "keeper": P / "keeper/plate.json",
    "faceplate": P / "ring_test/plate.json",
    "strip2": P / "ring_test/strip_2.json",
    "strip1bot": P / "ring_test/strip_1_bottom.json",
    "strip1top": P / "ring_test/strip_1_top.json",
}


KITS = {    # repeatable sets, each one file: name -> [(part, count)]
    "section": [("faceplate", 1), ("strip2", 4)],          # one rail, one 200 section: plate + 2 strips a layer
}


def cut_time(path):
    """predicted job time in minutes"""
    import grbl_model
    return grbl_model.simulate(Path(path).read_text()).total_s / 60


def main():
    if "--time" in sys.argv:
        for a in sys.argv[sys.argv.index("--time") + 1:]:
            print(f"{Path(a).name}: ~{cut_time(a):.0f} min")
        return
    names = [a for a in sys.argv[1:] if not a.startswith("-")] or list(PARTS)
    for n in names:
        files = [PARTS[k] for k, c in KITS[n] for _ in range(c)] if n in KITS else [PARTS[n]]
        out = quickplate.plate(files, (300, 290), "ply3", OUT, n, verbose=False)
        for p in out:
            print(f"{p.name}: ~{cut_time(p):.1f} min")


if __name__ == "__main__":
    main()
