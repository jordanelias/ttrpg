# The season and time, collated for reconciliation

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing, rules nothing.

This file adds no design. **Head read:** `claude/quirky-davinci-5ti0g2` at `43c59d319`, **part 12 included**. Part 12
§B is the current statement and replaces part 9 §2, part 10 §4 to §6 and part 11 §2 to §4; part 9 §2 stays ruled as
the model to design around (R23) and what part 12 adds to it is proposed. Also read: `claude/bold-gauss-sswsdx` at
`292f6e57` and `claude/epic-allen-o75h44` at `552aa34e` (no verb interrogation pushed there). Jordan's words in
full: `01_rulings.md` and TM 2 §8.

| label | source |
|---|---|
| TM *n* | `quirky-davinci`, `proposals/2026-12-23-season-time-model_part`*n*`.md` |
| BR | `bold-gauss`, `proposals/2026-12-23-season-time-model.md` (the opening brief, written first) |
| NP | `bold-gauss`, `proposals/2026-12-24-next-plan.md` (not adopted) |
| SI | `epic-allen`, `proposals/2026-12-24-season-idea-adjudication.md` |

TM 3 to 11 are kept for their evidence (3 and 4: code hooks and measurements).

**Marks.** **R*n*** = ruled, number from TM 2 §2. **M** = in TM 9 §2, the text ruled as the model to design around
(R23), but not one of the things R23's question named (TM 9 §1). **P** = proposed (mostly TM 12 §B). **A** = the
source marks it an assumption. **H** = Jordan's held position ("I think"). `R-n` with a hyphen is not one of these.

Contents: 1 the model; 2 disagreements; 3 code changes and order; 4 what verb and content work must wait for;
5 open questions.

## 1. The model as it stands

### 1.1 Units

| unit | what it is | mark |
|---|---|---|
| season | the container; ninety days; four make a year | R23 (lengths adjustable); "four a year" P |
| day | what travel and long work use up; a meeting takes it from both people | R14 (architecture may be rewritten), R23 |
| carry-over | journeys, long work, open cases and letters cross into the next season; the two counts restart; an unused day is gone | M; "counts restart" P |
| stretch | in a first build inside today's five passes, a season is five stretches of eighteen days, and no reply comes before the next one | P, TM 12 B1 ("honest limit") |
| turn, half-turn, round | replaced | TM 2 §0, TM 12 |
| a subsystem's exchanges | not a clock; it tells the calendar what to book | P, TM 12 B2 |

The season opens with the accounts and a council (orders, and a sketched plan). The days then run and the game
stops for a person only when something needs them. M (TM 9 §2).

### 1.2 What a person can do

| act | limit and cost | mark |
|---|---|---|
| meetings or fights they start | five a season; each takes days, road included, and the same day from the person met | R8, R11; "from both" M |
| meetings or fights that come to them | not counted (still take days) | R11 |
| going to someone who refuses | costs the day; no count; remembered by both | day cost P (TM 12, "say if wrong"); no count H |
| their answer | yes, no, or another day; force asks nobody | P (restores A-64 booking) |
| a day about a place | asking, watching, talking; no count; up to three small things (tell or ask) to people there, taking none of their day | P, TM 12 B1 |
| written pieces they start | five a season, orders excepted; no days; take days to arrive | R1, R2, R23; arrival M |
| first reply to them | free; may only answer what was asked | free R2; the limit P |
| orders to someone under them | no days, no count | R13, R23 |
| a standing rule of a place or office they run (toll, law) | no days, no count; applies where word has arrived. No verb does this today | R15; "word arrived" P |
| long work (carrying out an order, building, siege, watch, search) | weeks; holds them where it is; may be visited and meet who is there (not a day of the work); may start nothing elsewhere | "long jobs use days" R23; visits M; rest P |
| a gathering | whoever calls attends; calling is one meeting, plus one written piece unless all called are under them; for those called it "came to them" | attend M; counting P |
| a meeting held on a lord's order | uses one of the holder's own five | P (TM 12, "say if wrong") |
| extra callers for an office holder | several callers in one day | R3 (extra answering slots); read as callers a day, inferred by TM 12 |
| a prisoner | gives no orders; writes only if the captor allows | P |

