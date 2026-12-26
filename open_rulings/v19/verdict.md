**Yes, once these changes are made.** The plan is aimed at the right things and most of it holds. Four parts must be put right first: the levy, the order in which cards land, the battle promise, and what Jordan is told.

"Ran" means I ran it on `main` as checked out here. "Read" means I opened the text or the code. Everything else is marked.

## What must change, in order of consequence

1. **LEVY: no leave on a lord's own land. Keep the counted vote for land that is not theirs.** I recommend overruling ED-WR-0025, item 1. It was decided on delegation and marked overrulable. The reasons and what to build are under "The levy" below. LEVY then no longer waits for OFFICIALS.

2. **LEVY: make the amount the test.** I ran three worlds for two seasons with the leave removed: 151 tries, 33 taken, *one unit of grain each*, while the dukes' stores fell by 170 to 390. As written the card would pass on that ("some levy is taken, a lord's store rises"), and every army in SUPPLY would starve. Correction: the card owns `rosters.yaml: amount_shares`, now given to TRADE in wave 3; a levy asks for a quarter, half or all of a store; and "Wrong if" gains "over four seasons levies put back less than half of what lords' armies abroad ate".

3. **Part 1, section 4, the landing order: replace "in the order of the tables, top to bottom".** That order lands PLEA before OFFICIALS, RISING before LEVY, ARREST before WOUNDS, MOTION before SUCCESSION, WAR AND PEACE before TOWN WALLS, AFTERMATH before SUCCESSION and WOUNDS, and SUPPLY before FIELDS and TOWN WALLS. Each of those waits for the later one. Use three landings inside wave 2, with one point for Jordan at the end:
   - *first*: OFFICIALS (parts 1 and 2), NEWS, COURT, LEVY, FIELDS, TOWN WALLS, WOUNDS, SUCCESSION, OWN DEED, WORDS, MEANWHILE, RESERVES if its wait is met;
   - *second*: PLEA, SENTENCE, WAR AND PEACE, AFTERMATH, SUPPLY, MATERIALS, ROAD AND HOME, JOINING, WANTS, DRAW, REFUSALS;
   - *third*: RISING, ARREST, MOTION, FIRST QUARRELS, OFFERS, OFFICIALS (parts 3 to 5).

   PLEA and RISING must be read after FIELDS has landed, because FIELDS removes most of the hunger they are measured on.

4. **Battle: write the stop rule and correct two sentences.** "Nothing else in the plan waits for it" is untrue: RESERVES, GROUND, FRONT, RANKS, BATTLE TIDY and SWITCHES wait for UNIT SIZE, directly or through each other. Add to UNIT SIZE: "If the gate still fails at point 2 with the keeping of a line brought forward, the track stops and Jordan is told. EVEN SIDES, ARMS and DUELS land regardless; SWITCHES leaves only the commanders' setting open." On page 1, take "three thousand men do not win by being cut into six units" out of the first wave's promises, and say it may come late or not at all, and that finishing the cell-by-cell rolling Jordan ordered (ED-MB-0167) waits with it.

5. **PAGE: move the list of what waits on you into wave 2.** PLEA says a player who is the lord "sees the plea among what waits on them", RISING says they see the towns that do not answer, and OFFICIALS promises a line for each official. Today that list holds only orders, challenges and replies to letters (`play_surface.py::answers_him`, read), and only PAGE, in wave 3, changes it. Make the waiting list and the officials' lines a small card after REFUSALS, or a player will not see the chains in the wave that builds them.

6. **OFFICIALS: change the bar and split the card.** "Fewer than a hundred things reach the King" cannot be met by officials: 557 of the 753 were news that asked nothing, which Jordan chose to keep (A-32). A builder could meet it only by making the King know less. Count only what asks something of the King, about 196, and require at least half to stop below. Split as in change 3. Strike "a matter left waiting four seasons lapses": PLEA already ends an unanswered plea after one season.

7. **TOWN WALLS: keep one roll for how many men come.** "No roll" goes against Jordan's standing rule that what is in doubt is drawn (A-24, "yes, everywhere"). The review behind that rule names men "raised as asked" as a fault (`18_DETERMINISM_SWEEP.md`, row C-15). The card asks Jordan about the roll without saying so. Build one order with one roll for turnout.

