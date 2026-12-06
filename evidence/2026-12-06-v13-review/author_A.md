# author_A receipt — v14 head + B48 + B49

## Files
- `workplans/valoria_master_workplan_v13.md` → `workplans/valoria_master_workplan_v14.md` (`git mv`; the rename alone is staged; my edits are unstaged; nothing else added)
- NEW `workplans/valoria_master_workplan_v14_part1.md` (B48-occasion-carrier: B48.01–.03, B48.04 READING, B48.99; one boundary row)
- NEW `workplans/valoria_master_workplan_v14_part2.md` (B49-chooser-movers: B49.01–.08, B49.09 READING = HZ-A, B49.99; one boundary row)

## Applied, by decision (head hunks by section)
- D-1: title, Status (PROPOSED, adopted by `ED-IN-0407`, flipped at merge), Lane, Written-against, Parts, sections line; new chapter 16 (§16.0–§16.11); §5 rewritten (E-15 kept; the plan-wide figures and "What shortens the path" replaced); §6 rewritten; §8 rewritten (§8.1 lanes C.1, §8.2 DAG C.2, §8.3 waves + gate observables C.3/C.5, §8.4 hot files C.4, §8.5 milestones + THE NINE C.6/C.7, §8.6 held back, section D); §14 (+B48, +B49, B44w removed, waves wording); cut V13 §0, §3.4, §9 and V13 §4's simulation table + critical-chain paragraph.
- D-2 (head only): §9 U3 row (C3-L10 clause struck, superseded note; "where taken" column), V13 §3.2 second paragraph, V13 §5 single-owners bullet; §16.2 records the licence "as relayed" (the brief's words; verbatim not available to me).
- D-13: §3.A P10 exception (3) with ASSUMPTION/revert; §6; HZ-A/B/C/B99 in §6, §8.3, §16.5.
- D-15: V13 §2.1 B47 row, V13 §3.1 two rows, V13 §3.2 first paragraph, V13 §5 no-guard bullet, §16.4.
- D-29: M3 cell and the risk line (§8.5).
- D-31: V13 §4 (1), (2) rewritten; V13 §6 item 7 (B12c → B25 narrowed); §8.2.
- D-35: HZ-C in §6, §8.3, §16.6 (B98.99 row).
- D-40: §16.1, §16.10 (four live pointers named for re-pointing).
- D-10 → part 1; D-11 → part 2; D-3..D-9, D-14, D-38 written into B48/B49 positions; D-12 POINTERs named in part 2 and head §6/§16.6 (the p44 edits are not mine).

## Coherence edits beyond the lines the list names (so the head does not contradict itself)
§3.B "two seasons" row; P16 (1); "Short forms" (`EV`, `D-n`); §12 last line (ids pointer); §13 +occasion, +horizon reading, +walk test; M4 and M5 expected-reading cells (they said "every R-04 conjunct holds" / "all nine hold", contradicting C.6); V13 note on numbering, §2.1 net note, §2.2 B98.28 cell, §2.3 note, §3.3 R-04.a/R-04.c2 cells, §4 (4)/(5) clauses, §8 pointer; §14's stray blank line inside the table.

## SKIPPED / deviated (precondition failed or placement forced)
1. D-9 (a): `loop/deliberate.py::_inputs_fingerprint` does not exist at 419cce207 (`grep -rn fingerprint engine/season/loop engine/season/decision --include=*.py` → nothing; H-128 `unblocks:` "is GONE: B03.16 deleted it"). Written as B48.01 step 0 entry check; no edit, no test.
2. WT-2 is NOT a B48 gate: B48 adds no producer (f5 §B) and the heir occasion is B43.07's → WT-2 placed at B43.07 (FA author must carry it in v13 part 3).
3. WT-1's third control placed in B49.02 (needs the formation edit). WT-8 placed in B49.01 (orchestrator's part split) while B48.03 builds the shared scaler helper D-7 requires. WT-5/WT-6 run in B49.08 only if B11F1's need rows / B22's field estimate have merged, else they are those positions' gates (no new edge into IN).
4. D-1's part 2 table edits (+B48 +B49 −B44w, gates, serial edges, settings rows, stale "B98.01 BLOCKED") — not my file; head §8 says §8 governs until part 2 is re-derived.
5. Not written by me (not my files): the MOVED row, the part10 FORK row (precondition HOLDS: `grep -c '^## Batch'` → 0), the ledger rows, the live pointers. At my close the working tree already holds them, from sibling authors: restructure_ledger.md:3569 (MOVED, `ED-IN-0407`) and :3570 (part10 FORK); `ED-IN-0407`, `ED-FA-0057` (licence), `ED-FA-0058` (peace), `ED-SC-0056` (pardon; 0055 reserved), `ED-MB-0103` (ration; 0102 reserved); CURRENT.md, lane_assignments.yaml, HANDOFF_IN.md re-pointed. I then cited the FILED ids in the head (Status line → `ED-IN-0407`; §16.2 → `ED-FA-0057`; §16.11 all five; §12's line) — f4 D-7 bars a number only before filing. ⚠ `ED-IN-0407` reads `status: ratified` while the head reads PROPOSED until the merge flips it (v13's precedent was RATIFIED in the head too): the orchestrator decides which.
6. §11.2's "B98's 22 BLOCKED positions" count left as is; it goes stale once the p44 author re-anchors B98.25/.27/.29/.31.

