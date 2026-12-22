"""Dynamic check: an Assembly -> MuJoCo, gravity on, nothing kinematic.

  - parts joined by fixed joints / bolts become one rigid body; the ground's group is the world
  - hinge / slide joints form a tree from the ground; joints that close a loop become near-hard equality constraints
    (solimp 0.9999: MuJoCo's default softness lets the open-chain motion leak through a loop)
  - parts that only REST on something, and every ball, get a free joint: they stay only if contact holds them
  - cut parts collide as their real outline split into convex pieces (MuJoCo collides any mesh as its convex hull, so a
    whole plate with holes would be wrong); bought parts as primitives; wires as capsule chains
  - contact is excluded only between bodies joined directly and pairs the assembly declares (tabs, press fits)

run(asm, seconds, control) -> dict: collisions along the motion, ball outcomes, drift of resting parts, frames.
"""
from __future__ import annotations


import os
import mujoco
import numpy as np

from asm import convex_pieces

MM = 1e-3


def _quat(Rm):
    q = np.zeros(4); mujoco.mju_mat2Quat(q, np.asarray(Rm, float).ravel()); return q


def _geoms(p, assets, org=(0.0, 0.0, 0.0)):
    """MJCF geom strings for part p, in world coordinates (metres) less the body origin `org` (mm)"""
    org = np.asarray(org, float)
    out = []
    dens = p.density * 1e9
    rgba = "0.6 0.6 0.6 1"
    if p.poly is not None:                      # cut parts and profile beams: exact convex pieces, extruded
        for i, piece in enumerate(convex_pieces(p.poly)):
            xy = np.asarray(piece.exterior.coords)[:-1]
            v = np.vstack([np.c_[xy, np.zeros(len(xy))], np.c_[xy, np.full(len(xy), p.thick)]])
            v = (p.pose[:3, :3] @ v.T).T + p.pose[:3, 3] - org
            nm = f"{p.name}_c{i}"
            assets.append(f'<mesh name="{nm}" vertex="{" ".join(f"{c * MM:.6g}" for c in v.ravel())}"/>')
            out.append(f'<geom name="{nm}" type="mesh" mesh="{nm}" density="{dens:.6g}" rgba="{rgba}"/>')
        return out
    for i, (typ, size, loc) in enumerate(p.prims):
        nm = f"{p.name}_p{i}"
        if typ in ("capsule", "capsule_world"):
            a_, b_ = np.asarray(loc[0]) - org, np.asarray(loc[1]) - org
            out.append(f'<geom name="{nm}" type="capsule" size="{size[0] * MM:.6g}" fromto="{" ".join(f"{c * MM:.6g}" for c in (*a_, *b_))}" '
                       f'density="{dens:.6g}"/>')
            continue
        M = p.pose @ loc
        pos = " ".join(f"{c * MM:.6g}" for c in M[:3, 3] - org)
        quat = " ".join(f"{c:.8g}" for c in _quat(M[:3, :3]))
        out.append(f'<geom name="{nm}" type="{typ}" size="{" ".join(f"{s * MM:.6g}" for s in size)}" pos="{pos}" quat="{quat}" '
                   f'density="{dens:.6g}"/>')
    return out


