#!/usr/bin/env python3
"""Ring lift entry with a passive feeler (2026-12-18), checked on the real geometry of ring_test.py.

The cup is F ring 0. A feeler finger comes up from below the lift through the overlap of M ring 0's and F ring 0's
holes (no ring ever sweeps there) and touches the cup ball's underside. Cup full: the ball holds the finger down and
the gate on the ramp closed. Ball 0 lifted off: the finger rises LIFT_TRIP, the lever drops the gate's front finger
(one ball goes) and raises the rear finger (holds the rest). The new ball presses the finger down again: front finger
closes, rear opens, the next ball rolls up to the front finger.

The gate must not let a ball reach the lift while M ring 0 and ball 0 are still in its way. There is no M-driven
part, so the delay is the roll down the ramp from the gate. This script finds the gate positions that work for every
pendulum period and ramp angle in range: it rolls the ball (from rest, (5/7) g sin a) through the cycle as the
simulation has it (M following s = S/2 sin(2 pi t / T)) and measures its clearance to every ring and ball each
millisecond.

    python3 marbles/clock/entry_feeler.py   # -> clock/ENTRY_FEELER.md, views/entry_feeler.png
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ring_test as RT  # noqa: E402

G = 9.81
PERIODS = (1.84, 2.0, 2.22, 2.34)       # pendulum periods (s): the Arduino trims 1.84 .. 2.22, the rig ~2.34
ANGLES = (1.5, 2.5, 4.0)                # ramp angle (deg): design 2.5, the rest is build error
LIFT_TRIP = 2.0                         # ball 0 lifted this far before the finger has risen enough to trip
RAMP_END_Y = RT.RHO + RT.RW + 0.5       # the ramp stops this far behind the slot plane: outside every ring's sweep
CLEAR_MIN = 1.0                         # wanted clearance of the rolling ball to rings and balls
FINGER = (17.0, 0.0, 1.5)               # feeler rod: x from M's face, y, radius (inside both ring holes)


def cycle(steps=96):
    cache = HERE.parent / "parts" / "ring_test" / f"frames_{steps}.json"
    if cache.exists():
        d = json.loads(cache.read_text())
        if d.get("key") == [RT.W, RT.P, RT.S, RT.B]:
            return d["frames"], d["cf"]
    sim = RT.Sim()
    frames, amax, cf = sim.run(steps=steps, log=lambda *a: None)
    keep = [dict(s=f["s"], up=f["up"], rings=f["rings"], balls=f["balls"]) for f in frames]
    cache.write_text(json.dumps(dict(key=[RT.W, RT.P, RT.S, RT.B], frames=keep, cf=list(cf))))
    return keep, list(cf)


class Entry:
    def __init__(self):
        self.frames, cf = cycle()
        self.sim = RT.Sim()
        self.xm, self.xf = self.sim.xm, self.sim.xf
        self.cup = (cf[0], cf[1])                         # world x, z above F ring 0 (at z 0)
        up = [f for f in self.frames if f["up"]]
        self.s_open = next(f["s"] for f in up if any(b[0] == 0 and b[2] >= self.cup[1] + LIFT_TRIP for b in f["balls"]))
        self.pts = {}

    def frame(self, s, up):
        cand = [f for f in self.frames if f["up"] == up] or self.frames
        return min(cand, key=lambda f: abs(f["s"] - s))

    def ring_cloud(self, f):
        key = id(f)
        if key not in self.pts:
            pts = []
            for k, (z, a) in f["rings"].items():
                if int(k[1:]) <= 1 and k != "F0":           # F ring 0 carries the ball in (checked apart)                          # rings 0 and 1 of each side are the ones near the entry
                    pts.append(RT.ring_pts(k[0], self.sim.xface[k[0]], z, a, n=180))
            self.pts[key] = np.vstack(pts)
        return self.pts[key]

    def on_f0(self, x, y):
        """centre height of a ball at (x, y) resting on F ring 0 (level); -inf off it"""
        if not hasattr(self, "_f0"):
            self._f0 = RT.ring_pts("F", self.xf, 0.0, 0.0, n=720)
        p = self._f0
        d2 = (p[:, 0] - x) ** 2 + (p[:, 1] - y) ** 2
        r2 = (RT.R + RT.RW) ** 2
        m = d2 < r2
        return float(np.max(p[m, 2] + np.sqrt(r2 - d2[m]))) if m.any() else -1e9

    def roll(self, T, ang, y_gate, dt=0.002):
        """release at rest with the ball's centre at y_gate when the finger trips; returns (min clearance, what,
        t to reach the lift, t to the cup, s at the cup)"""
        A, w = RT.S / 2, 2 * math.pi / T
        t0 = math.asin(self.s_open / A) / w               # up-stroke, phase in (-pi/2, pi/2)
        a = 5 / 7 * G * math.sin(math.radians(ang)) * 1000  # mm/s^2
        x = self.cup[0]
        best, what, t_in, t_cup, s_cup = 1e9, "", None, None, None
        tau = 0.0
        y_seat = 3.0
        while True:
            y = y_gate - 0.5 * a * tau ** 2
            if y <= y_seat:
                t_cup = tau
                s_cup = A * math.sin(w * (t0 + tau))
                break
            # supported by the ramp (while over it) and by F ring 0's wire (resting on it, as level)
            z = self.on_f0(x, y)
            if y >= RAMP_END_Y:
                z = max(z, RT.RW + (y - RAMP_END_Y) * math.tan(math.radians(ang)) + RT.R)
            if t_in is None and y - RT.R <= RT.RHO + RT.RW:
                t_in = tau
            t = t0 + tau
            s = A * math.sin(w * t)
            up = math.cos(w * t) > 0
            fr = self.frame(s, up)
            c = np.array([x, y, z])
            d = float(np.min(np.linalg.norm(self.ring_cloud(fr) - c, axis=1))) - RT.RW - RT.R
            if d < best:
                best, what = d, f"ring (s {s:+.1f} {'up' if up else 'down'})"
            if fr["rings"]["F0"][1] > 0.5 and y - RT.R < RT.RHO + RT.RW:
                best, what = min(best, -9.0), f"F ring 0 folded {fr['rings']['F0'][1]:.0f} deg while the ball comes in"
            for bid, bx, bz in fr["balls"]:
                if bid >= RT.NK:
                    continue                               # the simulation's hand-placed ball: this one replaces it
                db = math.dist((x, 0, bz), (x, y, z)) if False else math.dist((bx, 0.0, bz), (x, y, z)) - 2 * RT.R
                if db < best:
                    best, what = db, f"ball {bid} (s {s:+.1f} {'up' if up else 'down'})"
            tau += dt
            if tau > 3.0:
                break
        return best, what, t_in, t_cup, s_cup


def main():
    e = Entry()
    print(f"cup: {e.cup[0] - e.xm:.2f} from M's face (x), {e.cup[1]:.2f} above F ring 0; the finger trips at s "
          f"{e.s_open:+.2f} on the up-stroke")
    gates = np.arange(25.0, 100.01, 5.0)
    table = {}
    for T in PERIODS:
        for ang in ANGLES:
            row = []
            for yg in gates:
                row.append(e.roll(T, ang, yg))
            table[(T, ang)] = row
            ok = [yg for yg, r in zip(gates, row) if r[0] >= CLEAR_MIN]
            print(f"T {T:.2f} s, ramp {ang:.1f} deg: gate OK at y = {ok[0] if ok else '-'} .. {ok[-1] if ok else '-'}")
    good = [yg for i, yg in enumerate(gates) if all(table[k][i][0] >= CLEAR_MIN for k in table)]
    print("gate positions good for every period and angle:", good)
    out = dict(cup=[e.cup[0] - e.xm, e.cup[1]], s_open=e.s_open, gates=list(gates), good=good,
               table={f"{k[0]}|{k[1]}": [[round(r[0], 2), r[1], r[2], r[3], r[4]] for r in v] for k, v in table.items()})
    (HERE.parent / "parts" / "ring_test" / "entry_scan.json").write_text(json.dumps(out))


if __name__ == "__main__":
    main()
