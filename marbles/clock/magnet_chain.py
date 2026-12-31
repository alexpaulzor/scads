"""SKETCH (not a part): magnet cups on a chain loop carried by F (Alex, 2026-12-31). Fabric bag below, pool at the bottom centre.
The top 68T sits ON the pendulum pivot. Frame pawl: the wheel can't turn CCW in the room. F pawl: it can't run back on F.
  bottom swings left->right : wheel stands still in the room, chain climbs on F (drive half)
  bottom swings right->left : wheel, chain and F turn together (return half); this is when cups pass the stripper
    python3 marbles/clock/magnet_chain.py [--gif]"""
import math, sys
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle
sys.path.insert(0, str(Path(__file__).parent))
import chain_loop as CL
import bucket_wheel as BW
from bucket_wheel import P, G, BALL_M, PIV, APEX, R68, rot, along, polyline, frame, lab, VIEWS

SP, NB, AM, T = 8, 26, 20.0, 2.0                    # pitches per cup, bottom teeth, swing (deg), period (s)
RB = CL.pr(NB); PL, PW = 80.0, 40.0                 # cup plate: along x across the chain, centred on it
STRIP = math.radians(62)                            # stripper angle on the wheel, from +x


def sps(d): return [("68", (0, 0), R68, -1), ("b", (0, -d), RB, -1)]


def depth(n):
    lo, hi = 250.0, 1400.0
    for _ in range(60):
        m = (lo+hi)/2; lo, hi = (m, hi) if CL.loop(sps(m))[2] < n*P else (lo, m)
    return lo


def report():
    print(f"pivot {PIV:.0f} above the floor")
    for cups, sp in ((20, 8), (22, 8), (24, 8), (20, 10)):
        d = depth(cups*sp); low = d+RB+PW/2; am = math.radians(AM)
        r = math.floor(2*AM/360*68)/sp*60/T
        print(f"  {cups} cups every {sp}: loop {cups*sp*P:.0f} mm, 26T {d:.0f} below the pivot; lowest plate edge {PIV-low:.0f} above the floor mid-swing, "
              f"{PIV-d*math.cos(am)-RB-PW/2:.0f} at the end; lift {(d*math.cos(am)+RB+R68*math.sin(STRIP)):.0f}; {r:.1f} cups/min at +-{AM:.0f}")
    print("  swing: teeth, cups/min every 8:", ", ".join(f"+-{a}: {math.floor(2*a/360*68)}, {math.floor(2*a/360*68)/8*60/T:.1f}" for a in (14.5, 16, 18.6, 20, 22, 24)))
    d = depth(192)
    for nm, r in (("68T", R68), ("26T", RB), ("16T", CL.pr(16))):
        phi = SP*P/r
        for L, W in ((80, 40), (60, 60), (100, 50)):
            lim = (r-W/2)*math.tan(min(phi, math.pi-1e-6)/2) if phi < math.pi else 999
            print(f"  plates {L} x {W} on the {nm}: inner corners meet at half-length {lim:.1f} -> {'clear' if lim > L/2+.5 else 'COLLIDE'}")
    v = 2*math.pi/T*math.radians(AM)*(d+RB); print(f"  cup speed at the bottom of the swing {v:.2f} m/s".replace(f"{v:.2f}", f"{v/1000:.2f}"))
    lo = PIV-(d+RB+PW/2); en = PIV-(d+RB)*math.cos(math.radians(AM))-PW/2*1.0
    print(f"  a pool at the swing END would need its surface ~{en+PW/2+18:.0f} above the floor, but the cups cut down to {lo:.0f} mid-swing: any lip holding it in gets hit, unless the balls heap")
    adv = 7*P; h = adv/2/RB; print(f"  every cup passes through the balls if they reach {RB*(1-math.cos(h)):.0f} above the lowest cup centre")
    n = d/(SP*P)
    for b in (1, 2): print(f"  {b} ball/cup: {n:.1f} loaded cups = {n*b*BALL_M*G:.1f} N at r {R68:.0f} = {n*b*BALL_M*G*R68/1000:.2f} Nm; {n*b*BALL_M*G*adv/1000:.2f} J per cycle before friction")


