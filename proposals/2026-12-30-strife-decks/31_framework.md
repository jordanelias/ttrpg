# The framework: how the game understands a deck of strife

## Status: PROPOSED. Deliverable B of `00_BRIEF.md`. Design only; nothing is built by it. Lane WR.

The states each deck reads are in `30_deck_states.md`. The 44 cards and the earlier strife documents are in `32_cards_and_earlier_documents.md`.
The order of building, and the run that could show this does nothing, are in `33_build_order.md`.

---

## 1. On one screen

A **state** of the world passes its **line**. That plays a **card**. The card is news, carried at the pace of news. Those who have
heard, and whom it concerns, are offered something to do about it. The card belongs to a **deck**, one of nine kinds of strife. What the
deck adds is this: it knows which states are its own, which cards follow in kind, who has a part in such a quarrel, and what each could do.

| step | what happens | what the deck contributes |
|---|---|---|
| 1. A state passes its line | hunger has stood two seasons; a second person claims the chair | which states count |
| 2. A card is played | one event, on the record, at a place | which card, and what it is *over* |
| 3. The world hears | riders, letters, talk; nobody is moved before they have heard | |
| 4. Those concerned are asked | the lord looked to, and each side: the card's own question | |
| 5. Those near are drawn in | kin, friends, the sworn, those who live there: one part each | which parts, and which acts |
| 6. What they do makes new states | a plea unanswered, a town risen, an oath given back | while the strife is open, a new trouble over it waits one season less |
| 7. It ends | the matter is settled, answered, or gone, and people hear so | which endings are its own |

Nothing in it chooses for anyone, writes an outcome, changes the odds of anything, or adds strifes into one figure.

