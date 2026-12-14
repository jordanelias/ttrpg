# Trace: MODULES, SEAMS, STUBS AND UNREACHED CODE (read-only; HEAD 8447ae159)

Plane: `modules/`, composition roles, `engine/season/seam/`, stubs and unreached code in `engine/` + `modules/`. Verbs, state fields and settings tables are other agents' planes; where I touch them it is only as the reason a module is dormant.

## METHOD AND ITS LIMITS

Instruments (scratch scripts in `/tmp/claude-0/s/743960779744/scratchpad/trace/`; nothing written to the repo):

1. **Function-call tracer** (`tracer.py`, `sys.setprofile`, call events on every code object under `engine/` and `modules/`). Two runs: `python -m engine.season.harness.populated 2 0` (cap 0: 37 cohort persons, 321 acts, 19 s) and `populated 2` (uncapped: 86 persons, 975 acts, 294 s). Seed 0, PYTHONHASHSEED=0. The union is the "executed" set. The control: `_eff_utter` and 29 other `@effect_for` bodies appear, so the tracer does see decorator-registered dispatch.
2. **AST name-usage census** (`census.py`/`census2.py`/`census3.py`): 206 non-test production files, 4,177 defs (functions, methods, classes). A def is referenced when its simple name occurs as `ast.Name`, `ast.Attribute.attr`, an import alias, or an exact-match string (`"name"`, `"mod:name"`, `"mod.name"`), anywhere in the repo's `.py` files, or as a whole scalar in `.yaml/.json`. References inside the def's own span are dropped. Test refs are counted separately. It iterates: a def whose only referrers are themselves dead is dead (3 passes; 150 defs).
3. `git grep -w` cross-check on every census hit (below).

False-positive risks, observed and not hypothetical:
- **Decorator-registered dispatch** (`@probe`, `@effect_for`, `@requires_predicate`, `@requirement_form`, `@_context`) has no name reference by construction. 108 of the 150 raw hits are this; they are excluded from the tables below and listed as LIVE-BY-REGISTRY.
- **Simple-name collisions** hide dead methods (a method named `get` is "referenced" by any `.get`). The census therefore under-reports dead methods. Treat the dead list as a lower bound.
- **One 2-season run is not a campaign.** "Not executed" means "not executed in two 2-season populated runs", not "never".
- A prior audit already did a symbol census (`proposals/2026-11-12-subsystem-audit-suite/census/C1_unreferenced_symbols.md`); it is advisory (PROPOSED tree) and I did not rely on it, but `DG_auditB4.md:795` names `_cell_radius`, `agg_dr`, `agg_power`, still present.

## COUNTS

| measure | count |
|---|---|
| Composition roles (`composition_roles:`) | 26 (25 callable, 1 `kind: value`) |
| ...LIVE (executed in a populated run, or value row read by a wrapper) | 20 |
| ...REACHED-BUT-OFF (call site live in the loop, gated by a shipped-off arm or withheld verb) | 4 |
| ...HARNESS-ONLY | 2 |
| ...UNREACHED-BY-LOOP | 0 |
| `modules:` contract rows in `module_contracts.yaml` | 23 |
| ...code reached by the loop (`live`/`gated`) | 5 (`social_contest`, `mass_battle`, `combat`, `fieldwork`, `engine_clock`) |
| ...code exists, no loop caller (`unwired`/`deferred`) | 3 (`piety_track`, `threadwork`, `peninsular_strain`) |
| ...NO CODE AT ALL (contract row only) | 15 |
| Code with a composition role but no `modules:` row | 1 (`modules/settlements/`, 10 roles) |
| `NotImplementedError` in non-test engine/modules | 1 (abstract `Requirement.check`, `engine/season/data/requires.py:290`) |
| `stubwire.stub_resolve` production callers | 0 |
| Defs censused (non-test `engine/` + `modules/`) | 4,177 (engine core 2,398; modules 912; harness 831; reference 36) |
| Functions executed in either run | 2,258 (engine core 1,648; modules 604; harness 6) |
| Census: zero non-test refs after iteration | 150 raw; 108 decorator-registered (false positives); **42 real candidates** |
| `harness/` | 38 files, 19,409 lines; 118 `@probe` registered probes, all run through `PROBES` by `run_cases.py:72,112,264` |

