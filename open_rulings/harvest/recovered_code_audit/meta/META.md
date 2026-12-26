# META: cross-lane analysis of 26 lane reviews and 6 critic verdicts

Inputs: 26 reviews (369 finding ids), critics C1-C6 (215 verdicts), lanes.json (1007 files, 30.9 MB), census/. Row-level data: `/tmp/claude-0/s/030152068398/scratchpad/meta/LEDGER.md`. Read-only; nothing in the repo was touched. Tree at the critics' HEAD (C2 states feb575e).

**Known gaps carried.** (1) Critics attacked only findings tagged DEAD-INERT, DUP-OWNER, LOGIC-BUG, HARDCODED-FACT, ASYMMETRY, LAYERING, ERROR-HANDLING, SCRIPTING-DRIFT, or quoting an architecture row. 154 findings (LEGIBILITY 53, DOC-DRIFT 34, TEST-QUALITY 19, CONFIG-PLACEMENT 15, NAMING 11, OTHER, CENTRALISED, CLEAR) are NOT-ATTACKED: kept LIVE-UNVERIFIED. (2) L13-03 (verb_table.yaml `*_note` prose) has no critic block. C5's side datum: 634 `*_note` keys = 372,151 B, about 225 KB under keys nothing reads, so the lane's 290 KB is not reproduced; the ledger carries 225 KB flagged unverified. (3) No lane ran repairs, hash runs, the suite or port notes (find-only).

## 0. Reconciliation counts

| | rows (after 12 merged-away ids) | ids |
|---|---|---|
| LIVE (CONFIRMED) | 126 | 135 |
| CORRECTED (PARTLY) | 76 | 79 |
| DROPPED (REFUTED) | 2 (L15b-10, L16-02) | 2 |
| LIVE-UNVERIFIED (NOT-ATTACKED) | 153 | 153 |
| total | 357 | 369 |

Ids exceed rows because merged ids take their row's status (L09c-02 joined a CONFIRMED row, hence 153 not 154). Merges: L02-04+L01a-12+L01b-06; L01a-06+L01b-05; L09a-02+L09b-06; L13-04+L09c-01; L13-02+L09c-02; L13-05+L11b-03; L05a-07+L13-08; L14a-07+L14b-01+L14c-06; L15b-03+L15a-04; L06a-03+L06b-12. Seven META- rows were exposed (end of ledger).

## 1. Coverage map

R = read, S = skimmed, C = census/grep-only. "Weak claims" = what an absence/dead claim in that lane is worth. All lanes used C5-style reachability (ast plus word-grep over py/yaml/json); that is strong for "no reader by name" even where bodies were not read, and weak for string/seam/CLI callers (see section 2).

| lane | R | S | C | weak claims |
|---|---|---|---|---|
| L01a loop a | driver, deliberate, effects.py, effects_army, census, calendar | combat/info/economy/founding/migration bodies in part; governance (defs, heads) | none | effects_governance dead/dup claims |
| L01b loop b | effects_shared, encounter, sides | resolve (about 1/2), matter, witness, predicates | none | resolve `_contest`, `_precedence_*`; witness helpers |
| L02 state | log/acts/ids/gaps/trace/manifest init | world.py codec, gate (30 `may_*`), carriers (14 types), epistemic | `purview_reaches`, 14 carriers | gate/carriers dead-claims |
| L03 decision+boot | 6 small files, `build_realm`, `_opening_set` | choose, sheet, rest of realm | helpers | sheet.py, options 1210-1500 |
| L04 seam+engine | composition, dice_engine, contest, ladder | sigma.py (172 defs), combat/mass_battle wrappers, degree-sweep | draw, fmath, engine/tests, goldens | sigma `_*_term` bodies 736-1436, `proceeding_input` NOT read |
| L05a data a | files, geography, affiliations, pursuits, matrix | goals, requires, arrangements, cast | `DEFAULT_FIXTURES` body (1,900 lines) | fixtures arms, requires Requirement classes |
| L05b data b | verbs `_load_verb_table`, rosters head | rest | many rosters loaders | the two authored YAMLs not reviewed |
| L06a world_q | ~30 functions by hand | ~330 by name/size/call graph | 3 classes | docstring-level claims; ast-mapped fully |
| L06b queries | faction_q, cache, clock, init | person_q (173 defs), inputs (60 records) | | person_q dead claims by scan only |
| L07a harness a | headless, delta, flat_fold; loops executed | aperture, corpus_run | 8 modules | those 8 |
| L07b harness b | probes head+7 bodies, run_cases, strife | soak, scenarios, register, pairs | 6 modules; ~110 probe bodies | "no dead def" counted own-file calls (META-6) |
| L08 combat | wrapper, fight, contact | combat_systems, core, config, weapon_physics | weapons.py records (800 lines) | weapons data |
| L09a MB a | armyrecord, state, exchange, equipment | units.py (2,854 lines), battle_loop | contact_table, geometry | units.py bodies |
| L09b MB b | 8 files (about 85-100%) | none | siblings | strongest read |
| L09c MB c | troop_types, engine.py, variant | multi, bat, validators | contact_table_data (714 KB) | generated data |
| L10 small modules + oracles | settlements/fieldwork modules | proceeding.py (1,302), threadwork sim | combat workbench (17), knots | 100 small proceeding readers |
| L11a tools a | ci_common, bdc, 8 gates | 9 tools by head | 8 gates | those 8 |
| L11b tools b | exporters' mains | many by head | validate_ed_citations, tag_normalizer | mb_contact `--check` never run (META-2) |
| L12 skills/.claude/CI | settings, conftest, workflow, rules | vector-audit scripts (heads), dice-model | prose-writer refs (430 KB), godot bodies | skill references |
| L13 data | results.json (executed), exporters (10 of 11) | YAML heads | `cases/**`, `.md` refs, `references/*.md` | CENSUS-only md/yaml |
| L14a tests a | 8 of 10 helpers | about 16 of 139 files | rest by ast/grep | about 88% of test bodies |
| L14b tests b | W15 block | 12 files by head | about 90 files; test_season_shape 5% read | most bodies |
| L14c tests c | 10 files | | 56 of 63 | most bodies |
| L15a/L15b tests/valoria + tests/sim | conftests, 3+3 files | 12+ heads | about 40 files; 24 of 28 tests/sim scripts | tests/sim |
| L16 Layer-1 | 04 §0, §A.1-A.3, §C.1, PART D; holonic §43/45/47 | §B, §C.3-C.12 by heading | other architecture/ files NOT read | rows outside those |

