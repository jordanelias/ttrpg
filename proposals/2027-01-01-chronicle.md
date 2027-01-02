# The Chronicle: the record, the states, and the hand on events

## Status: RATIFIED by Jordan, 1 January 2027 (`ED-IN-0631`, "approve all open items and continue working"). NOT BUILT. Design only, lane WR (`ED-WR-0129`, `0131` to `0137`).

**What it changes in `engine/season/`:** one new list of states, one reading written at each season's close, and one view that replaces two reports. It takes in the adopted strife decks and **amends them in three places** (section 3).

## In short

The Chronicle is a part of the game, as fieldwork and the social contest are. Nobody in the world writes it, reads it or knows of it. It does two things:

- **It keeps.** Everything that happened, and how every state of the realm stood at each season's close, from the era down to one act. Jordan can open all of it at any time.
- **It leans.** When a state crosses its line it plays that strife's card, presses whoever must answer, and draws in people who share something with the quarrel. It never decides what anyone does, never alters the odds of an act, and moves nobody who has not heard.

It makes situations and does not tell stories. Whoever reads it finds the story.

**It never sets the pace** (`ED-WR-0136`, Jordan: "never set the pace, true events only as they happen").

## 1. The whole view

A working mock-up, made from a real run, goes with this design. Every page opens into the one below it:

**the era** → **regimes of truth** → **strife**, by deck → **one trouble** → **one act**

The same acts can also be reached by place (realm, duchy, province, town), by post and by person. One page lists every state with its lines and its course by season.

| Level | What is entered |
|---|---|
| Era | The six questions of `ED-IN-0607`. For each: how divided the towns are, how far apart the powers' rules are, how far rule lies from belief, and which side rules. Never peace or war |
| Regime of truth | The rules by which things count as true, for people who never agreed to them: what can be true, by what proof, who may say so, which courts and rites apply them, whom they reach, who is shut out. |
| Strife | One quarrel under its deck, with every trouble that grew from it. Wars and land taken are here, once |
| Trouble | Where and when; who; its line and when it was passed; what it follows from; what opened it; what followed; how it ended, or that it stands |
| Act | Who, when, where; why, as they saw it; what led to it; what it changed; how many know of it; and whether the Chronicle put the matter before them |
| Post, law, case, house, town, person | Who held it and when; what was decided; every entry they are in. A privilege Parliament grants is entered as a law is, with its condition and whether it was met (`ED-FA-0132`). A person's page shows whose informant they are, since when, and what they passed on (`ED-FA-0133`). Both wait for their own designs |

**One path down, from the run** (test world 1, one year, nobody playing):

1. **The era.** On the faith, 60 townspeople in 100 hold to Solmund and 32 to the old faith. That is 1.54 on a scale where 2 is an even split; it stood at 1.49 until winter. The Church's influence stood at 33, 38, 43 and 48.
2. **Strife: Succession.** The largest of 29: *The empty seat: King*, with eight troubles in it.
3. **The trouble.** Opened in summer, closed in autumn. Its line is "as it happens". Three people then claimed the one seat.
4. **The act.** Confessor Arne Himlensendt stripped King Almud Almqvist of the crown. Why, as the Confessor saw it: in pursuit of the aim "the Church suppresses the Restoration Movement", and because a motion had carried. 93 people or crowds still know of it at the year's end. Queen Lenneth claimed the seat by inheritance and holds it.

The run also shows a gap. The vote on the King is in the record, and the Confessor's reason says "a motion had carried", but nothing links the two.

**A strife that stands from the first day**, such as the contest of the three rulers (`ED-FA-0128`, `ED-FA-0129`), opens with the world. Its page shows each step up or down in order, with the act that made it. The steps themselves belong to that design.

**If the Church splits** over who may speak with God (everyone, or the Confessor alone: `ED-FA-0137`, `ED-FA-0138`, `ED-FA-0140`), the record would hold:

- two regimes of truth, alike but for that article;
- what the Duchess and the Confessor each claim, when, and who believes which, town by town. Belief in her right to rule is counted apart, since someone may hold either without the other. It never says whether either is right;
- a strife of faith, opened by the act that first set her claim against the Confessor's, with every step after it.

The split alone is not a new era. It is a dispute inside the present one, on question 6. An era turns only when the courts and rites that bind people take up the other answer and hold to it for two seasons, or when one side prevails and the dispute stays settled as long. Counting who follows whom needs something new: today both sides would be counted as Solmund.

**What is left out of a strife's page:** acts that changed no post, land, law, life or side are a count that can be opened. Nothing is left out of *Every act*.

## 2. Where states and thresholds live

**One list, `engine/season/states.yaml`.** Each row says what the state measures, at which level, which function reads it, its lines, which deck or era question it feeds, and what follows when a line is crossed. Two parts:

- **figures**, 31 rows, in appendix A. Their lines sit today in several files; they move here, and the settings that tests vary take their value from here.
- **troubles**, the 39 rows the strife decks already have (`rosters.yaml: trouble_kinds`), moved unchanged, in appendix B.

Where crossing a line makes something happen, the crossing is written in the log as an event, and so is falling back, as hunger already is. That is how the game and the reader both know since when.

The game refuses to start if a row has no reader or a reader has no row, as the trouble list does now.

**One reading a season.** At each season's close the game writes down every state's figure and every trouble then standing, with the date. Nothing edits it afterwards. It is saved with the game.

**Why it has to be stored.** An earlier draft said everything could be worked out afresh from the log. From the log as it is written today, it cannot. The log says that a store or a building changed, and seldom by how much. In two worlds a simple reader tried to recover past figures from it:

| Past figure | Recovered correctly |
|---|---|
| State of buildings that have changed since | 4 of 192 |
| Health of people not whole at the time | 3 of 37 |
| Coin in each chest | 17 of 60 |
| Grain in each store | 98 of 118 |

Writing the amount onto every event would also work. It touches every act in the game to save what one reading a season saves, so it is the dearer road.

**Keeping one truth.** The log stays the truth about what happened, and the world as it stands is the truth about now. The reading is the truth about then. No rule, choice or card reads it: cards are played from the live state, by the same functions that fill the reading. Removing it would change no world. Where a later look back disagrees with it, the page shows the dated reading.

**The rule this changes.** The code rules say a total may be worked out but not held as a value of its own. One sentence is added: *a dated reading of a total, written once at a season's close and never edited, is a record of the past and may be kept; nothing in play reads it.* It goes in three places: `01_AXIOMS.md` T-a, and `holonic_ARCHITECTURE.md` section 22 in the table's last row and in 22.4, clause 4. Nobody in play is told a reading, and an era's crossing reaches no character. The cost is small: about 30 kilobytes and half a second a season, where a saved world of three seasons is already 134 megabytes.

**No line without a count.** A line is set only after it has been counted over three worlds. One crossed in the same season in every world is a date, and is struck. The Church's influence looks like one: 33, 38, 43 and 48 in both worlds read for a full year. The cause is known. Each thing a churchman proclaims adds 1, believed or not, so acts add 9 to 31 a season against a ceiling of 5, and the ceiling is all that shows.

## 3. How it leans

Three things, and no others:

1. **It plays the card** when a state crosses its line, as the adopted decks have it. Playing it writes one event, which is the news.
2. **It presses the seat that must answer**, by the deadline that deck already has.
3. **It shows people** what they share with a strife. (It was to draw them together over it; see below.)

Accidents (weather, sickness, a letter from abroad) go on being drawn as now, at most three a season.

**Drawing together: BUILT, COUNTED AND DROPPED on 1 January 2027 (`ED-WR-0138`).** It failed the test in section 6, played for four seasons of the eight it asks. People who share something with a strife already act on it twice as often as those who share nothing (35 in 100 against 16; a link, not shown to be the cause), and being offered it as one more reason moved them no more than it moved strangers. What one shares with a strife is **shown** instead: on a player's page, by what their character knows, and in the Chronicle, for everyone who took a part. No card, no weight and no limit is built. What follows is kept as the design that was tried.