## 1. MODULES

### 1a. Composition roles: execution evidence (call counts, populated 2 seasons: cap0 / uncapped)

LIVE (20): `social_contest.roll` 235/781, `.proceeding` 0/98, `.p_carried` 0/1,083, `.obstacle` 862/106,793, `.proof_levels` 235/781, `combat.resolve` 0/14,913, `combat.fight` 0/2,700, `combat.round` 0/6,024, `combat.duel_terms` (value; read at `seam/wrappers/combat.py:265`, not traced), `mass_battle.resolve_field` 0/1, `settlements.larder_draw` 115/7, `.drawn_under` 196/188, `.subsist` 2/2, `.produce` 2/2, `.housing` 37/42, `.fabric` 69/0, `.provision` 0/2, `.fortification` 0/1, `fieldwork.find` 41/10, and `social_contest.bench_read` (call site opened, see table; 0 calls in both runs, so LIVE-UNFIRED).

Note `combat.*`, `proceeding`, `p_carried`, `resolve_field` run only in the uncapped run. `mass_battle` is one field in two seasons (`resolve_field` = 1 call); 33 of its 37 `core/contact.py` functions and 8 of 10 `core/volley.py` functions did not run. Reached, thinly exercised; not a defect.

### 1b. Non-LIVE roles

| item | class | evidence | holder | verdict |
|---|---|---|---|---|
| `social_contest.bench_read` (`proceeding:read_sign`) | LIVE-UNFIRED (conditional) | call chain `witness.py:552` -> `sigma.py:2180 bench_reading` -> `composition.require(BENCH_READ_ROLE)` (`sigma.py:2190`); needs a sitting whose `public_lean` is non-empty and a present witness who is not a decider (`witness.py:550`, `sigma.py:2542`). 0 calls in 98 sittings. Tests: `test_sc_hearing_capabilities.py`, `test_sc02_reception.py` | B24.29 (built, not a stub) | KEEP-ON (unverified whether any campaign fires it) |
| `settlements.exposure` | REACHED-BUT-OFF | `loop/matter.py:1009` runs `_step_call(EXPOSURE)` only when `on_road`; `Fixtures.road_hazard="off"` (`data/fixtures.py:2118`, H-541). 0 calls | B12b.12 calibration; B45.03 and B98.91 to .96 (`workplan_v14.md:644`) | WAITING: road-hazard calibration + B98 sweep |
| `mass_battle.terrain_type_at` | REACHED-BUT-OFF | read by `data/geography.py:100` `route_over`, priced only while `route_pricing="off"` is not `on` (`fixtures.py:2049`). 0 calls | B12b.02/.04 (landed), arm swept at B98 | WAITING: `route_pricing` arm flip |
| `mass_battle.army` (`armyrecord:apply`) | REACHED-BUT-OFF | four army verbs are in `withheld_verbs` (`fixtures.py:1380-1390`, H-156); `loop/effects_army.py:57` runs only from a hand-built act. 0 of 31 `armyrecord.py` functions executed | B22-mb-armies (B22.22 `armies_at_build`, B22.26 withheld release; `armies_at_build` is not in code yet, `git grep` finds 0 hits) | WAITING: B22 |
| `mass_battle.army_order` (`armyrecord:fielded`) | REACHED-BUT-OFF | `seam/wrappers/mass_battle.py:255` called per side that has an army Record; none exists in a built realm | B22-mb-armies | WAITING: B22 |
| `mass_battle.army_options` | HARNESS-ONLY | only caller `harness/military_menu.py:145`; menu is not reachable from the loop | HANDOFF_MB.md; B22 | WAITING: B22 (the menu is the surface a client uses) |
| `mass_battle.army_preset` | HARNESS-ONLY | only caller `harness/army_presets.py:62`; contract row says "shipped off: nothing in the season loop calls it" | B22 (`army_presets.install` kept as the `mustered` arm, `workplan_v12_part33_cont.md:132`) | WAITING: B22 |

