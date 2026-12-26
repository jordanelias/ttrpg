# Premise check of the season loop's verbs

## Status: COMPLETE. Reference only; it changes no game behaviour and creates no queue.

Measured at `806545a9` (`main`), 2026-12-23, with the `premise-check` skill. The subject is the 75
rows of `engine/season/verb_table.yaml`. For each verb: what an ordinary player would expect from the
word, what the act reads and writes, who reads the result, and what running it showed.

**Verdict:** most verbs can be made to do something, but in play much of the list does not happen:
over three seeds 26% of acts succeeded and 27 of the 75 verbs were never chosen. Judged verb by verb,
22 do what the word says, 47 do so partly and 6 do not.

**How to read a finding.** "Executes" means an act built by hand produced the effect. "Forms" means
the decision layer offered it to someone. Neither says how often it happens in a played season; parts 8
and 11 do.

## What this did not check

- Whether a whole chain happens on its own in a played season was not tested verb by verb.
- The parts give a short form for each verb, not the skill's link-by-link table, and mostly no
  plain-English play-back.
- `knot` cannot run. `surrender` succeeded only with its siege set by hand. Not every result band of
  `fight`, `accept`, `capture` and `march` could be forced.
- The logs record the events, state changes and claims of each act, not every value the code read.
- The run counts are three seeds of four seasons. They are not a balance measurement.
- Two refusal rules that emit one event kind are not told apart.
- The planner, the two judges and the critic are the same family of model as the author, so their
  agreement is weaker evidence than a second person's would be.
- The logs and probe scripts are not in this repository, so the probe names in the parts are not files
  here.
- Nothing was fixed, and no hole-register or ledger row was added. Where a part says "known: H-nnn" the
  gap was already recorded; the register was not searched exhaustively for the others.

## How the verbs perform in play

Over three seeds of four seasons on the built realm (part 8):

- Of 4246 acts chosen, **1121 succeeded (26%)**, 1643 lost the draw (39%) and 1482 were refused (35%).
- **27 of 75 verbs were never chosen:** arrest, convene, destroy_record, determine, capture, marshal,
  pardon, construe, restore, craft, retain, revoke, sabotage, raze, seize, speak, succeed, interrogate,
  thread_read, reconstruct, knot, recruit, form_unit, assign_troops, disband_unit, discharge_troops,
  order_unit.
- **Why (part 11):** 10 are never offered to anyone, 14 are offered and always outscored, and 3 are
  queued but never acted on.
- **5 more were chosen and never succeeded:** carry, exchange, forgive, fight, surrender.
- The heaviest refusals: `requisition` 167 of 186, `interview` 169 of 237, `migrate` 627 of 1102
  (and `migrate` is a quarter of all acts).
- **Tried directly (part 10):** 73 of the 75 verbs succeeded at least once.

[CORRECTION: the first version of this report said 4492 acts, 27% went through and 24 verbs were never
tried. It counted acts carried out while the world is built as choices, and some failed draws as
successes.]

## Worst findings

Ordered by how far the behaviour is from what the word says. All fifteen were run again by a second
reader after they were first written: nine held and six were corrected.

1. **Revoking an appointed office misinforms everyone who hears of it**, the revoker included: they
   come to believe the revoker's own seat is empty. This happens on a full success, not a partial one
   (part 7, revoke).
2. **An army can make a march weaker.** Only men assigned to a unit fight, and they replace the
   headcount: on `set_alt_1` one levy unit of 5,000 fights in place of 8 people. Over eight world seeds
   an arm, opposed marches won 33 of 72 with the army and 62 of 72 without. A march also needs no
   troops at all (part 9, march).
3. **A sitting's own bench mostly does not hear it.** `date.fired` reaches those standing directly at
   the venue and the holder of the venue's territory. With a sitting placed at every benched rung, no
   bench heard it at realm, duchy, settlement or community level; 15 of 77 territory venues did, and
   there the King is offered `determine` (part 2, convene).
4. **No computed court sentence restrains anyone.** Every one is an oath of service or a council
   count, which `pardon` cannot lift (part 2, determine).
5. **A covenant can be in force against someone who never saw its terms**, whenever both parties happen
   to hold a `commit` to them (part 3, covenant).
