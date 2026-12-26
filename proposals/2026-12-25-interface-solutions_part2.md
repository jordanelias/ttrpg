# The player's seat: interface solutions, part 2

## Status: PROPOSED (2026-12-25). Lane: IN (GO). Part 2 of `proposals/2026-12-25-interface-solutions.md`; its Status line governs. Reference under CLAUDE.md §0.05.

Scenes (§5), the map (§6), the world surface (§7), death and the end (§8), words and reach (§9), the wire (§10),
the order of work and its checks (§11), what is not solved here (§12), assumptions (§13), the NERS reading (§14),
sources (§15), the critic's pass (§16). Paths without a top-level directory are under `engine/season/`.

---

## 5. Scenes (gaps 3, 9, and the fieldwork half of 12)

### 5.1 One shape

**The trouble.** A fight, a battle or a hearing the player is party to resolves unseen. The engine can stop
inside each and ask (`PlayHost`, `queries/inputs.py:1010`); no play surface passes it.

**The shape.** A scene opens when the engine reaches an act the player already chose (a challenge accepted, a
march, a matter before a bench). It opens over the season screen, which waits behind it, and has three steps.

1. **The windows.** At each moment the engine asks, the scene shows what the character can see and the lawful
   choices, each with the chance and worth the character perceives where the engine has them. *Let it run* is
   always among them. Where the engine has a way out (break off, concede, withdraw), it is always on screen.
2. **The resolution, watched.** Between windows the engine's own record is played back, at a speed the player
   sets, with *skip to the next decision* and *skip to the end*.
3. **The report.** What happened and why, from what the character saw. It closes into the journal.

**Where the forecast lives.** Not in the scene. By the time a scene opens the act is chosen, so there is nothing
left to decline. The judgment of one's chances belongs on the act's own row before it is chosen (§4.3): the row
already carries the chance the character believes.

**What *let it run* means today.** The engine's standing default for that scene: in a duel, pressing on every
round; in a battle, no command at any window; in a hearing, the engine's own policy for a speaker. The ruled
aim is that it be the person's own policy; that is not built, and the screen should not call it *as I would*
until it is.

**A scene the player only stands at.** A bystander is told what the engine's witnessing gives them, as account
rows (§4.5), and is not shown the scene's record: the record holds more than a bystander perceived.

**Why this way.** Rule 5. The ratified suspension design already makes a played scene a call out that returns
the same typed result as the automatic one, so equal choices give an equal world. Fire Emblem shows the
computed result before a fight is committed to, which is the case for the forecast on the row. Football
Manager's match day plays highlights with an overview between them and a setting for how many to see. The
failure to design against is Unicorn Overlord's, as a reviewer put it: a forecast with no way to back out.

**What it needs.** *Godot:* a scene instance added over the season screen (not `change_scene_to_packed`, which
would discard the map), `SceneTree.paused` with the scene set to process while paused; `AnimationPlayer` or
`Tween` for playback. *Engine:* pass a host on the pipe and send a message at each window (the supply report §9
item 6); at the end, the scene's record as the person saw it. The loop that already takes a host is the
scenario runner's (`harness/scenarios.py:206-240`).

**How we would know it works.** A scene played by always choosing *let it run* ends on the same world hash as
the same seed with no player.

### 5.2 A hearing

**The trouble.** The one scene that can be played by hand prints seventeen options with nothing to choose
between them, and nothing of what the other side said (the report, run 6). The engine holds most of it.

**What the player sees.**

```
 BEFORE THE MAYOR'S BENCH · the charge against the accused · at issue: the fact · two turns left
 the room, as you read it: leaning against you          unlikely to carry (25 in 100), you judge
 ┌ on the board ──────────────────────────┐  ┌ their live point ─────────────────────────────────┐
 │ ▣ your first record        stands      │  │ from authority, on their letter: strong, you think │
 │ ▢ their letter             struck      │  └────────────────────────────────────────────────────┘
 └────────────────────────────────────────┘   you: composed · a little weary
 YOUR MOVE
  argue ▸   from evidence: your first record ▸      likely to land · worth much
            from consequence ▸                      about even · worth little
            from authority · from solidarity ▸
  press ▸   present a record ▸   rest your case   concede                     [ let it run ]
```
*(for illustration: the layout is of fields the view holds; the values are invented)*

- The choice is made in up to four short steps: the move, its ground, the exhibit, and how it is put (the
  relation, which is what two lines that print alike differ in).
- Every option carries the chance and worth the speaker perceives (A-141). They are the speaker's and may be
  wrong.
- After each exchange one line says who moved and on what, and the room's lean moves if it did.
- Where the speaker's temper has broken, *rest* is absent and the screen says why (A-146).
- The verdict is the bench's, announced; the player does not choose it.

**Why this way.** Ace Attorney is the nearest relative: a record of exhibits, pressing and presenting, and a
gauge of the bench's patience. Its known fault is that only the scripted exhibit is accepted, which turns
argument into guessing; here any ground is weighed and drawn, so the screen's job is to show how the character
weighs each. Griftlands shows the opponent's next moves and both sides' resolve. Pentiment lists what counts
for and against. `ED-924` (is the proof needed shown?) is answered by the code: no threshold exists in it, and
the view carries the odds as the speaker reads them. That row is still open in the ledger and is its lane's to
close.

**What it needs.** *Godot:* `Control` panels, an `ItemList` or `Tree` for the moves, a `RichTextLabel` for what
was said. *Engine:* the view (`queries/inputs.py:541`) and each option's `relation`, `ev` and `p` (`:354`)
exist and must reach the pipe. New: the line after each exchange. The engine's record of an exchange (`Beat`)
also holds what the speaker cannot know (whether the other side was sincere, whether a lie was caught, how each
listener moved), so it needs a copy filtered to what the speaker saw.

