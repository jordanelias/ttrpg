# Premise check of the season loop's verbs

## Status: COMPLETE. Reference only; it changes no game behaviour and creates no queue.

Measured at `806545a9` (`main`), 2026-12-23, with the `premise-check` skill. The subject is the 75
rows of `engine/season/verb_table.yaml`. For each verb: what an ordinary player would expect from the
word, what the act reads and writes, who reads the result, and what running it showed.

**Verdict:** most verbs can be made to do something by hand, but in play much of the list does not
happen: over three seeds 27% of acts went through, 24 verbs were never tried, and several that do run
do something other than what the word says.

**How to read a finding.** "Executes" means an act built by hand produced the effect. "Forms" means
the decision layer offered it to someone. Neither says how often it happens in a played season; part 8
does.

## What this did not check

- Each verb was checked by hand-built acts and, where noted, by what is offered. Whether a whole chain
  happens on its own in a played season was not tested verb by verb.
- The parts give a short form for each verb, not the skill's link-by-link table, and mostly no
  plain-English play-back.
- The blind predictions and the probe scripts were run once and are not kept, so the probe names in
  the parts are not files in this repository.
- The run counts are three seeds of four seasons. They are not a balance measurement.
- Findings not marked "re-run" below, and most findings inside the parts, rest on one run by one agent.
- Nothing was fixed, and no hole-register or ledger row was added. Where a part says "known: H-nnn" the
  gap was already recorded; the register was not searched exhaustively for the others.

## How the verbs perform in play

Over three seeds of four seasons on the built realm (part 8):

- Of 4492 acts tried, **1220 went through (27%)**, 1736 lost the draw and 1536 were refused.
- **24 of 75 verbs were never tried:** arrest, convene, destroy_record, determine, capture, marshal,
  pardon, construe, restore, craft, retain, revoke, sabotage, raze, seize, speak, succeed,
  interrogate, thread_read, reconstruct, knot, disband_unit, discharge_troops, order_unit.
- **5 more were tried and never went through:** carry, exchange, forgive, fight, surrender.
- The heaviest refusals: `requisition` 167 of 186, `interview` 169 of 237, `migrate` 627 of 1102
  (and `migrate` is a quarter of all acts).

## Worst findings

Ordered by how far the behaviour is from what the word says. "Re-run" means the orchestrating session
ran it again and got the same result.

1. **Revoking an appointed office misinforms everyone who sees it**, the revoker included: they come
   to believe the revoker's own seat is empty (part 7, revoke; re-run).
2. **Having an army can make a march weaker.** Only men assigned to a unit fight, and they replace the
   headcount. At seed 0 the same march is lost with the army and won without it; 1 of 5 seeds flipped.
   A march also needs no troops at all (part 9, march; the flip re-run).
3. **A sitting's own bench does not hear it.** `date.fired` reaches only those standing directly at
   the venue, so `determine` is never offered to the judges (part 2, convene; re-run).
4. **No computed court sentence restrains anyone.** Every one is an oath of service or a council
   count, which `pardon` cannot lift (part 2, determine).
5. **A covenant can be in force against someone who never saw it**, whenever both parties happen to
   hold a `commit` to its terms (part 3, covenant; re-run).
6. **A person holding nothing can move a settlement's grain** (`transfer`, `exchange`), and `retain`
   swears a man in another province into service without telling him (part 3; re-run).
7. **Every written account also reports an army roll taken up**, and people come to believe it
   (part 4, create_record; re-run).
8. **`work` can be done from anywhere.** A king elsewhere raised a settlement's harbour from 300 to
   1000 (part 4, work; re-run).
9. **A partial `succeed` destroys the claim.** By the third season the throne is empty, the heir holds
   nothing and is refused a second claim (part 7, succeed; re-run).
10. **A watch misses most of what it watches**: a gift under the watched place reached the watcher 17
    times in 200 (part 5, surveil; re-run).
11. **A reconstruction does not become an accusation.** The statement afterwards asserts that a
    conclusion was reached, not who did it (part 5, reconstruct; re-run).
12. **A unit over 10,000 men cannot march**, the order that fills units has no ceiling, and one
    shipped seed already has such a unit (part 9, assign_troops; re-run).
13. **`marshal`'s order is never applied when either side has an army**, and shipped worlds do
    (part 9, marshal; re-run).