def build_mjcf(asm, timestep=2e-4, friction=0.3, actuators=()):
    groups = asm.groups()
    gid = {n: i for i, g in enumerate(groups) for n in g}
    gnd = {gid[n] for n, p in asm.parts.items() if p.kind == "ground"}
    assert len(gnd) == 1, "exactly one ground group"
    g0 = gnd.pop()
    # tree over hinge/slide joints
    moving = [j for j in asm.joints if j.kind in ("hinge", "slide")]
    parent, via, loops = {g0: None}, {}, []
    frontier = [g0]
    while frontier:
        g = frontier.pop(0)
        for j in moving:
            ga, gb = gid[j.a], gid[j.b]
            if g not in (ga, gb) or j in via.values() or j in loops:
                continue
            other = gb if ga == g else ga
            if other in parent:
                loops.append(j)
            else:
                parent[other], via[other] = g, j
                frontier.append(other)
    free = [i for i in range(len(groups)) if i not in parent]
    assets = []
    names = {i: "+".join(groups[i])[:60] + f"__g{i}" for i in range(len(groups))}
    jnames = {}

    # free bodies get their frame at their own centre: a free joint rotates about the body frame, and a frame far from
    # the body (e.g. at the world origin) makes the solver ill-conditioned (huge contact impulses on a light ball)
    org = {}
    for i in free:
        b = np.array([asm.parts[n].world().bounds for n in groups[i]])
        org[i] = (b[:, 0].min(0) + b[:, 1].max(0)) / 2

    def body_xml(i):
        o = org.get(i, np.zeros(3))
        geoms = [s for n in groups[i] for s in _geoms(asm.parts[n], assets, o)]
        inner = "".join(geoms)
        if i in via:
            j = via[i]
            jn = f"{j.kind}_{j.a}_{j.b}"[:80]; jnames[jn] = j
            # joint stops near-hard: the default soft limit lets a 28 g ball push a 1.6 g ring 30 deg through its stop
            rng = (f' range="{j.range[0]} {j.range[1]}" limited="true" solreflimit="0.0005 1" '
                   f'solimplimit="0.99 0.999 0.0005"') if j.range else ""
            inner = (f'<joint name="{jn}" type="{j.kind}" pos="{" ".join(f"{c * MM:.6g}" for c in j.at)}" '
                     f'axis="{" ".join(f"{c:.6g}" for c in j.axis)}" damping="{j.damping}"{rng}/>') + inner
        elif i in free:
            inner = f'<freejoint name="free_{names[i]}"/>' + inner
        kids = "".join(body_xml(k) for k, p in parent.items() if p == i)
        if i == g0:
            return inner + kids
        pos = f' pos="{o[0] * MM:.6g} {o[1] * MM:.6g} {o[2] * MM:.6g}"' if i in org else ""
        return f'<body name="{names[i]}"{pos}>{inner}{kids}</body>'

    world = body_xml(g0) + "".join(body_xml(i) for i in free)
    excl = set()
    for j in asm.joints:
        if j.kind in ("hinge", "slide"):
            excl.add(frozenset((gid[j.a], gid[j.b])))
    for pair in asm.allowed:
        a, b = tuple(pair)
        if gid[a] != gid[b]:
            excl.add(frozenset((gid[a], gid[b])))
    ex = "".join(f'<exclude body1="{names[a] if a != g0 else "world"}" body2="{names[b] if b != g0 else "world"}"/>'
                 for a, b in (tuple(e) for e in excl if len(e) == 2))
    eq = ""
    for j in loops:
        p1 = np.asarray(j.at, float) * MM
        for k, off in enumerate((0.0, 0.01)):
            p = p1 + off * np.asarray(j.axis, float)
            b1 = names[gid[j.a]] if gid[j.a] != g0 else "world"
            b2 = names[gid[j.b]] if gid[j.b] != g0 else "world"
            eq += (f'<connect name="loop_{j.a}_{j.b}_{k}" body1="{b1}" body2="{b2}" anchor="0 0 0" '
                   f'solref="0.0005 1" solimp="0.9999 0.9999 0.001"/>')
            eq = eq.replace('anchor="0 0 0"', f'anchor="{p[0]:.6g} {p[1]:.6g} {p[2]:.6g}"', 1)
    act = "".join(a for a in actuators)
    xml = f"""<mujoco model="{asm.name}">
  <compiler angle="radian" inertiafromgeom="true"/>
  <option timestep="{timestep}" gravity="0 0 -9.81" integrator="implicitfast" cone="elliptic" impratio="10"/>
  <default><geom friction="{friction} {float(os.environ.get('TORSION', 0.005))} 0.0001" condim="4" solref="0.002 1" solimp="0.95 0.99 0.0005"/></default>
  <asset>{"".join(assets)}</asset>
  <worldbody>{world}</worldbody>
  <contact>{ex}</contact>
  <equality>{eq}</equality>
  <actuator>{act}</actuator>
</mujoco>"""
    return xml, {"groups": groups, "gid": gid, "names": names, "ground": g0, "free": free, "loops": loops, "joints": jnames,
                 "org": org}