8. **TOWN WALLS: split it in three.** (a) Who stands on the walls, and marches need men. (b) The armies written into the world, and raising a unit as one order. (c) What to do with a won town. ROAD AND HOME and WAR AND PEACE need only (a) and (c). Part (b) must own `loop/effects_army.py` and the rows for raising and forming units, which no card lists; REFUSALS owns one function in that file.

9. **RISING: say who defends a risen town.** Decision B2 says it does not man its walls for its lord. TOWN WALLS says every held town is defended by its people. No card says what a lord's own soldiers meet when they march on it. Give that to RISING, and add "its lord's soldiers stand in it" to the endings in its part 4, since its Notice already counts it as one.

10. **Part 1, section 4, "no two open cards own one file, with five exceptions": this is not true.** In wave 2 cards on different tracks also share `loop/effects_information.py`, `loop/effects_governance.py`, `loop/effects_combat.py`, `loop/matter.py`, `state/gate.py`, `queries/person_q.py`, `offices.yaml`, `boot/realm.py` and `seam/wrappers/mass_battle.py`. Add these to the shared list and name functions. Two are the same function: `_eff_march` (TOWN WALLS, then WOUNDS, then AFTERMATH) and `matter()` (FIELDS, then WOUNDS). Also give `questions_for` to RISING, COURT and WAR AND PEACE: every new prompt needs a line there, and rule 6 stops a session that lacks it.

11. **SWITCHES: do not delete `telling_privacy` without asking.** ED-IN-0515 lists it among the rows that are Jordan's, and decision D says nothing there is changed without their word. Take it off the table or put it on page 1.

12. **SWITCHES: finish the table.** It says it settles every setting that ships off. Nine that sit at their off value are named nowhere in the plan: `sworn_bond`, `scar_excludes_actor`, `season_endurance`, `tension_goals`, `wear_draw`, `territory_yield_scale`, `scruple_temperature`, `self_told_floor`, `combat_wounded_above`. Give each one: on, deleted, or "a dial, not a switch".

13. **ARREST: take the false confession with it, and add a bar.** ARREST makes prisoners be questioned in wave 2, but the repair that stops them confessing to what they only heard of is INQUIRY's, in wave 3. Move `_founded_confession` to ARREST. Its "Wrong if" would also pass with no arrest at all: add "no arrest in two of three worlds, or no prisoner questioned".

14. **COURT: take row `KNOW-052`, and raise the bar.** The row says speaking for your own matter turns it against you half the time or more. The plan leaves it out as having "no reading that it is wrong", while COURT makes the bringer speak first. I ran it by hand: a speech citing no paper turned the matter 174 times in 276 with the realm's own people speaking, and the skill the act uses made no difference. A turned speech also throws out any paper it cites (read). Add "Wrong if a true and papered case is turned by its own bringer more than one time in three". And require at least one decision in each world, not three in all.

15. **Page 1: add three lines to section 6.** FIELDS replaces Jordan's November answer on weather and harvest (A-54), including the steward's skill bearing on the harvest, which the card does not mention. The battle rule may not land. If the roll on raising men is to go altogether, that is Jordan's to say, because it reverses A-24.

16. **PLEA: small corrections.** Its tenth ask, "let us elect our mayor", needs JOINING. Its "mend" ask needs FIELDS' order to mend. Say both. Drop worn fields as a cause of hunger, since FIELDS ends field wear.

17. **JOINING: let empty posts be the limit.** The 94 is Jordan's November ceiling (A-44). On 26 December they said "we don't need a million random characters" (ED-FA-0110). Nobody is raised except to an empty post, 94 stays as the outer limit, and the count is shown at each point.

18. **Six cards have no "Wrong if": GROUND, RANKS, ARMS, DUELS, ARGUMENT, FORGERY.** The plan says every card has one. Write them. DUELS most needs it, as nothing it reads can fail.

