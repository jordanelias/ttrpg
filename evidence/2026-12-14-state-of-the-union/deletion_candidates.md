# Delete-candidate lines, extracted mechanically from the four I/O traces

Reference only. Each line is quoted from the trace file named; nothing was deleted, and the verdict is the agent's, not a ruling. The traces carry the evidence (file:line) and the named holder where one exists. Approval to delete is Jordan's (user preference: ask first before deleting files or data not created in the session).


## trace_settings.md

| `attribute_level` | `'minor'` | NO-READER | none (a roster `level:` row would resolve it; none ships: rosters.yaml:5274) | H-422 (stale: says B05.10 reads it) | DELETE-CANDIDATE — the roster rows say `minor` literally |

| `effect_rate_gain` | `0` | NO-READER | seam/wrappers/pool.py:209 in `rate()`, which nothing calls | B98.37 BLOCKED ("no live reader"); H-562 | DELETE-CANDIDATE — B98.37 itself says nothing reads it |

| `entrenchment_seasons` | `60` | NO-READER | harness/probes.py:1571 only (probe); `person_q.entrenchment` has no game caller | none (H-row absent) | DELETE-CANDIDATE — a function and a setting no game path calls |

| `nerve_gain` | `0.0` | NO-READER | decision/choose.py:556 via `row.gain`; no `choice_exposure` row ships (rosters.yaml:1939) | B98.15 ("stays 0"); H-480 | DELETE-CANDIDATE — reader code exists, no data row selects it |

| `fault_step` | `None` | GATED-OFF | modules/social_contest/proceeding.py:298,316; sigma.py:1914 | B98.90 BLOCKED (design: no target reading); H-662 | DELETE-CANDIDATE unless B98.90 gets a reading |

| `competence_gain` | `0.0` | ZERO-WEIGHT | queries/person_q.py:3210 via roster row `gain:` (rosters.yaml:5244); loop/witness.py:653 | H-200 only; no B98 position | DELETE-CANDIDATE (no flip scheduled) |

| `confliction_weight` | `0` | ZERO-WEIGHT | decision/choose.py:299 | H-188; v12 part40:68 "stays damped"; no B98 position | DELETE-CANDIDATE (no flip scheduled) |

| `distance_step` | `0.0` | ZERO-WEIGHT | seam/wrappers/sigma.py:1308 | H-555 (B12c.12); no B98 position | DELETE-CANDIDATE (no flip scheduled) |

| `famine_loss` | `0` | ZERO-WEIGHT | loop/matter.py:812 (read in 1 of 3 runs; `loss and ...` skips at 0) | B98.31 BLOCKED (design: no target reading); H-49 | DELETE-CANDIDATE unless B98.31 is given a reading |

| `field_morale_loyalty_gain` | `0` | ZERO-WEIGHT | seam/wrappers/mass_battle.py:363 (read when a field fights: 2 of 3 runs) | H-148; none in B98/plan | DELETE-CANDIDATE (no flip scheduled) |

| `intent_disclosure` | `0.0` | ZERO-WEIGHT | decision/choose.py:1400 | H-190/H-191; v13 part4:228 "no B98 position"; B44.08 only annotates H-191 | DELETE-CANDIDATE (no flip scheduled) |

| `rival_gain` | `0.0` | ZERO-WEIGHT | queries/person_q.py:3456 | B98.16 BLOCKED (design: no target reading); H-180 | DELETE-CANDIDATE unless B98.16 gets a target |

| `telling_privacy` | `0.0` | ZERO-WEIGHT | loop/witness.py:667 | H-197; no B98 position (B98.17 is said_choices) | DELETE-CANDIDATE (no flip scheduled) |

| `watch_step` | `0.0` | ZERO-WEIGHT | sigma.py:1301 | H-554 (B12c.04/.08); no B98 position | DELETE-CANDIDATE (no flip scheduled) |


## trace_state.md

