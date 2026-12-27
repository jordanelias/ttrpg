# Valoria workplan v19, part 8: the strife deck, and what makes events a story (amendment of 27 December)

## Status: PROPOSED amendment to an adopted plan (`ED-WR-0115`, Jordan, 27 December). Not yet read by its critic, and not adopted. Resolves nothing at runtime.

Ten cards, added to waves 3 and 4. Part 4 built the first called card (GATHERINGS) and said that no card makes an
era or an arc cause anything. Jordan has since ruled that the strife deck is built out in full, with everything
beside it that turns events into a story a player can follow:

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
what prompted them. A weight on choices cannot mend any of those. So the seven cards of wave 3 supply (the table of
troubles, the deck, endings, how large an event reads, the telling), and the three cards of wave 4 tilt.

**One rule for every tilt.** A tilt adds worth to a *named reason to act*. It never removes an option, forces an
act, or touches an obstacle, a pool, a probability or a draw (`ED-IN-0352`, ruling 3). Its rows name kinds and
relations ("a trouble you are a side of", "a deed done to your kin"), never a person, a place or an outcome. Every
reason has at least two answering acts, and where one of them presses a quarrel another must settle it, so that
revolt and uprising stay possible and are never favoured (J-6, Jordan, 10 December).

**One means for each scale.**

| scale | what it changes in play | by what single means | what it must not do | card |
|---|---|---|---|---|
| event | who hears of it and how large it reads | one size worked out for each event; riders, the digest and the chronicle read it | touch any choice | SIZE |
| story | answering what was done to me or mine; the strongest hold | occasion rows whose subject is a fresh deed, answered by acts that cite it | pay a second time for a grudge that regard already pays for | ANSWERS |
| arc | acting on my own want | the existing weight for an aim (card WANTS, wave 2) | store an arc (`ED-IN-0225`) | WANTS, GRADES |
| strife | the matters of a trouble I am a side of or live within | called cards (who is given an occasion, and what people are told), then one occasion row for sides | choose or act for anyone (`ED-IN-0517`); favour revolt | STRIFE DECK, DENSITY, SIDES |
| regime | held: section 4 | | | |
| era | held: section 4 | | | |

"Smaller spans hold harder" (Jordan, 24 December, R25) is the order of the three that are designed here: a trouble
I am in weighs less than my own want, and my own want less than something just done to me. GRADES makes the loader
keep that order.

**Every tilt has a run that could show it does nothing.** Three arms on the same worlds and seeds: off; on; and a
placebo, which is the same prompt at the same size answered by an unrelated act. It passes only if more acts answer
acts, more stories close, and aims and troubles decide more choices than under the placebo; and a stranger given
one person's season can retell it. It fails if the placebo does as well, if one act answers everything, if more than
one named person in ten is prompted in an ordinary season, if office-holders obey their superiors less, or if every
world ends alike. RETELLING builds that run once and every card below uses it.

**A warning this part was written under.** A route that puts troubles before people who have not heard of them is
already switched on (the "within your strife" stamp and its weight on which question comes first, shipped 17
December). Its own commit records that it moved nothing in two seasons in any of three worlds, and in four seasons
moved one world of two (8,415 events to 8,439; commit `8fcf42bde`). Its test, fixed in advance under plans v11 and
v12, was never run. So nothing in this part relies on that route, and RETELLING reads it first: if it does nothing
it is deleted (CLAUDE.md §0.2: nothing ships inert).

**The limits, opened and read.**

| limit | what it says | how this part keeps it |
|---|---|---|
| `ED-IN-0352` (Jordan, 8 November) | weighting choices toward plausible outcomes is permitted, even for people unaware; no obstacle, target number, probability, pool or draw is touched; a weight "inside choose" on a trouble the person does not hold needs an amendment Jordan directs | every tilt is worth on a reason the person's own memory holds; none touches a roll. The one design that would need the amendment is written as SIDES' second version and not built |
| `ED-IN-0225` (Jordan, 13 September: "Maybe we just ignore the arcs now.") | no arc is built as a thing the engine holds | the arc tilt is the aim weight; an arc stays a reading over the record |
| `ED-IN-0517` (Jordan, 23 December) | the game needs events no character causes; recorded there as an assumption: a card never chooses or acts for a character | a called card tells and gives an occasion; calling, attending and deciding are people's acts |
| R-08, `ED-IN-0577` | choices are led by inclination and sampled, never simply optimal | a tilt is one more term in the same sampled choice |
| J-6 (Jordan, 10 December) | no specific bias for revolt and uprising, only that it is possible | no row is answered by riot or refusal alone; every such row also carries a settling act; the paired test of 12 December is run again by GRADES |
| the test fixed in advance and never run (CR-103 of plans v11 and v12) | off, field, field with weight, shuffled; a rule decided before the run | RETELLING is that test, with the placebo arm, and its rule is on its card |
| time model part 12, B4 | state calls the kind of card; one gathering at a time in a place; no automatic graver card | kept as written; DENSITY calls a larger card only because the trouble itself stands in more places, never because a smaller one was ignored |
| time model part 12, B6 | one order of reasons, carried by mechanisms the game has; it waits until acts record what prompted them | the order is built for strife, arc and story only; its first two rungs (the times; what office or law asks) are held |

---

## 1. The strife deck

### 1.1 Every kind of trouble the game can hold

One table, read when asked and never stored: `queries/world_q.py::troubles`, which today reads six kinds. TROUBLES
completes it. "Line" is Jordan's *threshold*; the two other words are in 1.2. Every line is a guess until TROUBLES
has counted how often it would be crossed.

**Who is given the occasion** is always said by office and relation: "the holder" is whoever holds the office that
may call a court or council over the place; "the sides" are the people, houses or towns the trouble is between.