**How we would know it works.** The hearing of run 6, played on this screen with the same choices, ends on
`5a8a620d…`; at its first exchange no step shows more than seven choices, and each has a chance beside it.

### 5.3 A duel

**The trouble.** A duel resolves unseen. Its record of every exchange is returned and read by nothing.

**What is settled first.** A finer choice, an approach each phase, was built, measured and reverted, and Jordan
ruled it not shipped (`hole_register.yaml` H-580: the leans moved results, but the policy tested on them had no
edge). **This design adds no approach control.** The choice is the one the engine asks each round.

**What the player sees.**

```
 A DUEL · to first blood · round 3                 you ●●●○  hurt          the bailiff ●●○○  hurt
 ── the last exchange ──────────────────────────────────────────────────────────────────────────
  He came in deep. You read it and slipped aside. Your answer landed.
 ────────────────────────────────────────────────────────────────────────────────────────────────
  [ press on ]   [ break off ]   [ second weapons ]           speed ▸▸    skip to the end
```

- Each exchange is told and shown from the fight's record: who came in and how deep, whether the defender read
  it, the defence, the contact, the wound. Each side's wounds are shown, as the engine's own view gives them.
- The opponent's inner figures (the pool rolled, the odds of a read) are in the record and are not the
  character's. They are not sent (rule 1).
- The same screen with every round on *let it run* is the other mode Jordan described: choose to attack, then
  watch the bout.

**Three things the buttons hide, to be said plainly.**
- *Break off* ends the fight unresolved, with no draw and no cost (`modules/combat/fight.py:368-370`). In the
  one comparison run it turned a death into a wound. Whether it is simply the best answer whenever one is
  losing was not measured. If it is, the duel is a corridor, and no screen mends that.
- *Second weapons* changes weapon for every fighter who carries a second, the opponent included
  (`fight.py:371-372`; hole H-590). The button says so.
- *Let it run* is pressing on every round (§5.1).

**Why this way.** Measured: one decision a round, seven in the run. Fire Emblem is the model for the judgment
before the fight; Into the Breach's designers, by their account, gave up ideas whenever clarity was at stake.

**What it needs.** *Godot:* `AnimationPlayer` or `Tween`, three buttons. *Engine:* the fight's record as the
fighter saw it, a filtered copy of the trace it already returns (86 events in the run, kinds `commit`, `read`,
`mode`, `roll`, `contact`, `outcome`, `wound`); and the window message of §5.1.

**How we would know it works.** The duel of run 12 shows seven decisions; pressing on throughout ends as the
automatic fight does; breaking off at round 3 ends with a wound. No inner figure of the opponent's is on
screen.

### 5.4 A battle, and the army's business

**The trouble.** A march returns *won*, *lost* or *unopposed*. The commander has no command on any surface a
person can use, the army's menu has no screen, and an unplayed enemy commander does nothing.

**A ruling to place first.** `ED-IN-0306` (28 October) made the army menu a list of lawful options in Python and
said *no Godot screen now*. `ED-GO-0010` (14 December) later ruled that the seat is built in Godot. This screen
is for that seat and for no sooner.

**What the player sees, in three stages.**

*Before: the army's business* (part of the office, §4.8). The army as units, each with a role chosen from the
fifteen the engine names (each already has a line of text), a post (centre, rear, left, right, reserve), and
up to four standing orders. A standing order is one line: *when* (one of eight triggers) *do* (one of nine
behaviours). They are read top first.

```
 THE HEAVY FOOT · 1,638 · centre · role: hold  (stand the line and do not give ground)
  standing orders, read from the top
   1. when the enemy is broken        pursue
   2. when our strength falls to half  yield ground
   3. on my signal                    reform
 retreat when: half are lost ▾
```
*(for illustration; the strength is from the run)*

*During.* The battle plays between windows. In the two battles of the run there were 17 and 14, so the screen
does not stop at each by default. The settings are: *every window*; *when one of mine routs or first meets the
enemy* (both are in the view); *none: my orders stand*. A window passed over is answered as the engine answers
for an unplayed commander today: no command.

