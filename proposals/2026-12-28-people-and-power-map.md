# How people decide, learn, hold office, stay loyal and are made to serve

## Status: REFERENCE, not a proposal. Read from the code on 28 December (branch `claude/charming-knuth-sm1y25`, engine at main's state). It changes nothing and binds nothing.

"**Runs**" means on in the shipped settings. "**Off**" means built and switched off. "**Declared**" means
written down and reached by nothing. Dashed boxes in a diagram are off or declared.

## What stands out

1. **Some faction heads cannot give orders to their own officers**: the Grand Master cannot order a Riskbreaker
   (5.1). *Corrected 28 December: on the newest main branch the Confessor can now order the four Cardinals.*
2. **Common people barely act**: most of their choices offer them nothing to do (1.8).
3. **The higher machinery is thin in play**: courts hardly sit, elections never happen, offered service is
   never accepted, and nobody joins a faction (3, 4).
4. **Obligation has few teeth**: orders fail or are dodged more often than obeyed, unpaid dues bring no penalty,
   and walking out of an oath is no offence (5).
5. **Knowledge is mostly honest about its limits, with gaps**: nobody reasons out who did a deed, nothing
   records another's skill or a town's walls, and a few decisions still read the truth (2).

Counts come from short seeded runs, one to three worlds of one or two seasons. They show that something
happens or did not, not how often it would over a long game.

## 1. Deciding

### 1.1 One stretch, start to finish

A season is 90 days, cut into five stretches. In each, a person takes **one** question and chooses again
from memory. There is no stored plan.

```mermaid
flowchart TB
  Q["QUESTIONS waiting on me"] --> ONE["take ONE, the most pressing"]
  ONE --> OPT["OPTIONS: every act I may do about it"]
  OPT --> SC["SCORE each option"]
  SC --> ORD["order them by weighted chance,\nnot strictly best first"]
  ORD --> PACK["PACK them into meetings, letters and days"]
  PACK --> ASK["does the other person say yes, no, or another day?"]
  ASK --> RES["acts resolve"]
  RES --> NEWS["news"]
  NEWS --> Q
  REF["conscience: strike what I cannot bear to do\n(off)"]
  SC -.-> REF -.-> ORD
  class REF off
  classDef off stroke-dasharray: 6 4
```

Common people and named people, player and computer, use the same steps and the same scoring. A player
chooses from the list; a computer draws from it.

### 1.2 What raises a question

```mermaid
flowchart LR
  N["news landed: something new in my memory\nabout my reach, my place or people I know"] --> Q["my questions"]
  A["someone asked me to tell them something"] --> Q
  W["a want of mine not yet met"] --> Q
  C["a court or bench I must sit on, or a matter brought to it"] --> Q
  S["a caught liar, or talk about me that has shifted"] --> Q
  F["nothing else, but something stands waiting"] --> Q
  Q --> SORT["sorted: final step of a goal, then a court summons,\nthen a question put to me, then news about my goals,\nthen a judge's case and my own holdings,\nthen deeds that move my values,\nthen standing wants, then the rest"]
  SORT --> T["the top one is taken; the others are dropped for now"]
```

Things waiting on me ride along on the top question as extra things I can act on:

| waiting on me | what answers it |
|---|---|
| an empty post | appoint |
| an inheritance | take it up |
| an order | comply, evade, or read it my own way |
| a challenge | accept |
| a warrant, an accused, a party to a case | arrest, judge |
| a suit or a matter before me | speak, call a sitting, open a case, pass it on |
| offered terms | agree, refuse, destroy the paper, decline |
| a hungry or uncounted town, a complaint | petition |
| an army's field or an occupation | march, seize |
| a question asked of me | tell or lie |

In a probed season a named person had a median of 23 questions a stretch and took one.

### 1.3 How the options are built

