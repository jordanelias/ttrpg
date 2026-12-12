# Workplan v12 — part 30: batches B20-mb-orders and B25-fi-questioning

## Status: RATIFIED, ED-IN-0362 (a body part of workplan v12, drafted under `master/workplan_v12/`; adopted 2026-11-15 as the one active plan; resolves nothing at runtime, CLAUDE.md §0.05; not canon)

## Written against: the working tree at `9700714` (branch `ccr-62958c70-0kjhsw`), read 2026-11-12; author lane A30 of `master/workplan_v12/V12_STRUCTURE_part2.md` §4.2. Every item is written against the tree as the batches its `GATE:` lines name will leave it; where a symbol is named that does not exist at `9700714`, the item says which batch makes it.

**What this part holds.** Two batches in execution order: `B20-mb-orders` (the commander's battle: standing orders, the window, the interventions list, the report, the scenario and the commander as a chooser) and `B25-fi-questioning` (formation on what is known, a word with content, a case with a charge, a question the questioned answer, and `tie`). B20's block is in this file; B25's block is in `valoria_master_workplan_v12_part30_cont.md`. A part cites another part's batch or item by handle only.

**Words.** `unified/U1_GLOSSARY.md`. A person's numbers: attribute, skill, skill score, martial skill, derived score (A-98). Armies: army, unit, army formation, unit formation, no size word (A-99, the MB lexicon); a unit's *posture* (the code field `stance` keeps its name). A *lap* is one pass of the season's scene budget; a *round* is one engagement of a fight (A-101). Copied source text that says "round" for the season's pass is corrected to "lap" where it is copied, and the correction is said. The riposte's code id is `finalblow_riposte` (none is named in this part).

**Paths.** As `V12_STRUCTURE.md` states: a bare path is under `proposals/2026-11-12-subsystem-audit-suite/`; `U3` is `unified/U3_DEPENDENCY_ORDER.md`; `IS-A` is `master/instructions/IS_A_NINE.md` and `_part2`; `the intake` is `master/eval/V12_INTAKE.md`. Short names of this part: **MGR** `proposals/04_MB_manager_battle_one_resolver.md`; **MNV** `proposals/26_MASS_BATTLE_maneuver_orders.md`; **SCN** `proposals/04_MB_playable_field_scenario.md`; **CHO** `proposals/27_MB_D_the_commander_as_chooser.md`; **REST_2** `proposals/17_CENSUS_REST_2_wiring.md`; **RES** `proposals/U5b_MB_residue.md`; **IS-B1** `master/instructions/IS_B1_PC_MB_DICE_part2.md`. A path under `engine/`, `modules/`, `tools/`, `references/`, `registers/`, `tests/`, `systems/` is the repository's.

**Names after earlier batches** (`V12_STRUCTURE_part2.md` §5.10): B16L `subformations` → `units`, `Subformation` → `UnitRow`, `stance` (the army row's key) → `posture`, `STANCES` → `POSTURES`; B16M `hierarchy.units.Unit` → `Army`, `Subunit` → `Unit`, `subunits` → `units`, `.broken` → `.disordered`, `max_turns` → `max_ticks`; B03c `harness/populated.py::build_realm` → `boot/realm.py`; B04 `scenes_per_round` → `scenes_per_lap`, `Claim.round` → `Claim.lap`; B04.04 deletes `rosters.yaml: verb_capability` (a verb's skill is the row's own `capability:` cell). Each item's `NAMES:` line says which it uses. **The MB lexicon's owed suite renames (`unified/MB_LEXICON_part3.md` §5.2, "applied by … B20 authors") are applied to every text copied in B20:** S-1 "general" (the commander) → commander, `GeneralAction` → `CommanderAction` (and its derived key `general_action` → `commander_action`); S-6 post `front` → `centre`; S-7 `ranks`, `files` → `depth`, `width`; S-8 "body" (a unit) → unit; S-10 "engagement" for a bout → bout. Every quotation below carries them silently; this sentence is the record of the correction. Where MB source text says "subunit" for the engine's smallest body it is copied as "unit" (B16M), and "the engine's unit" as "army".

---

## Batch B20-mb-orders · closed · one position part-finished
INVOCATION: none (the batch's record is `git log 6a0af8592..036444bee`; what remains is the position below)

### B20.17 — where the commander rides: the forward post · CHO 27D-3 gate 3 · NOT DONE (the rest of B20.17 is built)
- SOURCE: CHO 27D-3 gate 3: "The same commander posted forward against in reserve, n 400: forward, improvised orders are obeyed at once more often; forward, the share of fields in which his unit was struck is higher. Both differences beyond two standard errors."
- NOT DONE: `tests/valoria/test_mass_battle_officers.py::test_a_forward_post_buys_obedience_and_costs_exposure` is not written. Measured at the close: `ORDER_OBEY['reach']` is `BATTLEFIELD_SIZE // 4` (96 cells), a post forward moves the commander about five cells, and the odds are identical to the third decimal for gaps of 0 to 120 columns, so the obedience half of the gate cannot show; nothing sets a doctrine's `commander_post` off `reserve` (B98.45); `military_menu.window_menu` has no season caller (B22).
- WHERE: `modules/mass_battle/config.py` (`ORDER_OBEY['reach']`), `modules/mass_battle/core/contact.py::obey_odds`; the test file above.
- GATE: `python -m pytest tests/valoria/test_mass_battle_officers.py -q` → pass, with the new test in it.
- DEPENDS ON: the `reach` figure moving (a ruling, not a measurement), or the gate reading as a measured-null (`engine/season/hole_register.yaml`).
- LANDS IT: a producer's `Item: B20.17` commit.

---

Batch B25-fi-questioning follows in `valoria_master_workplan_v12_part30_cont.md`. The last item this file wrote: B20.99.
