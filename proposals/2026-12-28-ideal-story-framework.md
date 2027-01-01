# An ideal framework: era, regime of truth, strife, arc, story, event

## Status: PROPOSED. An ideal to steer by, not a description of the game. Nothing here is built or ruled by being written; merging it ratifies nothing.

It keeps your rulings and adds as little as it can. It uses material another session sent on 28 December:
your ruling that every card on the 113-card list is to be built (ED-WR-0123, since merged into the plan as part 13),
that list, and a measurement of what moves a choice today. It has had one adversarial critic.

## 1. The idea in one screen

**Each scale does one job. Only events are stored; everything else is read from them.**

| scale | its one job | how it reaches a person |
|---|---|---|
| event | say what happened | they see it or hear it |
| regime of truth | settle what **can count as true**: how it is tested, and who may say | what is done to them and accepted from them under it: a charge, a finding, a proclamation, a speech |
| strife | say what is **unsettled** and whose turn it is | an occasion (a card) |
| story | say what it **answers** | a wrong or a kindness, owed by them or to them |
| arc | say what it does to **one life** | their want, nearer or further |
| era | say what it **moves** in the great argument | **more tellers**: priests, envoys and partisans carry what touches an open question. Also what is remembered, and whether the game may end. Never a weight inside a choice |

The measurement says feelings about people decide about half of a choice, circumstance a third, temper a
tenth, aims a few in a hundred and office duty less than one. So a card alone gives a moment and no motive.

A regime of truth is the set of rules by which statements count as true (Foucault), not an institution and
not a faction's line. It does not act; people act under it.

**It can supply the motive, but not as a word.** The game judges a deed by its kind, and does
not weigh who told it. Calling a rite "heresy" in the telling would change nothing. The name has to be a
**public act** that somebody does to somebody: "the Church has charged your sister with heresy". That is a
wrong done by a person to a person, which is what already moves people most.

## 2. The framework

```mermaid
flowchart TB
  A["an ACT, or hardship from nature"] --> E[("EVENT")]
  E -->|"bears on a tenet?"| R["someone with standing answers in public, under a REGIME OF TRUTH\n(charge, finding, proclamation, speech)"]
  R --> E2[("its answer: also an EVENT")]
  E -->|"left unanswered"| S["STRIFE: a trouble stands"]
  E -->|"answers an earlier act"| ST["STORY"]
  E2 -->|"told or seen"| P["a PERSON"]
  E -->|"told or seen"| P
  S -->|"past its line: a card"| P
  ST -->|"a wrong or a kindness"| P
  AR["ARC: their want"] --> P
  P -->|"chooses"| N["their next ACT, which begins again at the top"]
```

The era is read off all the events together and never stored: see section 6. It gives priests, envoys and
partisans reason to tell, chooses what the chronicle keeps, and says whether the game can end.

Almost all of this can stand on cards and rules you have already adopted. **Two things are new:**

- **A rival name for a deed**, so that followers can call "heritage" what the Church calls "heresy".
- **A prompt to the person named**, so that they can answer the name.

## 3. The regime of truth

```mermaid
flowchart TB
  E["a household keeps an Einhir rite"] --> C["the Church's officer brings a charge:\nHERESY"]
  E --> R["the Restoration's people declare it:\nHERITAGE (new)"]
  C --> H["each hearer judges each name\nby what they themselves hold"]
  R --> H
  C --> NAMED["the household is NAMED"]
  NAMED --> Q{"they answer the name (new prompt)"}
  Q -->|accept| A1["submit or confess: the name holds"]
  Q -->|refuse| A2["contest it or petition"]
  Q -->|carry| A3["keep the rite openly: the tenet is pressed"]
```

This is your "subjected and subjectified". The institution *subjects*: it can try, fine, forbid. The person is
*subjectified* when they answer. No new acts are needed: submit, contest, petition and keeping a forbidden rite
exist or are adopted.

Two things must be true first, or it misfires. A name the hearer does not believe must count for less (today
it counts in full). Two names for one deed must count as one deed (today they would add up).

**A test for a faction's regime (from the 27 December account, not from Foucault or a ruling):** it has one
only as far as it binds people who never agreed to it, and that reaches only as far as its hearings and
orders reach. Today the Confessor can judge in person and order his Cardinals, but not the Inquisitor.

## 4. One event through every scale

```mermaid
sequenceDiagram
  participant H as Household
  participant C as Church officer
  participant F as Follower of the Restoration
  participant B as The bench
  participant Ch as Chronicle
  H->>H: keeps the rite (EVENT)
  C->>B: brings a charge of heresy (under the Church's rules of truth)
  B->>H: a case (SUBJECTED)
  F->>H: declares it heritage (the rival name)
  B-->>C: unheard two seasons: the assize card (STRIFE)
  H->>B: refuses the name (SUBJECTIFIED)
  B->>H: finding
  H->>F: asks for help (STORY: answering a wrong)
  F->>F: whose want was this? (ARC)
  F->>B: seeks a law on worship
  Ch->>Ch: kept under faith, with both names (ERA)
```

## 5. Up and down

```mermaid
flowchart TB
  u5["ERA: the ruling side turns and holds"] -->|"meaning goes down: who has reason to tell"| d2["REGIME OF TRUTH: what can count as true"]
  d2 --> d3["STRIFE: whose turn it is"] --> d4["STORY and ARC: why I act"] --> ev["EVENT"]
  ev -->|"change goes up: answered or not"| u3["unanswered, a trouble stands"]
  u3 --> u4["a ruling or a law changes a stance"]
  u4 --> u5
```

