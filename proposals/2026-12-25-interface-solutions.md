# The player's seat: interface solutions for the gameplay gaps

## Status: PROPOSED (2026-12-25). Lane: IN (GO). Reference under CLAUDE.md §0.05: a design, it changes no code, resolves nothing at runtime and ratifies nothing. Merging it ratifies nothing in it (held back, said in the pull request). One read-only critic attacked it once; its corrections are applied and were not themselves reviewed (`_part2` §16).
## Parts: this file (the answer, the evidence, the rules, the screens of a season) · `_part2` (scenes, map, world surface, endings, words, the wire, order of work, sources, the critic's pass)

Written at Jordan's request: *"design interface solutions to all gameplay issues identified. refer to best
practices in gaming and precedents"*. The issues are the thirteen gaps ranked in
`proposals/2026-12-25-gameplay-read.md` §9 (called *the report* below), after its claims were verified (its §13).

**What it changes in `engine/season/`: nothing.** It says what a Godot 4.7 client would show and what the engine
would have to hand out for it. Nothing here is built, and nothing is to be built from it until Jordan says.

---

## 1. The answer

**About half of the gaps close mostly by showing the player what the engine already works out; the rest need
new work in the engine, and this design says which.** The engine already computes, for the seated person, an
account of what they learned, a recap of what changed, the stories they are part of, signs of what is coming, a
case board, the lawful options inside a hearing with their perceived worth, and the moments in a fight or
battle at which a person may decide. None of it reaches a client, or it reaches it unlabelled. For gaps 2, 5,
8 and 11, and most of 1 and 10, the design is the interface for those readings. Gaps 3, 4, 7, 9 and 12 also
need things the engine does not yet hold or does not yet send in a usable form (`_part2` §10 lists all
fourteen).

**The loop of play this gives.**

```
 choose who to be ──▶ THE SEASON SCREEN ◀─────────────────────────────────────────────┐
                       │  what calls on you    ·  where you are   ·  what has changed │
                       ▼                                                              │
        take up something that calls      or       pick a person or place             │
        (the acts the engine marks                 (up to 11 acts, then its terms)    │
         as answering it)                                                             │
                       └──────────────┬───────────────────┘                           │
                                      ▼                                               │
                       your plan for the days ahead  ──▶  CONTINUE                    │
                                      │      the days run to the next opening, and    │
                                      ▼      stop there if something needs you        │
          a scene of your own opens (hearing · duel · battle)                         │
          decide at each window ▸ watch it resolve ▸ why it ended so                  │
                                      │                                               │
                                      ▼                                               │
                 what became of your plan, and what you have learned ─────────────────┘
                                      │
                       death ▸ an heir, or the end ▸ what was true all along
```

**Seven rules hold the design together** (§3): show only what the character holds, and say so; who or what
first, then what to do; every result names its cause where the character knows it; time runs to the next
opening and stops only for cause; one shape for every scene; orders are a separate, free business; words come
from keys, never from ids.

**Each gap and its solution.**

| gap in the report | solution | section | engine work |
|---|---|---|---|
| 1 the fate of a pick is silent | a strip, *what became of your plan*: done, dropped or waiting, each with its reason | §4.4 | new, small: a report of branches the engine already takes |
| 2 what was learned arrives unlabelled | the account as a journal, grouped by story, own deeds marked, with a recap first | §4.5 | send five readings that exist |
| 3 the player's own scenes do not open | one scene shape with three faces | `_part2` §5 | pass the host that exists; a message at each window; two filtered records |
| 4 the offer is not a choice at an office | three ways in: what calls on you; a person or place; the office's business | §4.2, §4.3, §4.8 | none for the first two; the third waits on the plan's day core |
| 5 nothing has a readable name | every id resolved by key; records, propositions and questions titled from their content | `_part2` §9 | keys for four kinds of thing; an owner for the words of chance |
| 6 the world does not answer the first acts | not an interface matter | `_part2` §12 | plan v18, whose cards are merging |
| 7 no map knowledge | the map as the person holds it, with the age and source of each belief | `_part2` §6 | one new reading |
| 8 the season in days is not on `main` | a calendar strip, a *continue* control, and the stops the branch already computes | §4.6 | the branch, merged |
| 9 scenes are thin where reachable | hearing: show what its view holds; duel: the exchanges replayed; battle: one's own units and orders | `_part2` §5 | hearing little; battle much |
| 10 death, heir, ending and reveal never arrive | a death card, a choice of heir, the ending told from where you stand, the reveal | `_part2` §8 | move the pipe to the loop that has them; keep the line's beliefs past a death (new) |
| 11 the sheet is ten fields; crowds can be played | a character sheet from the fields that exist; crowds left off by a flag that exists | §4.1, §4.7 | send fields that exist |
| 12 no world surface, no inside to fieldwork | a place panel first, walked rooms later; the case board, shown for one subject | `_part2` §5.5, §7 | who is here, as the person knows (new) |
| 13 threadwork has no path | nothing: held by Jordan | `_part2` §12 | none |

