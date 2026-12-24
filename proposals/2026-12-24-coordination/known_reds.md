# Known reds

## Status: WORKING RECORD, written only by the coordinating session.

A red listed here belongs to the owner named; nobody else chases it (workplan v17 head §7). A red in your suites that
is not listed is yours, unless it is also red on your `base:`.

Starting list, read at v16's final count on 2026-12-18 (`git show 806545a96:workplans/valoria_workplan_v16_part3.md`
§8, "Gates") and **not re-run since**. The repair sessions' reports replace it. "Repair sessions" are the five
season-test sessions in `claims.md`; which one holds which file is in their briefs, not recorded here.

| test id (file or name) | owner | red since |
|---|---|---|
| `engine/season/tests`: 78 of about 4,090, most with no traced cause (#768 counts 52 untraced) | repair sessions | not traced |
| `test_vm_mat_a_mending` | repair sessions | #751 |
| `test_cp_t01_05_npc_effort` | repair sessions | #751 |
| R-07.d: `test_realm_requirements.py -k r07` | repair sessions | #751 |
| `test_boot_module` (2 of 3 fail on 24 December) | repair sessions; ARMY/4 moves the installer only if it is still red | #750 |
| `test_sc01_the_bar` | repair sessions | #750 |
| `test_kin` | repair sessions | before v16's first merges |
| `test_vm_mil_c_muster` | repair sessions; ARMY/2 edits the same file | before v16's first merges |
| `test_in62_decision_spread` cast share (R-06.d's failing arm, 139 shipped against 152 control) | CHOOSE, after its cards | readable again from #754; left red by #781 |
| `test_cr17_odds_weighting` x3 (H-1482: no grid value of `choice_temperature` meets the rule) | coordinator's call, not yet made | left red by #781 |
| `test_regard_unit` (196 of 200 against a bound of 100; the field of verbs shrank at #714, #751) | OFFER, after its cards | left red by #781 |
| `test_governance_build` (h2, 24d_i) | repair sessions | known before the count |
| `tests/valoria`: `test_export_mb_contact` x3, and `export_mb_contact.py --check` | L2 | known before the count |
| `tests/valoria`: `test_names_chain` x3 | fix checks | known before the count |
| `tests/valoria`: `test_mass_battle_partition` | Jordan (`H-1523`, his correction of the matchup or `stand` values) | known before the count |
| `tests/valoria`: the contact-draw tests | fix checks | known before the count |
| `test_stochastic_rout.py::test_per_cell_break_subsumes_the_body_level_one` | Jordan (workplan v17 part 5 §9) | not recorded |
| `test_engine_does_not_import_systems` x4 | fix checks | the count |
| `test_degree_ladder_single_owner` | fix checks | the count |
| `test_import_cycle_game_state_npe` | fix checks | the count |
| `test_oracle_pins` x5 | fix checks | the count |
| `engine/tests` | none red (886 passed) | |
| in play, not a test: `restore` no longer happens | PROMPTS/1 (`ED-IN-0515`: repair, keep all verb rows) | #716 |
| in play, not a test: `revoke` no longer happens | ORDERS/1 and PROMPTS/6 (`ED-IN-0515`) | #704 |


## Left red on purpose (09:40 UTC Dec 24; figures from the choice and odds repair session on tree 6b6de71b9, not re-run by the coordinator)

No test was edited. Each needs a decision that changes play or weakens a test.

- `test_cr17_odds_weighting::test_tau_is_the_largest_grid_value...` (3 seeds): shipped choice temperature 0.1 still keeps over half of readings decided by score, but a larger grid value (0.25) now does too. Keeping 0.1 and dropping "largest" from the test changes nothing in play; moving to 0.25 makes choices more random.
- `test_regard_unit::test_a_strong_loyalty...`: an act against someone held in loyalty is drawn 196 of 200 times at scale 0.2, 141 at 0.4, 0 at 0.8. Fewer competing verbs form since PRs 714 and 751.
- `test_in62_decision_spread::...pursuit_share...`: pursuits decide 139 cast choices against 152 with everyone given the realm mean. Not traced.
