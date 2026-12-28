# How Valoria runs: a map of structures and behaviour

Reference only. The code is the mechanism; if this page and the code disagree, the code is right.
Read from `engine/season/` and `modules/` on 2026-12-28, with seeded runs of the built realm.

**Reading the diagrams.** A solid line was seen to run, or is called from the season loop. A dashed line
exists in code or data but was not seen to fire. "Shipped off" means a setting disables it.

## 1. The whole game in one picture

Behaviour happens inside structures. Structures decide what a person can attempt; the true world decides
whether it works; what happened is noticed by some people and not others; what they noticed raises the
next thing they attempt. Some behaviour rewrites the structures themselves.

```mermaid
flowchart TD
  S["STRUCTURES<br/>places, offices, oaths, factions,<br/>calendar, venues, bodies, goods"]
  K["PRIVATE KNOWLEDGE<br/>each person's own claims"]
  C["CHOICE<br/>a question, options, a ranking"]
  A["ACT<br/>one verb, sometimes a contest"]
  T["TRUE WORLD<br/>re-judges the act, writes the change"]
  E["EVENT LOG<br/>what happened"]
  N["NOTICING<br/>who saw, who was told"]
  P["PASSAGE OF TIME<br/>food, sickness, weather, wear"]

  S -->|"permit and forbid"| C
  K -->|"raises questions, limits options"| C
  C --> A
  A --> T
  S -->|"gates the attempt"| T
  T -->|"may rewrite"| S
  T --> E
  P -->|"changes without anyone acting"| T
  E --> N
  N --> K
```

The one asymmetry that drives the drama: **choice is made from belief, and the result is judged against
truth.** A person with a wrong belief really does try, really does fail, and learns from the failure.

## 2. Systems and subsystems

### 2.1 The parts and what each owns

```mermaid
flowchart TD
  boot["boot: builds the starting realm"] --> loop["loop: the driver and seven steps"]
  harness["harness: instruments, tests, and the<br/>surface a player plays through"] --> loop
  loop --> decision["decision: how a person chooses"]
  loop --> seam["seam: adapters to outside engines"]
  loop --> queries["queries: questions asked of the world"]
  decision --> queries
  loop -->|"food, housing, fevers: asked for directly"| manifest
  queries --> state["state: world, write gate, event log"]
  state --> data["data: loaders and rule tables"]
  seam -->|"asks by role name"| manifest["manifest: which module fills which role"]
  manifest --> mods["MODULES: combat, mass battle, social contest,<br/>settlements, fieldwork, bodies<br/>(typed input, typed outcome, no memory)"]
  mods --> dice["dice_engine: one dice model,<br/>one result ladder"]
  sys["systems/: older simulations and workbenches"] -.->|"uses modules; the game never uses it"| mods
```

Code size is a fair guide to where the game's weight lies:

| Part | Lines of Python | What it is |
|---|---|---|
| mass battle | 21,000 | the largest single subsystem |
| queries | 20,000 | every derived fact ("who holds this", "what is on my mind") |
| loop | 15,000 | the steps and what each verb does |
| data | 15,000 | loaders for the rule tables |
| state | 7,000 | the world store and its gate |
| combat | 6,000 | personal fighting |
| seam | 6,000 | translation between the engine and the modules |
| decision | 5,000 | choosing |
| social contest | 1,600 | speeches, hearings, evidence |
| settlements, fieldwork, bodies | under 600 together | food, housing, findings, fevers |

### 2.2 How an outside engine is called

```mermaid
sequenceDiagram
  participant L as Season loop
  participant S as Seam adapter
  participant R as Role registry
  participant M as Module
  participant G as Write gate
  L->>S: this act contests a prize
  S->>S: read the world, build a typed input
  S->>R: who fills this role?
  R-->>S: module entry
  S->>M: typed input and a seeded draw
  M-->>S: typed outcome
  S-->>L: result, graded on the one ladder
  L->>G: write what the outcome means
```

