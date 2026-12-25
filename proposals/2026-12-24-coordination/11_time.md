# The season and time: adjudicated

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing. An input to the stage-4 plan; merging it ratifies no row.

Adjudication of `06_time.md` (its disagreements, §2 rows 1 to 20, here **X1** to **X20**; its span changes **S1** to
**S9**; its open questions) and of `07_days_season_map.md` (the day season cut against the code, whose pieces are
written here **M.A**, **M.B1** to **M.B4**, **M.C**, **M.D1** to **M.D11**, **M.E**).

| key | source |
|---|---|
| TM *n* | `origin/claude/quirky-davinci-5ti0g2` at `43c59d319`, `proposals/2026-12-23-season-time-model_part`*n*`.md`. TM 12 §B is the current statement |
| R*n* | Jordan's rulings, TM 2 §2. Fixed. "TM 2 §8, *n*" is his words verbatim, item *n* |
| SI | `origin/claude/epic-allen-o75h44` at `552aa34e`, `proposals/2026-12-24-season-idea-adjudication.md` |
| BR, NP | `origin/claude/bold-gauss-sswsdx` at `292f6e57`: the opening brief, and the next-plan draft (not adopted) |
| MAP | `07_days_season_map.md` in this directory, as it stood at 409 lines (it reads TM 12) |

**How to read a row.** *Standing* is Jordan's words and where they are recorded, or **our call** (decided here by
CLAUDE.md §0's five steps; he may overrule it). *Owner* is the one function or data file the rule lives in; paths are
under `engine/season/` unless they start `architecture/`. *After* is what must land first. *Shows it wrong* is a
one-season or hand-built-world test that observes game state (§0.4 cl.6). *Overrules* names what loses.

**The day track uses MAP's pieces, not `06_time.md`'s D rows.** MAP cut them against the code and found one piece
that cannot be divided. Crosswalk (06 → here): A1 → M.A; D1 → M.C; D2 → M.B1; D3 → M.C and M.D1; D4 → M.B2, M.C,
M.D5, M.D9; D5 → M.B3, M.D1; D6 → M.D6; D7 → M.B4; D8 and D9 → M.D3; D10 → M.D2, M.D10; D11 → M.D5; D12 → M.D7,
M.D8; D13 → the re-record at each group's close (§5).

**Not verified here.** No code was run. Each owner function named was confirmed to exist (one search per symbol on
this tree); only `world_q.py::at_war`, `_eras`, `strife_in_force`, `ERA_CONDITION_READERS` and
`fixtures.py: rival_precedence` were opened. `04` Part D rows, A-21, A-62, A-63, A-64, `ED-FA-0058`, `ED-FA-0059`,
`ED-FA-0080` and `rosters.yaml: occasion_answers` were not opened; MAP's line numbers and its "not found in the
code" findings are MAP's. `13_content.md` held its head only and the verb adjudication was not yet in this
directory, so rows that lean on them say so. `python tools/validate_ed_citations.py --path` on this file reports:
`ED-FA-0080` is in the ledger on `epic-allen`'s branch only; `ED-IN-0516` is in no ledger on this tree
(`06_time.md` §5, 12 says the same); `ED-IN-0405` and `ED-FA-0058` read `proposed` in the ledger although the code
comment and the sources call them ruled. Those four records are owed by whoever closes the ledgers. An uncommitted `workplans/valoria_workplan_v17_part5.md` was not read.

Sections: 1 the seven decisions the rest hangs on; 2 disagreements; 3 buildable pieces; 4 dropped; 5 build order;
6 for Jordan.

## 1. The seven decisions the rest hangs on

1. **Two tracks, built at once.** TM 12 B7 puts the day season fifth of nine. That order is a priority, not a
   dependency: the span track (S rows) and the day track (M rows) share no owner function. Inside the span track
   B7's order is a real dependency and is kept.
2. **Days are built as five stretches of eighteen days, and no further in this plan.** Every act and event gets a
   day; people still choose five times a season; no reply comes before the next stretch. Stopping only when
   something needs a person (M.E) is not built until a played stretch build shows the eighteen days are felt. The
   stretch build is a prerequisite of M.E in any case, so the order costs nothing.