Every step is itself an event, so nothing is added up out of sight. Today the downward path is partly carried,
as force, and the upward one mostly is not.

## 6. The era

Your ruling: it is measured from **what regimes apply, what town crowds hold and what people do in public**.

- **What regimes apply** is read from each institution's laws and findings, starting from the two public
  stands already in the game (the Church for Solmund's faith, the Restoration for the old one). No new store.
- For a question with two sides (the faith, the Einhir, caste), a stance is a place from −1 to +1. Opposite
  stances are two apart; two sides both at +1 are zero apart and drive nothing. "Does not care" is no stance.
- Form of government is three named forms, not a line. It waits.

```mermaid
stateDiagram-v2
  [*] --> Given
  Given --> Open: a reading passes its line
  Given --> Turned: conquest or a new law reverses who rules it, two seasons
  Open --> Closed: one position rules, two seasons
  Open --> Turned: the ruling side changes, two seasons
  Turned --> Open: still contested
  Closed --> Open: those shut out reopen it
  Closed --> Turned: conquest or a new law, two seasons
  Closed --> Given: those shut out are won over
  Given --> Faded: nobody cares
```

**An era ends when a tenet turns, or closes and holds, and is named by which happened**, in each side's words.
The game cannot end while a tenet is held shut by force against most of those ruled. Towns are already
divided on the faith at the start (10 of the 37 with crowds).

## 7. Strife, story, arc: where the cards sit

| the card list's family | the scale it serves | what it adds |
|---|---|---|
| start of a world (16) | era and strife: the world opens mid-argument | one strain, one old quarrel |
| strife (44) | strife | an occasion to the holder and the sides |
| world (25) | event | a thing from outside that nobody chose |
| office (13) | office: what a post must answer | the moment only that seat meets |
| character (15) | story and arc: a position a person is in | such as two loyalties that cannot both be kept |

Regime and era need **no cards of their own**.

One change to consider. **A card keeps its one plain sentence. The person telling it may add what their side
calls the latest event in it**, and only where the trouble touches a question people take sides on. Hunger
and fever are told plainly.

A story closes only by an act: judgment, pardon, settlement kept, forgiveness, death with nobody left. An arc
is never stored or steered; it is what a want did to a life.

## 8. Rules that keep it honest

1. Only events are stored.
2. Nothing above an event reaches a choice except as something the person holds: a public act against them or
   theirs, an occasion, a wrong, a want. No die or target is touched by any of this.
3. No unseen pressure, from an era or from a trouble. Both are your rulings (27 and 28 December).
4. A card asks. It never answers, chooses or writes an ending.
5. Smaller spans hold harder: a wrong just done, then my own want, then a trouble I am merely in. (This rests
   on an answer of 24 December that you have not confirmed.)
6. A name always says who gave it.
7. Every scale can be switched off and the difference measured, or it goes.

## 9. What it needs beyond the plan and the cards

| needed | in the game today | in an adopted card |
|---|---|---|
| which acts bear on a tenet | no | yes, for the faith |
| a name given by a charge, finding or speech | no | yes for heresy |
| a rival name for a deed | no | no |
| answering a name | no | in part: a finding marks one's creed; no prompt to answer |
| how much each institution cares, and whom it decides for | only which side the Church and the Restoration take (the second is an assumption for you to correct) | no |
| crediting a teller by the side they publicly serve | no, by private belief | yes |
| caste and Altonian-order stances in the towns | caste data only | no; the Altonian order waits on you |
| a want that can move a choice | a few choices in a hundred | yes |
| courts that sit, and heads who can command | courts barely sit; some heads cannot command some officers | in part |

The last row matters most.

## 10. How we would know it works

- Swap the Church's and the Restoration's stances, once with charges, findings and speeches and once without.
  Only the difference between the two runs is the work of naming.
- Show a stranger the same season twice, once in neutral words and once in the teller's. If they cannot say
  more about what each side thinks happened from the second, the words are decoration.
- In hand-built scenes and long games, a tenet can be seen to open and to turn. A test game of six or seven
  seasons may never show it, so it must not be the only test.
- A stranger reading one person's season can say what was done to them, what it was called, and what they did.

## 11. Yours to decide

1. **May a public card be told in the teller's words**, as an addition to its one plain sentence?
   Recommended: yes, only for questions people take sides on. It widens the rule on what a telling may add.
2. **May the person named be prompted to answer** (accept, refuse, carry it)? Recommended: yes. If play shows
   one answer is always chosen, it goes.
3. **May followers give a rival name to a deed?** Recommended: yes, for the faith only at first.

**Answered, 28 December:** a trouble never moves people who have not heard of it. This replaces the version your
8 November wording allowed and the plan held in reserve.

## Sources

Your rulings of 24 and 27 December (`proposals/2026-12-27-era-and-regime-of-truth/`); `ED-WR-0115` to
`0123`; `ED-IN-0352`, `ED-IN-0225`; `workplans/valoria_workplan_v19_part8.md` to `part13.md`; the card list in
`proposals/2026-12-28-card-master/`. The shares of a choice were measured by another session and not re-run
here (the plan records a different cut of an earlier run). "Courts barely sit" and "some heads cannot command"
come from `2026-12-28-people-and-power-map.md`.
