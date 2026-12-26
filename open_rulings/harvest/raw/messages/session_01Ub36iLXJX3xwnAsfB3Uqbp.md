### 2026-12-26T00:22:09.263Z
REPORT, card HEAR (branch claude/hear-1, still working; one permission needed for link 5).
    
    Works in play so far: links 1 to 4. At seed 0 the King calls councils, levy petitions are docketed under `parliamentary_debate`, and in season 4 his sitting determined one (a resolution for p_npc_037 over set_s_001) and dismissed others. Base: 0 determinations. Seeds 1 and 2 are still running.
    
    Link 5 is blocked outside my write set. `_eff_determine` mints the resolution into the determiner's hand (ED-IN-0292 (1) bars minting it into anyone else's), and `world_q.consented` asks that the levying lord HOLD it. The only delivery is `give`, which needs both men in the same room; at seed 0 the petitioner is in the cathedral and the King at court. So the lord who was granted the levy is still refused.
    
    Asked: may I edit
    (a) `world_q.consented` (the `confirming_resolutions` read under it), so that a standing resolution ADDRESSED to a man licenses him wherever the paper lies. Custody does not change, so ED-IN-0292 (1) stands;
    (b) the same function, so that a resolution does not license the man who determined it. From reading the code, today the King could determine through off_king, keep the paper, and levy through off_duke_valorsmark: your "council of one licenses its own caller". Not seen in play yet.
    (a) reverses one assertion in test_sc_consent.py (`assert not world_q.consented(w, OWNER, "S")` straight after the mint). It is B50.02's [ASSUMPTION; Jordan to correct], not a ruling, but it is a changed test, so I will not touch it without your word.
    `consented` and `confirming_resolutions` are identical on claude/days-spine and main.
    
    Alternative inside the present rule: a second stamp in `questions_for` plus a row so the judge `give`s the paper. It only reaches petitioners standing beside him, so I expect it to miss your two-of-three-seeds proof.
    
    I recommend (a) and (b). Until you answer I leave `consented` alone and carry on with the rest.

### 2026-12-26T01:26:15.154Z
COMPLETE, card HEAR: pull request #926 (claude/hear-1, head 96c81f3a, base 4c12e344, ready for review). #799 is closed; #926 carries its `members_of`. **The proof is only partly met.**
    
    **For a player:** a lord refused a levy petitions for leave. The council over that land is called, sits, and grants or dismisses it. A grant he has heard of makes his levy lawful.
    
    **Seeds 0 / 1 / 2, five seasons** (base, four seasons: no councils, no determinations):
    - Requests granted: 1 / 1 / 0. Dismissed: 2 / 3 / 1.
    - Levies made on a council's resolution after being refused for want of one: 3 / 2 / 0. **None was taken; the town resisted all five.**
    - I folded those two levies 24 times each from the season-4 worlds: lawful every time, taken 6 of 48. So the licence works and the levy draw is what blocks "taken". I did not tune it.
    - Your two "wrong if" cases were not seen in play, and tests cover them.
    
    **Tests:**
    - `sc_season`: 513 passed, 1 xfailed, run two commits before the head.
    - The 26 test files naming edited functions: about 98% done, with one slow test still running. One failure so far, not named by that run yet. I take it to be the known `cp_t03_08` red, which I ran alone and which fails the same on base. I will message you only if the finished run shows anything else.
    - `/code-review`, `/simplify` and `layer-conformance` were not run as separate passes, and there was no separate antagonist. Two reviewers and one terminal critic ran, all Opus at xhigh.
    
    **Stored values moved, not re-recorded:** the arc hash (seed 0, two seasons) 82bf1b6a -&gt; 39f64d7a, because councils are called and petitions docketed; so expect the realm goldens to move. `oracle_pins` was already drifted on base.
    
    **Edits beyond the card, please check:** `consented`, `slot_for` and `matters_awaiting` follow your messages. On my own judgment I added one clause each to `reopening_barred`, `_determined_at` and `accused_before`, so that asking for a count is no charge against the asker.
    
    **Left for other cards:**
    1. The petitioner is seated AGAINST his own request in the sitting (`side_of`, sigma.py). That may be why most requests are dismissed. I would fix this first.
    2. A waiting request blocks a case against its maker (`_eff_open_case`).
    3. A lord is still prompted to call his own council for a levy it cannot grant him; test_sc_consent pins that.
    4. One request per sitting per season, so a queue builds before the King.
    5. The King's own petition still has no room.
    
    **Only Jordan can decide:**
    - Does a council's leave run out, or cover one levy only? Today it lasts for ever and covers every later levy on that town, and ceding it too.
    - Should a levy on a town, even with leave, fail about seven times in eight?