**What it asks of Jordan: nothing new.** One reading stays his to confirm, already put in the report (§10 there):
that the world surface is walked, in rooms drawn once for each kind of building. This design builds the same
data for both readings first.

---

## 2. What the design rests on

**The report, verified.** Its §13 lists what was opened and re-run. The results that shaped this design most:

| measured | figure | what it decides here |
|---|---|---|
| the King's default offer | 1,275 to 2,818 rows (1,287 to 2,831 on `main` at `64a6aa2a1`) | the default list is never shown whole |
| why it is that size | it is the offer on the first question, and the engine hangs every standing occasion on that question: the seats, the places in need, the people who may be sent or accused (`queries/world_q.py:9053-9060`) | the size is not a fault of grouping alone; it is where all standing business lives |
| the rows the engine itself marks as answering a standing occasion | 26 at the King's first ask, 86 at his second (60 of them requisitions for places in need) | the first way in is *what calls on you* (§4.2) |
| the same default rows sorted by whom or what they concern | 103 people and places; at most 11 acts for any one; only *offer a covenant* has more than a dozen variants for one counterpart (92) | the second way in is a person or place, then an act, then its terms (§4.3) |
| the King's offer when he answers a later question instead (A-48, as built) | 5 to 30 rows about that one piece of news, **none of them an act of office** | choosing a question is the way into news; it does not shrink the standing list (§4.2) |
| windows in one battle | 17 and 14 | a battle cannot stop the player at every window by default (`_part2` §5.4) |
| a duel with a decider | asked 7 times; breaking off at round 3 changed a death to a wound; 86 trace events | the duel is watched exchange by exchange with one decision a round (`_part2` §5.3) |
| the ninety-day branch on its pipe | one ask at the opening, then four notices that the days run on | *continue* and *halt* are already the protocol (§4.6) |

**Godot 4.7.1, run.** A scratch script (outside the repository) started the engine with `OS.execute_with_pipe`,
read each offer with `FileAccess.get_line`, parsed it with `JSON`, folded it into a `Tree` and replied.

| observed | consequence for the client |
|---|---|
| the round trip works; the run ended on a world hash | the seat can be a Godot client on the pipe, as `ED-GO-0010` rules |
| `get_line` on a blocking pipe waits 3 to 11 seconds for the engine | the read goes on a `Thread`, or the pipe is opened non-blocking and polled; either worked |
| every number arrives as a float; a reply of `{"pick":[0.0]}` is refused | the client sends whole numbers; the supply report's §9 item 5, seen from the reply side |
| the King's offer is 410 to 823 kilobytes; parsed in 11 to 21 milliseconds; folded into a `Tree` in 15 to 37 | folding and filtering the offer for display is cheap in the client and needs no new fact from Python |

No screen was built or drawn. Every node named in this design is one whose 4.7 page was fetched (the report
§7) or a stock control the supply report lists (its §6.4).

**What the engine already computes for a seat** (opened: `decision/sheet.py`, `queries/person_q.py`,
`queries/inputs.py`, `harness/military_menu.py`, `harness/play_surface.py`; paths under `engine/season/`):

| reading | what it holds | on the pipe today |
|---|---|---|
| `CreationRow` | id, name, `cohort`, capability, pursuits, conviction, attributes, holdings | no |
| `Situation` | budget, body, capability, pursuits, stance, conviction, scar, holdings, the questions asked | yes |
| the first question | everything standing that the person may act on, each tagged with what it is to them (an office, a place in need, a person who may be accused, a paper held) | yes, as raw pairs |
| `Offer` | rows (act, six terms, believed chance, cost) and what is withheld, with why | yes |
| `AccountRow` | a claim learned since, whether it was the person's own deed, what it replaced, whether its author is unknown, its story, how firmly it is held | no |
| `EraMarker` | year, season, who the person believes holds the realm, and how they stand to that rule | no |
| `StoryRow` | a strand the person is part of: what opened it, whom it concerns, its last move, whether it has concluded | no |
| `PortentRow` | a sign of something coming (failing, due or lapsing, an enemy placed, unrest, gone quiet), with the claims it rests on | no |
| `Recap` | since a given moment: stories opened, turned and closed; deaths; seats changed; what waits; how many changes have no known author | no |
| `DossierRow` | the case board: a claim, its record, the kind of proof, what supports it and what stands against | no |
| `Derivation` (`explain`) | how a pursuit, a stance, a belief, a body's state or a store came to be, from the person's own claims. It does not explain a chance | no; nothing calls it |
| a hearing's `View` and `Option` | the issue, turns left, the other side's live point, the room's mood and the odds as the speaker reads them; each option's move, ground, exhibit, relation, perceived worth and perceived chance | no |
| a duel's `CombatRoundView` | the round and each side's wounds and health | no |
| a battle's `FieldWindowView` | each of one's own units: strength, whether routed, whether an enemy is in contact with it, whether steady. Of the enemy, nothing more | no |
| `MilitaryMenu`, `window_menu` | what a commander may do with an army; at a window, an order of posture to each unit, withdraw, or nothing. Signals, rallies and the actions of a lull are not listed | no |
| `Reveal`, `Held` | at the end: the eras and strands as they were; and, for the living of the line only, each belief about who did a deed, who holds a seat, or a death, beside the truth | no; nothing calls it |

