# The season as a container of time, part 2: how verbs sit in time and space

## Status: PROPOSED, NOT RATIFIED, except the rulings marked RULED in §1. Reference only.

Follows `proposals/2026-12-23-season-time-model.md` (PR #768) and `ED-IN-0516`. Nothing here is built.

**What it would change in `engine/season/`:** `verb_table.yaml` would state how each verb reaches the other
party; a `Scene` would record place, attendees and duration; `decision/budget.py` if seats add capacity.

## 1. Jordan's words, 2026-12-23, verbatim

1. "Our verbs, I think, also need to be understood in terms of how they function in time and space alongside
   others. Are they an actuality whereby the presence of others is required like a conversation, or a
   virtuality whereby a tangible content serves in lieu of a presence like reading a letter? Is the verb an
   order or command that must be propagated? Is the verb a response to a demand, and is the demand actual or
   virtual? Please carefully consider my intent here as this will help us define how a calendar of events
   work for scenes in terms of location, attendees and their locations, and time involved both directly and
   indirectpy"
2. "Perhaps we can consider scene budget increases based upon rung, ie ruler of realm would have largest
   scene budget to accommodate"
3. "I think proposing a refused scene shouldn't cost a slot"
4. "Yes, writing stays free, up to the paperwork cap" (answering: "Should writing stay free even where the same
   act face to face would cost a slot, so that you could argue or conspire by letter up to the paperwork cap?")

**(4) is RULED.** An act done in writing takes no scene slot, whatever the same act costs face to face; the
paperwork cap is its only limit. It follows that what counts as paperwork is decided by the form of the act,
not by a list of verbs, and that nothing sent in writing draws its reader into a slot. Its size and replies: (5).

5. "Yes, five you start, first replies free" (answering: "Is it five pieces you start, with first replies free?")

**(5) is RULED.** A person may start five written pieces a season. The first reply to a thing sent to them
does not count; it follows that a reply to that reply does. Not ruled, proposed with it: one order addressed
to several people counts once; the cap does not rise with rank.

6. "Yes, seat holders get extra answering slots" (answering: "Do seat holders get extra answering slots by
   rank, as in the table?")

**(6) is RULED.** A seat holder has extra slots, usable only to answer someone who approaches them in person.
This overrules `04_CODE_ARCHITECTURE.md` §A.3 row 15 ("no seat carries a bonus"); the row is owed an amendment
when this is built. Proposed, not ruled: settlement 1, territory 2, duchy 3, realm 4, by the highest seat held,
spent before the person's own five.

(3) is taken as his position. It replaces the originating session's and this session's proposal that the
starter of a refused scene loses the slot. (2) is under consideration, not ruled.

## 2. Proposed reading (Claude's, not ruled)

Four properties, independent of one another:

| property | values |
|---|---|
| how it reaches the other party | in person; person or letter; letter only; at a place or thing; by force; at a sitting; alone; a journey |
| whether it is an order | others must receive the word and then act in their own time |
| what prompts it | a person in front of you; a document; a date; a state of the world (a wound, a worn bridge, an empty seat); nothing |
| time | direct (days a person is occupied) and indirect (days that pass without them) |

The demand's form and the answer's form are independent: a letter may be answered in person (a challenge),
and a spoken request may be answered by letter.

Where a verb admits either form, the person chooses at the time: a letter is slow, takes no slot, counts
against the paperwork cap and leaves a thing that can be forged, seized or destroyed; meeting takes a slot and
days but is immediate and leaves no document. This would make "paperwork" follow from the form instead of a
separate hand-kept list.

### What one calendar entry holds

Place; who must attend and where each is when it is arranged; who may attend; who is merely there; the earliest
day all required people can arrive; days each is held; what it sends, to whom, and when it arrives; what answer
it waits for and by when; what happens if none comes.

An order is a chain of entries, not one: given, carried, received, obeyed or refused or reread, carried out,
reported back. Only the links a person attends to take their time.

Indirect time: a person's journey; the carriage of a letter or order; the gathering of an army or a sitting;
the duration of a work, a watch, a healing; the wait for an answer.

## 3. What the game does today (read 2026-12-23)

- A `Scene` records the person who started it: no other person, no place, no duration.
- 12 verb rows require the other person to be where the actor is: argue, lie, give, fight, capture, challenge,
  accept, tend, tell, interview, tie, train.
- arrest, conspire, covenant, interrogate, confer, retain, oblige, pardon and determine concern a person and
  their rows ask no presence.
- No document travels. A petition reaches its addressee, and a decree every witness of its making, when made
  (`rosters.yaml: read_to_addressee`, `proclaimed`); a `give` needs the receiver present.
- A journey is one scene like any other, and each leg walked lowers the next season's budget. Pricing a journey
  by route cost exists (`data/geography.py::leg_price`) but ships off (`route_pricing`). Nothing measures days.

## 4. Rank and scene budgets

`04_CODE_ARCHITECTURE.md` §A.3 row 15 (ratified) refuses a seat bonus: "A seat's capacity is its
establishment — more named persons, each with their own budget". The bonus was deleted at `B43.01`. Adopting
(2) overrules that row.

Scenes aimed at a person in one season (acts done about an absent person left out), by the highest rung whose
seat they held at the start: mean / most.

| seed | realm (4) | duchy (4) | territory (23) | settlement (2) | no seat (67) |
|---|---|---|---|---|---|
| 0 | 4.0 / 8 | 1.5 / 3 | 2.0 / 11 | 1.0 / 1 | 0.4 / 6 |
| 1 | 2.8 / 7 | 2.0 / 3 | 1.7 / 6 | 0.5 / 1 | 0.4 / 6 |
| 2 | 3.5 / 9 | 2.0 / 4 | 2.6 / 7 | 1.0 / 2 | 0.3 / 5 |

Variant proposed: the extra capacity may be spent only on answering those who come to you; what you start
yourself stays at five.

## 5. Verb by verb (draft; the second to fourth columns are Claude's proposal)

| verb | proposed: how it reaches | others must get word and act | can answer | the game's row asks today |
|---|---|---|---|---|
| carry | a journey |  | a document | no presence |
| argue | person or letter |  |  | the other person there |
| arrest | by force |  | a document | no presence |
| commit | person or letter |  |  | no presence |
| comply | alone |  | a document | no presence |
| conceal | alone |  |  | no presence |
| confer | person or letter | yes | a state of the world | no presence |
| convene | letter only | yes |  | no presence |
| covenant | person or letter |  |  | no presence |
| create_record | alone |  |  | no presence |
| destroy_record | at a place or thing |  |  | no presence |
| determine | at a sitting |  | a date | no presence |
| dispatch | letter only | yes |  | no presence |
| establish | letter only | yes |  | no presence |
| declare | letter only | yes |  | no presence |
| evade / defy | alone |  | a document | no presence |
| exchange | person or letter |  |  | no presence |
| forge | alone |  |  | no presence |
| lie | person or letter |  |  | the other person there |
| forgive | alone |  |  | no presence |
| found | at a place or thing |  |  | no presence |
| build | at a place or thing |  |  | no presence |
| give | person or letter |  |  | the other person there |
| issue | letter only | yes |  | no presence |
| warrant | letter only | yes |  | no presence |
| fight | by force |  |  | the other person there |
| capture | by force |  | a document | the other person there |
| challenge | person or letter |  |  | the other person there |
| accept | by force |  | a document | the other person there |
| requisition | letter only | yes |  | no presence |
| march | by force | yes | a document | no presence |
| marshal | letter only | yes |  | no presence |
| surrender | person or letter | yes |  | no presence |
| migrate | a journey |  |  | no presence |
| move | a journey |  |  | no presence |
| oblige | person or letter |  |  | no presence |
| open_case | letter only |  | a state of the world | no presence |
| pardon | letter only | yes | a state of the world | no presence |
| petition | letter only |  | a state of the world | no presence |
| construe | alone |  | a document | no presence |
| release | person or letter |  |  | no presence |
| restore | at a place or thing |  | a state of the world | you at the place |
| craft | at a place or thing |  |  | you at the place |
| retain | person or letter |  |  | no presence |
| conspire | person or letter |  |  | no presence |
| revoke | letter only | yes |  | no presence |
| sabotage | at a place or thing |  |  | you at the place |
| raze | by force |  |  | no presence |
| riot | by force |  | a state of the world | no presence |
| seize | by force |  | a document | no presence |
| seize_place | by force |  |  | no presence |
| speak | at a sitting |  | a date | no presence |
| succeed | letter only | yes | a state of the world | no presence |
| survey | alone |  |  | no presence |
| tend | in person |  | a state of the world | the other person there |
| tell | person or letter |  |  | the other person there |
| examine | at a place or thing |  |  | you at the place |
| interview | in person |  |  | the other person there |
| interrogate | in person |  |  | no presence |
| research | at a place or thing |  |  | you at the place |
| surveil | at a place or thing |  |  | you at the place |
| thread_read | at a place or thing |  |  | you at the place |
| reconstruct | alone |  |  | no presence |
| tie | in person |  |  | the other person there |
| knot | in person |  |  | no presence |
| train | in person |  |  | the other person there |
| recruit | letter only | yes |  | no presence |
| form_unit | letter only | yes |  | no presence |
| assign_troops | letter only | yes |  | no presence |
| disband_unit | letter only | yes |  | no presence |
| discharge_troops | letter only | yes |  | no presence |
| order_unit | letter only | yes |  | no presence |
| transfer | letter only | yes |  | no presence |
| utter | person or letter |  |  | no presence |
| work | at a place or thing |  |  | you at the place |

### Written acts a person makes in a season today (one season per seed, 100 people)

Writing costs a scene slot in the game today, so these are lower than what free writing would produce.

| | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| letter-only verbs and `create_record`: acts / most by one person / people over 5 | 48 / 5 / 0 | 54 / 6 / 1 | 50 / 5 / 0 |
| the same plus verbs that could go either way: acts / most / people over 5 | 174 / 7 / 7 | 191 / 7 / 10 | 173 / 7 / 8 |

## 6. Open

1. ~~Do seats add capacity?~~ Ruled, §1 (6). Open: the numbers. [ASSUMPTION: once the extra slots are gone,
   answering in person uses one of the five]
2. ~~Does writing stay free, and what is the cap?~~ Ruled, §1 (4) and (5). Open: whether one order to
   several people counts once [ASSUMPTION: it does].
3. After a refusal, may the same proposal be put to the same person again that season? [ASSUMPTION: not until
   something has changed: the no-spam requirement, `ED-IN-0516` (5)]
4. A journey made to propose something that is refused: the days are spent. [ASSUMPTION]
5. How many days a unit of route cost takes.

## 7. Era, regime, strife, arc, story: narrative legibility

Jordan, 2026-12-23, verbatim:

- "Is there a way to evaluate every action taken and the contents therein within the contexts of era regime
  strife arc story? Basically a way to key log something for post hoc evaluation and fitting to produce
  narrative legibility?"
- "Remember that era regime strife arc story are ALL temporal as the legibility of aggregates of character(s)
  and events within contexts"

The second is taken as a definition: all five are spans of time that make an aggregate of characters and events
readable in a context. None is a label on a single act.

- "Yes, add regime; one common span form for all five." (answering: "Is that common form what you mean, with
  regime added as a span it does not yet have?")

**RULED.** Era, regime, strife, arc and story share one span form, and regime becomes a span of its own. It
follows that story is a span of its own too, not the strife's name. The form, as put in that question:
context; characters and their parts; events; what
opened it; its turns; what closed it, or still open; its name as a given person would tell it. They overlap;
none is forced to sit inside another. A later event may pull an earlier act into a span.

Proposed, not ruled: the spans are computed after a run from its kept record, written to a file, and never
stored in the game (`ED-IN-0225`: an arc has no carrier).

**What exists (read 2026-12-23).** The run keeps every act, its payload, its Scene's question and deciding term,
its Events with causes, and who learned what from whom, in memory; no tool writes the whole record to disk.
Readers: eras (`queries/world_q.py::flows_in`), strife strands (the same), arcs (`harness/arc.py`), matched
story patterns (`harness/storybar.py::stories`), one chain printed with era and story names
(`harness/chronicle.py`). The chronicle's "story" name is the strife strand's name. Regime is read only as the
constitution in force at the moment of asking; counting its changes is deferred (`B38.18`).

**Measured: seed 0, four seasons.** 1,578 acts kept, 1,496 with an Event, 95% of those leaving a durable write.
Strife strands: 7, holding 83 acts, 67 of them in one. Arcs: 17 persons, 24 acts. In neither a strand nor an
arc: 1,488 of 1,578. Eras: one "troubled times" era holds 1,490 of the 1,496. Some strand names show raw record
ids. Story patterns were not measured.

**Guard for any fitting.** Loosening a reader raises coverage whether or not the telling improves. Compare each
reading with the same record with its causes reshuffled (`storybar --null` does this for story patterns).

## 8. A regime's end, and rules that change

Jordan, 2026-12-23, verbatim:

- "Yes, that rule for ending a regime matches. Note that it can be held as a dynamic rule set so that rules can
  evolve over time, but there is internal resistance and \"precedent\" for acting in a way contrary to a presumed
  rule but enough actions over time could change the rule maybe"
  (answering: "a regime ends when the form of rule changes, or when a different faction takes the realm's seat")
- "Rules are how a faction wants to choose and operate and decide"

**RULED.** A regime ends when the form of rule changes or a different faction takes the realm's seat; a new
ruler of the same faction under the same form starts a new era only. Rules are how a faction wants to choose,
operate and decide. **His direction, not settled ("maybe"):** rules are a set that can change; acting against one
meets internal resistance and makes precedent; enough such acts over time may change it.

**Today (read 2026-12-23).** Each seat's way of being filled and removed, and the succession orders, are fixed
world data no act writes. `establish` can change which acts a seat may do. A verdict's table names `precedent`
as a write and nothing performs it; precedent is also a kind of evidence in a hearing, which a theocracy refuses.
The hesitation a person feels against their convictions (`decision/options.py::scruple`) ships switched off
(`refusal_axis=None`).

**Proposed (Claude's, not ruled).** Each faction has its own rules for choosing, operating and deciding. A breach
is possible, not forbidden. Resistance is the actor's hesitation and other members refusing, contesting or
petitioning. A breach that stands is precedent against the rule; one reversed or punished strengthens it.
Enough standing breaches within living memory change the rule, on a date. The rule in force is worked out from
its starting form and the record of breaches, not stored as a number. The realm's form of rule is then the rules
of the faction holding its seat.

## 9. Back to the original questions

Jordan, 2026-12-23, verbatim: "Tentative for that now, it's not imperative to this session as we are more
interested in original session premises" (answering: "Does only a breach that stands count against a rule?").

The breach rule is **tentative** and set aside. Where the brief's §5 questions stand:

| brief §5 | standing |
|---|---|
| 1, does being drawn in use a slot | a refused proposal costs none (§1 (3)); answering uses slots, seat holders having extra ones (§1 (6)) |
| 2, do days replace the five or sit alongside | open |
| 3, attendance and lead time: one number or two | two, direct and indirect, from §1 (1) [ASSUMPTION: applied by implication] |
| 4, which acts are paperwork, and the cap | whatever is written; five started, first replies free (§1 (4), (5)) |
| 5, does fieldwork cost anything | [ASSUMPTION: no] |
| 6, is a solitary act "doing a thing" | open |
| 7, does a long work block the person | open |

## 10. Slots against days: a second reading

Jordan, 2026-12-23, verbatim: "Slot versus days seem to be mutually exclusive to me. Have Opus interrogate
slots requiring saliency versus days then extend interrogation into other inquiries this session concerning era
regime strife arc story."

A read-only Opus critic agreed (it ran nothing). Its reading, none of it ruled:

- Slots and days answer one question, what runs out. Keep slots; drop days as a budget. The season's five rounds
  say when a thing happens and are not a second allowance. A `Scene` would need a place and attendees.
- "Salient" cannot be the test for a slot: letters and refused proposals are free by ruling and can matter most,
  and nothing judges importance at the time a slot is charged. A slot buys an in-person encounter that goes ahead.
- Not raised by the critic: on that wording alone, solitary work (training, building, watching) has no limit.
  [ASSUMPTION in the question put to Jordan: it spends a slot too.]
- **§1 (3) overturns an earlier ruling of Jordan's, A-62** (a refused Scene counts against the budget,
  `04_CODE_ARCHITECTURE.md` Part D row 51). Not said when (3) was recorded.
- Refused proposals need a bar on repeats for lost contests as well as failed preconditions.
- Spans read after a run judge the past by the final world (`queries/world_q.py::_rule_replay`: a holder since
  dead is not found). Read each span as its season ends.
- An empty seat reads as the default form of rule, `crown`, so a vacancy under another form would look like a
  change of regime.
- "Worth my slot" (asked beforehand, by one person) and "mattered to this span" (asked afterwards, of the
  record) are two judgments. Spending a slot must not decide what a span holds.
- §9 and earlier replies recommending slots and days side by side are withdrawn.

Jordan, 2026-12-23, verbatim: "no" (answering: "Is a slot spent on anything you do in person, alone or with
someone, however minor, with no days at all?"). [ASSUMPTION: minor things take no slot, so a slot needs
something lasting at stake; the question was compound and the one word does not say which part it rejects.]

**Proposed test (Claude's, not ruled).** A slot is spent by a face-to-face act whose kind can change who holds
or is bound to what, or a body or a life; readable from `verb_table.yaml`'s `writes` before the act. Spends:
arrest, commit, confer, covenant, determine, give, fight, capture, accept, march, surrender, oblige, release,
retain, conspire, raze, riot, seize, seize_place, speak, tend, interrogate, tie, knot. Free: argue, exchange,
lie, challenge, tell, interview, train, utter. Free acts are limited by the bar on repeats; solitary work by
one long work at a time.

