# Receipt — author B (part 2 tables + INFRA), v14 adoption

Nothing committed, nothing staged. Spawned 0 agents: the files are small enough for one reader. Tests written: none (no lane test fits a table or ledger edit). pytest not run: no test file reads what I touched at runtime (`grep -rl` over tests/valoria, engine/season/tests, engine/tests finds only comments naming these files).

## FIRST: where I departed from the brief's letter — your call
1. **SC and MB ids.** f5 D says to file at next_free (SC 55, MB 102), "whichever files first takes the number". But v13's plan text names those numbers explicitly: ED-SC-0055 = J-10 / B45.04 (p35 :34, :156, :200, :248, :273, :311, :335; v13_part5 :32; the head at :335, :600, :674) and ED-MB-0102 = B19.72's grid row (p26 :46, p27 :46, p27c :27, :29; the head at :529, :542; v13_part6 :24). The ratified ED-IN-0406 row also says "J-10 (ED-SC-0055, raised by B45.04)". f5's premise that those items take the numbers "at next_free" is false. Taking 55 and 102 would quietly point about 20 live citations at the wrong rows. So I filed **pardon as ED-SC-0056** and **ration as ED-MB-0103**, recorded 0055 and 0102 as RESERVED in IDR (the same form as IN 0403/0404), and set next_free to **SC 57, MB 104**. Reverting is cheap: renumber one ledger row and one IDR line each, then re-word the plan cites above.
2. **v12_part10.** I confirmed it holds no `## Batch` heading and wrote its FORK row (`FORK:f22bdda1f`, main's tip, which carries the file). **I did not delete the file**, because it is outside my list. You need to run `git rm workplans/valoria_master_workplan_v12_part10.md`. Until then `pathres resolve` reads it as LIVE (the exact row via `load_alias_map()` already reads FORK).
3. **Status of ED-IN-0407.** It follows ED-IN-0406's precedent: `ratified`, `needs_jordan: false`. But I have no verbatim adoption sentence from Jordan, so I set `confidence` to medium and the source says "as relayed". B48's part says its status is "PROPOSED ... ratified by the adopting PR's merge". If you hold his words, paste them into the source.

## Applied (file : hunk)
- **D-1** `workplans/valoria_master_workplan_v12_part2.md`:
  - §5 retitled to "v13's and v14's additions".
  - Table rows: +B48 (4+.99, 6.5 h, EQUAL) and +B49 (9+.99, 8.5 h, MOVER; the count is from f5, because `v14_part2.md` did not exist when I finished).
  - −B44w: replaced by a "dissolved" row, as the B46 row was done.
  - Rows re-counted from the parts as they stood at the end: B47 8+.99 (6.1), B42 13+.99 (8.1), B43 10+.99 (6.9), B44f 8+.99 (6.1, B44.09), B45 5+.99 (4.9, MOVER B45.01 and .05).
  - Gates column: B43 "B47" → none, plus B43.07's STOPS IF on B48; B47's reader is now B98.28 (B47.08).
  - §1.3: notes in the B25 and B98 cells. §2: B25's GATE count goes 6 → 5.
- **D-31** part2 §5's serial-edge paragraph is rewritten:
  - Removed: B47→B43 and B47→B44w.
  - Added: B48→B49; B48 → each roster-appending position (item-level); B49 → B98.07/.14/.42 and B43.04's after-reading.
  - Narrowed: B12c→B25 to B25.15.
  - Recorded: refill before vacate by lane order; f4 D-18 stands.
  - [ENTRY: f4's unread rows] checked: f4 has no row on P3b §2's other 19 candidates, so each is left as written and re-read at its batch's open (V1). The plan text says so.
- **D-12** part2 §4:
  - Rows 1, 10, 12, 14, 16, 23, 25, 26 → IN-BATCH in B49, with their B98 rows as POINTERs. Row 1's stale "B98.01 BLOCKED" is fixed (CHOOSER-056). Row 14 now reads −0.5 (CHOOSER-027).
  - Rows 8, 9, 51, 52 are re-anchored in the last column.
  - New "v14's changes to this table" paragraph re-counts the table (32 TARGETED / 61 BLOCKED / 15 IN-BATCH of 108) and notes that part 44 governs the A-114 and D-13 rows.
- **D-40 / E** (pointers):
  - `references/restructure_ledger.md`: two rows appended at the end, the MOVED row v13.md → v14.md and the FORK row for v12_part10.
  - `CURRENT.md`: the plan row points at v14 plus v14_part1/_part2, ED-IN-0407 and chapter 16; "Last reconciled" is 2026-12-06.
  - `references/lane_assignments.yaml`: the `source:` line is re-pointed.
  - `references/id_reservations.yaml`: next_free IN 408, FA 59, SC 57, MB 104. Allocation comments added. The 0406 comment gains a "MOVED to v14.md" note rather than a rewrite of its history.
  - Every `valoria_master_workplan_v13.md` mention in part2, _cont, _cont2 and _cont3 → v14.md (the v13 precedent).
- **Ledgers (section D)**:
  - IN: ED-IN-0407 (the adoption).
  - FA: ED-FA-0057 (ratified, `needs_jordan: false`, Jordan's words verbatim, supersedes ED-FA-0056 (B) only, (i) stands). ED-FA-0058 (peace route: proposed, needs_jordan).
  - SC: ED-SC-0056 (pardon: open, needs_jordan; cites B27.35).
  - MB: ED-MB-0103 (ration units and LF-2 provisioning: open, needs_jordan).
  - Each row uses its lane's key set; the code claims were opened at the owners (`_eff_pardon`, the predicates.py A-37 comment, the `give` requires text, `at_war`, `_eff_covenant`, `provision_input`, `REALM_SWEEP`).
  - ED-FA-0056's last row still reads `superseded_by: []`. The ED-SE-0052 precedent would append a "superseded in part" row; I left it, since the brief asked for one row.
- **Held table** `_cont2`: row 51 (B19.52 retired), row 70 (B98.13 → B49.07), §7's held-back paragraph gains a v14 note, and :567 gets a note on the retired handles.
- **Census per C.4** `_cont`: new §5.5 table covering CHOOSE/SPARTS, `questions_for`, `occasion_answers`, OPTS `opening_set`, EPI, FIX/HOLES. [ENTRY: part 2 census] resolved: the other CHOOSE editors are B11F2.11 (HELD), B28.36 and B38's three items.
- `_cont3`: row 285 (B11F1.06 retired) and §13.1 (B98.01 is now a POINTER).
- **Handoffs (Open rows)**: HANDOFF_IN "Ordered work" → v14; HANDOFF_PC P15 → v14.md; HANDOFF_MB B19 row drops B19.27 and B19.52 (retired; B20.23 and B20.08 carry them).

## Checks run
- `ci_naming_check` 0.
- `validate_ed_citations` 0 violations. It flagged OPEN_AS_BASIS once on a combined FA comment; I fixed it by splitting the comment into two lines.
- `currency_consistency_check` 0. `freshness_gate` passed (7 fresh).
- `pathres resolve` v13.md → v14.md, and v12.md chains through to v14.md.
- `broken_dependency_checker` exits 1, only on ED-MB-0016's `test_friction_cev.py` line, which the v13 adoption commit (13839fbd5) recorded as red on main too.

## Findings for you (observed, other authors' files)
- **B49.03 duplicates B38.06**: same `_stance_arm` "ABSENT: H-195 holder" marker, same intent (p40 :274-292). B38.06 carries `holder_gain`, and B98.70 is its setting. Two routes to one fact.
- **B11F2.11 (HELD, p32c :240)** plans a `Question.stakes` field filled by `_stamped`, plus a `flow_choice_gain` term in `score_terms`. That is a second Question field next to `Question.occasions`, and it uses the name D-4 forbids. f5 F lists `flow_stakes` as undesigned.
- Still owed in others' files:
  - p44_cont3 :76 `GATE: Batch B44w-wr-motive` (B99).
  - p26 :67, p26c :9, p27 :23/:81 still carry the B19.27 and B19.52 rows (D-30).
  - P1 still lists B47.06 as BUILD; the adoption does its work, per f5 E.
  - `valoria_master_workplan_v12_part2_appendix.md` :20 and about 50 more `valoria_master_workplan_v13.md` mentions in v12_part26..44 and v13_part1..5. The MOVED row resolves them; the v13 precedent re-pointed them all.
  - v13_part4 also cites "`valoria_master_workplan_v13.md` §3.B".
- Anchors I cite in the head, which the head author must provide: chapter 16 with its held-back table, §3 (D-22), §5, §6 (as D-13 rewrites it), §7 point 3, §10, §11 and §11.2, §12, §13, §14, and V13 §4 items 5(a) and (6). When I finished, the head had no chapter 16.
- ED numbers for the BLOCKED positions: B27.35 → ED-SC-0056. The peace position beside B23.16 → ED-FA-0058. The B22 positions → ED-MB-0103. Neither of those last two positions was written yet.
- Pre-existing, not from v14: P1 and P5 each carry two `STOP. Batch` rows (P1 the same at HEAD; P5's duplicated block, P3b §4).