**Unread/barely read areas of the repo:** `canon/`, `proposals/`, `registers/`, `research/`, `evidence/`, `workplans/` (opened only for cites), `godot/` bodies, `architecture/` except 04 and three holonic sections, `.designs/`, `.audit/`; `references/*.md` and `engine/season/cases/**` census-only; `verb_table.yaml`/`rosters.yaml` authored rows; `skills/*/references`; hole_register rows beyond cited ones.

## 2. Verification yield

Of 215 attacked: **135 CONFIRMED (63%), 78 PARTLY (36%), 2 REFUTED (1%), 0 UNVERIFIABLE.**

| critic | n | conf | partly | refuted |
|---|---|---|---|---|
| C1 (L01-L03) | 38 | 18 | 20 | 0 |
| C2 (L04-L06b) | 46 | 26 | 20 | 0 |
| C3 (L07-L07b, L11-L12) | 46 | 37 | 9 | 0 |
| C4 (L08-L10) | 44 | 30 | 14 | 0 |
| C5 (L13, L16) | 14 | 7 | 6 | 1 |
| C6 (L14-L15b) | 27 | 17 | 9 | 1 |

Per lane (conf/partly): L01a 4/5, L01b 6/4, L02 4/6, L03 4/5, L04 6/4, L05a 5/8, L05b 4/4, L06a 4/2, L06b 7/2, L07a 5/1, L07b 5/2, L08 4/1, L09a 6/6, L09b 6/5, L09c 6/1, L10 8/1, L11a 7/4, L11b 12/0, L12 8/2, L13 6/0, L14a 4/2, L14b 3/0, L14c 5/3, L15a 4/4, L15b 1/0 (+1 refuted), L16 1/6 (+1 refuted). Lowest yield: L16 (Lens B, 1 of 8), L05a, L02, L01a, L09a. Highest: L11b, L13, L10, L12 (tools/data/instrument claims verified by a command).

By tag (conf/partly/refuted): DEAD-INERT 42/24/1, DUP-OWNER 29/17/1, LAYERING 15/11, ERROR-HANDLING 10/8, HARDCODED-FACT 10/7, ASYMMETRY 11/4, LOGIC-BUG 7/1, SCRIPTING-DRIFT 4/2. Findings that quote a 04/holonic row (my regex, 33 attacked): 16 CONFIRMED / 16 PARTLY / 1 REFUTED: 48% against 63% overall.