| Prize fought over | Module | When it is resolved |
|---|---|---|
| a task, a seat, a bargain, most standings (oaths, writs, warrants, bonds) | social contest (single roll) | with the act |
| talk: argue, tell, lie, speak, interrogate | social contest (a short sitting) | with the act |
| an offer of terms | a roll, then a negotiation if it goes well and both are in one town | with the act |
| a verdict | social contest (a full sitting) | after the day's acts |
| a body | combat | after the day's acts |
| a field | mass battle | after the day's acts, once the army has arrived |
| findings after a deed | fieldwork | with the act |
| food, harvest, fevers | settlements, bodies | during the season's accounts |

## 3. Hierarchies and nesting

### 3.1 Almost every structure is one kind of thing: a tie

The world is people, places, things and **typed ties** between them. A tie has one owner, a kind, and
a start and end. Behaviour changes structure by opening or closing ties.

```mermaid
flowchart LR
  person(("person"))
  person -->|"contain: is at"| place["place"]
  person -->|"reside: lives at"| place
  person -->|"hold"| seat["office"]
  person -->|"hold"| land["land or goods or paper"]
  person -->|"commit: member of"| cause["a cause or faction"]
  person -->|"oblige: sworn to"| seat
  person -->|"detain or ban"| bar["custody or exclusion"]
  person -->|"kin"| other(("person"))
  person -->|"tie: a chosen bond"| other
  person -.->|"knot, succeed: no act opens these yet"| other
```

### 3.2 The place ladder (the main meaning of "rung")

Each place has one parent, strictly above it. Levels may be skipped. **A person is a rung too.** Counts
are the realm as built.

```mermaid
flowchart TD
  realm["realm (1)"] --> duchy["duchy (3)"]
  duchy --> province["province (0 built)"]
  province -.-> territory
  duchy --> territory["territory (18)"]
  territory --> settlement["settlement (41)"]
  settlement --> community["community or quarter (64)"]
  community --> hearth["hearth or building (263)"]
  hearth --> named["named person (46)"]
  settlement --> cohort["cohort of common people (54)"]
```

- A **province** is never built. It exists only as a reading: one faction holding the territories.
- Places carry Sites (dwellings, garrisons, fields, harbours) with a condition, and stores of goods.
- Places hold **no mood or reputation of their own**. Anything said about a town is recomputed from who
  and what is inside it.

### 3.3 What "rung" and "ladder" mean elsewhere

The word is overloaded. These are different things:

| Sense | Meaning |
|---|---|
| place rung (above) | the principal hierarchy |
| office's rung | the place a seat is anchored on; it sets the seat's reach |
| title ladder | King, Duke, Count, Lord, Mayor, Community Leader, Family Head, individual |
| faction rank ladders | nine lists of posts, used to weigh who outranks whom |
| result ladder | Overwhelming, Success, Partial, Failure: how well any draw went |
| issue rungs | what a hearing is arguing: procedure, fact, definition, justification |
| modifier levels | small, medium, large shifts to the odds |
| larder walk | a hungry household looking up the place ladder for food |

### 3.4 Office and authority

```mermaid
flowchart TD
  king["King: seat on the realm"]
  duke["Duke or Duchess: seat on a duchy"]
  seats["seats on territories and towns: marshal,<br/>treasurer, steward, judges, councils"]
  commons["people on the ground with no seat"]
  king -->|"may order, and strip where the seat's rule allows"| duke
  duke -->|"may order, and strip where the seat's rule allows"| seats
  seats -->|"may order"| commons
  oath(("a person who swears")) -->|"oath: the liege may order them,<br/>and reaches their seat's ground too"| king
```

- A seat grants up to six powers: **issue, determine, confer, revoke, convene, dispatch**. Without the
  seat, those verbs are not offered.
- A seat reaches its own place and everything under it, never upward.
- An order moves nobody. It is a paper; the addressee answers with obeying or refusing, and the issuer
  finds out which. A commander's march is the exception: mustered soldiers are carried with it,
  whatever they were doing.
- Who may strip a seat is set on the seat itself: the rung above, the same rung, the throne with the
  Holy See, or the holder of the land.
- The built realm has 37 offices, 34 filled: 26 on territories, 5 on duchies, 4 on the realm, 2 on towns.
  No seat sits on a community or a hearth.

