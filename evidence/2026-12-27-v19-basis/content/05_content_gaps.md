# Where the game has no content: one account of what testers had to make by hand

*Reference: workplan v19 part 9 rests on this account and governs where they differ (its critic corrected two statements here: caste is
in canon and in the data, and crowds do hold a creed).*

27 December. Drawn from five lists of things testers built by hand (`1_stories.md` to `5_narrative.md`, on branch
`claude/open-rulings-1798319027`), checked
against the game as it stands on main (`fa6600258`), the 956 recorded problems of 27 December, the current plan (v19, parts 1 to 7)
and the proposed strife deck (part 8, since adopted).

## The answer in one page

When testers wanted a story to happen, they had to supply things the game should have held. Most of those things are now on the
plan. This account finds:

- **13 gaps that nobody had written down** in the problem list, the plan or the strife deck. They fall in nine regions.
- **22 gaps that are known but that no planned work fills.** Most were set aside on purpose. Seven sit on a card that names them and
  does not supply them, which is easy to miss.
- **17 gaps that planned work does fill**, if it works as written. They are in one table near the end.

**The nine new regions, worst first for a story a player can follow:**

1. **Nobody has anything to hide.** The game can handle a held secret, a lie and an inquiry, but at the start there is no fact that
   anyone would want kept quiet, and no way to use one against somebody.
2. **There is nothing to argue about.** In a season of play, 13 of 20 arguments were about which house's creed is right, and the
   other seven about plots or something just said. No written question (whether Einhir
   children may be taught their own heritage, say) exists for people to disagree over.
3. **Families do not live.** Nobody marries, is betrothed, comes of age, is buried or is mourned. No child is sent to another house,
   as ward or as hostage.
4. **The Church is not on the ground.** All its officers but one sit in one town. Nobody can preach, convert, collect a tithe or hold
   a rite.
5. **Few crimes and two punishments.** Heresy, treason, theft and oath-breaking are not offences. Once the planned
   courts work, they can only jail or ban.
6. **Houses cannot ally.** Agreements cover homage, peace, tribute and the like. None covers alliance, truce, trade or marriage.
7. **Some titles are an author's working notes**, such as "the Riskbreaker (doctrine-following — foil to Torsvald)".
8. **No trouble builds by steps to a breaking point.** Only four aims have steps, two each, and the last step is written so that it
   is never reached.
9. **Nobody owns a thing.** There is no gift, keepsake, relic or heirloom, so nothing personal can be given, stolen or inherited.

**"New" needs one caution.** It means: in neither the problem list, the plan nor the strife deck. All the regions but 7 and 8 were
at least touched in a proposal of 23 December, and a follow-up on 24 December left several out, with reasons (section 3 below). That
did not reach the 27 December list or the plan, so nobody working from the plan would know.

**The 55 sample stories** (judged on paper; none was played). Seven need nothing beyond the planned work. The two cheapest
additions, written questions to argue over and secrets that can be used, free five more. All the additions together bring it to 32.
Twenty wait on threadwork, which Jordan has put on hold. Three are not playable stories or are ruled out.

**What a writer could do in a day each:** titles; secrets and rumours; questions to dispute and who stands where; family ties; creeds
for the twenty people who have none. These need little or no building before the game reads them. Threats, marriage, preaching,
punishments, belongings and crowds with a side all need building.

---

## 1. The new gaps, by region

"Lists" says how many of the five lists found the gap on their own. Sizes: S, a few rows or one function; M, one piece of machinery
and its test; L, several pieces. `T/` means `engine/season/`.

### Region 1. Nothing to hide, and nothing to hold over anyone (all five lists)

**Gap 1. No secrets or rumours at the start.**
- *What a player cannot see:* a cardinal with a past, a spy who knows it, a town that whispers. The least-shared facts today are who
  holds which post, who is tied to whom, and old town dates.
- *What is there:* one cardinal has the aim "Keep my dealings with the underworld hidden", and one duchess the belief that they hold
  "partial proof" of it (`references/npc_registry.yaml:1090`, `:1258`). The dealings themselves exist nowhere: no event, no witness,
  no paper. "Underworld" occurs in no other file the game loads.
- *Missing:* writing. *What could carry it:* the starting histories, which already give people differing accounts of three old events
  (`T/claims/histories.yaml`). *Size:* S to M. News has to travel first (card NEWS).
