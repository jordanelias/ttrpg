# Valoria: coding practices and process, survey (read-only)

Tree: HEAD 81e389745-era checkout (`claude/gifted-ritchie-a9ssp6`), today 2026-12-14. Window: `--since=2026-11-14` = 180 commits (76 first-parent, 13 merges). Nothing edited; no full suite run; no CI results read.

## 1. Tests

**Counts (`pytest --collect-only -q`):** tests/valoria 1,129; engine/season/tests 3,656; engine/tests 931; modules 0 (no tests live there). Total 5,716. Test code is about 128k lines against about 110k lines of game code under engine/season + modules (`wc`, 187 non-test .py files in the latter).

**Lane scheme.** Root `conftest.py` assigns a lane marker by file name (`season_loop`, `engine`, `combat`, `mass_battle`, `social_contest`, `threadwork`, `process`) plus second markers from `references/season_test_suites.yaml`. `references/test_lane_caps.yaml` (315 lines) is a blocking ratchet: base plus per-batch "warrants", each a prose paragraph of the behaviour observed.
- Observed growth: summing base + warrants at each commit of the file gives 4,661 (2026-11-22, file created) to 5,716 (2026-12-13), +1,055 (+23%) in 22 days. The file changed in 41 commits this month; +1,422 warrant entries (3,102 tests) added and 1,282 (2,497) removed.
- The ratchet binds: the collected count equals the cap exactly (5,716 = 5,716). Lanes did grow; each growth is paid for in a written warrant.

**Pins.** `engine/season/tests/_realm_goldens.py` (119 lines; docstring is about 40 paragraphs of "RE-PINNED AT ..." history) holds BUILD/SHIPPED/CENSUS hashes for seeds 0-2.
- 24 commits touched that file between 2026-11-14 and 2026-11-27, about 2 per day while batches landed. Biggest movers are each batch's `.99` close: B10, BA1, B15, B24p, B21, B11, B08, B12a, B21b, B16 (twice), B12b. Several are repeat re-pins of the same batch on merge ("RE-PINNED A SECOND TIME", "AT THE B24p MERGE WITH MAIN", "ONCE MORE").
- So the pre-deferral economy was not healthy: nearly every batch, and every merge of two batches, re-pinned the world. Jordan's own words in `proposals/2026-11-26-defer-pins.md`: "we are currently wasting so much time trying to keep same balance bottom-up".
- The response was to stop pinning. 0 commits have touched the file since 2026-11-27 (17 days, 71 commits touching test trees). `.github/workflows/valoria-ci.yml:450-460` runs season legs with `-m "not shipped_pin"`; `pytest --collect-only -m shipped_pin` selects 13 of 5,716.
- Falsifier I ran: `build_realm(0).content_hash()` at PYTHONHASHSEED=0 reads `5f86aba75bf929b0e879554ec4fabe5c`; the stored `BUILD[0]` is `5f180996eb944a7ae4b3de3ad7927e12`. The stored goldens are stale, as designed.
- The proposal's replacement (a blocking two-process hash-equality test, §2 "Replace (i)") I could not find; unverified whether built. The proposal itself says its step 1 (perturbation check for missed pins) is still open.

**Assertions that can observe their failure (8 sampled by seeded random, each read in full).** `test_play_surface.py:238`, `test_per_die_one_owner.py:36`, `test_in12_give_rung.py:50`, `test_record_kind_fold.py:275`, `test_army_verbs.py:78`, `test_task_draw.py:107` and `test_combat_duel_terms.py:256` observe what they exclude: planted mutation or control arm, exact event kinds, `pytest.raises(match=)`, and counters such as `checked == 40`, `moved >= 1`, `later >= 1` that assert the loop ran (§0.1 pt 2). `test_conviction_roster_single_owner.py:61` pins `len(PURSUITS) == 15` (a bare count, "RE-PINNED 13 -> 15"), beside two identity checks that do observe. 7 of 8 sound; n=8 is not a rate. One docstring runs 47 lines.

## 2. CI