**What failed (my reading of the 78 PARTLY plus 2 REFUTED, approximate):**
1. About 23: deletion or refactor cost understated, or the fix cannot work as stated. A kept test, blocking CI check, tracked artifact, golden or API caller names the symbol (L09a-01, L09b-10, L06a-03/L06b-12 `results.json` `_trace_counts`, L11a-08 CI flag, L04-04 goldens, L14c-05 `plant_band` also plants outlay). Two fixes route object queries through `edges_of`, which is keyed by subject (L01a-06, L01b-05).
2. About 22: counts, line cites or lookalike-versus-copy (`ROAD_WAR_KINDS`, `_band_margin`, `_fold` vs `_engine`). Counts that included comments (24 vs 20 `Tenure(`) or used a narrower scan than the claim (L16-05, L16-07).
3. About 13: a plan row, ruling or declared exception already owns it (v15 rows B98.08/.15/.17/.32, S-R02.01, S-R05.01; H-115; 04:927 AMENDED; H-360 keeps `off` as control).
4. About 4: an existing roster or constant was missed (`PETITION_RECORD_KIND`, `FOREIGN_FACTIONS`). The two REFUTED: L16-02 searched for `rebind` callers outside `systems/*/sim`; L15b-10 said the file does not state its scan scope when its docstring does.
5. String and seam blind spots on "test-only or none" claims: `engine()` at combat.py:264, `partition_lookup` at world.py:1578, `plant` at boot/realm.py:1517, `PURSUITS` imported by three data modules (C2 pattern 1). Process-artifact consumers missed (C2 pattern 2).

**Trust for the NOT-ATTACKED set:** claims backed by a run or a full-name search held (C2: "all the DEAD-INERT claims that named a specific symbol and searched all file types survived"; C5: data findings strongest, only sizes corrected). Prose-volume, legibility and placement findings were never attacked; their numeric streamline figures carry the C2 1.5-2x warning and the hazard in section 6. Treat them as measurements of what exists (ratios, sizes), not of what is removable.

## 3. Cross-lane patterns

Each pattern cites ledger ids from at least two lanes; "owner" is the single home the evidence points to, hypothesis only.

**P1 Dialects (consistency).** Refusal style: SystemExit vs typed gaps vs ValueError (L03-10, L05a-04, L05b-06, L06b-09, L10 tally): C1/C2 found SystemExit is the documented load-time dialect (H-115, tests assert it), so the defect is inconsistent spelling plus the `verbs.py:1203-1209` stated rule being broken at import (L05b-06). CLI argument conventions: five for seasons/seeds in harness (L07a-05), three in L07b-10, `--build`/default-write/`--seed` across exporters (L13), "no flag" in 3 meanings and status tags in 7 spellings (L11b tally). Root-path constants: `REPO/ROOT/_ROOT/REPO_ROOT/_REPO` (6 in L11a, 4 in L11b, 8 constructions in L15b). Encoding: `open().read()` without encoding in 3 exporters (L11b-01) and 4 subprocess `text=True` sites (L11a). Private-name crossing: 87 import sites (L16-06), L03-08, L04-02, L07a-08. Root cause: no one-line convention at one owner per dialect; the tools lanes share a bootstrap spelled 3 ways. Owner: `ci_common` for tools; `gaps.py`/loader helper for refusals.

**P2 Centralisation (second copies and hand-copied constants).** per-mille ceiling x4 (L01a-04); band-edge inverse x2 true copies (L04-06); baseline literals at 6 sites (L09a-02+L09b-06); oracle-vs-engine constants (L10-05, L10-06); closed stem sets typed twice (L05a-01, L06b-09); contact table in 4 forms with a third copy inside `sim_params.json` (L13-04+L09c-01); vocabulary views x4 (L13-05+L11b-03); `valoria_dice` mu/sigma/faces (L12-05); `export_game_constants` 5/1.5 literals (L11b-13); `wilson` (L15a-11); restructure-ledger parsers: four copies now (L11a-06, L12-06; CLAUDE.md §8 known); live-hold comprehension 11 copies (L01a-06+L01b-05, C1 count, not "14+"). Root cause: the owner either does not expose the accessor or keys it differently (edges_of by subject), so each consumer re-derives. Owner: the existing single Python owner or exporter per fact.

**P3 Test helpers living in test files.** 154 of 305 test files import sibling tests (L14c-06; 51 statements in 40 files L14a-07; 328 dir-wide L14b-01; C6: same defect three times), `P.tiny_world` kin in about 155 files (L07b-01), `field_path` x5 (L15a-04+L15b-03), `_fold` identical in 6 files and `_kinds` in 16 tree-wide (L14a-06, L14b-02; C6), `_no_spoilage`/`degree_of` dialects (L14c-04, -05), helper imported from another test (L15b-11). Owner: `_*.py` helper modules or conftest; split of test_season_shape (10,433 lines, L14b-03) and test_told_by_channel must also edit `season_test_suites.yaml`.

