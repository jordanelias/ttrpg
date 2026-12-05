# Workplan v13 — lane MB: what remains after adoption (dropped items, register text owed, B98, edges)

## Status: RATIFIED, ED-IN-0406 (adopted 2026-12-05; its inserts into B19, B20, B22, B30 and B31 and its B46 block, folded into B19 as B19.72 to B19.75, are applied in the v12 parts; what remains here is reference for the head; resolves nothing at runtime, CLAUDE.md §0.05; not canon)

## Written against: the working tree at `9dd9455b7` (HEAD, 2026-12-05). Every `SOURCE:` quotes a command run on that tree, `PYTHONHASHSEED=0` on every seeded one.

**What this part holds.** After adoption: (3) the dropped list, (4) the register text owed (the head applies it), (5) the B98 note, (6) the MB parallelism audit (recorded only; no batch GATE is changed by it). Applied elsewhere, in place: B19.71 to B19.75 (`valoria_master_workplan_v12_part27.md`, `_part27_cont.md`), the B20/B22 REQUIREMENT move (`_part30.md`, `_part33.md`), B30.01 clause (5) and B30.05 falsifier (`_part37_cont.md`), B31.20 (`_part39_cont.md`). Ids used: `ED-MB-0102` (B19.72). No H id is used (H-1021..H-1030 returned unused).

**Words.** As v12's MB parts (`_part26.md` "Words"). **Label**: a cell's id `(orig_r, orig_c)`, which built the formation and is never read as a position (`modules/mass_battle/hierarchy/units.py::Unit.cell_ids` docstring). **Live position**: `Unit.cell_positions()`, the one place a cell id becomes a float position.

---

## 3. Dropped (one line each)
- `_distance_steps` (`core/contact.py:103-110`): reads live float positions (`fmath.hypot` between `centroid()`s); the `int()` makes a whole obstacle step, which is a dice obstacle, not a position (ruling: integers are barred from position, not from an Ob). Not a grid defect; HANDOFF text owed (§4).
- `BEHIND_LINE` (`core/exchange.py:42,:97`): compares a live projected depth (`p[0]*ar + p[1]*ac - t_front`) with half a pitch, on floats. Not a label read; HANDOFF text owed.
- `snap_cell`, `_oriented_abs_map`, `cells_to_orig_coords`, `support_engage_frac`: already deleted by `9dd9455b7`; no remaining item names them (`git grep` over `workplans/` → nothing).
- `[UNVERIFIED]`, not taken as items (not read to the depth an item needs; they stay on the HANDOFF row): the `(slot, orig_c)` column ledger (`percell.py::file_key`, 56 `orig_c` hits); `opening_rows: auto` and mixed-depth first lines (deployment reflection); the mean-bin reads in `contact_draw.py` and `_compute_atom_sides`; `ADJACENT_FILE` measuring "beside" on the absolute column axis for a wheeled body (`percell.py:334` compares raw `c`; whether a wheel reaches this path in a fought field was not measured).
- B19.16 (CellTable): B19.72 to B19.75 add no per-cell map (the trigger does not fire).

