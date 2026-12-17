# Handoff — GO (Godot)

**Pointer index.** Every row names where its fact lives — a ledger id (its LAST row governs), a `path` or `path:line`, or a command to run. Restate no count, status or date of state here. Narrative: `registers/handoffs/HANDOFF_GO_history.md`.

## Open
| item | where it lives | next step |
|---|---|---|
| Track R04.c1 — IN FLIGHT | `workplans/valoria_workplan_v16.md` §7.9 card `R04.c1`; id blocks §4.5; open b9f4ecf (PR 2) | built B38.74, B38.75, B38.76, B38.77 · close final · session session_01Ub36iP3SJC7ahSpaz5RtdL · PR 2 is B38.74 to .77 (R04.c1/1 merged as #713); functions and keys: `state/carriers.py::View.__slots__`, `loop/deliberate.py` (the `assemble` call), `decision/questions.py::assemble`, `decision/sheet.py` (new readers and row fields), `rosters.yaml` (`portent_kinds`), `data/rosters.py`, `telling.yaml` (new), `harness/chronicle.py::lines` (after R01.readers' B36.03, B36.06; merged, `2e8f69de`), `harness/play_surface.py::reveal` (§1.4.9) |
| port gate (`B41-go-port-gate`) → v16 S-R04.c1 (contract half), THE COUNT (pins) | `FORK:81e389745:workplans/valoria_master_workplan_v12_part2.md` (its batch row), `FORK:81e389745:workplans/valoria_master_workplan_v12_part29.md` | per the batch card; v11's B10-20 card (`FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part3.md` §1) is superseded |

## Standing orders — do not re-raise, do not do
| order | source |
|---|---|
| A port never corrects its oracle in place — fix canon via the ledger and re-export, never hand-edit a value into the `.gd` side | `CLAUDE.md` §6 |
| Do not build from `godot/godot_architecture_specification.md` (STALE REFERENCE, pre-d+σ) | `CLAUDE.md` §6 |
| The player surface is specified by the oracle's readings (`decision/sheet.py`, `harness/play_surface.py`); the UI design set and the stale architecture specification are intent only | `11_GO_design_reference_disposition` (workplan v12 B03.21) |
