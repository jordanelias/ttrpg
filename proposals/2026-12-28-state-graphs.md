# What can change in the game, and what cannot: state graphs in six directions

## Status: A reading of the game as it runs, 28 December 2026. Reference only. Nothing here is built or ruled by being written.

**What was done.** Three worlds were run for twelve seasons each. Of the 504 outcomes the acts can declare,
117 never happened in any of them. Six readers each took one direction and tried by hand every step that had
never happened. One critic then tried to disprove their claims and re-ran them.

**Which version.** The long runs used this branch. The main branch has moved since (town walls, armies,
supply, officials and more have landed). Where a finding was re-checked on main it says so; main was only run
for one season in each of three worlds, so those checks are small.

**"Planned"** means an item in the current workplan (named in brackets) already owns the fix. **"No owner"**
means none was found by keyword search, which is not proof that none exists.

## 1. The ten that matter most

| # | what is wrong | planned? |
|---|---|---|
| 1 | A duke who walks out of their house keeps the seat and the land, and the house loses all ten of its towns. It happened in one run (a senior jarl walked out, then inherited the duchy). Same on main | no owner |
| 2 | Wars start and never end: six declared, none ended. Peace is offered on paper and never chosen. Same on main | war and peace |
| 3 | Prisoners almost never get out: 16 taken, 1 released, 3 died held, 12 still held. 21 of 34 post-holders cannot release anyone | war and peace; petitions |
| 4 | A grant of rights or land never says which place it is about, so much of what it promises is never owed (0 of 108 grants named a place; 0 of 169 on main) | no owner |
| 5 | A refused order can never be taken to court. The law lists the offence and a court would accept it, but nobody is ever offered the chance | no owner |
| 6 | Most complaints go to someone who cannot hear them. 517 of 599 never reached a court. On main, one world over six seasons: 19 of 31 went to a judge who cannot reach the person complained of | petitions |
| 7 | Nothing from below can remove a superior. 92 plots were laid and none can act. No petition or rising removes anyone | motions; elections are left out of the plan |
| 8 | Warrants never lead to an arrest (3 warrants, 0 arrests, 0 confessions). Arrest works when set up by hand | arrest |
| 9 | An army whose commander dies goes into the dead person's private estate. A great seat's army passes on when the seat is claimed (read in the code, not run); another's can go to kin as property. In between, nobody is offered it. A power that starts with no army is never offered the act of raising one | no owner |
| 10 | Food in a hall, household or granary never feeds the town around it: a town starves beside its own full granary. Same on main | no owner |

## 2. The rest, by direction

