# Carrying is free; a scene is an episode

Design note against `main` babcddcdf, for Jordan's ruling of 27 December. Proposal, not canon; not yet put to a critic.
## Head
1. **An act that only serves the plot (it carries a want, a fact or a word from one person to another) spends none of the five meetings.** It takes its days
   and no more. What moves the season is what the receiver does about it.
2. **The cap on what a person may submit in a season stays (Jordan, 27 December), and is only that:** a count of pieces sent, apart from the scene budget.
   Reaching it stops him writing; it never marks his season as spent.
3. **Each verb carries a weight: how notable it is in itself.** When the weight gathered on one matter between the same people reaches a threshold, the matter
   is played as a scene: the other party present, many acts, each side answering in turn, until it closes. That scene spends one of the five for whoever
   called it, and days for everyone in it.

One sum and one line serve both a called scene and a called strife card (section 8). What this deletes: the `small` column (the weight replaces it), the rule that a word to an office holder is a meeting, and the reading of the five as
"meetings started" in favour of "scenes called". One column and one number (the threshold) are added.

## 1. What was read (main at babcddcdf)
- Census, three worlds, one season, 46 named people each: 19 to 22 reached the meeting cap and 31 to 33 the written cap. Of 351 to 409 meetings, about 80%
  hold one act. Lone meetings are mostly `tie` (82 to 117), `covenant` (61 to 69), `oblige` (35 to 46), `conspire` (32 to 41). A meeting has one actor
  (`state/carriers.py::Scene.actor`), so no meeting today holds an answer: the share of scenes where two people act is 0 by construction.
- Things that already alternate turns: `modules/social_contest/proceeding.py::proceed` (rounds; each speaker with a turn left speaks once, the side bearing
  the matter first, then by precedence; one callback per person; ends `yielded`, `rested` or `budget`); the rites `conversation`, `negotiation`,
  `questioning`, `audience` in `arrangements.yaml`; the fight at `loop/encounter.py` (declared at RESOLVE, played at ENCOUNTER).
- A full sitting is already switched by a reading of state: `seam/wrappers/sigma.py::proceeding_input` runs the one-speech form "where the act's effort is
  0 and nobody watches", else the full one.
- The person asked already answers yes, no or another day (`loop/deliberate.py::_settle_approaches`), and both give the days.
- What already stops repeats: `Allowance.done` (one opportunity once a season); `_closed_by_refusal` (a no closes it until news about its subject);
  `Ranked.leans` (what costs nothing is done only if he wants it); a day about the place holds `interactions_per_scene` things.
- Weights that already exist: `Fixtures.stakes_ob`, `public`, and `small`, a weight of two levels. Jordan, 24 December: "we can use thresholds and
  densities and saturations to trigger events/cards/occurrences/conditions" (GATHERINGS rests on it).

## 2. Half one: what serves the plot is free of the five
### 2.1 The one rule
**One of the five is spent when a scene is played, and at no other time.** Everything else takes days. This is Jordan's first definition again
(ED-IN-0516 (1): "doing a thing" is being "involved in a scene where there's an interaction with another character (or more) that has consequences").

Each row of the `reach:` block gets `weight:` in place of `small:`. The starting values are for the test to move, not for me to defend:
- **0, in service.** It carries. It is never a scene by itself and is not told on its own line.
- **1 or 2, depends.** Free alone. A scene when the weight gathered with the same person on the same matter reaches the line (section 3.1).
- **3, notable in itself.** A scene, or its own line in the telling, whenever it is done. The line starts at 3.

### 2.2 Every row that spends a meeting or a written piece today
Spends a meeting today:

| row | today | class | weight | why |
|---|---|---|---|---|
| `tell`, `lie`, `interview`, `challenge`, `train` to an office holder | meeting (`reach_query`'s override) | in service | 0 (`challenge` 2) | telling and asking; the rule is deleted, he is still reached as a caller and may say another day |
| `commit` | meeting | depends | 1 | it is an answer to an offer; an answer is a reaction |
| `release`, `give`, `surrender` | meeting | depends | 1 | they hand something over; the weight is in what follows |
| `oblige` | meeting | depends | 2 | a demand; it moves things when it is resisted or stacked |
| `covenant` | meeting, 3 days | depends | 2 | an offer handed over; the answer is the event |
| `exchange`, `retain`, `confer` | meeting | depends | 2 | a bargain or a grant; settled in one breath when nobody resists |
| `argue` | meeting | depends | 2 | it is the speech inside a scene |
| `tie`, `knot` | meeting | depends, **Jordan's call** (section 7) | 2 | a bond formed changes a relation; it is also the largest single use of the five |
| `tend` | meeting | in service | 0 | a day's care; nothing is contested |
| `conspire`, `interrogate` | meeting | notable in itself | 3 | a plot laid, a confession pressed |
| `arrest`, `fight`, `capture`, `accept`, `march`, `raze`, `riot`, `seize`, `seize_place` | meeting (a fight) | notable in itself | 3 | R11 stands: a fight is one of the five; it is already played by turns at ENCOUNTER |
| `convene` | meeting, though written | notable in itself | 3 | it calls a court, which is the scene of many; unchanged |

Spends a written piece today (the cap on pieces submitted stays; none of these spends one of the five, now or after). The class decides only how it is
told and whether it can add to a matter:

| row | class | weight |
|---|---|---|
| `petition`, `dispatch`, `open_case`, `issue`, `transfer`, `recruit`, `form_unit`, `assign_troops`, `disband_unit`, `discharge_troops` | in service | 0 |
| the in-person rows above done in writing because the two are apart (`oblige`, `commit`, `release`, `tell`, `argue`, `exchange`, `give`, `conspire`, ...) | in service while apart: paper cannot be a scene | 0; the row's weight counts once unanswered (3.5) |
| `requisition`, `pardon`, `warrant` | depends: on whether the one it falls on resists | 1 |
| `declare`, `revoke`, `succeed` | notable in itself; no scene, since nobody stands opposite; told on its own line | 3 |

The two exceptions Jordan names are rows that spend neither five today and stay that way: `evade / defy` and `forge` (each a day of his own business).
They are **notable in itself** (3): told on their own line, and each at once puts the full weight on the matter between the doer and the person wronged,
once that person hears of it. So the giver of a defied order is given the occasion to have it out, which is a scene. That is how they are "exceptions
and therefore notable" without a rule of their own.

### 2.3 What keeps free words from flooding
Nothing new. In order of how much each does:

1. `Allowance.done`: the same word to the same person about the same thing is said once a season.
2. A refusal closes it until he hears news (`_closed_by_refusal`). Only news lifts a person's no.
3. `leans`: what costs nothing is done only where he wants it at all (already the rule for what spends neither five).
4. Days. A word in person takes a day about the place, which holds `interactions_per_scene` things; a season has ninety.
5. The person asked may say no or another day, and hears only so many callers a day (`callers_heard`).
6. In writing: the cap on pieces submitted, with orders and first replies outside it, exactly as built.

### 2.4 The written five
It stays, by Jordan's word of 27 December, as a cap on what is submitted. Two things follow and neither is a new rule. It is named for what it is
(`written_budget` reads "pieces he may submit"), and no instrument may count a person at that cap as having spent his season: the census line "wrote cap
32 of 46" is a count of people who may write no more, and they still meet, answer, obey and act. To watch: 31 to 33 of 46 reach it in a
season, so it binds most people; its size is a number for the test.

## 3. Half two: a scene is an episode
### 3.1 When a matter earns a scene
**Main form, weights and a line (Jordan, 27 December).** For a person A, another person B and a matter (a subject, as `reach_query` already reads
"one matter is one subject"), the gathered weight is the sum of:

- the weights of what A would do with B on that matter in this stretch (the group `pack_scenes` already forms under `joins[r.other]`);
- the weights of what stands unanswered or refused between the two on it, read from their own ledgers when asked (3.5). Nothing is stored.

At or over the line (`scene_at`, one new setting, starting at 3) the acts are a scene and spend one of A's five. Under it they are words in passing and
spend days. A player sees it before choosing: "this will be a meeting" or "this takes a day".

**The alternative, stakes read from state.** No column; a scene when the act would take or impose something (`stakes_ob` of what it opens is above 0),
or the other is believed likely to refuse (`View.odds`), or somebody is watching (the test `proceeding_input` makes today).

| | weights and a line | stakes from state |
|---|---|---|
| can a player guess it | yes: accusing is heavy, telling is light, three light things make a heavy one | less: it turns on odds he half sees |
| sees content | no. "Your son is dead" weighs what gossip weighs | partly: it sees what is taken, not what is said |
| new numbers | one column (replacing one) and one line | none, but three readers joined by "or" |
| ripening | falls out: unanswered things add | needs its own rule |
| can be shown wrong | shuffle the weights among rows; if the season reads the same, they carry nothing | harder: no handle to shuffle |

Recommendation: weights and the line, as ruled, with the one state term already in the sum (what stands unanswered or refused). The known limit is
content: a `tell` can never open a scene by itself. That is right for news and wrong for a threat; LEVERAGE and MATTERS are where a told secret gets its
weight, by the row they add, not by a special case here.
### 3.2 Who is in it
The caller, the person called, and whoever the rite's floor lets watch among those in that place (`presence`, `_watchers`: both exist). The rite is an
existing row chosen by what leads the scene, as now: `conversation`, `negotiation` (an offer), `questioning`, `audience` (before an office holder, where
the hall may watch). Sides are `loop/sides.py::sides_of`. A court is the scene of many and is unchanged.
### 3.3 How turns go
The order is `proceed`'s, so there is one order of speaking in the game: rounds; in each, everyone with a turn left acts once, the caller's side first,
then by precedence. On his turn a person **chooses**, through his own chooser (a third entry beside the stretch's choice and the yes/no/another-day
answer, taken as `deciders[person]` is today), from his ordinary candidates narrowed to acts toward someone present on the matter, plus leaving. Each
act is folded when taken, so the next person chooses against the world it left: a refusal has closed what it closes, a bond or a duty now stands,
something said is now known. A contested act inside (an `argue`, an `oblige`) resolves as it does today. Each person has `interactions_per_scene` turns
a day of the scene; that setting keeps its number and changes from "acts of one actor" to "turns each".

Where it runs: declared at RESOLVE and played at ENCOUNTER on its day, as a fight is. No new step.
### 3.4 What ends it
The three endings `proceed` has, and no fourth: someone **yields or leaves** (accepts, concedes, walks out); a whole round passes in which nobody does
anything (**rested**); or the turns of its days are spent (**budget**). An end is not a verdict.
### 3.5 How small carried things ripen
A carried thing weighs 0 when sent. Once it has been refused, or left without an answer for a whole stretch, it counts its row's weight (at least 1)
toward the matter between sender and receiver. The reader is the one WAITING builds for "what waits on them" (today `harness/play_surface.py::answers_him`; the sum needs it under `queries/`, one
owner, read by both), with the refusals record: the same list, summed. When the sum reaches the line, **either** of the two is given the occasion (one row of
`occasion_answers`, answered by asking for the meeting). It is an occasion, never an act: he may let it lie (ED-IN-0517). Where STRAWS or PLEA already
gave that person an occasion on that matter, this raises its worth and adds none (GATHERINGS' own rule).

So: three petitions unanswered, then a demand, and the next thing between those two is a scene in which the lord must answer in person.
### 3.6 What it leaves behind
Whatever its acts wrote, as now: a bond, a duty, an agreement, a stance moved, a thing known. And one Event, `scene.closed`: who was there, the matter,
how it ended, with the acts in it and the carried things that ripened into it as its causes. The scene is an opportunity like any other, so the same
two do not replay the same matter that season unless news comes (`Allowance.done`, `_closed_by_refusal`); that is what stops a scene that settled nothing
from firing again next stretch.
### 3.7 What it costs
The caller: one of the five, and the days. The called and the watchers: the days only (R11: the five are those you start; R3: a seat holder's answering
is not his five). Nobody's season is spent by being asked.
### 3.8 How it is told
One episode, not a list: what had piled up (its causes), who came, the turns in order, how it closed and what now stands. In-service acts get no line
of their own; they appear as the causes of the episode they led to, or not at all. `harness/chronicle.py` already reads the Scene, so this is a change
of what it groups by.

## 4. The v19 cards
| card | effect |
|---|---|
| AGREEMENTS (part 2) | Its "hands over, the other accepts, in one place" is a two-turn scene. It lands first and is not blocked; SCENES then replaces its same-meeting accept with a turn. Its "drawing up alone is a written piece, not a meeting" stands. |
| FORGERY | "costs a written piece like any other paper" stands under the retained cap. Add: never a meeting; told on its own line; puts full weight on the matter once found. Note from the census: `forge` is done 136 to 160 times a season as his own business, which is the flood the card's "made when there is a use for it" must end. |
| TELLING, LIES, INQUIRY | `tell`, `lie`, `interview` become in service. They edit the same rows of `verb_table.yaml`; FREE WORDS lands before the talk track opens, or it collides. |
| ARGUMENT | Unchanged in what it builds. `argue` is the speech inside a scene, and the full form will run more often. |
| PLEA, RISING | `petition` stays written and capped. An ignored plea now also adds to the matter between petitioner and lord. Must not pay twice with RISING: same rule as 3.5. |
| STRAWS, GATHERINGS | Same family: a line crossed gives an occasion. Unchanged; SCENES borrows their no-double-pay rule and must land after STRAWS for the shared stamp in `questions_for`. |
| COURT | Unchanged. It should write the same closing Event, so a court and a scene are told alike. |
| WAITING | Must precede SCENES: its list of what waits is the ripening reader. |
| OFFERS, PAGE | The list must show the price truly: "a day" or "one of your five". PAGE's "whom first, then what to do there" is the player's turn in a scene; PAGE waits for SCENES or builds the wrong picker. |
| RETELLING, CHRONICLE | RETELLING's shuffle is the control for the weights (section 6). CHRONICLE tells by episode. Both after SCENES. |
| ORDERS | Defying is its chain; the weight a defiance puts on the matter is one row here, read by ORDERS' events. |

## 5. Two new cards
### FREE WORDS · track: choosing, before the talk track · S
- **Notice.** Telling, asking, reporting, passing something on and answering no longer use up one of your five. They take a day. A person who has
  written all they may can still meet, answer and act. Saying a thing to a duke costs what saying it to a miller costs; the duke may still say "another day".
- **Run.** Three worlds, one season, then eight. Count named people who end with a wanted act dropped for want of a meeting, and meetings holding only
  weight-0 acts. Today: 19 to 22 of 46 at the meeting cap; 37 to 42% of meetings hold only asking, telling, obligations and agreements. Control: the same
  worlds with every in-person weight set at the line, which is today.
- **Owns.** `verb_table.yaml`: the `reach:` block (`small` becomes `weight`); `data/verbs.py::reach_of`, `::_apply_reach`; `queries/world_q.py::reach_query`
  (the office-holder override is deleted); `decision/choose.py::pack_scenes` (a meeting is spent at the line); `data/fixtures.py` (`scene_at`).
- **Waits for.** Nothing. FORMS edits the same block and goes after it.
- **Wrong if.** In-service acts per named person rise more than half again over the control while acts that cite one as their occasion do not rise
  (carrying without reacting is the spam); any person says the same thing to the same person twice in a season; office holders hear more than their
  callers-a-day on more than one day in ten; or shuffling the weights among rows leaves all three counts where they were.
- **Rests on.** Jordan, 27 December (both rulings); ED-IN-0516 (1) and (2); ED-IN-0360; R11, R13.
- **Moves.** Yes: every seeded pin that packs a meeting.

### SCENES · track: choosing, after FREE WORDS, WAITING and STRAWS · L
- **Notice.** When a matter between two people has grown heavy enough, it is had out face to face: one asks, the other answers there and then, and what
  each does changes what the other may do next, until someone gives way, leaves, or the day ends. You read it as one episode with its causes. Being
  called to one costs you days and none of your five.
- **Run.** By hand in world 0, three arms: three pleas left unanswered and then a demand (a scene, and the lord answers in it); one plea and a demand
  (no scene); the first again with the line set out of reach (no scene, the answer comes a stretch later or never). Then three worlds, eight seasons:
  scenes per named person, turns per scene, how each ended, and the share in which someone answers another's act. Today that share is 0. Control: the
  line out of reach.
- **Owns.** `loop/encounter.py` (the scene played by rounds); `boot/chooser.py` (the turn entry); `state/carriers.py::Scene` (those present);
  `rosters.yaml: occasion_answers` (one row) and its stamp in `queries/world_q.py::questions_for`; `verb_table.yaml` (the Event `scene.closed`);
  `harness/chronicle.py` (told by episode).
- **Its parts, in order.** The full form of the existing rite at the line (speech turns only, the switch `proceeding_input` already has); then acts as
  turns; then the telling. Each later part is built only if the one before fails the bar below (Jordan, 27 December: as small and simple as possible).
- **Waits for.** FREE WORDS; WAITING (its list); STRAWS (the stamp); AGREEMENTS landed. An amendment to `04` §B.9, whose Scene has one person: Jordan's (R14 is the precedent).
- **Wrong if.** Fewer than half of scenes hold an answer to another's act; the middle scene has one turn a side (it is a list after all); more than a
  third end by the day running out (they do not close); a named person calls fewer than one or would call more than five in an ordinary season (the
  line is wrong, move the line); the same two replay one matter in one season with no news between; or any act in a scene was not its doer's choice.
- **Rests on.** Jordan, 27 December; 24 December on thresholds; ED-IN-0516 (1), (3); ED-IN-0517; R3, R11.
- **Moves.** Yes.

## 6. The smallest first step, and how each half is shown wrong
**First step (half a day, data and one deletion).** Add `weight` to the `reach:` block with every in-person row at the line except `tell`, `lie`,
`interview`, `train`, `tend` at 0; delete the office-holder override in `reach_query`; have `pack_scenes` spend a meeting at the line. Nothing else
moves. This alone answers "telling must not spend the season" and is the control arm for everything after.

**Half one wrong if** (three worlds, one season; control: all weights at the line): people at the meeting cap do not fall from 19 to 22 of 46; or
in-service acts per person rise over 1.5 times with no rise in acts answering them; or the shuffled-weights arm gives the same counts.

**Half two wrong if** (three worlds, eight seasons; control: the line out of reach): under 50% of scenes hold an answer (today 0%, so any design clears
0; the bar is half); the stretches between a demand and its answer do not fall against the control (today at least one stretch); over a third end by
`budget`; or stories that close (RETELLING's bar) are no more common than in the control.

## 7. Choices that are Jordan's
1. **Is making a bond one of your five?** `tie` alone is 82 to 117 meetings a season. At weight 2 a player befriends freely and only a bond pressed
   with something else is a scene; at 3 every friendship made costs a fifth of the season, as now. This one choice moves the share of freed meetings
   from about 40% to about 70%.
2. **Where the line sits** (3 here): the test gives the count of scenes a season, the taste is his.
3. **May a person call a scene under the line by choice?** A player who wants the duke face to face over a small thing: allowed at the price of one
   of the five (recommended: yes, the line says when a matter must be a scene, not when it may), or not.
4. **The amendment to `04` §B.9**: a Scene has those present, not one person.

## 8. One sum and one line, for a called scene and a called card
Jordan, 27 December (relayed): strife cards fire "once thresholds are hit, and these thresholds are summed game states". That is section 3.1 at the size
of a place. So there is one function, in `queries/world_q.py` beside `troubles`, worked out when asked and storing nothing:

**the sum for a scope = the weights of everything standing in it, each counted once for every season (for two people, every stretch) it has stood.**

- Scope of two people on a matter: what stands unanswered or refused between them, plus what one of them is about to do. At the line: a scene.
- Scope of a place: the troubles standing there, pleas unanswered among them (TROUBLES already lists them; it is the same item read at both sizes).
  At the line: the card for the heaviest kind, and the gathering.
- Scope of a larger place: the **mean** of its parts' sums, against the same line; its parts' cards are then not called.

One line (3) reproduces part 8's three numbers as cases of it: a trouble of weight 1.5 crosses in two seasons (threshold); three kinds of weight 1
cross at once (saturation); a province crosses when its towns on average have (density). It also catches what the three miss: two troubles for one
season and a third arriving. What is called is the same in both: an occasion in `occasion_answers`, written once at the crossing, raising an open
occasion's worth and never adding a second, heard as news, choosing nothing for anyone (rules 1.4, points 2, 5, 7, 8, kept as they are).

**Where they differ, and must:** the weight of an act is a column on the verb, the weight of a trouble a column on its kind (two lists of things, one
sum); a larger place takes the mean, since a plain sum would make a duchy cross by size alone; only the scope of two has the "about to do" term.

**What becomes unnecessary:** section 1.2's three separate readings and their numbers ("two seasons", "more than half, and at least two", "three
kinds"); TROUBLES' sweep over three kinds of candidate line (one sweep of one line and the kind weights) and two of its "three readings";
GATHERINGS' use of `era_quiet_seasons` as its line; rule 1.4 point 3's "saturation before density before threshold" (largest place, then largest
sum); DENSITY as a card (what is left is its sentences in `deck/strife.yaml` and the superior's occasion, which fold into STRIFE DECK); and the
separate stamp and ripening rule in SCENES above, which becomes a caller of this function. The cards' sentences and questions are content and stay.
The other session is testing part 8's firing; none of this was run here. Its risk to test: many light things (ten small pleas) summing to a
"failing town", which a cap on what one kind may add would mend.
