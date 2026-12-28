# Valoria workplan v19, part 8: the strife deck, and what makes events a story (amendment of 27 December)

## Status: ADOPTED 2026-12-27 (`ED-WR-0116`; asked for in `ED-WR-0115`). One critic read it (verdict: adopt with thirteen changes, all made below). Section 4, era and regime, builds only through its cards in `_part10` (adopted, `ED-WR-0120`). Troubles are counted and told from the strife study's moves (`ED-WR-0122`). Resolves nothing at runtime.

Seven cards, six added to wave 3 and one to wave 4. Part 4 built the first called card (GATHERINGS) and said that
no card makes an era or an arc cause anything. Jordan has since ruled that the strife deck is built out in full,
with everything beside it that turns events into a story a player can follow:

> "we need to ensure that the strick deck gets built out as well as all complementary mechanics/systems that
> condition events into legible narratives" (27 December; "strick" is strife)

This part does three things. Section 1 is the strife deck: every kind of trouble the game can hold, what calls its
card, who is given the occasion, what it opens, how it can go and how it ends. Section 2 is the tilt: what each
scale of story changes in play, by one means each, and what it must never change. Section 3 is how it is shown.
Section 4 holds ERA and REGIME, which are not designed here. Section 5 takes, adapts or refuses every older card by
name. Section 6 is the place kept for the list of content gaps.

**Words.** A **trouble** is one matter: a kind, a place, its sides. A **called card** is an event nobody causes,
written to the record once when a trouble crosses a line, which tells people of the trouble and gives someone an
occasion to act. A **tilt** is extra worth on one named reason to act. A **story** is a run of acts in which each
answers the one before.

---

## 0. What governs everything in this part

**Supply first, then tilt.** The narrative runs of 26 and 27 December found that most failures of story are failures
of supply: news does not arrive, nothing calls for an answer, quarrels have no way to end, and acts do not record
what prompted them. A weight on choices cannot mend any of those. So the six cards of wave 3 supply (the table of
troubles, the deck, density, endings, the test, the telling), and the one card of wave 4 tilts.

**One rule for every tilt.** A tilt adds worth to a *named reason to act*. It never removes an option, forces an
act, or touches an obstacle, a pool, a probability or a draw (`ED-IN-0352`, ruling 3). Its rows name kinds and
relations ("a trouble you are a side of", "a deed done to your town"), never a person, a place or an outcome. Every
reason has at least two answering acts, and where one of them presses a quarrel another must settle it, so that
revolt and uprising stay possible and are never favoured (J-6, Jordan, 10 December).

**One means for each scale.**

