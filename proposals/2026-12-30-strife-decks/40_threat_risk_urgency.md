# Strife put to three questions: what is threatened, how risky, how urgent

## Status: REFERENCE. An interrogation of an earlier form of the design, which answers it in `31_framework.md`. Lane WR.

Jordan asked for the present design of strife to be interrogated "against ideas of urgency, threat and risk for characters/factions/settlements".
This page is that interrogation. It changes nothing. It reads the design in this folder (`30_` to `33_`), the companion design of how people feel
and choose (branch `claude/character-feeling`), the running code, and recorded runs of the game.

**Three words, kept apart throughout.**
- **Threat**: what stands to be lost, by whom, and who or what threatens it.
- **Risk**: how likely the loss is, *and* what acting against it puts at stake.
- **Urgency**: how fast the time to act runs out, and what one more season of waiting loses.

**The runs.** Four worlds (seeds 0 to 3), six seasons each when counted: 24 world-seasons, everyone acting, on `main`. They were still running;
four more worlds had not begun. Where an older count is used (three worlds of eight seasons, from `30_deck_states.md`) it is named.
"Counted" below means counted by script in these runs. "Read in code" means the line was opened and nothing was run.
"Companion trace" means another reader's code trace of what neglect does today, used here and not re-opened line by line.
In every count a lord's guard (stored as a crowd, sworn to a seat) is left out of "townspeople".

---

## 1. Summary

1. **The design has no urgency in it.** Pages `30_` to `33_` were written before Jordan's ruling that strife must carry urgency (ruling 10), and
   `01_PROPOSAL.md` says so. No card says what is at stake, by when, or what answering it would cost. Two of its own rules pull the other way:
   many states must *stand* a season or two before their card is played, and a trouble left alone never gets a second card. As written, a
   neglected strife goes quiet.
2. **In the running game, leaving a strife alone costs a seat-holder nothing in seven of the nine decks.** Counted: 36 hungers, and no seat
   was lost because of one. 353 pleas filed; 46 grants and one refusal; the rest left lying. 21 officers dismissed, none with any
   recorded cause in a trouble under their seat. So "handle it, or your position is in danger" would today be a bluff, and both the game's people
   and a player would soon learn it. The two exceptions: a town held by another lord's soldiers (it is taken), and an empty chair (the
   first valid claim takes it).
3. **Threats are real for towns and almost never climb.** A town starves, is levied, rises, is taken. Its lord keeps the seat through all
   of it. A great house loses only land, and only to soldiers. Nothing carries a town's loss up to the lord, or a lord's failure up to
   the house.
4. **Real clocks exist in the code, and no card tells them.** A crowd with nothing to eat loses a third or more of its health in a season. A crowd that
   has asked and been ignored a season may rise. The first claim takes an empty chair. A case lapses after four seasons. A soldier's
   service ends four seasons after it was sworn. Urgency should be read from these, and from nothing else: where the game has no clock,
   a card should not pretend to one.
5. **Where it is urgent, the card comes too late.** Nine of sixteen towns were taken in the same season the soldiers arrived; the card
   for an occupied town waits one season. In the older runs the one head of a house who died had her chair claimed the same season; the card for
   an empty chair waits one season.
6. **The danger of acting is not weighed at all.** A person choosing weighs an act by its chance of *doing something*, and
   that counts the chance of failing and being hurt the same as the chance of succeeding. Of twelve risings that came to a draw, ten failed, and the failure
   fell on the risers. If urgency is added as extra weight before danger is weighed, everybody hurries and nobody hesitates.
7. **Nobody in the design gains from a strife.** In the game several people do: the besieger whose siege is the hunger, the holder of
   the full barn, the lord who may fill an empty chair, the regent while the heir is a child. The design looks only to those who must
   answer.
8. **Urgency would pile onto a few seats.** In an average season 21 of 33 seat-holders had no hungry or occupied town under them; six
   or seven had three or more; one had eleven. And every war opens in the first season and stays open, so "how long it has stood" would
   make every war as urgent as it can be, for ever.
9. **The best material is where interests clash**, and the design is nearly silent on it. Section 5 lists eight.

