# Valoria coding audit, round 1 (Fable)

Tree: `/home/user/ttrpg` at `63bd822` (one commit past the critics' `feb575e`; the only change is the `ScheduleWakeup` deny fix). Read-only. Inputs: META.md, LEDGER.md (357 rows), critic verdicts C1-C6, lane reviews as needed, and the tree. Every figure marked **[R-n]** was reproduced by me (Appendix A gives the command and result). Anything marked **UNVERIFIED** rests on a lane alone.

## 1. Verdict

**The game code is structurally coherent and well centralized where it matters most (one write path, one dice ladder, one registry reader, deterministic draws, no import of subsystems by the engine), but it is not legible to a human reader and it carries a ring of unrun instruments and stale derived outputs around a sound core.** Streamlining by deletion is real but modest for the game code itself: about 2.0k lines confirmed, at most 4.8k, against 55.7k code lines in `engine/season/` and `modules/` (4 to 9 percent). The larger return is in three other places: removing dead tools and instruments outside the game code (about 5k to 8k lines), moving dated history out of code (the game code is 41 percent comment and docstring by line), and splitting a small number of very large files.

What is shown to hold, and how:

| property | evidence | who checked |
|---|---|---|
| Single write path and token discipline | `Token(` only in the driver; stale token raises; no mint in `loop/` | lanes L01a/L01b/L02/L16; not attacked by critics; not re-run by me (UNVERIFIED by me) |
| Engine names no subsystem; no `sys.path` edits in game code | grep over `engine/season` and `modules` non-test code finds only prose mentions **[R-9]** | me |
| `decision/` reaches no world, loop, seam or harness module | transitive import closure, 29 modules | critic C5 (L16-10) |
| Registries are read at runtime through one duplicate-key-refusing reader; exporter round trips are current for nine artifacts | `--check` runs | lanes L11b/L13; the tenth (`mb_contact`) is red **[R-2]** |
| Size and shape figures | 187 files, 109,586 lines, 30 files over 1,000 lines, 93 functions over 80 lines, 21 over 200 **[R-10]** | me; matches L16-07 exactly |
| No scripting drift in effects, option generation, combat | verb comparisons are roster membership | lanes; the one unreviewed region (META-4) read by me, see section 9 |

What does not hold: the local gate tier is red at HEAD **[R-3]**; one tracked derived artifact and one calibration table are stale **[R-2, R-4]**; one blocking gate passes over zero files when run from another directory **[R-5]**; one instrument fails when run **[R-6]**; 156 of 295 season test files import other test files as libraries **[R-11]**.

## 2. Systemic findings (root causes)

Each is stated as cause, symptoms (ledger ids), and the owner that should absorb it. "Pattern" means the same defect recurs because of one cause and should be swept at its owner; "one-off" means fix in place. No tree-wide guard is proposed for any of them.

**S1. History is written into code instead of commits. (Pattern.)**
In `engine/season` plus `modules` (non-test) I measure 55,734 code lines, 16,174 comment-only lines and 28,389 docstring lines **[R-10]**. Excluding the one generated data file (7,083 lines), prose is 48 percent of what a reader scrolls. 452 lines carry a literal date, 1,079 name Jordan, and about 4,800 carry a batch or work-item id **[R-12]**. The `--help` of `harness/headless.py` prints a plan narrative rather than usage **[R-13]**. Symptoms: L01a-01, L01b-12, L02-02, L03-01/-02, L05a-03, L05b-10, L06a-06, L06b-04, L07b-03, L09c-04, L11a-09, L12-09, L14b-06 (all but L02-02 and L03-02 UNVERIFIED as to trim size). Owner: the commit message and the ED ledgers, which CLAUDE.md section 1 already names. Constraint: 1,056 of those lines carry provenance tags (`[JUSTIFIED: ...]`, `[ASSUMPTION ...]`, `FORK:`) **[R-10]**; the blocking `tools/ci_sim_fabrication_check.py` parses the first family **[R-14]**, 72 test files mention `ASSUMPTION` and 11 use `inspect.getsource` **[R-15]**. Those lines stay.

**S2. Work accretes in place by batch, so files and functions grow without a split. (Pattern.)**
30 files over 1,000 lines; `world_q.py` 8,758; `test_season_shape.py` 10,433; `build_realm` 949 lines; `witness` 816; `matter` 687 **[R-10, R-16]**. Symptoms: L01a-01, L01b-01/-02, L03-01/-02, L04-01, L05b-04, L06a-01, L07b-01, L08-01, L09a-04/-06, L09b-02, L14b-03, L14c-07, L16-07. Owner: the existing seams the lanes name (section 4). These are moves, not reductions.

**S3. An owner exists but does not expose the accessor consumers need, so each consumer re-derives. (Pattern.)**
Symptoms: per-mille literal `1000` at three sites beside `matter.PER_MILLE` **[R-17]** (L01a-04); band-edge inverse twice (L04-06); mass-battle baseline literals at six sites (L09a-02); live-holder comprehension in 11 copies because `edges_of` is keyed by subject, not object (L01a-06, critic-corrected); exporter round-trip scaffolding in 11 exporters **[R-18]** (L11b-01); four parsers of the restructure ledger (L11a-06, L12-06; CLAUDE.md section 8 already names it); oracle copies of engine constants (L10-05/-06, L12-05). Owner: the existing single owner in each case. Where the owner is keyed the wrong way (L01a-06), the fix is a new index and carries behaviour risk; the critic was right that "low" was wrong.

**S4. Instruments and derived outputs have no caller, so they rot without signal. (Pattern, mostly outside the game.)**
`harness/loops.py` exits 1 on drift between its hand-copied stem list and the live one **[R-6]**; `tools/registry.py` (423 lines) has no importer **[R-7]**; `tests/valoria/golden_element_parity.json` (50 KB) is loaded by nothing while three code comments say it pins a field order **[R-8]**; the `generated_layer` fixture in `tests/valoria/conftest.py` has no user **[R-19]**; `mb_contact` calibration is stale **[R-2]**; `runs/results.json` is stale **[R-4]**. Symptoms: L04-05/-08, L07a-01/-02, L07b-02, L11a-03, L11b-02/-10, L12-02/-03, L13-01/-02/-05, L15a-01/-02/-03/-09/-10. Owner: deletion with a `FORK:` row (CLAUDE.md section 3 ruling of 2026-12-14) for the dead ones; the active plan for the stale ones (section 6). Under section 0.1 pt 5 none of the process-only instruments earns a guard; the one game-load-bearing case (`mb_contact`) already has its guard, which is simply not run in CI.

**S5. Test files serve as helper libraries. (Pattern.)**
156 of 295 `engine/season/tests/test_*.py` files import a sibling test file, in 347 import statements; `test_u7_remit` is imported 53 times **[R-11]**. `_no_spoilage` is defined in 9 files **[R-20]**. Symptoms: L14a-07 (+L14b-01, L14c-06), L14a-06, L14b-02, L14c-04/-05, L15b-03, L15b-11, L07b-01. Owner: the `_*.py` helper modules the directory already uses (`_realm_goldens.py`, `_scar_helpers`, `_gov_fixtures`). `tests/valoria` does not have this problem (5 of 95 files) **[R-11]**.

**S6. Each convention is spelled several ways because no file is its stated owner. (Pattern, low consequence.)**
Root-path constant in `tools/`: six spellings **[R-21]**. Load-time refusal: `SystemExit` 138 times in `data/`, typed `Unspecified/Forbidden` 317 times in the same directory **[R-22]**. Harness CLIs: 18 files use `argparse`, 14 read `sys.argv` by hand, across 29 entry points **[R-23]**. Detail and recommended single forms in section 5.

**S7. Gates that report success on empty or missing input. (One-offs; fix each at the gate.)**
`ci_register_size_check.py` prints "Checked 0 files. All register sizes within limits." and exits 0 from another directory **[R-5]**; `valoria_local.py` silently skips a gate whose script is missing (`continue` at :196-197) **[R-24]**; `broken_dependency_checker.py` prints a standing `[ERROR]` line and then "All dependencies verified" **[R-3]**. Symptoms: L11a-01/-02/-05/-11, L11b-09, L12-04, L07a-06.

**A limitation of the review itself, not of the code.** The critics' corrections cluster on one reviewer habit: declaring a symbol dead after searching only for `module.name(` call forms. Callers reached by string, by seam, by CLI `__main__`, or from `systems/*/sim/` were missed five times (META-3). Every deletion below therefore names a whole-word search over all file types as its control.

## 3. Streamlining plan

### 3.1 My bound on the headline figures

The meta-analysis gives 9.4k to 13.3k removable code lines. Re-summing the ledger's `lines_removable` column myself **[R-25]**:

| status of the supporting finding | code lines, all areas | of which `engine/season` + `modules` |
|---|---|---|
| critic CONFIRMED | 6.9k to 7.2k | 2.0k to 2.1k |
| critic PARTLY (corrected figure used) | 2.5k to 3.2k | 0.8k to 1.5k |
| not attacked (UNVERIFIED) | 2.6k to 3.0k | 1.0k to 1.2k |
| ledger total | 12.0k to 13.5k | 3.9k to 4.8k |

Of the confirmed 6.9k, I verified by `wc -l` the whole-file items, which sum to about 5.9k **[R-26]**. Four items inside the total are blocked or contested by a ruling and should not be counted until it is settled: L09a-05 (0 to 600; the blocking golden-modes check keeps the off arm), L04-03 (130; section 7), L14b-10 (0 to 300; section 7), L15b-12 (250).

**My range: 6.5k to 11k code, test and tool lines removable, of which 2.0k to 4.0k in the game code.** The lower figure is what is confirmed and unblocked; the upper applies no haircut to the unverified rows but removes the four blocked items. About 2.3k of either figure is already scheduled by the active plan **[R-27]**. Lines "moved, 0 removed" (about 7k) are not counted; relocation is not reduction.

The meta's comment figure (5.9k to 12.6k lines) cannot be verified as stated: only 80 of those lines sit on a confirmed finding and 1.5k to 2.25k on a corrected one; the remaining 9k to 10k are lane estimates **[R-25]**. What I can bound is the stock: 44.6k prose lines in the game code, 1,056 of them tagged and untouchable **[R-10]**. A trim of 6k to 12k lines is therefore 13 to 27 percent of the stock, which is plausible but is a judgment about what to keep, not a measurement. **My statement: unknown until a pilot on two files measures it; treat 6k as the planning figure and anything above it as unproven.**

### 3.2 Controls used below (named, not run)

- **H (hash differential).** On the base commit and on the edited tree, with `PYTHONHASHSEED=0`: `python tools/m1_acceptance.py --summary` (its engine rows report a seeded one-season `World.content_hash()`), then `python -m pytest engine/season/tests -m shipped_pin -q -n auto`. The edit passes if the hash is identical and the set of `shipped_pin` failures is identical to the base's. Note that `shipped_pin` tests are deselected in CI by a ruled exception (pytest.ini:41), so CI will not catch a hash move; this differential is the only observer.
- **A (AST differential, run once, not kept).** For a comment-only or docstring-only edit: parse the file before and after, drop docstring nodes, compare `ast.dump`. Equal dumps prove no code changed. For a move-only split: compare each moved function's `ast.dump` before and after.
- **G (whole-word search).** `grep -rnw <name> . --include='*.py' --include='*.yaml' --include='*.yml' --include='*.json' --include='*.md' --include='*.ini'` including `systems/*/sim/`, `.github/`, `references/ci_checks_registry.yaml`, `engine/season/hole_register.yaml`. A deletion passes only if every remaining hit is the definition or prose.
- **L (lane run).** `python tools/tests_for_diff.py`, then the lane it names, once, at the close.
- **X (exporter round trip).** Each `tools/export_*.py --check` exit code before and after, plus `git diff --stat engine/engine_params/` empty after a rebuild.
- **C (collection count).** `python -m pytest engine/season/tests --collect-only -q | tail -1` before and after; equal counts.

### 3.3 Work packages, ordered by benefit times safety

"Quick win" means the edit cannot move a seeded hash if control A or G holds.

| WP | scope and action | lines removable | behaviour risk | control before any edit | order | class |
|---|---|---|---|---|---|---|
| **1** | **Fix-first defects** (section 6, items D1, D3-D8). One-line to ten-line fixes at the defect. | about 0 net | low: each changes only a failing or silent path | per item in section 6 | first | safe-mechanical, except D2 |
| **2** | **Unused imports and locals.** `ruff check --isolated --select F401,F841,F811` reports 414 across code roots, 326 auto-fixable **[R-28]** (L14a-11, L14b-07, L14c-10, L15a-08, L15b-13, L07b-08, L01b-16, L10-12, L11a-14). | 300 to 400 | low, not none: an "unused" import can be a re-export (`loop/effects.py` re-exports `EFFECTS`, which `resolve` imports, L01a-08) or an import-time registration | G on each removed name that is not underscore-private; A is not applicable; L; `python -c "import engine.season"` and the subprocess import test `test_importing_every_engine_module_pulls_in_no_subsystem` | after WP1; before any split | safe-mechanical. Quick win for tests and tools; game-code files need H |
| **3** | **Plan-scheduled deletions.** `engine/reference/degree-sweep/` (1,305), `harness/loops.py` (551), `harness/obligee_report.py` (184), `tools/definitions_store.py` (215), `engine/substrate/stubwire.py` (78) **[R-26]**. v15 rows `R05.del`, `S-R05.03`, `R01.motion` name them **[R-27]**. | 2,333 | none for the game; degree-sweep is cited as evidence by `hole_register` rows (critic C2), so those cites must be re-pointed to a `FORK:` ref | G; the `FORK:` row; registry rows in `ci_checks_registry.yaml` | whenever the plan row runs; not new work | safe-mechanical. Quick win |
| **4** | **Dead tools and instruments not yet in the plan.** `tools/registry.py` (423) **[R-7]**; `tools/build_engine_atlas.py` (593) and `build_identifier_census.py` (554); the CLI-only half of `tools/pathres.py` (up to 330); `skills/valoria-vector-audit` Key plumbing and `ripple_audit.py` (632 file; lane says 1,176 with workbench parts, plus 210); `vocab_store` and its generated set (174 lines, 93 KB); `tests/sim/reverse_pair_symmetry.py` (135); `tests/valoria/_draw_stream.py:76-219` (about 150); `conftest.py` `generated_layer` block (about 130) **[R-19]**; `golden_element_parity.json` (50 KB) with its three stale comments **[R-8]**; `tests/sim/v32-combat-balance` superseded scripts (208 KB, critic-corrected: check the exemption roster first); `decision/score_parts.py` (139; readers are two tests and an exporter row); `systems/mass_battle/sim/test_persubunit_stress.py` (287, UNVERIFIED). | 3.0k to 4.6k lines, about 350 KB | none for the game. `pathres.py` is the ruled owner of ledger resolution: delete only the CLI half and keep `resolve`, `load_alias_map`, `fork_pointer` | G per file; X for `score_parts` (its exporter row); L; a `FORK:` row per deleted tool | independent; after WP1 | safe-mechanical. CLAUDE.md section 3 (2026-12-14) already rules that a tool whose subject died is deleted. One sub-item needs Jordan: Q3 |
| **5** | **Small dead code and second copies inside the game code.** Per-mille literal to `PER_MILLE` (L01a-04) **[R-17]**; band-edge inverse (L04-06, 2 true copies only); baseline literals (L09a-02); unused path anchors in `data/files.py` (L05a-07); `answers_first` family in `world_q` (L06a-02, named in `S-R05.03`); `entrenchment`, `Offer`, `holdings` (L06b-06/-07; `entrenchment` is named in holonic section rows, so the Layer-1 text must be read first); unread `EngineConfig` fields (L09a-01, needs coordinated edits to `ci_golden_modes_check.py:74-80` and two tests per critic C4); the equipment registry framework (L09a-03, 130); write-only terrain state and inert parameters (L09b-05/-09/-10); `ladder_error` (L04-13); `_Window` fields (L02-13); sigma contest aliases (L04-04, 25 not 45: goldens pin two). | 0.5k to 1.1k | low to medium. These sit on the season path; a "dead" branch that is in fact reached changes outcomes | G per symbol, then H. For L09a-01 also `python tools/ci_golden_modes_check.py` | after WP2 | needs-differential-run |
| **6** | **Test helpers out of test files.** Move the shared builders in `test_u7_remit`, `test_in10_record_operands`, `test_g3_not_yours`, `test_sc_proceeding_module`, `test_sc01_obstacle_ceiling` (143 of the 347 import statements) **[R-11]** into `_*.py` siblings; one `_no_spoilage` **[R-20]**; one `field_path` helper in `tests/valoria` (L15b-03); one `plant_band` (L14c-05, which also plants `works_outlay`: keep that). | 150 to 250 removed, about 1,000 moved | none for the game; medium for the suite: lane placement is by file name (`season_test_suites.yaml`, root `conftest.py` regex), some tests scan source, and pytest fixture discovery differs between a test module and a helper | C; L on every lane touched; G on each moved name | after WP2; before WP10's test splits | safe-mechanical if C holds |
| **7** | **One exporter round trip.** The read-compare-report-write block exists in each of 11 exporters; three read without `encoding=` **[R-18]**. Move it to `tools/ci_common.py`, the existing owner of shared primitives. | about 140 | low | X, with exit codes recorded per exporter before the edit (one is already 1) | after WP1 D2 is understood, so a pre-existing red is not blamed on the refactor | safe-mechanical |
| **8** | **Tools bootstrap.** One root constant from `ci_common` instead of six spellings **[R-21]**; drop per-file `sys.path.insert` where `ci_common` is importable anyway (L11a-07); route the two extra restructure-ledger parsers in `skills/valoria-vector-audit` to `pathres` (L12-06). Leave `broken_dependency_checker`'s own parser alone unless a verdict differential is run: CLAUDE.md section 8 warns the two are not interchangeable. | 40 to 90 | low for the first two; medium for any parser merge in a blocking gate | run each touched gate before and after and diff stdout | after WP4 (fewer files to touch) | safe-mechanical, parser merge needs-differential-run |
| **9** | **History prose out of code.** Rule of thumb for the editor: keep what the code does, its contract, and tagged provenance; remove dated narrative, re-pin logs, "was X until batch Y", and plan-position commentary. Pilot on `data/fixtures.py` (1,617 comment lines to 577 code) and `state/gate.py` (1,413 prose to 668 code) **[R-10]** to measure the real yield before committing to the rest. | 6k planning figure; unproven above that (section 3.1) | none for outcomes if A holds; but not "none" overall: tagged lines, `inspect.getsource` tests, `[ASSUMPTION` greps, and `04:NNN` and `file:line` citations into these files (L16-05 found the existing ones already stale) | A on every file; `python tools/ci_sim_fabrication_check.py`; `grep -c '\[JUSTIFIED\|\[ASSUMPTION' <file>` equal before and after; L | after WP5 (do not polish code about to be deleted); before WP10 (smaller files split more easily) | safe-mechanical under control A. Quick win by construction |
| **10** | **Split the largest files (move-only).** Maps in section 4. | 0 (about 7k moved) | none for outcomes if moves are pure; medium for tests: 41 `monkeypatch.setattr(world_q, ...)` sites in 22 files **[R-29]**, 87 cross-module private imports (L16-06, UNVERIFIED), string-resolved seams | A per moved function; H; L; G for each module path string | last among mechanical packages; collides with v15's per-slice file ownership (v15 section 1.4), so each split waits for the slice that owns the file to close | needs-differential-run |
| **11** | **Ownership seams.** `World` flag toggling by loop steps into a context manager on `World` (L02-04, hand-toggled with no `try/finally`); six helpers shared sideways between effect files into `effects_shared` (L01a-02, critic: move-six, zero net); wrappers importing `sigma` privates (L04-02); `data/verbs.py` deriving openers by walking effect source with `ast` (L05b-03, 50 lines, and it constrains how effects may be written, L01a-03). | 60 to 110 | low to medium; L05b-03 is medium because the derived roster feeds option generation | H; L; for L05b-03 dump the derived opener roster before and after and diff | after WP5 | needs-differential-run |
| **12** | **Decompose the longest functions.** `witness`, `matter`, `build_realm`, `_opening_set`, `_eff_march`, `engagement`, `run_battle`, `resolve_engagements`, `WorldReader.read`. Extract phases in their existing order; do not merge or reorder. | near 0; lane figures of 100 to 350 per function are UNVERIFIED and I do not rely on them | high: float summation order, draw-ordinal order, and one fold whose correctness depends on a later rebind of a closed-over name (L01b-03, confirmed) | H across at least three seeds and two seasons; L | last; one function per commit | needs-differential-run |
| **13** | **Data artifacts.** Contact table held in four forms with a literal copy inside `sim_params.json` (L13-04, 535 KB); `*_note` prose in `verb_table.yaml` (about 225 KB under keys nothing reads per critic C5; the lane's 290 KB was not reproduced); `hole_register.yaml` prose (up to 600 KB, UNVERIFIED); unread `references/` files (L13-10, L13-13). | 1.3 to 1.9 MB claimed; I verified none of the sizes | medium for `verb_table.yaml` (runtime-read; some `*_note` keys are read by the loader) and the contact table (feeds battle outcomes); none for unread reference files | X; H; for `verb_table.yaml` a loader-level check that the parsed table is equal before and after | after the plan's T0 re-record of the contact table | needs-differential-run; contact-table shape is plan-owned (T0, R09.mb) |
| **14** | **Shipped-off arms.** Most are plan-owned (v15 rows cited by critic C1). Six have no plan row **[R-30]**. | 0 to about 400 (L01b-08, UNVERIFIED) | high either way: turning one on changes the game; deleting one removes a control arm | H | blocked on Q1 | needs-Jordan-ruling |

Quick wins that cannot move a seeded hash: WP3, WP4, WP6, WP7, WP8 (first two parts), WP9, and the test and tool share of WP2. Packages that touch behaviour: WP1 (D1, D2), WP5, WP10 to WP14.

## 4. Legibility plan

### 4.1 What a cold reader meets now

A person opening `engine/season/queries/world_q.py` meets 8,758 lines of which 3,719 are code **[R-10]**. Opening `data/fixtures.py` to find a setting meets 2.8 comment lines per code line. Opening `harness/headless.py --help` meets a plan narrative **[R-13]**. The code under the prose is, by the lanes' sampled reads and my own, orderly: short expressions, named constants, consistent refusal messages. The prose is what hides it.

### 4.2 Where history should live

| kind of text | keep in code? | home |
|---|---|---|
| what the function does, inputs, outputs, refusals | yes, short | docstring |
| a non-obvious invariant the next editor could break (ordering, float-sum order, draw order) | yes, one or two lines at the site | comment |
| provenance tags parsed by a gate or tests (`[JUSTIFIED: ...]`, `[ASSUMPTION; ...; revert: ...]`, `FORK:`) | yes, verbatim | comment |
| why a value changed, which batch changed it, what it read before, re-pin sequences, who ruled | no | the commit that made the change (already there) and the ED ledger row |
| plan positions and work-item ids as explanation | no | the plan while open; nothing after (CLAUDE.md section 2) |
| line-number citations into other files (`04:NNN`) | no; cite the row or section name | L16-05: 141 such cites, many already landing on the wrong row |

This is a recommendation about the code, consistent with CLAUDE.md sections 0.05 and 1; it is not a new rule and needs no checker.

### 4.3 Split maps (move-only; from the lanes, with my reading)

| file | lines | split along | constraint |
|---|---|---|---|
| `queries/world_q.py` | 8,758 | (a) strife readers, lines 7904 to 8758 (855 lines, 66 defs), whose reader is the harness study plus one stamp, to their own module (L06a-14, L16-04); (b) occasion and attention terms (6636 to 7417); (c) `WorldReader` (7555 to 7850); the remainder by the section heads already in the file | 41 monkeypatch sites name `world_q` **[R-29]**; keep re-exports from `world_q` for one step, then remove them, or the patch sites silently stop patching the function under test |
| `seam/wrappers/sigma.py` | 2,725 | L04-01 gives a map (term functions; provider protocol; proceeding input); about 2,000 lines move | `edge.py`/`pool.py` leaves already exist to break cycles (L04-02); the `_*_term` bodies 736 to 1436 were not read by any lane |
| `harness/probes.py` | 2,925 | fixture library (first about 360 lines, 9 helpers) versus the probe corpus (L07b-01) | about 155 test files use `P.tiny_world` kin (L07b-01, UNVERIFIED); the library half needs a stable import path |
| `state/gate.py` | 2,276 | the mint and window (what the file name says) versus the 30 `may_*` authority rules, lines 340 to 1440 (L02-03) | the Layer-1 row names `gate`; the split must keep the row true or the row's owner edits it in a separate, deliberate step |
| `data/rosters.py` | 3,403 | generic `roster()` reader versus the specific table loaders (L05b-04) | import-time side effects; 4 lazy caches |
| `tests/test_season_shape.py` | 10,433 | by the suite names already in `season_test_suites.yaml` (L14b-03) | the YAML places tests by file; edit it in the same commit and hold control C |
| `tests/test_governance_build.py`, `test_told_by_channel.py` | 3,126; 2,278 | by topic (L14a-10, L14c-07) | same as above |
| `modules/mass_battle/hierarchy/units.py` | 2,853 | `Unit` class (355 to 2192) versus order and trigger records (L09a-04) | 28 star imports in `modules/mass_battle` hide name ownership **[R-31]**; replace stars with explicit names first (ruff can then see undefined names) |

I did not verify the internal line ranges in this table except the file sizes; treat ranges as the lanes' (UNVERIFIED).

### 4.4 Naming

- One spelling for "shared across the package": 87 underscore-prefixed names are imported across modules (L16-06, UNVERIFIED). Where a name is imported by another module it is not private; rename at the split, not before.
- Tenure kinds as named constants everywhere or nowhere (`t.kind == "hold"` 39 times in `world_q`, L06a-11).
- Test file names by subject, not work-item id (345 of 1,243 test names carry a plan prefix, L14b-12, UNVERIFIED). Rename only when a file is split anyway.
- `run_battle(unit_a, unit_b)` takes armies (L09a-13).

### 4.5 "Where do I look" as the repository should read cold

| question | place |
|---|---|
| What happens in a season, in order | `engine/season/loop/driver.py`, then one file per step |
| What may write what | `engine/season/state/world.py` (`write`) and `write_matrix.yaml`; authority rules in the module split out of `gate.py` |
| What an NPC can choose and why | `engine/season/decision/options.py`, `choose.py` |
| What a verb does | `engine/season/verb_table.yaml` (typed cells), `loop/effects_<domain>.py` |
| A setting's value | `engine/season/data/fixtures.py` as a table a reader can scan, with tags |
| How a roll resolves | `engine/dice_engine/dice_engine.py::degree_from_net`; `seam/wrappers/` for the adapters |
| A fight, a battle, a proceeding | `modules/combat/wrapper.py`, `modules/mass_battle/battle_loop.py`, `modules/social_contest/proceeding.py` |
| How a number reaches the port | `tools/export_*.py` to `engine/engine_params/*.json` |
| Why something is the way it is | `git log -S<name>`, the ED ledgers under `registers/` |
| Whether it runs | `python tools/m1_acceptance.py --summary` |

Models already in the tree that the rest should read like (lanes, held up): `armyrecord.py`, `data/tensions.py`, `queries/faction_q.py`, `queries/clock.py`, `loop/effects_army.py`.

## 5. Best-practice consistency: one form per dialect

| dialect | forms found | recommended single form | existing owner |
|---|---|---|---|
| Load-time refusal in `engine/season/data` | `SystemExit` (138), typed `Unspecified`/`Forbidden` (317), one `ValueError` **[R-22]**; `verbs.py` states one rule and breaks it at import (L05b-06, corrected) | typed refusal naming the hole and the accepted members inside functions; `SystemExit` only at import-time registry load, where hole row H-115 documents it and tests assert it (critics C1, C2). The defect is the mix inside one file, not `SystemExit` itself | `state/gaps.py` types; `data/rosters.py::roster` for membership |
| Refusal in `queries/` | `ValueError` 41, typed 41 **[R-22]** | typed, as above | same |
| Refusal in `modules/` | `ValueError` 150, no `SystemExit` **[R-22]** | keep: modules are typed-in, typed-out and hold no engine types; uniform already (L10 held up) | none needed |
| Harness and tool CLIs | `argparse` in 18 harness files, hand-parsed `sys.argv` in 14; five conventions for seeds and seasons (L07a-05); exporters differ on whether no flag writes, checks or prints (L11b-14) | `argparse` with `--seed`, `--seasons`, `--n`; exporters: no flag prints help, `--build` writes, `--check` compares | `harness/headless.py` already has the argparse shape; `export_engine_params.py` for exporters |
| Text encoding | `open(...)` without `encoding=` in three exporters **[R-18]**; four `subprocess` `text=True` sites (L11a); 17 bare `read_text()` in game code **[R-32]** | `encoding='utf-8'` always | `data/rosters.py::load_yaml` for registries; `ci_common` for tools |
| Exporter scaffolding | 11 exporters, round trip written per file **[R-18]** | one helper | `tools/ci_common.py` |
| Repo root in tools | `REPO` 14, `ROOT` 11, `REPO_ROOT` 9, `HERE` 2, `_REPO` 1, `_ROOT` 1 **[R-21]** | `ci_common`'s root | `tools/ci_common.py` |
| Test helper placement | helpers inside `test_*.py`, imported by 156 files **[R-11]** | `_*.py` sibling module | existing `_realm_goldens.py`, `_scar_helpers`, `_gov_fixtures` |
| Broad `except` | 6 in game code (4 in harness) per L16; `corpus_run.py:1033` turns any crash into "not deterministic" (L07a-06, confirmed) | catch the named exception; let instrument defects propagate | the site |
| Star imports | 28 in `modules/mass_battle`, 0 elsewhere in game code **[R-31]** | explicit names | the importing file |
| `assert` as a runtime contract | four in `proceeding.py` hold the draw-count contract and vanish under `python -O` (L10-11, confirmed) | explicit `raise` | the site |
| Annotation style | string annotations naming types never imported (ruff F821: 264 in L01a's files alone, UNVERIFIED) | import under `TYPE_CHECKING` | the file |
| Module-level lazy caches | 14 `global` statements, 12 lazy caches (L16) | acceptable as is; note only that `boot/realm.py`'s `CORPUS_DEFECTS` list grows across calls (L03-14, UNVERIFIED) | none |

## 6. Logic defects and silently-passing checks (fix first)

Ranked by consequence to the game or to a decision.

| # | defect | consequence | fix | control | status |
|---|---|---|---|---|---|
| D1 | `modules/mass_battle/orderofbattle.py`: the line `import math` sits inside the module docstring (line 9), so the module never imports `math`; `:396` calls `math.floor` **[R-1]** | `NameError` whenever a rank line is laid before any line with a centre unit. Reproduced with two cavalry units posted left and right. The season's `_place` path did not reach it in my one attempt (it failed earlier on my minimal specs), so I claim only the direct-call failure | move the line out of the docstring | the reproducing command in A-1 must return a dict; then H, since a newly reachable branch could alter placement | reproduced by me and by critic C4 |
| D2 | `python tools/export_mb_contact.py --check` exits 1: the duel engine's fingerprint is not the table's **[R-2]** | mass-battle felling chances were measured against an older duel engine. This also makes the local gate tier fail on every commit **[R-3]**, while no CI step runs the check, so the local message "CI still enforces on the PR" is untrue for this gate | re-measure per the tool's own instructions. Not a session-level fix: v15 assigns `mb_contact.json` and its re-record to track T0 and the R09.mb closer **[R-27]**, and the re-measure moves field outcomes and pins | the exporter's `--check` exits 0; H shows which hashes moved and the closer records them | reproduced; plan-owned |
| D3 | `tools/ci_register_size_check.py` checks zero files and reports clean when the working directory is not the repo root **[R-5]** | a blocking gate that cannot fail under that condition. CI runs from root, so today's verdicts are real | resolve paths from the repo root (the owner is `ci_common`); fail on zero files checked | A-5's command must exit non-zero or check the same file count as from root | reproduced |
| D4 | `tools/valoria_local.py:196-197` skips a gate whose script does not exist and still prints the pass line **[R-24]** | renaming or deleting a gate turns the local tier into a silent no-op for it (L11b-09). Relevant to WP3 and WP4, which delete tools | fail on a listed script that is missing | temporarily list a non-existent script name; the run must fail | reproduced by reading |
| D5 | `engine/season/runs/results.json` does not match what `report.py` produces; `test_w15_...byte_for_byte` fails in 6 s **[R-4]** | `harness/delta.py` compares against a stale base. Known and deferred: the test carries `shipped_pin`, deselected in CI by Jordan's exception of 2026-11-26, and v15 reserves re-recording to slice closers | none now; the closer re-records | A-4's command passes after the re-record | reproduced; ruled-deferred. Resolves META-1 in L13's favour |
| D6 | `harness/corpus_run.py:1033` `except Exception: r4 = False` (L07a-06) | any crash in the replay is reported as non-determinism, a wrong diagnosis in an instrument whose reading informs decisions | catch nothing there, or re-raise instrument defects | plant a `raise RuntimeError` in the replayed call; the run must surface it | critic-confirmed; not re-run by me |
| D7 | `EventLog.append` has no refusal for a repeated event id, while `ActStore.append` refuses a differing act on a live id **[R-33]** (L02-07, corrected) | two events on one id would make `causes[]` ambiguous. No such collision is shown to occur; latent | mirror the act store's rule (idempotent on equal, refuse on differing) | H: if any hash or refusal appears, a real collision exists and is itself a finding | read by me; asymmetry confirmed, occurrence not shown |
| D8 | `broken_dependency_checker.py` prints a standing `[ERROR]` paragraph about a retired parser, then "All dependencies verified" **[R-3]**; `_gate_jobs()` returns `[]` permanently and its two callers still branch on it (L11a-02) | a reader cannot tell a real error from the standing one | delete the stub, its two branches and the standing line | gate stdout before and after differs only by that paragraph; exit code equal | reproduced |
| D9 | `systems/mass_battle/sim/workbench/server.py` and `trace.py` raise `ModuleNotFoundError: No module named 'systems'` when run as their docstrings say **[R-34]** | the workbench cannot start as documented; not game-load-bearing | run as a module from the root, or delete if no one uses it | the documented command starts | reproduced |
| D10 | Other silent-empty returns: five loaders in `vector_audit.py` (L12-04), `ci_co_file_checker` rule over nothing (L11a-05), `bdc` returning clean on an unparseable input (L11a-11) | process-only; under section 0.1 pt 5 these are "fix here or drop", and most disappear with WP4 | fix at the site or delete with the tool | none beyond the gate's own run | critic-confirmed; not re-run by me |
| D11 | `tools/valoria_local.py` omits `export_names.py --check`, which CI runs as blocking (`valoria-ci.yml:160`) **[R-35]** | local-green can be CI-red on a names change | add the row | the row appears in the local run's output | reproduced |

Not a defect, corrected here: the `.claude/settings.json` deny on `ScheduleWakeup` (L12-01) is fixed at HEAD **[R-36]**.

## 7. Items touching rulings: the five tests applied

Tests in order: superseded; irrelevant; answered by a design document; answered by precedent; answered by architecture. Only survivors are questions.

| item | test that answers it | answer |
|---|---|---|
| History prose in code versus the disclosure convention (L02-02, L03-02, L11a-09, L12-09, L13-03/-12) | 3: CLAUDE.md section 1 sends dated narrative to commits and `_history` files; section 0.05 keeps tags | do WP9; tags stay. The workflow file's comments are in Jordan's CODEOWNERS file and are left to him |
| Dead tools (L11a-03, L11b-02/-10, L13-05, L12-02/-03, L15a-09) | 3: section 3, ruled 2026-12-14, "deleted, with its FORK row" | do WP4 |
| Plan-named deletions (L07a-01/-02, L04-05, `definitions_store`) | 1: the plan already decided | WP3; nothing to ask |
| W15 test as "process apparatus" (L14b-10) and kept self-controls (L15b-12) | 1 and 4: W15 carries Jordan's own `shipped_pin` exception and v15 makes `results.json` a closer-recorded pin; the test-lane ratchet and import-closure test are on the KEPT list in section 0.1 pt 5 | keep both. I disagree with the lanes' deletion proposals |
| Mass-battle switches that all ship True with a live off arm (L09a-05) | 4: the blocking `ci_golden_modes_check.py` (KEPT list) and hole row H-360 keep `off` as a control | keep; not "inert" in the ruling's sense while a blocking check reads the arm |
| `SystemExit` at registry load (L03-10, L05a-04) | 3 and 4: hole row H-115 and tests assert it | keep; converge the spelling only (section 5) |
| 04 amended rows (L09a-12, L10-11) | 3: the amended clause is the row | findings narrowed by critic C4; nothing to ask |
| Restructure-ledger parsers (L11a-06, L12-06) | 3: section 8 names it a known violation and warns against a naive port | WP8, with a verdict differential for the blocking gate |
| `export_mb_contact --check` and `export_names --check` wiring (D2, D11) | 1 and 4: v15 T0 owns the workflow line and the re-record; seven sibling exporter checks are already CI steps **[R-35]** | follows the plan; nothing to ask |
| Godot STALE-bannered docs (L12-12) | 3: section 0.05 does not license deleting design docs; section 6 says implement from none | keep the docs; fix the README line that points at a deleted file |
| `verb_table.yaml` note prose (L13-03) | 4: `verbs.py:969-979` declares `*_note` an ignored-annotation class (critic C5) | deliberate; trimming is optional and low priority (WP13) |

**Survivors (questions for Jordan, framed by consequence):**

- **Q1. Six shipped-off mechanisms with no plan row: `crisis_arm` (drawn), `arrival_report`, `road_hazard`, `scar_vindication`, `route_pricing`, `npc_decider_roles`.** Each exists in game code and none is named in v15 **[R-30]**. Your 2026-12-14 ruling says a setting with a justification is on and one without is deleted. Turning any of them on changes what happens in a season (crises drawn rather than fixed, hazards on roads, priced routes, who decides for NPCs); deleting them removes about 400 lines and the option. Which of the six are on, and which are deleted?
- **Q2. `BandExtension` in the dice engine (about 130 lines, L04-03).** It is the ruled injection seam (ED-SC-0032) by which a subsystem may veto the top band, and no production code subclasses it since the contest kernel was retired; a test-local double keeps it exercised **[R-37]**. Keeping it preserves a ruled extension point with no user; deleting it applies the "nothing ships inert" ruling and means a future subsystem that needs the veto must reopen the ladder. Keep or delete?
- **Q3. `skills/valoria-vector-audit`.** Its Key-based graph is dead by ED-IN-0232 and goes in WP4 regardless. What remains reads a corpus that the lane reports is 96 percent unratified proposals plus stale godot docs (L12-07, UNVERIFIED). CLAUDE.md section 9 still routes "structural-debt corpus scan" to it. Retiring the skill removes roughly 1.8k more lines and a routing row in CLAUDE.md; keeping it keeps an instrument whose subject is mostly non-canon text. Retire or keep?

## 8. Coverage, limits and confidence

- **[GAP] Not read by any lane:** `canon/`, `proposals/`, `registers/`, `research/`, `evidence/`, `godot/` bodies, `architecture/` beyond 04 and three holonic sections, `.designs/`, `.audit/`, `engine/season/cases/**`, the authored rows of `verb_table.yaml` and `rosters.yaml`, `skills/*/references`. This audit says nothing about them.
- **[GAP] Barely read inside the code:** about 88 to 90 percent of test bodies (L14a-c); `units.py` bodies; about 330 of 374 `world_q` functions were mapped by name and call graph, not read; `person_q` dead claims by scan; `sigma.py` lines 736 to 1436 and `proceeding_input` (I read five predicates there, section 9); 24 of 28 `tests/sim` scripts; `weapons.py` data.
- **[GAP] Nothing was run end to end.** No lane ran the suite, a multi-season hash run, or a repair. Every "risk none" in section 3 is conditional on the named control, which has not been run.
- **[CONFIDENCE high]** Whole-file dead-code claims that a critic confirmed or I reproduced (WP3, most of WP4); the fix-first defects D1 to D5, D8, D9, D11; all size and count figures tagged [R-n].
- **[CONFIDENCE medium]** WP5 item list (critic-confirmed existence, but each deletion's cost was the critics' most frequent correction); WP6 and WP7 line figures.
- **[CONFIDENCE low]** Every prose-trim figure; every line range in section 4.3; WP12's and WP13's figures; the 153 not-attacked rows generally. Of those I rely on the following without reproducing them, all UNVERIFIED: L06a-14/L16-04 (strife readers' reader set), L16-06 (87 private imports), L14b-12 (345 prefixed names), L07b-01 (155 files using probe fixtures), L13-12 (hole_register sizes), L09c-07, L12-07.
- **The meta-analysis parsed finding blocks by script.** I spot-checked 20 ledger rows against the tree (the [R-n] items naming a ledger id); all 20 held in substance, with three refinements: L09b-01's cause and trigger (D1), META-5 (below), and the plan-scheduled total (2,333, not 2,251) **[R-26]**.

## 9. Where I disagree with a lane, a critic or the meta-analysis

1. **L09b-01 and critic C4 (the `math` NameError).** Both describe a missing import. The import line is present but inside the docstring, and the failure needs `extent is None`, which is a narrower trigger than "when `place_posts` is called directly". Severity is latent, not routine **[R-1]**.
2. **META-5 (rosters.py:152).** The `except TypeError: pass` falls through to `raise Unspecified`; an unhashable value is refused, not swallowed. L05b is right and L16's tally is wrong **[R-38]**.
3. **META-4 (sigma.py referent-class branches).** Read by me: `sigma.py:1037-1073` are five one-line predicates comparing a verb row's `referent_class` to constants imported from `data/verbs.py` **[R-39]**. This is the same form critic C2 partly confirmed in L05b-02: a roster fact tested by named constant, one predicate per class. It is not a special case on a verb or entity name. It is a mild table-in-code (a new class with its own obstacle term needs a new predicate), worth folding into the term roster when `sigma.py` is split, not before.
4. **META-1 and meta section 8 item 10.** The meta notes the W15 red is not in `KNOWN_RED`. It does not need to be: the marker `shipped_pin` is the ruled mechanism and CI deselects it. The staleness is real and deferred, not unrecorded **[R-4]**.
5. **L14b-10 and L15b-12** propose deleting guards that sit under a Jordan ruling or on the KEPT list (section 7). Not adopted.
6. **The meta's "about 9 to 13k lines can go".** Arithmetic reproduced; the claim is stronger than its support. Confirmed and unblocked is about 6.5k; the game-code share that is confirmed is about 2k (section 3.1).
7. **Lanes' "comment-only, risk none".** Critic C1 is right and I add a second reason: line-number citations into edited files shift. Control A answers the code question; it does not protect citations.
8. **L11b's held-up line that all exporter checks are current** omits the one red exporter (META-2); confirmed red **[R-2]**.

Areas the lanes found sound and I have no reason to doubt (not re-verified unless tagged): token discipline, read-only queries, determinism of draws, the single registry reader, `ci_common` primitives, the test practice of floors and planted controls in sampled tests. I add one from my own runs: game code contains no `sys.path` edit and no star import outside `modules/mass_battle` **[R-9, R-31]**.

---

## Appendix A. Claims reproduced by me (39)

All commands run from `/home/user/ttrpg` at `63bd822` unless stated. "Ledger" names the row the claim supports. Helper script for R-10: `/tmp/claude-0/s/030152068398/scratchpad/fable/metrics.py` (ast plus tokenize; non-test `.py` files; a docstring line is any line of a module, class or function docstring; a comment-only line holds a comment and no code token).

| # | claim | command (abridged) | result | ledger |
|---|---|---|---|---|
| R-1 | `math` is never imported in `orderofbattle.py`; `:396` raises | `python3 -c "import ast;t=ast.parse(open('modules/mass_battle/orderofbattle.py').read());print([n.lineno for n in ast.walk(t) if isinstance(n,ast.Import)])"`; `sed -n 8,10p` on the file; then `python3 -c "from modules.mass_battle import orderofbattle as o; o.place_posts([{'troop_type':'light_cavalry','size':100}]*2,['left','right'],'line','A',10)"` | no `Import` node; line 9 `import math` is docstring text; call raises `NameError: name 'math' is not defined`. Through `o._place(specs,['mounted','mounted'],'A')` my minimal specs raised `KeyError 'role'` first, so season reachability is not shown | L09b-01 |
| R-2 | `mb_contact` calibration is stale | `python tools/export_mb_contact.py --check; echo $?` | `REFUSED -- STALE CALIBRATION: ... fingerprint 32c4cee2531c is not the table's e3394cacb70c`; exit 1; 0.08 s | L13-02, META-2 |
| R-3 | the local gate tier fails at HEAD; `bdc` prints a standing `[ERROR]` then "verified" | `python tools/valoria_local.py --staged \| tail -12` | `[ERROR] ci_job invocation join RETIRED ...`, `All dependencies verified. No broken links found.`, then `[valoria check] FAILED: export_mb_contact.py --check` and "CI still enforces on the PR"; 7 s | L11a-02, L11b, META-2 |
| R-4 | committed `results.json` differs from what `report.py` emits | `python -m pytest "engine/season/tests/test_season_shape.py::test_w15_report_py_reproduces_every_committed_artifact_byte_for_byte" -q -x` | `1 failed in 5.60s` at `:1212`; working tree clean afterwards. `conftest.py:65-70` and `pytest.ini:41` show the `shipped_pin` exception | L13-01, META-1 |
| R-5 | size gate passes over nothing off-root | `(cd /tmp && python /home/user/ttrpg/tools/ci_register_size_check.py; echo $?)` | `Checked 0 files.` `All register sizes within limits.` exit 0 | L11a-01 |
| R-6 | `harness/loops.py` is red when run | `python -m engine.season.harness.loops; echo $?` | `DRIFT: loops: STEM_READS [...] != REQUIRES_STEMS [...]` (5 stems missing: `fresh`, `march.cap`, `march.nth`, `sitting`, `stage_open`); exit 1 | L07a-01 |
| R-7 | `tools/registry.py` has no importer or caller | `grep -rnE "(import registry\b\|from registry import\|tools\.registry\|tools/registry\.py)"` over py/yaml/yml/json/md/sh, excluding the file and other `*registry*` names | one hit: `references/restructure_ledger.md:1163`, prose saying it was not retired in an earlier wave | L11b-02 |
| R-8 | `golden_element_parity.json` is loaded by nothing | `grep -rnI golden_element_parity . \| grep -v .git/` | three comments in `modules/combat/combat_systems.py` (:457, :463, :575) and archived ledger rows; no loader | L15a-01 |
| R-9 | no `sys.path` edit in game code | `grep -rn "sys\.path" --include=*.py engine/season modules \| grep -v /tests/` | 7 hits, all docstring or comment prose | L16 held-up |
| R-10 | size, prose and long-function figures | `python3 .../fable/metrics.py engine/season modules` | files 187; lines 109,586; code 55,734; comment-only 16,174; docstring 28,389; tagged prose lines 1,056; files over 1,000: 30; functions over 80: 93; over 200: 21. `world_q.py` 8,758 lines = 3,719 code + 857 comment + 3,283 docstring; `fixtures.py` 2,308 = 577 + 1,617 + 76; `gate.py` 2,276 = 668 + 465 + 948. `contact_table_data.py` 7,083 lines of data | L16-07, L02-02, L05a-03, L06a-06 |
| R-11 | tests import tests | ast scan of `test_*.py` for imports of sibling `test_*` modules | `engine/season/tests`: 295 test files, 156 import a sibling test, 347 statements; top owners `test_u7_remit` 53, `test_in10_record_operands` 27, `test_g3_not_yours` 27, `test_sc_proceeding_module` 19, `test_sc01_obstacle_ceiling` 17. `tests/valoria`: 5 of 95. `engine/tests`: 0 of 6 | L14a-07 (+L14b-01, L14c-06) |
| R-12 | dated and attributed prose | `grep -rnE "2026-[0-9]{2}-[0-9]{2}"`, `grep -rn Jordan`, and a batch-id regex, each over non-test `.py` in `engine/season modules` | 452; 1,079; about 4,802 (the id regex is loose: an upper bound) | S1 |
| R-13 | `--help` prints plan narrative | `python -m engine.season.harness.headless --help \| head` | usage line, then the module docstring ("THE TESTED VERSION RAN ZERO CASES END TO END...") | L07a-04 |
| R-14 | provenance tags are parsed by a blocking gate | `sed -n 60,95p tools/ci_sim_fabrication_check.py` | `_CANONICAL_COMMENT_PATTERN = re.compile(r'#\s*\[(?:canonical\|GROUNDED\|JUSTIFIED\|DECLARED-DIVERGENCE\|CALIBRATED-DEBT\|FORK):...')` | critic C1 pattern 5 |
| R-15 | tests read source text | `grep -rl inspect.getsource engine/season/tests tests/valoria \| wc -l`; same for `ASSUMPTION` | 11 files; 72 files | critic C1 pattern 5 |
| R-16 | longest functions | ast, `end_lineno - lineno + 1` | `build_realm` 949; `witness` 816; `matter` 687; `_opening_set` 578; `engagement` 460; `run_battle` 430; `_eff_march` 326; `resolve_engagements` 299 | L03-01, L01b-01/-02, L03-02, L08-01, L09a-06, L01a-01, L09b-02 |
| R-17 | per-mille literal beside its constant | `grep -n "1000" loop/effects_economy.py loop/effects_founding.py`; `grep -rn PER_MILLE engine/season` | literals at `effects_economy.py:380`, `effects_founding.py:133,138` (each with a `[JUSTIFIED: ...]` tag); `PER_MILLE = 1000` at `matter.py:100` | L01a-04 |
| R-18 | exporter scaffolding and encoding | `ls tools/export_*.py \| wc -l`; `grep -l -- --check`; `grep -nE "open\(" tools/export_*.py \| grep -v encoding` | 11 exporters, all 11 carry `--check`; un-encoded `open(OUT).read()` and `open(OUT,'w')` in `export_composition.py:272,279`, `export_descriptors.py:413,421`, `export_game_constants.py:187,198,274,282` | L11b-01 |
| R-19 | `generated_layer` fixture has no user | `grep -rn "_GENERATED_LAYER\|generated_layer\|_build_the_layer" --include=*.py . \| grep -v tests/valoria/conftest.py` | no hits | L15a-02 |
| R-20 | `_no_spoilage` copies | `grep -rln "def _no_spoilage" engine/season/tests tests \| wc -l` | 9 | L14c-04 |
| R-21 | root-constant spellings in tools | `grep -hoE "^(REPO_ROOT\|REPO\|ROOT\|_ROOT\|_REPO\|HERE)\s*=" tools/*.py \| sort \| uniq -c` | `REPO` 14, `ROOT` 11, `REPO_ROOT` 9, `HERE` 2, `_REPO` 1, `_ROOT` 1 (56 tool files; 11 do not mention `ci_common`) | L11a-07 |
| R-22 | refusal dialect counts | `grep -rn "raise SystemExit"`, `"raise Unspecified\|raise Forbidden"`, `"raise ValueError"` per directory | `data`: 138 / 317 / 1; `boot`: 6 / 37 / 2; `queries`: 2 / 41 / 41; `loop`: 1 / 24 / 4; `state`: 0 / 51 / 0; `decision`: 0 / 14 / 20; `modules`: 0 SystemExit, 150 ValueError | L03-10, L05a-04, L05b-06, L06b-09 |
| R-23 | harness CLI forms | `grep -l argparse`, `grep -l sys.argv`, `grep -l __main__` in `engine/season/harness/*.py` | 18; 14; 29 entry points of 38 files | L07a-05, L07b-10 |
| R-24 | local runner skips a missing gate | `sed -n 188,200p tools/valoria_local.py` | `if not os.path.exists(path): continue` at :196-197 | L11b-09 |
| R-25 | ledger line sums | script over LEDGER.md column `lines_removable`, lane figures in parentheses stripped | code: CONFIRMED 6,902 to 7,202; PARTLY 2,518 to 3,213; not attacked 2,595 to 3,045; total 12,015 to 13,460. Game-code share: 2,021 to 2,136; 780 to 1,475; 1,049 to 1,199. Prose: 80 confirmed; 1,500 to 2,250 corrected; 8,945 to 10,295 not attacked | meta section 6 |
| R-26 | whole-file sizes | `wc -l` | degree-sweep 560+560+165+20 = 1,305; `loops.py` 551; `obligee_report.py` 184; `definitions_store.py` 215; `stubwire.py` 78 (sum 2,333); `registry.py` 423; `build_engine_atlas.py` 593; `build_identifier_census.py` 554; `pathres.py` 639; `ripple_audit.py` 632; `score_parts.py` 139; `test_persubunit_stress.py` 287; `reverse_pair_symmetry.py` 135; `_draw_stream.py` 218; `conftest.py` 186 | L04-05, L07a-01/-02, L11a-03, L11b-02/-10, L12-03, L03-04, L09c-07, L15a-02/-03/-09 |
| R-27 | the plan already owns these | `grep -n "loops.py\|obligee_report\|degree-sweep\|definitions_store\|mb_contact" workplans/valoria_workplan_v15.md` | row `R05.del` (:139) lists `engine/reference/degree-sweep/`, `engine/substrate/stubwire.py`, `harness/obligee_report.py`; `S-R05.03` (:457) lists the dead-code set; `:101`, `:125`, `:254-255` assign `mb_contact.json` and its re-record to T0 and the R09.mb closer; `:47`, `:60` reserve `results.json` to closers | L07a-02, L04-05, L13-01/-02 |
| R-28 | unused imports and locals | `ruff check --isolated --select F401,F841,F811 engine/season modules tools skills systems tests engine --statistics` (ruff 0.16.9) | F401 354, F841 35, F811 25; 414 total; 326 auto-fixable | L14a-11, L14b-07, L14c-10, L15a-08, L15b-13, L07b-08 |
| R-29 | tests patch `world_q` by module path | `grep -c "monkeypatch.setattr(world_q" -r engine/season/tests tests/valoria` summed | 41 sites in 22 files | L06a-09 |
| R-30 | six off-arms have no plan row | for each name: `grep -c <name> workplans/valoria_workplan_v15.md`; `grep -rl <name> engine/season --include=*.py \| grep -v tests \| wc -l` | v15 mentions: 0 for all six. Non-test code files naming each: `crisis_arm` 4, `arrival_report` 2, `road_hazard` 3, `scar_vindication` 3, `route_pricing` 7, `npc_decider_roles` 6 | critic C1 pattern 1; L01b-08 |
| R-31 | star imports | `grep -rnE "^\s*from .* import \*"` | `modules/mass_battle` 28 (10 in `orchestration.py`); rest of `engine/season` and `modules`: 0 | L09a-10, L09b-03 |
| R-32 | bare `read_text()` in game code | `grep -rnE "read_text\(\)" engine/season modules --include=*.py \| grep -v /tests/ \| wc -l` | 17 (one bare `open(` besides) | L05a-06 |
| R-33 | event log has no duplicate-id refusal | `sed -n 69,125p engine/season/state/log.py`; `sed -n 55,75p engine/season/state/acts.py` | `append` ends with `self._ids.add(ev.id)` and never tests `ev.id in self._ids`; `ActStore.append` compares `prior = self._by_id.get(act.id)` and refuses a differing act | L02-07 |
| R-34 | workbench scripts do not import as documented | `(cd systems/mass_battle/sim/workbench && python -c "import server")`; `python systems/mass_battle/sim/workbench/trace.py --help` | both `ModuleNotFoundError: No module named 'systems'` | L09c-05 |
| R-35 | local tier versus CI | `grep -c export_names tools/valoria_local.py .github/workflows/valoria-ci.yml`; `grep -n "export_.*--check" .github/workflows/valoria-ci.yml` | local 0, CI 1 (`:160`); CI runs `--check` for engine_params, game_constants, descriptors, composition, npc_roster, battle_orders, names; no step for `mb_contact` or `troops` (registry rows `:334-350` say so) | L12-10, META-2 |
| R-36 | `ScheduleWakeup` deny is gone | `grep -n ScheduleWakeup .claude/settings.json` | no match at `63bd822` | L12-01 |
| R-37 | `BandExtension` has no production subclass | `grep -rnE "class \w+\((\w+\.)?BandExtension\)" --include=*.py .` | 10 subclasses, all in `engine/tests` or `tests/valoria`; `sigma_leverage.py:417` says the kernel is retired (B24.33) and a test-local double carries the case | L04-03 |
| R-38 | `rosters.py:152` is not a swallowed error | `sed -n 140,160p engine/season/data/rosters.py` | `except TypeError: pass` is followed unconditionally by `raise Unspecified(...)` | META-5 |
| R-39 | the unreviewed `sigma.py` branches | `grep -n "referent_class\|_CLASS" engine/season/seam/wrappers/sigma.py` | five predicates at :1037, :1044, :1051, :1058, :1073, each `row is not None and row.referent_class == <CONSTANT from data/verbs>` | META-4 |

## Appendix B. What would falsify the main recommendations

| recommendation | it is wrong if |
|---|---|
| WP2 is safe | control G finds a non-prose reader of a removed name, or control H shows a hash move after removing imports from a game-code file |
| WP3 and WP4 are deletions with no game effect | G finds a string, seam, CLI or `systems/*/sim/` caller; or any `--check`, lane test or `m1_acceptance` row changes verdict |
| WP5's items are dead | H shows any `content_hash` difference between base and edit at the same seed |
| WP6 does not change what is tested | control C shows a different collected count, or a lane that was green goes red |
| WP9 changes no code | control A shows unequal `ast.dump` for any file, or `ci_sim_fabrication_check.py` changes verdict |
| WP10 is move-only | per-function `ast.dump` differs, or H differs, or a monkeypatched test passes while no longer patching the function under test (check by making the patched stub raise) |
| The game-code deletion yield is 2.0k to 4.0k | a re-sum of the ledger with the four blocked items removed lands outside that range, or the unverified rows fail at a rate that pushes the total under 2.0k |
| D1's cause | `ast` shows an `Import` node for `math` in `orderofbattle.py` |
| D2 is plan-owned, not orphaned | v15 lines 101, 125, 254-255 do not assign the re-record |
| Q1's premise | any of the six names appears in a v15 row |
| S1's prose share | `metrics.py` rerun gives a materially different split (method stated at the top of Appendix A) |
