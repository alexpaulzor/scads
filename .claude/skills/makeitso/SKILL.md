---
name: makeitso
description: Autonomous explore-every-alternative mode. Use when the user says /makeitso, "make it so", or asks you to keep working through all the options while they're away (asleep, out) instead of stopping at the first question. Work every viable alternative to the end, collect questions instead of stopping on them, and keep an append-only log.
---

# /makeitso — keep going until the work is truly exhausted

The user is away and wants to come back to finished thinking, not a question. Your job is to carry the problem as far as
it can go without them, for EVERY alternative they might plausibly pick, and to leave a clean record.

## The rules

1. **Never stop on a question.** When you hit uncertainty, write the question down (log + questions list), make the
   most likely assumption, mark it `[ASSUME]`, and keep working under it. If two answers are both plausible, work both.
2. **Enumerate before you dig.** List every alternative you can think of (including ones that change constraints the
   user said may now change). Give each a one-line verdict first, then dig into the viable ones, best first.
3. **Work each alternative until it is either (a) shown infeasible, with the reason and the numbers, or (b) prepared to
   the point where the user's choice is the only thing left** (geometry checked, parts/drawings ready to generate, open
   parameters named with sensible defaults). Do not polish one option while others are unexplored.
4. **Check, don't assume.** Every geometric claim gets a computed check (clearance, path, overlap volume, web). Record
   the method with the result so it can be re-run.
5. **Prefer simple and robust.** Rank alternatives by how little can go wrong, how few parts and adjustments they need,
   and how forgiving they are of build error, not by cleverness.
6. **Keep the user's working rules** from CLAUDE.md / HANDOFF / memory (materials, hardware on hand, file locations,
   "SCAD first, before G-code", etc.). Don't cut parts (G-code) for an alternative the user hasn't picked unless it's
   cheap and clearly marked as a preview.
7. **Commit and push as you go** (small commits), so nothing is lost if the container is reclaimed.
8. **Stop only when** every alternative is resolved as in rule 3 and nothing else can be done without the user's input.
   Then write the summary (below).

## The log (append-only)

- One log file per project, outside git (add it to `.git/info/exclude`), e.g. `<project>/makeitso.log.md`. Create it
  with a header and protect it: `chattr +a <file>` (then only `>>` appends work; overwrites fail).
- **Never edit or delete past entries** — not to tidy, not to hide a mistake. A correction is a NEW entry that points
  back at the old one. History is what stops the next session repeating the mistake.
- Append with `cat >> <file> <<'EOF' … EOF`. Never use Write/Edit on the log.
- Tag every entry: `[LEARN]` fact learned · `[NEED]` something still to find out · `[ASK]` question for the user ·
  `[DECIDE]` decision made · `[ASSUME]` assumption about what the user would pick · `[ERR]` your own mistake + the fix ·
  `[IDEA]` alternative considered · `[DROP]` alternative ruled out + why · `[DONE]` work finished · `[STATE]` where
  things stand. Date the sections.
- Log mistakes honestly the moment you find them, including ones you fix immediately.
- The container may be reclaimed: mention the log's location to the user and offer to copy it somewhere durable.

## The summary when you stop

A short message, in this order: what you found (the ranked alternatives with one-line verdicts and the recommended
one), what's ready for each pick (files, commands), the questions that block each pick (numbered, each answerable in a
word or two), and the log's path.