**What holds.** The refusal of a single strife score. Lines read from the record, so "since when" is free. The rule that a line passed in
the same season in every world is a date and not news, which is exactly the test urgency needs. One seat for each right, the nearest first.
Nobody moved by what they have not heard. The card *Whose granary is full*, the one card that names who could end the trouble.

**What I would do, as little as possible.** (a) Let a card say three more things, each read from the record: what is at stake, how many
seasons until the next thing the rules already do, and what the answer would cost. (b) Make one loss real for the seat: let a lord's
superior be asked about a trouble that has stood under that lord with nothing done. (c) Play the cards for a taken town and an empty
chair when the thing happens, not a season after. (d) Do not switch urgency on before the danger of an act is weighed. Detail in section 7.
None of section 7 has been put to a critic.

---

## 2. Nine decks by three holders

Each cell: what is threatened; what happens today if nobody acts; and the clock. **Real** means the code runs out a time. **A date** means it
comes round whatever anyone does. **None** means waiting costs nothing that the game reads. The decks' letters are the design's.

| deck | a character | a faction (through its people and posts) | a settlement |
|---|---|---|---|
| **A. Subsistence** | A resident with a name does not eat from the town's store, so does not starve; sickness is likelier there. The lord: nothing of his own. **None.** | The town's hands and yield; a building worn if it rises; the townspeople, who leave (18 of 41 crowds had gone). **Real, and unseen above the town.** | Health (a third or more in a season with nothing), then heads, then the crowd. May rise after one ignored season. **Real: a crowd left, in these runs, before any died.** |
| **B. Succession** | An ageing holder: life, and what follows. Grave, **not urgent**. A claimant: the chair, and the first valid claim takes it. **Real, and over within the season.** Whoever may fill it: nothing. | The seat's powers lie idle while it is empty. Nothing else is read. **None.** | Not read. Who answers its pleas while the chair is empty was not checked. |
| **C. Dues** | The one ordered to collect: the order has a last day (**real**). One who refuses risks recall after three seasons of disobedience. The lord who levies: nothing. | Goes without what was withheld (320 times; no dismissal followed). **None.** | Grain and hands taken, so nearer to hunger. **None of its own.** |
| **D. Governance** | The holder asked: the asker thinks worse of them, and that is all. The asker: nothing to lose and little to gain. A judge: the case lapses after four seasons. **None.** | Nothing. (On a branch: the King alone can be moved against by members of Parliament he has wronged or not heard.) | Its plea lies unanswered. Only a hungry crowd may then rise, once. **None.** |
| **E. Foreign rule** | The town's lord loses the town and keeps title and post. A captive keeps the post and cannot act (8 taken). **Real.** | Land: the one loss that reaches a house, and the one its ambitions and the game's endings read. **Real.** | Taken (16), razed (4), or cut off and hungry. **Real and fast: 9 of 16 in the season the soldiers came.** |
| **F. Religion** | One sentenced by a Church court is restrained. An officer under sentence keeps the seat. **None.** | The Church's reach rises about five a season whatever anyone does. The ruling that its head may claim land from 60 is read by nothing in play. **A date.** | Nothing can be read yet (divided towns wait on other work). |
| **G. Rank** | The lord: nothing. | One building worn. On a branch, the risen town gives nothing until its cause has been gone two seasons, so where the cause passes by itself, waiting ends it. **None for the lord.** | For the crowd the danger is in acting: 10 of 12 risings that came to a draw failed, on the risers' own bodies. **None from waiting.** |
| **H. Soldiers** | A commander loses the service when the oath's term runs out, four seasons on. Nothing renews it (178 lapsed). **A date.** | Loses the service; an army that cannot be fed lifts its siege. **A date, until pay exists.** | The town the soldiers came from is short of hands. Not read. |
| **I. Persecution** | One banned cannot be given a post or claim one there; one detained cannot act. A real loss with **no clock**. | Nothing. | Nothing. The deck cannot be played today. |

---

## 3. The strongest case for the present form

1. **Urgency belongs to the world, not to a card.** The design's rule is that every clause on the page is a named state and its number,
   with no total, no meter and no level of strife. An urgency figure would be exactly the invented number that rule forbids. Where the
   world has a clock the card need only say it; where it has none, silence is the honest thing.