**P4 Coherence (god modules and functions).** L16-07: 93 functions over 80 lines, 21 over 200, 30 files over 1000 (engine/season+modules). Instances: `_eff_march` 326 (L01a-01), `witness` 816 and `matter` 687 (L01b-01/-02), `build_realm` 949 (L03-01), `_opening_set` 578 (L03-02), sigma.py 2,726 (L04-01), world_q.py 8,759 (L06a-01), probes.py 2,926 (L07b-01), `engagement` 460 (L08-01), `run_battle` 430 (L09a), `resolve_engagements` 299 (L09b-02), gate.py 2,276 under the mint's name (L02-03), rosters.py two jobs (L05b-04). Root cause: accretion by batch id in place. Owner: split along existing seams the lanes name; move-only (L04-01 about 2,000 lines moved, 0 removed).

**P5 Legibility (prose ratio).** Docstring/comment share: 56% (L01a), 62-70% (L02, C1 measured about 8 points lower than the lane), 37% docstring (L06a), 42-47% (L06b), `build_realm` 464 comment : 386 code (L03), bat.py 76% (L09c-04), workflow 414 of 669 lines (L12-09), hole_register 45% prose (L13-12), verb_table 58% prose (L13-03). Content is dated batch history ("Jordan to correct" x50 in L01a, x128 in world_q). Counter-evidence (C1): the `[ASSUMPTION; ...; revert:]`/`[JUSTIFIED|...]` tags are parsed by blocking `tools/ci_sim_fabrication_check.py:71,89`; many tests grep `[ASSUMPTION`; 10 test files use `inspect.getsource`. Owner: commits/`_history` for narrative, code for tags.

**P6 Methodology (shipped-inert, uncalled instruments, stale derived outputs).** Shipped-off arms: L01a-11, L01b-08, L02-05, L02-09, L03-03, L09a-05 (41 of 41 bool switches ship True with a live off arm). C1: most are plan-owned (v15); real orphans per C1: `crisis_arm drawn`, `arrival_report`, `road_hazard`, `scar_vindication`, `route_pricing`, `npc_decider_roles` (named only in hole rows, v15:177 dropped "B98 as a batch"). Instruments nothing calls: loops.py (L07a-01, red when run), obligee_report (L07a-02), report renderers (L07b-02), registry.py (L11b-02), vocab_store (L13-05), atlas/census/definitions_store (L11a-03, L15a-02), 16 v32 scripts (L15a-10), vector-audit Key plumbing (L12-02/-03), degree-sweep dir (L04-05), stubwire (L04-08). Stale derived outputs: results.json (L13-01), mb_contact calibration (L13-02+L09c-02, no CI step), 2 stale EXPECTED digests (L09c-03), dead golden JSON (L15a-01). Owner: a plan row per instrument; the deletion route already exists (FORK row).

**P7 Logic and checks that cannot fail.** Executed NameError: `place_posts` missing `import math` (L09b-01, reproduced by C4). Workbench `server.py`/`trace.py` cannot import (L09c-05). `ci_register_size_check` clean over nothing when run off-root (L11a-01); `broken_dependency_checker` dead branch plus standing `[ERROR]` (L11a-02); 5 silent empty returns in vector_audit (L12-04); `|| true` masking (L12-15, L09c lanchester); `except Exception: r4=False` loses the cause (L07a-06); `EventLog.append` has no duplicate-id refusal while `ActStore.append` does (L02-07); hand-toggled `_in_parallel_map` with no try/finally (L02-04 family, latent). Root cause: gates that report green when their input is empty or stale. Owner: the gate itself.

**P8 Ownership and reach-through.** Loop steps poke private World flags (L02-04 family); six helpers shared sideways between effect files against a stale docstring (L01a-02); loop and boot import `seam.wrappers.sigma` privates (L04-02); queries import a wrapper function-locally (L06b-05); `data/verbs.py` derives openers by AST-walking effect source (L05b-03, L01a-03, L16 cross); wrappers reach module symbols via `sys.modules` (L10-03, L09a cross); 62 `Change(` constructions with unobserved fields (L02-01, C1). Owner: World method (context manager), `effects_shared`.

**P9 Best practice.** `sys.path` edits: 0 in engine/season and modules (L16, L01-L03, L05-L09b, L16), many in tools/tests/systems. Unit-of-count differs: lines vs calls vs inserts; do not add. Four `assert`s that vanish under -O (L10-11); 10 unclosed `open` (L15a); `zip` without `strict` x4 (L08); module-level `global` caches: 14 (12 in boot/data, L16).

