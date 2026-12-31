"""SKETCH + kinematics (not a part): chain drive that advances on BOTH halves of the swing (Alex 2026-12-31).
A ratchet ring is bolted behind the free-turning 68T on the pendulum's axle. In F's frame it may only turn CW (up-strand on the left).
  pawl A  on the FRAME, resting on top of the ring: the ring can't turn CCW in the room.  Drives while F swings bottom-to-right.
  pawl B  on a ROCKER pivoted on F (Q below the axle). A frame pin E below the axle sits in the rocker's top slot, so the
          rocker's foot moves opposite to the frame.                                      Drives while F swings bottom-to-left.
F frame: origin = axle, x right, z up. th > 0 = bottom to the right.
    python3 marbles/clock/double_ratchet.py [--gif]"""
import math, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).parent))
import chain_loop as CL
import magnet_chain as MC
from bucket_wheel import P, G, BALL_M, PIV, APEX, R68, rot, along, polyline, VIEWS

R, N = 125.0, 120                                    # ratchet ring tip radius, teeth (inside the chain's link plates, r 131)
Q, E, FOOT, BETA, LP = 60.0, 40.0, 100.0, 0.0, 60.0 # rocker pivot depth, frame pin depth, Q->pawl-B pivot, its lean (deg), pawl length
TP = 360/N


def phi(th):                                         # rocker angle on F, + = foot to the right
    px, pz = -E*math.sin(th), -E*math.cos(th); return math.atan2(-px, pz+Q)


def footpt(th):
    a = math.radians(BETA)+phi(th); return np.array([FOOT*math.sin(a), -Q-FOOT*math.cos(a)])


def ringB(th):
    """ring angle (deg, CW +) at which a tooth on B's tip sits: tip on the ring, LP from B's pivot, left of it"""
    b = footpt(th); d = np.hypot(*b); base = math.atan2(b[0], -b[1])     # from straight down, + right
    c = (d*d+R*R-LP*LP)/(2*d*R)
    if abs(c) > 1: return None
    return -math.degrees(base-math.acos(c))          # bottom moving left = CW = +


def tipB(th): a = math.radians(-ringB(th)); return R*np.array([math.sin(a), -math.cos(a)])


def cycle(am, n=2000, cycles=12):
    """quasi-static: the load turns the ring back until a pawl catches; each pawl drops into the next tooth it clears"""
    t = np.linspace(0, cycles, cycles*n+1); ths = -am*np.cos(2*np.pi*t); w = 0.0; k = {}; W = []; drv = []
    for th in ths:
        r = math.radians(th); pos = {"A": th, "B": ringB(r)}
        for p in pos: k[p] = max(k.get(p, -10**9), math.floor((w-pos[p])/TP+1e-9))
        h = {p: pos[p]+k[p]*TP for p in pos}; d = max(h, key=h.get); w = h[d]
        for p in pos: k[p] = max(k[p], math.floor((w-pos[p])/TP+1e-9))
        W.append(w); drv.append(d)
    return ths, np.array(W), drv, n


def bend_gap(sp, r, L=80.0, W=40.0):
    """smallest gap between neighbouring 80 x 40 plates while the chain runs round a radius r by 180 deg, either way round"""
    from shapely.geometry import box
    from shapely.affinity import rotate, translate
    def at(s):
        if s < 0: return (s, r, 0.0)
        if s > math.pi*r: return (-(s-math.pi*r), -r, 180.0)
        a = s/r; return (r*math.sin(a), r*math.cos(a), math.degrees(a))
    g = 1e9
    for s in np.linspace(-sp*P, math.pi*r, 60):
        a, b = [translate(rotate(box(-L/2, -W/2, L/2, W/2), -q[2], origin=(0, 0)), q[0], q[1]) for q in (at(s), at(s+sp*P))]
        g = min(g, a.distance(b))
    return g