2. **It refuses the automatic graver card on purpose.** A second, graver card for a trouble merely because it was ignored is a written
   chain, and written chains were refused. It is also how a game starts leaning toward revolt.
3. **Raising a weight has gone wrong here twice.** The mark of 17 December changed almost nothing. A grievance could not be weighed like
   ordinary business and ships at less than half that weight (`engine/season/rosters.yaml:5854`). The design's own trial found that
   being bound to a strife moved people no more than strangers. Adding an urgency weight to a tie that carries no weight yet would be the same mistake a third time.
4. **It already holds the raw material.** Every line is read from the record, so "since when" and "how long" cost nothing. An urgency
   read as time is one more reading over what is there.
5. **Its limits are the right ones.** One part for each person, one seat for each right, a ceiling on open cards. These are what stop
   everything from being urgent at once.
6. **It says what would kill it**, and gives the run.

This case is good, and most of it survives below. What does not survive is the conclusion that nothing need be said about time, stake or
cost. The design is silent on them because it predates the ruling, not because silence was argued for.

---

## 4. The worst gaps, in order

### 4.1 Neglect costs the seat nothing, so urgency would be a bluff

Jordan's ruling 10: seat-holders "are typically compelled to handle it as fast and as well as possible lest their own positions let alone
their faction be jeopardized". In the running game a post is lost in four ways only (companion trace): death, a superior's dismissal, a motion (on a
branch), and somebody taking the land (which moves the town and not the named post). None of them is set off by a strife left alone.

| observed | where |
|---|---|
| 36 hungers. Three lordships over a hungry town changed hands while it lasted: two by a superior's dismissal with no recorded prompt, one when its holder was moved to another seat. Nothing on the record ties any of them to the hunger, and no rule in the code would | counted; read in code |
| 21 dismissals, 59 more resisted; none carried a plea or any recorded prompt; 13 by the King, 5 by the Duchess of Hafenmark, 3 by one other | counted |
| 353 pleas filed; 46 grants, 1 refusal; the rest unanswered | counted |
| 320 orders withheld, 10 levies shirked; no dismissal followed any | counted |
| An ignored plea lowers what the one asker thinks of the lord; nothing else reads it | read in code, `engine/season/rosters.yaml:6785`; companion trace |
| A riot wears one building of the place, or its failure the rioters' own health; nothing is written about the lord | read in code, `engine/season/loop/effects_economy.py:188` |
| A named person does not eat from a town's store, so hunger does not starve a lord | read in code, `engine/season/loop/matter.py:1108` and `:1313` |
| About two posts in five have nobody who may strip them | companion trace (18 of 46 rows of `offices.yaml`) |

By deck, for the seat-holder: the threat is real in **E** (the town is taken) and for claimants in **B**. It is a bluff in **A, C, D, G
and I**. In **F** and **H** it is a date nobody can move. A design that prints urgency over those seven would teach everyone to ignore it.

### 4.2 The design cannot say what is at stake, by when, or at what cost

The two design sessions agreed a split, as it was given to me: the other session prices how much a thing is worth to a person; strife
hands over which strife it is, its urgency as the person was told it, the seat that must answer, what is at stake, and the acts that would
help. The present pages hand over the first, the third and the fifth. They have nothing for urgency or for stake.

- The player's line in `31_framework.md`, section 8, ends "The Duchess is looked to." It does not say what she loses.
- "A hunger plays one card, never a second for having lasted" (`30_deck_states.md`, state A2; `32_cards_and_earlier_documents.md`,
  section 2.1). After its one card, a trouble that worsens tells nobody.
- The four stages (signs, opening, contest, settling) are "printed for the player and read by nothing in play". A stage is not urgency: a
  strife at *signs* can be a season from disaster, and one at *contest* can stand for years.
- "A new trouble over an open strife is played one season sooner" hastens the *news* of a second trouble. It does not make waiting cost
  anything.

### 4.3 Clocks that run today and are told to nobody

Each of these is a rule the code already applies. Each could be told as "so many seasons until".