### Pattern tallies: what each command scoped (not summed)

| metric | per-lane values | scope note |
|---|---|---|
| functions >80 lines (ast, incl. docstring) | L01a 11, L01b 13, L02 6, L03 8, L04 12, L05a 2, L05b 4, L06a 4, L06b 2, L07a 10, L07b 6, L08 1, L09a 11, L09b 5, L09c 2, L10 6 (=103); tools L11a 10, L11b 4, L12 11; tests L14a 4, L14b 29, L14c 0, L15a 5, L15b 2 | L16 whole-scope engine/season+modules = 93 (21 >200); lane sum 103 includes engine/ and systems/; L01a quotes some counts net of docstring |
| files >1000 lines | L01a 2, L01b 3, L02 4, L03 3, L04 1, L05a 2, L05b 2, L06a 1, L06b 2, L07a 3, L07b 1, L08 1, L09a 2, L09b 2, L10 1 (=30) | L16 = 30 files; tests: L14a 2, L14b 3, L14c 4, L15a 2 |
| broad `except` | engine/season+modules: L01a 1 (tuple), L05a 1, L07a 1, L07b 3, L04 combat.py 1 | L16 = 6 (4 harness, goals.py:506, combat.py:118); L10 13 (systems/combat), L11a 9, L11b 25, L12 13 are tools/oracle |
| `sys.path` edits | game code 0 (L01-L03, L05-L08, L09a/b, L16); L04 5 (engine/tests+reference), L09c 15, L10 47 lines, L11a about 36, L11b 37, L12 12, L15a 14, L15b 30 calls/44 text, L14a 2+4 strings, L14b 2 | lines vs calls vs inserts differ |
| module-level mutable state | L01b 2, L02 9, L03 2, L05a 9 names/6 `global`, L05b 4, L04 8+2, L07b 4 | L16: 14 `global` statements (12 lazy caches) |
| unused imports/locals (ruff F401/F841) | L14a 44, L14b about 79, L14c 29, L15a 52, L15b 33, L07b 21, L10 12, L11a n/a | each lane's own files; not additive with the tools |
| inert/dead groups | L01a 4, L02 6, L04 6, L05a 15, L05b 4, L06a 10+, L07a 2 files, L09a 7+3, L09b 7+3, L10 6, L11a 8, L13 7 | definitions differ (names vs files vs paths) |

## 4. Property counts (componentwise; no composite)

Counted from each finding's `property:` field (INCONCLUSIVE included; a finding may carry two). Order MODULAR / CENTRALISED / MINIMAL / NO-HARD-CODING / CLEAR:
L01a 4/5/4/2/4 · L01b 5/2/4/1/6 · L02 2/3/4/2/2 · L03 2/3/4/1/9 · L04 3/3/8/1/2 · L05a 3/3/5/1/5 · L05b 4/1/3/1/5 · L06a 3/4/4/2/3 · L06b 1/4/1/0/3 · L07a 2/1/4/0/3 · L07b 1/1/3/0/3 · L08 1/3/4/1/2 · L09a 3/4/4/1/6 · L09b 4/5/4/2/4 · L09c 2/3/6/0/4 · L10 3/4/3/1/5 · L11a 2/4/8/2/5 · L11b 0/5/6/2/8 · L12 1/3/6/0/6 · L13 0/4/6/0/4 · L14a 2/3/5/0/6 · L14b 2/3/4/0/7 · L14c 2/4/3/0/5 · L15a 0/4/6/0/4 · L15b 1/2/5/0/5 · L16 4/1/1/0/2.
**Overall per property: MODULAR 57, CENTRALISED 82, MINIMAL 115, NO-HARD-CODING 20, CLEAR 118.** Caveats: the lanes' own "Property counts" lines differ from this parse (L01a states MODULAR 4, CENTRALISED 6, MINIMAL 5, NHC 2, CLEAR 3), mainly because the lanes define CLEAR as "failed cold lookups" while the finding tag counts any legibility defect (L03: 1 failed lookup vs 9 CLEAR tags). These are counts of findings, not of code quality; 154 of 369 are unverified. Critic corrections do not move a property column except for 2 dropped rows.

## 5. Lens B state