```mermaid
flowchart TB
  V["74 kinds of act"] --> E{"may I?\nanyone, or I hold the thing,\nor my office grants it"}
  E -->|no| X["never appears"]
  E --> B{"my body and station:\nwounded, bedridden, prisoner;\ncommon people get only eight acts"}
  B -->|no| X
  B --> T["what can it be aimed at?\nthe question's subjects, orders held,\npledges, papers to deliver"]
  T --> C{"cuts on this target:\nalready done or pledged; no grudge;\nviolence needs war, crime, self-defence or a wrong;\nan office holder will not move lightly\non a fellow officer of their faction;\nI BELIEVE it is impossible"}
  C -->|cut| X
  C --> VAR["one option for each variant:\nwhich thing to tell, which form of decree,\nwhich terms of a challenge, how hard to question"]
```

The cuts use what the person **believes**, never the truth, so a mistaken belief lets them try something
that then fails.

### 1.4 The score

Six things are added.

```mermaid
flowchart LR
  CH["CHARACTER: my values against what the act expresses,\ntimes the odds as I believe them"] --> S(("score"))
  RE["REGARD: how I feel about who or what it is aimed at\n(counts double)"] --> S
  FIT["FIT: when seating someone, how much I like them\n(believed skill is meant to count,\nbut nobody ever holds such a belief)"] --> S
  AIM["AIM: my own goal, on a question about it"] --> S
  DU["DUTY: an office holder leans to the faction's goal;\na challenge costs more the higher my rank"] --> S
  OC["OCCASION: a bonus for answering\nwhat is waiting on me"] --> S
  S --> P["lowered if I remember being refused this"]
```

Of the options scored in a probed season, character and regard touched most; the occasion bonus about one
in seventeen; fit almost none.

### 1.5 Temper, scars, and chance

```mermaid
flowchart TB
  SEE["I see an act against a value or cause I hold"] --> SCAR["a scar"]
  SCAR -->|"two"| HALF["that value weighs half as much toward others"]
  SCAR -->|"three"| CRIS["a crisis: my convictions change"]
  TEMP["my focus: steadier or more erratic"] --> NOISE["how strictly I follow the scores"]
  CRIS --> CH["character, in every later score"]
  HALF --> CH
```

### 1.6 Days, limits and the other person

```mermaid
flowchart TB
  LIM["five meetings and five letters I may start in a season\n(fewer if badly hurt)"] --> PACK["pack the ordered options"]
  DAY["90 days: every act takes some"] --> PACK
  FREE["outside the five: own time, work, orders,\nfirst reply to a letter, small business, journeys"] --> PACK
  PACK -->|"after the first, only options scoring above zero"| ASK{"a meeting asks the other person\n(a fight, arrest or capture does not):\ndo THEY score this act toward me\nat zero or better?"}
  ASK -->|yes| DO["it happens"]
  ASK -->|"busy"| LATER["booked for a later day"]
  ASK -->|no| SHUT["closed until there is news"]
```

The other person's answer is their own score of that act toward the asker. There is no separate test of
trust or friendship. Named people in the probe made a median of 33 scenes each in a season.

### 1.7 Choices inside a contest

| contest | what a computer character chooses | runs? |
|---|---|---|
| a hearing or sitting | the move that looks most effective; past a breaking point, a grudge or pride shows. Their values do not steer it | runs, fixed rule |
| a duel | always fights on; giving up is a roll | no choice |
| a battle | nothing mid-battle | no choice |
| a chooser that would give these to the person | built | off |

### 1.8 What surprised us

- **Common people barely act.** In the probe (one world, one season), 254 of 266 of their choices had no
  option at all. All of them together made 11 acts; named people made 2,090.
- A list of the twelve most recent beliefs is prepared and **nothing reads it**; choosing uses the whole
  memory.
- Conscience never stops anyone (off), yet witnessed acts still scar and reshape people.

## 2. Learning: how a person comes to believe something

A belief is one line in one person's own memory: who or what, what about it, when, from what source, how
sure (0 to 100), and who passed it on. Nothing rewrites it when the world changes, so it can be stale or
false. Deciding reads beliefs, with the exceptions in 2.7.

### 2.1 Where beliefs come from