6. **A person holding nothing can move a settlement's grain** (`transfer`, `exchange`), and `retain`
   swears a man in another province into service without telling him, unless he holds a seat (part 3).
7. **Every written account also reports an army roll taken up**, and the writer comes to believe it
   (part 4, create_record).
8. **`work` can be done from anywhere.** A man elsewhere raised a settlement's harbour from 300 to
   1000. This needs an arranged world: as built, play cannot show it (part 4, work).
9. **A partial `succeed` destroys the claim.** From the second season the throne is empty, the heir
   holds nothing and is refused a second claim (part 7, succeed).
10. **A watch misses most of what it watches.** At its best it saw 17 of 99 gifts in a test world and 4
    of 66 in the realm (part 5, surveil).
11. **A reconstruction does not become an accusation.** The statement the game forms afterwards with
    `utter` never says who did it. A computed `tell` did offer the conclusion where there were two
    suspects (part 5, reconstruct).
12. **A unit over 10,000 men cannot march on a defended town**, the order that fills units has no
    ceiling, and two of ten seeds ship such a unit (part 9, assign_troops).
13. **`marshal`'s order is dropped whenever a side fields an army**, and where it was carried it changed
    no outcome (part 9, marshal).
14. **`surrender` cannot succeed**: no computed march presses the siege it answers, and a hand-built
    one raises an error (part 6, surrender).
15. **A warrant never tells its officer whom to arrest**; an ordinary order naming the same man does
    (part 7, warrant).

[CORRECTION: the first version said the march flip was at seed 0 on the town it named, that
`determine` is never offered to the judges, that a watch saw 17 of 200 gifts, that the statement after
a reconstruction asserts that a conclusion was reached, that one shipped seed has an oversized unit,
and that `marshal`'s order is never applied where shipped worlds have armies. Items 2, 3 and 10 to 13
above give what the re-run showed.]

## Verdicts

The first column is from the parts that read the code (2 to 7 and 9). The second is part 12's, made
from the logs without seeing the first. Where they differ, both stand.