Rows actually opened, per lane: **L16** 04 §0, §A.1, §A.2 (both halves: module list :129-157 and the owns/may-read/emits/token table :160-183), §A.3, §C.1, PART D (:1019-1083), holonic §43 (:1625), §45 (:1703), §47 (:1795). **L03** `decision/` and `boot/` rows (all four columns). **L04** seam rows :180-182. **L05a** :129/:131/:147/:167 and §B.13; **L05b** :131, :167. **L06a** :127-183 plus §A.3 row 2; **L06b** §A.3 row 2, :169. **L07a** row 53 (:1083). **L08/L09a** adapter row, holonic §43/§45/§47. **L10** §A.2 adapter row, PART D row 38 (:1067), holonic §43 head. **L01b** loop rows (columns not enumerated). **L02**: rows by quote (gate :164, §C.2 :562). Not opened or not graded: L01a (no row re-opened; no Lens-B finding graded), L07b, L09c, L12-L15 (not applicable); L16 did not read §B, §C.3-C.12, PART E-G beyond headings; `owns` and `emits` columns for `loop/*` steps NOT read (L16).

Grades by the findings' `grade:` field (regex, 31 hits): 30 CONVENTION, 1 MECHANICAL (L10-01, row 38 "MECHANICAL + a numeric-literal scan"), 0 STRUCTURAL. 38 findings quote a 04/holonic row; yield 48% confirmed (section 2).

**Stale or ambiguous 04 rows as reported:** (a) `:NNN` line cites in code are stale: 04:199 lands on row 12 `hold`, :206 on "# PART B", :1031 on row 6, :1046 on row 20 (L16-05, C5: "staleness is real"); L05a-15 module list is :131 not :129. (b) The `state/gate` row (:164 "nothing; the one write path") vs the write path being `World.write` (world.py:1430), with the spec's `gate.write(token, ...)` (:562) differing in name; documented as a B4 third disposition at world.py:1462 (L16 cross; L02-03). (c) 04:927 carries an AMENDED 2026-11-12 clause (A-30; A-97) the finding L09a-12 omitted, so its CONVENTION grade is overstated (C4); row 35 likewise (L10-11). (d) L01a's cross-lane flag: the `loop/` row ("driver + six steps") is discussed in `loop/__init__.py:8-24`; code docstrings say six and seven (L01a-07); no lane graded that row. (e) 04 has no import-direction rule, so L16-01/-07/-08 FAILS verdicts over-read placement preferences (C5). (f) `queries/inputs.py` holds every module's records while holonic §45 :1726 places them in `modules/<name>/` (L16 candidate; ungraded as §45 is a res:// layout). (g) `entrenchment(h,H)` is named in holonic:556,607 (L06b-06 deletion touches a Layer-1 named function); `manifest` is a done-condition at 04 PART E step 10 (L02-06). (h) INCONCLUSIVE graded rows (nothing in 04 decides): L04-03 (Jordan-ruled seam), L06b-05 ("any store, at a barrier only"), L05a-15, L07a-08 (row 53 covers boot -> harness only), L09b-14 (cycle is a declared SHRINK-ONLY exception per C4, not "unseen"). (i) 04 `:1727` "no state between calls" confirmed verbatim (L09a-03).

## 6. Corrected removable lines (de-duplicated, critic-corrected)

Basis: ledger `lines_removable` column; 12 merged ids counted once; critic figures replace lane figures where given (L01a-03 25->6, L01a-11 25->0, L02-05 and L02-09 ->0, L04-04 45->25, L04-12 25->4, L05a-02 60->25-35, L05b-03 110->50, L05a-13 25->0, L08-03 3->0, L13-03 290->225 KB, L14a-06 60->40). Where the critic said only "optimistic" I scaled or kept the lane figure and flagged it. Lower bound applies C2's 2x haircut (x0.5) to code figures no critic reproduced (NOT-ATTACKED and PARTLY without a stated number); 1.5x (x0.67) is given beside it. Four kinds are not additive.

| kind | lane-claimed raw (with duplicates) | de-duplicated lane | corrected range |
|---|---|---|---|
| **Code/test/tool lines deleted** | 14,217 | 13,176-13,941 | **9.4k (2x haircut) / 10.2k (1.5x) to 13.3k** |
| of which engine/season+modules subject | n/a | 5,417 | 3.0k to 4.8k |
| of which plan-scheduled already (loops.py 550, obligee 185, degree-sweep dir 1,300, definitions_store 216) | | 2,251 | about 2.2k inside both bounds; excluding them: 7.2k-11.0k |
| **Comment/docstring/prose lines trimmed** (not code) | 13,125 | 11,775-13,125 | 5.9k to 12.6k, 82% unverified; hazard below |
| Lines moved, 0 removed | 7,165 | 7,165 | 7.1k (L04-01 2,000; L14a-10 3,000; L14a-07 1,000; L16-04 850) |
| Data/artifact KB deleted | 2,511 KB | 1,976 KB | 1.3-1.9 MB (L13-04 535 KB; L13-12 up to 600 KB; L15a-10 208; L13-03 225; L13-05 93) |

