# Handoff — WR (World)

**Pointer index.** Every row names where its fact lives — a ledger id (its LAST row governs), a `path` or `path:line`, or a command to run. Restate no count, status or date of state here. Narrative: `registers/handoffs/HANDOFF_WR_history.md`.

## Open
| item | where it lives | next step |
|---|---|---|
| Batch B12c-material-verbs-and-valley — IN FLIGHT (row in HANDOFF_SE.md) | `registers/handoffs/HANDOFF_SE.md` Open table | deleted at the batch's expunge (D-21) |
| threadwork WR-SCOPE build (`ED-WR-0010`: threadwork IS in scope) — built; three design calls remain | `systems/threadwork/sim/operations.py` (`RESILIENCE_GAIN`, `RESILIENCE_GAIN_SWEEP`, `resist_coherence_cost`, `RESTING_POINT_MEND_BY_DEGREE`, `price_mending`); `systems/threadwork/sim/coherence.py`; `tests/valoria/test_threadwork_mending_parity.py` | (1) `R-14`'s arithmetic is unruled (RULINGS.md Batch 13; `06_operations.md:331-359`): `RESILIENCE_GAIN` ships at the control 0, so the term does nothing until a gain and the slot that fills `actor.resilience` are ruled; (2) own-configuration Mending (`target['configuration_of']`) rolls the ordinary `MENDING_OB` and costs nothing (ED-871), so repeated casts can walk a permanent set to 0 — a cost, a cadence or a harder Ob (`operations.py`, comment above `RESTING_POINT_MEND_BY_DEGREE`); (3) `collective.py` and `opposing.py` refuse a Mending whose `configuration_of` names a participant (only `attempt_mending` routes it), and being mended BY another (§6.8's third case) is not routed. Each reaches `engine/season/` only when a working with a cost runs in the season (IN-06's re-review, `759eefb8`, plugs nothing; WR-01, `FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part4.md`) |
| Port-bridge constants-parity risk from the coherence reshape | `tools/export_game_constants.py --check`; its `MAPPING` (the retired `COHERENCE_*` pairs are gone with their Python owners) | `tools/check_constants_parity.py` tolerates the smaller `MAPPING` (run at PC-12 against `valoria-game@6b0df3d`; output in the PC-12 commit body). What remains (GO-06, `FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part5.md`): the HAND REFRESH of the port's `resources/generated/game_constants.json`, several retired rows behind (`COHERENCE_*`, `OB_FLOOR`, `CI_START`, `VICTORY_SUSTAIN_SEASONS`, `WEAPON_TN_BASE` still in it); another repository, so not done from here |
| B51 era, regime and strife: ruled design and held calls | `proposals/2026-12-07-strife-triggers-and-context-inputs/10_design_ruled_part1.md` to `_part4.md`; `workplans/valoria_master_workplan_v14_part4.md`; `ED-WR-0024`, `ED-WR-0025` (ruled on delegation, 2026-12-12), `ED-IN-0408` | build in the order B51's header gives (Stage 0b before B51.04; B51.19 withdrawn: takings wait on B50.02) |

## Standing orders — do not re-raise, do not do
| order | source |
|---|---|
| none | — |
