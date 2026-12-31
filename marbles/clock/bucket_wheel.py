"""SKETCH (not a part): basket-chain lift options, 2026-12-31. World frame, side view (the swing plane), z up from floor.
 A  bucket wheel: 68T free on the PENDULUM'S AXLE, frame-carried chain down to a 16T, a pawl on F turns it once per cycle.
 B  basket chain ON F: 16T each end, driven by the existing lift-link geometry (frame anchor E 200 beside the pivot).
    python3 marbles/clock/bucket_wheel.py [--gif]"""
import math, sys
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle
sys.path.insert(0, str(Path(__file__).parent))
import chain_loop as CL

P, G, BALL_M, PERIOD = 12.7, 9.81, 0.0284, 2.0
SPACE = 8                                               # pitches between baskets (even: outer links only)
SPREAD, LEG = 900.0, 1219.2
APEX = math.sqrt(LEG**2 - (SPREAD/2)**2); PIV = APEX - 70
R68, R16 = CL.pr(68), CL.pr(16)
VIEWS = Path(__file__).parent.parent / "views"


def loop_a(d):
    return CL.loop([("68", (0, 0), R68, -1), ("16", (0, -d), R16, -1)])


def solve_a(target=900.0):
    """bottom 16T depth that makes the loop a whole number of basket spacings, nearest target"""
    n = round(loop_a(target)[2] / P / SPACE) * SPACE; lo, hi = 300.0, 1100.0
    for _ in range(60):
        m = (lo+hi)/2
        lo, hi = (m, hi) if loop_a(m)[2] < n*P else (lo, m)
    return lo, n


def polyline(sp):
    spans, wraps, L = CL.loop(sp); pts = []
    for i, (nm, c, r, d) in enumerate(sp):
        pin = spans[i-1][1]; a0 = math.atan2(pin[1]-c[1], pin[0]-c[0]); w = math.radians(wraps[nm])*d
        pts += [np.array(c) + r*np.array([math.cos(a0+w*k/60), math.sin(a0+w*k/60)]) for k in range(61)]
    return np.array(pts + [pts[0]]), L


def along(pl, s):
    seg = np.linalg.norm(np.diff(pl, axis=0), axis=1); cum = np.r_[0, np.cumsum(seg)]; s %= cum[-1]
    i = min(np.searchsorted(cum, s, "right")-1, len(seg)-1); t = (pl[i+1]-pl[i])/max(seg[i], 1e-9)
    return pl[i] + t*(s-cum[i]), t


def rot(p, th): c, s = math.cos(th), math.sin(th); return np.array([p[0]*c-p[1]*s, p[0]*s+p[1]*c])


DA, NA = solve_a()
A_SP = [("68", (0, 0), R68, -1), ("16", (0, -DA), R16, -1)]
A_PL, A_L = polyline(A_SP)
CC = 72*P                                               # B: 160 pitches = 2 x 72 + 16
B_SP = [("t", (0, -60), R16, -1), ("b", (0, -60-CC), R16, -1)]
B_PL, B_L = polyline(B_SP)


def report():
    print(f"pivot {PIV:.0f} above the floor (spread {SPREAD:.0f})")
    print(f"A: 16T {DA:.1f} below the pivot; loop {NA} pitches = {NA*P:.0f} mm, {NA//SPACE} baskets; ball lift ~{DA+R16+R68:.0f} (chain bottom to chain top), chain top {PIV+R68:.0f} above the floor, {PIV+R68-APEX:.0f} above the bar top")
    print("   swing   teeth(raw)  1 pawl  balls/min@2s   |  B stroke  pitches  balls/min")
    for a in (11, 12, 14.5, 16, 17.8, 20, 23, 26.7):
        raw = 2*a/360*68; n = math.floor(raw); st = 400*math.sin(math.radians(a)); m = math.floor(st/P)
        print(f"   +-{a:4.1f}   {raw:5.2f}      {n:3d}     {n/SPACE*60/PERIOD:5.1f}        |  {st:5.0f}     {m:3d}     {m/SPACE*60/PERIOD:5.1f}")
    h = (DA+R16+R68)/1000; nb = h*1000/(SPACE*P); F = nb*BALL_M*G
    print(f"A load: {nb:.1f} balls on the up side = {F:.2f} N at r {R68:.0f} = {F*R68/1000:.2f} Nm on F; lift energy {BALL_M*G*h:.2f} J per ball")
    for m in (1, 2, 3, 5):
        E = m*G*0.95*(1-math.cos(math.radians(17.8))); W = 6/SPACE*BALL_M*G*h
        print(f"   bob {m} kg at 950: stores {E:.2f} J at +-17.8; 6 teeth of lift takes {W:.2f} J = {100*W/E:.0f} % per cycle, before friction")


