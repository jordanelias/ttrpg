# Part 11 — why 27 verbs are never chosen

## Status: COMPLETE. Reference only; it changes no game behaviour and creates no queue.

Measured at `806545a9`, 2026-12-23, on the built realm: seeds 0, 1 and 2, four seasons each, 4246
acts chosen in play. The instrumented runs ended each season with the same state hash as runs with
no instrumentation.

**Verdict:** 27 of the 75 verbs were chosen by nobody. Ten are never offered to anyone, fourteen
are offered and always outscored, and three reach a person's queue but are never acted on. One verb,
`knot`, cannot run at all.

## How a choice is made

A person is offered a set of acts about one question (the first of those they hold). Each act gets a
score, and the pick is random, weighted by `exp(score / 0.1)`. One scene, of up to three acts, is
carried out per lap and the rest of the queue is dropped. A score 8 points under the third-best is
80 steps of that temperature, so in practice it is never picked.

## Never offered (10)

"What made it appear" is a test in a saved or arranged world with that one thing added.

| verb | what is missing in play | what made it appear |
|---|---|---|
| determine | A sitting with a case before it, and a judge who hears it fire. No date was scheduled or fired in any seed. Judges do hold claims that matters were docketed. | Case opened, sitting convened and fired, and a claim that the judge heard it fire; not offered without the claim or the sitting. Forcing sittings alone (43 fired in a season, seed 1) did not make it appear; forcing sittings and cases together (seed 0) made it appear in 4 deliberations two seasons later, and it was not picked. |
| marshal | A march the officer's seat reaches. Officers hear of marches, but in seeds 0 and 1 none lies in their seat's purview. In seed 2, in season 4 only, one officer does hold such a claim about one place, and a later claim that names no doer replaces it (`queries/world_q.py`, `fronts_known`). With every claim read he is offered `marshal` once, 14.7 points under the best act, and does not pick it. | Claims of marches on held places. |
| succeed | An empty seat with a line of succession. The only seats that fall empty are Lord seats, which have none. | A claim that the throne is vacant. |
| sabotage | A grudge against whoever holds the place where one stands. 22 to 28 people hold a grudge or know an enemy. In one saved world two had heard of a holder, one of them being the holder, and neither was offered it; otherwise none has heard who holds any rung above them (a few stand where there is no site). | A grudge and a heard holder. |
| pardon | A prisoner. Nobody is in custody in any saved world. | An arranged world with a prisoner. |
| interrogate | A prisoner. | An arranged world with a prisoner. |
| reconstruct | Knowledge that names a doer, on the question being answered. People do hold such knowledge (who forged a paper, assumed a cover or wounded them), but never about the first question they answer, which is the only one that forms acts. With every question answered it is offered 3 and 4 times in a season (seeds 0 and 1) and still not picked. | Arranged worlds with two deaths and two suspects. |
| craft | Switched off (`withheld_verbs`; known: H-156). | Switching it on: offered, and every attempt is refused. |
| thread_read | Switched off (`withheld_verbs`). | Switching it on: offered, and it finds things. |
| knot | Nothing carries out what it writes, so it is removed from every offer (known: H-182). A hand-built act raises `Unspecified`. | Not tested: there is nothing to switch on. |

## Offered and always outscored (14)

"Offered" counts deliberations of named persons over all three seeds. "Gap" is the median distance
below the third-best score, because about three acts fit in the one scene a person carries out each
lap. The bonus replay re-ran the second season with 50 points added to that verb.

| verb | offered | gap | largest part of the gap | with a bonus it is chosen, and then |
|---|---|---|---|---|
| arrest | 2 | 50 | regard | not offered in any replay, so the bonus changed nothing |
| seize | 4 | 10.6 | regard | not offered in any replay, so the bonus changed nothing |
| construe | 23 | 8.1 | regard | a reading that applies to nothing is refused |
| capture | 29 | 10.4 | regard | refused |
| speak | 44 | 9.0 | regard and the occasion | tried 4 times, all lost the draw (seed 2) |
| recruit, form_unit, assign_troops, disband_unit, discharge_troops, order_unit | 105 each | 9.1 | the occasion (6.3), then regard (4.3) | each is tried; recruit, form, assign and discharge succeed at least once |
| revoke | 190 | 8.4 | regard and the occasion | tried 10 and 13 times; resisted, unauthorised, or a partial removal (known: H-1222) |
| retain | 192 | 8.6 | regard and the occasion | tried; sometimes accepted |
| restore | 416 | 8.0 | regard | tried; sometimes repairs |