def report():
    print(f"ring r {R:.0f}, {N} teeth ({TP:.0f} deg, {2*math.pi*R/N:.1f} mm); rocker pivot {Q:.0f} below the axle, frame pin {E:.0f} below, foot {FOOT:.0f}")
    for a in (10, 15, 20, 25, 28):
        r = math.radians(a); lo, hi = ringB(r), ringB(-r)
        print(f"  +-{a}: pawl A sweeps {2*a:.0f} deg of ring, pawl B {hi-lo:.1f}; rocker +-{math.degrees(phi(r)):.1f}")
    print("  swing    A only          both pawls (deg, mm of chain, links)       cups/min every 8 / 12 / 16 links (2 s)")
    for a in (8, 10, 12, 15, 18, 20, 22, 25):
        ths, W, d, n = cycle(a); adv = (W[-1]-W[-1-5*n])/5; mm = math.radians(adv)*R68; back = max(np.maximum.accumulate(W[n:])-W[n:])
        one = math.floor(2*a/TP)*TP
        print(f"  +-{a:2d}   {one:4.0f} deg   {adv:5.1f} deg {mm:5.0f} mm {mm/P:5.1f} links; slips back at most {back:.1f} deg   " + " / ".join(f"{mm/P/s*30:4.0f}" for s in (8, 12, 16)))
    for r_, nm in ((CL.pr(15), "15T"), (CL.pr(26), "26T"), (R68, "68T")):
        print(f"  80 x 40 plates round a {nm}, 180 deg, either way: gap " + ", ".join(f"{s} links {bend_gap(s, r_):.0f}" for s in (8, 10, 12, 16)))
    d = MC.depth(192)
    for s in (8, 12, 16):
        nb = d/(s*P); f = nb*BALL_M*G; m = f*R68/1000
        r = [abs((ringB(x+1e-4)-ringB(x-1e-4))/math.degrees(2e-4)) for x in np.radians(np.linspace(-20, 20, 41))]
        lev = max((FOOT/(math.hypot(E*math.sin(x), Q-E*math.cos(x)))) for x in np.radians(np.linspace(-20, 20, 41)))
        print(f"  {192//s} cups every {s}: {f:.1f} N of balls, {m:.2f} Nm (x2 with 2 balls); pawl force {m/R*1000:.1f} N, frame pin up to {m/R*1000*lev:.0f} N; B's gain {min(r):.2f}..{max(r):.2f}")


def ring_xy(w):
    pts = []
    for i in range(N):
        a = math.radians(i*TP-w)                      # CCW position; steep face takes the pawl: teeth lean so CW is free
        for r_, da in ((R, 0.0), (R-3.5, 0.05*TP)): b = a+math.radians(da); pts.append((r_*math.sin(b), -r_*math.cos(b)))
    return np.array(pts)


def scene(ax, th, w, close=False, who=None, cups=16):
    from matplotlib.patches import Circle, Polygon, Rectangle
    O = np.array([0, PIV]); r = math.radians(th); f = lambda p: O+rot(p, r)
    fr, fc, ac, bc = "#b9bec4", "#7f8b99", "#c0392b", "#1f77b4"
    ax.add_patch(Rectangle((-640, APEX-40), 1280, 40, fc=fr, zorder=1))
    if not close:
        for s in (-1, 1): ax.add_patch(Rectangle((s*600-10, 0), 20, APEX-40, fc="#d9dcdf"))
        ax.add_patch(Rectangle((-610, 0), 1220, 20, fc="#d9dcdf"))
    d = MC.depth(192); pl, _ = polyline(MC.sps(d)); wp = np.array([f(p) for p in pl]); ax.plot(wp[:, 0], wp[:, 1], color="#222", lw=3 if close else 2, alpha=.35 if close else 1, zorder=3)
    ax.add_patch(Circle(O, R68, fc="#ecd3b0", ec="#8a5a2b", alpha=.5, zorder=2)); ax.add_patch(Circle(f((0, -d)), MC.RB, fc="#ecd3b0", ec="#8a5a2b", zorder=2))
    ax.add_patch(Polygon([f(p) for p in ((-10, 25), (10, 25), (10, -960), (-10, -960))], fc=fc, alpha=.55, zorder=4))
    ax.add_patch(Polygon([f(p) for p in ring_xy(w)], fc="#d9b27c", ec="#6b4520", lw=.7, zorder=5, alpha=.85))
    for k in range(5): q = f(rot((95, 0), math.radians(-w+72*k))); ax.add_patch(Circle(q, 7, fc="#f7ead6", ec="#6b4520", lw=.6, zorder=6))
    if not close:
        s = math.radians(w)*R68
        for k in range(cups):
            p, t = along(pl, s+k*192*P/cups); MC.cup(ax, f(p), rot(t, r), p[0] < 0 and p[1] < 0 or (abs(np.hypot(*p)-R68) < 6 and p[1] > 0 and (f(p)-O)[0] < 50))
    # frame plate: bar -> axle -> pin; pawl A at the top
    ax.add_patch(Polygon([O+np.array(q) for q in ((-20, 70), (20, 70), (20, -E-10), (-20, -E-10))], fc=fr, ec="#555", zorder=7))
    a = 40.0; pa = O+np.array([-R*math.sin(math.radians(a)), R*math.cos(math.radians(a))])
    # world: ring tooth faces sit at (w - th) CW; show A's tip on the face it holds
    off = (w-th) % TP; ta = math.radians(a-min(off, TP)); tip = O+(R-2)*np.array([-math.sin(ta), math.cos(ta)]); piv = O+np.array([-R*math.sin(math.radians(a+17)), R*math.cos(math.radians(a+17))+8])
    piv = O+(R+12)*np.array([-math.sin(math.radians(a+18)), math.cos(math.radians(a+18))])
    for u, v, c, on in ((piv, tip, ac, who == "A"),): ax.plot([u[0], v[0]], [u[1], v[1]], color=c, lw=(9 if on else 5) if close else 4, solid_capstyle="round", zorder=9); ax.add_patch(Circle(u, 5, fc="k", zorder=10))
    ax.plot([piv[0], piv[0]], [piv[1], APEX-20], color="#555", lw=6 if close else 3, zorder=1.5)
    # rocker + pawl B
    q0 = np.array([0, -Q]); ft = footpt(r); tb = tipB(r); up = q0+np.array([-math.sin(phi(r)), math.cos(phi(r))])*32
    for u, v in ((up, q0), (q0, ft)): U, V = f(u), f(v); ax.plot([U[0], V[0]], [U[1], V[1]], color="#e0a030", lw=12 if close else 5, solid_capstyle="round", zorder=8)
    U, V = f(ft), f(tb*(R-2)/R); ax.plot([U[0], V[0]], [U[1], V[1]], color=bc, lw=(9 if who == "B" else 5) if close else 4, solid_capstyle="round", zorder=9)
    for c, z in ((f(q0), 5), (f(ft), 5), (O, 5)): ax.add_patch(Circle(c, z, fc="k", zorder=10))
    ax.add_patch(Circle(O+np.array([0, -E]), 5, fc="#fff", ec="k", lw=1.5, zorder=11))
    ax.set_aspect("equal"); ax.axis("off")
    if close: ax.set_xlim(-190, 190); ax.set_ylim(PIV-205, PIV+165)
    else: ax.set_xlim(-640, 640); ax.set_ylim(-20, 1290)