def cup(ax, p, t, load):
    n = np.array([-t[1], t[0]]); q = [p+t*a*PL/2+n*b*PW/2 for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    ax.add_patch(Polygon(q, fc="#e3c492", ec="#8a5a2b", lw=.8, zorder=10))
    if load:
        ax.add_patch(Circle(p, 9.5, fc="#5b8db8", ec="#2c4a63", lw=.6, zorder=11))


def fabric(zb): return [(-600, 300), (-470, 78), (-170, zb+12), (-110, zb), (110, zb), (170, zb+12), (470, 78), (600, 300)]


def fabric_gap(d, n):
    """smallest height of any cup-plate corner above the fabric over a whole swing, all chain phases"""
    zb = PIV-d-RB-PW/2-26; fx, fz = np.array(fabric(zb)).T; pl, L = polyline(sps(d)); g = 1e9
    for s in np.linspace(0, SP*P, 17):
        for k in range(n):
            p, t = along(pl, s+k*SP*P)
            if p[1] > -d+150: continue
            m = np.array([-t[1], t[0]])
            for a in (1, -1):
                for b in (1, -1):
                    for th in np.radians(np.linspace(-AM, AM, 41)):
                        w = rot(p+t*a*PL/2+m*b*PW/2, th); g = min(g, PIV+w[1]-np.interp(w[0], fx, fz))
    return g


def scene(ax, th, s, d, n, ghost=True):
    O = np.array([0, PIV]); frame(ax); pl, _ = polyline(sps(d)); W = lambda p: O+rot(p, th)
    zb = PIV-d-RB-PW/2-26                                  # bag floor: just under the lowest cup edge, mid-swing
    fab = fabric(zb)
    ax.plot(*np.array(fab).T, color="#b5566b", lw=3, zorder=2, solid_joinstyle="round")
    for row, m in enumerate((11, 12, 13)):
        for k in range(m): ax.add_patch(Circle(((k-(m-1)/2)*20, zb+11+row*17), 9.5, fc="#5b8db8", ec="#2c4a63", lw=.5, zorder=3))
    if ghost: BW.pend(ax, -th, .18)
    ax.add_patch(Circle(O, R68, fc="#ecd3b0", ec="#8a5a2b", zorder=8))
    ax.add_patch(Circle(W((0, -d)), RB, fc="#ecd3b0", ec="#8a5a2b", zorder=8)); BW.pend(ax, th)
    pw = np.array([W(p) for p in pl]); ax.plot(pw[:, 0], pw[:, 1], color="#222", lw=2, zorder=9)
    for k in range(n):
        p, t = along(pl, s+k*SP*P); w = W(p); wt = rot(t, th); ang = math.atan2(*(w-O)[::-1])
        top = abs(np.hypot(*(w-O))-R68) < 6
        load = (p[1] < -d+20 and p[0] < 10) or (p[0] < 0) or (top and w[1] > PIV and ang > STRIP)
        cup(ax, w, wt, load)
    e = np.array([math.cos(STRIP), math.sin(STRIP)])
    ax.plot(*np.array([O+e*(R68-14), O+e*(R68+22), (300, PIV+R68-25), (560, PIV+R68-55)]).T, color="#c8931a", lw=4, zorder=12)
    ax.add_patch(Circle(O, 6, fc="k", zorder=13)); ax.set_aspect("equal"); ax.set_xlim(-630, 630); ax.set_ylim(-20, 1310); ax.axis("off")


def section(ax):
    """one cup, cut across the chain: layers from F (left) to the viewer (right), mm"""
    y = 0; z = PW/2
    def bar(y0, w, h, c, z0=0): ax.add_patch(Rectangle((y0, z0-h/2), w, h, fc=c, ec="#333", lw=.8))
    bar(-24, 20, 20, "#7f8b99")
    bar(0, 1.5, 12, "#777"); bar(1.5, 1.5, 12, "#999"); bar(3, 8, 8, "#bbb"); bar(11, 1.5, 12, "#999"); bar(12.5, 1.5, 12, "#777")
    bar(16, 2.63, PW, "#e3c492"); bar(18.63, 2, 34, "#8d99a6"); bar(20.63, 3, 22, "#444")
    bar(23.63+.3, 2.63, PW, "#e3c492"); bar(26.56, 2.63, 14, "#e3c492", 13); bar(26.56, 2.63, 14, "#e3c492", -13)
    x = 26.56+2.63+math.sqrt(9.525**2-36); ax.add_patch(Circle((x, 0), 9.525, fc="#5b8db8", ec="#2c4a63"))
    ax.plot([-2, 19], [0, 0], color="#c0392b", lw=1.5)
    for xy, to, s in (((-14, 8), (-26, 27), "pendulum"), ((7, 5), (-8, 33), "chain, M3 in place\nof two pins"), ((19.6, -16), (-4, -29), "steel backing plate,\ntoward the chain"),
                      ((22, -9), (14, -35), "magnet"), ((28, 17), (27, 30), "ply cup, 12 hole\n(as on f77)"), ((x+7, -5), (39, -24), "ball faces\nthe viewer")):
        lab(ax, xy, to, s)
    ax.set_aspect("equal"); ax.set_xlim(-34, 66); ax.set_ylim(-42, 42); ax.axis("off"); ax.set_title("One cup, from the edge", fontsize=14, loc="left")


def sheet():
    d = depth(192); fig = plt.figure(figsize=(17, 9)); a = fig.add_axes((.0, .0, .56, .94)); b = fig.add_axes((.57, .2, .42, .62)); th = math.radians(AM)
    scene(a, th, 0, d, 24); a.set_title("Magnet cups riding the pendulum's chain", fontsize=15, loc="left"); section(b)
    lab(a, (-60, PIV+70), (-600, PIV+165), "68T on the pivot: frame pawl holds it\nwhile the pendulum swings right"); lab(a, (420, PIV+R68-40), (290, PIV+R68+30), "stripper + exit rail,\nfixed to the frame")
    lab(a, (60, 85), (-250, 330), "marbles pool\nat the bottom"); lab(a, (-520, 165), (-590, 520), "fabric catches\nevery dropped ball")
    fig.savefig(VIEWS/"magnet_chain.png", dpi=105); plt.close(fig)


def gif(n=40):
    from matplotlib.animation import FuncAnimation, PillowWriter
    d = depth(192); am = math.radians(AM); adv = 8*P; k = adv/(2*am*R68)      # drawn at 8 teeth/cycle so the loop closes (real pawl: 7)
    fig, ax = plt.subplots(figsize=(7, 7.4)); fig.subplots_adjust(0, 0, 1, 1)
    def f(i):
        ax.clear(); x = i/n; th = -am*math.cos(2*math.pi*x); s = (th+am)*R68*k if x < .5 else adv
        scene(ax, th, s, d, 24, ghost=False)
    FuncAnimation(fig, f, n).save(VIEWS/"magnet_chain.gif", PillowWriter(fps=20), dpi=75); plt.close(fig)


if __name__ == "__main__":
    report(); print(f"  smallest gap, cup plate to fabric: {fabric_gap(depth(192), 24):.0f} mm"); sheet()
    if "--gif" in sys.argv: gif()