```mermaid
flowchart TB
  SEED["the world as built: acquaintance, who holds what,\nold grievances, creeds, histories, kin and bonds, oneself"] --> M[("MY MEMORY")]
  SAW["I see it happen"] --> M
  OWN["I did it, or was refused"] --> M
  LINK["a sworn soul-bond (knot) shares what the other does\n(declared: no knot can be made)"] -.-> M
  class LINK off
  classDef off stroke-dasharray: 6 4
  OFF["my office takes in what happens in my place"] --> M
  TOLD["someone tells or lies to me"] --> M
  SIT["I sit in a room: who was rattled, gave way, leans"] --> M
  PAPER["a paper reaches me: writ, petition, offer,\nproclamation, account"] --> M
  READ["I go and find out"] --> M
  M --> USE["options, score, what I can say next"]
```

An oath, a friendship or kinship does not by itself let one person see what the other sees.

At the start of the probed world (100 people) there were already 8,943 beliefs, about four in five of them
heard from others.

### 2.2 Seeing

```mermaid
flowchart TB
  EV["an event"] --> WHO{"am I in its audience?\npresent, watching, a party to it,\nnamed in the paper, told as realm news, or in office there"}
  WHO -->|no| NONE["I learn nothing"]
  WHO -->|yes| D{"is it someone's deed, not mine,\nand not a public act?"}
  D -->|no| ALL["I learn it"]
  D -->|yes| ROLL{"the noticing draw:\nharder if covert, or only heard of"}
  ROLL -->|fails| NONE
  ROLL -->|succeeds| PART["I learn part or all:\nwhat was done, what it marked, who, why"]
```

A witness is never mistaken about who did a thing; he misses it or sees a false cover. News is usable at
the next choice, about one stretch later.

### 2.3 Going to find out

| act | what the actor gets | times **tried** in the probe (one world, two seasons) |
|---|---|---|
| research a paper | who holds it, what it says | 157 |
| interview someone | nothing at once; the person pressed gets a question to answer, and feels differently | 519 tried; 25 got as far as a question, 38 were declined, the rest never began |
| watch a place | its stores and holder; a standing watch | 60 |
| survey a faction | a written sheet, true, or thinner on a weak result | 30 tried, 11 sheets |
| examine a site | its condition, sometimes a trail | 5 |
| reconstruct who did it | a conclusion, never checked against truth | 0 |
| interrogate a prisoner | a confession stage in a case | 0 |

The result goes to the actor only. **In two seasons nobody reasoned out who did anything.**

### 2.4 Being told

```mermaid
flowchart TB
  C["I hold a belief"] --> CH["I choose to tell it, or to lie:\na number moved, a yes turned to no"]
  CH --> DIE{"the telling succeeds?"}
  DIE -->|no| LOST["nothing passes"]
  DIE -->|yes| ROOM["everyone present hears, not only the one addressed"]
  ROOM --> W["each gives it a weight: how many hands it passed through,\nwhat they think of the teller, the teller's past accuracy,\nshared or opposed camp"]
  CONF["said in confidence"] -.->|"binds only their retelling"| ROOM
```

Most tellings fail: 194 got through, 309 did not and 42 found nobody there. A lie looks exactly like the
truth to the hearer. Lies are about facts such as numbers and yes or no, never about who did a deed.

### 2.5 Paper

```mermaid
flowchart LR
  W["written or proclaimed"] --> R["a rider: 3 days a leg"]
  R --> I{"an enemy on the road? 1 in 4 to be taken"}
  I -->|taken| X["the interceptor reads it"]
  I -->|no| A["the addressee, or the town"]
  A --> ANS["comply, evade, read it their own way, refuse;\nor silence, which the sender may learn"]
```

Interception was checked 86 times in the probe and never happened. A forged paper gives its holder the
same belief as a true one; only someone who saw the forging doubts it. There is **no report act**: news
goes up only if the office takes it in, or a subordinate tells, writes or petitions.

### 2.6 How a belief is weighed and lost

```mermaid
flowchart TB
  S["stored confidence"] --> F["fades 5 a season"]
  F --> A["cut for distance from the source\nand for clashing with what I held"]
  A --> T["a told claim: hops, teller's standing with me,\nteller's record"]
  T --> ADD["separate sources on one point add up;\none source repeated does not"]
  ADD --> USE["the best-supported, then the newest, is what I act on"]
  MEM["over 3,200 beliefs"] --> DROP["the weakest are dropped;\nthe feeling they supported is kept"]
```