A **meeting** is a day two people give each other, in which up to three things may be done; a **small thing** only
tells or asks; a **written piece** is any written act that is not an order (TM 12 B1, "words", P). Which verb is
which is one fact per verb, owed in the verb table; TM 12 B2 drafts how all 75 reach (in person, either, writing,
force, journey, sitting, place or thing, alone).

Starting values, all P and held in configuration (TM 12 B1): meeting or fight 1 day; sitting, treaty, field battle
3; road leg 7 for a traveller, 3 for a rider or letter, 10 for an army; all longer in winter (no value exists);
long work 10 to 30; callers a day: settlement 2, territory 3, duchy 4, realm 5; a wound reduces the five.

### 1.3 How orders and letters travel

- An order goes to someone under you (R13), any day (R12, asked "at a rider's pace"). "Under you": holds a seat
  beneath yours in the chain, is sworn or retained to you, or is a unit you command (inferred, TM 12).
- The receiver spends their own days (and their own five where it needs a meeting or letter), may obey, delay or
  refuse; how much has already been asked weighs in it; the giver learns which when word comes back (M; "their own
  five" P). Regard for the giver affects obedience and disobeying has consequences (ruled, `ED-FA-0059`; mechanism
  not ruled).
- Orders and rules stand until changed (P). Every order is carried out by a named person (A, TM 9 §4).
- A letter that asks binds nobody until answered; one that announces takes effect on arrival (P, TM 12 B1).
- Something set in motion may arrive later in the same season (R9). Peace may go by letter or envoy (`ED-FA-0058`),
  so a letter needs a route and can be intercepted.
- An offer stands until its withdrawal arrives; an earlier-sent acceptance binds (P, SI S7). A demand binds from
  the day it arrives (P, SI S2).

### 1.4 How a season resolves

| rule | mark |
|---|---|
| the opening slate is a plan, not a commitment | R10 |
| yours to change until a thing begins (its first day arrives and those needed are there); breaking your word is remembered | M; definition P |
| a change touches only days after the news of it arrives | M |
| each request answered once; no re-asking until news the asker did not cause | M; "not caused by asking" P |
| several askers, one day: existing draw weighted by rank; a petition kept waiting rises | M; see §2 row 10 |
| a booked thing whose party is dead, held or gone lapses, costs nothing, the other learns why | P |
| a journey that cannot start costs nothing; one turned back costs the days ridden | P |
| stops the days: your act about to begin, something asks an answer, a plan cannot happen, force on you, season end. A refused order stops them, an obeyed one is only listed; never for idleness or others' plans | P, TM 12 B1 |
| the player sees one calendar (firm, asked, own), what binds them, what they sent and the last word on it; never the truth | P |
| accounts fall once, at the opening; illness rolled then | P; code does this now |
| no single reconciliation phase before the season | P (SI §0, S3): it leaks what a character cannot know, or circles |

### 1.5 Era, regime, strife, arc, story

| point | mark |
|---|---|
| one span form for all five, all temporal | R4 |
| each subsumed by the one above in time and number of people, not causation: era, regime, strife, arc, story | R17; the order and Jordan's "diamond" are tentative (TM 2 §8, 28 and 29) |
| the smaller the span, the harder it holds | R25 |
| rules are how a faction wants to choose, operate and decide | R6 |
| regime = the government; ends on a change of the form of rule or another faction taking the realm's seat; turns over more often than eras | R5, R26, R16. TM 12: R5 may in play make regimes turn less often than eras |
| a new ruler starts no new era; many make a turbulent one | R18 |
| an era needs major strife resolved and a period of stability; known by its character (peace, war, change) | R19, R20 |
| a war lasting two seasons ends an era of peace | R29; dated to outbreak A |
| a trouble is resolved when an act ends it and nothing from it is held; a kept law counts; going quiet does not | R27 |
| a reader of the five is built first; after a run, stores nothing, changes nothing in play | R24 |
| the reader: kind, what opened and closed it, place, people, name; per act; told from one person's side; read by cause, then day. First stage reads strife from today's strands and eras as cut today, both marked | P, TM 12 B3 |
| **strife is one matter**: a kind of trouble, its place, its sides. One table, place by kind, computed on reading, never stored; only hardship crossings are written as events | P, TM 12 B4 |
| a crossed line gives an office holder an occasion to call a gathering; a card never chooses or acts; it is called by the trouble, not by paperwork | P, TM 12 B4; thresholds and state-called cards are Jordan's words (TM 2 §8, 37 to 39) |
| **one era rule**: the realm is at peace or not. To peace: every major trouble resolved, then two quiet seasons, dated to resolution. From peace: a war (or, P, another major trouble between people) standing two seasons; hunger and dearth do not | P joining R19 and R29, TM 12 B5 |
| "holding" = a weight on a choice, one ordering: the times < office or law < a trouble I am party to < my own aim < something just done to me. Never removes an option or touches dice | P, TM 12 B6 |