## Assumptions taken (each marked in the text)
- B48.02: name refusal lives at `world_q` import, verb refusal in `choose.py` (AX-2); `occasion_answers` under `rosters:`.
- B48.03: at `occasion_steps` 0 the term is 0.0 whatever a row's `steps:` says; `VALENCE_STEP` (= |MEMBER_BAND|) used for f5's `MEMBER_BAND`.
- B49.02: `narrows: true` key on B48's roster rows (no verb names in code, no new roster). B49.03: the newest holder `holders_named` returns. B49.05: value-bearing = stance, fit, aim, duty (+pursuit, occasion already priced), not risk.
- HZ-B's carrier: the batch whose close completes the set runs it (orchestrator may decide otherwise).

## Only the orchestrator can decide
- PROPOSED vs RATIFIED in the head Status line (above); whether ~40 body parts citing `valoria_master_workplan_v13.md` are rewritten or left to the MOVED row (v13's adoption appears to have rewritten them).
- HZ-B carrier; the verbatim licence text for the FA row.

## Dangling mentions in OTHER files (git grep at my close; concurrent edits in flight)
B47.07: v13_part1 (4), v13_part3 (3), v12_part2 (2). B44.04/.05: v13_part4 (5/5), v13_part3 (1/1), v12_part2, v12_part29_cont (B44.04). B44w: v13_part4 (8), v13_part1 (4), v12_part2 (2), v12_part44 (1). B44.07: v13_part4 (7), v13_part1 (4), v12_part2 (2), v12_part44 + _cont (1 each). B11F1.06: v12_part29_cont (7), v12_part29 (1), v12_part2_cont3 (1). B19.52: v12_part27 (7), v12_part30 (5), v12_part2_cont2 (2), HANDOFF_MB (1). B19.27: v12_part30 (8), v12_part26/_cont (4/4), v12_part27/_cont (2/2), HANDOFF_MB (1). Ledger rows mentioning them are frozen history (not dangling).

## Entry checks written (my files)
B48.01 step 0 (fingerprint); B48.02 step 0 (D-6, each producer) + per-row `on:`; B48.03 shortfall-read window; B48.04 `run()` advances in place; B49 block: part 2 census for other `choose.py` editors; B49.03 Office detection; B49.05 o4 D4's form; B49.06 (b) own bands via the one odds query (else (b) STOPPED), (c) B28.06 state, (e) VIOLENT_OPPONENT_VERBS derivation, H-478 sweep; B49.09 `soak.ARMS`, ceilings, `--out` per-verb counts. Head: §8.2 candidate edges vs f4, §8.4 census, §8.3 HZ-A `--out`.

## Tests (specified in plan text only; none written or run as code)
All **game-state**, lane **season_loop**, suite `ch_season`: `test_occasion.py` WT-1, WT-3, WT-4 (B48.03); WT-8 (B49.01); three B49.02 tests; B49.03; B49.04; B49.05; WT-9 (B49.07); `test_risk_term.py` three (B49.06). WT-0, WT-7, WT-5, WT-6, WT-10 are readings, not kept tests. Build-verification checks are written into items as run-once-not-kept.

## Runs
`python tools/ci_naming_check.py` → pass. `python tools/validate_ed_citations.py` → 0 citation-integrity violations. Scratch table-column check over the three files → clean. Boundary rows: exactly one per batch handle (B48 in part 1, B49 in part 2; none in the head). No pytest run: no code edited, and no test or tool opens the head's path (grep). Fan-out: 0 agents spawned (one reader could hold the inputs).