### 3.5 Factions

A faction is **not an object**. It is an idea that people commit to. Its members, lands, seats and head
are worked out on demand from who has committed and who holds what. Land belongs to persons.

```mermaid
flowchart LR
  idea["the cause<br/>(a proposition)"]
  m1(("member")) -->|commit| idea
  m2(("member")) -->|commit| idea
  head(("head: holds<br/>the head seat")) -->|commit| idea
  head -->|hold| t["territories and seats"]
  idea -->|"worked out on demand"| view["faction: members, holdings,<br/>seats, head, weight"]
  t --> view
```

**War** is a faction head's declaration, made through their seat. It stands only once someone on either
side who can raise troops commits to it. A person holding an offer of peace leaves the war by dropping
their own commitment to it.

## 4. Behaviour inside structures

### 4.1 From a question to an act

Nobody chooses to act unless something is on their mind. (The one act the engine forms itself: a guard
seizes an attacker who fails to reach a guarded target.) Once per stretch of the season, each person:

```mermaid
flowchart TD
  q["QUESTIONS<br/>news I have just learned, or a standing ambition"]
  a["ATTENTION<br/>take the single most pressing one;<br/>hold at most 12 claims in view"]
  o["OPTIONS<br/>computed from 74 verbs, a few not usable yet,<br/>not from a script"]
  s["SCORE<br/>six reasons added up"]
  r["ORDER<br/>weighted chance, not always the best"]
  p["PACK<br/>fit into the days and the two budgets of five"]
  x["ACTS"]
  q --> a --> o --> s --> r --> p --> x
```

The six reasons in the score:

| Reason | Plain meaning |
|---|---|
| pursuit | does this serve what I care about, and do I think it will work |
| stance | how I feel about the person it touches (grudges push toward fighting) |
| fit | when filling a post: do I like and trust this candidate |
| aim | does it advance the ambition that raised the question |
| duty | the pull of the office I hold |
| occasion | it answers something that specifically calls for an answer (a vacancy, a writ) |

A remembered refusal shrinks the score. Scars shift what a person cares about. A conscience veto exists
and is shipped off.

### 4.2 The gates an intended act must pass

The order matters: the early gates use what the person **believes**, the later ones what is **true**.

```mermaid
flowchart TD
  subgraph B["JUDGED BY BELIEF AND CALENDAR"]
    g1["awake to it: a question, and attention spent on it"]
    g2["offered: the verb exists for this person"]
    g3["eligible: own right, office power, holding, presence"]
    g4["able: body not broken, not held"]
    g5["willing: no violence without cause, no duty broken"]
    g6["not already known false; not just refused"]
    g7["ranked high enough"]
    g8["room: budget, free days, size of the meeting"]
  end
  g9["THE OTHER PERSON'S CHOICE:<br/>will they meet?"]
  subgraph T["JUDGED BY THE TRUE WORLD"]
    g10["actor still alive and present"]
    g11["the precondition is really true"]
    g13["the draw: contest or task"]
    g14["the write gate: right moment, right authority"]
    g15["something actually changes"]
    g12["for an attack on a guarded person:<br/>can they be reached?"]
  end
  W["WITNESS: others find out, or do not"]
  g1-->g2-->g3-->g4-->g5-->g6-->g7-->g8-->g9-->g10-->g11-->g13-->g14-->g15-->W
  g9 -->|"no, or another day"| W
  g11 -->|"refused"| W
  g13 -->|"lost"| W
  g13 -->|"a fight"| g12
  g12 --> W
  g15 -->|"refused"| W
```

A refusal is not silent: it is an event that can be witnessed, and the actor learns from it.

### 4.3 The write gate: the only door for change

```mermaid
flowchart LR
  cal["CALENDAR<br/>dates fall due"] --> gate
  mat["ACCOUNTS<br/>food, weather, sickness, wear"] --> gate
  act["ACTS<br/>what people did"] --> gate
  int["INTERIOR<br/>what people now know"] --> gate
  gate{"write gate<br/>right step? right kind of cause?<br/>authority? (acts only: does anything move?)"}
  gate -->|yes| world[("world")]
  gate -->|yes| log[("event log")]
  gate -->|no| refusal["refusal, logged"]
```

