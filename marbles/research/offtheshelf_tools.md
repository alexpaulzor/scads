# Off-the-shelf tools vs. our custom code (2026-12-21)

The question: how was this done before AI, what is that software called, what are the leading (open source) tools,
and should the marble clock lean on any of them instead of more hand-rolled code?

**Short answer:** keep the custom code where it is small and already right. Add **MuJoCo** as the physics engine for
anything with balls touching things, and try **build123d** for the next new parametric part. A spike (below) rebuilt
the 48" four-bar in MuJoCo, and it matches `bar48_sweep.py` within 0.4 deg and 0.8 %. The energy method is fine. Where
an engine really pays off is the contact work (`knock_sim.py`, `knock3d.py`): our penalty contacts have no friction and
no spin, and MuJoCo has both.

## 1. What we compute today

| Job | Our code | What it really is |
|---|---|---|
| Four-bar period, real tilt, effective downhill | `tilt_link_sweep.py`, `bar48_sweep.py` (1 DOF, energy method, ~150 lines) | rigid multibody dynamics, closed loop |
| M-lever angles, link strokes | `lift_link_math.py`, HANDOFF stream 1 | planar kinematics |
| Ball knocked off a nub, landing in cups | `knock_sim.py` (2D), `knock3d.py` (3D): penalty springs, no friction, no spin | contact dynamics (rigid bodies + contacts) |
| Spiral rib notches, lap crossings, jigs | `spiral_rib_jig.py`, `spiral_run.py` (shapely) | parametric CAD + 2D geometry |
| Part outlines -> GeoJSON -> nest -> G-code | shapely -> `quickplate.save_part` -> `quickplate.plate` -> `gcode.write` | CAM / nesting (out of scope, it works) |
| 3D views, animated GIFs, collision looks | OpenSCAD `.scad` + `xvfb-run openscad` + ImageMagick | CSG modelling + rendering |

## 2. How it was done before AI, and what the software is called

People drew the mechanism in a parametric CAD program and moved its joints by hand to check clearances. They sized
linkages with graphical methods or a linkage app, built a cardboard or plywood mock-up, and only rarely ran a dynamics
simulation. Marble-machine builders mostly prototype. Engineering firms use CAD plus a multibody or FEA package from the
same vendor. The categories:

| Category (plain terms) | What it does | Commercial | Open source |
|---|---|---|---|
| **Parametric CAD** (GUI) | sketches + constraints -> solids, assemblies with joints, drawings, DXF/STEP/STL | SolidWorks, Fusion, Onshape, Inventor | **FreeCAD** 1.1 (Mar 2026: Assembly workbench with the Ondsel solver, now with joint motion simulation) |
| **Code-CAD** | the same, written as a script | — | **OpenSCAD** (mesh CSG; last stable 2021.01, Manifold backend in dev snapshots), **CadQuery**, **build123d** (both on the OpenCascade B-rep kernel: real arcs/fillets, STEP, DXF, STL) |
| **Assembly motion inside CAD** | drag or animate joints, check interference | Fusion motion studies, SolidWorks Motion, Onshape animate | FreeCAD 1.1 Assembly |
| **Linkage / kinematic solvers** | planar linkages: positions, paths, synthesis ("find bar lengths for this motion") | MotionGen, SAM | **Linkage** (free Windows app), **Pyslvs** (Python; last PyPI releases 2022) |
| **Multibody dynamics (MBD)** | rigid bodies + joints + forces in time; engineering accuracy | MSC Adams, Simscape Multibody, RecurDyn, Altair MotionSolve | **Project Chrono** (BSD, 10.0 Mar 2026, PyChrono via conda), **MBDyn** (GPL, 1.7.3), **Modelica** / OpenModelica (1.27 series) |
| **Physics / robotics engines** | fast rigid bodies with contact and friction; Python-first | PhysX / Isaac | **MuJoCo** (Apache-2.0, `pip install mujoco`, 4.2.0 here), **Drake** (pip, monthly releases), **PyBullet** (3.2.7 Jan 2025, low maintenance), Blender rigid body (Bullet inside) |
| **DEM** (discrete element) | thousands of balls/grains with Hertz contacts | EDEM, Rocky | Chrono DEM, LIGGGHTS, Yade |
| **FEA** | stress/stiffness of a part | Abaqus, ANSYS, SolidWorks Simulation | CalculiX, FreeCAD FEM |
| **CAM / nesting** | toolpaths, part packing on sheets | LightBurn, Fusion CAM | Deepnest, SVGnest; ours: quickcut + quickplate |

