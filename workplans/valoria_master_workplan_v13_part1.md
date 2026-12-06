# Workplan v13 — part 1: Batch B47-plan-repair (lane IN)

## Status: RATIFIED, ED-IN-0406 (adopted 2026-12-05 on Jordan's instruction "adopt v13 as the active plan"; ED-1094; what the head holds back is its §8). Reference; resolves nothing at runtime (CLAUDE.md §0.05).

What this batch is: the five repairs that are **data, ledger rows and plan text** — no game behaviour moves. It builds almost nothing: four of its six positions edit a row, a pointer or a file's existence; one ships one value at its control (`rival_precedence`), which is a no-op in the realm. It has no gate. B43 and B44w read B47.07's table, so each carries `GATE: Batch B47-plan-repair`; every other batch is beside it. It merges first in its step.

---

## Batch B47-plan-repair · lane IN · wave W? · step S? · HASH EQUAL

GATE: none (record only); closes on the boundary row
SERIAL EDGES: B47.01 edits eight rows (H-314, H-132, H-140, H-164, H-119, H-124, H-217, H-56) of `engine/season/hole_register.yaml` that no other open batch edits (B43 owns H-92, H-101, H-10, H-70, H-330; B44 owns H-171 (whole), H-191, H-198, H-224, H-492, H-494, H-497, H-498; B42 and B45 own none of B47.01's rows); the two edits to `references/restructure_ledger.md` (B47.06) and `CURRENT.md` (B47.05) are the only ones either file takes from this batch.
PARALLEL ITEMS: B47.01 ‖ B47.03 ‖ B47.04; B47.02, B47.05, B47.06 and B47.07 are built alone (each edits one file the others do not: held table in `…_part2_cont2.md`; `CURRENT.md`; `…_part10.md` + `restructure_ledger.md`)
REQUIREMENT: none (record, ledger and plan text; no conjunct of THE NINE reads this batch)
DIALS AT CONTROL: B47.04 ships `rival_precedence` at `hash`, the value a no-op in the realm, with its swept arm `draw` (the value the plan took); who sets it: this item; target reading: the realm hash equal at seeds 0, 1, 2 over two seasons
UNDECIDED: (1) B47.04 takes `hash` over amending Layer 1 for the thing keys (the ladder's step 5, and CLAUDE.md §0.05: "a spec that binds code is not edited to match the code that violates it"); `draw` was the ratified plan's pick (B08 UNDECIDED (3)); the text takes `hash`, the reading that changes nothing observable and edits no Layer 1 file, `[ASSUMPTION; medium; Jordan to correct; revert: rival_precedence draw]`. (2) ED-IN-0405's second call (keep, revert 715f5f5 and the `hangs_on` pieces of 44cdf60, or restore SEQ edit 4's subject-only rule) is NOT taken: it survives the ladder (a live mechanism with no game-reachable writer against a deletion; the realm is unchanged either way) and stays `needs_jordan` (B47.03).
COST: 7 positions and `.99`; est. 5.7 h by v12's formula (0.4 h × 8 positions + 2.5 h; the items are small, so it is an upper bound) (Sonnet for B47.01, .02, .03, .06; Opus for B47.05's disposition and B47.04's reading)
IDS: no id minted (B47.03 appends rows under existing ids; the last row of an id is its current state)
IN-FLIGHT ROW: `registers/handoffs/HANDOFF_IN.md`, Open table
C(B47): `references/id_reservations.yaml` (read, not edited); `engine/season/hole_register.yaml`; `registers/editorial_ledger_in.jsonl`, `…_se.jsonl`, `…_pc.jsonl`; `CURRENT.md`; `architecture/PLAN.md`; `workplans/valoria_master_workplan_v12_part2_cont2.md` §8; `workplans/valoria_master_workplan_v12_part10.md`

| pos | item | source | state | hash | gates on |
|---|---|---|---|---|---|
| B47.01 | register rows whose text the code has outrun | review A, B | BUILD | EQUAL | none |
| B47.02 | the held table: triggers that fired, rows whose waiting item left | review D (c) | BUILD | EQUAL | none |
| B47.03 | ledger rows answerable without Jordan; the one that is not | review D (d) | BUILD | EQUAL | none |
| B47.04 | `rival_precedence` ships `hash` | ED-IN-0405 (1) | CONTENT | EQUAL | B47.03 |
| B47.05 | `CURRENT.md`'s dangling pointer; `architecture/PLAN.md`'s disposition | review D (e) | READING, then BUILD | EQUAL | none |
| B47.06 | `…_part10.md` holds no batch | review D (f2); head §2 rule 2 | BUILD | EQUAL | none |
| B47.07 | the funnel: formed, offered and never attempted — one reading for every lane | reviews C, D; B42.07, B43.04, B44.04 | READING | EQUAL | none |
| B47.99 | close readings | — | BUILD | EQUAL | B47.01–.07 |
| STOP. Batch B47-plan-repair closes here | | | | | |

---

### B47.01 — the register rows whose text the code has outrun (eight) · review A, B · BUILD · HASH EQUAL
- SOURCE: reviewers A and B opened each row's `hole:`/`cite:` against the call site (table below; each `file:line` is the observation). No row's grade, default or sweep changes; each gains one closing sentence in the form the register already uses ("CLOSED IN CODE BY <batch> (`<file:line>`)", as H-138's and H-141's cites do) or has a stale clause corrected.
- ADVANCES: nothing of THE NINE; the register stops reporting closed work as open (R-rules of `register --check` read the shape, not the prose).
- INSTRUCTION — one edit per row, text only (`hole_register.yaml`, key `rows`, by `id`):

  | row | what the text says | what the tree shows | edit |
  |---|---|---|---|
  | H-314 | a partial find closes the trail to a later, better one | `engine/season/epistemic.py:270-295` `holds_trail` is True only when the finder holds the hand (B11.61); `engine/season/tests/test_fi03_trail.py:321` `test_a_partial_find_leaves_the_hand_to_a_later_better_one` pins the fix; the test the row names no longer exists | append "CLOSED IN CODE BY B11.61"; strike "[INTENT UNDETERMINED]" |
  | H-132 | "UNRULED … Left for Jordan" | `engine/season/loop/predicates.py:496-506` refuses a reduction as a revocation (B21.69, A-105) | append CLOSED IN CODE BY B21.69 |
  | H-140 | open | `engine/season/loop/effects_migration.py:64-71` "A MOVE TO WHERE THE MOVER STANDS IS NO JOURNEY … return NO_CHANGE" (B12a.15) | append CLOSED IN CODE BY B12a.15 |
  | H-164 | the capability-rate identity (no f(degree)) | `engine/season/loop/effects_economy.py:120-134` multiplies by `task_share(res.degree)` (B07.02) | narrow: the f(degree) half is closed; what stays is the unbuilt `share` sweep |
  | H-119 | typed outcome open | `engine/season/seam/wrappers/combat.py:9` "No winner crosses … (B14.01)" | append CLOSED IN CODE BY B14.01 |
  | H-124 | recipe `sweep('scenes_per_round', 5)` | `engine/season/data/fixtures.py:620` `scenes_per_lap=1`; the old key raises `Ungraded` | the recipe reads `scenes_per_lap` |
  | H-217 | head "NOT SEEDED" | its own cite: closed by B21c.02 (re-recorded at B21c.02, retired at the batch's close) | rewrite the head to the closed state |
  | H-56 | "re-opens at B30-mb-nested" | `grep -n 'H-56' workplans/valoria_master_workplan_v12_part37_cont.md` finds nothing; B30.02 nests a module entry under `contest_max_depth` and re-runs no DELIBERATE | "dormant until a contest re-runs DELIBERATE; no batch carries it" |
- LEAST CODE: option (3), edit the owner in place: eight strings in one file; no code, no new row. The alternative (a script that closes rows from commit subjects) is rejected: a tool that reads prose to decide a fact is the §0.05 inversion, and the ten edits are the whole job.
- LAYER: Layer 0 data surface (`hole_register.yaml` is read by the corpus grader, not the loop; CLAUDE.md §3); no `04` row binds a register's prose; no seam, import or Key substrate.
- PARALLEL: with B47.03 and B47.04 (disjoint files); with every other batch (no other open batch edits these eight rows, SERIAL EDGES above).
- WHERE: `engine/season/hole_register.yaml` (the eight `id:` rows above).
- TESTS: none new. `python -m engine.season.harness.register --check` before and after: each rule's violation count equal or lower (the register's own check; recorded in the commit body).
- FALSIFIER and CONTROL: the after-count of `register --check` is not higher on any rule; and `git diff --stat` shows `hole_register.yaml` only. Control: the same command run on the parent commit. A grade, `default:` or `sweep:` cell changing is a defect and reverts the item (P8).
- GATE: `python -m engine.season.harness.register --check` → violations ≤ the parent's per rule; `python tools/validate_ed_citations.py` → exit 0.
- HASH MOVERS: none (EQUAL; the register is not an input to the realm hash).
- DEPENDS ON: none.
- COST and TIER: 0.5 h, Sonnet.
- LANDS IT: `[editorial] B47.01: eight register rows say what the tree says`.

### B47.02 — the held table: triggers that fired, rows whose waiting item left · review D (c) · BUILD · HASH EQUAL
- SOURCE: `workplans/valoria_master_workplan_v12_part2_cont2.md` §8's own rule: "a trigger that fires makes an item of the batch that fired it, or `STOPPED` if that batch has closed". Reviewer D checked each against the tree; the evidence column is its command or commit.
- INSTRUCTION — each row's `could fire at` cell is rewritten as below; no row's *trigger* text changes (it stays the record of what was waited for).

  | row | id | evidence the trigger fired / the waiting item left | disposition |
  |---|---|---|---|
  | 46 | PC-22 | B16 (`96f90bbc8`, `8c4741c59`) and B18 (`5daf448d7`) landed; `grep -l PC-22 workplans/valoria_master_workplan_v12_part*.md` → nothing | `STOPPED (B16 and B18 closed without it)` |
  | 70 | CR-93's build | B10.51 landed (`8161c473d`); BA1, B08, B21b and B24 edited `decision/` since; only B10.28's premise piece of CR-93 is in `decision/choose.py:66,812` | `STOPPED (the next batches editing decision/ closed without it)` |
  | 71 | CR-95's build | B10.52 (`574a6ff6a`), B15/B16 (combat half) and B24 (social half) landed | `STOPPED` |
  | 72 | CL-PERSON risk/horizon terms | B10.53 (`b227e3457`) landed; later `decision/` batches closed | `STOPPED` |
  | 79 | CR-38's build | B21c landed (`441d779c8`); the first FA batch opened after it was B21d, closed (`ad84aab31`) without it; B23 holds A-76's interim bench `parliament_sits` | `STOPPED (B21d closed without it)`; B43 writes the one-paragraph disposition |
  | 80 | CR-39 | waits on row 79 | `waits on a STOPPED row` |
  | 55, 56, 57, 58, 64, 65, 67 | carriers whose waiting item was in B16, B04, B24, B09, B11, B21b, B21b | each of those batches has closed and left the plan; the row still lists it as "could fire at" | `STOPPED (<batch> closed without carrying it)` — or re-homed to the one open batch whose items name the carrier, if `git grep -n <carrier>` finds one |
  | 4, 6 | DEF-10, REM-30 | marked closed in their own rows | delete (spent) |
  | 2, 44 | IN-18, G-03 | "could fire at B11"; B11 landed and no reading was recorded | IN-18 `STOPPED (B11 closed with no M0e reading recorded)`; G-03 stays (B26.11 cites it) |
- LEAST CODE: option (2): the plan's own rule applied; no code. A `STOPPED` row is not a drop: the trigger text and the design it points at remain, and `STOPPED` is the state the head already defines.
- LAYER: Layer 0 (the plan). Nothing here is read by the game.
- PARALLEL: alone (the one file); beside every other batch.
- WHERE: `workplans/valoria_master_workplan_v12_part2_cont2.md` §8 (rows named).
- TESTS: none.
- FALSIFIER and CONTROL: for each row marked `STOPPED`, `git grep -n '<id>' -- workplans/` finds no remaining item that names it as built (a row that does keeps its trigger and is not stopped); control: the three rows the reviewer found NOT fired (B19.16, B33.30, B27.17) are untouched.
- GATE: the grep above → no contradicting hit; `git diff --stat` → one file.
- HASH MOVERS: none. DEPENDS ON: none. COST and TIER: 0.4 h, Sonnet. LANDS IT: `[editorial] B47.02: held-table rows read STOPPED where the rule says so`.

### B47.03 — ledger rows answerable without Jordan; the one that is not · review D (d) · BUILD · HASH EQUAL
- SOURCE: `registers/editorial_ledger*.jsonl`, last row per id, `needs_jordan: true`: five. Four close by the ladder; ED-IN-0405 (2) stays.
- INSTRUCTION — append, never edit (the ledger is append-only; the last row of an id is its state):
  1. **ED-IN-0351** (2) "is one number, trained skill with the attribute folded in by `max`, the right input?": SUPERSEDED (ladder step 1) — `engine/season/seam/wrappers/pool.py:128-147` `faculty` is `pool_of(governing_score + rank, addends, …)` (A-6, D-U1-08, B05.25) and combat reads `score` and `addends` as two numbers (`combat_input`, B05.57); neither `max` nor one folded number. Row: `status: closed`, `needs_jordan: false`, citing B05.25 and B05.57.
  2. **ED-IN-0403**: the only open ruling, (4)'s slope and spread targets, cites B05.24's ledger row as precedent for an `[ASSUMPTION]` target and head §9's D-19 (a drafted pick ships and is ratified by its batch's merge). Clear the flag (ladder step 4).
  3. **ED-SE-0065**: call (4) is spent — `engine/season/requirements.yaml` R-09.a records "floor `GATE1_VERBS_FLOOR` 9, Jordan ruled 2026-11-20"; call (5) (a guard listing host-side files) is the architecture's (ladder step 5; and it is a guard, which CLAUDE.md §0.1 pt 5 forbids unless load-bearing on the game: it is not); calls (1) and (3) are content under D-19. Call (2) is answered: its feeding-order half is superseded by B12b.39 (shares and a drawn remainder, `world_q._larder_order`); its seed-against-walk half is two shipped settings with their own rows and reverts, `granary_seasons` (H-527) and `larder_walk` (H-528), content under D-19, listed in the PR body; what is left is a measurement, B99's four-season reading (`aperture 4 0`'s larder lines). The row is re-stated closed, `needs_jordan: false`. REOPEN: at B99 a settlement reads `empty` while a seated rung above it holds stock, or the duchy's pool is short at season 4.
  4. **ED-IN-0405** (1): answered by B47.04. (2): stays `needs_jordan: true`, re-stated alone with its three options and what the plan assumes meanwhile (keep).
  5. **ED-PC-0064**: ANSWERED (ladder steps 3, 4). (i) The window is read on the fight it was set on, to a felling: the row says so and both in-tree readers do it (`test_combat_opposed_rule_shape.py`; `scale_census.py`, `HOLD_YIELD`); the test encodes it in code ("the two readings are not the same fight, and neither stands in for the other", CLAUDE.md §0.05). (ii) How often a death-terms duel stops short is `YIELD_OB['death']`, an authored value already Jordan's to correct (`modules/combat/config.py`, IS-PC-B2): listed in the PR body with the live reading (3.39 rounds live, 4.14 held; about a third of death-terms mirror fights end with both alive, the row's reading), D-19. (iii) Cell (7,5) reads 0.7169 and 0.7110 on seed blocks 0–999 and 1000–1999 against a floor of 0.72: the nearer block misses by 0.003 and the blocks differ by 0.006, so the reading does not separate a miss from the floor (CLAUDE.md §0.1 pt 4); no window or threshold is moved; B42.05's control reads the window as shipped. Row: `needs_jordan: false`. REOPEN: Jordan corrects `YIELD_OB['death']`, or a later read puts the cell outside the window by more than the two blocks' spread.