### 1.6 Endings

The game is about control of the peninsula by domination, treaties or both, and ends by ushering in an era of peace
and stability (R21). Every state is read by that trajectory; control and peace can pull against each other (R22).
Once peace has held the needed time the game ends for certain (R28; two seasons, A from `GD-1`). P (TM 12 B5): one
faction has control, no major trouble stands, and two seasons have passed since the later of the last resolution
and the last change of control. Two lists are shown, never one score. Canon `GD-1`'s Accord and Political Stability
clauses name numbers that no longer exist, so its wording is owed an amendment only Jordan may make. Caste, creed,
schism, dearth and treaties cannot be read today, and no trouble ever ends in the runs probed, so **the ending
cannot be reached as the game stands** (TM 12 §A, C1).

## 2. Disagreements between the sources

| # | subject | one says | other says | state |
|---|---|---|---|---|
| 1 | what the five counts | SI §7.1: meetings or fights "of consequence" | TM 9, TM 12: no qualifier; the day two people give each other | R11 has none |
| 2 | tries at refused approaches | SI S11, §8: a small limit per day | TM 12 §D: no limit in any form; the day spent is the limit | TM 12 is P; a TM 8 limit of three is dropped |
| 3 | seat holders' extra room | SI §8 decision 3: answering costs only days, so R3 is unnecessary | TM 12 B1: callers per day by rank; NP §3: "extra room to answer callers" | R3 not withdrawn |
| 4 | long work | SI S6, §7.1: holds your place, not your days | TM 9: takes its days too. TM 12: holds you where it is; a visitor's day is not a day of the work | TM 12 is P |
| 5 | what the written five caps | SI §7.1: writing that asks something of a person who owes you nothing; NP §3: "written work that asks for something" | TM 9, TM 12: every written piece not an order, announcements included (R1) | R2, R13 ruled; non-asking letters are where they differ |
| 6 | the paperwork list and calling a court | BR §3 draft list includes issue, warrant, revoke, assign_troops; a sitting's call is paperwork. SI S5: it is an order. TM 10: a written piece | TM 12 B1: an order if all called are under the caller, else one written piece | BR predates R13; TM 12 is P |
| 7 | meetings made to carry out an order | SI §7.1: an order uses their days (no count mentioned) | TM 12: uses the holder's five too | P; TM 12 flags it, since R11 caps only what you start |
| 8 | small talk | TM 9: "a word in passing is not a meeting", unbounded | TM 12: three small things in a day about a place; TM 4, 8: one a turn | TM 12 is P |
| 9 | idle player | SI S10: the game stops when free with nothing planned | TM 9, TM 12: days run on | TM 12 is P |
| 10 | who is seen first | SI §2, TM 9, TM 12: a draw weighted by rank exists | BR §2: content-hash order ships; the drawn arm is off | BR matches the code (`engine/season/data/fixtures.py:652`, `rival_precedence="hash"`). `04` Part D row 36 describes the draw |
| 11 | being drawn into a scene | BR §5: uses one of your five if a principal | R11: what comes to you does not count | R11 decides |
| 12 | day figures | BR §3: muster about a week, training about 30 | TM 12 B1 (§1.2 above) | all illustrative |
| 13 | ninety days | SI: "my assumption" | TM 9 | R23, later, decides |
| 14 | obedience in code | SI §7.3 item 7, §9: none outside battle | the coordinator's note atop SI: `comply`, `evade / defy` exist | SI wrong there; regard toward the issuer is what is missing |
| 15 | wording | SI §7.1: "a setting of your own seat" | SI "Jordan's answers", TM 2 §8 (27): do not use it | use R15's words |
| 16 | the reader | NP stage A: design "not yet written"; `chronicle.py::tell` "already names era and story" | TM 12 B3: written (P); today's "story" is a strife; strife becomes a standing matter | NP is stale |
| 17 | is the ending in the plan | NP §4: "Outside this plan until you say: an ending" | TM 12 B7 step 8 builds it; R21, R28 rule what it is | for the plan |
| 18 | build order | NP §1, §3: Time is its own stage beside stage B, after architecture text is shown; reader in stage A | TM 12 B7: reader, causes, ways to end trouble, era rule, then days (step 5). SI §7.3: days inside five passes first | all P |
| 19 | a failed journey | NP §2: a bad throw is slow; only an obstacle stops it (with the day season) | TM 12: cannot start costs nothing, turned back costs days ridden; TM 8: a blocked road gives time back | NP's is "taken unless you say otherwise" |
| 20 | winter | TM 12: winter roads slower (P, "say if wrong"; no value exists); TM 4, 5, SI §4 alike | TM 6: one more step a leg cuts reach badly; try long roads or armies only | open |