**As it was designed.** Most strifes today are lonely. In three worlds at the third season, 11 strifes stood open in each, and more than half had one person in them. Yet 25 to 30 of some 70 named people had heard of a strife they were not in and shared a town, a tie or a wrong with it.

- **What makes two matters alike:** the same town; a tie to someone in it (kin, friend, sworn); a wrong by the same person; a plea or case of their own waiting on the same seat. Belonging to the same house is not enough, or every war would take in everyone.
- **What it does.** A person who has heard of such a strife is shown it beside their own matters, with everything they share with it: "Your plea waits on the lord this town has turned against." They may ask on its behalf, speak when it is heard, or go on as before. A plea or case of their own before the same seat is marked as touching the strife.
- **How strongly.** It adds no weight of its own. The more that is shared, the more reasons are shown, and each is worth what the character design says it is worth. Where someone shares something with two strifes, both are shown and they choose. If counting shows this is too weak, a step may be added and counted again.
- **How it is resisted.** By doing something else. Nothing is lost, and that strife is not put to them again until they hear something new of it.
- **Where strifes meet.** Two strifes sharing a person, a town or a seat each name the other on their page. They become one only by the decks' own rule.

**What this amends in the decks.** They already draw in those bound by a tie. This adds the shared wrong and the shared seat as grounds, and the mark on a person's own plea, where today only an office's matters are marked. It also changes the decks' own brake, which narrows the rule if more than one named person in ten is drawn in. Here 25 to 30 in 70 would qualify. I would hold the brake for each strife instead of for the realm: **no strife draws in more than one named person in ten, the closest first.** And their test stands: if people drawn by what they share do no more about a strife than strangers would, drawing together is dropped.

**Counted since, on 1 January 2027,** in two worlds at the close of each of their first four seasons, with nobody yet shown anything. Without the brake, 42 and 35 of some 70 named people would be drawn in by the second season, 25 and 50 by the third, 37 and 44 by the fourth. With it, 18 at most in the first two seasons, 16 to 38 in the third and 23 to 31 in the fourth, against a limit in section 6 of a third (22 or 23) in the median season. So the brake is needed, and later seasons may still pass the limit. The ranges are there because most people share only one thing with a strife, and "the closest first" does not say who comes first among equals; that is to be settled when this is built.

**Pace.** The Chronicle sets none (`ED-WR-0136`). A card is played when its state crosses the line, never held back or hurried. Some seasons will be crowded and some empty.

## 4. Who sees what

- **Jordan, and anyone testing or balancing:** all of it, at any time.
- **A player in play:** only what their character has seen or heard, as they heard it, with no hint that there is more.
- **When the player's character dies**, the world goes on and the player takes up someone else living in it (`ED-WR-0137`). They then see what that person knows, and nothing more.
- **When the player gives the world up, or it reaches its own ending:** all of it, with what their characters had believed set beside what was so.

## 5. What moves in

| Now | What becomes of it |
|---|---|
| `rosters.yaml`: `trouble_kinds`, `era_conditions`, the Church's influence and its lines | rows of `states.yaml` |
| `queries/world_q.py`: the readings of troubles, strife, eras, regimes and influence | one file of their own, unchanged |
| `deck/*.yaml`, `data/tensions.py`, the drawing of cards in `loop/matter.py` | stay as they are, as the Chronicle's |
| `harness/spans.py`, `clocks.py` | deleted once the whole view answers what they answer |
| `harness/troubles.py` | stays until every line is set: it is what counts them across worlds |
| `harness/chronicle.py` | becomes the whole view and the character's view |
| `harness/arc.py`, `harness/strife.py` | stay: the first is a reading the view uses; the second compares the game with the historical study |