**Words.** A *trouble* is one open matter: a kind, a place, its sides (the plan's word, kept). A *strife* is a trouble together with all that has
grown out of it. A *deck* is a kind of strife. *Looked to* means asked by the card because of one's office or because one is a side. *Near* means bound to somebody
in it, or living where it is.

---

## 2. Where each thing lives

One place for each. The middle column is the only home; nothing is copied.

| thing | its one home | what is there |
|---|---|---|
| a state and its line | the kind's row of the plan's one trouble table (`world_q.troubles`, card TROUBLES) | what opens it, what closes it, **its deck, its line, its card** (three new fields) |
| a card | `deck/strife.yaml` (card STRIFE DECK) | place-size, sentence, question, reason sentences, **its stage** (one new field) |
| a deck | `rosters.yaml`, nine new rows | its name; the private and office cards that are parts in it; the act it adds for those near; the rights of office that are parts in it; what it has been known to turn into |
| who may answer, and by what acts | `rosters.yaml: occasion_answers` | the plan's rows for holder and side; **two new rows**: those near, and offices |
| an open strife; its position; what a trouble is over; who is near | nowhere: worked out when asked | |
| how much any of it weighs with a person | not here: the session on how people feel and choose | |

So the framework adds five small things to the plan: four fields, nine short rows, two answer rows, one tie (*home*), and one reading (*over*).
It takes one thing away: the plan's separate rules for density and for three troubles at once become one shape of line.

---

## 3. A state's line: three shapes

| shape | says | example |
|---|---|---|
| **happened** | one clear event | a second person claims the chair; a town's stores fail |
| **stood** | a trouble has been open so many seasons, or so many since anything last happened in it | a chair empty a season; no fighting for two seasons |
| **many** | the same thing so many times, over a place and its parts, within a stretch of seasons; or three different kinds in one place | levied twice in a year; more than half a province's towns |

**A slow state keeps its history as two events.** Where something moves by degrees, the game writes one event as it passes its line and one as it
falls back past a lower one. It already does this for hunger. "Since when", "how long" and "how often in three years" are then read from the record.
No trend, tally or number is stored. The same few lines of code that do it for hunger take a short list instead (`loop/matter.py::_hardship_crossings`).

**Deeds count on the day; slow states at the season's turn.** A figure belonging to a faction may be such a slow state. By Jordan's ruling of 30 December it changes
at a season's end, and another session defines it (proposed, on `claude/character-feeling`). Three of its readings are held in reserve in `30_deck_states.md`; no line rests on one yet.

**No line may be a date.** One that is passed at the same place or seat, in the same season, in every world is struck out (`30_deck_states.md`, section 1, shows such lines).

---

## 4. An open strife

**What a trouble is over.** A bread riot is *over* the hunger. A refusal is over the levy. A second claim is over the empty chair. This is read from what
the act that opened it says prompted it, or from the chain of causes the record already keeps. It is not stored.

**A strife** is a trouble that is over nothing, with every open trouble that is over it. **Its deck is that first trouble's deck.** So a shared card belongs, each time it is played, to
the quarrel it came out of: *The town in arms* is a hunger card in a bread riot, a card of dues where the town rose over a levy, and a card of rank
where it stands alone. The sentence says so. Where the record does not say what a trouble was over, the card falls to its own home deck.

**Its position** is one of four stages, printed for the player and read by nothing in play:

| stage | meaning | whose cards |
|---|---|---|
| **signs** | it is coming, and nobody is yet a side | the deck's own |
| **opening** | it stands, and somebody is looked to | the deck's own |
| **contest** | somebody has asked, refused, claimed, risen or fought | mostly shared by all decks |
| **settling** | terms, a hearing, prisoners | mostly shared by all decks |

*Ended* is every trouble in it closed. If the first trouble closes while another stands, the one left is a strife of its own, in its own deck: after
the harvest, a bread riot unforgiven becomes a quarrel of governance, and nobody had to write that step.

**A new trouble over an open strife is played one season sooner.** It waits one season less before its card comes (never less than the event itself). This is only for a *different* trouble. The same hunger or the same empty chair
never plays a second card for having lasted, which would be the automatic graver card the plan refuses.
A plea that has lain a year is ordinary; a plea about the empty chair that has lain a season is part of the story. This is the framework's
bias towards strife cohering. It changes when something is *put before* people. It does not make the state come about, and it gives no card its successor.
It is ours and not the study's.

---

## 5. Who is offered what

### 5.1 Those looked to

As the plan has it. The holder of the office that must answer, and each side, are asked the card's own question. Where a side is a house, the people asked are its leader and those of
its officers whose seat the matter touches. A house decides nothing by itself.

### 5.2 Those near: "pulls those within its vicinity towards itself"

A **named person** who has heard of a card that still stands, and who is not looked to by it, is near when one of these ties binds them, nearest first:

> kin · friend · sworn · home

The first three are the ties the private cards already use (branch `claude/v19-private-cards`). *Home*, the card's place is where they live, is new, and last. The people looked to are bound
to the matter by *charge* (it is under a seat of theirs) or *self* (they are a side). These six names are agreed with the session on how people feel and choose. The tie is to one of the people
looked to **at the card's own place**, or to the place.

A person has **one part, in one strife, at a time**: the nearest. It is chosen in this order.

1. **One of the 28 private and office cards already written, if one fits.** Many are parts in a strife, and each deck lists its own. In a succession: *Your blessing on a claim*, *It went to someone else*,
   *The last order*. In a quarrel over faith: *Whose court is it*, *What was said in front of you*. While the strife is open such a card is told before others of the same tie, and says
   what it is part of ("…while the chair is disputed").
2. **Otherwise the plain part**: ask on their behalf, offer terms between them, **and one act that is the deck's own**.

These added acts are only **three** in all: *send*, *speak at a hearing*, *argue*. What truly differs from deck to deck is the list of cards.

| deck | its private and office cards | the act it adds for those near |
|---|---|---|
| A hunger | *One store, two hungers*; *You have the holder's ear* | send what you have |
| B succession | *The holder is failing*; *The heir comes of age*; *Your blessing on a claim*; *It went to someone else*; *The last order*; *The term runs out* | speak at the hearing of the claims |
| C dues | *Ordered against your own* (the collector); *The word you gave* | send what you have |
| D governance | *One of yours is charged*; *A charge against somebody great*; *The two you cannot both please*; *The paper only you hold*; *Done in your name* | speak at the hearing |
| E strangers | *The gate left open*; *Kin in their hands*; *Two offers on the table*; *Mercy from an enemy* | send what you have |
| F faith | *Whose court is it*; *What you saw, and what you were taught*; *What was said in front of you*; *Two tellings of one deed* | argue it in the open |
| G rank | none of its own | speak at the hearing |
| H soldiers | *Ordered against your own*; *The last order* | send what you have |
| I persecution | *What you know about one of yours*; *One of yours is charged*; *A charge against somebody great* | speak at the hearing |
| any | *Two oaths*; *You are asked to join them* | |

No act that presses a quarrel is among the plain parts, so they cannot lean towards revolt (J-6). Refusing, joining, plotting and leaving stay exactly as open as they were.
**Sworn** means sworn to the very seat the card looks to, and not to any seat its holder has.
**A card of a whole province, or of the realm, draws in those near the towns it counts**, and not everyone under it: in a dearth, those whose home is a hungry town and those sworn to its lord; in a war, those whose home is where it is being
fought. Belonging to a house at war is not enough: a quarter to a third of named people do. While such a card stands, the towns it counts play no new card of that kind (the plan's rule); cards already played stand.
**Crowds get nothing new**: hunger, a wrong, being uprooted and a refused plea already prompt them.

### 5.2a Offices: a seat's own business about the strife comes first

Jordan's words are "characters and offices", so an office leans too. The smallest lean that is one:

**While a strife is open, whatever a seat could already take up that is about that strife comes before its other business.** A treasurer with a full store in reach of a hungry town has that store put before them ahead of other levies.
A judge has the disputed claim ahead of other cases. A duke has the empty post in the failing province ahead of the other empty posts.

| deck | the rights of office that are parts in it |
|---|---|
| A hunger | levy grain, from the fullest store in reach and never from the hungry town; send an officer or stores |
| B succession | fill the seat; call the hearing; judge the claims |
| C dues | hear the plea; judge the case; offer terms |
| D governance | hear the plea; judge; dismiss the officer complained of; offer terms |
| E strangers | offer terms; send an officer; send soldiers home |
| F faith | call the hearing; judge; offer terms |
| G rank | hear the plea; judge; pardon |
| H soldiers | send them home; send an officer or stores |
| I persecution | judge again; pardon |

- **It adds no power and takes nothing away.** The seat must have the right, the matter must be within its reach, and it must be one the seat could take up today: a plea before it, an empty post it may fill, a store it may levy, somebody it holds. **A seat with no such matter gets nothing**, and so does a holder who has not heard.
- **One seat for each right.** The nearest one that has it: the province's before the duchy's, the duchy's before the realm's. Those looked to have the card's own question instead. Marching, seizing and raising troops are on no list.
- **It goes with the seat**, and is lost with it. The tie is *charge*.
- **How it is first.** People do not take their business in order; each thing is weighed. So first means weightier: the matter is weighed as *a trouble*, on the scale the plan's ANSWERS card already has (6, where ordinary business has 4.5), **in place of** its ordinary weight and never on top of it.
  Pardons, dismissals, offers of terms and discharges have no such weight today, so for them the lean is largest. Hearings and judgments already stand at 6, so for judges **it changes only what is told first**. The number is the plan's and holds until the other session prices *charge*.
- **No chance, obstacle or draw is touched.**

**How it is counted.** An office's part counts as a part: one for each person, in one strife, and inside the same limit of one named person in ten. If the limit is passed, *home* goes first, then *sworn*, and offices last, since Jordan named them.
In the second run of the three worlds, looking only at hungers and occupations, 4 to 20 of 46 named people held a seat with a right on the list, over the place, and nearly all had heard of the place. **Taking only the nearest seat for each right leaves 2 to 8, most often 4 or 5.** That is an upper bound: it does not ask whether there was a matter
to take up, and leaves in those looked to. It also leaves out seven decks. So offices alone could fill the limit, and the count must be taken again before this is merged.
The thirteen office cards stay as they are, parts in their decks.

### 5.3 What "a lean" is, and what it is not

It is what is offered, to whom, and by what tie. Once a person has heard, the town, the person or the hearing is *in front of them*, and acts can be formed upon it that
could not be formed before. Nothing is taken away. No draw, obstacle or chance is touched (`ED-IN-0352`, ruling 3).
**But for offices, we set no weight.** By agreement with the session on how people feel and choose (30 December), a card names the tie, and that side says how much a tie is worth. Until it does, the common worth stands.

**A limit in the code.** Telling, giving, forgiving and releasing cannot today be formed on what a card puts before someone; the private-cards branch mends that.
Asking, sending, offering terms and calling a hearing can, and they are all the near row uses.

---

## 6. Will it move anyone? What a trial showed

On 30 December one season was played out from the fourth season of three worlds, in copies, with a stand-in for the near row. It put the hungry or occupied town before the people bound to it, at
the common worth, answered by asking, sending, offering terms and telling. (A stand-in only: everybody near was asked in every stretch of the season, heard or not, and no card was played.)

| 32 people near a strife, one season | acts on that town, of those the row lists | by how many people |
|---|---|---|
| nothing put before them | 1 | 1 |
| the strife put before those near | 54 (37 of them only telling) | 19 |
| the same, put before people of no tie | 104 (84 of them only telling) | 22 |
| those near, with telling left out | 16 | 11 |
| people of no tie, with telling left out | 20 | 15 |

**Three things follow.**

1. **Putting a strife before people moves some of them.** From one act to sixteen, telling left out. By world that is 3, 2 and 11, one play of each and no replays, so it is a sign and not a measure.
   Seven of the sixteen were attempts to send something, all in one world, and no more was delivered for them.
2. **The tie does nothing yet.** People with no tie answered as readily, or more. Those near by oath are mostly officers, each with well over a hundred other prompts, and in the present code a
   prompt weighs the same for everyone. So today the tie decides *who is asked and what they are told of it*. Whether it moves them more waits on the other session's worth for it. **If it still does nothing then, the near row should be cut.**
3. **Telling is left out of the plain part.** It was more than two thirds of the answers and added no other act. Jordan has ruled that letters and gossip serve the story and are not the story (`ED-WR-0118`).

**It reached too many.** The plan allows a row to prompt one named person in ten. This stand-in reached 8 of 45, 13 of 46 and 11 of 46: 18 to 28 in 100. All but 3 were near by oath or kin. It did not ask who had heard, which makes it too wide, and it left out
friends and most decks, which makes it too narrow. *Sworn* has been narrowed since, in section 5.2; the new number has not been taken.

Riots were too few to read: in one world, one with nothing put before anybody, two and one in its two arms for those near, none in the arms for strangers; none in the other two worlds. No town was fed the sooner. Offering terms was never once chosen.

**Why the earlier mark did nothing, and what differs.** The "within your strife" mark of 17 December changed the season by almost nothing. Its three faults can be read in the code:

| the earlier mark | here |
|---|---|
| named no act that answers it, so no act gained by it | names three |
| only reordered questions of equal standing | puts a place and a person before someone, so that an act on them can be formed |
| fell on nearly everybody (about 4,100 of 4,170) | falls on those with a named tie, who have heard |

---

## 7. Several strifes at once

They are never added up. They meet in four ways.

1. **They share a card** (section 4).
2. **One grows out of another.** A duke's broken oath cites the disputed chair. The page says "succession; has turned to a broken oath".
3. **Three different troubles in one place** play one card that names them all and looks to the lord above as well (the plan's *failing town*).
4. **One person in several.** Those looked to answer each. A person near several has one part, by the nearest tie.

---

## 8. How the player sees it

One line for each strife the player's character has heard of. Every clause is a named state and its number, so the player is always told why.

> **Hunger · Halvarshelm · since spring · contest.** Two seasons without grain, and nothing sent. The Duchess's own barns are full.
> The Duchess is looked to. You are sworn to her: you might ask, send, or speak to her.

There is no total, no meter and no "strife level".

---

## 9. Succession, worked through

**The people** (from the data): King Almud Almqvist, 52; Queen Lenneth; Princess Elske, 26; Prince Torben, 13. Sworn to the throne: Duchess Inge Baralta of Hafenmark, Duke Magnus Vaynard of
Varfell, Grand Master Lisbeth Ehrenwall of the Order. *An illustration of the framework. What becomes of the King is canon's to leave open.*

| season | what people do, or what befalls them | state | card | who is told, and offered what | stage |
|---|---|---|---|---|---|
| 1 | The King sickens. His named heir is a child | B1, **happened** | *The holder is failing* | in private: the King, his family, those sworn to the throne | signs |
| 3 | He dies, and nobody claims | the chair is empty | none yet | the death is news; those with a title are already prompted | signs |
| 4 | Still nobody | B2, **stood one season: the slow card** | *The vacant chair* | looked to: Torben, the Queen, Elske. Near: the sworn. The Marshal, who holds an order of the dead King's, is told *The last order*; others may ask the Queen to act, or offer terms | opening |
| 4 | Elske claims, and takes the seat. The Queen, who would have governed for Torben, claims too late and is refused | B3, **happened: the single event** | *Two claimants*, that day | looked to: whoever may hear it, and both women (yield, press, agree, go to law). Near: the Confessor has *Your blessing on a claim*; others may speak at the hearing, once one is called | contest |
| 5 | Duke Magnus ends his oath to the throne and keeps Varfell | D7, over the disputed chair | *The oath given back*, as a succession card | the page: "has turned to a broken oath" | contest |
| 6 | The Queen yields, on terms that name Torben heir | closed | none | those who knew are told who sits, and on what terms | the succession ends. The broken oath still stands, and is now a strife of governance |

**The other death, which happened.** In world 0 of our runs the Grand Master died in the fourth season. Her seat was claimed the same season, and one other claim was refused. If that refusal was for lateness, *Two claimants* would have been played; had nobody else claimed,
no public card would have been, and nothing would have leaned against so quiet a road.
**The slow road, which also happened.** The lordship of Rendstad stood empty six seasons in world 1, and the Chief Parliamentary Clerk's post as long in world 0. Nobody was told. There B2 would have played its card.
**Two things this does not plan again:** claiming, regency and estates (built), and telling those who may fill a post (branch `claude/v19-joining`).

---

## 10. The rulings this touches, in one sentence each

| ruling | |
|---|---|
| `ED-WR-0122` | **Amended.** A trouble still opens only on an event, but the event may be a slow state passing its line, or the same thing happening again at one place (a second levy in a year, a court's third sentence); a single new burden, or a single sentence on an ordinary person, still plays nothing. |
| `ED-WR-0124` | **Kept.** Every offer rests on the person's own knowledge of the played card, and ends when they learn it is over. |
| `ED-IN-0352`, ruling 3 | **Kept.** The lean is what is offered, to whom, when, and by what tie. |
| J-4 (a sum of people's own states may trigger strife) | **Kept**, in one form: when most of a town's crowds hold a wrong against the same lord, *The town turns* is played (D13). Every other line counts what was done in public. |
| J-6 (never favour revolt) | **Kept.** And a card after which risings come oftener than after its stand-in is withdrawn. |

**What people hold against a lord.** An earlier form of this page recommended that it never play a card. That was wrong: it narrowed a ruling, and on a count that did not ask the right question. The summed grievance built in December counted everybody under a seat, up to a whole realm; it never passed its bar and was
deleted. Counted **town by town** it passes, and not often: 9 times in three worlds, at most two towns at once (`30_deck_states.md`, section 1).

- **Only crowds are counted.** `ED-WR-0117` (3) bars adding up private convictions and lets a town's crowds be counted; that reading of it is marked as an assumption in the ledger. A named person's grievance still prompts only that person, to a plea.
- **The card is how it becomes known**, so `ED-WR-0124` is met by the card itself.
- **Layer 1 needs its text changed, not struck.** The exception made in December (`architecture/holonic_ARCHITECTURE.md`, section 22.4, clause 4) allows one such sum, over everybody under a seat, and forbids it to write an event. It would allow one, over the crowds of one town, that writes one event when it passes its line and one when it falls back. The words are in the pull request.

---

## 11. What rests on the study, and what is ours

| from the strife study | ours |
|---|---|
| the nine kinds, and their names | the four stages |
| that the middle of a strife is much the same in all of them, which is why its cards are shared | the three shapes of line, and every line |
| that hunger and succession alone have moves of their own | who is near, and what they are offered |
| which conditions were seen to build beforehand, and roughly how long | the season's haste of an open strife |
| that a case may fall under two kinds | that a shared card belongs to what it is over |

The study proposes no threshold and tests none. It says its categories are filing labels, and that they can barely be told apart by the moves within them. Read honestly,
that is a warning: **a deck's grouping may help a player to understand and still do nothing to events.** Section 4 of `33_build_order.md` is built to find that out.

## 12. Unsure of

- How many offices will have a part, once every deck is counted and only seats with a matter to take up are asked (section 5.2a).
- What turns a town. The count shows that it happens, not which deeds did it. If one kind of deed does nearly all of it, *The town turns* is that deed's card under another name.
- Whether what a trouble is over can usually be read. It rests on acts recording what prompted them (card WORDS).
- Whether "one season sooner" feeds on itself: more cards, more acts, more cards. One card in a place at a time is the brake; the run has an arm without it.
- Whether a person near a strife often holds two cards of one tie. If hardly ever, the deck's list is a description and orders nothing.
- `speak` can be formed only where a hearing has been called. Before that, those near a strife of succession, governance, rank or persecution can ask or offer terms, and nobody in the trial offered terms.