| direction | what is wrong | planned? |
|---|---|---|
| orders | Every written order is a grant of some kind. An errand's "send grain" or "mend it" is dropped from the written order | orders |
| orders | Turning down a grant that asks nothing counts as disobeying, and three seasons of it can open a dismissal (shown by hand) | no owner |
| orders | Most refusals cannot cost the refuser a post: about 53 of 380 were by someone whose post the giver could strip | orders |
| orders | How well an order was drawn up made no difference to whether it was obeyed (30% and 31%) | no owner |
| orders | An unpaid charter fee, homage fee or yearly trade-right rent is never held against anyone. An unpaid lease rent is noticed, but no act answers it | grievance cards, in part |
| orders | "Read the order another way" is offered constantly and almost never possible (1207 of 1225 tries refused) | no owner |
| orders | 600 of 690 attempts to hand over goods were refused. The one refusal checked on main was because people are offered goods from a store they are only standing in | no owner |
| orders | Every oath sworn for a term runs out and none was renewed by paying. People can swear again | the payment prompt is to be deleted |
| from below | Nobody can join a house; all 252 attempts in a sample were refused | joining |
| from below | A newly admitted member would at once become head of the house, over the duke (hidden until joining exists) | war and peace; it should land no later than joining |
| from below | A rising achieves almost nothing: 16 tries, 1 success that changed nothing | rising |
| from below | 15 of 16 riot tries were by named nobles, 12 of them one person in one world, on hunger remembered from years before | rising |
| from below | Sworn followers never quit | left out of the plan by name |
| lives | One person died in each world, all three as prisoners. Too few to say captivity causes it | |
| lives | Prisoners are still offered journeys and acts of office and refused: about 500 journeys, most by one person; 334 acts of office | arrest |
| lives | Papers are almost never removed: each world holds 1600 to 2300 after twelve seasons. Only orders will ever lapse | orders only |
| lives | Two foreign posts can never be refilled once their holder dies. No office can ever be abolished. No new person ever appears | cast: joining; the rest no owner |
| lives | Nobody ever starts a fight to the death (5 tries, all refused) | no owner |
| war | When the target of a plot dies the plot stays, and the plotter cannot plot against anyone else | motions |
| war | No war is needed to occupy or burn a town, and occupations pile up | war and peace |
| war | Sabotage never happens: it works by hand and nobody is offered it | grievance cards |
| places | A building wrecked by a riot is never offered for repair unless someone had already heard it was worn | rising removes riot damage |
| places | A smithy ordered from a distance is begun and never finished, and nobody in its town knows it is there | no owner |
| places | The capital starts over-full, so its crowds cannot grow and the King's guard can only shrink | left out of the plan by name |
| courts | A person a court elects to an office is then thought less of, as if convicted (by hand; play does not reach it yet) | no owner |
| courts | Most verdicts are on complaints, not charged crimes, and every one of those made the accused serve the judge's office (29 of 40) | sentences |
| courts | The accused is almost never handed the summons (1 of 16), and ignoring one costs nothing | no owner |
| courts | More matters died waiting (46) than were decided (63: 40 ruled, 23 dismissed) | |
| courts | A banned office-holder keeps the office and keeps judging. This is written into the code on purpose | yours to change if unwanted |
| courts | The King can be brought before no court | motions |

**Already fixed on main** since the long runs: armies can now recruit; starting armies have their people in
units; towns can be besieged and surrender; starting armies and units raised by an order are capped in size.
Whether armies are ever ordered, shrunk or sent home on main was not checked.

## 3. What held up

Levies move grain. Errands move people. Silence counts against the person ordered. A third season of refusal
really opens a dismissal. Harvest, eating, and hunger starting and ending all work. Agreements between two
people can be drafted, handed over, accepted and released. A forgery, plot or wounding that is seen can be
charged, tried and sentenced, and a pardon ends the sentence. Offices are filled, lapse, are stripped,
resigned and claimed. Sickness, tending, roads and migration work.

## 4. The graphs

A number on an arrow is how many times it happened in the three worlds. **BROKEN** means the step is promised
and cannot happen. A dotted arrow has never happened in play.

### 4.1 From the top: an order

```mermaid
flowchart TB
  L["a lord"] -->|"writes an order: 1472"| O["a paper: always a grant; 0 name a place (BROKEN)"]
  L -->|"sends a person: 282"| E["an errand; what to do there is dropped"]
  O --> K{"the answer (1754 orders)"}
  E --> K
  K -->|"889"| OB["obeyed"]
  K -->|"380"| RE["refused openly"]
  K -->|"448"| PO["put off, misread or failed"]
  K -->|"37"| NA["no answer"]
  OB -->|"114"| MV["somebody actually moves"]
  RE -->|"3 seasons"| DIS["dismissal open"]
  DIS -->|"only if the giver can strip the post"| ST["stripped"]
  RE -.->|"BROKEN: never offered"| CT["court"]
```

### 4.2 From below: complaint, rising, joining, leaving

