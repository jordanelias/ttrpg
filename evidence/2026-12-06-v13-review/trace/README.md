# Fold-and-edge trace of `engine/season/` (+ `modules/` composition entries)

Built starting at commit `744ff2a92e8d8d306f579249937347b938c3601c`; other sessions committed while the build ran
(HEAD `744ff2a92` -> `ae5c1815a` -> `e907c6e5b` -> `1c6adb812`), and `git diff --name-only 744ff2a92 1c6adb812 -- engine/season modules
references/module_contracts.yaml` is EMPTY (only `evidence/` and `CLAUDE.md` changed), so the traced tree is identical across all of them. Tree hashes of what was traced
(`git rev-parse HEAD:<path>`): `engine/season` = `88c4452231781768c5eaa96dd3fb0de49dbc8798`, `modules` = `005eba2434c7882825bec1b2ec1f9e0dc6db9318`,
`references/module_contracts.yaml` = `a6ddd64f0428c30d9f37a53d13c9c39a46374b25`. Working tree clean for those paths. No repo file was edited.

Everything here is script-generated except `verification.md` (the hand pass) and this README.

## Commands (run from the repo root, `/home/user/ttrpg`)

| step | command | writes | time |
|---|---|---|---|
| 0 | `python <T>/run_probe.py --seeds 0,1 --seasons 2 --out <T>/run_probe.json` | run_probe.json (execution evidence: shipped realm `boot/realm.py::build_realm(seed)`, shipped chooser via `harness/probes.py::chooser`, `SeasonDriver.season` x2) | ~4 min |
| 1 | `python <T>/rosters_dump.py` | rosters.json (the engine's OWN derived rosters, by import: EVENT_KINDS + provenance, VERB_TABLE, MATRIX, EFFECTS, REQUIRES_PREDICATES, PROVIDERS, prizes, composition roles + runtime signatures, every module-level kind constant) | 11 s |
| 2 | `python <T>/graph.py` | callgraph.json (static call graph + synthetic dispatch edges + step reach) | 7 s |
| 3 | `python <T>/build_kinds.py` | kinds.tsv/.json, kind_refs.tsv, claim_sites.tsv, unrostered_kinds.tsv | ~1.5 min |
| 4 | `python <T>/build_fields.py` | fields.tsv/.json, field_sites.tsv, matrix_xcheck.tsv | ~1.5 min |
| 5 | `python <T>/build_folds.py` | folds.tsv/.json | ~1 min |
| 6 | `python <T>/build_edges.py` | edges.tsv/.json | ~40 s |
| 7 | `python <T>/build_summary.py` | summary.md | 1 s |
| all | `bash <T>/run_all.sh` (`--probe` re-runs step 0; `--twice` builds twice into `rerun/` and byte-compares) | all of the above | ~6 min (x2) |

`<T>` = `/tmp/claude-0/s/820534643000/scratchpad/trace`. Python 3 with pyyaml (no other dependency); the scripts import `engine.season`
(they need the repo on `sys.path`; `lib.py` inserts `TTRPG_REPO`, default `/home/user/ttrpg`).

## Files

| file | what |
|---|---|
| `lib.py` | shared parser: file classes, per-file AST index (parents, qualnames, docstrings, imports), runtime name resolution, kind-reference context classifier, static call graph |
| `graph.py` | call graph with dynamic dispatch closed by SYNTHETIC edges (EFFECTS, PREDICATES, PROVIDERS, MODULES, STEPS, CHOOSER) and per-def step reach |
| `kinds.tsv` | (1) one row per Event kind (243) and per Claim predicate family (54) |
| `kind_refs.tsv` | every reference to a kind (literal or constant), its context, def, steps, and the writes its def makes |
| `claim_sites.tsv` | every `Claim(`/`Observation(` construction and how its predicate resolved |
| `unrostered_kinds.tsv` | kind-shaped literals outside the roster that sit in a kind context |
| `fields.tsv` | (2) one row per field of World + carriers (+ properties, + dict keys of Date/DocketItem/ConveningCondition) |
| `field_sites.tsv` | every access site: mode, receiver attribution method, gate status, matrix row, callers |
| `matrix_xcheck.tsv` | write_matrix.yaml rows vs actual writers (gate write sites, verb writers, field writes), plus writers with no row |
| `edges.tsv` | (3) families A verb chains, B loop steps, C query->chooser, D module composition, E cross-subsystem |
| `folds.tsv` | (4) every fold function |
| `summary.md` | (5) counts, asymmetries by subsystem, completeness, auditor checklist, 10 spot checks |
| `verification.md` | 17 rows re-derived by hand at file:line; the defects the hand pass found and the fixes; determinism result |
| `run_all.sh`, `run_all_twice.log`, `rerun/` | rebuild + the two-build byte comparison |

## Definitions (what each column/flag means; the auditor should hold the scripts to these)

**File classes** (`lib.file_class`): `game` = engine/season/{state,loop,queries,decision,seam,data,boot,manifest}, epistemic.py, gaps.py,
trace_log.py, and modules/; `harness` = engine/season/harness/ (apparatus, never counted as production); `test` = engine/season/tests/,
tests/, modules/*/tests/. **Reader tier**: `runtime` (loop/, queries/, decision/, state/, seam/, epistemic.py, modules/) vs `loader`
(data/, manifest/), `boot` (boot/), `derive` (module-level constant derivation). Only runtime readers count for the never-read flags.

**Event kind emitter**: a verb-table emission column (every Degree branch, every refusal clause, `draw`) reaching the log through
`loop/resolve.py::_act_events`; a `.write(..., emits=K)` (the gate's emission); an `Event(kind=K)` construction. `Subject(..., earns=K)`
is NOT an emitter (column `earn_sites`): inside an `@effect_for` body it narrows the verb's own act-path kinds; in a `.write(change=...)`
with no `emits=` it emits nothing.

**fanned_to_witness**: `yes` = the Event reaches WITNESS's `events` argument (act path; gate emission at CALENDAR, which returns
`w.log[_mark:]`, or at MATTER, which drains `World._emitted_by_write`); `log-only` = logged and never handed to WITNESS (gate emission at
RESOLVE/ENCOUNTER/WITNESS/CENSUS, `world.py:1779` buffers MATTER only; a hand-built Event only `w.log.append`ed; or one returned to a
caller that discards it); `unreachable` = emitted only by a verb outside `resolvable_verbs()`; `harness`.

**Fold** (event kind): the generic event-kind deposit `loop/witness.py:912` (`Claim(predicate=e.kind)`) for every fanned kind not in
`rosters.yaml: undeposited_kinds`, plus any runtime READ reference to the kind inside a def reachable from CALENDAR/MATTER/RESOLVE/
ENCOUNTER/WITNESS/CENSUS whose body (closures included) calls the gate; its `record_kind.fieldname` pairs are the fold's fields.

**Kind flags**: `emitted_never_folded`; `folded_never_emitted`; `read_never_emitted`; `emitter_unreachable`; `log_only`;
`log_only_unread`; `field_written_never_read` = DEPOSITED into ledgers and no runtime code names the kind (only generic readers that take
every claim); `field_read_never_written` = a runtime reader compares a claim predicate to the kind (snippet mentions `predicate`) but the
kind is never deposited; `test_only_reader`; `harness_only_emitter`; `never_in_run` = production emitter, 0 Events in run_probe.json.
For claim families the same two field flags mean: no production construction site / no runtime reader names the predicate (stem readers
are inherited by members of the stem).

**Field access**: WRITE (assign, aug, del, item, mutate:<method>, setattr; a conditional receiver `(a.f if x else b).append(...)` counts),
INIT (construction passing the field; dict-literal keys for dict-modelled kinds), REPLACE (`dataclasses.replace`), READ (anything else,
`getattr` included). **Attribution**: TYPED / UNIQUE / HINT / UNIQUE* / AMBIG (see build_fields.py header); AMBIG and TYPED-OTHER sites
are attributed to no class. **Gate status**: GATED, GATED-VIA-CALLER, STORE, CTOR, COPY, BOOT, HARNESS, DECISION, UNGATED.

**Edge status**: LIVE / ONE-WAY / ORPHAN-INPUT / DEAD / LINK-UNVERIFIED (build_edges.py header). Family A "emits" edges are LIVE when the
kind is folded or read; "writes" edges are ONE-WAY when the field has no runtime reader.

## Subsystems

Kinds: by the emitting verb (`build_kinds.verb_subsystem`): a contested verb by its prize's provider (personal_combat, mass_battle,
social_contest; `a seat` -> governance), `capability: inquiry` -> fieldwork, else by the file of its effect (governance, army -> mass
battle, economy/founding/migration -> settlements/economy, information -> epistemics, combat -> personal combat), with a named override
list for governance verbs living in effects_information.py (issue, petition, open_case, declare, determine, surrender, seize, covenant,
commit, challenge, comply, evade / defy, tie / knot, arrest, pardon, release) and `marshal` -> mass battle. Verb-less kinds: by noun
(`NOUN_SUB`). Fields: `build_fields.field_subsystem`. Edges: by verb (A), fixed (B, C), module file (D), chain name (E).

## Determinism

`bash run_all.sh --twice`: 15/15 tables byte-identical across two full builds; summary.md differed only by the HEAD sha it then printed
(HEAD moved mid-run); it now prints tree hashes and regenerates byte-identically (verification.md §Determinism).
