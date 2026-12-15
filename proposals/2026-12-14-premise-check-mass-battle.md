# Mass battle: premise-check findings, v15 coverage and a resolution plan

## Status: PROPOSED. Reference, not a mechanism (CLAUDE.md §0.05). Lane MB (cross-cutting items name IN). No ED allocated. A later session collects this with the other premise-check proposals, harmonizes them and folds the survivors into `workplans/valoria_workplan_v15.md`; **this file is deleted in that fold** (CLAUDE.md §0: a record dies when its subject dies).

**Provenance.**
- Findings: a premise-check of mass battle, run by execution on 2026-12-14 against the tree at `1aa0d8a7a` (workplan v15 adopted). Module-scale rows call `modules/mass_battle/massbattle.py::resolve_field` directly; season-scale rows drive a `march` Act through `SeasonDriver`.
- Plan (sections A to G below): written by a Fable planner agent, read-only, with v15, `HANDOFF_MB.md`, the hole register and the MB ledger rows in hand. Filed unedited except this header and the finding key. Nothing in `v15` or the code was edited.
- Spot-checked by the filer: `modules/mass_battle/orchestration.py:826-837` writes `unit._friction` and nothing in `modules/mass_battle/` reads it but the idempotence guard at `:832` (`git grep`, 2026-12-14); `_arc_of` at `:974-987` takes the bearing between the two bodies' contact-cell means, as the plan says. Every other `file:line` below is the planner's, not re-opened by the filer.
- The probe scripts the plan cites live under `/tmp/claude-0/.../scratchpad/` in the session container and are **not durable**. Each instruction block below states the call shape it needs; a Sonnet agent does not depend on them.

