# Challenge to AUDIT_v1
OVERALL: Not actionable as written. Its diagnosis (S1 to S7) and the fix-first defects hold, but three of its four "safe-mechanical" deletion packages contain items that a blocking test, the active plan's write sets or an open handoff makes unsafe or not the audit's to take; its main behaviour control (H) cannot see most of what it is meant to guard; and all three Jordan questions are already answered by the plan or a ruling.

Tree: `/home/user/ttrpg` at `63bd822`, read-only. "Dn" means my data point n (last section). Lane reviews not read; META, LEDGER and the tree were used.

## Per-item results

### Control H (section 3.2) — FAILS as the control for WP1, WP5, WP10 to WP13
- strongest form: a seeded `World.content_hash()` difference between base and edit, plus "the set of `shipped_pin` failures is unchanged", catches any edit that moves season output, including ones CI would miss because CI deselects `shipped_pin`.
- attack: (1) I profiled the m1 probe the control relies on (`headless.run(seasons=1, seed=20260819)`). It makes 0 calls to `run_battle`, `fight`/`engagement`, `build_realm` or any `orderofbattle` function; `witness` runs 5 times and `matter` once (D23). (2) I ran `pytest engine/season/tests -m shipped_pin -n 4`: 13 tests, **11 red at HEAD** (D24). A pin that is already red stays red whatever hash the edit produces, so "the same set of failures" can see a hash move in 2 of 13 pins.
- result and required change: for every mass-battle, combat or realm item (D1, WP5's L09a and L09b items, WP12's `build_realm`, `engagement`, `run_battle`, `resolve_engagements`, WP13's contact table), H is close to a fake control in the sense of CLAUDE.md section 7. Replace "set of failures identical" with a diff of the hash VALUES each pin computes (the left side of each assertion), base against edit. Add a run that actually reaches the edited site: the populated or realm world, `python tools/ci_golden_modes_check.py` for mass battle, and the lane `tests_for_diff` names. For each edited symbol, show that the run reaches it (one profile or coverage line) before counting it as the control. Determinism itself holds: the 2-season headless hash is the same under PYTHONHASHSEED 0, 1, 2 and random (D22).

### §3.1 removable-lines bound (6.5k to 11k; 2.0k to 4.0k game code) — WEAKENED
- strongest form: the confirmed ledger rows, less four items blocked by rulings, give a floor; the unverified rows with no haircut give a ceiling; relocation is excluded.
- attack: I itemised the ledger's LIVE, game-code, kind-C rows: they sum to 2,021 (D28). Of that, 1,080 is either plan-owned or blocked by the audit's own rule: `loops.py` 550 (R01.motion write set, D15), `obligee_report` 185 (S-R05.03), `score_parts` 140 (R08.in write set, D14), `BandExtension` L04-03 130 (the audit itself says this "should not be counted" in its Q2 discussion, but it is inside the 2.0k floor), and `answers_first` L06a-02 75 (S-R05.03). L07b-05 (40) sits on duplication that `driver.py:314-323` rules must stay. The ceiling does not follow from the stated rule: 13.46k less the four blocked items (1.28k) is 12.18k, not 11k. Removing the four items does not account for the gap.
- result and required change: the game-code yield that is confirmed, unblocked and not already the plan's is about **0.9k**, not 2.0k. State three figures separately: plan-owned (do not count as audit yield), blocked, and net new. Overall: drop the items this challenge breaks (`_draw_stream` about 90 lines overstated, `score_parts`, `test_persubunit_stress`, the CLI half of `pathres`, `loops.py`) before quoting any range. On "relocation sold as reduction": WP6 and WP10 label moves correctly. Q3's "1.8k more" double-counts WP4 (see Q3).

### S1 (history in code) and WP9 (prose out of code) — WEAKENED
- strongest form: dated narrative belongs in commits and ED ledgers (CLAUDE.md section 1); tagged lines stay; control A proves no code moved; pilot on two files before committing to a figure.
- attack: (a) Provenance. The clone is shallow, 123 commits (D25), so local `git log -S`, the audit's own "Why something is the way it is" route, cannot reach most of this history. I extracted every Jordan quote in game-code prose: there are 48 distinct quotes; 16 appear nowhere in `registers/`, `references/` or `canon/`; 9 appear in no yaml, json or md file in those trees or the game trees (D26). Example: `state/gate.py:608-612`, Jordan's 2026-10-12 ruling on holdings and strippable offices, exists only in `gate.py` and `engine/season/hole_register.yaml`. WP13 then proposes trimming `hole_register.yaml` prose, so WP9 plus WP13 could delete both copies. The audit's table row "who ruled → the commit (already there) and the ED ledger row" is false for these. (b) Pilot choice. `data/fixtures.py` appears on 53 lines of v15 and is serialised (S-R05.01 to .04 go first, v15:107). `state/gate.py` is in R04.c2's and R04.c4w's write sets (v15:107, :370) (D27). v15 P11 forbids staging a file another track is editing. The "quick win" pilot therefore lands on the two most contested files in the plan, and one of them is the authority gate. (c) Control A ignores docstrings by design. Ten harness CLIs build `--help` from `__doc__`, and `obligee_report.py:167` parses `USAGE:` out of its own docstring, so a trim can break a CLI with A still green.
- result and required change: add a rule to the WP9 editing rule that ruling text (a quote of Jordan's words, or an A-, ED- or H- ruling citation) stays at the site unless a ledger row holding the same text is cited in the commit. The same applies to `hole_register.yaml` under WP13. Pilot on files no v15 track owns (the audit's own models list has some: `queries/clock.py`, `data/tensions.py`). Add a `--help` run for any harness file trimmed. The 6k planning figure stands as unproven.

### S2 to S7 — STANDS
- attacks that failed: R-10/R-16 sizes were not contested. R-5 reproduces (`Checked 0 files`, exit 0), with the qualification that it also prints 31 `SKIP ... not present` lines, so the condition is visible though still not fatal (D5). R-24 reproduces (`valoria_local.py:196-197`, D6). R-21 and R-22 were not recounted. S6's dialects survive.

### WP1 (fix-first defects) — STANDS, with a control change
- D1: line 9 of `orderofbattle.py` is `import math` inside the module docstring; `:396` calls `math.floor` (D3). The trigger is in `_place`, which `massbattle.py` calls on the season path (massbattle.py:33). The direct NameError holds. Required change: H cannot see this path (D23), so use the mass-battle lane and `ci_golden_modes_check.py`.
- D2: `export_mb_contact --check` exits 1 (D4). It is plan-owned (T0) and also already listed as a carried red in `registers/handoffs/HANDOFF_MB.md:8`. Stands.
- D3, D4, D8, D11: one-off fixes to process tools at the site, which section 0.1 pt 5 allows ("fix it here or drop"). Stands. D4's fix makes the local tier stricter; be sure it is a one-line fix and not a new check.
- D5: 11 of 13 pins are red, not only W15 (D24). The audit presents W15 as the single known red. HANDOFF_MB.md:8 lists "the season hash pins" as carried reds. Amend.
- D7: the asymmetry holds by reading. Stands.

### WP2 (unused imports, ruff) — STANDS, figures qualified
- strongest form: 326 auto-fixes, guarded by G per name.
- attack: (1) A fixture imported and used only as a parameter: of 100 fixture names, none is in an auto-fixable F401 hit (D10). (2) Composition string targets: none of the 26 `target:` rows in `module_contracts.yaml` is flagged (D9). (3) Package re-exports: 44 of the 99 game-code F401 hits are in `decision/`, `manifest/` and `seam/__init__.py`, and they are live; `boot/chooser.py:11` does `from ..decision import make_chooser` (D8). Ruff marks these not auto-fixable, so `--fix` does not touch them. (4) Imports of a test function from a sibling test (which would duplicate collection): none.
- result: safe if limited to `ruff --fix` (the `[*]` set) plus G. The 300-400 line figure counts the 44 re-exports, which must stay. Exclude every `__init__.py`.

### WP3 (plan-scheduled deletions) — FAILS for `loops.py`; STANDS for the rest, with a required step
- strongest form: v15 has already decided these; deleting them is execution, not new work.
- attack: `loops.py` is not in R05.del (v15:139) or S-R05.03 (v15:457). It is in R01.motion's write set (v15:127), and B11F2 (v15:322) schedules "the loops as rows … shipped on or deleted at the close". The plan may rework it, not delete it (D15). `stubwire.py`: `tools/m1_acceptance.py:88-164` builds row 1, "stub invocations", on `stubwire.invocations`. That row was PASS in my run, and m1_acceptance is the instrument CLAUDE.md section 0.2 names. S-R05.03 deletes "stubwire.py with m1_acceptance's stub row", but the audit's WP3 says "none for the game" and does not mention the m1 edit. `definitions_store.py` is named in `tests/valoria/test_engine_params_bridge.py:87` (AUTHORED_PARSERS); `:270-272` fails the shipping gate unless that entry is removed in the same commit (D11).
- result: remove `loops.py` (551) from WP3. Name the m1 row edit and the AUTHORED_PARSERS edit. Either way WP3 is the plan's work and carries no audit yield.

### WP4 (dead tools and instruments) — FAILS as "safe-mechanical"; split it
- strongest form: CLAUDE.md section 3 (2026-12-14) rules that dead tools are deleted with a FORK row; control G catches string callers.
- attack, item by item:
  - `tools/registry.py`: R-7's "one hit" is wrong. The same regex matches `tests/valoria/test_engine_params_bridge.py:90` (D11), and the shipping-gate test `test_no_new_parser_of_an_authored_surface` fails until the entry is removed. The same holds for `build_engine_atlas.py` (`:105`). The deletion remains correct; the claim that only prose names it is false.
  - `tests/valoria/_draw_stream.py:76-219`: FAILS. The range contains the live `RecordingRandom` (:126) and the import-time patch that builds it (:163-190, `setattr(RecordingRandom, …)`, `RecordingRandom.u = _counted_u`). `test_combat_duel_terms.py:29` imports it (D13). The dead part is `static_draw_sites`, `static_site_shape`, `engine_draw_sites`, `dynamic_site_shape` and `underlying_random_calls`, each with 0 external hits, about 70 lines. The critic's "holds" was wrong and the audit inherited it.
  - `decision/score_parts.py`: FAILS as mechanical. It is in v15 R08.in's write set (v15:144, :511, a MOVER track). Removing it changes the exported `engine/engine_params/sim_params.json` (`:311` names the file). `test_voices.py:5` uses it as its falsifier for "a voice is steering". It is plan-owned; leave it to R08.in.
  - `systems/mass_battle/sim/test_persubunit_stress.py`: FAILS. `registers/handoffs/HANDOFF_MB.md:8` names it the HAND-RUN instrument for the MB lane's open defects (D19). It is not dead.
  - `tools/pathres.py` "CLI-only half": FAILS as mechanical. `.claude/commands/currency.md:28` (Layer 0) tells agents to run `python tools/pathres.py` (D20). Removing the CLI changes a Layer-0 instruction.
  - `conftest.py` `generated_layer` block: correct, but already plan-owned (S-R05.03 "with `conftest._build_the_layer`"; R05.del lists `conftest.py`) (D17). Mislabelled "not yet in the plan". `ci_checks_registry.yaml:384` still says the census builder is "run on demand by the generated_layer fixture" (D12); that row must be edited in the same commit.
  - `golden_element_parity.json`: no glob reader; STANDS. `vocab_store` and its set: they appear only on exemption lists (`ci_naming_check.py:94-104`, `validate_ed_citations.py:108-115`), which become dangling but harmless; STANDS.
  - The vector-audit pieces overlap Q3 (below).
- result: split WP4 into WP4a (`registry.py`, `build_*`, `vocab_store`, `golden_element_parity.json`, `reverse_pair_symmetry`, the `_draw_stream` dead functions, about 70 lines, with the bridge-test and registry-row edits named) and drop `score_parts`, `test_persubunit_stress` and the `pathres` CLI. The line figure falls by about 0.8k to 1.0k.

### WP5 (small dead code in game code) — WEAKENED
- attack: `answers_first` and `BandExtension` (if the latter is meant) are S-R05.03 items. The mass-battle items cannot be observed by H (D23). L09a-01 needs edits to the golden-modes check (the audit says so).
- result: keep the "needs-differential-run" class, but the control must be a run that reaches mass battle (see the H finding). Remove the plan items.

### WP6 (test helpers out of test files) — STANDS
- attacks that failed: no `from .test_x import test_*` or star import between tests (D, WP2 point 4); the C control is appropriate. A note: helper `_*.py` files fall outside lane placement, so `tests_for_diff` will route edits to them to the full gates.

### WP7, WP8 — STANDS
- WP7: X per exporter catches byte changes to engine_params. WP8: the audit already fences the parser merge in the blocking gate.

### WP10 (split the largest files) — WEAKENED
- attack: there are **63** `monkeypatch.setattr` sites on `world_q` in 26 files once the aliases `Q` and `W` and string targets are counted (AST scan, D21), not 41 in 22. The audit's grep misses the aliases. Source-scan tests have the same silent mode the audit names for monkeypatches. A negative assertion such as `"_rehome" not in _code_only(getsource(SeasonDriver.deliberate))` (test_season_shape.py:2794), `"lie_offered" not in getsource(resolvable_verbs)` (test_cr27_lie.py:180) or `'orient_deg' not in src` (test_combat_invariants.py:1118) stays green but stops observing anything once the code moves to a new function. Positive scans, such as `"ledgers.evict_over_cap(" in … witness` (test_season_shape.py:315), fail loudly under WP12. The split targets (`world_q`, `sigma`, `gate`, `rosters`) are all in v15 write sets (36 v15 lines name them), which the audit does acknowledge.
- result: use 63 sites, and add a sweep of the negative source scans to Appendix B's falsifier for WP10 and WP12.

### WP11, WP12 — STANDS (the class is right); the control must change per the H finding
### WP13 — WEAKENED: `hole_register.yaml` prose is the second copy of rulings that WP9 would remove (see WP9); the same ruling-text rule applies.
### WP14 — see Q1.

### Q1 (six shipped-off arms) — FAILS the five tests
- strongest form: none of the six is named in v15; CLAUDE.md section 0.2 needs a justification to ship on; turning one on changes the game, so Jordan decides.
- attack: Test 1 (superseded): v15 drops "B98 as a batch" in favour of "each flip sits with its mechanism" (v15:178), and v15 section 1.2 pt 5 (:38) deletes any setting still off "in S-R05's closing deletion group unless a slice admits its holder first". Test 3 (a design document): for `crisis_arm`, `fixtures.py:1704` records "A-24 rules that `drawn` ships; it ships once `crisis_obstacle` is calibrated" (D18). That is a ruling, and the open work is a calibration, not a decision. Each of the other five carries a `[JUSTIFIED: hole_register H-nnn]` row that states its source's proposal (for example H-468, "the source proposes `on`").
- result: drop Q1 as a question. Route the six to S-R05's closing deletion group under v15 section 1.2 pt 5, with A-24 named for `crisis_arm`. Escalate only an arm whose hole row gives no source and whose two options lead to materially different games, and only if one remains after that reading.

### Q2 (`BandExtension`) — FAILS
- attack: S-R05.03 (v15:457) lists `BandExtension` among the dead code it deletes (D16). Test 1 answers it: the plan decided.
- result: delete Q2. Also take L04-03's 130 lines out of the confirmed floor.

### Q3 (`skills/valoria-vector-audit`) — FAILS as an escalation; the figure double-counts
- attack: whether a process instrument stays is not "two defensible options that lead to materially different games" (CLAUDE.md section 0). Section 0.1 pt 5 already answers it: an artifact load-bearing only on process is deleted, or its defect is accepted and nothing is written. Test 5 decides it, and CLAUDE.md section 9 can be edited in the same commit. The "1.8k more" equals L12-03's own figure (`ripple_audit` 632 + `workbench` 544 + `formula_audit` 649 = 1,825; D30), and WP4 already counts 632 to 1,386 of it.
- result: drop Q3. If the user's scope includes it, decide it under test 5 and count each line once.

### D9, D10, section 5, section 4 — STANDS (D9 and D10 not re-run; no attack found)

## Omissions (ledger ids and patterns missed)
- **The pin estate is 11 of 13 red** (D24). The audit treats W15 as the one stale pin (D5, section 9 item 4). Because CI deselects `shipped_pin`, the game currently has no live seeded-output observer beyond the m1 probe, and that probe cannot see battles or realm building (D23). For the stated goal of streamlining without changing behaviour, this is the most consequential fact in the tree, and the audit does not state it.
- **The write path's closure route skips the no-op check** (`world.py:1442-1457` docstring: "the closure path does not apply it"). I confirmed that the direct dict writes in `loop/` (`census.py:101`, `effects_governance.py:283`, `effects_founding.py:315`) all run inside `World.write` closures (`census.py:89-90`; `perform` at effects_governance.py:281/291). The "single write path" claim therefore holds (D29), but no lane or the audit records that the closure route has a weaker gate than the `Change` route. Worth one line, not a package.
- **v15 file ownership in general.** The audit cites v15 section 1.4 for WP10 only. WP3, WP4, WP5 and WP9 also touch owned files (`loops.py`, `score_parts.py`, `fixtures.py`, `gate.py`, `conftest.py`).
- `HANDOFF_MB.md:8` (an open lane handoff) is not consulted. It records D2, the pin reds and the hand-run instrument.

## Overreach
- WP4's `pathres` CLI removal edits a Layer-0 instruction (`/currency`) through a "safe-mechanical" package.
- WP9's pilot on `gate.py` and `fixtures.py` collides with v15 P11 (do not stage a file another track edits).
- Three Jordan questions all fail §0's tests. This is the pattern §0 calls a parking space.
- R-7 is presented as reproduced, but the regex it quotes returns 20 files, including a shipping-gate test that names the file.

## Priority changes
1. Before any package: settle control H. Use a run that reaches battles and realm building, and diff hash values, not the set of failures. Without that, WP5 and WP10 to WP13 have no working control.
2. WP1 as is (D1 with a mass-battle control). Then WP2 restricted to `ruff --fix`. Then WP4a. Then WP7 and WP8.
3. WP3 and the plan-owned parts of WP4 and WP5 leave the audit's list and go to the v15 rows that own them.
4. WP9: pilot on a file no track owns. Ruling text stays.
5. The audit gives too little weight to the high-consequence core: the gate, the write path and determinism are listed as "held up", mostly UNVERIFIED by the author, while 11 red pins and the probe's blind spots go unmentioned. My checks support determinism and the write path (D22, D29); the pins do not support the gate.

## Calibration problems
- "[CONFIDENCE high] Whole-file dead-code claims … (WP3, most of WP4)": two of those whole-file claims are wrong (`loops.py` as a deletion, `test_persubunit_stress`), one range is wrong (`_draw_stream`), one is plan-owned (`score_parts`), and one reproduced claim is false (R-7). Medium at best.
- "Quick wins that cannot move a seeded hash: … WP3, WP4": true for the hash, but WP3 and WP4 each turn a shipping-gate test red unless an unnamed edit lands with them (bridge AUTHORED_PARSERS, the m1 stub row). "Cannot move a hash" is not the same as "safe".
- The appendix's "20 of 20 ledger spot-checks held" sits beside an inherited critic error (L15a-03). Spot checks that open the file the ledger names do not test the range the ledger states.
- R-29 (41 sites) undercounts by 22 because of aliasing.

## Independent data points (command → result)
1. `git log --oneline -1` → `63bd822`.
2. `grep -n ScheduleWakeup .claude/settings.json` → no match (R-36 holds).
3. `sed -n 8,10p modules/mass_battle/orderofbattle.py`; `grep -n "math\." …` → line 9 `import math` is docstring text; `:396 math.floor` (R-1 holds).
4. `python tools/export_mb_contact.py --check` → REFUSED stale fingerprint 32c4cee2531c vs e3394cacb70c, exit 1 (R-2 holds).
5. `(cd /tmp && python …/ci_register_size_check.py)` → 31 `SKIP … not present`, `Checked 0 files.`, exit 0 (R-5 holds; SKIP lines omitted by the audit).
6. `sed -n 185,200p tools/valoria_local.py` → `if not os.path.exists(path): continue` (R-24 holds).
7. `ruff check --isolated --select F401,F841,F811 … --statistics` → 354/35/25 = 414, 326 fixable (R-28 holds).
8. `ruff … F401 engine/season modules --exclude tests` → 99 hits; 44 in `decision/`, `manifest/`, `seam/__init__.py` (16/16/12), not auto-fixable; `boot/chooser.py:11` imports `make_chooser` from the package.
9. Python scan of 26 `module_contracts.yaml` targets against F401 output → 0 flagged.
10. AST scan of 100 pytest fixtures against auto-fixable F401 → 0.
11. R-7's regex, `grep -rlE` → 20 files, including `tests/valoria/test_engine_params_bridge.py` (`:87` definitions_store, `:90` registry.py, `:105` build_engine_atlas; `:270-272` fails on a gone parser).
12. `sed -n 378,395p references/ci_checks_registry.yaml` → `build_identifier_census` row: "run on demand by the `generated_layer` fixture".
13. `grep -n` in `_draw_stream.py` → `RecordingRandom` :126, patch loop :178-179, `RecordingRandom.u = _counted_u` :190; `test_combat_duel_terms.py:29` imports DS; five other functions have 0 external hits.
14. `grep -n score_parts` → v15:144 and :511 (R08.in write set); `sim_params.json:311`; `test_voices.py:5` and `test_self_knowledge.py:24`.
15. v15:127 (R01.motion write set includes `harness/loops.py`); v15:322 (B11F2 "the loops as rows … shipped on or deleted at the close"); v15:139 and :457 do not list `loops.py`.
16. v15:457 S-R05.03 lists `BandExtension`, `answers_first` and "stubwire.py with m1_acceptance's stub row".
17. v15:457 "`tools/definitions_store.py` with `conftest._build_the_layer`"; v15:139 R05.del lists `conftest.py`.
18. `fixtures.py:1704` "A-24 rules that `drawn` ships … the flip is B98's"; v15:178 "B98 as a batch: dropped: each flip sits with its mechanism"; v15:38 section 1.2 pt 5.
19. `registers/handoffs/HANDOFF_MB.md:8` "HAND-RUN, in no gate: `PYTHONPATH=. python systems/mass_battle/sim/test_persubunit_stress.py`"; it also lists the season hash pins and `test_export_mb_contact.py` as carried reds.
20. `.claude/commands/currency.md:28` "resolves through `references/restructure_ledger.md` via `python tools/pathres.py`"; `pathres.py:638` `__main__`.
21. AST scan for `setattr` on `world_q` under any alias or string → 63 sites in 26 files (R-29: 41 in 22).
22. `PYTHONHASHSEED={0,1,2,random} headless.run(seasons=2, seed=20260819)` → `9d1f72abcf894bea2170aa27563beb11`, 172 events, all four the same.
23. cProfile of `headless.run(seasons=1, seed=20260819)` → `run_battle` 0, `fight`/`engagement` 0, `build_realm` 0, `orderofbattle` functions 0; `witness` 5, `matter` 1, `EventLog.append` 77.
24. `pytest engine/season/tests -m shipped_pin -n 4` → 13 collected, **11 failed, 2 passed** in 65.5 s.
25. `ls .git/shallow; git rev-list --count HEAD` → shallow clone, 123 commits.
26. Scan of Jordan `*"…"*` quotes in non-test game code → 48 distinct; 16 absent from registers/references/canon; 9 absent from every yaml/json/md there; the `gate.py:608` quote exists only in `gate.py` and `hole_register.yaml`.
27. `grep -c` in v15 → `fixtures.py` 53 lines, `gate.py` 11 lines; `:370` R04.c2 owns `state/gate.py`.
28. Ledger LIVE, game-code, kind-C rows → sum 2,021; top items L07a-01 550, L07a-02 185, L06b-01 150-250, L03-04 140, L04-03 130, L06a-02 75.
29. `census.py:89-90` `w.write("exists", token, lambda …: _individuate(…))`; `effects_governance.py:281-291` passes `perform` to the write; `world.py:1430` `write(self, thing, token, apply, …)`, whose docstring says the closure path skips the no-op check.
30. `wc -l skills/valoria-vector-audit/scripts/*.py` → 6,073 total; ripple 632 + workbench 544 + formula 649 = 1,825.
31. `pytest -m shipped_pin --collect-only` → 13 of 3,658 tests.
32. `grep __doc__` in `engine/season/harness` → 10 CLIs build `--help` from `__doc__`; `obligee_report.py:167` parses `USAGE:` from its docstring.
33. `python tools/m1_acceptance.py --summary` → stub row PASS (depends on `stubwire`), determinism PASS `981c514e7a3a…`, nine requirements 3 of 9, invariants 0; verdict NOT MET.
