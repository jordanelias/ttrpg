# Why people choose what they choose

## Status: PROPOSED. Reference for the changes in `02_changes.md`; nothing here is built.

Paths are under `engine/season/`. Figures are from the saved runs of PR #770 (three seeds, four seasons, 4,246 acts) and from trials
made earlier in this work, patched in memory and not committed. Neither was repeated here.

**Short answer.** Most verbs that nobody chooses lack a reason, not a chance. A person in the situation is offered the act and ranks it 4 to
10 points behind acts that have a reason, while chance moves about a tenth of a point.

## 1. How a choice is made today

A season has five laps. In each, a person:

1. **Collects what is on their mind:** news, questions put to them, standing goals (`queries/world_q.py::questions_for`), sorted
   by `queries/world_q.py::attention_key`.
2. **Considers only the first** (ruled, A-48). Their standing circumstances are pinned to it whatever it is: an empty seat, a waiting
   order, a worn building. There are 70 such circumstances, and 19 have a row saying which verb answers them.
3. **Lists what they could do** (`decision/options.py::opening_set`). An act is left out if their office does not allow it, nothing on the
   question suits it, or their own knowledge says it would fail.
4. **Scores each** (`decision/choose.py::score_terms`):

| part | meaning | usual size |
|---|---|---|
| regard | how I feel about whoever it touches | 1 to 20, at most 50 |
| occasion | a circumstance this act answers | 9; 12 for six verbs; 4 for a grievance |
| fit | the right person for the seat (`confer` only) | up to 6 |
| pursuit, aim, duty | does it suit my character, goal, office | mostly under 0.3 each |

5. **Does the top few that fit together** as one scene; the rest is dropped and thought about afresh next lap.

**What decides:** 1,953 of the 4,246 acts were settled mainly by regard, 691 by occasion, 14 by goals or character. 1,588 had no part above half a
point, and 1,186 of those were groups of common people, mostly migrating.

So a verb with no row, aimed at someone neither loved nor hated, cannot win. That is why data rows come first, and why a row must stand on a
circumstance that is real: a row on too wide a prompt buys acts with no reason.

## 2. What the trials showed

Five rows added together, two seasons, against six runs with only the chance redrawn:

| | seed 0 | seed 1 | seed 2 | without the rows |
|---|---|---|---|---|
| `restore` tried (and mended) | 6 (3) | 15 (8) | 30 (12) | 0 |
| `convene` | 0 | 0 | 1 | 0 |
| the six army orders | 5 | 1 | 3 | 0 |
| `determine`, `revoke` | 0 | 0 | 0 | 0 |

This shows that `restore` works. It does not clear the other four rows, because rows compete.

**A second cause for `restore`, not examined in the trial.** The v16 plan searched for where mending stopped: 88 tries
fell to none at PR #716, the change that let common people move (`workplans/valoria_workplan_v16_part3.md`). So the
missing row may not be the whole reason; migration (change 21) bears on it. `revoke` fell from 4 tries to none at
PR #704, which narrowed when it is offered. You ruled both regressions to repair (ED-IN-0515).

## 3. What is left alone, and why

- **One question at a time.** Ruled (A-48). Answering every question changed no more than chance.
- **One scene a lap.** Three scenes a lap was within chance. Budgets belong to the days-based season you accepted on
  24 December; every reading in this part was taken before it and must be taken again after.
- **Character against circumstance.** Character barely decides. A-131 says pursuits, convictions and relationships should shape arguments, so it
  bears on this. Left until the reasons are right (`00_head.md`).
- **`utter` and `create_record` drawn by liking.** Speaking or writing of those one cares about is a reason.

## 4. The verbs nobody chose

| why | verbs | remedy |
|---|---|---|
| the situation never arises, because an earlier link is broken | `determine`, `speak`, `pardon`, `interrogate`, `arrest`, `capture`, `construe` | changes 3, 7, 8, 14 |
| the situation is rightly rare | `succeed` (no titled seat fell empty in twelve seasons; inheriting is ruled in, so it needs a death or a vacancy from content), `raze`, `destroy_record` | none here |
| it arises and the person cannot know | `sabotage` (who holds this place), `marshal` (that there is a front), `seize` (that a paper is wanted) | change 20 for `marshal`, 7 for `seize`; `sabotage` waits for people to learn who holds their town |
| known, but not on the first question | `reconstruct` | pin it, change 16 |
| offered without enough reason | `restore`, `convene`, `revoke`, `retain`, the six army orders | changes 8, 15, 16 |
| held | `craft` by a switch; `thread_read`, `knot` by your word | see each verb |

For a situation that never arises, there are three honest sources: an event or a starting fact (the content proposal), another act
(this one), or accepting that it is rare. Inventing a reason is not one of them.

## 5. Chosen often, for poor reasons

| verb | why | remedy |
|---|---|---|
| `migrate` (1,102) | the only option most groups have | 21, 9 |
| `interview`, `tie`, `argue`, `train` | aimed at people who are not there | 1 |
| `requisition` (186; 160 with no council vote) | a lord learns of the vote by being refused | 8 |
| `commit` (45 of 50 refused) | a faction that never admitted them | 12, held |
| `conceal`, `survey` | liking draws them | 10 |
| `tend` (84 refused for want of food) | 39 of those knew the store was short | decline on the person's own claim about it; S |

## 6. How to test a claim about choice

In order, stopping at the first failure:

1. **A matched pair, one season.** Two people of the same office and place; one lacks exactly one of the situation, the knowledge, the motive. The first
   ranks the act in the top three, the second does not.
2. **A replay against chance,** as rule 2 of `03_order.md`. Each person who acted must have held the reason.
3. **What it crowds out.** List every verb whose count leaves the range. Losing acts that had a reason is a failure.

## 7. Not verified

Trials ran two seasons on three seeds: a direction, not a rate. Regard and occasion shares come from recorded scores, not from replays.