Two rules give structures their force. **Only an act, by a person or a crowd, may open a tie or move a
feeling**: the weather can silt a harbour but cannot sour a mood, and time can only end a tie, through a
death or a term. And **an act that changes nothing is refused**; automatic bookkeeping is not checked for
this.

### 4.4 Which behaviour changes which structure

| Structure | What it permits or blocks | What behaviour can change it |
|---|---|---|
| place ladder | where a person can be, what a seat reaches | move, migrate, found, raze |
| residence | a full place refuses a newcomer | migrate |
| guarded place | entry needs a seat, an oath or a writ, or no guard | march, move, swear, release |
| office | the six powers exist only for the holder | confer, revoke, succeed, establish, give, seize |
| faction membership | mustering, war, admission, wages | commit, release, conspire |
| oath | who can be commanded; guarded ground | swear, retain, release, obey, a sentence |
| land holding | stripping seats, ceding, whose town it is | give, seize, found, march, succeed |
| stores | requisition; hunger | transfer, exchange, requisition, raze, harvest |
| Site condition | what can be done there | build, work, restore, sabotage, riot, wear |
| custody and ban | no travel or fighting; no seat | arrest, capture, sentence, pardon |
| body | bedridden means confined | fight, capture, tend, sickness |
| orders and warrants | a right and duty to comply; warrant allows arrest | issue, warrant, dispatch, covenant, forge |
| army record | who can be fielded | recruit, form, assign, discharge, order |
| court and its rules | only a seated judge over that ground may rule | no act rewrites a rule, but who holds the throne and whether there is war decide which rules apply |
| war | mustering, marching, what counts as just violence | declare, commit, offer and accept peace |
| a person's cares, regard, skill and marks | what they want and whom they favour | argue, speak, determine, interview, train, fight, seeing acts |
| ranks, ladders, rule tables | how rank and legality are read | nothing in play |

## 5. Information

### 5.1 Two worlds

```mermaid
flowchart LR
  subgraph truth["ONE TRUE STATE"]
    world[("world")]
    acts[("what was attempted")]
    events[("what happened<br/>no doer or target written on it")]
  end
  subgraph minds["ONE PRIVATE LEDGER PER PERSON"]
    l1["claims of person A"]
    l2["claims of person B"]
    l3["claims of person C"]
  end
  events -->|"witness, the only door during play"| l1
  events --> l2
  events -.->|"never noticed"| l3
  l1 -->|"tells or lies: an act"| acts
  acts --> events
```

An event carries no name of who did it or to whom. The engine can trace the doer through the act that
caused it; a person knows only what they noticed or were told.

A claim records who, what, how sure, when, how it arrived and through whose mouths. It can be wrong. It
is **never corrected when the world changes**; it only grows fainter, or is contradicted by a newer one.

### 5.2 How news reaches a person

```mermaid
flowchart LR
  ev["an event"]
  ev --> c1["stood there"]
  ev --> c2["I did it, or it moved me"]
  ev --> c3["changed something I hold"]
  ev --> c4["I serve the acting office, on its ground"]
  ev --> c5["I was watching that place"]
  ev --> c6["announced: room, town ... realm"]
  c1 & c2 & c3 & c4 & c5 & c6 --> one["one channel per person,<br/>the strongest"]
  one --> notice{"bystander:<br/>noticed?"}
  notice -->|no| nothing["nothing"]
  notice -->|half| deed["claim: the deed, not the doer"]
  notice -->|yes| full["claim: deed and doer"]
  ev -->|"sent to me: a letter, an answer,<br/>a report to my seat"| full
```

Letters and realm news travel by rider, about 3 days per leg, and can be lost or read by an enemy on
the road. Ordinary witnessing is same place, same stretch.

### 5.3 The life of a claim

