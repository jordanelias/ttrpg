# Plane trace: state fields, events, claims and observations (read-only, 2026-12-14)

Method and limits (stated first, per CLAUDE.md §0.1 pts 3-4):
- Static: an `ast` scan over `engine/`, `modules/`, `tools/` recording, per attribute NAME, loads, stores, in-place mutations and constructor keywords, split game / harness / test (script: `/tmp/claude-0/s/743960779744/scratchpad/w/scan.py`, output `scan.json`). "Game" = `engine/season` minus `tests/` and `harness/`, plus `modules/`.
- The scan is by attribute name, so names shared across carriers (`kind`, `subject`, `rung`, `payload`, `degree`, `records`, `sites`, `dates`) collide. Every non-LIVE verdict below was re-opened at the call site by grep; LIVE verdicts on the shared names are by count only (unverified per carrier).
- `state/world.py` reads every dataclass field generically for `content_hash` and snapshot restore (`getattr(item, n)`, world.py:264, :289, :367). That is NOT counted as a game reader; it observes, it does not decide.
- Runtime evidence: `/tmp/claude-0/s/743960779744/scratchpad/ap20.txt`, the `python -m engine.season.harness.aperture 2 0` output a sibling agent produced (header: REALM seed 0, 2 seasons, 86 persons). I killed my own duplicate run to spare the shared CPU. It is a two-season, one-seed horizon: "not emitted in the log" is NOT proof of inertness.
- Event-kind consumers were found by literal grep (non-comment lines) in game code and the rosters/goals/tensions YAML, excluding the declaring files (`verb_table.yaml`, `write_matrix.yaml`, `hole_register.yaml`, `requirements.yaml`). A kind read only by prefix, suffix or role (`REFUSAL_KINDS`, `DEED_KINDS`, `deed:` alignment) shows as "no named consumer" and is split out below.

## 1. Counts by class

State fields, `write_matrix.yaml` (44 rows; `(kind, field)` per `World.write`):

| class | n | rows |
|---|---|---|
| LIVE (written and read by game) | 33 | 4 DocketItem (matter, arrangement, petition, case); Date.due_at; Office.exists, remit_acts; Person body, body_ceiling, claim_ledger, pursuits, capability, conviction, exists, scar, stance, travel_leg, weight; Proposition.exists; Record exists, forgery_quality, matured, stages, subject_matter; Rung exists, stores; Site condition, exists; Tenure degree, payload, since, term, until |
| SEED-ONLY (set at build or mint, read by game) | 3 | Claim.confidence, Office.modifier, Person.traits |
| READ-NEVER-WRITTEN (in the shipped world) | 1 | Person.manner_offset |
| WRITE-ONLY | 3 | Rung.yield, Date.fired, ConveningCondition.attached |
| UNUSED | 3 | Person.coherence, Rung.dates, Act[].returned |
| not a field (prohibition row) | 1 | Proposition.`*` |

Declared carrier fields not in the matrix (118 declared fields over 14 carriers, excluding derived views `PersonInterior`, `Sensation`, `View`, `Said`, `StateChange`, `Receipt`): 9 non-LIVE (table 2c); the rest have at least one game reader by count.

Event kinds: 266 in `EVENT_KINDS` (242 verb-emitted, of which 102 are refusal kinds). 175 have a named consumer; 91 have none. Of those 91: 53 refusal kinds, 18 deed kinds whose verb carries a non-zero alignment, 14 deed kinds whose verb alignment is zero everywhere, 6 other (table 3). Run log (REALM, 2 seasons): 79 distinct kinds emitted, 184 of 263 declared never emitted; 112 of those 184 have a named consumer.

Claims and observations: `Claim.source` 4 of 4 members emitted and read; `observation_terms` 4 of 4 read; `look_reads` 5 of 5 named by a verb row's `observes:`. One dial-gated arm (2c).

## 2a. Non-LIVE matrix rows

