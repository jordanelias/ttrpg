# The season and time, part 3: the model, and how subsystems join it

## Status: PROPOSED, NOT RATIFIED. Reference only. Not yet stress tested.

**Shown to Jordan before its steelman critique (R7): treat nothing here as a vetted proposal yet.**

Claude's model, built on the rulings in part 2 (R1 to R6). Nothing is built.

## 1. Three clocks

| clock | unit | what it is for | exists today |
|---|---|---|---|
| season | one season | the world moves: harvest, wear, healing, dates falling due, long works, oaths | yes (`calendar`, `matter`, once each) |
| round | five to a season | when a thing happens and where each person is | yes (decide, resolve, encounter, witness), but a round means nothing to the people in it |
| scene | a subsystem's own exchanges or beats | how one encounter is fought or argued | yes, inside the subsystem |

The rule that joins them: **an inner clock never moves an outer one.** A duel of thirty beats and a single
exchange of words both happen within one round. A subsystem that needs longer says so in what it returns (the
matter is adjourned, the siege continues), and the season loop books the next round or season.

Days are counted nowhere.

## 2. What limits a person

| limit | amount | spent by |
|---|---|---|
| slots | five | an encounter with something at stake (part 2 §4, draft) |
| answering slots | by the seat held (R3) | answering someone who comes to you in person |
| letters | five started, first replies free (R2) | writing (R1) |
| place | one per round | being somewhere; a journey uses rounds, not slots |
| long work | one at a time [ASSUMPTION] | building, research, a watch, training alone |

**A hole in the draft test.** If minor face-to-face acts take no slot, nothing but the repeat bar limits them,
and one person can have nearly two thousand different things to tell. A bound is needed. Proposed: a minor act
happens inside an encounter the person is already in, or else one to a round.

## 3. One round, in order

1. **Offer.** Each person chooses what to do, including who to approach, from what they knew when the round
   began.
2. **Answer.** The person approached accepts or refuses. A refused approach costs the proposer nothing and may
   not be put again until something changes. [ASSUMPTION: "refused" means the encounter did not happen; a
   contest lost is an encounter that happened.] The game has no such step today: the other party has no say
   until the contest is rolled.
3. **Place.** Each person is in one place. Several people who come to the same person are heard one after
   another. Someone elsewhere cannot be met this round.
4. **Play.** The encounter runs, calling a subsystem if its verb has one.
5. **Record.** The act keeps its season, round, place, who took part and who only saw.

A person who is killed, taken or gone by the time their turn comes cannot be met; the booking lapses and costs
nothing. [ASSUMPTION]

## 4. Things that cross rounds

| thing | takes | while running |
|---|---|---|
| letter or order | arrives next round nearby, one round more for each leg of road | can be seized, lost or overtaken by events |
| journey | a round for each leg | the traveller can be met only on the road |
| muster, sitting | called in one round, assembles in a later one | those summoned decide whether to come |
| long work | several rounds or seasons | holds the person's one long work |
| oath, debt, petition unanswered | seasons | stays open; cannot be filed again |

Round numbers for carriage and travel are illustrations, not measured against the map.

## 5. How a subsystem joins

A subsystem is not a clock of the season. It declares, and the loop books:

| it declares | meaning |
|---|---|
| who must be there, who may be | the loop checks place and offers the answer step |
| where | one place |
| whether it has stakes | decides the slot |
| whether it finishes now | if not, what brings it back: a date, an arrival, another round |
| what it leaves behind | what the record keeps, so the spans can read it |

## 6. What this gives era, regime, strife, arc and story

A dated, placed record with its participants. Turns of a span can be ordered by season and round. Each span is
read as its season ends, so the past is judged as it stood then. Whether an act cost a slot plays no part in
whether a span holds it.

## 7. Each subsystem as it stands, and what it would need

Read from the code by a second agent, not run. Paths are under `engine/season/` unless they start `modules/`.

The season is the only clock the world keeps. An Event records its season and no round or place; only what a
person remembers also records the round (`state/carriers.py`). No scene, fight, sitting or journey has a
duration. Every deadline counts whole seasons.

| subsystem | today | read at | under this model |
|---|---|---|---|
| personal combat | up to 12 exchanges of 24 beats inside one scene; the target spends nothing and has no say | `modules/combat/fight.py`, `config.py`; `seam/wrappers/combat.py` | already inside one round; needs the answer step only where the target is free to decline |
| mass battle | the army crosses any distance and fights in the same round; up to 6 bouts | `modules/mass_battle/massbattle.py`; `seam/wrappers/mass_battle.py` | marching takes rounds; a siege or unfinished field comes back |
| social roll | one draw; no time in or out | `modules/social_contest/roll.py` | nothing |
| proceedings | speakers take turns, bounded by venue; `adjourn` is written but no later sitting resumes it; others are "assumed free" | `modules/social_contest/proceeding.py`; `seam/wrappers/sigma.py` | declare who must attend and where; resume from the adjourned state |
| sittings and dates | called for a later season; cannot be called and held in one season | `loop/effects_governance.py`, `loop/calendar.py` | a date in rounds, so a sitting can follow its summons in the same season |
| fieldwork | one scene, any depth; presence required to examine, research, surveil | `modules/fieldwork/find.py` | long inquiries become long work |
| settlements | harvest and eating once, before any scene | `loop/matter.py`, `modules/settlements/` | nothing: the season clock |
| bodies | illness rolled once a season, no onset or length | `modules/bodies/spell.py` | nothing |
| travel | arrival is immediate; the cost is one budget point until next season; nobody is ever on the road | `loop/effects_migration.py` | a journey occupies rounds |
| oaths, challenges, petitions, records | terms of whole seasons | `loop/matter.py`, `data/fixtures.py` | nothing, unless a challenge should be answered within the season |
| memory | fades by season; first and last round alike | `state/ledgers.py` | nothing |

**The largest gaps:** the other party has no step to accept or refuse; acts and events carry no round or place;
movement is instant; sittings lag a season.
