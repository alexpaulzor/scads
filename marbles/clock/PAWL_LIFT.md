# Pawl lift: concept (2026-12-17)

Two lanes; M (the centre 2020) moves against F (the two side 2020s), as now. Gravity pawls carry the balls: every
swing cycle lifts one ball per lane by one 30 mm position. There's no hop, no tilt and no hole alignment.

- Geometry and checks: `pawl_lift_geom.py`. It writes `pawl_lift_params.scad` and `views/pawl_lift_cycle.png`.
- Model: `pawl_lift.scad` (test section: 4 lift positions, entry and exit).
- Renders: `pawl_lift_render.py` writes `views/pawl_lift_*.png` and `views/pawl_lift_sheet.png`.

## Layout

- **Beams:** M at x −10..10, y −10..10. F at |x| 30..50, y 0..20 (the same stagger as now).
- **Lanes:** the two 20 mm gaps between M's side faces and F's inner faces, centred at x ±20.
- **M's wall (front):** three full‑width plates on M's front face, 71.8 wide: face, pin, back.
- **F's wall (back):** three liners between the F beams, behind M (2.11 clear of M's back face), on a 100‑wide backing
  bolted to F's back faces. Lane depth is 22.11.
- **Every ball leans on M's front plates** (ball centre y −0.475).
- **Pawls reach past the ball's centre line.** A ball sitting on one needs no back wall, so the entry and exit can be
  open at the back.
  - M's pawls sit at |x| 26.5 (the lane's outer side). A ball on one sits in M's own corner, against M's side face and
    front plates, so it moves with M and doesn't rub.
  - F's pawls sit at |x| 13.5 (the inner side). The two sets never meet.
- **Pawls:** ply3, arm 16.5 from the pin, on 14ga (2.05) galvanized pins.
  - The pin lies in a channel in the pin layer, trapped by the layers either side.
  - At rest a pawl sits at 14.9° on the bottom of its slot in the face layer, so a ball's weight goes into the wood.
  - The slots let it open to 88°. Gravity closes it: about 0.02 g of ply, so almost no energy is lost per pass.

## The numbers (from `pawl_lift_geom.py`)

| | Value |
|---|---|
| M's pawl tips | 30k + 15.4 + s (F's at 30k) |
| Stroke window, with 3 mm clearance at every hand‑off | **36.4 – 43.4** (target 40) |
| A pawl must open to (ball going by) | F 64°, M 75° (slots allow 88°) |
| Ball's support angle on a pawl tip (45° max) | M 39°, F 36° |
| Gravity lever that closes a fully opened pawl | F 2.8 mm, M 1.7 mm |

- **Correction:** yesterday I estimated the stroke window at 36–54. It's 36.4–43.4: the pawl's body, not just its tip,
  limits the top end.
- The current drive gives 34, so the link's offset e has to go up for about 40 (calculator).

## Entry and exit

- **Entry:** a ramp per lane comes in from the back, under F's liners (bottom edge at z 20, about 1 mm over a passing
  ball), sloped 8°.
  - It ends in a floor under the waiting ball, which leans on M's plates.
  - The floor stops short of M's pawl path (x 24.6), so M's lowest pawl comes up beside it and lifts the ball.
  - One ball per cycle: the next one can't get in until the last one has gone up.
- **Exit:**
  - Above F's liners (top at 110), a fixed deflector (ribs, 45° lower edge) pushes the top ball back off its M pawl.
  - The ball drops onto a shelf over the liners and rolls out the back.
  - Only drawn, not checked yet.

## Open

- **Swing direction:** the pawls pivot about x. A swing in y, front to back, tilts gravity against an opened pawl; at
  14° tilt M's closing lever drops to about 0.1 mm, against about 0.3 of pin friction.
  - A swing in x, sideways in the plane of M and F, doesn't affect them.
  - At the current 45° turn it's half of that.
  - So swing sideways, or check the return speed on the test section.
- **M's guide:** the sieves' edges in the T‑slots used to guide M; nothing in the slots does now. The guide rod alone
  holds M, and the lanes give ±0.5 in x.
- **Exit:** the deflector, the shelf, and when the ball leaves in the stroke.
- **Not cut:** no G‑code until the design is agreed.