`valoria-ci.yml` (669 lines). Jobs: syntax-check (`py_compile` only); validators (blocking, 21 distinct `tools/` scripts referenced); validators-report (`continue-on-error`, 9 tools); unit-tests (tests/valoria + test-lane ratchet); season-tests (4 shards: heavy + rest1-3); sim-regression (engine/tests); field-goldens; compliance-check; lanchester-signature (report-only, `|| true`); `ci-summary` needs 7 jobs. Triggers: push to main and PRs to main. `main` has no required check (CLAUDE.md §8).
- No linter, formatter or type checker in CI: no ruff/flake8/mypy, no config file for any (`ls` of pyproject, setup.cfg, ruff.toml, .flake8, mypy.ini: none).
- `tools/` holds 56 .py files, 15,817 lines; the registry `references/ci_checks_registry.yaml` has 40 rows: 33 `compliance`, 6 `game`, 1 `verification`. Its own header says "NOTHING IN THIS FILE IS `game`" while 6 rows say `subject: game` (internal contradiction).
- Load-bearing on the game by §0.1 pt 5's predicate [JUDGMENT, from the `role:` lines]: export round-trips (engine_params, game_constants, descriptors, composition, names, npc_roster), field-goldens, sim_fabrication (arguable), plus the pytest jobs and the ratchet. Process-only by my reading: register_size, co_file, editorial, broken_dependency, freshness, pp_frozen, naming, design_prose_quarantine, claim_provenance, vetting, validate_ed_citations, compliance_check, names_consistency: about 13 of the 19 blocking validator rows. §0.1 pt 5 says such an artifact "can be wrong without cost. Delete it, or accept the defect"; most of these predate that rule and none of them has been deleted.

## 3. Code hygiene (AST over 200 non-test files in engine/ + modules/; 3,898 functions)

- **Style rule.** `.claude/rules/python.md` is scoped to tools/tests/systems/skills and explicitly not engine/season or modules (Layer 1 owns those). I did not check Layer 1 for a function-size rule: unverified.
- **Annotations and docstrings.** loop+decision (28 files, 16.7k lines, 466 functions): returns annotated 92%, args 88%, docstrings 82%. modules/ (67 files, 890 functions): returns 30%, args 9%, docstrings 78%. Nothing checks either.
- **Function size.** Median 10 lines; but 71 functions exceed 100 lines and 21 exceed 200. Top 10: `boot/realm.py:1427 build_realm` 949 (12 parameters, mostly boolean arm flags; no nested defs, so genuinely 949 lines); `loop/witness.py:560 witness` 816; `data/verbs.py:957 _load_verb_table` 704; `loop/matter.py:451 matter` 687; `decision/options.py:112 _opening_set` 578; `modules/combat/wrapper.py:99 engagement` 460; `queries/world_q.py:6978 questions_for` 439; `modules/mass_battle/battle_loop.py:73 run_battle` 430; `state/world.py:1430 write` 379; `state/gate.py:1440 tenure_write_basis` 373. File sizes: `world_q.py` 8,758 lines, `person_q.py` 3,716, tests `test_season_shape.py` 10,433.
- **Line length / comments.** In loop+decision, 552 of 16,727 lines exceed 160 characters (max 472); comment lines are 19.6% of the code. In engine/season/tests, 7.7%.
- **Exceptions.** 69 handlers, 0 bare `except:`, 1 swallow (`data/rosters.py:152`, `TypeError` probe). Clean.
- **Magic numbers.** loop+decision has 28 non-trivial numeric literals in 16.7k lines (values 3, 1000, 4, 5...). Combat/mass_battle Python modules hold about 1,800 literals, 1,155 of them in `weapons.py` and 214 in `config.py`; these are tables behind exporter round-trips (`engine/engine_params/*.json`), per CLAUDE.md §5. Loop code is clean here.
- **Determinism.** `random` imported in 3 non-test files: `loop/resolve.py:17` (imported, no use: `grep random` finds only line 17, a dead import in the core resolver), `harness/arc.py:218` (`random.Random(seed).shuffle`, seeded), `harness/strife.py` (local import). `time.time()` only in `harness/soak.py` (wall timing). `hash()` at `world_q.py:7522,7564` is a TypeError probe, not ordering. The real defect: commit `fd87df6b3` (2026-12-08, `[skip ci]`): `STOCK_SOURCED_OPERANDS = tuple(roster(...))`, where `roster()` returns a `frozenset` unless `ordered=True`, so import failed under PYTHONHASHSEED=1..6 and only 0 imported. Its message: "Every earlier check ran with PYTHONHASHSEED=0, as the standing notes require, which hid it." Introduced by B12c.14 (about 2026-12-07); found a day later by accident ("found by the B12c.22 producer"). The fix is one line; no test was added (stat: `requires.py | 2 +-`). CI sets no PYTHONHASHSEED (`grep` of workflows/conftest/pytest.ini: none), so it would only have been caught by chance.
- **Secrets.** Regex for key/secret/token/password assignments with 12+ character literals outside tests: no hits; no `.env`, `.pem` or credentials files tracked.