| Rung.yield (+ kind `yield.taken`) | WRITE-ONLY | `loop/matter.py:942` (`object.__setattr__(r, "yield", ...)`) | none. Tests 8, harness 0. The write's own comment says "no reader in the loop branches on it" (matter.py:~950). `yield.taken` is read only by `last_emission_of("yield.taken", rid)` (matter.py:941) to chain the next write's cause | none: no hit in `workplans/` or `hole_register.yaml` for a reader | DELETE-

| Date.fired | WRITE-ONLY | `loop/calendar.py:60` (`d["fired"] = True`) | none: due Dates are found by `due_at == tick` (calendar.py:45); no `.get("fired")` in game | none (v12 part39 mentions "a Date fired twice" only as a falsifier) | DELETE-CANDIDATE for the flag. The `date.fired` Event is live (docket chain) and stays |

| Rung.dates | UNUSED | none (`world.py:699` is `World.dates`, a different thing) | none | no batch. v14 head line 342 lists it as a Layer-1 reading held, "none proposed as an edit" (`04 §B.3`) | DELETE-CANDIDATE. Only holder is ratified `04 §B.3` text; the `unproduced:` cell says "orphan since at least 2026-09-03", no hole row |

| Act[].returned | UNUSED | none | none | the only mention is a U5a instruction copied into `..._v12_part32_cont.md:132` ("declare the chooser as a reader ... -> `Act[].returned`"); no carrier, no code | DELETE-CANDIDATE (a row for a thing that does not exist) |

| Rung.sites, Rung.records | UNUSED | none. `rung.sites.append` / `.records.append` do not occur; `loop/matter.py:~930` calls `sites` "a BACK-REFERENCE NOTHING MAINTAINS" | none (all `.sites` / `.records` hits are `World.sites` / `World.records`) | v14 line 342 (L1-R, `04 §B.3`, HYGIENE-046/-047); the `carriers.py` comment keeps them for "ratified `04 §B.3`" | DELETE-CANDIDATE (same reasoning as Rung.dates) |

| Proposition.support | WRITE-ONLY | `loop/effects_information.py:1655` (`_mint_utterance(support=)`) | none. Harness 1 (`scenarios.py:630`), tests 11. `cited_support` reads the act's `cites` operand, not this field | none: no workplan hit; carriers.py docstring is its own revert instruction ("delete the member and `_eff_utter`'s `support=`") | DELETE-CANDIDATE |

| Scene.decided | WRITE-ONLY (observer reader) | `decision/choose.py:1498` | `harness/chronicle.py:234` only (the observer harness; test 1) | docstring names it a "Layer 1 departure" whose one reader is the chronicle | DELETE-CANDIDATE unless Jordan counts the chronicle as a product surface (then KEEP) |

| Act.reads | UNUSED | none (game mint never sets it) | none (the game hits are `Fixtures.reads`, a different class) | none | DELETE-CANDIDATE |