```
 THE FIELD BEFORE GRAUWALD · window 9
  yours     heavy foot ██████████ steady · the enemy is on them     crossbows █████████░ steady
            horse      ████████░░ in hand                           levy      ███░░░░░░░ ROUTED
  ─ you may ─────────────────────────────────────────────────────────────────────────────────────
   order the heavy foot ▸ (a posture)      order the horse ▸      order the crossbows ▸
   withdraw                                                                    [ let it run ]
```
*(for illustration: the fields are those of the window's view and menu)*

**What this screen cannot yet show, because the engine does not hold or list it.**
- **The enemy.** The view gives one's own units and, for each, whether an enemy is in contact with it. That is
  all a commander is handed of the other side, so no enemy line is drawn.
- **Signals, rallies and the actions of a lull** (relieve, reform, commit the reserve). They are lawful
  commands, and the menu does not list them: its own text calls this a named limit.
- **The odds of an order being carried out.** The draw that would make an order late or ignored is switched off
  in the shipped settings, so every order reads as carried out at once. No odds are shown until it is on.
- **Rallying a routed unit.** A routed unit does not answer a rally during the fight.

*After.* The report: each phase and who had the better of it, where the line first broke, which standing
orders fired, what each intervention did, and the losses by unit.

**Two forms of the picture.** First a schematic: one's own side as blocks with strength and state, drawn from
the views the engine already builds at each window. It needs no positions. Later the field itself, soldiers
moving between windows, once the engine keeps positions for a watched battle (it does not today; the supply
report §9 item 7) and has something to say of the enemy as the commander sees them.

**Why this way.** `ED-907` rules the cadence (set doctrine, formations and roles; then five to twenty
interventions) and defers these controls to the videogame's interface. Unicorn Overlord is the precedent for
standing orders as a ranked list of conditions, and for its failure: a condition that cannot be met silently
wastes the turn, so the report names every order as fired or not. Gratuitous Space Battles' designer rebuilt
his interacting orders as one ordered, grouped list. Football Manager's highlight setting is the model for the
stop settings.

**What it needs.** *Godot:* `Tree` for units and orders; `ProgressBar` blocks; later `MultiMeshInstance2D` and
`Tween`. *Engine:* the army menu and the window's view and report exist and must be sent; the menu is built
from the world, so it is the engine that builds it for the seat. New: the lull, signal and rally rows; the
enemy as seen; positions. Not interface work and still owed: an enemy commander who answers
(`window_responses` and `npc_decider_roles` are empty; hole `H-943`).
`[GAP: whether the estimate the harness computes before a march reads only what the commander holds — not opened]`

**How we would know it works.** In the war scenario at seed 0 the player is stopped 17 and 14 times on *every
window* and not at all on *none*; the report names every standing order as fired or not.

### 5.5 An inquiry, and the case board

**The trouble.** Investigation is ruled a scene of its own and has no inside: a finding is one roll. The case
board the engine builds is printed by one runner and sent nowhere.

**What the player sees.** The board, as a book of one case: the player opens it on a subject (a person, a
record, a deed) from the journal or a card. Each entry is one thing claimed about that subject, with who or
what says so, the kind of proof, what supports it and what stands against it. Entries that say the same thing
are one entry. From the board the player can:

- **look further:** examine a place, read a record, watch, question someone. These are acts on the place panel
  (§7) and cost what they cost;
- **conclude:** state who did what. The conclusion becomes the character's own assertion. The game does not say
  whether it is right;
- **take it somewhere:** utter it, petition, open a case. The chance shown on those acts is how the character
  judges the case would fare.

**Why this way.** The engine's own design already avoids the two failures the precedents warn of. The Case of
the Golden Idol's developers found that plain right-or-wrong checks get brute-forced; Return of the Obra Dinn
confirms only in sets of three for the same reason. Here nothing is confirmed at all: a conclusion can be wrong
and is lived with, as in Lacuna and Pentiment. Paradise Killer is the closest relative: the trial can be opened
at any time, and more evidence makes it likelier to carry. Shadows of Doubt's pin board shows the cost of an
ever-growing board, which is why the board is of one subject, like entries merge, and closed threads fold away.

**What it needs.** *Godot:* a `Tree` or paged `RichTextLabel`. *Engine:* the board for a subject
(`queries/person_q.py:3526`, `dossier(p, subject)`), which exists, sent on request. With no subject it returns
the whole ledger, bookkeeping included, which is not a board.

**How we would know it works.** In the inquiry scenario a board opened on the suspect holds only claims about
the suspect; concluding adds one assertion and prints no verdict on it.

---

## 6. The map as the person holds it (gap 7)

**The trouble.** The engine sends no place, holder or army. A map today could only be bare geography.

**What the player sees.** The geography is common knowledge and is drawn whole: the land, the settlements, the
roads. Everything on it is belief.

- **Who holds what,** as the character last heard, in the holder's colour and with a mark, not colour alone;
  on hover, since when and from whom. Where the character has heard nothing, the land is marked unknown.
- **Armies and journeys the character knows of,** at their last known place, fading as the news ages.
- **Troubles** the character has heard of, at their place, opening their story in the journal.
- **Three views of the same map:** who holds; how old my knowledge is; my own business (holdings, orders and
  letters on the road).
- Clicking anything opens its card (§4.3). A list of the same places, sortable, stands beside the map.

A faction's true standing and how near an ending stands are the world's readings. They are not on the map or
anywhere else in play.

**Why this way.** Rule 1. Command: Modern Operations draws an unlocated contact as an area of uncertainty and
leaves a ghost at the *"last known location"*. Hearts of Iron IV shows more as intelligence grows. Radio
Commander goes furthest: the map holds only what the player was told, and its reviewers found asking unit by
unit tedious, which is why this map fills itself from the account. Unity of Command II is the warning for every
preview: its forecast is kept blind to hidden facts so that it cannot be used to scout. Victoria 3's lenses are
the model for the three views. The Xbox guidelines ask for the list.

**What it needs.** *Godot:* `Polygon2D` and `Line2D` from the geography export, `Camera2D`, `Area2D` for
picking, a `CanvasLayer` for cards. *Engine:* one new reading: for each territory and settlement the holder the
person believes in, with the claim it rests on, its age and source; the armies and journeys they know of (the
supply report §9 item 2).

**How we would know it works.** The reading is built by a function handed the person and the public geography
and no world. Two persons seated in different duchies see different maps exactly where their ledgers differ.

---

## 7. The world surface (gap 12)

**The trouble.** The surface where the player meets people and events is ruled and unbuilt.

**First form: the place panel.** The centre of the season screen (§4.2): the place by name and kind, who is
here as the character has seen, what is here to act on, and the ways out. Clicking a person opens their card.
It needs no art beyond a picture for each kind of place.

**Second form: walked rooms.** One room drawn for each kind of building (about twenty kinds; 263 buildings in
the realm), people placed in it for show, and walking up to someone opens their card. Where a person stands in
a room is presentation only: in the engine a person is at a place, never at a point in it.

**Why this way, and in this order.** Jordan named six precedents. Of the five the readers could describe, four
are walked (Disco Elysium, Pentiment, Lacuna, Tails Noir) and one is a full walked simulation (Shadows of
Doubt); how Esoteric Ebb presents its world was not found. That reading stands (§13). The order follows from
cost and from what else is reported. Citizen Sleeper plays on a map of nodes with no walking. Roadwarden pairs
an illustration with text and choices. 80 Days' writer called the growth in writing with each added city a
frightening amount of work. Shadows of Doubt generates every interior by rule and needed many special cases to
do it. Tails Noir is the warning for the walked form itself: a reviewer found its choices led nowhere, and a
room to walk is worth its art only if what is done in it has effect, which here is the engine's to supply.
Everything the place panel needs from the engine the walked room needs too, so the panel is built first and
loses nothing.

**What it needs.** *Godot:* first form, stock controls; second form, a `TileMapLayer` room for each kind,
`Area2D` to notice who is near. *Engine:* new: who is at the place, as the person knows. The offer is already
keyed by the person or thing each act concerns.

**How we would know it works.** Every person shown in a place is one the seated person has a claim of seeing
there; removing the room's art changes no offer.

---

## 8. Death, the heir, the ending and the reveal (gap 10)

**The trouble.** On the pipe a dead seat simply stops being asked. Succession, the ending and the end reveal
exist in the engine and reach no client.

**What the player sees.**

- **A death card:** how the character died, as far as is known, and their book closed.
- **Who carries the line on:** the engine's own answer, heirs by title first, then those sworn, each a card as
  in §4.1. If nobody can, the line ends.
- **The line's book.** The dead character's journal stays readable, marked as the line's and not the heir's.
  The heir's options depend only on what the heir knows `[ASSUMPTION: the old journal stays readable — basis:
  the avatar ruling, "the player gets to retain their own beyond-game understanding"]`.
- **The ending,** told from where the player stands: what ended, how the line stood to it, and the eras and
  stories of the line. No banner says won or lost.
- **The reveal,** when the run has ended or nobody of the line lives, and never after a continuation was taken
  (A-49): two columns, what the line believed and what was so.

```
 WHAT WAS TRUE                                                     the line of Carin Vedel
  you believed                                    it was so
  Uwe Askeland laid the plot at the workshop      so it was
  the King held the realm to the end              the seat had passed to his heir          ✗
  Yrsa Vossen died in the fever                   so she did
