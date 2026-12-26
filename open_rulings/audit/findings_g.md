# Audit G: "How characters choose" and "Time, turn order, world setup, ending"

Game code audited: commit 99fcb21e. Where a line was also checked on `origin/main` (cfdf0bdd), that is said.
Audit only; no game code was changed. One reviewer (NERS and an attempt to break my measurements) ran once; its
corrections are built in.

**Count: 3 findings that break play, 5 that weaken it, 1 small.**

The worst three:
1. A season takes 2 minutes at first and about 19 by season 16, mostly because forged papers pile up as options.
2. Play Magnus Vaynard in "live one life" mode and you have won before the first turn.
3. The one victory is out of reach: wars never all stop, and no province ever passed from one faction to another.

## Premise sentences (written before reading the code)

**How characters choose.** "Each season, every person picks what to do from the things open to someone in their position,
and what they pick follows from what they know, what they want (their goals), how they feel about the people involved, and
who they are, so that two different people, or one person after different news, act differently for reasons a player can follow."

**Time, turn order, world setup, ending.** "The world starts as a believable realm, time moves forward in seasons in which
everyone gets their turn on equal terms, what happens earlier is felt later, the game keeps running at a playable pace,
and it can come to an end that someone has won or lost."

---

# Slice 1: How characters choose

**Verdict on the premise: half true.** News and feelings about people clearly steer what someone does, and different people
act differently. Goals steer *which matter* a person takes up, but hardly ever *what they then do* about it.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| choosing | top-down | premise, R, E | weakens play | A person's or faction's goal almost never shows in the act they pick. | In a fresh seed 0 season 2 the goal weight never exceeds 0.74, against 50 for feelings and 12 for a pressing occasion. Across seeds 0 to 3 a goal helped decide 181 of 57,565 blocks of action. Removing its weight moves the odds of a first pick by 0.007 on average (feelings 0.5). Goals do steer attention: the reviewer found 29% of named people's turns concern their organisation's goal, 20% with those goals removed. A person's own private want scores nothing. (`decision/choose.py::score_terms`; question order `queries/world_q.py:9117`.) | bonds and factions, offices, war | Yes. Either goals weigh about as much as feelings (more purposeful people, fewer personal quarrels) or they only direct attention, as now. |
| choosing | horizontal | R, E | weakens play | Named people drift into copying papers: 8% of everything done in season 1, 41% by season 16. | Seed 0. Each paper a person holds gets its own chance roll (`decision/choose.py:1079`), every paper that can be forged is offered (`queries/world_q.py:9956`), and each forgery stays with the forger as one more paper to copy. 4,394 forged papers in 16 seasons; 18 papers destroyed. The reviewer replayed season 2's choices changing only the number of papers: forging's share of the first eight picks was 0.4% with one paper each, 1.3% as built, 4.1% with ten times as many. Read the same on cfdf0bdd. | knowledge and records, time | No |
| choosing | horizontal | S | small | People redo things they have already brought off. | 16% to 26% of acts (seeds 0 to 2) exactly repeat one the same person already did with some success, nearly always in an earlier season; 11% to 21% without forging. Only refusals are remembered (`decision/choose.py:381`). Some repeats are natural, such as tending a wound. | knowledge, law | No |

## Coverage

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding: goals | finding: goal, office and fitness weights rarely matter (goal and office set to zero changed 5% of acts) | finding: goals | finding: goals | holds: orders reach people; obeying was the commonest top-scored choice in season 2 (49 of 230 turns) |
| bottom-up | holds: about 9 blocks in 10 answer something just heard | holds: without news people have almost nothing to respond to | holds: one matter at a time | holds: crowds do nothing until in need, then move, petition and riot (ruled) | holds: hunger turns into petitions and riots |
| vertical | holds: King, duke and copyist have clearly different mixes of acts | holds: a post opens its own acts | holds: a post adds acts, not a second way of choosing | holds: as premise | holds: orders are obeyed, ignored, put off or refused |
| lateral | holds: swapping people's characters changed more than re-rolling the dice (see below) | holds: switching feelings off halves duel challenges (23 to 10) | holds: like or dislike of the person named is the biggest weight and is easy to follow | holds: two people's mixes of acts differ by 0.63 on average, one person under another chance draw by 0.28 | holds: feelings and occasions share one scale |
| horizontal | finding: forging | does not apply: only memory carries between seasons, which is the knowledge slice | finding: forging | finding: forging | finding: repeats |
| diagonal | holds: swapped characters raised war-declaration tries from 7 to 16 (5 to 8 under other dice; one season) | holds: as premise | holds: the deciding reason for each choice is recorded | holds: character reaches war and duels | holds, with a limit: feelings change duels but not war declarations (one season) |