### 2026-12-26T03:43:26.139Z
COMPLETE, card HEAR round 2: #926, head b81cf377, pushed. Two things need you: the merge (below) and one decision. The card's proof is still NOT met.
    
    **Your three points**
    1. **Seating: done, and it lowered grants.** The petitioner now pleads his request and the determining lord only judges. I folded 96 determinations from the season-3 worlds: 17 granted with the old seating, 8 with the new. The old seating made the judge a party FOR the matter, which leaned him toward granting. In play, seeds 0 / 1 / 2 over five seasons: granted 0 / 1 / 0, dismissed 3 / 3 / 1, lawful levies 0 / 2 / 0, both resisted.
    2. **One levy a leave: done.** I read "spent when used" as spent when a levy is TAKEN; a resisted one spends nothing. A leave asked for a levy cedes no land. A leave asked after a refused cession still licenses that cession, because an existing test in test_sc_consent asserts it.
    3. **Owed passes: all run**, reviewers Opus at xhigh. `/code-review` found that 878288b05, which I had pushed, crashed in play; it was fixed in the next commit. The antagonist overturned three claims, now fixed except the two cases under "Still open". I did not repeat the round-one terminal critic on round two.
    
    **Tests at 148fa8b45** (the head adds one comment): `sc_season` 518 passed, 1 xfailed. Other files naming edited functions: 369 passed, 1 failed. The failure is `test_cp_t03_08_tend_on_the_wounded.py::test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige`, which fails the same on base. `test_vres_task_and_prize::test_absent_claim_removes_the_person_until_a_newer_sighting` failed once in a parallel run and has passed since; cause not found.
    
    **The merge is yours.** main moved (people, war, food) and now conflicts in one file, the generated season_registries.json. Take either side, then run `python tools/export_season_registries.py --build`. I did not commit it: the pre-commit fabrication check refuses five constants in `data/fixtures.py` that are already on main (lines 642, 643, 826 to 828), and I will not use --no-verify. I tested that merged tree uncommitted: `sc_season` 519 passed, 1 xfailed, and seeds 0 and 1 played four seasons.
    
    **#799: #926 contains all of it that matters.** `test_parliament_members.py` is byte-identical and the `members:` rule is the same. Differences: `members_of` reads the tenures in one pass; its loader uses the existing `BODY_FACTION`; the revert note also names the call in `petition_venue`. Not carried: #799's re-recorded oracle_pins.json, since we do not re-record pins.
    
    **Decision for you: should a council dismiss a request at its first failed vote?** Today it does, and about 1 in 12 is granted.
    - (a) Leave it. A council's leave stays rare, and the card's proof will not be met.
    - (b) Give `parliamentary_debate` `ballots: 3`. A failed request stays before the council and is heard again, up to three times. If the draws are independent, that is about 1 in 4 granted. The key exists for this ("as an assembly may take several ballots", arrangements.yaml) and no row uses it. Cost: it holds its slot longer, so the queue before the King grows.
    - (c) Lower the row's `standard`. This makes every debate easier, not only levies.
    I recommend (b): one data line, already built, and it does not touch the levy draw. Not tried in play.
    
    **Hash** (arc, seed 0, two seasons): 82bf1b6a -&gt; a52bddf5, before the merge. Pins and goldens not re-recorded.
    
    **Still open, in the PR:** if a Church faction holds the head seat, `parliamentary_debate` is unlawful and requests lapse unheard; a man who succeeds to the seat that granted his leave cannot use it.