| Plan card | Change |
|---|---|
| CHRONICLE | Becomes this design; keeps its names for troubles and its size for events |
| TROUBLES | Its list moves into the one list, content unchanged |
| DECKS | Amended as section 3 says |
| ERA TURNS | Reads a turn from which side rules, and counts the two held seasons from the crossing events |
| TOLD BY TENET | Becomes the era page's list of strifes that bear on a question. No choice reads it |
| WORDS | A deed done because a motion carried names the motion |
| LAWS | Adds laws to the record, and the era readings that wait on them |

STRIFE DECK, DENSITY, GATHERINGS, CLOSINGS, the private and office cards and the rest of the strife track belong here too, unchanged. **Staying elsewhere:** how a person chooses, and how any act is resolved.

## 6. How each part is checked

| Part | The check | It fails if |
|---|---|---|
| The stored reading | The same worlds with and without it; the same world run twice | any world differs, or the two readings do |
| The list | A figure's row removed, then its reader removed (troubles pass this today) | the game still starts |
| The record | Three worlds, four seasons: every trouble that stood at any season's close | it has no entry, two entries, or no end and is not open. Today this fails: 6 of 12 troubles standing at the first close were gone a season later with no end given, and 10 of 45 over one world's year |
| Crossings | Every figure on one side of its line at one close and the other at the next | the log has no crossing event between the two |
| The whole view | Ten questions with known answers, five needing two links or more, put to readers new to the world; some get the links shuffled | the shuffled view does as well |
| Interest | Each reader names a situation they want to follow, and why | most cannot |
| Drawing together | Three worlds, eight seasons: on; off; and offered to strangers of like rank | strifes with three or more people *who acted in them after being shown them* do not rise by half over off, or strangers do as much; or one strife draws in more than one named person in ten; or all of them together draw in more than a third in the median season; or the largest strife is the same in all three worlds |
| Influence shown | Every act done on a matter the Chronicle put forward is marked so | one is found unmarked |

## 7. Settled, and still Jordan's to correct

**Assumed, for you to correct:**
- Accidents such as weather and sickness go on being drawn as today, whatever strife is open.
- The whole view stays closed to a player in play (A-49, as `ED-WR-0137` changes when it opens).
- The struggle for the throne and independence from Altonia are shown in the era but do not end one by themselves.

**Answered by the coordinating session on 1 January 2027, and approved with the rest:**
- One dated reading a season is kept (`ED-WR-0132`). The sentence goes into the code rules when the list is built, not before.
- The three amendments to the decks stand (`ED-WR-0134`), with the test that drops drawing together if strangers do as much.
- A-49 governs who sees the whole. The older line in `01_AXIOMS.md` AX-7, "No state is hidden from the player", is mended in the same change as the code rules.
- The Confessor's act against the King is meant: Parliament votes and the Church agrees (`ED-FA-0119`).
- The two repairs in section 8 mend adopted work. They go first.

## 8. Order of building

1. Two repairs to adopted work: a trouble always records its end, and a post's beginning and end name its holder. Then the list, beginning with a sweep for any line it lacks, and the season's reading.
2. The whole view, and the two old reports deleted.
3. The decks' first cards (built). Then drawing together, with its test (dropped, `ED-WR-0138`; what one shares is shown).
4. The character's view and the first page.
5. Laws, regimes and the other era questions, as the work they wait on lands.

## 9. Precedents

