# BATCH CARDS, cluster A1 (2026-11-14 .. 2026-11-20)

Sources: commits_A1.md, hot_files.txt, ed_rows_window.md, full squash bodies (`git log -1 --format=%B <hash>`), tree greps at HEAD 81e389745. Seed-0 one-season realm hash chain from `_realm_goldens.py` at each commit: cbca1ad f5b7393a (B01a) > a2ca6df 51178937 (B03) > 74910ca c7b15430 (B04) > ca3f4bc ce765e35 (B05) > 9f260ef 01b25620 (B14) > bcbe3ed 7ccf4abe (B06) > 4c80cd1 10934f0f (B06+B14 merge) > 7fc98b7 c5cbd61a (B07). B17, B13, B16L/M, B03g/c/a moved none.

Squash note: PR bodies repeat earlier batches' commit lists (stacked branches). #604 holds B00+B01+B01a plus B02.01-.39 (its log is truncated at B02.36); #605 holds adoption plus B02's remainder and close; #609 holds B03g AND B03c; #610 holds B16L AND B03a. Cards below split them.

---

BATCH B00-ids · IN · landed 2026-11-14 cbca1ad4f (#604) · CLOSED
Delivered: next_free allocated for all nine lanes (MB 101, PC 72, FI 16, SC 54, FA 56, WR 24, IN 403, GO 10, SE 65); ED-IN-0363/0364 written (relayed words, status resolved). Evidence: both ids present in registers/editorial_ledger_in.jsonl (grepped).
Gate/carry: id-block check FAIL on nine lanes before, ok after; currency_consistency_check gate (exit 0) unmeetable at base, read "not risen".
Pins: none.
Shared surfaces: references/id_reservations.yaml (13 batches touch it this month).
Needs-before/unblocks: gates every later batch's id block.
Aftermath: none found.
Flags: plan gate written as exit 0 and could not be met; recorded as "does not rise" (a gate rewritten at close).

BATCH B01-laneA · IN (edits PC code: duel reach) · 2026-11-14 cbca1ad4f (#604) · CLOSED with a breached gate
Delivered: computed play reaches the duel (challenge/accept execute: aperture 2 challenge executed 0/0/0 -> 29/16/22; accept 0/0/0 -> 1/3/0); persons hold scores, Ob = task difficulty + terms. Evidence: commit body readings (aperture before/after); `options.documents_known_as` and `world_q.disputes_held` named there (symbols not re-grepped); test_b11a_duel_reach.py named in hot_files.
Gate/carry: gate "R2 does not rise" FAILED (27 -> 28, H-368, a two-point sweep); recorded, row kept. fight formed 0 before and after (B02 reads it).
Pins: BUILD 600d8b27 -> 8480ad84, season 5ab73af2 -> ad4dad1d; intended (declared movers).
Shared surfaces: rosters.yaml, verb_table.yaml, options.py, world_q.py, sigma.py, test_season_shape.
Needs-before/unblocks: B01a (removes the flat attribute-2 seating B01 shipped).
Aftermath: R2 back to 27 at B03.51.
Flags: Phase-1 critic found a real defect (believed lie scored Ob 1.0, dealt 2.0), fixed with falsifier. A missed pin (test_cp_t04_07_surrender) found only by the full suite.

BATCH B01a-attributes-generated · IN · 2026-11-14 cbca1ad4f (#604) · CLOSED
Delivered: every person without authored values draws ten attributes, uniform 1..6, keyed (`state/carriers.py:837 generated_attributes`; call sites census.py:102, corpus_run.py:505, boot/realm.py:42 confirmed). Also harness/pairs.py instrument.
Gate/carry: control arm range (2,2) reads equal to B01's close up to key name; slope duel 0.30, social 0.06 recorded as readings only.
Pins: moved on purpose, BUILD 8480ad84 -> 7a1d4d24; season f5b7393a (s0). "A population change, not a balance claim."
Shared surfaces: carriers.py, realm.py, corpus_run, test_pairs, hole_register (H-856).
Needs-before/unblocks: B01; B05.24/.25 (governing mean).
Aftermath: attributes re-sorted by B04.99 (encoding) and B05.
Flags: `_generic_cast.py` built then cut as dead code at close (confirmed absent); ten-attribute roster later contested (Spirit group, B01a.06).

BATCH B02-tests · IN · landed 2026-11-14 (first 28 items in cbca1ad4f #604; remaining items and close in 895dc0731 #605) · CLOSED
Delivered: one owner for realm goldens (`_realm_goldens.py`), tests deleted/strengthened, requirements.yaml conjuncts authored, removal test (`storybar.py:649 removal_arm`), corpus_run `--seasons`. register --requirements: R-01..R-03 met (reconfirmed at HEAD).
Gate/carry: hash EQUAL across the batch; plan's "combat.fight expected 0" was wrong (2/2/1 at one season, 6/5/2 at two), quoted not gated. B02.07 (envelop) HELD, carried to B17.14.
Pins: none re-recorded.
Shared surfaces: test_season_shape, requirements.yaml, aperture, storybar.
Needs-before/unblocks: B03; every later batch reads the goldens owner.
Aftermath: #605 added FORK row for deleted test_flow_skeletons.py (blocking validator red on main from #604).
Flags: closing SHA 1c354dbc is not on main (squash); gates restamped later. The squash body is truncated at B02.36, so per-item evidence needs refs/pull/604/head.

NON-BATCH adopt workplan v12 (ED-IN-0362) · IN · 2026-11-14 895dc0731 (#605) · DONE (process)
Delivered: 91 plan files moved to workplans/; v11 (17 files), v10 builds and 56 ledgers deleted with FORK rows. Evidence: workplans/valoria_master_workplan_v12_part*.md present; FORK rows in restructure_ledger.md.
Gate/carry: ratified on merge (ED-1094) except section 11.2 list.
Pins: none. Shared: restructure_ledger.md, CURRENT.md.
Needs-before/unblocks: unblocks all v12 batches; v12 itself superseded by v13 (ED-IN-0406, 12-05) and v14 (ED-IN-0407, 12-06).
Flags: PR carries B02's remaining items inside an "adoption" subject (hard to adjudicate separately).

BATCH B03-hygiene · IN · 2026-11-15 a2ca6df04 (#606) · CLOSED (held: B03.19, .71; falsified: .86; reading unrun: .79)
Delivered: ~74 deletions/one-owner edits (e.g. `Office.body_function`, B03.28; one frozen person for the chooser, B03.58; `event_place_at`, B03.64). Evidence: B03.99 body readings; R2 28 -> 27.
Gate/carry: B03.86 built, falsified by its own STOPS IF, reverted (H-92 records both SHAs). B03.70's Layer 0/1 hunks held for Jordan.
Pins: re-recorded once, "encoding only": BUILD 7a1d4d24 -> 0ae51206; SHIPPED s0 f5b7393a -> 51178937; results.json regenerated (probe A38 gone, TRACE counts moved).
Shared surfaces: carriers.py, _realm_goldens, results.json, CLAUDE.md (section 7 pointer), module_contracts.
Needs-before/unblocks: B02 (hash base); unblocks B03g/c/a.
Aftermath: none.
Flags: "encoding only" rests on census tallies equal, NPC-088 hash unmoved; I did not re-run. REM-26 trigger fired (10 unknown reads vs 7), unbuilt.

BATCH B03g-go-early-landings · GO · 2026-11-15 51f3afe00 (#609) · CLOSED
Delivered: `tools/export_season_registries.py` + `engine/engine_params/season_registries.json` with blocking --check (both exist at HEAD); module_contracts rows re-derived; engine series where code reads it.
Gate/carry: hash EQUAL everywhere; ED-509 trigger not fired. Held for Jordan: workflow line (.github is his), CLAUDE.md preamble.
Pins: none. Shared surfaces: season_registries.json (36 batches this month re-export it), ci_checks_registry.yaml, module_contracts.yaml.
Needs-before/unblocks: B03; forces every registry-editing batch to re-run --build in the same commit (B16L.01 hit this).
Aftermath: none.
Flags: producers' worktrees were on a stale base; first item re-derived by hand.

BATCH B03c-boot · IN · 2026-11-15 51f3afe00 (#609, same PR as B03g) · CLOSED
Delivered: realm builder and chooser moved to `engine/season/boot/` (boot/realm.py exists); `place_person` single placer. 14 of 14 hash readings EQUAL.
Gate/carry: CI red once (swept-fixtures patch point), fixed in batch. Left stale: registry prose naming harness/populated.py, ~22 proposals scripts.
Pins: none. Shared: boot/realm.py (19 batches), test fixtures patching `boot.realm`.
Needs-before/unblocks: B03; B03a.
Aftermath: none.
Flags: subject line of #609 names only B03g.

BATCH B16L-mb-words · MB · 2026-11-15 ae7955b7a (#610) · CLOSED
Delivered: Record kind `standing_order`, field `units`, army key `units`, `posture` (rosters.yaml:237 `standing_order:` present). YAML-equal gate.
Gate/carry: all EQUAL. ci_golden_modes_check red (unit_field_mor0, cell_field_mor0) "unmoved before and after"; cause not established.
Pins: none. Shared: verb_table.yaml, rosters.yaml, season_registries.json.
Needs-before/unblocks: B16M, B17.
Aftermath: B16L branch SHA gate unmeetable after squash; restamped by #612.
Flags: golden-modes red read as "unmoved, not matching"; see INTERACTIONS.

BATCH B03a-prose · IN · 2026-11-15 ae7955b7a (#610, same PR) · CLOSED
Delivered: comments/docstrings rewritten, registries carry values and definitions; AST-equal over every changed .py; rosters.yaml 369 KB -> 342 KB. Hash EQUAL.
Gate/carry: gate SHA (871a9b81) not on main; restamped to ae7955b.
Pins: none. Shared: 127 files; touches every game-code file's comments, so every later merge conflicted at comment level.
Needs-before/unblocks: B13, B16M, B04.
Aftermath: none.
Flags: comment/docstring share 0.60 -> 0.57 is its only metric; no behaviour claim.

BATCH B16M-mb-engine-words · MB · 2026-11-16 bc1397322 (#612) · CLOSED
Delivered: engine Unit -> Army, Subunit -> Unit, max_turns -> max_ticks (battle_loop.py:73 `run_battle(..., max_ticks=18)`); disordered not broken. 872 lines in/out.
Gate/carry: hash EQUAL; lanchester_signature 2/4 failing and golden modes red before and after.
Pins: none (sim_params.json re-derived).
Shared: fixtures.py, inputs.py, massbattle.py, units.py.
Needs-before/unblocks: B17.
Aftermath: CI-only failure on ci_sim_fabrication_check (changed lines count as added); fixed with `[FORK: 14f691e]` tags.
Flags: B16M says CI "Golden Modes Byte-Exact passed", B17.99 says red on origin/main: unverified either way (I started tools/ci_golden_modes_check.py; not read).

BATCH B13-pc-package · PC · 2026-11-16 acab52098 (#613) · CLOSED
Delivered: modules/combat is a package; engine/substrate/pc_engine.py deleted (confirmed absent); rows combat.fight (composition.json:13) and combat.duel_terms (:6) wired; call site seam/wrappers/combat.py. Hash EQUAL s0-2 and headless.
Gate/carry: module_contracts.yaml freshness pin re-recorded and B04 "will re-stale it". Ten flat importers under .audit/ left broken. Plan's step-0 control sentence false.
Pins: canonical_sources pin only.
Shared: module_contracts.yaml, composition.json, CLAUDE.md section 3.
Needs-before/unblocks: B14.
Aftermath: B06 re-pinned module_contracts again after #619.
Flags: gate SHA 1727b462d not on main; restamped at B05's open.

BATCH B04-capability-home · IN · 2026-11-17 74910ca78 (#615) · CLOSED (B04.17, .19, .20, .25 pointers; B04.22 believed half blocked)
Delivered: one skill roster as data (CAPABILITIES/TRAITS, `Person.traits`), `Claim.lap` rename (`Claim.lap` read at corpus_run.py:977), verb maps derived from the capability column.
Gate/carry: B04.04 STOPPED on a moved hash (premise "unauthored attributes read the same" false after B01a); Jordan ruled ED-IN-0377 (no opposed_by in B04) and ED-IN-0378 (V2 social contest governs verbs), folding B04 mid-batch.
Pins: re-pinned "encoding only": BUILD 0ae51206 -> bf3064be, s0 51178937 -> c7b15430; NPC-088 464ca14b -> 3eb05a11; results.json regenerated.
Shared: rosters.yaml, verbs.py, sigma.py, descriptors, glossary.
Needs-before/unblocks: B03a; gates B05.
Aftermath: B24.04 per-rung skill map vs V2 and part-22 single-draw speak left unruled for those batches' opens.
Flags: a "rename encoding" moving all three realm hashes is reasonable but rests on equal census tallies. B04's behaviour claims are largely deferred (opposition at control).

BATCH B05-one-roll · IN (+SC, PC, MB code) · 2026-11-18 ca3f4bcf7 (#617) · PARTIAL (held: H-429, H-430 soft ceiling, H-436; three tests left red)
Delivered: `FACE_NET`, `MARGIN_SCALE`, `BAND_FLOORS` (dice_engine.py:148/158/160); `pool_of` (sigma_leverage.py:226); one sampler; one obstacle form; governing mean to nearest tenth (ED-IN-0379).
Gate/carry: B05.55's soft-ceiling flip built, measured, reverted; ships `ceiling_form="hard"`. R2 27 -> 25.
Pins: re-pinned once at B05.99, s0 c7b15430 -> ce765e35 (many declared movers in one re-pin); BUILD moved by encoding (Office.modifier, calibrated arm).
Shared: fixtures.py, sigma.py, hole_register, season_registries.json, 174 files.
Needs-before/unblocks: B04; gates B06, B14, B07, B24p.
Aftermath: its red tests (calibration, "better arguer", corpus told_by) were cleared by deletion in #627 (43da21c37, 11-22), not repair.
Flags: merged with known reds; gate SHA 928dccc9 not on main (v13 rewrote 97 gate SHAs). Largest single mover in the window.

BATCH B14-pc-outcome · PC · 2026-11-19 9f260ef5b (#619); close/expunge 7cea14c1e (#620) · CLOSED (B14.28 design only)
Delivered: `CombatOutcome`/`PartyWounds`/`Surrender`/`DecisiveBeat` (inputs.py:907-966), consumed at seam/wrappers/combat.py:89,468; `prevailed`, `fell_to`, `fell_to_hand`; believed fight price (B14.24).
Gate/carry: believed-price sampling (60 per answer) took combat.fight calls from 6 to 24,665 per season; one test went 3.5 -> ~32 min (inference).
Pins: s0 ce765e35 -> 01b25620 (movers B14.02, .03, .15, .16 each with revert control); B14.23/.24 read EQUAL, not re-pinned.
Shared: inputs.py, wrapper.py, combat.py, results chronicle.
Needs-before/unblocks: B13, B05; B15.
Aftermath: three guard tests red at B14.99 repaired in Phase 1; wrapper.fight signature conflicted with B06's text; B06 had to re-pin against B14.
Flags: ENGINES count explosion labelled ASSUMPTION; `Event.ending` deposit to witness ledgers assigned to B14.02 but unbuilt (named for B34).

BATCH B06-keyed-draw · IN · 2026-11-19 bcbe3ed5e (#618); merged-tree re-pin 4c80cd1e1 (#621) · CLOSED with listed reds
Delivered: one keyed `Draw`, `H2` (draw.py:34,41), `fmath.ltr_sum` (fmath.py:29), no unseeded fallback; saves are state snapshots. Stream change, not balance (seeds 0-9 corpus_run comparison; judged STREAM-ONLY by Opus; range test can't see < 1.3 sd).
Gate/carry: reds left: CR4 kernel threshold, marshal win-share, season_shape wb/wc/w8/u2/n3/ranking, sc01 control, sc_calibration x2, army_phase5, strife_flows, interactions_log.
Pins: s0 ce765e35 -> 7ccf4abe (B06.99), then 10934f0f (#621 merge with B14); 20+ seed-fixture preconditions re-picked; ~10 digests.
Shared: sim_params.json, module_contracts pin, nearly all seed-bound tests.
Needs-before/unblocks: B05; B07 (task draw), B09.
Aftermath: #621 re-pinned B06+B14 jointly; B14's workbench trace re-seeded through Draw.
Flags: "thresholds never loosened" = reds merged. `random.Random(` remains in harness/strife.py:258,302, arc.py:218 (stated exceptions). R-09 4/5 at HEAD.

BATCH B17-mb-scale · MB · 2026-11-20 8a1c6eab3 (#622) · PARTIAL (B17.06 pointer, .13 reading; B17.14 red by design)
Delivered: `FieldOutcome` (inputs.py:1247) read through `field_degree` (ladder.py:179, called mass_battle.py:679); `Drawn` band; troop file references/troops.yaml (+exporter); `TROOPS_PER_WEIGHT = 10_000` (recruitment.py:45, tagged ASSUMPTION).
Gate/carry: plan's falsifier read true: realm seeds 0-11 all fold Drawn at 30 troops/weight-1 person. Realm seeds 0-2 never reach `resolve_field` in one season (field.unopposed only); behaviour seen only at seeds 3, 4, 7, 9, 10. test_cp_t04_08 did not finish in 90 min.
Pins: none moved (equal to B06+B14 merge); golden modes red before and after.
Shared: massbattle.py, config.py, inputs.py, hole_register, troops.yaml/json, sim_params.
Needs-before/unblocks: B16M, B14; B19/B19a/B20.
Aftermath: ED-MB-0101 (floor 1,000, horse cap 75) adopted "for testing"; ED-MB-0103 (ration bound in weights, 12-06) is a consequence; #627 deleted test_cp_t04_03/_08 (the unread/red ones).
Flags: the typed outcome has no realm-seed-0..2 execution in one season; falsifiers deleted two days later.

BATCH B07-task-draw · IN · 2026-11-20 7fc98b73c (#623); boundary cb5efd3d6 (#624); FORK-row fix c765c86bb (#625) · CLOSED with two items held for Jordan
Delivered: `task_draw_arm="on"` ships (fixtures.py:1547); converted verbs draw; `flat_fold` mark and fixture (pytest.ini:78, conftest.py:141). R-09.a and R-09.d read.
Gate/carry: R-09.d's 90% share holds only counting non-owed rows (698/805 = 86.7% with 107 `contest_owed` rows); Partial that lands nothing reads as a refusal with no band, held back (C2/F3). B07.01 STOPPED first (UNDECIDED 10, 11 resolved on the ladder).
Pins: s0 10934f0f -> 88224913 -> c5cbd61a after close fix (a Partial move/migrate seated one leg short); acts 750 -> 630; arm-off pins preserved (ARM_OFF_PINS).
Shared: resolve.py, fixtures.py, conftest.py, pytest.ini, ~35 test files marked flat_fold.
Needs-before/unblocks: B06, B17 merged; B09.
Aftermath: #625 fixed FORK row (ED id pattern); 10 reds identical at base carried.
Flags: ~35 tests moved to flat_fold rather than re-observed with the draw on; gate rewording on 90% share.

BATCH B24p-sc-design (SC redesign V2 + B24p plan fold) · SC · 2026-11-16 eee3b0ab9 (#608), cdc312aef (#611), bc4a0b916 (#614) · DESIGN-ONLY
Delivered: proposals (311 files in #608) and plan rewrites; nothing executes. Figures are model runs ("proposals only; nothing runs").
Gate/carry: R12 (A-128), conflicts into F.6 rows 23-35; B24p rewritten to 21 positions, H-861..H-940; settings 55 -> 54. Totals "hand arithmetic; appendix scripts not re-run".
Pins: none. Shared: workplans/, B04 and B05 text re-pointed (ED-IN-0377/0378, ED-SC-0041/0042).
Needs-before/unblocks: freezes B04.17/.19 and B05.14 composer shape; built later as B24p (#633).
Aftermath: B04 folded to V2 within a day.
Flags: ~20 WIP checkpoint commits inside the squashes; claims unverified by execution by design.

NON-BATCH editorial #616 (CLAUDE.md / layers audit) · IN · 2026-11-17 3d266b877 · DONE (process)
Delivered: pointer repairs; CLAUDE.md rules (no manufactured findings; re-pin check; size run to question); cap 640 -> 645; /close order change.
Gate/carry: unrelated to game code. Pins: none. Shared: CLAUDE.md (B03, B10, B13, B17 also).
Flags: raises the line cap three times in one PR; not game behaviour.

---

## INTERACTIONS WITHIN A1

1. Re-pin chain. `_realm_goldens.py` shipped hash values changed in eight of the 21 commits (nine touch the file; #605 changed only text; chain at top). B06 and B14 each pinned against the other's old stream; #621 (4c80cd1) re-recorded the merged tree, so B14.99's 01b25620 and B06.99's 7ccf4abe both survive only in history. B07 then re-pinned again (and again at its Phase 1 fix).
2. B06 forced repairs on B14: workbench trace and three tests re-seeded through `draw.H2`; B14's wrapper.fight signature conflicted textually with B06's plan text.
3. B04 hash mover (ED-IN-0377 stop) came from B01a's generated attributes: the premise "unauthored attributes read the same" died. B01a also made B01's flat seating moot.
4. B05 left three tests red, B06 listed ~14 reds, B07 ten, B17 seven plus two falsifiers; #627 (11-22, outside A1) then retired ~600 tests, 7 CP-T04 files and the contest-kernel/season_shape bulk. Reds were cleared by deletion, not by repair.
5. Squash merges broke every cited closing SHA (B02, B03a, B13, B05 gates); each next batch's open restamped them. v13 rewrote 97 SHAs.
6. ci_golden_modes_check red (unit_field_mor0, cell_field_mor0) is "unmoved" through B16L, B16M, B13, B17; a B16M note says CI passed. Not established.
7. B17's TROOPS_PER_WEIGHT 10,000 plus B07's task draw and B14's call-count growth interact; ED-MB-0103 (ration units) is downstream.
8. B03a's comment-wide rewrite touched every file B04-B17 edit; B04 had to re-run exporters after B13/B16M merges.
