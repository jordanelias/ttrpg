# Valoria coding audit, round 2 (Fable), final

Tree: `/home/user/ttrpg` at `63bd822`, read-only. This document replaces AUDIT_v1 and stands alone. It was rewritten after an independent adversarial challenge; the last section lists every challenge item and what changed. Figures marked **[R-n]** were reproduced by me (Appendix A: command and result). **UNVERIFIED** means the claim rests on a lane review alone. **NEEDS-RUN** names the exact run that would settle an open point.

Sources: the meta-analysis and its ledger (357 rows from 26 lane reviews), six critic reports (215 findings attacked: 135 confirmed, 78 corrected, 2 refuted; 153 not attacked), the adversary's challenge, and the tree.

## 1. Verdict

**The game code is structurally coherent and centralized at its core, but it is hard for a human to read, and it currently has no working automatic observer of its own seeded output: 11 of the 13 stored output pins fail at HEAD and CI deselects all 13.** That second fact governs everything else in this audit, because "streamline without changing behaviour" can only be shown by comparing output before and after, and the stored comparisons are stale.

Streamlining by deletion is small for the game code: about **0.9k lines** are confirmed, unblocked and not already scheduled by the active plan, against 55.7k code lines in `engine/season/` and `modules/` (under 2 percent); the ceiling is about 3k. Outside the game code, dead tools and instruments add about 2k to 3k confirmed lines. The larger return for legibility is not deletion: the game code is 41 percent comment and docstring by line, and 30 files exceed 1,000 lines.

What is shown to hold, and how:

| property | evidence | checked by |
|---|---|---|
| Determinism of a seeded run | the two-season single-NPC run gives hash `9d1f72ab...` under `PYTHONHASHSEED` 0, 1 and random **[R-40]** | me; the adversary independently |
| Single write path | direct dict writes in `loop/` run inside `World.write` closures | adversary (not re-run by me). One qualification: the closure route does not apply the no-op check that the `Change` route applies (`state/world.py:1442-1457`, docstring) **[R-41]** |
| Engine names no subsystem; no `sys.path` edit in game code | grep finds prose mentions only **[R-9]** | me |
| `decision/` reaches no world, loop, seam or harness module | transitive import closure | critic C5 |
| Registries read through one duplicate-key-refusing reader; nine exporter round trips current | `--check` runs | lanes L11b, L13; the tenth is red **[R-2]** |
| Size and shape | 187 files, 109,586 lines, 30 files over 1,000 lines, 93 functions over 80 lines, 21 over 200 **[R-10]** | me |
| Token discipline, read-only queries | lane reads and ast scans | lanes only; UNVERIFIED by me and not attacked by critics |

What does not hold:

- The pin estate is red: `pytest engine/season/tests -m shipped_pin` collects 13 tests, 11 fail **[R-42]**. They are deselected in CI by a ruled exception (`pytest.ini:41`) and the lane handoff lists them as carried reds. The staleness is known and plan-owned; the consequence is that nothing automatic watches season output today.
- The one remaining automatic probe (`tools/m1_acceptance.py`) runs a single-NPC season that calls no battle, no fight and no realm build **[R-43]**.
- The local gate tier fails at HEAD on a stale calibration table **[R-2, R-3]**.
- One blocking gate reports clean over zero files from another directory **[R-5]**; one instrument exits 1 when run **[R-6]**; one module never imports `math` and calls it **[R-1]**.
- 156 of 295 season test files import other test files as libraries **[R-11]**.

## 2. Systemic findings (root causes)

"Pattern" means one cause recurs and is fixed at its owner; "one-off" means fix in place. No tree-wide guard is proposed.

**S0. Season output has no live observer. (State of the tree, not a code defect.)** 11 of 13 pins red **[R-42]**; CI deselects them; the m1 probe is blind to battles and realm building **[R-43]**. The active plan (v15) reserves re-recording to slice closers and to its final count, so this is not a session-level fix. For this audit it means every behaviour-touching package needs the run-once comparison in section 3.2, and none can rely on the suite.

**S1. History is written into code instead of commits. (Pattern.)** Non-test game code is 55,734 code lines, 16,174 comment-only lines and 28,389 docstring lines **[R-10]**; excluding one generated data file, prose is 48 percent. 452 lines carry a date and 1,079 name Jordan **[R-12]**. Ledger ids: L01a-01, L01b-12, L02-02, L03-01/-02, L05a-03, L05b-10, L06a-06, L06b-04, L07b-03, L09c-04, L11a-09, L12-09, L14b-06 (trim sizes UNVERIFIED except L02-02, L03-02). Owner: commits and ED ledgers. Three constraints the lanes missed: (a) 1,056 prose lines carry provenance tags **[R-10]** parsed by a blocking gate **[R-14]** and read by tests **[R-15]**; (b) the clone is shallow, 123 commits **[R-44]**, so `git log` cannot recover most history locally; (c) some of Jordan's rulings exist only in code comments: of 41 distinct quoted rulings my scan found in game code, 10 appear nowhere under `registers/`, `references/` or `canon/`, and 6 appear in no YAML, JSON or Markdown file in those trees, the game trees, `workplans/` or `architecture/` **[R-45]** (the adversary's wider scan gave 48, 16 and 9). Ruling text is therefore not safely "already in the commit".

**S2. Work accretes in place by batch. (Pattern.)** `world_q.py` 8,758 lines; `test_season_shape.py` 10,433; `build_realm` 949; `witness` 816; `matter` 687 **[R-10, R-16]**. Ids: L01a-01, L01b-01/-02, L03-01/-02, L04-01, L05b-04, L06a-01, L07b-01, L08-01, L09a-04/-06, L09b-02, L14b-03, L14c-07, L16-07. Owner: the existing seams (section 4). Moves, not reductions.

**S3. An owner exists but lacks the accessor consumers need. (Pattern.)** Per-mille literal at three sites beside `matter.PER_MILLE` **[R-17]** (L01a-04); band-edge inverse twice (L04-06); baseline literals at six sites (L09a-02); live-holder comprehension in 11 copies because `edges_of` is keyed by subject (L01a-06, corrected: needs a new index, risk above "low"); exporter scaffolding in 11 exporters **[R-18]** (L11b-01); four restructure-ledger parsers (L11a-06, L12-06). Owner: the existing single owner per fact.

**S4. Instruments and derived outputs with no caller rot without signal. (Pattern, mostly outside the game.)** `harness/loops.py` exits 1 **[R-6]**; `tools/registry.py` has no importer **[R-7]**; `golden_element_parity.json` is loaded by nothing **[R-8]**; the `generated_layer` fixture has no user **[R-19]**; `mb_contact` is stale **[R-2]**. Ids: L04-05/-08, L07a-01/-02, L11a-03, L11b-02, L12-02, L13-01/-02/-05, L15a-01/-02/-09/-10. Owner: the active plan for most (section 3.3 separates them); deletion with a `FORK:` row for the rest (CLAUDE.md section 3).

**S5. Test files serve as helper libraries. (Pattern.)** 156 of 295 files, 347 import statements, `test_u7_remit` imported 53 times **[R-11]**; `_no_spoilage` defined in 9 files **[R-20]**. Even the realm run used as this audit's control lives in a test file (`test_choose_watch._play`). Ids: L14a-07 (+L14b-01, L14c-06), L14a-06, L14b-02, L14c-04/-05, L15b-03, L15b-11. Owner: `_*.py` helper modules, as the directory already has.

**S6. Conventions spelled several ways. (Pattern, low consequence.)** Six root-constant spellings in tools **[R-21]**; `SystemExit` 138 and typed refusals 317 in `data/` **[R-22]**; 18 argparse and 14 hand-parsed harness CLIs **[R-23]**. Section 5.

