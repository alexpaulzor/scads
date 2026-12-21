"""Assembly validation: place the REAL cut files (quickplate GeoJSON, extruded by the stock thickness), printed STLs and
bought hardware in 3D, declare how they are joined, then check with proven libraries before anything is plated:

  static  (trimesh + manifold3d, exact mesh booleans)
    - every pose is a proper rotation (a mirrored part can't be placed: a reflection fails)
    - every part reaches the ground through joints or declared resting contacts (no floating parts)
    - every bolt / axle passes through a real hole of each cut part it joins (from the part file's holes), square to
      the sheet, and into a 2020 slot when it meets a beam: catches parts placed 90 deg off, flipped or mirrored
    - pairwise interference volume between parts that are not declared to overlap (tabs in slots, press fits)
    - declared resting contacts really touch
  dynamic (MuJoCo, gravity on, nothing kinematic): parts move only through joints, actuators and contact; balls are
    free bodies. Reports where each ball goes, collisions along the whole motion, and parts that sag or fall.

Units: mm, kg, s (MuJoCo gets metres). A pose is a 4x4 matrix in mm.
"""
from __future__ import annotations

import hashlib
import json
import math
from dataclasses import dataclass, field
from pathlib import Path

import manifold3d
import numpy as np
import trimesh
from shapely.geometry import Point, Polygon, shape
from shapely.ops import unary_union

# densities, kg/mm^3
PLY = 680e-9
ALU_2020 = 0.5 / (1000 * 20 * 20)        # 0.5 kg/m over the 20 x 20 box
STEEL = 7850e-9
PLA = 1240e-9 * 0.4                       # ~40 % infill, an estimate


# ------------------------------------------------------------------ poses
def T(x=0.0, y=0.0, z=0.0):
    M = np.eye(4); M[:3, 3] = (x, y, z); return M


def R(axis, deg):
    return trimesh.transformations.rotation_matrix(math.radians(deg), {"x": [1, 0, 0], "y": [0, 1, 0], "z": [0, 0, 1]}[axis])


def frame(origin, x_axis, y_axis):
    """pose whose local x, y axes point along x_axis, y_axis (z = x cross y) at origin"""
    x = np.asarray(x_axis, float); x /= np.linalg.norm(x)
    y = np.asarray(y_axis, float); y -= x * (x @ y); y /= np.linalg.norm(y)
    M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, np.cross(x, y), origin
    return M


def apply(M, p):
    return (M[:3, :3] @ np.asarray(p, float).T).T + M[:3, 3]


# ------------------------------------------------------------------ parts
@dataclass
class Part:
    name: str
    kind: str                     # cut | printed | bought | ball | wire | ground
    mesh: trimesh.Trimesh         # local coordinates
    pose: np.ndarray
    density: float
    color: str = "0.6"
    source: str | None = None     # the part file that will be cut / printed
    poly: Polygon | None = None   # cut parts: the outline in local x, y (z = 0..thickness)
    thick: float = 0.0
    slots: list = field(default_factory=list)   # 2020: (point, direction, face normal) local, slot centre lines
    bores: list = field(default_factory=list)   # 2020 centre bores: (x, y) local, along local z
    prims: list = field(default_factory=list)   # MuJoCo primitives instead of mesh pieces: (type, size, local pose)

    def world(self):
        return self.mesh.copy().apply_transform(self.pose)


def _poly_mesh(poly, thick):
    return trimesh.creation.extrude_polygon(poly, thick)


def cut(name, part_file, thick, pose, color="burlywood", density=PLY):
    """a laser-cut part straight from its quickplate part file, extruded by the stock thickness (z 0..thick)"""
    d = json.loads(Path(part_file).read_text())
    g = shape(d["geometry"] if d.get("type") == "Feature" else d)
    g = max(getattr(g, "geoms", [g]), key=lambda q: q.area)
    return Part(name, "cut", _poly_mesh(g, thick), pose, density, color, str(part_file), g, thick)


def cut_poly(name, poly, thick, pose, color="burlywood", density=PLY, source=None):
    return Part(name, "cut", _poly_mesh(poly, thick), pose, density, color, source, poly, thick)


def printed(name, stl_file, pose, color="tab:orange", density=PLA):
    return Part(name, "printed", trimesh.load(stl_file, force="mesh"), pose, density, color, str(stl_file))