| Act.changes, Act.contests, Act.stratum | READ-NEVER-WRITTEN by the game mint | only tests and harness hand-built acts. `decision/choose.py:1523` mints `Act(id, actor, verb, payload, via, after)` and nothing else | `resolve.py:931` and `effects_economy.py:91` (`a.changes`); `sides.py:44` ("reading only `a.contests`, which no chooser sets", resolve.py:1766); `resolve.py:1998` (`a.stratum` override, always the sentine

| Other | 6 | `coherence.changed` (no emitter; Person.coherence row); `condition.attached` (no emitter; B32.32); `record.staged` and `tenure.graded` (named only in `write_matrix.yaml` `emits:`; no code literal and no verb row names either; not in the run log); `bond.formed`, `travel.failed` (verb-row kinds, paired) | coherence: B35.10; condition: B32.32; others none | `coherence.changed`, `condition.attached`: WAITIN


## trace_modules.md

| `piety_track` (`systems/characters/sim/conviction.py`, 256 lines) | UNREACHED-BY-LOOP | wiring note: "no caller under `engine/` or `modules/`"; importers outside `systems/`: `engine/tests/test_knots_ed912.py`, `tests/valoria/test_conviction_roster_single_owner.py`, `engine/substrate/descriptors.py` (comment) | none found in v14 (`git grep piety_track` hits only handoff history) | DELETE-CANDIDATE |

| `peninsular_strain` (`systems/overview/sim/ms_track.py`, 92 lines) | UNREACHED-BY-LOOP | `build: deferred`; importers outside `systems/`: `tools/export_game_constants.py` only | none found | DELETE-CANDIDATE (unverified: only the exporter reads it) |

| `fieldwork` `unplugged:` block (`systems/fieldwork/sim/knots.py`, 389 lines) | UNREACHED-BY-LOOP | contract: "UNPLUGGED, not reachable from `find`"; sole importer `engine/tests/test_knots_ed912.py` | IN-32 `fieldwork.form_knot`; v14 `git grep` finds no position | DELETE-CANDIDATE unless IN-32 is live (holder not found in v14) |

| 15 NO-CODE rows: `faction_state`, `npc_behavior`, `npc_memory`, `territorial_piety`, `scene_slate`, `game_director`, `scene_timer`, `audit`, `settlement_layer`, `ci_political`, `victory`, `faction_politics`, `miraculous_event`, `scenario_authoring`, `clock_registry` | NO-CODE contract rows | `sim_module: none` on all; 6 have `doc: null`; resolvers `[ASSUMPTION]` on `npc_behavior`, `npc_memory`, `territorial_piety`,

| `engine/substrate/stubwire.py` (78 lines; `StubResult`, `stub_resolve`, `reset_invocations`) | STUB PRIMITIVE, 0 production callers | `git grep stubwire` in non-test `.py`: only `tools/m1_acceptance.py:88`, `skills/valoria-vector-audit/scripts/structure_audit.py:201,381`, `engine/substrate/__init__.py:6` (docstring). `m1_acceptance.py:76`: "THE HEAD HAS NO STUBWIRE CALLS AT ALL". `m1_acceptance --summary` row 1 rea

| `modules/mass_battle/equipment/weapons.py:25` `WEIGHT_CLASSES` | dead constant | `git grep -w`: 1 hit (its own definition) | none | DELETE-CANDIDATE |

| `engine/substrate/stubwire.py` (3 defs) | see section 2 | | | DELETE-CANDIDATE |

| `dice_engine/dice_engine.py:90` `BandExtension` (43 lines) | test-only | 12 test refs; `sigma_leverage.py:417`: "the kernel is retired (B24.33) and a test-local double carries" it | ED-SC-0032 (`proposals/2026-08-28-greenfield-systems-suite/00_INDEX.md:153`, PROPOSED) | DELETE-CANDIDATE unless ED-SC-0032 is live |

| `dice_engine/sigma_leverage.py:185` `effective_ob`; `reference/contest-groundup/engine.py:47` | test-only alias | parity test `engine/tests/test_sigma_leverage_parity.py:413` (alias == `eff_ob`) | none | DELETE-CANDIDATE (alias, with its parity cases) |

| `harness/storybar.py:649` `removal_arm`; `harness/chronicle.py:296` `witness_regard` | test-only | proposals `16_PESSIMIST_CORE...` / `02_CHAR_voices...` (PROPOSED) | none in v14 | DELETE-CANDIDATE (unverified) |

| `harness/corpus_run.py:821` `foreign_kinds` | no refs at all | 22 `git grep` hits, all in `proposals/` | REM-10 (proposals) | DELETE-CANDIDATE |

| `seam/wrappers/sigma.py:1454` `_composed_terms` (3 lines) | test-only | 2 test refs | none | DELETE-CANDIDATE |

| `queries/world_q.py:622` `answers_first`, `:656` `cited_kinds` | superseded wrappers | callers now use the combined `filings` read (`world_q.py:668`); other hits are docstrings (`sigma.py:486,1774,2208`, `seam/contest.py:194`) | none | DELETE-CANDIDATE (edit the docstrings too) |

| `queries/world_q.py`: `ending_verdicts` (:1005), `adjournments` (:1038), `commitment_kept` (:4215), `sittings_failed` (:4760) | test-only readers | `sittings_failed` also named in `harness/clocks.py:10` docstring and `queries/clock.py:16`; `commitment_kept` in `U5a_CHAR_owed_amendments.md` (PROPOSED) | none | DELETE-CANDIDATE each (4 test anchors) |

| `queries/person_q.py:1019` `room_as_held` | test-only | docstrings in `chronicle.py:291,300`; `witness_regard` is its only intended caller (also dead) | proposal 02_CHAR | DELETE-CANDIDATE (pair with `witness_regard`) |

| `data/verbs.py:1669` `tenure_kinds_without_an_opener`, `:1678` `arrangements_without_a_disposal_opener`, `:1763` `skills_without_a_verb`, `:3341` `rows_without_a_producer`; `data/matrix.py:222` `assume_partition_row`; `state/carriers.py:1427` `matrix_rows_without_a_field` | report functions; 2 no-ref, 4 test-only | called only by tests (anchors) or named in comments (`rosters.yaml:119`, `harness/report.py:287` call

| `modules/mass_battle/hierarchy/units.py:2707` `Army.total_troops` (test-only), `:2716` `agg_power`, `:2719` `agg_dr` (no refs); `core/contact.py:691` `_cell_radius` (no refs) | dead methods | `units.py:107` comment names `core.contact._cell_radius`; `agg_dr`/`agg_power`/`_cell_radius` in the 2026-11-12 audit as MB dead | none | DELETE-CANDIDATE (3 of 4; `total_troops` has 13 test refs) |

| `engine/reference/degree-sweep/` (`arm9_forking.py` 560, `arm9_subj.py` 560, `sweep_core.py` 165, `__init__.py` 20 = 1,305) | UNREACHED (no executor) | its own `__init__.py` says "once EXECUTED by the blocking suite ... nothing executes them now". `diff arm9_forking.py arm9_subj.py` = exactly one line (`:99`: `c.verb` vs `(c.verb, c.subject)`). Imports succeed (ran). The directory name has a hyphen, so it is not im

| `tools/definitions_store.py` | UNREACHED from CI/hooks/skills | `git grep` in `.github`, `.githooks`, `.claude`, `skills`, `references/ci_checks_registry.yaml`: 0 hits. Only callers: `tests/valoria/conftest.py:103-115` `_build_the_layer` (its own comment: "NO TEST REQUESTS `generated_layer` NOW", consumers retired) and the parser roster in `test_engine_params_bridge.py:87`. Its output `references/definitions/defini

| **No test, no importer, reading already taken** | `obligee_report` 184 | 0 tests, 0 importers; its figure was recorded at B10-02 (`HANDOFF_IN.md:19`); its plan row IN-18 is a FORK ref | DELETE-CANDIDATE |


## trace_verbs.md

| construe | FORMED-NOT-ATTEMPTED | f1/o1/a0/x0/r0; formed 1 / att 0; H-949: no reads_otherwise reachable; H-951(d) "what construe is for": Jordan | H-951 (a),(d) Jordan rulings; no batch item names a build (B25.16 closed) | WAITING:H-951 ruling, no build named (DELETE-CANDIDATE if (d) rules it out) |

| interrogate | UNFORMED | f0/o0/a0/x0/r0; formed 0 (8 eligible); requires live `detain` custody; 0 detain tenures made (H-951 (1)) | B26.01 (questioning approach/cost, open); H-951(a),(b) Jordan rulings (no custody route exists) | WAITING:B26.01 + H-951 ruling (DELETE-CANDIDATE if no custody route is ruled) |
