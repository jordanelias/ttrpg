# Handoff — SC (Social Contest)

**Pointer index.** Every row names where its fact lives — a ledger id (its LAST row governs), a
`path` or `path:line`, or a command to run. Restate no count, status or date of state here.
Narrative: `registers/handoffs/HANDOFF_SC_history.md`; finished work: `HANDOFF_SC_closed.md`.

## Open

| item | where it lives | next step |
|---|---|---|
| Track R04.c3 — IN FLIGHT (PR 3) | `workplans/valoria_workplan_v16.md` §7.3 card `R04.c3`; id blocks §4.5; open `1dd9b315` | built B28.03, B28.13, B28.14, B32.01, B32.02, B32.03, B32.04, B32.05, B98.02, B98.58, B28.33, B28.34, B28.35, B98.92, B28.31, B28.36, B50.03 · close none · session `session_01Ub36iN98q14Ab4GBPAn8tT` · edits per `Item:` commits (§1.4.9) |
| Track R04.c3j — IN FLIGHT (PR 2) | `workplans/valoria_workplan_v16.md` §7.3 card `R04.c3j`; id blocks §4.5; open `b9f4ecf` | built B32.22, B32.24, B32.25, B32.26, B27.29, B27.32, B27.33, B27.34, S-R04.c3.02, S-R04.c3.03, S-R04.c3.04, S-R04.c3.05 · close final · session session_01Ub36iPhDeonZME77DbwhRK · edits per `Item:` commits (§1.4.9) |
| Closed batches B-J, B-N, B-O (first sub-batch) and B-P | `HANDOFF_SC_closed.md`, the section "Moved from Open" (rows verbatim; the commits are the record) | next: the batch `git grep -n 'SC-0' 81e389745 -- 'workplans/*v12*'` names; none open here |
| Proceedings subsystem owns all social contests; the design is ratified AS INTENT (`ED-SC-0039`); build is v9 SC-01 (built, B-N), SC-08 and SC-03b (built, B-O's first sub-batch), SC-02 and SC-04 (built, B-P, `HANDOFF_SC_closed.md`; their residue is held) | `ED-SC-0033`..`ED-SC-0035`, `ED-SC-0039`; `proposals/2026-09-05-proceedings-subsystem/21_RECONCILIATION.md` PHASE 2–4; `FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part4.md` (SC-02) | SC-01, SC-08, SC-03b, SC-02 and SC-04 are built (`HANDOFF_SC_closed.md`); SC-02's re-source build is built at B24.02 |
| PROC-A residue (SC-04) | `world_q.judging_set`, `arrangements.yaml` and its loader `data/arrangements.py` (its production readers are `state/gate.py` and `loop/effects_information.py`; SC-08 pinned them with tests); `FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part3.md` §1's B10-13 paragraph | SC-04's negotiation row landed `bc5d987a`; its residue: the other unseeded games, the `succession` row (CR-35's, H-217) and the un-re-hosted stress cases |
| `ED-SC-0013` fork C (the calibration tolerance), closed by two clauses: equal on matched decisions; no decider means the person's own policy | `registers/editorial_ledger_sc_archive.jsonl` (`ED-SC-0013`); `proposals/2026-11-12-subsystem-audit-suite/proposals/11_GO_fidelity_and_campaign_modes.md` §2 (the clauses) and "Exact edits" 4; instrument: `engine/season/tests/test_rem31_grid_suspension.py::test_automated_and_playable_with_equal_choices_end_at_one_hash`, with the module-scene pins of the port gate once built (`FORK:81e389745:workplans/valoria_master_workplan_v12_part29.md`, B41 → v16 S-R04.c1, THE COUNT) | none; the clause "no decider" binds the decider that replaces `modules/combat/fight.py`'s `decide=None` default |

## Standing orders — do not re-raise, do not do

| order | source |
|---|---|
| A port/oracle disagreement is fixed via the ledger + re-export, never a hand-edit into `.gd` | `CLAUDE.md` §6 (ED-1050) |
