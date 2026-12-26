### 2026-12-24T06:19:00.767Z
TASK (start): Repository /home/user/ttrpg. Review a proposed workplan part before it is adopted and built by parallel Sonnet sessions: workplans/valoria_workplan_v17_part5.md (instruments and repairs), under the head workplans/valoria_workplan_v17.md. Sources: proposals/2026-12-24-coordination/04_operations.md, 03_planning_inputs.md, engine/season/requirements.yaml, CLAUDE.md, proposals/2026-12-24-coordination/claims.md (what is already running).

This is one review round; there will be no second. Check: each card is real work with a file:line or command behind it; none duplicates a running session or a card in parts 2, 3 or 4; no card builds a guard over process (CLAUDE.md §0.1 pt 5); "waits on" is right; a Sonnet session would not have to decide anything for itself; the part agrees with the head (the head has no longer any exception for recording a stored result early, and its queue numbers moved down by one). Report only observed defects, worst first, each with file:line and exact replacement text. Say for each card whether it can start now. Final message under 50 lines.

REPORT:
{"message": "**Verdict: adopt after the edits below.** P5 is part 5, HEAD is the head. I read files only and ran nothing, so figures marked [RAN] are unconfirmed. No card builds a guard over process.

**Defects, worst first**

1. **RUN-2 duplicates a running session.** P5:298-305 says to take it before S2 opens. S2 is PROMPTED, already running (claims.md:29), and its card already traces one such person itself (part 2:108). Delete P5:298-305. Add to §9: `| Tracing why no act cites its prompt (H-1596 (1)) | PROMPTED is running and its card does this trace |`. In part 2:106 delete `; part 5's RUN-2, if it has reported`. In part 2:108 replace `If RUN-2 has not reported, trace` with `Trace`.
2. **INST-1 could wrongly turn R-05.c to \"holds\".** The condition is \"no built-out verb has a band that writes nothing\" (requirements.yaml:664-667). `assign_troops` says \"A failed draw writes nothing\" (verb_table.yaml:3316). Leaving out the build's acts gives a 0 and leaves that band as it is. Replace P5:176 `The coordinator records the new reading against R-05.c.` with `The coordinator records both figures (play, build) against R-05.c and leaves it \"no\": the lost band of these verbs still writes nothing (verb_table.yaml, assign_troops writes_note).` In P5:52 replace `INST-1: at this horizon all of them are from building the world, not from play` with `INST-1 separates build from play; it does not meet the condition`.
3. **INST-3's check cannot run as written.** P5:207 wants the planted test read \"through the same function\".
   - That test uses throwaway drivers, never logs the `move`, and never calls the chooser (test_b23_10_12_c4_05_leave.py:194-211; test_march.py:79-88).
   - `fought_fields` reads only `w.log` and `d.act_of` (aperture.py:312-320, 615-634), so `left` reads 0 and `offered` has no source.
   - Replace P5:207's first sentence with: `**Wrong if.** Pass the collected offers in as an argument, {(tick, person id): place}. Replay the planted world of the test above with ONE SeasonDriver d for both folds: extend w.log with each fold's Events, set d.act_of[e.id] = move for the hand-folded move, and collect the offers from withdrawals between the folds. fought_fields(w, d, attempts(w, 1), offers) must read offered 2, left 1.`
4. **PINS keeps the exception the head dropped.** HEAD:230-231 leaves such a result red until its group closes. Delete P5:145.
5. **READ-2 cannot decide three conditions with its five commands.**
   - R-04.c4 also needs `test_field_scene.py` green (requirements.yaml:524). R-04.c5 needs the decider and grid tests (:545-546, :554). Add to the table after P5:97: `| 6 | pytest -q engine/season/tests/test_field_scene.py engine/season/tests/test_squad_field.py tests/valoria/test_army_battle.py | the test halves of R-04.c4 and R-04.c5 |`. Then change \"five commands\" to \"six\" at P5:267 and `Rows 4 and 5` to `Rows 4 to 6` at P5:100.
   - R-08.a also covers ties in the corpus run (requirements.yaml:893-899), and `decision_spread` last read `tie 0` (:907-908), so row 2 alone can pass on nothing. Add to P5:94: `; R-08.a holds only if corpus ties are read too. With no tie printed, report \"unread\", not \"holds\"`.
   - The base run has no L3 line. Add to P5:99: `On this sha row 2 prints no tied scores (L3 is not in it): report \"not printed\".`
6. **Wrong queue numbers.** P5:280 `Last in the queue (head §6 item 7)` becomes `Head §6 item 6`. P5:323 `item 9` becomes `item 8`. P5:324 `item 4` becomes `item 3`.
7. **The head still queues work this part says is done or needs Jordan.**
   - HEAD:257 orders fresh traces that P5:46 and P5:324 forbid. Replace it with: `3. Requirement conditions 4.a, 4.c2 and 4.c5: already traced; what is left is part 3's cards. 4.c4: part 5's INST-3.`
   - HEAD:261 becomes: `7. Part 5's FIX-1. The other recorded mass-battle red goes to Jordan (part 5 §9).`
   - If P5:323's suggestion is taken, also delete HEAD:262.
8. **INST-5 leaves the builder to design where the saved value lives.** It bars `choose.py` and anything outliving `choose`. The per-person object is `_BelievedQuery`, made by `believed_odds_query` (sigma.py:2165-2172), and it is not in the write set. Add to P5:239: `; believed_odds_query and _BelievedQuery, which hold the value for that one person's View`. P5:233-234 also omits that L1 already holds `practice` and `odds_of` (claims.md:16). Replace `L1 holds other parts of what lies under it (` with `L1 is already working on practice, odds_of and what lies under them (`.
9. **The INST order contradicts itself.** P5:153 says \"in this order, one pull request each\"; P5:156 says three items do not wait; P5:186 makes INST-2 two commits, the second waiting on INST-1. Replace `One session, in this order, one pull request each.` with `One session. Order: INST-2a (foreign_kinds), INST-4, then after L3 INST-1, INST-2b (the aperture half), INST-3; INST-5 after L1. One pull request each, INST-2a and 2b separately.`
10. **INST-1 overstates its reach.** `foreign_kinds(w)` and `unrowed_acts(w)` read the whole act store, not `rows` (aperture.py:737-738; corpus_run.py:1525-1545). Replace P5:164 `so every count below them is of play alone` with `so every count taken from them is of play alone; FOREIGN and UNROWED still include the build, and their legend lines say so`.
11. **READ-1's commands mislead.**
    - Copied as printed, `awk 'NR%4==k'` leaves `k` unset, so it always gives list 0. At P5:67 write `awk -v k=0 'NR%4==k'`, then k=1, 2, 3. Do the same at P5:266.
    - The count check at P5:81 ignores skips, expected failures and the marker filter. Write: `A run whose passed, failed, skipped, xfailed, xpassed and error counts do not sum to the selected count of pytest --collect-only -q with the same list and the same -m did not happen.`
12. **INST-4 names a comment that is not there.** `site_band_pool_scale` has no `[JUSTIFIED: ...]` (fixtures.py:860-864). Add to P5:222-223: `site_band_pool_scale has none: add one beside its [ASSUMPTION ...] line.`
13. **Stale lists and names.** P5:22-24 omits B1, X, NAM-1, PAR-1, REA-1, DTH-1, PROMPTED, ARCH, SPANS, HARDSHIP and DAYS-DATA (claims.md:23-33): add them. P5:33 `part 2's SPANS` becomes `the merge of SPANS/1, already running`. P5:49 `W-challenge` becomes `WAR/1`.

**Can it start now?**

| card | start |
|---|---|
| READ-1 | no: waits for the repair sessions (correct) |
| READ-2 | base run, rows 1 to 3: yes. The rest when the coordinator sends a sha; it has no timer for \"16:00\" or \"22:00\" |
| PINS | no: needs a closed group (correct) |
| INST-1 | no: L3 |
| INST-2 | `foreign_kinds` yes; the `aperture` half after INST-1 |
| INST-3 | no: L3 and INST-1; needs fix 3 |
| INST-4 | yes, once its three ids are in the brief |
| INST-5 | no: L1 and a new profile; needs fix 8 |
| FIX-1 | yes |
| RUN-1 | no: group 2 |
| RUN-2 | drop |
| RUN-3 | no: COURTS |
| FINAL-1 to 6 | no: 04:00 |

**Checked and held:** the twelve unmet conditions; no `site:` names INST-4's three settings; FIX-1's cause (`set_morale` owns the write, units.py:761-775); RUN-1's four settings and flags; PINS' 13 worlds; ownership against parts 2 to 4, apart from RUN-2.
**Not checked:** RUN-3's `--type` names, the 351 file count, H-1525's \"9 of 143\", and every timing.
"}