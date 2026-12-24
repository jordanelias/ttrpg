# The season and time, part 11: reading the five spans, and how hard each holds

## Status: PROPOSED, NOT RATIFIED. Reference only.

2026-12-24. The short design that R24 waits on, and the rework R25 calls for. Rulings used: R4, R5, R16 to R28
(part 2 §2). One critique applied, not audited again. Nothing here is built. Paths are under `engine/season/`.

## 1. In plain words

- A reader goes over a finished run and says, for any act, which **era, regime, strife, arc and story** it belongs
  to, and when each of those opened and closed. It stores nothing and the game never consults it.
- **The reader alone changes nothing in play, and that is all the first stage builds (R24).** Its eras will be
  wrong at first, since the game still starts a new one at every new ruler.
- Making eras follow your rulings is a separate step that does change play: it changes what courts hear about the
  times and which realm troubles are put to people. Results from saved runs will differ.
- Smaller spans holding harder is a later step again. The game has no weight today that stands for a person's own
  arc or for a story.

**One question.** Does a war that takes hold end an era of peace? R19 closes an era when troubles are resolved and
a peace has lasted. Nothing closes the era of peace that follows: it would run on through the next war and be
closed, with that war inside it, only when that war too was settled. *Recommended:* yes, once the war has lasted
the same two seasons, dated to its outbreak; a short flare does not count.

## 2. One form for all five (R4)

A span is: its kind; the event that opened it; the event that closed it, if any; where; who is in it; its name.
The reader returns the list of spans, and for each act the span or spans of each kind it falls in. Any may be
empty. It extends `harness/chronicle.py::tell`, which returns an era and a "story" per act today; that "story" is
a strife, and is renamed.

| span | opens | closes | built from |
|---|---|---|---|
| era | when the last closes | every major trouble resolved, then 2 quiet seasons, dated to the resolution (and the question above) | the era cut in `queries/world_q.py` |
| regime | the faction holding the realm differs from the last known one | the next such change (R5, R26) | the record, point by point: who held the realm (else the sovereign's seat) and their faction **then** |
| strife | the opening events the game already uses | an act ends it and nothing made in it is still held (R27) | the strands, `flows_in` |
| arc, person | the first act on an aim that changes both them and the world | the aim met or dropped, or death, each read from the record | the test in `harness/arc.py` |
| arc, settlement | the first strife there | 2 seasons with no strife there | the strifes at that place |
| story | the first act of a connected group of acts linked by cause | 2 seasons with no further act linked to it; a late answer reopens it | the cause links the chronicle follows |

An era is named war, peace or change (R20); a regime by its faction and form of rule; a strife by what it is over
and where; an arc by the person or place and the aim or trouble; a story by how it ended. The count of 2 is one
configured value, shared with the ending (R28). An empty seat does not end a regime. [ASSUMPTION]

**Why the reader cannot use today's regime replay:** it follows one seat, chosen by who holds the realm now, so a
takeover by another faction is invisible to it (shown by a planted run).

**Strife closing, two rules.** "Still held" counts only restraints made by that strife's own acts, judged from the
record as of the closing act, so a later unrelated arrest does not reopen a finished war. The same test applies to
a named condition such as a war. A strife that merely goes quiet is not closed (R27).

**Told from one person's side**, each span is built from what that person has heard, and one they have not heard
of is left out.

**Length and number of people (R17)** are reported for each kind: a run where stories outlast eras is a finding,
not something the reader forces.

**What it will show at first.** Strifes cover little of what happens, chains are short because acts do not record
what prompted them, hunger and weather belong to no strife, and schism and dearth have no reader at all. The
reader makes all of that countable.

**Checked by:** a small planted world for each span where it opens and closes, and the same world without the
closing act, where it stays open; the world's fingerprint unchanged by a reading.

## 3. The era step (changes play)

The cut lives in one place (`_eras`), so it is changed there and never copied into the reader. No cut at a new
ruler (R18); a cut where a resolution has been followed by the quiet time (R19). "Major" means a named condition
of the realm (civil war, foreign war, occupation, contested seat, schism, dearth) or a strife between holders of
realm or duchy seats, ranked as they stood when it opened. The court reads only conditions still standing. Era
names move from reigns to war, peace and change.

## 4. How hard each holds (R25)

"Holds" means how much a span weighs on what a person in it chooses: a weight on the choice, never a removed
option or a forced act, and never touching dice (`ED-IN-0352`).

**Today.** The game weighs a person's temperament and their feelings about others; a goal of a faction or body
they belong to; their office; and what circumstance has just handed them (an empty seat, a war to march in, an
occupied place, a short or a full larder, an errand). The last already covers part of what an era or a strife
would weigh. A person's own want carries no weight (`aim_term`), and nothing weighs a story.

**Proposed.** Each span has a weight on an option that answers it, on one scale, ordered
era < regime < strife < arc < story:

- era and strife: extend the existing circumstance rows (`rosters.yaml: occasion_answers`), so nothing is counted
  twice;
- regime: the office weight;
- arc: a weight for a person's own want, which does not exist yet;
- story: a weight for answering what was just done to or before them, which needs causes to be recorded first.

No row names a person or an outcome. **Checked by** the loader refusing sizes out of that order, each weight set
to zero giving back today's run, and a report of how often each one changes the leading option. That report is
evidence, not the test: a one-season run cannot order them (seeds 0 to 2: the office weight changed the leading
option rarely or never, and at one seed nobody had a stake in any strife).

Strife is still the widest point, as in your diamond: it is made by individual acts and felt by people who did
none of them.

## 5. Order of work

1. The reader, with eras as cut today and marked as such. Changes nothing in play. This is R24's first stage.
2. The era step. Changes play.
3. Recording what prompted an act; then the weights.

## 6. Not verified

How often each span would open and close in a real run; whether a seat holder's faction at a past moment can be
recovered from the record in every case, the dead included; settlement arcs; the person-told reading of regime and
arc.