| clock | length | where |
|---|---|---|
| A hungry crowd's health falls each short season | counted: the median crowd stood at 700 of 1,000 after one season; the worst went from 975 to 100 in two | `engine/season/loop/matter.py:1259` |
| Under the lowest floor a crowd loses a quarter of its heads a season, and dies at the last | set at 250 in 1,000 | `engine/season/loop/matter.py:1272`; `engine/season/data/fixtures.py:798` |
| A crowd that asked and was ignored a full season may rise, once for each hunger | one season | `engine/season/queries/world_q.py:10031` |
| Hungry townspeople leave | counted: 18 of 41 crowds had left by the end of their town's hunger; none died | counted |
| The first valid claim takes an empty chair; later ones are refused; the loser keeps a grudge | within the season | `engine/season/loop/effects_governance.py:195` and `:228` |
| A case waiting on a docket lapses | four seasons | `engine/season/data/fixtures.py:1481` |
| A superior is asked whether to recall one who has not obeyed | three seasons | `engine/season/data/fixtures.py:1620`; `engine/season/queries/world_q.py:7223` |
| A sworn service runs out | four seasons | `engine/season/data/fixtures.py:1412` |
| Soldiers in a town take it | counted: 9 of 16 in the season they arrived, 4 the next, 3 the one after | counted |
| A besieging army that cannot be fed goes home | not measured | companion trace (`engine/season/loop/matter.py:555`) |

### 4.4 Where it is urgent, the card arrives after the moment

- **A town held by soldiers.** The line for *Under another's banner* is "stood one season" (`30_deck_states.md`, E1). Nine of sixteen
  takings came in the season the occupation began (counted). For most towns the card would announce a danger already past.
- **An empty chair.** *The vacant chair* waits one season (B2). The first valid claim takes the seat at once (read in code). In the older
  runs the one head of a house who died was replaced the same season. The design names this gap itself: a chair filled in the season it
  fell empty plays no public card. So the urgent part of a succession falls wholly before any card.
- **A lesser hunger.** A town under half short is announced after two seasons (A2). Its people's health has been falling the whole time.
- **Five decks give no warning at all**: foreign rule, religion, rank, soldiers and persecution have an empty "warning" cell in
  `01_PROPOSAL.md`, section 2. Jordan's ruling 9 asks that the categories "indicate likelihoods of what kind of strifes are developing".
  Readings that would serve as warnings exist for three of them and are unused: a crowd that has asked and been ignored
  (`engine/season/queries/world_q.py:10031`), a service whose term has one season left (`engine/season/data/fixtures.py:1412`), and
  soldiers marching on a town (a march declared and an army arrived are separate events on the record; how often a season lies between
  them was not counted).

### 4.5 The danger of acting is not weighed, and in one place it is weighed backwards

- A person's lean toward a contested act is multiplied by their believed chance of every outcome *that writes something*
  (`engine/season/decision/choose.py:315` and `:362`). For an act whose failure writes the actor's own loss, that includes the chance of
  being hurt. A second reading that leaves failure out exists for what a player is shown, and a note there says the chooser was left as
  it is because changing it "would move twelve verbs' choices" (`engine/season/decision/choose.py:403`).
- Counted: 18 risings were tried. Two succeeded, ten failed on the risers' own bodies, six were refused. All four by townspeople failed.
- The companion design says plainly that fear of what follows and shame before witnesses are left out, and that attitude to risk
  (`ED-IN-0304`) is ruled and absent (`03_design.md` on `claude/character-feeling`, section 7).
- The strife design offers those near a strife only harmless acts: ask, offer terms, send, speak, argue. That keeps it from leaning
  toward revolt. It also means the deck never puts a hard choice before anyone.

Ruling 10 says "as fast *and as well* as possible". Without a cost for doing it badly, only "fast" can mean anything.

### 4.6 A threat does not climb

The design carries *news* upward: two hungry towns make *The hungry province*, most of a province held makes *A province held*. Loss does
not follow the news.

| rung | what happens | where |
|---|---|---|
| town to its lord | stops. The lord loses a building's yield at most | 4.1 |
| lord to the lord above | stops, unless the lord disobeyed the superior's own orders for three seasons | `engine/season/queries/world_q.py:7223` |
| lord to the house | stops, except for land taken by soldiers | companion trace (`engine/season/loop/effects_information.py:1886`) |
| house to its ambitions | only land is read, by the endings of the game | `engine/season/queries/world_q.py:5359` |