### 1c. `modules:` rows with no loop reach

| item | class | evidence | holder | verdict |
|---|---|---|---|---|
| `piety_track` (`systems/characters/sim/conviction.py`, 256 lines) | UNREACHED-BY-LOOP | wiring note: "no caller under `engine/` or `modules/`"; importers outside `systems/`: `engine/tests/test_knots_ed912.py`, `tests/valoria/test_conviction_roster_single_owner.py`, `engine/substrate/descriptors.py` (comment) | none found in v14 (`git grep piety_track` hits only handoff history) | DELETE-CANDIDATE |
| `threadwork` (`systems/threadwork/sim/`, ~1,590 lines in 6 files) | UNREACHED-BY-LOOP | wiring note "13 operations built, zero live callers"; importers: 3 tests plus `tools/export_engine_params.py`, `export_game_constants.py` (param export) | B35-wr-thread (`workplan_v12_part36.md:7`, "threadwork becomes a registered module", plans `NEW modules/threadwork/`) | WAITING: B35 |
| `peninsular_strain` (`systems/overview/sim/ms_track.py`, 92 lines) | UNREACHED-BY-LOOP | `build: deferred`; importers outside `systems/`: `tools/export_game_constants.py` only | none found | DELETE-CANDIDATE (unverified: only the exporter reads it) |
| `fieldwork` `unplugged:` block (`systems/fieldwork/sim/knots.py`, 389 lines) | UNREACHED-BY-LOOP | contract: "UNPLUGGED, not reachable from `find`"; sole importer `engine/tests/test_knots_ed912.py` | IN-32 `fieldwork.form_knot`; v14 `git grep` finds no position | DELETE-CANDIDATE unless IN-32 is live (holder not found in v14) |
| 15 NO-CODE rows: `faction_state`, `npc_behavior`, `npc_memory`, `territorial_piety`, `scene_slate`, `game_director`, `scene_timer`, `audit`, `settlement_layer`, `ci_political`, `victory`, `faction_politics`, `miraculous_event`, `scenario_authoring`, `clock_registry` | NO-CODE contract rows | `sim_module: none` on all; 6 have `doc: null`; resolvers `[ASSUMPTION]` on `npc_behavior`, `npc_memory`, `territorial_piety`, `piety_track`, `peninsular_strain`, `faction_politics`, `miraculous_event`, `scenario_authoring` (`module_contracts.yaml:190,235,258,292,549,784,805`). `faction_state` row kept "because other contracts' `with:` joins name it" (`:179`) | ED-IN-0232 / B03.26 for `faction_state` only | KEEP-ON for `faction_state`; the other 14: holder NONE found, DELETE-CANDIDATE (unverified which tools read the rows) |
| `modules/settlements/` (8 files) vs row `settlement_layer` | CONTRACT MISMATCH | 10 live roles point at `modules.settlements.*` but the only settlements `modules:` row says `sim_module: none`, "code deleted at 29c", `build: design` | none | fix the row (edit the owner), not a deletion |

`combat` row: `doc: systems/combat/combat_engine_v1/` is a path, not `.designs/`; `systems/combat/combat_engine_v1/` holds 2 `.py` files (`capabilities.py`, `state_graph.py`) plus a workbench. Not traced.

## 2. STUBS, PLACEHOLDERS, HELD BRANCHES

There is almost no stub code left. What remains is (a) a stub primitive nobody calls, (b) OFF arms and withheld verbs, (c) one abstract method, (d) provisional data.

