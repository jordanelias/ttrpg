
## PART A -- TOTALS

**Overall total sites: 2426** (kind 1: 49; 2: 341 (incl. 217 event-kind rows `K2e`, 8 prize rows `K2p`, 23 graded-task route rows `K2g`); 3: 125; 4: 307; 5: 467; 6: 146; 7: 220; 8: 569; 9: 202).

Sites per group x kind (a site is one row in Part C):

| group | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 | total | zero-reader | zero-writer | ships-0/off | test-only-caller | harness-only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 governance & factions | 4 | 143 | 17 | 31 | 60 | 29 | 0 | 65 | 0 | **349** | 22 | 5 | 0 | 53 | 4 |
| G2 social contest & epistemics | 8 | 61 | 1 | 30 | 40 | 31 | 136 | 141 | 10 | **458** | 7 | 0 | 9 | 13 | 2 |
| G3 fieldwork/investigation | 2 | 20 | 0 | 2 | 5 | 1 | 2 | 6 | 4 | **42** | 3 | 0 | 0 | 2 | 0 |
| G4 personal combat | 5 | 27 | 2 | 0 | 17 | 24 | 23 | 54 | 38 | **190** | 22 | 0 | 8 | 13 | 0 |
| G5 mass battle | 7 | 36 | 0 | 2 | 16 | 11 | 19 | 14 | 61 | **166** | 28 | 0 | 1 | 13 | 1 |
| G6 settlements & economy | 10 | 45 | 8 | 5 | 40 | 19 | 0 | 61 | 18 | **206** | 8 | 2 | 11 | 9 | 2 |
| G7 world clock & occasions | 9 | 5 | 2 | 0 | 22 | 1 | 0 | 24 | 1 | **64** | 2 | 0 | 5 | 1 | 0 |
| G8 characters/threadwork/sigma/dice | 3 | 2 | 2 | 0 | 5 | 0 | 40 | 20 | 69 | **141** | 8 | 2 | 0 | 8 | 3 |
| G9 cross-cutting chooser & write gate | 1 | 2 | 93 | 237 | 262 | 30 | 0 | 184 | 1 | **810** | 30 | 14 | 25 | 10 | 20 |
| **ALL** | 49 | 341 | 125 | 307 | 467 | 146 | 220 | 569 | 202 | **2426** | 130 | 23 | 59 | 122 | 32 |

Flag counts per kind (rows carrying the flag):

| kind | zero-reader | zero-writer | ships-0/off | test-only-caller | harness-only |
|---|---|---|---|---|---|
| K1 contract rows | 1 | 0 | 0 | 0 | 0 |
| K2 verb table | 43 | 7 | 0 | 88 | 0 |
| K3 write gate | 0 | 8 | 0 | 0 | 0 |
| K4 decision inputs | 6 | 8 | 0 | 4 | 7 |
| K5 query reads | 2 | 0 | 0 | 7 | 17 |
| K6 loop effects | 0 | 0 | 0 | 0 | 0 |
| K7 seam wrappers | 3 | 0 | 0 | 2 | 0 |
| K8 registry loads | 34 | 0 | 59 | 1 | 5 |
| K9 module entry points | 41 | 0 | 0 | 20 | 3 |

## PART B -- EXHAUSTIVE FLAG LISTS (every site carrying a flag; by flag, then group)

Row format: `id | site | file:line | detail`. Detail is the evidence the flag rests on (reference counts, or the sub-case). "aux" flags are listed in Part C only.


### B.zero-reader  (130 sites)


**G1 governance & factions** (22)

- `K2e.106` event-kind found.failed | emitted by verbs: found | R py[0] yaml[0]
- `K2e.145` event-kind raze.failed | emitted by verbs: raze | R py[0] yaml[0]
- `K2e.156` event-kind requisition.failed | emitted by verbs: requisition | R py[0] yaml[0]
- `K2e.167` event-kind revoke.bad_keeps | emitted by verbs: revoke | R py[0] yaml[0]
- `K2e.170` event-kind revoke.no_office | emitted by verbs: revoke | R py[0] yaml[0]
- `K2e.193` event-kind surrender.refused | emitted by verbs: surrender | R py[0] yaml[0]
- `K2e.194` event-kind surrender.unauthorized | emitted by verbs: surrender | R py[0] yaml[0]
- `K2e.28` event-kind carry.failed | emitted by verbs: carry | R py[0] yaml[0]
- `K2e.34` event-kind challenge.refused | emitted by verbs: challenge | R py[0] yaml[0]
- `K2e.49` event-kind confer.no_basis | emitted by verbs: confer | R py[0] yaml[0]
- `K2e.77` event-kind duty.already | emitted by verbs: oblige | R py[0] yaml[0]
- `K2e.78` event-kind duty.bad_binds | emitted by verbs: oblige | R py[0] yaml[0]
- `K2e.87` event-kind establish.no_rung | emitted by verbs: establish | R py[0] yaml[0]
- `K2e.91` event-kind establish.unauthorized | emitted by verbs: establish | R py[0] yaml[0]
- `K2x.13` event-kind (roster only; no verb row emits) record.staged | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{}}; W {"core string-literal sites":0,"first":[]}
- `K2x.17` event-kind (roster only; no verb row emits) standing.band_crossed | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{"test":1}}; W {"core string-literal sites":0,"first":[]}
- `K2x.19` event-kind (roster only; no verb row emits) tenure.graded | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{}}; W {"core string-literal sites":0,"first":[]}
- `K8f.257` Fixtures.fold_legit_ruling | engine/season/data/fixtures.py:1889 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.1
- `K8f.258` Fixtures.fold_legit_brute | engine/season/data/fixtures.py:1892 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.4
- `K8f.259` Fixtures.fold_legit_wrong | engine/season/data/fixtures.py:1895 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.2
- `K8f.260` Fixtures.fold_legit_fall | engine/season/data/fixtures.py:1898 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.5
- `K8f.264` Fixtures.fold_strife_ease | engine/season/data/fixtures.py:1911 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.25

**G2 social contest & epistemics** (7)

- `K2e.102` event-kind forge.failed | emitted by verbs: forge | R py[0] yaml[0]
- `K2e.55` event-kind confession.partial | emitted by verbs: interrogate | R py[0] yaml[0]
- `K2e.67` event-kind destroy.refused | emitted by verbs: destroy_record | R py[0] yaml[0]
- `K2p.7` prize a holding | engine/season/rosters.yaml:1976 (prizes.a holding) | R {"verbs":0}; flag-text: zero-reader(no verb row `contests:` names this prize)
- `K8f.248` Fixtures.fold_heard | engine/season/data/fixtures.py:1861 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.03
- `K8f.251` Fixtures.fold_witness | engine/season/data/fixtures.py:1870 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.1
- `K8r.56` rosters.witness_channel_predicates | engine/season/rosters.yaml:1329 | R accessor-literals core/harn/tools 0/0/0; other-str[0]; at 

**G3 fieldwork/investigation** (3)

- `K2e.195` event-kind survey.failed | emitted by verbs: survey | R py[0] yaml[0]
- `K2e.205` event-kind thread_read.failed | emitted by verbs: thread_read | R py[0] yaml[0]
- `K9s.26` oracle file systems/fieldwork/sim/knots.py | systems/fieldwork/sim/knots.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":1}

**G4 personal combat** (22)