def frames(am=20.0, n=40):
    ths, W, d, m = cycle(am); i0 = 8*m; idx = [i0+int(k*m/n) for k in range(n)]; return [(ths[i], W[i]-W[i0], d[i]) for i in idx], W[i0+m]-W[i0]


def sheet():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from bucket_wheel import lab
    fr, _ = frames(); fig, axs = plt.subplots(1, 2, figsize=(17, 8.6))
    for a, i, t in ((axs[0], 10, "Swinging right: the frame pawl holds the wheel, the chain climbs"), (axs[1], 30, "Swinging left: the rocker pawl pushes the wheel, the chain climbs again")):
        scene(a, *fr[i][:2], close=True, who=fr[i][2]); a.set_title(t, fontsize=14, loc="left")
    a = axs[0]; O = np.array([0, PIV]); th = math.radians(fr[10][0])
    lab(a, O+np.array([-105, 85]), (-188, PIV+150), "A: pawl on the frame,\\ndrops by its own weight".replace("\\n", "\n")); lab(a, O+np.array([12, 40]), (95, PIV+140), "frame plate (grey):\naxle + pin, never moves")
    lab(a, O+rot((0, -85), th), (75, PIV-196), "rocker, pivots on\nthe pendulum"); lab(a, O+np.array([4, -E]), (110, PIV-60), "frame pin in\nthe rocker's slot"); lab(a, O+rot(tipB(th)+np.array([18, -5]), th), (-185, PIV-190), "B: pawl on\nthe rocker")
    lab(a, O+np.array([100, 65]), (130, PIV+75), "ratchet ring, bolted\nto the 68T")
    fig.tight_layout(); fig.savefig(VIEWS/"double_ratchet.png", dpi=100); plt.close(fig)


def gif():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation, PillowWriter
    fr, adv = frames(); fig, axs = plt.subplots(1, 2, figsize=(13, 6.6)); fig.subplots_adjust(0, 0, 1, 1, wspace=0)
    c = 2
    def g(i):
        k, j = divmod(i, len(fr)); th, w, d = fr[j]
        for a, z in zip(axs, (False, True)): a.clear(); scene(a, th, w+k*adv, close=z, who=d)
    FuncAnimation(fig, g, len(fr)*c).save(VIEWS/"double_ratchet.gif", PillowWriter(fps=20), dpi=62); plt.close(fig)


if __name__ == "__main__":
    report(); sheet()
    if "--gif" in sys.argv: gif()