| item | class | evidence | holder | verdict |
|---|---|---|---|---|
| `engine/substrate/stubwire.py` (78 lines; `StubResult`, `stub_resolve`, `reset_invocations`) | STUB PRIMITIVE, 0 production callers | `git grep stubwire` in non-test `.py`: only `tools/m1_acceptance.py:88`, `skills/valoria-vector-audit/scripts/structure_audit.py:201,381`, `engine/substrate/__init__.py:6` (docstring). `m1_acceptance.py:76`: "THE HEAD HAS NO STUBWIRE CALLS AT ALL". `m1_acceptance --summary` row 1 reads `0  PASS` (ran it); it cannot read anything else while there are no callers, which is §0.1 pt 2 (an assertion that cannot observe the failure it excludes) unless a caller is added. Tests: `tests/valoria/test_stubwire.py` | ED-IN-0091 plan §2.1 (retired `audit/` plan); no open batch found | DELETE-CANDIDATE (with the m1 row and the `structure_audit` `stub_wired` node) |
| `engine/season/data/requires.py:289` `Requirement.check` raises `NotImplementedError` | abstract base | all 5 concrete forms define `check` (`:311,357,397,444,480`) | n/a | KEEP-ON |
| `modules/combat/ability_primitives.py:171-177` "no tradition attribute -> ungated (stub)" | placeholder branch | only for a raw unit with no `tradition`; production combatants carry one (not verified for every constructor) | none | unverified; cheap to test |
| `modules/mass_battle/equipment/armour.py:8-33` "PROVISIONAL placeholders ... `material`, mass_kg, coverage" | provisional data | 2 of 4 functions executed; `equipment/__init__.py:12` imports it. `git grep armour` in v14 B31 part finds no position for the grounding pass | none found | WAITING: unnamed "grounding pass" (holder NONE) |
| `modules/mass_battle/equipment/weapons.py:25` `WEIGHT_CLASSES` | dead constant | `git grep -w`: 1 hit (its own definition) | none | DELETE-CANDIDATE |
| `modules/mass_battle/config.py:426-544` 8 citations to `designs/audit/2026-06-01-massbattle-stub-wiring/...` | stale provenance (path dissolved) | `designs/` is dissolved (CLAUDE.md §3) | none | editorial; not a stub |
| `Fixtures.withheld_verbs` (`destroy_record`, 4 army verbs, `marshal`, `surrender`, `craft`) | HELD at formation | `fixtures.py:1389`; `_eff_craft`, `_eff_destroy_record`, `_eff_marshal`, `_eff_surrender`, army effects all unexecuted in my runs | H-156; B22 for army verbs | WAITING: B22 (army), H-156 ruling (rest) |
| `route_pricing="off"`, `road_hazard="off"` | OFF arms | `fixtures.py:2049,2118` | B45.03, B98.91 to .96 | WAITING: B98 sweep |

41 of 71 `@effect_for` / `@requires_predicate` bodies under `loop/` were not executed in either run (list in `/tmp/.../trace/` run; verbs plane owns the classification). Examples: `_eff_arrest`, `_eff_build`, `_eff_found`, `_eff_migrate`, `_eff_work`, `_eff_speak`, `_eff_succeed`, `_req_dispatch`, `_req_interrogate`, `_req_succeed`. Unverified whether a longer run fires them.

## 3. UNREACHED CODE

### 3a. Real census candidates (42; decorator-registered excluded)

"test-only" = every non-self reference is under a `tests/` directory. A test that is the only caller of a report function is a **test anchor**: deleting the function means deleting that test.

