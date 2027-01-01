# How era, regime of truth, strife, arc, story and event would work

## Status: PROPOSED. A map of adopted cards and of the 27 December account; merging it ratifies nothing and adds no work. Nothing was run for it.

**Where each piece stands is marked like this.**

| mark | meaning |
|---|---|
| **today** (solid boxes) | in the code now |
| **planned** (dashed boxes) | in an adopted card of workplan v19 (parts 4, 8, 10, 11), not built |
| **account only** (dotted boxes) | in the 27 December account of era and regime, with no card |

Sections 1 and 8 and the first diagram of section 7 show how the pieces are *meant* to fit; their solid boxes do not mean built.

## 1. The one rule underneath

Only **events** are stored. Story, arc, strife, regime and era are ways of **reading** the record. A reading
changes play only where something carries it to a person: news they hear, an office that is asked, a rule
a court applies.

```mermaid
flowchart TB
  A["a person's act, or hardship from nature"] --> E[("EVENT\nstored, dated, with its causes")]
  E --> ST["STORY\nacts answering acts"]
  E --> AR["ARC\none life or place over years"]
  E --> SF["STRIFE\na trouble not yet answered"]
  E --> RG["REGIME OF TRUTH\nthe rules by which a claim counts as true"]
  E --> ER["ERA\nwhat the peninsula argues over"]
  ST -->|"prompts an answer"| P["a person deciding"]
  AR -->|"their own want weighs"| P
  SF -->|"a called card asks the holder and the sides"| P
  RG -->|"what is required, said and believed"| P
  ER -.->|"nothing: it only selects what is remembered"| P
  P --> A
```

