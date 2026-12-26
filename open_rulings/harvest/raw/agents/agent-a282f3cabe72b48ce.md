### 2026-12-25T23:27:04.097Z
TASK (start): You are reviewing the current state of work on the Valoria repository at /home/user/ttrpg (GitHub jordanelias/ttrpg) and planning what is done next. The owner's words, verbatim: "have Opus review the current state of work, identify next steps for improving upon everything required as per the sessions open the past few days, and return to working". The owner does not program; a coordinator will spawn parallel build sessions from your plan today and merge their pull requests as they pass.

Write your output to ONE file: /tmp/claude-0/s/129124329607/scratchpad/next_steps.md. Change nothing else: no edits in the repository, no git checkout/reset/commit (the coordinator is using this checkout; read other refs with `git show <ref>:<path>` or your own detached `git worktree add` under the scratchpad), no pushes, no GitHub writes, no CI reads, no timers. GitHub reads only via `gh api repos/jordanelias/ttrpg/...` REST.

Read, in this order: CLAUDE.md; CURRENT.md; `git fetch origin`; on origin/main the folder proposals/2026-12-24-coordination/, proposals/2026-12-25-gameplay-read.md, -godot-supply.md, -interface-solutions*.md, workplans/valoria_workplan_v17.md and _part2; the unadopted next plan workplans/valoria_workplan_v18*.md on origin/claude/fable-next-steps (pull request 893); the bodies of every open pull request (923 movement, 922 news close, 919 army units, 915 offers/people close, 909 craft, 907 war declarations, 813 + 775 ninety-day season, 799, 873, 863, 893; 770 and 768 bel

REPORT:
{"message": "The plan is written: /tmp/claude-0/s/129124329607/scratchpad/next_steps.md (verdict, build cards in waves, what to do with v18, owner questions). My runs were on `main` 25ad388af, mostly seed 1. Nothing in the repository was changed.

**Verdict:** the acts exist, but people have no reason to use the ones that feed, judge or make peace. Over two seasons `transfer`, `convene`, `exchange`, `open_case`, `carry` and `revoke` were offered on 336 questions and tried once. The levy was tried 44 times, and 39 were refused for want of a council's vote. No one ever calls a council.

**Hunger is not a shortage.** The duchies' stores run dry by season 4 while the realm still holds about two seasons of grain. With one or two prompts added in memory, councils were called 26 times against 0. The next break is that petitions never reach the docket.

**Corrections to the reports**
- v18's food, council and court cards need not wait for the ninety-day merge: the 12 functions I list are identical on `main`, `claude/days-spine` and #915.
- `forgive` fails because of its own settings, against the bound in its register row (H-1262).
- Do not spawn READ/A: items 1, 2 and 4 are answered in the file; 3 and 5 go to CASE and PEACE.

**Wave 1** needs no ruling. If sessions start being refused, spawn in this order:
1. LAND/2: #915 plus the `forgive` repair (Opus). It waits for LAND/1, your #922 + #919 merge.
2. HEAR: petition, docket, council, licensed levy (Opus).
3. FEED/1 (Sonnet).
4. DAYS/1: #775 then #813 (Opus). Ask it to push its merge of `main` first.
5. SEAT/1: the fate of a player's picks (Sonnet). It branches from that push.
6. WAR/1: #907 cut back to A-20 (Sonnet).

PINS/1 then re-records stored values once.

**Reds on `main`:** of about 27, 16 are stored values. The other 11 are real: 5 battle, 5 choice, 1 petition against the King. `main` will not be green after PINS/1, but each of the 11 has a named card or question. Your LAND/1 quarter run ended 13 failed, 1,338 passed, and all 13 are already red on `main`.

**v18:** adopt it amended; every open v17 card is carried, deferred or dropped in one line. Leave #923 to the movement session, which is writing its audit on that branch.

**Owner questions (5):** levy without a vote in a famine; the Confessor's lone declaration of war; whether fights to a yield can kill; opening the Godot repository, and rooms or a panel; who hears a complaint against the King. Each has a default, so nothing waits.

**Limits:** no independent critic has read this. CLAUDE.md §0 requires one Opus critic round before the owner sees it as a proposal. Five reported defects I did not check are listed in §2. Card sizes are estimates. The `ns_*.py` probes are in the scratchpad; paste `ns_arms.py` into HEAR and `ns_supply.py` into FEED/1, since the scratchpad does not last."}