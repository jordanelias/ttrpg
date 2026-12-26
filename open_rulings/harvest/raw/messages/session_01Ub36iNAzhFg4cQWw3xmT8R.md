### 2026-12-25T05:07:13.822Z
REPORT close-goods: verdict on #896 (head 1939a110): FIX. It merges cleanly onto main f025f3f1. Don't merge it alone; the repairs are on branch claude/close-goods, which contains #896. My pull request follows by 06:45 UTC.
    
    Each fault below was reproduced by running it on main + #896:
    1. `engine_params/sim_params.json` was not re-derived for `unfair_step`: `export_sim_params.py --check` fails, a blocking check.
    2. When a holder declines a swap, he is told only "a trade was declined at the town", never whose offer it was. The card says he must hear. The PR's test missed it because its offer left out the `subject` that real offers carry.
    3. A holder standing beside the trader draws notice like a bystander, so sometimes he doesn't learn who traded (5 of 40 seeds).
    4. A place with nobody to bargain with, or the trader's own, counts as a certain success when he chooses (1.0, against about 0.14 for a real holder), so hopeless swaps rank above possible ones.
    5. A swap that could never be struck carries a band when refused, so he can try it again every lap. On main it was closed until news.
    6. A lord in custody still spends his treasury if he also holds the ground it stands on. The PR says this was fixed; its test uses a lord who doesn't hold the ground.
    7. Minor: a man may not give from his own person's store, though `keeper_of` calls it his.
    
    All seven are repaired on the branch, each repair re-checked by run. Tests cover 2 to 7 and fail without the repairs; the export check covers 1.
    Not yet done: the suites are running on the repaired branch, and the final critique has not run. I stopped the suites on #896 itself at about 12%, with no failure so far, to free the processors.
    The merged pull requests in the group also have confirmed faults (#827, #800, #855, #798/#879, #828). Their repairs are on the same branch, details with the pull request.

### 2026-12-25T05:24:52.352Z
REPORT close-goods: head d4ab57c58 on claude/close-goods (work in progress, no pull request yet; contains #896; main at f025f3f1 merged).
    
    Migration: fixed. `world_q.uprooted` now also counts a person as hungry if they went short at the last MATTER, whichever larder failed. The new test plants no claim: the territory's larder runs dry, the dearth is reported about the territory, and the cohort may leave for as long as it goes short. It fails on main's code and passes on the branch. Your 5-season reading is re-running on the branch; the figure isn't in yet.
    Not changed: `short_here` also decides who may complain or riot about hunger, so those acts still miss the same people. Tell me if you want that changed too; it would raise riots.
    
    Still running: the se, in, fa, sc and wr suites (about 30%, started on an earlier commit of this branch). They show 5 failures so far; I can't yet name them or say whether main has the same ones. Still to do: the simplification review, the final critique, and a re-run of whatever the later edits reach. The pull request follows by 06:45 UTC.

### 2026-12-25T05:41:50.760Z
REPORT close-goods: pull request #910 is open, head d2eee7e0943cec77216c276a6371d833ca01ae18, on main ff0896b6. It contains #896 and replaces merging it. Don't merge #910 yet: the se, in, fa, sc and wr suites are still running, on a commit just behind this head. I'll send the result, with each failure checked against main.
    
    Migration: after 5 seasons at seed 0 on the branch (before the last commit), 46 common-people groups went short in the last season and all 46 may move. 15 of them hold the claim the old rule needed. Seed 1 was not read.
    
    The one close is finished: premise runs with blind predictors, four reviewers, a cross-examiner, /code-review, /simplify and a terminal critique. The critique's five findings are answered in the last commit, one of them only as a written limit. The riot and complaint gap (`short_here`) is named in the body.

### 2026-12-25T06:23:22.943Z
REPORT close-goods: integrated and pushed. #910 head 3fb7d97e5ef7e74e502faa22769b8082aa4513f4 = main cdc13900 + close-war 0c7f0b5a (#911, carries #894) + close-inst 47afb5fd (#914) + this branch (carries #896). Merge #910 in place of all four.
    
    Resolved, all in world_q.py: one occupation reading (the war close's `hold_moves`; my people, deaths, razed ground and dead taker; the commander's side from `a.via`), and `accords_in_force` as the only accord reading. Every test of the three is kept; one is renamed as a two-case test. Registries re-derived. The merged code has had no reviewer.
    
    Tests on this head, Python 3.11: the 8 files where the three meet (strife flows, occupation by cession, accord, endings, raze, refusal memory, land, march): 273 passed. The other touched files are running; `test_season_shape`, `test_storybar` and `test_in62` come after them. No whole suite has been run on this head.
    
    Suites se, in, fa, sc, wr on my branch before the merge: neither run finished.
    - Python 3.11, at 36%: 1066 passed, 5 failed.
    - At 70%, on a later commit: 2155 passed, the same 5 failed. This run used Python 3.13 by my mistake, so it is weak evidence.
    The five: `test_the_wrapper_leaves_the_content_hash_where_it_was`, `test_24d_i_a_dwelling_is_silent_again_at_b0921`, `test_task_draw_arm_off_reproduces_the_pinned_hash`, `test_one_interaction_per_scene_hash_equals_today`, `test_the_realm_two_season_hash_is_the_shipped_pin_and_the_run_stores_scenes`. #827's body lists all five as failing without its change; I haven't re-run them on today's main.
    
    Correction: the migration reading I sent (46 of 46 at seed 0) was also taken under 3.13. The test for it passed under 3.11 in my first run of that file only by name, so I'm re-running it now.
    `export_oracle_pins.py --check` fails here and on main, on the same value.

### 2026-12-25T06:51:17.984Z
REPORT close-goods: lane results for #910 at 3fb7d97e, Python 3.11.
    - All 32 test files the three closes touched, plus 6 that read the changed functions, have now run in three groups: 273 passed; 438 passed, 1 failed; 246 passed, 1 failed.
    - Failed 1: `test_task_draw_arm_off_reproduces_the_pinned_hash`. It also fails on main cdc13900.
    - Failed 2: `test_in62_decisions_cast_stratum_pursuit_share_falls_under_control` (119, 146, 276). #914 lists it as failing before its change; I'm checking it on main cdc13900 now.
    - The five failures I named earlier all fail on main cdc13900 too (3.11, run just now).
    Not run on this head: the whole suites. Coming: the hash on main and on this head, and the migration reading, all under 3.11.
    Main has moved on since cdc13900 (#905, #904, #801). Tell me if you want it merged into #910; I'm not moving the head while your run may be using it.

### 2026-12-25T06:56:10.529Z
REPORT close-goods: done. #910 is ready at 3fb7d97e5ef7e74e502faa22769b8082aa4513f4 (head not moved); the last readings are in its body, all under Python 3.11.
    - in62: `test_in62_decisions_cast_stratum_pursuit_share_falls_under_control` fails on main cdc13900 too, with the same figures (119, 146, 276). So both failures on this head are main's.
    - Hash, seed 0, two seasons: a4aae39f35695532452026c791129738 on main cdc13900, 682d312c1365427df854ba729fd05094 on this head. It moves; the movers are named in the body, not separated one by one.
    - Migration, seed 0, five seasons: 44 groups short in the last season, all 44 may move, 13 hold the claim the old rule needed. This replaces my earlier 46 of 46, which was read under 3.13.
    Not done on this head: the whole suites, `aperture` over seeds 0 to 2, migration at seed 1, and any review of the merged code.
    For others, in the body: leave under an accord is read by today's accords; `short_here` still misses the same hungry people for riots and complaints; a lord away from home can't offer a swap out of a town his land holds (Jordan's call).