Contradictory beliefs both stay. Nothing marks one false.

### 2.7 Where a decision still reads the truth rather than belief

| what reads the true world | |
|---|---|
| which unheld lands a seat-holder is offered to take | |
| which of the wrongdoer's faction-mates a wrong turns me against | |
| how much I credit a teller for being of my camp or against it | |
| whether a paper cited in court is genuine | |
| a foe I have seen once: their real weapons and wounds | |

**Nothing ever records what a person believes about another's skill, arms, or a place's troops and walls**,
though parts of the game try to read exactly that. About one in nine of the newest "who holds this"
beliefs was out of date or wrong (238 of 2,204).

## 3. Offices and seats

An office is a post with powers, on a rung of the map. A person holds it by their own link to it; one
person may hold several; common people never hold one. There are six powers: **issue** orders and papers,
**determine** cases, **confer** seats, **revoke** them, **convene** a sitting, **dispatch** people and
armies.

### 3.1 The seats as built (37, of which 34 are filled)

| rung | seats | powers, broadly |
|---|---|---|
| realm | the King (all six); Widow Regent, Heir, Princess (none) | |
| duchy | Duke of Valorsmark (held by the King), Duchess of Hafenmark, Duke of Varfell (all six) | |
| the Crown's officers | Marshal, Treasurer, Steward, Spymaster, Clerk, Guard Captain | one to three each |
| the Church | Confessor, Cardinals, Senior Inquisitor, the Archbishop's representative | mostly judging |
| the Löwenritter | Grand Master, two Riskbreakers; three seats empty | command |
| Hafenmark's officers and guilds | advisor, commune representative, commander, two guild posts | |
| Varfell's jarls | three | judging |
| Restoration; Altonia | one leader; two foreign posts | issue |

There is no seat for a province, community or household, and no lord's or mayor's seat at the start.

### 3.2 How a seat changes hands

```mermaid
stateDiagram-v2
  [*] --> Empty
  Empty --> Held: appointed by a seat that may confer
  Empty --> Held: claimed by an heir
  Held --> Provisional: a weak success gives it for two seasons
  Empty --> Provisional: a weak success
  Provisional --> Held: confirmed
  Provisional --> Empty: term runs out
  Held --> Empty: resigns, dies, term ends, or is dismissed
  Held --> Held: a new holder is put over the old one
```

| way | who may | runs? |
|---|---|---|
| appoint | a seat with the power to confer, whose ground covers the target; a draw, and it can be resisted | yes, about 13 a world in two seasons |
| inherit | the heir claims; a draw | yes, but seen only when a death was forced |
| elect, or a ruling on succession | the faction's judges | **no act ever puts one before a court**, so "elected" seats are filled by appointment |
| nominate (the Parliamentary Clerk only) | Parliament, then appointment | not seen |
| found a new seat | a seat that may confer, on ground it covers | yes, 8 to 10 new lordships a world |
| dismiss | a seat directly above, of the same faction: at the start this reaches 12 officers. The King only with the Holy See's consent. **Every other seat can be dismissed by nobody** | yes |
| seize an office by force | | **no such act** |
| abolish a seat | | **no such act** |

Dismissal from an appointed seat bars the person from serving in that seat's reach until pardoned.

### 3.3 What holding it gives and asks

```mermaid
flowchart TB
  H["I hold a seat"]
  H --> A["ACTS only this seat allows:\norders, judging, appointing, armies"]
  H --> R["REACH: my rung and below,\nplus the ground of those sworn to me"]
  H --> K["KNOWLEDGE: stores, hunger and deaths among\ncommon people in places under me.\nMy sworn men learn what MY SEAT does;\nnothing they see comes up to me by itself"]
  H --> B["a BENCH, if I judge"]
  H --> RK["RANK, which raises how my word is weighed"]
  H --> O["asks: do not move against fellow officers\nof my faction lightly; lean to its goals"]
  O --> N["asks nothing else: an idle office costs nothing"]
```