| item | class | writers (game) | readers (game) | holder | verdict |
|---|---|---|---|---|---|
| Rung.yield (+ kind `yield.taken`) | WRITE-ONLY | `loop/matter.py:942` (`object.__setattr__(r, "yield", ...)`) | none. Tests 8, harness 0. The write's own comment says "no reader in the loop branches on it" (matter.py:~950). `yield.taken` is read only by `last_emission_of("yield.taken", rid)` (matter.py:941) to chain the next write's cause | none: no hit in `workplans/` or `hole_register.yaml` for a reader | DELETE-CANDIDATE (field, matrix row, and the self-chaining kind) |
| Date.fired | WRITE-ONLY | `loop/calendar.py:60` (`d["fired"] = True`) | none: due Dates are found by `due_at == tick` (calendar.py:45); no `.get("fired")` in game | none (v12 part39 mentions "a Date fired twice" only as a falsifier) | DELETE-CANDIDATE for the flag. The `date.fired` Event is live (docket chain) and stays |
| ConveningCondition.attached (`convening_attached`) | WRITE-ONLY | `loop/effects_governance.py:542` | none; `condition.attached` has no emitter in code | WAITING: B32.32 (`B32-inst-kit`, `valoria_master_workplan_v12_part34_cont.md:185`: "the convening condition is read before a sitting fires"; its own falsifier is "nothing reads the key") | WAITING: B32.32 |
| Person.manner_offset | READ-NEVER-WRITTEN (shipped) | seed only, `boot/realm.py:1794` from cast `manner:`; zero of 46 `references/npc_registry.yaml` rows author `manner:` (yaml count). Harness writes it in `decision_spread.py:192,538` | `queries/person_q.py:1715` (`projected_axes`): loops over an always-empty map | `IS-B2-CHAR-07` / BA1.02, "`[BLOCKED: CONTENT — Jordan]`" (`..._v12_part2_cont2.md:436`) | WAITING: Jordan's content (the cast's ten `manner:` rows) |
| Person.coherence (+ `coherence.changed`) | UNUSED | none: `Person` has no such field (`matrix_rows_without_a_field()` -> absent); `world.py:1588` refuses any non-`Seam` driver and no caller passes `"Seam"` | none | WAITING: B35.10 (`B35-wr-thread`, `..._v12_part36.md:7`: "a `Person.coherence` the host alone writes"); also `unproduced:` cell H-47 / H-62 | WAITING: B35.10 |
| Rung.dates | UNUSED | none (`world.py:699` is `World.dates`, a different thing) | none | no batch. v14 head line 342 lists it as a Layer-1 reading held, "none proposed as an edit" (`04 §B.3`) | DELETE-CANDIDATE. Only holder is ratified `04 §B.3` text; the `unproduced:` cell says "orphan since at least 2026-09-03", no hole row |
| Act[].returned | UNUSED | none | none | the only mention is a U5a instruction copied into `..._v12_part32_cont.md:132` ("declare the chooser as a reader ... -> `Act[].returned`"); no carrier, no code | DELETE-CANDIDATE (a row for a thing that does not exist) |

## 2b. SEED-ONLY rows, for the record (all read, KEEP)

Claim.confidence (read at 24 game sites, decay computed at read). Office.modifier (`seam/wrappers/sigma.py`, 7 `offices.yaml` rows author it). Person.traits (`sigma.py:206,535`; 18 of 46 cast rows author `resonant_style:`).

## 2c. Non-LIVE carrier fields outside the matrix