Reading: about 9-13k lines of code/test/tool can go if every lane proposal is acted on, 3-5k of it in the engine/season and modules subject, and a fifth of the total is already scheduled by the active plan. Prose trims are the biggest uncertain term: C1 shows L02-02's 2,500 is "well under" (I used 1,250-2,000 as my own interpolation) and the blocking tag parser makes "comment-only, risk none" false for any trim touching `[JUSTIFIED|GROUNDED|DECLARED-DIVERGENCE|CALIBRATED-DEBT|FORK:]` or `[ASSUMPTION` lines. Two figures the critics could not reproduce are carried flagged: L13-03 (225 vs 290 KB) and L09a-05's 450-600 lines (INCONCLUSIVE; blocking golden-modes check keeps the arm, so range 0-600). Carried at face value: L11a-03's 1,400 (PARTLY; only `definitions_store`, 216 lines, was shown plan-named).

## 7. Held-up list (checked and found sound; do not "fix")

- Token discipline: `Token(` only at driver.py:54, stale token raises `NoToken`, `_TenureView.append` and `remove_person` refuse (ran), no `Token(`/`mint_token` in loop/ (L01a, L01b, L02, L16).
- Read-only queries: no write through any parameter in world_q, person_q, faction_q, cache (ast whole-file); `person_q` imports no world side (L06a, L06b, L16).
- `decision/` owns nothing, imports no `state.world`/`loop`/`seam`/`harness`; transitive closure confirmed by C5 (29 modules, none forbidden) (L03, L16-10).
- modules/ closure reaches no `engine.season.{state,data,queries.world_q,loop,seam,...}`; engine/season imports no `modules.*`; `composition.require` resolves all 26 roles (L16, L04).
- Determinism: draws via `draw_factory`/`H`, no `import random` in loop/decision/boot/combat/mass_battle; `rngsource` ContextVar with no default (L01b, L03, L08, L09a, L09b).
- Registries read at runtime by loaders: `load_yaml` the single duplicate-key-refusing reader; `tensions.py` clean; exporter round trips current for composition, descriptors, names, game_constants, troops, season_registries, sim_params, engine_params, battle_orders (L05b, L11b, L13); `ci_checks_registry` 40 rows all paths exist (L13); 127 YAML duplicate-key scan clean (L13).
- No scripting drift found in `effects_*`, `_opening_set`, combat logic (verb comparisons are roster membership only) (L01a, L01b, L03, L08); `sigma.py` class-literal branches not reviewed (META-4).
- Dice ladder single-owned forward (`degree_from_net`); context-key validation before the band (L04); `valoria_dice` ladder delegates (L12).
- `contest_max_depth` repetition at 16 harness sites is RULED duplication (driver.py:316-324, test_d9c) (L07a, L07b-05, C3).
- `arms.py` is deliberately unwired with a registry row and test (L07a); `flat_fold` asserts the sweep did not no-op (L07a).
- Test practice: `checked >= N` floors and planted controls in the sampled tests; `approx` only where a tolerance is the claim; KNOWN_RED xfails still xfail (L04, L14a-c, L15a/b); `fmath`/`per_die` one-owner tests have anti-vacuity (L15b).
- Lane markers: 19 registered, YAML places all 103/139 files, 3 unplaced default by design; `tests_for_diff` imports conftest tables (L12, L14b).
- `ci_common` primitives each defined once with live callers; `ci_claim_provenance_check` uses `load_alias_map` correctly (L11a).
- `armyrecord.py`, `tensions.py`, `faction_q`, `clock.py`, `effects_army.py` named as models (L09a, L05b, L06b, L01a).
- `variant.py` install/restore paired with try/finally; `lanchester_signature` has `checked >= n` (L09c).
- `proceeding.py` and settlements/fieldwork modules: every top-level name referenced, all 16 composition rows resolve, uniform ValueError style (L10).
- `hole_register`/`sim_params` pair: `sim_params` export is current and no second owner of the 317 settings found (L05a).

## 8. Items touching rulings (neutral; no recommendation)