## 4. Register and handoff text owed (the head applies them)
- `engine/season/hole_register.yaml` H-56, `cite`: append "B30-mb-nested (v12 `_part37_cont.md`) builds a nested MODULE entry at depth 1 under `contest_max_depth` (B30.02, H-87) and re-runs no DELIBERATE; the held half's reader is still absent after B30, so the row stays `measured` and is not re-opened there." (Replaces the eval's "re-opens at B30-mb-nested", which no v12 text carries.)
- `engine/season/hole_register.yaml` H-361, `cite`: no edit now; B19.68 step (k) already owns its re-read. Listed so the head does not double it.
- `engine/season/requirements.yaml` R-04.c4: no edit (`status:` is never edited by a batch, A-114); the next reading record writes the `march` funnel line B22's REQUIREMENT line (`_part33.md`) quotes.
- `registers/handoffs/HANDOFF_MB.md` Open row 2 ("THE GRID IS NOMINAL"): "where it lives" `modules/mass_battle/` → `ED-MB-0102`; strike from its OPEN list `_distance_steps`, `BEHIND_LINE` (§3), and, once B19.74 and B19.75 land, `Unit.propagate_cell_breaks`, `close_ranks`, the four dead names; keep the `[UNVERIFIED]` four and the legacy arm (UNDECIDED 1). Open row 1: "`test_export_mb_contact.py` (stale duel-engine fingerprint)" leaves CARRIED REDS once B19.71 lands.

## 5. B98 positions owed
None: no item adds a setting or ships one at a control value.

## 6. The MB lane's edges: what is real, what is merge-order only
Read from each batch's `GATE:`/`SERIAL EDGES:` lines and the items' `WHERE:` lines (`_part30.md`, `_part33*.md`, `_part37_cont.md`, `_part39_cont.md`, `_part29.md`) against the census (`_part2_cont.md` §5.4). One fact changes every MOVER→MOVER edge: P15 (head `:112`, RATIFIED by #643) defers every re-pin to B99, so "B<n> re-pins before B<m> moves" is no longer a reason for an order; an edge must be a shared symbol or a read-after-write.

| edge (declared) | kept / relaxed | evidence (file::symbol) |
|---|---|---|
| B20 → B19 (batch GATE) | **relaxed to one item edge, B19.68 → B20.23** | B19's remaining items are .67, .68, .69, .71, .99. Shared files, different symbols: `battle_loop.py` (B19.68 `_draw_friction` import and two calls; B20.03 `run_battle`'s `on_window`); `orchestration.py` (B19.68 `_draw_friction`, `__all__`; B20.10 `feigned_retreat_recognized`'s caller); `references/troops.yaml` (B19.67 `contact.exposure`, `stand.*`, ★ `matchups`, `rally_step`, `captured`; B20.08 `orders.obey.step`, B20.10 `doctrines`, B20.17 `doctrines.*.commander_post`); `troops.json` generated (re-derive at merge); `tests/valoria/test_army_battle.py`, `engine/season/tests/test_mass_battle_module.py` (new test functions on both sides). No B20 item names B19.67/.68/.69/.99 (`grep -o "B19\.[0-9][0-9]" _part30*.md` → .06 .20 .22 .27 .52 .54 .57, all closed or POINTER/HELD into B20). Read-after-write: B20.23 lists the named draws and reads whether B19.68 ships 27C-3′'s `fortune` (B19.68 step 4). B20's movers (B20.05, .06, .13, .14, .23) write season-side (`_eff_march`, `observation_terms`, the chooser), not the engine B19.67 sweeps. |
| B22 → B19 | **relaxed (merge-order)** | Shared only `references/troops.yaml` keys (B22.03 `fatigue`, B22.04 `aftermath`, B22.24 `raw_discipline_step`, B22.32 `doctrines` vs B19.67's keys above) and generated `troops.json`. Transitively ordered behind B20 anyway. |
| B22 → B20 | **kept** | Same symbols / read-after-write: `harness/field_scene.py::POLICIES` and `build` (created by B20.11/.12, extended by B22.11/.12); `armyrecord.py::options` (B20.17; B22.02, B22.18, B22.24); `references/troops.yaml::doctrines` (B20.10 writes the rows, B22.32 makes doctrines data). |
| B30 → B20 | **kept** | `battle_loop.py`: B30.03's officers' duel is called at the window B20.03 creates (`run_battle`'s `on_window`). |
| B30 → B22 | **merge-order only (relaxable)** | `field_scene.py::POLICIES` (B30.06 adds `leader_front`, `leader_rear` entries beside B22.11's: one dict, different keys); `seam/wrappers/mass_battle.py` (B22: `field_input`, `_order_of_battle`; B30.05: `resolve`, already serialised behind B23). The behavioural read (B30.05 gate 1 reads `build_realm(2)` after B22.29) is handled either way by B30's own UNDECIDED (5). |
| B31 → B19 | **kept** | B31.20 runs `--trust`/`--spot` on the table B19.71 writes and reads B19.67's `status: calibrated` rows; `references/troops.yaml`/`export_troops.py` chain (B31.03…B31.20). |
| B31 → B20 | **kept** | `hierarchy/units.py`: B31.02's `WHERE:` names `_ORDER_TRIGGER_KINDS` and `_ORDER_SAFE_FIELDS`, the same two symbols B20.09 edits. |
| B31 → B22 | **kept** | B31.07 writes the entry stamina that B22.03 returns in `FieldOutcome` (A-69); `armyrecord.py` (B31.10–B31.12 vs B22's unit row). |
| B41 → B20 | **kept** | read-after-write: B41.08 `module_scenes` keys `scenarios.SCENARIOS` rows B20.11 registers; B41.05 reads `harness/play_surface.py` after B20.21. |
| B19.72 to B19.75 (folded from the proposed B46; no such batch exists) | **item edges only: B19.74, B19.75 → B19.67, inside B19; B19's `GATE:` list gains nothing** | `units.py` shared with B20 (`_ORDER_TRIGGER_KINDS`, `_ORDER_SAFE_FIELDS`, `Order`) and B31 (`_node_advance`, `reform`, `check_drift`, `eff_power`, `in_hand`) by different symbols; `config.py::__all__` and `ci_golden_modes_check.py::FIELD_PINS` with B19.68 (merge-order). |

**Minimal edge set:** B19.71 → B19.67; B19.74, B19.75 → B19.67; B19.68 → B20.23; B20 → B22; B20 → B30; B20 → B31; B22 → B31; B19 → B31; B20 → B41. With B20's batch gate on B19 relaxed to the one item edge, B20 can open now beside B19's remainder; B41's wait shortens with it. Everything else in the table is merge-order on a shared file, which the coordinator handles at merge (v12 §7.3).