- *Stories:* 4, 8, 17, 18. *Ruling:* none holds it. `ED-SC-0035` says a secret is a matter of who knows what, and is impossible until
  news stops reaching everyone.

**Gap 2. No threat, bribe or blackmail.**
- *What a player cannot see:* pressure. Nobody can say "sign, or I tell the Confessor".
- *Missing:* a mechanism. *What could carry it:* the list of things that help in a contest, which says in its own notes that "a
  threat, a held secret, a held finding, a bribe" would each be one row and one function (`T/rosters.yaml`, about :5641; today's seven
  at :5673). *Size:* M.
- *Stories:* 8, 17, 18. *Ruling:* `ED-SC-0035` allows it ("fears are leverage that you can press") and refuses one form: calling in a
  debt someone owes you.
- Part 8 (5.2) turns down two old cards because "forgery and extortion run in play". Forgery does. I found no act of extortion.

### Region 2. Nothing to argue about except which house (four lists)

**Gap 3. No written questions for people to disagree over.**
- *What a player cannot see:* a debate whose subject matters. The five houses' creeds read, in full, "carries the creed of" the head.
- *An oddity:* two of the cast aim to teach "forbidden" Einhir schooling and pass on "suppressed" texts, but nothing in the
  game forbids or suppresses them (`references/npc_registry.yaml:1803`, `:1838`).
- *Measured:* seed 0, nearly all of season one: 20 arguments; 13 about a house's creed, 2 about plots, 5 about something just said.
- *Missing:* writing, first; also a way for a debate or decree to carry the result. The motions in Parliament only remove an officer or
  unseat the King (card MOTION), and a decree is "a charter, a grant, an order or a commission" (card FORMS).
- *What could carry it:* the statements people already hold and argue from. Card ARGUMENT makes winning move the listener on the
  matter argued, so the questions would have effect once written. *Size:* S to write, M to let a law result.
- *Stories:* 6, 10; and 31, which also needs violence to break up a hearing (gap 28). *Ruling:* none.
- *Neighbour already known:* lasting laws (gap 14 below).

### Region 3. Family life (list 4; list 3 in part)

**Gap 4. No marriage, betrothal, coming of age, burial or mourning.**
- *What a player cannot see:* a match that ends a feud; a prince who comes into their seat; a funeral people attend or stay away from.
  In the season accounts I read, a death is followed by no burial and no mourning.
- *Missing:* mechanisms. None of the 75 acts does any of these (`T/verb_table.yaml`). Divorce can be done (`T/rosters.yaml:114`);
  marriage cannot. Every person has an age, and the heir to the throne is 13, but the age of majority is named and never set
  (`T/rosters.yaml:5511`).
- *What could carry it:* a marriage paper, among the 14 forms of agreement (`T/instruments.yaml`). Card AFTERMATH already prompts the
  heir, kin and sworn people of someone who dies. *Size:* M; coming of age alone, S.
- *Stories:* no sample story turns on it alone. *Ruling:* none forbids marriage; births are ruled out by the closed cast
  (`ED-WR-0011`). The 24 December proposal set marriage aside because people have no recorded sex and there are no births.

**Gap 5. No wards or hostages.**
- *What a player cannot see:* a child held in another house to keep the peace.
- *Missing:* a trigger. The wardship agreement is written, and makes the ward go and live with the guardian
  (`T/instruments.yaml:182`), but nothing ever leads anyone to offer it. *Size:* S to M.
- *Stories:* 20 (45 also, but it needs a foreign army). *Ruling:* `ED-IN-0590` says "wardship waits"; that was decided by a session
  acting for Jordan. `ED-FA-0020` ratified kin held as hostages, in text only.

### Region 4. Faith on the ground (lists 3 and 4)

**Gap 6. No local clergy.**
- *What a player cannot see:* a priest. Six Church officers sit at Himmelenger and one represents the Church at the capital. No other land has
  any. The game's 41 places of worship are used only for upkeep.
- *Missing:* writing (posts) and people to fill them. *What could carry it:* `T/offices.yaml`; people from card JOINING, since the
  named cast is closed. *Size:* M.
- *Stories:* 36, 50. Part 8's Church cards address "the Church's officer there", who in most places does not exist.

**Gap 7. No preaching, conversion, tithe, rites or martyrs.**
- *What a player cannot see:* a town's faith changing, or a reason for it. One cardinal's aim is to raise wealth from tithes; there is
  no tithe. Card TORN GROUND prompts a Church officer to "preach"; there is no such act.