An empty seat is noticed only by someone who has **heard** it is empty. Legitimacy is not stored: it is what a person thinks of the holder and of the deeds they have heard of. It
never removes a holder by itself, but it helps or hurts an heir's claim, and people who think a holder
illegitimate are prompted to plot against them.

### 3.4 What stands out

- A court barely runs: across three worlds of two seasons one sat twice and convicted nobody.
- In one world the King gave two Crown offices to the Duke of Varfell, head of another house and the King's own sworn vassal.
- The prompt for a seat to pay its sworn men, which would renew their oaths, is **off**.

## 4. Allegiances and loyalties

A bond is **one-way**: it belongs to the person who has it, and the other side holds nothing to match. No
bond is enforced. Loyalty shows up only as a few hard blocks, as weight when choosing, and as who may
order whom.

### 4.1 The bonds

| bond | how it opens | who must agree | what it changes | how it ends | in play |
|---|---|---|---|---|---|
| joining a faction or cause | own choice | a cause: nobody. A faction with members: someone who may admit | which offices can be offered, how they weigh each other, voting lean | letting it go (a faction: only once they think ill of it) | runs for causes and plots; **nobody joined a faction in the probe** |
| oath of service to a seat | offers it, or is offered it | a draw | the seat may order them; they may enter its guarded ground | four seasons unless paid again (oaths that exist at the start have no end date), or walks away | runs; **an offer made by a seat was never accepted** (19 refusals) |
| obedience to an order | complying | | a debt while the order lives | with the order | runs |
| friendship | own choice | a draw | they trust that friend's news more. The friend gets nothing | letting go | runs, rare (2 formed in two seasons) |
| kin | set when the world is built | | a wrong to kin weighs as half their own | only with a grievance | runs; no marriage, birth or adoption |
| homage and other signed terms | offered on paper | the other agrees or refuses | duties and promises between the two | when either withdraws | runs; **homage gives the lord no right to order the man** |
| plot | invites one person | a draw | plotters attend to the target | letting go | runs |
| custody and ban | a court, a capture, a dismissal | none | cannot travel or serve | pardon or term | runs |
| knot | | | | | declared only |

No oath-breaking exists as an offence, so walking out of an oath brings no penalty. A sworn person left
unpaid when the term runs out thinks worse of their lord. There is no money debt.

### 4.2 How pulls collide

```mermaid
flowchart LR
  K["kin wronged"] --> S(("score of each act"))
  F["friend or oath"] --> S
  FA["my faction's goals\n(office holders only)"] --> S
  G["grudges and regard"] --> S
  V["my values and creed"] --> S
  B["hard blocks: office duty, custody, ban,\none faction at a time"] -->|"remove the option"| X["not offered"]
```

Nothing referees a conflict of loyalties. Each pull is added in, and the sum decides.

### 4.3 Loyalty to one's own office-holders

```mermaid
flowchart TB
  A["I hold a seat of faction F and would move against\nsomeone I have heard also holds one"] --> G{"is my grievance with them deep?"}
  G -->|yes| OK["allowed"]
  G -->|no| CH{"do I act down my own chain of office,\nor judge a case brought to me?"}
  CH -->|yes| OK
  CH -->|no| T{"which act?"}
  T -->|"fight, arrest, capture, challenge, seize,\nmarch, revoke, sabotage and the like"| BL["not offered"]
  T -->|"accuse, plot, watch, forge, declare war,\ndefy an order, accept a duel, lie"| OPEN["still offered"]
```

In the probe, office holders plotted against officers and the head of their own faction, and one Cardinal
tried to open a case on an equal. Plain members and people without seats are not protected at all.

### 4.4 Who finds out

**An onlooker learns who made or broke a bond, never with whom.** Of 956 onlooker beliefs about an ended
commitment in the probe, all named the person and none named the house, lord or friend.

## 5. Faction hierarchy: demand and obligation

### 5.1 No faction ever acts

A faction is an idea plus the people committed to it. Every act has one person as its actor.

```mermaid
flowchart TB
  F["FACTION: an idea and its members"]
  F --> H["HEAD: whoever holds its head seat"]
  H --> S["other SEATS, each with its powers and ground"]
  S --> V["people sworn to a seat"]
  S --> R["people with no seat living on its ground"]
  H -->|"order, only if it is sworn to the head\nor the head may dismiss it"| S
  S -->|"order"| V
  S -->|"order"| R
  V -.->|"reports, petitions, answers"| S
```

