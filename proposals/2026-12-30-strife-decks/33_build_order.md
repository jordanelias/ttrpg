# The build order, and the run that could show it does nothing

## Status: PROPOSED. Step 4 of the brief. It edits no plan: the lines the plan would take are in the pull request. Lane WR.

Card names in capitals are cards of the adopted plan, `workplans/valoria_workplan_v19.md`. Decks and states are those of `30_deck_states.md` and `31_framework.md`.

---

## 1. What is new: one card

### DECKS · track: strife, after STRIFE DECK's first landing · S

- **Notice.** An open trouble is told as one of nine kinds of strife, with where it stands: "Succession · the throne · since winter · contest". Somebody bound to a person in it,
  or living where it is, is told so once they have heard ("Your sworn lord's town is hungry"). They may ask on that person's behalf, offer terms, or do the one thing that kind of strife adds.
- **Owns.** Nine rows naming the decks, and the rights of office that are parts in each. The check that every kind names one of them. The tie *home*. One answer row for those near, with no worth of its own. One for offices, weighed as a trouble in place of the matter's ordinary worth. The rule that a card on an
  open deck's list is told before others of the same tie. The rule that a new and different trouble over an open strife waits one season less. The strife's line on the page and in the reading.
- **Waits for.** PRIVATE CARDS (merged); TROUBLES; STRIFE DECK's first kinds; WORDS.
- **Wrong if.** Section 4 kills it. Or: more than one named person in ten is near a strife in the median season (**the trial's stand-in reached two or three times that**; *sworn* has been narrowed since, and this must be counted again first, offices included); an office is offered something it could not do yesterday, or somebody who has left it still is; a crowd, or somebody who has not heard, is offered it; it is offered for a card of the whole realm;
  one card belongs to two decks at once; a season takes a tenth longer.
- **Moves:** yes, by the near row and the season's haste. The deck, the stage and *over* are readings, and must leave every world's fingerprint as it was.

---

## 2. What changes in cards the plan has

| card | the change |
|---|---|
| **TROUBLES** | Each kind's row gains its deck, its line and its card. Its three separate readings (a place's troubles, the share of a place's parts, the kinds in one place) become one count over a place and a stretch of seasons. One new reading: what a trouble is over. New rows: a levy repeated (C1); a town hungry beside another's full store (A6); a province short at harvest (A5); a seat whose orders are more refused than obeyed (D5); a claim refused for lateness, or an ousted holder who lives (B3), since the present reader of a disputed throne can never find two claims; two fields lost (E5); a war gone quiet (E6); soldiers fed short (H1); a court's sentences (I3); a town turned against its lord (D13), read over its crowds only. Its twelve-season count prints every line, **and whether it was passed in the same season in every world**, in which case the line is struck |
| **STRIFE DECK** | Cards gain a stage. The callers marked *changed* in `32_cards_and_earlier_documents.md` replace the plan's. *The lean year* speaks of a province. *The uneven levy* and *Whose granary is full* are played by states of their own. Two new cards, *The banned* and *The town turns*. A side's offer goes to the holder and the sides only; "their home and kin" passes to DECKS |
| **the hardship events** in `loop/matter.py` | The code that writes hunger's beginning and end reads a short list of slow states instead of hunger alone; *a town turned* is one of them |
| **DENSITY** | Its two rules become lines of the *many* shape. **Its own bar, "more than three cards open in the realm in an ordinary season", cannot hold with nine decks.** Proposed in its place: at most eight open in the realm, and one played in a province in a season (a guess, to be set from TROUBLES' count). In our runs up to nine towns were hungry at once, and in world 1 occupations that had stood a season rose to 14, in ten places. If the bar is passed, the province cards' lines come down first, so that more towns fold into one |
| **DISPUTATION** | One kind still. It opens on the first event upon a town's division; its deck is I where a law forbids what the town holds |
| **OFFICE CARDS** | *The holder is failing* is also told when the holder's health passes its middle mark and no grown heir is named |
| **STRAWS** | One more straw: hearing that others under the same lord have asked, refused or risen |
| **RETELLING** | Four more arms (section 4) |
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
| 3 | GATHERINGS, then STRIFE DECK's first kinds: hunger (A1 to A4, A6), the failing holder, the empty and the disputed seat (B1 to B3, B5, B6), pleas and cases (D1 to D5), occupation (E1, E3), quiet wars and lost fields (E5, E6), the repeated levy (C1, C2), the oath given back and blood between houses (D7, D8), the town turned (D13) | TROUBLES; RETELLING's arms |
| 4 | **DECKS** | 1, 2, 3, WORDS |
| 5 | the rest as each source lands: the child in the chair (SUCCESSION's regency, built); the taken town (TAKEN TOWN); risings (RISING); refusals by soldiers and of laws (ORDERS, LAWS); the broken charter, soldiers fed short (STRAWS); the fever, and the fever road, at once | each its source |
| 6 | C5, C6, H2 | MONEY |
| held | the disputation and the forbidden rite (DIVIDED TOWNS, LAWS); the ruin (TORN GROUND); *What the garrison did* (nothing plans it) | |

This keeps part 13's order for sessions that share `occasion_answers`. DECKS comes after STRIFE DECK and before ANSWERS.
**Not planned twice:** claiming, regency, estates, telling who may fill a post, a house left taking back its posts (`claude/v19-joining`).
**With the session on how people feel and choose:** we name the tie, and it says what the tie is worth. DECKS can be built without that. Its near row should not be judged, or merged, before it (section 4.1).

---

## 4. The run that could show it does nothing

### 4.1 What has already been tried

One season, three worlds, in copies, with a stand-in for the near row: `31_framework.md`, section 6. It showed that putting a strife before people moves them (1 act to 16, telling left out), and that being
*bound* to it does not yet make them likelier to answer than a stranger (16 against 20). So the arm that matters most below is *stranger*, and it is only a fair test once a tie has a worth.
It says nothing about whether the *decks* matter, nor about offices. No trial has touched those.
**Nothing more should be tried on stand-ins.** The short first pass below waits until TROUBLES has landed and ties have a worth.

### 4.2 The full run

Three worlds, eight seasons, RETELLING's replays: five with other draws for *off* and *on*, three for each control.
That is 84 worlds of eight seasons. In our runs eight seasons took 25 to 33 minutes with three worlds at a time on one machine: about 14 hours of one machine. If that is too much, four seasons
and one replay of each arm first, under two hours, will show whether the rest is worth running.

| arm | what differs | what it isolates |
|---|---|---|
| off | the cards alone, no decks | |
| on | the decks as designed | |
| stand-in | the near row, answered by acts that have nothing to do with it | merely being prompted |
| stranger | the same offer, to somebody of like rank with no tie to it | the tie |
| **decks at random** | each kind of trouble dealt by chance to one of the nine decks, but never to one with the same added act | **whether the deck does anything** |
| **parts exchanged** | each deck given another deck's cards and act for those near | whether a deck's own parts matter |
| offices as before | those near are asked as designed; no office's business is put first | the lean on offices |
| no haste | the season's haste of an open strife removed | the haste |

**Counted:** how many people are near, by season. What they did upon the strife, and which acts. **The same for offices, by right used**: of the business of that kind a seat did in the season, how much was about the strife. Strifes that ended within two seasons of a card. Risings and refusals within two seasons of a card. How far superiors' orders are still obeyed.
And a blind reading: somebody given one person's season as that person heard it, not told which arm it is, says what the quarrels were, who wanted what, and how each stood at the end (RETELLING's own test). Sorting strifes into the nine kinds would prove nothing, since acts about grain or a throne name their own subject.

| if | then |
|---|---|
| once ties have a worth, *on* does no more upon strifes than *stranger*, beyond the spread of the *off* replays, in two of three worlds | the near row goes; decks remain as a way of telling only |
| *on* does no more than *stand-in* | the row was only a prompt; it stays only if more strifes end |
| *on* does no more strife business through offices than *offices as before*, beyond the spread of the *off* replays, in two of three worlds | **the lean on offices does nothing.** The row goes, and it comes back to Jordan as that, since the ruling names offices |
| offices turn to the strife and leave a worse one of their own unanswered: more pleas and cases pass two seasons than under *offices as before* | the row is narrowed to one seat for each strife |
| *The town turns* is played twelve times or more in one world, or rests on one kind of deed four times in five | its line is raised, or the card becomes that deed's |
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

**No question is waiting on this page.** Two earlier ones are answered by your own rulings: offices do lean (`31_framework.md`, section 5.2a), and what people hold against a lord can play a card, once most of a town holds it (the same file, section 10).

**Decided here, yours to correct.**

1. A burden **repeated** plays a card before anybody refuses it, and so does a court's third sentence on one town. `ED-WR-0122` allowed neither; we read your ruling of 30 December on thresholds as allowing both. A single new burden still plays nothing.
2. The Church's two cards are played by what the Church does. Its influence rose almost alike in all three worlds whatever anyone did, so its marks came round like dates. From 60 its head may still claim land and take it, as you ruled.
3. Two new cards. *The town turns*. And *The banned*, which waits: deck I has nothing it can play today.
4. A new trouble that grows out of an open strife plays its card one season sooner.
5. Offices: a seat's own business about an open strife is weighed as a trouble in place of its ordinary weight; one seat for each right; no marching, seizing or raising troops.
6. At most eight cards open in the realm at once (a guess), where the plan had three.
7. The numbers nobody has yet counted. The main ones: a town levied twice in a year; one town in six hungry; three of a kind within a year; two seasons without fighting. All are marked *guess* in `30_deck_states.md`, and TROUBLES counts them before any is fixed.