def beam2020(name, length, pose, color="silver"):
    """2020 extrusion as a 20 x 20 box along local z (0..length), centred on x, y; its 4 slot centre lines are known"""
    m = trimesh.creation.box((20, 20, length), T(0, 0, length / 2))
    slots = [((10 * nx, 10 * ny, 0), (0, 0, 1), (nx, ny, 0)) for nx, ny in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    return Part(name, "bought", m, pose, ALU_2020, color, slots=slots, prims=[("box", (10, 10, length / 2), T(0, 0, length / 2))])


def beam_profile(name, section, length, pose, slots=(), bores=(), color="silver", kg_per_m=0.5 * 2):
    """an extrusion from its real cross-section (shapely, local x, y, slots cut), along local z 0..length.
    MuJoCo gets the section's convex pieces extruded; mates use the declared slot lines and centre bores."""
    d = kg_per_m / (1000 * section.area)
    return Part(name, "bought", _poly_mesh(section, length), pose, d, color, poly=section, thick=length,
                slots=list(slots), bores=list(bores))


def slots_2040(y0):
    """slot centre lines (point, direction, face normal) and bores of a 2040 centred on x = 0, y0 .. y0 + 40"""
    sl = [((sx * 10, y0 + yc, 0), (0, 0, 1), (sx, 0, 0)) for sx in (-1, 1) for yc in (10, 30)]
    sl += [((0, y0, 0), (0, 0, 1), (0, -1, 0)), ((0, y0 + 40, 0), (0, 0, 1), (0, 1, 0))]
    return sl, [(0, y0 + 10), (0, y0 + 30)]


def ring(name, centre, e, R=10.0, wire=2.05, n=24, color="darkorange"):
    """a soldered wire ring: circle of radius R (wire centreline) in the plane of x and e, centred at `centre`"""
    M = frame(centre, (1, 0, 0), e)
    m = trimesh.creation.torus(R, wire / 2, major_sections=48, minor_sections=8)
    ph = np.linspace(0, 2 * np.pi, n + 1)
    pts = apply(M, np.c_[R * np.cos(ph), R * np.sin(ph), np.zeros(n + 1)])
    caps = [("capsule", (wire / 2,), (a, b)) for a, b in zip(pts, pts[1:])]
    p = Part(name, "wire", m, M, STEEL, color)
    # capsules are given in world coordinates (like wire()); dyn reads them through the identity
    p.prims = [("capsule_world", size, ab) for _, size, ab in caps]
    return p


def box_part(name, size, pose, kind="bought", density=ALU_2020 * 3, color="0.5"):
    """a box with its corner at the local origin (sizes x, y, z)"""
    sx, sy, sz = size
    return Part(name, kind, trimesh.creation.box(size, T(sx / 2, sy / 2, sz / 2)), pose, density, color,
                prims=[("box", (sx / 2, sy / 2, sz / 2), T(sx / 2, sy / 2, sz / 2))])


def rod(name, d, length, pose, kind="bought", color="0.3", density=STEEL):
    """a round bar / axle along local z, 0..length"""
    return Part(name, kind, trimesh.creation.cylinder(d / 2, length, sections=32, transform=T(0, 0, length / 2)), pose,
                density, color, prims=[("cylinder", (d / 2, length / 2), T(0, 0, length / 2))])


def ball(name, pos, d=19.05, color="tab:blue"):
    return Part(name, "ball", trimesh.creation.icosphere(3, d / 2), T(*pos), STEEL, color, prims=[("sphere", (d / 2,), np.eye(4))])


def wire(name, pts, d=2.05, color="0.25", closed=False):
    """a bent wire along a polyline (world points): a swept tube for the booleans, capsules for MuJoCo"""
    pts = np.asarray(pts, float)
    circ = Point(0, 0).buffer(d / 2, 8)
    m = trimesh.creation.sweep_polygon(circ, pts, cap=not closed)
    caps = [("capsule", (d / 2,), (a, b)) for a, b in zip(pts, pts[1:])]
    return Part(name, "wire", m, np.eye(4), STEEL, color, prims=caps)


def socket_head(name, at, out, d_head=8.5, h_head=5.0, washer=(10.0, 1.0), color="0.15"):
    """an M5 socket head + washer sitting on a surface at `at`, standing out along `out` (the bolt's shank goes -out)"""
    out = np.asarray(out, float) / np.linalg.norm(out)
    ref = [1, 0, 0] if abs(out[0]) < 0.9 else [0, 1, 0]
    x = np.cross(out, ref); y = np.cross(out, x)
    M = frame(at, x, y)
    w = trimesh.creation.cylinder(washer[0] / 2, washer[1], sections=24, transform=T(0, 0, washer[1] / 2))
    h = trimesh.creation.cylinder(d_head / 2, h_head, sections=24, transform=T(0, 0, washer[1] + h_head / 2))
    return Part(name, "bought", trimesh.util.concatenate([w, h]), M, STEEL, color,
                prims=[("cylinder", (washer[0] / 2, washer[1] / 2), T(0, 0, washer[1] / 2)),
                       ("cylinder", (d_head / 2, h_head / 2), T(0, 0, washer[1] + h_head / 2))])


def ground(name, size=(2000, 2000, 10), z=0.0):
    return Part(name, "ground", trimesh.creation.box(size, T(0, 0, z - size[2] / 2)), np.eye(4), 0, "0.85",
                prims=[("box", (size[0] / 2, size[1] / 2, size[2] / 2), T(0, 0, z - size[2] / 2))])


# ------------------------------------------------------------------ joints
@dataclass
class Joint:
    kind: str                     # fixed | bolt | hinge | slide | rests
    a: str
    b: str
    at: tuple = (0, 0, 0)
    axis: tuple = (0, 0, 1)
    d: float = 5.0                # shank / axle diameter (hole check)
    why: str = ""
    range: tuple | None = None
    damping: float = 0.0
    check: bool = True            # hole / slot check for this joint

class Assembly:
    def __init__(self, name):
        self.name, self.parts, self.joints, self.allowed = name, {}, [], {}
        self.results = []
        self.clash_meshes = {}

    def add(self, *parts):
        for p in parts:
            assert p.name not in self.parts, f"duplicate part {p.name}"
            self.parts[p.name] = p
        return parts[0] if len(parts) == 1 else parts

    def fixed(self, a, b, why=""):
        self.joints.append(Joint("fixed", a, b, why=why))

    def bolt(self, parts, at, out, d=5.0, head=True, why="", head_d=8.5, head_h=5.0, washer=(10.0, 1.0)):
        """a bolt whose head sits at `at` on the outer face, shank going -out through every part in `parts`
        (in order from the head). All of them are fixed together; each cut part must have a hole on the axis."""
        out = np.asarray(out, float) / np.linalg.norm(out)
        for p in parts[1:]:
            self.joints.append(Joint("bolt", parts[0], p, tuple(at), tuple(-out), d, why))
        if head:
            hn = f"M5_{parts[0]}_{len([j for j in self.joints if j.kind == 'bolt'])}"
            self.add(socket_head(hn, at, out, head_d, head_h, washer))
            self.joints.append(Joint("fixed", hn, parts[0], why="bolt head"))
            self.allow(hn, parts[0], "bolt head on its face")
        return self

    def hinge(self, a, b, at, axis, d=8.0, range=None, damping=0.0, why="", check=True):
        self.joints.append(Joint("hinge", a, b, tuple(at), tuple(axis), d, why, range, damping, check))

    def slide(self, a, b, at, axis, range=None, why=""):
        self.joints.append(Joint("slide", a, b, tuple(at), tuple(axis), 0.0, why, range))

    def rests(self, a, on, why=""):
        """a is held only by contact with `on` (and gravity): checked statically (touching) and dynamically (stays)"""
        self.joints.append(Joint("rests", a, on, why=why))

    def allow(self, a, b, why):
        """declare an intended overlap or contact between a and b (tab in slot, press fit, bolt head on its face)"""
        self.allowed[frozenset((a, b))] = why

    # ---------------------------------------------------------- static checks
    def _r(self, check, ok, msg, **kw):
        self.results.append({"check": check, "ok": bool(ok), "msg": msg, **kw})

    def check_poses(self):
        for p in self.parts.values():
            Rm = p.pose[:3, :3]
            det = np.linalg.det(Rm)
            orth = np.abs(Rm @ Rm.T - np.eye(3)).max()
            if det < 0 or orth > 1e-6:
                self._r("pose", False, f"{p.name}: pose is not a proper rotation (det {det:+.3f}): a real part can't be "
                        "mirrored into place", part=p.name)
        self._r("pose", all(r["ok"] for r in self.results if r["check"] == "pose"), f"{len(self.parts)} poses checked")

    def groups(self, kinds=("fixed", "bolt")):
        """union-find of parts joined rigidly"""
        par = {n: n for n in self.parts}

        def f(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        for j in self.joints:
            if j.kind in kinds:
                par[f(j.a)] = f(j.b)
        out = {}
        for n in self.parts:
            out.setdefault(f(n), []).append(n)
        return list(out.values())

    def check_connected(self):
        grounds = [n for n, p in self.parts.items() if p.kind == "ground"]
        adj = {n: set() for n in self.parts}
        for j in self.joints:
            adj[j.a].add(j.b); adj[j.b].add(j.a)
        seen, todo = set(grounds), list(grounds)
        while todo:
            for m in adj[todo.pop()]:
                if m not in seen:
                    seen.add(m); todo.append(m)
        loose = [n for n in self.parts if n not in seen and self.parts[n].kind != "ball"]
        self._r("connected", not loose, "every part reaches the ground through joints / resting contact" if not loose
                else f"FLOATING (no joint or resting contact path to the ground): {', '.join(loose)}", parts=loose)

    def _axis_hits_hole(self, p, at, axis, d):
        """the joint axis must cross the sheet squarely through one of the part's real holes, with the shank inside it"""
        Minv = np.linalg.inv(p.pose)
        a_l = apply(Minv, at); v_l = Minv[:3, :3] @ np.asarray(axis, float)
        if abs(v_l[2]) < 1e-3:       # axis in the sheet's plane (a ring's back wire in a void): the pivot must lie in a
            hole_ok = [Polygon(r) for r in p.poly.interiors if Polygon(r).contains(Point(a_l[0], a_l[1]))]   # hole,
            inside_t = -0.01 <= a_l[2] <= p.thick + 0.01                                                     # within the ply
            if hole_ok and inside_t:
                return True, f"pivot in a void of {p.name}"
            return False, (f"pivot at local ({a_l[0]:.1f}, {a_l[1]:.1f}, {a_l[2]:.2f}) is not in a void of {p.name} "
                           f"(part flipped, mirrored or misplaced?)")
        if abs(v_l[2]) < 0.999:      # not square to the sheet
            return False, f"axis is {math.degrees(math.acos(min(1, abs(v_l[2])))):.1f} deg off square to {p.name}'s sheet"
        t = -a_l[2] / v_l[2]
        x, y = (a_l + t * v_l)[:2]
        for ring in p.poly.interiors:
            hole = Polygon(ring)
            if hole.contains(Point(x, y).buffer(d / 2 - 0.05, 16)):
                return True, f"through a hole of {p.name} ({math.sqrt(hole.area / math.pi) * 2:.2f} dia)"
        # a slot open to the edge counts if the shank sits in a notch: the shank disc must be clear of material
        if not p.poly.intersects(Point(x, y).buffer(d / 2 - 0.05, 16)):
            return True, f"through an open slot/notch of {p.name}"
        return False, f"axis meets {p.name} at local ({x:.1f}, {y:.1f}): no hole there (part rotated, flipped or misplaced?)"

    def _axis_hits_slot(self, p, at, axis):
        Minv = np.linalg.inv(p.pose)
        a_l = apply(Minv, at); v_l = Minv[:3, :3] @ np.asarray(axis, float)
        for bx, by in p.bores:                       # along the beam, into a centre bore
            if abs(abs(v_l[2]) - 1) < 1e-3:
                t = -a_l[2] / v_l[2]
                q = a_l + t * v_l
                if math.hypot(q[0] - bx, q[1] - by) < 0.6:
                    return True, f"into a centre bore of {p.name}"
        for pt, dirn, nrm in p.slots:
            nrm = np.asarray(nrm, float)
            if abs(v_l @ nrm) < 0.999:
                continue
            # where the axis crosses that face's plane, its distance from the slot centre line
            t = ((np.asarray(pt) - a_l) @ nrm) / (v_l @ nrm)
            q = a_l + t * v_l - np.asarray(pt)
            off = np.linalg.norm(q - (q @ np.asarray(dirn)) * np.asarray(dirn))
            along = q @ np.asarray(dirn)
            L = p.mesh.bounds[1][2] - p.mesh.bounds[0][2]
            if off < 0.6 and -0.01 <= along <= L + 0.01:
                return True, f"into a slot of {p.name}"
        return False, f"axis does not enter any slot of {p.name} square to its face"

    def check_mates(self):
        n = 0
        for j in self.joints:
            if j.kind not in ("bolt", "hinge") or not j.check:
                continue
            for pn in (j.a, j.b):
                p = self.parts[pn]
                if p.kind == "cut" and p.poly is not None and not p.slots:
                    ok, msg = self._axis_hits_hole(p, j.at, j.axis, j.d)
                elif (p.slots or p.bores) and j.kind == "bolt":
                    ok, msg = self._axis_hits_slot(p, j.at, j.axis)
                else:
                    continue
                n += 1
                if not ok:
                    self._r("mate", False, f"{j.kind} {j.a}-{j.b} at {np.round(j.at, 1).tolist()}: {msg}", parts=[j.a, j.b], at=list(map(float, j.at)))
        self._r("mate", all(r["ok"] for r in self.results if r["check"] == "mate"), f"{n} bolt/axle passages checked against real holes and slots")

    def _manifold(self, p):
        w = p.world()
        return manifold3d.Manifold(manifold3d.Mesh(vert_properties=np.asarray(w.vertices, np.float32),
                                                   tri_verts=np.asarray(w.faces, np.uint32)))

    def check_interference(self, tol=0.05):
        names = list(self.parts)
        worlds = {n: self.parts[n].world() for n in names}
        mans = {}
        clashes = []
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if frozenset((a, b)) in self.allowed:
                    continue
                ba, bb = worlds[a].bounds, worlds[b].bounds
                if (ba[1] < bb[0] - 1e-6).any() or (bb[1] < ba[0] - 1e-6).any():
                    continue
                for n in (a, b):
                    if n not in mans:
                        mans[n] = self._manifold(self.parts[n])
                inter = mans[a] ^ mans[b]
                v = inter.volume()
                if v > tol:
                    mm = inter.to_mesh()
                    c = np.asarray(mm.vert_properties)[:, :3].mean(0) if len(mm.vert_properties) else np.zeros(3)
                    clashes.append({"a": a, "b": b, "volume": round(v, 3), "at": np.round(c, 1).tolist()})
                    self.clash_meshes[(a, b)] = trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts))
        for c in clashes:
            self._r("interference", False, f"{c['a']} x {c['b']}: {c['volume']} mm^3 overlap near {c['at']}", **c)
        self._r("interference", not clashes, f"{len(names)} parts, {len(clashes)} clashing pairs (> {tol} mm^3)")
        return clashes

    def check_rests(self, tol=0.3):
        """a resting part must touch its support: exact closest distance from a's vertices + surface samples to b"""
        for j in self.joints:
            if j.kind != "rests":
                continue
            a, b = self.parts[j.a].world(), self.parts[j.b].world()
            pts = np.vstack([a.vertices, a.sample(3000)])
            # only points within b's bounding box (+ tol) can touch it
            lo, hi = b.bounds[0] - tol - 1, b.bounds[1] + tol + 1
            pts = pts[((pts >= lo) & (pts <= hi)).all(1)]
            dmin = float(trimesh.proximity.closest_point(b, pts)[1].min()) if len(pts) else float("inf")
            self._r("rests", dmin <= tol, f"{j.a} rests on {j.b}: closest {dmin:.2f} mm", parts=[j.a, j.b])

    def check_static(self):
        self.check_poses(); self.check_connected(); self.check_mates(); self.check_rests()
        return self.check_interference()

    # ---------------------------------------------------------- report helpers
    def ok(self, checks=None):
        return all(r["ok"] for r in self.results if checks is None or r["check"] in checks)

    def part_hashes(self):
        out = {}
        for p in self.parts.values():
            if p.source and Path(p.source).exists():
                out[p.source] = hashlib.sha256(Path(p.source).read_bytes()).hexdigest()
        return out


def convex_pieces(poly, simplify=0.15):
    """split a 2D polygon (with holes) into convex pieces: constrained Delaunay triangles merged greedily
    (Hertel-Mehlhorn style). Extruded, each piece is an exact convex collision mesh for MuJoCo."""
    import shapely
    g = poly.simplify(simplify) if simplify else poly
    tris = [t for t in shapely.constrained_delaunay_triangles(g).geoms if t.area > 1e-6]
    pieces = list(tris)
    merged = True
    while merged:
        merged = False
        tree = shapely.STRtree(pieces)
        for i, p in enumerate(pieces):
            for k in tree.query(p):
                if k <= i:
                    continue
                q = pieces[k]
                if p.intersection(q).length < 1e-6:
                    continue
                u = unary_union([p, q])
                if u.geom_type == "Polygon" and u.convex_hull.area - u.area < 1e-4 * max(u.area, 1):
                    pieces[i] = u.convex_hull
                    pieces.pop(k)
                    merged = True
                    break
            if merged:
                break
    return pieces
