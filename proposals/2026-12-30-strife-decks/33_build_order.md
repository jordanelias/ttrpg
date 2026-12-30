# The build order, and the run that could show it does nothing

## Status: PROPOSED. Step 4 of the brief. It edits no plan: the lines the plan would take are in the pull request. Lane WR.

Card names in capitals are cards of the adopted plan, `workplans/valoria_workplan_v19.md`. Decks and states are those of `30_deck_states.md` and `31_framework.md`.

---

## 1. What is new: one card

### DECKS · track: strife, after STRIFE DECK's first landing · S

- **Notice.** An open trouble is told as one of nine kinds of strife, with where it stands: "Succession · the throne · since winter · contest". Somebody bound to a person in it,
  or living where it is, is told so once they have heard ("Your sworn lord's town is hungry"). They may ask on that person's behalf, offer terms, or do the one thing that kind of strife adds.
- **Owns.** Nine rows naming the decks. The check that every kind names one of them. The tie *home*. One answer row for those near, with no worth of its own. The rule that a card on an
  open deck's list is told before others of the same tie. The rule that a new and different trouble over an open strife waits one season less. The strife's line on the page and in the reading.
- **Waits for.** PRIVATE CARDS (merged); TROUBLES; STRIFE DECK's first kinds; WORDS.
- **Wrong if.** Section 4 kills it. Or: more than one named person in ten is near a strife in the median season (**the trial's stand-in reached two or three times that**; *sworn* has been narrowed since, and this must be counted again first); a crowd, or somebody who has not heard, is offered it; it is offered for a card of the whole realm;
  one card belongs to two decks at once; a season takes a tenth longer.
- **Moves:** yes, by the near row and the season's haste. The deck, the stage and *over* are readings, and must leave every world's fingerprint as it was.

---

## 2. What changes in cards the plan has

| card | the change |
|---|---|
| **TROUBLES** | Each kind's row gains its deck, its line and its card. Its three separate readings (a place's troubles, the share of a place's parts, the kinds in one place) become one count over a place and a stretch of seasons. One new reading: what a trouble is over. New rows: a levy repeated (C1); a town hungry beside another's full store (A6); a province short at harvest (A5); a seat whose orders are more refused than obeyed (D5); a claim refused for lateness, or an ousted holder who lives (B3), since the present reader of a disputed throne can never find two claims; two fields lost (E5); a war gone quiet (E6); soldiers fed short (H1); a court's sentences (I3). Its twelve-season count prints every line, **and whether it was passed in the same season in every world**, in which case the line is struck |
| **STRIFE DECK** | Cards gain a stage. The callers marked *changed* in `32_cards_and_earlier_documents.md` replace the plan's. *The lean year* speaks of a province. *The uneven levy* and *Whose granary is full* are played by states of their own. One new card, *The banned*. A side's offer goes to the holder and the sides only; "their home and kin" passes to DECKS |
| **the hardship events** in `loop/matter.py` | The code that writes hunger's beginning and end reads a short list of slow states instead of hunger alone |
| **DENSITY** | Its two rules become lines of the *many* shape. **Its own bar, "more than three cards open in the realm in an ordinary season", cannot hold with nine decks.** Proposed in its place: at most eight open in the realm, and one played in a province in a season (a guess, to be set from TROUBLES' count). In our runs up to nine towns were hungry at once, and in world 1 occupations that had stood a season rose to 14, in ten places. If the bar is passed, the province cards' lines come down first, so that more towns fold into one |
| **DISPUTATION** | One kind still. It opens on the first event upon a town's division; its deck is I where a law forbids what the town holds |
| **OFFICE CARDS** | *The holder is failing* is also told when the holder's health passes its middle mark and no grown heir is named |
| **STRAWS** | One more straw: hearing that others under the same lord have asked, refused or risen |
| **RETELLING** | Three more arms (section 4) |
| **REACH** | One more column: the deck of every card played |
| **part 8, sections 1.1 and 1.2** | The lines above replace those written there. The Church's marks stay as what permits its head to claim land, and stop calling cards |

**When a larger card stands**, the towns it counts play no new card of that kind, as DENSITY has it; those near them are drawn in by the larger card.

**The game's own "dearth" is not touched.** An early form of this design moved its line from half the towns to a sixth. That would have changed when the game can end, since dearth
is one of the great troubles that bar an ending. *The realm goes short* counts hungry towns for itself instead.

---

## 3. Order

| | lands | waits for |
|---|---|---|
| 1 | PRIVATE CARDS (the branch): one card at a time, nearest tie first | nothing |
| 2 | TROUBLES, with decks, lines, *over* and the count. **Its count comes before any line is fixed** | PLEA |
| 3 | GATHERINGS, then STRIFE DECK's first kinds: hunger (A1 to A4, A6), the failing holder, the empty and the disputed seat (B1 to B3, B5, B6), pleas and cases (D1 to D5), occupation (E1, E3), quiet wars and lost fields (E5, E6), the repeated levy (C1, C2), the oath given back and blood between houses (D7, D8) | TROUBLES; RETELLING's arms |
| 4 | **DECKS** | 1, 2, 3, WORDS |
| 5 | the rest as each source lands: the child in the chair (SUCCESSION's regency, built); the taken town (TAKEN TOWN); risings (RISING); refusals by soldiers and of laws (ORDERS, LAWS); the broken charter, soldiers fed short (STRAWS); the fever at once | each its source |
| 6 | C5, C6, H2 | MONEY |
| held | the disputation and the forbidden rite (DIVIDED TOWNS, LAWS); the fever road and the ruin (SITES, TORN GROUND); *What the garrison did* (nothing plans it) | |

This keeps part 13's order for sessions that share `occasion_answers`. DECKS comes after STRIFE DECK and before ANSWERS.
**Not planned twice:** claiming, regency, estates, telling who may fill a post, a house left taking back its posts (`claude/v19-joining`).
**With the session on how people feel and choose:** we name the tie, and it says what the tie is worth. DECKS can be built without that. Its near row should not be judged, or merged, before it (section 4.1).

---

## 4. The run that could show it does nothing

### 4.1 What has already been tried

One season, three worlds, in copies, with a stand-in for the near row: `31_framework.md`, section 6. It showed that putting a strife before people moves them (1 act to 16, telling left out), and that being
*bound* to it does not yet make them likelier to answer than a stranger (16 against 20). So the arm that matters most below is *stranger*, and it is only a fair test once a tie has a worth.
It says nothing about whether the *decks* matter. No trial has touched that.

### 4.2 The full run

Three worlds, eight seasons, RETELLING's replays: five with other draws for *off* and *on*, three for each control.
That is 75 worlds of eight seasons. In our runs eight seasons took 25 to 33 minutes with three worlds at a time on one machine: about 13 hours of one machine. If that is too much, four seasons
and one replay of each control first, about an hour and a half, will show whether the rest is worth running.

| arm | what differs | what it isolates |
|---|---|---|
| off | the cards alone, no decks | |
| on | the decks as designed | |
| stand-in | the near row, answered by acts that have nothing to do with it | merely being prompted |
| stranger | the same offer, to somebody of like rank with no tie to it | the tie |
| **decks at random** | each kind of trouble dealt by chance to one of the nine decks, but never to one with the same added act | **whether the deck does anything** |
| **parts exchanged** | each deck given another deck's cards and act for those near | whether a deck's own parts matter |
| no haste | the season's haste of an open strife removed | the haste |

**Counted:** how many people are near, by season. What they did upon the strife, and which acts. Strifes that ended within two seasons of a card. Risings and refusals within two seasons of a card. How far superiors' orders are still obeyed.
And a blind reading: somebody given one person's season as that person heard it, not told which arm it is, says what the quarrels were, who wanted what, and how each stood at the end (RETELLING's own test). Sorting strifes into the nine kinds would prove nothing, since acts about grain or a throne name their own subject.

| if | then |
|---|---|
| once ties have a worth, *on* does no more upon strifes than *stranger*, beyond the spread of the *off* replays, in two of three worlds | the near row goes; decks remain as a way of telling only |
| *on* does no more than *stand-in* | the row was only a prompt; it stays only if more strifes end |
| *decks at random* does as well as *on*, by acts and by strifes that end | **the decks do nothing to events.** Their lists and added acts go, and it comes back to Jordan as that |
| the blind reader tells a season back no better under *on* than under *off* | **the decks do nothing for understanding.** This too comes back to Jordan by itself. If both fail, the nine decks should be dropped, and only the states and their lines kept |
| one act is more than four in five of all answers | the row is that act under another name: cut it to that, or cut it |
| more than one in ten people are near in the median season | *home* goes first; then *sworn* is narrowed to oaths to the seat in question |
| *no haste* ends as many strifes and tells as well | the haste goes |
| risings follow a card oftener than its stand-in, in two of three worlds | the card goes, or the row (J-6) |
| obedience to superiors falls by more than five in a hundred | the row waits until the tie is priced |
| a line is never passed, or passed in the same season in every world | that line is not used, nor its card, until what it reads varies |

A piece that ends undecided is not merged (RETELLING's rule).

---

## 5. For Jordan

**One question.** In `31_framework.md`, section 10, we recommend that what people privately hold against a lord never calls a card: only what they have done in public. This narrows your
ruling of 7 December that a sum of people's own states may set strife off (J-4). A lord whom everyone quietly hates would then face nothing until somebody acts. Is that right?

**Decided here, yours to correct.**

1. A burden **repeated** plays a card before anybody refuses it, and so does a court's third sentence on one town. `ED-WR-0122` allowed neither; we read your ruling of 30 December on thresholds as allowing both. A single new burden still plays nothing.
2. The Church's two cards are played by what the Church does. Its influence rose almost alike in all three worlds whatever anyone did, so its marks came round like dates. From 60 its head may still claim land and take it, as you ruled.
3. One new card, *The banned*, which waits: deck I has nothing it can play today.
4. A new trouble that grows out of an open strife plays its card one season sooner.
5. Offices get no lean beyond the plan's: they are asked as the ones looked to, and by the office cards.
6. At most eight cards open in the realm at once (a guess), where the plan had three.
7. The numbers nobody has yet counted. The main ones: a town levied twice in a year; one town in six hungry; three of a kind within a year; two seasons without fighting. All are marked *guess* in `30_deck_states.md`, and TROUBLES counts them before any is fixed.