- `K1.9` role combat.round | references/module_contracts.yaml:91 | R {"role-literal-const":[],"yaml_rows":0,"json_module_entry_rows":0,"target_fn_refs":{"test":15,"core":1,"tools":1}}; flag-text: zero-reader(role string; `fight_round` has core refs=1)
- `K2e.206` event-kind train.failed | emitted by verbs: train | R py[0] yaml[0]
- `K7.24` PROVIDER("'estimate'", '_PROVIDER') fn combat.estimate | engine/season/seam/wrappers/combat.py:491 | R infile 0 ext[0]; flag-text: zero-reader(by name); decorator-registered (provider-registered)
- `K7.25` PROVIDER("'believed_estimate'", '_PROVIDER') fn combat.believed_estimate | engine/season/seam/wrappers/combat.py:504 | R infile 0 ext[0]; flag-text: zero-reader(by name); decorator-registered (provider-registered)
- `K9s.10` oracle file systems/combat/combat_engine_v1/workbench/build_levers.py | systems/combat/combat_engine_v1/workbench/build_levers.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.11` oracle file systems/combat/combat_engine_v1/workbench/calibrate_generics.py | systems/combat/combat_engine_v1/workbench/calibrate_generics.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.12` oracle file systems/combat/combat_engine_v1/workbench/catalogue.py | systems/combat/combat_engine_v1/workbench/catalogue.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.13` oracle file systems/combat/combat_engine_v1/workbench/commentary.py | systems/combat/combat_engine_v1/workbench/commentary.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.14` oracle file systems/combat/combat_engine_v1/workbench/export_parity_probe.py | systems/combat/combat_engine_v1/workbench/export_parity_probe.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.15` oracle file systems/combat/combat_engine_v1/workbench/fight_record.py | systems/combat/combat_engine_v1/workbench/fight_record.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.16` oracle file systems/combat/combat_engine_v1/workbench/fight_trace.py | systems/combat/combat_engine_v1/workbench/fight_trace.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.17` oracle file systems/combat/combat_engine_v1/workbench/narrate.py | systems/combat/combat_engine_v1/workbench/narrate.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.18` oracle file systems/combat/combat_engine_v1/workbench/presets.py | systems/combat/combat_engine_v1/workbench/presets.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.19` oracle file systems/combat/combat_engine_v1/workbench/probabilities.py | systems/combat/combat_engine_v1/workbench/probabilities.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.20` oracle file systems/combat/combat_engine_v1/workbench/round_probe.py | systems/combat/combat_engine_v1/workbench/round_probe.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.21` oracle file systems/combat/combat_engine_v1/workbench/scale_census.py | systems/combat/combat_engine_v1/workbench/scale_census.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.22` oracle file systems/combat/combat_engine_v1/workbench/server.py | systems/combat/combat_engine_v1/workbench/server.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.23` oracle file systems/combat/combat_engine_v1/workbench/structure_scan.py | systems/combat/combat_engine_v1/workbench/structure_scan.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.6` oracle file systems/combat/combat_engine_v1/capabilities.py | systems/combat/combat_engine_v1/capabilities.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.7` oracle file systems/combat/combat_engine_v1/state_graph.py | systems/combat/combat_engine_v1/state_graph.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.8` oracle file systems/combat/combat_engine_v1/workbench/armour_participation.py | systems/combat/combat_engine_v1/workbench/armour_participation.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.9` oracle file systems/combat/combat_engine_v1/workbench/balance.py | systems/combat/combat_engine_v1/workbench/balance.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}

**G5 mass battle** (28)

- `K2e.105` event-kind form_unit.refused | emitted by verbs: form_unit | R py[0] yaml[0]
- `K2e.115` event-kind marshal.failed | emitted by verbs: marshal | R py[0] yaml[0]
- `K2e.116` event-kind marshal.refused | emitted by verbs: marshal | R py[0] yaml[0]
- `K2e.117` event-kind marshal.unauthorized | emitted by verbs: marshal | R py[0] yaml[0]
- `K2e.131` event-kind order_unit.refused | emitted by verbs: order_unit | R py[0] yaml[0]
- `K2e.152` event-kind recruit.failed | emitted by verbs: recruit | R py[0] yaml[0]
- `K2e.183` event-kind siege.pressed | emitted by verbs: march | R py[0] yaml[0]
- `K2e.71` event-kind disband_unit.refused | emitted by verbs: disband_unit | R py[0] yaml[0]
- `K2e.95` event-kind field.drawn | emitted by verbs: march | R py[harn1/test5] yaml[0]
- `K7.53` PROVIDER("'estimate'", '_PROVIDER') fn mass_battle.estimate | engine/season/seam/wrappers/mass_battle.py:585 | R infile 0 ext[0]; flag-text: zero-reader(by name); decorator-registered (provider-registered)
- `K9f.10` fn modules/mass_battle/geometry.py::atom_max_width | modules/mass_battle/geometry.py:219 | R {"in_file":0,"by-category":{}}
- `K9f.11` fn modules/mass_battle/geometry.py::body_overlap | modules/mass_battle/geometry.py:339 | R {"in_file":0,"by-category":{}}
- `K9f.12` fn modules/mass_battle/hierarchy/units.py::standoff | modules/mass_battle/hierarchy/units.py:120 | R {"in_file":0,"by-category":{}}
- `K9f.14` fn modules/mass_battle/orderofbattle.py::subformations | modules/mass_battle/orderofbattle.py:339 | R {"in_file":0,"by-category":{}}
- `K9m.38` module file modules/mass_battle/geometry.py | modules/mass_battle/geometry.py | ; flag-text: zero-reader x2: atom_max_width, body_overlap
- `K9m.40` module file modules/mass_battle/hierarchy/units.py | modules/mass_battle/hierarchy/units.py | ; flag-text: zero-reader x1: standoff
- `K9m.43` module file modules/mass_battle/orderofbattle.py | modules/mass_battle/orderofbattle.py | ; flag-text: zero-reader x1: subformations
- `K9s.29` oracle file systems/mass_battle/sim/bat.py | systems/mass_battle/sim/bat.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.30` oracle file systems/mass_battle/sim/cells_probe.py | systems/mass_battle/sim/cells_probe.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.32` oracle file systems/mass_battle/sim/lanchester_signature.py | systems/mass_battle/sim/lanchester_signature.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.33` oracle file systems/mass_battle/sim/mirror_probe.py | systems/mass_battle/sim/mirror_probe.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.35` oracle file systems/mass_battle/sim/pike_probe.py | systems/mass_battle/sim/pike_probe.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.36` oracle file systems/mass_battle/sim/stress.py | systems/mass_battle/sim/stress.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":1}
- `K9s.37` oracle file systems/mass_battle/sim/validators.py | systems/mass_battle/sim/validators.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":7}
- `K9s.39` oracle file systems/mass_battle/sim/walkthrough.py | systems/mass_battle/sim/walkthrough.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.40` oracle file systems/mass_battle/sim/workbench/rout_cascade_sweep.py | systems/mass_battle/sim/workbench/rout_cascade_sweep.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.41` oracle file systems/mass_battle/sim/workbench/server.py | systems/mass_battle/sim/workbench/server.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}
- `K9s.42` oracle file systems/mass_battle/sim/workbench/trace.py | systems/mass_battle/sim/workbench/trace.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}

**G6 settlements & economy** (8)

