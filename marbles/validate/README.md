# Assembly validation (before plating)

Checks an assembly of the parts that will really be cut, using proven libraries instead of hand-rolled geometry:
**trimesh + manifold3d** for exact mesh booleans and distances, **MuJoCo** for the motion with gravity on.
Then quickplate (cnc_vibes) warns about, or with `--require-validated` refuses, part files that no passing
assembly report covers.

    pip install trimesh manifold3d shapely mapbox_earcut rtree scipy mujoco matplotlib   (+ ImageMagick for GIFs)
    python3 marbles/validate/run.py spiral_rib_jig --regress
    python3 marbles/validate/run.py pendulum_fourbar

The output goes to `reports/<assembly>/`: `report.md` (PASS / FAIL and every finding), `views.png` (iso / front / side /
top, parts coloured and labelled, overlaps in red), `clashes.png` (a zoom on each clash) and `motion.gif`
(gitignored: send it, or copy it to `marbles/views/`). Each cut part file's SHA-256 and the report's status go in
`marbles/.quickplate_validated.json`. Change a part file and it is no longer covered until the check runs again.

## What is checked

| Check | How | Catches |
|---|---|---|
| pose | every placement is a proper rotation | a part mirrored into place (a real cut part can be flipped, never mirrored) |
| connected | joint / resting-contact graph from the ground | floating parts |
| mate | every bolt / axle axis must cross each cut part **square to the sheet, through one of the part file's real holes**, and enter a 2020 slot square to its face | parts placed 90 deg off, flipped, on the wrong side, or with holes that don't line up |
| interference | manifold3d intersection volume of every pair not declared to overlap (> 0.05 mm^3) | clipping, hardware (bolt heads, washers, axles) in the way |
| rests | exact closest distance | "rests on" parts that don't actually touch |
| motion | MuJoCo, gravity on: parts move only through joints, drives and contact; loops closed near-hard; balls and resting parts are free bodies | collisions along the whole swing, balls that stall / fall / tunnel, parts that sag or fall |

## Writing a manifest (`assemblies/<name>.py`)

`build()` returns an `asm.Assembly`:

```python
a = A.Assembly("thing")
a.add(A.ground("table"))
a.add(A.cut("plate", PARTS / "plate.json", 2.63, pose))      # the real part file, extruded by the sheet thickness
a.add(A.beam2020("post", 100, A.T(0, 0, 0)))                 # bought parts as simple solids (2020 knows its slots)
a.bolt(["plate", "post"], at=head_point, out=head_direction)  # checks the holes and slot, adds an M5 head + washer
a.hinge("arm", "axle", at, axis)                              # moving joints; loops become constraints
a.rests("post", "table")                                      # held by contact and gravity only
a.allow("tab_part", "slot_part", "tab in slot")               # an intended overlap, with the reason
```

Optional: `NOTES` (they go into the report), `REGRESSIONS` (build kwargs, expected PASS / FAIL, why), and
`dynamic(asm)` returning `{seconds, make_control(m, info) -> control(m, d), analyse(res, asm) -> (markdown, notes),
gif_from}`.

Placement helpers: `A.T(x, y, z)`, `A.R("x"|"y"|"z", deg)`, and `A.frame(origin, x_axis, y_axis)`, which says
directly where the part file's x and y axes go. Its z axis, the sheet thickness, is x cross y. Use `frame` for
anything not lying flat: it is much harder to get a 90 deg rotation wrong with it.

## MuJoCo traps (all hit while building this)

- MuJoCo collides any mesh as its convex hull, so cut outlines are split into exact convex pieces
  (`asm.convex_pieces`). Bought parts use primitives and wires use capsule chains.
- The default soft constraints let the open-chain motion leak through a loop. Loop closures use
  `solimp="0.9999 0.9999 0.001"`.
- A free body's frame must sit at its own centre. With the frame at the world origin, a ball 1 m up made the solver
  ill-conditioned and threw kilonewton contact impulses.
- A contact `margin` holds parts apart by the summed margin, so the balls floated. It is left at 0.
- Gating the drive on a rig position that the drive itself changes made it chatter. Gate on the joint angle.

## Limits

- 2020 is a solid 20 x 20 box: no slots in the geometry, sharp corners. A T-nut or a bolt shank in a slot is
  declared, not modelled. Contacts within the corner radius (about 1.5) are false alarms.
- Only the head and washer of a bolt are solid; the shank's passage is the mate check.
- Restitution in MuJoCo is indirect (contact stiffness and damping), so tune it against a filmed drop before trusting
  bounce heights.
- A manifest is only as true as its poses and its list of bought parts. Anything left out (a nut, a bracket) is not
  checked. Placeholders are named `ph_*`, and reports say so.
