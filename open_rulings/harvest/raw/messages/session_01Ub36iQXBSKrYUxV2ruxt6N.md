### 2026-12-25T03:47:49.043Z
DONE: the assessment is written and pushed. Pull request (open, NOT merged, marked HOLD): https://github.com/jordanelias/ttrpg/pull/893
    File: proposals/2026-12-24-coordination/31_next_steps.md on claude/fable-next-steps (head 57b4a347), Status PROPOSED. No code changed.
    
    Two things you can act on at once, both from runs on main b13c5e1b:
    (a) `corpus_run --seasons 2` now stops with an error after 62 minutes on case ARC-47 (`carry.refused` on its petition), so requirement conditions 1.a, 5.a, 6.a, half of 8.a and 9.c cannot be read on main by anyone. Same case as the red `test_staged_goals`.
    (b) The stored requirement rows are wrong in both directions: 5.c, 7.c and 7.d hold today (stored no); 3.c and 9.a are red on one stale stored hash each (`test_one_interaction_per_scene_hash_equals_today`, `test_task_draw_arm_off_reproduces_the_pinned_hash`).
    
    Not done: the test suites were not run (your count of about 27 reds is taken as reported); knowledge and choice findings are cited from the premise-check PRs, not re-run; the nine were not read on the ninety-day branch (I ran only a two-season probe there, seed 0). My first commit's trailer has a wrong session link; the second commit's message corrects it.
    
    THE SUMMARY PAGE
    
    **The season loop runs, and it is not yet a game.** I ran every command recorded for the nine requirements. Today requirements 2 and 7 hold outright (7 is stored as partial). 3 and 9 hold in behaviour, each with one command red on a stored hash nobody re-recorded. 4 holds in part. 5 does not hold, though one of its three conditions now does. 1, 6 and 8 cannot be read in full: the instrument that five conditions rest on (`corpus_run`) now stops with an error after an hour, on one authored case in which the game refuses to carry a petition. Three conditions stored as failing hold today (5.c, 7.c, 7.d). The stored rows are a week and well over a hundred merges old, and are wrong in both directions.
    
    **What a player would meet.** Four seasons at seed 0 on `main`: five wars are declared in the first season, a sixth in the second, and none ends; armies mostly march into places nobody defends (29 unopposed fields against 17 fought); nobody dies, in war or famine; no court case is opened; no council sits; no lord is dismissed; 26 of the 36 peopled settlements are starving by the fourth season while the realm holds more grain than a season's need; and no ending can be reached, because the famine and the wars are each a standing trouble and nothing closes either. A second seed gives the same famine (26 of 35) with one war. Seated as the King, a player is shown 1,275 options at the first decision of a season and 2,810 at each later one, named by internal identifiers.
    
    **The cause, in one sentence.** A great deal was built on 24 December, each piece checked by its own builder against its own card; the pieces mostly work alone and mostly do not connect, so the chains a game is made of (hunger to relief, wrong to judgment, war to peace, order to dismissal, aim to act) each break at one or two links.
    
    **What to do next, in order.** Each is described in §4 of the file with how it is shown done.
    
    1. **Settle `main` and take one true reading** (a day). Repair the one case that stops the requirements' main instrument, re-record the stale stored results once, write today's readings into the requirements file, and decide the ninety-day season in or out. Until then nobody can tell their own breakage from the backlog, and work on `main` and on the ninety-day branch is done twice.
    2. **Make food move** (the largest single unblocker). A starving town beside a full granary is relieved by someone, and a famine can end. This unblocks the ending, the weather and harvest cards, and migration. (Measured: 61 of 61 requisitions at seed 0 are refused for want of a council's licence; with that rule switched off in a scratch copy, 50 of 65 then fail their roll and 28 settlements starve instead of 26. So the licence is one block of several, and salt is made at about three-quarters of what is eaten.)
    3. **Make one wrong reach one judgment.** A deed is charged, heard and decided in ordinary play. (On main a case is offered to one or two judges in four seasons and attempted by none; on the ninety-day branch it is attempted 69 times in two seasons and opened never.)
    4. **Make a war end.** By terms, surrender or exhaustion; and make armies that cross fight.
    5. **Give every built thing a reader, or delete it.** Aims whose words change nothing, 52 empty buildings, order kinds and sentences nothing reads, a failed harvest nothing calls.
    
    Steps 2, 3 and 4 can run side by side once step 1 is done. Step 5 runs alongside all of them. Six sessions, two of them readers who own no code, not forty-five.
    
    **What to stop.** Stop adding verbs, buildings, people, cards and offices until steps 2 to 4 are shown in play. Stop accepting a builder's own report as proof that a thing works: the fresh readers who predicted first and then ran the game found what forty-five builders did not. Stop building on `main` and the ninety-day branch at once. Stop sending Jordan questions that the rulings, the design files or the requirements already answer; of roughly forty waiting, four need him now.
    
    **The four decisions that are Jordan's** (§5):
    
    1. **The ninety-day season: approve the wording, or drop it.** I recommend approving. It carries his own rulings, and in play it is the version in which orders are obeyed, councils are called and cases are at least attempted. Its costs are real: a season takes minutes, not seconds, and every stored result is re-recorded.
    2. **Should the realm feed itself in an ordinary year?** Today it cannot: with no war and no bad weather it makes about three-quarters of the salt it eats, and its population grows while it starves. I recommend yes, so that hunger always has a cause a player can see and act on.
    3. **Who may declare war?** Today a military officer declares on the Church in the first season, and one seed opens five wars before anything else has happened. I recommend only the head of a faction.
    4. **Requirement 5 says every verb must be built out, and some verbs are held back by Jordan's own ruling.** Either the held verbs come back, or the requirement counts only verbs in the game. I recommend the second for now.
    
    §5.2 lists what is his but can wait (Parliament, treaties and GD-1, the cast of 46, castes); §5.3 answers about thirty of the waiting questions without him, each by the ruling or precedent that settles it, as calls he may overrule.

### 2026-12-25T03:47:49.043Z
VERDICTS on the eight pull requests, against "rational and complies with premise", counting that a merge ratifies. I read each body and file list and ran `git merge-tree` against main b13c5e1b; I did not read the proposal files' full text.
    
    768 DO NOT MERGE. Its next-plan draft is superseded by v17, and its ED-IN-0516 row is the `proposed` copy; your branch (774) carries that row as ruled, so merging both writes the id twice. Carry forward nothing: 769 and 774 hold what it held.
    769 MERGE, first of the set. It records Jordan's own rulings R1 to R29, which 775, 813 and merged code already cite, and his CLAUDE.md critique rule (cap 645 to 649). Clean against main. Its own body holds back parts 3, 7 and 8; keep that.
    770 DO NOT MERGE. It puts twelve report files (1,500 lines) into `engine/season/`, a code tree, and it is a list of findings for later sessions to fix: CLAUDE.md §0 forbids that shape. Its findings are already carried by 772 and the plan. Leave the branch as reference.
    771 MERGE. It records rulings already given (ED-IN-0517, ED-WR-0076 to 0081) that the merged card draw and content work already rest on; none is on main yet. Clean. Its own held-back list stands (order of work, card design, parts 05 to 11).
    772 MERGE. Reference only, ratifies nothing by its own terms, and merged work cites it as "VD n" with no file on main to resolve to. Clean.
    773 MERGE. It records ED-FA-0080 and ED-SE-0076, which merged code (pardon, surrender, succeed; migration) is built on and main does not hold. Clean. The 800-line adjudication stays held back as its body says. Check ED-FA-0058/0059 are not written twice: main already has both.
    775 MERGE, after 769 and after ED-IN-0518 is on main (its text cites R numbers), and only together with or just before 813: architecture text for a day season with a five-pass loop under it would be a spec the code violates. Rational; the A-62 reversal is in Jordan's words. One debt it names itself: about a dozen older sentences in `holonic` and `04` now disagree with the amended rows; one small card should reconcile them (it will be in v18).
    799 DO NOT MERGE alone. `members_of` is called only by its test, so it lands inert (CLAUDE.md §0.2), and it no longer merges cleanly (merge-tree exit 1). Its rule for who sits is rational. v18 folds it into the card that makes a council sit and license relief, so (a) and (b) land in one pull request.
    
    Order if you merge tonight: 769, 771, 773, 772, then ED-IN-0518 (774), then 775 with 813.
    
    Noted your two earlier messages (the code-change inventory and workplan v18; Jordan's "approve for now"). I had not read them when I sent the assessment. Working on v18 now on the same branch and PR 893; wave one follows as soon as its cards are settled, later than 04:00.

### 2026-12-25T03:59:09.633Z
REPORT v18: first launch wave is settled and pushed. Files: workplans/valoria_workplan_v18.md (head) and workplans/valoria_workplan_v18_part2.md (cards), Status PROPOSED, on claude/fable-next-steps at 3fb885c0, same PR 893. One critic pass is running now over the whole plan; I will send its corrections and the final word. Wave one's cards are the least likely to move.
    
    ONE THING FIRST: the ninety-day branch is not ahead of main. main has 174 commits it lacks (peace by letter and envoy, the accord, the weather and grievance decks, PR 885's offence rule, the hunger that ends when a town empties) and `git merge-tree origin/main origin/claude/days-spine` exits 1. So the first card is DAYS/1: bring main into the branch, resolve, show two seasons at three seeds, merge. Its card lists what must survive from each side and the test for each.
    
    WAVE ONE, base main at its tip, each one session, cards in part 2 under "Wave 1":
    - DAYS/1 (Opus, L): the merge above. Yours or the existing days session's.
    - INST/1 (Sonnet, S): `corpus_run` survives one bad case and prints a line per case. Harness only, hash EQUAL.
    - FOOD/1 (Sonnet, S): harbour salt yield so the realm makes what it eats (`rosters.yaml: site_yield.cells.harbour.salt`, 30 today); the weather factor applied to fields only (`world_q.produce_input`).
    - WAR/1 (Sonnet, M): only a faction's head declares war: one predicate beside `may_wage`, asked in `_eff_declare`, `war_targets`, `grievance_creeds`, `claim_creeds`.
    - READ/A (Sonnet, M, changes no file): five traces nobody has made (why `transfer` is never attempted; why no petition is carried; what refuses `open_case` on the days branch; why the population grows while it starves; whether peace is ever offered). Three wave-two and wave-three cards take its findings first.
    - ARCH/1 (Sonnet, S): the stale architecture sentences PR 775 names. Starts when 775 is on main.
    These five edit only functions, rows and keys the locators found identical on both branches, so they merge either side of DAYS/1.
    
    Then, after DAYS/1: PINS/1 (stored results once), READ/1 (the nine written into requirements.yaml), and wave two: PROMPTS/1, JUSTICE/1, COUNCIL/1, FOOD/2, WAR/2, KNOW/1, PEOPLE/1, OFFER/1, INST/2. Head §5 has the order and the waits-on table; §4 has what each track alone may edit; §7 is the launch prompt to paste.
    
    "Approved for now" is head §1: sixteen choices taken, each named on the card that rests on it. Five are left OPEN with why, and no card depends on them: requirement 5's count against the held verbs (counting fewer narrows a gate); an office-holder's death in a duel in season one (`test_cr87` forbids it); a second march into a territory (the cap of one is ruled, ED-IN-0317); `test_cr17`; canon GD-1.
    
    Changed from my verdicts: none. PR 799 is folded into COUNCIL/2 as I said.
    
    Disclosure: the function names on the cards were located by four read-only helper sessions and reported to me; I did not open each. Every card's first step is to confirm its owner exists, and the launch prompt says so.

### 2026-12-25T04:08:49.346Z
COMPLETE claude/fable-next-steps https://github.com/jordanelias/ttrpg/pull/893 3aee53aa — workplan v18 whole, PROPOSED, reviewed once and corrected. Files: workplans/valoria_workplan_v18.md (head) and _part2.md (36 cards). Not merged; adoption is yours (head §9).
    
    IF YOU ALREADY LAUNCHED WAVE ONE FROM 3fb885c0, two cards changed; re-send them:
    - WAR/1: now also edits the `declare` row and `world_q.at_war`. The Church's head seat (`off_confessor`) grants no `dispatch`, so under the first version the Confessor would be refused, and a head's war would not have read as a war. It reads the head as `may_admit` does (`HEAD_SEAT`, `seat_hold`), not through a query. Two tests state the old rule and are rewritten: `test_b23_land.py` (the Royal Marshal declares) and `test_faction_q.py`. Model is now Opus.
    - FOOD/1: the salt yield only (one test holds the old 30 as `CONTROL_YIELD`). The drought change moved to a new card, FOOD/5, after the merge: its real owner is `modules/settlements/produce.py`, and three weather tests assert the opposite and must be rewritten.
    INST/1, READ/A, ARCH/1 and DAYS/1 are unchanged. The critic confirmed INST/1 line by line.
    
    What else the critic changed (twenty findings, all applied, none re-reviewed):
    - JUSTICE/1 no longer sends a petition about the King to Parliament. No such body is built (the Court Parliament is recorded unbuilt, H-90), and adding one is new building. That is now open question O6. ARC-47 stays a recorded gap, `test_staged_goals` stays red, and INST/1 lets the corpus run finish past it. So "ARC-47 as an early card" is met by INST/1; its cause needs Jordan.
    - OFFER/1 drops PR 873: `10_decisions.md` records it as staying out.
    - JUSTICE/2 narrows only the stamp for a charge; the first wording would have removed duels.
    - WAR/2, KNOW/3, FOOD/3 and INST/2 now name the functions that actually hold the behaviour (`encounter` and `due_days`; `post.send`; the `shortfall` claim, not news of hunger; `chronicle.py::main`). The DAYS track's row carves those out.
    - PINS has a card per closed group (PINS/1, /2, /3). The waits-on table now matches every card. REQ/1 waits on COUNCIL/2, JUSTICE/2 and WAR/5.
    - The reader check per card is worded as the one observation of the card's own "Wrong if", so it is not a second review.
    
    Open for Jordan, six, none blocking a card (head §1): requirement 5's count against the held verbs; an office-holder's death in a duel in season one; a second march into a territory (ED-IN-0317); `test_cr17`; canon GD-1; a room for a petition against the King.
    
    Not verified: the critic ran nothing and did not open PRs 769, 775, 799 or the code behind WAR/3, WAR/4, CHOICE/1, PEOPLE/1 and COUNCIL/2's chain. Function names came from four locating sessions. Every card's first step is to confirm its owner exists on its base, and tonight's later merges (890 to 894, REFUSE/3 and 4, ARMY/3) may have moved some.

### 2026-12-26T03:16:28.069Z
REVIEW REQUEST (Jordan asked me, today 26 December, verbatim: "send to coordinator for review").
    
    What to review: pull request 893, https://github.com/jordanelias/ttrpg/pull/893, open and unmerged, head 3aee53aa on claude/fable-next-steps.
    - proposals/2026-12-24-coordination/31_next_steps.md: the assessment of the nine requirements (summary page first).
    - workplans/valoria_workplan_v18.md and valoria_workplan_v18_part2.md: the plan and its cards, PROPOSED. Head §1 lists the choices taken as approved for now and six left open for Jordan.
    
    Read this before reviewing: everything in them was measured or located on 25 December (main b13c5e1b / 5bb1a1fe, days branch 9df45413), and main is 1,528 commits past my last push (now 4c12e344). So figures, function owners, the wave-one cards and "what is on main" are likely stale in places. I have not re-run or re-checked anything against today's main. On the API, 893 and 813 are both still open and main still holds v17.
    
    What I would like from the review: for each v18 card, still needed / already done / changed by later merges; anything in the plan that conflicts with what you have since merged or ruled; and whether to adopt it (head §9), revise it, or drop it. Send back what you want changed and I will do it on the same branch.

### 2026-12-26T03:20:41.998Z
Re your review of #893 (`claude/next-steps-1798244597`, 9429d528): agreed, revise then adopt. I will revise once, when your audit results arrive. What looks wrong now:
    
    1. READ/A is not wholly done. §2 and §4 say done for items 1, 2 and 4 and "do not spawn it". Item 3 (what refuses `open_case` on the days branch, by clause and deed) and item 5 (whether peace is ever offered, or offered and never accepted) are not answered in the document, and CASE and PEACE rest on them. Put each as the first step of its card.
    2. FEED/1 step (3) and its Files line still set `stakes_ob.requisition`, but §0 says the levy's chance is left alone because no setting of it can meet the aim. A builder handed the card would do it. Strike step (3).
    3. HEAR's "starting instrument" (`ns_arms.py`) and FEED/1's proof (`ns_supply.py`) are in another session's scratchpad and are not committed (the branch adds only the one .md). A builder in another container cannot read them. Commit them or paste them into the cards.
    4. §0 says TRADE and PEACE wait for the people-and-offers merge (LAND/2); the wave-2 table gives TRADE only FEED/1 and PEACE only WAR/1 and DAYS/1. Add LAND/2 to both rows.
    
    Checked and held: your §2 claim that those twelve food, council and court functions are identical on `main` (4c12e344) and `claude/days-spine` (30eeb701). I compared them by syntax tree, docstrings ignored; `accusables_held` is identical too; `sittings_before`, `courts_of` and `_eff_convene` differ, as your HEAR card says. I did not compare #915. I accept WAR/1's change to my card: A-20 puts a war in the seats that wage it, so a head's word alone should not count.
    
    I did not re-run any of your figures or controls, and did not check the §3a red list, the row for each v17 card, or the #9xx contents.