**S7. Gates that pass on empty or missing input. (One-offs.)** `ci_register_size_check.py` off-root **[R-5]**; `valoria_local.py` skips a missing gate **[R-24]**; `broken_dependency_checker.py` prints a standing `[ERROR]` then "verified" **[R-3]**. Ids: L11a-01/-02/-05/-11, L11b-09, L12-04, L07a-06.

**A limitation of the review chain itself.** Reviewers, critics and my own first round each declared something dead or unnamed after too narrow a search: callers reached by string, seam or CLI; a shipping-gate test that lists tool paths as data; an open lane handoff; the plan's write sets. Every deletion below names the wider search and the plan row check as its control.

## 3. Streamlining plan

### 3.1 Removable lines: three figures, stated separately

Basis: the ledger's `lines_removable` column, re-summed by me **[R-25]**, then partitioned.

| | all areas | of which game code (`engine/season` + `modules`) |
|---|---|---|
| Ledger total as claimed (code, test, tool lines) | 12.0k to 13.5k | 3.9k to 4.8k |
| **Plan-owned** (v15 already schedules or owns the file; not audit yield): degree-sweep 1,305, `loops.py` 551, `obligee_report.py` 184, `definitions_store.py` 215, `stubwire.py` 78, `score_parts.py` 139, `BandExtension` about 130, `answers_first` about 75, the `conftest` layer block about 130 **[R-26, R-27]** | about 2.8k | about 1.1k |
| **Blocked** by a ruling or a kept check: L09a-05 (0 to 600), L14b-10 (0 to 300), L15b-12 (250), L07b-05 (40, ruled duplication) | 0.3k to 1.2k | 0.04k to 0.64k |
| **Withdrawn** after the challenge (the claim was wrong): `test_persubunit_stress.py` 287, the `pathres` CLI half 330, about 90 of `_draw_stream.py`'s 160 **[R-46, R-47, R-48]** | about 0.7k | 0 |
| **Net new, critic-confirmed** | **about 3.9k** | **about 0.9k to 1.0k** |
| Net new, critic-corrected (figure reduced by the critic) | about 2.3k | about 0.8k |
| Net new, not attacked (UNVERIFIED) | about 2.1k | about 1.0k to 1.2k |
| **Net new range** | **3.9k to 8.3k** | **0.9k to 3.0k** |

The meta-analysis's "9.4k to 13.3k" reproduces as arithmetic but mixes these categories. My first-round floor of 2.0k for game code was wrong: more than half of it was the plan's or blocked.

Comment and docstring trim: the meta gives 5.9k to 12.6k lines. Only 80 of those lines sit on a confirmed finding and 1.5k to 2.25k on a corrected one **[R-25]**. The stock is 44.6k prose lines in game code, 1,056 tagged **[R-10]**. **The yield is unknown until a pilot measures it; 6k is a planning figure, unproven.** Lines moved without removal (about 7k) are not counted anywhere above.

### 3.2 Controls (named; H2's reach was run, the rest were not)