## 4. Process sprawl (tracked files via `git ls-files`)

| dir | files | lines |
|---|---|---|
| evidence | 1,427 | 941,837 (85 MB on disk) |
| proposals | 1,834 | 538,430 |
| research | 166 | 86,237 |
| registers | 80 | 42,995 |
| references | 46 | 22,016 |
| workplans | 52 | 19,081 |
| skills | 47 | 14,744 |
| `engine/season/hole_register.yaml` | 1 | 9,469 (571 rows, 57 commits this month) |
| registers/handoffs | 26 | 14,351 |

- **The 944k insertion** is `cfa325224` "[design] workplan v13: review amendments (ED-IN-0406) (#661)", 2026-12-06: +944,333 / -1,125. It is `evidence/2026-12-06-v13-review/` (1,427 files: 413 .py, 298 .json, 298 .txt, 116 .md, 99 .out). The two largest files, `x1/rr_0.json` and `rr_1.json`, are 119k lines each; `callgraph.json` (25,979 lines) is committed 3 times and `kinds.json` (19,332) 3 times (`trace/`, `trace/rerun/`, `audit/committed/`). It is reference-only by CLAUDE.md §0's ruled exception. No tool, test or workflow reads it (`grep` over tools/engine/modules/tests/.github: none). But `engine/season/hole_register.yaml:7131` and `:9363` cite it as provenance, so those rows dangle on the day the exception says to delete it.
- **Ratio, month, from `git log --numstat`** (added/removed): game .py (engine/, modules/, no tests) +61,138/-25,421; tests +62,090/-34,224; game data yaml/json +132,385/-40,767 (121k of it `engine/engine_params`, generated); workplans +45,451/-31,669; proposals +53,831/-75,003; references +3,780; hole_register +3,457; evidence +942,172. Process documents excluding evidence (workplans+proposals+references+hole_register) ran +106.5k added against 61k lines of game code, about 1.7:1; with evidence about 17:1. Net, proposals shrank (-21k) and workplans grew (+14k); code grew +36k. Test code grew about as fast as code (+28k net).
- **Plans.** CLAUDE.md §2: "one active plan per lane ... superseded but kept on disk is not a state". Disk: 52 files (v12 44, v13 5, v14 3); `CURRENT.md:19` names v14 as head "(+ v12_part2..part44 ... v13_part1 and _part3.._part6, and v14_part3)". `valoria_master_workplan_v14_part4.md` is on disk and not named there (`grep -c v14_part4 CURRENT.md` = 0). A reader needs about 50 files to find the batch table.
- **CLAUDE.md** is 645 lines against a 645 cap (`wc -l`): at the cap, so each addition now forces a cut or a ruling.

## 5. Commit hygiene (180 commits)

