# Code architecture survey (read-only, 2026-12-14, tree clean at HEAD)

Instruments: `ast` import graph (`/tmp/claude-0/s/743960779744/scratchpad/graph.py`, nested imports included, `tests/` and workbenches excluded; 1537 edges, 1097 of them cross-area), `wc`, `grep`, the `--check` of each exporter, `register --requirements`, one pytest file each for the two named tests. I did not trace reach (M4) and the history instrument (M5) was not run; `valoria-game` is a separate repo I cannot see.

## 1. Census (lines are physical, comments and docstrings included)

| area | files | lines |
|---|---|---|
| engine/season core (loop 12167, queries 14666, data 13604, state 6615, seam 5263, decision 4560, boot 2421, manifest 991) | 83 | 60287 |
| engine/season root .py (epistemic 1223, gaps, trace_log) | 4 | 1484 |
| engine/season/harness (instruments, not game) | 38 | 19409 |
| engine/season/tests | 305 | 96438 |
| engine/season YAML (24151 lines; hole_register 9469, rosters 6559, verb_table 3116) | 15 | 24151 |
| modules/* (mass_battle 20001 of which 7083 is one generated data file; combat 6215; social_contest 1659; settlements 490; fieldwork 36) | 66 | 28406 |
| engine/dice_engine / engine/substrate | 5 / 8 | 983 / 681 |
| engine/engine_params JSON (sim_params 57044 lines, season_registries 20460) | 12 | about 93000 |
| tools / tests/valoria / engine/tests | 56 / 100 / 6 | 15817 / 23508 / 1533 |

Tests are 1.6 times the core game code. Largest 15 .py files: test_season_shape.py 10433; world_q.py 8758; contact_table_data.py 7083 (GENERATED, `contact_table_data.py:1`); person_q.py 3716; verbs.py 3446; rosters.py 3403; test_governance_build.py 3126; probes.py 2925; units.py 2853; sigma.py 2725; realm.py 2375; fixtures.py 2308; test_told_by_channel.py 2277; gate.py 2276; options.py 2027.

Longest functions in the core: `build_realm` 949 lines (`boot/realm.py:1427`), `witness` 816 (`loop/witness.py:560`), `_load_verb_table` 704 (`data/verbs.py:957`), `matter` 687, `_opening_set` 578, `questions_for` 439. 19 of 3067 functions exceed 200 lines. Physical lines overstate code: `fixtures.py` is 1617 comment lines of 2308.

## 2. Declared against real

Declared: `04_CODE_ARCHITECTURE.md` §A.2 (lines 127-183): nine modules plus `boot/`; the gate is the only write path; `queries/` and `decision/` hold no token; adapters and `modules/` write nothing and hold no token; seams resolve by composition row.

Held (checked):
- `test_importing_every_engine_module_pulls_in_no_subsystem` passes (18 passed in `tests/valoria/test_engine_does_not_import_systems.py`). By my ast graph, `engine/` outside `engine/season` has no edge into `modules/` or `systems/`.
- No `modules/` file imports another module or `systems/`. Every `modules/` edge into the host goes to one file, `engine.season.queries.inputs` (13 modules), which imports only stdlib (`inputs.py:48-51`). That is the typed-contract leaf `04` describes (`inputs.py:13`).
- Core season never imports `harness/` (zero edges), and `state/` imports nothing above itself. `grep` for a write token in `decision/` and `queries/` finds only docstrings. `mint_token` is called only from `harness/` instruments and the driver.
- No import cycle among modules except the harness pair/sextet below. Area-level mutual pairs (no file cycle): `data`<->`queries` (1 edge: `data/arrangements.py` -> `queries.inputs`, a leaf), `queries`<->`seam` (`queries/cache.py` -> `seam/wrappers/edge,pool`), `loop`<->`seam` (`seam/wrappers/sigma,mass_battle` -> `loop/sides`), `epistemic`<->`seam`.
- Cycles (SCCs>1): `modules.mass_battle.battle_loop`<->`orchestration`; `harness.exercises`<->`run_cases`; and a six-file harness knot `aperture, field_scene, governance_spine, play_surface, scenarios, valley`. All outside the game loop.
- Module state: `modules/combat/wrapper.py:31` rebinds `_TRACE` through a context manager that restores it; `modules/mass_battle/config.py:106` `rebind()` is called only from `systems/mass_battle/sim/variant.py`. Both are instrumentation, contained. `lru_cache` appears on pure functions of static files (`troop_types/table.py:442-484`).

Not held: `engine/reference/degree-sweep/sweep_core.py` imports roughly 28 season modules (the highest fan-out in `engine/` outside the season), but nothing imports it back. See 6.

Hubs by fan-in: `data.rosters` 74, `gaps` 54, `state.carriers` 53, `data.verbs` 49, `world_q` 47, `state.ids` 34, `queries.inputs` 33, `state.gate` 32, `trace_log` 30. Fan-out: `loop/resolve` 34, `seam/wrappers/sigma` 33, `harness/scenarios` 32, `world_q` 29, `harness/governance_spine` 29, `probes` 27, `loop/driver` 26. Hubs are leaves of the right kind (tables, types, gate); the high fan-out files (`sigma.py` 154 functions, `world_q` 363 functions) are the sizeable ones.

## 3. Facts in code

- The season's closed sets and tables are YAML read at runtime: `rosters.yaml` (219 rosters, 14 tables), `verb_table.yaml` (72 verbs), `write_matrix.yaml`, `offices`, `goals`, `arrangements`, `cohorts`, `tensions`, with 9 of them carried to JSON for the port (`season_registries.json`).
- Inline constants in the core are nearly absent: module-level ALL_CAPS literals total 2+3+35+10+21+8+5+4 across loop/decision/data/queries/seam/state/boot/manifest; non-trivial numeric literals inside functions number 10 (loop), 11 (decision), 27 (queries), 3 (seam), 7 (state), 5 (boot) (counted by ast, excluding 0, 1, 2, 3, 10, 100, 0.5, -1). Held.
- The exception is deliberate and sourced: the season's 317 tunables are literal keywords of one `Fixtures(...)` call, `data/fixtures.py:291-2198`, read by `tools/export_sim_params.py` (a single Python owner, which §0.05 allows). Registers as hand-authored Python, not YAML; 305 of 317 values are literals.
- Loaders refuse: `data/rosters.py:load_yaml` rejects duplicate keys (header at `rosters.py:35-45`); `fixtures.py` carries `_check_*` validators; 487 `raise` sites in `data/*.py`; `data/files.py` self-checks its anchor at import (`files.py:~50`).
- Round-trip `--check` run today: composition, season_registries, game_constants, names, descriptors, engine_params, sim_params, troops, battle_orders all exit 0. **`tools/export_mb_contact.py --check` exits 1: STALE CALIBRATION** (`engine_fingerprint` `e3394cac...` in `contact_table_data.py:6` against current `32c4cee2531c`). `tests/valoria/test_export_mb_contact.py`: 3 failed, 1 passed. The combat tree last moved 2026-12-08 (`224e09bb4`), the table 2026-11-30 (`2846ea9dc`). It is not in the CI workflow's `--check` list (grep of `valoria-ci.yml`), so only the pytest suite would show it. Unverified whether it is already known-red.
- Ledger vs workflow drift: `ci_checks_registry.yaml` still says battle_orders has "NO CI step"; `valoria-ci.yml:153` runs it. Minor.

## 4. Hub coupling (hot_files.txt)

| hub | what it is | missing abstraction or the one registration table? |
|---|---|---|
| `rosters.yaml` 37 batches (6559 lines, 219 closed sets) | the closed-set table the loaders validate against | the table everything registers into. A new term is a row. Not an abstraction gap. |
| `verb_table.yaml` 26, `data/verbs.py` 27 | the 72-verb declarative table; `_load_verb_table` is 704 lines | table plus its one loader. Churn is a new verb. The 704-line loader is where cross-validation accretes; it is long, not missing. |
| `hole_register.yaml` 37 (9469 lines, 1.95 MB) | register of inert/assumed features | read only by `harness/` (`register.py:84`, `loops.py:493`, `run_cases.py:126`), never by the loop. The most-edited file in the package is a process ledger. |
| `season_registries.json` 36, `sim_params.json` 34 | GENERATED copies (registries; fixtures plus constants); checked by `--check` | churn is mechanical regeneration; a consequence of the port bridge, not a design signal. |
| `data/fixtures.py` 33 | the tunables call (see 3) | the one table every new tunable joins. |
| `world_q.py` 30, `person_q.py` 22 | 363 and 166 ownerless query functions | accretion: one file of 8758 lines holds queries for every subsystem (settlement, army, governance, strife readings). Judgment: a split by subject would cut touches per batch; nothing in `04` §A.2 requires one file. [CONFIDENCE: medium] |
| `queries/inputs.py` 21 | typed in/out records for all five modules, 1658 lines | by design (the leaf); one file per module would also decouple `modules/*` edits from each other. [CONFIDENCE: low-medium] |
| `state/carriers.py` 24, `decision/options.py` 23, `loop/resolve.py` 17 | the record types; `_opening_set` (578 lines); the fold (`_fold` 271) | carriers are the types every verb writes into; `_opening_set` and `build_realm` are single functions that grow per batch. |
| `test_season_shape.py` 32 (10433 lines, 207 tests), `test_lane_caps.yaml` 29 | the instrument's falsifier file; the test-count ratchet with a warrant row per test | by Jordan's rule, every added test edits the ratchet. Churn is process by design. |

## 5. Godot port boundary

- `godot/` holds 7 `.md` files (1742 lines) and no code; there is no `game/` or `port/` directory here. `valoria-game` is a separate repo I cannot see; the ground truth for the port's data is the 12 files in `engine/engine_params/` (each with an exporter) and `game_constants.json`, whose reader half lives in that repo (`ci_checks_registry.yaml:308`).
- §C.12 (`04:906-928`) maps shapes to Godot constructs; `ED-GO-0002` is the one owner of the engine version (not asserted here).
- Port-hazard observations: 13 non-test files in `engine/` or `modules/` mention `PYTHONHASHSEED` (hash-order dependence acknowledged at each site) and 8 use `Fraction`. These are Python-isms a port must reproduce; nothing here shows the port has been run against them (unverified).
- Python `modules/` carry typed input records in `engine.season.queries.inputs`, so the port of a module needs that file's shapes, not the season loop.

## 6. Dead, duplicate, second owners, scripting drift

- **Duplicate:** `engine/reference/degree-sweep/arm9_forking.py` and `arm9_subj.py` are 560 lines each and differ at one line (`diff`: line 99, the `rec.seen.append` payload). Neither is imported (only `hole_register.yaml:2112,2277` cites `arm9_forking.py`). `sweep_core.py` and `arm9_*` have no importer anywhere; the whole `degree-sweep` directory (1305 lines) is reachable only by hand.
- **No production caller:** `engine/season/decision/score_parts.py` (139 lines) has zero importers in `engine/`, `modules/` or `tools/`; only `tests/test_voices.py` and `test_self_knowledge.py` import it. Its docstring says "the player's surface shows" it, a surface that lives in `valoria-game`. Intent plausible, unverified. `harness/obligee_report.py` (184 lines) is an instrument with no reference outside itself (its own USAGE line).
- **Generated data counted as code:** `modules/mass_battle/core/contact_table_data.py` (7083 lines) and `modules/mass_battle/config.py:106-125` (`rebind` plus a `from config import *` mirror of `EngineConfig` fields) are the shape where one fact (an `EngineConfig` field) has a dataclass, a module-level constant and a JSON export (`mass_battle_v1.json`). Each copy is checked, so this is a cost, not a defect.
- **Second copies by design:** `season_registries.json`, `sim_params.json`, `composition.json`, `mb_contact.json`, `contact_table_data.py` each duplicate an owner and each has a `--check`, one of which is red (3).
- **Closed set spelled inline:** 202 `.kind ==/!=/in` comparisons against bare tenure-kind strings in `engine/season` non-test, non-harness code (hold 106, commit 27, contain 18, oblige 13); the set lives in `rosters.yaml: tenure_kinds` (line 88) and `data/verbs.py::TENURE_KINDS`, but call sites do not name constants. A typo is a silent false, not a refusal. [CONFIDENCE: medium; the tenure-kind set is closed and ruled]
- **Entity special-case:** "the Church" is a distinguished faction, resolved structurally via `church_faction()` (`data/rosters.py:3096`, from the `church_influence` clock's feeders) and used in `decision/choose.py:181,212`, `queries/world_q.py:4825`, `seam/wrappers/sigma.py:411`. The key is data-derived, so this is mild scripting drift: a role no other faction can take. I found no hard-coded person, settlement or faction id strings in the core (`grep` for `fac.`/`set.`/`conv.`/`NPC-` literals returned 0).
- **Verb special-casing:** none found (only tenure-kind collisions with verb names `commit`, `oblige`; `exchange` appears in `sigma.py` 7 times).

## 7. Directions

top-down: PARTLY (`register --requirements`: THE NINE are met 3, partial 5, not_met 1, all doc-status; no execution of R-05). bottom-up: PARTLY (M1, M2 name-matched; M4 reach not run). vertical: SURVEYED (ast graph; blind spot: string seams, which I read from `composition.json`). lateral: PARTLY (M2 by name-matching only). over time: NOT SURVEYED (history not run). diagonal: PARTLY (the hot-file list stood in for I5 co-change).

## Ranked attention

1. **Red calibration gate in the mass-battle/combat seam.** `export_mb_contact --check` exit 1; 3 tests red in `test_export_mb_contact.py`; the engine fingerprint moved with combat changes of 2026-12-08, the table has not been re-measured, and the check is outside CI's `--check` list. Evidence in 3. Next step is a re-measure or a ruling, not a guard.
2. **Five giant single functions at the centre of the loop and realm.** `build_realm` 949, `witness` 816, `_load_verb_table` 704, `matter` 687, `_opening_set` 578 lines; each is a per-batch accretion point (realm.py 19 batches, options.py 23, verbs.py 27). Judgment: distil by splitting along the data they iterate; no behaviour change. [CONFIDENCE: medium]
3. **`world_q.py` (8758 lines, 363 functions, 30 batches) and `queries/inputs.py` (1658) as single-file hubs.** Each batch edits them; the architecture permits splitting. [CONFIDENCE: medium]
4. **The hole register as the biggest churn file for no game reader.** 1.95 MB, 37 batches, harness-only readers; every batch pays for it. Candidate for a process-vs-game cost review under §0.1 pt 5. [CONFIDENCE: medium]
5. **Unreached engine code:** `engine/reference/degree-sweep` (1305 lines; `arm9_forking.py` and `arm9_subj.py` are one-line variants) and `decision/score_parts.py` (no production caller). Show-able dead or hand-run-only code; the second is probably port-bound.
6. **Tenure-kind strings inline (202 sites).** A closed ruled set read by literal string; a typo does not refuse. Touching it would be a pattern sweep. [CONFIDENCE: medium]
7. **Fixtures as a 1900-line keyword call in Python with 1617 comment lines.** Legitimate single owner, yet it is where tuning facts, justification prose and harness arms (`CLOSED_ARMS`, `fixtures.py:2220`) sit together; the notes that justify values are prose in the owner. [CONFIDENCE: low]
8. **Harness knot (six-file cycle) and its size (19409 lines, 38 files).** Outside the game; only a cost if instruments are meant to stay live. Low priority; no game effect.

What held and was checked: engine-no-subsystem test, no module-to-module imports, `modules` write discipline, no season-to-harness edge, token discipline, facts-in-YAML (inline constants near zero), nine of ten exporters green.
