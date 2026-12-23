# The season and time, part 5: premise check on what a season is

## Status: PROPOSED, NOT RATIFIED. Audit record; reference only.

**Critiqued in part 4 (§1, §3), which corrects three points below.**

**Verdict: a season holds as a container and as a limit on what a person does, and does not yet hold as a span of
time: nothing inside it takes time, and its five rounds carry little order.** Observed in two seeds of two
seasons each (realm of 100 people).

**Premise** [ASSUMPTION: rendered from Jordan's request and `ED-IN-0516` (5)]: a season is a stretch of time in
which people do things; acts take time and happen in an order; there is only so much one person can do in it.

## 1. What a player would expect, and what happens

Expectations were written by a second agent that saw only the premise, and no file.

| # | a player expects | what the game does | verdict |
|---|---|---|---|
| L1 | three months, four to a year | four seasons to a year; no length in days | holds |
| L2 | winter differs from summer | all four seasons carry identical terms; the harvest draw is per territory and takes no account of which season it is | does not hold |
| L3 | short things finish; long ones visibly carry over | oaths, dates and petitions carry over in whole seasons | holds for deadlines |
| L4 | long undertakings cost more of a season | a scene costs one or two points whatever it is | does not hold |
| L5 | each person runs out | median 3 to 4 acts a season, most 7 | holds |
| L6 | travel takes time by distance | movement and march arrive within the act; letters and decrees do not travel | does not hold |
| L7 | one person, one place | face-to-face verbs require it; `conspire` with someone elsewhere was tried 32 and 36 times and took effect 9 and 4 | holds in part |
| L8 | cause before effect | a round is chosen all at once, so nothing in it answers anything else in it | holds, coarsely |
| L9 | no free repetition | 64 to 68 identical acts were released more than once in a season, about 40 of them after a refusal | does not hold |
| L11 | deadlines bite; upkeep once a season | both happen | holds |
| L12 | meeting needs them; they can refuse | the other party spends nothing and has no step to refuse | does not hold |
| L13 | the record says when and where | an event records its season, no round and no place | does not hold |
| L14 | death or capture stops a person | nobody died or was arrested in these runs; a recorded gap (`H-293`) says a prisoner still rules from a cell | known gap |

**The finding that matters most:** of five rounds, the first two carry 86 to 92% of all acts. Acts by round, one
seed: 144, 213, 42, 10, 4, then 217, 96, 26, 1, 1. In later rounds people run out of things to want, not out of
budget (part 4 §2). 30 to 38% of acts end in a refusal over two seasons, 40 to 46% over four.

**As a player would tell it:** "Everyone made their one or two moves at the start of spring, a third of them came
to nothing, and then the season sat quiet until the world moved on. Spring was no different from winter."

## 2. What a season could mean

| meaning | what it asks of the game | today |
|---|---|---|
| a turn | the world moves once | yes |
| a container | everything resolves or carries inside it | yes |
| a budget | a person can do only so much | yes, in scenes |
| a clock | things happen before, after and during | barely |
| a chapter | it reads as a piece of a longer story | partly: see §4 |

A videogame needs the first three to be playable and the last two to be legible.

## 3. The technique of counting days

"Days" can do three separate jobs, and only one of them competes with slots.

| job | example | competes with slots? |
|---|---|---|
| budget | a person has 90 days to spend | yes: two answers to "what runs out?" |
| position | the duel was on the 40th day | no |
| duration | a letter takes six days; a muster, seven | only if it keeps a person busy |

The last line is the honest difficulty. If a month's training or a journey reduces what else you can do, that is
a time budget, whatever it is called. Part 3 has this fault: it says journeys use rounds, not slots, and a
round lost is an opportunity lost.

**The five rounds are already a coarse day technique** (about 18 days each, if a season is 90). Three choices:

| choice | gives | costs |
|---|---|---|
| A. no days and no round meaning | simplest; slots alone | no order, no travel time, no interception of letters |
| B. time belongs to things, slots to people: letters, armies, journeys and works take rounds; a person spends only slots | order, distance, something to intercept or race | a week and a month still look alike; a traveller is still somewhere else |
| C. a calendar of days with people occupied | the finest texture | the second budget Jordan calls exclusive; far more deciding to simulate (not measured) |

**Recommended: B.** It needs one thing the game does not have: a reason to act in a later round. Without that,
rounds three to five stay empty and nothing placed in them means anything.

Days as a label added afterwards, to flavour the telling, are not recommended: the player would be shown a
number the game never used.

## 4. Era, regime, strife, arc, story

These are spans read over the season's record. From time they need order, a beginning, an end and, above all,
what caused what.

| span | natural length | needs from the season | needs from rounds |
|---|---|---|---|
| story | a few acts to a few seasons | cause links | order of its turns |
| arc | part of a life | which seasons | little |
| strife | seasons | when it opened and closed | little |
| era | years | which seasons | nothing |
| regime | reigns | the season the seat or the form changed | nothing |

- **Days add nothing to these unless days change outcomes.** Seasons, rounds and cause links are enough.
- **A season's end is the natural moment to read them**, before the dead and the ended drop out of view.
- **They are not only a telling.** The era's standing conditions already alter how a court sits, and the era
  reading already shapes what people are asked (`world_q.strife_in_force`, `court_reads_strife`,
  `stamp_flow_within`, both on). So time feeds the spans and the spans feed the next season.
- **They are never a budget.** Whether an act cost a slot has no bearing on whether a span holds it.
- **Today they are thin:** 1,488 of 1,578 acts over four seasons belong to no strife and no arc (part 2 §7).
  A better clock would not change that; the readers admit few kinds of event.

## 5. Questions this leaves for Jordan

1. **Should the time of year matter?** The winter terms exist and ship neutral. A standing ruling says nothing
   ships inert, so either winter bites or the terms go. Recommended: winter bites, since a season that is like
   every other is only a turn number.
2. **Should a person ever wait to act later in a season?** If yes, rounds become the clock of choice B. If no,
   five rounds could be one or two.

## 6. Not checked

No hand-built positive and negative controls were run, so "does not hold" rests on reading the code and on two
seeds. Deaths and arrests did not occur. No balance claim is made. The cost of simulating days was not measured.