```mermaid
stateDiagram-v2
  [*] --> Held: seen, told, inferred, or seeded at the start
  Held --> Retold: tell or lie, chain of tellers grows
  Held --> Faded: loses certainty each season
  Faded --> Held: heard again
  Held --> Contested: a newer claim disagrees
  Faded --> Forgotten: ledger full (3,200)
  Forgotten --> Grudge: the feeling about the person is kept
  Retold --> [*]
```

Ways truth is bent: not noticing; noticing half; a concealed or cover identity; a telling that goes
half wrong (a name dropped or a number drifted); an outright lie the hearer cannot tell from a truth;
a forged paper that reads as genuine; fading; and plain staleness.

### 5.4 What a run shows

Seed 0, 100 people, two seasons:

- About 70,700 claims were laid down, roughly half seen first-hand and half "told".
- Most of the "told" ones came from announcements and papers. Only **313 held claims came through
  another person's mouth, and none through two**. Rumour chains exist in code and barely occur.
- About 1 in 10 of people's latest beliefs about who holds an office were wrong.
- No ledger filled up.

Some choices still read the true world directly: who really holds uncontrolled territory, a doer's
real faction, others' real whereabouts when costing travel. How far a listener trusts a teller also
compares their private creeds as they truly are, not as either of them knows them.

## 6. Discourse

### 6.1 Two ways speech is settled

```mermaid
flowchart TD
  speech["someone speaks or writes to get something"]
  speech --> roll["ONE DRAW<br/>oaths, writs, warrants, a new idea"]
  speech --> short["A SHORT SITTING, at once<br/>argue, tell, lie, speak, interrogate"]
  speech --> full["A JUDGE'S SITTING,<br/>after the day's acts"]
  speech --> file["FILED, no draw<br/>a petition"]
  roll --> res["result ladder"]
  short --> res
  full --> res
  res --> out["ties, records, rulings"]
  res --> claims["what the room now knows"]
```

### 6.2 The structures around one speech

```mermaid
flowchart TD
  f["FORUM: which kind of sitting, who owns it, how it closes"]
  r["RITE: which moves each side may make; what silence means"]
  m["ROOM: the place, the parties, the judges, the watchers"]
  t["TURN: one move"]
  g["GROUND and FRAME: what it appeals to in each listener"]
  f --> r --> m --> t --> g
```

```mermaid
sequenceDiagram
  participant A as For
  participant B as Against
  participant J as Judges
  participant C as Crowd
  Note over J: recusal, quorum, any rigging
  loop until yielded, everyone rests, or turns run out
    A->>J: argue, or present evidence
    B->>A: press, answer, attack the source, concede, or rest
    C-->>A: mood and heat
  end
  J->>J: close (one judge, a count of judges, the hearers, or consent)
  J-->>A: verdict band
  J-->>C: each person present learns what they saw
```

The forum's verdict can create an oath, a detention, a ban, a written resolution, a confession, or
nothing. Election and succession sittings are also written to fill an office; none has been seen.

### 6.3 From a grievance to a sentence

```mermaid
flowchart TD
  c["claims about a deed"] --> pet["petition"]
  pet --> car["someone carries it to a court"]
  c --> open["a judge opens a case"]
  car --> docket["docket"]
  open --> docket
  docket --> speak["parties speak: evidence filed"]
  speak --> det["determine: the sitting"]
  det --> disp["oath, detention, ban or record"]
  disp --> ap["appeal upward"]
```

### 6.4 What actually gets said

Two runs of four seasons each:

| Talk | Times per run | Note |
|---|---|---|
| argue, tell, lie | 180 to 390 each | short sittings; they usually end when turns run out |
| offer of terms (covenant) | 200 to 330 | only about 20 reached a negotiating sitting |
| court: speak, determine | 0 to 2 | works in the built courtroom scenario; very rare in free play |
| interrogate | 0 | never |

Of the 15 kinds of forum, the parliamentary, trial, tribunal, inquisition, excommunication, election and
succession ones **never sat**. Attacking a source, and the judge's rule and adjourn moves, never
happened; the last two cannot be reached. Computer-run characters argue with a simple best-odds rule, not
their own values (the richer chooser is shipped off).