| item | class | writers | readers (game) | holder | verdict |
|---|---|---|---|---|---|
| Rung.sites, Rung.records | UNUSED | none. `rung.sites.append` / `.records.append` do not occur; `loop/matter.py:~930` calls `sites` "a BACK-REFERENCE NOTHING MAINTAINS" | none (all `.sites` / `.records` hits are `World.sites` / `World.records`) | v14 line 342 (L1-R, `04 §B.3`, HYGIENE-046/-047); the `carriers.py` comment keeps them for "ratified `04 §B.3`" | DELETE-CANDIDATE (same reasoning as Rung.dates) |
| Office.upkeep | READ-NEVER-WRITTEN | none: no `offices.yaml` row, no builder; `boot/realm.py` passes none | `queries/world_q.py:4034-4035` (`upkeep_of`, which falls back to `Fixtures.default_upkeep`) | WAITING: B33.01 (`B33-inst-economy-hands`, `..._v12_part38.md:127`, "`offices.yaml: seats[].upkeep` ... loaded onto `Office.upkeep`") | WAITING: B33.01 |
| Proposition.support | WRITE-ONLY | `loop/effects_information.py:1655` (`_mint_utterance(support=)`) | none. Harness 1 (`scenarios.py:630`), tests 11. `cited_support` reads the act's `cites` operand, not this field | none: no workplan hit; carriers.py docstring is its own revert instruction ("delete the member and `_eff_utter`'s `support=`") | DELETE-CANDIDATE |
| Scene.decided | WRITE-ONLY (observer reader) | `decision/choose.py:1498` | `harness/chronicle.py:234` only (the observer harness; test 1) | docstring names it a "Layer 1 departure" whose one reader is the chronicle | DELETE-CANDIDATE unless Jordan counts the chronicle as a product surface (then KEEP) |
| Act.reads | UNUSED | none (game mint never sets it) | none (the game hits are `Fixtures.reads`, a different class) | none | DELETE-CANDIDATE |
| Act.changes, Act.contests, Act.stratum | READ-NEVER-WRITTEN by the game mint | only tests and harness hand-built acts. `decision/choose.py:1523` mints `Act(id, actor, verb, payload, via, after)` and nothing else | `resolve.py:931` and `effects_economy.py:91` (`a.changes`); `sides.py:44` ("reading only `a.contests`, which no chooser sets", resolve.py:1766); `resolve.py:1998` (`a.stratum` override, always the sentinel) | none | DELETE-CANDIDATE (hand-built-act inputs; unverified whether `04 §B.9` lists them) |
| Claim.visibility tuple arm (+ `confidence.broken`, `_confidence_broken`) | dial-gated off | `loop/witness.py` `_circle_of`: `telling_privacy=0.0` shipped (fixtures.py:1267), "returns None and takes no draw" | `person_q.py:2424` | hole H-197 | settings plane; note only |

## 3. Event kinds with no named consumer (91)

