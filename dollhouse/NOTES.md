# Victorian dollhouse (1:12)

Aesthetic project for Alex's daughter (3.5) and the family's heirloom furniture. **The clock's part rules do not apply**
(Alex, 2026-12-28): no beams, no 50 mm sizes, glue is OK if it isn't messy. It must look like a house, not a box.

- Built from scratch; joining the store-bought house was dropped. Victorian style (Alex's choice).
- ply3, measured 2.63 mm. Sheets are 300 x 300 mm, 1 mm border. 1:12 confirmed by a 1.5" chair seat.
- Etching gives a finished look quickly (siding, shingles, brick, door panels); paint and layered trim come later.
- Grows in stages: unglued joints with hidden screws, seams under corner boards and floor bands.
- Alex likes the look (2026-12-28); tallest furniture is about 6" (152 mm). Wants to start small, not 25 sheets.
- `concept.py` = the big-picture drawings. `house.py check OUT` = 3D checks + renders; `house.py plate OUT` = cut files.
- Open: old lamp voltages (Alex is bench testing); ply3 fit: slots 2.58 at kerf 0.15 (f144 tests it).

## Nano house 2 (f144, `nano2.py`): tabs carry the screws, turret, table as the floor

f143 was the same house for M3 x 10 with floor plates; superseded, don't cut it. Alex on nano 1 (f142, 2026-12-29):
- Fit is good at slot 2.63, kerf 0.15, "if anything a hair too loose". Every fit-strip slot (2.53-2.68) took the tab. **Now slots 2.58 x 8.95 for a 2.63 x 9 tab.**
- **Screws are M3 x 8** (not 10). They end flush with the nut at nano 1's depth, so **keep the pocket at 3.2-5.7 mm past the shoulder, and end the slot there.**
- **Put the screw through the tab.** A nut slot only holds along the screw, not sideways. The attic, on one corner screw, wobbled.
- **No half walls: the back stays open** in every version. **No bottom floor: the table is the floor.**
- Shingles burned through: each etched line's first 15 mm is etched three times, so short strokes burn. Use few long strokes.

Rules under test:
- One joint everywhere: tab in a closed slot, M3 x 8 down its middle, head spans the slot.
- Walls hang on the floor above. The house's front corners get one low screw each; turret walls only meet floors, so any corner angle works.
- A seam between levels steps across the floor's edge, so each floor is screwed to the level below and the level above.
- The turret bolts on from inside the house with two screws: one into its middle floor, one through the gable into a plain nut.

Build order (29 M3 x 8 + 29 nuts):
1. house_front onto attic_floor, then house_left and house_right (attic screws + one corner screw each).
2. gable_left, gable_right, then roof_front (before the turret, which blocks its right screw).
3. Turret roof: nuts into turret_floor_top's four edge pockets first (the ribs cover them). cap_rib_C from below (2 screws),
   drop on rib B, then rib A (spire), then the six cap faces.
4. turret_180 (doorway), 240, 300, 0 onto turret_floor_top and turret_floor_mid. Leave out turret_180's lower screw.
5. That screw, and the one through gable_right, go in from inside the house.

## Nano house (f142, `nano.py`): the construction test

Alex cut the mini (2026-12-28): tabs a bit loose (kerf 0.10 plus 0.10 mm clearance), and too many parts had nothing to hold them.
**So: no glue on major seams, M3 screws + captive nuts, must come apart and pack flat.** Glue only for small trim and laminating.
f131-f141 use the old fit and glue; **do not cut f133-f141**, they get redone once the nano's rules are proven.

Rules under test:
- Slots are drawn at the true ply thickness (2.63), kerf 0.15, no clearance. Not in the material profile until the fit strip confirms it.
- Screw goes through a 3.00 mm hole into a nut slot in the other part's edge: nut pocket 5.6 x 2.5 mm, 3.2 mm in; screw slot 14 mm deep.
- A wall's top edge has a tongue. The floor above rests on it and screws down into it; the next wall is notched to drop over both.
- Front/side corners interlock with fingers, no screws. The wing screws to the tower wall. The roof is just another level.

Build order (24 M3 screws and nuts):
1. wing_front and wing_pier onto T1_right (screw heads inside the tower). Then T1_floor to T1_right, while the wing's side is still open.
2. T1_left to T1_floor, then T1_front.
3. wing_floor, wing_right, then wing_roof screwed down.
4. T2_floor screwed down into the T1 walls, then T2_left, T2_right, T2_front.
5. attic_floor screwed down into T2_front, gables to the attic floor, roof plates to the gables.

Fit strip: tab slots 2.53 / 2.58 / 2.63 / 2.68 (1-4 marks), nut pockets 5.5 / 5.6 / 5.7 (1-3 marks). The house uses 2.63 and 5.6.

## Cut sets (first round, superseded; ply3; copies of the G-code in `gcode/`, gitignored)

| Set | Files | What |
|---|---|---|
| dh_mini | f131, f132 | whole stage-1 house at 1:48, glued. Small parts: not for a 3-year-old |
| dh_room | f133-f137 | 1:12 parlour = ground floor of the big house's tower |
| dh_roof | f138-f141 | gabled roof cap for the room; stays loose so it lifts off |

**Fit test:** cut f132 first and push the tab of B_floor3 into a slot of A_front (every mini tab is 7 x 2.63, every slot 7.1 x 2.73).

**Mini order:** A_left + A_floor1-3 + middle_stairs; A_front; B_floor1-3 into middle_stairs; B_front; B_right; A_back_frame;
A roofs; B_roof_rib flat against the middle wall; B roofs; crestings in the ridge gaps; A_barge; porch_base, porch_floor, porch_screen,
porch_roof; chimney (3 layers).

**Room order:** left + floor + right_stairs (stairs face inside); front; ceiling drops in from above; band on the front, its upper edge
standing 5 mm proud (it holds the roof in place). The door leaf is loose: tape or fabric hinge, or glue it ajar.

**Roof order:** gable + back_frame into both roof plates; cresting in the ridge gap; barge strips on the front edge. Do not glue to the room.

**Growing it:** the front wall's top edge has two notches behind the band. The next level's front wall (or the gable) drops into them.
The right wall's outside is bare because etching is one-sided and that wall ends up inside the big house.
