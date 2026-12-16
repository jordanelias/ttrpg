# Handoff — GO (Godot)

**Pointer index.** Every row names where its fact lives — a ledger id (its LAST row governs), a `path` or `path:line`, or a command to run. Restate no count, status or date of state here. Narrative: `registers/handoffs/HANDOFF_GO_history.md`.

## Open
| item | where it lives | next step |
|---|---|---|
| Track R04.c1 — IN FLIGHT | `workplans/valoria_workplan_v16.md` §7.9 card `R04.c1`; id blocks §4.5; open `74607db` (PR 1) | built B41.02, B41.03, B41.04, B41.05, B41.06, B41.07, B41.11, B41.12, GO.07e, S-R04.c1.01, S-R04.c1.02, B39.11, B39.12, B39.13, B39.14, B39.37, B41.13 · close final · session session_01Ub36iLnvNxM8wtHzKwQn9Y · functions and keys named in the claim commit body (§1.4.9) |
| port gate (`B41-go-port-gate`) → v16 S-R04.c1 (contract half), THE COUNT (pins) | `FORK:81e389745:workplans/valoria_master_workplan_v12_part2.md` (its batch row), `FORK:81e389745:workplans/valoria_master_workplan_v12_part29.md` | per the batch card; v11's B10-20 card (`FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part3.md` §1) is superseded |

## Standing orders — do not re-raise, do not do
| order | source |
|---|---|
| A port never corrects its oracle in place — fix canon via the ledger and re-export, never hand-edit a value into the `.gd` side | `CLAUDE.md` §6 |
| Do not build from `godot/godot_architecture_specification.md` (STALE REFERENCE, pre-d+σ) | `CLAUDE.md` §6 |
| The player surface is specified by the oracle's readings (`decision/sheet.py`, `harness/play_surface.py`); the UI design set and the stale architecture specification are intent only | `11_GO_design_reference_disposition` (workplan v12 B03.21) |