- *Missing:* mechanisms. *Size:* L; tithe alone, S to M, as a payment like tribute.
- *Stories:* 36, 50, 44. *Ruling:* none. *Neighbour already known:* loyalty to a creed never moves (gap 17).

### Region 5. Crimes and punishments (list 4; list 1 in part)

**Gap 8. Heresy, treason, theft and oath-breaking are not offences.**
- *What a player cannot see:* an Inquisition with something to charge. The Church's aim is to root out heresy, and three offices are
  written around it, but the 11 offences do not include it (`T/offences.yaml:3`).
- *Missing:* writing where the deed is already on record (breaking an oath, taking arms against one's lord); a mechanism where it is
  not (theft, since nobody owns anything; heresy, until a belief can be spoken). *Size:* S for the first kind.
- *Stories:* 4 (with secrets); it would strengthen 10 and 21. *Ruling:* none. The recorded problem `BND-039` half-names it: what a
  Church or guild forbids "is content for Jordan".

**Gap 9. Only two punishments.**
- *What a player cannot see:* a fine, a penance, a debt made good, a public shaming.
- *Missing:* mechanisms. The game's list of sentences is custody and ban (`T/data/content.py:17`), and card SENTENCE delivers those
  two. There is also no guild court, though one arrangement weighs its evidence (`T/arrangements.yaml:245`). *Size:* M.
- *Stories:* would strengthen 10 and 21. *Ruling:* none.

### Region 6. Dealings between houses and powers (list 4)

**Gap 10. No alliance, truce, trade agreement, marriage treaty or mediation.**
- *What a player cannot see:* two dukes standing together, or a third stepping between them.
- *Missing:* writing (the forms), then a reader for each, so that being an ally means something. *What could carry it:*
  `T/instruments.yaml`, 14 forms today, none of these. *Size:* S each to write, M to make each bind.
- *Stories:* 38, with foreign powers. *Ruling:* none forbids. Part 8's war cards offer "a truce" and "mediation"; no card in it makes
  either.

### Region 7. Titles that are notes (nobody listed it as a gap; list 3 filed a case under convenience)

**Gap 11. Office titles are copied from a column of casting notes.**
- *What a player sees instead:* "Queen (Widow Regent if Almud eliminated)", "TS Riskbreaker (Covert)", which gives away a spy, and
  "Riskbreaker (doctrine-following — foil to Torsvald)" (`references/npc_registry.yaml:809`, `:256`, `:1538`). 73 lines of the five
  season accounts print one.
- *Missing:* writing. A clean title already exists for some posts (`T/offices.yaml:634`). *Size:* S, hours.
- *Stories:* all. *Ruling:* none. Card WORDS covers place names and sentences, not titles.

### Region 8. Steps that build to a breaking point (lists 3 and 4)

**Gap 12. Aims have no ladder anyone can climb.**
- *What a player cannot see:* a commander counting slights until they act; an investigator closing in.
- *What is there:* four aims with two steps each; the first is met by knowing a person exists, and the last is written, on purpose, so
  as never to be met (`T/goals.yaml:532`).
- *Missing:* writing where the game already records what a step would look for; a small mechanism where it does not. *Size:* S per
  ladder.
- *Stories:* 3, 34, 47. *Ruling:* close to `ED-IN-0225`, which leaves story arcs without a carrier. A ladder belongs to one person's
  aim, so I read it as allowed; a session should confirm. *Neighbours already known:* `WLD-068`, `WLD-015`.

### Region 9. Things of one's own (list 4 in part)

**Gap 13. No belongings, gifts, keepsakes or relics.**
- *What a player cannot see:* a sword handed down, a ring returned, a relic stolen. People can give and seize papers and stores only.
- *Missing:* a mechanism. *Size:* M. *Stories:* none alone; theft depends on it. *Ruling:* none.

---

## 2. Known, but nothing planned fills it

Each is in the problem list or in part 8. **Bold** marks those whose card names them and does not supply them. Order: worst for a
story first.

| no. | gap | what a player cannot see | where it is recorded, and what the plan said | missing | size | stories |
|---|---|---|---|---|---|---|
| 14 | **Laws that last; what a Church or guild forbids** | a law passed, broken, repealed | `WAR-096` on SUPPLY, which builds only the cost of armies; `BND-039` on STRAWS, "content for Jordan" | writing, then mechanism | M | 6, 10, 31 |
| 15 | Crowds take no side and have no aims; the Guilds and Schoenland have no land and almost no people | a town that backs one house; a guild strike | `WLD-043`, set aside: "tried and broke" | mechanism, some writing | L | 16, 40, 44, 46, 55 |
| 16 | **Family ties for 5 of 46** | who is whose child; kin who hesitate | `CRT-003` on SUCCESSION, which settles heirless houses and writes no ties. So AFTERMATH's prompt to kin reaches one family | writing | S | deepens many |
| 17 | Creed: 20 of 46 hold none; loyalty never moves; the game reads nearly every pair of people as opposed (4,652 of 4,950) | a quarrel over faith | `CHO-042`, `BND-020`, set aside; the third in part 8 section 6, unplaced | writing for the first; mechanism | S, then M | 44, 50 |
| 18 | **What a held paper says, to the person holding it** | a charter used in an argument | `WLD-063` on WORDS (which does place names); `KNOW-036` on FORGERY (which does forging) | a route to the person | M | 13, 31 |
| 19 | **Clues to find** | an inquiry with something at the scene | CLM-3, promised on INQUIRY; the card owns no clue data, and no clue is written | writing | S | 4, 18 |
| 20 | **What counts as making amends; questioning a prisoner** | a wrong put right | `CHO-021` on ARREST, which does not say. Part 8's CLOSINGS covers part | writing | S | 10 |
| 21 | **Laying down a seat; letting a follower go** | an abdication; a lord releasing someone | `WLD-014` on LONG PLAY, which only forces the steps again. Three lists found it | a trigger | S | none alone |
| 22 | What a friend does | a friend standing by someone | `BND-031`: waits on Jordan | mechanism | M | deepens many |
| 23 | Fear, and what onlookers will think | someone held back by fear | `CHO-022`: "a design nobody has ruled". Partly wrong: `ED-SC-0035` rules that fears can be pressed | mechanism | M | 17, 18 |
| 24 | Foreign powers beyond three envoy cards | the Empire or Schoenland pursuing something | `WAR-126`, set aside; `ED-IN-0298` not in v19; no foreign armies (`ED-WR-0079`) | writing, triggers | L | 11, 25, 38 |
| 25 | Councils that can be called: the jarls, privy councils, guild masters | a council that refuses its lord | `CRT-093`, set aside; part 8 section 6, unplaced | writing, mechanism | M | 52 |
| 26 | **Caste** | the quarrel the ending asks about | `WLD-023` on ENDING, which leaves the content to Jordan; part 8 section 6 | writing | M | 40 |
| 27 | Private wealth, credit, merchants, markets, fairs, feasts, holy days | a banker, a market day, a feast | part 8 refuses the cards and sends them to its section 6, whose table omits markets and feasts | mechanism | L | 15 |
| 28 | What the sample arcs need and nothing carries: violence breaking up a hearing, stages of knowing, a measure of loyalty; acts that change a person inside | a turning point | `WLD-015`, `CHO-028`, set aside; `ED-IN-0225` | mechanisms | L | 31 and others |
| 29 | The southernmost places; travel that teaches; forgetting | a journey into the ruins | `FOOD-038`, set aside; part 8 section 6; forgetting is tied to threadwork | writing, mechanism | M | 33, 44 |
| 30 | Who rises from land nobody holds | a new power | `WLD-071`, set aside | writing | M | none |
| 31 | Elections | a contested election | `CRT-029`, `CRT-097`, `CRT-116`, set aside | mechanism | M | 52 |
| 32 | Soldiers' pay; battle orders that take time | an unpaid garrison | LAST WORD, by name; `WAR-058` | mechanism | M | none alone |
| 33 | A town's prosperity | a place well or badly governed | `FOOD-025`, set aside | mechanism | M | none alone |
| 34 | News carried by house; an investigator's running file | rivals watching each other | `KNOW-043`, `KNOW-041`, set aside | mechanism | M | none alone |
| 35 | Threadwork and the damaged world | about a third of the sample stories | **Held by Jordan** (`ED-IN-0515`): `BND-022`, `SEAT-010`, `WLD-070` and others | held | L | 20 stories, section 4 |

---

## 3. What the December proposals had already said

`proposals/2026-12-23-content-and-events/` lists secrets, kin, marriage, preaching, doctrine people can deny, tithe, penance, a guild
court, ransom, truce, alliance and trade forms (parts 02, 07, 09, 10), that speakers have nothing to argue about but wrongs (part 05),
and that no act gives a person a gift or a bribe (part 03). `proposals/2026-12-24-coordination/13_content.md` section 4 then left most of them out,
as "our call", not Jordan's:

| left out | reason given then | does the reason still stand? |
|---|---|---|
| tithe, dues | rates and dates unwritten | yes, until someone writes them |
| rites, ordination, stages of investigation | nothing reads them | yes |
| marriage | no sex recorded, no births | stands for heirs; not for marriage as a pact |
| truce and ransom | peace should run first | peace is card WAR AND PEACE in v19 |
| theft | "out of scope" | nobody owns anything (gap 13) |
| guild matters | need goods first | goods are card TRADE in v19 |
| secrets | *not* left out: row P01 planned them | the aims and beliefs were written; the secrets were not |

I found nothing in either proposal on titles that are notes, on ladders for a person's aim, or on threats and blackmail.

---

## 4. The 55 sample stories

Judged on paper. "Playable" means every step has something in the game or in planned work to carry it, not that it would arise unaided
or read well. The stories were written against an older set of rules, with counters and dice the game no longer has. I asked whether
the events of the story can happen, not whether those old rules exist; a stricter reading would give lower numbers. All depend on v19
landing, most on WORDS, NEWS and COURT, and some on the proposed strife deck.

| addition | new or known | stories it frees | running total |
|---|---|---|---|
| planned work alone | | 7 The Army That Stayed · 14 The Purple Shroud · 21 The Excommunication · 23 The General Falls · 49 The Mediator's Debt · 53 The Wound Economy · 54 What The Unaffiliated Know | 7 |
| questions to dispute, and a law that can result | new 3, known 14 | 6 The Debate That Won the Wrong Thing · 10 The Penitent Duke | 9 |
| secrets, and a way to use them | new 1, 2 | 8 What the Guilds Know · 17 The Sinigaglia Dinner · 18 The Stolen Steward | 12 |
| steps that build up | new 12 | 3 The Hammer's Reserve · 34 Ehrenwall's Count · 47 The Counter She Keeps | 15 |
| sides for crowds; people and land for the Guilds | known 15 | 16 The Empty Fort · 40 The Weight That Broke the Balance · 46 The Quiet Seizure · 55 The Withdrawal | 19 |
| faith on the ground, with heresy as a charge | new 6, 7, 8 | 36 The Tithe That Fed the Enemy · 50 The Counter That Runs Backward · 4 Vaynard's Wager (also secrets) · 44 The Invisible Majority (also sides) | 23 |
| wards and hostages | new 5 | 20 The Tutoring Demand | 24 |
| foreign powers that act | known 24, new 10 | 11 Three Crowns in a Season · 25 The Schoenland Pivot · 38 The Sandcastle Alliance | 27 |
| one need each | mixed | 1 The Unworked Clause (someone outside to call the parties) · 13 Wait Until It Sings (a view on a procedure) · 15 The Banker's War (private wealth) · 24 The Faction That Breaks (part of a house leaving it) · 31 The Quaestio of Baralta (violence breaking up a hearing, and a question to dispute) | 32 |
| threadwork | held by Jordan | 2, 5, 9, 12, 22, 26, 27, 28, 29, 30, 32, 33, 35, 37, 39, 41, 42, 43, 48, 51 | |
| not to be freed | | 19 (a passage of rules, not a story) · 45 (needs a foreign army, ruled out by `ED-WR-0079`) · 52 (its numbers were never written; needs councils) | |

**Check of the first table.** I read the source sections of 46 stories in full and the openings of the other nine, and looked for each
named need in the game. The first table said sixteen need "nothing more". Ten of those are wrong:

| story | what it lacks |
|---|---|
| 6, 10, 31 | a question to debate, or a law to pass |
| 18 | any lever on the steward |
| 36 | a tithe |
| 40, 46 | crowds with a side; Guild people and land |
| 37, 41 | threadwork (goods and sight) |
| 50 | Church officers in Varfell |

Of the other six, 21, 23, 49 and 54 hold once planned work lands, 53 holds today, and 19 is not a story. In the other direction, 7 and
14 need no foreign power, 20's demand is already on card SITES, 15 and 16 need no rite, and 30 is held with threadwork, not short of
a want.

---

## 5. Writing or building

**A writer could do each in about a day, and the game would read it with little or no building:**
titles (11) · secrets and rumours (1) · questions to dispute, with who stands where (3) · family ties (16) · creeds for the twenty (17,
first part) · clues (19) · offences whose deed is already on record (8, part) · ladders whose steps the game already records (12, part).

**Writing that shows nothing until something reads it:**
alliance, truce, trade and marriage papers (10) · clergy posts (6) · laws (14) · what counts as amends (20) · caste (26) · councils (25).

**Building:**
threats and bribes (2) · marriage, burial, coming of age (4) · an occasion for wards and hostages (5) · preaching, tithe, rites (7) ·
punishments (9) · belongings (13) · crowds' sides (15) · papers known to their holder (18) · abdication's occasion (21) · friendship
and fear (22, 23) · foreign powers (24) · wealth, markets and feasts (27) · and 28 to 34.

---

## 6. Already covered by planned work

Checked against each card's own list of what it changes. "Strife deck" cards are proposed, not adopted.

| what testers made by hand | card that supplies it |
|---|---|
| sentences for acts and events; place names | WORDS; CHRONICLE (strife deck) |
| a case from accusation to verdict | COURT, COURT NAMED, INQUIRY, ARREST, SENTENCE |
| news reaching the people it touches | NEWS, AFTERMATH, TELLING |
| wants about a real person or place | WANTS, AIMS |
| grudges from play, and old quarrels | OWN DEED, STRAWS, FIRST QUARRELS, QUARRELS |
| local judges, household officers, deputies | OFFICIALS, DEPUTIES |
| armies for each power, and the way home | ARMIES, ROAD AND HOME, RESERVES |
| a reason for war, and an end to it | WAR AND PEACE, FORMS |
| claims after a death; an empty seat | SUCCESSION |
| new people, and joining a house | JOINING |
| a town's plea and its answer | PLEA |
| a rising, and answers to it | RISING |
| orders with something to do | ORDERS |
| events nobody causes, torn ground and envoys included | DRAW, SITES, TORN GROUND, ROADS |
| people brought together about a standing trouble | GATHERINGS; STRIFE DECK (strife deck) |
| an ending reached in play | ENDING |
| works that do something; goods and town money | BUILDING, TRADE |

---

## 7. Corrections

**To the five lists.**
- Ten of sixteen "needs nothing more" verdicts are wrong (section 4).
- Appeals exist: four kinds of hearing can go to the Crown (`T/arrangements.yaml:345`, `362`, `391`, `412`). List 4 says none do.
- I read all the roughly 27 rows marked "convenience" in lists 1 to 3. Five hid something real: a Church court that needed an abbot
  (gap 6); a post shown as "Steward of the valley" (gap 11); people moved into one room, and a contested hearing set up by hand
  (both now on GATHERINGS and COURT); skills typed in (only 4 of 100 people can copy, 11 fight, 19 argue).

**To the plan and the strife deck.**
- Part 8 says nobody has an age. All 100 people have one; what is missing is the age of majority.
- Part 8 says extortion runs in play. I found no such act.
- `CHO-022` says nobody has ruled on fear. `ED-SC-0035` has, in part.
- TORN GROUND prompts "preach", which is not an act.
- `CRT-003`, `CHO-021`, `WAR-096`, `BND-039`, `KNOW-036`, `WLD-063`, `WLD-014`, `WLD-023`
  and CLM-3 are placed on cards that do not supply them.

---

## 8. Not checked

- No sample story was played. "Playable" and "covered" are read from the game's files and the plan, not seen.
- One world (seed 0) for the count of arguments, stopped just before the end of season one. Other worlds may differ.
- Of the season accounts, seed 3 was read whole in a shortened form. Seeds 0, 1 and 2 were read with the most repetitive kinds of event
  filtered out.
- `probes.py`: every title, purpose and planting line, not every body. `storybar.py`: the first 400 lines and every story shape.
- "No such act" means that a search of the game's files found none. The searches were by word, so something under an odd name could
  have been missed.
- The 23 December proposals were searched, and read in part.
- What the player's own page prints was not run; titles were seen in season accounts and test views.
- Sizes are estimates.