- LEAST CODE: option (2): five ledger rows; no code. Nothing is deleted.
- LAYER: Layer 0 process surface (CLAUDE.md §0.05 clause 4 names the ledgers as surfaces a program legitimately reads); `tools/validate_ed_citations.py` is the check.
- PARALLEL: with B47.01 (disjoint files).
- WHERE: `registers/editorial_ledger_in.jsonl`, `registers/editorial_ledger_se.jsonl`, `registers/editorial_ledger_pc.jsonl`.
- TESTS: none new; `python tools/validate_ed_citations.py`; `python tools/currency_consistency_check.py`.
- FALSIFIER and CONTROL: after the append, the last-row-wins read of `needs_jordan:true` yields exactly ED-IN-0405 (one, down from five); control: the same read on the parent commit yields five.
- GATE: the two tools above → exit 0.
- HASH MOVERS: none. DEPENDS ON: none. COST and TIER: 0.6 h, Sonnet. LANDS IT: `[editorial] B47.03: four needs_jordan rows closed by the ladder, one re-stated`.

### B47.04 — `rival_precedence` ships `hash` · ED-IN-0405 (1) · CONTENT · HASH EQUAL
- SOURCE: ED-IN-0405 (1): `engine/season/data/fixtures.py:600` ships `rival_precedence="draw"`; Layer 1 allows a keyed precedence draw only where several scenes claim one person's round (`04` PART D row 36 `:1065`; L1-A64), says the hash decides who eats when two reach one larder (F.26 `:1227`) and names the order (stratum, actor-hash) at §C.4 `:662`. The ratified plan took `draw` for seats, Records and larders and Layer 1 was not amended for those keys. The row records the realm forms no rivalry group at seeds 0, 1, 2 over two seasons (0, 0, 0).
- ADVANCES: Layer 1 conformance (CLAUDE.md §0.05: change the code, not the spec).
- INSTRUCTION: `rival_precedence="hash"` at `fixtures.py:600`; the comment keeps the line `[ASSUMPTION; medium; Jordan to correct; revert: rival_precedence draw]` and its `[JUSTIFIED: …H-30…]` tag; `draw` stays the swept arm.
- LEAST CODE: option (3), one value in the owner. Rejected: amending Layer 1 to match the code (a spec edited to match its implementation checks nothing; also not this batch's to do: only Jordan amends Layer 1, head §11.2); a new branch (the arm exists).
- LAYER: Layer 2 data (`data/fixtures.py`); `04` §C.4 `:662`, PART D row 36 `:1065`, F.26 `:1227` read; Layer 1 untouched.
- PARALLEL: with B47.01/.03 (distinct file: `fixtures.py` is shared with many batches, one key each: the census's rule is by symbol, `rival_precedence` is B08's alone).
- WHERE: `engine/season/data/fixtures.py` (`rival_precedence`).
- TESTS: the existing `engine/season/tests/test_b08_*` rivalry tests (find with `grep -l rival_precedence engine/season/tests`) run at the shipped value.
- FALSIFIER and CONTROL: `PYTHONHASHSEED=0` `build_realm(s)` then `populated.run(2, s, w=w)` `content_hash()` at s = 0, 1, 2 equal to the parent's (the row's own measurement: no rivalry group forms); the planted-rivalry test (hand-built, from the existing file) passes at both arms. Control: the same hashes with `rival_precedence="draw"`.
- GATE: the three hashes equal; `python tools/export_engine_params.py --check` (or the exporter whose `--check` reads fixtures; `git grep -l fixtures tools/export_*.py`) → exit 0; `python tools/freshness_gate.py` → exit 0.
- HASH MOVERS: none (EQUAL by the row's measurement). If the three hashes differ, the item stops (`STOPS IF`: a rivalry group forms in the realm), is reported, and the value stays `draw`.
- DEPENDS ON: B47.03 (the ledger row is re-stated first so the value's reason is on record). COST and TIER: 0.5 h, Opus (a Layer 1 reading). LANDS IT: `[fix] B47.04: rival_precedence ships hash, the value Layer 1 states`.

### B47.05 — `CURRENT.md`'s dangling pointer; `architecture/PLAN.md`'s disposition · review D (e) · READING, then BUILD · HASH EQUAL
- SOURCE: (a) `CURRENT.md:41` "Decision policy — `decision_policy_v1.md` — DRAFT FOR RULING · ED-IN-0113": the document is quarantined (`.designs/systems/_architecture/reference/decision_policy_v1.md:1` `ARCHIVED-NOT-CANON`); ED-IN-0113 is `closed` in `registers/editorial_ledger_in_archive.jsonl`; its stated purpose (the 94-item `needs_jordan` queue that cannot drain) is answered by CLAUDE.md §0's RULED ladder. (b) `architecture/PLAN.md` (2,097 lines; RATIFIED Layer 1; work items W0–W32): `grep -l 'architecture/PLAN.md' workplans/*.md` → nothing: v12 neither carries nor retires it, alongside "one active plan per lane" (CLAUDE.md §2).
- INSTRUCTION: (1) READING: list the W-items (`grep -n '^#\+ W[0-9]' architecture/PLAN.md`) and for each name its artifact (the file, test or register row it calls for) and whether it exists at HEAD, by `ls`/`git grep`; quote the table. (2) From the reading, by the ladder: **this item never deletes `architecture/PLAN.md`** (RATIFIED Layer 1; a Layer 1 edit is Jordan's, head §11.2). If every W-item is built, superseded or retired and nothing in `architecture/`, `CURRENT.md` or the engine cites the file, the item appends ONE `needs_jordan` ledger row (the `ED-IN-` id at `references/id_reservations.yaml` `next_free` when the item opens) proposing the deletion with the reading's table attached, and the plan assumes the file stays meanwhile; if an item is open, it is carried by its register row or batch (name it) and `CURRENT.md`'s Layer-1 row gains a one-line pointer. (3) Delete `CURRENT.md`'s Decision-policy row; bump `Last reconciled`.
- LEAST CODE: options (1)/(2): the reading is the whole decision; the edit deletes a `CURRENT.md` row and files at most one ledger row. No code, no Layer 1 edit.
- LAYER: `CURRENT.md` is Layer 0 (the agent's pointer index; CLAUDE.md §1 forbids counts and narrative in it); `architecture/PLAN.md` is Layer 1: **deleting a Layer 1 file is Jordan's** (head §11.2 holds Layer 1 edits back), so the item reads, files the row, and stops.
- PARALLEL: alone (edits `CURRENT.md`, which no other open batch edits); beside every other batch.
- WHERE: `CURRENT.md`; `registers/editorial_ledger_in.jsonl` (the one row, if the reading allows).
- TESTS: `python tools/currency_consistency_check.py`; `python tools/freshness_gate.py` (a `canonical_sha__*` pin on PLAN.md would show here).
- FALSIFIER and CONTROL: after the edit, `git grep -n 'decision_policy_v1' -- CURRENT.md references/canonical_sources.yaml registers/mechanics_index.yaml` names nothing, and `architecture/PLAN.md` still exists; control: the parent's output.
- GATE: both tools → exit 0. HASH MOVERS: none. DEPENDS ON: none. COST and TIER: 1.0 h, Opus (the reading). LANDS IT: `[cleanup] B47.05: the decision-policy pointer goes; architecture/PLAN.md is read and a ledger row filed`.

### B47.06 — `…_part10.md` holds no batch · review D (f2); head §2 rule 2 · BUILD · HASH EQUAL
- SOURCE: `workplans/valoria_master_workplan_v12_part10.md:7`: "No batch block is in this file" (B07 expunged); nothing remaining reads it (`git grep -n 'part10\.md' -- workplans` finds only `part10_cont2` cited through `FORK:`); head §2 rule 2: a part left with no batch is deleted in the commit with an exact-file `FORK:` row, and §14 loses its line.
- INSTRUCTION: `git rm workplans/valoria_master_workplan_v12_part10.md`; the `FORK:` row in `references/restructure_ledger.md` (form of the neighbouring rows); head §14 and §"Parts, in reading order" lose the file; before deleting, `git grep -n 'part10\.md'` over the repository and re-point or strike each remaining hit.
- LEAST CODE: option (1), a cut: one file, one ledger row.
- LAYER: Layer 0 plan surface; `references/restructure_ledger.md` is the one parser's input (`tools/pathres.py`, CLAUDE.md §8).
- PARALLEL: alone (`restructure_ledger.md` append).
- WHERE: `workplans/valoria_master_workplan_v12_part10.md`; `references/restructure_ledger.md`; `workplans/valoria_master_workplan_v13.md` (§14).
- TESTS: `python tools/pathres.py workplans/valoria_master_workplan_v12_part10.md` → FORKED (an exact-row lookup via `load_alias_map()`, not the prefix match, CLAUDE.md §8); `python tools/broken_dependency_checker.py` → exit 0.
- FALSIFIER and CONTROL: no file under `workplans/` names `part10.md` after the commit; control: before the commit, the grep finds the head's index line.
- GATE: the two tools → exit 0. HASH MOVERS: none. DEPENDS ON: none. COST and TIER: 0.2 h, Sonnet. LANDS IT: `[cleanup] B47.06: an empty plan part leaves with a FORK row`.

### B47.07 — the funnel: which verbs are formed, offered and never attempted, and why · reviews C, D; B42.07, B43.04, B44.04, B46 · READING · HASH EQUAL
- SOURCE: one signature seen independently in four lanes at `9dd9455b7` (`PYTHONHASHSEED=0 python -m engine.season.harness.aperture <seasons> <seed>`): `move` formed 21, offered 21, attempted 0 and `migrate` 26/26/0 (B44.04's re-measure; `travel.moved` never emitted); `establish`, `confer`, `revoke`, `requisition`, `dispatch`, `convene` and the three writ answers formed, offered, attempted 0 at seeds 0 to 2 (B43's `aperture 2 s` and `governance_spine play`); `march` offered 6, 6, 3 and attempted 0 at seeds 0, 1, 2, with `marshal` un-withheld through `Fixtures.sweep` changing no realm hash (B46's probe); `accept` formed and offered 3 times at seed 1 and never chosen (B42.07). One cause is **measured for `move` and `migrate` only**: B44.04 found their score median −0.044 (max 0.187; `migrate` −0.126) against a top of order of 8.0, ties at 0.0 broken by `_sample_order`'s Gumbel draw at `choice_temperature` 0.05 never put them among the first three, and the persons' `n_scenes` is 1 to 3 for 239 of 387 releases. For the other verbs it is a hypothesis, `[UNVERIFIED]`: three lanes would otherwise each re-derive it, and a repair per lane would be three owners of one fact.
- ADVANCES: R-04.a and R-04.c2 (B43.04's subject), R-05 (`move`, `migrate`), R-04.c4 / R-07.c (`march`), and what H-615 part (2), H-545 and H-168 name.
- INSTRUCTION: one scratch wrapper (run once, **not kept**: no file in the tree) on `engine/season/decision/choose.py::score_order` and `::_sample_order`, over `build_realm(s)` for s = 0, 1, 2, two seasons, recording for every verb with `formed > 0` and `attempted = 0`: its Candidate count, score median and max, its rank median in the person's order, the share of deliberations in which its score ties the top, and the persons' `n_scenes`. Classify each verb as (A) no term of `score_terms` gives it a positive value, (B) scored positive and ranked beyond the person's scene budget, or (C) refused before scoring or by something else. Quote the one table in the commit body.
- LEAST CODE: options (2) and (4): a reading with no code, over `aperture` and the two functions that already exist. **Rejected: a standing "funnel instrument"** (a tool whose subject is the chooser): load-bearing on this process, not on the game or a Jordan decision (CLAUDE.md §0.1 pt 5 forbids the guard; the reading is the whole deliverable).
- LAYER: no edit; `decision/` is read only (`04` §A.2's `decision/` row: it reads `PersonInterior` and the table's declarations, never `World`; the wrapper reads, it does not write).
- PARALLEL: first in the IN lane at W0; B43.04 and B44.04 take its table as their input instead of re-deriving it, so B43 and B44w carry `GATE: Batch B47-plan-repair` (the one edge this reading adds; B47 is 5.7 h by v12's formula, the readings and edits small). Beside every other batch.
- WHERE: none (a reading). TESTS: none.
- FALSIFIER and CONTROL: for each verb, the table's `formed` and `attempted` equal `aperture`'s columns for the same seed and seasons (control: `aperture 2 0`'s `move` row reads formed 26, attempted 0, B44.04's figure); a verb with `attempted > 0` appears in no class.
- GATE: the table is quoted; the control row matches. The classes are inputs, not a design. B43.04 reads the governance verbs' class on its own lane (class (A) → its step 2 (b), a cell or row, content; class (B) → its step 2 (d), one edit at the existing slot reader); B44.04 reads the travel verbs'. Neither waits on the other. `declare`, `march` and `retain` are content and dials (ED-FA-0056 (B)): for them the table is a reading and names no edit. `revoke` is closed by H-207 (A) (`hole_register.yaml` H-207 `cite:`: a computed `revoke` is not driven).
- HASH MOVERS: none. DEPENDS ON: none. COST and TIER: 1.0 h, Opus (a number nobody else reproduces; CLAUDE.md §10). LANDS IT: a `READING` position: its text is copied into the batch's `## Readings` block and no commit of its own (v12 §1).

### B47.99 — close readings · BUILD · HASH EQUAL
- INSTRUCTION: record the EQUAL reading (the three realm hashes of B47.04) in the commit body; no pin is re-recorded (P15). Delete the batch's block, its position table and boundary row, rewrite each remaining `GATE: Batch B47-plan-repair` (B43 and B44w, once they exist) and expunge the in-flight row (head §2).
- GATE: `python -m pytest tests/valoria -k "ledger or currency or freshness" -q -n auto` → pass (the test files that read what this batch touched, CLAUDE.md §0.4 pt 1: `grep -rl 'hole_register\|editorial_ledger\|CURRENT.md' tests/` names them); `register --check` ≤ parent.

| STOP. Batch B47-plan-repair closes here | | | | | |
