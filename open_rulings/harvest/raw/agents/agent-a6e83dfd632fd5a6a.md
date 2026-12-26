### 2026-12-26T00:01:45.333Z
TASK (start): Repository /home/user/ttrpg (Valoria, a videogame design repo; read CLAUDE.md first). Read the plan at /tmp/claude-0/s/129124329607/scratchpad/next_steps.md. It was written by another reviewer; you are its one adversarial critic (CLAUDE.md section 0: a curious STEELMAN, then attack). Six parallel build sessions are being started now from its wave 1 (LAND/2, HEAR, FEED/1, DAYS/1, SEAT/1, WAR/1), so what matters most is finding what would make one of those build the wrong thing or waste the work: a diagnosis that does not hold when run or read at the call site, a file-ownership collision between cards or with open pull requests 915, 907, 813, 775, 923, a design choice already overruled by a ruling, ledger row or precedent, a proof that could pass without the behaviour working, a simpler edit that replaces a card, or an "owner question" that is already answered. Then check the v18/v17 verdicts and the five owner questions.

Attack the load-bearing claims by running them where it is cheap (main is at origin/main; the plan's probe scripts are beside it as ns_*.py). Change nothing in the repository, do not check out or commit in /home/user/ttrpg (use `git show <ref>:<path>` or your own worktree under the scratchpad), no pushes, no GitHub writes, no CI reads, no timers. Report only problems you observed, each with the file:line or command output, and the correction to the card; if a card is fine, say so with what you checked. Write your findings to /tmp/claude-0/s/129124329607/scrat

REPORT:
{"message": "Full findings, with evidence: /tmp/claude-0/s/129124329607/scratchpad/next_steps_critique.md. The plan's central diagnosis reproduced and the six subjects are right. HEAR, LAND/2 and FEED/1 need correcting before they build. I changed nothing in the repository and removed my worktrees.

**All cards**
- `main` is now 4c12e344e and LAND/1 is merged (#924). Use it as the base.
- \"None shares a function\" is false. `at_war` is in #907 and days-spine; `matter` in FEED/1 and days-spine; `questions_for` in HEAR and days-spine; `_opening_set`, `asked_questions`, `witness` and others in #915 and days-spine. DAYS/1 should merge last. #923 and #775 do not collide with wave 1.

**LAND/2**
- `grievance_step` cannot meet the 80% bound. With the step at 0 the heaviest grudges already fail 90% (seed 0) and 79–87% (seed 1). Count a wrong once, take 0.1–0.25 marked [ASSUMPTION], and set the bound on the median grudge.
- \"`test_task_draw.py` unedited\" is impossible: #915 edits it. Hold only `test_converted_verb_resolves_in_at_least_two_bands` unedited.

**HEAR (most at risk).** I patched links 1–3 in memory and ran four seasons at seeds 0–2: 9, 11 and 9 matters docketed, but 0 `determine`, 0 resolutions, 0 levies licensed.
- No `occasion_answers` row is answered by `determine`. With a matter before him, the King ranked it about 640th. Add that row.
- Matters land at the wrong bench. At seeds 1 and 2, five sat before the Confessor, who has no `polity` authority and can never decide them. Keep `petition_venue`'s room on the docket item and prompt the lord to call that room.
- `dock_petitions` skips any petition not about a person (`loop/matter.py:553`) and never calls `petition_venue`, so link 3 is new work. Add `carried_row` to Files.
- Missing link: the judge holds the resolution, but `consented` needs it in the lord's own hand. Either the judge gives it, or read it as `warrants_for` does (held, or addressed to him and heard of).
- The King's own petition has no room (96 of 96 tries), and 12 of the 28 starving towns eat from his duchy's store. He also tried no levy in any run.
- Proof: count licensed levies through the three duchy seats. `requisition.taken` already happens on `main` without a vote, against a hearth.

**FEED/1**
- Drop (3). Even at stake 0, dukes fail 55% and the treasurer 68%; only the Lord Steward succeeds more often than not. Asking for more, as (1) does, raises failure. Revisit after HEAR.
- (1) must name its source: no claim of a coming need exists. Use the fall between two `stores:` claims, which stays in this card's files.
- (2) holds. Its proof passes if growth is simply deleted, so also require that crowds do grow. Add `test_cr08_census_weight.py` and `test_hunger.py`.

**DAYS/1:** fine; 12 conflicted files against the new `main`, not 9.
**SEAT/1:** the notebook claim holds. Folding inside `sheet.py::offer` would move the `surface` pins, so fold in `play_surface.py` or make PINS/1 wait for SEAT/1.
**WAR/1:** no code fault found; #907 merges cleanly. \"Question 1\" should read question 2. Say that it overrides v18 A3's \"wrong if\". Not run: whether a Church lord ever commits; if none does, the Church never goes to war.
**Wave 2:** TRADE and PEACE must wait for LAND/2, because #915 rewrites `_eff_exchange`, `_eff_covenant` and `_eff_commit`.
**Verdict tables:** only spot-checked, and those rows agree. v18 PROMPTS/2 is in no list; strike it with FOOD/3.
**Owner questions:** Q1 is already answered for now (v18 A4, `ED-WR-0025`). Q2 has two conflicting answers (A-20, which was asked about ending a war, and A3), so show both. Q3 and Q4 are fair to ask. Q5 is open and more urgent than stated: its default \"nobody\" also blocks every licensed levy by the King."}