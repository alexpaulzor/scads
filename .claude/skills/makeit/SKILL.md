---
name: makeit
description: Turn a discussed idea into a physical part, ready to cut. Use when the user says /makeit <thing>. Covers the whole loop: ask up-front questions, sketch, design, simulate, red-team, revise until the red team agrees, then deliver every useful artifact at once (part PNGs, plate layouts with sizes and cut times, SCAD, stills, animations, sims, G-code) plus a ruthless report of what's unresolved. Differs from /makeitso, which grants broad autonomy; /makeit is about making one physical thing.
---

# /makeit: idea → cuttable, checked part

## 0. Questions first, fast
- Read the project rules (CLAUDE.md, `marbles/clock/HANDOFF.md` "Rules for every stream", PARAMS.md) before anything.
- In the FIRST reply, list every question whose answer changes the design: dimensions of things the user owns, choices between real alternatives, anything you'd otherwise guess.
  - Each question must be answerable in a word or two, with your recommended default.
  - Ask them together (AskUserQuestion), then wait.
  - Never ask for measurements of adjustable things, or about specs the user has said not to ask about.
- If the request rests on a premise to check ("only if it's better than X"), say how you'll test it, and test it BEFORE designing parts.
- After this round, don't expect the user again until the artifacts are ready. Post a progress line at least every 5 minutes.

## 1. Loop until the red team agrees
1. Sketch: the concept with the key numbers, as a quick PNG.
2. Design: parametric geometry (python/shapely parts → `quickplate.save_part`, or SCAD), with a `checks()` that computes every claim: clearances, wood thickness, fits, hole sizes per the rules.
3. Simulate where the physics is uncertain (MuJoCo, kinematics). Use existing models; build a new one only when the question needs it.
4. Red team: a fresh agent with NO trust in your claims. It gets the files and the user's requirements, not your conclusions. It must reproduce every number and look for failure modes.
5. Revise and repeat. Stop when the red team has no open objections, OR when what's left is a short list of questions only the user can answer.
- Log every decision, mistake and red-team finding in the project's append-only log.

## 2. G-code
- Still iterating: ONE file per distinct part (a la carte).
- Committed production run: pack the stock tightly, AND spread the duplicates across the sheets, so the first sheet already holds one of everything needed for a fit test.
- File names ≤ 40 characters. Cut times come from `ala_carte.cut_time`.

## 3. Deliver everything at once
Only artifacts that are real and checked. Never filler. Omit what a blocker prevented, and say why.
- PNG of the parts (dimensions, holes);
- PNG of each plate layout (outer size + estimated cut time);
- SCAD model; the python model if one exists (don't invent one just for this);
- stills of the key details;
- animations: the whole apparatus through its cycle, plus close-ups of the key moments (hand-offs, strip, contact);
- sim results/plots; G-code;
- the REPORT: what was made, then an honest, ruthless list of unresolved problems, red-team flags and questions, each with its consequence.

## Rules
- Refuse or ask rather than guess. A confident wrong part is worse than a question.
- Follow the user's part rules (holes exact, mount holes at corners/midpoints, beams as interfaces, no fiddly walls, no glued bearings).
- Commit and push as you go.