19. **Clerical.**
    - Part 7 sends "GOODS/4 craft" to a card called GOODS, which does not exist, and says a smith makes arms from counted ore, which MATERIALS deletes.
    - Part 7 leaves sieges out of v19 while SWITCHES turns besieging on.
    - MOTION's wait for PLEA is missing from part 1.
    - OWN DEED waits for WOUNDS in part 1 and for nothing in part 3.
    - ARMS must land before RANKS' last fitting, and RANKS does not say so.
    - Row `WAR-133` is out of date: 28 kinds of act, fighting and marching among them, are now likelier against someone you hold a grudge toward.

## The levy

**A formality, not a game.** The body that would give the leave governs on the lord's behalf, and the lord may dismiss it. Its "no" is a servant's "no". A lord who governs their own land has nobody to ask, because the game refuses a leave given by the person who wants it (`world_q.consented`, read). They would have to give a town away before they could tax it. In world 0 with the leave removed, 7 of 20 tries were by the very person who held the town.

**The town already has a say.** With the leave gone, 38 of 51 tries in the first season were resisted. They can also hide grain, ask to be spared for a year (PLEA), or shut their gates (RISING). Those are choices with a cost. A second lock in front of them adds waiting.

**The leave also fills the courts.** With it removed, petitions in the first season fell from 16 to 3, 18 to 11 and 14 to 2 in the three worlds.

**What to build.**
- On land you hold and govern: no leave.
- On land a deputy or vassal governs for you: the levy is an order they obey, refuse or ignore. This comes with ORDERS; until then it works as on your own land.
- On land that is not yours: only with a counted vote of Parliament. This keeps Jordan's "licence by count" in the place its design says it can check a ruler, another person's holding (`2026-10-29-resolution-design.md`, I9).
- Officers may levy only where the seat they serve holds the land. This matters: 13 of world 0's 20 tries were on towns someone else held, and two of the three that worked were the King's steward and marshal taking from a cardinal's town.

**The strongest case for the plan's version.** It keeps a decision already recorded, it gives councils something to do, and it could make a strong deputy matter. The third is real, and ORDERS gives it without a sitting and a vote. I have not built or run my version; only the removal was run.

Jordan should be told in one line, because a recorded decision is being reversed.

## The cards

| card | verdict | why |
|---|---|---|
| LEDGER, SPEED, TESTS, BENCH, MEASURE, FIRST LONG RUN | holds | read |
| AIMS, FORMS, OCCUPATION, AGREEMENTS, COURT NAMED, HEADCOUNT, OWN HUNGER, WAR'S HEIRS, EVEN SIDES, SECOND READING | holds | match the decisions and both earlier checks; I reproduced the levy, petition and homage counts |
| UNIT SIZE | holds with a correction | 4 |
| PLEA | holds with a correction | 3, 5, 16 |
| RISING | holds with a correction | 3, 5, 9, 10 |
| COURT | holds with a correction | 10, 14 |
| SENTENCE | holds | read |
| ARREST | holds with a correction | 3, 13 |
| MOTION | holds with a correction | 3, 19 |
| WAR AND PEACE | holds with a correction | 3, 10 |
| AFTERMATH | holds with a correction | 3, 10 |
| OFFICIALS | holds with a correction | 5, 6 |
| NEWS | holds | read |
| LEVY | **fails** | 1, 2 |
| SUPPLY | holds with a correction | 2, 3: worthless until a levy brings in real amounts |
| FIELDS | holds with a correction | 10, 15; its reading of ED-SE-0106 is fair, and "short of hands" is properly marked as open |
| MATERIALS | holds | matches ED-SE-0105 |
| TOWN WALLS | holds with a correction | 7, 8, 9 |
| ROAD AND HOME | holds | read |
| RESERVES, GROUND, FRONT | holds with a correction | 4, and 18 for GROUND |
| RANKS, ARMS, DUELS | holds with a correction | 4, 18, 19 |
| WOUNDS | holds with a correction | 10: order in two shared functions |
| SUCCESSION | holds | read |
| JOINING | holds with a correction | 17 |
| OWN DEED | holds with a correction | 19 |
| WANTS, MEANWHILE, WORDS, DRAW, FIRST QUARRELS, REFUSALS, OFFERS | holds | read |
| STRAWS, QUARRELS, SITES, ROADS, TORN GROUND, ENDING, TELLING, LIES, BUILDING | holds | read |
| ORDERS | holds with a correction | 1: takes the deputy's answer to a levy |
| TRADE | holds with a correction | 2: gives up `amount_shares`; matches ED-SE-0107 |
| PAGE | holds with a correction | 5; also say who the person who has not seen the code will be |
| ARGUMENT, FORGERY | holds with a correction | 18 |
| INQUIRY | holds with a correction | 13 |
| SWITCHES | holds with a correction | 4, 11, 12 |
| MEMORY, LONG PLAY, THE NINE, SEASON TIDY, TOOLS, RECORDS, LAST WORD | holds | read |
| BATTLE TIDY | holds with a correction | 4 |