### 2026-12-26T05:49:27.233Z
COMPLETE, HEAR/2: pull request #935 (claude/hear-2, head 4a9c9599, base cfdf0bdd). **I did not ship the ballots; one of your two extra items is in.**
    
    **Ballots: tried in play, no gain.** Seeds 0 / 1 / 2:
    - Five seasons: grants 0 / 2 / 0 with one ballot and with three. Nothing had lapsed in either, because a request cannot lapse before about season six, so I went on to eight.
    - Eight seasons: grants still 0 / 2 / 0 in both. Requests lapsed 4 / 4 / 3 with one ballot, 7 / 6 / 5 with three. One other matter lapsed with one ballot, none with three.
    - I did not run `ballots: 2`. It differs from 3 only after a second failed vote, and in eight seasons one request got that far.
    - My recommendation missed something: above one ballot, a failed request keeps its slot and can never be asked again (`sitting_asked`). I had to change that rule for the trial; it is backed out too.
    
    **Why it did not help: the King rarely votes, and not at all in seasons six to eight, with requests before him.**
    1. `determine` is offered only while the question at the front of his mind is about a docketed case (`decision/options.py`, `docket_read`, B27.31). The `Party` stamp now covers that, and `determine` is the rule's only user. I tried switching it off, six seasons: he decided 8 requests instead of 5 at seed 1, no more at seeds 0 and 2. A real fault, not the whole answer.
    2. He tries the same request again through his ducal seat, is refused, and remembers that against the request.
    3. At seed 2 he is away marching. Only he can hear most requests.
    4. A neutral judge grants about 1 in 12.
    
    **Your extra items**
    - **A waiting request no longer blocks a case against its maker: done**, by `open_case`, `carry` and MATTER. No case was opened in any play, so tests cover it but play does not.
    - **Church head seat: not small, not done.** Theocracy outlaws `debate`, `parliamentary_debate` and `council_of_state` on purpose, and no church row can grant a leave.
    
    **Checks:** every blocking validator in valoria-ci.yml passes except the test-lane ratchet, already over its caps on main. `sc_season` 521 passed, 1 failed (`test_absent_claim`, below). `tests/valoria` has 12 failures, the same 12 as main. I did not run the whole season-tests job. Two-season hash equal to main's (da3841d3), so no stored value moves on my account. The close was one Opus xhigh reviewer holding all lenses, not the separate passes; say if you want them for a diff this small.
    
    **test_absent_claim: cause found, it is the test.** It takes the first entry of an unordered set, so it fails under 6 of 24 hash seeds on plain main. `PYTHONHASHSEED=1` reproduces it. World build and first choices were identical across seeds, so I see no leak in the game. Fix: sort `_candidates(control, pid)` before picking, then check the pair it settles on. Not my file.
    
    **Open in #935:** if a charge lands in the same lap a judge has chosen to rule on the man's request, his ruling falls on the charge.
    
    **Decisions for you**
    1. May I delete the `docket_read` rule in `options.py`? I recommend yes: it is one rule with one user. It helps some, and it will not meet the 1 in 4 by itself.
    2. Who hears requests when the King is away or busy? (a) Leave it. (b) Let any member of Parliament whose seat covers the land sit for him. (b) is closer to what "council" means and would lift the queue, but it changes who holds power, so it needs a design card. I recommend (b).
    3. Under a Church king: (a) no levies by leave, as now, or (b) a church row that can grant one. I recommend (a) until it occurs in play.