The companion design proposes a reading that would let loss reach a house: *borne*, what a season cost a house's own people, whoever did
it (`05_factions.md`, section 3). It says itself that this was not worked out in any run. `30_deck_states.md` holds it in reserve and no
card waits for it.

### 4.7 Nobody gains

Each card looks to the holder who must answer and to the sides. None asks who is better off while the strife lasts.

| who gains | how it is seen |
|---|---|
| the besieger | every one of 40 hungers in the older runs gave the cause "cut off by war"; here 14 of 36 hungry towns were also occupied at the time (counted). `surrender` is offered to a lord exactly when "a town of theirs was shut in and hungry" (`engine/season/rosters.yaml:5825`) |
| the holder of the full barn | the design's own state A6 |
| whoever may fill an empty chair | 21 dismissals by three people. Of the three lordships that changed hands over a hungry town, two were emptied and filled again in one season by the same superior (counted) |
| the regent | a sitting regent blocks the child's claim (read in `20_states_people_houses_offices.md`; not opened) |
| the one who levies | 30 takings; 6 places levied in two or more seasons (counted) |

The person looked to is often not the person who can end it. A hunger caused by a siege is ended by whoever leads the war, and the card
looks to the town's lord.

### 4.8 If urgency is read from how long a thing has stood, everything at the top is urgent at once

- 31 wars were declared and 4 had closed; none by an accepted peace (counted). In the older runs six or seven wars opened in the first
  season of every world.
- Per season, on average: 33 seat-holders; 21 with no hungry or occupied town under them; 6 or 7 with three or more; the most for one
  holder, eleven (counted; wars are left out because they have no place).
- So urgency falls almost wholly on the King's seat and the ducal seats. If it also gated what a seat may do, as ruling 10 allows, those
  are the seats it would freeze.

The design's rule of one seat for each right, the nearest first (province before duchy before realm), is the right brake and should stay.

### 4.9 The strife design ranks ties in an order the other design contradicts

`31_framework.md`, section 5.2, fixes the order "kin · friend · sworn · home", gives a person "one part, in one strife, at a time: the
nearest", and drops *home* first when too many people are reached. The same page says the other session prices ties. That session prices
kin 5, a sworn lord 3, home 3, a place in one's charge 2, a friendship 2, and says of home that when a place is hungry, taxed or burned
"it is the tie that most often beats a lord" (`03_design.md`, sections 1 and 4). An order is a price. The fixed order also decides for a
person *which* strife they attend to, and that is the choice the other design calls the heart of it: "They are choosing whom to fail."

---

## 5. The clashes worth building on

Each uses what exists. What is missing in every case is the card saying so.

1. **Open the gates, or hold.** A town shut in by a siege and hungry. Opening saves its people and loses the house its land. The lord's
   oath says hold; his tie to the place says open. The besieger wants the hunger to last. All three holders pull apart in one act, and
   `surrender` already exists and is offered only then.
2. **Feed one town from another.** The design's office right for hunger is to levy grain "from the fullest store in reach and never from
   the hungry town". That act is what opens the deck of dues in the town levied ("They took from us twice this year"). Whoever ends one
   strife starts the next, and knows it.
3. **The officer they want gone.** A town asks its lord to dismiss an officer. The officer is the lord's sworn man. Dismissals were
   resisted 59 times in 80, so trying and failing is likely and public. If it succeeds, a chair stands empty and succession opens.
4. **Keep the garrison, or send the men home.** Soldiers hold a taken town for the house. Their own town is short of hands. Their
   service ends at a known season. Sending them home gives the town back.
5. **The crowd's own three roads.** Ask, leave, or rise. Asking is free and mostly unanswered. Leaving saves the crowd and takes its hands
   from town and lord (18 of 41 left). Rising mostly fails and falls on them. The lord's interest is that they stay and stay quiet;
   leaving was refused 59 to 69 times a world in the older runs. This is the one holder with a real choice among real dangers today, and
   the design gives crowds "nothing new".
