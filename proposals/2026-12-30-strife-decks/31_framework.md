# The framework: how the game understands a deck of strife

## Status: PROPOSED. Deliverable B of `00_BRIEF.md`. Design only; nothing is built by it. Lane WR.

The states each deck reads are in `30_deck_states.md`. The cards and the earlier strife documents are in `32_cards_and_earlier_documents.md`.
The order of building, and the tests that could show this does nothing, are in `33_build_order.md`. The interrogation this page answers is
`40_threat_risk_urgency.md`. What a thing is *worth* to a person is not here: it is the adopted design of feeling and choosing
(`proposals/2026-12-30-character-feeling/03_design.md`, `ED-IN-0606`), called **the feeling design** below.

---

## 1. On one screen

A **deck** is a kind of strife; there are nine. For each place a deck gives a **reading**: quiet, stirring, likely or open. When a **state** of the
world passes its **line**, a **card** is played. The card is news, carried at the pace of news. It says what the trouble is over, which seat must
answer, what that seat stands to lose, by when, and what would help. Whoever has heard it and is bound to it has it put before them. They choose.
What they do, or leave undone, is on the record, and the roads that already take posts and land read it.

| step | what happens | what the deck contributes |
|---|---|---|
| 1. Things build | pleas lie unanswered; a store runs low | the reading for that place, with its reasons (section 4) |
| 2. A state passes its line | a town's stores fail; a second person claims the chair | which states count, and which card |
| 3. The card is played | one event, on the record, at a place, at the moment it happens | what it is *over*; the seat; the stake; the clock |
| 4. The world hears | riders, letters, talk; nobody is moved before they have heard | |
| 5. It is put before people | the seat that must answer; those near; offices with a matter in it; those who gain | who, by what tie, and which acts help (section 2) |
| 6. They choose | the feeling design weighs it against everything else they care about | nothing: strife hands over, it does not weigh |
| 7. Neglect costs | the deadline passes with nothing useful done, and the superior is asked about the holder | the one road, by deck (section 6) |
| 8. It ends | settled, answered, or gone, and people hear so | which endings are its own |

Nothing in it chooses for anyone, writes an outcome, changes a draw, or adds strifes into one figure.

**Three things kept apart.** *Threat*: what stands to be lost, and by what road. *Risk*: what trying to mend it may take from the one who tries.
*Urgency*: how soon the time to act runs out. A strife may be grave and not urgent (an ageing king), urgent and small (a claim to a minor
chair), or neither.

**Words.** A *trouble* is one open matter: a kind, a place, its sides (the plan's word). A *strife* is a trouble together with all that has grown
out of it. *Looked to*: the seat that must answer, and each side. *Near*: bound to somebody in it, or living where it is.

---

## 2. The hand-over

This is the whole of what strife gives the feeling design. Its change E ("what I stand to lose") waits for it. One hand-over is made for each
open strife put before a person, when the question is formed, from what **that person has heard**. Nothing in it is stored.

| field | what it is | read from today | missing today |
|---|---|---|---|
| **which strife** | its deck, its place, and what it is over ("hunger at Halvarshelm, over the siege") | the open troubles (`queries/world_q.py::troubles`); the cause from the event's own `causes` (a hunger's cause is written with it, `loop/matter.py:444`) | the deck: one field on the kind's row |
| **urgency** | 0 to 1, with the season it runs out; 0 and no season where the kind has no clock (section 6) | each clock is a rule that runs: the table in section 6 gives the line of code for each | the reading that turns "seasons left" into the figure; one row of numbers |
| **the seat** | the one seat that must answer: the nearest seat over the place that holds the right | who holds what (`World.seat_holds`), the rights of each office (`data/offices.yaml`), who commands whom (`world_q.commands`) | the deck's right, named on its row |
| **the stake** | what the holder of that seat loses by the deck's road if it is left: the *post* (named), the *land* (named), or the *house's name*; "nothing of yours" where no road reaches them. Never the people's suffering: care for them is the feeling design's change A | post: whether anyone may strip it (`offices.yaml: revocation`; `state/gate.py` `may_dismiss`). Land: the town's `hold`. House's name: what the house's people lost this season (`05_factions.md` section 3, *borne*; unbuilt) | the road that reads the strife (section 6) |
| **the acts that help** | each with its object and one of three steps: **ends it**, **eases it**, **only answers it** | the plan's answers table (`rosters.yaml: occasion_answers`), which already names the acts that answer a prompt | the step, one word on each row |
| **what trying may take** | for each act, the outcome that takes something from the doer, and what: *body*, *post* or *land*. Only what that act's own outcome takes, never what an angry lord may do later | each act's outcome bands in `verb_table.yaml` | one word on the band that harms the doer |