def basket(ax, p, t, load, sgn=1):
    """cup on the outside of the chain; opening faces the direction of travel"""
    n = np.array([-t[1], t[0]]); o = np.array(p) + n*6
    q = [o+t*8, o-t*12, o-t*12+n*24, o+n*24+t*2]
    ax.plot(*np.array(q).T, color="#8a5a2b", lw=1.8, zorder=6)
    if load: ax.add_patch(Circle(o+n*12-t*1.5, 9.5, fc="#5b8db8", ec="#2c4a63", lw=.6, zorder=5))


def frame(ax):
    ax.add_patch(Rectangle((-610, APEX-40), 1220, 40, fc="#b9bec4", ec="none"))
    for s in (-1, 1): ax.add_patch(Rectangle((s*600-10, 0), 20, APEX-40, fc="#d9dcdf", ec="none"))
    ax.add_patch(Rectangle((-610, 0), 1220, 20, fc="#d9dcdf", ec="none")); ax.axhline(0, color="#555", lw=1)


def pend(ax, th, alpha=1.0):
    c = [np.array([0, PIV])+rot(q, th) for q in ((-10, 40), (10, 40), (10, -960), (-10, -960))]
    ax.add_patch(Polygon(c, fc="#7f8b99", ec="none", alpha=alpha, zorder=7 if alpha == 1 else 1))