| scale | what it changes in play | by what single means | what it must not do | card |
|---|---|---|---|---|
| event | how large it reads, in your digest and in the chronicle | one size worked out for each event | touch any choice, or change who hears (that is NEWS's) | CHRONICLE |
| story | answering what was done to me or mine; the strongest hold | occasion rows whose subject is a fresh deed, answered by acts that cite it | pay a second time for a grudge that regard already pays for | ANSWERS |
| arc | acting on my own want | the existing weight for an aim (card WANTS, wave 2) | store an arc (`ED-IN-0225`) | WANTS; ANSWERS reads the order |
| strife | the matters of a trouble I am a side of or live within | called cards: an occasion for the holder and for each side, and what people are told | choose or act for anyone (`ED-IN-0517`); favour revolt | STRIFE DECK, DENSITY |
| regime | held: section 4 | | | |
| era | held: section 4 | | | |

"Smaller spans hold harder" (Jordan, 24 December, R25) is the order of the three that are designed here: a trouble
I am in weighs less than my own want, and my own want less than something just done to me. ANSWERS sets the worths
in that order and reads whether play keeps it.

**Every tilt has a run that could show it does nothing.** RETELLING builds it once and fixes its numbers before any
run: off, on, a placebo and a shuffle, on the same worlds, compared seed by seed against copies of the same world
replayed with other draws. A row or card that ends that run undecided is not merged.

**A warning this part was written under.** A route that puts troubles before people who have not heard of them is
already switched on (the "within your strife" stamp and its weight on which question comes first, shipped 17
December). Its own commit records that it moved nothing in two seasons in any of three worlds, and in four seasons
moved one world of two (8,415 events to 8,439; commit `8fcf42bde`; those figures predate the season in days). Its
test, fixed in advance under plans v11 and v12, was never run. So nothing in this part relies on that route, and
RETELLING reads it first.

**The limits, opened and read.**

| limit | what it says | how this part keeps it |
|---|---|---|
| `ED-IN-0352` (Jordan, 8 November; its last row, 12 November, governs) | weighting choices toward plausible outcomes is permitted, even for people unaware; no obstacle, target number, probability, pool or draw is touched, except where Jordan rules that a draw reads a strife level (the first is A-68; the court is the second, `ED-IN-0408`); a weight on a trouble the person does **not** hold waits on a measurement and on wording Jordan ratified | every row here is a reason stamped from the person's own memory, as rows at 2, 4.5 and 6 have shipped since v14; none touches a roll. The version for people who have not heard is gated by RETELLING (STRIFE DECK, "Those who have not heard") |
| `ED-IN-0225` (Jordan, 13 September: "Maybe we just ignore the arcs now.") | no arc is built as a thing the engine holds | the arc tilt is the aim weight; an arc stays a reading over the record |
| `ED-IN-0517` (Jordan, 23 December) | the game needs events no character causes; recorded there as an assumption: a card never chooses or acts for a character | a called card tells and gives an occasion; calling, attending and deciding are people's acts |
| R-08, `ED-IN-0577` | choices are led by inclination and sampled, never simply optimal | a tilt is one more term in the same sampled choice |
| J-6 (Jordan, 10 December) | no specific bias for revolt and uprising, only that it is possible | no row is answered by riot or refusal alone; every such row also carries a settling act; the row for a standing grievance stays at 2.0 |
| the test fixed in advance and never run (CR-103 of plans v11 and v12) | off, field, field with weight, shuffled; a rule decided before the run | RETELLING is that test, and its numbers are on its card |
| time model part 12, B4 | state calls the kind of card; one gathering at a time in a place; no automatic graver card | kept as written; DENSITY calls a larger card only because the trouble itself stands in more places, never because a smaller one was ignored |
| time model part 12, B6 | one order of reasons, carried by mechanisms the game has; it waits until acts record what prompted them | the order is built for strife, arc and story only; its first two rungs (the times; what office or law asks) are held |
| the rule in the code that an occasion whose worth regard already carries is never given a paid row (D-8, `decision/choose.py::occasion_term`) | a grudge is paid for once | ANSWERS pays only for what ill feeling does not already raise |

---

## 1. The strife deck

### 1.1 Every kind of trouble the game can hold

One table, read when asked and never stored: `queries/world_q.py::troubles`, which today reads six kinds. TROUBLES
completes it. "Line" is Jordan's *threshold*; the two other words are in 1.2. Every line is a guess until TROUBLES
has counted how often it would be crossed.

**The rule for every row** (`ED-WR-0122`). A trouble is a move of the strife study
(`engine/season/harness/strife_moves.yaml`) not yet answered. Each row names the events that open it and the events
that close it, and one event opens at most one kind. Kinds are counted, moves are not: no card is called by a single
move or by how many moves there were. Only hardship from nature (hunger, dearth, sickness, torn ground), the
division of faiths present at the start, and the Church's reach, which is a count, may open without a move.

**Who is given the occasion** is always said by office and relation: "the holder" is whoever holds the office that
may call a court or council over the place; "the sides" are the people, houses or towns the trouble is between.
Every act named below is one a person can do today or one an adopted card builds; where the natural answer cannot
be done by anyone, it is in section 6 and not here.

| kind | read from | the line that calls its card | who is given the occasion, and to do what | how it can go | how it ends | can it be read today |
|---|---|---|---|---|---|---|
| hunger in a town | the events for hunger beginning and ending | two seasons standing | the holder: call a hearing, send grain, levy elsewhere; the town: petition | relief; a plea; refusal of dues; a rising; people leave | the shortage un-crossing its line | yes |
| dearth in the realm | the events for dearth | standing at all | the holder of the realm's seat, and Parliament's caller: call the realm together, open stores, send grain | relief shared; hoarding; a foreign ship sought | the shortage un-crossing its line | yes |
| civil war; foreign war | a declared war with a live commitment | two seasons standing | either head: offer terms, call a council of war, call a levy | terms; surrender; a third power joins; a truce | terms or surrender, and its captives disposed of (R27, R31) | yes. A war is the realm's and has no smaller place |
| occupation | an army on another's ground without leave | one season standing | the land's holder: demand it leave, treat, march; the army's lord: withdraw, garrison by treaty, keep it | withdrawal; a treaty; a seizure; a fight | the army leaving, or the holder's leave | yes |
| a town taken and not given up | a town seized whose former holder, their heir or their house lives and has ceded nothing | standing at all, written once | the former holder: demand it back, petition a superior, march, cede; the taker: cede, offer an agreement, hold | cession on paper; return; a war declared; a court's judgment | cession, return, judgment, or no claimant left | no: once seized, nothing reads it. TROUBLES adds it |
| an empty seat | a seat that has had a holder and has none, read from the world and not from one person's belief | one season standing | whoever may fill it: appoint; an heir: claim; the body that elects: call the election | filled; two claims; left empty | a holder seated | in part. Posts never filled are left out: three stand empty as the worlds are built |
| a disputed seat (the realm's) | two live claims on the realm's seat | standing at all | Parliament's caller: call a hearing of the claims; each claimant: yield, press, offer an agreement, go to law | a judgment; a division; a war | one holder seated and every rival claim given up, judged or dead | yes; major |
| a disputed seat (a duchy's or below) | two live claims on another seat; **its own kind, never major** | standing at all | the superior: call a hearing; each claimant as above | as above | as above | no: TROUBLES adds it under its own name, so the ending reads what it reads today |
| pleas left unanswered | each holder's own unanswered petitions | two seasons (after one season every petition reads unanswered) | the holder: answer; the holder's superior: hear it instead | granted; refused; taken over the holder's head | an answer, yes or no | yes, by its own reader |
| cases unheard | a court's list of cases without a day | a case waiting two seasons | the judge: sit (the assize) | heard; dismissed; lapsed | a verdict or a lapse | yes, by its own reader |
| an order or a due refused | refusal events (card ORDERS), leaving out towns that have risen | one refusal unanswered a season | the giver: withdraw, forgive, recall the officer, send again, go to law; the refuser: comply late, petition, offer terms | obeyed late; withdrawn; a post lost; a wider refusal | obeyed, withdrawn, paid, or the refuser dismissed | not checked; reads once ORDERS lands |
| a grant broken | a grant ended early by its maker, as STRAWS leaves that reader | standing at all | the town: petition a superior, refuse; the maker: restore it, offer another; the superior: hear it | restored; replaced; a refusal of dues | restored, replaced by a grant both keep, or judged | no until STRAWS lands: today's reader is one party's own judgement of a paper still in force |
| a rising | a town that has risen, by refusal or by riot: RISING's one reading, `risen` | standing at all | the lord: concede, call a hearing, put it down; the town's notables: speak for it, speak against, petition | conceded; put down; bought off; spreads | its own ending act, or its lapse | yes once RISING lands |
| soldiers kept too long | a body under arms more than four seasons from home, or abroad on short rations (card STRAWS) | the fifth season | the commander: send them home, relieve them, hold them; their lord: order it | sent home; refusal to march; desertion | discharged, relieved, or fed | no: built by STRAWS |
| captives held after a war | people taken prisoner and still held once a peace is made | one season after the peace | the holder: pardon, exchange, put to trial; the kin and the lord: petition, offer an exchange | released; exchanged; sentenced | freed, exchanged, pardoned, or a sentence both sides accepted (R31) | in part: nothing yet ties a prisoner to a war; TROUBLES reads those taken in a fight of that war |
| sickness standing in a town | the sickness cards' effects | two seasons | the holder: send relief, call a hearing; the households: leave, tend | contained; carried on by travellers | no household sick | in part |
| torn ground spreading | the tear's reach (card TORN GROUND) | a second place reached | the land's holder, and the Church's officer there where there is one (today six sit in one town and one at the capital; PARISH, part 9, puts one in each territory with a church): call an inquiry, send to examine, go to law | examined; preached on; ignored | the spread stopped; mending is not in v19 | no: built by TORN GROUND |
| the Church's reach | **one count for the realm**, worked out from the record (the existing count; never stored; 28 at the start, at most 5 a season) | each of its bands, once: 40, 55, 60, 65, 80 | the Church's head, who names the ground: below 60, ask for the grant of a site, found a house, go to law; **from 60, also claim land and take it**; the holder of the ground named: grant, refuse, treat, resist | granted; refused; taken to Parliament; taken by the Church; a war | each claim granted, withdrawn, judged, or made good by taking | the count reads; nothing in play reads it |
| a quarrel over creed | an open trouble whose subject is a creed | not set | the Church's head, or a bishop: call a disputation; a lord: issue a law on worship | a law both sides keep; a conversion; a ban | a law both sides keep (R27), or one side's conversion | no: the reader says "against" for 4,652 of 4,950 pairs. **Gap** |
| a quarrel over caste | the crowds written by descent, and where the southern Einhir are held lower | not set | not designed | not designed | not designed | in part: caste is in canon and in the data as descent; nothing reads it as a trouble. ENDING gains the one reading the ending needs (part 9) |
| an old quarrel | the one planted at the start (`ED-WR-0077`) | never called in play | the wronged: put it on paper, go to law, challenge, forgive | paper; a case; a duel; forgiven | settled on paper, judged, forgiven, or nobody left | yes (FIRST QUARRELS, QUARRELS) |
| a plot | people sworn together against a holder | **no card, by design** | (INQUIRY and LIES: those who hear of it) | exposed; carried out; abandoned | its motion voted, its people tried, or abandoned | announcing a plot would tell people what they do not know |
| foreign pressure | a sealed instruction held by an envoy (card SITES) | **no card, by design**: it is a secret, like a plot | the envoy, and whoever they tell (TORN GROUND's row) | told; concealed; answered | answered or withdrawn | built by SITES and TORN GROUND |
| a child on a seat | a holder under the age of majority | not set | not designed | | | everybody has an age (the heir to the throne is 13); the age of majority is named and never set, and its one reader is the era's reading of who rules, which is held. **Gap** |

**Never major**, whoever is in it: pleas, cases, orders or dues refused, a broken grant, soldiers kept too long,
sickness, a disputed seat below the realm's, and every other kind TROUBLES adds. So the ending and the cut between
eras read exactly what they read today. The list of conditions printed under an era's name would otherwise take
every new kind; TROUBLES keeps that list to major troubles, which is what it shows today (hunger, the one minor
kind now read, is already left out of it).

**The nine categories of the strife study** (`proposals/2026-11-04-strife-flows/00_MASTER.md`) each have at least
one kind here: A subsistence (hunger, dearth, sickness, torn ground); B succession (empty seat, disputed seat, a
child on a seat); C fiscal (dues refused; soldiers' pay is the gap LAST WORD carries); D governance (pleas, cases,
orders refused, a grant broken, a plot); E foreign rule (occupation, a town not given up, foreign war, foreign
pressure); F religion (creed, the Church's reach); G social order (caste, a rising); H mutiny (soldiers kept too
long); I persecution (INQUIRY's chain: an inquiry is a case, read under cases).

### 1.2 Threshold, density, saturation

Jordan's three words (24 December) are three readings of the one table, each worked out when asked.

- **Threshold**: a trouble has stood past its line in one place. It calls the card for its kind, in that place.
- **Density**: the same kind stands in **more than half of a larger place's parts, and in at least two of them**.
  The parts of a territory are its towns; of a duchy, its territories; of the realm, its duchies and the territories
  that lie under no duchy. It calls **one card at the larger place**, to the holder there, and the smaller cards for
  those parts are not called while it stands. (The realm as built has 18 territories, none with more than three
  towns, in three duchies of 4, 6 and 4 with two territories under none; "a third" would have made every territory
  dense at its first hungry town and sent two hungry towns to the King.) This is what stops hunger calling a
  gathering in nine of seventeen territories at once: where it is that wide it calls one, of the realm.
- **Saturation**: **three** or more kinds stand in one place at once. It calls **one card that names all of them**,
  to the place's holder and to the holder's superior, who is given the occasion to come, to hear, to relieve or to
  replace. The single cards for that place are not called while it stands. A war has no smaller place than the
  realm, so it never counts toward a town's three.

The same three readings exist for a house and for a person, and are used for telling only: a house's state is the
rows of what it holds; a person's is the troubles they are a side of or live within. Jordan's words: "what are the
saturations/aggregates of character/settlement/territory/faction states/matrices and consequently what kind of
strife card is called upon to coalesce and orchestrate activity."

Saturation of the whole realm is where this meets ERA, and is left to section 4.

### 1.3 The called cards

Thirty-two cards, thirty-one of them loaded, in one file, `deck/strife.yaml`, read by the loader GATHERINGS adds.
**A card carries its kind, its level, the sentence people are told, and the question put to the gathering. It
carries no acts, no date, no outcome and no name.** What answers a card is said in one place only, the rows of
`rosters.yaml: occasion_answers`. Within a kind and level, which card is used may be drawn; the cards differ only
in the sentence and the question. The sentence names the trouble; when told, it may add the latest event of it that
the hearer knows, in that event's own sentence (`telling.yaml`). The question and the occasions never change with
the latest event (`ED-WR-0122`).

| kind | at the line | where it is dense | the question put |
|---|---|---|---|
| hunger | *The empty granary*; *Bread at the gate* | *The hungry province* | relief from stores, or from elsewhere; who eats first |
| dearth | *The lean year* | *The realm goes short* | opening the stores; a ship from abroad; who eats first |
| war | *Terms sought*; *The council of war* | (a war is the realm's already) | terms; a truce; a levy |
| occupation | *Under another's banner* | *A province held* | withdrawal; a treaty of garrison |
| a town not given up | *The town not given up* | | cession; return; judgment |
| empty seat | *The vacant chair* | *Seats unfilled* | who fills it, and by what right |
| disputed seat | *Two claimants* | | whose claim is heard, and by whom |
| pleas unanswered | *Petitioners at the gate* | *The province unheard* | an answer |
| cases unheard | *The assize* | *The circuit* | the list |
| order or due refused | *The writ defied* | *The dues withheld* | withdrawal; compliance; the officer's post |
| a grant broken | *The charter broken* | | restoring it |
| a rising | *The town in arms* | *The province in arms* | terms; force |
| soldiers kept too long | *The long muster* | | going home; relief |
| captives | *The prisoners of the war* | | release; exchange; trial |
| sickness | *The fever town* | *The fever road* | relief; who may travel |
| torn ground | *The spreading ruin* | | examining it |
| the Church's reach | *The Church asks for ground* (at 40 and 55); *The Church takes ground* (at 60, 65 and 80) | (one count for the realm: no dense form) | a grant; a refusal; Parliament |
| creed | *The disputation* (written, not loaded until the reader is mended) | | a law on worship |
| three kinds at once | *The failing town*; *The failing province* | | everything standing there, in the order of 1.4 |

No card exists for a plot, foreign pressure, an old quarrel, a quarrel over caste or a child on a seat, for the
reasons in 1.1.

### 1.4 Rules every called card keeps

1. It is called by the trouble itself, never by paper about it, and never by a single move.
2. It is written to the record once when the line is crossed, with a lower line for un-crossing so that a reading
   that hovers does not write every season. That event is the whole of the "count": nothing is stored beside it.
3. One gathering at a time in a place. Where several lines are crossed: saturation before density before
   threshold; then the largest place; then the longest standing.
4. **The trouble itself is the item heard.** When a gathering is called on a card, the trouble is on its list as
   one item naming its place and its sides, and what can be decided on it is the card's question. A gathering
   called this way never meets with an empty list.
5. Where the holder already has an occasion open about the same matter (from a plea, from a waiting case), the card
   raises that occasion's worth and adds no second one.
6. The wait attaches to the matter and lapses if the cause is still there after the sitting.
7. Refusing to call it, or calling one that decides nothing, is remembered by those it concerned. People escalate by
   their own acts. There is no automatic graver card.
8. A card is news like any other: riders carry it at their pace, and a person has the occasion only once they have
   heard. A person likewise holds a trouble to be over only once they have heard that it is.

### TROUBLES · track: strife · M
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** Nothing yet in play. The game can now say, for any place, every trouble standing there, since when,
  between whom; and for any person, every trouble they are a side of or live within. A town seized and never given
  up is a trouble until it is ceded, returned or judged.
- **Run.** Three worlds, twelve seasons, on the tree as it stands at the wave's opening: for each kind in 1.1, how
  many open and how many close; and for each candidate line (one, two, three, four seasons; a half, two thirds, all
  of a place's parts; two, three, four kinds at once) how often it would be crossed, by place and season. Today six
  kinds are read and none has a line; in the critic's runs wars and an occupation stood by the end of the first
  season in all three worlds, and the time model counted hunger in 9 of 17 territories by season 3. That count is
  the "not yet", and it is what sets every line in 1.1. Control: the fingerprint of each world is identical with and
  without the new kinds, and so is every era's printed list of conditions.
- **Owns.** `queries/world_q.py::troubles` and the list of readers beside it (the kinds of 1.1 that can be read: a
  town not given up; an empty seat; a disputed seat below the realm's, as its own minor kind; pleas; cases; an order
  or due refused; a grant broken; a rising, from RISING's `risen`; soldiers kept too long; captives; sickness; torn
  ground; the Church's reach); three readings over it in the same file (a place's row; the share of a place's parts;
  the kinds standing in one place), worked out once a round and not once a person; in `::_eras`, the one line that
  lists an era's conditions, kept to major troubles; `rosters.yaml: era_conditions` (the new kinds, none major);
  `harness/soak.py` (the count of crossings: a new reading there; today it grades only that a season's cost stays
  flat and that the mix of acts settles).
- **From the moves** (`ED-WR-0122`). Each reader states its opening and closing events (1.1), and `riot.made` is
  added to the move `OP` in `harness/strife_moves.yaml`.
- **What it reuses, and adds nothing beside.** Pleas and cases keep their own readers (`::petition_ignored_by`,
  `::matters_awaiting`) and are *listed by* the table, so there is still one table and no second owner. The Church's
  reach is the existing count over the record (`::clock`), one number for the realm, read here as a column: the
  decision already taken that "a band is a line in the one trouble table". Nothing is stored.
- **Waits for.** GATHERINGS (same function); STRAWS (it mends the reader of a broken grant); WAR'S HEIRS, RISING,
  ORDERS and TAKEN TOWN landed.
- **Wrong if.** In the twelve-season run, standing kinds only climb (closing events are missing); eight petitions
  in one place count for more than one; a kind outside 1.1's exceptions opens with no event; or one event opens two
  kinds. Also: any world's fingerprint moves; any era's list of conditions gains a word; a trouble is listed twice
  under two kinds (a risen town also under "an order refused"); the same hardship opens and closes every season; a
  post never filled calls a card; or a kind in 1.1 marked readable cannot be read after all, in which case it is
  moved to section 6 and said so.
- **Rests on.** Jordan, 24 December (items 37, 39 and 40 of `proposals/2026-12-23-season-time-model_part2.md`,
  section 8: "recording states and generating matrices from primitives ... it's like it needs to be a crazy
  vectorized system"); part 12 of that proposal, B4 and B7 step 6 (count the crossings before any line is set);
  R22, R27, R31; the coordinator's note of 27 December on a seized town never ceded.
- **Rows.** None of the collected issues. **Moves:** no.
- **For Jordan to correct.** Every line in 1.1, after the count is shown.

### STRIFE DECK · track: strife, after TROUBLES · L
- **Notice.** Every kind of trouble that can be read has its card. "The King's writ has gone unanswered in Auerheim
  since the spring; the Duke is looked to." "Baralta's men have held Grauwald two seasons and it has not been given
  up; its lord is looked to, and so is Baralta." Whoever holds the right office is given the occasion, and so is
  each side of the trouble; those the news reaches are told why. When the gathering meets, the trouble is the thing
  it hears, and it can decide the card's question: who is fed first, whether the town is given back, whose claim
  stands. Someone who is a side of a standing trouble and has heard of it turns to its matters more often than a
  stranger, and is as likely to settle as to press. At the 60 band of the Church's reach its head may claim ground
  and take it, and that is the Church's own choice.
- **Run.** By hand in world 0, for each kind in turn: bring the trouble to its line; the card is written once; the
  holder has the occasion and at least two different acts answer it; each side has theirs; **the gathering meets,
  the item is heard, and one decision is made by hand for each kind**. Then with the card's row removed: nothing.
  Then RETELLING's arms over three worlds, eight seasons, once for the holders' rows and once for the sides' rows:
  cards called by kind, gatherings called for one, what each decided, and troubles that ended within two seasons of
  a card. Today: no occasion names a standing trouble (GATHERINGS builds the first five kinds), and the one stamp
  for being within a trouble is said to land on nearly everyone (about 4,100 of 4,170 stamps, row `WLD-041`, whose
  own state is "not checked").
- **Owns.** `deck/strife.yaml` (the cards of 1.3 for every kind TROUBLES reads, GATHERINGS' five folded into it:
  kind, level, sentence, question, and nothing else). In `rosters.yaml: occasion_answers`, **one row for each kind
  and part**: the holder's row (GATHERINGS' row, extended by kind) and a side's row, the side's **only where no row
  pays that side already** (`field`, `occupation`, `heir`, `complaint` and `peace_offered` exist and are left as
  they are). Their stamps in `queries/world_q.py::questions_for`, read from TROUBLES' table for the person's own
  office, home and kin, and only for a trouble their own memory holds, until their own memory holds its ending. The
  item on the gathering's list: `queries/world_q.py::matters_awaiting` returns the standing trouble as one more
  matter for the gathering called on it. The rules of 1.4 in `loop/matter.py` beside the writing of hardship events
  (`::_hardship_crossings`).
- **Those who have not heard.** Built for those who have heard. If RETELLING's first run shows that the route
  already on does nothing, the version for those who have not heard is built under the wording Jordan ratified on 8
  November, and passes the same test or goes. *With it*, a whole town turns to a trouble before the riders come, so
  the realm feels as if it has a mood, and you will sometimes see someone act on a trouble with no reason they
  could give. *Without it*, everyone acts only on what they have heard and can say why, and distant places stay
  calm until the news arrives. It comes last because its cost is the thing asked for: reasons a player can read.
- **Waits for.** TROUBLES; GATHERINGS; RETELLING; NEWS; COURT; ORDERS and STRAWS for their three kinds.
- **Wrong if.** A called gathering meets with nothing on its list; RETELLING's rule fails the holders' rows (then
  the deck goes back to GATHERINGS' five) or the sides' rows (then the sides' rows go and the cards stay); any card
  is answered by the same act four times in five; a rising or a refusal follows a card more often than under the
  placebo (J-6); a card is called for a trouble already over; a card's text decides anything; two cards are open in
  one place; or one act is paid by two rows.
- **Rests on.** `ED-WR-0115`; `ED-WR-0106`; Jordan's words of 24 December quoted on GATHERINGS; part 12, B4,
  "Cards", and B6 (the third rung); J-3 (houses, offices and seats receive inputs from strife); R22; R25; decisions
  D5, D6 and W06 of `proposals/2026-12-24-coordination/13_content.md` ("the Church's occasion to seize is a called
  card"); `ED-IN-0343` (Jordan, 5 November: "a theocratic attempted seizure occurs and the church begins taking
  land"), built at the 60 band the older design also used; `ED-IN-0352`, rulings 2 and 4.
- **Rows.** None. **Moves:** yes.
- **For Jordan to correct.** The sentences and questions; which acts answer each row; the band at which the Church
  may take.

### DENSITY · track: strife, after STRIFE DECK · M
- **Notice.** When the same trouble stands across most of a province, the province is called together once, and its
  towns are not each called. When a place has three troubles at once, one card names all three and the lord's
  superior is looked to as well: "Auerheim is hungry, its seat is empty and its dues are withheld; the Duke is
  looked to, and so is the King."
- **Run.** By hand, in a territory of three towns: hunger in one town (the town's card); in two (the territory's
  card, and the towns' cards are not called). In a duchy of four territories: two dense territories call nothing
  larger, three call the duchy. Then hunger, an empty seat and a refused due in one town (the one card, and the
  superior has the occasion); two of those three (the single cards). Each beside the same world with the row
  removed. Then three worlds, twelve seasons: cards called at each level, and the largest number open in the realm
  in any season. Today, by TROUBLES' count, threshold alone would open one in most territories by the third season.
- **Owns.** The density and saturation rows of `deck/strife.yaml`; the rule of 1.4, point 3, in `loop/matter.py`;
  one row of `rosters.yaml: occasion_answers` and its stamp in `queries/world_q.py::questions_for` (the superior's
  occasion).
- **Waits for.** STRIFE DECK.
- **Wrong if.** A single town's trouble calls a territory's card; more than three cards are open in the realm in an
  ordinary season; the superior's occasion is answered by replacing the lord four times in five; a dense trouble
  calls both the large card and the small ones; a territory under no duchy is never counted; or the large card is
  called because a small one was ignored, which is the automatic graver card part 12 refuses.
- **Rests on.** Jordan, 24 December, items 37 and 39; part 12, B4; `ED-WR-0115`; the critic's count of the realm
  as built. This card takes density and saturation out of LAST WORD's carried list.
- **Rows.** None. **Moves:** yes.
- **For Jordan to correct.** More than half, and at least two; three kinds.

### CLOSINGS · track: orders, after SWITCHES · M
- **Notice.** Every trouble has a way to end that someone can choose, and that people hear of. A private wrong can
  be forgiven, or settled on paper so that both keep it. A broken grant can be restored. Soldiers can be sent home.
  Captives can be exchanged. A town held by force can be given up without a war. When a trouble ends, those who
  knew of it are told that it has ended and how.
- **Run.** By hand in world 0, each kind in 1.1 brought to its ending by an act and, where it may lapse, by lapse;
  the table no longer lists it, and those who held it are told. Then three worlds, twelve seasons: troubles opened
  and closed, by kind and by how. Today, by the time model's reading of 24 December, a war and an occupation were
  open by season 2 in two worlds and nothing had closed. Control: the same worlds with the closing rows removed.
- **Owns.** `verb_table.yaml`: what four existing acts write when they end a trouble (the closing event). Each
  was opened: `forgive` (the wronged person lets go of their own grudge; it is drawn), `pardon` (a seat frees a
  person it holds; this, and not `release`, is what frees a captive), `discharge_troops` (a seat sends men home
  from ground it may levy) and `issue` (a grant restored is a grant issued again). `release` ends only the
  actor's own pledge and always reads to onlookers as a vow broken, and `revoke` removes the holder of a post;
  neither ends a trouble here, and the first draft was wrong to list them. one form of agreement, the settlement of a named wrong, and one for the cession of a
  town outside a war, in the forms AGREEMENTS and FORMS left; `rosters.yaml: witness_channels.event_reach` for the
  closing events; the closing halves of TROUBLES' readers for the kinds whose ending is an act this card adds.
- **Waits for.** TROUBLES; AGREEMENTS and FORMS landed; WAR AND PEACE (which owns the peace paper, untouched here).
- **Wrong if.** Any kind opens in twelve seasons in three worlds and never closes in any; a trouble closes by going
  quiet where R27 says it may not; forgiving becomes the answer to everything; or a closing act is offered to
  someone who is not a side.
- **Rests on.** R27 (a trouble is resolved when an act ends it and nothing from it is still held; a law both sides
  keep counts; going quiet does not); J-2 (a quarrel may end by lapse); part 12, fault 11 ("answering loops need
  closing answers: forgive, comply, settle"); the plan's first measure (a trouble that began and one that ended).
- **Rows.** None. **Moves:** yes.

---

## 2. The test, and the tilt

### RETELLING · the reader session · M
- **Notice.** Nothing in play. It is the run by which every row and card of this part can be shown to do nothing.
- **What exists and what is new.** `harness/arms.py` already runs a named occasion row *removed* and as a *placebo*
  (the row's answers replaced). Its placebo is unfair as it stands: the replacement is the act of tending, which
  can only be formed on a wounded person, so on a prompt about a town, a seat, a war or a plea it can never be
  chosen and the placebo is the same world as the row removed. This card mends that and adds the fourth arm.
- **The four arms.** *Off*: the row removed. *On*. *Placebo*: the same prompt at the same worth, answered by an act
  that has nothing to do with it **and can be formed on the same subject**; the reading is void unless the placebo
  act is taken on at least half as many prompts as the real row's acts. *Shuffle*: the prompt stamped on a person
  of the same rank whom it does not concern.
- **What is read.** Two things are judged: **stories that close** (a run of acts each prompted by the last, ending
  in an act that ends its matter), and **the retold season** (a fresh session is handed one named person's season
  as that person heard it and writes who wanted what, what was done to them, what they did about it and why, and
  how it stood at the end; five questions, marked against the record by a second session; neither session is told
  which arm it holds; three people a world). Two things are reported and not judged, because the row pays for
  exactly the acts they count: acts that answer another person's act, and the share of choices each kind of reason
  decided.
- **The numbers, fixed before any run.** Three worlds (seeds 0, 1, 2), each arm replayed five times with other
  draws on the same built world (`harness/storybar.py`'s `--draw-seeds`, built), compared seed by seed.
  - *Passes* when, in at least two of the three worlds, the stories that close under "on" are more than under the
    placebo and more than under "off", in each case by more than the spread among that world's five "off" replays;
    and the retold season, over the nine people, is right on at least one question in five more under "on" than
    under the placebo, and worse in no world.
  - *Fails* when the placebo or the shuffle closes as many stories as "on" within that spread in two of the three
    worlds; when one act is more than half of all answers to the row; when the row, **by itself alone**, prompts
    more than one named person in ten in the median season (for a side's row, counting only people with an office,
    a home or kin in the trouble, not everyone in a house at war: by the critic's count a quarter to a third of
    named people belong to a house at war by the end of the first season); when the share of superiors' orders
    obeyed by office-holders falls by more than five in a hundred; or when all three worlds end the twelfth season
    with the same holder of the realm's seat and the same kinds of major trouble standing, and did not without it.
  - *Undecided* is everything else. **A row or card that ends undecided is not merged.** Nothing ships at a control
    value.
- **Run.** First on the route already switched on (the "within your strife" stamp and its weight), as STRAWS has
  narrowed it: off, on, shuffled. If it fails or is undecided, the stamp and its two settings are deleted. Then on
  every row of this part as it lands.
- **Owns.** `harness/arms.py` (the fair placebo; the shuffle); `harness/storybar.py` (stories that close; the two
  reported counts); one test file; `data/fixtures.py`: `stamp_flow_within`, `flow_salience_gain` (kept or deleted
  on the first run).
- **Waits for.** MEASURE; WORDS (acts record what prompted them); STRAWS (it narrows the stamp the first run may
  delete).
- **Wrong if.** The placebo arm changes the number of prompts; the placebo act is never taken; the same seed and
  draw give two readings; or a retelling is marked by a session that knows its arm.
- **Rests on.** `ED-WR-0115` ("legible narratives"); `ED-IN-0352`, ruling 6 (Jordan's thesis that "without
  probabilistic bias, we will likely struggle to have enough events cohere" is kept as intent and *tested*); the
  test of plans v11 and v12 that was never run; the narrative session's adjudication of 27 December; the critic's
  one-season runs (the share of acts that follow another person's act read 15, 19 and 18 in 100 across the three
  worlds, so a spread between worlds would hide an effect of three points for ever).
- **Rows.** None. **Moves:** no, unless the first run deletes the stamp.

### ANSWERS · track: tilt · M
*The story scale: answering what was done to me or mine. The strongest hold. Also the order of the three.*
- **Notice.** When something is done to you, your kin, your sworn people, your lord or your town, and you come to
  hear of it, you are prompted to do something about it soon, and what you do says what it answers: "Arnlod went to
  law against the Confessor because the Confessor wounded his sister." A wrong makes it more likely that you
  complain to the doer's superior, say it aloud, offer to settle or forgive; going to law and challenging are
  already made likelier by what you feel, and gain nothing more. A person's own want counts for more than a trouble
  they are merely in, and less than a wrong just done to them.
- **Run.** RETELLING's arms, three worlds, four seasons. Supply is read first: the share of acts that record what
  prompted them, which WORDS builds. Then, of choices where two of the three reasons were both present, how often
  the nearer one decided; and WANTS' reading taken again (today about one choice in 80 is for a person's own want;
  today 0 to 36 acts in 100 follow from another's act for four leading people, `CHO-007`). Control: each worth at
  its present value, which gives back the run before this card.
- **Owns.** In `rosters.yaml: occasion_answers`: (a) a fresh wrong done to me or my kin, answered by going to law
  and challenging, **at a worth of nothing**: the prompt and the citation only, as the row `faction_seat` already
  does; (b) the same wrong answered by petitioning the doer's superior, saying it aloud, offering a settlement and
  forgiving, **paid**; (c) a fresh wrong to my town or my lord, which regard does not carry, paid for all of those
  acts; (d) a fresh kindness, paid only if a first reading shows that regard does not already reward it. The list
  of relations that count as "mine", in data. Their stamp in `queries/world_q.py::questions_for`, read from the
  person's own memory of the deed and only for two seasons after they hear. **One mark on every row of the table**
  saying its scale (a trouble; a fresh deed) or none; the row for a standing grievance (`aggrieved`) is marked "a
  standing grievance, no scale" and stays at 2.0. The worths of the paid rows, set no lower than the highest worth
  of a row marked "a trouble" (today 6, on `field` and `occupation`).
- **How it does not pay twice.** The rule in the code is that an occasion whose worth regard already carries is
  never given a paid row (D-8). What a person feels toward another already weighs on most choices (in the verb
  session's runs feeling decided 1,953 of 4,246 acts, and character and goals 14), and regard already counts wrongs
  done to kin. So acts that ill feeling raises are prompted and cited here and paid nothing; worth goes only to the
  acts ill feeling does not raise, which are also the acts that end a quarrel. AFTERMATH's rows (a death, a
  defeat, a lost town) and STRAWS' row for a person spoken of are folded into these, within the limits those cards
  set, and not kept beside them.
- **The arc scale is WANTS.** An arc is what a person does over years toward their own want. It is tilted by the
  one existing weight for an aim, which WANTS makes count for a person's own want, and nothing is stored: the arc
  is read afterwards from the record (`harness/arc.py`). That weight is in another file and another unit, so no
  loader can compare it with a row's worth; the run compares them, and this card sets `aim_gain` from that reading
  only if WANTS left the order wrong. A settlement's arc, in Jordan's words "medium to long-term character or
  settlement narrative trajectory", is the run of troubles that stood there; a settlement chooses nothing, so its
  arc is told (CHRONICLE) and tilts nothing.
- **Waits for.** STRIFE DECK (same function and rows); RETELLING; AFTERMATH, STRAWS, OWN DEED, WANTS and CLOSINGS
  landed.
- **Wrong if.** RETELLING's rule fails it; stories lengthen and none close; every wrong is answered by the same
  act; hostile acts rise with no rise in settlements; the order is kept in the data and not in play; or
  post-holders answer their superior's orders less by RETELLING's number.
- **Rests on.** R25 (Jordan: "yes, smaller spans hold harder"); part 12, B6 (the fifth rung, "something just done
  to me or in front of me", and its warning that it waits on acts recording what prompted them); D-8; J-6 and
  `ED-WR-0025` (the 2.0, left alone); `ED-IN-0225`; the plan's first measure ("one thing another person did because
  of what was done to them").
- **Rows.** None of its own: it is the test of AFTERMATH's `CHO-008`. **Moves:** yes.
- **For Jordan to correct.** The worths; which relations count as "mine".

---

## 3. How it is shown

### CHRONICLE · track: seat, after PAGE and ENDING · M
*Also the event scale: how large an event reads. Nothing on choice, and nothing on who hears.*
- **Notice.** A trouble has a name people use: "the hunger at Auerheim", "the Grauwald quarrel", "Baralta's war".
  A called card has its name. The chronicle of a season is told by its troubles and its stories, largest first:
  what opened each, who did what in it and because of what, and how it ended or that it still stands. A capital's
  fall comes before a failed lesson, in the chronicle and in your digest. On your page there is one more short
  list, the troubles you are in, each with what was last done in it and by whom, as far as you have heard. At the
  ending the realm's part is told the same way: each great trouble, how it began, how it ended. In play you are
  shown only what your character has heard; the whole is shown at the end.
- **Run.** Three worlds, four seasons: RETELLING's retold season, from the chronicle as it stands and as this card
  leaves it, with the sizes shuffled among events as the placebo. Today the chronicle prints the single deepest
  chain and picks by rarity; there is no name for a trouble beyond the era's condition; a story is named by the
  kind of event that opened it; and the column for stories in the reader of spans is empty. Control: the unchanged
  chronicle, same worlds, same readers.
- **Owns.** `telling.yaml`: names for troubles by kind, place and sides, and for the called cards (no name is a
  person's; the name is put in at the telling); one function, `queries/world_q.py::event_size` (the rank of the
  place or office an event touches, the rank of the people in it, and whether it left a lasting change), read by
  this card's chronicle and by PAGE's digest and by nothing else; `harness/chronicle.py` (told by trouble and
  story, largest first, each line saying what it answers); `harness/play_surface.py::reveal` and one list on the
  page; `decision/sheet.py::stories`, which today gives one row for each strand of acts the person has heard of
  and is changed here to give one for each trouble they are in. The era's and the regime's names are not touched (section 4).
- **Waits for.** PAGE, ENDING (same files); TROUBLES, WORDS, RETELLING.
- **Wrong if.** A stranger retells no better; a shuffled size retells as well; any choice, or any rider, reads the
  size; a name gives away what the character has not heard; the same name serves two troubles in one world; or
  anything in play reads a name.
- **Rests on.** `ED-WR-0115`; `ED-IN-0352`, ruling 1 ("legible plot points"); Jordan, 24 December ("a way to key
  log something for post hoc evaluation and fitting to produce narrative legibility"); WORDS' notice ("a capital's
  fall reads larger than a failed lesson"); R30 (the ending told from where the person stands); ruling A-49 (the
  whole is shown only at the end). Who hears stays NEWS's, by ruling A-32.
- **Rows.** None. **Moves:** no world's results; the stored pages do.

**What the other cards of the plan already show, unchanged.** WORDS: what was said, as a sentence, and what
prompted an act. PAGE: what waits on you and what calls for you. ENDING: the four parts. LONG PLAY's reader of
spans gains the story column and, with this amendment, reports each season how many wars, plots and troubles began.

---

## 4. HELD: era and regime

**Nothing in this part reads, weights or names an era or a regime.** Jordan corrected on 27 December how both words
are to be read. The wording is now in `ED-WR-0117`; the cards that carry it are not written yet. Until they are adopted:

- what exists stays as it is: the reader that cuts eras by war and peace, the three era names, the court's reading
  of the realm's standing conditions, the reader of regimes; TROUBLES keeps an era's printed list of conditions
  exactly as it reads today;
- the order of reasons in ANSWERS has three rungs, not five; the two it leaves out are "the times" and "what my
  office or the law asks", and rows about an office's duty are marked as having no scale;
- saturation of the whole realm (most kinds of trouble standing at once) calls no card;
- CHRONICLE leaves the era's and the regime's names alone.

When the cards come, they take the place of this section, and those four points are where they join.

---

## 5. Every older card: taken, adapted or refused

**Taken** means its situation and its text are used. **Adapted** means the situation is a kind in 1.1 and its card
in 1.3 does the work, without the old card's dates, scores or written outcomes. **Refused** gives the reason. The
earlier disposal for the *drawn* deck (`evidence/2026-12-27-v19-basis/content/02_cards.md`, section 7) cut most of
these because a drawn card may not do what people do; a *called* card may give the occasion, so many come back
here as adapted. Old card texts are in history (`cadf9c756^`) and under `.designs/`. The critic opened 21 rows of
5.1 against their sources; every row marked taken or adapted in 5.2 to 5.6 was then opened again by the author, and
about two dozen rows there were corrected, most from taken or adapted to refused.

### 5.1 The historical catalogue (94 cards, 12 chains)

| rows | verdict | where it goes, or why not |
|---|---|---|
| SUCC-01, SUCC-02, SUCC-03, SUCC-05 | adapted | *Two claimants*: two live claims call the superior to hear them; yielding, pressing, an agreement and law are the claimants' acts. The written sequels (a spared rival claims again; baronial free agency) are refused: they write the next event in advance |
| SUCC-04 | adapted | going to a Church court against a rival claimant is one of the acts on *Two claimants* |
| SUCC-06 | refused | an unverified pretender needs a false identity nobody can hold; FORGERY and LIES carry what can be built |
| SUCC-07 | adapted | a claimant who may call a gathering may call a rival one; that is `convene` on *Two claimants*, with no rule overriding the count |
| SUCC-08 | refused | needs private wealth outside the levy; TRADE comes first; carried in section 6 |
| BLOC-01, 02, 03, 06, 08 | refused | somebody's order; ORDERS and TRADE carry it. The toll is the old quarrel *the toll at the ford* (QUARRELS) |
| BLOC-04, BLOC-10 | refused | need foreign merchants with standing in a town; carried in section 6 |
| BLOC-05, 07, 09 | refused | need a foreign fleet (`ED-WR-0079`: envoys and trade, no armies) |
| SIEGE-01, 03, 04, 07, 08, 09 | refused | outcomes of war, which the war rules decide |
| SIEGE-02 | adapted | *The long muster*: soldiers long unpaid or unfed give their commander the occasion. The sack that follows is refused as written; pay waits on TRADE |
| SIEGE-05 | refused | writes an atrocity and a confiscation in advance |
| SIEGE-06 | adapted, for another's soldiers only | soldiers of another power lodged on a town past a season are *Under another's banner*. A lord's own soldiers lodged on their own town is refused: nobody can order it and it is no refused due |
| SIEGE-10 | refused | an outcome of war written into a claim; a siege and a disputed seat are two kinds, and it takes three to call the saturation card |
| QUAKE-01, 03, 04, 07, 08 | refused | nothing in the setting's ruin fits an earthquake; torn ground does this work |
| QUAKE-02, QUAKE-06 | refused | drought already sets the poor year |
| QUAKE-05 | refused | no hardship in play can be turned onto a neighbour |
| QUAKE-09 | taken | already the torn-ground card "the same crack in two places" (SITES, TORN GROUND); the warning ignored is rule 6 of 1.4 |
| WATER-01, WATER-07 | adapted | *The empty granary* and *The lean year*. The remission of a fixed due in a bad year, which both cards turn on, cannot be done by anyone today (section 6) |
| WATER-02, 05, 06 | taken | "the river takes the low fields" (SITES); the reclamation offer of WATER-06 is refused as an offer nobody makes |
| WATER-03 | refused | the same loss as the storm on the quay |
| WATER-04, WATER-08 | refused | ore has no use (Jordan's ruling on wood and iron, `ED-SE-0105`) |
| WATER-09 | refused | no trouble in 1.1 is about shared water, so nothing would call it |
| WATER-10 | refused | a decline over centuries |
| FAM-01, 03, 05, 09 | adapted | *The empty granary*, *The hungry province*; price ceilings and currency are refused (no price, no coin) |
| FAM-02, FAM-08 | adapted | *Bread at the gate*: hunger in a seat town asks relief from elsewhere; the dole as a standing right is refused |
| FAM-04, FAM-07 | taken | the old quarrel *grain in the short year* (QUARRELS), which names both as its source. Hunger with an army abroad is not a saturation: a war has no place smaller than the realm |
| FAM-06 | refused | a trade in grain with a price does not exist |
| PLAGUE-01, 05, 08 | refused | PLAGUE-01 is crowding after a town takes in refugees; 05 and 08 turn on shutting a town or waiving an inspection, and nobody can shut a town (ORDERS' kinds are go, send, mend, attend, muster, hold). *The fever town* asks relief only |
| PLAGUE-02, 04, 09 | taken | "a fever travels with a guest" (SITES); the assassination sequel of PLAGUE-09 is refused |
| PLAGUE-03, 06, 07 | refused | a card must not empty the realm |
| CLIM-01, 02, 07, 08 | refused | no fleets; the storm and the late ship cover the coast |
| CLIM-03, 05, 06, 09 | refused | a slow decline nobody caused, which the long-play readings forbid |
| CLIM-04 | adapted | hunger across a province for two seasons is *The hungry province* |
| COIN-01, 02, 03, 06, 07, 08, 09, 10 | refused | there is no coin or credit in play; carried in section 6 behind TRADE |
| COIN-04 | adapted | *The long muster*; the old quarrel *the unpaid garrison* at the start |
| COIN-05 | adapted | a realm that cannot meet its needs calling the estates is *The realm goes short* and Parliament's caller; the concealed deficit is refused |
| TRADE-01 to TRADE-10 | refused | need merchants with standing, or a secret route; the late ship is as far as the cast goes; carried in section 6 |
| THR-01 to THR-12 | refused | each writes the next event in advance. What they wanted, one trouble leading to another, is now done by state: a third kind standing in the same place calls the saturation card |

### 5.2 The grounded deck (`proposals/grounded_event_card_deck_v1.md`; nine cards have text)

| rows | verdict | where it goes, or why not |
|---|---|---|
| OPP-01, OPP-07, OPP-08 | refused | an offer with nobody making it |
| OPP-02, OPP-06 | refused | someone must decide to hold games or found a body; a person's own aim (WANTS) |
| OPP-03, OPP-04 | refused as an offer | nobody makes the offer. Its lasting matter, a grant that binds every later holder, is the old quarrel *the Church's boundary* (QUARRELS), which names this card as a source |
| OPP-05 | refused | a code and no text |
| COURT-01, 02, 03, 05, 07, 08 | refused | court intrigue is acts and memories (OFFICIALS, DEPUTIES, MOTION) |
| COURT-04 | refused | a code and no text |
| COURT-06 | refused | there is no marriage contract in play, and a card may not change a council's rule of consent. A claim pressed against a sitting holder is already *Two claimants* |
| CLIM-01 to CLIM-09 (this deck's) | refused | duplicates of the catalogue's weather |
| GEO-06 | adapted, on its phrase only (no text survives) | arrears are the old quarrel *the unpaid garrison*; pay itself waits on TRADE |
| GEO-09 | refused | denouncing a treaty is somebody's act, and only a phrase survives |
| GEO-01, 02, 03, 05, 07, 08 | refused | foreign armies, or a code and no text |
| GEO-04 | refused | a town cut off from supply by a blockade, which needs a severed road; not an occupation |
| ECON-01 to ECON-08 | refused | need coin and credit; ECON-03's vote in Parliament is MOTION's, and a card flips no rule of consent |
| XSCALE-01 to XSCALE-08 | refused | two or three systems moved by script |
| GOVFRIC-02 | adapted, on its phrase only | a guild that asks for seats is a plea; unanswered, *Petitioners at the gate*. No trigger survives |
| GOVFRIC-06, GOVFRIC-07 | refused | forgery runs in play (FORGERY). Extortion does not: no such act exists, and LEVERAGE (part 9) builds pressing someone with what they dread; neither is a card |
| GOVFRIC-01, 03, 04, 05, 08, 09 | refused | a code and no text |

### 5.3 The Goldenfurt town deck (28) and its engine rewrite

| rows | verdict | where it goes, or why not |
|---|---|---|
| G101 | adapted | a widow petitions for her levied son: PLEA's "send our people home"; unanswered, *Petitioners at the gate* |
| G501 | refused | a sequel written in advance (the son returns embittered) |
| G102 | taken | the old quarrel *the toll at the ford* |
| G103, G402 | adapted | *The empty granary* |
| G201, G202, G203, G205 | refused | an order somebody must give (ORDERS); the tithe and lodging do not exist |
| G204, G603 | refused | the acts of a priest over years. The Church's reach is one count for the realm, so no card reads one town's chapel |
| G301 | refused | changes nothing anybody could lose |
| G302, G303, G504 | refused | a person's own offer |
| G401 | adapted | a riot is never a card; the standing rising is *The town in arms*, which gives the lord concession and force alike |
| G403, G404, G604 | refused | acts; no market |
| G502, G503 | refused | letters and rumours are acts (STRAWS' "spoken of", folded into ANSWERS) |
| G505 | refused as a card | proof held over a magistrate is a memory; worth writing as a starting claim (section 6) |
| G601, G602, G606 | refused | fired by progress counters; what remains is a person's aim (WANTS) and, for G606, the recall of an officer, which a row already prompts |
| G605 | refused for now | a public rite tolerated or dispersed waits on the creed reader (section 6) |
| G701 | refused | waits on torn ground reaching that far |
| G702 | taken | "a crop comes up wrong" (SITES) |
| the rewrite's five openings (market dispute, levy grievance, the church draws near, the old rite, the law takes sides) | adapted, three of five | they are quarrels dealt to a town's seats when the world is built. The market dispute is the old quarrel *the toll at the ford*; the levy grievance is a plea, then a due refused; the old rite waits on the creed reader. The church drawing near has no town-sized reading (one count for the realm), and the law taking sides is no trouble: both refused |
| the rewrite's seasonal docket for `convene` | refused | a gathering is called by a trouble, never by the season |

### 5.4 Tensions, the conflict design, the ignition analysis, the pair validation

| rows | verdict | where it goes, or why not |
|---|---|---|
| the six tensions (royal crisis, Feldmark famine, cardinal independence, guild fracture, Einhir incident, ministry crisis) | taken | live today; one is drawn when the world is built |
| disputed succession, heresy at Himmelenger, guild schism, Einhir ban, Feldmark famine (earlier names) | adapted | each is the nearest live tension (royal crisis, cardinal independence, guild fracture, Einhir incident, Feldmark famine) without its scores and deadlines; the heresy case as written is one cardinal's act and is refused |
| border incident at Ehrenfeld | adapted | the old quarrel *whose walls* stands on the same ground (the garrison at Ehrenfeld). The incident itself, a soldier dead on each side and a cause for war on a three-season clock, is refused |
| the Altonian ultimatum | taken | the envoy card "the Emperor asks for the Prince's schooling" (SITES), which names it as its source, without its deadline or its score |
| Löwenritter exercises; martial honour pressure | refused | a muster is somebody's act, and the trigger "no battle for four seasons" would favour war |
| the graduated Löwenritter autonomy (loyal, restless, autonomous, split) | adapted | a garrison that stops answering its lord is an order refused: *The writ defied*. The four stored stages and their triggers on the Crown's scores are refused |
| the bishop appointment | adapted | *The Church asks for ground*: the Church's head names a town and asks to govern it. Its trigger (a church of the second size and no governor) is refused; the realm's count calls it. The same source keeps the mass seizure at 60, which is *The Church takes ground* |
| the five friction settlements | taken, in part | the cathedral district, the Gransol market and the two Einhir sites are live as tensions; the barracks at Ehrenfeld is the old quarrel *whose walls*. Their check every season is refused |
| the Niflhel provocation | refused | that house is dissolved |
| the first king's death | refused | canon leaves it open |
| the name day, harvest accounting and winter council | refused | dates on a calendar; only the season's opening council is fixed |
| black markets, intelligence brokers, thread sites | refused | TRADE, INQUIRY and threadwork (held) |
| the pair quarrels C1 to C6 and the fifteen further pairs | adapted | each pair is a quarrel between two houses; the kinds of 1.1 are the forms it can take, and STRIFE DECK's rows give each side its reason. No row names a pair |

### 5.5 The miraculous event, the world-event rows, the board-game decks, the arc register

| rows | verdict | where it goes, or why not |
|---|---|---|
| the miraculous event and its three cards (miracle or method, sovereign grace, southern knowledge) | refused | ground mends only when mended, and threadwork is held (`ED-IN-0515`) |
| `we.crop_failure`, `we.plague`, `we.route_severed`, `we.altonian_pressure` | taken | drought; the fever on the road; the hard winter and the river up; the two envoy cards |
| the clock cards T-01 to T-05, C-01 to C-05, I-01 to I-05, and the tables at every twenty points | adapted, for the Church's alone | opened at source (commit `8a16ce79b`, the board-game compilation, "Clock-Threshold Events"). A count crossing a band is exactly a threshold. C-01 (at 40, the Church demands recognition and Parliament must convene) and C-03 (at 80 there, a seizure of one territory a season; the later conflict design and the live count put it at 60) become *The Church asks for ground* and *The Church takes ground*: the card gives the occasion and the Church's head chooses. C-02 (at 60, excommunication threatened against every duke) is an act, refused. T-01 to T-05 (monsters, thread on battlefields, the rupture) are refused with threadwork, held. I-01 (the tutoring demand) is the envoy card already; I-02 to I-05 (probe units, invasion) are refused: no foreign armies |
| C-04 (holy state), C-05 (momentum broken) | refused | an outcome written in advance |
| S-01, C-17, S-09, BE-1, S-10 | taken, as already built | drought, hunger, sickness, the river cards |
| BE-2 (bumper harvest), S-20 (thread quiet) | refused | the year's draw already; nothing happens |
| S-14, BE-10, C-19 | taken | the three torn-ground cards |
| S-12, C-16, S-02, BE-5, the trade mission | taken | the envoy cards |
| S-07, S-04, BE-9, the proxy arms deal | refused | the late ship covers it; the rest needs trade |
| S-11 (parliamentary crisis), C-18 (judicial confrontation) | refused | a session called by the draw, and one landmark case whose ruling the card chooses; Parliament is called by a trouble or by MOTION, and a case is COURT's |
| C-14 (conscription crisis), S-05 (desertion) | refused | a lord raising troops beyond their right is an act; desertion is one way *The long muster* can go, never a card |
| C-20 (restoration rally), BE-7 (Einhir festival), the Einhir heartland rising | refused for now | a public rite allowed or dispersed waits on the creed reader (section 6); the rising is fired by scores |
| the guild strike | refused | fired by a wealth score; a guild has no dues to withhold until TRADE |
| S-18 (border skirmish) | refused | a fight drawn from the deck is people's doing; *whose walls* is the nearest quarrel |
| S-03, BE-8 (assassination), C-11, C-12, S-19, S-13, S-16, S-15, S-06, BE-3, BE-4, S-17, C-15, Himlensendt's sermon, the Riskbreaker notice, Klapp | refused | each is a person's doing and may be neither drawn nor called: a called card gives an occasion about a standing trouble and never does a deed |
| BE-6 (mine collapse) | refused | ore has no use |
| S-08, C-13 | refused | a clue placed at the start does it better |
| the co-movement rows CM-01 to CM-20 | refused | they moved clocks together |
| the arc register: every ARC, NPC and TE row, collisions A to J, BG-CV-01 to 05 | refused as cards | no arc is a thing the engine holds (`ED-IN-0225`). They stay what the plan already makes them: sample stories the long run forces again as a test. Their gatherings (the tribunal, the tied vote, excommunication, the winter court, the Lions' table) are sittings COURT and MOTION build; the parish revolt and the tax revolt are *The dues withheld* |

### 5.6 The content proposal of 23 December, and the strife study

| rows | verdict | where it goes, or why not |
|---|---|---|
| drought, the storm on the quay, rot in the granary, hearth fever, camp flux | taken | live |
| the hard winter; failing together; the Katepano is instructed; the Schoenland ship is late | taken | ROADS, TORN GROUND, SITES |
| the unpaid garrison; the old forgery | taken | live as old quarrels |
| the seven old quarrels | taken | FIRST QUARRELS and QUARRELS |
| the southernmost places (the locked city, the snapped ground, the gate camps) | refused as cards | they are places; carried in section 6 |
| the eleven offences; the eight orders | taken, less two orders | COURT and SENTENCE own the offences; ORDERS builds six kinds of order (go, send, mend, attend, muster, hold). Remitting a due is performed by nothing, and arrest is ARREST's; unheard or refused, they are kinds in 1.1 |
| the occasions (dearth, a waiting case, the bench, an accusation, summoned, charged, instructed, sickness) | taken | each is a row a wave-2 or wave-3 card owns; dearth and sickness now also have cards |
| Parliament called by writ when something needs consent, and one fixed sitting after harvest | adapted | called by a trouble (*The realm goes short*, *Two claimants* for the realm's seat). The fixed sitting after harvest is refused: only the season's opening council is fixed (decision D7) |
| the written festivals, quarter days, the weekly market and the fair | refused | dates on a calendar; a market waits on TRADE; carried in section 6 |
| the bodies with no assembly (the jarls' assembly, the inner council, the guild masters, the college of prelates, the privy and regency councils) | adapted | a called card needs a body to call; where none exists the occasion goes to the single holder. Carried in section 6 |
| the study's five openings and its categories A to I | taken | 1.1 |
| the study's opening and joining events | taken | as the events TROUBLES' readers read |
| the study's endings (the trouble persists; a penalty on the place; a concession; authority wins; a leader executed; a grant revoked; a settlement) | taken as readings | LONG PLAY reports how each trouble ended, in these words; none is a target |
| the study's deck (seeds drawn at the world's start, one per category) | refused | one old quarrel a world (`ED-WR-0077`); the rest comes from play |
| the world-cards proposal of 12 November (families tension, set piece, strife, case; a docket for `convene`) | adapted | its strife family is this deck; its docket by season is refused |
| the settlement pressure score from 0 to 10 that chose which band of card to draw | refused | one stored number standing for every trouble; the table of 1.1 keeps them apart, and 1.2 reads them together without adding them |

---

## 6. Content gaps

Jordan's second instruction of 27 December was to go through the narrative runs for every moment where content had
to be built by hand because it did not exist. That account has arrived, and **part 9 places every one of its 35
gaps**: on a card, on an existing card, or left out with the reason and what it costs a player.

The gaps this part found itself, and where part 9 puts each:

| gap | what it stops | where it goes |
|---|---|---|
| the reader for a quarrel over creed says "against" for nearly every pair | *The disputation*; public rites; the ending's "religious conflicts resolved enough" | MATTERS gives people particular questions to differ on, and LAWS gives a creed quarrel its ending (a law both sides keep); loyalty that moves is left out |
| nothing reads caste as a trouble (it is in canon and in the data as descent) | a quarrel over caste | ENDING gains the reading the ending needs; a card for the quarrel is left out |
| the age of majority is never set (everybody has an age) | a child on a seat; regency | SUCCESSION, one value, drafted at 16 |
| soldiers' pay | the unpaid half of *The long muster* | LAST WORD, behind TRADE |
| coin, credit and merchants with standing | the fiscal cards refused in 5.1 and 5.2 | left out, behind TRADE |
| bodies that can be called together (assemblies and councils with no sitting) | a called card reaching a body and not one holder | left out; LAST WORD |
| the southernmost places | torn-ground cards beyond the first three | left out, with threadwork |
| nobody can remit a due, shut a town's gates, or mediate another's quarrel | the most natural answers to hunger, sickness, war and a rising | left out: each is one kind of order or one act nobody has designed. A truce, which the war cards ask for, is made by PACTS (part 9); without part 9 the war cards ask for terms and a levy only |
| nothing ties a prisoner to the war they were taken in | *The prisoners of the war* reads only those taken in a fight | TROUBLES, as its card says |
| proof held over an officer as a starting claim (Goldenfurt's G505) | one more way a world can open | MATTERS (a secret) |
