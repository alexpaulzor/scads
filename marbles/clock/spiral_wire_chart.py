#!/usr/bin/env python3
"""WIRE SPIRAL (one continuous wire, like the ply3 sheet spiral: every lap is the SUPPORT under the ball on the lap
inside it and the GUARD outside the ball on the lap... it carries) + options sizing for 200 / 300 / 400 funnels.
No G-code: geometry, drawings, quantities. Labour figures are rough ESTIMATES from the per-step assumptions below.

Ball 19.05 on 2.05 wire: a wire touching the ball has its centre RHO = 10.55 from the ball centre. The ball rests on
lap k (SUPPORT_A deg inside its bottom) and leans out on lap k-1, the next lap out and one step higher (GUARD_B deg
above its outer equator). That fixes the step between laps: ACROSS (in plan) and DOWN (per lap).
    python3 marbles/clock/spiral_wire_chart.py      # numbers + views/spiral_wire_sketch.png + views/spiral_options.png
"""
import math
from pathlib import Path

BALL, WIRE = 19.05, 2.05
RHO = BALL / 2 + WIRE / 2
R_IN = 45.0                      # innermost lap (the exit drop)
K_SUP = 6                        # stair-zigzag supports round the spiral
VIEWS = Path(__file__).resolve().parent.parent / "views"
G_PER_M = math.pi * (WIRE / 2) ** 2 * 7.85
PROFILES = {"as described (45-ish)": (15, 10), "shallow (guard at equator)": (25, 0)}

# rough labour assumptions (minutes) -- ESTIMATES, edit to taste
MIN_PER_JOINT = 3.0              # tack-solder one support tread to one lap (incl. positioning)
MIN_PER_LAP_BEND = 4.0           # bend one lap of the spiral wire round the flat template
MIN_PER_ZIGZAG = 10.0            # bend one stair support on the zigzag jig
MIN_LASER_JIGS = 30.0            # cut the spiral template + zigzag jig (ply3)
MIN_PER_RIVET = 3.0
MIN_CONE_CUT_ROLL = 60.0         # mark from a ply template, snip, deburr, roll, clamp the seam
MIN_RIM_SUPPORT = 45.0           # ply rim ring + legs for a funnel / spiral


def step(a_deg, b_deg):
    a, b = math.radians(a_deg), math.radians(b_deg)
    across = RHO * (math.cos(b) + math.sin(a))
    down = RHO * (math.sin(b) + math.cos(a))
    return across, down


def wire_spiral(d, a_deg, b_deg):
    across, down = step(a_deg, b_deg)
    r_out = d / 2
    n = int((r_out - R_IN) / across) + 1                     # laps (the outermost one is only a guard)
    radii = [r_out - k * across for k in range(n)]
    spiral = sum(2 * math.pi * r for r in radii)
    sup = K_SUP * ((n - 1) * (across + down) + 40)           # stair treads + risers + a foot
    joints = K_SUP * n
    drop = (n - 1) * down
    mins = MIN_LASER_JIGS + n * MIN_PER_LAP_BEND + K_SUP * MIN_PER_ZIGZAG + joints * MIN_PER_JOINT + MIN_RIM_SUPPORT
    grade_out = down / (2 * math.pi * radii[1]) * 100 if n > 1 else 0
    grade_in = down / (2 * math.pi * radii[-1]) * 100
    return dict(n=n, across=across, down=down, drop=drop, wire_m=(spiral + sup) * 1.1 / 1000, joints=joints,
                hours=mins / 60, grade_out=grade_out, grade_in=grade_in, template=d + 10)


def cone(d, deg):
    """flat sheet cone (funnel): sheet annulus, a wedge cut out, seam riveted"""
    r_out = d / 2
    slant = r_out / math.cos(math.radians(deg))
    wedge = 360 * (1 - math.cos(math.radians(deg)))
    drop = (r_out - R_IN / 2) * math.tan(math.radians(deg))
    rivets = max(3, int((slant - R_IN / 2) / 40) + 1)
    mins = MIN_CONE_CUT_ROLL + rivets * MIN_PER_RIVET + MIN_RIM_SUPPORT
    return dict(sheet=2 * slant, wedge=wedge, drop=drop, rivets=rivets, hours=mins / 60)