Elegant, scored last: of six weights, three do nearly all the work (feelings, occasion, character). The larger cost is
giving every copy of an option its own roll.

## Extra question: does a goal make a visible difference to what a person does?

To *what they look at*, yes, modestly. To *what they do*, hardly. See the first row. Re-running season 1 with all 59
commitments to organisations' goals removed changed 19% of acts; merely re-rolling the choice dice changed 22% to 27%
(personal wants and faction oaths were left in place; one seed, one season).

## How much is chance

Not "two thirds of choices". For a person's first pick in a turn (seed 0, seasons 1 and 2) the best option won cleanly
53% and 59% of the time; chance picked between equal targets of the same act 25% and 27%; chance overruled the best
option 22% and 13%. Chance's share grows down the turn: about half of first blocks, 81% from the seventh block on. No
finding is raised on this alone.

## Earlier leads

- "No way to re-run with different chance": not so. `boot/chooser.py::chooser(draw_seed=…)` re-rolls the choices alone.
- "A goal tips a choice by about as much as chance does": observed, and if anything understated.
- "A visit is offered to someone already found absent": 25 of 428 missed approaches repeat within a season, which a later
  return could explain. Not reported.

---

# Slice 2: Time, turn order, world setup, ending

**Verdict on the premise: it does not hold.** Turn order is even-handed and repeatable, and earlier events are felt later.
But seasons grow slower, the victory is out of reach in every run, and nothing can be lost.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| time | horizontal | premise, S, R | breaks play | The wait grows every season, from about 2 minutes to about 19. | Seed 0, seasons 1 to 16: options weighed per turn 176 to 2,687; seconds per turn 0.3 to 4.0; cost per option steady near 1.5 thousandths of a second, so the length of the list is the slowdown. Forging is 8% of that list in season 1 and 78% in season 16. A timing sample of a fresh run (seasons 1 to 4: 102, 257, 341, 489 seconds) puts 44% to 60% of the time in people deciding and about a quarter in working out what each is asked. Minutes include machine load. | choosing (forging), knowledge | No |
| ending | diagonal | premise, R | breaks play ("live one life" mode) | Play Duke Magnus Vaynard and the game is over, "won", before the first turn. Most other people can never win. | `scenarios.run('life', 0, 8, person=Magnus Vaynard)` returns `fulfilled`, `won`, 0 seasons, on 99fcb21e and on cfdf0bdd. His aim "Varfell holds Oastad" (`goals.yaml:366`) is true when the world is built. Only aims of the kind "a place is held" can be met (`queries/world_q.py:5517`); 8 of 46 named people have one. The project's own list records that limit (H-498); the win on day zero was observed here. | bonds, world setup | Yes: let other aims be met (more ways to win), and/or ignore aims already true at the start. That a game is won before it starts cannot be intended. |
| ending | horizontal | R | breaks play | The realm's story cannot finish: there is always a war somewhere. | Victory needs no war, civil war, famine or occupation anywhere for two seasons. At the end of every season in seeds 0 to 3 both a civil war and a foreign war stood. No war has ended by peace, only by supporters letting go. `tests/test_accord.py` shows the rule does fire in a hand-built world. | peace (auditor C), war, food | No beyond the peace question |
| ending | bottom-up | premise, R, S | weakens play | Taking every town in a province does not take the province or move anyone nearer victory. | The ending reads only the province's own holder, never its towns (`queries/world_q.py:4812`). Forced: giving the King both towns of a Hafenmark province leaves it Hafenmark's. In seed 0 season 16 Halvardshelm counts for Varfell though all three towns are Altonian. No province passed from one faction to another in seeds 0 to 2 or two stress runs; of 9 tries to seize a province 3 succeeded, each re-taking one nobody held. | war, offices | Yes. Either holding the towns wins the province (conquest adds up) or the province is seized separately (as now, and then something must make that work against a sitting holder). |
| ending | top-down | R | weakens play | The realm can be won but never lost. | `rosters.yaml: endings` lists the victory and a church-rule outcome that stops nothing. The code can read a losing ending but none is listed. Seed 0 fell from 100 to 61 people and simply went on. The design papers rule on the only victory; no ruling on defeat was found. | food, war | Yes. Add a way to lose, or accept that decline goes on without end. |
| world setup | horizontal | R | weakens play | The named cast only shrinks: 46 to 40, nobody new. | No new person in any season of any run. The step that makes one runs only when an order names someone who does not exist (`loop/census.py`). Crowd head-counts can grow, named people cannot. | offices (19 of 37 seats empty by season 16) | Yes: people rise from the crowds when seats stand empty, or the cast is meant to dwindle. |