**Words already written for a player** (opened): a line of text on each card (`deck/weather.yaml`: *"no rain comes,
and the fields here will give little for the rest of the year"*); a line on each of fifteen battle roles
(`engine/engine_params/battle_orders.json`: *"Close shields in a line, brace against shock and hold the ground."*);
a name for each verb and each kind of event (`engine/engine_params/names.json`: *"watch a place"*, *"journey turned
back"*); templates for eras and stories (`telling.yaml`: *"the reign of {holder}, year {year}"*).

**Earlier designs in this repository** (read by a reader; classes as the report's §3 uses them):

| document | class | what is carried here |
|---|---|---|
| `proposals/2026-11-12-subsystem-audit-suite/proposals/11_GO_player_surface_contract_B.md` | PROPOSAL | the client renders typed readings and computes none; no locked options, only the person's own declines; the outcome of a person's own act is a claim in their own ledger, with no host-side receipt; a presentation is triggered by an account row of the seated person, never by the world's log; a shown person carries a legibility band and, at low legibility, no reasons |
| `…/11_GO_fidelity_and_campaign_modes.md` | PROPOSAL | a scene is played, watched or automatic, and a bystander gets account rows only; the engine gives order and grouping, never a cut, and the display cap is the client's; saving is between seasons; no derived victory screen |
| `proposals/2026-10-07-character-sheet-spaces.md` | RATIFIED (`ED-IN-0349`) | creation is a pick; a sheet shows one's own fields and claims only |
| `proposals/2026-12-24-coordination/14_days_design.md` §M.D10 | PROPOSAL, approved for now | the plan kept between stretches; one calendar; five reasons to stop |
| `.designs/systems/ui/reference/valoria_ui_ux_v4_1.md` and its set | ARCHIVED | not followed where it shows world state the character does not hold (its always-visible clocks); its journal, sheet and map keys (J, C, M) are kept as conventions |

**Precedents from games.** Two readers searched and fetched sources on 25 December; I did not open the pages.
Words are quoted only where a reader checked them against the page or the raw file; everything else is
paraphrase. The list, with each source and how it was read, is `_part2` §15.

---

## 3. Seven rules of the interface

Rules 1, 3, 5, 6 and 7 follow from Jordan's rulings and the ratified texts alone; the practice of other games
confirms them and supplies the failure to avoid. Rule 2's two routes and rule 4's one list of what waits are
taken from that practice.

| # | rule | it rests on | practice elsewhere | known failure to avoid |
|---|---|---|---|---|
| 1 | **Show only what the character holds, and say it is their reading.** Every chance, standing and map mark is a belief and may be wrong. Never bend a number | §C.11 (*"the ARITHMETIC of what the character already holds, and nothing else"*); A-49; A-141 | Football Manager shows an unscouted player's attributes as ranges that narrow; Command: Modern Operations leaves a ghosted *"last known location"*; Unity of Command II keeps its combat preview blind to hidden facts so it leaks nothing | XCOM 2 printed hit chances it had bent in the player's favour. Here a bent number could not be told from honest ignorance |
| 2 | **Who or what first, then what to do.** A list of acts is never shown before the player has said what it is about | the measured fold (§2); the first question's own tags | Victoria 3: right-click menus *"for when you know what entity you want to perform an action on"*, and lenses for when you know the act; Romance of the Three Kingdoms XIII: *"Only commands that can be given or proposed for your Status will be displayed."* | the Nielsen Norman Group advises keeping such a menu to ten or twelve items, and notes that an item removed leaves users wondering where it went |
| 3 | **Every result names its cause where the character knows it, and every refusal its reason**, in the character's terms | §C.11 (*hidden actors are hidden in their existence, never in their arithmetic*); the surface contract §3, §7 | Pentiment lists the earlier conversations that count for and against at a persuasion; Victoria 3 predicts an effect and breaks the figure down in a tooltip; Crusader Kings III nests tooltips so any term can be explained in place | Pentiment's reasons arrive only at the failing check, too late to act on (*"I hadn't made one big mistake, but many little ones that built up"*); Unicorn Overlord silently skips a turn whose condition cannot be met |
| 4 | **Time runs to the next opening and stops only for cause**, and what waits is one ranked list | `ED-IN-0518` R23; the five reasons to stop (M.D10) | Total War: Troy settled on one button listing what waits; Stellaris ranks messages by urgency; Football Manager's *continue* advances until a response is required (from a search summary of its manual; the pages were not opened) | Stellaris before the change: *"every new message has to scream as loud as the others, or louder"*; Troy's two failed tries: an end-turn button hidden until every notice was cleared, then a list nobody opened |
| 5 | **One shape for every scene:** decisions at windows, the engine's resolution watched, and a report that says why | `ED-IN-0285` (13, 16); the ratified suspension design; `ED-907` | Fire Emblem's forecast shows the computed result before committing; Football Manager's match day shows highlights with an overview screen between them; Into the Breach shows every attack before it lands | Unicorn Overlord's forecast with no way to back out was a reviewer's chief frustration; Gratuitous Space Battles' interacting orders were, by its designer's own account, a system nobody understood |
| 6 | **Orders are a separate business, free of the five**, given to named people who may refuse | A-104; `ED-IN-0518` R13; `10_decisions.md` O1, O3; `ED-FA-0059` | Romance of the Three Kingdoms: a common officer proposes, a higher one orders or approves; Distant Worlds 2 lets each domain be run by hand, by advice or by delegation | Distant Worlds 2's own manual warns of *"fighting against the default automation"* |
| 7 | **Words come from keys, never from ids**, in a plain, scalable face | `ED-IN-0284` (articulation is presentation); the exported vocabulary | Pentiment's period scripts carry only *"redundant information"* and have an easy-read mode; the Xbox guidelines ask for text scalable to twice its size and a plain alternative to any stylised face | Disco Elysium's small text drew complaints and a later fix |

Two general principles sit behind rules 2 and 3. Shneiderman's ordering for any large body of information:
*"Overview first, zoom and filter, then details-on-demand."* And the first of Nielsen's heuristics: *"The design
should always keep users informed about what is going on, through appropriate feedback within a reasonable
amount of time."*

**What the rules forbid, together.** A screen of world truth (a realm-wide clock the character has not heard
of; a faction's true standing; how near an ending stands). A printed chance the engine did not compute as the
character's belief. A greyed option with a reason drawn from the world and not from the character (the surface
contract §2: only the person's own declines are shown). A sentence written in Python. A game rule written in
GDScript (`ED-GO-0010`), which includes the line between *likely* and *unlikely* (`_part2` §9).

---

## 4. The screens of a season

Wireframes are sketches of content and order, not of styling. Names and events in them are from the runs
(Carin Vedel, a copyist at Grauwald; Almud Almqvist, the King) unless marked *for illustration*.

### 4.1 Choosing who to be (gap 11)

**The trouble.** A hundred lines of ids and weights, fifty-four of them crowds, with nothing to say who is who.

**What the player sees.** A list of named persons, grouped by station, each a card: name, what they hold (an
office, a workshop, a cause), where they live, and the two or three things they care about most. Choosing one
opens their full sheet (§4.7) before confirming.

```
 WHO WILL YOU BE?                                              [ search a name or place ]
 ── Those who hold the realm ───────────────────────────────────────────────────────────────
  Almud Almqvist     King; Duke of Valorsmark · Valorsplatz    cares most for virtue, stability
 ── Those who hold an office ───────────────────────────────────────────────────────────────
  Inge Baralta       commander for Hafenmark · Gransol         …
 ── Those who hold none ────────────────────────────────────────────────────────────────────
  Carin Vedel        copyist; of the Restoration · Grauwald    cares most for liberty, justice
```

**Why this way.** Rogue Legacy makes the choice of an heir a screen of three cards with their traits shown;
Massive Chalice has succession planned ahead from the same kind of card. Rule 2 applies even here: a person
first.

**What it needs.** *Godot:* an `ItemList` or `Tree` for the list, a `RichTextLabel` card. *Engine:* the creation
rows, which exist (`decision/sheet.py:93`), sent as the pipe's first message, with the names of the things held.
Crowds are left off by the row's own `cohort` flag `[ASSUMPTION: a crowd is not a character to play — basis:
the avatar ruling says "their character", and a seated crowd is offered no act]`.

**How we would know it works.** The list at seed 0 shows 46 persons and no crowd; every card can be read
without an id on it.

### 4.2 The season screen, and what calls on you (gaps 4, 8)

**The trouble.** The player is handed everything at once, labelled with a first question that reads *"you know
that your guard exists"*.

**How the engine really arranges it** (opened; this corrects the first draft of this design). The default offer
is the offer on the first question. The engine hangs every standing occasion on that question, and tags each
thing the person may act on with what it is to them: an office, a place in need, a person who may be accused, a
paper held. On each row it also records whether a standing occasion prompts that act. Later questions are
single pieces of news; answering one of them instead (A-48, as built) gives a short list about that news and
none of the standing business.

**What the player sees.** One home screen in three parts, with the plan along the bottom.

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│ Spring, year 1, the reign of Almud · days 19 to 36 of 90 [■■□□□]  meetings ●●●●○  letters ●●●●●  │
├─────────────────────────┬────────────────────────────────────────────┬───────────────────────────┤
│ WHAT CALLS ON YOU       │ VALORSPLATZ · the court                    │ SINCE YOU LAST LOOKED     │
│ places are in need ▸    │                                            │ Six places are starving.  │
│   (sixteen)             │  here now   Gerik Strand, lord steward     │ The Duke of Varfell has   │
│ a hearth may be founded │             Elske Almqvist, your kin       │   declared war (told by   │
│   at Auerheim ▸         │  here       the court · your household     │   your steward).          │
│ seats may be            │                                            │ Two changes have no       │
│   established ▸         │  [ the map ]  [ the journal ]  [ yourself ]│   author you know of.     │
│ people may be sent ▸    │               [ the King's business ]      │                           │
│ a place may be taken ▸  │                                            │                           │
│ ─ signs: unrest at      │                                            │                           │
│   Gransol               │                                            │                           │
│ ─ news (104) ▸          │                                            │                           │
├─────────────────────────┴────────────────────────────────────────────┴───────────────────────────┤
│ YOUR PLAN  1. send grain to Rendstad     [ continue ▸ ]     [ stop me at the next opening ]      │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```
*(the five groups under WHAT CALLS ON YOU are the King's at his second ask in the run: 60 rows for sixteen
places in need, 12 to establish a seat, 11 to send someone, 2 to take a place, 1 to found a hearth; the people
present, the recap and the sign are for illustration)*

- **What calls on you** is built from two things the engine already sends: the rows it marks as prompted by a
  standing occasion, and the tag on what each concerns. For the King that was 26 rows at the first ask and 86
  at the second, in five groups. Opening a group lists its acts; nothing here is a new list from the engine.
- **Signs** are the portents the engine reads for the person (§4.5).
- **News** is the later questions: things learned that may call for a response. Opening one asks the engine for
  the acts about it (5 to 30 for the King). Under the pipe as it stands, a reply answers one question, so a
  stretch's plan is drawn either from the standing list or from one piece of news, not both. Mixing them needs
  a new form of reply (`_part2` §10).
- **Where you are** is the world surface in its first form (`_part2` §7).
- **Since you last looked** is the recap (§4.5), shortest first.
- The top line is the era as the person holds it, the calendar (§4.6) and the two budgets of five. Orders have
  no counter because they are to cost none (§4.8).

**Why this way.** King of Dragon Pass and Six Ages give a ruler a couple of weighty choices a season and put the
situation, not the verb list, in front (Six Ages asks the player to pick the one response to focus on).
Crusader Kings III lists what needs attention as a numbered report with opportunities beside problems.
Shneiderman's order (overview first) is what the default offer breaks.

**What it needs.** *Godot:* stock containers; a `Tree` for what calls; `RichTextLabel` for the recap. *Engine:*
for the standing groups, nothing new. For news: the question choice on the pipe (the text runner's `--question`
as a reply), and the stories, so news can be grouped; the King was asked 24, then 109 to 117 questions, so
grouping is needed.

**How we would know it works.** Seated as the King at seed 0, second ask: *what calls on you* shows the 86
prompted rows in no more than six groups; every one of them is also reachable through §4.3; opening a piece of
news yields the same rows the text runner gives for that question.

### 4.3 A person or a place, then what to do, then its terms (gap 4)

**The trouble.** Most of what a person may do is prompted by nothing and sits in the flat default list.

**What the player sees.** Click a person in the room, a town on the map, or a name anywhere in the journal. A
card opens with who they are (as the character knows them) and the acts that concern them.

```
 UWE ASKELAND · copyist at Grauwald · here with you · you think ill of him
 ─────────────────────────────────────────────────────────────────────────────────────────────
  Question him closely       a meeting      about even (54 in 100), you judge       against your grain
  Question him calmly        a meeting      somewhat unlikely (44 in 100)
  Tell him ▸ (what?)         a meeting      no way to judge
  Form a tie with him        a meeting      about even (55 in 100)
  Train with him ▸           a meeting, two of your five
  ─ you cannot ──────────────────────────────────────────────────────────────────────────────
  Give him something: you hold nothing to give
```
*(for illustration: the acts and chances are those the run offered toward other persons)*

- **Chance** is the character's belief: a word and the figure together. Where the engine gave none, the line
  says *no way to judge*: honest ignorance, not a blank (rule 1). At an office seat 71% of rows have none. The
  reason behind a chance is not something the engine can yet give (`explain` covers pursuits, stances, beliefs,
  body and stores, not chances).
- **Leaning** is one mark, *with your grain* or *against your grain*, from the five terms that are the
  character's own (pursuit, stance, fit, aim, duty), each named on hover. The sixth term, the prompt of a
  standing occasion, is not a feeling and is not part of the mark; it is what puts a row under *what calls on
  you*. A player may act against their grain; the engine does not forbid it. A seat with no leanings authored
  shows no mark, and its rows are listed by cost and then by name.
- **You cannot** lists what the engine withheld and why. These are the person's own reasons, which the engine
  sends today; nothing is guessed about the world.
- An act with variants opens a **terms sheet**. The largest is *offer a covenant*: its form, the matter and the
  seat it is made from cover all 92 variants toward one person. Rows that print alike differ in a term: two
  *tell* rows to one person differ in what would be told, and the sheet shows it.

```
 OFFER A COVENANT to Torben Almqvist
  form       ( homage )( accord )( farm )( tribute )( wardship )( capitulation )( peace )( peace by letter )
  on         the creed of Valorsmark ▾
  as         ( King )( Duke of Valorsmark )
  no way to judge                          cost: a letter            [ add to my plan ]
```

A second way to the same acts is by verb (*all I may do*, searchable), for the player who knows the act and not
the object. Both views are folds of the rows as sent; the earlier fidelity proposal gives the engine order and
grouping, never a cut, and the display to the client.

**Why this way.** Measured: the King's largest default offer concerns 103 people and places, none with more
than 11 acts (§2). That is inside the ten or twelve a menu can carry. Victoria 3 names the two routes as a
principle. Slay the Spire's developers found
that exact figures engaged players more than vague marks, which is why the figure sits beside the word and not
behind a hover.

**A caution the fold does not cure.** Some rows should not be offered at all: the King may offer a
*capitulation* on his own faction's creed to his own kin. That is the engine's to fix (v18's OFFER and INST
cards), and folding only makes it less visible. This design does not treat it as solved.

**What it needs.** *Godot:* a `PopupMenu` or panel on the selected thing, a `Tree` for the by-verb view with a
`LineEdit` filter, `Control.tooltip_text` or a custom tooltip. *Engine:* nothing new for the fold. For the
person's card: how the character stands to them, which the engine computes and does not send. For the words:
an owner for where *likely* ends and *about even* begins (`_part2` §9).

**How we would know it works.** Every one of the default rows is reached in at most three steps (thing, act,
terms); apart from the map itself, no step shows more than twelve choices.

### 4.4 The plan, and what became of it (gap 1)

**The trouble.** The player sends an ordered list and is never told which picks ran. In the run, four of five
identical picks were dropped unannounced.

**What the player sees.** Acts chosen go into a plan along the bottom, in order, each with its cost. When the
days have run, the plan reports on itself before anything else is shown, and the character's own deeds of the
stretch are listed beneath it.

```
 WHAT BECAME OF YOUR PLAN
  ✓ Watch the workshop.                done
  ✗ Watch the workshop (again).        not done: you have already done this here this season
  … Question Arnlod Olafsson.          not reached: one meeting fits this stretch; it stays on your plan
 YOUR DEEDS THIS STRETCH
  You watched the workshop. You saw Uwe Askeland there.
  Your requisition at Rendstad was refused: you hold no licence for it.
```

The strip says only what the engine did with each pick. What a deed led to is told by the deeds beneath, which
are the person's own rows of the account. The two are not joined by a link, because the engine keeps none: the
earlier surface contract withdrew a host-side receipt, and no claim carries the id of the act behind it.

**Why this way.** Rule 3. The reasons already exist as branches in the engine: a repeat is removed
(`loop/deliberate.py`, `_drop_what_was_already_done`), a scene past the lap's one is not released, a refusal
arrives as the person's own record with its cause (`requisition.unlicensed`). Nobunaga's Ambition opens each
council with an action report on the last orders. The warning is Telltale's notice that a character will
remember a choice, which its own writer is reported to have disliked as heavy-handed: a fate line states what
was done with the pick and leaves the telling to the journal.

**What it needs.** *Godot:* a `RichTextLabel` strip. *Engine:* one new field with each ask: for each pick of
the last reply, done, dropped or waiting, with a reason key. On the ninety-day branch the kept plan and the
third reason to stop (*a pick can no longer happen*) already cover part of *waiting*.

**How we would know it works.** After the five identical picks of the report's run 5, the strip shows one done
and four *already done this season*; the budget shown agrees with the engine's (5, 4, 4, 4, 4).

### 4.5 The account, the journal and the reason for a thing (gaps 2, 5)

**The trouble.** What the person learned arrives as records among the questions, a fifth to two fifths of them
bookkeeping.

**What the player sees.** Three depths of the same material.

1. **The recap**, on the season screen: what changed since the player last looked, shortest first. Stories that
   opened, turned and closed; deaths; seats that changed hands; what now waits on the player; and how many
   changes have no author the character knows of. Beside it, the **signs**: what the character reads as coming
   (a store failing, a term about to lapse, an enemy placed, unrest, someone gone quiet), each with what it
   rests on. A sign is the character's reading and may be false.
2. **The journal** (J): every story the person is part of, each a thread of entries in order, the person's own
   deeds marked, hearsay marked with who told it and how firmly it is held (firm, half-believed, doubted).
   Names in an entry are links.
3. **The reason for a thing**: on a pursuit, a standing toward someone, a belief, the state of one's body or
   of a store, the claims of the person's own that it rests on, with their source and age.

```
 THE JOURNAL · the fever at the workshop                               opened this spring · still open
  day 2    A fever came to the workshop.                               you saw it
  day 2    You are hurt.                                               author unknown to you
  day 9    Uwe Askeland was at the workshop, twice.                    you watched
  day 11   Uwe Askeland laid a plot.                                   you saw it
  ── also this season ──────────────────────────────────────────────────────────────────────────────
  The King has given the accord to his son.                            told by Yrsa Vossen · half-believed
```
*(the days and the last line are for illustration; `main` has no days yet)*

Bookkeeping records (that a thing exists, that it was seen) are not entries. They are what makes a name a link.

**Why this way.** Lucas Pope gave Return of the Obra Dinn a book *"Because everyone knows how a book works"*.
RimWorld's history ties event marks to a time axis; Suzerain returns consequences as the reports a ruler would
be given. Crusader Kings III's stated aim for nested tooltips is that difficulty should come from play, not from
hunting for the number.

**What it needs.** *Godot:* `RichTextLabel` with `meta_clicked` for links, a `Tree` of stories. *Engine:* send
what exists: the account rows since the last ask, the recap, the stories, the portents and the era marker; and
answer a request to explain a value (`explain`, for the five kinds it covers).

**How we would know it works.** Every journal entry is one account row of the seated person and nothing else
(the surface contract §7); deleting the world's log from the client's reach changes nothing on screen.

### 4.6 Time: the calendar, continuing, stopping and waiting (gap 8)

**The trouble.** On `main` the player is asked at every lap while budget lasts, with no calendar. The ruled
season of ninety days is on a branch. And the engine takes seconds to minutes between asks, during which the
player is shown nothing.

**What the player sees.**

- **The calendar strip:** five stretches of eighteen days, the present one lit; on it, what is firm (a hearing
  the player is called to), what is asked (a meeting sought, not yet answered), and what is the player's own
  intent. Letters and orders sent show the last word had of them, or *no word yet*.
- **Continue.** The days run to the opening of the next stretch. There they stop for one of five reasons the
  engine already names: something of the player's begins; something asks an answer; a pick can no longer happen
  or a letter lapsed; force was used on them; the season ended. The stop is a card that says which. With no
  reason, the next stretch begins and the strip moves on.
- **Stop me at the next opening,** for the player who wants to look around whatever happens.
- **When somebody comes to the player,** a card with their name and matter and three answers: yes, no, another
  day.
- **While the engine works,** the strip shows the stretch in progress, and the journal, the map and the sheet
  stay open to read. The news of a stretch arrives when it ends, not during it: the engine folds a stretch
  whole.

```
 THE DAYS STOP · day 37, the opening of the third stretch
  Arnlod Olafsson has come to you about the fever at the workshop.
  [ hear him ]   [ not now ]   [ another day ▾ ]
```
*(for illustration)*

**Why this way.** This is the branch's own protocol, seen in the run: one ask at the opening, then a notice for
each stretch that the days run on, each answerable by a halt. Total War: Troy's finding decides the form of
what waits: one button that lists it, neither a blocker nor a list nobody opens. Stellaris' ranking of messages
decides the rest: news that asks nothing is a line in the journal; only the five reasons stop the days.

**What this does not promise.** Stopping in the middle of a stretch the moment something happens was dropped
from the active plan (`workplans/valoria_workplan_v17_part2.md:503`). The stops are at openings.

**What it needs.** *Godot:* a `ProgressBar` or drawn strip; a `Thread` for the read. *Engine:* the branch
(`calendar`, `why`, `sent`, `kept`, `runs_on`, and the approach it describes), merged. The run saw the first
five; no one came to Carin, so the approach message was not seen.

**How we would know it works.** A season at Carin's seat with an empty plan reaches its end with one stop (the
opening) and four passing notices, as the run did; with *stop me* set, five.

### 4.7 The character sheet (gap 11)

**The trouble.** Ten fields reach the seat. The person record holds attributes, skills, heritage, age, traits,
scars, convictions and ties that the player never sees.

**What the player sees.** One sheet (C), four tabs.

| tab | content | from |
|---|---|---|
| who you are | name, age, heritage, station, where you live; body and its ceiling; scars | the person's own fields |
| what you can do | the attributes and the skills, each with a line of what it is for | `attributes`, `capability`, and `describe`, which exists and nothing calls |
| what you care about | pursuits as a short ranked list in words (*liberty above all, then justice*), convictions, and how decisive the person is | `pursuits`, `conviction`, `decisiveness` |
| whom you are bound to | kin, oaths, service, causes; for each person, how you stand to them and why | holdings, stance, and the standing the engine computes from one's own claims |

Growth is shown as events on the sheet (*you have grown in argument, after the hearing*), not as a bar that
fills: skill rises by doing and by training, as the engine has it.

**Why this way.** Citizen Sleeper puts the whole of a character's state on one screen; Wildermyth shows a
character's history on the character. The ratified sheet design fixes the limit: one's own fields and claims
only. Wording follows A-98 (a learned rank is a *skill*).

**What it needs.** *Godot:* `TabContainer`, `ProgressBar`, tooltips. *Engine:* send the fields of the sheet it
already builds for a seat (`DevelopmentSheet`: attributes, heritage, decisiveness, tenures), and the gloss.

**How we would know it works.** Nothing on the sheet differs between two clients given the same person; nothing
on it is about anyone else's interior.

### 4.8 The office and its business (gap 4, the ruler's half)

**The trouble.** Orders to subordinates sit in the same list as everything else and compete for the five,
against A-104. The King's two seats double many rows.

**What is already decided.** An order is not a list of verbs. It is a relation read on each act: the same act is
an order, and free, when the person it is addressed to holds a seat under yours, is sworn or retained to you,
or is a unit you command (`proposals/2026-12-24-coordination/10_decisions.md` O1). The empty list in
`rosters.yaml` is to be deleted when that relation lands, and the active plan says nothing is added to it
(`workplans/valoria_workplan_v17_part3.md:34`). Every order is carried out by a named person who spends their
own days (O3), and may refuse (`ED-FA-0059`).

**What the player sees.** A separate space, open only to a person who holds a seat.

```
 THE KING'S BUSINESS                                    orders cost none of your five meetings
 acting as  ( King )  ( Duke of Valorsmark )
 ── under you ────────────────────────────────────────────────────────────────────────────────────
  Gerik Strand, lord steward · Inge Baralta · Peder Almstedt · …        [ give an order ▸ ]
 ── orders out ───────────────────────────────────────────────────────────────────────────────────
  to Gerik Strand        carry my writ to Gransol       sent day 4     obeyed, day 11
  to Inge Baralta        muster at Kronmark             sent day 9     no word yet
  to Peder Almstedt      convene the council            sent day 9     refused · why?
 ── petitions waiting (3) ─────────────────────────────────────────  [ answer them in turn ]
 ── the army ▸
```
*(for illustration: the persons hold these offices in the run; the orders are invented)*

- *Under you* is the list the relation gives: whom an act would reach as an order. Choosing one opens their
  card (§4.3) with the acts that would be orders marked as free.
- Petitions are answered in a batch, free (R2: first replies are free).
- The seat acted from is chosen once at the top, not on every row. In the King's offer 307 of 745 acts were
  listed twice for this reason.
- Changing a standing rule of a place or office is ruled free (R15), but no act does it and the plan has
  dropped the verb, so the space has no control for it.
- The army's own space is `_part2` §5.4.

**Why this way.** Rule 6. Romance of the Three Kingdoms XIII puts proposing and ordering on one screen and
shows only what a status allows; Nobunaga's Ambition opens each council with a report on the last orders. Six
Ages keeps its advisors' faces on screen and lets their advice be self-serving, which is the right model for a
subordinate who may refuse.

**What it needs.** *Godot:* `TabContainer`, `Tree`. *Engine:* the relation (the plan's day core), and with it
who stands under the seated person; the *sent* rows, which the branch computes. **This screen waits on that
work.** Until then `dispatch`, `issue` and `warrant` appear on a person's card as any act does, and cost a
meeting.

**How we would know it works.** A seat-holder who gives ten orders in a season still has five meetings; each
order shows a named executor and ends in *obeyed*, *refused* or *no word*; the same act aimed at a peer costs a
meeting.
