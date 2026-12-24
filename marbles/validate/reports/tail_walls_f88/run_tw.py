import os, sys, json, time
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import tw_asm
import ring_lift as RL
import dyn
import mujoco

t0 = time.time()
a = RL.build_dynamic()
spec = RL.dynamic(a)
secs = float(os.environ.get("SECS", spec["seconds"]))
# wrap the control to log contacts touching covers / plies, and ring angles
log = {"cov": {}, "ring_out": {}, "ringpos": []}
mk = spec["make_control"]


def make_control(m, info):
    c0 = mk(m, info)
    gname = [m.geom(i).name.rsplit("_", 1)[0] for i in range(m.ngeom)]
    rings = [n for n in a.parts if n.startswith("rF") or n.startswith("rM")]
    rb = {n: m.body(info["names"][info["gid"][n]]).id for n in rings}
    st = {"k": 0}

    def control(m, d):
        c0(m, d)
        st["k"] += 1
        if st["k"] % 20:
            return
        for c in range(d.ncon):
            con = d.contact[c]
            a_, b_ = gname[con.geom1], gname[con.geom2]
            for x, y in ((a_, b_), (b_, a_)):
                if ("_cov" in x) and (y.startswith("ball") or y.startswith("r")):
                    key = f"{y.rstrip('0123456789_')}|{x}"
                    rec = log["cov"].setdefault(key, [0, 0.0, None])
                    rec[0] += 1
                    dep = -con.dist * 1000
                    if dep > rec[1]:
                        rec[1] = dep; rec[2] = [round(d.time, 3), *np.round(con.pos * 1000, 1).tolist(), y, x]
        if os.environ.get("MODE") == "free" and st["k"] % 2000 == 0:
            snap = {}
            for n, b in rb.items():
                R = d.xmat[b].reshape(3, 3)
                snap[n] = (np.round(d.xpos[b] * 1000, 2).tolist(), np.round(R[:, 1], 3).tolist())
            log["ringpos"].append((round(d.time, 3), snap))
    return control


res = dyn.run(a, secs, make_control=make_control, actuators=spec["actuators"], timestep=spec["timestep"])
md, notes = spec["analyse"](res, a)
out = os.environ.get("OUT", "/tmp/claude-0/s/066910305780/scratchpad/fixcheck/out")
os.makedirs(out, exist_ok=True)
tag = os.environ.get("NOCOV","") + f"{os.environ.get('MODE','hinge')}_S{os.environ.get('STROKE_SIM','64')}_sg{os.environ.get('TILT_SIGN','1')}{os.environ.get('TILT_AXIS','')}"
open(f"{out}/{tag}.md", "w").write(md + "\n\nnotes " + str(notes) + "\n\ncollisions:\n" + "\n".join(str(c) for c in res["collisions"][:40]))
json.dump({k: v for k, v in log.items()}, open(f"{out}/{tag}_log.json", "w"))
print(tag, "done", time.time() - t0, notes)
print(md[-3000:])