## Coverage

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding: no defeat | holds: without dates, courts and maturing papers would have no moment to happen | holds: two endings, one sentence each | finding: no defeat | holds: a council date takes days out of a person's calendar |
| bottom-up | finding: towns do not count | holds: without the ending check nothing would add up land | finding: a player cannot guess towns do not count | finding: towns | finding: towns |
| vertical | holds: travel takes days (the King's order was read after 6) | holds: travel days matter | holds: one calendar for person, place and realm | holds: 18 days, then everyone chooses again | holds: people on the road are skipped until they arrive |
| lateral | holds: actions are taken by day, then kind, then a neutral shuffle; no one is always first (39 people's average place in the day ran from 0.21 to 0.71, 0 being first) | holds: without a fixed order, results would depend on who is processed first | holds: as premise | holds: four seeds open differently | holds: as premise |
| horizontal | finding: slowdown, no end | holds: news from earlier days prompts later acts | finding: the slowdown comes from piled-up options, not the calendar | findings: slowdown, standing wars, shrinking cast | finding: slowdown |
| diagonal | finding: Vaynard | holds: a private life can end a run | finding: "won" on day zero cannot be understood | finding: Vaynard | holds: the King's death reached land, seats and wars within a season (the empty lands are auditor B's) |

Elegant, scored last: the calendar is simple and nothing in it can be removed without losing travel time or same-season
replies. The church-rule ending could go: it ends nothing.

## Extra question: why does a season slow from 2 to 19 minutes by season 15?

Each person weighs a list that grows from about 180 options to about 2,700, at a steady cost per option. Three quarters of
the list at the end is "forge this paper", one entry for each paper held, and every forgery becomes another paper held.
Memory fills to its limit of 3,200 items around season 10, but cost went on rising after that. Shortening the forging list
should remove most of the growth; that was **not run**, so it is an inference.

## Extra question: can the game ever end?

- **The realm:** in a hand-built world, yes. In no run of the game: it needs one faction to hold all 15 settled provinces
  and two seasons without war, civil war, famine or occupation. Neither half moved toward this in any run.
- **A single life:** yes, by the person dying with no heir, by the seasons running out, or by meeting an aim. Only 8 of 46
  named people have an aim that can be met, and one of those is met before play starts.

---

## What the reviewer's attack changed

- "Chance decides most choices" was too strong; narrowed above.
- "All goals removed" was really organisations' goals only.
- The character-swapping figure (39% of acts changed, against 22% to 27% for new dice) is probably too high, because many
  named people received a crowd's character.
- There is no losing ending in the game at all (I had listed one as present).
- The man killed on day 6 (auditor F's question) had later acts on days 7 to 14, not to 18, all refused; they were chosen at
  the start of that 18-day stretch, before he died.

## Limits

- Counterfactual runs are one seed, one season, and any change also knocks on to everything after it.
- Saved runs predate the food ruling; no finding here depends on hunger figures.
- The forging cause of the slowdown rests on saved runs and an offline replay, not a run with forging curtailed.
- The timing sample was stopped after season 4.