6. **The empty chair.** The lord who may fill it gains by delay or by filling it with his own. The first claimant wins, so those with a
   title must move at once. A regent gains while the heir is a child. The cast already holds the sharpest case: a princess whose
   "own advance could only come through" her brother's death.
7. **The house against its own.** A duke's war is his house's ambition pressed, and it is what cuts the roads that starve towns. The lord
   looked to for the hunger cannot end its cause; only those leading the war can.
8. **Whom to fail.** A person bound to two strifes, a kinsman's and their own town's. Section 4.9: the design now answers for them.

Not yet a clash: the Church's reach. Hafenmark's written aim is to curb it, and nothing anyone does moves the figure.

---

## 6. What to cut

1. **The season's haste** ("a new trouble over an open strife is played one season sooner"). It is the design's only time device and it
   quickens news, not cost. The design itself doubts it feeds on itself, and its test run already has an arm without it. If cards tell
   real clocks, it is not needed.
2. **The fixed order of ties, and "one part, in one strife, the nearest".** Keep the ceiling on how many people are reached. Let the
   person choose among the strifes they are bound to, at the worth the other design gives each tie.
3. **Any wording of urgency where section 2 says "none" or "a date".** In particular no urgency for a war merely for standing, and none
   for the Church's reach.
4. **The one-season wait on *Under another's banner* and *The vacant chair*.** Both should be played when the thing happens (section 4.4).

---

## 7. What to add, as little as possible

Nothing here has been put to a critic. Each item is built on something that exists.

1. **Three more clauses on a card, each read from the record and never stored.**
   *At stake*: whose people, which seat, which land. *By when*: the number of seasons until the next thing a rule already does, from the
   table in 4.3 ("they have asked, and may rise next season"; "their service ends at winter"; "the case lapses in two seasons"). *At what
   cost*: what the offered answer takes from the one answering ("sending it leaves Auerheim two seasons' food"). A card with no clock
   says nothing about time. This is the design's own rule, every clause a named state and its number, carried three clauses further. It
   is also the urgency and the stake the other design is waiting to be handed.
2. **One real loss for the seat.** The smallest on `main`: the reading that already asks a superior whether to recall a subordinate
   (`engine/season/queries/world_q.py:7223`, after three seasons of disobedience) also asks when a trouble has stood under that
   subordinate's seat so many seasons with no act of theirs upon it. It adds no power: the superior already may dismiss, and the
   dismissal can still be resisted. It makes a town's loss climb one rung, and it is clash 3 from the other side. The companion trace
   prefers a wider change on the branch `claude/v19-motion`: let anyone the holder has wronged or left unheard bring a motion against any
   post that can be stripped. Neither reaches the posts nobody can strip. Which of the two is for the coordinating session to weigh.
3. **Warnings from readings that exist**, for the decks that have none: a crowd that has asked and been ignored (rank); a service with
   one season left (soldiers); soldiers marching on a town (foreign rule). Each is a card at the stage the design calls *signs*.
4. **A dependency, not a build of ours.** Urgency should not be switched on before the danger of an act counts against it
   (`engine/season/decision/choose.py:403` names the held decision). This is the same kind of ordering the other design sets for itself:
   its oath must not be switched on before orders are read.

One more clause is worth its line if wanted: **who gains**. For a hunger caused by a siege, the cause is already recorded with the hunger
(`engine/season/loop/matter.py:444`); the card can name the besieger.

---

## 8. What holds

- **No single score, no meter.** Urgency told as seasons left fits it; urgency told as a number would break it.
- **Lines read from the record.** "Since when" is free, so every clock in 4.3 can be told with no new store.
- **A line passed in the same season in every world is a date, not news.** The same test sorts real urgency from the calendar, and it
  already struck the war and Church lines that would have made everything urgent.
- **One seat for each right, the nearest first.** The counts in 4.8 show why.
- **Nobody is moved by what they have not heard.** Urgency "as the person was told it" follows from it. (A hunger's beginning is written
  to the record and shown to nobody, `engine/season/loop/matter.py:416`; a played card is what would carry it.)
- **Never lean toward revolt.** Rising is already dangerous to the risers, so no lean is wanted and none is offered.
- **The game's own "dearth" left alone**, since it bars an ending.
- ***Whose granary is full*.** The one card that names who could end the trouble. It is the pattern for the rest.
- **The line for unpaid soldiers**: it stands one season, because "the card must come before they leave". The one line written with a deadline in
  mind, and written rightly.