- **H2 (output-value differential; replaces the first round's control).** On the base commit and on the edited tree, with `PYTHONHASHSEED=0`:
  1. `PYTHONPATH=. python -c "from engine.season.tests.test_choose_watch import _play; print(_play(0,2)[0].content_hash())"`. At HEAD this prints `bdd3f78322d6184fb3c89bd56d50bb99` **[R-49]**. The values must be equal.
  2. `python -m pytest engine/season/tests -m shipped_pin -q -n 4 -vv`, saving the assertion lines; compare the computed (left-hand) values base against edit. "Same set of failures" is not the test: a red pin stays red whatever the edit does.
  3. For anything under `modules/mass_battle` or `modules/combat`: `python tools/ci_golden_modes_check.py` and the lane `python tools/tests_for_diff.py` names.
  
  **Reach.** A profile of run 1 shows it calls `build_realm` 1, `run_battle` 1, `resolve_field` 1, `resolve_engagements` 3, `orderofbattle.place_posts` 3, combat `engagement` 6,024, `fight` 2,700, `proceed` 98, `witness` 10, `matter` 2, `_eff_march` 1, `_opening_set` 640 **[R-49]**. One battle in the run is thin cover for mass battle; that is why step 3 exists. **For each edited symbol, show one profile line proving the run calls it before counting H2 as its control**; an edit the run does not reach has no control and is not made. Run 1 took 3 min 26 s under the profiler; unprofiled time NEEDS-RUN (`time` the command once).
- **A (AST differential, run once, not kept).** Parse before and after, drop docstring nodes, compare `ast.dump`. Proves no code changed. It does not see docstrings, so for any file whose CLI prints `__doc__` (16 harness files reference it; `obligee_report.py:167` parses `USAGE:` from it) **[R-50]**, also run `--help` before and after.
- **G (wide search).** `grep -rnw <name> .` over py, yaml, yml, json, md, ini, including `systems/*/sim/`, `.github/`, `.claude/`, `registers/handoffs/`, `references/ci_checks_registry.yaml`, `tests/valoria/test_engine_params_bridge.py`, and `workplans/valoria_workplan_v15.md`. A deletion proceeds only if every hit is the definition or prose, and no v15 write set names the file.
- **L (lane run).** `python tools/tests_for_diff.py`, the lane it names, once.
- **X (exporter round trip).** Each `tools/export_*.py --check` exit code before and after; `git diff --stat engine/engine_params/` empty after rebuild.
- **C (collection count).** `python -m pytest engine/season/tests --collect-only -q | tail -1` equal before and after.
- **P (plan check).** `grep -n <file basename and directory> workplans/valoria_workplan_v15.md`. If a write set names it, the item belongs to that track and leaves this list.

### 3.3 Work packages, ordered by benefit times safety

**Not on this list (the plan's work, listed so nobody double-counts or pre-empts it):** `engine/reference/degree-sweep/`, `harness/obligee_report.py`, `stubwire.py` with the `m1_acceptance` stub row, `definitions_store.py` with `conftest._build_the_layer`, `BandExtension`, `answers_first` (all v15 S-R05.03 / R05.del); `harness/loops.py` (R01.motion write set; B11F2 decides "shipped on or deleted"); `decision/score_parts.py` (R08.in write set; it also feeds `sim_params.json`); `mb_contact` re-measure (T0, R09.mb) **[R-27]**. Two edits those deletions need, which the plan rows do not spell out and a closer should know: `tests/valoria/test_engine_params_bridge.py:87` lists `tools/definitions_store.py` in `AUTHORED_PARSERS` and the test at `:262-273` fails until the entry is removed in the same commit **[R-46]**; `references/ci_checks_registry.yaml` row for `build_identifier_census.py` says it is run by the `generated_layer` fixture.

| WP | scope and action | lines removable (net new) | behaviour risk | control before any edit | order | class |
|---|---|---|---|---|---|---|
| **1** | **Fix-first defects** (section 6: D1, D3, D4, D6, D7, D8, D9, D11). D1 and D7 touch files in v15 write sets: control P decides whether this session or the owning track makes the edit. | about 0 | low; each changes a failing or silent path | per item in section 6; D1 uses H2 step 3 | first | safe-mechanical |
| **2** | **Unused imports and locals, auto-fixable set only.** `ruff check --isolated --select F401,F841,F811 --fix`: 326 fixable of 414 **[R-28]**. In game code 99 F401 hits, of which 44 are package re-exports in `__init__.py` files and are live; ruff marks them not auto-fixable; 55 are fixable **[R-51]**. Exclude every `__init__.py`. | about 250 to 320 | low | G on each removed public name; L; for game-code files, H2 run 1 | after WP1 | safe-mechanical. Quick win for tests and tools |
| **4a** | **Dead tools and artifacts no plan row owns.** `tools/registry.py` (423) and `tools/build_engine_atlas.py` (593): both are listed in `test_engine_params_bridge.py` `AUTHORED_PARSERS` (`:90`, `:105`) and the entry must be removed in the same commit **[R-46]**; `tools/build_identifier_census.py` (554), after S-R05.03 removes its only caller, with its registry row; `vocab_store` and its generated set (174 lines, 93 KB; two exemption lists then name a missing file, harmless); `tests/sim/reverse_pair_symmetry.py` (135); the five unused functions in `tests/valoria/_draw_stream.py` (`static_draw_sites`, `static_site_shape`, `engine_draw_sites`, `dynamic_site_shape`, `underlying_random_calls`, about 70 lines; `RecordingRandom` and its import-time patch at `:126-190` are live and stay) **[R-48]**; `golden_element_parity.json` (50 KB) with the three stale comments in `combat_systems.py` **[R-8]** (comment edit is in an R04.c5-owned directory: hand to that track or wait); the Key-based graph in `skills/valoria-vector-audit/scripts/vector_audit.py` (about 210, retired by ED-IN-0232); `tests/sim/v32-combat-balance` superseded scripts (208 KB, critic-corrected: read the exemption roster first). | about 2.0k to 2.2k lines; about 350 KB | none for the game; medium for the suite if the same-commit edits are missed (a shipping-gate test goes red) | G; P; `python -m pytest tests/valoria/test_engine_params_bridge.py -q`; a `FORK:` row per tool | after WP1 | safe-mechanical with the named co-edits |
| **7** | **One exporter round trip.** The read-compare-report-write block is in each of 11 exporters; three open files without `encoding=` **[R-18]**. Move it to `tools/ci_common.py`. | about 140 | low | X, exit codes recorded first (one is already 1) | after WP4a | safe-mechanical |
| **8** | **Tools bootstrap.** One root constant from `ci_common` for six spellings **[R-21]**; drop redundant `sys.path.insert` (L11a-07); route the two extra ledger parsers in `skills/valoria-vector-audit` to `pathres` (L12-06). Leave `broken_dependency_checker`'s parser unless its verdicts are diffed (CLAUDE.md section 8). | 40 to 90 | low; medium for any parser merge in a blocking gate | each touched gate's stdout and exit code before and after | after WP4a | safe-mechanical; parser merge needs-differential-run |
| **6** | **Test helpers out of test files.** Move shared builders out of the five most-imported test files (143 of 347 import statements) **[R-11]** into `_*.py` siblings; one `_no_spoilage` **[R-20]**; one `field_path` (L15b-03); one `plant_band` (keep its `works_outlay` planting, L14c-05). | 150 to 250 removed; about 1,000 moved | none for the game; medium for the suite. `_*.py` helpers fall outside lane placement, so `tests_for_diff` routes edits to them to the full gates | C; L; G | after WP2 | safe-mechanical if C holds |
| **9** | **History prose out of code.** Editing rule: keep what the code does, its contract, tagged provenance, **and ruling text** (any quotation of Jordan's words, and any A-, ED- or H- ruling citation) unless the commit cites a ledger row that holds the same text. Remove re-pin logs, "was X until batch Y", plan-position narration. Pilot on two prose-heavy files no v15 write set names: `engine/season/harness/probes.py` (733 prose lines to 1,898 code) and `engine/season/harness/register.py` (323 to 535) **[R-52]**. (`modules/mass_battle/` and `modules/combat/` are owned as directories, so their files are out.) Not `data/fixtures.py` or `state/gate.py`: both are in v15 write sets. | unknown; 6k planning figure, unproven | none for outcomes if A holds; real for provenance (S1 c) and citations | A; `--help` where applicable; `python tools/ci_sim_fabrication_check.py`; tag count equal before and after; P; L | after WP5; other files only as their owning track closes | safe-mechanical under A plus the ruling-text rule |
| **5** | **Small dead code and second copies in game code.** Per-mille literal to `PER_MILLE` (L01a-04) **[R-17]**; band-edge inverse (L04-06, two true copies); baseline literals (L09a-02); unused path anchors in `data/files.py` (L05a-07); `entrenchment`, `Offer`, `holdings` (L06b-06/-07; `entrenchment` is named in the holonic spec, read it first); unread `EngineConfig` fields (L09a-01, with edits to `ci_golden_modes_check.py:74-80` and two tests); the equipment registry framework (L09a-03); write-only terrain state and inert parameters (L09b-05/-09/-10); `ladder_error` (L04-13); `_Window` fields (L02-13); fixture-bundle signatures in `person_q` (L06b-01). | 0.5k to 0.9k | low to medium; these are on the season path | P per file (several are in write sets: then the item goes to that track); G; H2 with a reach line per symbol | after WP2 | needs-differential-run |
| **11** | **Ownership seams.** `World` flag toggling into a context manager (L02-04); six sideways helpers into `effects_shared` (L01a-02, zero net); `sigma` privates (L04-02); opener derivation by `ast`-walking effect source (L05b-03). | 60 to 110 | low to medium | P; H2; for L05b-03 dump the derived opener roster before and after | after WP5 | needs-differential-run |
| **10** | **Split the largest files (move-only).** Maps in section 4. | 0 (about 7k moved) | none for outcomes if pure; medium to high for tests: 63 `setattr` sites on `world_q` in 26 files once aliases and string targets are counted **[R-53]**; negative source-scan assertions such as `"_rehome" not in ... getsource(SeasonDriver.deliberate)` stay green and stop observing once code moves | A per moved function; H2; L; make each monkeypatched stub raise once to prove it still patches; list every `not in ... getsource` assertion naming a moved function and re-point it | last among mechanical work; every target (`world_q`, `sigma`, `gate`, `rosters`) is in a v15 write set, so each waits for its track | needs-differential-run |
| **12** | **Decompose the longest functions.** Extract phases in existing order only. | near 0 | high: float-sum order, draw order, one fold that depends on a later rebind of a closed-over name (L01b-03) | H2 on at least three seeds and two seasons, reach shown; positive source scans will fail loudly and must be re-pointed | last; one function per commit; after its track closes | needs-differential-run |
| **13** | **Data artifacts.** Contact table in four forms (L13-04, 535 KB; plan-owned shape); `*_note` prose in `verb_table.yaml` (about 225 KB, sizes UNVERIFIED; `verbs.py:969-979` declares notes an ignored class, so deliberate); `hole_register.yaml` prose (UNVERIFIED size): the ruling-text rule of WP9 applies, since the register is sometimes the only second copy of a ruling. | not counted | medium for runtime-read files | X; H2; parsed-table equality for `verb_table.yaml` | after T0 | needs-differential-run; low priority |
| **14** | **Shipped-off settings.** Not a package: the plan decides (section 7). One note for the S-R05 closer: six settings are named by no v15 row **[R-30]**. | n/a | n/a | n/a | n/a | plan-owned |

Quick wins that cannot move a seeded value: WP2 (tests and tools share), WP4a, WP7, WP8 (first two parts), WP6, WP9. "Cannot move a value" is not "safe": WP4a turns a shipping-gate test red without its co-edits.

## 4. Legibility plan

### 4.1 What a cold reader meets

`queries/world_q.py`: 8,758 lines, 3,719 of them code. `data/fixtures.py`: 2.8 comment lines per code line **[R-10]**. `harness/headless.py --help`: a plan narrative **[R-13]**. The code under the prose is orderly by the lanes' sampled reads.

### 4.2 Where text should live

| kind of text | keep in code? | home |
|---|---|---|
| what a function does, inputs, outputs, refusals | yes, short | docstring |
| an invariant the next editor could break (ordering, float-sum order, draw order) | yes | comment at the site |
| provenance tags (`[JUSTIFIED: ...]`, `[ASSUMPTION; ...; revert: ...]`, `FORK:`) | yes, verbatim | comment |
| ruling text: Jordan's quoted words, A-/ED-/H- citations | **yes, until a ledger row holding the same text exists and is cited** | comment now; ledger later |
| which batch changed a value, what it read before, re-pin sequences | no | the commit; the ED ledger |
| plan positions as explanation | no | the plan while open |
| line-number citations into other files (`04:NNN`) | no; cite the row or section name | L16-05: 141 such cites, many stale |
| CLI usage | yes, as the first lines of the docstring or an argparse description | so `--help` is usage |

### 4.3 Split maps (move-only; line ranges are the lanes', UNVERIFIED; file sizes are mine)

| file | lines | split along | constraint |
|---|---|---|---|
| `queries/world_q.py` | 8,758 | strife readers (about 855 lines, whose reader is a harness study plus one stamp; L06a-14, L16-04); occasion and attention terms; `WorldReader`; the rest by existing section heads | 63 patch sites **[R-53]**; R01.motion and R08.in write sets |
| `seam/wrappers/sigma.py` | 2,725 | term functions; provider protocol; proceeding input (L04-01) | R01.motion write set; lines 736 to 1436 unread by any lane |
| `harness/probes.py` | 2,925 | fixture library (about 360 lines) versus probe corpus (L07b-01) | many tests import the library half |
| `state/gate.py` | 2,276 | mint and window versus the `may_*` authority rules (L02-03) | R04 write sets; the Layer-1 row names `gate` |
| `data/rosters.py` | 3,403 | generic `roster()` reader versus table loaders (L05b-04) | R01.motion write set; import-time effects |
| `tests/test_season_shape.py` | 10,433 | by suite names in `season_test_suites.yaml` (L14b-03) | edit the YAML in the same commit; control C |
| `modules/mass_battle/hierarchy/units.py` | 2,853 | `Unit` class versus order and trigger records (L09a-04) | replace the 28 star imports in `modules/mass_battle` first **[R-31]** |

### 4.4 Naming

Names imported across modules are not private: rename at the split (L16-06, 87 names, UNVERIFIED). Tenure kinds as named constants throughout (L06a-11). Test files named by subject when split (L14b-12, UNVERIFIED). `run_battle(unit_a, unit_b)` takes armies (L09a-13).

### 4.5 Where to look

| question | place |
|---|---|
| What happens in a season | `engine/season/loop/driver.py`, then one file per step |
| What may write what | `engine/season/state/world.py::write`, `write_matrix.yaml` |
| What an NPC can choose | `engine/season/decision/options.py`, `choose.py` |
| What a verb does | `engine/season/verb_table.yaml`, `loop/effects_<domain>.py` |
| A setting's value | `engine/season/data/fixtures.py` |
| How a roll resolves | `engine/dice_engine/dice_engine.py::degree_from_net` |
| A fight, a battle, a proceeding | `modules/combat/wrapper.py`, `modules/mass_battle/battle_loop.py`, `modules/social_contest/proceeding.py` |
| How a number reaches the port | `tools/export_*.py` to `engine/engine_params/*.json` |
| Why something is as it is | the comment at the site for rulings; ED ledgers under `registers/`; `git log` only where the clone is not shallow |
| What is being worked on and by whom | `workplans/valoria_workplan_v15.md` section 1.4; `registers/handoffs/HANDOFF_<LANE>.md` |
| Whether it runs | `python tools/m1_acceptance.py --summary` (NOT MET at HEAD per the adversary's run; not re-run by me) |

Models to read like (lanes, held up): `armyrecord.py`, `data/tensions.py`, `queries/faction_q.py`, `queries/clock.py`, `loop/effects_army.py`.

## 5. Best-practice consistency: one form per dialect

Recommendations about code, not rules; no checker is proposed.

| dialect | forms found | single form | existing owner |
|---|---|---|---|
| Load-time refusal in `data/` | `SystemExit` 138, typed 317 **[R-22]**; `verbs.py` states a rule and breaks it at import (L05b-06) | typed refusal inside functions; `SystemExit` only at registry load, where hole row H-115 and tests fix it. The defect is the mix within one file | `state/gaps.py`; `data/rosters.py::roster` |
| Refusal in `queries/` | `ValueError` 41, typed 41 **[R-22]** | typed | same |
| Refusal in `modules/` | `ValueError` 150 **[R-22]** | keep | none |
| CLIs | argparse 18, hand-parsed 14 **[R-23]**; exporters differ on what no flag does (L11b-14) | argparse; `--seed`, `--seasons`; exporters `--build` writes, `--check` compares, no flag prints help | `harness/headless.py`; `export_engine_params.py` |
| Encoding | bare `open` in three exporters **[R-18]**; 17 bare `read_text()` in game code **[R-32]** | `encoding='utf-8'` | `rosters.load_yaml`; `ci_common` |
| Exporter scaffolding | per file, 11 times **[R-18]** | one helper | `tools/ci_common.py` |
| Repo root in tools | six spellings **[R-21]** | `ci_common`'s | `tools/ci_common.py` |
| Test helpers | inside `test_*.py` **[R-11]** | `_*.py` sibling | existing `_realm_goldens.py` and kin |
| Broad `except` | 6 in game code (L16); `corpus_run.py:1033` (L07a-06) | named exception | the site |
| Star imports | 28, all in `modules/mass_battle` **[R-31]** | explicit names | the importing file |
| `assert` as runtime contract | four in `proceeding.py` (L10-11) | explicit `raise` | the site |
| Write-path checks | the `Change` route applies the no-op check; the closure route does not **[R-41]** | recorded, not a recommendation: whether the closure route should check is a design matter for the write-path owner | `state/world.py` |

## 6. Logic defects and silently-passing checks (fix first)

| # | defect | consequence | fix | control | status |
|---|---|---|---|---|---|
| D0 | 11 of 13 `shipped_pin` tests fail; CI deselects all 13 **[R-42]** | no automatic observer of season output (S0) | none by a session: v15 reserves re-recording to closers | H2 stands in until then | reproduced; ruled-deferred; listed as carried reds in `HANDOFF_MB.md` |
| D1 | `modules/mass_battle/orderofbattle.py`: `import math` is inside the module docstring (line 9); `:396` calls `math.floor` **[R-1]** | `NameError` when a rank line is laid before any line with a centre unit. Reproduced by direct call with two cavalry posted left and right. `place_posts` is on the season path (3 calls in the realm run, no error at seed 0) **[R-49]**, so an army of that shape would crash a season; whether the season can form one is NEEDS-RUN: call `orderofbattle.build_unit` with an all-mounted `OrderOfBattle` | move the line out of the docstring. The file is in v15 R04.c4's write set (`:134`), so the one-line fix is handed to that track rather than staged beside it | A-1's call returns a dict; then H2 steps 1 and 3 | reproduced |
| D2 | `export_mb_contact.py --check` exits 1 **[R-2]**; it fails the local tier on every commit **[R-3]** and no CI step runs it | battle felling chances were measured against an older duel engine | plan-owned (T0, R09.mb) **[R-27]**; carried red in `HANDOFF_MB.md` | the exporter's `--check` exits 0 | reproduced; plan-owned |
| D3 | `ci_register_size_check.py` off-root: 31 `SKIP ... not present` lines (per the adversary), then `Checked 0 files`, exit 0 **[R-5]** | a blocking gate that cannot fail there; CI runs from root | resolve from the repo root; exit non-zero on zero files | the off-root command checks the same count as from root | reproduced |
| D4 | `valoria_local.py:196-197` skips a listed gate whose script is missing **[R-24]** | deleting a tool (WP4a) silently drops its gate | change `continue` to a recorded failure: a one-line fix at the site, not a new check | list a non-existent script; the run fails | reproduced by reading |
| D6 | `corpus_run.py:1033` `except Exception: r4 = False` (L07a-06) | any crash reads as "not deterministic" | catch the named exception | plant a `raise RuntimeError`; it surfaces | critic-confirmed; not re-run |
| D7 | `EventLog.append` never tests for a repeated id; `ActStore.append` refuses a differing act on a live id **[R-33]** | latent ambiguity in `causes[]`; no collision shown | mirror the act store's rule | H2: a new refusal means a real collision exists | read by me |
| D8 | `broken_dependency_checker.py` standing `[ERROR]` then "All dependencies verified" **[R-3]**; `_gate_jobs()` returns `[]` forever (L11a-02) | real errors are indistinguishable | delete the stub, its branches, the line | stdout differs only by that paragraph | reproduced |
| D9 | `systems/mass_battle/sim/workbench/server.py`, `trace.py`: `ModuleNotFoundError` as documented **[R-34]** | workbench cannot start; not game-load-bearing | run as a module, or delete | documented command starts | reproduced |
| D10 | silent-empty loaders in `vector_audit.py` (L12-04), `ci_co_file_checker` (L11a-05), `bdc` on unparseable input (L11a-11) | process-only | fix at site or drop | the gate's own run | critic-confirmed; not re-run |
| D11 | `valoria_local.py` omits `export_names.py --check`, blocking in CI **[R-35]** | local-green, CI-red on a names change | add the row | row appears in local output | reproduced |

Already fixed: `.claude/settings.json` no longer denies `ScheduleWakeup` **[R-36]**.

## 7. Items touching rulings: the five tests applied

Order: superseded; irrelevant; answered by a design document; answered by precedent; answered by architecture.

| item | answering test | answer |
|---|---|---|
| Six shipped-off settings (`crisis_arm` drawn, `arrival_report`, `road_hazard`, `scar_vindication`, `route_pricing`, `npc_decider_roles`) | 1 and 3: v15 section 1.2 pt 5 (`:38`) deletes a setting still off in S-R05's closing deletion group unless a slice admits its holder; v15 `:178` puts each flip with its mechanism; `fixtures.py:1704` records that ruling A-24 ships `drawn` once its obstacle is calibrated; the others carry hole-row justifications (for example H-468 "the source proposes `on`") **[R-30, R-54]** | not a question. One fact for the S-R05 closer: no v15 row names any of the six **[R-30]**, so the closing group must enumerate them |
| `BandExtension` (L04-03) | 1: v15 S-R05.03 (`:457`) lists it for deletion **[R-27]** | the plan decided |
| `skills/valoria-vector-audit` beyond its Key graph (L12-03, L12-07) | 5, with CLAUDE.md section 0.1 pt 5: a process-only artifact is deleted or its defect accepted with nothing written | accept as is; not counted as yield. Retiring a skill routed in CLAUDE.md section 9 edits Layer 0 and is outside a streamlining package |
| History prose versus disclosure (L02-02, L03-02, L11a-09, L12-09, L13-03/-12) | 3: CLAUDE.md section 1 sends dated narrative to commits; section 0.05 keeps tags | WP9 with the ruling-text rule; the workflow file is Jordan's by CODEOWNERS |
| Dead tools (L11b-02, L11a-03, L13-05, L12-02, L15a-09) | 3: CLAUDE.md section 3, 2026-12-14 | WP4a |
| `pathres.py` CLI half (L11b-10) | 3: `.claude/commands/currency.md:28` and CLAUDE.md `:353` tell agents to run it **[R-47]** | keep; the lane's "no document points to it" was wrong |
| `test_persubunit_stress.py` (L09c-07) | 3: `HANDOFF_MB.md` names it the hand-run instrument for open MB defects **[R-47]** | keep |
| W15 and kept self-controls (L14b-10, L15b-12) | 1 and 4: Jordan's `shipped_pin` exception; the KEPT list in section 0.1 pt 5 | keep |
| Mass-battle switches with a live off arm (L09a-05) | 4: blocking `ci_golden_modes_check.py`; hole row H-360 | keep |
| `SystemExit` at registry load (L03-10, L05a-04) | 3 and 4: H-115 | keep; converge spelling only |
| Restructure-ledger parsers (L11a-06, L12-06) | 3: CLAUDE.md section 8 | WP8 with a verdict differential |
| `export_mb_contact`/`export_names` wiring (D2, D11) | 1 and 4: T0 owns the workflow line; seven sibling checks are CI steps **[R-35]** | follows the plan |
| Godot STALE docs (L12-12) | 3: section 0.05 | keep; fix the README pointer |

**Survivors: none.** Nothing in this audit needs a ruling from Jordan. The first round's three questions were each already answered.

## 8. Coverage, limits and confidence

- **[GAP] Not read by any lane:** `canon/`, `proposals/`, `registers/` (except the one handoff row I opened), `research/`, `evidence/`, `godot/` bodies, `architecture/` beyond 04 and three holonic sections, `.designs/`, `.audit/`, `engine/season/cases/**`, authored rows of `verb_table.yaml` and `rosters.yaml`, `skills/*/references`.
- **[GAP] Barely read:** about 88 to 90 percent of test bodies; `units.py` bodies; most `world_q` and `person_q` function bodies (mapped by name); `sigma.py` 736 to 1436; `tests/sim` scripts.
- **[GAP] Plan and handoffs.** I checked v15 for the items the challenge raised and for each plan-owned claim above. I did not read v15 end to end, nor every lane handoff. Control P is therefore mandatory per item, not a formality.
- **[GAP] Nothing was repaired or run end to end.** Runs made in this audit: one pin suite (67 s), one profiled realm run, three headless runs, several exporter and gate invocations. No full suite.
- **[CONFIDENCE high]** D0 to D3, D8, D9, D11; sizes and counts tagged [R-n]; H2's reach list.
- **[CONFIDENCE medium]** WP4a's item list (each item survived the adversary's attack or was narrowed by it, but the review chain has already produced four wrong "dead" claims: `loops.py` as a deletion, `test_persubunit_stress`, the `_draw_stream` range, the `pathres` CLI); WP2; WP6; WP7.
- **[CONFIDENCE low]** every prose-trim figure; section 4.3 ranges; WP5's per-item cost; WP13 sizes; the 153 not-attacked rows. Relied on without reproduction: L06a-14/L16-04, L16-06, L14b-12, L07b-01, L13-12, L12-07.
- **Spot checks.** I opened 20 ledger rows against the tree. That tests whether the named file and symbol exist as described; it did not test stated line ranges, and one inherited range (L15a-03) was wrong.

## 9. Where I disagree with a lane, a critic, the meta-analysis or the adversary

1. **L09b-01, critic C4.** The import is present but inside the docstring; the trigger is `extent is None` **[R-1]**.
2. **META-5.** `rosters.py:152` `except TypeError: pass` falls through to `raise Unspecified`; not swallowed. L05b is right **[R-38]**.
3. **META-4.** `sigma.py:1037-1073` are five predicates comparing `referent_class` to constants from `data/verbs.py` **[R-39]**: a mild table-in-code, not a special case on a verb or entity.
4. **L15a-03 and critic C3** ("150 of 219 lines of `_draw_stream.py` are dead"): wrong; `RecordingRandom` is live and imported by `test_combat_duel_terms.py:29` **[R-48]**. About 70 lines are dead.
5. **L11b-10** (the `pathres` CLI has no document pointing to it) and **L09c-07** (`test_persubunit_stress` is unrun): both wrong **[R-47]**.
6. **L14b-10, L15b-12** (delete W15 and the self-controls): not adopted (section 7).
7. **Meta's "9 to 13k can go":** mixes plan-owned, blocked and net-new (section 3.1).
8. **The adversary's pilot suggestion `data/tensions.py`:** it is in R01.motion's write set (v15 `:127`) **[R-27]**, so it fails the adversary's own test. `queries/clock.py` is unowned but too small to measure a yield. I chose `harness/probes.py` and `harness/register.py` instead; `units.py`, the largest unlisted file, is covered by the directory entry `modules/mass_battle/` in the mb track's write set **[R-52]**.
9. **The adversary's quote counts (48, 16, 9):** my scan gives 41, 10, 6 **[R-45]**. The methods differ (mine requires "Jordan" within 60 characters before a quotation of 25 or more characters). The conclusion is the same: some rulings live only in code.

---

## Appendix A. Claims reproduced by me (52)

Commands run from `/home/user/ttrpg` at `63bd822`. Helper scripts (scratch, not in the repo): `/tmp/claude-0/s/030152068398/scratchpad/fable/metrics.py` (ast plus tokenize over non-test `.py`), `/tmp/claude-0/s/030152068398/scratchpad/fable/reach.py` (cProfile of a run, counting calls to named functions). R-7 and R-29 are corrected from the first round; R-40 to R-54 are new.

| # | claim | command (abridged) | result |
|---|---|---|---|
| R-1 | `math` never imported in `orderofbattle.py`; `:396` raises | ast scan for `Import` nodes; `sed -n 8,10p`; `python3 -c "from modules.mass_battle import orderofbattle as o; o.place_posts([{'troop_type':'light_cavalry','size':100}]*2,['left','right'],'line','A',10)"` | no `Import` node; line 9 is docstring text; `NameError: name 'math' is not defined` |
| R-2 | `mb_contact` calibration stale | `python tools/export_mb_contact.py --check; echo $?` | `REFUSED -- STALE CALIBRATION ... 32c4cee2531c is not the table's e3394cacb70c`; exit 1 |
| R-3 | local tier fails; `bdc` standing error | `python tools/valoria_local.py --staged \| tail -12` | `[ERROR] ci_job invocation join RETIRED ...`; `All dependencies verified.`; `[valoria check] FAILED: export_mb_contact.py --check` |
| R-4 | `results.json` differs from `report.py` output | `pytest "engine/season/tests/test_season_shape.py::test_w15_report_py_reproduces_every_committed_artifact_byte_for_byte" -q -x` | 1 failed in 5.6 s at `:1212`; tree clean after |
| R-5 | size gate passes over nothing off-root | `(cd /tmp && python /home/user/ttrpg/tools/ci_register_size_check.py; echo $?)` | `Checked 0 files.` `All register sizes within limits.` exit 0 (I tailed the output; the adversary reports 31 `SKIP` lines above it) |
| R-6 | `harness/loops.py` red | `python -m engine.season.harness.loops; echo $?` | `DRIFT: loops: STEM_READS ... != REQUIRES_STEMS ...`; exit 1 |
| R-7 (corrected) | `tools/registry.py` has no importer, but a shipping-gate test lists it | `grep -n "registry.py\|definitions_store\|build_engine_atlas" tests/valoria/test_engine_params_bridge.py`; `sed -n 262,273p` same file | no import of it anywhere; `:87` `tools/definitions_store.py`, `:90` `tools/registry.py`, `:105` `tools/build_engine_atlas.py` in `AUTHORED_PARSERS`; `:270-272` fails with "no longer parses it — GOOD, remove it from AUTHORED_PARSERS in this same commit". My first-round "one hit" was wrong: my grep excluded lines matching other `*registry*` names and so dropped this file |
| R-8 | `golden_element_parity.json` loaded by nothing | `grep -rnI golden_element_parity . \| grep -v .git/` | three comments in `modules/combat/combat_systems.py`; archived ledger rows; no loader |
| R-9 | no `sys.path` edit in game code | `grep -rn "sys\.path" --include=*.py engine/season modules \| grep -v /tests/` | 7 hits, all prose |
| R-10 | sizes and prose | `python3 metrics.py engine/season modules` | files 187; lines 109,586; code 55,734; comment-only 16,174; docstring 28,389; tagged 1,056; files over 1,000: 30; functions over 80: 93; over 200: 21; `world_q.py` 8,758 = 3,719 + 857 + 3,283; `fixtures.py` 2,308 = 577 + 1,617 + 76 |
| R-11 | tests import tests | ast scan | `engine/season/tests`: 156 of 295 files, 347 statements; top five owners 53, 27, 27, 19, 17; `tests/valoria`: 5 of 95 |
| R-12 | dated and attributed prose | `grep -rnE "2026-[0-9]{2}-[0-9]{2}"`; `grep -rn Jordan` over non-test game `.py` | 452; 1,079 |
| R-13 | `--help` prints narrative | `python -m engine.season.harness.headless --help \| head` | usage line then the module docstring |
| R-14 | tags parsed by a blocking gate | `sed -n 60,95p tools/ci_sim_fabrication_check.py` | `_CANONICAL_COMMENT_PATTERN` over `canonical\|GROUNDED\|JUSTIFIED\|DECLARED-DIVERGENCE\|CALIBRATED-DEBT\|FORK` |
| R-15 | tests read source text | `grep -rl inspect.getsource ...`; same for `ASSUMPTION` | 11 files; 72 files |
| R-16 | longest functions | ast | `build_realm` 949; `witness` 816; `matter` 687; `_opening_set` 578; `engagement` 460; `run_battle` 430; `_eff_march` 326; `resolve_engagements` 299 |
| R-17 | per-mille literal | `grep -n 1000 loop/effects_economy.py loop/effects_founding.py`; `grep -rn PER_MILLE` | literals at `:380`, `:133`, `:138`; `PER_MILLE = 1000` at `matter.py:100` |
| R-18 | exporter scaffolding | `ls tools/export_*.py \| wc -l`; `grep -nE "open\(" ... \| grep -v encoding` | 11, all with `--check`; bare `open` in `export_composition.py:272,279`, `export_descriptors.py:413,421`, `export_game_constants.py:187,198,274,282` |
| R-19 | `generated_layer` has no user | `grep -rn "_GENERATED_LAYER\|generated_layer\|_build_the_layer" --include=*.py . \| grep -v tests/valoria/conftest.py` | none |
| R-20 | `_no_spoilage` copies | `grep -rln "def _no_spoilage" engine/season/tests tests \| wc -l` | 9 |
| R-21 | root spellings | `grep -hoE "^(REPO_ROOT\|REPO\|ROOT\|_ROOT\|_REPO\|HERE)\s*=" tools/*.py \| sort \| uniq -c` | 14, 11, 9, 1, 1, 2 |
| R-22 | refusal counts | `grep -rn "raise SystemExit"` etc. per directory | `data` 138/317/1; `boot` 6/37/2; `queries` 2/41/41; `loop` 1/24/4; `state` 0/51/0; `decision` 0/14/20; `modules` 0/—/150 |
| R-23 | harness CLIs | `grep -l argparse`, `sys.argv`, `__main__` | 18; 14; 29 of 38 files |
| R-24 | local runner skips a missing gate | `sed -n 188,200p tools/valoria_local.py` | `if not os.path.exists(path): continue` |
| R-25 | ledger sums | script over LEDGER.md `lines_removable` | code: confirmed 6,902 to 7,202; corrected 2,518 to 3,213; not attacked 2,595 to 3,045. Game code: 2,021 to 2,136; 780 to 1,475; 1,049 to 1,199. Prose: 80; 1,500 to 2,250; 8,945 to 10,295 |
| R-26 | file sizes | `wc -l` | degree-sweep 1,305; `loops.py` 551; `obligee_report.py` 184; `definitions_store.py` 215; `stubwire.py` 78; `registry.py` 423; `build_engine_atlas.py` 593; `build_identifier_census.py` 554; `pathres.py` 639; `score_parts.py` 139; `test_persubunit_stress.py` 287; `reverse_pair_symmetry.py` 135; `_draw_stream.py` 218 |
| R-27 | what v15 owns | `sed -n` of v15 lines 38, 127, 134, 139, 144, 178, 322, 457, 511; grep for `mb_contact` | `:127` R01.motion write set includes `harness/loops.py`, `data/tensions.py`, `queries/world_q.py`, `seam/wrappers/sigma.py`, `data/rosters.py`; `:134` R04.c4 includes `orderofbattle.py`; `:139` R05.del lists `conftest.py`, degree-sweep, `stubwire.py`, `obligee_report.py`, `definitions_store.py`, `m1_acceptance.py`; `:144`, `:511` R08.in owns `decision/score_parts.py`; `:322` B11F2 "the loops as rows ... shipped on or deleted at the close"; `:457` S-R05.03 lists `stubwire.py` with the m1 stub row, `answers_first`, `BandExtension`, `obligee_report.py`, degree-sweep, `definitions_store.py` with `conftest._build_the_layer`; `:101`, `:125`, `:254-255` give `mb_contact.json` to T0 and R09.mb |
| R-28 | ruff totals | `ruff check --isolated --select F401,F841,F811 engine/season modules tools skills systems tests engine --statistics` | 354 / 35 / 25 = 414; 326 fixable |
| R-30 | six settings unnamed in v15 | `grep -c <name> workplans/valoria_workplan_v15.md` each | 0 for all six; each named in 2 to 7 non-test game files |
| R-31 | star imports | `grep -rnE "^\s*from .* import \*"` | `modules/mass_battle` 28; elsewhere in game code 0 |
| R-32 | bare `read_text()` | grep | 17 |
| R-33 | event log lacks duplicate-id refusal | `sed -n 69,125p engine/season/state/log.py`; `sed -n 55,75p .../acts.py` | `append` ends `self._ids.add(ev.id)` with no membership test; `ActStore.append` compares `prior` and refuses a differing act |
| R-34 | workbench import failure | `(cd systems/mass_battle/sim/workbench && python -c "import server")`; `python .../trace.py --help` | `ModuleNotFoundError: No module named 'systems'` twice |
| R-35 | local versus CI | `grep -c export_names tools/valoria_local.py .github/workflows/valoria-ci.yml`; `grep -n "export_.*--check"` in the workflow | 0 and 1; seven exporter checks in CI; none for `mb_contact` or `troops` |
| R-36 | `ScheduleWakeup` deny gone | `grep -n ScheduleWakeup .claude/settings.json` | no match |
| R-37 | `BandExtension` has no production subclass | `grep -rnE "class \w+\((\w+\.)?BandExtension\)"` | 10 subclasses, all in test trees |
| R-38 | `rosters.py:152` | `sed -n 140,160p` | `except TypeError: pass` then unconditional `raise Unspecified` |
| R-39 | `sigma.py` class predicates | `grep -n "referent_class" .../sigma.py` | five one-line predicates at `:1037-1073` |
| R-40 | determinism | `PYTHONPATH=. PYTHONHASHSEED={0,1,random} python -c "... HL.run(seasons=2, seed=20260819) ..."` | `9d1f72abcf894bea2170aa27563beb11` three times |
| R-41 | closure route skips the no-op check | `sed -n 1442,1457p engine/season/state/world.py` | docstring: "puts the no-op check on EVERY write, and the closure path does not apply it" |
| R-42 | pin estate | `python -m pytest engine/season/tests -m shipped_pin -q -n 4` | `11 failed, 2 passed in 67.21s`; failures in `test_sc02_typed_ids_and_loader`, `test_go07_canonical_digest` (2), `test_scene_sequence`, `test_claim_fade_as_read`, `test_cr81_realm_acquaintances`, `test_season_shape` (W15), `test_task_draw`, `test_scene_store`, `test_strife_credit`, `test_governance_build` |
| R-43 | m1 probe's reach | `PYTHONPATH=. python reach.py m1` (profiles `headless.run(seasons=1, seed=20260819)`) | `witness` 5, `matter` 1, `_opening_set` 7, `degree_from_net` 8; no call to `run_battle`, `build_realm`, `fight`, combat `engagement`, `place_posts`, `proceed` |
| R-44 | shallow clone | `ls .git/shallow; git rev-list --count HEAD` | present; 123 |
| R-45 | rulings quoted only in code | regex `Jordan[^"\n]{0,60}\*?"([^"\n]{25,})"` over non-test game `.py`; `grep -rlF` of each quote's first 40 characters | 41 distinct; 10 absent from `registers/`, `references/`, `canon/`; 6 absent from every yaml/json/jsonl/md in those plus `engine/`, `modules/`, `workplans/`, `architecture/`. Examples: `boot/realm.py:146`, `data/fixtures.py:1491`, `state/gate.py:2042`, `modules/mass_battle/config.py:472,484`, `hierarchy/units.py:1432` |
| R-46 | bridge test names tool paths | as R-7 | as R-7 |
| R-47 | two "dead" claims that are live | `grep -o "HAND-RUN[^\|]{0,260}" registers/handoffs/HANDOFF_MB.md`; `sed -n 28p .claude/commands/currency.md`; `grep -n pathres CLAUDE.md` | handoff: "HAND-RUN, in no gate: `PYTHONPATH=. python systems/mass_battle/sim/test_persubunit_stress.py`"; currency: "via `python tools/pathres.py`"; CLAUDE.md `:353`, `:496` |
| R-48 | `_draw_stream.py` live part | `grep -n "^def \|^class \|setattr(RecordingRandom\|^RecordingRandom" tests/valoria/_draw_stream.py`; grep importers | `class RecordingRandom` `:126`; patch at `:179`, `:190`; imported by `tests/valoria/test_combat_duel_terms.py:29`; five other top-level functions at `:76, :108, :196, :201, :215` |
| R-49 | H2's value and reach | `PYTHONPATH=. PYTHONHASHSEED=0 python reach.py realm 2` (profiles `test_choose_watch._play(0, 2)`) | hash `bdd3f78322d6184fb3c89bd56d50bb99`; calls: `build_realm` 1, `run_battle` 1, `resolve_field` 1, `resolve_engagements` 3, `orderofbattle.place_posts` 3, `orderofbattle._place` 2, combat `engagement` 6,024, `fight` 2,700, `proceed` 98, `witness` 10, `matter` 2, `_eff_march` 1, `_opening_set` 640, `degree_from_net` 16,302; 3 min 26 s under the profiler |
| R-50 | CLIs print `__doc__` | `grep -ln "__doc__" engine/season/harness/*.py \| wc -l`; `sed -n 165,168p .../obligee_report.py` | 16 files; `print(__doc__.split("USAGE:")[-1].strip())` |
| R-51 | game-code F401 split | `ruff check --isolated --select F401 engine/season modules --exclude tests --output-format concise`, counted | 99 hits; 44 in `__init__.py` files; 55 marked fixable |
| R-52 | pilot files not named in v15 | `grep -c` of `probes.py`, `register.py`, `decision_spread` in v15; `grep -o "modules/mass_battle/[a-z_/.]*"`; `grep -n "modules/combat"` | 0, 0, 0; `modules/mass_battle/` appears as a directory entry (B19.67 to .69, `:541`); `modules/combat/` as a directory in R04.c5 (`:375`, `:427`). NEEDS-RUN before the pilot: control P against the then-current plan |
| R-53 (replaces R-29) | patch sites on `world_q` | ast scan for `.setattr(<alias of world_q> ...)` or a string target containing `world_q` | 63 sites in 26 files (plain grep for the literal name gave 41 in 22) |
| R-54 | the six settings carry recorded sources | `sed -n 1700,1706p engine/season/data/fixtures.py`; grep of the `[JUSTIFIED` line above each setting | `crisis_arm`: "A-24 rules that `drawn` ships; it ships once `crisis_obstacle` is calibrated"; `arrival_report` H-525; `road_hazard` H-543; `scar_vindication` H-468 "the source proposes `on`"; `route_pricing` "the card ships route pricing off and rules no flip" |

Not reproduced by me and relied on from the adversary: the single-write-path closure reading (its D29); the m1 summary verdict (its D33); the 31 `SKIP` lines (its D5).

## Appendix B. What would falsify the main recommendations

| recommendation | it is wrong if |
|---|---|
| H2 observes an edit | a profile of H2 run 1 shows zero calls to the edited symbol (then the edit has no control), or H2's hash differs between two runs of the same tree |
| WP2 is safe | G finds a non-prose reader of a removed name; or H2's value moves after a game-code file is touched |
| WP4a has no game effect | G or P finds a caller or an owning write set; or `test_engine_params_bridge.py` or any `--check` changes verdict after the named co-edits |
| WP5's items are dead | H2's value differs between base and edit with the symbol shown reached |
| WP6 changes nothing tested | C shows a different count, or a green lane goes red |
| WP9 changes no code and loses no ruling | A shows unequal dumps; `ci_sim_fabrication_check.py` changes verdict; a `--help` output loses its usage; or a removed line held a quotation or ruling citation with no cited ledger copy |
| WP10 is move-only | per-function `ast.dump` differs; H2 differs; a patched stub made to raise does not raise; or a `not in ... getsource(...)` assertion still names a function the code left |
| Net-new game-code yield is 0.9k to 3.0k | a re-sum of the ledger, partitioned as in section 3.1, lands outside it; or P moves further items to the plan |
| D1's cause | ast shows an `Import` node for `math` |
| "No survivors" in section 7 | v15 `:38`, `:178`, `:457` or `fixtures.py:1704` do not read as quoted in R-27 and R-54 |
| S0 | `pytest engine/season/tests -m shipped_pin` passes at `63bd822` |

## Changes from v1 and disposition of the challenge

Counts: **ACCEPT 31, PARTLY ACCEPT 3, REJECT 0** (one sub-item inside a PARTLY is rejected: the `data/tensions.py` pilot suggestion).

| challenge item | disposition | what changed, or why not |
|---|---|---|
| Control H fails for WP1, WP5, WP10 to WP13 (probe reaches no battle or realm build; 11 of 13 pins red) | ACCEPT | Reproduced both facts (R-42, R-43). H is replaced by H2 (section 3.2): hash values compared, a realm run whose reach I profiled (R-49), the mass-battle check, and a per-symbol reach line |
| Section 3.1: confirmed net-new game-code yield is about 0.9k, not 2.0k | ACCEPT | Re-partitioned into plan-owned, blocked, withdrawn and net new. Game code: 0.9k to 1.0k confirmed, 3.0k ceiling. All areas: 3.9k to 8.3k |
| Section 3.1: the 11k ceiling does not follow from the stated rule | ACCEPT | The first-round ceiling was not derived as described. The new table shows each subtraction |
| L07b-05 sits on ruled duplication | ACCEPT | moved to "blocked" |
| WP9 (a): rulings exist only in code; shallow clone | PARTLY ACCEPT | Substance accepted and reproduced (R-44, R-45); my counts are 41/10/6 against the adversary's 48/16/9 (different scan). Ruling-text rule added to WP9, WP13 and section 4.2 |
| WP9 (b): pilot files are plan-owned | PARTLY ACCEPT | Pilot moved off `fixtures.py` and `gate.py`. The adversary's suggested `data/tensions.py` is rejected: it is in R01.motion's write set (v15 `:127`, R-27). Pilot is now `harness/probes.py` and `harness/register.py` (R-52) |
| WP9 (c): control A ignores docstrings that CLIs print | ACCEPT | `--help` before and after added to control A (R-50) |
| WP1 D1: use a mass-battle control | ACCEPT | D1 uses H2 steps 1 and 3; also noted that the file is in R04.c4's write set |
| WP1 D4: one-line fix, not a new check | ACCEPT | stated in D4 |
| WP1 D5: 11 of 13 pins red, not only W15 | ACCEPT | new row D0 and finding S0; moved into the verdict |
| R-5 omitted the 31 `SKIP` lines | ACCEPT | noted in D3 and R-5 |
| WP2: restrict to the auto-fixable set; exclude `__init__.py`; figure includes 44 live re-exports | ACCEPT | reproduced (R-51); WP2 rewritten; figure lowered |
| WP3: `loops.py` is not a scheduled deletion | ACCEPT | reproduced (R-27). WP3 is removed as a package; its items are listed as the plan's, with no yield |
| WP3: name the `m1_acceptance` stub-row edit and the `AUTHORED_PARSERS` edit | ACCEPT | both named in the plan-owned note in section 3.3 |
| WP4: R-7 is wrong; a shipping-gate test names `tools/registry.py` and `build_engine_atlas.py` | ACCEPT | reproduced; R-7 corrected with the cause of my error; co-edit named in WP4a |
| WP4: `_draw_stream.py:76-219` contains live code | ACCEPT | reproduced (R-48); only the five unused functions remain, about 70 lines |
| WP4: `score_parts.py` is plan-owned and feeds an export | ACCEPT | removed; listed as R08.in's |
| WP4: `test_persubunit_stress.py` is a hand-run instrument in an open handoff | ACCEPT | reproduced (R-47); withdrawn |
| WP4: the `pathres` CLI is named by a Layer-0 command | ACCEPT | reproduced (R-47); withdrawn |
| WP4: the `conftest` block is already plan-owned; registry row must be edited | ACCEPT | moved to plan-owned; row noted |
| WP5: remove plan items; control must reach mass battle | ACCEPT | `answers_first` and `BandExtension` removed; H2 with reach; P added per file |
| WP6: helper files fall outside lane placement | ACCEPT | noted in WP6 |
| WP10: 63 patch sites; negative source scans go silently blind | ACCEPT | reproduced (R-53); both added to WP10's control and Appendix B |
| WP11, WP12: control change | ACCEPT | H2 |
| WP13: `hole_register.yaml` is the second copy of rulings | ACCEPT | ruling-text rule applied; WP13 no longer counted |
| Q1 (six shipped-off settings) fails the five tests | PARTLY ACCEPT | The question is dropped: v15 `:38` and `:178` and ruling A-24 answer it (R-27, R-54). Kept as a fact for the S-R05 closer, not a question: no v15 row names any of the six (R-30) |
| Q2 (`BandExtension`) is decided by S-R05.03 | ACCEPT | dropped; its lines moved to plan-owned. I had searched the plan for other names and missed this one |
| Q3 (vector-audit) is not an escalation and double-counts | ACCEPT | dropped; decided under section 0.1 pt 5 as "accept, write nothing"; only the ruled-dead Key graph (about 210 lines) is counted, once |
| Omission: the pin estate | ACCEPT | S0, D0, verdict |
| Omission: closure route has a weaker gate | ACCEPT | one line in the verdict table and section 5 (R-41) |
| Omission: v15 ownership beyond WP10; `HANDOFF_MB.md` not consulted | ACCEPT | control P added to every package; handoff cited; coverage gap stated in section 8 |
| Overreach (four points) | ACCEPT | each is covered by a row above |
| Priority changes 1 to 5 | ACCEPT | order is now: H2 settled, WP1, WP2, WP4a, WP7, WP8, WP6, WP9 pilot, then behaviour-touching packages as their tracks close; the core properties are now stated with who verified each |
| Calibration (four points) | ACCEPT | WP4a confidence lowered to medium; "quick win" no longer equated with "safe"; the spot-check claim is qualified in section 8; R-29 replaced by R-53 |

**Biggest change to the recommendations:** the plan no longer starts with deletions. It starts by establishing a working before-and-after comparison (H2), because the stored pins cannot serve; roughly half of what the first round offered as removable game code belongs to the active plan and is not this audit's to take; and no question goes to Jordan.

**Still unresolved (NEEDS-RUN):** H2's unprofiled run time (`time` the step-1 command); whether a season can form an army with no centre unit, which decides D1's severity (call `orderofbattle.build_unit` with an all-mounted `OrderOfBattle`); the true prose-trim yield (the WP9 pilot on the two named files); control P for each WP5 item against the plan as it stands when the work starts.