```
*(for illustration)*

**What the reveal can and cannot do today.** It sets three kinds of belief beside the truth: who did a deed
that was seen, who holds a seat or a place, and a death. It has no row for what was only told, and none is tied
to a story. And it reads the beliefs of the living only: when a person dies their ledger goes with them
(`harness/play_surface.py:241`, `:257`). For a line that has died out, which is the case the reveal exists for,
the left column is empty. **Keeping the line's beliefs past each death is new work**, in the engine or in the
play surface (which already keeps the player's plan and not the world's). The line's book above needs the same
thing.

**Why this way.** Rogue Legacy makes death a choice among heirs with their traits shown; Crusader Kings III
continues as the heir and ends when there is none. Failbetter wrote that death in Sunless Sea *"was too
punishing"* and passed far more on in its successor, which is the case for keeping the line's book. Return of
the Obra Dinn ends with an accounting of what was solved. A replay made for Civilization VI shows in play only
what the player already knew, the same rule as here. Pentiment chose never to reveal its first culprit; Jordan
has ruled the other way.

**What it needs.** *Godot:* stock controls. *Engine:* the scenario runner's loop reads endings and carries a
line on; `reveal` exists and nothing calls it; the pipe must run on that loop and send three messages: the
line's choices, the ending, the reveal. New: the line's beliefs kept past a death. Saving between seasons, with
the snapshot as the save, is carried from the earlier proposals and not decided here; Esoteric Ebb's designer
is reported asking players not to reload their way past a failure, the same stance by persuasion.

**How we would know it works.** A seat that dies with an heir yields a choice and play continues at the heir; a
seat that dies with none yields the ending and then a reveal whose left column holds what that person believed;
a reveal is refused after a continuation.

---

## 9. Words, names and reach (gap 5)

**The trouble.** Rows are ids and predicates: `q:claim:07b6…`, `rec:f9aa…`, `exists:Person = 1`.

**The solution.**

| thing | named by | state |
|---|---|---|
| verbs and kinds of event | the exported vocabulary | exists; no surface uses it |
| cards, battle roles | their own line of text | exists |
| persons, places, offices | their registry names | exist; the wire's ids (`p_npc_088`) differ from the export's (`NPC-088`) and must be one |
| a record | its kind and parties, from its content (*a dispensation of the Restoration to Aldric Hann*) | a key and arguments, to be sent |
| a proposition | its own text | the text exists for authored aims |
| a question | the sentence of the claim that raised it, or *[thing] needs your hand* | a key and arguments, to be sent |
| a claim | a template for its predicate (*grain is short by 14*) | a key and arguments; Godot's `tr()` forms the sentence |
| the words of chance and of leaning | bands with their bounds, owned by the engine | **new**: an export, as the engine already owns the bands of firmness and of regard |

Python sends keys and arguments; Godot writes every sentence (the supply report §9 item 3). Where *likely* ends
and *about even* begins is a bound, and a bound is the engine's to own (CLAUDE.md §0.05); the client only looks
the word up. A person the character cannot make sense of is shown without reasons (A-43; the surface contract).

**Reach.** From the published guidelines, as a floor: text that scales to twice its size; a plain face
available beside any period face; no meaning carried by colour alone (every chance is a word and a figure,
every state a mark and a word); every screen usable by keyboard or controller in a consistent order; inputs
remappable (`InputMap`); playback speed adjustable; a list beside the map.

**How we would know it works.** No id appears on any screen at seed 0 for three different seats.

---

## 10. What the engine must hand out

One line of text each way, as today. Every row changes the frozen contract and writes an `ED-GO-` row when
built (`ED-GO-0011`). Nothing here was sized by building it.

**Exists, and only needs sending or passing.**

| what | when | state |
|---|---|---|
| the persons to choose from, with the `cohort` flag | first | exists; the seat is a command-line argument today |
| the account since the last ask; the recap; stories; portents; the era marker | at each ask | exist, unsent |
| the sheet's fields; how the person stands to another | at each ask; on a person's card | exist, unsent |
| a chosen question's offer | after an ask | exists in the text runner (`--question`); not on the pipe |
| the reason for a pursuit, a stance, a belief, a body or a store | on request | exists (`explain`); nothing calls it |
| the days run on; why the days stopped; the calendar; what was sent; the kept plan | between and at asks | exist on the ninety-day branch |
| a scene's window: the view and the lawful choices | inside a scene | the views and deciders exist; no surface passes the host |
| a hearing's options with perceived chance and worth | at each exchange | exist, unprinted |
| the army's menu; the battle's report | on opening it; after | exist; built from the world, so by the engine for the seat |
| the case board for a subject | on request | exists |
| who may carry a line on; the ending | at a death; at the end | exist in the scenario runner's loop, not the pipe's |

**New in the engine.**

| # | what | for | size, judged |
|---|---|---|---|
| 1 | the fate of each pick: done, dropped or waiting, with a reason key | §4.4 | small |
| 2 | a reply that can draw one plan from the standing list and from a piece of news; until then, one question an ask | §4.2 | small to medium |
| 3 | who is at a place, as the person knows | §4.2, §7 | small |
| 4 | the map as held: believed holders with age and source; known armies and journeys | §6 | medium |
| 5 | a fight's record as the fighter saw it | §5.3 | small |
| 6 | a hearing's exchanges as the speaker saw them | §5.2 | small |
| 7 | at a battle's window: the lull, signal and rally rows | §5.4 | medium |
| 8 | the enemy as the commander sees them; positions for a watched battle | §5.4, second form | large |
| 9 | the line's beliefs kept past a death | §8 | medium |
| 10 | keys and arguments for records, propositions, questions and claims | §9 | medium, mostly content |
| 11 | the bands for the words of chance and of leaning | §4.3, §9 | small |
| 12 | the reason behind a chance | §4.3 | unknown; the engine's own note says a chance is not read from the ledger |
| 13 | orders as a relation, and who stands under a seat | §4.8 | the plan's day core, already decided |
| 14 | the estimate before a march, as the commander holds it | §5.4 | unknown `[GAP]` |

**Two rules for whoever builds the client,** both seen in the Godot run: read on a thread and never on the
frame; send whole numbers, since every number arrives as a float and the engine refuses one in a pick.

---

## 11. The order of work, and how each stage is checked

No stage is scheduled by this document. The port is not in the active plan (`CURRENT.md`, the Godot row), and
when it is, the order below is a recommendation.

| stage | what | why first | the check that would show it wrong |
|---|---|---|---|
| 1 | the ask carries the account, recap, stories, signs, sheet, names and the fate of picks | every later screen reads these; only the fate is new | the control: a client that takes the ranking whole still reaches the plain run's hash at seeds 0, 1, 2 |
| 2 | the client: choosing who to be, the season screen with what calls on you, the person-or-place card, the plan and its fate, the journal, the sheet | with stage 1 this is a season that reads as choices and consequences | the King at seed 0: the prompted rows in at most six groups; all default rows reachable in three steps; no id on screen |
| 3 | the pipe on the scenario runner's loop: endings and the heir; then the hearing as the first scene | the loop exists; the hearing is the only scene already played by hand | a hearing played with the choices of run 6 ends on `5a8a620d…`; *let it run* ends on the automatic hash |
| 4 | the duel; the battle's schematic and the army's business as the menu stands | their views exist; the battle's menu is thin (§5.4) | run 12's duel and run 13's battle reproduce: 7 decisions; 17 and 14 windows |
| 5 | the calendar and *continue*; news by question | waits on the ninety-day branch's merge, and on the question choice | a season with an empty plan: one stop and four notices |
| 6 | the map as held; who is here | the two new readings every later screen leans on | two seats, two maps, differing only where their ledgers do |
| 7 | the reveal with the line's beliefs kept; the office's free orders; a battle's lull and the enemy; walked rooms | each waits on new work: kept beliefs, the day core, the battle module, art | as §8, §4.8, §5.4, §7 |

---

## 12. What this design does not solve

- **The world's answers** (gap 6). A starving town that cannot be fed, a case no court opens, an order nobody is
  dismissed for defying: 26 of 37 settlements were starving after four seasons in the re-run. An interface shows
  these faithfully and does not mend them. Plan v18, whose first cards merged during this session, is the work.
- **Rows that should not be offered,** such as a capitulation to one's own kin. The engine's.
- **A silent enemy commander.** Two empty settings in the engine (`H-943`).
- **Whether breaking off a duel is always the right answer** (§5.3). Unmeasured.
- **Threadwork** (gap 13). Held by Jordan; no screen is drawn for it.
- **The wait.** Seconds an ask on `main`, 83 seconds a season at one seat on the branch. The design keeps the
  screens readable during it (§4.6) and does not shorten it; that is the port's.
- **The duel's finer choice.** Ruled not shipped (H-580). None is proposed.

---

## 13. Assumptions, and one reading for Jordan

Under the ruling of 25 December (*"approve for now so long as it is rational and complies with premise"*) each
is taken provisionally and can be reversed.

- `[ASSUMPTION: the world surface is walked, in rooms drawn once for each kind of building — basis: the precedents
  named in ED-IN-0285; 263 buildings of about twenty kinds]`. This is the one reading that is Jordan's to confirm.
  The place panel is built first under either reading.
- `[ASSUMPTION: a crowd is not a character to play — §4.1]`.
- `[ASSUMPTION: the dead character's journal stays readable to the player — §8]`. It needs the kept beliefs of §10
  row 9.
- `[ASSUMPTION: a battle does not stop the player at every window unless set to — basis: 17 and 14 windows in a
  battle, measured; ED-907's five to twenty]`.
- `[ASSUMPTION: a chance is shown as a word and its figure together — basis: rule 1; the reported finding that
  exact figures engage more than vague marks; the guideline against meaning by colour alone]`.
- Saving between seasons, and no won-or-lost banner, are carried from earlier proposals and are not decided here.

---

## 14. The NERS reading of the design

Nothing here has run, so nothing below is a verdict on play. It is the cut test of `skills/ners/SKILL.md` applied
to a design on paper, and it says where the test was and was not applied.

- **N, where a cut was tried.** *What calls on you:* cut it and the prompted rows are again 26 to 86 among
  thousands; the person-or-place card still reaches each, so the loss is one of order, not of reach. *The
  person-or-place card:* cut it and acting on one's own initiative means the flat list. *The fate strip:* cut
  it and a dropped pick is again invisible. *The scene shape:* cut it and the player's own hearing, duel and
  battle resolve unseen. *The map:* cut it and nothing says where anything is. *The heir's choice:* cut it and
  a death ends the session.
- **N, where no cut was tried.** Choosing who to be, the sheet, the office, the calendar, the place panel and
  the case board were not put to it. They are here because a ruling names them (`ED-IN-0285` 16, 18; A-104;
  R23), which is a reason to draw them and not a test.
- **One screen was cut in drafting:** a panel of advisors. The character's own leaning, which the engine
  already scores every row by, does that work; a council would be a new system.
- **R, the player.** The design's claim is narrow: it lets the player see enough to choose. Whether the choices
  are then good ones is the engine's (the report's gap 6), and in one place the design names a likely corridor
  it cannot mend (breaking off a duel).