### 6.5 What decides what counts as true, as the code runs today

There is **no thing in the code called a regime of truth, and no tenet**. The work is spread over the
rules of each sitting, one realm-wide rule row, the state of strife, and each listener's own head.

```mermaid
flowchart LR
  throne["whose faction holds the throne"] --> con["one realm-wide rule row:<br/>crown, theocracy or commune"]
  trouble["open troubles: war, famine"] --> strife["strife row: how long, how heated,<br/>how grave"]
  forum["the kind of sitting"] --> own["its proofs, standard, watchers,<br/>judges, way of closing"]
  con --> sit["THE SITTING"]
  strife --> sit
  own --> sit
  sit --> find["one finding, the same for everyone"]

  creed["teller's and hearer's private creeds"] --> trust["how much told news is believed"]
  traits["listener's traits and oaths"] --> moved["which appeals move them:<br/>evidence, consequence, authority, solidarity"]
  moved --> sit
```

- Under the Crown the realm-wide row changes almost nothing. Under a Church ruler it would close debates,
  raise the standard and let silence count as admission; under a guild ruler it would close inquisitions
  and admit rumour. **Neither was ever seen.**
- A rule can forbid a whole kind of sitting. **Nothing forbids saying, believing or raising anything.**
- Creed decides trust harshly: of 4,950 pairs of people at the start, 4,652 read each other as opposed,
  so told news is halved across almost the whole realm.