def draw_a(ax, th, s, ghost=True):
    frame(ax); O = np.array([0, PIV])
    if ghost: pend(ax, -th, .18)
    ax.add_patch(Circle(O, R68, fc="#ecd3b0", ec="#8a5a2b", lw=1, zorder=3)); ax.add_patch(Circle((0, PIV-DA), R16, fc="#ecd3b0", ec="#8a5a2b", zorder=3))
    for k in range(6): q = rot((R68*.8, 0), -s/R68+k*math.pi/3); ax.plot([0, q[0]], [PIV, PIV+q[1]], color="#c79a63", lw=3, zorder=3)
    ax.plot(A_PL[:, 0], A_PL[:, 1]+PIV, color="#222", lw=2, zorder=4)
    for k in range(NA//SPACE):
        p, t = along(A_PL, s+k*SPACE*P)
        basket(ax, p+O, t, t[1] > 0 and p[1] > -DA-10)
    zb = PIV-DA-R16
    ax.plot([-190, -60, 70, 70], [zb+45, zb-32, zb-32, zb+10], color="#c8931a", lw=3, zorder=2)
    for k in range(5): ax.add_patch(Circle((-70-22*k, zb-8+13*k), 9.5, fc="#5b8db8", ec="#2c4a63", lw=.6, zorder=2))
    ax.plot([122, 210, 420], [PIV+R68-8, PIV+R68-32, PIV+R68-62], color="#c8931a", lw=3, zorder=2)
    pend(ax, th); q = O+rot((0, -R68*.86), th); ax.add_patch(Circle(q, 9, fc="#c0392b", ec="none", zorder=8)); ax.add_patch(Circle(O, 6, fc="k", zorder=9))


def draw_b(ax, th, s):
    frame(ax); O = np.array([0, PIV]); pend(ax, -th, .18); pend(ax, th)
    W = lambda p: O+rot(p, th)
    for nm, c, r, d in B_SP: ax.add_patch(Circle(W(c), r, fc="#ecd3b0", ec="#8a5a2b", zorder=8))
    pl = np.array([W(p) for p in B_PL]); ax.plot(pl[:, 0], pl[:, 1], color="#222", lw=2, zorder=8)
    for k in range(160//SPACE):
        p, t = along(B_PL, s+k*SPACE*P); basket(ax, W(p), rot(t, th), t[1] > 0)
    a = O+np.array([-200, 0]); q = W((-R16, -330)); ax.plot([a[0], q[0]], [a[1], q[1]], color="#c0392b", lw=2.5, zorder=9)
    for v in (a, q): ax.add_patch(Circle(v, 8, fc="#c0392b", ec="none", zorder=9))
    ax.add_patch(Circle(O, 6, fc="k", zorder=9))
    b = [W(v) for v in ((-110, -985), (-90, -1035), (60, -1035), (60, -1000))]; ax.plot(*np.array(b).T, color="#c8931a", lw=3, zorder=7)


def lab(ax, xy, to, s): ax.annotate(s, xy, to, fontsize=10, arrowprops=dict(arrowstyle="-", color="#555", lw=.8), zorder=12, bbox=dict(fc="white", ec="none", pad=1.5))


def sheet():
    fig, axs = plt.subplots(1, 2, figsize=(17, 10)); th = math.radians(17.8)
    draw_a(axs[0], th, 0); draw_b(axs[1], th, 0)
    axs[0].set_title("A   Bucket wheel on the pendulum's axle", fontsize=15, loc="left"); axs[1].set_title("B   Basket chain on the pendulum itself", fontsize=15, loc="left")
    lab(axs[0], (-95, PIV+95), (-560, PIV+165), "68T turns freely\non the pendulum's axle")
    q = np.array([0, PIV])+rot((0, -R68*.86), th); lab(axs[0], q, (220, PIV-190), "pawl on F pushes the wheel\non one half of each swing")
    lab(axs[0], (300, PIV+R68-47), (290, PIV+R68+25), "exit rail: fixed to the frame"); lab(axs[0], (-120, PIV-DA-5), (-560, 260), "hopper: fixed\nto the frame")
    lab(axs[1], (-108, PIV-158), (-560, PIV-260), "link from the frame\n(E 200) + pawl on the chain"); q = np.array([0, PIV])+rot((-80, -1010), th)
    lab(axs[1], q, (-200, 230), "hopper rides on F:\nhow it refills is unsolved")
    for a in axs: a.set_aspect("equal"); a.set_xlim(-630, 630); a.set_ylim(-20, 1310); a.axis("off")
    fig.tight_layout(); fig.savefig(VIEWS/"bucket_wheel_options.png", dpi=110); plt.close(fig)


def gif(n=40):
    from matplotlib.animation import FuncAnimation, PillowWriter
    fig, ax = plt.subplots(figsize=(7, 7.4)); am = math.radians(17.8); adv = 6*P; tot = 4       # 4 cycles x 6 = 24 pitches = 3 baskets: loops
    def f(i):
        ax.clear(); u = i/n; c = math.floor(u); x = u-c; th = am*math.cos(2*math.pi*x)          # +am -> -am = drive half (F turns CW)
        turn = max(0.0, (am-th)*R68-(2*am*R68-adv)) if x < .5 else adv
        draw_a(ax, th, c*adv+turn, ghost=False); ax.set_aspect("equal"); ax.set_xlim(-630, 630); ax.set_ylim(-20, 1310); ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1); FuncAnimation(fig, f, n*tot).save(VIEWS/"bucket_wheel.gif", PillowWriter(fps=20), dpi=70); plt.close(fig)


if __name__ == "__main__":
    report(); sheet()
    if "--gif" in sys.argv: gif()