MBD packages and physics engines solve the same equations. MBD packages aim for engineering accuracy (stiff joints,
force reports, validation). Physics engines aim for speed and robust contact with friction, which is what balls on wire
and sieves need. Most of them take their geometry from a CAD tool as STL or STEP.

## 3. Fit to our needs

| Need | Best candidate | Notes |
|---|---|---|
| Four-bar period / tilt sweeps | keep `bar48_sweep.py` | 1 DOF, fast, now cross-checked (spike). An engine adds value only for transients: drive pulses, damping, a rig whose balls move. |
| Ball on a sieve under a moving frame | **MuJoCo** | Simulate the real linkage (as in the spike), not a prescribed motion: mocap (kinematic) bodies have no velocity in MuJoCo, so friction against them is wrong. |
| Ball knocks, handoffs, jumps, ball-ball queues | **MuJoCo**, Chrono if needed | MuJoCo has friction, rolling and spin. Restitution is set indirectly (contact stiffness/damping via `solref`), so tune it once against a drop test. Chrono's smooth contact (SMC) takes Young's modulus and restitution directly, but installs through conda only. |
| Ball rolling on 14 ga wire track | **MuJoCo** | Wires as chains of capsules (r 1.025): sphere-capsule contact is exact and cheap. Avoid meshes for wires: MuJoCo collides meshes as their **convex hulls**. |
| Spiral/rib geometry, jigs | **build123d** (or keep shapely) | Helix sweeps, real arcs, sections. A ply3 part is a 2D face: take its wires -> shapely polygon -> `quickplate.save_part`. |
| 3D printed parts | **build123d** | STL and STEP straight out. OpenSCAD keeps working for the existing parts. |
| Interactive "move it with the mouse" checks | FreeCAD 1.1 Assembly or Onshape (free plan: documents are public) | GUI work on Alex's machine. Nothing here needs it. |
| Linkage synthesis | not needed | Hardware fixes most dimensions, and `bar48_sweep` already sweeps the free ones. Pyslvs is stale. |

**Headless in this cloud container (tested 2026-12-21):** `pip install mujoco` (4.2.0) and `pip install build123d`
(0.15.0, imports in about 3 s) both install from pip and run headless. build123d made a ply3 lever (outline plus 2
holes as point lists, STL, STEP) with no display. MuJoCo's own offscreen renderer (`MUJOCO_GL=egl` or `osmesa`) is
untested here. Matplotlib frames of body positions are a safe fallback for GIFs. OpenSCAD is not installed in this
container (the render scripts assume `xvfb-run openscad`). FreeCAD runs headless as `freecadcmd`, but it is heavy and
its API is awkward to script. Chrono needs conda.

## 4. Spike: the 48" four-bar in MuJoCo

`marbles/research/mujoco_fourbar_spike.py` uses the same masses and geometry as `bar48_sweep.Bar48(B 0.08, b 0.06,
L 1.1592, over-top 0.03)`, with top pivots 160 apart. The loop is closed with an equality constraint, and 3 balls sit
on flat plates on the rig at heights 0 / 0.5 / 1.0. The rig is released from rest with its bottom +300 mm out.

| | energy method (`bar48_sweep.py`) | MuJoCo |
|---|---|---|
| period | 2.337 s | 2.356 s (with the 3 test balls, +85 g) |
| real tilt at the end | +5.3 deg | +5.3 deg |
| effective downhill, rig acceleration at release (bottom / mid / top) | +18.1 / +20.1 / +22.1 | +17.9 / +19.8 / +21.7 |
| same, measured by a frictionless ball over 20 ms | | +17.2 / +19.2 / +21.1 |
| same, rolling ball (accel x 7/5) over 20 ms | | +17.8 / +19.8 / +21.7 |

The ball readings come out lower because they average over 20 ms while the rig is already slowing. With a shorter
window the soft contact is still settling and the reading is noise. **Conclusion: the custom model is right.** A
rolling ball really does feel 5/7 of the sliding acceleration along the sieve, as the rolling run confirms.

