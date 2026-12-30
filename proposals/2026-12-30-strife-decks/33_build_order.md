# The build order, and the tests that could show it does nothing

## Status: RATIFIED by Jordan, 30 December 2026 ("approve all otherwise keep going", to the coordinating session, which had asked whether they approved this design and its change to the code rule). NOT BUILT. Step 4 of the brief. It edits no plan: the lines the plan would take are in the pull request. Lane WR.

Card names in capitals are cards of the adopted plan, `workplans/valoria_workplan_v19.md`. Decks and states are those of `30_deck_states.md` and
`31_framework.md`. "The feeling design" is `proposals/2026-12-30-character-feeling/03_design.md` (`ED-IN-0606`).

---

## 1. What is new: one card

### DECKS · track: strife, after STRIFE DECK's first landing · M

- **Notice.** A trouble is told as one of nine kinds of strife: what it is over, which seat must answer, what that seat stands to lose and by
  when, what would help, and who gains. For hunger and for pleas left unanswered, a place shows what is likely there before anything opens. A
  province lord or an officer who leaves a strife alone past its deadline has their duke asked about them.
- **Owns, first landing.** Nine rows naming the decks, each with the seat's right, the acts that help and their step, its signs, its warning
  card and its road. The two gauges that work. The hand-over of `31_framework.md`, section 2, with a person's own reading of troubles and the
  reading of which way a hungry town is cut off. The superior's question. The strife's entry on the page.
- **Owns, after, each only if it passes its test.** Two answer rows: those near; the lord of a town that has risen or turned. The mark on a
  seat's existing matter. Last, and only if the events test asks for it, the narrowed stamp of fields for a pressed holder.
- **Not built.** A gauge for the seven other decks: each shows a sign in words or its warning card and nothing more. A hand-over or an act for
  those who gain: they are named on the card.
- **Waits for.** PRIVATE CARDS; TROUBLES; STRIFE DECK's first kinds; WORDS. For anything that prices: the feeling design's changes A and E.
- **Wrong if.** Section 4 or 5 kills it. Or: a likelihood is shown for a deck whose count does not support one; a card prints a threat no road
  carries (a post at stake for a duke, the King or the Confessor); urgency is shown where no deadline runs; somebody who has not heard
  is handed anything; the superior's question is counted from anything but the superior's own news; a lord is asked about for a remedy their
  seat does not hold; an office is offered something it could not do yesterday; an act that ends a strife is closed; a season takes a tenth longer.
- **Moves:** yes: the superior's question; later the near row, the mark and the closing. The deck, the readings and *over* move nothing, and
  must leave every world's fingerprint as it was.

---

## 2. What changes in cards the plan has

| card | the change |
|---|---|
| **TROUBLES** | Each kind's row gains its deck, its line, its card and its clock. Its three separate readings (a place's troubles, the share of a place's parts, the kinds in one place) become one count over a place and a stretch of seasons. One new reading: what a trouble is over. New rows: a levy repeated (C1); a town hungry beside another's full store (A6); a province short at harvest (A5); a seat whose orders are more refused than obeyed (D5); a claim refused for lateness, or an ousted holder who lives (B3); two fields lost (E5); a war gone quiet (E6); soldiers fed short (H1); a court's sentences (I3); a town turned against its lord (D13), read over its townspeople only. Its twelve-season count prints every line, **and whether it was passed in the same season in every world**, in which case the line is struck |
| **STRIFE DECK** | A card gains its clauses (`31_framework.md`, section 5) and a mark where it is a warning card. *Under another's banner* is played when soldiers arrive, and *The vacant chair* when the chair empties. The callers marked *changed* in `32_cards_and_earlier_documents.md` replace the plan's. Two new cards, *The banned* and *The town turns*. Four province cards lose the answer "call the province" (`41_card_grounds.md`). A side's offer goes to the holder and the sides only; "their home and kin" passes to DECKS |
| **the hardship events** in `loop/matter.py` | The code that writes hunger's beginning and end reads a short list of slow states instead of hunger alone; *a town turned* is one of them |
| **DENSITY** | Its two rules become lines of the *many* shape. **Its own bar, "more than three cards open in the realm in an ordinary season", cannot hold with nine decks**: in eight worlds 132 occupations and 102 hungers began (gauge count, item 8), about four new cards a season from those two kinds alone. The bar is set from TROUBLES' count; eight open in the realm is a guess. If it is passed, the province cards' lines come down first, so that more towns fold into one |
| **ANSWERS** | Its three orders are the feeling design's to price. This design adds no weight of its own |
| **DISPUTATION** | One kind still. It opens on the first event upon a town's division; its deck is I where a law forbids what the town holds |
| **OFFICE CARDS** | *The holder is failing* is also told when the holder's health passes its middle mark and no grown heir is named |
| **STRAWS** | One more straw: hearing that others under the same lord have asked, refused or risen |
| **RETELLING** | The legibility test of section 4 uses its blind reader and marker. The events test of section 5 uses its arms |
| **REACH** | One more column: the deck of every card played |
| **part 8, sections 1.1 and 1.2** | The lines above replace those written there. The Church's marks stay as what permits its head to claim land, and stop calling cards |
| **Layer 1**, `holonic_ARCHITECTURE.md`, section 22.4, clause 4 | reworded: the one permitted sum is over the townspeople of one town, and may write one event when it passes its line and one when it falls back |