def run(asm, seconds=4.0, make_control=None, actuators=(), pen=0.5, pen_ball=2.0, frame_dt=0.05, timestep=2e-4, init=None):
    """simulate; make_control(m, info) -> control(m, d), called before every step (drives: qfrc_applied or actuators);
    init(m, d, info) can set a starting state.
    Returns collisions (deepest per body pair, > pen mm), balls (path summary), drift of free non-ball bodies, frames."""
    xml, info = build_mjcf(asm, timestep=timestep, actuators=actuators)
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    if init:
        init(m, d, info)
        mujoco.mj_forward(m, d)
    control = make_control(m, info) if make_control else None
    group_of_body = {0: info["ground"]}
    for i, n in info["names"].items():
        if i != info["ground"]:
            group_of_body[m.body(n).id] = i
    balls = {n: m.body(info["names"][info["gid"][n]]).id for n, p in asm.parts.items() if p.kind == "ball"}
    free_parts = {info["names"][i]: i for i in info["free"] if not any(asm.parts[n].kind == "ball" for n in info["groups"][i])}
    start = {n: d.xpos[m.body(n).id].copy() for n in free_parts}
    bstart = {n: d.xipos[b].copy() for n, b in balls.items()}
    worst, frames, paths = {}, [], {n: [] for n in balls}
    nsteps = int(seconds / timestep)
    every = max(1, int(frame_dt / timestep))
    vmax = {n: 0.0 for n in balls}
    for k in range(nsteps):
        if control:
            control(m, d)
        mujoco.mj_step(m, d)
        if k % 10 == 0:
            for c in range(d.ncon):
                con = d.contact[c]
                depth = -con.dist / MM
                p1 = m.geom(con.geom1).name.rsplit("_", 1)[0]
                p2 = m.geom(con.geom2).name.rsplit("_", 1)[0]
                is_ball = asm.parts[p1].kind == "ball" or asm.parts[p2].kind == "ball"
                if depth <= (pen_ball if is_ball else pen):     # rolling / impacting balls sink in a little (soft contact)
                    continue
                key = tuple(sorted((p1, p2)))
                if key not in worst or depth > worst[key]["depth"]:
                    worst[key] = {"a": key[0], "b": key[1], "depth": round(depth, 2), "t": round(d.time, 3),
                                  "at": np.round(con.pos / MM, 1).tolist()}
        if k % every == 0:
            frames.append((d.time, d.xpos.copy(), d.xmat.copy()))
            for n, b in balls.items():
                paths[n].append(d.xipos[b] / MM)
        for n, b in balls.items():
            dof = m.jnt_dofadr[m.body_jntadr[b]]
            v = np.linalg.norm(d.qvel[dof:dof + 3])
            vmax[n] = max(vmax[n], v)
    out_balls = {}
    for n, b in balls.items():
        p = d.xipos[b] / MM
        touching = set()
        for c in range(d.ncon):
            con = d.contact[c]
            for g, o in ((con.geom1, con.geom2), (con.geom2, con.geom1)):
                if m.geom_bodyid[g] == b:
                    touching.add(m.geom(o).name.rsplit("_", 1)[0])
        tunnel = vmax[n] * timestep > 0.5 * asm.parts[n].mesh.extents[0] * MM / 2
        out_balls[n] = {"start": np.round(bstart[n] / MM, 1).tolist(), "end": np.round(p, 1).tolist(),
                        "moved": round(float(np.linalg.norm(p - bstart[n] / MM)), 1), "touching": sorted(touching),
                        "fell": bool(p[2] < -50), "vmax_mm_s": round(vmax[n] / MM), "tunnel_risk": bool(tunnel)}
    drift = {n: round(float(np.linalg.norm(d.xpos[m.body(n).id] - start[n]) / MM), 2) for n in free_parts}
    return {"collisions": sorted(worst.values(), key=lambda c: -c["depth"]), "balls": out_balls, "drift": drift,
            "notes": [],
            "frames": frames, "paths": paths, "model": m, "info": info, "data": d}
