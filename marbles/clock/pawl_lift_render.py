#!/usr/bin/env python3
"""Renders of pawl_lift.scad (the pawl lift concept): assembled and exploded from front and back, a front
elevation through see-through M plates, side cutaways through each set of pawls, a plan section, a pawl close-up.

    python3 marbles/clock/pawl_lift_render.py   # -> marbles/views/pawl_lift_*.png (+ a contact sheet)
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SCAD = HERE / "pawl_lift.scad"
OUT = HERE.parent / "views"
S = 40.0
LO, HI = -S / 2, S / 2

# name: (title, camera tx,ty,tz,rx,ry,rz,dist, projection, defines)
VIEWS = {
    "iso_front": ("Assembled, from the front (M lowest)", "0,0,65,68,0,32,470", "p", {}),
    "iso_back": ("Assembled, from the back: entry ramps below, exit shelves and deflector on top", "0,20,65,68,0,212,480", "p", {}),
    "exploded_front": ("Exploded, from the front: M's 3 plates + pawls (orange), F's liners + backing (blue)", "0,10,70,70,0,38,640", "p", {"EX": 1}),
    "exploded_back": ("Exploded, from the back", "0,20,70,70,0,215,640", "p", {"EX": 1}),
    "front_ghost": ("Front elevation, M's plates see-through: lanes between the beams, M pawls outside, F pawls inside", "0,0,62,90,0,0,330", "o", {"GHOST_M": "true"}),
    "side_low": ("From the right, near F beam hidden: M lowest. Balls on F's pawls (blue, behind), M's pawls (orange, near) under the next ball", "35,5,62,90,0,90,330", "o", {"HIDE_FR": "true"}),
    "side_high": ("Same, M highest: M's pawls have lifted every ball one position; the top ball meets the deflector", "35,5,62,90,0,90,330", "o", {"HIDE_FR": "true", "s": HI}),
    "side_fpawls": ("Same as M lowest, M's pawls hidden: F's pawls, each holding a ball", "35,5,62,90,0,90,330", "o", {"HIDE_FR": "true", "HIDE_MPAWLS": "true"}),
    "cart_m": ("Close-up, exploded: an M pawl (ply3), its 14ga pin, and pieces of M's face / pin / back plates. The pin lies in the pin plate's channel, trapped by the other two", "26.5,-26,26,64,0,55,175", "p", {"ONLY": '"cart_m"'}),
    "cart_f": ("Close-up, exploded: an F pawl, its pin, and pieces of F's face / pin / spacer liners", "13.5,30,64,64,0,235,175", "p", {"ONLY": '"cart_f"'}),
}


def render(name, cam, proj, defs, size="1100,1100"):
    out = OUT / f"pawl_lift_{name}.png"
    d = {"s": LO, **defs}
    args = []
    for k, v in d.items():
        args += ["-D", f"{k}={v}"]
    subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={cam}", f"--imgsize={size}",
                    f"--projection={proj}", "--colorscheme=Tomorrow", *args, str(SCAD)], check=True, capture_output=True)
    return out


def main():
    paths = []
    for name, (title, cam, proj, defs) in VIEWS.items():
        p = render(name, cam, proj, defs)
        paths.append((p, title))
        print(p)
    p = plan()
    paths.append((p, "Plan (dimensions): beams, M's plates (front), F's liners + backing (back), the two lanes, pawl footprints"))
    # contact sheet with titles
    tiles = []
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
    for p, title in paths:
        im = Image.open(p).convert("RGB").resize((700, 700))
        canvas = Image.new("RGB", (700, 760), "white")
        canvas.paste(im, (0, 60))
        ImageDraw.Draw(canvas).multiline_text((12, 8), "\n".join(_wrap(title, 52)), fill="black", font=font)
        tiles.append(canvas)
    cols = 3
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (700 * cols, 760 * rows), "white")
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols) * 700, (i // cols) * 760))
    sheet.save(OUT / "pawl_lift_sheet.png")
    print(OUT / "pawl_lift_sheet.png")


def plan():
    """dimensioned plan (top view) from pawl_lift_params.scad"""
    import re
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    prm = {}
    for k, v in re.findall(r"(\w+) = ([-\d.]+);", (HERE / "pawl_lift_params.scad").read_text()):
        prm[k] = float(v)
    T, R = prm["T"], prm["R"]
    fig, ax = plt.subplots(figsize=(9, 7.5))
    rect = lambda x0, y0, x1, y1, fc, **k: ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, ec="k", lw=.6, **k))
    rect(-10, -10, 10, 10, "#b8bcc2")
    for sx in (-1, 1):
        rect(sx * 30 if sx > 0 else -50, 0, 50 if sx > 0 else -30, 20, "#b8bcc2")
    for i, c in enumerate(["#f6bd60", "#f4a261", "#e9965a"]):
        rect(-35.9, -10 - (i + 1) * T, 35.9, -10 - i * T, c)
    for i, c in enumerate(["#a9d6e5", "#8ecae6", "#76b8d6"]):
        rect(-29.8, prm["F_FACE_Y"] + i * T, 29.8, prm["F_FACE_Y"] + (i + 1) * T, c)
    rect(-50, 20, 50, 20 + T, "#219ebc")
    for sx in (-1, 1):
        xm, xf = sx * (20 + prm["M_PAWL_DX"]), sx * (20 + prm["F_PAWL_DX"])
        rect(xm - T / 2, prm["M_PIN_Y"] - 3, xm + T / 2, 2.0 + 1.5, "#e76f51")
        rect(xf - T / 2, 0.11 - 1.5, xf + T / 2, prm["F_PIN_Y"] + 3, "#126782")
        ax.add_patch(plt.Circle((sx * 20, prm["BALL_Y"]), R, fc="none", ec="k", lw=1.2))
        ax.plot([sx * 20], [prm["BALL_Y"]], "k+")
    def dim(x0, y0, x1, y1, t, off=(0, 0)):
        ax.annotate("", (x0, y0), (x1, y1), arrowprops=dict(arrowstyle="<->", lw=.7))
        ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], t, fontsize=8, ha="center", va="center",
                bbox=dict(fc="white", ec="none", pad=.5))
    dim(10, -6, 30, -6, "lane 20", (0, 0))
    dim(-10, 26, 10, 26, "M 2020", (0, 0))
    dim(36, -10, 36, prm["F_FACE_Y"], f"lane depth {prm['F_FACE_Y'] + 10:.2f}", (9, 0))
    dim(20, -10, 20 + prm["M_PAWL_DX"], -10, "6.5", (0, -1.6))
    dim(20 + prm["F_PAWL_DX"], 22.63 + 2, 20, 22.63 + 2, "6.5", (0, 1.6))
    ax.text(-20, prm["BALL_Y"], "ball 19.05\nleans on M's\nfront plates", fontsize=7, ha="center", va="center")
    ax.text(0, -10 - 1.5 * T, "M: face / pin / back plates (move with M)", fontsize=7, ha="center", va="center")
    ax.text(0, prm["F_FACE_Y"] + 1.5 * T, "F: face / pin / spacer liners", fontsize=7, ha="center", va="center")
    ax.text(0, 20 + T / 2, "F backing (on F's back faces)", fontsize=7, ha="center", va="center", color="w")
    ax.text(26.5, 5.5, "M pawl", fontsize=7, ha="center", color="#e76f51")
    ax.text(13.5, 19, "F pawl", fontsize=7, ha="center", color="#126782", rotation=90)
    ax.set_xlim(-55, 58)
    ax.set_ylim(-22, 30)
    ax.set_aspect("equal")
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y: front (-) .. back (+)")
    ax.set_title("Pawl lift, plan: pawls drawn as their footprints (resting)", fontsize=10)
    fig.tight_layout()
    out = OUT / "pawl_lift_plan.png"
    fig.savefig(out, dpi=110)
    return out


def _wrap(s, n):
    out, line = [], ""
    for w in s.split():
        if len(line) + len(w) + 1 > n:
            out.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    return out + [line]


if __name__ == "__main__":
    main()