1. `.claude/settings.json:10` deny-list contains `ScheduleWakeup`; CLAUDE.md §11 (lines 631-633) lists it as "Deliberately NOT denied" and permits one 20-minute timer; `skills/methodology-execute/SKILL.md:639` arms it; `tests/valoria/test_no_polling_triggers.py:78-83` comment says it was allowed 2026-11-20 and asserts only subset (L12-01, CONFIRMED by C3).
2. CLAUDE.md §0.2 "Nothing ships inert or turned off: a setting with a justification is on; one without is deleted" against shipped-off switches and arms: L01a-11, L01b-08, L02-05, L02-09, L03-03, L09a-05/L09b (41 bool switches True), L08-03, L06a-15, L04-03/-08; v15 plan rows own most (B98.08/.15/.17/.18/.19/.32, S-R02.01, S-R05.01), and hole row H-360 keeps `off` as a control.
3. §0.1 pt 5 (a guard must earn its existence; "no guard may be built") against: L14b-10 (W15 test is process apparatus; currently red per L13-01), L11a-10/-15 and L12-16 (A3: Jordan's call), L11b candidate on `mechanics_index_gen`/`freshness_gate`, L15b-12 (pt 3 read strictly: about 250 lines).
4. §1 "`_history` files" and the B4/`[ASSUMPTION; ...; revert:]` disclosure convention against history-prose trims (L13-03, L13-12, L11a-09, L02-02, L03-02, L12-09), plus the blocking CI tag parser.
5. §3 "A tool whose subject has died is deleted, with its FORK row (RULED 2026-12-14)" against tools the lanes name: L11a-03, L11b-02, L11b-10, L13-05, L12-02/-03, L15a-09; L12-07 (a prose-reading instrument) is flagged "Jordan's".
6. §2 one active plan per lane: L07a-01 (R01.motion), L07a-02 (R05.del/S-R05.03), L04-05 (R05.del names the dir), L11a-03 `definitions_store` (S-R05.03) are already plan-deleted.
7. §6/§0.05 godot docs: L12-12 flags 5 STALE-bannered docs (70 KB); §0.05 "does not license deleting design docs" vs §1 "retiring means deleting" (the lane asks for a reading).
8. §8 restructure-ledger multiple parsers: L11a-06, L12-06 (known violation).
9. 04 AMENDED rows (A-30, A-97) and H-115 (loader SystemExit) bear on L09a-12, L10-11, L03-10, L05a-04.
10. §0.4/§8: `export_mb_contact.py --check` red and results.json W15 test red at HEAD (L13-01/-02); neither is in `tests/valoria/conftest.py` KNOWN_RED (that register lists two other ids, both xfailing; L15b).
11. CODEOWNERS makes the workflow Jordan's: L12-09, L12-10, L11a-08 (CI passes `--check-only`), L12-15 (`|| true` was ruled report-only).

## 9. Candidate rules (E5; gathered as written by the lanes, none adopted)

Docstring/comment: no rule limits dated build history in docstrings (L01a, L05b, L14a-c, L15a); a function's docstring may not exceed its body (L06a); `[JUSTIFIED]`/`[ASSUMPTION]` tag placement (L06b); module docstrings repeating the registrar boilerplate (L10). Structure: step modules as free functions bound onto a class for source-scanning tests (L01a); step functions carry no docstring (L01b); one import-time refusal exception type for `data/` loaders (L05b) and three "refuse by row" shapes (L05a); eager vs lazy loader timing (L05a); 12 lazy `global` caches (L16); `TRACE` process-global singleton and `Seen` registered at import (L02); `Rung` whitelists attributes while `Person` accepts any (L02); `wrappers/*` re-implement the return dict by literal (L04); a leaf reader holding a rule function (L04); `decision/` members not named in §A.2 carry no B4 disposition (L03); modules' CI-number/A-25 docstring convention (L08); authored data in a 943-line Python file with import-time baking (L08); records for all modules living in `queries/inputs.py` (L16); `Offer` named in two places with two meanings (L06b). Switches: always-on switches keep OFF arms with no stated expiry (L09a, L09b); attribute-presence as a mode flag (L09a); which home a non-switch constant takes (L09b). Instruments: harness CLIs have no registry row so "an instrument has a caller" is unrecorded (L07a); instruments pin 7 private names (L07a); `print` mixed with returned structures (L07b); probe-id gaps (L07b). Tools/data: `sys.path.insert` bootstraps in workbench scripts (L09c, L11b: 37) and no common `report()` shape (L11a); tracked result artifacts beside code with no named owner (L09c-136) and derived-and-tracked artifacts with no blocking regenerate gate (L13); `*_history.md` size unbounded (L13); whether the pt-5 predicate covers `mechanics_index_gen`/`freshness_gate` (L11b); workflow history comments (L12). Tests: which scope a source-scan uses and `files.package_modules()` as the owner (L14a); whether a test helper may live in a `test_*.py` (L14a, L14b, L14c, L15b); no size cap (L14b); docstrings citing deleted workplans (L14c); lane assignment by file-name regex unchecked against imports (L15a); tests narrating re-pin history (L15a); names that keep a retired subject (L15b); a test-lane marker explicit in 1 of 32 files (L15a).