```mermaid
flowchart LR
  P["a complaint is written: 599"] -->|"94"| CO["put before a court"]
  P -->|"517"| SIT["sits for ever"]
  CO -->|"22 upheld, 18 dismissed"| END1["ruled"]
  H["a town goes hungry: 33"] -->|"riot tries: 16"| RI["1 success, which changed nothing"]
  OUT["outsider"] -.->|"BROKEN: every attempt refused"| MEM["member of a house"]
  MEM -->|"walks out: 8"| GONE["keeps post and land; the land belongs to no house"]
  PL["plot laid: 92"] -.->|"no way to act"| SUP["superior removed"]
  SW["sworn to a seat: 196"] -->|"term runs out: 262"| FR["free"]
```

### 4.3 Up and down a life: person, office, paper

```mermaid
stateDiagram-v2
  [*] --> Alive: built at the start only
  Alive --> Held: 16
  Held --> Alive: pardoned 1
  Held --> Dead: 3
  Alive --> Dead: never in these runs
```

```mermaid
flowchart LR
  N["new office"] -->|"founded: 36"| V["vacant"]
  V -->|"appointed 88, claimed 1"| H["filled"]
  H -->|"term lapses 26<br/>stripped 13<br/>death 3, resigned 1"| V
  V -.->|"two foreign posts"| NF["never filled again"]
  H -.->|"no way"| AB["abolished"]
```

```mermaid
flowchart LR
  W["paper written or forged: about 1500"] -->|"destroyed: 112"| X["gone"]
  W -->|"everything else"| Y["held for ever"]
```

### 4.4 Side to side: war, towns, plots

```mermaid
stateDiagram-v2
  [*] --> AtPeace
  AtPeace --> AtWar: declared 6
  AtWar --> AtPeace: never (0 of 6)
```

```mermaid
flowchart LR
  T["town"] -->|"soldiers arrive, war or not: 59"| OC["occupied"]
  OC -->|"they leave: 21"| T
  OC -->|"8"| SE["seized"]
  OC -->|"1"| RZ["razed"]
  OC -.->|"no way"| PC["freed by a peace"]
```

```mermaid
flowchart LR
  A["army"] -->|"commander dies"| B["goes into their private estate; nobody is offered it (BROKEN)"]
  C["power with no army"] -.->|"never offered"| A
```

### 4.5 Place to place: food and buildings

```mermaid
flowchart LR
  F["field or harbour"] -->|"590 harvests"| TS["town store"]
  UP["stores above, and neighbour towns"] --> CR(("crowds eat"))
  TS --> CR
  TS --> HH["hall, household, granary"]
  HH -.->|"BROKEN: never feeds the town"| CR
```

```mermaid
flowchart LR
  BG["ordered: 8 begun"] -.->|"worked on: never in play"| ST["standing"]
  ST -->|"storm or wear (sabotage never in play)"| DG["damaged"]
  DG -->|"harbours repaired: 14"| ST2["standing again"]
  ST -->|"riot: 1"| RT["wrecked by a riot"]
  RT -.->|"BROKEN: repair never offered"| ST2
```

### 4.6 Across scales: a deed to a sentence

```mermaid
flowchart TB
  D["a wrong done"] -->|"someone holds who did it"| Q{"taken where?"}
  D -.->|"a refused order: nobody can name the refuser (BROKEN)"| NOPE["nothing"]
  Q --> CM["complaint: 94 reach a court"]
  Q --> CS["a judge opens a case: 16"]
  CM --> DK["on a court's list"]
  CS --> DK
  DK -->|"46"| LP["lapses unheard"]
  DK -->|"23"| DM["dismissed"]
  DK -->|"40"| RU["ruled against"]
  RU -->|"29, from complaints"| SV["serves the judge's office"]
  RU -->|"3"| CU["custody"]
  RU -->|"4"| BA["banned, still holds office"]
  CU -->|"pardon: 1"| FREE["freed"]
  BA -->|"pardon: 4"| FREE
```

## 5. Not checked

A war passing to an heir; delivery of a peace letter; why 51 marches were refused after setting out; why
attempts to hand over goods fail; whether the accused learn of a case some other way; how a convicted person
and their friends behave afterwards; how complaints travel over distance; anything on armies, stores or
petitions over a long run on main.