- Subjects over 72 characters: 119 of 180 (66%); max 143, median 77. §2 asks for ≤72.
- `[skip ci]`: 66 of 180 (37%). On first-parent history (the main line, 76 commits) only 1 carries it (`cbca1ad4f`); 72 of the 76 end `(#NNN)`. So `[skip ci]` is almost entirely interior to PR branches (B12c's item-by-item commits, B29, WIP checkpoints). The log does not show CI results; I only say main-line commits are not marked to skip.
- "WIP checkpoint" subjects: 9, all `[skip ci]` and all B12c or merge-fix work (e.g. `2c5152aff`, `da1a4c65d`). Their branch's final PR is the first commit run by CI, by the log.
- Scope bracket: 178 of 180 use a §2 scope; `[MB]` and `[PC]` (one each) are outside the §2 list. 13 merge commits, 4 on first-parent history with `Merge pull request`/`Merge remote-tracking` subjects (the other 9 are interior).

## 6. Docs honesty (five present-tense claims tested)

1. README.md line 18: "Superseded exploration lives under `deprecated/archives/` and `deprecated/`". **False**: neither exists (`ls`). CLAUDE.md §1 says there is no `deprecated/` tree. README last touched 2026-10-26 (49 days; 5 commits); it is otherwise stateless by design, so the stale part is one line.
2. CURRENT.md module paths (`modules/combat`, `mass_battle`, `social_contest`, `settlements`, `fieldwork`): **all exist**. Bare design filenames (e.g. `faction_canon_v30.md`, `combat_reference_v1.md`, 7 of 7 tried) resolve under `.designs/`. **True.**
3. CURRENT.md:19 "the one active plan for every lane": v14 exists, but one of its three on-disk part files is unlisted (above) and v12/v13 stay on disk. **Partly true.**
4. CURRENT.md "Last reconciled: 2026-12-06": 98 commits since, 61 touching engine/season or modules. Pointer-only index, so low harm; the stamp is eight days behind.
5. HANDOFF.md commands: `harness/aperture.py`, `corpus_run.py`, `register.py` exist; `tools/m1_acceptance.py --summary` runs (56 s) and reports 3 of 4 rows PASS, verdict NOT MET (`The nine requirements met 3/9 FAIL`, which it labels DOC-DERIVED); `register --requirements` reads met 3, not_met 1, partial 5. **True and honest about the gap.** Caveat: several requirement rows cite old trees (R-01 `f22b1b6`, R-08 `e075e511b`, "B05.64's tree"); I did not re-derive whether they hold at HEAD: unverified.
Also: `systems/` holds no `.md` (`git ls-files systems | grep -c '\.md$'` = 0): claim true.

## Ranked problems (worst first)

1. **No stored whole-realm pin observes drift on main for 17+ days.** 13 tests deselected in CI by a ruled exception; stored BUILD hash demonstrably differs from the current build; the replacement determinism test is unconfirmed. Ruled by Jordan and time-boxed to B99, so it is a deliberate debt; the risk is B99 being a single large re-record of 6+ batches. Evidence: section 1, `valoria-ci.yml:450-460`. [High confidence on facts; medium on risk]
2. **Hash-order nondeterminism escapes every gate.** All local checks pin PYTHONHASHSEED=0; CI sets nothing; `roster()` defaulting to `frozenset` makes `tuple(roster(...))` a repeat hazard; the one real bug was found by accident and fixed without a test. 20 `for ... in set(...)` sites in game code not audited. Evidence: `fd87df6b3`. [Medium]
3. **Process mass dwarfs code.** One commit added 944k lines of reference-only evidence (85 MB; 3 copies of two large files) that nothing reads and that two hole-register rows cite; 52 workplan files over 3 generations against a "one plan" rule; 538k lines of proposals. Evidence: section 4. The agent reading burden is the cost here, not CI. [High on numbers; judgment on harm]
4. **Process-only blocking gates remain.** About 13 of 19 blocking validators govern ledgers, citations, names and sizes, against §0.1 pt 5. Plus no linter or type check for code with 88-92% annotations in the core. Evidence: registry roles; no ruff/mypy files. [Medium; classification is my reading]
5. **Monolithic functions and files in the core.** `build_realm` 949 lines with 12 parameters; `witness` 816; 21 functions >200 lines; `world_q.py` 8,758 lines; one test file 10,433 lines. Unverified whether Layer 1 forbids it. [Medium]
6. **Commit conventions drift.** 66% of subjects over 72; 37% `[skip ci]` (interior only); 9 WIP checkpoint commits. Evidence: section 5. [High; low cost]
7. **Test accretion at about 50 tests/day under a written-warrant ratchet; pin-history comments in 46 test files.** Healthy as a control (cap = collected count), but the file overhead (47-line docstrings, `_realm_goldens.py` docstring, 316-line caps file) is large. [Low]
8. **Stale pointer text.** README names a nonexistent `deprecated/`; CURRENT's plan row omits `v14_part4`; reconcile stamp 8 days old; CLAUDE.md at its cap. [High on facts; low severity]

## What works (each checked)

- Lane ratchet binds exactly (5,716 = 5,716) and refuses unwarranted growth.
- 7 of 8 sampled tests observe their failure, with controls and "asserted that it asserted" counts.
- Exception handling is clean (0 bare, 1 swallow in 69); no secrets found; loop code carries 28 numeric literals in 16.7k lines, with tables behind exporter round-trips.
- Core annotation and docstring density is high where it matters (loop+decision 88-92%/82%).
- `m1_acceptance` and `register --requirements` run, are falsifiable, and report NOT MET honestly rather than a green.
- Seeded `World.content_hash()` is equal across two runs (the M1 row passes); invariants held over 24 seeds x 4 seasons.
- Main-line commits are squash-merged PRs (72 of 76), not marked `[skip ci]` (1 of 76).