Two traps came up on the way, and both gave plausible-looking wrong answers (4 % off on the period, and up to 40 deg off
on the instant tilt). They show what an off-the-shelf engine costs in practice:
1. I first modelled one beam per side. `bar48_sweep`'s factor of 2 is the front and back **pair** of beams. A comment
   saying so in `tilt_link_sweep.py` would help.
2. MuJoCo's default soft constraints let roughly 5–10 % of the open-chain motion leak through a loop closure. Use
   `solimp="0.9999 0.9999 0.001"` on equality constraints whenever exact kinematics matter.

## 5. Proposed routes

**A. MuJoCo for contact work (recommended first).**
Effort: small. pip install, and models are ~100-line XML strings built in Python like the spike.
Payoff: friction, rolling, spin and ball-ball queues we don't model today. It can replace the penalty integrators in
`knock_sim.py` / `knock3d.py` and check handoffs (sieve to sieve, feed U channel, wire track ends) on the real swinging
linkage.
Risks: contact tuning (restitution is indirect), convex-only meshes (use primitives), and the setup traps above.
First proof of concept: port `knock3d.py`'s nub, finger and cups to MuJoCo boxes, run its swing x restitution sweep,
and compare the outcome table. Then calibrate restitution with a 3/4" ball dropped onto ply3 and onto 2020, filmed on
a phone.

**B. build123d for new parametric parts (not a rewrite).**
Effort: medium (a new API to learn, one more dependency).
Payoff: true arcs and fillets, offsets, helix sweeps for spiral tracks, STEP for anyone else, STL for printed parts, and
the same solid can be exported as convex pieces to MuJoCo.
Integration: a ply3 part's face -> outer and inner wires -> shapely polygon -> `quickplate.save_part`. Nesting and
G-code stay as they are.
Risks: two CAD styles in the repo (OpenSCAD + build123d), and the OpenCascade wheel is big.
First proof of concept: redo one small current part (the M lever or a `short_parts.py` flange) in build123d, put it
through quickplate, and diff the G-code against today's.

**C. Keep the custom energy-method sweeps, and pin them with a regression check.**
Effort: tiny. Payoff: confidence when the rig changes.
Proof of concept: the spike already is one. Run it after any change to the masses or geometry in `bar48_sweep.py`.

**D. Project Chrono only if A falls short.**
Use it if steel-on-wire bouncing or long ball queues come out unrealistic in MuJoCo even after tuning. Chrono's SMC
contacts and DEM are more physical, at the cost of conda and a C++-flavoured API.

Not worth pursuing now: Pyslvs or Linkage (nothing left to synthesise), Simscape and Modelica (licence or overhead
for no gain), FEA (ply3 parts fail at slivers and joints, which the design rules already avoid), and PyBullet (barely
maintained; MuJoCo covers it).

## Follow-up (built 2026-12-21)

Route A became an assembly validation gate: `marbles/validate/` (README there). trimesh + manifold3d handle the static
checks on the real part files and hardware: holes and slots line up, interference, floating parts. MuJoCo runs the
motion with gravity, and quickplate warns about (or, with a flag, refuses) part files without a passing report.

## Sources

- FreeCAD 1.1 release: https://blog.freecad.org/2026/03/25/freecad-version-1-1-released/ , https://wiki.freecad.org/Release_notes_1.1
- MuJoCo changelog: https://mujoco.readthedocs.io/en/latest/changelog.html (4.2.0 installed from PyPI here)
- Project Chrono: https://en.wikipedia.org/wiki/Project_Chrono , https://groups.google.com/g/projectchrono/c/OGb3bWbCjbc
- build123d import/export: https://build123d.readthedocs.io/en/latest/import_export.html
- CadQuery: https://github.com/cadquery/cadquery
- OpenSCAD Manifold status: https://github.com/openscad/openscad/issues/4825
- Pyslvs: https://github.com/KmolYuan/Pyslvs-UI , https://pypi.org/project/pyslvs-ui
- PyBullet: https://pypi.python.org/pypi/pybullet
- Drake: https://drake.mit.edu/installation.html , https://pypi.org/project/drake/
- OpenModelica: https://en.wikipedia.org/wiki/OpenModelica
- MBDyn: https://packages.debian.org/nl/sid/mbdyn
- Fusion personal use: https://www.autodesk.com/products/fusion-360/blog/the-10-document-limit-for-personal-use-explained-in-7-steps/
- Onshape free plan: https://cad.onshape.com/help/Content/plansfaqs.htm