- `K2e.161` event-kind restore.failed | emitted by verbs: restore | R py[0] yaml[0]
- `K2e.178` event-kind sabotage.failed | emitted by verbs: sabotage | R py[0] yaml[0]
- `K2e.209` event-kind transfer.refused | emitted by verbs: transfer | R py[harn2/test8] yaml[0]
- `K2e.211` event-kind travel.failed | emitted by verbs: migrate, move | R py[0] yaml[0]
- `K2e.216` event-kind work.failed | emitted by verbs: work | R py[0] yaml[0]
- `K2e.23` event-kind build.failed | emitted by verbs: build | R py[0] yaml[0]
- `K2x.5` event-kind (roster only; no verb row emits) condition.attached | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{}}; W {"core string-literal sites":0,"first":[]}
- `K8f.262` Fixtures.fold_partial_price | engine/season/data/fixtures.py:1904 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.5

**G7 world clock & occasions** (2)

- `K8y.29` ENDINGS_CLASSIFIED.yaml:(list) | engine/season/ENDINGS_CLASSIFIED.yaml | 
- `K9s.45` oracle file systems/overview/sim/ms_track.py | systems/overview/sim/ms_track.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}

**G8 characters/threadwork/sigma/dice** (8)

- `K2x.4` event-kind (roster only; no verb row emits) coherence.changed | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{}}; W {"core string-literal sites":0,"first":[]}
- `K8f.149` Fixtures.attribute_level | engine/season/data/fixtures.py:1412 | R get[0+in-file 0] str[0] yaml[0]; shipped='minor'
- `K8j.10` engine_params export sim_params.json | engine/engine_params/sim_params.json | R {"files referencing by name (core/harness/tools/test)":[0,0,5,2],"godot refs":0}; flag-text: zero-reader (0 core+harness python refs; tools/test only)
- `K8j.5` engine_params export game_constants.json | engine/engine_params/game_constants.json | R {"files referencing by name (core/harness/tools/test)":[0,0,1,1],"godot refs":0}; flag-text: zero-reader (0 core+harness python refs; tools/test only)
- `K8r.86` rosters.knowledge_kinds | engine/season/rosters.yaml:2105 | R accessor-literals core/harn/tools 0/0/0; other-str[0]; at 
- `K9s.51` oracle file systems/threadwork/sim/collective.py | systems/threadwork/sim/collective.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":1}
- `K9s.53` oracle file systems/threadwork/sim/opposing.py | systems/threadwork/sim/opposing.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":1}
- `K9s.55` oracle file systems/threadwork/sim/rendering.py | systems/threadwork/sim/rendering.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":0}

**G9 cross-cutting chooser & write gate** (30)

- `K2x.1` event-kind (roster only; no verb row emits) act.ineligible | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{"test":7}}; W {"core string-literal sites":0,"first":[]}
- `K2x.2` event-kind (roster only; no verb row emits) act.refused | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{"test":7}}; W {"core string-literal sites":0,"first":[]}
- `K4.74` fn options._crime_context | engine/season/decision/options.py:751 | R infile 0 ext[0]; flag-text: zero-reader(by name); decorator-registered
- `K4.75` fn options._duel_context | engine/season/decision/options.py:768 | R infile 0 ext[0]; flag-text: zero-reader(by name); decorator-registered
- `K4.76` fn options._defence_context | engine/season/decision/options.py:777 | R infile 0 ext[0]; flag-text: zero-reader(by name); decorator-registered
- `K4c.17` carrier StateChange.spec | engine/season/state/carriers.py:199 | R {"attr-load(core)":0,"getattr(core)":0,"harness":0,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":0,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}
- `K4d.1` operand actor | engine/season/rosters.yaml:2842 (requires_operands.values) | R {"effect_reads":0,"verbs":14}
- `K4d.8` operand floor | engine/season/rosters.yaml:2842 (requires_operands.values) | R {"effect_reads":0,"verbs":0}
- `K5.233` q world_q.answers_first | engine/season/queries/world_q.py:411 | R core-files 0 core-refs 0 infile 0 harn/tools-files 0 test-refs 0; flag-text: zero-reader(by name)
- `K5.235` q world_q.cited_kinds | engine/season/queries/world_q.py:445 | R core-files 0 core-refs 0 infile 0 harn/tools-files 0 test-refs 0; flag-text: zero-reader(by name)
- `K8f.104` Fixtures.speech_kind_terminal_fault | engine/season/data/fixtures.py:1033 | R get[0+in-file 0] str[0] yaml[0]; shipped='removal'
- `K8f.105` Fixtures.denial_detail_outperforms | engine/season/data/fixtures.py:1039 | R get[0+in-file 0] str[0] yaml[0]; shipped='equal'
- `K8f.106` Fixtures.displayed_anger_extracts_concessions | engine/season/data/fixtures.py:1044 | R get[0+in-file 0] str[0] yaml[0]; shipped=False; flag-text: ships-0/off; zero-reader
- `K8f.243` Fixtures.fold_carried | engine/season/data/fixtures.py:1846 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.1
- `K8f.244` Fixtures.fold_accord | engine/season/data/fixtures.py:1849 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.15
- `K8f.245` Fixtures.fold_unmoved | engine/season/data/fixtures.py:1852 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.05
- `K8f.246` Fixtures.fold_accuser | engine/season/data/fixtures.py:1855 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.1
- `K8f.247` Fixtures.fold_acquitted | engine/season/data/fixtures.py:1858 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.2
- `K8f.249` Fixtures.fold_contumacy | engine/season/data/fixtures.py:1864 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.1
- `K8f.250` Fixtures.fold_pressed | engine/season/data/fixtures.py:1867 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.1
- `K8f.252` Fixtures.fold_lost | engine/season/data/fixtures.py:1873 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.05
- `K8f.253` Fixtures.fold_grudge_rig | engine/season/data/fixtures.py:1876 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.3
- `K8f.254` Fixtures.fold_reception | engine/season/data/fixtures.py:1879 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.1
- `K8f.255` Fixtures.fold_brute | engine/season/data/fixtures.py:1882 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.2
- `K8f.256` Fixtures.fold_wrong | engine/season/data/fixtures.py:1885 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.1
- `K8f.263` Fixtures.fold_standing | engine/season/data/fixtures.py:1907 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.5
- `K8f.265` Fixtures.fold_merits_at | engine/season/data/fixtures.py:1914 | R get[0+in-file 0] str[0] yaml[0]; shipped=1.0
- `K8f.266` Fixtures.fold_fade | engine/season/data/fixtures.py:1917 | R get[0+in-file 0] str[0] yaml[0]; shipped=0.25
- `K8j.9` engine_params export season_registries.json | engine/engine_params/season_registries.json | R {"files referencing by name (core/harness/tools/test)":[0,0,2,1],"godot refs":0}; flag-text: zero-reader (0 core+harness python refs; tools/test only)
- `K8p.6` yaml path constant ENDINGS_CLASSIFIED_YAML | engine/season/data/files.py:93 | R {"core files":0,"harness/tools files":0,"test files":0}

### B.zero-writer  (23 sites)


**G1 governance & factions** (5)

- `K2x.13` event-kind (roster only; no verb row emits) record.staged | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{}}; W {"core string-literal sites":0,"first":[]}
- `K2x.17` event-kind (roster only; no verb row emits) standing.band_crossed | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{"test":1}}; W {"core string-literal sites":0,"first":[]}
- `K2x.19` event-kind (roster only; no verb row emits) tenure.graded | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{}}; W {"core string-literal sites":0,"first":[]}
- `K4c.133` carrier Office.binds | engine/season/state/carriers.py:1212 | R {"attr-load(core)":4,"getattr(core)":0,"harness":0,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":0,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}
- `K4c.136` carrier Office.upkeep | engine/season/state/carriers.py:1229 | R {"attr-load(core)":7,"getattr(core)":0,"harness":0,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":0,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}

**G6 settlements & economy** (2)

- `K2x.5` event-kind (roster only; no verb row emits) condition.attached | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{}}; W {"core string-literal sites":0,"first":[]}
- `K3.34` write-row Rung.dates | engine/season/write_matrix.yaml:401 | R {"field-name token refs (Attribute/Name/str)":{"harness":6,"core":11,"test":22,"tools":6}}; W {"verb rows":[],"direct core write sites":[],"harness-only sites":[]}; flag-text: zero-writer(no verb row lists it, no direct core w.write(record_kind,fieldname) site)

**G8 characters/threadwork/sigma/dice** (2)

- `K2x.4` event-kind (roster only; no verb row emits) coherence.changed | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{}}; W {"core string-literal sites":0,"first":[]}
- `K3.16` write-row Person.coherence | engine/season/write_matrix.yaml:216 | R {"field-name token refs (Attribute/Name/str)":{"test":1}}; W {"verb rows":[],"direct core write sites":[],"harness-only sites":[]}; flag-text: zero-writer(no verb row lists it, no direct core w.write(record_kind,fieldname) site)