def sketch():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(18, 11))
    # 1, 2: cross-sections
    for i, (name, (a, b)) in enumerate(PROFILES.items()):
        across, down = step(a, b)
        ax = fig.add_axes([0.03 + 0.25 * i, 0.52, 0.23, 0.42])
        for k in range(5):
            x, y = -k * across, -k * down
            ax.add_patch(plt.Circle((x, y), WIRE / 2, fc="k"))
            ax.annotate(f"lap {k}", (x, y), (x + 3, y - 4), fontsize=7)
        for k in (1, 3):                                         # balls on laps 1 and 3
            sx, sy = -k * across, -k * down
            cx, cy = sx + RHO * math.sin(math.radians(a)), sy + RHO * math.cos(math.radians(a))
            ax.add_patch(plt.Circle((cx, cy), BALL / 2, fc="steelblue", alpha=.5))
            ax.plot([cx, sx], [cy, sy], "r-", lw=.8); ax.plot([cx, sx + across], [cy, sy + down], "g-", lw=.8)
        ax.annotate("red: SUPPORT (this lap, just inside the bottom)\ngreen: GUARD (next lap out, one step up)",
                    (-4 * across, 14), fontsize=8)
        ax.annotate("", (0, 0), (-across, -down), arrowprops=dict(arrowstyle="<->"))
        ax.text(-across / 2 + 1, -down / 2 - 3, f"{across:.2f} across\n{down:.2f} down", fontsize=8)
        ax.set_aspect("equal"); ax.set_xlim(-4 * across - 15, 18); ax.set_ylim(-4 * down - 15, 25)
        ax.set_title(f"{name}: support {a} deg in, guard {b} deg up\ncone {math.degrees(math.atan2(down, across)):.1f} deg; "
                     f"{down:.2f} drop per lap", fontsize=9)
        ax.set_xlabel("radius (mm, centre to the left)"); ax.grid(alpha=.3)
    # 3: plan view of a 300 spiral (shallow)
    across, down = step(*PROFILES["shallow (guard at equator)"])
    ax = fig.add_axes([0.52, 0.52, 0.22, 0.42])
    r0 = 150.0
    ts = [t / 100 for t in range(int((r0 - R_IN) / across * 2 * math.pi * 100))]
    ax.plot([(r0 - across * t / (2 * math.pi)) * math.cos(-t) for t in ts], [(r0 - across * t / (2 * math.pi)) * math.sin(-t) for t in ts], "k-", lw=1)
    for j in range(K_SUP):
        u = math.radians(j * 360 / K_SUP + 15)
        ax.plot([R_IN * math.cos(u), r0 * math.cos(u)], [R_IN * math.sin(u), r0 * math.sin(u)], color="peru", lw=3, alpha=.7)
    ax.add_patch(plt.Circle((0, 0), R_IN - across / 2, fc="none", ec="steelblue", ls="--"))
    ax.set_aspect("equal"); ax.set_title(f"plan, 300 across: one wire, laps {across:.2f} apart,\n{K_SUP} stair-zigzag supports (brown)", fontsize=9)
    # 4: the stair support + jig
    ax = fig.add_axes([0.77, 0.52, 0.21, 0.42])
    n = int((150 - R_IN) / across) + 1
    xs, ys = [0], [0]
    for k in range(n - 1):
        xs += [xs[-1] - across, xs[-1] - across]; ys += [ys[-1], ys[-1] - down]
    ax.plot([x + 150 for x in xs], ys, color="peru", lw=3, label="support wire (stair)")
    for k in range(n):
        ax.add_patch(plt.Circle((150 - k * across, -k * down + WIRE), WIRE / 2, fc="k"))
    ax.fill([x + 150 for x in xs] + [150 - (n - 1) * across - 20, 170], [y - 6 for y in ys] + [-(n - 1) * down - 26, -26],
            fc="burlywood", alpha=.35, label="ply3 zigzag bending jig\n(same step every level)")
    ax.set_aspect("equal"); ax.legend(fontsize=7, loc="lower left")
    ax.set_title(f"side: one stair support, {n} treads\n(the spiral wire sits on each tread corner)", fontsize=9)
    # bottom: what the laps share
    ax = fig.add_axes([0.03, 0.05, 0.94, 0.4]); ax.axis("off")
    rows = []
    for name, (a, b) in PROFILES.items():
        for d in (200, 300, 400):
            w = wire_spiral(d, a, b)
            rows.append([name, d, w["n"], f"{w['across']:.2f}", f"{w['down']:.2f}", f"{w['drop']:.0f}",
                         f"{w['grade_out']:.1f} / {w['grade_in']:.1f}", f"{w['wire_m']:.1f}", w["joints"], f"{w['hours']:.1f}"])
    t = ax.table(cellText=rows, colLabels=["profile", "dia", "laps", "across", "down/lap", "total drop", "grade % out/in",
                                           "wire m", "solder joints", "labour h (est.)"], loc="center", cellLoc="center")
    t.auto_set_font_size(False); t.set_fontsize(11); t.scale(1, 1.9)
    ax.set_title(f"one-wire spiral sizes (exit r {R_IN:g}, {K_SUP} supports, +10% wire); labour = ESTIMATE: {MIN_PER_JOINT:g} min/joint, "
                 f"{MIN_PER_LAP_BEND:g} min/lap bend, {MIN_PER_ZIGZAG:g} min/zigzag, jigs + rim", fontsize=9)
    plt.savefig(VIEWS / "spiral_wire_sketch.png", dpi=75)


