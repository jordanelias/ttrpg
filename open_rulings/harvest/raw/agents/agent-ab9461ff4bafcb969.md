### 2026-12-24T05:59:11.111Z
TASK (start): Repository /home/user/ttrpg. Review, for accuracy, a proposed workplan before it is adopted and built by parallel sessions: workplans/valoria_workplan_v17.md (head) and workplans/valoria_workplan_v17_part2.md (time tracks). Its sources: proposals/2026-12-24-coordination/00_register.md (Jordan's words verbatim), 04_operations.md, 10_decisions.md, 11_time.md, 07_days_season_map.md, and CLAUDE.md.

This is one review round; there will be no second. Open every file::function and every ruling a card cites. Check that nothing called ruled is only a session's own call; that each "today" claim about the code is true in this tree; that no two cards write the same function; that each "waits on" is right; that nothing contradicts CLAUDE.md or Jordan's words. Report only observed defects, each with the file:line, what is wrong, and the exact replacement text or edit that fixes it, worst first. If a part holds, say so. Your final message is the findings, under 60 lines.

REPORT:
{"message": "ACCURACY REVIEW of workplan v17: head + part 2, checked against the tree. Parts 4 and 5 were opened only for collisions.
P2, P4, P5 = `workplans/valoria_workplan_v17_part2/4/5.md`; HEAD = `workplans/valoria_workplan_v17.md`. Worst first.

**A. Contradicts a ruling**
1. HEAD:221-222 (\"One exception … PINS record it at once\") breaks CLAUDE.md §2: \"A plan may re-pin only after a GROUP of batches has closed, never inside an item, a .99 or one batch's close\" (RULED, 2026-12-14; binds plans after v14). HEAD:111 check 4 creates the pressure, because a designed move is not red on `base:`.
   - HEAD:221-222, replace the exception with: \"A stored result that a session's own suite reads is listed under `failing:` with its mover, and stays red until its group closes.\"
   - HEAD:111, append: \"or is a stored result whose mover this item names under `hash:`.\"
   - P5:145, delete the \"exception in head §5.2\" line.
2. P2:245 (SPANS/5): `realm_ending` will not end the game for everyone. `harness/scenarios.py:117` returns `None` whenever the seat has a living continuation, and the run plays on (`tests/test_play_surface.py:362-370` pins that). R28 says the game ends for certain; `11_time.md` J5's default is \"It ends for everyone\".
   - Add to Build: \"`realm_ending` no longer asks `has_continuation`; a reached victory row ends the run for every seat.\"
   - Add to \"Wrong if\": \"or a seat with a living continuation plays on after it.\"

**B. Two cards, one function or fact**
3. `dearth` has two owners and two meanings. P2:181-182 (HARDSHIP/1) adds the `ERA_CONDITION_READERS` row as realm-wide hunger (half / a quarter of settlements). P4:351-354 (DTH-1) registers `dearth` in the same table as a failed harvest plus low stores at one place, and says part 2 \"writes no second\".
   - P4:354, replace \"Register it as `dearth` in `ERA_CONDITION_READERS` … it writes no second.\" with: \"Do not register it there: part 2's HARDSHIP/1 owns the `dearth` row. This reader serves OCC-1's `dearth` occasion only.\"
   - `20_reconciled.md` should confirm this; the exact split is my proposal.
4. The era rule is both a card and a queue item. HEAD:248 (§6 item 3) queues \"the eras cut as ruled\" after SPANS; P2:197-218 schedules the same work as SPANS/3. P2:6 says the head wins, which would un-schedule the card. CLAUDE.md §2: no item sits in both.
   - Delete HEAD:248 and renumber. Then fix P5's references to §6 items 4, 7 and 9 (P5:280, 323, 324).
5. `management_orders` is deleted twice: P2:305 (M.B3, on the spine) and P4:379 (ORD-1, on `main`). On `main`, `loop/deliberate.py:170`, `decision/choose.py:1362` and `state/carriers.py:750` still read `rosters.MANAGEMENT_ORDERS`, so ORD-1's deletion breaks them.
   - Cut the sentence \"Delete `rosters.yaml: management_orders` and its loader in the same pull request.\" from P4:379, and the matching words at P4:86.
6. P2:55-61, the shared-function table, omits functions that part 2 cards edit and the head gives to others. Add rows:
   - `world_q.py::_war_*`, `_occupation_*` | WAR | SPANS/1, ACCORD
   - `decision/choose.py::aim_term` | CHOOSE | S9
   - `data/requires.py`, `loop/effects_combat.py`, `world_q.py` war functions, on the spine only | REFUSE; WAR | M.D7

**C. The head's track table (§5) is wrong**
7. HEAD:192-193 say PEOPLE and EVENTS wait on \"nothing\". `COORD/claims.md:24` has session X holding `data/files.py` and the family loaders (\"content tracks wait on it\"), and P4:58-74 make most of their cards wait on X.
   - Set both cells to \"X, except NAM-1 and PAR-1 (part 4 §2)\".
   - HEAD:196, replace \"L1 to L8, and the six repair sessions\" with \"L1 to L6, L8, B1, X, and the six repair sessions\". L7 was a subagent; B1 and X are missing.
8. HEAD:179 calls SPANS \"readers only, no effect on play\". P2:142-253 has it rewrite the eras, `strife_in_force` (which courts read) and the ending. Replace with: \"L8's module; `harness/chronicle.py`, `arc.py`, `strife.py`; the era, trouble and ending functions of `world_q.py`\".
9. PROMPTED, ARCH and HARDSHIP (P2:25-29) have no row in §5, yet HEAD:8 tells a session to read \"your row in §5\". Add three rows, or change HEAD:8 to \"your row in §5 (part 2 sessions: part 2 §1)\".

**D. A session's call labelled as Jordan's**
10. P2:210: \"seasons a trouble must last to end a peace (2, R29) and quiet seasons (2, R28)\". R29 is about a **war**; extending it to any major trouble is \"our call\" (`11_time.md` S4). R28's two seasons is recorded as [ASSUMPTION] (`01_rulings.md`, R28).
   - Replace with: \"seasons a major trouble must last to end a peace (2; R29 for a war, any other trouble is our call) and quiet seasons (2, `[ASSUMPTION; Jordan to correct]`, shown with R28).\"
   - P2:239, after \"two seasons have passed\" add \"(the assumption R28 was shown with)\".
11. J numbers collide. HEAD §8 and `11_time.md` §6 both use J1-J5 for different questions. P2:245 \"until J5 is answered\" reads as the head's war-declaration question; P2:119 \"(J1, J6)\" and P2:248 \"J4\" are also ambiguous.
   - Write `11_time J5`, `11_time J1, head J6`, `11_time J4`. Add to P2 §2: \"A bare J number is the head's.\"

**E. Write sets too small: following the card ends in `STOPPED`**
12. P2:96 (PROMPTED): the occasion ids are put into `causes` in `loop/resolve.py::_act_events` (:2030), not in `_fold`, and `_act_events` is not listed. Add \"`loop/resolve.py::_act_events`, the one line that sets it\". P2:92, change \"The fold sets it\" to \"`_act_events` sets it\".
13. P2:184 (HARDSHIP/1): giving `dearth` a reader breaks `tests/test_strife_flows.py:1321`, which asserts the unread conditions are exactly `{\"schism\", \"dearth\"}`. The kind roster is also unnamed. Add that assertion (it becomes `{\"schism\"}`), and name the roster: `rosters.yaml: logged_kinds`.
14. P2:247-248 (SPANS/5): \"the two ending tests\" are three (`tests/test_play_surface.py:347`, `:447`, `:474`), four with item 2's `:362`. `tests/test_scenarios_runner.py:89` also asserts `realm_fallen`. List all five.
15. P2:212-213 (SPANS/3): `telling.yaml: era_names` is keyed `(standing, condition, regard)` and loaded and read in `harness/chronicle.py` (:474-495). Rows named peace, war and change need that loader and `era_name`. Add both to \"May write\".

**F. The adopting commit**
16. HEAD §10 omits `10_decisions.md` C14: `ED-IN-0518` (recording R1-R29) is written before the plan cites any R number, and `ED-IN-0516` is flipped to ruled. The plan cites R numbers throughout. Add: \"7. `ED-IN-0518` recording R1 to R29, agreed with #769's session; `ED-IN-0516` updated per C14.\"
17. `_part3`, `12a`-`12c` and `20_reconciled.md` are not on disk. So the ten verb tracks' \"waits on\" cells, every \"one function claimed twice\" answer, and check 7 (HEAD:115) cannot be verified. Do not adopt until part 3 exists, or mark those tracks \"not ready\" (HEAD:215).

**Checked and holds**
- Jordan's five quotes match `00_register.md`; 23:59 PST = 07:59 UTC. `ED-IN-0502` says a full close and a PR for every session; `ED-IN-0515` matches HEAD:278.
- Id blocks: every lane starts above `next_free` and skips the ids taken on branches; hole blocks are disjoint from 1702.
- §7's reds match `v16_part3:85`. `boot/realm.py:2544` does import `harness/`.
- Every existing function I searched for that head §5 and part 2 name exists. The reach table covers the 75 verbs in `verb_table.yaml`.
- True today: a change of ruler cuts an era; the ending is rolled; no shipped row uses `site_band`; `strife_in_force` reads the whole era; `open_referents` counts any restraint; `_eff_determine` does not hold back an adjourned disposal; H-1596's 37/33 to 0/1; `aggrieved` 2.0, `field` 6; `driver.py` needs no edit for SPANS/5.
- Part 2's order (S and M rows) matches `11_time.md` §5. The one difference, M.C written before ARCH merges, is stated and safe. Holding the spine for J6 is consistent with R14.

**Not checked:** rulings and part 12 on unmerged branches (seen only through the collations); `H-*` rows other than H-1596; anything needing a run. I have no execution tools.
"}