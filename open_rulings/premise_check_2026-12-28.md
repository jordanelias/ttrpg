# Premise check of everything merged 27-28 December, main 160a328dc

The session's messages as sent, in order; later ones correct earlier ones. Reference only.

FIRST READING, whole-game premise check, main 160a328dc. Worlds 0, 1, 2, four seasons each so far (12 seasons), nobody seated. Seasons 5 and 6, hand-made deaths (dukes, King), the pre-merge comparison and the critic are still to come. So far nothing has crashed. Most of the agreements work holds: about 97 in 100 papers reach their reader and most are answered yes or no.

SERIOUS, in the order I would fix them:

1. A HUNGRY TOWN'S PLEA IS NEVER ANSWERED WITH FOOD. 31 sends of grain in answer to a plea, 0 arrived. Of all 131 sends of any kind, 0 arrived.
   - 27 of the 31 were lost on the roll, and the roll is wrong. `engine/season/seam/contest.py:141` (`grade`) does not pass the act's seat on, so the road is measured from where the lord happens to stand, not from the province's store (6 steps where it is 1). The player is shown the right odds: e.g. Uta Falkenrath to Halvarshelm shows 55% to arrive, and the roll gives 12% (300 draws each).
   - Smallest fix: pass `via=getattr(act, "via", None)` in that one call. It is older than these merges (same line in fa660025), but it bites now because OFFICIALS sends the plea to lords who live elsewhere (#976) and OWN HUNGER riots on an unanswered plea (#954).
   - The same line makes every levy one point harder than shown (14 of 14 levies I re-dealt). This touches PLEA, SUPPLY and ORDERS.
   - The other 4 were sent by a lord held captive (Torvi Heljason): the towns of his province go on pleading to a prisoner, who tries and is refused.

2. A LEVY TAKES FAR MORE THAN THE WANT (#984 with #976). In all 8 cases where a store was short and levies succeeded, more was taken than was short: 34 for 7, 22 for 10, 62 for 42, 45 for 10, 72 for 22, 109 for 14, and 67 and 45 in seasons that opened with no want. Causes: the smallest share is a quarter of a town's stock whatever the want, and every officer whose seat pays into the same store levies for the same want (world 2, season 2: 17 tries by 6 officers for 22 grain). `decision/options.py:2405-2416`, `_known_want` at 2426 (a want still counts the season after it was reported).

3. PEACE IS OFFERED BY AND TO PEOPLE WHO CANNOT MAKE IT (#962). 34 peace papers: 0 from the head of one side to the head of the other, 18 to a crowd of townspeople. None was accepted or refused. A jarl of Varfell offers a village crowd peace in the war of Altonia on the Church. The reason `war_other_side` in `decision/options.py` (FORM_REASONS, 2321).

4. HOMAGE IS OFFERED TO PEOPLE WHOSE YES IS THEN REFUSED (#957, #962, #998). About 40 homage papers met a yes the game turned away ("not admitted"), against about 65 whose yes stood. `world_q.admitted_to` 3496; `options._to_lower_unsworn` 2311 lets it through when the maker has not heard of the reader's house.

5. A PERSON KEEPS OFFERING A POST THEY THEMSELVES FILLED: 25 of 25 `confer.held` refusals are of a seat the same person had filled earlier (the King, days before).

6. COURTS: 30 cases refused for want of reach against 5 opened, mostly new territory lords trying to charge the King or a duke (#976 with #958). They are offered what they can never do.

Also seen, not yet sized: in world 0 the King gives up membership of the Crown's own house in season 1 and stays King and its head; the King appoints the rebels' commander Lord Treasurer while that commander is a prisoner of Hafenmark.

Not yet checked: whether 3 to 6 are new with these merges or older. Numbers will be retaken at six seasons.

---

SECOND NOTE, faults confirmed since the first. Six seasons are now done in all three worlds (18 seasons).

A. A KILLING IN A FIGHT IS TOLD TO NOBODY (#994). In world 1, season 6, day 3, Yrsa Vossen kills the Cardinal Justice. At the season's end the killer is the only person holding the death; the Confessor and two cardinals go on writing to the dead man for weeks. Cause: `told_of` (`engine/season/epistemic.py:787`) and `quarrel_heir` (same file) look for a change to the person's `exists`, and a fight's death records a change to `body`. Asked of the same event with the field corrected, `told_of` answers "Arne Himlensendt". Smallest fix: take the dead from the event's own subjects for `person.died`, whatever the field. Deaths planted by hand in the season's accounts (`_die`) write `exists` and ARE told, so a test that kills that way does not see this. n = 1 death in play in 18 seasons, plus the direct call.

B. A TOWN UNDER SIEGE: ITS LORD IS NOT TOLD (#967 with #974, #994). Told: the land's holder 2 of 17, the province's lord 0 of 14. `siege.pressed` is not in `rosters.yaml: taken_kinds` (line 493). So nobody can relieve a siege knowingly.

C. A LOST TOWN: THE NEW PROVINCE LORDS ARE NOT TOLD (#976 with #994). The land's holder hears in 6 to 12 days (works). The lord who judges that province heard in 4 of 36. `epistemic._lords_of` (770) reads only the holder of the land, not the lord's office.

D. TOWNS ARE SEIZED FROM AFAR, AND NOT BY WHO TOOK THEM (#956 with #976). All 6 seizures in 18 seasons were by someone standing in another town. World 0: the Duke of Varfell storms Niedersol; two weeks later his Skald-Chief, at home in another town, "seizes" it and holds it in person. The commander never does. The licence asks whether the seat's HOUSE occupies the town (`world_q.occupying_faction` 4198), not whether the person is there; fourteen more lords can now ask.

E. NO SIEGE OUTLASTS THE TURN OF A SEASON (#967). Of 19 sieges, 11 ended because the besieger marched elsewhere, 6 were lifted on day 1 of the next season, 1 ended in a field, 1 was pressed in the last week and still stands. None was surrendered and none became a storm. Surrender is only offered after a season boundary, so in these worlds it cannot be reached.

HOLDS: a ducal and a royal death planted in wartime are answered well. The seat is claimed by day 19, and the lands, the army, the captive and the war all go with it; 40 and 44 named people hear of the seat. One exception: the dead Duke's own lord's office did not go with the duchy, and the King gave it to the commander of another house. Memory at the limit keeps opinions and fades them 5 in 100 a season.

The comparison with the pre-merge game is running.

---

FINAL REPORT (1 of 2): whole-game premise check, main 160a328dc

VERDICT: the merges run together without a crash and most do what they claim, but the premise breaks at five meetings: food is asked for and does not arrive; a killing or a siege is not told to those it touches; towns are taken by people who are not there; levies take several times the want; and peace is offered by people with no war to end.

HOW. Worlds 0, 1, 2, six unattended seasons each (18 seasons, 39,470 acts), every premise read off those logs first. By hand: the Dukes of Varfell and Hafenmark and the King killed in wartime (engine's own death, resumed from snapshots; without the death the resumed run gives the unbroken run's fingerprint); one lord seated. Control: fa660025, the commit before #943, same worlds, two seasons (its season-1 fingerprints for worlds 1 and 2 are the ones #950 recorded). One blind predictor; one Opus critic, extra high, one round, its corrections applied. My own checks after the critic were not reviewed.

SHOWN TO WORK
- FIELDS: one harvest a year; all 32 hungers were caused by war.
- AIMS: over nine in ten starting aims still held after five seasons.
- OCCUPATION: no town seized in peace (6 seizures, all in a declared war).
- AGREEMENTS, DELIVERED, REGARD: about 97 in 100 papers reach their reader; yes and no are both common.
- OWN HUNGER: both crowd riots came a season after an unanswered plea.
- NEWS: a declared war reaches the attacked head in 3 to 10 days; the holder of a lost town's land heard in 26 of 27.
- SUCCESSION and WAR'S HEIRS (deaths by hand): each great seat claimed on day 19; lands, army, captive and war follow.
- MEMORY: opinions outlive forgotten deeds and fade slowly.
- OFFICIALS: 31 of 35 hungry pleas go to the province's own lord. Challenges fell from 68 to 35 over two seasons.
- WAITING: with a lord seated, three towns' pleas appear and stay listed.

FAULTS, WORST FIRST

1. Relief does not arrive (#954 meets #976; the root is older). Player sees: the town begs, its lord sends grain, the grain is lost, the town riots. 52 sends for a plea: 2 arrived, 45 lost, 5 refused because the lord is a prisoner. `engine/season/seam/contest.py:141` drops the act's seat, so the road is measured from where the lord stands. One case: 55% shown, 12% rolled (300 draws). Fix: `via=getattr(act, "via", None)` in that call. It also makes levies through a seat one step easier, as shown to the player. Separately, pleas should pass over a lord in custody.

2. A killing in a fight is told to nobody (#994). 1 of 1 in play: the Cardinal Justice dies, only the killer knows, colleagues write to the dead. `epistemic.py:787` and `:812` read a change to `exists`; a fight writes `body`. Fix: reuse the test `loop/witness.py:412` already has (critic's pointer).

3. Towns are seized from afar (#956 with #976). 6 of 6 seizers stood in another town; none was the commander who stormed it. Before the merges 8 of 13 stood in the town. `world_q.py:4198` asks only the seat's house. Fix: require the seizer in the town, and check the commander is offered it, or nobody will seize.

4. Levies overshoot (#984). 12 of 12 cases took more than the shortage at the season's opening, e.g. 208 for 26, by five people. `options.py:2405-2416`: the smallest share is a quarter of a town, and grain already levied for the same want is not taken off. #984 declares that a report lasts one season; the rest is new. Fix: take the lesser of the share and the want, less what the levier knows was already taken.

5. The King can leave his own house and stay King (0 heads before in two seasons, 1 now; world 0). Fifteen Crown towns and six provinces then belong to no house until the end. `options.py:399-404` already bars this on one route; it came by another, which I did not trace. By reading only (critic): such towns also have no defender and no one is told they fall. Fix: apply that bar on every route, at least to a head.

6. Sieges and lost towns are not told (#967, #976, #994). Of a siege: the land's holder 0 of 13, the province's lord 0 of 10. Of a town taken: the province's lord 1 of 16. Fix: a siege needs its own told kind (adding it to `taken_kinds` would say the town fell); `epistemic._lords_of:770` should include the lord's office.

7. Peace from bystanders (#962). 46 papers, 0 from one side's head to the other's, 26 to a crowd, none answered. `options.py:2307`. Fix: the maker heads or wages one side, the reader the other.

8. A duel breeds the next duel, and gifts count as wrongs (#976). Of 167 challenges, 27 rest only on a wound (at least 15 from a duel the challenger had accepted), 57 only on ordinary acts such as a gift or a decree, 5 on a victory by a fellow of their own house. The forgiveness a duel leaves is dated before its own wound (`person_q.py:224`, by reading). Fix: date it to include the fight.

9. A dead duke's own province office goes to an enemy (#976 with #977). 2 of 2: the King gives it to the commander of another house. Also in play: a prisoner made Lord Treasurer; the Duke of Varfell given a command through which he marches on his own town. Fix: let that office follow the duchy.

10. A plea outlives the hunger: Halvarshelm, fed since season 3, is sent grain in seasons 4 and 6. `world_q.py:9917`. Fix: drop it when the town is fed.

11. Offers that cannot succeed: `construe` refused 1,172 of 1,172 (older, now commoner); 51 cases outside the court's reach (older; 27 before, 16 now); 77 yeses to homage refused (#957 declares part). 1,849 of 16,060 refusals give no reason (#981).

KNOWN OR RULED, confirmed: no siege outlasted a season's turn (19; 6 lifted for want of food, 11 left by choice), so surrender was never offered (#967 names the short armies); a post re-offered by whoever filled it, 31 times (#974); first blood 162 of 167 (#962); one march a province a season.

CORRECTIONS to my earlier notes: new lords account for 19 of the 51 out-of-reach cases, not most; the siege and lost-town counts above replace 2 of 17, 0 of 14 and 4 of 36, which counted forgotten news and own-side marches; levies are made harder than shown by the `via` fault in the sample I re-dealt, not proved for all.

NOT REACHED: HEADCOUNT's share; a war closing for want of anyone to wage it; surrender; starting papers (#1001); by-hand odds of an answer; the speed merges' sameness (determinism only); any fight death's succession. Full suite not run. No repository file changed.

WORLD 0, AS A PLAYER WOULD TELL IT
Season 1. The Duke of Varfell declares war on Hafenmark, Hafenmark on the Church, and far Altonia on three powers in one day. Varfell storms Niedersol; two weeks later his Skald-Chief, at home, puts their own name on it. The Church takes Erzbach. The King fills three posts, spends the month offering them to others, and then quits his own house.
Season 2. Three towns starve behind the fighting and beg their lord, who sends grain that never arrives. Varfell sits down before Rendstad twice and goes home hungry. The army's commander, fighting Hafenmark, is beaten and taken.
Season 3. Two starving towns rise and are put down. Varfell declares war on the Crown, whose lands now belong to no house. The King makes the captive commander his Lord Treasurer. The Church storms two more towns; the Queen and the Prince fight a duel.
Season 4. Hafenmark wins one town back; Varfell enters Gelbgrund and Rendstad, and again the Skald-Chief claims both from home.
Season 5. Duels everywhere: the King, the Princess, a cardinal, mostly between the same pairs. The Church is beaten off. One load of grain gets through at last, to a town the enemy now holds.
Season 6. The same towns hunger. The lord of one province riots in it, twice. Varfell takes Holzbrück. No peace has been made.

The table follows.

---

FINAL REPORT (2 of 2): the full table. FIRES = seen in unattended play; EXECUTES = made by hand. n = 18 seasons (worlds 0, 1, 2, six each) unless said. "x" marks where two merges meet.

PR | premise | what was seen | verdict
948 | a town loses only the hands it sent | 32 of 32 hungers were "cut off by war", none for want of hands; the share itself not re-measured | NOT TESTED directly
950 | aims last through a quiet season | starting aims kept after five seasons: 102 of 110, 99 of 108, 99 of 107. The same six people drop the same founding aims in the first four weeks in every world (Carin Vedel, Yrsa Vossen, Annika Feldhaus, Nessa Grindvold, Joren Bergvall, Aldric Hann). All aims held grow to 318-350 | FOLLOWS, FIRES
953 | a war passes with its seat | two dukes and the King killed by hand in wartime: their seats' wars stand under the new holder | FOLLOWS, EXECUTES. Closing when nobody can wage it: NOT REACHED
954 | ask first, then riot | 2 crowd riots, each a season after an unanswered plea, one for each hunger | FOLLOWS, FIRES
954 x 976 | a lord answers a plea with food | 52 sends: 2 arrived, 45 lost on the roll, 5 refused (sender a prisoner, 5 of 5) | DEPARTS, seam/contest.py:141
956 | only marching soldiers occupy | 6 seizures, all in a declared war | FOLLOWS, FIRES
956 x 976 | who seizes | all 6 from another town, none the commander | DEPARTS, world_q.py:4198
957, 979 | terms reach the reader | about 97 in 100 papers known to the reader | FOLLOWS, FIRES
998, 1000 | yes or no, once, by regard | worlds 1 and 2: 151 yes, 219 no, 5 papers with both on record; by-hand odds not repeated | FOLLOWS, FIRES
957, 962 | homage is offered to those who can swear | 77 yeses to terms refused "not admitted", 108 stood | known limit in #957, wider than declared (world_q.py:3496)
962 | a reason for each form | decrees spread over six forms (22 to 89 each). Peace: 46 papers, 0 between the two heads, 26 to a crowd, none answered. First blood 162 of 167 challenges | decrees FOLLOW; peace DEPARTS, options.py:2307; first blood a known limit in #962
958 | a case names its court and is ruled there | the cases followed were ruled by the bench named; one took season 1 to season 4 (world 2). Cases refused for reach: 51 | FOLLOWS once opened; the offer DEPARTS
961 | my own failed act is no wrong done me | no challenge rests on one | FOLLOWS, as far as challenges show
963 | own land without leave; a town can resist | 21 taken, 27 resisted, 27 refused for want of leave on others' land | FOLLOWS, FIRES
984 | levy only for a want, never past it | 12 of 12 cases with grain taken took more than the opening shortage: 34/7, 67/0, 22/10, 27/0, 62/42, 45/10, 45/0, 208/26, 72/22, 109/14, 126/0, 30/10 | DEPARTS, options.py:2405-2416
965 | the opinion outlives the memory | 16 and 19 of 46 named at the limit after six seasons (worlds 0 and 2); kept opinions fade 5 in 100 a season | FOLLOWS, FIRES
966 | one harvest a year; peaceful towns do not starve | one harvest, in season 3; every hunger caused by war; no town grew twice in a year; storm damage mended in all three worlds | FOLLOWS, FIRES
974 | news by rider | a declared war reaches the attacked head in 3 to 10 days; a lost town reaches the land's holder in 26 of 27, in 6 to 22 days | FOLLOWS, FIRES
974 | an emptied seat is known to nearly all | 34 to 44 named people held word of it | FOLLOWS, EXECUTES
974 | who fills a seat knows it | 31 of 31 "already held" refusals are of a post the same person had filled; the King hears of his own appointment 6 to 12 days later | known limit in #974, older (50 before, 23 now, over two seasons)
977, 980 | an empty great seat is claimed and its lands follow | 3 of 3 claimed on day 19; lands, army, captive and war follow | FOLLOWS, EXECUTES
977 x 976 | what the dead held goes with the seat | both dead dukes' own province office goes to the commander of another house, by the King's gift | DEPARTS
981 | every refusal says why | of 16,060 refusals 1,849 give no reason; 775 times the same act was refused again the same season for the same stated reason (any news of the subject reopens it, which is the rule) | PARTLY, deliberate.py:447
986 | what is put to the player waits | lord of the T17 province seated, picking nothing, world 1, two seasons: three hungry towns' pleas appear in season 2 and stay listed, with one order | FOLLOWS, EXECUTES
976 | a plea is heard by its province's lord | 31 of 35 hungry pleas | FOLLOWS, FIRES
976 | only the wronged may challenge | 167 challenges: 57 rest only on ordinary acts, 13 only on a victory or arrival (5 by a fellow of the same house), 27 only on a wound (at least 15 from a duel they had accepted) | PARTLY, person_q.py:224, 403, 459
967 | a town is besieged or stormed | 19 sieges: 11 left by the same commander, 6 lifted on day 1 for want of food, 1 ended by a field, 1 still new | FOLLOWS, FIRES; surrender NOT REACHED
967 | armies march at enemies | 117 marches: 85 in a declared war, 29 onto ground their own side holds, 3 with no war (through an office of another house) | FOLLOWS, bar the 3
967 | a hungry army goes home | 6 of 6, on the season's first day | FOLLOWS, FIRES
994 | a death is told by name | the season's own death, by hand: told to kin and sworn in 0 to 18 days. In a fight: 1 of 1, nobody but the killer | DEPARTS, epistemic.py:787, 812
994 x 976 | a taken town is told | the province's lord 1 of 16 | DEPARTS, epistemic.py:770
994 x 967 | a siege is told | the land's holder 0 of 13, the province's lord 0 of 10 | DEPARTS
1001 | holders know their papers | not read | NOT TESTED
943, 964, 969, 978, 999 | same results, faster | not compared before and after; world 0's season 2, resumed, gave the unbroken run's fingerprint | determinism only
951 | a rule | nothing to run | DROPPED

The before-and-after figures (two seasons, three worlds, fa660025 against 160a328dc): acts 12,111 to 13,172; refused acts 5,154 to 5,870; challenges 68 to 35; wars declared 10 to 20; towns seized 13 to 3; burned 6 to 0; papers to a crowd 3 to 51; people leaving their house 3 to 7; hungers 8 to 8; pleas filed 117 to 43.

---

ANSWERS to your three notes (read after I sent the final report). The six-season run with the one-line fix is going now on a second copy, world 0; its reading follows. These counts are mine; the critic did not see them.

1. SIEGES: what lifted them (19). CORRECTION: 7 lifted on day 1, not 6; 10 left, not 11. In world 2 Vaynard's order to march off was refused, so he was still before Halvarshelm when the season turned.
- The 7 lifted on day 1: all UNFED. Each besieger's store was all but empty that day: Varfell's duchy 2, 1, 0 and 2 grain (needs 60, 60, 200, 60); Hafenmark's T8 store 0 and 0; the Crown's duchy 6 (need 40). Peace heard: 0. No peace was accepted in any of the 18 seasons.
- The 10 who left: 5 sat down before another enemy town; 2 stormed another enemy town and won; 3 went to a town of their own side that had fallen or been entered, and found nobody to fight.
- Of the other 2: 1 ended when the besieger lost a field; 1 was pressed on day 84 of season 6 and still stands.

2. DEATHS OF NAMED PEOPLE, 18 seasons, about 46 people a world
Cause | deaths | the road, and where it ends
murder or a fight not agreed to | 1 (the Cardinal Justice, by Yrsa Vossen) | 24 fights tried, 21 refused, 3 fought. Most refusals: the target was not there. 9 captures tried, all refused.
duel | 0 | 84 duels accepted, 81 to first blood, 2 until one yields, 1 whose paper I could not read; none to the death (one such challenge was issued). 73 wounds, 22 of them leaving a tenth of health or less. A duel ends at its term, so the wound is the end of the road.
battle | 0 | 61 fields; 20 commanders (counted by world). By ruling, a named person is not cut by their troops' losses and does not die in the field (`effects_combat.py`, "WOUNDS (A2; ED-898)"). They are taken instead: 6 fields took prisoners.
illness | 0 | 37 spells. A spell kills only on a failed roll by someone already weakened; any other result leaves at least 1 of 1,000 (`loop/matter.py:1397-1401`). None met both.
age | 0 | age only raises the chance of a spell, from 45. The oldest is 67. No separate death by age.
hunger | 0 | named people do not eat from the town's store; hunger only makes spells likelier.
execution | 0 | no court in `arrangements.yaml` can order one: its sentences are bans, custody, oaths, seats, papers.

Wounds given: 76 (73 in duels, 3 in fights not agreed to). None killed later. They mend: 86 seasonal mendings and 40 successful tendings. People at a tenth of health or less at some season's end: 32 (11, 12, 9), three of them at 1 in 1,000 (the Duchess of Hafenmark for two seasons). Nobody who was at a tenth or less was wounded again.

Plots: 77 laid against 36 targets (14, 12, 10); 76 still stand, none was carried out. Most hold two people, the largest six. Every plot is against the holder of a seat. The only act that reads a plot is enlisting another member. No act carries one out, and holding a plot is not among the grounds for a fight (`options.py:1156` on: war, crime, duel, defence, enmity). 6 fights and 6 captures were tried on someone the attacker also plotted against; none came off.

PRE-MERGE GAME, same worlds, two seasons (all I have): 0 deaths before, 0 now. Duels accepted 33 before, 18 now (I count 19 by another route); before, all by "until one yields", now nearly all first blood. Wounds in duels 43 before, 19 now; leaving a tenth or less, 22 before, 6 now; fights not agreed to that wounded: 1 before, 2 now. Illness spells 12 and 12. Plots 39 before, 44 now. So these merges did not close the roads; they made duels fewer and milder.

3. OLDER OR NEW, faults 3 to 6 of my first note (two seasons, three worlds, before and now)
- Peace from bystanders: NEW (no peace paper before; 4 now).
- Homage whose yes is refused: NEW as a sight. Before, no agreement was ever answered (0 accepted in #957's own first reading); the admission rule itself is older.
- Re-offering a filled post: OLDER, and less common (50, now 23).
- Cases out of reach: OLDER, and less common (27, now 16).
- And the levy overshoot (2 in that note): NEW (2 grain levied before, 134 now).

4. FOR THE RANKED LIST
- A head leaves their own house and stays its head: 1 in 18 seasons (the King, world 0, season 1, day 73), 0 in 6 before. It is number 5 in the final report. Ten people in all left a house; seven kept an office in it.
- A prisoner given high office: 1 in 18 (world 0, season 3, day 39: Lisbeth Ehrenwall, held by Hafenmark since season 2, made Lord Treasurer). Put it beside number 9. The gate that would ask whether the appointee is in custody is `confer`'s; I have not traced why it does not.

---

THE RUN WITH THE ONE-LINE FIX: world 0, six seasons, `via=getattr(act, "via", None)` at `seam/contest.py:141`, on a separate copy. Season 1's fingerprint is the same in both runs; they part in season 2. One world, one run each: from season 3 the two play differently, so small differences are not evidence of the fix.

VERDICT: food now arrives about half the time and one riot is avoided, but it does not shorten a hunger, and half of what arrives goes to towns already fed.

As merged, then with the fix
- Sends for a plea that arrived: 1 of 20, then 6 of 19. Of those that got as far as the roll: 1 of 15, then 6 of 11.
- Lost on the roll: 14, then 5. Refused: 5, then 8; those 8 I did not sort by cause.
- Crowd riots: 2, then 1. Schmiedhof, which rose in season 3 as merged, was sent 20 grain that season and did not. Halvarshelm's grain was lost again, and it rose.
- Hungers begun: 7 and 7, all from war. The towns starving in season 2 were fed again in season 4 in both runs.
- Levies resisted 9, then 4; taken 5, then 7. This fits the fault making levies harder than shown.
- Fields, wars, challenges, agreements: about the same.

WHAT A PLAYER WOULD SEE THAT IS STILL WRONG
1. The plea outlives the hunger, and now it costs real grain. Of the 6 loads that arrived, 3 went to a town still marked starving and 3 to a town already fed: Halvarshelm and Schmiedhof in season 5, a season after they recovered, and Gelbgrund late in season 5. The province's store (T17) falls from 114 grain to 5; as merged it ends at 86. So number 10 in the report (`world_q.py:9917`, drop the plea when the town is fed) should land with this fix.
2. Grain sent to Erzbach is not eaten. The Church has held Erzbach since season 1. Its old lord sends it 20 grain twice; at the end of seasons 4 to 6 its store holds 19, 18 and 17, no need is read for it, and it is still marked hungry when the run ends. I did not trace why: it looks as if nobody is living there to eat. So a lord also goes on feeding a town the enemy holds.
3. A load leaves for a town cut off by war and gets in: 3 of 6 did, all to towns whose hunger was "cut off by war". The blockade stops what a town draws by itself, and not what a lord sends. Whether that is meant is not mine to say.
4. A captive lord is still asked. The towns of T7 send their pleas to Torvi Heljason, as before.

No repository file was changed. Everything you asked for is now answered, except why the prisoner could be made Treasurer, which I left untraced.