| scale | the question it answers | lasts | stored? | what it may change | what it may never do |
|---|---|---|---|---|---|
| event | what happened | a day | yes | who hears; how large it reads | |
| story | what was this in answer to | seasons | no | prompt an answer | pay twice for one grudge |
| arc | what is this life bending toward | years | no | weigh a person's own want | be built as a thing (13 September ruling) |
| strife | what is unsettled here | seasons | no | give an occasion to holder and sides | choose or act for anyone |
| regime of truth | what can count as true, how it is tested, and who may say | years, as far as it reaches | no | what is required, said, believed | add a hidden bonus to a roll. (A court's rules of proof do set how hard a case is, and what people think of a faction affects how hard they are to recruit.) |
| era | which fundamental question is being fought | generations | no | what the chronicle keeps together; whether the game may end | add up private convictions; weigh unseen on a choice |

"Smaller spans hold harder" (ruled 24 December) is the order of pull: something just done to me, then my
own want, then a trouble I am merely in.

## 2. Event: how one thing that happens travels

```mermaid
flowchart TB
  A["ACT: who, what, to whom"] --> E[("EVENT")]
  E --> W{"does each person present notice?\n(a draw)"}
  E --> R["riders, letters, proclamations, telling"]
  W --> H["a HEARER holds a claim,\nwith how far they trust it"]
  R --> H
  H --> T["credit: the teller's past accuracy\nand whether they hold the same side"]
  H --> C1["planned: the side is read from the faction the teller\nis sworn to, not their private creed"]
  W --> M["seeing an act against one's creed marks the watcher"]
  H --> Q["a question the hearer may take up"]
  E --> B["planned: does it bear on a tenet?\nworked out from the act"]
  B --> CH["planned: the chronicle keeps it\nunder that tenet"]
  class C1,B,CH planned
  classDef planned stroke-dasharray: 6 4
```

The same event is different things under different rules. From a real run, the Confessor against the
leader of the Restoration:

| what happened | under the Church | to a follower of the Restoration |
|---|---|---|
| she refuses his questions | silence admits (a rule in the game today) | she owes him no answer |
| he sits in judgment on his own adversary | he has the standing to say what is true | the court is a weapon |
| the finding against her | she is named, and owes | a name she refuses, or carries as a badge |
| his tales in the Church's own city | believed | slander |

Today the first row's rule is carried (in an inquisition), and the fourth in part: a tale is believed more by those who share the teller's creed. Planned: a speech is judged by what each hearer believes. Giving one *deed* two names, one for each side, is **account only**.

## 3. Story: one act answering another

```mermaid
flowchart TB
  D["a deed done to me, my kin,\nmy lord or my town"] --> H["I hear of it\n(if news reaches me)"]
  H --> P["planned: prompted for two seasons"]
  P --> K{"I choose, among all my options"}
  K -->|"go to law, challenge"| X["presses the matter"]
  K -->|"forgive, offer a settlement,\ncomplain to their superior, say it aloud"| Y["planned: made likelier, because\nill feeling does not already do it"]
  K -->|"something else"| Z["not answered this time;\nit stays open"]
  X --> D2["a new deed, recording what prompted it"]
  Y --> D2
  D2 -->|"reaches the other side"| D
  D2 --> END["CLOSED: judgment, pardon, settlement kept,\nforgiveness, or nobody left"]
  class P,Y planned
  classDef planned stroke-dasharray: 6 4
```

Today an act can record what prompted it, but nothing links those into stories, so the story column of
the game's own span report is empty. Planned: the chronicle tells a season as troubles and stories,
largest first. A story never closes by going quiet.

## 4. Arc: one life or place over years

```mermaid
flowchart TB
  AIM["a person's aim"] --> W["their own want weighs\nin every choice it touches"]
  W --> ACTS["acts over many seasons"]
  ACTS --> REC[("events")]
  REC --> READ["read afterwards: what this life bent toward"]
  TR["troubles that stood in a town, one after another"] --> PLACE["today, in a report: read as the town's arc\n(planned: told in the chronicle)"]
```

No arc is stored and none pulls a person toward an ending shape. A settlement chooses nothing, so its
arc is only told.

## 5. Strife: from trouble to card to close

Today the game reads six kinds of trouble (contested seat, civil war, foreign war, occupation, dearth,
hunger) and, separately, quarrels linked act to act. All but hunger bear on the eras and hold off the
ending. War, dearth and hunger can change how a court sits: under war it is shorter, graver and more
unruly. The linked quarrels weigh on which matter a person takes up, and are put before some who have
not heard. No card is called.

```mermaid
flowchart TB
  O["an opening event"] --> S["a TROUBLE stands:\nkind, place, sides"]
  S --> L{"past its line?"}
  L -->|no| S
  L -->|yes| C["planned: a called card,\nwritten once"]
  C --> N["news of it travels like any news"]
  N --> HO["the holder is asked to act"]
  N --> SI["each side is asked to act"]
  HO --> G{"a gathering is called?"}
  G -->|yes| DEC["it hears the trouble and may decide\nthe card's question"]
  G -->|no| MEM["the refusal is remembered"]
  SI --> OWN["people press or settle by their own acts"]
  DEC --> CL{"closing event?"}
  OWN --> CL
  MEM --> OWN
  CL -->|no| S
  CL -->|yes| OVER["over, and held to be over\nonly by those who have heard"]
  class C,N,HO,SI,G,DEC,MEM,OWN,OVER planned
  classDef planned stroke-dasharray: 6 4
```

**Three ways a card is called** (planned). One card stands in a place at a time.

```mermaid
flowchart TB
  T["THRESHOLD\none trouble past its line in one place"] --> A["that place's card, to its holder"]
  D["DENSITY\nthe same kind in more than half a larger place's parts"] --> B["one card at the larger place,\nnot one in each town"]
  S["SATURATION\nthree or more kinds in one place"] --> C["one card naming them all,\nto the holder and the holder's superior"]
  class T,D,S,A,B,C planned
  classDef planned stroke-dasharray: 6 4
```

A card carries a kind, a sentence and a question. It carries no acts, no date, no outcome and no name.

Each of the three kinds must be past its own line. If a new kind crosses while a card is open, people are
told and prompted under the same card. If the seat is empty, the next officer up is looked to.

## 6. Regime of truth: what it does to a person

A regime of truth is Foucault's "general politics" of truth: which kinds of statement function as true; how
true is told from false; how each is sanctioned; which ways of getting at truth are valued; who is charged
with saying what counts. It is those rules and arrangements, not an institution and not a belief. The picture
below shows only what it does to a person. The 27 December account adds a test for a faction's: it has one
only as far as its courts, schools, records or rites **bind people who never agreed to it**. One that merely
believes has a creed.

```mermaid
flowchart TB
  I["an institution: a court, a church, the crown's bench"]
  I --> SUB["SUBJECTED: what can be required of me,\nsaid of me, done to me"]
  I --> FIY["SUBJECTIFIED: who I become by answering"]
  SUB --> V["a court's rules of proof\n(one rule set per court)"]
  SUB --> LW["planned: a law on worship that\nsomeone can be charged under"]
  FIY --> NM["planned: a finding on a matter of faith\nmarks my creed"]
  FIY --> ACC["account only: accept the name,\nrefuse it, or carry it as a badge"]
  FIY --> CLOSED["account only: show me the closed option,\nwith what I was taught about it"]
  NM --> CV["what I hold shifts;\nI decide from that"]
  CV --> RITE["planned: keep a forbidden rite, openly or in secret;\nit may be broken up"]
  RITE --> BACK["account only: enough people bring no case,\nand the court's word counts less"]
  class LW,NM,RITE planned
  class ACC,CLOSED,BACK account
  classDef planned stroke-dasharray: 6 4
  classDef account stroke-dasharray: 2 3
```

Today the code calls "regime" the faction on the throne. The planned era card **deletes** that reader. A
regime of truth needs no object of its own in the code: it is the courts' proofs, the laws, the names and
whose word is weighed, taken together.

One neighbour stays: which rules of proof apply still follows the faction on the throne. Under the Crown
this changes nothing. Under a Church or guild ruler it would change every court. **Whether each court
should keep its own rules is held for your word** (part 10, section 5).

## 7. Era: the question being fought

The ruled meaning (27 December): the space in which regimes contend, always present, known by major
changes in its fundamental tenets.

```mermaid
stateDiagram-v2
  [*] --> Given: cared about, uncontested
  Given --> Open: someone breaks with it
  Open --> Closed: one position rules and it holds
  Open --> Turned: the ruling side changes and it holds
  Closed --> Open: reopened by those shut out
  Turned --> Open
  Given --> Faded: nobody cares any more
```

A **turning** or a **closing that holds** ends one era and begins the next. A war or a death alone does
not.

This first diagram is **account only**. The cards build one reading of the faith and two ways an era ends:
the ruling faith changes, or its quarrel stays settled two seasons. No card builds "given" or "faded".
The faith does not start as a given: about 10 of the 37 towns are divided when the world is built.

```mermaid
flowchart TB
  L["today, in a report only: how far apart are\nthe townspeople? (one figure a town, 0 to 2)"] --> OPEN["planned: the faith is OPEN"]
  S["planned: does a law or an occupier forbid\nwhat one of the town's crowds holds? (yes or no)"] --> OPEN
  R["account only: how far apart are the institutions\nthat decide for people? (your sum)"] -.-> OPEN
  OPEN --> D["planned: a disputation or a law on worship"]
  D --> T{"the ruling side changes,\nor the quarrel is settled two seasons"}
  T -->|yes| NEW["planned: a new era; the chronicle says who was shut out"]
  T -->|no| OPEN
  SHUT["planned: a law or an occupier forbids\nwhat MOST of the peninsula holds"] --> END["planned: the game cannot end until it is lifted,\nor people are won over"]
  class OPEN,S,D,NEW,SHUT,END planned
  class R account
  classDef planned stroke-dasharray: 6 4
  classDef account stroke-dasharray: 2 3
```

**Only the faith is planned as an era question.** Caste is in the data, and the ending card will count
the towns that still hold their southern Einhir lower, for the game's ending only; nothing yet says who
stands for or against it. The Altonian order has one crowd for it and none against (held for you). Form of
government waits too. Already in the code: the Church stands publicly for Solmund's faith and the
Restoration for the old one (the Restoration's is an assumption for you to correct), though no character
acts on the town figure yet. Today an era is named war or peace and is cut by war.

## 8. Up and down between the scales

```mermaid
flowchart TB
  ERA["ERA"] -->|"which questions are alive"| REG["REGIME OF TRUTH"]
  REG -->|"what a deed is taken to be"| STR["STRIFE"]
  STR -->|"who is asked to act"| STO["STORY"]
  STO -->|"the next act"| EV["EVENT"]
  EV -->|"an answer cites it"| STO
  STO -->|"unanswered, it stands as a trouble"| STR
  STR -->|"a law or finding changes who rules the question"| REG
  REG -->|"the ruling side turns and holds"| ERA
  ARC["ARC"] --- STO
  ARC --- STR
```

Downward pull is mostly carried today, as force: war empties stores, orders go out. **Upward pull mostly
is not**: nothing yet adds small changes into a larger reading.

## 9. One thread read at every scale

| scale | the Confessor and the Restoration's leader | carried |
|---|---|---|
| event | questions refused, a proclamation, a duel, a finding, tales spread | today |
| story | each act answers the last; her followers are given the occasion to answer the wounding | acts today; her followers planned |
| arc | the Confessor's years of pursuit; her rise or fall | read today, unnamed |
| strife | a town divided between two faiths; a creed quarrel with a called card | the division is measured today; the trouble and its card are planned |
| regime of truth | whose court, whose word, what name sticks to her | partly today; naming planned |
| era | the whole thread bears on the faith, so the chronicle keeps it together and drops an unrelated brawl; nothing turns, so it is strife inside the era | planned |

## 10. What the adopted cards would not deliver

1. **Your measure of an era has no card.** The sum of distances between what institutions apply needs
   each institution to hold a stance. The cards measure only how townspeople divide, and whether something
   a crowd holds is forbidden (yes or no). Nor do they count what people do in public, the third thing you
   ruled the era is measured from.
2. **Little reads the arrangements of truth together**, or lets use change them. See section 6.
3. **One tenet of the three you named.** Caste and Einhir against Altonian order wait for your word on
   who opposes what and which crowds hold each side.
4. **No card gives an era a name drawn from what it was about.** War and peace go, but the older names
   left in the game ("the reign of ...", "the civil war, year ...") would then be used, so an era could
   still be called after a war.
5. **A turn may never be seen.** Test runs reach six or seven seasons, and a turn needs a ruling side to
   change and then hold.
6. **News does not travel further because it touches the faith.** One carrier is planned: a parish priest
   is prompted to speak where a law of the Church is broken (the card most likely to slip). Envoys and
   partisans doing the same is account only.
7. **Courts' own rules** are held for your word (section 6).

One older point is still open: whether a trouble may prompt someone who has not heard of it (the
question in `2026-12-28-game-map-critique.md`).

## Sources

`workplans/valoria_workplan_v19_part8.md` (strife, tilt, telling), `_part10.md` (era, regime, called cards),
`_part11.md` (later amendments); `proposals/2026-12-27-era-and-regime-of-truth/fable_unified.md`; rulings
ED-WR-0115 to 0122. The plan's own figures are quoted nowhere here as measurements of mine.