14. **`surrender` cannot succeed**: no computed march presses the siege it answers (part 6,
    surrender; the roster was re-read, not re-run).
15. **A warrant never tells its officer whom to arrest**; an ordinary order naming the same man does
    (part 7, warrant).

## Verdicts

| verb | verdict |
|---|---|
| argue | moves the hearer, but what is argued has no effect on what moves |
| petition | holds |
| carry | the room is chosen from where the carrier stands, not from whom the paper names |
| open_case | holds |
| convene | a date is set; when it comes, the bench usually does not learn of it |
| determine | a ruling closes the matter; the sentence restricts nothing |
| construe | the construer gets a reading that applies to nothing |
| pardon | the pardoner's own grace is a die roll against the prisoner |
| commit | holds |
| covenant | can be in force against someone who never saw it |
| conspire | a successful first approach makes a plot of one |
| oblige | binds only the person doing it (known: H-298) |
| retain | the man can be sworn while elsewhere and never learn of it |
| forgive | holds |
| tie | holds, one-sided |
| knot | does nothing; a hand-built act raises an error (known: H-182) |
| give | holds for a paper or land, not for goods |
| transfer | the amount is conserved; no authority over the store is asked |
| exchange | the other side is never asked, and no authority over either store |
| work | raises only a building a works paper names, and can be done from anywhere |
| craft | offered to nobody as shipped; turned on, it would ask to make grain, which has no recipe |
| tend | holds; in one realm season it was offered only to a person tending themselves |
| restore | repairs, at no cost in materials |
| build | builds, with no right to the site and no need to be there |
| found | a place is founded, with no right to the site asked and nobody living in it |
| create_record | writes, and also wrongly reports an army roll taken up |
| destroy_record | holds |
| move | holds, though a walk from one's own hearth to one's settlement often fails |
| migrate | moves; in play, mostly whole cohorts moving again and again with no stated need |
| tell | most honest tellings deliver none of the words |
| lie | the false value arrives as ordinary news and nothing can expose it |
| speak | only a speech on a docketed matter; an uncited one moves nothing |
| utter | a claim is made every time; the room learns it only on a success |
| interview | works when the two are together; mostly asked of people who are elsewhere |
| interrogate | yields only a grade of "confessed" |
| examine | a site only; a partial look can report an impossible condition figure |
| research | holds |
| surveil | a successful watch then misses most later deeds |
| survey | draws up a faction sheet; says nothing about the land |
| reconstruct | names a doer, but what gets said aloud afterwards is the wrong claim |
| thread_read | offered to nobody as shipped; by hand it finds what `examine` would |
| conceal | hides only the actor's own name on later deeds |
| forge | holds for papers |
| fight | behaves as a fight; most people in the same room do not learn a man was killed |
| challenge | heard, but never reads as declined unless the paper is also handed over |
| accept | answers a duel only; a declined challenge can still be accepted |
| capture | holds nobody if the officer's seat cannot close a custody |
| arrest | the man need not be there; with no warrant it often reports "resisted" |
| surrender | can never succeed in play |
| seize | papers only; the holder is no party and mostly never learns |
| seize_place | a head count decides; one unarmed person takes an undefended town |
| raze | the town goes; its people are left in no place, and almost nobody learns |
| riot | damage or a beating; no crowd, and nobody else is hurt |
| sabotage | damages a site; being caught names nobody |
| confer | the office moves; the one appointed has no say |
| revoke | removes the holder, but witnesses then believe the revoker's own seat is empty |
| succeed | a partial success loses the claim for good |
| establish | holds; duplicates are refused by id only |
| declare | holds for war only |
| issue | the roll changes nothing for the person ordered |
| warrant | never tells the officer whom to arrest |
| comply | obeying a decree performs none of what it orders |
| evade / defy | refusing is worse than ignoring; there is no evasion |
| release | gives up what is one's own; cannot set another free |
| recruit | holds; a shipped army starts far above its own peacetime target |
| form_unit | holds; opens an empty unit |
| assign_troops | can build a unit too large to take into battle |
| disband_unit | holds |
| discharge_troops | holds; a partial success still sends home the full number |
| order_unit | holds |
| march | needs no troops; having an army can make the march weaker |
| marshal | gathers nobody; its order is never applied when either side has an army |
| requisition | holds by hand; at the amount play asks for, a partial success takes nothing |
| train | holds; the teacher need not have the skill |
| dispatch | a computed order names no destination, so nobody moves |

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