def options():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    a, b = PROFILES["shallow (guard at equator)"]
    rows = []
    for d in (200, 300, 400):
        w = wire_spiral(d, a, b)
        rows.append([f"WIRE SPIRAL, {d}", f"{w['drop']:.0f}", f"{w['wire_m']:.1f} m wire", f"jigs: spiral template {w['template']:.0f} sq"
                     + (" (2 halves: > 300 bed)" if w["template"] > 300 else "") + " + zigzag",
                     f"{w['n']} lap bends, {K_SUP} zigzags, {w['joints']} joints", f"{w['hours']:.1f}"])
    for deg in (10, 15):
        for d in (200, 300, 400):
            c = cone(d, deg)
            rows.append([f"SHEET CONE {deg} deg, {d}", f"{c['drop']:.0f}", f"sheet {c['sheet']:.0f} sq, cut a {c['wedge']:.1f} deg wedge",
                         "ply3 marking template + rim ring", f"snip + roll + {c['rivets']} rivets", f"{c['hours']:.1f}"])
    fig, ax = plt.subplots(figsize=(15, 6)); ax.axis("off")
    t = ax.table(cellText=rows, colLabels=["option, diameter", "drop mm", "material", "laser / jigs", "hand work", "labour h (est.)"],
                 loc="center", cellLoc="center")
    t.auto_set_font_size(False); t.set_fontsize(11); t.auto_set_column_width(list(range(6))); t.scale(1, 2.0)
    ax.set_title("Funnel / spiral options (no 3D printing). Labour = rough ESTIMATE from the per-step minutes in spiral_wire_chart.py.\n"
                 "Wire spiral: shallow profile (32.5 deg cone). Sheet cone: straight cone from a flat annulus (aluminium flashing or "
                 "thin galvanised), seam riveted; ball orbits freely (timing varies with entry speed).", fontsize=9)
    plt.savefig(VIEWS / "spiral_options.png", dpi=75, bbox_inches="tight")


if __name__ == "__main__":
    print(f"RHO {RHO:.3f}; 2.05 steel {G_PER_M:.1f} g/m")
    for name, (a, b) in PROFILES.items():
        for d in (200, 300, 400):
            w = wire_spiral(d, a, b)
            print(f"{name:28} {d}: {w['n']} laps, {w['across']:.2f} across / {w['down']:.2f} down, drop {w['drop']:.0f}, "
                  f"grade {w['grade_out']:.1f}% out .. {w['grade_in']:.1f}% in, wire {w['wire_m']:.1f} m, {w['joints']} joints, ~{w['hours']:.1f} h")
    for deg in (10, 15):
        for d in (200, 300, 400):
            c = cone(d, deg)
            print(f"cone {deg} deg {d}: sheet {c['sheet']:.0f}, wedge {c['wedge']:.1f} deg, drop {c['drop']:.0f}, {c['rivets']} rivets, ~{c['hours']:.1f} h")
    sketch(); options(); print("spiral_wire_sketch.png spiral_options.png")