| kind | read from | the line that calls its card | who is given the occasion, and to do what | how it can go | how it ends | can it be read today |
|---|---|---|---|---|---|---|
| hunger in a town | the events for hunger beginning and ending | two seasons standing | the holder: call a hearing, send grain, remit a due, levy elsewhere | relief; a plea; refusal of dues; a rising; people leave | the shortage un-crossing its line | yes |
| dearth in the realm | the events for dearth | standing at all | the holder of the realm's seat, and Parliament's caller: call the realm together, open stores, remit | relief shared; hoarding; a foreign ship sought | the shortage un-crossing its line | yes |
| civil war; foreign war | a declared war with a live commitment | two seasons standing | either head: offer terms, call a council of war, call a levy; any power not in it: offer to mediate | terms; surrender; a third power joins; a truce | terms or surrender, and its captives disposed of (R27, R31) | yes |
| occupation | an army on another's ground without leave | one season standing | the land's holder: demand it leave, treat, march; the army's lord: withdraw, garrison by treaty, keep it | withdrawal; a treaty; a seizure; a fight | the army leaving, or the holder's leave | yes |
| a town taken and not given up | a town seized whose former holder, their heir or their house lives and has ceded nothing | standing at all, and again each fourth season | the former holder: demand it back, petition a superior, march, cede; the taker: cede, offer an agreement, hold | cession on paper; return; a war declared; a court's judgment | cession, return, judgment, or no claimant left | no: once seized, nothing reads it. TROUBLES adds it |
| an empty seat | a seat with no holder | one season standing | whoever may fill it: appoint; an heir: claim; the body that elects: call the election | filled; two claims; left empty | a holder seated | in part: the vacancy is known, not read as a trouble |
| a disputed seat | two live claims on one seat | standing at all | the superior, or Parliament for the realm's seat: call a hearing of the claims; each claimant: yield, press, offer an agreement, go to law | a judgment; a division; a war | one holder seated and every rival claim given up, judged or dead | yes for the realm's seat only |
| pleas left unanswered | each holder's own unanswered petitions | two seasons | the holder: answer; the holder's superior: hear it instead | granted; refused; taken over the holder's head | an answer, yes or no | yes, by its own reader |
| cases unheard | a court's list | a case waiting two seasons | the judge: sit (the assize) | heard; dismissed; lapsed | a verdict or a lapse | yes, by its own reader |
| an order or a due refused | refusal events (card ORDERS) | one refusal unanswered a season | the giver: withdraw, forgive, recall the officer, send again, go to law; the refuser: comply late, petition, offer terms | obeyed late; withdrawn; a post lost; a wider refusal | obeyed, withdrawn, paid, remitted, or the refuser dismissed | not checked; reads once ORDERS lands |
| a grant broken | a grant ended early by its maker (card STRAWS) | standing at all | the town: petition a superior, refuse; the maker: restore it, offer another; the superior: hear it | restored; replaced; a refusal of dues | restored, replaced by a grant both keep, or judged | in part: the breach is stamped and nothing answers it |
| a rising | a riot made and not yet put down, bought off or answered (card RISING) | standing at all | the lord: concede, parley, put it down; the neighbours' lords: send help, stay out; the town's notables: speak for it, speak against | conceded; put down; bought off; spreads | its own ending act, or its lapse | yes once RISING lands |
| soldiers kept too long | a body under arms more than four seasons from home, or abroad on short rations (card STRAWS) | the fifth season | the commander: send them home, relieve them, hold them; their lord: order it | sent home; refusal to march; desertion | discharged, relieved, or fed | no: built by STRAWS |
| captives held after a war | people taken in a war that has ended | one season after the peace | the holder: release, exchange, put to trial; the kin and the lord: petition, offer an exchange | released; exchanged; sentenced | freed, exchanged, pardoned, or a sentence both sides accepted (R31) | in part: the ending reads it; nothing prompts |
| sickness standing in a town | the sickness cards' effects | two seasons | the holder: shut the gates by order, send relief, call a hearing | contained; carried on by travellers | no household sick | in part |
| torn ground spreading | the tear's reach (card TORN GROUND) | a second place reached | the land's holder and the Church's officer there: call an inquiry, order people out, send to examine | examined; preached on; ignored | the spread stopped; mending is not in v19 | no: built by TORN GROUND |
| the Church's reach | the Church's standing in a place, counted from the record (the existing count; never stored) | each of its bands, once | the Church's officer there: ask for the grant of a site, found a house, go to law; the land's holder: grant, refuse, treat | granted; refused; taken to Parliament | the claim granted, withdrawn or judged | the count reads; nothing in play reads it |
| a quarrel over creed | an open trouble whose subject is a creed | not set | the Church's head, or a bishop: call a disputation; a lord: issue a law on worship | a law both sides keep; a conversion; a ban | a law both sides keep (R27), or one side's conversion | no: the reader says "against" for 4,652 of 4,950 pairs. **Gap** |
| a quarrel over caste | nothing | not set | not designed | not designed | not designed | no data at all. **Gap** |
| an old quarrel | the one planted at the start (`ED-WR-0077`) | never called in play | the wronged: put it on paper, go to law, challenge, forgive | paper; a case; a duel; forgiven | settled on paper, judged, forgiven, or nobody left | yes (FIRST QUARRELS, QUARRELS) |
| a plot | people sworn together against a holder | **no card, by design** | (INQUIRY and LIES: those who hear of it) | exposed; carried out; abandoned | its motion voted, its people tried, or abandoned | announcing a plot would tell people what they do not know |
| a child on a seat | a holder under age | not set | not designed | | | no ages in play. **Gap** |
| foreign pressure | a sealed instruction held by an envoy (card SITES) | an instruction unanswered a season | the envoy, and whoever they tell (card TORN GROUND's row) | told; concealed; answered | answered or withdrawn | built by SITES and TORN GROUND |

**Never major**, whoever is in it: pleas, cases, orders or dues refused, a broken grant, soldiers kept too long,
sickness. So the ending and the cut between eras read exactly what they read today.

**The nine categories of the strife study** (`proposals/2026-11-04-strife-flows/00_MASTER.md`) each have at least
one kind here: A subsistence (hunger, dearth, sickness, torn ground); B succession (empty seat, disputed seat, a
child on a seat); C fiscal (dues refused; soldiers' pay is the gap LAST WORD carries); D governance (pleas, cases,
orders refused, a grant broken, a plot); E foreign rule (occupation, a town not given up, foreign war, foreign
pressure); F religion (creed, the Church's reach); G social order (caste, a rising); H mutiny (soldiers kept too
long); I persecution (INQUIRY's chain: an inquiry is a case, read under cases).

### 1.2 Threshold, density, saturation

Jordan's three words (24 December) are three readings of the one table, each worked out when asked.

- **Threshold**: a trouble has stood past its line in one place. It calls the card for its kind, in that place.
- **Density**: the same kind stands in at least a third of a larger place's parts (the towns of a territory, the
  territories of a duchy, the duchies of the realm). It calls **one card at the larger place**, to the holder there,
  and the smaller cards for those parts are not called while it stands. This is what stops hunger calling a
  gathering in nine of seventeen territories at once (the time model's own finding): it calls one, of the realm.
- **Saturation**: three or more kinds stand in one place at once. It calls **one card that names all of them**, to
  the place's holder and to the holder's superior, who is given the occasion to come, to hear, to relieve or to
  replace. The single cards for that place are not called while it stands.

The same three readings exist for a house and for a person, and are used for telling only: a house's state is the
rows of what it holds; a person's is the troubles they are a side of or live within. Jordan's words: "what are the
saturations/aggregates of character/settlement/territory/faction states/matrices and consequently what kind of
strife card is called upon to coalesce and orchestrate activity."

Saturation of the whole realm is where this meets ERA, and is left to section 4.

### 1.3 The called cards

Thirty-three cards, thirty-two of them loaded, in one file, `deck/strife.yaml`, read by the loader GATHERINGS
adds. A card is its kind, its level
(threshold, density, saturation), the sentence people are told, and two lists of acts: what the holder may do, and
what a side may do. **A card carries no date, no outcome and no name.** Within a kind and level, which card is used
may be drawn; the cards differ only in the sentence and in what the gathering is asked.

| kind | at the line | where it is dense | what each asks |
|---|---|---|---|
| hunger | *The empty granary*; *Bread at the gate* | *The hungry province* | relief from stores; relief from elsewhere; remission of a due |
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
| a rising | *The town in arms* | *The province in arms* | terms; force; mediation |
| soldiers kept too long | *The long muster* | | going home; relief |
| captives | *The prisoners of the war* | | release; exchange; trial |
| sickness | *The fever town* | *The fever road* | shutting the gates; relief |
| torn ground | *The spreading ruin* | | examining it; moving people |
| the Church's reach | *The Church asks for ground*; *The new house* | *The Church's province* | a grant; a refusal; Parliament |
| creed | *The disputation* (written, not loaded until the reader is mended) | | a law on worship |
| three kinds at once | *The failing town*; *The failing province* | | everything standing there, in the order of 1.4 |

*The disputation* is the one written and not loaded. No card exists for a plot, an old
quarrel, a quarrel over caste or a child on a seat, for the reasons in 1.1.

### 1.4 Rules every called card keeps

1. It is called by the trouble itself, never by paper about it.
2. It is written to the record once when the line is crossed, with a lower line for un-crossing so that a reading
   that hovers does not write every season. That event is the whole of the "count": nothing is stored beside it.
3. One gathering at a time in a place. Where several lines are crossed: saturation before density before
   threshold; then the largest place; then the longest standing.
4. Where the holder already has an occasion open about the same matter (from a plea, from a waiting case), the card
   raises that occasion's worth and adds no second one.
5. The wait attaches to the matter and lapses if the cause is still there after the sitting.
6. Refusing to call it, or calling one that decides nothing, is remembered by those it concerned. People escalate by
   their own acts. There is no automatic graver card.
7. A card is news like any other: riders carry it at their pace, and a person has the occasion only once they have
   heard.

### TROUBLES · track: strife · M
- **Notice.** Nothing yet in play. The game can now say, for any place, every trouble standing there, since when,
  between whom; and for any person, every trouble they are a side of or live within. A town seized and never given
  up is a trouble until it is ceded, returned or judged.
- **Run.** Three worlds, twelve seasons, on the tree as it stands at the wave's opening: for each kind in 1.1, how
  many open and how many close; and for each candidate line (one, two, three, four seasons; a quarter, a third, a
  half of a place's parts; two, three, four kinds at once) how often it would be crossed, by place and season.
  Today six kinds are read, none has a line, and the time model's own count was hunger in 9 of 17 territories by
  season 3. That count is the "not yet", and it is what sets every line in 1.1. Control: the fingerprint of each
  world is identical with and without the new kinds, because nothing reads them yet.
- **Owns.** `queries/world_q.py::troubles` and the list of readers beside it (the kinds of 1.1 that can be read:
  a town not given up, an empty seat, a disputed seat at any seat of a duchy or above, pleas, cases, an order or due
  refused, a grant broken, a rising, soldiers kept too long, captives, sickness, torn ground, the Church's reach);
  three readings over it in the same file (a place's row; the share of a place's parts; the kinds standing in one
  place); `rosters.yaml: era_conditions` (the new kinds, none major); `harness/soak.py` (the count of crossings).
- **What it reuses, and adds nothing beside.** Pleas and cases keep their own readers and are *listed by* the
  table, so there is still one table and no second owner. The Church's reach is the existing count over the record
  (`world_q.clock`), read here as a column: the decision already taken that "a band is a line in the one trouble
  table". Nothing is stored.
- **Waits for.** GATHERINGS (same function); WAR'S HEIRS, RISING, ORDERS and TAKEN TOWN landed.
- **Wrong if.** Any world's fingerprint moves; a trouble is listed twice under two kinds; the same hardship opens
  and closes every season; or a kind in 1.1 marked readable cannot be read after all, in which case it is moved to
  section 6 and said so.
- **Rests on.** Jordan, 24 December (items 37, 39 and 40 of `proposals/2026-12-23-season-time-model_part2.md`,
  section 8: "recording states and generating matrices from primitives ... it's like it needs to be a crazy
  vectorized system"); part 12 of that proposal, B4 and B7 step 6 (count the crossings before any line is set);
  R22, R27, R31; the coordinator's note of 27 December on a seized town never ceded.
- **Rows.** None of the collected issues. **Moves:** no.
- **For Jordan to correct.** Every line in 1.1, after the count is shown.

### STRIFE DECK · track: strife, after TROUBLES · L
- **Notice.** Every kind of trouble that can be read has its card. "The King's writ has gone unanswered in Auerheim
  since the spring; the Duke is looked to." "Baralta's men have held Grauwald two seasons and it has not been given
  up; its lord is looked to, and so is Baralta." Whoever holds the right office is given the occasion; those the
  news reaches are told why; the sides of the trouble learn that it has been noticed. What anyone does is their own.
- **Run.** By hand in world 0, for each kind in turn: bring the trouble to its line; the card is written once; the
  holder has the occasion and at least two different acts answer it; the sides are told. Then with the card's row
  removed: nothing. Then three worlds, eight seasons: cards called by kind; gatherings called for one; troubles that
  ended within two seasons of a card, beside the same worlds with the deck's rows removed. Today: no occasion names
  a standing trouble (GATHERINGS builds the first five kinds). Then RETELLING's three arms.
- **Owns.** `deck/strife.yaml` (the cards of 1.3 for every kind TROUBLES reads, GATHERINGS' five folded into it);
  the two lists of acts on each row; the occasion rows in `rosters.yaml: occasion_answers` for a standing trouble by
  kind (GATHERINGS' row, extended) and its stamp in `queries/world_q.py::questions_for`; the rules of 1.4 in
  `loop/matter.py` beside the writing of hardship events (`::_hardship_crossings`).
- **Waits for.** TROUBLES; GATHERINGS; NEWS; ORDERS and STRAWS for their three kinds.
- **Wrong if.** More than one holder in five has such an occasion open in an ordinary season; any card is answered
  by the same act four times in five; a rising or a refusal follows a card more often than under the placebo (J-6);
  a card is called for a trouble already over; a card's text decides anything; or two cards are open in one place.
- **Rests on.** `ED-WR-0115`; `ED-WR-0106`; Jordan's words of 24 December quoted on GATHERINGS; part 12, B4,
  "Cards"; decisions D5, D6 and W06 of `proposals/2026-12-24-coordination/13_content.md`; `ED-IN-0343` (Jordan, 5
  November: the Church's influence should reach a point where it "begins taking land"), built here as the Church's
  occasion to ask, with the land's holder given the answer.
- **Rows.** None. **Moves:** yes.
- **For Jordan to correct.** The sentences; which acts answer each card.

### DENSITY · track: strife, after STRIFE DECK · M
- **Notice.** When the same trouble stands across a province, the province is called together once, and its towns
  are not each called. When a place has three troubles at once, one card names all three and the lord's superior is
  looked to as well: "Auerheim is hungry, its seat is empty and its dues are withheld; the Duke is looked to, and so
  is the King."
- **Run.** By hand: hunger in one town of three (the town's card); in two of three (the territory's card, and the
  towns' cards are not called); then hunger, an empty seat and a refused due in one town (the one card, and the
  superior has the occasion). Each beside the same world with the row removed. Then three worlds, twelve seasons:
  cards called at each level, and the largest number open in the realm in any season. Today, by TROUBLES' count,
  threshold alone would open one in most territories by the third season.
- **Owns.** The density and saturation rows of `deck/strife.yaml`; the rule of 1.4, point 3, in `loop/matter.py`;
  one stamp in `queries/world_q.py::questions_for` (the superior's occasion).
- **Waits for.** STRIFE DECK.
- **Wrong if.** More than three cards are open in the realm in an ordinary season; the superior's occasion is
  answered by replacing the lord four times in five; a dense trouble calls both the large card and the small ones;
  or the large card is called because a small one was ignored, which is the automatic graver card part 12 refuses.
- **Rests on.** Jordan, 24 December, items 37 and 39; part 12, B4; `ED-WR-0115`. This card takes density and
  saturation out of LAST WORD's carried list.
- **Rows.** None. **Moves:** yes.
- **For Jordan to correct.** A third of the parts; three kinds.

### CLOSINGS · track: orders, after SWITCHES · M
- **Notice.** Every trouble has a way to end that someone can choose, and that people hear of. A private wrong can
  be forgiven, or settled on paper so that both keep it. A broken grant can be restored. Soldiers can be sent home.
  Captives can be exchanged. A town held by force can be given up without a war. When a trouble ends, those who
  knew of it are told that it has ended and how.
- **Run.** By hand in world 0, each kind in 1.1 brought to its ending by an act and, where it may lapse, by lapse;
  the table no longer lists it, and those who held it are told. Then three worlds, twelve seasons: troubles opened
  and closed, by kind and by how. Today, by the time model's reading of 24 December, a war and an occupation were
  open by season 2 in two worlds and nothing had closed. Control: the same worlds with the closing rows removed.
- **Owns.** `verb_table.yaml`: what `forgive`, `release`, `discharge_troops` and `revoke` write when they end a
  trouble (the closing event); one form of agreement, the settlement of a named wrong, and one for the cession of a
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

## 2. The tilt, by scale

### RETELLING · the reader session · M
- **Notice.** Nothing in play. It is the run by which every tilt, and the deck, can be shown to do nothing.
- **Does.** `harness/arms.py`, which MEASURE left able to run a world with one row removed, gains two arms: a
  **placebo** (the named row stays at its size and its answering acts are swapped for unrelated acts) and a
  **shuffle** (the row's prompt is stamped on a person of the same rank it does not concern). `harness/storybar.py`
  gains four counts over the record: acts that answer another person's act (by what prompted them); stories that
  close; choices decided by an aim, by a trouble, and by a fresh deed; and whether two worlds end alike. And one
  reading that no count gives: a fresh session is handed one named person's season as that person heard it and
  writes who wanted what, what was done to them, what they did about it and why, and how it stood at the end; five
  questions, marked against the record by a second reader.
- **The rule, fixed before any run.** A tilt or card *passes* when, over three worlds, each of the first three
  counts is higher with it than with the placebo by more than the spread between worlds without it, and the retold
  season is right on more of the five questions. It *fails* when the placebo does as well; when one act answers
  more than half of all prompts; when more than one named person in ten is prompted in an ordinary season; when
  office-holders obey their superiors' orders noticeably less; or when the three worlds end alike. Where the spread
  without it is larger than the difference, the reading is *undecided* and the row ships at its control value.
- **Run.** First on the route already switched on (the "within your strife" stamp and its weight): off, on,
  shuffled. If it does nothing, as its own commit suggests, the stamp and its two settings are deleted. Then on
  every card of this part as it lands.
- **Owns.** `harness/arms.py` (the two arms); `harness/storybar.py` (the four counts); one test file;
  `data/fixtures.py`: `stamp_flow_within`, `flow_salience_gain` (kept or deleted on the first run).
- **Waits for.** MEASURE; WORDS (acts record what prompted them).
- **Wrong if.** The placebo arm changes the number of prompts; the same seed gives two readings; or the retelling
  is marked by the session that wrote it.
- **Rests on.** `ED-WR-0115` ("legible narratives"); `ED-IN-0352`, ruling 6 (Jordan's thesis that "without
  probabilistic bias, we will likely struggle to have enough events cohere" is kept as intent and *tested*); the
  test of plans v11 and v12 that was never run; the narrative session's adjudication of 27 December.
- **Rows.** None. **Moves:** no, unless the first run deletes the stamp.

### SIZE · track: talk, after TELLING · S
*The event scale: who hears, and how large it reads. Nothing on choice.*
- **Notice.** A capital's fall is told across the realm; a failed lesson is told to nobody who was not there. In
  your digest and in the chronicle the larger thing comes first.
- **Run.** World 0, one season: for twenty events of different sizes, who holds each thirty days after, and where
  each stands in three people's digests. Today reach is set by a list of kinds, and the chronicle picks by rarity.
  Then RETELLING's arms, with the sizes shuffled among events as the placebo.
- **Owns.** One function, `queries/world_q.py::event_size`: the rank of the place or office an event touches, the
  rank of the people in it, and whether it left a lasting change. Its three readers: how far riders carry
  (`loop/post.py`), the order of the digest (card PAGE's page), the chronicle's choice of what to tell (card
  CHRONICLE).
- **Waits for.** NEWS, TELLING.
- **Wrong if.** Any choice score reads the size; more than one named person in ten hears of an event that concerns
  neither them nor their place; or a shuffled size retells as well.
- **Rests on.** WORDS' notice ("a capital's fall reads larger than a failed lesson"); `ED-IN-0352`, ruling 1
  ("legible plot points"). **Rows.** None. **Moves:** yes (who hears).

### SIDES · track: tilt · M
*The strife scale: the matters of a trouble I am a side of or live within.*
- **Notice.** Someone who is a side of a standing trouble, or lives where it stands, and has heard of it, turns to
  its matters more often than a stranger does: the lord of an occupied town to the army in it, the claimant to the
  rival, the townspeople to the hunger. They are as likely to settle as to press.
- **Run.** RETELLING's three arms, three worlds, eight seasons. Today a trouble decides almost no choice: the stamp
  that exists lands on nearly everyone (about 4,100 of 4,170 stamps, row `WLD-041`, which STRAWS narrows) and moves
  almost nothing.
- **Owns.** One row of `rosters.yaml: occasion_answers`, a trouble one is a side of, answered by the side's acts
  on that kind's card in `deck/strife.yaml`; its stamp in `queries/world_q.py::questions_for`, read from TROUBLES'
  table for the person's own house, office and town, and only for a trouble their own memory holds.
- **Two versions.** *Built:* the tilt reaches only people who have heard of the trouble, so its reach is NEWS's.
  *Written, not built:* it also reaches people who live within a trouble and have not heard of it. Jordan allowed
  that in his own words on 8 November ("even characters who may be unaware of something are still likely to have
  their actions and outcomes modulated accordingly"), and the same ruling records that a weight of this kind
  needs an amendment to the rule that nobody decides from what they do not hold, which only Jordan directs. The
  milder form of it, which only reorders a person's questions, is the route already on that moved almost nothing.
- **Waits for.** STRIFE DECK, RETELLING.
- **Wrong if.** RETELLING's rule fails it; risings or refusals rise against the placebo (J-6); or the tilt and the
  called card both pay the same holder for the same act.
- **Rests on.** `ED-IN-0352`, rulings 2 and 4; J-3 (houses, offices and seats receive inputs from strife); R22;
  R25; part 12, B6 (the third rung).
- **Rows.** None. **Moves:** yes.
- **For Jordan.** *Should a trouble also tilt the choices of people who live within it but have not heard of it?*
  Yes means whole towns lean toward a trouble's matters before the news arrives, and you direct the amendment; no,
  as built, means a trouble moves only those the news has reached, so slow news makes slow politics.

### ANSWERS · track: tilt, after SIDES · M
*The story scale: answering what was done to me or mine. The strongest hold.*
- **Notice.** When something is done to you, your kin, your sworn people, your lord or your town, and you come to
  hear of it, you are likely to do something about it soon, and what you do says what it answers: "Arnlod went to
  law against the Confessor because the Confessor wounded his sister." A kindness is answered as well as a wrong.
  An answer can end the matter: forgiving, settling on paper, a judgment, a decided duel.
- **Run.** RETELLING's three arms, three worlds, four seasons: acts that answer another person's act (today 0 to
  36 in 100 for four leading people, `CHO-007`), stories that close, and the retold season. Supply is read first:
  the share of acts that record what prompted them, which WORDS builds.
- **Owns.** Two rows of `rosters.yaml: occasion_answers`: a fresh wrong, and a fresh kindness, done to me or mine,
  each answered only by acts that name the deed (for a wrong: go to law, challenge, petition the doer's superior,
  say it aloud, forgive, offer a settlement; for a kindness: give, speak for, offer an agreement); the list of
  relations that count as "mine", in data; their stamp in `queries/world_q.py::questions_for`, read from the
  person's own memory of the deed and only for two seasons after they hear.
- **How it does not pay twice.** What a person feels toward another already weighs on most choices (in the verb
  session's runs feeling decided 1,953 of 4,246 acts, and character and goals 14). This card pays only for an act
  that *cites the fresh deed*, and only while it is fresh; the standing feeling is left as it is. AFTERMATH's rows
  (a death, a defeat, a lost town) and STRAWS' row for a person spoken of are folded into these two and not kept
  beside them.
- **Waits for.** SIDES (same function and rows); AFTERMATH, STRAWS, OWN DEED and CLOSINGS landed.
- **Wrong if.** RETELLING's rule fails it; stories lengthen and none close; every wrong is answered by the same
  act; or hostile acts rise with no rise in settlements.
- **Rests on.** R25; part 12, B6 (the fifth rung, "something just done to me or in front of me", and its warning
  that it waits on acts recording what prompted them); the plan's first measure ("one thing another person did
  because of what was done to them").
- **Rows.** None of its own: it is the test of AFTERMATH's `CHO-008`. **Moves:** yes.

### GRADES · track: tilt, after ANSWERS · S
*The order of the three, and the arc scale.*
- **Notice.** A person's own want counts for more than a trouble they are merely in, and less than a wrong just
  done to them. Nobody drops their life's aim for a province's hunger; nearly everybody sets it aside for a season
  when their sister is wounded.
- **Run.** Three worlds, four seasons: of choices where two of the three reasons were both present, how often the
  nearer one decided. And WANTS' own reading, taken again under RETELLING's arms: today about one choice in 80 is
  for a person's own want. Control: each worth at its present value, which gives back the run before this card.
- **Owns.** One field on each row of `rosters.yaml: occasion_answers` that SIDES and ANSWERS own, saying its
  scale; the rule in `data/rosters.py::_load_occasion_answers` that refuses a story row worth less than a strife
  row; `data/fixtures.py`: the weight of an aim (`aim_gain`), set between them from the reading. Rows that are
  about what an office asks carry no scale and are not ordered (section 4).
- **The arc scale is WANTS.** An arc is what a person does over years toward their own want. It is tilted by the
  one existing weight for an aim, which WANTS makes count for a person's own want, and nothing is stored: the arc
  is read afterwards from the record (`harness/arc.py`). A settlement's arc, in Jordan's words "medium to long-term
  character or settlement narrative trajectory", is the run of troubles that stood there; a settlement chooses
  nothing, so its arc is told (CHRONICLE) and tilts nothing.
- **Waits for.** ANSWERS; WANTS landed.
- **Wrong if.** The order is kept in the data and not in play; post-holders answer their superior's orders
  noticeably less; or the row for an old grievance (`aggrieved`, set at 2.0 on 12 December under J-6) cannot be
  brought into the order without risings beating the placebo, in which case it stays where it is and Jordan is
  told.
- **Rests on.** R25 (Jordan: "yes, smaller spans hold harder"); part 12, B6; `ED-IN-0225`; `ED-WR-0024` and
  `ED-WR-0025` (the paired test of 12 December, run again here).
- **Rows.** None. **Moves:** yes.
- **For Jordan to correct.** The three worths.

---

## 3. How it is shown

### CHRONICLE · track: seat, after PAGE and ENDING · M
- **Notice.** A trouble has a name people use: "the hunger at Auerheim", "the Grauwald quarrel", "Baralta's war".
  A called card has its name. The chronicle of a season is told by its troubles and its stories, largest first:
  what opened each, who did what in it and because of what, and how it ended or that it still stands. On your page
  there is one more short list, the troubles you are in, each with what was last done in it and by whom, as far as
  you have heard. At the ending the realm's part is told the same way: each great trouble, how it began, how it
  ended. In play you are shown only what your character has heard; the whole is shown at the end.
- **Run.** Three worlds, four seasons: RETELLING's retold season, from the chronicle as it stands and as this card
  leaves it. Today the chronicle prints the single deepest chain; there is no name for a trouble beyond the era's
  condition; a story is named by the kind of event that opened it; and the column for stories in the reader of
  spans is empty. Control: the unchanged chronicle, same worlds, same reader.
- **Owns.** `telling.yaml`: names for troubles by kind, place and sides, and for the called cards (no name is a
  person's; the name is put in at the telling); `harness/chronicle.py` (told by trouble and story, sized by SIZE,
  each line saying what it answers); `harness/play_surface.py::reveal` and one list on the page; `decision/
  sheet.py::stories`. The era's and the regime's names are not touched (section 4).
- **Waits for.** PAGE, ENDING (same files); TROUBLES, SIZE, WORDS.
- **Wrong if.** A stranger retells no better; a name gives away what the character has not heard; the same name
  serves two troubles in one world; or anything in play reads a name.
- **Rests on.** `ED-WR-0115`; `ED-IN-0352`, ruling 1; Jordan, 24 December ("a way to key log something for post
  hoc evaluation and fitting to produce narrative legibility"); R30 (the ending told from where the person stands);
  ruling A-49 (the whole is shown only at the end).
- **Rows.** None. **Moves:** no world's results; the stored pages do.

**What the other cards of the plan already show, unchanged.** WORDS: what was said, as a sentence, and what
prompted an act. PAGE: what waits on you and what calls for you. ENDING: the four parts. LONG PLAY's reader of
spans gains the story column and, with this amendment, reports each season how many wars, plots and troubles began.

---

## 4. HELD: era and regime

**Nothing in this part reads, weights or names an era or a regime.** Jordan corrected on 27 December how both words
are to be read, and that wording has not reached this plan. Until it does:

- what exists stays as it is: the reader that cuts eras by war and peace, the three era names, the court's reading
  of the realm's standing conditions, the reader of regimes;
- the order of reasons in GRADES has three rungs, not five; the two it leaves out are "the times" and "what my
  office or the law asks", and rows about an office's duty carry no scale;
- saturation of the whole realm (most kinds of trouble standing at once) calls no card;
- CHRONICLE leaves the era's and the regime's names alone.

When the wording comes, this section becomes cards, and those four points are where they join.

---

## 5. Every older card: taken, adapted or refused

**Taken** means its situation and its text are used. **Adapted** means the situation is a kind in 1.1 and its card
in 1.3 does the work, without the old card's dates, scores or written outcomes. **Refused** gives the reason. The
earlier disposal for the *drawn* deck (`evidence/2026-12-27-v19-basis/content/02_cards.md`, section 7) cut most of
these because a drawn card may not do what people do; a *called* card may give the occasion, so many come back
here as adapted. Old card texts are in history (`cadf9c756^`) and under `.designs/`.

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
| SIEGE-06 | adapted | soldiers quartered on a town past a season are *Under another's banner* where they are another's, and a refused due where they are the lord's own |
| SIEGE-10 | adapted | a besieged town tied to a disputed seat is two kinds standing in one place: DENSITY's saturation card |
| QUAKE-01, 03, 04, 07, 08 | refused | nothing in the setting's ruin fits an earthquake; torn ground does this work |
| QUAKE-02, QUAKE-06 | refused | drought already sets the poor year |
| QUAKE-05 | adapted | a hardship one town can turn onto its neighbour is a quarrel between the two holders: an act (ORDERS), then *The charter broken* or an order refused |
| QUAKE-09 | taken | already the torn-ground card "the same crack in two places" (SITES, TORN GROUND); the warning ignored is rule 6 of 1.4 |
| WATER-01, WATER-07 | adapted | *The empty granary* and *The lean year*: a fixed due in a bad year is the remission the card asks for |
| WATER-02, 05, 06 | taken | "the river takes the low fields" (SITES); the reclamation offer of WATER-06 is refused as an offer nobody makes |
| WATER-03 | refused | the same loss as the storm on the quay |
| WATER-04, WATER-08 | refused | ore has no use (Jordan's ruling on wood and iron, `ED-SE-0105`) |
| WATER-09 | adapted | a province office over shared water is a gathering the holder may call; nothing is founded by the card |
| WATER-10 | refused | a decline over centuries |
| FAM-01, 03, 05, 09 | adapted | *The empty granary*, *The hungry province*; price ceilings and currency are refused (no price, no coin) |
| FAM-02, FAM-08 | adapted | *Bread at the gate*: hunger in a seat town asks relief from elsewhere; the dole as a standing right is refused |
| FAM-04, FAM-07 | taken | the old quarrel *grain in the short year* (QUARRELS); in play, hunger with an army abroad is two kinds at once |
| FAM-06 | refused | a trade in grain with a price does not exist |
| PLAGUE-01, 05, 08 | adapted | *The fever town*: shutting the gates is now an order the holder can give (ORDERS); the bribe at the fair is refused |
| PLAGUE-02, 04, 09 | taken | "a fever travels with a guest" (SITES); the assassination sequel of PLAGUE-09 is refused |
| PLAGUE-03, 06, 07 | refused | a card must not empty the realm |
| CLIM-01, 02, 07, 08 | refused | no fleets; the storm and the late ship cover the coast |
| CLIM-03, 05, 06, 09 | refused | a slow decline nobody caused, which the long-play readings forbid |
| CLIM-04 | adapted | hunger across a province for two seasons is *The hungry province* |
| COIN-01, 02, 03, 06, 07, 08, 09, 10 | refused | there is no coin or credit in play; carried in section 6 behind TRADE |
| COIN-04 | adapted | *The long muster*; the old quarrel *the unpaid garrison* at the start |
| COIN-05 | adapted | a realm that cannot meet its needs calling the estates is *The realm goes short* and Parliament's caller; the concealed deficit is refused |
| TRADE-01 to TRADE-10 | refused | need merchants with standing, or a secret route; the late ship is as far as the cast goes; carried in section 6 |
| THR-01 to THR-12 | refused | each writes the next event in advance. What they wanted, one trouble leading to another, is now done by state: a second kind standing in the same place calls the saturation card |

### 5.2 The grounded deck (`proposals/grounded_event_card_deck_v1.md`; nine cards have text)

| rows | verdict | where it goes, or why not |
|---|---|---|
| OPP-01, OPP-07, OPP-08 | refused | an offer with nobody making it |
| OPP-02, OPP-06 | refused | someone must decide to hold games or found a body; a person's own aim (WANTS) |
| OPP-03, OPP-04 | taken | lives on in the old quarrel *the Church's boundary* (QUARRELS) |
| OPP-05 | refused | a code and no text |
| COURT-01, 02, 03, 05, 07, 08 | refused | court intrigue is acts and memories (OFFICIALS, DEPUTIES, MOTION) |
| COURT-04 | refused | a code and no text |
| COURT-06 | adapted | a claim kept alive by a marriage becomes a disputed seat when pressed: *Two claimants*. The council's rule of consent is not changed by a card |
| CLIM-01 to CLIM-09 (this deck's) | refused | duplicates of the catalogue's weather |
| GEO-06 | adapted | arrears are *The long muster* and *the unpaid garrison* |
| GEO-09 | adapted | denouncing an agreement before a Church court is an act on a grant broken |
| GEO-01, 02, 03, 05, 07, 08 | refused | foreign armies, or a code and no text |
| GEO-04 | adapted | an enclave held by another is *Under another's banner* |
| ECON-03 | adapted | a reform the estates can refuse is Parliament's vote on *The realm goes short*; the card flips no rule of consent |
| ECON-01, 02, 04, 05, 06, 07, 08 | refused | need coin and credit |
| XSCALE-01 to XSCALE-08 | refused | two or three systems moved by script |
| GOVFRIC-02 | adapted | a guild that asks for seats is a plea; unanswered, *Petitioners at the gate* |
| GOVFRIC-06, GOVFRIC-07 | refused | forgery and extortion run in play (FORGERY, INQUIRY) |
| GOVFRIC-01, 03, 04, 05, 08, 09 | refused | a code and no text |

### 5.3 The Goldenfurt town deck (28) and its engine rewrite

| rows | verdict | where it goes, or why not |
|---|---|---|
| G101, G501 | adapted | PLEA's "send our people home"; unanswered, *Petitioners at the gate*; kept past term, *The long muster* |
| G102 | taken | the old quarrel *the toll at the ford* |
| G103, G402 | adapted | *The empty granary* |
| G201, G202, G203, G205 | refused | an order somebody must give (ORDERS); the tithe and lodging do not exist |
| G204, G603 | refused | the acts of a priest over years; where the Church's standing crosses a band, *The Church asks for ground* |
| G301 | refused | changes nothing anybody could lose |
| G302, G303, G504 | refused | a person's own offer |
| G401 | adapted | a riot is never a card; the standing rising is *The town in arms*, which gives the lord concession and force alike |
| G403, G404, G604 | refused | acts; no market |
| G502, G503 | refused | letters and rumours are acts (STRAWS' "spoken of", folded into ANSWERS) |
| G505 | taken | as a memory planted at the start, where FIRST QUARRELS' form allows it |
| G601, G602, G605, G606 | adapted | the progress counters are refused; what remains is a person's aim (WANTS), and for G605 a public rite forbidden or allowed, which waits on the creed reader (section 6) |
| G701 | refused | waits on torn ground reaching that far |
| G702 | taken | "a crop comes up wrong" (SITES) |
| the rewrite's five openings (market dispute, levy grievance, the church draws near, the old rite, the law takes sides) | adapted | each is a kind in 1.1: a due refused, a due refused, the Church's reach, creed, cases unheard |
| the rewrite's seasonal docket for `convene` | refused | a gathering is called by a trouble, never by the season |

### 5.4 Tensions, the conflict design, the ignition analysis, the pair validation

| rows | verdict | where it goes, or why not |
|---|---|---|
| the six tensions (royal crisis, Feldmark famine, cardinal independence, guild fracture, Einhir incident, ministry crisis) | taken | live today; one is drawn when the world is built |
| disputed succession, heresy at Himmelenger, guild schism, Einhir ban, Feldmark famine (earlier names) | taken | the same strains under older names |
| border incident at Ehrenfeld | taken | the old quarrel *whose walls*, without its calendar |
| the Altonian ultimatum | taken | the envoy card "the Prince's schooling", without its deadline |
| Löwenritter exercises; martial honour pressure | adapted | a muster is an act; soldiers long idle and far from home are *The long muster*. The trigger "no battle for four seasons" is refused: it would favour war |
| the graduated Löwenritter autonomy (loyal, restless, autonomous, split) | adapted | each step is orders refused by a body of soldiers: *The writ defied*, then *The dues withheld*. The four stored stages are refused |
| the bishop appointment | adapted | *The Church asks for ground*, *The new house* |
| the five friction settlements | taken | live as the aims of those houses |
| the Niflhel provocation | refused | that house is dissolved |
| the first king's death | refused | canon leaves it open |
| the name day, harvest accounting and winter council | refused | dates on a calendar; only the season's opening council is fixed |
| black markets, intelligence brokers, thread sites | refused | TRADE, INQUIRY and threadwork (held) |
| the pair quarrels C1 to C6 and the fifteen further pairs | adapted | each pair is a quarrel between two houses; the kinds of 1.1 are the forms it can take, and SIDES gives each side its reason. No row names a pair |

### 5.5 The miraculous event, the world-event rows, the board-game decks, the arc register

| rows | verdict | where it goes, or why not |
|---|---|---|
| the miraculous event and its three cards (miracle or method, sovereign grace, southern knowledge) | refused | ground mends only when mended, and threadwork is held (`ED-IN-0515`) |
| `we.crop_failure`, `we.plague`, `we.route_severed`, `we.altonian_pressure` | taken | drought; the fever on the road; the hard winter and the river up; the two envoy cards |
| the clock cards T-01 to T-05, C-01 to C-05, I-01 to I-05, and the tables at every twenty points | adapted, for the Church's alone | a count crossing a band is exactly a threshold. C-01 to C-03 become *The Church asks for ground*, *The new house* and *The Church's province*, which give the occasion and seize nothing. The thread and Altonian clocks are refused: threadwork is held, and Altonia sends envoys |
| C-04 (holy state), C-05 (momentum broken) | refused | an outcome written in advance |
| S-01, C-17, S-09, BE-1, S-10 | taken | drought, hunger, sickness, the river cards |
| BE-2 (bumper harvest), S-20 (thread quiet) | refused | the year's draw already; nothing happens |
| S-14, BE-10, C-19 | taken | the three torn-ground cards |
| S-12, C-16, S-02, BE-5, the trade mission | taken | the envoy cards |
| S-07, S-04, BE-9, the proxy arms deal | refused | the late ship covers it; the rest needs trade |
| S-11 (parliamentary crisis), C-18 (judicial confrontation) | adapted | *The realm goes short* and *The assize*: called by a trouble standing, not drawn |
| C-14 (conscription crisis), S-05 (desertion) | adapted | *The long muster*; a levy refused is *The writ defied* |
| C-20 (restoration rally), BE-7 (Einhir festival), the Einhir heartland rising | adapted | a public rite waits on the creed reader (section 6); the rising, where it stands, is *The town in arms* |
| the guild strike | adapted | *The dues withheld* |
| S-18 (border skirmish) | taken | *whose walls* |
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
| the eleven offences; the eight orders | taken | COURT, SENTENCE and ORDERS own them; unheard or refused, they are kinds in 1.1 |
| the occasions (dearth, a waiting case, the bench, an accusation, summoned, charged, instructed, sickness) | taken | each is a row a wave-2 or wave-3 card owns; dearth and sickness now also have cards |
| Parliament called by writ when something needs consent, and one fixed sitting after harvest | adapted | called by a trouble (*The realm goes short*, *Two claimants* for the realm's seat); the one fixed sitting stays |
| the written festivals, quarter days, the weekly market and the fair | refused | dates on a calendar; a market waits on TRADE; carried in section 6 |
| the bodies with no assembly (the jarls' assembly, the inner council, the guild masters, the college of prelates, the privy and regency councils) | adapted | a called card needs a body to call; where none exists the occasion goes to the single holder. Carried in section 6 |
| the study's five openings and its categories A to I | taken | 1.1 |
| the study's opening and joining events | taken | as the events TROUBLES' readers read |
| the study's endings (the trouble persists; a penalty on the place; a concession; authority wins; a leader executed; a grant revoked; a settlement) | taken as readings | LONG PLAY reports how each trouble ended, in these words; none is a target |
| the study's deck (seeds drawn at the world's start, one per category) | refused | one old quarrel a world (`ED-WR-0077`); the rest comes from play |
| the world-cards proposal of 12 November (families tension, set piece, strife, case; a docket for `convene`) | adapted | its strife family is this deck; its docket by season is refused |
| the settlement pressure score from 0 to 10 that chose which band of card to draw | refused | one stored number standing for every trouble; the table of 1.1 keeps them apart, and 1.2 reads them together without adding them |

---

## 6. Content gaps: the place kept for the list

Jordan's second instruction of 27 December was to go through the narrative runs for every moment where content had
to be built by hand because it did not exist. That list is being compiled apart from this plan. When it arrives,
each gap is placed in one of three ways and written here: onto an existing card's rows; as a new card in this part;
or carried by LAST WORD with its reason.

Gaps this part has itself found, each stopping something in section 1:

| gap | what it stops | where it goes |
|---|---|---|
| the reader for a quarrel over creed says "against" for nearly every pair | *The disputation*; public rites; the ending's "religious conflicts resolved enough" | to be placed with the list |
| nothing records caste | any quarrel over caste; the ending's "caste politics resolved enough" | to be placed with the list |
| nobody has an age | a child on a seat; regency | to be placed with the list |
| soldiers' pay | the unpaid half of *The long muster* | LAST WORD already carries it, behind TRADE |
| coin, credit and merchants with standing | the fiscal cards refused in 5.1 and 5.2 | behind TRADE |
| bodies that can be called together (assemblies and councils with no sitting) | a called card reaching a body and not one holder | to be placed with the list |
| the southernmost places | torn-ground cards beyond the first three | to be placed with the list |

*(The coordinator's list is added below this line.)*