- **Hunger as a threat to a town.** It is real, readable and already answered about half the time with no urgency at all: in 19 of 36
  hungers a seat-holder over the town tried to send something, in 25 somebody did (counted; attempts, not deliveries).
- **The run that could show the decks do nothing.** It needs no change for any of this.

---

## 9. What I did not check

- The runs are six seasons in four worlds, one map and one cast. Nothing here is a forecast. Chains that need a plea to stand, a grudge
  to build and a dismissal to follow would hardly show in six seasons.
- Whether grain sent to a hungry town arrived. Only attempts were counted.
- Whether one ignored plea is enough to make a person aggrieved (the companion trace leaves it open too).
- What a plot on `main` can end in. The motion that removes a holder is on a branch; I read its offer and its vote, and ran nothing.
- The branches `claude/v19-rising`, `claude/v19-orders`, `claude/v19-money` and `claude/v19-complaints`: read only through the
  companion trace.
- Who governs, and who answers pleas, under an empty chair or a child.
- Whether a commander learns that his soldiers are fed short.
- How long lies between a march being declared and the army arriving (item 3 of section 7 rests on it; if it is nearly always the same
  season, that warning is worth nothing).
- Why the Church's reach rose by less than five in some seasons of two worlds.
- The inventories `20_` to `22_` were used by search, not read whole.
- Section 7 has had no critic, and no line of it has been tried.

---

## Annex: deck by deck

Paths are under `engine/season/`. Tags: **[run]** counted in the 24 world-seasons; **[code]** read by me; **[trace]** the companion
trace's reading; **[older runs]** the three worlds of eight seasons in `30_deck_states.md`.

### A. Subsistence

- **Read now.** Hunger by town each season (`queries/world_q.py:3564`), its cause (`queries/world_q.py:2830`), its beginning and end as
  events (`loop/matter.py:409`). The lord learns through a report on a store that ran dry, not through the event, which is shown to
  nobody (`loop/matter.py:416`; `queries/world_q.py:9631`). [code]
- **If nobody acts.** Health of everyone fed from that store falls (`loop/matter.py:1259`); under the lowest floor the crowd thins
  (`loop/matter.py:1272`); at the last it dies (`loop/matter.py:1283`). A named person eats from no store (`loop/matter.py:1108`,
  `:1313`) and is only likelier to sicken (`queries/world_q.py:2529`). [code] No townspeople crowd died; 18 of 41 left; of the 23 that
  stayed, 6 ended under half health and 2 at a tenth. [run]
- **How long.** 36 hungers: 20 lasted one season, 10 two, 3 three, 2 four, 1 five, counting those still open to the end. 29 had ended, 10 of
  them with nobody having tried to send anything. [run]
- **What acting risks.** Sending empties the sender's own store. Opening the road means a march. For the crowd: asking is free; rising
  writes its own health down on a failure (`loop/effects_economy.py:198`). [code]
- **Who feels it, and can they know.** The crowd knows its own empty belly with no telling (`queries/world_q.py:9949`). The lord must hear.
- **Clash.** Clashes 1, 2, 5 and 7 of section 5.

### B. Succession

- **Read now.** Empty seats offered to whoever may fill them (`queries/world_q.py:7065`); a claim, one act (`loop/effects_governance.py:177`). [code]
- **If nobody acts.** Nothing is lost by the emptiness; the seat's acts are simply not offered. [trace] Chairs that fell empty: 5 were
  filled again, 5 still stood empty at the end, one of them three seasons or more. [run] A lordship stood empty six seasons and nobody
  was told. [older runs]
- **Urgency.** For a claimant, all of it, at once: "the first valid claim wins" (`loop/effects_governance.py:195`). One claim made, one
  refused. [run] For an ageing holder with no heir: a grave threat with no clock until the death.
- **What acting risks.** A beaten claimant is left a grudge against the winner (`loop/effects_governance.py:228`); claiming itself costs
  nothing. [code] No act names an heir, that I found.