`arrest` was offered twice, once on a man and once on the King's own faction, which cannot be
arrested; the gap is regard in both. It forms far more often on questions people hold but do not reach
(4 to 24 in each saved world after season 1). It needs a paper naming the target that the officer
holds, or an order (`issue`, `dispatch`) addressed to him whose content he has heard. A warrant is not
enough by itself: its content never reaches the officer, so it counts only if the paper is handed to
him. Play issued one warrant in one seed.

## Queued but never acted on (3)

| verb | offered | queued | gap | with a bonus |
|---|---|---|---|---|
| destroy_record | 191 | 2 | 1.3 | records are destroyed or the attempt is seen |
| raze | 426 | 2 | 8.2 | towns and sites are razed, often resisted |
| convene | 502 | 2 | 8.0 | 39 and 43 sittings scheduled, every attempt |

Each queued act stood fourth or lower in its queue, so it was dropped with the lap. These three missed
partly by chance: redrawing the second season of seed 1 with no setting changed had `convene` carried
out in two of three redraws and `raze` in one.

## Chosen but never succeeded in play (5)

`carry` (1 try), `exchange` (2), `forgive` (3), `fight` (1), `surrender` (1). The first four succeed
in arranged worlds or in trials on operands the game formed. `surrender` answers a siege, and no
march can lay one: `march_postures` lists only `storm`. It succeeded only with that result forced.

## What moves the set of chosen verbs

The second season of seeds 0 and 1, replayed with one setting changed. "New" and "gone" are against the
unchanged replay.

| setting | seed 0: new | seed 0: gone | seed 1: new | seed 1: gone |
|---|---|---|---|---|
| choice temperature 0.1 to 1.0 | convene, declare, exchange, issue | establish, forge, survey | destroy_record, evade / defy, examine, exchange, move | issue, seize_place |
| choice temperature 5.0 | convene, declare, exchange, petition, retain, surrender | comply, dispatch, establish, forge, found, requisition, seize_place, survey | assign_troops, carry, convene, destroy_record, evade / defy, examine, exchange, forgive, give, move, open_case, surrender | accept, comply, establish, issue, seize_place, tell, work |
| weight of regard set to 0 | challenge, convene, declare, exchange, forgive, open_case, retain, revoke, surrender | build, comply, dispatch, establish, examine, found, march, requisition, seize_place | assign_troops, confer, convene, examine, exchange, forgive, give, move, revoke, surrender, tend | accept, build, covenant, establish, issue, petition, seize_place, work |
| weight of the occasion set to 0 | challenge, fight, issue, open_case | build, comply, dispatch, establish, found, march, requisition, seize_place, surveil, work | open_case | build, dispatch, establish, issue, march, requisition, seize_place, surveil, work |
| answer every question, not the first (known: H-54) | challenge, fight, petition | give, move | none | establish, issue |
| three scenes a lap | challenge, declare, exchange | comply | confer, convene, examine, exchange, forgive, move | accept, issue, march, petition |

**Chance alone moves this much:** redrawing the same season with no setting changed brought in 3 to 5
verbs and dropped 0 to 4 (three redraws a seed). So only the regard, occasion and temperature-5.0 rows
show an effect. With the occasion weight at 0, `build`, `dispatch`, `establish`, `march`,
`requisition`, `seize_place`, `surveil` and `work` go in both seeds. With regard at 0, `convene`,
`exchange`, `forgive`, `revoke` and `surrender` arrive and `build`, `establish` and `seize_place` go in
both. A person's own aims (the pursuit term) differ by 0.3 points at most between the winning act and
the never-chosen one, on average.
