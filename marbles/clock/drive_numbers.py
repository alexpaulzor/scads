"""Numbers for the two-way chain drive with 1515-edge pawls (Alex 2026-12-31). Prints tables, draws views/drive_numbers.png.
Pawl B now rides an arm that turns on the wheel's own axle, so the 1515 meets every tooth at the same angle all stroke:
frame pin 40 below the axle -> rocker pivoted on F 60 below -> arm pin 160 below. A pawl's gain is d(arm)/d(swing).
    python3 marbles/clock/drive_numbers.py"""
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import chain_loop as CL
import magnet_chain as MC
from bucket_wheel import P, G, BALL_M, PIV, APEX, R68, rot, along, polyline, VIEWS
R, LINKS = 125.0, 192
E1, Q, E2 = 40.0, 60.0, 160.0


def arm(th):
    """arm B's angle on F for swing th (rad); moves opposite to the frame"""
    f = math.atan2(E1*math.sin(th), Q-E1*math.cos(th)); return f-math.asin(Q*math.sin(f)/E2)


def adv(am, N, cycles=9, n=1200):
    """ring advance per swing cycle (deg), quasi-static, load turning the ring back onto the pawls"""
    tp = 360/N; w = 0.0; kA = kB = None; W = []
    for t in np.linspace(0, cycles, cycles*n+1):
        th = -am*math.cos(2*math.pi*t); a = th; b = -math.degrees(arm(math.radians(th)))
        fa, fb = math.floor((w-a)/tp+1e-9), math.floor((w-b)/tp+1e-9)
        kA = fa if kA is None else max(kA, fa); kB = fb if kB is None else max(kB, fb)
        w = max(a+kA*tp, b+kB*tp); kA = max(kA, math.floor((w-a)/tp+1e-9)); kB = max(kB, math.floor((w-b)/tp+1e-9)); W.append(w)
    return (W[-1]-W[-1-4*n])/4


def rate(deg, spacing, T=2.0): return math.radians(deg)*R68/P/spacing*60/T


