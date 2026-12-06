# Handoff — PC (Personal Combat)

**Pointer index.** Every row names where its fact lives — a ledger id (its LAST row governs), a `path` or
`path:line`, or a command to run. Restate no count, status or date of state here. Narrative:
`HANDOFF_PC_history.md`; finished work: `HANDOFF_PC_closed.md`.

## Open

| item | where it lives | next step |
|---|---|---|
| Batch B42-pc-residue — IN FLIGHT | `workplans/valoria_master_workplan_v13_part2.md` (the batch; `valoria_master_workplan_v14.md` §16.6 amends it); `open cfa3252` | built none · close none · B42.01 to B42.13 and B42.99 remain |
| B18's six red golden tests (the `unarmed` record is not in `r3_identity_golden.json`, `golden_heft_percussion_snapshot.json` or `combat_armour_reference.json`) | PR #650's body, HELD BACK 1; the tests `test_units_refactor_byte_identical`, `test_combat_heft_percussion_snapshot.py` (3), `test_combat_armour_reference.py` (2); `workplans/valoria_master_workplan_v14.md` P15 | Jordan's ruling: re-record the three additively (their generators), or extend the `-m "not shipped_pin"` cut to CI's `tests/valoria` step, which `pytest.ini` reserves to him |
| H-590, the default switch rule over-fires against long weapons and never switches back | `engine/season/hole_register.yaml` H-590 | a design call before a realm person who stocks two weapon kinds fights |
| `arrest` is not built out: no computed act mints a dispensation whose `terms` names a Person, so a heard warrant has nothing to read in the realm (B29's `BUILT OUT` gate for `arrest` unmet; whether a formed arrest on a Person warrant is DRAWN is unmeasured) | `engine/season/requirements.yaml` R-05.b `reading:` (B29.99); the measure in `git show b7d1f0314`; `git log --grep 'Item: B29\.'` for the build | the producer is either `issue`'s `referent_class` (B21.54, an `[ASSUMPTION]` on rulings A-21 and A-22: `verb_table.yaml`'s `issue` row names its revert) or CR-63's custody-to-warrant duty (B24a); B32 owns `pardon`'s `exists:Person` refusals; a later batch editing `opening_set`'s `arrest` narrowing (`workplans/valoria_master_workplan_v12_part33_cont.md`, the line that says `arrest` keeps `warrant_sourced`'s narrowing) reads B29.01's heard-persons block first |
| The duel's measured edges, from B19a's instrument: the certain matchups at the duel cap and the reach edge | `references/mb_contact/duel_grid.json` (cells carrying `"certain":true`; `h_1` of the spear against the sword cells); `python tools/calibrate_mb_contact.py --trust` (check 5 lists the certain cells) | the PC lane decides whether the duel is meant to be this lopsided; B19a tunes nothing |
| B15's held residue: the fight-length window against the yield roll, cell (7,5), the riposte's certain matchups and its counter, the mortal draw's middle band | `registers/editorial_ledger_pc.jsonl` (id `ED-PC-0064`, `needs_jordan`); `engine/season/hole_register.yaml` H-575 (the slope bound's knob), H-576 (left for dead writes as lives), H-577 (the record omits the spared outcome and shaken/rallied), H-578 (the helper is any non-fighter at the place), H-579 (the riposte, the bare-zone draw's mean) | Jordan's ruling on ED-PC-0064; `python -m pytest tests/valoria/test_combat_opposed_rule_shape.py -q` reads the (7,5) red until then |
| CP-T03-06, the survivor's grudge: measured and designed, the BUILD held | `proposals/2026-11-24-b15-14-survivors-grudge.md` (`PROPOSED`; Stage 1 mint and read, Stage 2 the deposit rule only if Stage 1 leaves non-actor patients) | a later batch builds Stage 1 on the design's merge; the reading is in the commit body of B15.14's `Item:` commit |
| PC-10a — duel terms in the module (commit `daae7401`, batch B-Y) | `modules/combat/wrapper.py` (`DUEL_TERMS`, `fight(terms=)`); `modules/combat/config.py` `CFG['YIELD_HEALTH_FRAC']`; `tests/valoria/test_combat_duel_terms.py` | PC-10b is built (`d2847e7b`, B10-11 close two); the season side reads it through `engine/season/hole_register.yaml` H-240, H-255 |
| I1 — the season reaches almost none of the personal-combat engine | PC-10b (duel terms and yield) is built, `d2847e7b` (B10-11 close two); `FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part5.md` PC-06 (a combatant from the person: K-1/K-5, K-5 HELD) | No scheduled closer beyond those; B10-10b is closed (`FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part3.md`, its close-six paragraph) |
| ED-PC-0007 — pessimist-audit PC action-menu consolidation | `registers/editorial_ledger_pc_archive.jsonl` (id `ED-PC-0007`, status deferred) | Reopen only if `combat_engine_v1` grows a discrete player-action menu |
| Channel-leverage residual (§C remainder, Phase 4c) — affinity budget fixed total competence, not per-channel leverage | `phase4_5_plan_v1.md` §4c | Design-laden (Jordan sets per-paradigm strength); re-measure with `python systems/combat/combat_engine_v1/workbench/balance.py context` once scoped (PC-08, `FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part5.md`: LEAVE until named) |
| Abilities-as-access depth (Phase 4b) + game-theoretic layer (Phase 4a) + contact axis (Phase 5) + WS-7 multi-combatant | `phase4_5_plan_v1.md` §Phase 4 / §Phase 5 | Design-gated, no immediate action; WS-7 additionally gated on ED-911 ratification (PC-08, `FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part5.md`) |
| R2 capstone finding — reach-class weapons run above the contested-balance target vs arming | `HANDOFF_PC_history.md`, heading "R2 (closing-distance/facing/grip/contact redesign)" | If a Phase-C engine-scale recalibration starts, read that finding first |

## Standing orders — do not re-raise, do not do

| order | source |
|---|---|
| Do not "restore" E2a's prescribed `strike_point_lever(w, elem_mass, elem_x)` signature — it double-counts mass, pinned by `test_element_lever_does_not_double_count_mass` | `HANDOFF_PC_history.md`, heading "E0–E3 ARE COMPLETE" |
| Do not implement the A7d curvature fix sketch as originally written (`min(1,eff/0.70)` is a no-op against the live population) | `HANDOFF_PC_history.md`, heading "2026-07-26 COMBAT ARC" |
| Never hand-edit a value into the `.gd` side to correct the Python oracle — fix canon, then re-export | `CLAUDE.md` §6, `ED-1050` |
