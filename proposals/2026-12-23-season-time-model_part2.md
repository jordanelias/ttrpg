# The season and time, part 2: where the design stands

## Status: PROPOSED, NOT RATIFIED, except items marked RULED. Reference only.

Collated 2026-12-23 from the whole session. Part 1 is the opening brief
(`proposals/2026-12-23-season-time-model.md`, PR #768, with `ED-IN-0516`); part 3 is the time model and how
subsystems join it; part 4 is the audit and stress tests. Nothing is built.

## 0. Where it stands after the critiques

Parts 3 and 4's models are not to be adopted as written.

- **Ruled since (R8): encounters and time both run out.** How they combine is drafted in part 7 and is
  being critiqued; part 6's encounters-only recommendation is replaced.
- **Then:** does a letter that asks for something wait for an answer (recommended: yes); may things people set
  in motion come due within the season?
- **Held up under attack:** the season as container; inner clocks never moving outer ones; a step where the
  person approached accepts or refuses; a draw weighted by office when several want one person; announced
  gatherings; era to story as readings of the record, needing cause more than a finer clock.
- **Earlier rulings the model must meet:** a visit occupies the person visited (A-63); rank affects who is seen
  first, visits can be booked, a blocked petition grows more urgent (A-64); every scene changes something,
  refusals included (A-81).

## 1. The requirement (Jordan, `ED-IN-0516`, verbatim)

"Basically there needs to be a temporal container (a season) within which all actions resolve and events occur.
There needs to be a way to allow for discrete sequences without time conflicts or duplication as well as a way to
prevent spamming or repeating."

Also from that row: doing a thing means a character "has been involved in a *scene* where there's an interaction
with another character (or more) that has consequences"; the season budget "should be taken up by important
consequential encounters, which typically means that a subsystem has been called upon by a verb? Or ... I'm not
sure."; paperwork is free but capped; days were raised as a possibility.

## 2. Ruled

| # | ruling | follows from it |
|---|---|---|
| R1 | An act done in writing takes no scene slot | what is paperwork is decided by the form of the act |
| R2 | A person may start five written pieces a season; the first reply to a thing sent to them is free | a reply to that reply counts |
| R3 | A seat holder has extra slots, only for answering people who approach them in person | overrules `04` §A.3 row 15; the row is owed an amendment when built |
| R4 | Era, regime, strife, arc and story share one span form; regime becomes a span | story is its own span |
| R5 | A regime ends when the form of rule changes or a different faction takes the realm's seat | a new ruler of the same faction and form starts an era only |
| R6 | Rules are how a faction wants to choose, operate and decide | |
| R7 | A proposal is put through a curious, adversarial steelman critique by Opus before Jordan is shown it | how this work is done, not how the game plays |
| R8 | Encounters and time both run out in a season: "Both." | replaces "slots and days seem to be mutually exclusive" |

All five spans are temporal: "the legibility of aggregates of character(s) and events within contexts". The span
form: context; characters and their parts; events; what opened it; its turns; what closed it, or still open; its
name as a given person would tell it. Spans overlap; none is forced inside another; a later event may pull an
earlier act into one.

**Jordan's position, taken as standing:** proposing a refused scene costs no slot ("I think"). It overturns his
earlier ruling A-62 (a refused Scene counts, `04_CODE_ARCHITECTURE.md` Part D row 51).

## 3. Stated direction, not settled

- Slots and days "seem to be mutually exclusive to me" (replaced by R8).
- A slot is not owed for everything done in person ("no"). [ASSUMPTION: minor things are free.]
- Faction rules may be a set that changes: acting against one meets resistance and makes precedent; enough acts
  may change it ("maybe"). Tentative, and not this session's concern.
- Scene budgets might rise with rank (now answered in part by R3).

## 4. Open

1. Which face-to-face acts spend a slot. Draft test, put and not yet answered: a slot is spent by an encounter
   whose kind can change who holds or is bound to what, or a body or a life (column in §6).
2. Days: whether anything counts them at all.
3. Extra slot numbers by rank. Offered: settlement 1, territory 2, duchy 3, realm 4; §7 does not support duchy
   above territory. [ASSUMPTION: once extra slots are gone, answering uses one of the five]
4. Whether one order to several people counts once. [ASSUMPTION: it does]
5. When a refused proposal may be put again. [ASSUMPTION: not until something has changed, after a lost contest
   as well as a failed precondition]
6. Whether fieldwork costs anything [ASSUMPTION: no], whether a solitary act is "doing a thing", and whether a
   long work blocks the person. [ASSUMPTION: one long work at a time, no slot]
7. What changes a faction's rules.

## 5. Withdrawn or corrected

- Slots and days run side by side: withdrawn (Claude recommended it twice).
- "Salient" as the slot test: letters and refusals are free and can matter most; only the kind of act is known
  when a slot is charged.
- A slot for anything done in person: rejected by Jordan.
- "Journeys are priced by route": the pricing exists and ships off.
- The starter of a refused scene loses the slot (brief and Claude): replaced by Jordan's position above.

## 6. Verb by verb

"How it reaches", "others must get word", "answers" and the slot column are Claude's proposals; the fifth column
is read from `verb_table.yaml`.

| verb | how it reaches | others must get word and act | answers | the game's row asks today | slot, under the draft test |
|---|---|---|---|---|---|
| carry | a journey |  | a document | no presence | no |
| argue | person or letter |  |  | the other person there | no |
| arrest | by force |  | a document | no presence | spends |
| commit | person or letter |  |  | no presence | spends |
| comply | alone |  | a document | no presence | no |
| conceal | alone |  |  | no presence | no |
| confer | person or letter | yes | a state of the world | no presence | spends |
| convene | letter only | yes |  | no presence | no |
| covenant | person or letter |  |  | no presence | spends |
| create_record | alone |  |  | no presence | no |
| destroy_record | at a place or thing |  |  | no presence | no |
| determine | at a sitting |  | a date | no presence | spends |
| dispatch | letter only | yes |  | no presence | no |
| establish | letter only | yes |  | no presence | no |
| declare | letter only | yes |  | no presence | no |
| evade / defy | alone |  | a document | no presence | no |
| exchange | person or letter |  |  | no presence | no |
| forge | alone |  |  | no presence | no |
| lie | person or letter |  |  | the other person there | no |
| forgive | alone |  |  | no presence | no |
| found | at a place or thing |  |  | no presence | no |
| build | at a place or thing |  |  | no presence | no |
| give | person or letter |  |  | the other person there | spends |
| issue | letter only | yes |  | no presence | no |
| warrant | letter only | yes |  | no presence | no |
| fight | by force |  |  | the other person there | spends |
| capture | by force |  | a document | the other person there | spends |
| challenge | person or letter |  |  | the other person there | no |
| accept | by force |  | a document | the other person there | spends |
| requisition | letter only | yes |  | no presence | no |
| march | by force | yes | a document | no presence | spends |
| marshal | letter only | yes |  | no presence | no |
| surrender | person or letter | yes |  | no presence | spends |
| migrate | a journey |  |  | no presence | no |
| move | a journey |  |  | no presence | no |
| oblige | person or letter |  |  | no presence | spends |
| open_case | letter only |  | a state of the world | no presence | no |
| pardon | letter only | yes | a state of the world | no presence | no |
| petition | letter only |  | a state of the world | no presence | no |
| construe | alone |  | a document | no presence | no |
| release | person or letter |  |  | no presence | spends |
| restore | at a place or thing |  | a state of the world | you at the place | no |
| craft | at a place or thing |  |  | you at the place | no |
| retain | person or letter |  |  | no presence | spends |
| conspire | person or letter |  |  | no presence | spends |
| revoke | letter only | yes |  | no presence | no |
| sabotage | at a place or thing |  |  | you at the place | no |
| raze | by force |  |  | no presence | spends |
| riot | by force |  | a state of the world | no presence | spends |
| seize | by force |  | a document | no presence | spends |
| seize_place | by force |  |  | no presence | spends |
| speak | at a sitting |  | a date | no presence | spends |
| succeed | letter only | yes | a state of the world | no presence | no |
| survey | alone |  |  | no presence | no |
| tend | in person |  | a state of the world | the other person there | spends |
| tell | person or letter |  |  | the other person there | no |
| examine | at a place or thing |  |  | you at the place | no |
| interview | in person |  |  | the other person there | no |
| interrogate | in person |  |  | no presence | spends |
| research | at a place or thing |  |  | you at the place | no |
| surveil | at a place or thing |  |  | you at the place | no |
| thread_read | at a place or thing |  |  | you at the place | no |
| reconstruct | alone |  |  | no presence | no |
| tie | in person |  |  | the other person there | spends |
| knot | in person |  |  | no presence | spends |
| train | in person |  |  | the other person there | no |
| recruit | letter only | yes |  | no presence | no |
| form_unit | letter only | yes |  | no presence | no |
| assign_troops | letter only | yes |  | no presence | no |
| disband_unit | letter only | yes |  | no presence | no |
| discharge_troops | letter only | yes |  | no presence | no |
| order_unit | letter only | yes |  | no presence | no |
| transfer | letter only | yes |  | no presence | no |
| utter | person or letter |  |  | no presence | no |
| work | at a place or thing |  |  | you at the place | no |

## 7. Measured (realm of 100 people, one season per seed unless said)

- Scenes a season: 182 to 188. Slots spent per person: median 3 to 4, most 5.
- Being the person a scene is aimed at (dealings only): median 0, 90th percentile 3, most 7 to 11.

Mean / most approaches by the highest seat held at the start:

| seed | realm (4) | duchy (4) | territory (23) | settlement (2) | no seat (67) |
|---|---|---|---|---|---|
| 0 | 4.0 / 8 | 1.5 / 3 | 2.0 / 11 | 1.0 / 1 | 0.4 / 6 |
| 1 | 2.8 / 7 | 2.0 / 3 | 1.7 / 6 | 0.5 / 1 | 0.4 / 6 |
| 2 | 3.5 / 9 | 2.0 / 4 | 2.6 / 7 | 1.0 / 2 | 0.3 / 5 |

Written acts (made while writing still costs a slot, so fewer than free writing would give):

| | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| letter-only verbs and `create_record`: acts / most by one / people over 5 | 48 / 5 / 0 | 54 / 6 / 1 | 50 / 5 / 0 |
| plus verbs that go either way | 174 / 7 / 7 | 191 / 7 / 10 | 173 / 7 / 8 |

Narrative readers (seed 0, four seasons): 1,578 acts kept; strife strands hold 83 (67 in one), arcs 24, neither
1,488; one era holds 1,490 of 1,496 acts with an Event, mostly by date; story patterns not measured.

## 8. Jordan's words this session, verbatim, in order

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
4. "Yes, writing stays free, up to the paperwork cap"
5. "Yes, five you start, first replies free"
6. "Is there a way to evaluate every action taken and the contents therein within the contexts of era regime
   strife arc story? Basically a way to key log something for post hoc evaluation and fitting to produce
   narrative legibility?"
7. "Yes, seat holders get extra answering slots"
8. "Remember that era regime strife arc story are ALL temporal as the legibility of aggregates of character(s)
   and events within contexts"
9. "Yes, add regime; one common span form for all five."
10. "Yes, that rule for ending a regime matches. Note that it can be held as a dynamic rule set so that rules
    can evolve over time, but there is internal resistance and \"precedent\" for acting in a way contrary to a
    presumed rule but enough actions over time could change the rule maybe"
11. "Rules are how a faction wants to choose and operate and decide"
12. "Tentative for that now, it's not imperative to this session as we are more interested in original session
    premises"
13. "Slot versus days seem to be mutually exclusive to me. Have Opus interrogate slots requiring saliency versus
    days then extend interrogation into other inquiries this session concerning era regime strife arc story."
14. "no" (to: "Is a slot spent on anything you do in person, alone or with someone, however minor, with no days
    at all?")
15. "compile all messages and work from this session so far, collate and organize, orchestrate so that it is as
    current as possible and coherent, then pass to Opus to carefully audit and vet, complete with stress tests,
    how time can function in this game and how subsystems can hook into it properly"
16. "No it isn't a docs job"
17. "Just produce md files as you go"
18. "Perform a premise check on what a season means in terms of time and actions for a videogame."
19. "This premise check is abstract insofar as it will discuss the days technique and the incorporation of era regime
    strife arc story"
20. "Did you perform any curious adversarial steelman critiques with Opus for these proposals/thoughts on time? If
    no, that must be done before you show it as a proposal"
21. "yes, add that rule to CLAUDE.md."
22. "Both." (to: "What should run out in a season: your encounters, or your time?")