**The step, where the thing has an amount** (soldiers fed short, a town made good to): it follows what is given against what the giver has heard is
wanting. All of it *ends*, half or more *eases*, less *only answers*. (The halves are a guess; the three steps and their worths, whole, a half and a fifth,
are the feeling design's.)

**Hunger has no amount to send.** By Jordan's rulings a short town eats others' surplus and the lords' stores by itself wherever it is not cut off
(`ED-SE-0097`, `ED-SE-0098`). Nobody feeds a town by hand, so sending grain is not a remedy and is offered to nobody by this design. A hunger is
ended by ending its **cause**, which is written with it (`ED-SE-0109`): cut off by war, open the road; fields or harbour damaged, have them mended;
otherwise, take nothing from the town for a year; beyond the lord's reach, plead upward.

**The acts, by what they take.** Read from each act's outcomes; the one marked *unchecked* was not opened in the code.

| act (object) | what the act itself may take from the doer | can the doer say how likely? |
|---|---|---|
| take nothing from the town for a year; order its fields or harbour mended (the town) | nothing of body, post or land; a year's dues forgone | not a draw |
| grant, hear, judge, pardon, offer terms, fill a seat (the asker; the case; the chair) | nothing | not a draw |
| dismiss an officer (the officer) | nothing by itself; it is resisted more often than not, in public (59 of 80, page `40_`) | *unchecked* |
| claim an empty chair (the chair) | nothing; a beaten claimant is left a grudge (`loop/effects_governance.py:228`) | no |
| march to open the road (the besieger) | *body*, on a lost field | no: "cannot say", every time it was asked (feeling design, change E) |
| give the town up (the town) | *land*, on success: that is the act | not a draw |
| send soldiers home (the company) | *land*, where they were holding a taken town | not a draw |
| rise (whoever holds the town) | *body*: the risers' own health (`loop/effects_economy.py:198`) | **yes**: 50 to 80 in 100 against, by their own reckoning (feeling design) |

So the danger of trying can be priced today for one act only, a rising. That decides the order of building (`33_build_order.md`).

**What strife does not hand over:** how dear the post is, how careful the person is, how much a tie is worth, how likely the act is to work.
Those are the feeling design's, and this page makes no second table of any of them.

---

## 3. States and lines

Each deck watches named **states** of the world (`30_deck_states.md`). A state has a **line**, and passing it plays the card. There are three shapes of line.

| shape | says | example |
|---|---|---|
| **happened** | one clear event | a town's stores fail; soldiers enter a town; a chair falls empty |
| **stood** | something has been so for so many seasons | a town's plea unanswered two seasons; no fighting for two seasons |
| **many** | the same thing so many times, over a place and its parts, within a stretch of seasons; or three different kinds in one place | levied twice in a year; more than half a province's towns |

**A slow state keeps its history as two events.** Where something moves by degrees, the game writes one event as it passes its line and one as it
falls back. It already does this for hunger (`loop/matter.py::_hardship_crossings`); the same lines of code take a short list instead. "Since when" and "how
long" are then read from the record. No trend or tally is stored.

**No line may be a date.** A line passed at the same place or seat, in the same season, in every world is struck out (`30_deck_states.md`, section 1).

**What a trouble is over.** A bread riot is *over* the hunger. A refusal is over the levy. A second claim is over the empty chair. This is read from
the causes the record keeps with each event. A **strife** is a trouble that is over nothing, with every open trouble that is over it, and **its deck
is that first trouble's deck**. So a shared card belongs, each time it is played, to the quarrel it came out of: *The town in arms* is a hunger card
in a bread riot and a card of rank where it stands alone. If the first trouble closes while another stands, the one left is a strife of its own:
after the harvest, a bread riot unforgiven is a quarrel of governance, and nobody wrote that step.

---

## 4. The gauge

Jordan's ruling 9: the categories "gauge events and indicate likelihoods of what kind of strifes are developing". So each deck gives, for each
place, **one reading**. There are nine, they are never added together, and each is worked out when asked from what the asker has heard.

| reading | means | shown as |
|---|---|---|
| **quiet** | none of the deck's signs holds there | nothing |
| **stirring** | a sign holds | the sign, in words, with no odds |
| **likely** | the signs that hold have, in counted worlds, been followed by the deck's card at least twice as often as usual | "likely", with the signs; **only for the two decks whose count supports it** |
| **open** | a card of the deck stands there | the card |

**What the count supports.** Eight recorded worlds of eight seasons, 41 towns; the signs and bands were fixed on four worlds and checked on the other
four. "Followed" means the deck's card played there within two seasons. Figures are the check worlds'. (Source: the gauge count of 30 December, by
script over the recorded worlds; one map and one cast, and cases in one town are not independent.)

| deck | signs, in a player's words | followed when the signs hold / when none does | the deck shows |
|---|---|---|---|
| **A hunger** | a neighbour is hungry; soldiers or a march in the province; under two seasons' food on hand | 26 in 100 (74 of 280) / 3 in 100 (13 of 513) | **likely**, and the town by name to any lord over it |
| **D governance** | a plea left unanswered a season; a plea refused lately | 50 in 100 (51 of 102) / 9 in 100 (61 of 680) | **likely**, called "pleas left unanswered", never "the state of governance": it is that one sign, the card's own line read a season early |
| **E foreign rule** | soldiers next door; a march in the province; occupied lately | 13 in 100 (40 of 305) / 4 in 100 (22 of 612) | the signs; "likely" only if marked *weak* |
| **F religion** | a Church officer has asked from the province | 12 of 115 / 20 of 844; seven towns | the sign only: too few |
| **G rank** | a crowd asked and was ignored or refused | 8 of 114 / 1 of 354; five towns | the sign only: too few |
| **C dues** | a levy lately; a neighbour levied | no band: two other signs ran backwards | the sign only, or its warning card |
| **B succession** | none separates | no band | its warning card, *The holder is failing*, told in private |
| **H soldiers** | who is fed short is not recorded | cannot be read | nothing |
| **I persecution** | no card can play | cannot be read | nothing |

No deck is dropped. Where the count does not support a likelihood the deck shows a sign or its warning card or nothing, and never a likelihood.

**Place alone does nearly as well, and this is not hidden.** "This town had the card in another world" separates as well as the hunger gauge: 29 in
100 against 3. The same for governance (19 against 5) and foreign rule (12 against 2). The gauge adds something *within* the places that are prone:
hunger 47 in 100 when likely against 8 when quiet; governance 50 against 12; foreign rule 16 against 8, the weakest. So on this one map the gauge
mostly tells the player *when*, and the map tells them *where*.

**The lean grows with it.** At *likely*, before any card, each lord over the town is told of it by name, with the signs: soldiers on its road are
something a lord can act on before the town is cut off. There is no urgency yet, because no clock has started.

**The player** sees a reading only for a place their character has news of, and always with its reasons: "Hunger likely at Halvarshelm: Spartfell
beside it is hungry, and there are soldiers on the road." Never a figure, and never a sum.

---

## 5. The card

A card is one event, at one place, written when a state passes its line. It is the news of the trouble, and nobody is moved by it before they
have heard it (`ED-WR-0124`). It says, each clause read from the record:

1. **what it is over**, and since when;
2. **the seat that must answer**, by name;
3. **what that seat stands to lose**, or that it stands to lose nothing;
4. **by when**: the season a clock runs out, or nothing where there is no clock;
5. **what would help**, and how far;
6. **who gains** while it lasts, where the record names them (section 8).

**It is played when the thing happens.** A town entered by soldiers plays *Under another's banner* on their arrival: 9 of 16 takings came in the
season the soldiers arrived (page `40_`, counted). An empty chair plays *The vacant chair* at once: the first valid claim takes it within the season
(`loop/effects_governance.py:195`). Only a line of the *stood* shape waits, and only because the waiting is the state.

**One card for one trouble.** A trouble never plays a second, graver card for having lasted: that would be a written chain, which the plan refuses.
It does not need one. The card gave the season the clock runs out, and whoever heard it knows how near that is.

**A warning card** is a card of something that has not yet opened a strife: *The holder is failing*, *The lean year*, *The uneven levy*, *The town
turns*. It is the deck's reading made public where no count supports a likelihood.

---

## 6. Urgency, and what neglect costs

### 6.1 Urgency is a clock

Urgency is read from rules that already run out a time, and from nothing else. It is never read from how long a trouble has stood: every war
opens in the first season and stays open, so age would make every war as urgent as it can be for ever (page `40_`, 4.8).

**The figure.** With the clock running out this season, 1. Next season, a half. In two seasons, a third; and so on (a guess, one rule). No clock, 0.
The holder reads it from the season the card gave and their own latest news of the place.

| clock | runs out | where | decks |
|---|---|---|---|
| a hungry crowd that asked and was ignored a full season may rise | the season after the ignored one | `queries/world_q.py:10031` | A, G |
| a hungry crowd's health falls; under the lowest floor it loses a quarter of its heads a season | at the rate it fell last season | `loop/matter.py:1259`, `:1272`; `data/fixtures.py:798` | A |
| the first valid claim takes an empty chair; later claims are refused | this season | `loop/effects_governance.py:195` | B, for those with a title |
| an order's last day passes | its own date | `verb_table.yaml`, `stage_open` | C, for the one ordered |
| a superior is asked whether to recall one who has not obeyed | three seasons | `data/fixtures.py:1620`; `world_q.py::recalls` | C, for the refuser; and 6.2 |
| a case on a docket lapses | four seasons | `data/fixtures.py:1481` | D, for the judge |
| soldiers in a town take it | not a rule: 9 of 16 the season they came, 4 the next, 3 the one after (counted, page `40_`) | | E: told as "this season" |
| a besieging army that cannot be fed goes home | not measured | `loop/matter.py:555` | E, for the besieger |
| a sworn service runs out | four seasons after it was sworn | `data/fixtures.py:1412` | H: a date |

**Where there is no clock, it is not urgent, and the card says nothing about time.** That holds for: a failing holder (grave, not urgent); the one
who may fill an empty chair; the lord who levies; the Church's reach, which rises about five a season whatever anyone does; a war for merely standing;
a risen town from the lord's side; everything in persecution. A sworn service running out is a date nobody can move until pay exists, so it is told
as a date and carries no urgency.

### 6.2 The threat is real: one road for each deck

Today, leaving a strife alone costs a seat-holder nothing in seven decks of nine (page `40_`, 4.1: 36 hungers and no seat lost to one; 353 pleas, 46
granted). Urgency printed over that would be a bluff. So each deck names **one road that exists** by which neglect reaches the holder. Nothing new
is taken from anyone: a road is made to read the strife.

| deck | the road | exists | what the one who must answer loses |
|---|---|---|---|
| A hunger | the superior's recall question, citing the hunger | widened, below | the post |
| B succession | the first valid claim takes the chair | today | the chair, for those with a title. Whoever may fill it loses nothing, and gains |
| C dues | the superior's recall of one who has not obeyed | today, as it is | the refuser's post. The lord who levies loses nothing by this deck; the levied town's plea is deck D |
| D governance | the superior's recall question, citing the plea left lying | widened, below | the post. The King's: Parliament's motion, as branch `v19-motion` builds it |
| E foreign rule | soldiers take the town | today (16 towns taken in 24 world-seasons, page `40_`) | the land. The named post stays |
| F religion | the Church takes ground, by arms | today | the land; no clock |
| G rank | the risen town is shut to its lord: no levy, no soldiers, no orders obeyed | branch `v19-rising` | the town's service, until its cause is met |
| H soldiers | the men go home when their term ends | today | the service; a date |
| I persecution | none | | nothing: the deck cannot be read |

**The widening.** `world_q.py::recalls` today asks a superior whether to recall someone who has not obeyed that superior's writs for three seasons.
It would also ask when **a trouble under a subordinate's seat has passed its deadline, the subordinate had heard of it, and did nothing that ends or
eases it**. The deadline is the nearer of two: the world's clock for that kind (6.1), and the recall's own count of three seasons, taken from the
subordinate's hearing of it. The question cites the strife, the superior must have heard of it too, and the dismissal remains the superior's
choice and can be resisted, as now. A holder who acts each season never nears the count, however old the trouble; so it counts neglect, not age.

**Why this and not the motion.** The other candidate was to widen the motion on `v19-motion` from "a member of Parliament against the King" to
"anyone the holder has wronged or left unheard, against any post that can be stripped".

| | the superior's recall | the widened motion |
|---|---|---|
| where it is | `main`; one reader | an unmerged branch; a mover, a day, voters, a count |
| what it adds | no power: the superior may already dismiss | a new power for every petitioner and every crowd |
| which decks | any trouble that sits under a seat: A, D, G, and C as it is | only where somebody pleads: not E, H or an empty chair |
| untried | whether superiors use it for cause: they already dismiss freely (51 in eight worlds, all by three ducal seats, none citing anything; gauge count, item 9) | whether a crowd counts as one vote, and whether enough voters attend |
| weakness | it rests on the superior's will. A superior who gains by an empty chair has a pretext. That is a story (section 8), and it is a risk | it removes the superior's part, and with it that story |

The recall is chosen: it is smaller, it is on `main`, and it reaches more decks. The motion stays as built, for the King only.

**Seats neither reaches.** 23 of the 52 posts have nobody who may strip them (`engine/season/offices.yaml`, `revocation: null`, counted on this
branch; the neglect trace counted 18 of 46 earlier), among them the Confessor, the Grand Master and a duke. For those the card says the land or
nothing, never the post, and the superior's count does not run. This is said plainly and not mended here.

**How it climbs to a house.** A house never acts and never loses anything of its own. It loses what its people lose: a post emptied and filled
from outside, land taken, hands gone. The adopted reading *borne* (what a season cost a house's own people, `05_factions.md`, section 3) is where
that is told, and it needs no rule of ours. Until it is built the card names seat or land only, and "the house's name" is not printed.

### 6.3 Risk: the danger of trying must land first

Ruling 10 says "as fast *and as well* as possible". If urgency lands before the danger of an act is weighed, everybody hurries and nobody
hesitates: of twelve risings that came to a draw, ten failed on the risers' own bodies (page `40_`, counted), and today nothing counts that against
rising. The feeling design prices the danger (change E, "by trying"); strife hands it the second table of section 2. **It lands with or before
urgency, never after.** A person can be told their chance of failing today for a rising only. So until a commander can be told his, **urgency is
not applied to a march**: it stays at the worth it has now.

**This bites hardest on hunger.** Every hunger in the runs is said to be caused by war cutting the road, and the remedy for that is a march, a
truce or giving the town up. A march cannot be priced yet. So for a hunger cut off by war, urgency at first presses only the truce and the
surrender, and says of the march that nobody can tell how it would go.

---

## 7. What an open strife opens, and what it closes

Ruling 10 allows both. Both are told to the person with the reason.

### 7.1 Openings: three

| opening | who | acts | reason told |
|---|---|---|---|
| **those near** | a named person who has heard of the card and is bound to it by a tie (section 8) | ask on the town's or the person's behalf | "Your sworn lord's town is hungry" |
| **the lord of a town that has risen or turned** | the seat the town is against | make good to the town; grant what was asked; dismiss the officer complained of; or put it down | "The town has turned against you over what was done in spring" |
| **the one who gains** | whoever the record shows is better off while it lasts (section 8) | the act the game already has for them | "Halvarshelm's hunger is your siege" |

Everything else a strife needs is open already: a seat's pleas, cases, stores and empty posts are before it today, and are only *marked* as
belonging to the strife (section 8). Speaking at a hearing is open to anyone once one is called. Dropped from those near: offering terms (nobody
chose it in the trial); arguing in the open (religion has too few cases to tell); and sending what one has (nobody feeds a town by hand).

### 7.2 Closings: one, and its lean version

The world already refuses most of what one might think to close: nothing crosses a siege wall, an empty store cannot be levied, a banned person
cannot be seated, a prisoner commands nothing (the gating trace of 30 December lists each with its line). No closing is added there.

**The one case measured.** A pressed holder is offered some twenty separate marches in a turn, one for each enemy town in reach, each worth 6 steps
to anybody. A remedy for a town of their own, half urgent, is worth 5 to a duke cool toward his house. In the feeling design's trial the Duchess of
Hafenmark acted for her towns and the Duke of Varfell never did. (That trial's remedy was sending grain, which the rulings of section 2 make
unnecessary; the arithmetic is the same for any remedy.) Even at full urgency an act that only eases is worth half, so twenty marches drown it.

| | recommended | the lean version |
|---|---|---|
| what | **while a holder is looked to by a strife that runs out this season or next, and holds an act that ends or eases it, the war puts before them only the fields that bear on a strife of theirs**: the town itself, the army that cuts its road, and any land of their own where enemy soldiers stand. Other enemy towns wait | the same holder is shown one field for each war, the nearest to their own land, and the fields that bear on the strife |
| told | "Not before you while Halvarshelm starves: marches on Ostby, Rendstad and seventeen more." | the same sentence |
| how | in what the war stamps on that holder's question (`world_q.py:11298`, `fields_in_reach`). No answer row is touched | the same place |
| risk | a holder at war on two fronts is held to the home front for a season or two | 6 still beats 5: it may change nothing |

It ends the moment the holder does something that ends or eases the strife, or the strife ends, or its clock passes. A march asked for in a plea is
untouched. It binds the player's character as it binds everyone, with the sentence shown. Whether it should is Jordan's to correct.

**Not closed, each considered.** Leaving a town shut in by siege: it would trap people who then starve. Filling a chair while two claim it: seating
is the only thing that ends that strife. Levying a hungry town that still has grain: the world allows it, and it is exactly the wrong that deck C
is about. Marching unfed soldiers onward: that order is what a mutiny answers. **No act that ends a strife is ever closed.**

**Traps, for whoever builds it.** A verb stays narrowed only while *every* row that answers it narrows. So no new row may name `confer`,
`oblige`, `convene`, `surrender` or `warrant` unless it narrows too, or that verb opens everywhere. A narrowing row on a verb nothing else answers
(`pardon`) would stop every ordinary use of it. `narrows` does nothing for `march`, which a plea also answers; hence the stamp. A row with no
`steps` adds 4.5 steps; the near row takes `steps: 0` and names its tie. Each new row needs its sentence in `telling.yaml`.

---

## 8. Who is drawn in

| who | by what | what they are handed |
|---|---|---|
| **those looked to**: the seat that must answer, and each side | *charge* (it is under their seat) or *self* (they are a side) | the whole hand-over of section 2: urgency, stake, acts, dangers |
| **those near** | every tie that holds: kin, friend, sworn, home | the strife, the ties, and the one act of 7.1. No urgency |
| **other offices** | *charge*: a matter the seat already has is part of the strife | that matter, marked. No urgency |
| **those who gain** | the record | the strife, that they gain by it, and their act |

**Those looked to.** One seat for each right, the nearest first: the province's before the duchy's, the duchy's before the realm's. That is the
brake on urgency piling at the top. Where a side is a house, the people asked are its leader and those of its officers whose seat the matter touches.

**Those near.** A named person who has heard of a standing card, is not looked to by it, and is bound to one of those looked to at the card's own
place, or to the place. **Every tie that holds is named, in no order.** The feeling design weighs them (its change A: the largest counts, never a
sum), and a person bound to two strifes chooses between them: "they are choosing whom to fail". *Sworn* means sworn to the very seat the card looks
to. A card of a whole province or of the realm draws in those near the towns it counts, not everyone under it: a quarter to a third of named people
belong to a house at war. Telling is left out of what they are offered: in the trial it was two thirds of the answers and added no other act.

**Other offices.** Jordan's words are "characters and offices". A seat adds no row of acts. **A matter the seat could already take up today, a
plea before it, a post it may fill, a case on its docket, somebody it holds, is marked as part of the strife** when taking it up is on the deck's
list of acts that help. The mark gives the reason ("Halvarshelm's plea, which names the siege") and the tie *charge*, which the feeling design prices.
A plea is marked only for the deck's own acts and **never for a march**. A seat with no such matter gets nothing. It goes with the seat and is lost with it.

| deck | the seat's right | ends it | eases it | only answers it |
|---|---|---|---|---|
| A hunger | grant the town's one remedy | the remedy for its cause: open the road (march, truce, or give the town up); have its fields or harbour mended; take nothing from it for a year | offer a truce not yet accepted | hear the plea; call a council; plead to the lord above |
| B succession | fill the seat; hear the claims | fill it; claim it | hear the claims | ask |
| C dues | issue the levy; hear the plea | obey; dismiss the refuser; grant a year's relief | give back; send the men home | refuse; ask |
| D governance | hear; judge; dismiss | answer the plea, yes or no; judge the case | dismiss the officer complained of; make good to the town | call a council |
| E foreign rule | command soldiers; make terms | drive them out; a peace accepted; give the town up | offer terms | ask; challenge |
| F religion | grant ground; judge | grant; judge; the Church withdraws | terms | argue; ask |
| G rank | hear; grant; pardon | meet the cause; grant what was asked | dismiss the officer | put it down; call a council |
| H soldiers | command; feed | send them home; feed them | | order them onward |
| I persecution | judge again; pardon | pardon | hear it again | ask |

(From the gating trace's reading of which act closes which trouble. Decks F, H and I have no trouble row on `main`; their cells are the plan's.)

**Which remedy fits a hunger** is read from its recorded cause, and the card says it. The seat that must answer is the nearest lord able to grant
that remedy (`ED-SE-0109`). A lord over the town who cannot grant it has one act, a plea to the lord above, and that only answers it.

**Those who gain.** Page `40_` found the design looked only to those who must answer. Each deck now names who is better off while the strife
lasts, and offers them a part where the game has the act.

| deck | who gains | their part |
|---|---|---|
| A | whoever cuts the road: the besieger, or the lord whose war it is (the cause is written with the hunger, `loop/matter.py:444`) | offer terms |
| B | whoever may fill the chair; a regent while the heir is a child; the next in line | fill it; none; claim it |
| C | the lord who levies; the town spared | none: named in the card |
| D | the superior who may dismiss and fill again; a rival for the post | dismiss, then fill |
| E | the occupier | take title |
| F | the Church | claim the ground |
| G, H, I | nobody the record names | |

The person looked to is often not the one who can end it: a hunger caused by a siege is ended by whoever leads the war. The card says both names.
*Whose granary is full* is reread by this: a full store beside a starving town means the town is cut off from it, so the card names who cuts
the road, and no longer the barn's holder as the one to blame.

**Crowds get nothing new.** They already ask, leave or rise. What changes for them is the feeling design's: the danger of rising is counted.

**What a trial showed, and why it is kept.** On 30 December one season was played from the fourth season of three worlds, with a stand-in that put
a hungry or occupied town before 32 people bound to it. Their acts on that town, telling left out, went from 1 to 16 (3, 2 and 11 by world: a sign,
not a measure). People of no tie, asked the same, did 20. So putting a strife before people moves some of them, and at that date a tie moved
nobody, because a prompt weighed the same for everyone. The feeling design has since given ties a worth. **If those near still answer no more than
strangers once it is built, the near row is cut** (`33_build_order.md`). The stand-in reached 18 to 28 named people in 100, where the plan allows
10; *sworn* has been narrowed since and the count not retaken.

---

## 9. Several at once

Strifes are never added up, and nothing freezes. Each open strife a person has heard of is handed over separately, and **the holder chooses**
among them as among everything else. In an average season 21 of 33 seat-holders had no hungry or occupied town under them, six or seven had three
or more, and one had eleven (page `40_`, 4.8). For that last holder the nearest-seat rule passes most of them to lords below, and the closing of
7.2 never takes away a field that bears on any strife of theirs.

They meet in three more ways. **They share a card** (section 3). **One grows out of another**, and the page says so: "succession; has turned to a
broken oath". **Three different troubles in one place** play one card that names them all and looks to the lord above as well (the plan's
*failing town*).

---

## 10. What the player sees

One entry for each strife their character has heard of, and one line for each reading that is not quiet. Every clause is a named state.

> **Hunger at Halvarshelm, since spring, over the siege.** Its people asked the Duchess in summer and had no answer; they may rise by winter.
> **The Duchess must answer. Her seat is at stake:** the King will be asked about her if winter comes and nothing is done.
> War has cut its road. Lifting the siege would end it, and her captains cannot say how that would go. Terms would end it. Giving the town up would end it and lose it.
> The Duke of Varfell gains: it is his siege.
> You are sworn to her, and Halvarshelm is your home. You might ask her on the town's behalf.
>
> *Pleas left unanswered at Erzbach: likely.* The town asked in spring and has had no answer.
> *Not before you while Halvarshelm starves:* marches on Ostby and Rendstad.

There is no total, no meter and no "strife level". A place the character has no news of shows nothing.

---

## 11. Succession, worked through

**The people** (from the data): King Almud Almqvist, 52; Queen Lenneth; Princess Elske, 26; Prince Torben, 13. Sworn to the throne: Duchess Inge
Baralta, Duke Magnus Vaynard, Grand Master Lisbeth Ehrenwall. *An illustration. What becomes of the King is canon's to leave open.*

| season | what happens | state and line | card | urgency, stake, and who is handed what |
|---|---|---|---|---|
| 1 | The King's health passes its middle mark. His named heir is a child | B1, a slow state passing its line: **the card of slow build-up** | *The holder is failing*, a warning card, told in private | No clock, so no urgency: grave, not urgent. The King, his family and those sworn to the throne are told. Who gains is named to each: the Queen would govern for Torben; Elske is next after him |
| 3 | He dies | B2, **happened: the card of a single event** | *The vacant chair*, that day | For those with a title the clock runs out this season: the first valid claim takes the chair. Urgency 1; at stake, the chair. Claiming takes nothing from the claimant but leaves the loser a grudge. Near: the Marshal holds *The last order*; the sworn may ask |
| 3 | Elske claims and is seated. The Queen claims for Torben a week late and is refused | B3, happened | *Two claimants* | Looked to: both women, and whoever may hear it. No clock now: the chair is filled. At stake for the Queen: nothing she holds. The Confessor has *Your blessing on a claim* |
| 5 | Duke Magnus ends his oath to the throne and keeps Varfell | D7, over the disputed chair | *The oath given back*, as a succession card | The page: "succession; has turned to a broken oath". Looked to: Elske. No road reaches a duke's post, so the card names land only |
| 6 | The Queen yields, on terms that name Torben heir | closed | none | Those who knew are told. The succession ends; the broken oath stands, now a strife of governance |

**What the runs add.** In world 0 the Grand Master died in the fourth season; her seat was claimed the same season and one other claim was
refused (`30_deck_states.md`, section 1). With the card played at once, both claimants would have heard the same news in time. The lordship of
Rendstad stood empty six seasons in world 1 and nobody was told. The card would now tell those with a title. It would press nobody to fill it:
whoever may fill a chair loses nothing by leaving it empty, and the design says so instead of inventing a clock.
**Not planned again:** claiming, regency and estates (built); telling those who may fill a post (branch `claude/v19-joining`).

---

## 12. The rulings this touches

| ruling | |
|---|---|
| Jordan's ten (`00_BRIEF.md`) | 1 to 3: decks, shared cards, several at once (sections 1, 3, 9). 4: the lean on characters and offices (8). 5 to 7: states, lines, cards (3, 5; `30_`). 8: legibility is the main test (`33_`). 9: the gauge (4). 10: urgency, the stake, one closing (6, 7) |
| `ED-WR-0122` | **Amended.** A trouble still opens only on an event, but the event may be a slow state passing its line, or the same thing happening again at one place; a single new burden still plays nothing |
| `ED-WR-0124` | **Kept.** Every hand-over is made from the person's own news, and ends when they learn it is over |
| `ED-IN-0352`, ruling 3 | **Kept** for every draw, obstacle and chance: none is touched. **Overruled in one place by ruling 10:** the closing of 7.2 takes marches off one holder's table for a time |
| `ED-IN-0606` (feeling and choosing) | **Relied on.** It prices ties, the stake and the danger. This page makes no table of any |
| J-4 | **Kept**: *The town turns*, below |
| J-6 (never favour revolt) | **Kept.** No act offered to those near presses a quarrel; rising is offered to nobody; the danger of rising is counted before urgency lands |

**J-4: a town turns against its lord.** When more than half of a town's people, by heads, hold a wrong against the same lord at half the weight
the game calls *aggrieved*, *The town turns* is played. **Townspeople only: a lord's guard, stored as a crowd, is never counted**, and no named
person is. It falls back when that is no longer so.
At that line: 15 spells in 10 towns over eight worlds of eight seasons, one to six seasons long (nine of them one season), at most two towns at
once, never the same town and season in more than two worlds. Within two seasons a plea followed in 42 in 100 against 15 where no town had turned,
a refusal in 50 against 27, a riot in none. That is 12 spells: few. At the full weight there were 5 spells in eight worlds. (Gauge count, item 7.)
**The line is a guess, to be recounted.** The card is how the feeling becomes known, so `ED-WR-0124` is met by the card. A named person's own
grievance still prompts only that person, to a plea.
**Layer 1 must be reworded for it.** `architecture/holonic_ARCHITECTURE.md`, section 22.4, clause 4, allows one such sum over everybody under a
seat and forbids it to write an event. It would allow one over the townspeople of one town, writing one event when it passes its line and one when
it falls back. The words are in the pull request.

**What rests on the strife study, and what is ours.** The study's: the nine kinds and their names; that the middle of a strife is much the same
in all of them, which is why its cards are shared; that hunger and succession alone have moves of their own. Ours: every line, the gauge, urgency,
the roads, who is drawn in. The study proposes no threshold and says its categories are filing labels. So a deck may help a player to understand
and change nothing in events. That is acceptable (ruling 8), and the main test is of understanding.

---

## 13. Unsure of

- **The superior's count as a clock.** It is the only deadline a plea has, and it is a rule of the road this design widens, not of the world.
  The lean version: only the world's clocks; the superior is asked only when the thing warned of has happened. Pleas would then never be urgent.
- **Whether superiors will use the question for cause.** Three ducal seats already dismiss freely and cite nothing. The events test counts it.
- **The closing.** It was measured in one trial, on two holders. It may hold a lord at war to the home front wrongly.
- **Urgency as one over the seasons left.** A guess; the feeling design's trial used a stand-in.
- **Whether what a trouble is over can usually be read.** It rests on acts recording what prompted them (card WORDS).
- **The gauge on another map.** Place alone does nearly as well here. One map and one cast cannot say whether that holds.
- **How many are near, and how many offices are marked**, once every deck is counted. Not retaken since *sworn* was narrowed.
- **What turns a town.** The count shows that it happens, not which deeds did it. If one kind of deed does nearly all of it, the card is that deed's.
- **Hungers that the feeding rule should have ended.** In 17 of 54 hungers a lord over the town had grain to spare, and in 12 a traveller got into
  the town while it starved (counted, 30 December). By `ED-SE-0098` such a town should have eaten. Another session is looking into it. Until it
  is settled, hunger's counts here may partly measure a fault and not the game.

---

## 14. What the framework adds, counted

| added | how many | where |
|---|---|---|
| fields on a kind of trouble | 4: its deck, its line, its card, its clock | the plan's one trouble table (card TROUBLES) |
| rows for the decks | 9, each: name, the seat's right, acts that help with their step, signs, warning card, road, who gains | `rosters.yaml` |
| a mark on a card | 1: warning or not | `deck/strife.yaml` (card STRIFE DECK) |
| a word on an act's outcome | 1: what it takes from the doer (body, post, land) | `verb_table.yaml` |
| answer rows | 2: those near; the lord of a town that has risen or turned | `rosters.yaml: occasion_answers` |
| a reader widened | 1: the superior's recall question | `world_q.py::recalls` |
| a stamp narrowed | 1: the fields before a pressed holder | `world_q.py`, `fields_in_reach` |
| new cards | 2: *The town turns*; *The banned* (waits) | |
| worked out when asked, never stored | 6: what a trouble is over; the reading; the deadline; the seat; the stake; the mark on a seat's matter | |

**Taken out of the earlier form of this design:** the four stages; "one season sooner" for a trouble over an open strife; the fixed order of ties
and "one part, in one strife"; the three deck acts and the offer of terms for those near; each deck's list of private cards and the rule that
ordered them; the answer row and the weight for offices; the lesser hunger's own line; the one-season wait on a town entered and on an empty chair.
It makes no table of ties, fear or worth: those are the feeling design's.
