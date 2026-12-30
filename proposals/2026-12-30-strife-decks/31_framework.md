# The framework: how the game understands a deck of strife

## Status: RATIFIED by Jordan, 30 December 2026 ("approve all otherwise keep going", to the coordinating session, which had asked whether they approved this design and its change to the code rule). NOT BUILT. Deliverable B of `00_BRIEF.md`. Design only; nothing is built by it. Lane WR.

The states each deck reads are in `30_deck_states.md`. The cards and the earlier strife documents are in `32_cards_and_earlier_documents.md`.
The order of building, and the tests that could show this does nothing, are in `33_build_order.md`. The interrogation this page answers is
`40_threat_risk_urgency.md`. What a thing is *worth* to a person is not here: it is the adopted design of feeling and choosing
(`proposals/2026-12-30-character-feeling/03_design.md`, `ED-IN-0606`), called **the feeling design** below.

---

## 1. On one screen

A **deck** is a kind of strife; there are nine. For each place a deck gives a **reading**: quiet, stirring, likely or open. When a **state** of the
world passes its **line**, a **card** is played. The card is news, carried at the pace of news. It says what the trouble is over, which seat must
answer, what that seat stands to lose, by when, what would help, and who gains. Whoever has heard it and is bound to it has it put before them. They choose.
What they do, or leave undone, is on the record, and the roads that already take posts and land read it.

| step | what happens | what the deck contributes |
|---|---|---|
| 1. Things build | pleas lie unanswered; a store runs low | the reading for that place, with its reasons (section 4) |
| 2. A state passes its line | a town's stores fail; a second person claims the chair | which states count, and which card |
| 3. The card is played | one event, on the record, at a place, at the moment it happens | what it is *over*; the seat; the stake; the clock |
| 4. The world hears | riders, letters, talk; nobody is moved before they have heard | |
| 5. It is put before people | first the seat that must answer; later, those near and offices with a matter in it | who, by what tie, and which acts help (section 2) |
| 6. They choose | the feeling design weighs it against everything else they care about | nothing: strife hands over, it does not weigh |
| 7. Neglect costs | the deadline passes with nothing useful done, and whoever may remove them is asked about them | the one road, by deck (section 6) |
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
open strife put before the seat that must answer, when the question is formed, from what **that person has heard**. Nothing in it is stored.

| field | what it is | read from today | missing today |
|---|---|---|---|
| **which strife** | its deck, its place, and what it is over ("hunger at Halvarshelm, over the siege") | the open troubles (`queries/world_q.py::troubles`); the cause from the event's own `causes` | the deck, one field on the kind's row; and **a reading of troubles from one person's own news**: `troubles` reads the whole world, and a hand-over may not |
| **urgency** | 0 to 1, with the season it runs out; 0 and no season where the kind has no clock (section 6) | each clock in the table of 6.1, by its line of code | the reading that turns "seasons left" into the figure |
| **the seat** | the one seat that must answer: the nearest seat over the place that can grant a remedy | who holds what (`World.seat_holds`), each seat's rights (`offices.yaml: remit_acts`), who commands whom (`world_q.commands`) | the deck's right, named on its row |
| **the stake** | what the holder loses by a road that really runs (6.2): the *post*, named, for the 28 posts somebody can strip; the *land*, named; or "nothing of yours". Never the people's suffering: care for them is the feeling design's change A | post: `offices.yaml: revocation`, and `state/gate.py`'s test of who may dismiss. Land: the town's `hold` | the road that reads the strife (6.2) |
| **the acts that help** | each with its object and one of three steps: **ends it**, **eases it**, **only answers it** | the plan's answers table (`rosters.yaml: occasion_answers`), which already names the acts that answer a prompt | the step, one word on each row |
| **what trying may take** | for each act, the outcome that takes something from the doer, and what: *body*, *liberty*, *post* or *land*. Only what that act's own outcome takes, never what an angry lord may do later | each act's outcome bands (`verb_table.yaml`, `emits` and `writes`) | one word on the band that harms the doer |

