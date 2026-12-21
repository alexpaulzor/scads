# pendulum_fourbar: PASS

2026-12-21T20:33:28. Parts: 40, joints: 38, cut part files covered: 0.

- Links, axle positions, masses: real (bar48_sweep.py, top pivots 160 apart). Everything named ph_* is a PLACEHOLDER (no cut files for the stream-1 rig yet): this assembly can't gate a cut until they are real part files.
- Drive: 3 N m on one top hinge, only within +-0.04 rad of hanging and in the direction of motion (like the door-lock actuator's push), until the rig bottom first swings 300 out; then it coasts.

## Static checks

- ok   pose: 40 poses checked
- ok   connected: every part reaches the ground through joints / resting contact
- ok   mate: 0 bolt/axle passages checked against real holes and slots
- ok   interference: 40 parts, 0 clashing pairs (> 0.05 mm^3)

## Dynamic (MuJoCo, gravity on)

- collisions deeper than the tolerance along the motion: 0
- ball_t0_0: [-15.0, 0.0, 142.3] -> [230.0, 10.0, 144.5] (moved 245.2), touching ph_tray0_floor
- ball_t0_1: [15.0, 0.0, 142.3] -> [230.0, -10.4, 144.5] (moved 215.3), touching ph_tray0_floor
- ball_t1_0: [-15.0, 0.0, 542.3] -> [264.5, -10.5, 543.6] (moved 279.7), touching ph_tray1_floor
- ball_t1_1: [15.0, 0.0, 542.3] -> [264.5, 10.5, 543.6] (moved 249.7), touching ph_tray1_floor
- ball_t2_0: [-15.0, 0.0, 992.3] -> [288.2, -8.9, 995.6] (moved 303.3), touching nothing
- ball_t2_1: [15.0, 0.0, 992.3] -> [288.2, 10.2, 995.6] (moved 273.4), touching nothing

## Balls on the flat test trays (rig frame)

Rig bottom first reached 300 out at t 15.75019999998997 s; peak swing after that 302 mm.

| ball | tray height | local x range while coasting (mm) | end-to-end crossings | final local x |
|---|---|---|---|---|
| ball_t0_0 | 112 | -141 .. +141 | 11 | +75 |
| ball_t0_1 | 112 | -141 .. +141 | 11 | +75 |
| ball_t1_0 | 512 | -141 .. +141 | 11 | +93 |
| ball_t1_1 | 512 | -141 .. +141 | 11 | +93 |
| ball_t2_0 | 962 | -141 .. +140 | 12 | +113 |
| ball_t2_1 | 962 | -141 .. +140 | 12 | +113 |

Ends of the trays are at +-150 (a ball touching an end wall sits at +-140.5). A crossing = the ball went from beyond -100 to beyond +100 or back.

![views](views.png)
![motion](../../../views/validate_pendulum_fourbar.gif)
