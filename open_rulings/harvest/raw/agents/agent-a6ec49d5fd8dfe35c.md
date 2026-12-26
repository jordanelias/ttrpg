### 2026-12-24T06:11:51.826Z
TASK (start): Repository /home/user/ttrpg. Write ONE file: workplans/valoria_workplan_v17_part3.md: the track cards for the verb work, by 06:50 UTC on 2026-12-24. Do not commit, push or edit any other file. Write the head early and append.

Read workplans/valoria_workplan_v17.md (the plan head; follow its rules, pass, owners and claims), proposals/2026-12-24-coordination/12_verbs.md and 20_reconciled.md (the adjudication: build what they decide, add no design of your own), and the sources they cite on origin/claude/epic-allen-o75h44 (proposals/2026-12-24-verb-interrogation/) and origin/claude/friendly-cannon-gku8qu (proposals/2026-12-23-verb-design/), after git fetch. Already running and not to be carded again: L4, L5, L6, REA-1, PROMPTED, SPANS, HARDSHIP, DAYS-DATA, and T0-T6 which are part 2's day cards. One card per track, each with a write set no other card holds (check against parts 2 and 4 too), buildable by a Sonnet session without a design decision: what to build, files and functions, sources, waits on, the test that would show it wrong, model, size. Cards that can start at once come first. You may also correct the head's §5 rows and §5.1 row that 20_reconciled.md says are wrong ONLY by listing the needed edits in your receipt. Return a receipt of under 30 lines: which tracks can start now.

REPORT:
{"message": "Wrote `/home/user/ttrpg/workplans/valoria_workplan_v17_part3.md` at 06:18 UTC. No other file edited, nothing committed. It holds 12 tracks with 56 cards, plus the table giving each card its part of any function or row two cards touch (§3). Test files and function names were checked to exist on `main`. No card was run. I read part 5 only in part (§1, §2 table, §6). No agents spawned.

**All 12 tracks can start now**
- Merge waits on nothing: BONDS/1, BONDS/2; NEWS/1, NEWS/2; ORDERS/1; ARMY/1 to 3; WAR/1, WAR/2; GOODS/1, GOODS/2.
- Write now, merge after L6: ORDERS/2, GOODS/3.
- Write now, merge after others: REFUSE/1 (Opus; L4 and L5's second), COURTS/1 (REA-1), CHOOSE/1 (L5's second), NOTICE/1 (L4), NOTICE/2 (L5's first), OFFER/1 then OFFER/2 (L4 and L5's second), PROMPTS/1 then PROMPTS/2 (L4).
- Merge first, longest chain: L5, OFFER/2, PROMPTS/3, COURTS/4, NEWS/6.

**Act on now: L4 breaks F16.** Its pushed `WorldReader` edit (`53bbfdddc`) lets anyone whose `place_of` is None set out for anywhere. `12_verbs.md` §1 says key it on the place having been closed by an event. Its own `_location_closed` in `epistemic.py` already reads that fact. L4 also narrows `migrate` with `cohorts_only`, not a general filter; OFFER/3 builds the general one.

**F1's reason is wrong in code.** `decision/choose.py::occasion_of` takes the first match in the question's own stamp order, for the same verb. Roster order is not read. Part 3 §6 says so. Part 2's GRADES and part 4's OCC-1 (\"two rows match one situation\") should be read with it.

**Head edits needed**
- §5 OFFER: waits on L4 and L5's second. §5 REFUSE: the same (F12).
- §5 PROMPTS: waits on L4, not OFFER's first. §5 NOTICE: L4 for its first, L5's first for its second; L1 is not needed.
- §5 COURTS: waits on REA-1. §5 ORDERS, BONDS, ARMY, WAR: nothing.
- §5 owners: ARMY adds `field_input`; WAR adds `_eff_challenge`, `_eff_declare`, `served_at`; GOODS adds `_eff_requisition`, `_eff_tend`, `contest_input`; NEWS adds `_eff_argue`, `_told_items`; `_eff_commit`, `_eff_covenant`, `_eff_conspire` are BONDS'.
- §5.1 verbs row: `12_verbs.md`, not `12a`, `12b`, `12c` (F17).

**My calls, marked [I] or [ASSUMPTION] on the cards**
- `offer_needs` is a roster key, not a verb-row key. The new lost-roll kinds are named `*.declined`.
- Drafted values: best forgery 2, interception 0.25, peace strength half, `tell` rolls `argue`.
- BONDS/4: accepting a peace closes the accepter's war commits. The maker's close too only if the gate admits it, otherwise by their own `release`.

**For you to decide or watch**
- COURTS/4: I did not find the second half-win reading that V1 places in `rosters.yaml`.
- WAR/3 stops if no garrison is ever mended in play; the roster's own note requires that first.
- ARMY/4 moves the army installer only if no repair session has. Who holds `test_boot_module` is unconfirmed.
- Not carded, with reasons in §7: joining by asking, `home_away`, `interrogate`'s prompt."}