- **Deaths.** Two named people died in 24 world-seasons. [run]
- **Clash.** Clash 6.

### C. Dues

- **Read now.** Takings, refusals, levies shirked, as events. A taking is among the deeds a person may hold as a wrong (`rosters.yaml:503`). [code]
- **If nobody acts.** The lord goes without. 320 orders withheld, 10 levies shirked, 30 takings and 29 resisted; 6 places levied in two or
  more seasons. No dismissal followed a refusal. [run]
- **Urgency.** Only for the one ordered: the order's last stage passes. [trace]
- **What acting risks.** Refusing exposes the refuser to recall after three seasons (`queries/world_q.py:7223`, `data/fixtures.py:1620`),
  and dismissals were resisted 59 times in 80. [code, run]
- **Clash.** Clash 2.

### D. Governance

- **Read now.** Pleas held and answered, cases docketed. [trace]
- **If nobody acts.** The asker alone records it as the lord's deed, at a small weight (`rosters.yaml:6785`). A case lapses after four
  seasons (`data/fixtures.py:1481`); two had. [code, run] 353 pleas filed (243 by named people, 89 by townspeople, 21 by
  guards); 46 grants, 1 refusal. [run]
- **Urgency.** None read.
- **What acting risks.** Granting costs what was asked. Dismissing may be resisted. Asking costs nothing.
- **On a branch.** A motion against the King by members of Parliament he has wronged or not heard (`claude/v19-motion`,
  `queries/world_q.py`, `motions_open` and `motion_side`). [code on the branch, not run]
- **Clash.** Clash 3.

### E. Foreign rule

- **Read now.** Wars, occupations, takings, as troubles (`queries/world_q.py:13140`). [code]
- **If nobody acts.** 55 occupations, 40 closed; 16 towns taken, 4 razed; 8 people captured. Of the 16 takings, 9 in the season the
  occupation opened, 4 the next, 3 the one after. [run] The town's hold moves; the named post does not. [trace]
- **Wars.** 31 declared, 4 closed, no peace accepted. [run] A war standing is a date.
- **What acting risks.** A field: 33 won, 6 lost. Capture. 253 marches refused, by the rules more than by the soldiers. [run; the last
  clause from `30_deck_states.md`]
- **The house.** Land is what the game's endings read (`queries/world_q.py:5359`). [code]
- **Clash.** Clashes 1, 4 and 7.

### F. Religion

- **Read now.** The Church's reach, as a figure folded from the record (`queries/world_q.py:6867`). No reader in play acts on its bands:
  the only callers of the band test are a reading of the realm's turmoil and a test harness (`queries/person_q.py:1868`). [code]
- **If nobody acts.** The figure rose from 28 to 58 over six seasons in two worlds, and to 56 and 51 in the other two. [run] Nothing follows from it. [code]
- **Urgency.** A date, and one no act moves.
- **Clash.** None yet.

### G. Rank

- **Read now.** A rising, where a crowd is short, has asked, and was ignored a season (`queries/world_q.py:10001`, `:10031`). [code]
- **If nobody acts.** One building of the place is worn (`loop/effects_economy.py:208`). [code] On the branch `claude/v19-rising` the
  risen town gives nothing until its cause has been gone two seasons. [trace]
- **What acting risks.** 18 tried: 2 made, 10 failed, 6 refused; the 4 by townspeople all failed. [run]
- **Clash.** Clash 5.

### H. Soldiers

- **Read now.** A service oath and its term (`data/fixtures.py:1412`). [code]
- **If nobody acts.** 178 services lapsed. [run] In the older runs none was ever renewed, since nothing pays the upkeep. [older runs]
  An unfed besieging army goes home; unfed soldiers elsewhere are recorded short and nobody leaves. [trace]
- **Urgency.** A known date. It becomes a real clock when pay exists, and the design's line for it is already right.
- **Clash.** Clash 4.

### I. Persecution

- **Read now.** Bans and detentions as standing ties. At the end, 10 bans and 12 detentions stood across the four worlds. [run]
- **If nobody acts.** The banned person cannot be given or claim a post there; an officer under a ban keeps the seat. [trace] Nothing
  reaches the lord. The design says the deck cannot be played today, and that is right.
- **Urgency.** None.
