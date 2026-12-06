# W receipt — F4 decisions applied to workplans/ (branch claude/serene-allen-dx8w3e)

(head; appended as work proceeds)

## Progress log (per decision, hunks by file/anchor)
- D-5 APPLIED: v13_part5 lines 138-263 deleted (second B45 copy; `diff` of 18-133 vs 144-259 IDENTICAL, Words para identical). B45 keeps 2 STOP rows (table row + boundary row), same as B43/B47 pre-existing; not changed.
- D-1 APPLIED: v13_part5 SERIAL EDGES, REQUIREMENT, table row, B45.01 heading, content-pass paragraph after the cells table, HASH MOVERS, PARALLEL, COST, LANDS IT; v13 head §8 M3 risk para (i), §3.3 table new R-05.b row (h).
- D-12 APPLIED (no cycle: B42.08 gates only on landed B15): v13_part2 (SERIAL EDGES note, PARALLEL, EST 4.4 h, table rows B42.04/.05/.08/.99, B42.08 block, B42.04 PARALLEL, B42.99 movers, RE-PIN, two `_part42_cont.md:74` cites); v12_part42 (row B39.23 POINTER, BATCH GATE movers, EXPECTED RED, RE-PIN); v12_part42_cont (block deleted; B39.99 list/WHERE/(4)); v12_part39_cont B31.20 GATE; v12_part2_cont3 census row 514; v13 head §2.1 counts, §2.2 B31.20 row, §6 item 6; v12_part2 §5 B42 row, hash-mover S21 row, §1.3 B39 hash.
- D-11, D-7 APPLIED: v13 head §6 items 7, 8.
- D-2 APPLIED incl. revoke clause (H-207 cite holds "(A) ... a computed `revoke` is NOT driven", hole_register.yaml:4596): v13 head §3.2. P1 pending.
- D-6 APPLIED: v13 head §4 (2); v12_part2 §5 serial-edge line.
- D-10 APPLIED: v13 head §2.1 para (+0.9 h clause struck), §4 simulation para + table makespans → —, chain para, Reading, §6 item 4. "(D-16)" cross-ref dropped from the chain sentence (F4-internal label).
- D-16 APPLIED (partial EST): v12_part42 new B39a block + B39a.99 + STOP row; B39 head GATEs, REQUIREMENT, table POINTER rows, SERIAL EDGES/PARALLEL ITEMS, B39.10 CASES line, B39.11/.12 DEPENDS ON; v12_part43 GATE, REQUIREMENT, B40.01 row + DEPENDS ON, PARALLEL, RE-BASE, B39a close refs; v12_part43_cont re-pin ref; v13 head M5 row, §4 item 1 lane order, (6), "Six facts"; v12_part2 §1.3 rows; v12_part2_cont2 §10 M5 row; v12_part2_cont census rows. SKIPPED: B39 head EST (text reads 19 h, not 17.7).
- D-19 APPLIED: v13 head §4 (5).
- D-22 APPLIED: v13 head after V13-7 table.
- D-31 (§3.2 paragraph) APPLIED; p32 pending.
- D-33/D-34 head parts APPLIED (§3.1 row, §6 item 3); v13_part2 :38, :129 APPLIED.

## Diffstat (git diff --stat --cached)
 workplans/valoria_master_workplan_v12_part2.md     |  11 +-
 .../valoria_master_workplan_v12_part27_cont.md     |  10 +-
 workplans/valoria_master_workplan_v12_part28.md    |   8 +-
 .../valoria_master_workplan_v12_part28_cont.md     |  12 +-
 .../valoria_master_workplan_v12_part2_cont.md      |   8 +-
 .../valoria_master_workplan_v12_part2_cont2.md     |   2 +-
 .../valoria_master_workplan_v12_part2_cont3.md     |   2 +-
 .../valoria_master_workplan_v12_part30_cont.md     |  22 ++--
 workplans/valoria_master_workplan_v12_part32.md    |   4 +-
 workplans/valoria_master_workplan_v12_part33.md    |   5 +-
 .../valoria_master_workplan_v12_part33_cont.md     |   4 +-
 .../valoria_master_workplan_v12_part39_cont.md     |   6 +-
 workplans/valoria_master_workplan_v12_part42.md    |  60 +++++++--
 .../valoria_master_workplan_v12_part42_cont.md     |  19 +--
 workplans/valoria_master_workplan_v12_part43.md    |  17 +--
 .../valoria_master_workplan_v12_part43_cont.md     |   2 +-
 workplans/valoria_master_workplan_v12_part44.md    |   4 +-
 .../valoria_master_workplan_v12_part44_cont2.md    |   2 +-
 workplans/valoria_master_workplan_v13.md           |  73 ++++++++---
 workplans/valoria_master_workplan_v13_part1.md     |  18 +--
 workplans/valoria_master_workplan_v13_part2.md     |  45 +++++--
 workplans/valoria_master_workplan_v13_part5.md     | 142 ++-------------------
 22 files changed, 212 insertions(+), 264 deletions(-)