- **R, the world.** Untouched, by construction: no screen writes anything but a pick, an answer or a choice.
- **S.** The two tests the report found failing are the two the design is built around. *Pauses correctly:* a
  scene opens over the season, which waits. *Zooms:* realm map, to place, to person, to scene, each one step
  from the last and back. *One method* holds less well than the first draft claimed: a plan can answer only
  one question an ask until §10 row 2 is built.
- **E, last.** Three ways in, none showing more than a dozen choices before it is opened. Against that: seven
  screens and three scenes is a large client, and the engine gains fourteen items, of which four or five are
  readings of some size (the map, the kept beliefs, the battle's rows, the enemy as seen). None is a new store
  of game state or a new rule of resolution, so the skill's meta-rule (*a fix that adds a system has failed*)
  is not tripped; but the first draft's claim that almost nothing was new was wrong, and the cost is real.

---

## 15. Sources

**How these were read.** Two readers searched and fetched on 25 December 2026; I did not open the pages. A
quotation appears in this design only where a reader checked the words against the page text or read the raw
file; all else is paraphrase of what they reported. The Football Manager manual lines came from a web search I
ran, whose result summarised the manual pages; I did not open them. Treat each as a lead to check before it is
relied on outside this design.

| used for | source | kind | how read |
|---|---|---|---|
| who or what first; lenses; predicted effects | Victoria 3, Dev Diary 29 — https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4224939931828485137 | developer | raw text; quoted |
| menus of ten to twelve; removed items confuse | Nielsen Norman Group, *Contextual Menus* — https://www.nngroup.com/articles/contextual-menus/ | usability research | fetched; paraphrase |
| only commands your status allows; propose and order | *Romance of the Three Kingdoms XIII* manual — https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/363150/manuals/SAN13Manual_en.pdf | developer | raw file; quoted |
| few weighty choices a season; advisors with their own ends | *Six Ages* manual — https://sixages.com/manual/desktop/Manual-StormAge.html ; *King of Dragon Pass* — https://en.wikipedia.org/wiki/King_of_Dragon_Pass | developer; encyclopedia | fetched; paraphrase |
| a numbered report of what needs attention | *Crusader Kings III* interface guide — https://www.gamepressure.com/crusader-kings-3/interface-description/z2f0f6 | guide | fetched; paraphrase |
| nested tooltips; difficulty should not be finding the number | PC Gamer on the *Crusader Kings III* team — https://pcgamer.com/the-crusader-kings-3-team-is-working-hard-to-make-the-game-easier-to-learn | press with developer | fetched; paraphrase |
| delegation by domain, and fighting automation | *Distant Worlds 2* manual, pp. 31-34 — https://ftp.matrixgames.com/pub/DistantWorlds2/DW2%20Manual%20EBOOK.pdf | developer | raw file; quoted |
| orders, then a report at the next council | *Nobunaga's Ambition: Sphere of Influence* manual — https://steamcdn-a.akamaihd.net/steam/apps/392470/manuals/steam_nob14wpk-en.pdf | developer | raw file; paraphrase |
| *continue* advances until a response is required | *Football Manager* 2019 and 2021 manuals — https://community.sports-interactive.com/manual/football-manager-2021/inbox-and-news-r765 ; https://community.sports-interactive.com/manual/football-manager-2019/the-user-interface-r352 | developer | search summary only; a reader could not open these pages |
| ranked messages | *Stellaris* Dev Diary 295 — https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5133583099795112380 | developer | raw text; quoted |
| a blocker, then an unread list, then one button | *A Total War Saga: Troy* deep dive — https://gamedeveloper.com/production/deep-dive-evolving-the-ux-ui-of-i-a-total-war-saga-troy-i-using-player-feedback | developer | fetched; paraphrase |
| last known location; areas of uncertainty | *Command: Modern Operations* manual — https://ftp.matrixgames.com/pub/CommandModernOperations/CMO%20manual%20EBOOK.pdf | developer | raw file; quoted |
| a map of only what was reported | PC Gamer on *Radio Commander* — https://www.pcgamer.com/ive-misplaced-all-my-soldiers-in-strategy-sim-radio-commander | press | fetched; paraphrase |
| a preview that leaks nothing | *Unity of Command II* manual — https://cdn.steamstatic.com/steam/apps/809230/manuals/Manual_-_Unity_of_Command_II_-_Revision_8.pdf | developer | raw file; paraphrase |
| more shown as intelligence grows | *Hearts of Iron IV* intelligence diary — https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/2610330338694610356 | developer | raw text; paraphrase |
| ranges for what is not known | Football Manager attributes guide — https://www.passion4fm.com/football-manager-player-attributes/ | guide | fetched; paraphrase |
| bent hit chances | Game Developer, Jake Solomon on *XCOM 2* — https://www.gamedeveloper.com/design/jake-solomon-explains-the-careful-use-of-randomness-in-i-xcom-2-i- | developer interview | fetched; paraphrase |
| standing orders as ranked conditions; forecast; no way out | *Unicorn Overlord* guide and review — https://www.thegamer.com/unicorn-overlord-tactics-complete-guide/ ; https://fullcleared.com/reviews/unicorn-overlord-review/ | guide; review | fetched; paraphrase |
| opaque interacting orders, rebuilt as one list | Cliff Harris, Positech blog — https://www.positech.co.uk/cliffsblog/2025/08/15/designing-the-orders-system-for-ridiculous-space-battles/ | developer | fetched; paraphrase |
| watching an engine with highlight modes | *Football Manager 26* match day — https://www.footballmanager.com/fm26/features/where-storytelling-evolves-fm26s-match-day-experience | developer | fetched; paraphrase |
| the forecast shows the computed result | Fire Emblem Wiki, *Combat forecast* — https://www.fireemblemwiki.org/wiki/Combat_forecast | wiki | fetched; paraphrase |
| clarity over features; every attack shown | *Into the Breach* postmortem and interview — https://media.gdcvault.com/gdc2019/presentations/Into%20the%20Breach%20Postmortem%20Final.pdf ; https://www.gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time- | developer | raw file and fetched interview; paraphrase |
| exact figures engage more than vague marks | *Slay the Spire* — https://en.wikipedia.org/wiki/Slay_the_Spire | encyclopedia | fetched; paraphrase |
| reasons listed for and against; too late to act on | PC Gamer on *Pentiment* — https://www.pcgamer.com/au/pentiments-biggest-success-was-making-me-think-about-failure/ | press | checked against the page; quoted |
| a consequence notice its writer disliked | Game Developer on Telltale — https://gamedeveloper.com/design/-t-m-i-preserving-the-suspension-of-disbelief-through-ambiguity | press with developer | fetched; paraphrase |
| consequences as a ruler's reports | *Suzerain* — https://www.articy.com/en/?p=4725 | developer | fetched; paraphrase |
| event marks on a time axis | *RimWorld* wiki, *History* — https://rimworldwiki.com/wiki/History | wiki | fetched; paraphrase |
| pressing and presenting; the bench's patience | *Ace Attorney* — https://en.wikipedia.org/wiki/Ace_Attorney | encyclopedia | fetched; paraphrase |
| the opponent's intent shown | *Griftlands* — https://en.wikipedia.org/wiki/Griftlands | encyclopedia | fetched; paraphrase |
| a book, because everyone knows how one works; confirmation in threes | Lucas Pope, *Road to the IGF* — https://www.gamedeveloper.com/business/road-to-the-igf-lucas-pope-s-i-return-of-the-obra-dinn-i- ; https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn | developer; encyclopedia | checked against the page; quoted |
| right-or-wrong checks get brute-forced | Game Developer on *The Case of the Golden Idol* — https://www.gamedeveloper.com/design/case-of-the-golden-idol | developer | fetched; paraphrase |
| living with a wrong conclusion | *Lacuna* — https://digitales.games/devlog/lacuna-devlog-game-design/ ; *Pentiment* — https://www.pcgamer.com/games/adventure/its-literally-impossible-to-pick-the-real-murderer-in-pentiment-because-obsidian-never-considered-having-one-youre-not-a-detective-youre-a-f-ing-artist/ | developer; developer interview | fetched; paraphrase |
| the pin board, and boards that bury the lead | *Shadows of Doubt* devblog and The Escapist — https://colepowered.com/?p=33958 ; https://escapistmagazine.com/?p=287106 | developer; press | fetched; paraphrase |
| a trial opened at any time | *Paradise Killer* — https://en.wikipedia.org/wiki/Paradise_Killer | encyclopedia | fetched; paraphrase |
| generated interiors and their special cases | *Shadows of Doubt* devblog 13 — https://colepowered.com/shadows-of-doubt-devblog-13-creating-procedural-interiors/ | developer | fetched; paraphrase |
| walked side-on; choices that led nowhere | Push Square on *Backbone* (Tails Noir) — https://www.pushsquare.com/reviews/ps5/backbone | review | fetched; paraphrase |
| side-on walking with an investigate mode | *Lacuna* devlog — https://digitales.games/devlog/lacuna-devlog-game-design/ | developer | fetched; paraphrase |
| a node map with no walking; state on one screen | *Citizen Sleeper* — https://www.gamedeveloper.com/business/how-citizen-sleeper-was-inspired-by-tabletop-rpgs-and-gig-work ; https://www.noobfeed.com/reviews/1890/citizen-sleeper-pc-review | developer; review | fetched; paraphrase |
| illustration, text and choices | *Roadwarden* deep dive — https://www.gamedeveloper.com/design/deep-dive-roadwarden | developer | fetched; paraphrase |
| the cost of writing per place | Game Developer on *80 Days* — https://gamedeveloper.com/business/-i-80-days-i-building-the-perfect-text-adventure-for-mobile | developer | fetched; paraphrase |
| a history shown on the character | *Wildermyth* developer interview — https://turnbasedlovers.com/10-turns-interview/with-wildermyth-developer | developer | fetched; paraphrase |
| heirs with traits; succession planned; continuing as the heir | *Rogue Legacy*; *Massive Chalice*; *Crusader Kings III* — https://en.wikipedia.org/wiki/Rogue_Legacy ; https://en.wikipedia.org/wiki/Massive_Chalice ; https://en.wikipedia.org/wiki/Crusader_Kings_III | encyclopedia | fetched; paraphrase |
| death that took too much | Failbetter Games — https://www.failbettergames.com/news/sunless-sea-vs-sunless-skies-death-legacies-and-repetition | developer | checked against the page; quoted |
| asking players not to reload past a failure | PC Gamer on *Esoteric Ebb* — https://www.pcgamer.com/games/rpg/my-favorite-rpg-of-2026-put-an-impossible-challenge-in-the-second-room-to-teach-you-not-to-save-scum-i-am-your-dm-trust-me/ | press with developer | fetched; paraphrase |
| a replay that shows only what the player knew | NME on a *Civilization VI* mod — https://www.nme.com/news/gaming-news/civilization-6-endgame-mod-lets-players-relive-victories-in-minimalist-form-3105796 | press | fetched; paraphrase |
| period faces as redundant information; an easy-read mode | PC Gamer on *Pentiment*'s fonts — https://www.pcgamer.com/how-pentiments-hand-crafted-fonts-give-pen-and-ink-a-voice | developer interview | checked against the page; quoted |
| text scale, plain face, navigation, a list beside a map | Xbox Accessibility Guidelines 101, 112 — https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101 ; Game Accessibility Guidelines — https://gameaccessibilityguidelines.com/basic/ | guideline | fetched; paraphrase |
| small text and its later fix | *Disco Elysium* — https://caniplaythat.com/2021/03/31/disco-elysium-the-final-cut-can-i-play-that-accessibility-review/ | review | fetched; paraphrase |
| overview first | Ben Shneiderman, *The Eyes Have It*, 1996 (IEEE Symposium on Visual Languages; peer-reviewed proceedings) — https://webspace.science.uu.nl/~telea001/uploads/VACourse/Shneiderman96.pdf | academic | raw file; quoted |
| keep users informed | Nielsen Norman Group, *Ten Usability Heuristics* — https://www.nngroup.com/articles/ten-usability-heuristics/ | usability research | page text; quoted |

**The precedents Jordan named, and how far each is used.** Pentiment, Disco Elysium, Lacuna, Shadows of Doubt
and Tails Noir are used above. **Esoteric Ebb** is used only for its stance on reloading; how it presents its
world and its checks on screen was not found. **Fire Emblem** is used for the forecast. **Football Manager** is
used for match day and for *continue*, the latter from a search summary. **Unicorn Overlord** is used for
standing orders and the forecast. **Final Fantasy Tactics and Tactics Ogre** are not used: no source on their
prediction panels was opened.

**Looked for and not sourced** (so not relied on): Football Manager's redesign for 2026 and its reception;
Final Fantasy XII's gambits; Total War's battle forecast; Persona's calendar; any game that shows a confident
chance the character believes and that is wrong; a town-at-a-glance screen (Banished, Anno, Manor Lords); and
how any game shows a subordinate's refusal of an order.

---

## 16. The critic's pass

One critic, read-only, on the model tier and effort Jordan named for reviewers, steelmanned the first draft
and what it rejects and attacked it once. It ran nothing and fetched nothing. Its corrections are applied in
both parts and were not themselves reviewed.

**Three findings changed the design.**

1. *The first way into the offer rested on a misreading.* The draft said the default offer was the sum of all
   questions and that choosing one matter cut the King's list to 5 to 30 acts. In fact the default offer is the
   first question's, and the engine hangs all standing business on that question; a later question gives a
   short list about one piece of news and no act of office. §4.2 is rebuilt on what the engine does send: the
   rows it marks as prompted by a standing occasion (26 and 86 for the King), and the tag on what each
   concerns. I re-read the pipe to confirm the critic before rebuilding it. The report's §13 carried the same
   misreading and is corrected.
2. *The office space asked for a list the plan has decided to delete.* An order is a relation read on each act
   (`10_decisions.md` O1), not a list to be filled. §4.8 now waits on that work and says so.
3. *The reveal is empty for a line that has died out.* It reads the beliefs of the living only. Keeping the
   line's beliefs past a death is named as new work (§8, §10 row 9).

**Also corrected on its findings.** The battle screen drew an enemy line, lull commands, odds and a rally the
engine does not hold or list; all four are now stated as limits. The fate strip no longer links a result to its
pick, which the earlier surface contract withdrew. `explain` does not explain a chance. The forecast moved out
of the scene and onto the act's row, since a scene opens after the act is chosen. *Let it run* is the engine's
default and not yet the person's own policy. A bystander is given account rows, not a playback. The duel's
three buttons each hide something, now said. The wait is not filled with news arriving line by line; the
engine folds a stretch whole. A control for standing rules was removed (the plan dropped the verb). The words
of chance and leaning have an owner in the engine. A plan can answer one question an ask. The count of new
engine work was four and is fourteen. Five precedents were restated or dropped, the sources missing from the
table were added, and the precedents Jordan named that are not used are listed.

**What it could not break.** No bent, hidden or world-side number. The duel adds no approach menu. The time
rulings and the stops at openings. No won-or-lost banner. The counts it could check (roles, triggers,
behaviours, posts, crowds), the re-run figures of the report's §13, and the checked quotations. No conflict with
the ratified Godot mapping, and no node named for a job it does not do.

**What it narrowed.** That *almost every gap closes by showing what exists*: about half do (§1 now says which).
That the leaning mark is a feeling: one of its six terms is the engine's prompt and is now kept out of it.

**What it did not check.** Anything by running; any web page; the ninety-day branch's code; the figures that
exist only in this session's output (17 and 14 windows, the duel's 7 asks, the 103 and 11 of the fold).