## 3. What would change in the code

Paths are under `engine/season/` unless they start `architecture/`. This branch's code equals `main` at `806545a9`.
Line numbers were opened for this file; behaviour claims are the sources' unless marked "read". In "after", [I] is
this collator's inference; the rest a source states. `07_days_season_map.md` (written in parallel, before part 12)
maps the five-passes assumption in more detail; it was not used here.

### 3.1 Measurements the changes rest on (not re-run; harnesses are outside the repository)

| figure | source |
|---|---|
| first two of five passes carry 86 to 92% of acts; median 3 to 4 acts a person, most 7; people run out of wants, not time | TM 4, TM 5 |
| 127 to 141 face-to-face attempts a season, 59 to 67 with someone in the same place | TM 4 §2 |
| unused road pricing: 72% of settlement pairs within 3 steps, all within 5 | TM 4 §2 |
| letters free but capped at five: 227 to 231 a season, 45 or 46 of 100 use all five | TM 4 §2 |
| under TM 9: five meetings stop 16 to 21 of 100, five written stop 45 to 46 (letter orders wrongly counted); 15 to 29 of 46 to 57 journeys run over | TM 9 §3 |
| 44, 36, 26 of 201, 184, 186 journeys tried happened | TM 8 §4 |
| no trouble concluded in three seasons (seeds 0, 1); 23 and 14 of 38 settlements starving by season three | TM 12 C1 |
| 9 of 17 territories had most settlements short by season three (a hunger card would fire nearly everywhere) | TM 12 C14 |
| character and goals decided 14 of 4,246 choices; feeling toward a person 1,953 | TM 12 B6 (from #772) |
| one season, 100 people: 30.5 s | TM 10 §4 |

**Not measured:** whether days ever run out (TM 9 §3 withdrew "they do not"); journeys, orders, long work and
sittings in days; more than one season; whether the chooser weighs a journey's cost; how often a card line or a
major trouble occurs.

### 3.2 Changes, grouped by TM 12 B7's nine steps (P)

| id | step | file and function | change | after |
|---|---|---|---|---|
| S1 | 1 reader | `harness/chronicle.py::tell` `:526`; `harness/arc.py`; `queries/world_q.py::flows_in` `:10109`; `telling.yaml` | five spans per act, writes nothing; strife from strands and eras as cut today, marked; regime needs its own replay (today's follows the seat by who holds the realm now, TM 11 §2) | nothing |
| S2 | 2 causes | `state/attribution.py`; `hole_register.yaml:9755` (`H-1596`) | record on each act what prompted it | nothing |
| S3a | 3 endings of trouble | verb rows and effects for peace (letter or envoy), surrender, pardon; `modules/` as they need | a war, claim or refusal can end. Relief of hunger already exists as moving grain | NP's War and Courts packages build most of this [I] |
| S3b | 3 | `queries/world_q.py::ERA_CONDITION_READERS` `:10389` (four of seven) | readers for dearth and schism; creed reading fails as shipped | nothing |
| S3c | 3 | new computed reading (the table); resolution test near `world_q.py:10072`; `at_war` `:6923`; `_occupation_opens` `:10357` | one matter = kind, place, sides; a strife's restraints judged as of its closing act; occupation needs "without leave"; hunger crossings written as events (**changes the record**) | S3a; question 2 for restraints |
| S4 | 4 era rule | `world_q.py::_eras` `:10434`, `_turns` `:10429`, `strife_in_force` `:10938`; `rosters.yaml: era_conditions` `:5428`; `telling.yaml: era_names` (reigns) | the one peace rule; no cut at a new ruler; court reads only standing troubles; names peace, war, change. **Changes play** | S3 |
| S5 | 5 days | see 3.3 | | A1; S1 to S4 by TM 12's order, not by NP's |
| S6 | 6 cards | `data/tensions.py` (loader refuses a firing condition), `tensions.yaml` | count crossings over several seeds, then the first card; one deck file, two families | S3c, S5 |
| S7 | 7 treaty | new record; `rosters.yaml: endings` `:5467` notes none exists | a treaty that counts and what it binds | question 3 |
| S8 | 8 ending | `rosters.yaml: endings` `:5467` (territory only); `data/fixtures.py:857` `ending_draw=True`; `world_q.py::endings_reached` `:4422`, `endings_near` `:4476` | control + no major trouble + quiet count; counted, never rolled; two lists | S4, S7, question 1; `GD-1` amendment |
| S9 | 9 weights | `rosters.yaml: occasion_answers` (graded `steps:`); `decision/choose.py::aim_term` `:395`; office weight | one order of grades, loader refuses others; control is each present value | S2; answers that close (TM 12 C11) |

### 3.3 The day season (step 5)

| id | file and function | change | after |
|---|---|---|---|
| A1 | `architecture/meta/04_CODE_ARCHITECTURE.md` §C.1 (calendar once a season), Part D rows 17, 51, §A.3 row 15; `architecture/holonic_ARCHITECTURE.md:1210` ("no reaction inside a season at person scale"); the closing adjournment | amend; rows 45, 21 stand (TM 9 §5). R14 approves the rewrite, not a build | an adopted plan (R23); NP: shown to Jordan first |
| D1 | `loop/driver.py::season` `:282` (`laps` `:352`, "fourth clock" note `:241`); `state/carriers.py` `Event` `:261`, `Claim.lap` `:387`, `Scene` `:678`, `Act` `:799` | a day on acts and events; a scene's length, place and people. Only claims carry the pass today (read) | A1 |
| D2 | `data/fixtures.py` `scene_budget` `:339`, `scenes_per_lap` `:672`; `loop/deliberate.py:84-90` | split `scene_budget`'s two readings: the season's five, and the number of passes (read) | A1 [I] |
| D3 | `decision/budget.py::budget` | drop the scene lost per road leg; a wound still reduces | D1, D5 [I] |
| D4 | `verb_table.yaml`; `rosters.yaml: management_orders` `:1887` (empty); `state/carriers.py::Scene.cost` `:743`; `decision/choose.py::pack_scenes` `:1277` | per verb: how it reaches, meeting or small thing, length; orders free by R13; five written pieces with a free answering reply; a meeting on an order counted; three small things in a day about a place. Today free orders would be released uncapped (BR §2) | D1; §2 rows 5, 7 |
| D5 | `loop/effects_migration.py::_eff_move` `:45`, `_relocate` `:223`; `world_q.py::leg_points` `:4039`; `data/fixtures.py:2169` `route_pricing="off"`; `decision/choose.py::make_ranker` `:1149` | journeys and marches take days; a place per day; rider and army speeds; winter | D1 |
| D6 | `loop/calendar.py::calendar` `:33`; `loop/effects_governance.py::_eff_convene` `:515` (`when = tick + 1`, `:559`); `loop/predicates.py::_req_convene` | dates are days; a sitting can be called and held in one season; a gathering's counting | A1, D1 |
| D7 | `loop/effects_information.py::_eff_determine` `:788` (adjournment near `:980`) | an adjourned matter stays open and takes a new date; today the matter still leaves the docket (read, `:886-891`) | D6 [I] |
| D8 | new step in `loop/driver.py::season` between `deliberate` `:368` and `resolve` `:371` | yes, no or another day; force and summons skip; ties by the weighted draw. Placed there it was order-independent (TM 4 §1, one seed) | A1 (row 51) |
| D9 | `loop/deliberate.py::_closed_by_refusal` `:295`, `_drop_what_was_already_done` `:307` | news the asker did not cause | D8. NP First repairs edits the same filter [I] |
| D10 | `loop/witness.py`; `decision/sheet.py`; `harness/play_surface.py`; `decision/choose.py` | letters and orders travel and can be intercepted; a stored plan, re-deciding on need; the calendar and its stops | D1, D5, D8 |
| D11 | `decision/choose.py::settle_answers` `:649`; `world_q.py::writs_addressed`; `queries/person_q.py::suspicions` | receiver spends days; weight of the ask | D1, D4; regard itself needs no clock [I] |
| D12 | `loop/effects_combat.py::_siege` `:1151`; `rosters.yaml: march_postures` (`storm` only) | long work and sieges across days; `besiege` is not offered | D1 |
| D13 | seeded hash pins under `tests/` | re-record | every output-moving change; NP: only when a group closes |

## 4. What verb and content work must not be built before

"Verbs" is `02_verbs.md`; NP change numbers are PR #772's.

| hold this | until | source |
|---|---|---|
| tuning what a reason is worth, or acting on "offered but outscored" | days run, then re-read (scored so far at five passes, one scene a pass) | NP §3 Time 3; `02_verbs.md` §5 |
| army-order prompts, the dismissal prompt | orders are free (may prove unneeded) | NP §3 |
| same-season sittings | A1, D6 (courts work one season slower meanwhile) | NP §3 |
| the slow-journey change to `move` | ships with D5 | NP §2 |
| `convene` date checks, `work` presence, other rows marked T | read against D1, D6 | `02_verbs.md` |
| any written-piece cap, or a meeting count, on a verb | D4's per-verb facts, and §2 rows 5, 7 | TM 12 B1, B2 |
| the era rule and courts' reading of the times | ways for troubles to end (S3) | TM 12 B7, C1 |
| threshold cards and strife decks | the table (S3c), crossing counts, deck schema change; drawn weather or sickness cards are a separate family and do not wait on this [I] | TM 12 B4, C14 |
| ending content, victory screens | S3, S4, S7, S8 and question 3 | TM 12 |
| reasons weighted by span, "answer what was done to me" | S2, and answers that close (forgive, comply, settle) | TM 12 B6, C11 |
| content with travel holds or winter slowdown | D5; no values exist | content proposal `04_first_content.md` defers to this model |
| anything authoring caste or creed quarrels into the ending | data and a reading exist | TM 12 B4 |

Not held: NP's Facts package and most first repairs; the reader (S1, R24); causes (S2); the peace, surrender and
pardon verbs and dearth reader, which are themselves prerequisites.

One cross-check: SI and NP expect days to give reasons to act late; TM 4 found the empty late passes come from
running out of wants. Days without things that arrive (letters, news, gatherings) may stay empty.

## 5. Open questions

**Put to Jordan by TM 12 §A** (its recommendation in brackets):
1. If someone else brings the peace, or you hold no office then, how does your game end? [ends for everyone, told
   from where you stand]
2. A war is settled but a court sentenced its prisoners: is it over? [only if both sides accepted the sentences in
   the terms; until answered, read as held otherwise]
3. Which treaties count as control? [the other side accepts your faction as holder of the realm's highest office]

**TM 12 "say if wrong"** (its choices, all change play): going costs the day even if refused; a meeting on a lord's
order uses your five; another major trouble standing two seasons also ends a peace; "war" includes occupation
without leave; a trouble ends when a side has no one left to carry it; a peace with many rulers is an era of change;
winter roads slower. Also: the free reply only answers; hunger ends when the shortage ends.

**Left open elsewhere:**
4. The `management_orders` list, or R13 as the test in its place (TM 9 §4, NP §7).
5. Is every order carried out by a named person (A; SI decision 5 unanswered)?
6. Days built in one step or two; requirement 9's chains inside a scene, where nobody chooses after a result (NP §3).
7. Does R5 let regimes turn over more often than eras, as R16 says (TM 12 §A, C7)? Nothing to decide until seen.
8. The office-less person has little to do (TM 12 C13): untested, "the largest risk to play".
9. How a chooser weighs a journey's cost (SI S9, TM 12 C15): no design.
10. Is the order of the five, or the diamond, firm; are faction rules by precedent wanted (parked, TM 2 §8, 12)?
11. Data for caste, creed, militarism; a petitioners' assembly verb; which verbs set a standing rule.
12. Records owed: `ED-IN-0516` still reads proposed with days open; `ED-IN-0518` for the rulings is unwritten
    (`00_register.md`).