**When a larger card stands**, the towns it counts play no new card of that kind, as DENSITY has it; those near them are drawn in by the larger card.
**The game's own "dearth" is not touched**: it bars an ending of the game. *The realm goes short* counts hungry towns for itself.

**Nobody feeds a town by hand** (`ED-SE-0097`, `ED-SE-0098`): sending grain is no remedy of this design, and the mend to failing shipments is
placed elsewhere and is no prerequisite here. A hunger's urgency presses its cause (`ED-SE-0109`).

---

## 3. Order

| | lands | waits for | why here |
|---|---|---|---|
| 1 | PRIVATE CARDS | nothing | the ties are named there |
| 2 | TROUBLES, with decks, lines, clocks, *over* and the count. **Its count comes before any line is fixed** | PLEA | |
| 3 | GATHERINGS, then STRIFE DECK's first kinds, each card with its clauses: hunger (A1, A3, A4, A6), the failing holder, the empty and the disputed seat (B1 to B3, B5, B6), pleas and cases (D1 to D5), a town entered and a province held (E1, E3), quiet wars and lost fields (E5, E6), the repeated levy (C1, C2), the oath given back and blood between houses (D7, D8), the town turned (D13) | TROUBLES | |
| 4 | **DECKS, telling only**: the nine rows, the card's full sentence, the two gauges, the entry on the page | 3, WORDS | it moves nothing, so it can be judged by the legibility test alone |
| 5 | **the legibility test** (section 4) | 4 | the main test; it needs no new run of the game |
| 6 | the feeling design's changes A and C | theirs | a tie must have a worth before anything that leans on one is judged |
| 7 | **the danger of trying** (the feeling design's change E, "by trying"), with the word on each act's outcome that says what it takes | 6 | **with or before urgency, never after**. Today a person can be told their chance of failing for a rising only, so that is where it first speaks |
| 8 | **urgency and the hand-over** (the feeling design's change E), the superior's question, and RISING's merge for deck G | 7 | this completes the first landing. Urgency is not applied to a march until a commander can be told his chances |
| 9 | DECKS' near row and the mark on a seat's matter; then **the events test** (section 5) | 6, 8 | each must pass its own arm or it is not merged |
| 10 | the closing of marches for a pressed holder | 9 | only if the test shows relief is still drowned |
| 11 | the rest as each source lands: the child in the chair; the taken town (TAKEN TOWN); refusals by soldiers and of laws (ORDERS, LAWS); the broken charter, soldiers fed short (STRAWS); the fever and the fever road | each its source | |
| 12 | C5, C6, H2 | MONEY | |
| held | the disputation and the forbidden rite (DIVIDED TOWNS, LAWS); the ruin (TORN GROUND); *What the garrison did* (nothing plans it) | | |

This keeps part 13's order for sessions that share `occasion_answers`. DECKS comes after STRIFE DECK and before ANSWERS.
**Not planned twice:** claiming, regency, estates, telling who may fill a post, a house left taking back its posts (JOINING); the
motion (MOTION, merged), which stays as built.

### 3.1 The same order, cut into cards one session can each take

Checked against `main` at 88fb60aef on 30 December. Merged there and needed here: PRIVATE CARDS, RISING, MOTION, WORDS. Not built: TROUBLES, GATHERINGS, STRAWS, STRIFE DECK. "Characters 1" is
pull request 1050 (ties and harm have a worth); "characters E" is the later build of the feeling design's change E.

| | card | what it builds | size | needs | can it go now? |
|---|---|---|---|---|---|
| S1 | **Troubles, read and counted** | on the one trouble table: each kind's deck, line, card and deadline; the new kinds that can be read; what a trouble is over; a person's own reading of troubles, from their own news. Then the count: three worlds, twelve seasons, on the nineteen-town map. **No line is fixed before it.** Moves no world | M | nothing | **yes** |
| S2 | **What cuts a town off** | one reading: siege, occupier, a field fought there, or enemy land between. Moves no world | S | nothing; same file as S1, so one of the two lands first | **yes** |
| S3 | **The first strife cards** | GATHERINGS' card family and STRIFE DECK's first kinds as one landing: a card played as news when its state passes its line, with its clauses. The town entered and the empty chair play at once. How many may stand open is set from S1's count | L | S1, S2 | after S1. The plan has GATHERINGS wait for STRAWS; the coordinator should say whether that still holds |
| S4 | **A town turns** | the one permitted sum over a town's own people; its two events; its card. The line is counted again here, since characters 1 changes what counts as a wrong | S | S1, S3, characters 1 | no |
| S5 | **Decks, telling only** | nine rows; the deck's name on a card and its axis; the two gauges; the strife's entry on the page. Moves no world | M | S3; the axes as declared by their own session | no |
| S6 | **The main test** (section 4) | fresh readers; no new run of the game | M | S5 | no; it decides whether the nine names stay |
| S7 | **What is handed over, and the superior's question** | the hand-over of `31_framework.md`, section 2; the word on each act's outcome that says what it takes; the recall question widened; urgency from the deadlines | L | S3, characters 1, **characters E with its danger of trying, landing first or together** | no |
| S8 | **Those near, and offices** | the row for those near; the row for the lord of a town risen or turned; the mark on a seat's matter | M | S3, characters 1 | no |
| S9 | **The events test** (section 5) | the arms, and what each result cuts | M | S7, S8 | no |
| S10 | **One march for each war**, for a pressed holder | only if S9 shows relief still drowned | S | S9 | no |
| S11 | **The later kinds** | each as its source lands: child in the chair, taken town, refusals by soldiers and of laws, broken charter, soldiers fed short, fever and fever road, the disputation; pay, tithe and unpaid soldiers with MONEY | S each | S3 and its source | no |

**Two can start today, S1 and S2.** S1 is the one everything else waits on. S7 is the only card that waits for characters E.

---

## 4. The main test: can a reader follow it? (ruling 8)

Jordan: "Easier to follow = more legible narrative." So the decks are judged first by whether they make a season easier to follow. **Whether
events come out the same with and without decks is no reason to cut them**, and no line here cuts them for it.

**What is done.** The same recorded seasons are told five ways. Nothing is run again: only the telling differs.

| arm | the telling |
|---|---|
| **cards alone** | the plan's cards, as they are |
| **the full sentence, no deck name** | each trouble told with what it is over, the seat, the stake, the deadline, what helps and who gains; no deck is named |
| **the full sentence with its deck** | the same, and the deck's name |
| **the full sentence with a deck at random** | the same, with a deck's name dealt by chance from among the kinds the sentence does not contradict (a sentence about grain is never dealt "succession") |
| **with the gauges** (an added arm) | the full sentence with its deck, and each place's readings as the person had them |

**The comparison that decides whether the nine decks help** is the third arm against the second. The clauses and the deck names are separate
claims, and only this pair separates them.

**Who reads.** Fresh readers who do not know which arm they hold. Each is given one named person's season as that person heard it. Three worlds,
three people a world, each arm (RETELLING's numbers).

**What they are asked**, for each trouble in it: what is this trouble about; who is in it; what set it off; what followed from what; what might
come next.

**How it is marked.** By a second reader, also blind, against the record's own causes (each event carries what caused it). "What set it off" is
marked only for troubles whose telling does not print the cause; where the sentence says "over the siege", reading it back proves nothing.
"What might come next" is marked against what did come within two seasons.

**What each result would mean**, stated beforehand. "Better" is one question in five more over the nine people, and worse in no world.

| if | it means | then |
|---|---|---|
| the sentence with its deck is better than the sentence alone, and better than a deck at random | the deck names help a reader | the decks are told to the player as designed |
| the sentence with its deck is no better than the sentence alone | the clauses carry the understanding and the nine names add nothing to it | the deck's name leaves the telling. The decks stay only as what groups the signs and the rows. It comes back to Jordan as that |
| a deck at random does as well as the right deck | the name is decoration | the same |
| readers given deck names are sure of a cause the record does not hold more often than readers of the sentence alone | the names mislead | the same, and sooner |
| the sentence alone is no better than cards alone | the clauses do not help either | undecided; not merged (RETELLING's rule) |
| the gauge arm does no better on "what might come next" | the gauges do not help a reader foresee | a gauge is shown only to the lords it warns |
| in a new set of worlds "likely" is followed no oftener than "quiet" | that gauge does not hold | that deck loses the word "likely" and shows signs only |

---

## 5. The events test: only for what claims to move people

Four things claim to move people: urgency with its road, the lean on those near, the mark for offices, and the closing. Each has its own arm.
Three worlds, eight seasons, RETELLING's replays (five with other draws for *off* and *on*, three for each other arm).

| arm | what differs | what it isolates |
|---|---|---|
| off | cards and decks told; nothing handed over | |
| on | the design | |
| stranger | the near row offered to somebody of like rank with no tie | the tie |
| no mark | offices' matters left unmarked | the lean on offices |
| no urgency | the hand-over without urgency or stake; no superior's question | urgency and its road |
| with the closing | the lean closing of marches, added to *on* | the closing, which is otherwise not built |

**Baselines today**, from eight recorded worlds (gauge count, items 8 and 9). Hunger's may partly measure a fault: in 17 of 54 hungers a lord
over the town had grain to spare, and by `ED-SE-0098` the town should then have eaten; another session is looking into it.

| counted | today |
|---|---|
| a hunger's first act by a seat over the town that names it | 102 hungers: the same season 77, one later 10, later 7, never 8 |
| a march or an offer of terms naming the hungry town | a march in 42 of 102, terms in 36 |
| a town entered by soldiers: first act naming it | 132: the same season 81, one later 27, later 3, never 21 |
| seat-holders' acts that name an open hungry or occupied town | 6.2 in 100 of all their acts; 8.5 in 100 of acts done through a seat |
| posts lost | 65 in eight worlds, 51 by dismissal, all by three ducal seats, none citing a trouble. A hunger or occupation stood in the dismissed seat's ground in 14 of 51 (27 in 100), against 18 in 100 of all such seats: not shown to be a difference |

**Counted in each arm:** how soon the seat that must answer does something that ends or eases the strife. How often the superior's question is asked, of whom, and how often a post is lost by it. The share of holders' acts that goes to strife. How many people are near, and how many offices are
marked, by season. Risings and refusals within two seasons of a card. How far superiors' orders are still obeyed.

| if | then |
|---|---|
| seats answer no sooner under *on* than under *no urgency*, beyond the spread of the *off* replays, in two of three worlds | **urgency does nothing.** It and the superior's question go, and it comes back to Jordan as that, since ruling 10 asks for it |
| the superior's question is never asked, or never costs a post | **neglect costs nobody anything**: the threat is a bluff, and urgency goes with it |
| holders do little else: more than a quarter of acts done through a seat name an open strife (a guess; today 8.5 in 100), or more pleas and cases of their own pass two seasons unanswered than under *no urgency* | urgency is too loud: its figure is lowered, or the nearest-seat rule tightened |
| risings follow a card oftener under *on* than under *off*, in two of three worlds | the danger of rising is not biting; urgency waits (J-6) |
| once ties have a worth, those near do no more upon the strife than *stranger* | the near row goes |
| *on* does no more strife business through offices than *no mark* | **the mark does nothing.** It goes, and it comes back to Jordan as that, since ruling 4 names offices |
| the seat that must answer acts no sooner with the closing than without it | the closing is not built |
| more than one named person in ten is near in the median season | the near row is narrowed before it is merged |
| those near do nothing but ask, and asking ends no strife sooner | the near row is one act and earns nothing: cut it |
| obedience to superiors falls by more than five in a hundred | the row or question that did it waits |
| *The town turns* is played twelve times or more in one world, or rests on one kind of deed four times in five | its line is raised, or the card becomes that deed's |
| a line is never passed, or is passed in the same season in every world | that line is not used, nor its card |

A piece that ends undecided is not merged.

---

## 6. For Jordan

The decisions that are yours to correct, and the one question, are on `01_PROPOSAL.md`. The numbers nobody has yet counted are marked *guess*
where they stand: in `30_deck_states.md` for lines, and in `31_framework.md` for urgency's figure, the steps by amount, the half weight for a
town turning, and the superior's count of three seasons, which is a rule this design adds.