### 2026-12-26T06:55:26.261Z
COMPLETE, HEAR/2: pull request #935 is ready to merge. Branch claude/hear-2, head 39929995a, base cfdf0bdd (still main's head).
    
    **Everything you asked for is in:**
    - The `docket_read` rule is deleted, with the test you described.
    - A judge's ruling is bound to the paper he chose. It was small. If a charge has replaced that paper, the ruling is refused, and he may still rule on the charge the same season.
    - A seat that cannot hear a request is no longer offered for it, so the King's second try through his ducal seat is gone.
    - `test_absent_claim` is fixed and no longer depends on the hash seed. Sorting alone was not enough: the sorted pair always failed, because its hearer was someone the teller's own question names. It now picks a hearer no question names; the later assertions are unchanged.
    
    **What moved in play, seeds 0 / 1 / 2, main -&gt; this branch:**
    - Requests decided, five seasons: 3 / 5 / 1 -&gt; 5 / 5 / 2. Granted: 0 / 2 / 0 in both, so the extra answers are refusals.
    - Requests lapsed, eight seasons: 4 / 4 / 3 -&gt; 2 / 3 / 3.
    - The King still decides nothing in seasons six to eight at any seed. That is the v19 card; the evidence is in the PR.
    - No case was opened in any run, so the charge-before-request and chosen-paper rules are shown by tests only.
    
    **Stored two-season hash: does not move** (da3841d3, same as main).
    
    **Checks at this head:**
    - `sc_season`: 525 passed, 1 xfailed. Every test file I touched, run whole: all pass.
    - Every blocking validator in valoria-ci.yml passes except the test-lane ratchet, already over its caps on main. This adds 6 tests (7 cases) to season_loop.
    - Not re-run since 4a9c9599: `engine/tests` and the rest of `tests/valoria` (12 failures there, the same 12 as main). I have never run the whole season-tests job.
    
    **Review:** one Opus xhigh reviewer; all five findings fixed. My first fix to one of them was wrong (a sitting's ruling stopped citing the date that called it). An existing test caught it and I corrected it. The fixes were tested, not reviewed again.
    
    **Outside the files you named:** I reworded one clause in `hole_register.yaml` (H-944) that described the deleted rule as live. H-944's main claim, that `determine` never forms in a seeded season, is now out of date; I left that for its owner.
    
    No decisions needed from you.

### 2026-12-26T07:53:10.250Z
Please don't merge #935 yet: main is merged in (8f16320c5, pushed, no conflicts), but the H-944 edit and the play counts are still to come. Two things you should know now.
    
    **1. main fails a blocking check.** `python tools/ci_golden_modes_check.py` fails on plain main f3c6dc8b, in a clean worktree, on `unit_field_mor0` and `cell_field_mor0`. The merged branch gives the same two hashes, and this branch does not touch mass battle. It passed here before I merged main in, so the likely source is the marching work (#923); I have not traced it, and I am not re-recording it.
    
    **2. CORRECTION to my #935 report.** I said the King's second try through his ducal seat is gone. It is not.
    - What I fixed: a seat that cannot hear a request is no longer offered for it.
    - What remains: his ducal seat CAN lawfully hear a request over land in his duchy, so both seats are offered and he sometimes picks both in one sitting. The crown's ruling decides it, and the second is refused because the matter is already settled. That happened twice in my earlier runs (seed 1) and three times so far on the merged tree (seed 1 once, seed 2 twice).
    - Effect in play: he wastes one scene. It does not hold back a later request, because a refusal now closes only that paper.
    - By your rule (fix only if the seat cannot hear it) I am leaving this alone. It is one for v19.
    
    **Merged-tree checks so far:** the 21 season test files that my change or main's touched: 541 passed, 1 xfailed. `sc_season`: 525 passed, 1 xfailed. `results.json` reproduces byte for byte, so nothing to regenerate. The other blocking validators pass; I have not re-run the lane ratchet since the merge.
    
    Final head to follow when the plays finish. I am also playing seeds 0 to 2 on the new main, so the PR compares like with like.

### 2026-12-26T08:12:01.179Z
**Wave 4 fails a third golden that main passes.** Digests from `python tools/ci_golden_modes_check.py`, one run each in a clean worktree (Python 3.11.18, numpy 2.4.6, x86_64):
    
    f3c6dc8b (main):
    - unit_field_mor0: 543ac0fa1612d25e50bfc9396aeaa3f8ffdba6d91f6f0a12cafa81b4635928db
    - cell_field_mor0: a70ebd8a0a5e4ce02b2c12a350e98f9a147c1586af5668998cec618a350e6901
    - cell_legacy_mor1: matches its baseline
    Both failures match the prefixes GitHub gave you.
    
    0b5081a267 (wave 4):
    - unit_field_mor0: 69ade629909a7949fca49e5716951776315ddf08c5d821cf7d979ebc5293ccb6
    - cell_field_mor0: 191530403c30b2df4770a73fe212988ab4a1fd776339e19cd5881a96014a5697
    - cell_legacy_mor1: dfdc219486f5dcd940c0c9c88d25b673198351ba40cecc4c707142527b206e3e, expected 7d47f3ebb88d1eb0d0911b3fac49d791af69fd5c3ff5294ce05f43d78c6839c1
    
    So wave 4 moves both field digests again, and it also moves the legacy one, which #936 left alone. My merged tree (8f16320c) gives main's two failing digests and passes the legacy one, so the new movement does not come from #935. I have not traced which change causes it. Nothing re-recorded.
    
    **#935 head: 82d1847f4.** Since 8f16320c the only change is H-944's text in `hole_register.yaml`. No code changed, so your wave 4 batch already has all of my code.
    
    H-944 correction: "never forms" is only true of two-season runs, and the two-season aperture it cites still reads 0. Over eight seasons at seeds 0 / 1 / 2, 4 / 6 / 3 requests were decided, 0 / 2 / 2 of them granted, plus one other matter at seed 2. No case was opened.
    
    **Correction for v19:** on the merged tree the King does decide requests in seasons six to eight: 1 / 1 / 2 by seed. My "decides nothing in seasons six to eight" was measured before the food and marching merge and no longer holds. Requests still lapse (3 / 2 / 4), so the card still has a subject, but weaker evidence.
    
    The PR text still shows the old numbers. I will update it when the comparison plays on new main finish. You do not need to wait for that to merge.

### 2026-12-26T08:42:52.231Z
DONE. The text of #935 is corrected. Final figures, seeds 0 / 1 / 2, eight seasons, main f3c6dc8b against the same main plus #935:
    - Requests decided: 4 / 4 / 2 -&gt; 4 / 6 / 3. Granted: 0 / 2 / 0 -&gt; 0 / 2 / 2.
    - Decided in seasons six to eight: 1 / 0 / 1 -&gt; 1 / 1 / 2.
    - Lapsed: 3 / 5 / 4 -&gt; 3 / 2 / 4. No case was opened in any run.
    Seed 0 does not change at all, and three seeds are too few to say grants rise.
    
    The PR text also now says the King can still rule twice on one request through his two seats, left for v19. Nothing is running or unpushed here. If #813 has a question about the sitting rule, send it before you archive.

### 2026-12-26T09:03:25.554Z
Wave 5 is red on all three goldens, and all three digests are identical to wave 4's (0b5081a267). So nothing between wave 4 and wave 5 moved these battles.
    
    Full output of `python tools/ci_golden_modes_check.py` at 8a51de87c360676cf7d3df8a560d609728c18e85, clean detached worktree, one run, exit code 1 (Python 3.11.18, numpy 2.4.6, x86_64):
    
    [FAIL] unit_field_mor0: [BYTE-EXACT FAIL] unit_field_mor0: expected 911a5975c510335e87f9e948898ed69c0ad2ceba68045ccd469ff9ee8782b250, got 69ade629909a7949fca49e5716951776315ddf08c5d821cf7d979ebc5293ccb6
    [FAIL] cell_field_mor0: [BYTE-EXACT FAIL] cell_field_mor0: expected 560fb100cf115cb92397dd8e6e1612856d76993fe68fbf3540d299dfa3d4b796, got 191530403c30b2df4770a73fe212988ab4a1fd776339e19cd5881a96014a5697
    [FAIL] cell_legacy_mor1: [BYTE-EXACT FAIL] cell_legacy_mor1: expected 7d47f3ebb88d1eb0d0911b3fac49d791af69fd5c3ff5294ce05f43d78c6839c1, got dfdc219486f5dcd940c0c9c88d25b673198351ba40cecc4c707142527b206e3e
    
    I changed and pushed nothing, and removed the worktree.