- Trust is set twice. When news lands, private creeds raise or cut it. When it is later used, it is weighed
  again: by whether the teller outranks the hearer (by title or a faction's ranks), how the hearer regards
  them, any bond, and how often they have been right. A sworn cause adds nothing.

### 6.6 The era, as the code runs today

| Layer of "era" | What sets it | Does it change in play? |
|---|---|---|
| the age (how much each kind of appeal weighs) | a fixed setting, "plain" | no; two other ages are written and never chosen |
| strife (peace, war, famine) | troubles read from the record | yes: none at the start, war by the end of the first season, still war at the fourth |
| the era's name (war, peace, change) | cut when a war lasts two seasons or quiet returns | yes, by rule |

It reaches behaviour in four places: how a sitting runs; prompting people who live inside an open matter
even if they have not heard of it; blocking the ending while a major trouble stands; and what the
player's page and the chronicle call the time.

### 6.7 Factions in talk

```mermaid
flowchart TD
  talk["told or proclaimed a cause"] --> admit{"does a member admit you?<br/>(a cause with no members needs none)"}
  admit -->|yes| join["join, or leave, a faction"]
  join --> room["in a sitting: who may sit, how judges lean,<br/>which hearers the appeal reaches, bonds"]
  room --> talk
  room --> cares["a won or lost argument, a rally or a verdict<br/>shifts what people care about"]
  seen["see an act against what you hold"] --> scar["a mark"]
  scar -->|"third mark on a creed"| crisis["the creed is rewritten"]
  crisis --> join
```

- A faction's type (church, guild, crown) matters in two ways: which benches its officers may sit on, and,
  if it holds the throne, which realm-wide rule row applies.
- A dislike of your faction, or a tie to a rival, makes someone harder to take into service.
- **No argument, sermon or verdict rewrites another person's creed.** It does shift what they care about:
  a won argument moves the hearer toward the speaker, a lost one moves the speaker. Creeds are rewritten
  only through what a person sees done, and then **nothing records it and nobody learns**.
- Only the Church's public stand against the Restoration can be read. No other faction has one.
- Membership moved little in four seasons; a newly uttered cause attracted no one.

## 7. Temporal scales

Two different things are called time here: the **clock** the code runs on, and the **scales of meaning**
(era, regime of truth, strife, arc, story) from your 27 December rulings.

### 7.1 The clock

```mermaid
flowchart TD
  year["year: 4 seasons"] --> season["season: 90 days, the only tick"]
  season --> stretch["stretch: 5 per season, 18 days each"]
  stretch --> day["day: an order, not a clock"]
  day --> scene["scene: one person's costed unit"]
  scene --> act["act: up to 3 per scene"]
  act --> inner["inside a contest: fight rounds,<br/>battle ticks, sitting turns"]
```

### 7.2 One season, in order

```mermaid
flowchart TD
  cal["CALENDAR: dates fall due"]
  mat["ACCOUNTS, once: cards, terms expire,<br/>eating, sickness, ageing, harvest, wear"]
  subgraph ST["FIVE TIMES"]
    direction TB
    c2["(from the second time: dates fall due again)"]
    q["each person's questions are drawn up"]
    d["everyone chooses once, with the world frozen"]
    y["those asked to meet say yes, no or later"]
    subgraph DAY["then each day that has something in it"]
      arr["travellers arrive"]
      res["RESOLVE: acts happen one after another"]
      enc["ENCOUNTER: fights, battles, verdict sittings"]
      arr --> res --> enc
    end
    w["WITNESS, once: who learns what"]
    c2 --> q --> d --> y --> DAY --> w
  end
  cen["CENSUS: would name a new person if an order<br/>named someone who does not exist"]
  tick["next season"]
  cal --> mat --> ST --> cen --> tick
```

Ordinary play cannot form such an order, so the census does nothing today.

The consequence to remember: **nothing done in one stretch can be answered until the next.** A deed on
day 3 is first reacted to on day 19 at the earliest.

Within a day, acts resolve in five bands: movement, then binding decisions, then contests of force, then
uncontested work, then social acts. Each act sees the world the previous one left.

### 7.3 How far each thing reaches in time

| Thing | Span | Effect |
|---|---|---|
| a day's act | 0 to 30 days; journeys by road | a person in long work is held until it ends |
| a budget | 5 meetings and 5 written pieces a season | plus the days available |
| a belief | fades over about 20 seasons | then only the grudge remains |
| an oath's duty | 4 seasons | lapses |
| a provisional seat, a docket item | 2 and 4 seasons | lapse |
| harvest | autumn only | hunger is felt the rest of the year |
| a drawn card | rests 4 to 8 seasons | |

Two running "clocks" (church influence, turmoil) and the victory endings are **read-outs only**: nothing
in the season acts on them.

### 7.4 The five scales of meaning (ruled design, mostly not yet built)

From `proposals/2026-12-27-era-and-regime-of-truth/` (yesterday's work), with plan part 10 adopted the
same day. Your definitions govern; the code does not yet carry most of them.

```mermaid
flowchart TB
  era["ERA<br/>the standing argument over a few fundamental tenets;<br/>decides which events count"]
  regime["REGIMES OF TRUTH<br/>institutions and habits that settle what counts as true<br/>and who may say so; decide what an event is taken to be"]
  strife["STRIFE<br/>one trouble over one thing"]
  arc["ARC<br/>how one person or place is bent"]
  story["STORY<br/>acts answering acts, as someone tells it"]
  acts["people's acts and dice<br/>(events come from here)"]

  era -.->|"contains, and is moved by"| regime
  regime -.->|"gives meaning to"| strife
  strife -.-> arc
  arc -.-> story
  acts --> strife
  era -.->|"curates what is noticed and remembered"| acts
```

In the diagram above, dashed arrows are the ruled design.

Curating means choosing what is noticed, what it is taken to be, who must answer and what is
remembered. It never scripts an act or touches a die.

How much of that curating runs today:

| Curating | In the code today | Planned card (none has landed) |
|---|---|---|
| what is noticed | a chance draw, not steered by any tenet | a divided town becomes a trouble |
| what it is taken to be | no: a belief carries no reading; only trust differs | a teller weighed by their public cause, not their private creed; a finding marks the person named |
| who must answer | partly: by what you know, your office and your oaths | followers of a cause; a disputation |
| what is remembered and joined up | partly: the chronicle groups by era and story | gathered by tenet |

The plan's thirteen cards for this were adopted on 27 December: two are held for you, and no code for any
of them was on the main branch when this was read. The card on what gets counted to fire a strife card was
waiting then; it was ruled afterwards (ED-WR-0122).

Which of these the game carries at each rung (the 27 December account's own assessment, not re-checked
cell by cell):

| Rung | Era | Regime of truth | Strife | Arc | Story |
|---|---|---|---|---|---|
| person | partly | partly | **yes** | partly | partly |
| hearth | partly | no | partly | no | no |
| community | no | partly | partly | no | partly |
| settlement | partly | partly | **yes** | partly | partly |
| territory | no | partly | **yes** | partly | no |
| province | partly | partly | **yes** | partly | **yes** |
| duchy | partly | partly | partly | partly | partly |
| realm | no | partly | partly | no | no |

Totals: 5 yes, 25 partly, 10 no. Changes pass down the rungs far better than they pass up: little adds
many small shifts into a larger reading.

**Where running code contradicts the rulings:**

- An **era** is still cut by war and quiet. You ruled it is the space in which regimes contend, known by
  changes in its tenets.
- What the code calls a **regime** is the faction holding the throne. A regime of truth is not a
  government.
- The **ending** does not yet refuse a realm won by forbidding what most people hold.

## 8. Against the code-architecture standard

The ratified standard (`architecture/meta/04_CODE_ARCHITECTURE.md`) is itself a structure that confines
behaviour: it says which part may know what and write what. How far the code keeps to it:

```mermaid
flowchart TD
  data["DATA: rules and words"] --> engine["ENGINE: loop, queries, state, seam"]
  person["THE CHOOSING MIND<br/>cannot open the true world"]
  engine -->|"a copy of one person's interior"| person
  person -->|"intended acts"| engine
  engine -->|"typed record"| mods["MODULES<br/>no memory, no right to write"]
  mods -->|"result"| engine
  engine -->|"with a write token"| world[("world and log")]
  engine -.->|"departure: the referee is handed<br/>the live world, not a read-only copy"| seam["contest seam"]
  engine -.->|"departure: automatic bookkeeping is<br/>not checked for having changed anything"| world
```

**Held, and held firmly** (the code would have to be restructured, or a test would fail):

- The mind that chooses cannot open the true world (but see the first departure).
- Nothing can change the world while people are choosing.
- Changing an office, a location or a bond needs lawful authority.
- Modules can only answer: they never see the world and never write to it.
- The engine names no module; a missing one fails at start-up.
- History records causes, and writes no doer or target on an event.
- The same seed replays identically.

**Departures:**

| Departure | What it could cost you |
|---|---|
| some answers handed to the choosing mind are worked out from the truth (see 5.4) | a character can act on something they never learned |
| the single door for changes is custom, not a lock: the game's records can be altered directly | a future change could slip past every check |
| automatic bookkeeping is not checked for "nothing changed" | the log could report a change that did not happen |
| the referee for contests is handed the live world | it is trusted, not prevented, from writing on it |
| about fifteen rules name a level of geography outright | renaming or adding a level would silently miss rules |
| some word lists are written in code as well as in data | editing the data might not change behaviour |
| the written shape of a person and a place has drifted from the code | the standard or the code is out of date |
| a contest hands back a loose bundle, not the typed result designed | mistakes in it surface later |

Two notes. The standard does not fully say which part may import which, so some arrangements are neither
allowed nor forbidden. And the saved fingerprints of a whole season are knowingly out of date until the
plan's last batch, so at present they catch nothing.

Dashed arrows in that diagram are departures.

This was checked by reading, import scans and selected test files, not line by line and not with the full
test suite. Every test run passed except two tests of those stale fingerprints.

## 9. What these maps do not show

- **Inside a fight or a battle.** Only where they start, what goes in and what comes back.
- **The 74 verbs one by one.** The maps show the machinery every verb passes through.
- **The player's screen.** Player and computer choose from the same options; how they are presented is
  not mapped.
- **The Godot version.** Everything here is the Python model.
- **How often things happen in general.** The counts come from a few seeded runs of one starting realm, two
  to four seasons long. They show what can fire and what did, not typical rates.
- **How done the game is.** The project's own requirement register reads: 3 met (decisions affect later
  decisions; seasons run scene by scene; chains of acts inside a scene are chancy), 5 partly met, and 1
  not met (not every verb is built).