**G9 cross-cutting chooser & write gate** (14)

- `K2x.1` event-kind (roster only; no verb row emits) act.ineligible | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{"test":7}}; W {"core string-literal sites":0,"first":[]}
- `K2x.2` event-kind (roster only; no verb row emits) act.refused | engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member) | R {"py":{"test":7}}; W {"core string-literal sites":0,"first":[]}
- `K3.1` write-row Act[].returned | engine/season/write_matrix.yaml:87 | R {"field-name token refs (Attribute/Name/str)":{"harness":4,"test":3}}; W {"verb rows":[],"direct core write sites":[],"harness-only sites":[]}; flag-text: zero-writer(no verb row lists it, no direct core w.write(record_kind,fieldname) site)
- `K3.12` write-row Office.modifier | engine/season/write_matrix.yaml:178 | R {"field-name token refs (Attribute/Name/str)":{"core":11,"test":10}}; W {"verb rows":[],"direct core write sites":[],"harness-only sites":[]}; flag-text: zero-writer(no verb row lists it, no direct core w.write(record_kind,fieldname) site)
- `K3.19` write-row Person.traits | engine/season/write_matrix.yaml:258 | R {"field-name token refs (Attribute/Name/str)":{"core":4,"test":15}}; W {"verb rows":[],"direct core write sites":[],"harness-only sites":[]}; flag-text: zero-writer(no verb row lists it, no direct core w.write(record_kind,fieldname) site)
- `K3.2` write-row Claim.confidence | engine/season/write_matrix.yaml:94 | R {"field-name token refs (Attribute/Name/str)":{"core":32,"harness":2,"test":73}}; W {"verb rows":[],"direct core write sites":[],"harness-only sites":[]}; flag-text: zero-writer(no verb row lists it, no direct core w.write(record_kind,fieldname) site)
- `K3.20` write-row Person.manner_offset | engine/season/write_matrix.yaml:265 | R {"field-name token refs (Attribute/Name/str)":{"core":5,"harness":2,"test":1}}; W {"verb rows":[],"direct core write sites":[],"harness-only sites":[]}; flag-text: zero-writer(no verb row lists it, no direct core w.write(record_kind,fieldname) site)
- `K3.27` write-row Proposition.* | engine/season/write_matrix.yaml:344 | R {"field-name token refs (Attribute/Name/str)":{"core":40}}; W {"verb rows":[],"direct core write sites":[],"harness-only sites":[]}; flag-text: zero-writer(no verb row lists it, no direct core w.write(record_kind,fieldname) site)
- `K4c.15` carrier StateChange.field | engine/season/state/carriers.py:197 | R {"attr-load(core)":8,"getattr(core)":0,"harness":6,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":0,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}
- `K4c.16` carrier StateChange.delta | engine/season/state/carriers.py:198 | R {"attr-load(core)":6,"getattr(core)":0,"harness":0,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":0,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}
- `K4c.17` carrier StateChange.spec | engine/season/state/carriers.py:199 | R {"attr-load(core)":0,"getattr(core)":0,"harness":0,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":0,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}
- `K4c.64` carrier Act.changes | engine/season/state/carriers.py:739 | R {"attr-load(core)":33,"getattr(core)":0,"harness":20,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":0,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}; flag-text: zero-writer (name shared by 1 other carrier fields)
- `K4c.66` carrier Act.contests | engine/season/state/carriers.py:741 | R {"attr-load(core)":44,"getattr(core)":3,"harness":1,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":0,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}
- `K4c.68` carrier Act.stratum | engine/season/state/carriers.py:756 | R {"attr-load(core)":11,"getattr(core)":6,"harness":2,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":0,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}

### B.ships-0/off  (59 sites)


**G2 social contest & epistemics** (9)

- `K8f.134` Fixtures.telling_privacy | engine/season/data/fixtures.py:1258 | R get[core1/test1+in-file 0] str[core1/test3] yaml[verb1/rost1]; W sets[test1]; shipped=0.0
- `K8f.153` Fixtures.rank_step | engine/season/data/fixtures.py:1442 | R get[core1+in-file 0] str[core1] yaml[verb5/rost1]; shipped=0.0
- `K8f.154` Fixtures.cross_chain_step | engine/season/data/fixtures.py:1449 | R get[core1/test1+in-file 0] str[core1/test2] yaml[verb1/rost1]; W sets[test1]; shipped=0.0
- `K8f.155` Fixtures.faction_power_step | engine/season/data/fixtures.py:1457 | R get[core1+in-file 0] str[core1/test1] yaml[verb1/rost1]; W sets[test1]; shipped=0.0
- `K8f.166` Fixtures.connection_chance | engine/season/data/fixtures.py:1536 | R get[core1/test1+in-file 0] str[core1/test3] yaml[rost1]; W sets[test2]; shipped=0.0
- `K8f.186` Fixtures.self_told_floor | engine/season/data/fixtures.py:1659 | R get[core1+in-file 0] str[core1/test1] yaml[0]; W sets[test1]; shipped=0.0
- `K8f.187` Fixtures.notice_arm | engine/season/data/fixtures.py:1666 | R get[core1+in-file 0] str[core1/test4] yaml[rost3]; W sets[test4]; shipped='off'
- `K8f.269` Fixtures.fault_step | engine/season/data/fixtures.py:1938 | R get[0+in-file 0] str[core3/test1] yaml[0]; shipped=None
- `K8f.295` Fixtures.ci_mu_shift_on | engine/season/data/fixtures.py:2055 | R get[core1+in-file 0] str[core2/test2] yaml[rost2]; shipped=False

**G4 personal combat** (8)

- `K8f.169` Fixtures.scar_season_cap | engine/season/data/fixtures.py:1559 | R get[core1+in-file 0] str[core1/test1] yaml[rost1]; W sets[test1]; shipped=None
- `K8f.172` Fixtures.scar_lean_floor | engine/season/data/fixtures.py:1574 | R get[core1+in-file 0] str[core1/test1] yaml[0]; shipped=0.0
- `K8f.173` Fixtures.scar_vindication | engine/season/data/fixtures.py:1579 | R get[core1+in-file 0] str[core1/test1] yaml[rost1]; shipped='off'
- `K8f.183` Fixtures.crisis_obstacle | engine/season/data/fixtures.py:1642 | R get[core2+in-file 1] str[core2/test1] yaml[0]; W sets[test1]; shipped=None
- `K8f.58` Fixtures.body_mend | engine/season/data/fixtures.py:715 | R get[core1+in-file 0] str[core1/test1] yaml[0]; W sets[test1]; shipped=False
- `K8f.88` Fixtures.combat_wounded_above | engine/season/data/fixtures.py:894 | R get[core3/test1+in-file 0] str[core3/test6] yaml[rost1]; W sets[test5]; shipped=None
- `K8f.98` Fixtures.scar_excludes_actor | engine/season/data/fixtures.py:977 | R get[core1+in-file 0] str[core1] yaml[0]; shipped=False
- `K8f.99` Fixtures.scar_weight_shift | engine/season/data/fixtures.py:989 | R get[core16/harn4/test4+in-file 0] str[core16/harn4/test8] yaml[0]; W sets[test4]; shipped=0

**G5 mass battle** (1)

- `K8f.92` Fixtures.field_morale_loyalty_gain | engine/season/data/fixtures.py:926 | R get[core1+in-file 0] str[core1] yaml[0]; shipped=0

**G6 settlements & economy** (11)

- `K8f.37` Fixtures.season_spell_draw | engine/season/data/fixtures.py:562 | R get[core2+in-file 1] str[core2/test3] yaml[0]; W sets[test2]; shipped=[]
- `K8f.38` Fixtures.season_endurance | engine/season/data/fixtures.py:568 | R get[core1+in-file 0] str[core1] yaml[rost1]; shipped=0
- `K8f.39` Fixtures.territory_yield_scale | engine/season/data/fixtures.py:574 | R get[core2/test3+in-file 0] str[core3/test3] yaml[rost1]; W sets[core1]; shipped=[]
- `K8f.60` Fixtures.famine_loss | engine/season/data/fixtures.py:729 | R get[core1+in-file 0] str[core1/test1] yaml[0]; W sets[test1]; shipped=0
- `K8f.61` Fixtures.regrow_seasons | engine/season/data/fixtures.py:736 | R get[core1/test2+in-file 0] str[core1/test3] yaml[writ1]; W sets[test1]; shipped=0
- `K8f.66` Fixtures.wear_draw | engine/season/data/fixtures.py:766 | R get[core1+in-file 0] str[core1/test1] yaml[0]; W sets[test1]; shipped=False
- `K8f.67` Fixtures.wear_draw_pool | engine/season/data/fixtures.py:767 | R get[0+in-file 0] str[core2/test3] yaml[0]; W sets[test1]; shipped=None
- `K8f.68` Fixtures.wear_draw_ob_step | engine/season/data/fixtures.py:768 | R get[0+in-file 0] str[core2/test2] yaml[0]; W sets[test1]; shipped=None
- `K8f.69` Fixtures.ending_draw | engine/season/data/fixtures.py:776 | R get[core1+in-file 0] str[core1/test1] yaml[0]; W sets[test1]; shipped=False
- `K8f.70` Fixtures.ending_draw_pool_step | engine/season/data/fixtures.py:777 | R get[0+in-file 0] str[core2/test2] yaml[0]; W sets[test1]; shipped=None
- `K8f.71` Fixtures.ending_draw_ob | engine/season/data/fixtures.py:778 | R get[0+in-file 0] str[core2/test2] yaml[0]; W sets[test1]; shipped=None

**G7 world clock & occasions** (5)

- `K8f.296` Fixtures.ci_theocratic_occasion_on | engine/season/data/fixtures.py:2057 | R get[core1+in-file 0] str[core2/test2] yaml[rost1]; shipped=False
- `K8f.297` Fixtures.ci_church_decline_on | engine/season/data/fixtures.py:2059 | R get[0+in-file 0] str[core2/test2] yaml[rost1]; shipped=False
- `K8f.299` Fixtures.turmoil_vassal_war_on | engine/season/data/fixtures.py:2063 | R get[core1+in-file 0] str[core1/test3] yaml[0]; shipped=False
- `K8f.64` Fixtures.age_at_build | engine/season/data/fixtures.py:750 | R get[core2/test1+in-file 0] str[core2/test3] yaml[0]; W sets[test1]; shipped=0
- `K8f.96` Fixtures.field_provisioning | engine/season/data/fixtures.py:960 | R get[core2/test4+in-file 0] str[core2/test7] yaml[verb1]; W sets[test3]; shipped=False

**G9 cross-cutting chooser & write gate** (25)

- `K8f.100` Fixtures.confliction_weight | engine/season/data/fixtures.py:997 | R get[core1+in-file 0] str[core1] yaml[0]; shipped=0
- `K8f.102` Fixtures.refusal_axis | engine/season/data/fixtures.py:1017 | R get[core1/harn1/test1+in-file 0] str[core1/harn1/test7] yaml[0]; W sets[test6]; shipped=None
- `K8f.103` Fixtures.scruple_temperature | engine/season/data/fixtures.py:1023 | R get[core1+in-file 0] str[core1/test1] yaml[0]; W sets[test1]; shipped=0.0
- `K8f.106` Fixtures.displayed_anger_extracts_concessions | engine/season/data/fixtures.py:1044 | R get[0+in-file 0] str[0] yaml[0]; shipped=False
- `K8f.113` Fixtures.rival_gain | engine/season/data/fixtures.py:1097 | R get[core1+in-file 0] str[core1/test3] yaml[0]; W sets[test3]; shipped=0.0
- `K8f.114` Fixtures.intent_disclosure | engine/season/data/fixtures.py:1106 | R get[core1/test1+in-file 0] str[core1/harn1/test6] yaml[verb1]; W sets[test5]; shipped=0.0
- `K8f.133` Fixtures.record_concluders | engine/season/data/fixtures.py:1248 | R get[core1+in-file 0] str[core1/test5] yaml[0]; W sets[test5]; shipped=0
- `K8f.136` Fixtures.competence_gain | engine/season/data/fixtures.py:1278 | R get[test3+in-file 0] str[test9] yaml[rost1]; W sets[test6]; shipped=0.0
- `K8f.146` Fixtures.confer_fit_weight | engine/season/data/fixtures.py:1394 | R get[core1+in-file 0] str[core1/test4] yaml[0]; W sets[test4]; shipped=0.0
- `K8f.167` Fixtures.sworn_bond | engine/season/data/fixtures.py:1545 | R get[harn1/core6/test2+in-file 0] str[harn1/core6/test3] yaml[0]; W sets[test1]; shipped=0.0
- `K8f.174` Fixtures.stance_clamp | engine/season/data/fixtures.py:1585 | R get[core1+in-file 0] str[core1/test1] yaml[0]; W sets[test1]; shipped=False
- `K8f.177` Fixtures.temper_gain | engine/season/data/fixtures.py:1605 | R get[0+in-file 0] str[test4] yaml[rost1]; W sets[test4]; shipped=0.0
- `K8f.178` Fixtures.aim_gain | engine/season/data/fixtures.py:1612 | R get[core1+in-file 0] str[core1/test2] yaml[0]; W sets[test2]; shipped=0.0
- `K8f.179` Fixtures.risk_gain | engine/season/data/fixtures.py:1620 | R get[core1+in-file 0] str[core1/test2] yaml[0]; W sets[test2]; shipped=0.0
- `K8f.181` Fixtures.nerve_gain | engine/season/data/fixtures.py:1631 | R get[0+in-file 0] str[test2] yaml[0]; W sets[test1]; shipped=0.0
- `K8f.184` Fixtures.npc_decider_roles | engine/season/data/fixtures.py:1649 | R get[core1+in-file 1] str[core1/harn1] yaml[0]; W sets[harn1]; shipped=[]
- `K8f.277` Fixtures.route_pricing | engine/season/data/fixtures.py:1980 | R get[core2/test1+in-file 0] str[core2/test4] yaml[rost1]; W sets[test3]; shipped='off'
- `K8f.278` Fixtures.road_hazard | engine/season/data/fixtures.py:1986 | R get[core1+in-file 0] str[core1/test2] yaml[0]; W sets[test2]; shipped='off'
- `K8f.294` Fixtures.ci_pursuit_gain_on | engine/season/data/fixtures.py:2053 | R get[core1+in-file 0] str[core3/test2] yaml[rost1]; shipped=False
- `K8f.298` Fixtures.turmoil_violence_relief_on | engine/season/data/fixtures.py:2061 | R get[0+in-file 0] str[core3/test2] yaml[rost1]; shipped=False
- `K8f.300` Fixtures.nation_functions_on | engine/season/data/fixtures.py:2065 | R get[0+in-file 0] str[test4] yaml[goal2]; shipped=False
- `K8f.62` Fixtures.age_step | engine/season/data/fixtures.py:748 | R get[core2/test2+in-file 0] str[core3/test11] yaml[0]; W sets[test8]; shipped=0.0
- `K8f.63` Fixtures.illness_rate | engine/season/data/fixtures.py:749 | R get[core2/test2+in-file 0] str[core3/test7] yaml[0]; W sets[test4]; shipped=0.0
- `K8f.65` Fixtures.lattice_coupling | engine/season/data/fixtures.py:758 | R get[core3/test1+in-file 0] str[core3/test5] yaml[0]; W sets[test4]; shipped=0
- `K8f.73` Fixtures.arrival_report | engine/season/data/fixtures.py:789 | R get[core1+in-file 0] str[core1] yaml[rost2]; shipped='off'

### B.test-only-caller  (122 sites)


**G1 governance & factions** (53)

- `K2e.107` event-kind found.refused | emitted by verbs: found | R py[test7] yaml[0]
- `K2e.108` event-kind give.refused | emitted by verbs: give | R py[test9] yaml[0]
- `K2e.111` event-kind issue.refused | emitted by verbs: issue | R py[test4] yaml[0]
- `K2e.128` event-kind office.unrecognised | emitted by verbs: establish | R py[test2] yaml[0]
- `K2e.132` event-kind pardon.refused | emitted by verbs: pardon | R py[test3] yaml[0]
- `K2e.138` event-kind petition.refused | emitted by verbs: petition | R py[test2] yaml[0]
- `K2e.142` event-kind plot.refused | emitted by verbs: conspire, conspire | R py[test6] yaml[0]
- `K2e.146` event-kind raze.refused | emitted by verbs: raze | R py[test4] yaml[0]
- `K2e.15` event-kind arrest.refused | emitted by verbs: arrest | R py[test8] yaml[0]
- `K2e.154` event-kind release.refused | emitted by verbs: release | R py[test11] yaml[0]
- `K2e.157` event-kind requisition.refused | emitted by verbs: requisition | R py[test7] yaml[0]
- `K2e.159` event-kind requisition.unauthorized | emitted by verbs: requisition | R py[test1] yaml[0]
- `K2e.163` event-kind retain.accepted | emitted by verbs: retain | R py[test3] yaml[0]
- `K2e.164` event-kind retain.declined | emitted by verbs: retain | R py[test6] yaml[0]
- `K2e.165` event-kind retain.refused | emitted by verbs: retain | R py[test1] yaml[0]
- `K2e.166` event-kind revocation.resisted | emitted by verbs: revoke | R py[test4] yaml[0]
- `K2e.168` event-kind revoke.no_disposal | emitted by verbs: revoke | R py[test1] yaml[0]
- `K2e.169` event-kind revoke.no_holder | emitted by verbs: revoke | R py[test1] yaml[0]
- `K2e.17` event-kind arrest.unauthorized | emitted by verbs: arrest | R py[test1] yaml[0]
- `K2e.171` event-kind revoke.no_resolution | emitted by verbs: revoke | R py[test4] yaml[0]
- `K2e.172` event-kind revoke.refused | emitted by verbs: revoke | R py[test9] yaml[0]
- `K2e.173` event-kind revoke.unauthorized | emitted by verbs: revoke | R py[test7] yaml[0]
- `K2e.181` event-kind seize.refused | emitted by verbs: seize | R py[test10] yaml[0]
- `K2e.182` event-kind seize.unauthorized | emitted by verbs: seize | R py[test4] yaml[0]
- `K2e.191` event-kind succession.contested | emitted by verbs: succeed | R py[test2] yaml[0]
- `K2e.29` event-kind carry.refused | emitted by verbs: carry | R py[test6] yaml[0]
- `K2e.3` event-kind appointment.resisted | emitted by verbs: confer | R py[test4] yaml[0]
- `K2e.31` event-kind case.refused | emitted by verbs: open_case | R py[test10] yaml[0]
- `K2e.32` event-kind case.unauthorized | emitted by verbs: open_case | R py[test1] yaml[0]
- `K2e.33` event-kind challenge.issued | emitted by verbs: challenge | R py[test7] yaml[0]
- `K2e.44` event-kind confer.across_chains | emitted by verbs: confer | R py[test1] yaml[0]
- `K2e.45` event-kind confer.bad_conferee | emitted by verbs: confer | R py[test4] yaml[0]
- `K2e.46` event-kind confer.bad_term | emitted by verbs: confer | R py[test1] yaml[0]
- `K2e.47` event-kind confer.displacement_unauthorized | emitted by verbs: confer | R py[test2] yaml[0]
- `K2e.48` event-kind confer.held | emitted by verbs: confer | R py[test3] yaml[0]
- `K2e.50` event-kind confer.no_office | emitted by verbs: confer | R py[test1] yaml[0]
- `K2e.51` event-kind confer.refused | emitted by verbs: confer | R py[test20] yaml[0]
- `K2e.52` event-kind confer.unauthorized | emitted by verbs: confer | R py[test5] yaml[0]
- `K2e.62` event-kind covenant.refused | emitted by verbs: covenant | R py[test3] yaml[0]
- `K2e.66` event-kind declare.refused | emitted by verbs: declare | R py[test1] yaml[0]
- `K2e.69` event-kind determine.declared | emitted by verbs: determine | R py[test1] yaml[0]
- `K2e.70` event-kind determine.refused | emitted by verbs: determine | R py[test19] yaml[0]
- `K2e.73` event-kind dispatch.refused | emitted by verbs: dispatch | R py[test4] yaml[0]
- `K2e.79` event-kind duty.banned | emitted by verbs: oblige | R py[test2] yaml[0]
- `K2e.80` event-kind duty.no_seat | emitted by verbs: oblige | R py[test1] yaml[0]
- `K2e.81` event-kind duty.own_seat | emitted by verbs: oblige | R py[test2] yaml[0]
- `K2e.84` event-kind establish.no_basis | emitted by verbs: establish | R py[test2] yaml[0]
- `K2e.85` event-kind establish.no_filler | emitted by verbs: establish | R py[test1] yaml[0]
- `K2e.86` event-kind establish.no_office | emitted by verbs: establish | R py[test15] yaml[0]
- `K2e.88` event-kind establish.reduces_grant | emitted by verbs: establish | R py[test3] yaml[0]
- `K2e.89` event-kind establish.refounding | emitted by verbs: establish | R py[test3] yaml[0]
- `K2e.90` event-kind establish.refused | emitted by verbs: establish | R py[test6] yaml[0]
- `K5.251` q world_q.ending_verdicts | engine/season/queries/world_q.py:813 | R core-files 0 core-refs 0 infile 0 harn/tools-files 0 test-refs 3

**G2 social contest & epistemics** (13)

- `K2e.103` event-kind forge.refused | emitted by verbs: forge | R py[test1] yaml[0]
- `K2e.110` event-kind interrogation.refused | emitted by verbs: interrogate | R py[test3] yaml[0]
- `K2e.188` event-kind speech.unheard | emitted by verbs: speak | R py[test5] yaml[0]
- `K2e.22` event-kind bond.formed | emitted by verbs: tie / knot | R py[test4] yaml[0]
- `K2e.41` event-kind conceal.failed | emitted by verbs: conceal | R py[test1] yaml[0]
- `K2e.42` event-kind conceal.refused | emitted by verbs: conceal | R py[test4] yaml[0]
- `K2e.5` event-kind argument.refused | emitted by verbs: argue | R py[test9] yaml[0]
- `K2e.53` event-kind confession.full | emitted by verbs: interrogate | R py[test1] yaml[0]
- `K2e.54` event-kind confession.made | emitted by verbs: interrogate | R py[test1] yaml[0]
- `K2e.56` event-kind confession.withheld | emitted by verbs: interrogate | R py[test5] yaml[0]
- `K2e.58` event-kind construal.impossible | emitted by verbs: construe | R py[test1] yaml[0]
- `K2e.64` event-kind create_record.refused | emitted by verbs: create_record | R py[test10] yaml[0]
- `K7.151` fn sigma._composed_terms | engine/season/seam/wrappers/sigma.py:1202 | R infile 0 ext[test2]

**G3 fieldwork/investigation** (2)

- `K2e.196` event-kind survey.refused | emitted by verbs: survey | R py[test7] yaml[0]
- `K9s.26` oracle file systems/fieldwork/sim/knots.py | systems/fieldwork/sim/knots.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":1}

**G4 personal combat** (13)

- `K2e.1` event-kind accept.declared | emitted by verbs: accept | R py[test5] yaml[0]
- `K2e.112` event-kind kill.refused | emitted by verbs: fight | R py[test5] yaml[0]
- `K2e.198` event-kind tend.failed | emitted by verbs: tend | R py[test1] yaml[0]
- `K2e.199` event-kind tend.refused | emitted by verbs: tend | R py[test6] yaml[0]
- `K2e.2` event-kind accept.refused | emitted by verbs: accept | R py[test3] yaml[0]
- `K2e.207` event-kind train.refused | emitted by verbs: train | R py[test1] yaml[0]
- `K2e.21` event-kind body.tended | emitted by verbs: tend | R py[test8] yaml[0]
- `K2e.26` event-kind capture.declared | emitted by verbs: capture | R py[test2] yaml[0]
- `K2e.27` event-kind capture.refused | emitted by verbs: capture | R py[test6] yaml[0]
- `K2e.99` event-kind fight.declared | emitted by verbs: fight | R py[test17] yaml[0]
- `K7.7` fn combat.load_error | engine/season/seam/wrappers/combat.py:128 | R infile 0 ext[test16]
- `K9f.4` fn modules/combat/weapon_physics.py::armour_defeat_mode | modules/combat/weapon_physics.py:470 | R {"in_file":0,"by-category":{"test":1}}
- `K9m.15` module file modules/combat/weapon_physics.py | modules/combat/weapon_physics.py | ; flag-text: test-only-caller x1: armour_defeat_mode

**G5 mass battle** (13)

- `K2e.114` event-kind march.refused | emitted by verbs: march | R py[test7] yaml[0]
- `K2e.153` event-kind recruit.refused | emitted by verbs: recruit | R py[test16] yaml[0]
- `K2e.18` event-kind assign_troops.refused | emitted by verbs: assign_troops | R py[test2] yaml[0]
- `K2e.72` event-kind discharge_troops.refused | emitted by verbs: discharge_troops | R py[test1] yaml[0]
- `K9f.17` fn modules/mass_battle/troop_types/table.py::row_of | modules/mass_battle/troop_types/table.py:418 | R {"in_file":0,"by-category":{"test":2}}
- `K9f.9` fn modules/mass_battle/equipment/weapons.py::melee | modules/mass_battle/equipment/weapons.py:56 | R {"in_file":0,"by-category":{"test":6}}
- `K9m.37` module file modules/mass_battle/equipment/weapons.py | modules/mass_battle/equipment/weapons.py | ; flag-text: test-only-caller x1: melee
- `K9m.53` module file modules/mass_battle/troop_types/table.py | modules/mass_battle/troop_types/table.py | ; flag-text: test-only-caller x1: row_of
- `K9s.31` oracle file systems/mass_battle/sim/engine.py | systems/mass_battle/sim/engine.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":25}
- `K9s.34` oracle file systems/mass_battle/sim/multi.py | systems/mass_battle/sim/multi.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":6}
- `K9s.36` oracle file systems/mass_battle/sim/stress.py | systems/mass_battle/sim/stress.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":1}
- `K9s.37` oracle file systems/mass_battle/sim/validators.py | systems/mass_battle/sim/validators.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":7}
- `K9s.38` oracle file systems/mass_battle/sim/variant.py | systems/mass_battle/sim/variant.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":8}

**G6 settlements & economy** (9)

- `K2e.124` event-kind migrate.refused | emitted by verbs: migrate | R py[test9] yaml[0]
- `K2e.162` event-kind restore.refused | emitted by verbs: restore | R py[test6] yaml[0]
- `K2e.179` event-kind sabotage.refused | emitted by verbs: sabotage | R py[test2] yaml[0]
- `K2e.186` event-kind site.restored | emitted by verbs: restore | R py[test12] yaml[0]
- `K2e.187` event-kind site.worked | emitted by verbs: work | R py[test12] yaml[0]
- `K2e.210` event-kind travel.blocked | emitted by verbs: migrate, move | R py[test16] yaml[0]
- `K2e.217` event-kind work.unavailable | emitted by verbs: work | R py[test15] yaml[0]
- `K2e.24` event-kind build.refused | emitted by verbs: build | R py[test10] yaml[0]
- `K2e.93` event-kind exchange.refused | emitted by verbs: exchange | R py[test1] yaml[0]

**G7 world clock & occasions** (1)

- `K5.380` q world_q.sittings_failed | engine/season/queries/world_q.py:4447 | R core-files 0 core-refs 0 infile 0 harn/tools-files 0 test-refs 6

**G8 characters/threadwork/sigma/dice** (8)

- `K9p.2` class dice_engine.BandExtension | engine/dice_engine/dice_engine.py:90 | R {"in_file":0,"ext":{"test":12},"engine_season_core_files":0}
- `K9p.29` fn sigma_leverage.effective_ob | engine/dice_engine/sigma_leverage.py:185 | R {"in_file":0,"ext":{"test":21},"engine_season_core_files":0}
- `K9p.55` fn descriptors.trait | engine/substrate/descriptors.py:155 | R {"in_file":0,"ext":{"test":17},"engine_season_core_files":0}
- `K9p.61` fn stubwire.stub_resolve | engine/substrate/stubwire.py:58 | R {"in_file":0,"ext":{"test":4},"engine_season_core_files":0}
- `K9p.62` fn stubwire.reset_invocations | engine/substrate/stubwire.py:74 | R {"in_file":0,"ext":{"test":2},"engine_season_core_files":0}
- `K9s.51` oracle file systems/threadwork/sim/collective.py | systems/threadwork/sim/collective.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":1}
- `K9s.52` oracle file systems/threadwork/sim/operations.py | systems/threadwork/sim/operations.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":1}
- `K9s.53` oracle file systems/threadwork/sim/opposing.py | systems/threadwork/sim/opposing.py | R {"core importers outside subsystem":[],"harness":[],"tools":[],"test files":1}

**G9 cross-cutting chooser & write gate** (10)

- `K4.117` fn score_parts.score_parts | engine/season/decision/score_parts.py:83 | R infile 0 ext[test5]
- `K4.119` fn score_parts.history | engine/season/decision/score_parts.py:124 | R infile 0 ext[test17]
- `K4.120` fn sheet.describe | engine/season/decision/sheet.py:65 | R infile 0 ext[test6]
- `K4.82` fn options.refuses | engine/season/decision/options.py:918 | R infile 0 ext[test21]
- `K5.130` q person_q.room_as_held | engine/season/queries/person_q.py:946 | R core-files 0 core-refs 0 infile 0 harn/tools-files 0 test-refs 3
- `K5.215` q person_q.explain | engine/season/queries/person_q.py:3494 | R core-files 0 core-refs 0 infile 0 harn/tools-files 0 test-refs 13
- `K5.255` q world_q.adjournments | engine/season/queries/world_q.py:846 | R core-files 0 core-refs 0 infile 0 harn/tools-files 0 test-refs 4
- `K5.361` q world_q.commitment_kept | engine/season/queries/world_q.py:3921 | R core-files 0 core-refs 0 infile 0 harn/tools-files 0 test-refs 2
- `K5.460` q world_q.within | engine/season/queries/world_q.py:7456 | R core-files 0 core-refs 0 infile 0 harn/tools-files 0 test-refs 5
- `K8f.181` Fixtures.nerve_gain | engine/season/data/fixtures.py:1631 | R get[0+in-file 0] str[test2] yaml[0]; W sets[test1]; shipped=0.0; flag-text: ships-0/off; test-only-caller

### B.harness-only  (32 sites)


**G1 governance & factions** (4)

- `K5.17` q faction_q.purview | engine/season/queries/faction_q.py:153 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 4
- `K5.18` q faction_q.subordinates | engine/season/queries/faction_q.py:178 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 6
- `K5.19` q faction_q.civil_war | engine/season/queries/faction_q.py:189 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 5
- `K8y.27` governance_spine.yaml:version | engine/season/governance_spine.yaml | R {"tools":4,"attr_harness":1}

**G2 social contest & epistemics** (2)

- `K4c.127` carrier Proposition.support | engine/season/state/carriers.py:1177 | R {"attr-load(core)":0,"getattr(core)":0,"harness":1,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":1,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}
- `K5.195` q person_q.deed_doer_claims | engine/season/queries/person_q.py:2919 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 0

**G5 mass battle** (1)

- `K5.86` class inputs.ArmyOptionsQuery | engine/season/queries/inputs.py:1506 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 5

**G6 settlements & economy** (2)

- `K5.312` q world_q.hunger | engine/season/queries/world_q.py:2509 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 10
- `K8f.11` Fixtures.entrenchment_seasons | engine/season/data/fixtures.py:428 | R get[harn1+in-file 0] str[harn2] yaml[0]; shipped=60

**G8 characters/threadwork/sigma/dice** (3)

- `K9p.27` fn sigma_leverage.sigma_space_ob_shift | engine/dice_engine/sigma_leverage.py:165 | R {"in_file":0,"ext":{"test":1,"tools":1},"engine_season_core_files":0}
- `K9p.39` fn sigma_leverage.p_success | engine/dice_engine/sigma_leverage.py:319 | R {"in_file":0,"ext":{"test":13,"tools":1},"engine_season_core_files":0}
- `K9p.58` fn names.canonical_for | engine/substrate/names.py:69 | R {"in_file":0,"ext":{"harness":1,"test":11},"engine_season_core_files":0}

**G9 cross-cutting chooser & write gate** (20)

- `K4.122` fn sheet.creation_sheet | engine/season/decision/sheet.py:102 | R infile 0 ext[harn4/test20]
- `K4.126` fn sheet.development_space | engine/season/decision/sheet.py:169 | R infile 0 ext[harn4/test14]
- `K4.127` fn sheet.take_ranked | engine/season/decision/sheet.py:223 | R infile 0 ext[harn5/test19]
- `K4.136` fn sheet.offer | engine/season/decision/sheet.py:311 | R infile 0 ext[harn14/test13]
- `K4.140` fn sheet.chronicle | engine/season/decision/sheet.py:411 | R infile 0 ext[harn2/test17]
- `K4c.59` carrier Scene.decided | engine/season/state/carriers.py:660 | R {"attr-load(core)":0,"getattr(core)":0,"harness":0,"tools":0}; W {"attr-store(core)":0,"ctor-kwarg(core)":1,"replace-kw(core)":0,"positional-ctor(core)":0,"harness":0}
- `K5.145` q person_q.stability | engine/season/queries/person_q.py:1221 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 7
- `K5.194` q person_q.dossier | engine/season/queries/person_q.py:2887 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 1
- `K5.216` q world_q.r1_aggregate | engine/season/queries/world_q.py:147 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 3
- `K5.217` q world_q.aggregate_guard | engine/season/queries/world_q.py:153 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 0
- `K5.220` q world_q.commit_count_guard | engine/season/queries/world_q.py:221 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 0
- `K5.253` q world_q.ending_exchanges | engine/season/queries/world_q.py:832 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 4
- `K5.339` q world_q.closed_uses | engine/season/queries/world_q.py:3138 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 2
- `K5.398` q world_q.continuations | engine/season/queries/world_q.py:4807 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 18
- `K5.456` q world_q.flows_in | engine/season/queries/world_q.py:7322 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 41
- `K5.462` q world_q.incompatible_span | engine/season/queries/world_q.py:7503 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 2
- `K5.90` q person_q.entrenchment | engine/season/queries/person_q.py:84 | R core-files 0 core-refs 0 infile 0 harn/tools-files 1 test-refs 0
- `K8p.4` yaml path constant HOLE_REGISTER_YAML | engine/season/data/files.py:91 | R {"core files":0,"harness/tools files":3,"test files":3}
- `K8p.5` yaml path constant REQUIREMENTS_YAML | engine/season/data/files.py:92 | R {"core files":0,"harness/tools files":1,"test files":0}
- `K8p.7` yaml path constant GOVERNANCE_SPINE_YAML | engine/season/data/files.py:100 | R {"core files":0,"harness/tools files":1,"test files":0}