## Would a player notice

- **Wave 1:** yes, except that the battle promise may not arrive.
- **Wave 2:** yes in the world, but not on the page until change 5 is made.
- **Wave 3:** yes. MATERIALS, TRADE and the deck are all visible.
- **Wave 4:** mostly tidying, and rightly last.

I found no wave 1 or 2 card built only for tidiness.

## Can it be built side by side

No true circle was found in the waits. OFFICIALS holds up the most: as written PLEA, LEVY, RISING, MOTION and SUPPLY all stand behind it, then most of wave 3. Changes 1, 3 and 6 remove most of that. With twelve sessions, wave 2 is possible in three landings and not in one.

## The largest cards' runs

| card | the run | control | the bar |
|---|---|---|---|
| PLEA | can be written in an hour by hand | right | right, once read after FIELDS |
| RISING | by hand yes; the long one is about 7 hours of processor time by the plan's own speed figures, with its two controls | right | right |
| COURT | can be written | right | too low (14) |
| MOTION | can be written | right | right |
| WAR AND PEACE | can be written | right | right |
| OFFICIALS | exists as counts | right | wrong (6) |
| FIELDS | exists | right: each change removed in turn | right; the half-emptied town catches the lazy build |
| TOWN WALLS | trial exists | right | passes on one town in one world; ask for two worlds |
| UNIT SIZE | trial exists and fails | right | right and honest |
| SUCCESSION | can be written | right | right |

I re-ran only the levy on `main`. The other "not yet" readings are the plan's own.

## The rows

I drew 40 of the 987 rows in parts 6 and 7 with Python's `random.Random(19).sample`, over all rows in file order. All 40 sit on a card that can answer them. For 11 I opened the code. Ten are as described: `FOOD-044`, `BND-052`, `CRT-079`, `CRT-087`, `WLD-056`, `WLD-057`, `WAR-049`, `TIDY-012`, `TIDY-060` and `TIDY-119` (the counts in the last two have drifted by a few). One, `WAR-133`, is out of date. The other 29 I judged by their text.

I read every game row marked dropped or left out. The six commits named as fixes are all in `main`'s history. No row marked "breaks" is left out except those shown fixed or false. One left-out row does matter in v19: `KNOW-052` (change 14).

`CRT-078`, that a person's office and backers do not reach the roll in an argument, will be the next thing a player notices once courts work; LAST WORD should put it near the top.

## What holds, and how I know

- 74 cards, and every row's card exists but one (counted by script).
- The levy figures: 26 of 26, 24 of 24 and 17 of 17 refused in the first season (ran).
- FIELDS, MATERIALS and TRADE follow the rulings of 26 December, and mark what is the report's choice rather than Jordan's (opened the rows).
- The 15 to 30 in 100 breaking point is kept, as Jordan ruled (ED-MB-0031).
- Decision A's rule failing its own test is stated openly, with a gate.
- The two questions put to Jordan, where money comes from and whether a smaller town harvests less, are open.

## What I did not check

- No test was run. No trial patch was run.
- The speech test used a small hand-made world and a speech with no paper cited.
- The 350 items carried from earlier plans: I read only the section headings and the first part of the list.
- `content/01` to `04` and most of the forty-two decisions were read only where a card turned on them.
- For the other 29 sampled rows I did not open the code.
