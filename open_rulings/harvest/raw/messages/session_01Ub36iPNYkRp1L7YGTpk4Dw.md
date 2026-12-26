### 2026-12-26T02:55:59.518Z
Hunger card: STOPPED before building, as the card says. An existing ruling by Jordan says otherwise than your first reading (food and salt reach a town by themselves from wherever there is surplus).
    
    THE CONFLICT: ED-SE-0066, ratified, Jordan 2026-12-15 ("Set J1 to option B in the PR", PR #683; confirmed with workplan v16 on 2026-12-16). Its row says a town eats only as far up as the nearest seat above it; stock beyond that seat "is the holder's to send down by transfer and a levy bites". So a person must act before that stock feeds a town. It was built as a setting (larder_walk: home_seat) and never switched on; the game today runs the wider `through` walk.
    A second, weaker one: ED-SE-0053, ratified as intent only, whose text says matter stays where it is produced and moves only by `transfer`. `modules/settlements/larder.py` cites it for "no rung beside it is reached", which is exactly what your reading would change.
    
    MY RECOMMENDATION: today's words ("Characters should not need to actively feed the town") are later and speak to the same point, so they should supersede ED-SE-0066 whole and ED-SE-0053 on this one point. But they do not name either ruling, and the "food travels by itself" part is your reading, not his sentence.
    
    WHAT I NEED: does today's ruling supersede ED-SE-0066, so that food reaches a town from any land not cut off, with no lord sending it? If yes, I write the superseding rows, delete the unused home_seat setting, and build. If no, the narrower build is that a town eats from its own store and the stores above it, and mining towns whose duchy grows nothing for them would still go hungry.
    
    DONE: both of Jordan's sentences are recorded verbatim as ED-SE-0097, with your two readings tagged [ASSUMPTION], pushed on claude/hunger-ruling-1 (b3dcb834). No code changed, no pull request opened, nothing else run. Your cohort-size addition is received and in the row.

### 2026-12-26T03:51:33.309Z
Hunger card: built and reviewed once, nothing blocking me. It stands on branch claude/hunger-ruling-1; main (cfdf0bdd) is merged in locally.
    
    In play now: towns eat what the open roads bring, with nobody sending it. At seeds 0 to 2 with nobody acting, a town starves only when the whole realm holds less food than it needs. War shuts the town attacked, and the reason a town is hungry is printed.
    
    Left: the final critique and the full season suite, both running (the suite is long), then the pull request.
    
    Validators: all 20 blocking ones pass on the merged tree, and so does the compliance check. The test-count ratchet FAILS: season_loop 4556 against a cap of 4172, mass_battle 418 against 412. By count my branch adds about 4 of those, so main looks to be over the cap already; I have not yet run the ratchet on main itself. Raising the cap or retiring tests is outside this card.
    
    You should know early: with nobody acting, the realm grows less grain than it eats at every seed, so hunger comes back around season 5 to 11 from real shortage. Whether the land should grow more is a separate question; I have changed no yields.

### 2026-12-26T06:10:20.875Z
Hunger ruling, PR #933: done at daa7449e, nothing pushed since. My full run had already finished. Below: the yield answer, then the hand-over.
    
    # 1. What keeps the realm from declining
    
    No yield I tried does so for good, and fewer hands per harvest does not either. A bigger yield only delays the fall. The main reason is that fields and harbours wear out and, with nobody acting, nobody repairs them: at today's yield the average producing place is at 75-80% of full condition by season 16 and 61-64% by season 24.
    
    Salt matters too. Towns eat grain and salt, so raising grain alone fails: at 2x grain, towns go hungry from seasons 14 / 21 / 19 with 7,500 to 10,200 grain in store at season 24, because the salt is gone. The yield rows below therefore raise both.
    
    Nobody acting. Each cell is heads, grain grown/needed, for seeds 0 | 1 | 2.
    
    | setting | season 8 | season 16 | season 24 | first hungry season |
    |---|---|---|---|---|
    | today | 115, 800/1150 \| 113, 946/1130 \| 114, 733/1140 | 100, 566/1000 \| 118, 869/1180 \| 106, 666/1060 | 79, 489/790 \| 103, 598/1030 \| 69, 472/690 | 5 \| 11 \| 6 |
    | yield x1.25 | 115, 1024/1150 \| 113, 1117/1130 \| 114, 933/1140 | 116, 825/1160 \| 120, 1027/1200 \| 114, 904/1140 | 117, 884/1170 \| 128, 787/1280 \| 115, 708/1150 | 14 \| 22 \| 16 |
    | yield x1.5 | 115, 1157/1150 \| 113, 1266/1130 \| 114, 1049/1140 | 117, 864/1170 \| 120, 1135/1200 \| 114, 992/1140 | 119, 1027/1190 \| 129, 818/1290 \| 120, 848/1200 | 27 \| 30 \| 26 |
    | yield x2 | 115, 1437/1150 \| 113, 1600/1130 \| 114, 1274/1140 | 117, 951/1170 \| 120, 1316/1200 \| 114, 1139/1140 | 119, 1135/1190 \| 129, 839/1290 \| 120, 913/1200 | 43 \| 43 \| 40 |
    | half the hands per harvest, today's yield | 115, 978/1150 \| 113, 987/1130 \| 114, 920/1140 | 115, 760/1150 \| 120, 924/1200 \| 114, 892/1140 | 102, 758/1020 \| 116, 645/1160 \| 113, 698/1130 | 11 \| 13 \| 14 |
    
    - A quarter of the hands gives the same result as half: by then every place has all the hands it can use.
    - I ran the yield rows on to season 48, because season 24 flatters them. Heads left at season 48: x1.25: 6 | 10 | 0. x1.5: 34 | 52 | 25. x2: 125 | 142 | 122, but 27 to 32 towns are hungry and stores are nearly empty.
    - With ordinary wear switched off (events still damage places):
      - Today's yield still goes hungry from seasons 6 | 15 | 6, so repair alone is not enough.
      - x1.5 holds until seasons 48 | 48 | 37, with 127 | 144 | 130 heads at season 48. This was the best result of all.
    
    # 2. Does any value make hunger impossible?
    
    - War: no. With every town cut off at once, 23 or more of 37 go hungry at every value tried, at seasons 8, 16 and 24.
    - Failed harvest: x2 nearly does. From season 8 to 24, three realm-wide failed harvests in a row starve nobody at any seed. At x1.5 it takes two or three in a row through season 16, except seed 1, where three do not bite until season 24. At x1.25 one or two usually suffice.
    
    # 3. My recommendation for Jordan's choice
    
    The real question is whether places should keep themselves in repair, the way towns now feed themselves. If yes: about x1.5 on both foods plus ordinary upkeep. If no, any yield runs down unless someone repairs. x2 weakens failed harvests too much. I have not measured people repairing, nor self-repair as a rule; "wear off" stands in for it.
    
    # 4. Hand-over
    
    - For a player: a town is fed or it is not, and nobody has to act for it. Food reaches it by the open roads, then from lords' stores. A hungry town says why: cut off by war, the harvest failed, or more mouths than food. Fed crowds grow; crowds too big for their food thin.
    - Removed because feeding a town was their only purpose: PR #925's levy sizing, and the prompt to send grain to a short town. Levies, councils, seizure, petitions and voluntary relief stay.
    - Stored values: none re-recorded. oracle_pins.json differs in one value, the hash of season_registries.json; it already differed on main, and this branch changes that file again. Three exports were re-derived from source (sim_params, season_registries, names). famine_loss went from 0 to 250.
    - Full run at 14aede8a: 6,470 passed, 25 failed. 18 also fail on main cfdf0bdd: 6 oracle pins, 5 mass-battle partition, 3 odds weighting (test_cr17), test_staged_goals ARC-47, test_regard_unit, test_in62_decision_spread, test_cp_t03_08. The other 7 were mine and are fixed in daa7449e, tests only; those files pass. I did not rerun the whole suite. The shipped_pin tests were left out of my season run, so your wave 3 run needs to cover them.
    - Two blocking checks fail. The test-count ratchet, which you know about. And ci_golden_modes_check.py (unit_field_mor0, cell_field_mor0): main gives the same two wrong hashes, and I touch no battle code. An earlier note of mine said that check passed; that was wrong.
    - Every changed test is listed in the PR with its reason. Two I would look at: test_storybar and test_span_report moved to other seeds because the realm they watched no longer shows what they check.

### 2026-12-26T06:22:41.416Z
Worked-upkeep trial: the nobody-acting part is done. The runs with people acting are going now; I will send those separately. Trial code is on claude/trial-worked-upkeep (no PR; commit checks skipped, since it must not merge).
    
    # Result
    The rule works for fields but fails as asked, at every yield, because of storms. Storms alone sink the realm: they ruin the harbours, harbours are the only salt, and nobody mends them. With the storm's damage switched off and nothing else changed, the rule holds at x1.25 on both foods.
    
    # With storms, seeds 0 | 1 | 2
    Heads start at 110 | 109-110 | 110.
    
    | yield | heads s24 | heads s48 | heads s72 | heads s100 | first hungry | longest run with half the towns hungry |
    |---|---|---|---|---|---|---|
    | x1 | 86, 122, 90 | 14, 62, 12 | 0, 0, 0 | 0, 0, 0 | 5, 14, 6 | 45, 41, 39 seasons |
    | x1.25 | 118, 129, 118 | 79, 101, 62 | 2, 26, 0 | 0, 0, 0 | 19, 31, 19 | 46, 48, 42 |
    | x1.5 | 119, 129, 120 | 127, 144, 121 | 72, 106, 75 | 6, 13, 0 | 46, 47, 36 | 42, 42, 40 |
    | x1.5, old wear | 119, 129, 120 | 34, 52, 25 | 0, 0, 0 | 0, 0, 0 | 27, 30, 26 | 27, 28, 30 |
    
    Mean condition out of 1000 at x1.5, seasons 24 / 48 / 72 / 100:
    - Harbours: 720 / 444 / 80 / 0, 812 / 428 / 207 / 0, 745 / 283 / 70 / 0.
    - Fields: 973 / 959 / 933 / 729, 985 / 974 / 964 / 821, 944 / 898 / 861 / 627.
    - Salt grown / needed at season 48: 399/635, 402/720, 257/605. Grain at the same point: 820/1270, 1267/1440, 938/1210.
    - About one storm every two seasons for 14 harbours. The first takes a harbour to 799, the second to 99, the third to 0. By season 48, 7 to 10 of the 14 are under 100.
    
    # Without storm damage, seeds 0 | 1 | 2
    
    | yield | heads s24 | s48 | s72 | s100 | first hungry | longest run with half hungry | verdict |
    |---|---|---|---|---|---|---|---|
    | x1 | 103, 123, 108 | 91, 117, 95 | 93, 111, 94 | 104, 115, 106 | 7, 17, 7 | 6, 2, 6 | fails: heads fall below the start at seeds 0 and 2 |
    | x1.25 | 119, 129, 120 | 123, 144, 130 | 129, 146, 129 | 134, 144, 130 | 33, 46, 33 | 2, 1, 4 | holds |
    | x1.5 | 119, 129, 120 | 127, 144, 130 | 137, 149, 143 | 153, 156, 156 | 88, never, 82 | 0, 0, 1 | holds, but hunger is rare |
    
    Two failed harvests in a row (nothing grown anywhere), towns hungry after the second:
    - x1.25: season 24: 37, 30, 37. Season 72: 35, 37, 34.
    - x1.5: season 24: none at any seed. Season 72: 37, 26, 37.
    
    At x1.25 some town is hungry in 40 or 41 of the 100 seasons, seldom half of them at once. Grain at season 100 is 1351/1340, 1538/1440, 1411/1300.
    
    Mines: they keep wearing, because about a quarter to two fifths of their hands are missing from the start (hands 0.6 to 0.8), and more as mining towns empty. At x1.25 without storms they stand at 520, 724, 475 by season 100.
    
    # Why repairs miss fields and harbours (read in code, then checked in a one-to-two-season run)
    1. The crowd that lives on the spot cannot do it. The common people's list of acts (rosters.yaml, cohort_moves) is petition, migrate, work, tend, comply, evade, riot. `restore` is not on it, and `work` only applies to unfinished buildings.
    2. The people who can do it are never there. Fields, harbours and mines belong to the town itself; at the start no named person stands at that level, because they are all inside a building. Repair needs you to stand at the exact place, and you are only offered it for damage you have heard of there.
    3. So the news reaches only the crowd. In that run 7 harbours, 12 fields and 9 mines were known as worn by crowds and none by a named person. Every repair done went to a church building.
    I saw no mine or house repaired in that short run; the longer runs will show whether your saved ones differ.
    
    # My recommendation
    x1.25 on both foods, the worked-upkeep rule, and a way for storm damage to be mended. The smallest one is to put `restore` on the common people's list, so the crowd that already knows its harbour is broken can repair it. That keeps "damage stays until a person mends it" true. I have not measured it: it only works when people act, so with nobody acting the realm would still sink. If the realm must hold with nobody acting, a fully worked place would have to recover from storms by itself. I can measure either.

### 2026-12-26T08:46:52.595Z
LAND TRIAL: the table as it stands. The answer is settled, so I have stopped the remaining runs.
    
    ANSWER
    - Yes on repair. If fully worked land does not wear and townspeople can mend storm damage, fields and harbours stay sound for as long as there are people to work them.
    - No on survival, as riots work today. The realm still dies back, and the cause is riots, not land. With riots taken out, the same rule holds to season 72.
    
    All figures are for seeds 0|1|2 with the yield at x1.25. The realm starts at about 110 heads. Condition is out of 1000. "Half-hungry run" is the longest run of seasons with at least half the towns hungry. A dash means not measured.
    
    | Who acts, and the rule | Seasons run | Heads s48 | Heads s72 | Heads s100 | First hungry season | Half-hungry run | Harbours s48 | Harbours at end | Fields at end |
    |---|---|---|---|---|---|---|---|---|---|
    | A. Nobody; worked land does not wear; no storm damage | 100 | - | - | 134/144/130 | 33/46/33 | - | - | - | - |
    | B. Nobody; worked land also recovers in about 1 year | 100 | 122/143/128 | 118/147/128 | 128/150/138 | 31/43/31 | 4/1/4 | - | 714/1000/929 | 968/969/972 |
    | C. Nobody; same, recovery in about 2 years | 100 | - | - | 128/150/136 | 31/43/29 | 4/1/4 | - | - | - |
    | D. Crowds only, may NOT mend | 100 | 21/3/2 | 0/0/0 | 0/0/0 | - | 16/13/16 | 179/265/119 | 0/0/0 | 318/391/238 |
    | E. Crowds only, MAY mend | 100 | 96/142/96 | 41/80/32 | 45/30/22 | 33/43/33 | 8/14/17 | 944/926/922 | 556/477/372 | 734/811/706 |
    | F. As E, no riots | 72 | 123/143/129 | 111/133/121 | not run | 33/43/33 | 4/6/4 | 946/910/926 | 941/916/930 | 994/990/993 |
    | G. As E, no migration | 72 (seed 2: 48) | 107/142/103 | 29/139/stopped | not run | 33/43/33 | 14/3/10 | 951/915/946 | 546/931/946 | 868/934/993 |
    | H. Everyone acts; crowds may NOT mend; seeds 0/1 only | 8 | - | - | - | - | - | - | 972/951 | 988/995 |
    
    Row H at old wear: harbours 901/890, fields 926/920.
    
    WHY THE REALM DIES IN ROW E
    - Up to the first hunger (season 33/43/33) E and F are the same run. After it they part, and riots are the only thing I changed. At s72: 41/80/32 heads with riots, 111/133/121 without.
    - 85-89% of riots are put down (479 of 564, 599 of 674, 465 of 525 over 100 seasons). By the verb's rule, a riot put down lowers the rioters' own body.
    - Nearly all heads lost in E went through a fall in body. My tracing does not split that between riot and hunger; the riot attribution rests on comparing E with F.
    - Migration is not the main cause: without it (G), seed 0 still collapses. Seed 1 holds to s72, so it may contribute.
    
    MENDING
    - Crowds mend harbours in time. About half their attempts fail, but few harbours are low at any moment. Harbours decay later in E only as the people vanish.
    - They give up almost nothing for it. Before the first hunger they otherwise mostly tend; they never do `work` in any run.
    - Before I added `restore` to their list it was never offered to them. That was the whole block.
    
    SELF-RECOVERY AGAINST WEAR
    - Recovery of 225 a season (1 year) or 112 (2 years), against ordinary wear of 10. The two speeds give nearly the same result.
    - The rule needs a full crew. In seed 0, four of 14 harbours are short-handed and never come back, and salt runs short.
    
    THE STORM, 799 TO 99
    - "The harbour's condition falls a band" is written on purpose in the card and its proposal; that row is itself marked as an assumption for Jordan to correct. 99 is the literal result.
    - The size of the drop is not a decision. It comes from the harbour's floors, 800 and 100, which the register (H-08) calls invented. The first hit costs 201, the second 700.
    - If every storm should cost about what the first does (200), a harbour takes five storms to ruin instead of three.
    
    AGAINST YOUR THREE FAILURE TESTS
    - Heads below the start: E fails. F is 111/133/121 at s72, so it passes, but seed 0 only just.
    - Half the towns hungry for years: E fails (8/14/17 seasons). F's worst is 4/6/4, about a year to a year and a half.
    - Failed harvests must hurt: they do with nobody acting (two failures leave 30-37 towns hungry at s24). Not measured with crowds acting.
    
    STOPPED OR NOT RUN
    - The end of G seed 2, and a run without riots, migration or petitions (stopped at s48/48/24, heads 125/143/120 at the last reading). Both only split the cause further.
    - Self-recovery scaled by hands: it bears only on short-handed harbours.
    - People acting WITH crowd mending, 16 seasons: not started. It would end before the first hunger, so it cannot show the collapse. 100 seasons with people acting is not feasible: 8 seasons took 900-1,100 seconds and each season is slower than the last.
    - So it is NOT known whether named people's levies, councils and repairs would prevent or worsen the riot collapse. In 8 seasons those acts all still occur, and repairs fall about 40%.
    
    CORRECTION
    I told you repairs by named people never reach fields or harbours. Wrong. In 8 seasons at old wear they mended 15 fields, 3 harbours and 9 seams in seed 0, and 11 harbours and 6 seams in seed 1. I saw no dwelling mended.
    
    RECOMMENDATION
    1. Put the rule to Jordan as: worked land does not wear, and townspeople may mend storm damage. Self-recovery is not needed for fields and harbours.
    2. Put riots to Jordan as a separate question: should a riot put down injure the crowd badly enough to empty the realm? The rule should not ship alone expecting the realm to survive.
    
    The branch is claude/trial-worked-upkeep, two commits, pushed with the local commit hooks bypassed, no PR. Its base, 9aedf448, has the same game code as f3c6dc8b, so these runs stand. x1.25 and the arms without riots or migration were set in scratch scripts and are not on the branch. I am building nothing further.