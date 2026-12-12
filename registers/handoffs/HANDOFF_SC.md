# Handoff — SC (Social Contest)

**Pointer index.** Every row names where its fact lives — a ledger id (its LAST row governs), a
`path` or `path:line`, or a command to run. Restate no count, status or date of state here.
Narrative: `registers/handoffs/HANDOFF_SC_history.md`; finished work: `HANDOFF_SC_closed.md`.

## Open

| item | where it lives | next step |
|---|---|---|
| Batch B27-sc-proceedings — IN FLIGHT | `workplans/valoria_master_workplan_v12_part31.md` + `_part31_cont.md` (v14 chapter 16 amends); open 6a0af85929a95e0251ceabfcf7b364ee2bf7cd72 | built B27.01 B27.02 B27.03 B27.04 B27.05 B27.06 B27.07 B27.08 B27.09 B27.10 B27.11 B27.12 B27.13 (Falsified) B27.14 B27.19 B27.20 B27.22 B27.23 B27.15 B27.16 B27.18 (Falsified) B27.21 B27.24 B27.25 B27.26 (Falsified) B27.27 B27.30 B27.31 B27.32 (Falsified) B27.99 · close none · B27.17 HELD (B25 open), B27.35 BLOCKED (Jordan) |
| Closed batches B-J, B-N, B-O (first sub-batch) and B-P | `HANDOFF_SC_closed.md`, the section "Moved from Open" (rows verbatim; the commits are the record) | next: the batch `git grep -n 'SC-0' workplans/valoria_master_workplan_v12*.md` names; none open here |
| Proceedings subsystem owns all social contests; the design is ratified AS INTENT (`ED-SC-0039`); build is v9 SC-01 (built, B-N), SC-08 and SC-03b (built, B-O's first sub-batch), SC-02 and SC-04 (built, B-P, `HANDOFF_SC_closed.md`; their residue is held) | `ED-SC-0033`..`ED-SC-0035`, `ED-SC-0039`; `proposals/2026-09-05-proceedings-subsystem/21_RECONCILIATION.md` PHASE 2–4; `FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part4.md` (SC-02) | SC-01, SC-08, SC-03b, SC-02 and SC-04 are built (`HANDOFF_SC_closed.md`); SC-02's re-source build is built at B24.02 |
| PROC-A residue (SC-04) | `world_q.judging_set`, `arrangements.yaml` and its loader `data/arrangements.py` (its production readers are `state/gate.py` and `loop/effects_information.py`; SC-08 pinned them with tests); `FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part3.md` §1's B10-13 paragraph | SC-04's negotiation row landed `bc5d987a`; its residue: the other unseeded games, the `succession` row (CR-35's, H-217) and the un-re-hosted stress cases |
| `ED-SC-0013` fork C (the calibration tolerance), closed by two clauses: equal on matched decisions; no decider means the person's own policy | `registers/editorial_ledger_sc_archive.jsonl` (`ED-SC-0013`); `proposals/2026-11-12-subsystem-audit-suite/proposals/11_GO_fidelity_and_campaign_modes.md` §2 (the clauses) and "Exact edits" 4; instrument: `engine/season/tests/test_rem31_grid_suspension.py::test_automated_and_playable_with_equal_choices_end_at_one_hash`, with the module-scene pins of the port gate once built (`workplans/valoria_master_workplan_v12_part29.md`, B41) | none; the clause "no decider" binds the decider that replaces `modules/combat/fight.py`'s `decide=None` default |

## Standing orders — do not re-raise, do not do

| order | source |
|---|---|
| A port/oracle disagreement is fixed via the ledger + re-export, never a hand-edit into `.gd` | `CLAUDE.md` §6 (ED-1050) |