- **Dwarf Fortress.** Its Legends mode lists figures, sites, peoples and regions with their events, and a setting can keep undiscovered history hidden ([wiki](https://dwarffortresswiki.org/index.php/DF2014:Legends)). Its ages are labels there and do not affect play ([wiki](https://dwarffortresswiki.org/index.php/Year)). Read in search extracts only; the site refused to be opened.
- **RimWorld.** The storyteller reads running figures such as wealth, number of colonists and recent deaths ([wiki](https://rimworldwiki.com/wiki/AI_Storytellers)), and Cassandra's threats come in fixed alternating stretches ([wiki](https://rimworldwiki.com/wiki/Cassandra_Classic); second page in extract only). Those add up to a running pressure figure. This design has none.

---

## Appendix A. The figures

| Level | State | Lines | When crossed | Feeds | Today |
|---|---|---|---|---|---|
| Realm | **The faith question: how divided the towns are**. Townspeople who hold to Solmund against those who hold to the old faith. 0 is agreement, 2 an even split | To be set from counting, with a lower line for closing | The question opens, or closes | The era, question 1 | Readable today; no line |
| Realm | **The faith question: how far apart the rules are**. What the courts, laws and rites of each power apply, weighed by the people each decides for | To be set | As above | The era, question 1 | Waits for LAWS |
| Realm | **The faith question: rule against belief**. How far what is applied to people lies from what they hold. This is what shows a conquest | To be set | As above | The era, question 1 | Waits for LAWS |
| Realm | **The faith question: which side rules**. Which creed the courts, laws and rites apply, by the people each decides for. The other three show distance; only this shows a change of side | The side changes, and holds two seasons | The era turns | The era, question 1 | Waits for LAWS |
| Realm | **The other five questions**. Readings still to be designed: two of the five have three sides | To be set | As above | The era | Waits for the powers' stands to be data |
| Realm | **The Church's influence**. 0 to 100. Acts for and against it, at most 5 a season | 40, 55, 60, 65, 80 | From 60 the Confessor is to be allowed to claim and take land (`ED-IN-0343`). It shows how near the Church is to ruling and starts nothing by itself; what moves it is being designed with the Confessor's road to rule (`ED-FA-0136`) | The era, question 6; deck F | Nothing in play reads it yet; rises like a calendar |
| Realm | **Towns going hungry**. The share of peopled towns whose need is not met | Over 1/6: a card. 1/2: dearth begins. Under 1/4: dearth ends | Dearth bars the ending | Deck A; the ending | Live |
| Realm | **Seasons of quiet**. Seasons since the last great trouble ended or land changed hands | 2 | The ending may be reached | The ending; today also the era | Live |
| Realm | **How long a war has stood**. Seasons since it was declared | 2 | Goes when ERA TURNS lands: a war alone ends no era | Today it ends an era of peace | Live, to be dropped |
| House | **Towns held**. Of the nineteen | All nineteen | The ending, if the realm is also quiet | Question 5; the ending | Live |
| House | **Coin in the chest**. Coin in each chest | None | Nothing by itself: what it cannot pay is the line below | Deck C | Live |
| Army | **Seasons unpaid**. Seasons running a company went without pay | 2 | The company goes home | Deck H | Live |
| Town | **Food wanting**. The share of this season's need that reached nobody | Above 0 | Hunger begins; it ends when the need is met | Deck A | Live |
| Town | **Food in the town**. Seasons of its own need in its own stores | 2 | After bad weather, less than this at harvest makes it a failed harvest | Deck A | Live |
| Town | **A year's food within reach**. The town's own stores and those it may draw on, against a year's need | Less than four seasons' need | No births; after a harvest, *The lean year* | Deck A | Live |
| Town | **People**. Heads living there | Half of those at the start | A reason in *The failing town* | Deck A | Readable; line planned (A10) |
| Town | **How divided the town is in faith**. As for the realm, in one town | To be set | Ground for *The disputation* | Deck F; question 1 | Live; no line |
| Town | **Turned against its lord**. Share of the townspeople who hold a wrong against the same lord | More than half | *The town turns*; a second event when it falls back | Deck D | Planned (D13, card S4) |
| Town | **State of the buildings**. Each building, 0 to 1000 | By kind: 800, 500 or 100 | Its use is shut until mended; worn through, the ground may break | Deck A | Live |
| Post | **Orders a superior has heard were not obeyed**. Count against one officer, in the superior's own memory | 3 | The superior is asked whether to dismiss them | Deck D | Live |
| Court | **How long a case has waited**. Seasons since it was opened | 2: a card. 4: it lapses | The case is dropped | Deck D | Live |
| Post | **How long an oath has run**. Seasons since it was given or renewed | 4 | Service lapses | Deck D | Live |
| Person | **Health**. 0 to 1000 | 800, 500, 100, 0 | One scene fewer a season at each; death at 0 | Deck B, for a holder | Live |
| Person | **Wounds to a belief**. Count, for each belief held | 2; 3 | At 2 the belief weakens; at 3 they must face it | None | Live |
| Person | **Wrongs held against one person**. Weight of what that one did to them, fading with time | 1; 2 for a fellow officer; 3 for one's own head | At 1 they may complain; at 2 or 3 the duty not to act against that person lifts | Deck D | Live |
| Person | **A wrong worth a duel to blood**. The worst single wrong, never faded: a death or wound to them or their kin | 1.5 | They may call that person out | Deck D | Live |
| Person | **Hatred of one person**. How far they are set against them, 0 to -1 | -0.16 | They may try to kill | None | Live |
| Person | **What others say of them against what they know of themselves**. The gap between the two | 500 | They are asked what to do about it | None | Live |
| Person | **Two private counts**. Failures of rule by one person; failures in war by one person | 3 | A question is put to them | None | Live |
| Person | **Feeling for the Thread**. A person's own gift | 30 | Threadwork is open to them | None | Held with threadwork |
| Person | **Age**. Years | 16 | Of age: may hold a seat without a regent | Deck B | Live |

Not yet complete: most of the game's 347 settings are weights, dice and sizes, but not each has been opened. The sweep for lines still missing is the first step of building.

## Appendix B. The troubles

In brackets, the line at which each plays its card. Every line is still a guess awaiting its count (`ED-WR-0128`).

| Deck | Troubles |
|---|---|
| A. Hunger | hunger (as it happens); dearth (as it happens, no card); hungry land (hunger, in any of the province or duchy's towns and at least 2); hungry realm (hunger, in more than one in six of the realm's towns and at least 2); lean harvest (as it happens); kept from food (stood 1 season); fever (as it happens); fever carried (as it happens) |
| B. Succession | holder failing (as it happens, when health falls below half); empty chair (as it happens); disputed chair (as it happens); child in chair (stood 1 season); seats unfilled (empty chair, in more than half of the province or duchy's seats and at least 2); contested (as it happens) |
| C. Dues | uneven levy (2 times in 4 seasons); dues refused (stood 1 season); dues withheld (dues refused, in more than half of the province or duchy's towns and at least 2) |
| D. Government | plea unanswered (stood 2 seasons); land unheard (plea unanswered, in more than half of the province or duchy's towns and at least 2); case waiting (stood 2 seasons); seat unobeyed (more refused than obeyed in 4 seasons, and at least 2); oath given back (as it happens); blood (stood 2 seasons); failing place (3 kinds of trouble at once) |
| E. Strangers' rule and war | occupation (as it happens); land held (occupation, in more than half of the province or duchy's towns and at least 2); town not given up (as it happens); fields lost (2 times in 4 seasons); war gone quiet (stood 2 seasons); still held (stood 1 season); civil war (as it happens, no card); foreign war (as it happens, no card) |
| F. Faith | church took (as it happens); church asks (stood 1 season) |
| G. Rank | risen (as it happens); land risen (risen, in more than half of the province or duchy's towns and at least 2); lower plea (stood 2 seasons) |
| H. Soldiers | fed short abroad (stood 2 seasons) |
| I. Persecution | sentenced (3 times in 4 seasons) |

**Designed and not yet in the list**, each waiting on a planned card: torn ground; an emptying town; an heir come of age; someone passed over for a seat; unpaid wages and refused tithes; a charter broken; a pact broken; a garrison's wrongs; a town of two faiths disputed; a forbidden practice kept up; soldiers who will not march (`proposals/2026-12-30-strife-decks/30_deck_states.md`).
