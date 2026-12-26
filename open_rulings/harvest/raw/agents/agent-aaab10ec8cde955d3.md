### 2026-12-24T06:07:48.153Z
TASK (start): Repository /home/user/ttrpg. Write ONE file: proposals/2026-12-24-coordination/14_days_design.md, by 07:15 UTC on 2026-12-24. Do not commit, push or edit anything else. Write the head early and append, one page a piece, in the order M.D1, D2, D3, D5, D6, D8, D9, D10.

In workplans/valoria_workplan_v17_part2.md, those eight day-season pieces are marked as needing a page of design before a Sonnet session can build them, with what is silent listed. For each, settle every silent point, taking Jordan's rulings and proposals/2026-12-24-coordination/11_time.md and 10_decisions.md first, then the time model (git fetch origin claude/quirky-davinci-5ti0g2; proposals/2026-12-23-season-time-model_part12.md, part 2 for R1-R29, part 9 §2), then precedent in the code, then what is cleanest to build. Each page: what will be built; each silent point and its answer with its standing (ruled, or "our call"); the functions and new state it writes; the test that would show it wrong. No new features; where only Jordan could answer, give a default. Return a receipt of under 20 lines.

REPORT:
{"message": "Wrote `/home/user/ttrpg/proposals/2026-12-24-coordination/14_days_design.md` (06:16 UTC): eight pages, M.D1, D2, D3, D5, D6, D8, D9, D10. Nothing else edited or committed. ED-citation and naming checks pass. No tests written, no agents spawned, no season run. I computed only the road lengths and the seed-0 counts of people and benches.

**Where a page departs from the v17 part 2 card (you decide; table at the end of the file):**
- **D1:** one throw per journey, the act's own. `road_hazard` (ships off) and its step are deleted. A lost throw adds one leg.
- **D1 + D8:** both use one shared state, `Person.under_way`. Whichever merges first adds it.
- **D5:** an order put off and never done counts once as defiance at its last stage, on Jordan's \"ensure consequences\". `12_verbs.md` L5 (2) says \"put off\" is never silence.
- **D6:** re-slotting runs whenever a date falls due, not once a season as M.C's table has it. Otherwise a same-season court opens with an empty slot.
- **D9, D10:** neither edits the function its card names (`options.py`, `deliberate`).

**Files needed beyond the cards' write sets** (listed in the document):
- **D1:** `_eff_arrest`, `driver.py`, the exposure module
- **D3:** `boot/chooser.py`, `person_q.news_since`, `state/world.py`, `loop/calendar.py`
- **D5:** `verb_table.yaml`
- **D6:** `pack_scenes`, `_eff_determine`, `WorldReader`

**For Jordan, each built on a default:**
- **Must a judge be at the court to judge?** Default yes. At seed 0, 36 settlements have a bench and a judge stands in 7, so expect fewer rulings. D6 says stop if rulings fall to none.
- **Is every office holder out of reach of a passing word?** Default yes (X8). That is 33 of the 46 named characters.

**Main assumptions:** in D3, an approach scoring below zero is a no. In D8, costs fall at the end and long work cannot be dropped once begun. D5 was read against the unmerged `origin/claude/l5-obedience`; recheck it when L5 merges."}