| verb | verdict | second judgment |
|---|---|---|
| argue | moves the hearer, but what is argued has no effect on what moves | holds |
| petition | holds | partly |
| carry | the room is chosen from where the carrier stands, not from whom the paper names | partly |
| open_case | holds | partly |
| convene | a date is set; when it comes, the bench mostly does not learn of it | partly |
| determine | a ruling closes the matter; the sentence restricts nothing | holds |
| construe | the construer gets a reading that applies to nothing | partly |
| pardon | the pardoner's own grace is a die roll against the prisoner | partly |
| commit | holds | partly |
| covenant | can be in force against someone who never saw it | partly |
| conspire | a successful first approach makes a plot of one | partly |
| oblige | binds only the person doing it (known: H-298) | does not hold |
| retain | the man can be sworn while elsewhere and never learn of it | partly |
| forgive | holds | partly |
| tie | holds, one-sided | holds |
| knot | does nothing; a hand-built act raises an error (known: H-182) | does not hold |
| give | holds for a paper or land, not for goods | partly |
| transfer | the amount is conserved; no authority over the store is asked | partly |
| exchange | the other side is never asked, and no authority over either store | partly |
| work | raises only a building a works paper names, and can be done from anywhere | partly |
| craft | offered to nobody as shipped; turned on, it would ask to make grain, which has no recipe | holds |
| tend | holds; in one realm season it was offered only to a person tending themselves | holds |
| restore | repairs, at no cost in materials | holds |
| build | builds, with no right to the site and no need to be there | partly |
| found | a place is founded, with no right to the site asked and nobody living in it | partly |
| create_record | writes, and also wrongly reports an army roll taken up | partly |
| destroy_record | holds | holds |
| move | holds, though a walk from one's own hearth to one's settlement often fails | holds |
| migrate | moves; in play, mostly whole cohorts moving again and again with no stated need | holds |
| tell | most honest tellings deliver none of the words | partly |
| lie | the false value arrives as ordinary news and nothing can expose it | partly |
| speak | only a speech on a docketed matter; an uncited one moves nothing | partly |
| utter | a claim is made every time; the room learns it only on a success | partly |
| interview | works when the two are together; mostly asked of people who are elsewhere | does not hold |
| interrogate | yields only a grade of "confessed" | partly |
| examine | a site only; a partial look can report an impossible condition figure | holds |
| research | holds | holds |
| surveil | a successful watch then misses most later deeds | partly |
| survey | draws up a faction sheet; says nothing about the land | does not hold |
| reconstruct | names a doer, but the computed statement afterwards does not say who | partly |
| thread_read | offered to nobody as shipped; by hand it finds what `examine` would | partly |
| conceal | hides only the actor's own name on later deeds | partly |
| forge | holds for papers | partly |
| fight | behaves as a fight; most people in the same room do not learn a man was killed | holds |
| challenge | heard, but never reads as declined unless the paper is also handed over | partly |
| accept | answers a duel only; a declined challenge can still be accepted | partly |
| capture | holds nobody if the officer's seat cannot close a custody | partly |
| arrest | the man need not be there; an order licenses it, and a warrant does not unless handed over | partly |
| surrender | can never succeed in play | does not hold |
| seize | papers only; the holder is no party and mostly never learns | partly |
| seize_place | a head count decides; one unarmed person takes an undefended town | partly |
| raze | the town goes; its people are left in no place, and almost nobody learns | partly |
| riot | damage or a beating; no crowd, and nobody else is hurt | partly |
| sabotage | damages a site; being caught names nobody | holds |
| confer | the office moves; the one appointed has no say | holds |
| revoke | removes the holder, but witnesses then believe the revoker's own seat is empty | partly |
| succeed | a partial success loses the claim for good | holds |
| establish | holds; duplicates are refused by id only | holds |
| declare | holds for war only | holds |
| issue | the roll changes nothing for the person ordered | holds |
| warrant | never tells the officer whom to arrest | partly |
| comply | obeying a decree performs none of what it orders | partly |
| evade / defy | refusing is worse than ignoring; there is no evasion | partly |
| release | gives up what is one's own; cannot set another free | partly |
| recruit | holds; a shipped army starts far above its own peacetime target | partly |
| form_unit | holds; opens an empty unit | holds |
| assign_troops | can build a unit too large to march on a defended town | holds |
| disband_unit | holds | holds |
| discharge_troops | holds; a partial success still sends home the full number | holds |
| order_unit | holds | partly |
| march | needs no troops; an army can make the march weaker | partly |
| marshal | gathers nobody; its order is dropped when a side fields an army | does not hold |
| requisition | holds by hand; at the amount play asks for, a partial success takes nothing | partly |
| train | holds; the teacher need not have the skill | partly |
| dispatch | a computed order names no destination, so nobody moves | partly |

## Parts

| part | family |
|---|---|
| `verb_premise_check_part2.md` | court and hearing: argue, carry, petition, open_case, convene, determine, construe, pardon |
| `verb_premise_check_part3.md` | bonds and handovers: commit, covenant, conspire, oblige, retain, forgive, tie, knot, give, transfer, exchange |
| `verb_premise_check_part4.md` | material and movement: work, craft, tend, restore, build, found, create_record, destroy_record, move, migrate |
| `verb_premise_check_part5.md` | speech and inquiry: tell, lie, speak, utter, interview, interrogate, examine, research, surveil, survey, reconstruct, thread_read, conceal, forge |
| `verb_premise_check_part6.md` | violence and coercion: fight, challenge, accept, capture, arrest, surrender, seize, seize_place, raze, riot, sabotage |
| `verb_premise_check_part7.md` | office and authority: confer, revoke, succeed, establish, declare, issue, warrant, comply, evade / defy, release |
| `verb_premise_check_part8.md` | run counts for all 75 verbs |
| `verb_premise_check_part9.md` | armies: recruit, form_unit, assign_troops, disband_unit, discharge_troops, order_unit, march, marshal, requisition, train, dispatch |
| `verb_premise_check_part10.md` | every verb tried: in play, on operands the game formed, in arranged worlds |
| `verb_premise_check_part11.md` | why 27 verbs are never chosen |
| `verb_premise_check_part12.md` | a second judgment of every verb, from the logs alone |