A seat may order three kinds of people: anyone sworn to it; holders of seats it can dismiss; and people
with no seat who live on its ground. **Power never reaches upward.** Ranks exist in name (nine ladders of
posts) but nothing promotes anyone and no rank carries a demand.

**Some heads cannot command their own officers.** At the start the King can order the Crown's six
officers, and the two dukes can each order their own three councillors. The Confessor can order the four
Cardinals but not the Inquisitor (corrected for the newest main; dismissal not re-checked). The Grand Master cannot order a Riskbreaker. The Duchess cannot order
the guilds.

**The great houses hang from the King by oath.** At the start the Duchess, the Duke of Varfell and the Grand
Master are sworn to the King, with no end date. While that lasts the King may order them and reach their
ground. Any of them may walk away.

One weakness: in a hand-built test, an ordinary Crown member who re-pledged became "head" of the Crown
while the King still sat. It was not seen in normal play.

### 5.2 What can be demanded

| demand | who may | what happens | probe, two worlds, two seasons |
|---|---|---|---|
| a decree | a seat with that power, to someone it may order | a paper, read out | 33 and 33 |
| an errand | the same | obeying sends them | 33 and 34 |
| a warrant | a seat that may also judge | licenses an arrest | 0 and 2; no arrest made |
| terms offered | a seat with the power to issue, **to anyone**: this reaches across, not down | a signed paper | 62 and 33 |
| stores taken | over its ground; a vassal's needs a council's leave | grain into the seat | 5 and 13 |
| men raised | the army's holder, through a seat that may dispatch, from commoners living on its ground | commoners under arms | 25 and 9 |
| a march | a seat with the power | the army moves | 9 and 11 |
| war | the faction's head | lasts while those who muster keep their word | 3 and 1 |
| a summons to court | a seat that may convene | a date | 0 and 3 |

There is no standing tax, wage, tithe or guild due: only dues written into signed terms (about 25 open,
one payment made across the two worlds) and one-off seizures of stores.

### 5.3 What the ordered person can do

```mermaid
flowchart TB
  O["an order reaches me"] --> C{"I choose"}
  C -->|comply| D1{"draw"}
  D1 -->|succeeds| OB["obeyed; I owe it while it lives"]
  D1 -->|fails| STAND["nothing written; the order still stands"]
  C -->|"evade or defy"| D2{"draw"}
  D2 -->|succeeds| SUS["the giver's suspicion rises\n(a season of obeying lowers it)"]
  D2 -->|fails| STAND
  C -->|"read it my own way"| CON["needs a different belief about its terms;\nnever once succeeded"]
  C -->|"put it off"| WAIT["the giver is told it waits"]
  C -->|"say nothing"| CLK["it stands until its clock ends"]
  CLK --> SUS
  SUS --> THREE{"suspicion reaches three seasons?"}
  THREE -->|yes| DIS["the giver is prompted to dismiss me,\nif they have the power to"]
  D2 -.->|"if a church court tries it"| BAN["a church ban;\nthere is no civil penalty"]
```

Failed obedience outnumbered successful: 147 failures to 73.

### 5.4 Where the code and the rulings differ

| ruled | what the code does |
|---|---|
| holding an office binds its holder to act by the tenets and goals **of that office** | a modest lean toward the **faction's** goals only; no tenets exist, and no office has goals of its own |
| attacking a major member of your own faction, still more its head, takes a series of serious events | one threshold on grievance, only between seat-holders, and no higher bar for the head |
| calling a court on a fellow officer unasked stays forbidden (decided for you by the coordinator) | not blocked |
| offering, swearing service and making friends cost days, not a meeting; calling a court costs one; one refusal lets you have a matter out; five small meetings counted apart | not built: face to face, the first three still each spend one of the five meetings; calling a court spends a letter; no "have it out" and no separate small meetings |
| onlookers learn which house was left, whose oath broke, who befriended whom | not built |
| a court may exile, then order death | not built |
