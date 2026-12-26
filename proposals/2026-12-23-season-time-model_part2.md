# The season and time, part 2: where the design stands

## Status: PROPOSED, NOT RATIFIED, except items marked RULED. Reference only.

Collated 2026-12-23 from the whole session. Part 1 is the opening brief
(`proposals/2026-12-23-season-time-model.md`, PR #768, with `ED-IN-0516`); part 3 is the time model and how
subsystems join it; part 4 is the audit and stress tests. Nothing is built.

## 0. Where it stands

Ruled: a season's time is counted in days with travel; five meetings or fights are what a person may start; five
written pieces; orders go to someone under you and are free of both; the slate is a plan; things set in motion may
arrive later in the season; the reading of era, regime, strife, arc and story (R23 to R29).

**The current statement of the whole design is `..._part12.md`** (a Fable critique and correction, 2026-12-24,
checked once; proposed; its three questions are answered, R30 to R32). Its §B replaces part 9 §2, part 10 §4 to §6
and part 11 §2 to §4. Part 9 §2 stays ruled as the model to design around (R23); where part 12 adds to it, the
addition is proposed. Parts 3 to 11 are kept for their evidence.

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
| R5 | A regime ends when the form of rule changes or a different faction takes the realm's seat | a new ruler of the same faction and form starts no new regime, and no new era (R18) |
| R6 | Rules are how a faction wants to choose, operate and decide | |
| R7 | A proposal is put through a curious, adversarial steelman critique by Opus before Jordan is shown it | how this work is done, not how the game plays |
| R8 | Encounters and time both run out in a season: "Both." | replaces "slots and days seem to be mutually exclusive" |
| R9 | Something set in motion, such as a letter or a called court, may arrive later in the same season | bookings, letters and sittings can land in a later turn; `04`'s once-a-season limit on the calendar (`loop/driver.py:293`) is owed an amendment |
| R10 | The opening slate is a plan, not a commitment | |
| R11 | Five is the cap on meetings and fights you start | those that come to you do not count |
| R12 | An order may be given after the season opens (asked with: at a rider's pace) | |
| R13 | An order is something that goes to someone under you | |
| R14 | An architecture rule may be rewritten so the game counts in days | an approval to amend, not to build |
| R15 | Changing a standing rule of a place or office you run, such as setting a toll or making a law, takes none of your days and does not count against the five | no action in the game does this yet |
| R16 | Regimes turn over more often than eras | |
| R17 | In the order era, regime, strife, arc, story, each is subsumed by the one above "in terms of temporal and population scales" | each is smaller in how long it lasts and how many people it takes in; it says nothing about which causes which |
| R18 | A change of ruler does not by itself start a new era; many rulers in a short span make a turbulent era | an era takes its character from what happens in it |
| R19 | An era is demarcated by major strife being resolved and a period of stability: both | an era's end is known only after the stability has held |
| R20 | An era is known by its character: "an era of peace, an era of war, an era of change" | named for what happened in it, not for who ruled |
| R21 | The game is about gaining control of the peninsula by military domination, treaties or both, and ends by ushering in an era of peace and stability, with caste politics, religious conflicts and the rest resolved enough | agrees with canon `GD-1`; the code's ending counts only the territory half (`engine/season/rosters.yaml: endings`) |
| R22 | States at every scale (characters, settlements and the rest) are understood in terms of that trajectory, and that is how strife functions | each is read by how it bears on control and on what still stands between the realm and peace; the two can pull against each other, and that tension is where choices lie (confirmed, §8, 43) |
| R23 | The season of `..._part9.md` §2 (ninety days, travel and long jobs using days, five and five, free orders to people under you) is the one to design around | its lengths in days stay adjustable; building waits on an adopted plan |
| R24 | The part that reads era, regime, strife, arc and story is built in the plan's first stage, once its short design is done | computed after a run, never stored, changes nothing in play; the design follows Jordan's sight of the Fable review |
| R25 | Of the five, the smaller the span, the harder it holds the people in it; an era holds most gently | replaces part 10's view that arcs and stories hold nobody |
| R26 | A regime is the government (R5) | the like-minded group of A-82, A-83, A-94 is no longer called a regime; [ASSUMPTION] it is called a camp, the plain word A-94's own row uses |
| R27 | A trouble is resolved when an act ends it and nothing from it is still held; a law both sides keep counts; going quiet does not count toward the ending | |
| R28 | Once peace has held the needed time, the game ends for certain | replaces the roll at the ending; [ASSUMPTION] the needed time is two seasons (`GD-1`), shown to Jordan and not objected to |
| R29 | A war that lasts two seasons ends an era of peace, "because a war broke out" | [ASSUMPTION] dated to the outbreak, as the question put it; a shorter war does not end it |
| R30 | If someone else brings the peace, or you hold no office when it comes, the game ends for everyone and your ending is told from where you stand | your office or none, your side, what became of your aims; no verdict of won or lost |
| R31 | A settled war whose prisoners a court sentenced is over only if both sides accepted the sentences in the terms; otherwise they must first be freed, exchanged or pardoned | nearest to "nobody is still held over it" (R27) |
| R32 | A treaty counts as control only if the other side accepts your faction as holder of the realm's highest office and keeps its own lands | nobody wins by friendship alone |
| R33 | Canon GD-1's ending rule says no major trouble stands, in place of the Accord and Political Stability measures | canon amended 2026-12-26 |

All five spans are temporal: "the legibility of aggregates of character(s) and events within contexts". The span
form: context; characters and their parts; events; what opened it; its turns; what closed it, or still open; its
name as a given person would tell it. A later event may pull an earlier act into one.

**Jordan's order of the five, tentative ("something like that"; §8, 28):** each is subsumed by the one above,
from the biggest scale and gentlest harness down: era (realm), regime, strife, arc, story. It replaces Claude's
earlier line that no span sits inside another. "Subsumed" is by time and by number of people (R17).
[ASSUMPTION] A smaller span need not end when a larger one does: an arc may run across a change of regime.

**Jordan, later the same day, tentative:** "or perhaps it is a diamond where strife causes the biggest changes".
[ASSUMPTION] Read as: the order of scale stands, and strife, in the middle, is the widest point, where change
starts and travels both up (regimes, eras) and down (arcs, stories). Today strife covers little of what happens
(§7).

**Earlier rulings that bear** (`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`, not
consulted when R5 was proposed):
- A-82, A-83, A-94: a regime is a camp of persons and bodies who share opinions to some extent and press each other
  to conform. R5 treats a regime as who rules the realm and how. Settled by R26: the government keeps the word.
- A-84: an era ends on a death, a change of rule, a war or a peace; A-86 adds a ruler's conversion. R18 and R19
  replace these. [ASSUMPTION] A-86 falls with A-84.
- A-85 with `ED-IN-0352`: flows may weigh decisions; dice and draws are touched only where Jordan names one, and
  A-85 names one (the strife level on an unopposed entry onto held land).

**Settled (R16, R18):** a change of ruler does not start a new era. An era can hold many rulers, and many in a short
span make it a turbulent one. Owed when built: the game names a reign as an era (`engine/season/telling.yaml:
era_names`). What ends an era is R19.

**Jordan's position, taken as standing:** proposing a refused scene costs no slot ("I think"). It overturns their
earlier ruling A-62 (a refused Scene counts, `04_CODE_ARCHITECTURE.md` Part D row 51).

**Jordan's position, 2026-12-24 ("I think"):** time is days-based, with travel accounted for; the count-based cap
is for administrative verbs that are not orders, petitioning and the like. It replaces the assumption that time
is counted in turns. R11 has since put a cap on meetings and fights as well, and R13 says what an order is.
`rosters.yaml: management_orders`, the list of free orders, is empty because Jordan holds it (A-104).

## 3. Stated direction, not settled

- Slots and days "seem to be mutually exclusive to me" (replaced by R8).
- A slot is not owed for everything done in person ("no"). [ASSUMPTION: minor things are free.]
- Faction rules may be a set that changes: acting against one meets resistance and makes precedent; enough acts
  may change it ("maybe"). Tentative, and not this session's concern.
- Scene budgets might rise with rank (now answered in part by R3).

## 4. Open

Kept in `..._part9.md` §4. From before: whether era, regime, strife, arc and story rules for factions are settled
(tentative); whether a letter that asks for something waits for an answer (assumed yes). Peace may be offered by
letter or by envoy (ruled; `ED-FA-0058`), so a letter needs a route and a time, to be interceptable, and an envoy a
journey. Covenants and challenges stay in person (A-21).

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
| covenant | in person (A-21) |  |  | no presence | spends |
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
| challenge | in person (A-21) |  |  | the other person there | no |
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
23. "1 Yes" (2026-12-24, typed in the session coordinating the others, `session_01Ub36iMiRHh31q6qUtCZnwa`, and
    read in its transcript; to: "May something you set in motion, such as a letter or a called court, arrive
    later in the same season? If not, it waits until next season and much of the new time model falls away. I
    recommend yes.")
24. "2 I think it should be days-based with travel accounted for. I think the count-based cap should be for
    administrative verbs that are not orders like petitioning, etc" (2026-12-24, typed in the coordinating
    session and read there; to: "Does answering an event that arrives mid-season use up an encounter?")
25. (2026-12-24, typed in the coordinating session and read there; an idea, not a ruling: "hm. this is hard.")

    > I think the idea is thus:
    > (1) there is a cap on the amount of paperwork that can be produced to prevent spamming
    > (2) verbs that call forward interactions/events that are processed by subsystems cost days of time
    > (3) verbs that are administration or orders are queued for processing at season start
    >
    > each season you have a starting slate of actions/orders/verbs that you plan to perform that occur along a
    > calendar based schedule. the starting slate is preliminary, you submit alongside all other characters, then
    > there's a reconciliation phase to make the calendar work for everyone where the player gets to
    > confirm/deny/change their schedule as required in order for the game to process correctly while allowing
    > player agency?
    >
    > so you can do all of your faction and settlement management without eating up any time/slots, but it gets
    > executed/performed throughout the season in probabilistic propagation if fiat isn't reasonable
    >
    > and then you have your actions/events you queue where you interact directly with other characters through
    > fieldwork or duration based verbs and subsystems and stuff?
    >
    > hm. this is hard. pass this idea to fable to adjudicate by logic stress testing and extrapolating and
    > precedent comparison without pattern matching. it needs to be a blend of crusader kings and romance of the
    > three kingdoms? or the game is just continuous running but gets broken into season chunks for accounting?
26. "Plan, yes, yes, it goes to someone under you, yes" (2026-12-24, typed in the coordinating session and read
    there; to, in order: is the opening slate a plan or a commitment; keep a cap of five on meetings and fights
    you start; can an order be given after the season opens; what makes something an order rather than paperwork;
    counting in days needs an architecture rule rewritten, approve)
27. "yes, that's what I meant by free" (2026-12-24, typed in the coordinating session and read there; to:
    "Changing a standing rule of a place or office you run, such as setting a toll or making a law, takes none of
    your days and doesn't count against your five.") Said of the earlier wording, "changing your own seat":
    "confusing and not intuitive and therefore a premise issue". That wording is not to be used.
28. (2026-12-24, typed in this session; tentative.)

    > each word in the following list is subsumed by what is above it, ie in hierarchical order of biggest scale
    > but gentlest harness:
    > era (realm)
    > regime (factions, politics between factions)
    > strife (stressors that are demands/issues for factions, stressors that impact settlements and characters)
    > arc (medium to long-term character or settlement narrative trajectory)
    > story (narrative sequencing of events)
    >
    > something like that
29. "or perhaps it is a diamond where strife causes the biggest changes" (2026-12-24, typed in this session)
30. "yes, regimes turn over more frequently than eras. that is obvious" (2026-12-24, typed in this session)
31. "subsumed in terms of temporal and population scales" (2026-12-24, typed in this session)
32. "yes, change of ruler is a new era" (2026-12-24, typed in this session)
33. "actually, no" and "there could be many different rulers in a shorter span of time which would mean it is a
    turbulent era" (2026-12-24, typed in this session, withdrawing 32)
34. "so an era requires major strife resolutions as well as a period of stability to demarcate" (2026-12-24,
    typed in this session)
35. "eg an era of peace, an era of war, an era of change" (2026-12-24, typed in this session)
36. "ensure fable considers all five spans/types" and "ensure we consider how this would propagate throughout the
    entire season loop complete with subsystems as relevant in terms of how to corral probabilistic events into
    something cohesive and legible" (2026-12-24, typed in this session)
37. "remember that we can use thresholds and densities and saturations to trigger
    events/cards/occurrences/conditions" (2026-12-24, typed in this session)
38. "it doesn't all have to be 100% granular bottom up--we can still have set pieces that are probabilistic
    gatherings as per strife cards" (2026-12-24, typed in this session)
39. "it's not chance so much as what are the saturations/aggregates of character/settlement/territory/faction
    states/matrices and consequently what kind of strife card is called upon to coalesce and orchestrate activity"
    (2026-12-24, typed in this session; corrects Claude's reading of 38 as a draw by chance)
40. (2026-12-24, typed in this session)

    > it's this idea of recording states and generating matrices from primitives which is the most difficult thing to
    > code and harness: how do we gather settlement cohort demands/obligations/needs over a period of time, the
    > influence of characters individually and consequently the weighting of their desires/ambitions/stressors, the
    > influence of factions and consequently the weighting of their desires/ambitions/stressors and understanding the
    > state of the world in terms of territorial control, political legitimacy, governmental success, stressors, etc
    >
    > it's like it needs to be a crazy vectorized system
41. (2026-12-24, typed in this session)

    > the game is, overall, about trying someone trying to gain control over the peninsula be it through some
    > combination of direct military domination and diplomatic machinations with treaties, both soft power and hard
    > power, and it needs to end by ushering in an era of peace and stability which means that all of the caste
    > politics and religious conflicts and so on are all resolved enough
42. "so that overall trajectory is what the states from all these different scales of play and rings and characters
    and settlements and so on need to be understood in those terms in order for strife to function" (2026-12-24,
    typed in this session)
43. "yes, correct" (2026-12-24; to: that village hunger, a duke's ambition and a church quarrel compare by what each
    does to the road toward control and peace; that strife is what still stands in the way; and that control and
    peace can pull against each other, which is where the interesting choices should come from)
44. "be very careful and thorough with this fable pass which will include a lot of logical extrapolation and
    reasoning as well as being audited throughouy the process for quality I guess" (2026-12-24, typed in this
    session)
45. "4 Yes", to: "Is the time session's season the one you want to design around? It has ninety days, your five-and-five
    limits, travel and long jobs using up days, and free orders to people under you. I recommend yes, keeping the day
    lengths adjustable, since nobody has tested whether players run short." (2026-12-24, typed in the coordinating session)
46. "yes, and they move only when hungry, homeless or in danger" (2026-12-24, typed in the coordinating session; the
    "yes" answers: "Should the part that reads era, regime, strife, arc and story be built in the first stage instead
    of near the end? I recommend yes, once its design is done."; the rest answers a question on townspeople moving)
47. "yes, smaller spans hold harder; regime is the government; rest as recommended" (2026-12-24, typed in this
    session, to four questions: whether "gentlest harness" means smaller spans hold their people harder; whether
    "regime" means the government or the like-minded; when a trouble is resolved, recommended: when an act ends it
    and nobody is still held over it, a kept law counting and going quiet not; whether the game ends for certain once
    peace has held, recommended: yes)
48. "yes, a war lasting two seasons ends an era of peace because a war broke out" (2026-12-24, typed in this session, to:
    "should a war that takes hold end an era of peace?", recommended: yes, once it has lasted two seasons, dated to when
    it broke out, a short flare not counting)
49. "also from your collation and current proposal state, have Fable perform an intensive steelman adversarial critique
    to improve upon everything and correct all issues encountered by viewing it against premises and logic and
    playability and emergence and quality and coherence or whatever" (2026-12-24, typed in this session)
50. "Accept all recommendations" (2026-12-26, typed in this session, to the three questions of part 12 page one; recorded as R30 to R32.
    The seven choices marked "say if wrong" on the same page were not rulings. The plan had already decided some of them
    otherwise, and the built game follows the plan: only a declared war ends a peace, and an army holding ground does not.
    Slower winter roads and the naming of a turbulent era were left out)
51. "yes, amend GD-1 to say no major trouble stands" (2026-12-26, typed in this session)