**Finding key** (the plan's F1 to F8, from the premise-check):
- F1 held: the season-scale controls (one positive, six negative, causes, determinism, no-act arm) and, at module scale, the 1:1 mirror, morale monotone, bounds.
- F2 the weaker side wins often at module scale (2:1: 22% weaker, n=450; 3:1: 28%, n=150), shipped `max_bouts` 6.
- F3 more commanding persons (more units) beat more troops on the shipped `field_units: person` arm (one person of weight 12 against six of weight 2: attacker 2 of 40).
- F4 with `field_provisioning` on, both sides were fielded 8 whatever the cohorts weighed (planted-realm fixture).
- F5 terrain dominates numbers (uphill at 1:1: defender 93 of 100; walls: 100 of 100).
- F6 `march` is offered 12 to 13 times a run and fires rarely (one fought field in two seeds of three seasons): NOT OBSERVED, not inert.
- F7 the log does not say why the larger force lost; `march` on a person id is refused late.
- F8 not run: terrain types beyond three, training, equipment, leadership, supply, order of battle, cavalry, pursuit.

---

# Mass battle premise-check: coverage by workplan v15 and a resolution plan (PROPOSAL, not folded)

Tree read: `1aa0d8a7a` (v15 adopted). Nothing in the repo was edited. The planner's probes were in `/tmp/claude-0/s/073911686057/scratchpad/planner/` (`p1.py` to `p11.py`, with `.out` files).

## Verdict

v15 already carries most of this: the levy not reaching the field (F4) is B22.36, fields not being fought (F6) is R04.c4's realm line, and the larger side losing (F2) is nominally B19.67/.68. One finding is not carried by any position: **unit count beating troop count (F3)**, and by execution it is also the cause of F2. A body met head-on by two or more enemy bodies is read as struck on its flank or rear, by three separate readers in `modules/mass_battle/orchestration.py`. A side cut into fewer, wider units therefore breaks or bleeds first, whatever its men. Sigma 1.1 friction is not the cause: `_friction` is written at `orchestration.py:826-837` and read by nothing in `modules/` or `engine/`, and `ED-MB-0080`'s last row is closed with no question left for Jordan. The fix is geometry and ownership (no tuned number) and must land in R09.mb **before** B19.67's sweeps, or the calibration is fitted onto the defect. Two questions survive the ladder for Jordan (Section F).

## A. Coverage

| finding | v15 coverage (cite) | does its falsifier observe it? | disposition |
|---|---|---|---|
| F1 held | none needed | n/a | Record as held. One caveat from the planner's runs: the person-arm mirror leans to the defender (6 v 6: attacker 8, defender 17, drawn 5 of 30; with 12 v 12 pooled over the finder's and the planner's runs: attacker 20, defender 40 of 64). `HANDOFF_MB.md:8` already names "an order-of-battle seat effect". Indicative; folded into E1 as a measured read. |
| F2 weaker side wins | R09.mb, B19.67 to .69 (`v15:541`; card falsifier `v15:528`). T-9 exists (`tests/sim/gauge_mb.py:610`, `:928-933`). Partition row 3 is a declared red owned by B19.67/.68 (`HANDOFF_MB.md:8`, `ED-MB-0104`). | Partly. T-9 adds troops by adding **units** (`_spears(k)`, `gauge_mb.py:667-669`), on the order-of-battle path only, so it confounds the two axes and never reads a headcount side. | COVERED as a reading, with the wrong cause. `HANDOFF_MB.md:16` ("Jordan decides sigma 1.1") is stale against `ED-MB-0080`'s last row. Root cause is G1. |
| F3 more units beats more troops | No position. Partition row 1 (`tests/valoria/test_mass_battle_partition.py:82`) is the gate for exactly this and is listed red at `HANDOFF_MB.md:8`, but neither B19.67 (a sweep of levels) nor B19.68 (delete friction) repairs it, and the S-R09 card's falsifiers (`v15:528`) do not list it. H-359 (`hole_register.yaml:6575-6585`) does not record it. | Row 1 observes it at harness scale. Nothing observes it on the season's person arm. | **UNCOVERED.** G1, block E1. |
| F4 cohort mass does not reach the field | R04.c4, B22.36 (`v15:417`; text at `FORK:81e389745:workplans/valoria_master_workplan_v12_part33_cont.md#B22.36`), which already cites the 8 v 8 cap. Store-fed arm and ration units HELD: `v15:626` (§7 item 8), `ED-MB-0103` (open, `needs_jordan: true`). | Yes for the cap (its falsifier: troops still 8 v 8 after the revert). Not for the inversion (a larger defending cohort helping the attacker). | COVERED and HELD. Add one kept test, E4. Do not re-raise `ED-MB-0103`. |
| F5 terrain and walls dominate | Walls at 10:1: partition row 5 (`test_mass_battle_partition.py:173`), declared red, R09.mb. H-308 (`hole_register.yaml:5950-5961`) records the walls step. Uphill and walls at even numbers: no T-row has a terrain scenario (`gauge_mb.py:677-694`). | Row 5 yes. Even-number terrain: nothing. | PARTLY. Two corrections: (a) "0.5 and 1.0 not graded" is a probe artefact, since the wrapper grades by `_walls_dr` = `int(field_walls_dr * fort)` (`seam/wrappers/mass_battle.py:300-303`; `fixtures.py:950` ships 3) and the module probe passed `walls_dr=None`; (b) the season 5:1 row is confounded by F4 (both sides fielded 8). Uphill's size is Jordan's (F-2). Readings in E3. |
| F6 forms, not seen firing | R04.c4: B22.29, .33, .34, S-R04.c4.01, S-R04.c4.03 (`v15:417-421`); realm line at `aperture 2 --seeds 0 1 2`. | Yes. | COVERED. |
| F7a the log does not say why | `FieldReport` carries phases, breaks, flanked flags and named draws (`massbattle.py:770-830`; `effects_combat.py:378-391`). "B20's remainder" is unplaced (`v15:653`). | No. The envelopment-shock morale hit (`battle_loop.py:433-439`) emits no trace event. Seed-0 trace, stand arm off: the attacker's army routs at share 91 with no unit broken, after two hits totalling 6.4 morale. | UNCOVERED, small. E2. |
| F7b `march` on a person | Disclosed in code (`loop/sides.py:110-134`); B22.29 item 6 replaces the inline check. `Declared` is march's ruled deferral band (`verb_table.yaml:1088`). | The finder's own negative control observes the keyed refusal. | No work. "exists:Rung = 1 for a person id" is UNVERIFIED by the planner. |
| F8 not run | Each slice close runs `methodology-close` Phase 1 (`v15:36`). | n/a | Extend the closers' premise lists, E5. No results claimed. |

## B. Root causes

- **G1 (F3; F2's weaker-side wins; row 1 and probably row 3 of the partition gate).** A frontal contact delivered by more than one enemy body is read as a side strike. Three readers, one question:
  1. `orchestration.py:974-987 _arc_of` (feeds the stand draw's flank/rear site, `:1137-1153`). It takes the bearing between the two bodies' contact-cell means, so a diagonal neighbour across a unit boundary reads flank or rear. First bout, head-on lines, 4 seeds: the 3-unit side is read flank 43 and rear 26 of 210; the 6-unit side 20 of 227.
  2. `orchestration.py:283-321 _compute_atom_sides` (`_nearest_face`, feeds the crowding exposure). It bins each contacting body to the nearest face **midpoint**, wrong for a wide shallow body: the wide side reads two or three faces in 544 of 735 pair-reads, the narrow side in 106 of 735.
  3. The envelopment-shock gate (`core/contact_draw.py:241-247`: `fixed_other and angle_mod <= -0.5`): 144 shock rolls for the wide side against 8 for the narrow, over 16 fields.
- **Controls** (12,000 a side, one person of weight 12 against six of weight 2, person arm):

  | arm | result |
  |---|---|
  | shipped | split side wins 22 and 23 of 24, by seat |
  | stand arm off | 24 of 24, both seats |
  | stand off, shock always resisted | 16 of 16, both seats; mean shares 74 v 82 |
  | all three removed (faces forced to front) | 4 / 5 / 1 of 10; shares 77 v 72 (parity) |

  Side arm with stand off and shock resisted: the larger side wins 100 of 100 at 2:1, 3:1 and 5:1 in both seats. So the weaker side's wins today come from these spurious side strikes.
- **Which side is meant.** The code's own notes agree with the ordinary meaning: "a corner met across the struck unit's front rank is struck in front" (`_arc_of`'s docstring); envelopment needs "a SEPARATE detachment on its flank/rear" (`:372-380`); "a force's result does not depend on how many bodies its cells are grouped into" (partition test header). Ladder steps 3 and 5: fix the code, no ruling needed.
- **UNVERIFIED as G1:** the 2:1 to 3:1 dip (real in the finder's `sweep6.out`: weaker side 54 of 300 at 2:1, 102 of 300 at 3:1, pooled over seats); F4's inversion; the mirror's defender lean.
- **G2 (F4, F6, F5's season row):** the levy does not size the field and fields are not fought. Covered by R04.c4.
- **G3 (F5 at module scale):** terrain magnitudes with no reading. Uphill puts both canon A.9 clauses on the attacker's offence (`massbattle.py:723-725`; `contact_draw.py:264-269`), which is faithful to A.9; its size is the seed `contact.levels.terrain_die`.
- **G4 (F7a):** the shock is an untraced draw (`orchestration.py:1356-1362`).
- **G5:** a stale pointer (`HANDOFF_MB.md:16`). Fixed inside E1's commit.

## C. Resolution per group

**G1. Owner: `modules/mass_battle/orchestration.py::_arc_of`**, already declared "the one owner of the unit's arc" (`:1061`).
- Change: `_arc_of` reads the arc in the struck body's own frame, from where the attacker's contact mean stands against the body's whole footprint. `_compute_atom_sides` reads `_arc_of` and `_nearest_face` is deleted (a second owner, CLAUDE.md §8). The shock gate reads the same arc only if a measurement shows it still fires on frontal contact.
- The coupling's formula and its Ob 1 roll (`ED-MB-0075`, last row: "the shipped coupling stands") are not touched. `turn_to_face_aggressors` (`ED-MB-0081`) is not touched. Live float positions only (`ED-MB-0102`).
- Hash: **MOVER (fields)**. Every fought field with a multi-unit side moves, which is every headcount side of 1,000 or more (`massbattle.py:253-265`). The track reads; S-R09's closer re-records field goldens and realm pins (v15 §1.3 (b), (c)).
- Falsifier: partition row 1 turns green, and a new row through `resolve_field` on the person arm. Control: the mirror arm. Planted failure: the edit reverted, run once, not kept.
- Risks:
  1. On today's seeds the larger side may then win nearly every 2:1 field, so partition rows 3 and 5 and T-7 can stay red until B19.67/.68 size the named draws. That is their declared job (`ED-MB-0104`); say so in the PR body.
  2. Per-cell facing rotation in the cascade (`orchestration.py:687-696`) may leave a smaller residual; the planner's all-off control was n = 10.
  3. `field_units: person` needs no revert if the new row holds. If it cannot be made to hold, H-359's documented revert (`side`) is the fallback, reported, not taken silently.

**G3.** No code change to terrain. Add readings to the existing gauge (E3); the uphill size goes to Jordan (F-2). Walls at even numbers reading 0 is a T-7 finding for B19.67 to report ("the band is not moved").

**G4.** Owner: the shock site in `battle_loop.run_battle`. One `trace_event('draw', ..., kind='shock', ...)`; `_report` and `draws_observed` already carry any kind (`massbattle.py:793-795`; `effects_combat.py:388-390`). MOVER (record): a fought field's band Event gains a `draw:shock` Observation.

**G2.** One kept test at the seam after B22.36 (E4).

## D. Proposed placement in v15

- **Track R09.mb**, lane MB, markers `mass_battle`, `mb_season`. Three new handles, ordered **before B19.67**: `S-R09.02` (E1), `S-R09.03` (E2), `S-R09.04` (E3). Order inside the track: T0 merged (B52.05, B52.06) → S-R09.02 → .03 → .04 → B19.67 → B19.68 → B19.69. R09.mb still merges before R04.c4 (`v15:107`).
- **Write set:** inside R09.mb's §1.4.11 row (`v15:146`): `orchestration.py` (`_arc_of`, `_compute_atom_sides`), `core/contact_draw.py` (`resolve_melee_pair`'s gate, conditional), `battle_loop.py` (the shock site), `tests/sim/gauge_mb.py`. These are disjoint from B19.68's functions (`_draw_friction` and its two calls). Test files and `references/test_lane_caps.yaml` are append-only (`v15:98`).
- **S-R09 card falsifier line gains:** "partition rows 1 and 6 green (control: the mirror arm); T-9 read at fixed unit count and on the headcount path".
- **Ledger slots** (R09.mb block `MB-0115..0124`, `v15:286`): `ED-MB-0115` for F-1 and `ED-MB-0116` for F-2, both `needs_jordan: true`. No row for the G1 fix (the commit is its record). No hole-register row (no fixture arm is added).
- **Track R04.c4:** `S-R04.c4.04` (E4), after B22.36, read on a tree holding R09.mb.
- **Pin boundary:** S-R09's close, field goldens included (`v15:534`). R04.c4's fields are read after it.
- **Closers:** E5's premise sentences are added to S-R09's and S-R04's Phase 1 lists.

## E. Instruction blocks (Sonnet, effort high)

Common to all: run `python tools/session_provision.py` first. Run **only the named test files** until the close; the lane runs once at the close (CLAUDE.md §0.4). Every seeded run uses `PYTHONHASHSEED=0`. Never edit `_realm_goldens.py`, `results.json`, FIELD_PINS or a `holds:` line (closers only). Merge `main` in; never rebase.

### E1. S-R09.02: one reader of the arc a body is struck on (depends: T0 merged)

- **Goal.** A body struck head-on reads `front` however many enemy bodies deliver the contact, so equal men grouped into more units do not beat fewer.
- **Read first.**
  - `modules/mass_battle/orchestration.py`: `_compute_atom_sides` (283-321), `_compute_front_fixers` (362-386), `_per_cell_angle_mod` (437 on), lines 661-685, `_arc_of` (961-987), `_pair_reads` (1059-1074), `stand_sites` (1137-1153).
  - `modules/mass_battle/core/contact_draw.py:205-250`; `modules/mass_battle/geometry.py:150-178`.
  - `tests/valoria/test_mass_battle_partition.py`, whole.
  - Call shape for a field: `MassBattleInput(weights=..., members=..., units='person', max_bouts=6, ...)` as in the partition test's `_field`, run through `resolve_field(inp, draw.seeded(draw.H2(tag, seed)))`.
- **Step 0, known red.** Run `python -m pytest tests/valoria/test_mass_battle_partition.py -q` on the base and record which rows are red. If row 1 is green on the base, STOP and report.
- **Change.**
  1. `_arc_of`. With `f` the unit vector of `dfd.front()` and the struck body's live cells projected on `f`:
     - `front` when the attacker's contact mean stands ahead of the front rank by at least half a pitch;
     - `rear` when it stands behind the rear rank by at least half a pitch;
     - `flank` otherwise.
     Reuse the half-pitch constant `core/exchange.py` already compares with (`BEHIND_LINE`); add no new literal. [ASSUMPTION: half a pitch; reversible at this function.] Delete `_ABEAM_DEG`, `_ARC_ABEAM_TOL_DEG` and `_ARC_OF_ZONE` if `git grep` then shows no reader.
  2. `_compute_atom_sides`. Delete `_mean_facing` and `_nearest_face`. A face is `_arc_of(...)` mapped front→`F`, rear→`B`, flank→`L` or `R` by the sign of the lateral coordinate.
  3. Only if a scratch count still shows shock rolls falling on one side in the mirror-footprint arms: pass the struck unit's arc from `_pair_reads` into `resolve_melee_pair` and replace `angle_mod <= -0.5` in the two shock conditions with `arc != 'front'`. Leave the `not MB_OCTAGON_DMG` branch alone.
  4. `registers/handoffs/HANDOFF_MB.md` row 16: re-point to `ED-MB-0080`'s last row (closed) and state that `_friction` has no reader and B19.68 deletes the draw.
- **Test to add**, in `tests/valoria/test_mass_battle_partition.py` (lane `mass_battle`): `test_partition_holds_for_a_headcount_side_through_resolve_field`.
  - Three arms, n 60 each, through `resolve_field`, `units='person'`, `max_bouts=6`, no territory, verdict by `ladder.field_degree`:
    - control: `(6,)` v `(6,)`;
    - split attacks: `(1,)*6` v `(6,)`;
    - split defends: `(6,)` v `(1,)*6`.
  - Assert the attacker's WON share in each split arm is within `_band` of the control's.
  - Assert `checked >= 180`.
  - Planted failure, run once and not kept: `git stash` the `_arc_of` edit, and the test reddens.
  - Warrant line in `references/test_lane_caps.yaml` under `lanes.mass_battle.warrants`: batch `S-R09.mb`, added 1, behaviour "equal men cut into six units and into three win a headcount field alike in both seats".
- **Commands and expected.**
  - `python -m pytest tests/valoria/test_mass_battle_partition.py -q`: row 1 (both roles) and the new test green; rows 3 and 5 reported as they read.
  - `python -m pytest tests/valoria/test_octagon_damage.py tests/valoria/test_front_fixer_scope.py tests/valoria/test_mass_battle_maneuvers.py tests/valoria/test_mass_battle_routes.py -q`: green, or exactly the base's reds.
  - `python tools/ci_golden_modes_check.py` before and after: quote the digests; do not re-record.
  - Seed-0 one-season realm hash before and after: quote.
  - `python tools/ci_test_lane_ratchet.py`: exit 0.
- **Also measure and report, do not assert:** the control arm's WON against LOST (the seat lean), and 2:1 and 3:1 on the side arm at n 100.
- **Do not touch:** `stand_draw`'s obstacle terms, `references/troops.yaml`, `ROUT_CASCADE_FRAC`, the shock formula in `battle_loop.py`, `turn_to_face_aggressors`, `_octagon_cell_mods`, `massbattle.py`, any fixture.
- **Stop and report** if: a flank or rear test (partition row 4, `test_octagon_damage`) is red after one repair round; the new test is outside band after steps 1 to 3; any file outside the write set is needed.
- **Commit.** `[fix] MB: one reader of the arc a body is struck on (S-R09.02)`. Body cites `ED-MB-0102`, `ED-MB-0104`, the before and after rows and hashes, and "MOVER (fields); re-record is S-R09's closer's".

### E2. S-R09.03: the envelopment shock is in the field's report (depends: E1)

- **Read.** `modules/mass_battle/battle_loop.py:420-440`; `orchestration.py:1010-1043` (how `stand_draw` traces) and `:1356-1362`; `massbattle.py:770-830`; `engine/season/loop/effects_combat.py:378-391`.
- **Change.** At the shock site, after the roll, emit one `trace_event('draw', tick=t, side=u.faction, unit=u.name, kind='shock', band=<the roll's degree label against MORALE_CASCADE_OB>)`. Do not change the roll, its sampler or the erosion.
- **Test.** Add one function to `tests/valoria/test_mass_battle_partition.py` (or the file that already reads `report.draws`; find it with `grep -rl "report.draws" tests/ engine/season/tests`).
  - A hand-built field with a true flank detachment (row 4's builder) through `run_battle` under `resolution.tracing()`.
  - Over 100 seeds, at least one field carries a `draw` event of kind `shock`; assert `checked >= 100` and `seen >= 1`.
  - Control: the "alone" arm carries none.
  - Warrant line as in E1.
- **Run** that file only. Quote the seed-0 realm hash before and after (MOVER (record) where a field is fought).
- **Stop** if `trace_event` needs a new category or a roster entry.
- **Commit.** `[fix] MB: the envelopment shock is a named draw in the report (S-R09.03)`; cite `ED-MB-0075`.

### E3. S-R09.04: the gauge reads numbers and ground on the paths the season uses (depends: E1; before B19.67)

- **Read.** `tests/sim/gauge_mb.py:574-760` and `:926-936`; `tests/valoria/test_mass_battle_partition.py:150-170` (`_walled_territories`); `modules/mass_battle/terrain.py:128-200`.
- **Change**, in `gauge_mb.py` only:
  1. T-9 prints three orderings: today's (units added); one unit a side at 300, 600, 900 against 300; and headcount sides `(1,)`, `(2,)`, `(3,)` against `(1,)` under `units='side'` and `'person'`. Each is judged by the existing rule "rises with the ratio; below 1".
  2. Two even-foot scenarios, on an uphill territory and on a walled one at fort 1.0, added to the set T-7 reads ("every share inside (0, 1)"), printed with open ground beside them.
  No new band, no new row id, no value edited.
- **Test.** None kept (an instrument; its gate is its printed table).
- **Run.** `PYTHONHASHSEED=0 python tests/sim/gauge_mb.py --results --only T-7,T-9 --n 400`. Paste the table in the commit body.
- **Do not** tune anything to move a reading.
- **Stop** if a scenario needs a constructor the season does not use.
- **Commit.** `[simulation] MB gauge: T-9 at fixed unit count, T-7 on ground (S-R09.04)`; `[skip ci]` only if the track's cadence allows.

### E4. S-R04.c4.04: a larger levy reaches the field (track R04.c4; depends: B22.36 landed, R09.mb merged)

- **Read.** `engine/season/seam/wrappers/mass_battle.py` (`field_input`, `provision_input`, `resolve`); `tests/valoria/test_army_battle.py` (`_world`, `_fold`, `_march_act`); `engine/season/data/fixtures.py:2228-2233`.
- **Change.** None to game code.
- **Test.** Add `test_a_larger_levy_fields_more_troops` to `tests/valoria/test_army_battle.py` (lane `mass_battle`).
  - Wrap `MODULE_ENTRIES['mass_battle.resolve_field']` to capture the input and `troops_a`/`troops_b`.
  - Fold one `march` with the attacker's planted cohort at weight 12, then at 36, under the shipped realm fixtures.
  - Assert the attacker's fielded troops are larger at 36, and the same for the defender's cohort.
  - Control arm: `field_provisioning=True` with the planted treasuries reads the two equal (today's cap).
  - Assert both arms ran (`checked >= 4`). Warrant line, batch `S-R04.c4`.
- **Run** that file only.
- **Also read once and report:** the attacker's win share over 40 folds at defender cohort 12, 24 and 36. It must not rise beyond the band; if it does, STOP and report to the coordinator (a G1 residual).
- **Commit.** `[simulation] MB: a larger levy fields more troops (S-R04.c4.04)`; cite `ED-MB-0103`, H-241.

### E5. Premise sentences for the closers (reading only, no code)

- **S-R09's closer adds:** "horse breaks unbraced foot and fails on braced pikes"; "a routed side is cut down more when cavalry pursues"; "a tired army loses to a fresh one"; "ground helps the defender in the order open, hill, walls, and never makes a field certain".
- **S-R04's closer adds:** "an army raised by its lord fights as its order of battle says"; "a better-trained or better-armed unit beats its equal in men"; "an army abroad eats and a starved one fields fewer".
- Each is run by execution with a control. Results are not claimed here.

## F. For Jordan

**F-1. How hard an envelopment shakes a large army (`ED-MB-0115`).**
- What happens: the hit is the army's casualties that tick divided by Discipline times span (`battle_loop.py:439`), in men. `ED-MB-0075` let that stand when armies were hundreds; `ED-MB-0101` later made them thousands. At 12,000 a side, two hits took 6.4 of 5 morale and the army left the field at 91% strength with no unit broken.
- Options: (a) keep it, so one true envelopment ends a large battle; (b) read the hit as the share of the army's men lost that tick, with a gain you set; (c) land it on the struck unit only.
- Recommendation: (b), the form every other morale trigger uses (`core/state.py:91-94`); the gain is yours.
- Meanwhile: unchanged. After E1 it fires only on real flank strikes, and E2 makes it visible.

**F-2. How much high ground is worth (`ED-MB-0116`).**
- What happens: at equal men an attacker takes a hill about 3 times in 100 (the finder's n = 100). Both A.9 clauses fall on his offence at the seed `contact.levels.terrain_die`.
- Options: (a) keep it; (b) state the share you want and B19.67 sweeps that one level against E3's reading; (c) count the two clauses as one level.
- Recommendation: (b).
- Meanwhile: unchanged. Full walls at equal men reading 0 is reported by B19.67 as a T-7 finding either way.

**Not raised (the ladder answers them):**
- Sigma 1.1 friction: closed by `ED-MB-0080`; the draw is dead and B19.68 deletes it.
- `field_units: person`: stays if E1's row holds.
- The ration's units and store-fed provisioning: already yours at `ED-MB-0103`.
- Walls as a step: H-308 already asks.

## G. Checked, and not checked

- **Opened and run by the planner:** every file:line cited above; the ledger last rows for `ED-MB-0075`, `-0080`, `-0081`, `-0102`, `-0103`, `-0104`; hole rows H-148, H-241, H-308, H-359, H-360, H-361; B19.67/.68/.71 and B22.29/.33/.36/.37 at `81e389745`; the eleven probes.
- **Sample sizes:** person-arm rows n 10 to 30 (effects of 90% and more); the all-off parity control n 10; side-arm controls n 100.
- **Not run:** the partition file. The planner's one attempt failed on a missing `xdist` and was not retried, so "row 1 is red today" rests on `HANDOFF_MB.md:8` and `ED-MB-0104`; E1's step 0 checks it.
- **Not found:** the text of `ED-MB-0101` (not in `registers/*.jsonl` by grep; cited from `config.py:173-174` and H-359).
- **Not isolated:** the cause of the 3:1 dip, the mirror's seat lean, F4's inversion, how far `_per_cell_angle_mod` is at fault, and whether E1's half-pitch rule keeps every true-flank test green. That last one is E1's first stop condition.
- **Not attempted:** season-scale reruns; anything in F8.