**The step, where the thing has an amount** (soldiers fed short, a town made good to): it follows what is given against what the giver has heard is
wanting. All of it *ends*, half or more *eases*, less *only answers*. (The halves are a guess; the three steps and their worths, whole, a half and a fifth,
are the feeling design's.)

**Hunger has no amount to send.** By Jordan's rulings a short town eats others' surplus and the lords' stores by itself wherever it is not cut off
(`ED-SE-0097`, `ED-SE-0098`). Nobody feeds a town by hand, so sending grain is not a remedy and is offered to nobody by this design. A hunger is
ended by ending its **cause**, which is written with it (`ED-SE-0109`): cut off by war, open the road; a harbour broken, have it mended;
otherwise, take nothing from the town for a year; beyond the lord's reach, plead upward (section 8).

**The acts, by what they take.** Each row was opened in `verb_table.yaml`. "Can fail" means the act is a draw with a failing band.

| act (object) | how it resolves | what the act itself may take from the doer | can the doer be told the odds of losing? |
|---|---|---|---|
| answer a plea; call a council; pardon (the asker; the matter; the one held) | no draw | nothing | |
| give the town up (the town) | no draw | *land*: that is the act | |
| offer terms; grant a year's relief; order a mend (the other side; the town) | a draw: can fail, and costs you nothing. Terms that fail "would not hold"; relief that fails is ignored | nothing. Relief granted forgoes a year's dues | no |
| fill a seat; judge a case (the chair; the party) | a draw: can fail, and costs you nothing (`appointment.resisted`; the matter left undetermined) | nothing | no |
| claim an empty chair (the chair) | a draw: can fail, and costs you nothing; a beaten claimant is left a grudge (`loop/effects_governance.py:228`) | nothing | no |
| dismiss an officer (the officer) | a draw: can fail, in public (`revocation.resisted`; 59 of 80 tries in the runs of page `40_`) | nothing | no |
| send soldiers home (the company) | a draw: can fail, and costs you nothing | *land*, where they were holding a taken town | no |
| march (the army that cuts the road; soldiers on one's land) | the field decides. Each of the beaten rolls once to get away: clear, or away one step worse in body, or one step worse and **taken** (`loop/effects_combat.py`, the wounds rule; `person.taken`). No person of name dies of it | *body* (one step) and *liberty* | no: "cannot say", every time it was asked (feeling design, change E) |
| rise (whoever holds the town) | a hard draw | *body*: the riser's health falls to the next floor (`loop/effects_economy.py:198`) | **yes**: 50 to 80 in 100 against, by their own reckoning (feeling design) |

**Liberty is new to the feeling design.** Its change E grades a wound, a post or land, and death. Being taken is none of those and has no worth
there yet. This page hands it over by name and sets no worth for it.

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

**Gathered as few as can be** (Jordan, 30 December 2026: "gather each war's troubles into one strife"; "or at least minimum number of strife decks"; "strife decks have strife cards, and
different kinds of strife can co-exist within same era"). A march does not record its war, so a town taken, a battle lost or a town not given up is over the war declared between the same
two powers. After that, and after the causes the record keeps, a trouble that opens while another of the same deck stands between the same parties is over that one. A deck is then one
strife between the same parties, with many cards; strifes of different decks stand beside each other.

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
| **A hunger** | five were counted: a neighbour is hungry; soldiers or a march in the province; under two seasons' food on hand; the next draw will not feed the town (nearly the event itself, a season ahead, and nothing a person could know); last harvest bad (it ran the wrong way, and is dropped) | 26 in 100 (74 of 280) / 3 in 100 (13 of 513). Without the next-draw sign: 26 in 100 (73 of 278) / 3 in 100 (14 of 515) | **likely**, from the first three signs, and the town by name to any lord over it |
| **D governance** | a plea left unanswered a season; a plea refused lately | 50 in 100 (51 of 102) / 9 in 100 (61 of 680) | **likely**, called "pleas left unanswered", never "the state of governance": it is that one sign, the card's own line read a season early |
| **E foreign rule** | soldiers next door; a march in the province; occupied lately | 13 in 100 (40 of 305) / 4 in 100 (22 of 612) | the signs; "likely" only if marked *weak* |
| **F religion** | a Church officer has asked from the province. To come: an arrest for heresy, a holy place struck, a revival gaining a town | 12 of 115 / 20 of 844; seven towns | the sign only: too few |
| **G rank** | a crowd asked and was ignored or refused | 8 of 114 / 1 of 354; five towns | the sign only: too few |
| **C dues** | a levy lately; a neighbour levied | no band: two other signs ran backwards | the sign only, or its warning card |
| **B succession** | none separates | no band | its warning card, *The holder is failing*, told in private |
| **H soldiers** | who is fed short is not recorded | cannot be read | nothing |
| **I persecution** | the same three signs of sharpness as religion; no card can play | cannot be read | nothing |

No deck is dropped. Where the count does not support a likelihood the deck shows a sign or its warning card or nothing, and never a likelihood.
**Only the two gauges that work are built as gauges.** For the other seven the "gauge" is a sign in words or a warning card, and nothing more.

**The bands were counted on the true state of the world.** A player sees the signs from what their character has heard, which is less and
later. How well the gauge reads from hearsay has not been counted.

**The Church against the Restoration is standing ground, not a sign.** Jordan, 30 December: "Church wants to spread strict orthodoxy and stamp
out anything other than it, so it is entirely against anything Einhir restoration". So the signs of religion and persecution never read
*whether* that opposition exists. They read how *sharp* it has become: an arrest or sentence by a Church court (read today; that the charge was
heresy is not checked), a holy place struck (damage to a site is recorded; which sites are holy is not checked), a revival gaining a town
(cannot be read: it waits for DIVIDED TOWNS).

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
3. **what that seat stands to lose**, only where a road carries it (6.2), or that it stands to lose nothing;
4. **by when**: the season a clock runs out, or nothing where there is no clock;
5. **what would help**, and how far;
6. **who gains** while it lasts, where the record shows it. They are named and no more (section 8);
7. **the axis it runs along**, where it has one (5.1).

**It is played when the thing happens.** A town entered by soldiers plays *Under another's banner* on their arrival: 9 of 16 takings came in the
season the soldiers arrived (page `40_`, counted). An empty chair plays *The vacant chair* at once: the first valid claim takes it within the season
(`loop/effects_governance.py:195`). Only a line of the *stood* shape waits, and only because the waiting is the state.

**One card for one trouble.** A trouble never plays a second, graver card for having lasted: that would be a written chain, which the plan refuses.
It does not need one. The card gave the season the clock runs out, and whoever heard it knows how near that is.

**A warning card** is a card of something that has not yet opened a strife: *The holder is failing*, *The lean year*, *The uneven levy*, *The town
turns*. It is the deck's reading made public where no count supports a likelihood.

### 5.1 The axes: what people are divided over

Jordan set out six axes of conflict on 30 December (`ED-IN-0607`, on `main`). **An axis says what people are divided over, always. A deck says what trouble has
broken out now.** So an axis never plays a card, has no line and is never "likely". A card names the axis or axes it runs along, where it has one:
"this is the Church against the old faith". That is what lets a reader join a hunger here and an arrest there into one story.

The axis is worked out when asked, from who the sides are: their house, whether one acts from a Church seat, their faith, their descent. Nothing
is stored and no axis is counted or summed. **Most cards have none**, and then the card says nothing: a bad harvest is over no axis. A hunger caused by a siege takes the axis of the war.

The main ones only. **Bold** can be played now or once the plan's readings land; *italic* waits for something not yet built.

| deck | 1. the old faith against the Church | 2. Einhir politics against Altonian influence | 3. southern Einhir, northern Einhir, Altonians | 4. Valoria against Altonia | 5. the three houses for the throne | 6. the realm against the Church's power |
|---|---|---|---|---|---|---|
| A hunger | | | | | **a siege in their wars** | |
| B succession | | | | | **the empty or disputed throne** | |
| C dues | | | *a levy that falls on the southern Einhir and spares others* | | | *the tithe refused* |
| D governance | | | | | **an oath given back; blood between houses** | |
| E foreign rule | | | | | **a town held or taken; fields lost; a war gone quiet** | **the Church's own soldiers in a town** |
| F religion | *a town of two faiths* | | | | | **the Church asks for ground, or takes it** |
| G rank | | | **the plea of those held lower** | | | |
| H soldiers | | | | | **an army of theirs fed short** | |
| I persecution | *the banned; the forbidden rite; the ruling nobody keeps* | | | | | |

**What is missing, said plainly.**
- **Axis 1** has its cards and none can be played today: all wait. The southern **Wardens**, whom the ruling calls a direct threat to the Church, have no card, though one of them, Edeyja, is in the cast.
- **Axis 2** has no card and no deck. The Restoration can plead and declare, and nothing marks Altonian influence as a thing to be rid of.
- **Axis 3** has one card, for the southern Einhir. Nothing speaks of Altonians as a people among the Einhir.
- **Axis 4** has no card. Altonia's wars are declared on paper with nobody sent, and its sealed letter is a secret by design (`30_deck_states.md`, deck E). *Terms sought* leaves out wars never fought.
- **Axis 6** has two cards, the Church's asking and its taking. Its bid to rule, which the ruling says begins to grow, has none.

**Where each body stands** on each axis is ruled in `ED-IN-0611` and is to be declared in the game by another session; a card reads its axis from there. Checked against it on 30 December: no card contradicts it. The Church's cards rest on the faith and on its own power, the two axes it has a side on.

These gaps are named here and not filled: filling them is content, and wants its own word from Jordan. Whether a card can always tell faith and descent from the record was not checked.

---

## 6. Urgency, and what neglect costs

### 6.1 Urgency is a deadline

Urgency is read from rules that run out a time. All but one of them run in the game today. The one this design adds is the superior's count
(6.2), and it is named as that wherever it appears. Urgency is never read from how long a trouble has stood: every war opens in the first season
and stays open, so age would make every war as urgent as it can be for ever (page `40_`, 4.8).

**The figure** (a guess, one rule). The deadline falls this season or next: 1. In two seasons: a half. In three: a third. Further off, or no
deadline: 0. It stays at 1 until what was warned of has happened or the superior has been asked; then it ends. The holder reckons it from the
season the card gave and their own latest news of the place.

| deadline | runs out | where | decks |
|---|---|---|---|
| a hungry crowd that asked and was ignored a full season may rise | the season after the ignored one | `queries/world_q.py:10031` | A, G |
| a hungry crowd's health falls; under the lowest floor it loses a quarter of its heads a season | at the rate it fell last season | `loop/matter.py:1259`, `:1272`; `data/fixtures.py:798` | A |
| the first valid claim takes an empty chair; later claims are refused | this season | `loop/effects_governance.py:195` | B, for those with a title |
| an order's last day passes | its own date | `verb_table.yaml`, `stage_open` | C, for the one ordered |
| a superior is asked whether to recall one who has not obeyed | three seasons | `data/fixtures.py:1620`; `world_q.py::recalls` | C, for the refuser |
| a case on a docket lapses | four seasons | `data/fixtures.py:1481` | D, for the judge |
| soldiers in a town take it | not a rule: 9 of 16 the season they came, 4 the next, 3 the one after (counted, page `40_`) | | E: told as "this season" |
| a besieging army that cannot be fed goes home | not measured | `loop/matter.py:555` | E, for the besieger |
| **added by this design:** a superior is asked about a lord or officer under whom a trouble has stood with nothing useful done | three seasons, the recall's own number | 6.2; not in the game today | A, D, G, for the 28 posts somebody can strip |
| a sworn service runs out | four seasons after it was sworn | `data/fixtures.py:1412` | H: a date |

**Where there is no deadline, it is not urgent, and the card says nothing about time.** That holds for: a failing holder (grave, not urgent); the
one who may fill an empty chair; the lord who levies; the Church's reach, which rises about five a season whatever anyone does; a war for merely
standing; everything in persecution; and a plea or a risen town under a seat nobody can strip. A sworn service running out is a date nobody
can move until pay exists, so it is told as a date and carries no urgency.

**When it bites, worked out.** The feeling design's change E gives a holder *how dear the post is × urgency × how far the act helps × how
likely it is to work*, and counts whichever is greater of that and the act's ordinary worth. A post is worth 10 to its holder (more, up to 15,
where they love their house). Answering a plea is ordinarily worth 4.5 and each march 6. With the chance of working left out:

| urgency | an act that ends it | an act that eases it | an act that only answers it |
|---|---|---|---|
| 1 (this season or next) | 10: beats a march | 5: beats a plea, loses to any march | 2: loses to both |
| a half (two seasons) | 5: beats a plea, loses to any march | 2.5: loses to both | 1 |
| a third (three seasons) | 3.3: loses to both | 1.7 | 0.7 |

So urgency decides only in the last season or two, and only for an act that ends the trouble, or eases it where no march is on the table. Before
that the remedy weighs what it weighs today. Most remedies are draws, so the true figure is lower by the chance of failing, which nobody can
yet be told (section 2). A holder at war with twenty marches before them is moved by urgency only at 1, for an ending act (7.2).

### 6.2 The threat is real: one road for each deck, and a card prints only what a road carries

Today, leaving a strife alone costs a seat-holder nothing in seven decks of nine (page `40_`, 4.1: 36 hungers and no seat lost to one; 353 pleas, 46
granted). Urgency printed over that would be a bluff. So each deck names **one road** by which neglect reaches the holder, and **a card never
prints a threat no road carries.**

| deck | the road | runs | what the one who must answer loses |
|---|---|---|---|
| A hunger | the superior's question, citing the hunger | added, below | the post, for a lord or officer under a duke |
| B succession | the first valid claim takes the chair | today | the chair, for those with a title. Whoever may fill it loses nothing, and gains |
| C dues | the superior's recall of one who has not obeyed | today, as it is | the refuser's post. The lord who levies loses nothing by this deck; the levied town's plea is deck D |
| D governance | the superior's question, citing the plea left lying | added, below | the post, for a lord or officer under a duke. The King's: Parliament's motion (MOTION, merged) |
| E foreign rule | soldiers take the town | today (16 towns taken in 24 world-seasons, page `40_`) | the land. The named post stays |
| F religion | the Church takes ground, by arms | today | the land; no deadline |
| G rank | the risen town is shut to its lord: no levy, no soldiers, no orders obeyed | today (RISING, merged) | the town's service, until its cause is met |
| H soldiers | the men go home when their term ends | today | the service; a date |
| I persecution | none | | nothing: the deck cannot be read |

**Who can be removed, counted.** `engine/season/offices.yaml` holds 46 seats of the realm.

| | seats | which |
|---|---|---|
| a superior may strip them, and the superior's question can reach them | **28** | 11 province lords; 6 officers of the Crown; 3 of Hafenmark's council; 3 of Varfell's; four cardinals and the Senior Inquisitor, whom the Confessor may strip since MOTION merged |
| the rule names a superior but none qualifies | 4 | the Duchess of Hafenmark and the Duke of Varfell (strippable only by a monarch who holds their duchy, and no duchy is anyone's holding); the two Guild posts (no seat of their faction stands above them) |
| only a carried motion with a second body's assent | 1 | the King (MOTION, merged) |
| nobody | 13 | by Jordan's ruling of 11 October: the Grand Master and the Archbishop's Representative. Also the Confessor, two Riskbreakers, the Restoration's leader, the Queen, the heir, the princess, the Duke of Valorsmark's seat (the King holds it), and the three lordships a duke holds in person |

**So only four people are ever asked the question**: the King as Duke of Valorsmark, the Duchess of Hafenmark, the Duke of Varfell, and the
Confessor over the Church's officers. It never reaches a duke, the King or the Confessor. (Counted in a built world on `main`, 30 December: 28 held
posts of 48.) The realm's four court posts are to be filled in shares by King, Duke and Duchess (`ED-IN-0608`, `ED-IN-0612`, not built); who may strip them then is for that card to say.

**Jordan's October rulings stand beside ruling 10** (the coordinator's decision, Jordan's to correct). On 12 October he ruled that where a
duchy is not the monarch's holding its duke "is the highest authority and would need to resign/strip themselves" (`offices.yaml`, header). Ruling 10 speaks of "their own positions let
alone their faction". For a duke or the Confessor the position is not the post. It is four things, and a card prints only those a
strife can really bring:

| what a duke or duchess stands to lose | the road | runs |
|---|---|---|
| land | soldiers take a town; the Church takes ground | **today**: printed |
| the loyalty of the towns and lords under them | a risen town shut to its lord; a lord who gives back the oath | towns: **today** (RISING, merged): printed. Lords: the act exists today (`release`), and nothing yet ties it to a strife left alone: **not built** (the feeling design's change C), not printed |
| life and liberty | a plot, a rising, an arrest | **not built** as a road from a strife. A plot's motion cannot ripen against a seat nobody may strip. Liberty is lost today only on a lost field, which is the danger of an act and is told as that |
| their house's standing | what the season cost the house's own people (*borne*, `05_factions.md`, section 3) | approved, **not built**: not printed |

**The superior's question.** `world_q.py::recalls` today asks a superior whether to recall someone who has not obeyed that superior's writs for
three seasons. It would also ask when **the superior has heard of a trouble under a subordinate's seat, three seasons have passed since the
superior heard, and the superior has heard of nothing the subordinate did that ends or eases it.** Sooner, if what the card warned of has
happened (the town rose, thinned or was taken) and the superior has heard that. It is counted wholly from the superior's own news, never from
the subordinate's mind: `recalls` already reads only the asker's own ledger. The question cites the strife. The dismissal remains the
superior's choice and can be resisted, as now.

**The cheap answer does not buy time.** Refusing a plea closes the plea and *only answers* the trouble; the count runs on. An act that eases
stops the count once. The same easing act done again, with the trouble's cause still standing and that act the last one done, is *without
effect* and does not stop it again.

**A lord is not punished for what their seat cannot do.** Where no act that ends the trouble is within a lord's rights, a plea to the lord above
that reaches them counts as *eases*. Once a lord has done what their seat allows and that plea has been received, the count stops for them
for good: the trouble now stands before the superior who received it, on the superior's own news.

**Why the superior's question and not the motion.** The other candidate was to widen the motion (MOTION, merged) from "a member of Parliament
against the King" to "anyone the holder has wronged or left unheard, against any post that can be stripped".

| | the superior's question | the widened motion |
|---|---|---|
| where it is | `main`; one reader | `main`; a mover, a day, voters, a count |
| what it adds | no power: the superior may already dismiss | a new power for every petitioner and every crowd |
| which decks | any trouble that sits under a strippable seat: A, D, G, and C as it is | only where somebody pleads: not E, H or an empty chair |
| which seats | the same 28 | the same 28: a motion needs somebody who may strip |
| untried | whether superiors use it for cause: they already dismiss freely (51 in eight worlds, all by the three ducal seats, none citing anything; gauge count, item 9) | whether a crowd counts as one vote, and whether enough voters attend |
| weakness | it rests on four people's will. A superior who gains by an empty chair has a pretext. That is a story, and it is a risk | it removes the superior's part, and with it that story |

The superior's question is chosen: it is smaller, and it reaches more decks. The motion stays as built, for the King only.

**How it climbs to a house.** A house never acts and never loses anything of its own. It loses what its people lose: a post emptied and filled
from outside, land taken, hands gone.

### 6.3 Risk: the danger of trying must land first

Ruling 10 says "as fast *and as well* as possible". If urgency lands before the danger of an act is weighed, everybody hurries and nobody
hesitates: of twelve risings that came to a draw, ten failed on the risers' own bodies (page `40_`, counted), and today nothing counts that against
rising. The feeling design prices the danger (change E, "by trying"); strife hands it the acts table of section 2. **It lands with or before
urgency, never after.** A person can be told their chance of failing today for a rising only. So until a commander can be told his, **urgency is
not applied to a march**: it stays at the worth it has now.

**This bites hardest on hunger.** Every hunger in the runs is said to be caused by war cutting the road. So at first urgency presses only what
is not a march: terms, a year's relief, a mend, a plea upward. Of the march it says only that nobody can tell how it would go.

---

## 7. What an open strife opens, and what it closes

Ruling 10 allows both. Both are told to the person with the reason.

### 7.1 Openings: two

| opening | who | acts | reason told |
|---|---|---|---|
| **those near** | a named person who has heard of the card and is bound to it by a tie (section 8) | ask on the town's or the person's behalf | "Your sworn lord's town is hungry" |
| **the lord of a town that has risen or turned** | the seat the town is against | make good to the town; grant what was asked; dismiss the officer complained of; or put it down | "The town has turned against you over what was done in spring" |

Everything else a strife needs is open already: a seat's pleas, cases and empty posts are before it today, and are only *marked* as
belonging to the strife (section 8). Speaking at a hearing is open to anyone once one is called. Dropped from those near: offering terms (nobody
chose it in the trial); arguing in the open (religion has too few cases to tell); and sending what one has (nobody feeds a town by hand).
Those who gain by a strife are named on its card and are offered nothing new: the acts they would use are before them already.

### 7.2 Closings: one, in its lean form, and only if the test asks for it

The world already refuses most of what one might think to close: nothing crosses a siege wall, a banned person cannot be seated, a prisoner
commands nothing (the gating trace of 30 December lists each with its line). No closing is added there.

**The one case measured.** A holder at war is offered some twenty separate marches in a turn, one for each enemy town in reach, each worth 6 to
anybody. A remedy for a town of their own, at half urgency, is worth 5 to a duke cool toward his house (6.1). In the feeling design's trial the
Duchess of Hafenmark acted for her towns and the Duke of Varfell never did. (That trial's remedy was sending grain, which the rulings of section
2 make unnecessary; the arithmetic is the same for any remedy.)

| | recommended: the lean form | the fuller form, not recommended |
|---|---|---|
| what | **while a holder is looked to by a strife whose deadline falls this season or next, and some field bears on that strife, each war puts before them one field, the nearest to their own land, and every field that bears on a strife of theirs**: the army that cuts the town's road, soldiers in the town, enemy soldiers on their own land. If no field bears on the strife, nothing is closed | only the fields that bear on a strife of theirs; every other enemy town waits |
| told | "Not before you while Halvarshelm starves: marches on Grauwald, Oastad and two more." | the same sentence |
| how | in what the war stamps on that holder's question (`world_q.py:11298`, `fields_in_reach`). No answer row is touched | the same place |
| risk | a march at 6 still beats an easing act at 5: it may change little | a holder at war on two fronts is held to the home front |

It ends the moment the holder does something that ends or eases the strife, or the strife ends, or its deadline passes. A march asked for in a
plea is untouched. It would bind the player's character as it binds everyone, with the sentence shown. **It is built last, and only if the
events test shows relief is still drowned** (`33_build_order.md`).

**Not closed, each considered.** Leaving a town shut in by siege: it would trap people who then starve. Filling a chair while two claim it: seating
is the only thing that ends that strife. Levying a hungry town that still has grain: the world allows it, and it is exactly the wrong that deck C
is about. Marching unfed soldiers onward: that order is what a mutiny answers. **No act that ends a strife is ever closed.**

**Traps, for whoever builds it.** A verb stays narrowed only while *every* row that answers it narrows. So no new row may name `confer`,
`oblige`, `convene`, `surrender` or `warrant` unless it narrows too, or that verb opens everywhere. A narrowing row on a verb nothing else answers
(`pardon`) would stop every ordinary use of it. `narrows` does nothing for `march`, which a plea also answers; hence the stamp. A row with no
`steps` adds 4.5 steps; the near row takes `steps: 0` and names its tie. Each new row needs its sentence in `telling.yaml`.

---

## 8. Who is drawn in

| who | by what | what they are handed | built |
|---|---|---|---|
| **the seat that must answer**, and each side | *charge* (it is under their seat) or *self* (they are a side) | the whole hand-over of section 2: urgency, stake, acts, dangers | in the first landing |
| **those near** | every tie that holds: kin, friend, sworn, home | the strife, the ties, and the one act of 7.1. No urgency | after, if it passes its test |
| **other offices** | *charge*: a matter the seat already has is part of the strife | that matter, marked. No urgency | after, if it passes its test |

**The seat that must answer.** One seat for each right, the nearest first: the province's before the duchy's, the duchy's before the realm's. That
is the brake on urgency piling at the top. Where a side is a house, the people asked are its leader and those of its officers whose seat the
matter touches.

**Those near.** A named person who has heard of a standing card, is not looked to by it, and is bound to one of those looked to at the card's own
place, or to the place. **Every tie that holds is named, in no order.** The feeling design weighs them (its change A: the largest counts, never a
sum), and a person bound to two strifes chooses between them: "they are choosing whom to fail". *Sworn* means sworn to the very seat the card looks
to. A card of a whole province or of the realm draws in those near the towns it counts, not everyone under it: a quarter to a third of named people
belong to a house at war. Telling is left out of what they are offered: in the trial it was two thirds of the answers and added no other act.

**Other offices.** Jordan's words are "characters and offices". A seat adds no row of acts. **A matter the seat could already take up today, a
plea before it, a post it may fill, a case on its docket, somebody it holds, is marked as part of the strife** when taking it up is on the deck's
list of acts that help. A mark does two things: the question says why the matter counts ("Halvarshelm's plea, which names the siege"), and it
carries the tie *charge*, which the feeling design prices. It adds no act and no weight of ours. A plea is marked only for the deck's own acts
and **never for a march**. A seat with no such matter gets nothing. The mark goes with the seat and is lost with it.

**The acts that help, by deck.**

| deck | the seat's right | ends it | eases it | only answers it |
|---|---|---|---|---|
| A hunger | grant the town's one remedy | the remedy for its cause, below | terms offered and not yet taken; a plea upward that is received, where the seat has no ending act | hear the plea; call a council |
| B succession | fill the seat; hear the claims | fill it; claim it | hear the claims | ask |
| C dues | issue the levy; hear the plea | obey; dismiss the refuser; grant a year's relief | give back; send the men home | refuse; ask |
| D governance | hear; judge; dismiss | grant the plea; judge the case | dismiss the officer complained of; make good to the town | refuse the plea; call a council |
| E foreign rule | command soldiers; make terms | drive them out; a peace accepted; give the town up | offer terms | ask; challenge |
| F religion | grant ground; judge | grant; judge; the Church withdraws | terms | argue; ask |
| G rank | hear; grant; pardon | meet the cause; grant what was asked | dismiss the officer | put it down; call a council |
| H soldiers | command; feed | send them home; feed them | | order them onward |
| I persecution | judge again; pardon | pardon | hear it again | ask |

(From the gating trace's reading of which act closes which trouble. Decks F, H and I have no trouble row on `main`; their cells are the plan's.)

**Hunger's remedy is its cause, and "cut off by war" is four different things.** The record holds the cause as one of five: cut off by war, a
harbour broken, the harvest failed, short of hands, more mouths than food (`world_q.py`, `hunger_cause`). For the last four the remedy is a mend
or a year with nothing taken. "Cut off by war" does not say by whom or how, and the code that decides it knows four ways (`world_q.py`,
`_beyond_towns`). **One small reading is added: which.**

| the town is cut off because | the remedy | who gains, named on the card |
|---|---|---|
| a siege stands on it | lift the siege, make terms, or give the town up | the besieger |
| another house's army sits in it | drive it out, or make terms | the occupier |
| a field was fought in its territory this season or last, by anyone | **keep armies off that ground.** A battle to relieve the town is another field, and shuts it for two seasons more | nobody is named |
| land of a house its lord is at war with lies between it and food | peace with that house | nobody is named |

**Who can do which.** Marching and giving a town up belong to seats that command soldiers: the King, the three ducal seats, the Royal Marshal,
the Guard Captain, Hafenmark's Military Commander, Varfell's Military Jarl, the Grand Master, the Cardinal of Justice, the Senior Inquisitor and two Riskbreakers
(`offices.yaml`, the right `dispatch`). **A province lord's seat cannot march or yield a town.** It may judge, call a council, grant relief and
offer terms. So for a town cut off by war a province lord's fitting acts are terms, where there is a besieger or occupier to treat with, and a
plea to the lord above. Three of the eleven province lords also hold a war office and can march by it. For the others the rule of 6.2 applies:
with no ending act of their own, a plea upward that is received eases the trouble and passes it up.

**Those who gain are named, and no more.** Page `40_` found the design looked only to those who must answer. The card now names who is better off
while the strife lasts, where the record shows it: the besieger or occupier (A, E); whoever may fill an empty chair, and a regent while the heir
is a child (B); the superior who may dismiss and fill again (D); the Church where it claims ground (F). They get no hand-over of their own.
*Whose granary is full* is reread by this: a full store beside a starving town means the town is cut off from it, so the card names who cuts the
road where the record shows it, and not the barn's holder as the one to blame.

**Crowds get nothing new.** They already ask, leave or rise. What changes for them is the feeling design's: the danger of rising is counted.

**What a trial showed, and why the near row waits.** On 30 December one season was played from the fourth season of three worlds, with a
stand-in that put a hungry or occupied town before 32 people bound to it. Their acts on that town, telling left out, went from 1 to 16 (3, 2
and 11 by world: a sign, not a measure). People of no tie, asked the same, did 20. So putting a strife before people moves some of them, and at
that date a tie moved nobody, because a prompt weighed the same for everyone. The feeling design has since given ties a worth. **If those near
still answer no more than strangers once it is built, the near row is cut** (`33_build_order.md`). The stand-in reached 18 to 28 named people in
100, where the plan allows 10; *sworn* has been narrowed since and the count not retaken.

---

## 9. Several at once

Strifes are never added up, and nothing freezes. Each open strife a person has heard of is handed over separately, and **the holder chooses**
among them as among everything else. In an average season 21 of 33 seat-holders had no hungry or occupied town under them, six or seven had three
or more, and one had eleven (page `40_`, 4.8). For that last holder the nearest-seat rule passes most of them to lords below, and the closing of
7.2, if built, never takes away a field that bears on any strife of theirs.

They meet in three more ways. **They share a card** (section 3). **One grows out of another**, and the page says so: "succession; has turned to a
broken oath". **Three different troubles in one place** play one card that names them all and looks to the lord above as well (the plan's
*failing town*).

---

## 10. What the player sees

One entry for each strife their character has heard of, and one line for each reading that is not quiet. Every clause is a named state.
*An illustration: the people and the town are the data's; the siege is invented.*

> **Hunger at Halvarshelm, since spring. War has cut its road: Varfell's army sits before it.** Its people asked their lord in summer and had
> no answer; they may rise by winter.
> **Uta Falkenrath, Lord of Halvarshelm, must answer. Her lordship is at stake:** the Duchess of Hafenmark will be asked about her once the
> Duchess hears that winter came and nothing was done.
> Her seat cannot march or give the town up. She can offer the besiegers terms, which would end it if they are taken. She can plead to the
> Duchess, who can march; nobody can say how a march would go.
> The Duke of Varfell gains: it is his siege.
> You are sworn to Uta Falkenrath, and Halvarshelm is your home. You might ask her on the town's behalf.
>
> *Pleas left unanswered at Saltbrück: likely.* The town asked in spring and has had no answer.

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
**Not planned again:** claiming, regency and estates (built); telling those who may fill a post (the plan's card JOINING).

---

## 12. The rulings this touches

| ruling | |
|---|---|
| Jordan's ten (`00_BRIEF.md`) | 1 to 3: decks, shared cards, several at once (sections 1, 3, 9). 4: the lean on characters and offices (8). 5 to 7: states, lines, cards (3, 5; `30_`). 8: legibility is the main test (`33_`). 9: the gauge (4). 10: urgency, the stake, one closing (6, 7) |
| `ED-WR-0122` | **Amended.** A trouble still opens only on an event, but the event may be a slow state passing its line, or the same thing happening again at one place; a single new burden still plays nothing |
| `ED-WR-0124` | **Kept.** Every hand-over is made from the person's own news, and ends when they learn it is over |
| `ED-IN-0352`, ruling 3 | **Kept** for every draw, obstacle and chance: none is touched. **Overruled in one place by ruling 10, if it is built:** the closing of 7.2 takes marches off one holder's table for a time |
| `ED-IN-0606` (feeling and choosing) | **Relied on.** It prices ties, the stake and the danger. This page makes no table of any |
| Jordan's rulings of 11 and 12 October (who may be stripped; `offices.yaml`, header) | **Kept.** A duke, the King and the Confessor cannot be removed by the superior's question. The cardinals and the Senior Inquisitor can, since MOTION. What they stand to lose is in 6.2 |
| `ED-IN-0607`, the six axes | **Used**: a card names the axis it runs along; two axes have no card (5.1) |
| Jordan, 30 December, on the Church and the Restoration | **Kept**: a standing opposition; the decks read how sharp it is (section 4) |
| `ED-SE-0097`, `0098`, `0109` (how a town is fed; what a hungry town asks) | **Kept.** Nobody sends grain; hunger's remedy is its cause |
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

- **The superior's count.** It is a rule this design adds, and it is the only deadline a plea has. Without it pleas are never urgent. It reaches
  28 posts and is asked of four people.
- **Whether superiors will use the question for cause.** The three ducal seats already dismiss freely and cite nothing. The events test counts it.
- **Whether a plea upward should discharge a lord for good.** It keeps the road from punishing a seat for what it cannot do. It may also let
  a lord who could offer terms pass the trouble up too cheaply.
- **Liberty.** Being taken on a lost field has no worth in the feeling design yet.
- **Which way a town is cut off.** The reading is new. A field fought by anyone shuts a town for two seasons, so a relief march can worsen the
  hunger it was meant to end; whether a commander can know that beforehand was not checked.
- **The closing.** It was measured in one trial, on two holders. In its lean form a march still outweighs an easing act, so it may do little.
- **Urgency's figure.** A guess; the feeling design's trial used a stand-in. By the worked table it decides only in the last season or two.
- **Whether what a trouble is over can usually be read.** It rests on acts recording what prompted them (card WORDS).
- **The gauge on another map, and from hearsay.** Place alone does nearly as well here, and the bands were counted on the true state of the world.
- **How many are near, and how many offices are marked**, once every deck is counted. Not retaken since *sworn* was narrowed.
- **What turns a town.** The count shows that it happens, not which deeds did it. If one kind of deed does nearly all of it, the card is that deed's.
- **Hungers that the feeding rule should have ended.** In 17 of 54 hungers a lord over the town had grain to spare, and in 12 a traveller got into
  the town while it starved (counted, 30 December). By `ED-SE-0098` such a town should have eaten. Another session is looking into it. Until it
  is settled, hunger's counts here may partly measure a fault and not the game.

---

## 14. What the framework adds, counted

**The first landing** is the card's sentence, the deck's name, the two gauges that work, and the superior's question with its hand-over.

| added | how many | where |
|---|---|---|
| fields on a kind of trouble | 4: its deck, its line, its card, its deadline | the plan's one trouble table (card TROUBLES) |
| rows for the decks | 9, each: name, the seat's right, acts that help with their step, signs, warning card, road | `rosters.yaml` |
| a mark on a card | 1: warning or not | `deck/strife.yaml` (card STRIFE DECK) |
| a word on an act's outcome | 1: what it takes from the doer (body, liberty, post, land) | `verb_table.yaml` |
| a reader widened | 1: the superior's question | `world_q.py::recalls` |
| new cards | 2: *The town turns*; *The banned* (waits) | |
| worked out when asked, never stored | 8: the axis; a person's own reading of troubles; what a trouble is over; which way a hungry town is cut off; the reading of the two gauges; the deadline; the seat; the stake | |

**After it, each only if it passes its test** (rulings 4 and 5 ask for them):

| added | how many | where |
|---|---|---|
| answer rows | 2: those near; the lord of a town that has risen or turned | `rosters.yaml: occasion_answers` |
| the mark on a seat's existing matter | 1 reading | worked out when asked |
| a stamp narrowed | 1, last and only if the events test asks: the fields before a pressed holder | `world_q.py`, `fields_in_reach` |

**Taken out of the earlier form of this design:** the four stages; "one season sooner" for a trouble over an open strife; the fixed order of ties
and "one part, in one strife"; for those near, three deck acts, the offer of terms and sending; each deck's list of private cards and the rule
that ordered them; the answer row and the weight for offices; a part for those who gain; the lesser hunger's own line; the one-season wait on a
town entered and on an empty chair. It makes no table of ties, fear or worth: those are the feeling design's.