| item | class | evidence (`git grep -w` confirmed) | holder | verdict |
|---|---|---|---|---|
| `decision/score_parts.py` (139 lines): `ScorePart`, `Citation`, `score_parts`, `heard`/`history` | UNREACHED-BY-LOOP (observer for the player's surface) | no non-test importer; users: `engine/season/tests/test_voices.py`, `test_self_knowledge.py`. Docstring: "an OBSERVER ... a `watch` may call both". `sim_params.json:311` lists the file | B10.54; the player surface (`B41-go-port-gate`, GO) | WAITING: player surface (GO) |
| `decision/sheet.py` (434 lines) | HARNESS-ONLY | importers only `harness/governance_spine`, `play_surface`, `scenarios` | IN-47 / ED-IN-0349 (ratified); GO surface | WAITING: GO surface |
| `boot/realm.py` (2,375 lines), `boot/chooser.py` (39) | HARNESS-ONLY (the game's own entry) | imported only by `harness/*` and tools; nothing in `engine/` calls `build_realm`. The loop has no entry point except instruments | `04` §A.2 boot row; B41-go-port-gate | KEEP-ON (it is the entry; Godot owes the caller) |
| `engine/substrate/stubwire.py` (3 defs) | see section 2 | | | DELETE-CANDIDATE |
| `dice_engine/dice_engine.py:90` `BandExtension` (43 lines) | test-only | 12 test refs; `sigma_leverage.py:417`: "the kernel is retired (B24.33) and a test-local double carries" it | ED-SC-0032 (`proposals/2026-08-28-greenfield-systems-suite/00_INDEX.md:153`, PROPOSED) | DELETE-CANDIDATE unless ED-SC-0032 is live |
| `dice_engine/sigma_leverage.py:185` `effective_ob`; `reference/contest-groundup/engine.py:47` | test-only alias | parity test `engine/tests/test_sigma_leverage_parity.py:413` (alias == `eff_ob`) | none | DELETE-CANDIDATE (alias, with its parity cases) |
| `harness/arc.py`: `ambition_thrusts`, `on_thrust`, `ArcReading`, `_reach`, `read_arcs` | test-only (4 tests) | `arc.py` itself is imported by `aperture`, `chronicle`, `obligee_report`, `storybar` for other names | B51.14 (`workplan_v14_part4.md:72`, `arc.py --threads`) | WAITING: B51.14 |
| `harness/governance_spine.py:891` `run_shape` | test-only | 5 test refs | B43 part (`v13_part3.md:64`) names the file | KEEP-ON |
| `harness/storybar.py:649` `removal_arm`; `harness/chronicle.py:296` `witness_regard` | test-only | proposals `16_PESSIMIST_CORE...` / `02_CHAR_voices...` (PROPOSED) | none in v14 | DELETE-CANDIDATE (unverified) |
| `harness/corpus_run.py:821` `foreign_kinds` | no refs at all | 22 `git grep` hits, all in `proposals/` | REM-10 (proposals) | DELETE-CANDIDATE |
| `seam/wrappers/sigma.py:1454` `_composed_terms` (3 lines) | test-only | 2 test refs | none | DELETE-CANDIDATE |
| `queries/world_q.py:622` `answers_first`, `:656` `cited_kinds` | superseded wrappers | callers now use the combined `filings` read (`world_q.py:668`); other hits are docstrings (`sigma.py:486,1774,2208`, `seam/contest.py:194`) | none | DELETE-CANDIDATE (edit the docstrings too) |
| `queries/world_q.py`: `ending_verdicts` (:1005), `adjournments` (:1038), `commitment_kept` (:4215), `sittings_failed` (:4760) | test-only readers | `sittings_failed` also named in `harness/clocks.py:10` docstring and `queries/clock.py:16`; `commitment_kept` in `U5a_CHAR_owed_amendments.md` (PROPOSED) | none | DELETE-CANDIDATE each (4 test anchors) |
| `queries/person_q.py:1019` `room_as_held` | test-only | docstrings in `chronicle.py:291,300`; `witness_regard` is its only intended caller (also dead) | proposal 02_CHAR | DELETE-CANDIDATE (pair with `witness_regard`) |
| `data/verbs.py:1669` `tenure_kinds_without_an_opener`, `:1678` `arrangements_without_a_disposal_opener`, `:1763` `skills_without_a_verb`, `:3341` `rows_without_a_producer`; `data/matrix.py:222` `assume_partition_row`; `state/carriers.py:1427` `matrix_rows_without_a_field` | report functions; 2 no-ref, 4 test-only | called only by tests (anchors) or named in comments (`rosters.yaml:119`, `harness/report.py:287` calls `assume_partition_row` "kept live so this line means something" but does not call it) | none | KEEP-ON where a test is a blocking guard, else DELETE-CANDIDATE; decide per test |
| `data/files.py:183,215,237` `loop_source`, `decision_modules`, `package_modules`; `data/affiliations.py:73` `_load_incompatible`; `data/tensions.py:226` `cards_replaced` | test anchors | the earlier audit (`17_CENSUS_C1A.md:146`) calls them "guard corpus anchor"; `_load_incompatible` is cited by `rosters.yaml:5452` | n/a | KEEP-ON |
| `modules/combat/weapon_physics.py:470` `armour_defeat_mode` | test-only diagnostic | pinned per weapon in `r3_identity_golden.json` (`vocabulary.py:27`) | none | KEEP-ON (golden pin) |
| `modules/mass_battle/hierarchy/units.py:2707` `Army.total_troops` (test-only), `:2716` `agg_power`, `:2719` `agg_dr` (no refs); `core/contact.py:691` `_cell_radius` (no refs) | dead methods | `units.py:107` comment names `core.contact._cell_radius`; `agg_dr`/`agg_power`/`_cell_radius` in the 2026-11-12 audit as MB dead | none | DELETE-CANDIDATE (3 of 4; `total_troops` has 13 test refs) |
| `data/requires.py` `ContainPath`, `OwnLedger`; `loop/predicates.py` `_req_*`; `loop/effects_*` `_eff_*`; `decision/options.py:836` `_duel_context` | LIVE-BY-REGISTRY | decorator-registered; reach is by `verb_table.yaml`/rosters row; unexecuted in my runs | verbs plane | not dead |

### 3b. `engine/reference/` (lead verified)

| item | class | evidence | holder | verdict |
|---|---|---|---|---|
| `engine/reference/degree-sweep/` (`arm9_forking.py` 560, `arm9_subj.py` 560, `sweep_core.py` 165, `__init__.py` 20 = 1,305) | UNREACHED (no executor) | its own `__init__.py` says "once EXECUTED by the blocking suite ... nothing executes them now". `diff arm9_forking.py arm9_subj.py` = exactly one line (`:99`: `c.verb` vs `(c.verb, c.subject)`). Imports succeed (ran). The directory name has a hyphen, so it is not importable as a package. Only references: `site:` strings in `hole_register.yaml:2112,2277` (read as a text haystack by `corpus_run.py:675-680`, not path-checked) | H-rows' `site:` strings; no batch | DELETE-CANDIDATE (move the `site:` cites to a commit or edit them; one of the two arm9 files is a copy) |
| `engine/reference/contest-groundup/engine.py` (82) + ledger json (83) | frozen oracle, input to a generator | `tools/gen_sigma_parity_goldens.py` reads it; the parity test reads the committed golden table, not the file (`test_sigma_leverage_parity.py:8-25`); generator not in CI | `engine/tests/goldens/sigma_leverage_parity.json` | KEEP-ON (provenance of a kept golden) |

### 3c. `tools/vocab_store.py` (174) and `tools/definitions_store.py` (215) (lead verified)

| item | class | evidence | holder | verdict |
|---|---|---|---|---|
| `tools/definitions_store.py` | UNREACHED from CI/hooks/skills | `git grep` in `.github`, `.githooks`, `.claude`, `skills`, `references/ci_checks_registry.yaml`: 0 hits. Only callers: `tests/valoria/conftest.py:103-115` `_build_the_layer` (its own comment: "NO TEST REQUESTS `generated_layer` NOW", consumers retired) and the parser roster in `test_engine_params_bridge.py:87`. Its output `references/definitions/definitions.yaml` is untracked (`git ls-files references/definitions` = `vocab_source.yaml` only); its sole consumer is a size-cap row in `tools/ci_register_size_check.py:93` for a file that is not in the tree | ED-IN-0077 (Phase 2, armature plan) | DELETE-CANDIDATE |
| `tools/vocab_store.py` | hand-run generator, not in CI | builds `alias_registry.yaml`, `censured_vocabulary.yaml`, `deprecated_terms_registry.yaml`, `synonym_registry.yaml` from `vocab_source.yaml`; those four ARE read by blocking checks (`ci_naming_check.py`, `validate_ed_citations.py`). No `--check` of it appears in CI or the registry, so a drift between source and views is observed by nothing | ED-IN-0078/0160 | KEEP-ON as the owner of a read fact; unverified whether a CI `--check` is owed |

### 3d. `harness/` (38 files, 19,409 lines)

| group | files (lines) | evidence | verdict |
|---|---|---|---|
| Named by CLAUDE.md, CI or `m1_acceptance` | `register` (932; CLAUDE.md §3, CI step at `valoria-ci.yml:480`), `arms` (338; CLAUDE.md §7), `populated` (286; `m1_acceptance.py:86`), `headless` (128) + `invariants` (344; `m1_acceptance.py:84-85`), `delta` (102; CI comment `:427`, `engine/season/__init__.py:26`), `soak` (639; CI `:424`) | | LIVE instrument |
| Named by plan v14 or the skills | `corpus_run` 1301, `run_cases` 321, `report` 318, `aperture` 1444, `scenarios` 727, `storybar` 955, `strife` 518, `governance_spine` 946, `decision_spread` 1007, `pairs` 500, `play_surface` 329, `arc` 399 (B51.14) | skills: `valoria-simplify/SKILL.md:75`, `premise-check/SKILL.md:193` | LIVE instrument |
| Shared fixtures/leaves | `probes` 2925 (118 probes, all run), `carin` 102, `flat_fold` 25, `field_scene` 448, `valley` 434, `scarce` 266, `scene` 261, `strife_data` 141 + `strife_moves.yaml` | each has 2 to 20 importers | LIVE instrument |
| B22 army instruments | `army_presets` 91, `military_menu` 267 | `HANDOFF_MB.md`; roles `army_preset`/`army_options` | WAITING: B22 |
| Single-tests / one-ledger-row instruments | `clocks` 247 (CR-90, 1 test), `conviction_spread` 348 (ED-IN-0214, 1 test), `interactions` 471 (ED-IN-0335, Jordan-requested), `heir_hears` 167 (CR-26, 2 tests), `loops` 551 (IN-24; plan `v12_part32_cont.md:23` names `python -m ...loops -> exit 0`; 0 tests) | each names its ledger row | KEEP-ON |
| **No test, no importer, reading already taken** | `obligee_report` 184 | 0 tests, 0 importers; its figure was recorded at B10-02 (`HANDOFF_IN.md:19`); its plan row IN-18 is a FORK ref | DELETE-CANDIDATE |
| Tracked output | `engine/season/runs/results.json` (11,208 lines) | written by `report.py`; read by `delta.py` | KEEP-ON (delta reads it) |

None of the 38 is a one-off by name; the plan or a ledger row names all but `obligee_report`. `harness/` executes in the 2-season runs as 6 functions only because instruments run on demand.

## PATTERNS (about 190 words)

1. **The season loop has no entry point of its own.** `boot/realm.py`, `boot/chooser.py`, `decision/sheet.py` and `decision/score_parts.py` (about 3,000 lines of game code) are reached only from `harness/` and tests. The caller is owed to the GO port gate. Every run in this tree is an instrument run.
2. **Dormancy is by shipped-off arm or withheld verb, not by stub.** Six of the seven unexecuted roles (`exposure`, `terrain_type_at`, four `mass_battle.army*`) are gated by `road_hazard`, `route_pricing` or `withheld_verbs`, each with a named holder (B22, B45.03, B98.91 to .96). The module code behind them is real and tested.
3. **`stubwire` is a stub primitive with no stubs.** Zero callers; the M1 row that counts its invocations is 0 by construction.
4. **Contract rows outnumber code.** 15 of 23 `modules:` rows have no code, and `modules/settlements/` (10 live roles) has no row that says so.
5. **Test anchors are the commonest kind of unreached code** (about 20 of 42). They are reports and readers kept alive by a test; each deletion needs its test removed in the same commit.
6. **Superseded wrappers survive their docstrings** (`answers_first`, `cited_kinds`).
7. **`engine/reference/degree-sweep/` is a frozen copy with one differing line and no executor.**