| group | n | kinds / finding | holder | verdict |
|---|---|---|---|---|
| Refusal kinds (`REFUSAL_KINDS`) | 53 | e.g. `accept.refused`, `confer.*`, `duty.*`, `establish.*`, `revoke.*`, `utterance.empty`, `speech.unheard`. Consumed by role (the fold's refusal channel, witness), never by name | the verb rows that declare them | KEEP (verb plane) |
| Deed kinds, verb alignment non-zero | 18 | `accept.declared, appointment.resisted, challenge.issued, construal.credited, construal.failed, determine.declared, exchange.failed, field.drawn, fight.declared, forge.failed, office.unrecognised, restore.failed, retain.accepted, revocation.resisted, succession.contested, survey.failed, terms.construed, transfer.failed`. Consumed through `align_kind` -> `KIND_VERB` -> `align(verb)` (`data/verbs.py:3326`) | their verb rows | KEEP |
| Deed kinds, verb alignment zero on every axis | 14 | `capture.declared, carry.failed, conceal.failed, confession.full, confession.made, confession.partial, interview.declined, marshal.failed, raze.failed, recruit.failed, sabotage.seen, tend.failed, thread_read.failed, train.failed`. Only the generic witness -> claim -> news path reads them | their verb rows | KEEP, flag for the verb-plane agent |
| Other | 6 | `coherence.changed` (no emitter; Person.coherence row); `condition.attached` (no emitter; B32.32); `record.staged` and `tenure.graded` (named only in `write_matrix.yaml` `emits:`; no code literal and no verb row names either; not in the run log); `bond.formed`, `travel.failed` (verb-row kinds, paired) | coherence: B35.10; condition: B32.32; others none | `coherence.changed`, `condition.attached`: WAITING as above; `record.staged`, `tenure.graded`: DELETE-CANDIDATE (declared emit with no earning path found by grep; unverified at runtime beyond 2 seasons) |

Emitted-never-consumed in the run log: 19 of the 79 logged kinds have no named consumer: `appointment.resisted, argument.refused, case.unauthorized, challenge.issued, conceal.failed, confer.across_chains, confer.bad_conferee, create_record.refused, duty.already, forge.failed, interview.declined, office.unrecognised, raze.failed, restore.failed, revoke.unauthorized, survey.failed, tie.refused, train.failed, travel.failed` (each falls in a group above: refusal, or deed with or without alignment).

Consumed-never-emitted: rosters, tallies, clocks and alignment keys are checked against `EVENT_KINDS` at import (`_check_tally_axes`, `_check_strife_kinds`, `_check_fabric_news`, `_check_alignment`, data/verbs.py:2265-2271), so a consumer of an undeclared kind cannot load. The runtime form is: 112 kinds with a named consumer were absent from the 2-season log (e.g. `person.died`, `body.changed`, `site.built`, `rung.founded`, `stance.moved`, `scar.healed`, `weight.changed`). These are emitted by code (MATTER, fights, founding) and are horizon-limited; I did not run a longer horizon, so none is established dead. Code-minted literals (`emits=`/`kind=`/`earns=`): 14, all inside `EVENT_KINDS`.

## 4. Claims and observations

- `Claim.source`: `firsthand` (co_located channel; read `options.py:2025`, `matter.py:414`, `person_q.py:2888`), `told_by` (document_key/reach; `witness.py:1297,1319,1338`; read `options.py:2024`), `inferred` (post_remit; read `person_q.py:2187`), `firsthand_via_knot` (witness_key; `witness.py:927`). All four are deposited via `CHANNEL_CLAIM_SOURCE` and read. LIVE.
- `Event.observed`: written by the fold and read by witness deposit, `belief_contradicts`, resolve (20 game loads). Observation predicates are derived from the requires form (`data/requires.py:172`), so none is minted without a reader. LIVE.
- `observation_terms` (stratum, marks, who, why): the loader refuses a member with no `_term_*` reader (rosters.yaml note). `look_reads` (condition, content, held_by, holds, stores): all 5 are named by a verb row's `observes:` (executed: unused = []). LIVE.
- Cast keys with no reader: `certainty`, `coherence`, `first_name`, `birthplace`, `notes` (`cast.UNREAD_KEYS`, declared "no reader until [the threadwork] lane builds one"). `coherence`/`certainty`: WAITING B35. The rest are reference prose; settings/rosters plane.

## 5. Patterns (≤200 words)

1. The non-LIVE state is small: 7 of 44 matrix rows and 9 outside it. Most of it is a Layer-1 field kept because the ratified `04` lists it (Rung.sites/records/dates, Act[].returned) or an instrument field (Scene.decided, Proposition.support).
2. Three items have a named, still-open batch that will produce or read them: B32.32 (convening condition), B33.01 (upkeep), B35.10 (coherence). One waits on Jordan's cast content (manner).
3. Rung.yield, Date.fired, Proposition.support, Act.reads and Act.changes/contests/stratum have no holder in `workplans/` or `hole_register.yaml`.
4. Two matrix-declared kinds (`record.staged`, `tenure.graded`) are named in no code and no verb row.
5. Hand-built-act inputs on `Act` exist only for tests and harness; the game mint never sets them.
6. Event consumption is mostly by role (deed alignment, refusal channel), not by name, so "no named consumer" over-reports; 14 deed kinds with zero alignment are the weakest case.
7. Horizon: two seasons, seed 0, one run. Nothing marked "not emitted" here is proven unreachable.