3. **The day core (M.C) is one piece, one session, one re-record** (MAP §2.2): the stretch, the day on each act,
   the fold's order, the dates that fire and the stamp on what is learned are one fact read in five places.
4. **One reading of "a major trouble stands", read by the era rule and the ending alike.** It extends the table
   the code already owns (`queries/world_q.py::ERA_CONDITION_READERS`, by its own comment "the one table of the
   era's named conditions"); TM 12 B4's table is that table read per place and per matter, not a second one.
5. **What the two fives count.** The meeting five counts a day two people give each other that you started (R11, no
   qualifier). The written five counts every written piece that is not an order (R1, R2). An order is anything
   that goes to someone under you (R13): a test on the addressee, not a list of verbs.
6. **No trouble can end today, so the ending cannot be reached** (TM 12 C1). Ways to end a trouble belong to the
   verb adjudication; this file names them as what S4 and S8 wait for and adds none.
7. **Nothing lands switched off or without a value** (CLAUDE.md §0.2). Winter roads and a rank-weighted draw among
   callers are dropped, not shipped at a neutral setting.

## 2. Disagreements

| handle | what will be built | standing | owner | after | shows it wrong | overrules |
|---|---|---|---|---|---|---|
| X1 what the five counts | One of the five is spent when a meeting or fight you started begins; up to three things done in it spend one. | R11; "no" to a slot for everything done in person (TM 2 §8, 14) | `decision/choose.py::pack_scenes`; the per-verb fact in `data/verb_table.yaml` | M.C, M.B2 | Hand-built: a person starts six one-thing meetings; the sixth is not packed. One meeting with three things leaves four. | SI §7.1 "of consequence" |
| X2 a refused approach | A "no" from the person approached spends none of the five, spends the day and the road, and both remember it; no limit on tries. An act the rules turn away costs its days and no count; a lost roll is a meeting held and counts. | no count: "I think proposing a refused scene shouldn't cost a slot" (TM 2 §8, 3), later than A-62. The day, and the last sentence (MAP §3.3): our call | `loop/deliberate.py::deliberate` (the debit); `decision/budget.py::budget` | M.A, M.D3 | Hand-built: A approaches B, B says no. A's count is unchanged, A's day is gone, both hold a memory of it. | SI S11 and TM 8's limit on tries; `04` Part D row 51 (through M.A) |
| X3 office holders' extra room | An office holder hears more than one caller in a day, by rank (2, 3, 4, 5); nobody gets extra meetings to start. | R3 (not withdrawn). Read as callers a day: our call, since R11 already frees answering from the count, so days are all R3 can still add | `decision/budget.py::budget`; values in `data/fixtures.py` | M.D4 | Hand-built: three callers on one day reach a duchy holder and all are heard; the same three reach a person with no office and one is. | SI §8 decision 3 ("R3 unnecessary") |
| X4 long work | Long work uses up its days and holds the person where it is; a day given to a visitor is added to the work's length. | "long jobs using up days" (R23); the visit is TM 9 §2 (the ruled model) | M.D8's state on the person; `decision/budget.py::budget` | M.D8 | Hand-built: a 20-day job with one visit ends on day 21, and the person starts nothing in another place meanwhile. | SI S6 "holds your place, not your days" |
| X5 what the written five caps | Every written piece that is not an order counts, announcements included; the first reply to you is free and may only answer what was asked. | R1, R2; "a cap on the amount of paperwork … to prevent spamming" (TM 2 §8, 25). "Only answer": our call (else thirty petitions are thirty free letters) | `decision/choose.py::pack_scenes`; `data/verb_table.yaml` | M.C, M.B2 | Hand-built: six announcements sent, the sixth is not packed; a sixth piece addressed to someone under the writer is. | SI §7.1, NP §3 ("writing that asks") |
| X6 calling a gathering; BR's paperwork list | A call is an order when everyone called is under the caller, otherwise one written piece; the caller attends and it is one of their meetings; for those called it came to them. `issue`, `warrant`, `revoke`, `assign_troops` to someone under you are orders. | R13 applied; attendance is TM 9 §2 | X21's test; `loop/effects_governance.py::_eff_convene` | M.D5, M.D6 | Hand-built: a holder calls only their own officers and the written count does not move; adds one outsider and it moves by one. | BR §3; SI S5; TM 10 §3 |
| X7 a meeting held on an order | It spends one of the five of whoever holds it. | our call: R11 caps what you start and the one carrying the order starts it; counted against nobody, a lord and a willing officer meet without limit | `decision/choose.py::pack_scenes` | M.D5 | Hand-built: an officer who has started five meetings is ordered to hold a sixth; it is put off or refused, not held. | SI §7.1 (silent on the count) |
| X8 small talk | A day about a place carries up to three acts that only tell or ask, to people there, taking none of their day; an office holder is reached only as a caller. | "no" (TM 2 §8, 14); fieldwork as its own scene (`ED-IN-0516` (1)). Three: our call, the shipped `interactions_per_scene` | `data/fixtures.py: interactions_per_scene`; `data/verb_table.yaml` | M.D9 | Hand-built: four small things tried in one such day, three happen; the people spoken to keep their whole day. | TM 9 (unbounded); TM 4, TM 8 (one a turn) |
| X9 idle player | Days run on with nothing planned; the player may halt them. | "stops for a person only when something needs them" (TM 9 §2) | `harness/play_surface.py` | M.D10 | A season with an empty plan reaches its end with no stop raised for idleness. | SI S10 |
| X10 who is seen first | Nothing. Callers past what a person can hear in a day are ordered as acts are ordered today, and the ones not heard are told "another day". | `rival_precedence="hash"` ships, marked ruled by Jordan on 2026-12-16 in the code (`ED-IN-0405` call (1), `data/fixtures.py:651`; the ledger row reads `proposed`). Not building a draw: our call, no weight for rank exists (MAP §1.9, D4) | `loop/resolve.py::_canonical_order` | M.D4 | Hand-built: the same three callers in two input orders are heard in the same order. | SI §2, TM 9, TM 12 "the existing draw weighted by rank": no code does it; the drawn arm is off and its odds are skill. `04` Part D row 36 still asks for it and is not edited |
| X11 drawn into a scene | It does not spend one of your five. | R11 | `decision/choose.py::pack_scenes` | M.C | Hand-built: a person named in six meetings others started still has five to start. | BR §5 |
| X12 day figures | TM 12 B1's starting values, each one configured value. | R23 ("lengths adjustable") | `data/fixtures.py` | M.C, M.B3 | - (values, not rules) | BR §3's figures, which fall inside "long work 10 to 30" |
| X13 ninety days | Ninety. | R23 | `data/fixtures.py` | M.C | - | SI "my assumption" |
| X14 obedience | Nothing new: `comply` and `evade / defy` exist. Missing is regard for the giver weighing in the answer (M.D5). | `ED-FA-0059` | `decision/choose.py::settle_answers` | M.D5 | see M.D5 | SI §7.3 item 7, §9 |
| X15 wording | "a standing rule of a place or office you run", everywhere. | TM 2 §8, 27 | - | - | - | SI §7.1 "a setting of your own seat" |
| X16 the reader | TM 12 B3 is its design; another session is building it. | R24 | `harness/chronicle.py::tell` | - | S1 | NP stage A ("not yet written") |
| X17 is the ending in the plan | Yes: R28 says the ending is certain, and the shipped one is rolled (`ending_draw=True`). | R21, R28 | S8 | S4 | S8 | NP §4 |
| X18 build order | §5. | our call | - | - | - | NP §1 (Time waits to be shown); TM 12 B7 read as one queue |
| X19 a failed journey | A bad throw makes it slower; only an obstacle stops it; one that cannot start costs nothing; one turned back costs the days ridden. | our call: NP §2 and TM 12 B1 state two halves of one rule | `loop/effects_migration.py::_eff_move`, `_turned_back` | M.D1 | Hand-built: a blocked road met on day 4 of 7 leaves four days spent, none returned. | TM 8 ("a blocked road gives time back"); today's "sent home at once" |
| X20 winter roads | Not built. | our call: no value exists, TM 6 measured one more step a leg cutting reach badly, and a neutral setting is a thing switched off | - | - | - | TM 12 B1 and its "say if wrong"; TM 4, TM 5, SI §4 |
| X21 the orders list (06 §5, 4) | "Under you" is one test on the addressee: holds an office beneath yours in the chain, is sworn or retained to you, or is a unit you command. The empty `management_orders` roster is deleted. | R13, later than A-104 and answering what the list was held for | one query built on `queries/world_q.py::commands` and `queries/faction_q.py::subordinates` | M.D5 | Hand-built: one verb sent to a subordinate and to a peer; only the second spends a written piece. | SI §8 decision 6 "a list"; A-104's held list |
| X22 a named person (06 §5, 5) | Every order is carried out by a named person; one sent to an empty post lapses and the giver learns why. | our call: every act is already somebody's | `queries/world_q.py::writs_addressed` | M.D5 | Hand-built: an order to a vacant office produces no act, and word of the lapse comes back. | SI §8 decision 5, second option |
| X23 one reconciliation before the season | Not built. | R10 (a plan, not a commitment), R9 | - | - | - | Jordan's own sketch (TM 2 §8, 25; recorded as "an idea, not a ruling"): it tells the player what their character cannot know, or goes in circles (SI §0) |
| X24 terms counted in seasons | Oaths, petitions, the docket's lapse and the window to answer a challenge stay in whole seasons. | our call (TM 12 B2 "unchanged"); MAP §1.5 leaves the challenge window undecided | `queries/world_q.py::lapsing_items` and the readers MAP §1.10 lists | - | - | - |

## 3. Buildable pieces

### 3.1 The spans, strife, eras and the ending

| handle | what will be built | standing | owner | after | shows it wrong | overrules |
|---|---|---|---|---|---|---|
| S1 the span report | In progress in another session; not specified here. It reads the five spans per act, writes nothing, and marks strife "from today's strands" and eras "as cut today". | R24, R4 | `harness/chronicle.py::tell` | - | The same seed gives the same `World.content_hash()` with and without the report run. | - |
| S2 what prompted each act | Each act records the act or event that prompted it. | our call; R24's story span reads nothing without it (`hole_register.yaml` `H-1596`) | `state/attribution.py` | - | One season: an answer to an order names that order as its prompt; an act nobody prompted names none. | - |
| S3a ways for a trouble to end | Owned by the verb adjudication (`02_verbs.md` rows 17, 20, 22): peace by letter or envoy, surrender, pardon. Named here only as what S4 and S8 wait for. | `ED-FA-0058`, `ED-FA-0080` | `queries/world_q.py::at_war` (peace is the release of the commits that wage it, by its docstring) | - | Hand-built: both sides' wagers release; `at_war` reads false and the war's matter closes on that act. | - |
| S3c the standing-trouble reading | One query returns the matters standing (kind, place, sides, when opened, major or not), read from the existing condition readers; `strife_in_force`, `_eras` and `endings_reached` read it and nothing else. | our call. Jordan's "thresholds and densities and saturations" (TM 2 §8, 37) and "it needs to be a crazy vectorized system" (40) ask for the reading, not for a store; R24 forbids storing it | `queries/world_q.py::ERA_CONDITION_READERS` | S1 | Hand-built: two wars between the same sides, one season apart, read as two matters with two lengths, not one long one. | TM 11 §2 (strife as the strands only); TM 12 B4 where it reads as a new table |
| S3d when a trouble is over | A trouble between people is over when its closing act lands and no restraint that the trouble's own acts made is still in force; a hardship when the shortage ends; any trouble when one side has nobody left, no heir, successor or faction carrying it. Going quiet never closes one. | R27. The last two cases: our call (R27 named neither; without the last, a quarrel with the dead blocks the ending for ever) | `queries/world_q.py::open_referents` | S3c; J3 for a sentenced prisoner | Hand-built: a war closed with one captive still held reads open; released, it reads closed; a captive taken in an unrelated matter does not hold it open. | today's test (any restraint on any party for any cause) |
| S3e hardship has a start | Each crossing of a hunger or dearth line is written once as an event, with a lower line for un-crossing; the dearth reader is added to the condition table. | our call: neither rule below can count seasons without it. Precedent: `loop/matter.py::_standing_crossings` already writes one event per band crossing (docstring opened) | `loop/matter.py::matter` (where the accounts fall); `ERA_CONDITION_READERS` | S3c | Hand-built: stores hovering at the line for three seasons write one crossing, not three. **Changes the record: re-record.** | - |
| S4 the one era rule | The realm is at peace or not. To peace: no major trouble has stood for two seasons, dated to the last resolution. From peace: one major trouble has stood two seasons, dated to its opening. At the start the realm is at peace if no major trouble stands. A new ruler cuts no era. Eras are named peace, war or change; a peace in which the realm's highest office changed hands three times is named change (naming only). A court reads only troubles still standing. | R18, R19, R20, R29. "Any major trouble, not only war": our call, so one test of peace serves both directions and the ending (§0.06: two ladders for one quantity is a defect) | `queries/world_q.py::_eras`, `_turns`, `strife_in_force`; `rosters.yaml: era_conditions`; `telling.yaml: era_names` | S3c, S3d, S3e; S3a for it to turn in play | Hand-built: a war of one season in a peace cuts nothing; of two, cuts at its outbreak. A change of ruler alone cuts nothing (it cuts today). A court two seasons after a war closed does not read war. **Changes play: re-record.** | A-84, A-86 (through R18, R19); TM 11 (two tests of peace); TM 12 B5's exception that dearth never ends a peace |
| S5 regimes | A regime is cut where the form of rule changes or another faction takes the realm's highest office, and nowhere else. | R5, R26 | `queries/world_q.py::_turns` (its rule turns, which today cut eras) | S4 (same function) | Hand-built: a successor of the same faction and form cuts no regime; a different faction taking the office cuts one. | TM 11 §2 (faction half only) |
| S7 a treaty that counts | A covenant in which one faction accepts another as holder of the realm's highest office and keeps its lands is read as binding its territories to that faction; an army there with the holder's leave is no occupation. | "treaties" (R21); which ones: J2, built on its default | the covenant instrument (`02_verbs.md` row 17: `instruments.yaml`, `world_q.py::_covenant_strength`); `world_q.py::_occupation_opens` | the verb adjudication's peace row; S3c | Hand-built: such a covenant made, the territories read as bound; released, they do not. | - |
| S8 the ending | The game ends when one faction holds or binds every settled territory, no major trouble stands, and two seasons have passed since the later of the last major resolution and the last change of control. Counted; the keyed draw and `ending_draw` are deleted. Two lists are reported, never one figure. | R21, R22, R28 (two seasons is the assumption R28 was shown with) | `queries/world_q.py::endings_reached`, `endings_near`; `rosters.yaml: endings` | S4; S7 for the "binds" half (reads empty before it) | Hand-built: control and quiet for one season does not end it; for two, ends it on every seed. Taking the last town on the final day restarts the count. | NP §4; the shipped roll; canon `GD-1`'s Accord and Stability clauses (J4) |
| S6 how often a line would be crossed | A count, over several seeds, of how often each hardship line and each major trouble opens in a season. A measurement: run once, reported, not kept in the tree. | our call (TM 12 C14: a hunger card would fire nearly everywhere) | S3c's query | S3e | - | TM 10's first card (petitions unanswered) |
| S9 smaller spans hold harder | The grades of the existing table of occasions and the office and aim weights are checked at load to keep one order: the times < office or law < a trouble I am party to < my own aim < something just done to me. | R25 | `rosters.yaml: occasion_answers`; `decision/choose.py::aim_term` | S2; answers that close a quarrel (verb adjudication); last of all | Loader refuses a file with two grades swapped. One season: a person with both a personal slight and an office duty open acts on the slight first. **Moves at least one shipped grade (`aggrieved`): re-record.** | TM 11 §4 (five separate weights) |

### 3.2 The day season

MAP §1 lists every site and §2 the files of each piece; they are not repeated. Each row here adds standing, the
rule's owner and the test.

| handle | what will be built | standing | owner | after | shows it wrong | overrules |
|---|---|---|---|---|---|---|
| M.A the ratified rows | MAP §3's text for `04` §C.1, Part D rows 17 and 51, §A.3 row 15, `holonic_ARCHITECTURE.md:1210`, and the sentences of MAP §3.6, each marked amended with the ruling it rests on. | R9, R14, R3; row 51 on TM 2 §8, 3. The words: J1 | `architecture/meta/04_CODE_ARCHITECTURE.md` | - | - (text) | A-62; `04` §A.3 row 15 as it applies to answering |
| M.B1 two readings of one number | The number of passes in a season gets its own configured value; `scene_budget` stays a person's allowance. Both five. | our call (MAP B1) | `data/fixtures.py`; read in `loop/driver.py::season` | - | Every pinned hash is unchanged before and after. | - |
| M.B2 how each verb reaches | Per verb: how it reaches (TM 12 B2's table), its length in days, and whether it is a small thing; `argue` is a meeting; the loader refuses a missing value. Lands with M.C, its first reader. | Jordan asked for this fact per verb (TM 2 §8, 1). The values: our call, TM 12 B2 | `data/verb_table.yaml`, loaded by `data/verbs.py` | - | Loader refuses a row with no value. | - |
| M.B3 days on a road | One function gives the days between two places for a traveller (7 a leg), a rider or letter (3), an army (10). Lands with M.D1. | R23; the values our call | `data/geography.py` (beside `leg_points_of`) | - | Hand-built: a two-leg road reads 14, 6 and 20. | - |
| M.B4 adjourning keeps a matter open | An adjourned sitting leaves the matter on the docket and sets its next date. | our call: the verb's own name; today it closes the matter (`_eff_determine` docstring, per MAP §1.5) | `loop/effects_information.py::_eff_determine` | - (same function as the verb adjudication's court changes: one session) | Hand-built: a sitting adjourns; the matter is on the docket next season with a date. | - |
| M.C the core | Five stretches of eighteen days; a day and a length on every act, scene and event; the fold resolves, fights and logs in day order; dates fire in the stretch holding their day; the two fives; writing takes no days. Travel, letters and marches stay instant until the M.D rows. | R1, R2, R8, R9, R11, R14, R23. Stretches, and folding day by day (MAP §2.2 choice (b)): our call | `loop/driver.py::season`; `state/carriers.py` (`Act`, `Scene`, `Event`, `Claim`, `Date`) | M.A, M.B1, M.B2; S2 if both are in one group (both add a field to `Act`) | An act on day 3 and one on day 15, handed over in reverse, fold day 3 first. One stretch of ninety days with one act a person still runs. The claims one event gives one person carry one day (MAP §1.7). **Re-record.** | `04` §C.1, row 17 as amended |
| M.D1 journeys | A journey is a state with a day of arrival; while riding a person is in no place and is met by nobody; the scene lost per leg goes; a journey carries over the season's end; the chooser prices distance always. | R23 ("travel … using days"). "Met by nobody" on the road: our call for this build (see §4) | `loop/effects_migration.py::_relocate`; `decision/choose.py::make_ranker` (`route_pricing` on, the setting deleted) | M.C, M.B3 | Hand-built: a two-leg ride begun on day 80 arrives on day 4 of the next season, and the rider is in neither town on day 85. | `budget_leg_penalty`; `route_pricing="off"` |
| M.D2 letters and orders that travel | What is written reaches its addressee on its day of arrival, at a rider's pace; a letter that asks binds nobody until answered and one that announces takes effect on arrival; an offer stands until its withdrawal arrives. | R9, R12 (asked "at a rider's pace"); peace by letter needs a route (`ED-FA-0058`). Asks and announces, and the offer rule (SI S7): our call | `loop/witness.py::witness` | M.C, M.D1 (same calendar arrivals: one session or in turn) | Hand-built: an order written on day 10 over two legs is unknown to its addressee on day 15 and known on day 16. | - |
| M.D3 the answer | Going to someone costs the day; they answer yes, no or another day, ranked by the chooser they already have; yes takes the same day from them; force and a summons ask nobody; a no stays a no, across the season's end, until news the asker did not cause. | "another day": A-64 (visits may be booked); both lose the day: A-63; the rest TM 9 §2. Using the existing ranking for the answer: our call | `decision/choose.py::settle_answers`; `loop/deliberate.py::_closed_by_refusal` | M.C | Hand-built: B has no day left and answers "another day"; A's meeting is dated in a later stretch and neither count moves until it begins. A second ask with no news is not offered. | - |
| M.D4 several callers | X3 and X10. | R3 | `decision/budget.py::budget` | M.D3 | X3's test | - |
| M.D5 orders | An order costs its giver no days and no count and may be given on any day; the receiver spends their own days and their own five, and obeys, puts it off or refuses; regard for the giver weighs in that; an order that does not fit the receiver's days is put off, with no separate tally of what was asked. | R12, R13; `ED-FA-0059` (regard). The last clause: our call (TM 9 §2 says what was asked "weighs"; days already measure it) | X21's query; `decision/choose.py::settle_answers` | M.C, M.D2 | Hand-built: ten orders to one officer in a season; the giver's counts do not move, and the officer carries out only what fits their days. Low regard for the giver refuses more often than high, same seed. | SI §8 decision 4, third option |
| M.D6 courts by day | A court called today may sit this season; a sitting takes three days from the bench and those who attend. | R9 | `loop/effects_governance.py::_eff_convene`; `loop/calendar.py::calendar` | M.C, M.B4, M.D2 | Hand-built: a court called on day 5 for day 40 sits in that season's third stretch. | `when = tick + 1` |
| M.D8 long work | X4, for building, restoring, watching and searching; carries over the season's end. | R23 | one state on the person (`state/carriers.py`) | M.C | X4's test | - |
| M.D7 war by day | Muster and march take days a leg, a field three days, a siege is long work for its commander and lasts until lifted. | R23 | `loop/encounter.py::encounter`; `loop/effects_combat.py::_siege` | M.D1, M.D8; last of the world pieces | Hand-built: an army two legs away cannot fight there before day 20; a siege begun in one season stands in the next. | "one march a season fought in the pass it is declared" |
| M.D9 a day about a place | X8. | as X8 | as X8 | M.C, M.B2 | X8's test | - |
| M.D10 the plan and the calendar | The scenes a person packed are kept as their plan and may be changed until a thing begins; the player sees stretches, one calendar (firm, asked, their own), what binds them, and what they sent with the last word they have of it; the reasons to stop are TM 12 B1's. | R10; TM 9 §2. The player is shown stretches, not a promise of days: our call | `loop/deliberate.py::deliberate`; `harness/play_surface.py` | M.D1, M.D2, M.D3 | Hand-built: an obeyed order's report raises no stop and a refused one does. | SI's opening commitment |
| M.D11 instruments and wording | Labels, the `rounds` key, the port digests and requirement R-03's wording say stretches. | - | `harness/`; `requirements.yaml` | M.C | - | - |

## 4. Dropped, and why

| dropped | why |
|---|---|
| M.E: stop only when something needs a person | Not ruled as a build step; needs the stretch build played first (§1.2). The first sentence of the ruled model is therefore not yet true, and the player is told so (M.D10). |
| Winter roads | No value exists (X20). |
| A draw weighted by rank among callers | No weight exists and no code does it (X10). `04` Part D row 36 keeps its wording. |
| A petition that rises the longer it waits (A-64, third part) | It is an input to that draw; goes with it. |
| Meeting someone on the road | TM 12 says a traveller "can be met only on the road"; where a traveller is, for every reader that asks, is undesigned (MAP D1). In this build a traveller is in no place. An army met on its march is M.D7's one open design answer and is the plan author's. |
| A limit on tries in a day, in any form | The day is the limit (X2). |
| A reconciliation phase; an opening commitment | X23. |
| Threshold cards and strife decks | The lines cannot be chosen before S6's count, and the deck family is `13_content.md`'s. Only the count is built. |
| Readers for a creed quarrel (schism) and for caste; Altonia and soldiering | Creed reads "against" for 4,652 of 4,950 pairs as shipped and caste has no data (TM 12 B4). The ending reports them as kinds it cannot read. Building data is content work. |
| The "orders or dues refused" column | TM 12 marks its reading "not checked", and it is never major. S1's report will show whether it can be read. |
| A fixed two-season close on stories and on a settlement's arc | It borrowed the ending's count (TM 12 C10). |
| Five separate weights for the five spans | One ordering instead (S9). |
| A separate test of "what era is it" inside the ending | The ending has its own count (S8). |
| `management_orders`, `ending_draw`, `budget_leg_penalty`, `route_pricing="off"` | Deleted by X21, S8, M.D1. |
| A verb that changes a standing rule of a place or office (R15) | Ruled free, and no verb does it; adding one is a new feature. Nothing rests on it. |
| Enforcing the order of the five, or the "diamond"; faction rules that change by precedent | Tentative in Jordan's words (TM 2 §8, 12, 28, 29). The report shows each span's length and people; nothing forces the order. |
| Regimes against eras (R5 with R16) | Nothing to decide until a run turns one over; S1's report shows it. |

## 5. Build order

**Re-recording pins.** A seeded pin is re-recorded once, when a group closes, by the coordinating session, never
by a build session (CLAUDE.md §2). Rows marked "re-record" say which groups move them.

| group | pieces a separate session can do at once | waits for |
|---|---|---|
| G0, now | S1 (already running); S2; M.A; M.B1; M.B2 and M.B3 (written now, merged with their first readers); M.B4 | nothing. S3a is the verb adjudication's and runs beside these |
| G1 | S3c; and, in one session on one branch, M.C | S3c after S1. M.C after M.A, M.B1, M.B2, S2. MAP: not a Sonnet piece; the joins of §1.7 checked by a second reader |
| G2, spans | S3d, S3e (two sessions; different functions of `world_q.py`, name an owner per function) | S3c |
| G2, days | M.D1, M.D3, M.D8, M.D11 at once. M.D9 after M.D3 (both edit the chooser) | M.C |
| G3, spans | S4, then S5 (same function); S6's count beside them | S3d, S3e; S3a for S4 to matter |
| G3, days | M.D2 after or with M.D1; M.D4 after M.D3; then M.D5 and M.D6 at once | as named |
| G4 | S7; S8 after S4; M.D7; M.D10 | S7 after the verb adjudication's peace row. M.D7 after M.D1, M.D8. M.D10 after M.D1 to M.D3 |
| G5 | S9 | S2, and answers that close a quarrel |

The span groups and the day groups never wait on each other. Where two pieces name the same file in one group,
they run in turn unless the table says "different functions".

**Held until a piece here lands** (`06_time.md` §4 stands): tuning what a reason is worth (after M.C); army-order and
dismissal prompts (after M.D5); same-season sittings (M.D6); content with travel holds (M.D1); ending content and
victory screens (S8 and J2); anything writing caste or creed into the ending (no reading exists).

**Risks no piece removes.** A person with no office has five meetings in ninety days and is approached about once
in three seasons (TM 12 C13). Whether days ever run short is untested. People run out of wants before time (TM 4),
so late stretches may stay empty until letters and gatherings arrive in them.

## 6. For Jordan

Five. Each has the default the build proceeds on.

| # | the question | default built on meanwhile | what it means in plain words |
|---|---|---|---|
| J1 | Are MAP §3's words for the five ratified architecture rows yours to approve before they land? You approved rewriting the rule (R14), not the wording; and row 51 reverses your earlier ruling A-62 on the strength of "I think proposing a refused scene shouldn't cost a slot". | The words land as MAP §3 has them, each marked amended with your words quoted. | If you would word one differently, the text changes. If you did not mean to reverse A-62, a refused approach costs one of the five again. |
| J2 | Which treaties count as control? | Only one where the other side accepts your faction as holder of the realm's highest office and keeps its own lands. | Nobody wins by friendship alone. If any alliance counted, a diplomat could win by signing papers that bind nobody. |
| J3 | A war is settled but a court sentenced its prisoners. Is it over? | No: a sentenced prisoner is still held. (Your "nobody is still held over it".) Terms in which both sides accept the sentences are not readable until S7. | A winner cannot jail the losers and call it peace; and killing prisoners clears the way faster than freeing them. |
| J4 | Canon `GD-1` ends the game on Accord and Political Stability, two numbers the game no longer has. Only you may amend canon. | The code reads "no major trouble stands" in their place (S8). | Until amended, canon and the game say different things about how it ends. |
| J5 | If someone else brings the peace, or you hold no office when it comes, how is your game told? | It ends for everyone (R28) and is told from where you stand; no screen says "won" or "lost" until you answer. | A patient rival can end your game early, and a person with no office cannot be the one who wins. |

Everything else marked **our call** above is decided and may be overruled at any time; none blocks a build session.
The four whose cost in play is largest: X2 (a refused approach still costs the day), X7 (a meeting held on your
lord's order uses one of your own five), S4 (a famine or a disputed throne lasting two seasons ends an era of
peace, not only a war) and S3d (wiping out a line ends a quarrel with it).
