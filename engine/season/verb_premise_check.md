# Premise check of the season loop's verbs

## Status: IN PROGRESS. Reference only; it changes no game behaviour and creates no queue.

Measured at `806545a9` (`main`), 2026-12-23, with the `premise-check` skill. The subject is the 75
rows of `engine/season/verb_table.yaml`. For each verb: what an ordinary player would expect from the
word, what the act reads and writes, who reads the result, and what running it showed.

**Done:** 64 of 75 verbs, and the run counts for all 75 (part 8).
**Not in yet:** the premise check of the 11 army verbs.

**How to read a finding.** "Executes" means an act built by hand produced the effect. "Forms" means
the decision layer offered it to someone. Neither says how often it happens in a played season. The
probe scripts were run once and are not kept, so their names in the parts are not files in this
repository.

## How the verbs perform in play

Over three seeds of four seasons on the built realm (part 8):

- Of 4492 acts tried, **1220 went through (27%)**, 1736 lost the draw and 1536 were refused.
- **24 of 75 verbs were never tried:** arrest, convene, destroy_record, determine, capture, marshal,
  pardon, construe, restore, craft, retain, revoke, sabotage, raze, seize, speak, succeed,
  interrogate, thread_read, reconstruct, knot, disband_unit, discharge_troops, order_unit.
- **5 more were tried and never went through:** carry, exchange, forgive, fight, surrender.
- The heaviest single refusals: `requisition` is refused 167 times in 186, `interview` 169 in 237,
  `migrate` 627 in 1102 (and `migrate` is a quarter of all acts).

## Verdicts so far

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

## Worst findings so far

Items 1 to 3, 5 to 9 and 12 were re-run by the orchestrating session and reproduced.

1. **A sitting's own bench does not hear it.** `date.fired` reaches only those standing directly at
   the venue. A sitting at a seat's rung with four on the bench was heard by none of them, so
   `determine` is never offered to them (part 2, convene 1).
2. **A covenant can be in force against someone who never saw it**, whenever both parties happen
   to hold a `commit` to its terms. In a built realm after two seasons 4 of 7 covenants were in
   force and no counterparty held one; the 4-of-7 figure is the agent's, not re-run (part 3,
   covenant 1).
3. **A person holding nothing can move a settlement's grain** (`transfer`, `exchange`), and `retain`
   swears a man in another province into service without telling him (part 3).
4. **No computed court sentence restrains anyone.** Every one is an oath of service or a council
   count, which `pardon` cannot lift (part 2, determine 1).
5. **Every written account also emits `record.taken_up`**, the event for a leader taking up an army
   roll, and people come to believe it (part 4, create_record 1).
6. **`work` can be done from anywhere.** A king elsewhere raised a settlement's harbour from 300 to
   1000; `restore` refuses the same absent person (part 4, work 1).
7. **A watch misses most of what it watches.** At the best result a gift under the watched place
   reached the watcher 17 times in 200, and 200 in 200 with the passer-by's notice draw off (part 5,
   surveil 1).
8. **A reconstruction does not become an accusation.** After a success the computed statement about
   the victim asserts that a conclusion was reached, not who did it (part 5, reconstruct 1).
9. **Revoking an appointed office misinforms everyone who sees it**, the revoker included: they come
   to believe the revoker's own seat is empty (part 7, revoke 1).
10. **`surrender` cannot succeed.** `march_postures` is `[storm]`, so no computed march presses the
    siege that `surrender` answers (part 6, surrender 1; the roster was re-read, not re-run).
11. **A warrant never tells its officer whom to arrest**; an ordinary order naming the same man does
    (part 7; not re-run in full).
12. **A partial `succeed` destroys the claim.** By the third season the throne is empty, the heir
    holds nothing and is refused a second claim (part 7, succeed 1; re-run and reproduced).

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