if __name__ == "__main__":
    for nb in (26, 34):
        lo, hi = 300, 1400
        f = lambda d: CL.loop([("t", (0, 0), R68, -1), ("b", (0, -d), CL.pr(nb), -1)])
        for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if f(m)[2] < LINKS*P else (lo, m)
        w = f(lo)[1]; print(f"{LINKS} links = {LINKS*P:.0f} mm, 68T (pitch dia {2*R68:.1f}) over {nb}T ({2*CL.pr(nb):.1f}): centres {lo:.1f} apart; wrap {w['t']:.0f} / {w['b']:.0f} deg")
    d = MC.depth(LINKS); print(f"two links more or less moves the 26T by {MC.depth(LINKS+2)-d:.1f}")
    print("arm B sweep:", ", ".join(f"+-{a}: {2*math.degrees(arm(math.radians(a))):.1f}" for a in (10, 15, 20, 25, 30)), "deg (pawl A sweeps twice the swing)")
    print("\nring advance per cycle, deg, by tooth count"); Ns = (72, 80, 100, 120); am = (2, 3, 4, 6, 8, 10, 12, 15, 18, 20, 22, 25, 28)
    print("  swing  "+"".join(f"{n:>7}T" for n in Ns)+"   80T: mm chain, links, cups/min with 16 cups / 12 cups")
    T = {}
    for a in am:
        T[a] = [adv(a, n) for n in Ns]; x = T[a][1]; mm = math.radians(x)*R68
        print(f"  +-{a:2d}   "+"".join(f"{v:8.1f}" for v in T[a])+f"      {mm:4.0f}  {mm/P:5.1f}   {rate(x, 12):4.0f} / {rate(x, 16):3.0f}")
    fine = [(a/4, rate(adv(a/4, 80, 7, 600), 12)) for a in range(24, 60)]
    ok = [a for a, r in fine if all(q >= 20 for b, q in fine if b >= a)]; print(f"16 cups: 20/min or more from +-{ok[0]:.2f} up")
    low = d+MC.RB+MC.PW/2
    for a in (18, 20, 25, 28): print(f"  +-{a}: cup speed at the bottom {2*math.pi/2*math.radians(a)*(d+MC.RB)/1000:.2f} m/s; bottom swings {low*math.sin(math.radians(a)):.0f} each side; rocker +-{math.degrees(math.atan2(E1*math.sin(math.radians(a)), Q-E1*math.cos(math.radians(a)))):.0f} deg")
    print("\ntooth: 1515 edge = 90 deg; valley 96 (ramp 22, face 28)")
    for n in Ns:
        p = 2*R*math.sin(math.pi/n); a = p*math.sin(math.radians(22))/math.sin(math.radians(96)); h = a*math.sin(math.radians(62))
        print(f"  {n}T: step {360/n:.2f} deg = {math.radians(360/n)*R68:.1f} mm of chain; pitch {p:.2f}, height {h:.2f}, face {a:.2f}")
    p = 2*R*math.sin(math.pi/80); h = p*math.sin(math.radians(22))/math.sin(math.radians(96))*math.sin(math.radians(62))
    nb = d/(12*P); x = adv(20, 80); clicks = 2*x/4.5
    print(f"load, 16 cups: {nb*BALL_M*G*R68/1000:.2f} Nm with 1 ball, {2*nb*BALL_M*G*R68/1000:.2f} with 2 -> {nb*BALL_M*G*R68/R:.1f} / {2*nb*BALL_M*G*R68/R:.1f} N on a pawl edge")
    print(f"clicks per cycle at +-20: {clicks:.0f}; each 1 N of pawl spring costs {clicks*h/1000:.3f} J per cycle; lifting takes {rate(x, 12)/30*BALL_M*G*(d+MC.RB+R68)/1000:.2f} J (1 ball per cup)")

    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon, Rectangle
    fig, (ax, b) = plt.subplots(1, 2, figsize=(17, 9), gridspec_kw=dict(width_ratios=[1.15, 1])); O = np.array([0, PIV]); d = MC.depth(LINKS)
    ax.add_patch(Rectangle((-610, APEX-40), 1220, 40, fc="#b9bec4")); ax.axhline(0, color="#555", lw=1)
    for a_, col, al in ((25, "#1f77b4", .16), (-25, "#1f77b4", .16), (10.5, "#2f855a", .35), (-10.5, "#2f855a", .35)):
        q = [O+rot(v, math.radians(a_)) for v in ((-10, 0), (10, 0), (10, -960), (-10, -960))]; ax.add_patch(Polygon(q, fc=col, alpha=al))
    ax.add_patch(Rectangle((-10, PIV-960), 20, 985, fc="#7f8b99")); ax.add_patch(Circle(O, R68, fc="#ecd3b0", ec="#8a5a2b", zorder=2)); ax.add_patch(Circle(O, R, fc="none", ec="#8a5a2b", ls="--", zorder=3)); ax.add_patch(Circle(O-[0, d], MC.RB, fc="#ecd3b0", ec="#8a5a2b", zorder=2))
    pl, _ = polyline(MC.sps(d)); ax.plot(pl[:, 0], pl[:, 1]+PIV, color="#222", lw=2.5, zorder=4)
    for k in range(16): q, t = along(pl, k*12*P); MC.cup(ax, q+O, t, q[0] < 0 and q[1] < 60)
    ax.annotate("", (300, PIV), (300, PIV-d), arrowprops=dict(arrowstyle="<->")); ax.text(310, PIV-d/2, f"{d:.0f}\ncentres", fontsize=12)
    ax.text(155, PIV+20, "68T, ring behind", fontsize=12); ax.text(75, PIV-d-55, "26T", fontsize=12); ax.text(-600, 500, "chain: 192 links\n2438 mm\n16 cups, one\nevery 12 links", fontsize=13)
    th = math.radians(25); ax.text(-1010*math.sin(th)-150, PIV-1010*math.cos(th)-25, "\u00b125\u00b0 max", color="#1f77b4", fontsize=13); th = math.radians(10.5); ax.text(-1010*math.sin(th)-130, PIV-1010*math.cos(th)-15, "\u00b110.5\u00b0 min", color="#2f855a", fontsize=13)
    ax.set_xlim(-620, 620); ax.set_ylim(-20, 1230); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Sizes and swing", fontsize=15, loc="left")
    xs = np.arange(2, 28.01, .25); ys = [rate(adv(x, 80, 7, 500), 12) for x in xs]; b.plot(xs, ys, color="#1f77b4", lw=2.5, drawstyle="steps-post"); b.axhline(20, color="#c0392b", ls="--"); b.text(2, 20.6, "clock needs 20", color="#c0392b", fontsize=12)
    b.axvspan(10.5, 25, color="#2f855a", alpha=.1); b.text(17.7, 3, "working range", ha="center", color="#2f855a", fontsize=13); b.set_xlabel("swing each side, degrees", fontsize=12); b.set_ylabel("cups per minute (16 cups, 2 s period)", fontsize=12); b.set_ylim(0, 50); b.set_xlim(2, 28); b.spines[["top", "right"]].set_visible(False); b.set_title("Cups per minute against swing, 80 teeth", fontsize=15, loc="left")
    fig.tight_layout(); fig.savefig(VIEWS/"drive_numbers.png", dpi=95)