## Remaining decisions applied (hunks)
- D-4 APPLIED: v12_part27_cont B19.71 INSTRUCTION launch sentence; v12_part32 B37.15 new RE-RUN RULE line after DEPENDS ON.
- D-8 APPLIED: v12_part27_cont B19.68 step 3 (g), WHERE, TESTS (quoted sentence), DEPENDS ON (test_friction.py absent; FORK row restructure_ledger.md:3559 confirmed).
- D-9 APPLIED: v12_part28 B12c.01 INSTRUCTION census parenthesis, WHERE, GATE, DEPENDS ON.
- D-23 APPLIED: v12_part32 B37.04 LEAST CODE line (before COST).
- D-24 APPLIED: v12_part33_cont B22.33 GATE readings (i)/(ii), WHERE (weights()/fit lines confirmed mass_battle.py:311-312, :247-248).
- D-25 APPLIED: v12_part28_cont B12c.28 step 3 run(...), WHERE (+scenarios.py), DEPENDS ON (+B11); B12c.29 INSTRUCTION (1)(2) marked done, WHERE, FALSIFIER.
- D-26 APPLIED: v12_part30_cont batch DIALS line, B25.04 SOURCE/step 2/WHERE/TESTS/CONTROL, B25.05 INSTRUCTION/WHERE/CONTROL, B25.99 FALSIFIER (0 engine hits confirmed).
- D-27 APPLIED: v12_part33 B22.20 RE-BASE line; v12_part30_cont B25.15 step 5 append.
- D-28 APPLIED: v12_part33 B22.04 step 1 and step 5 parenthesis; v12_part39_cont :51 and :240.
- D-31 PARTIAL: v12_part32 B37.10 step 4 reading; v13 head §3.2 paragraph. SKIPPED the B98-row copies: part 2 §4 rows 36/38/39 are season_terms / hunger_loss+famine_loss / regrow_seasons (B98.30, B98.31, BLOCKED) — none confirmed to vacate a seat.
- D-3 APPLIED: v12_part44 B98.07 step 1, B98.14 step 1; B98.99 step 3 (found in v12_part44_cont2.md, not cont3).
- D-33 APPLIED: v13_part1 B47.03 heading+table row, SOURCE line, item 5, WHERE (+pc ledger); consequential FALSIFIER count and LANDS IT; v13_part2 :38, :129; head §3.1, §6.3.
- D-34 APPLIED: v13_part1 item 3; head §3.1, §6.3 (granary_seasons H-527, larder_walk H-528, world_q._larder_order confirmed).
- D-14 APPLIED as "V13 §2.4" (head already has a §2.3, "B44 is two batches"; a second §2.3 would collide).

## Consequential edits (same fact, other copy; not new decisions)
v13_part2 two `_part42_cont.md:74` cites → B42.08; B42 RE-PIN/.99 mover lists; v12_part42 BATCH GATE movers, EXPECTED RED, RE-PIN (B39.23 out); B39 SERIAL EDGES / PARALLEL ITEMS; v12_part42_cont B39.99 WHERE and (4); v12_part43 RE-PIN, closing-SHA list, B39a close refs; v12_part43_cont re-pin ref; v12_part2 §1.3 B39 hash+after list, B40 after list, §5 B42 row, S21 hash-mover row; v13_part1 FALSIFIER/LANDS IT counts; v13 head "Six facts".

## Left as found (outside F4's decisions; for the orchestrator)
B39 UNDECIDED (4) still narrates B39.23's placement in B39; B39.12 NAMES "build_realm as B39.01"; head §8 holds back "the choice of §6.4 to §6.7" though 6, 7 are now closed; B98.99 re-pins "against B40's close"; part 2 :76 step row; B45/B43/B47 each carry 2 STOP rows (table row + boundary row, deleted together at expunge).
