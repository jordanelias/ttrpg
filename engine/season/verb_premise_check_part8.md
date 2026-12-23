# Verb premise check, part 8: how often each verb happens in a seeded run

Part of `engine/season/verb_premise_check.md`; read that first.

The built realm (100 persons), four seasons, seeds 0, 1 and 2, on the game code of `806545a9`
(Python 3.11, `PYTHONHASHSEED=0`). Counted with `harness.corpus_run.attempts` over `populated`'s
loop. **Check:** at seed 0 the raw attempted, executed and refused counts of all 75 verbs equal those of
`harness.aperture`, the repository's own instrument; the three-way split below is derived from them
and from the degree on each event. Its seeds 1 and 2 were not finished and are not
used. This is three seeds: it says how the verbs behave here, not how balanced they are.

- **offered**: persons who were offered the verb at least once, seed 0 only (from `aperture`).
- **tried**: acts attempted over the three seeds, with the per-seed figures in brackets.
- **went through**: the act took effect, a partial success included.
- **lost the draw**: the act was admitted and the dice went against it. Some still leave something
  behind (a claim uttered that nobody takes in, a riot put down).
- **refused**: the act was not admitted; the column beside it gives the commonest refusal events.

**Totals:** 4492 acts tried: 1220 went through, 1736 lost the draw, 1536 were refused.

**Never tried in any seed (24):** arrest, convene, destroy_record, determine, capture, marshal, pardon, construe, restore, craft, retain, revoke, sabotage, raze, seize, speak, succeed, interrogate, thread_read, reconstruct, knot, disband_unit, discharge_troops, order_unit.

**Tried and never went through (5):** carry, exchange, forgive, fight, surrender.

| verb | offered | tried (seeds 0/1/2) | went through | lost the draw | refused | commonest refusals |
|---|---|---|---|---|---|---|
| carry | 5 | 1 (0/0/1) | 0 | 0 | 1 | `carry.refused` 1 |
| argue | 36 | 265 (101/70/94) | 71 | 149 | 45 | `argument.refused` 45 |
| arrest | 2 | 0 (0/0/0) | 0 | 0 | 0 |  |
| commit | 44 | 50 (16/19/15) | 4 | 1 | 45 | `commitment.refused` 45 |
| comply | 3 | 11 (1/6/4) | 6 | 5 | 0 |  |
| conceal | 46 | 90 (24/37/29) | 36 | 50 | 4 | `conceal.refused` 4 |
| confer | 2 | 16 (4/7/5) | 4 | 1 | 11 | `confer.bad_conferee` 6, `confer.across_chains` 2 |
| convene | 11 | 0 (0/0/0) | 0 | 0 | 0 |  |
| covenant | 17 | 141 (39/54/48) | 64 | 77 | 0 |  |
| create_record | 46 | 226 (60/90/76) | 114 | 104 | 8 | `create_record.refused` 8 |
| destroy_record | 5 | 0 (0/0/0) | 0 | 0 | 0 |  |
| determine | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| dispatch | 3 | 34 (13/10/11) | 33 | 0 | 1 | `dispatch.refused` 1 |
| establish | 3 | 28 (9/8/11) | 14 | 14 | 0 |  |
| declare | 13 | 5 (3/1/1) | 5 | 0 | 0 |  |
| evade / defy | 3 | 11 (8/2/1) | 6 | 5 | 0 |  |
| exchange | 27 | 2 (0/0/2) | 0 | 0 | 2 | `exchange.refused` 2 |
| forge | 30 | 213 (47/75/91) | 127 | 70 | 16 | `forge.refused` 16 |
| lie | 33 | 48 (18/18/12) | 15 | 30 | 3 | `tell.refused` 3 |
| forgive | 27 | 3 (0/1/2) | 0 | 3 | 0 |  |
| found | 2 | 13 (8/2/3) | 4 | 9 | 0 |  |
| build | 3 | 25 (10/7/8) | 6 | 7 | 12 | `build.refused` 12 |
| give | 14 | 3 (3/0/0) | 1 | 2 | 0 |  |
| issue | 4 | 7 (3/3/1) | 2 | 5 | 0 |  |
| warrant | 0 | 1 (0/0/1) | 1 | 0 | 0 |  |
| fight | 3 | 1 (1/0/0) | 0 | 0 | 1 | `fight.refused` 1 |
| capture | 3 | 0 (0/0/0) | 0 | 0 | 0 |  |
| challenge | 21 | 24 (6/16/2) | 4 | 8 | 12 | `challenge.refused` 12 |
| accept | 1 | 2 (1/1/0) | 2 | 0 | 0 |  |
| requisition | 9 | 186 (50/72/64) | 5 | 14 | 167 | `requisition.unlicensed` 160, `requisition.refused` 4 |
| march | 4 | 78 (19/14/45) | 51 | 0 | 27 | `march.refused` 27 |
| marshal | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| surrender | 12 | 1 (1/0/0) | 0 | 0 | 1 | `surrender.unauthorized` 1 |
| migrate | 89 | 1102 (388/339/375) | 165 | 310 | 627 | `migrate.refused` 361, `travel.blocked` 266 |
| move | 43 | 16 (5/3/8) | 3 | 10 | 3 | `travel.blocked` 3 |
| oblige | 42 | 165 (74/47/44) | 14 | 132 | 19 | `duty.already` 14, `duty.own_seat` 5 |
| open_case | 8 | 10 (8/0/2) | 3 | 0 | 7 | `case.refused` 5, `case.unauthorized` 2 |
| pardon | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| petition | 37 | 57 (30/17/10) | 57 | 0 | 0 |  |
| construe | 2 | 0 (0/0/0) | 0 | 0 | 0 |  |
| release | 46 | 20 (7/5/8) | 20 | 0 | 0 |  |
| restore | 11 | 0 (0/0/0) | 0 | 0 | 0 |  |
| craft | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| retain | 4 | 0 (0/0/0) | 0 | 0 | 0 |  |
| conspire | 31 | 268 (96/68/104) | 60 | 196 | 12 | `plot.refused` 12 |
| revoke | 4 | 0 (0/0/0) | 0 | 0 | 0 |  |
| sabotage | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| raze | 10 | 0 (0/0/0) | 0 | 0 | 0 |  |
| riot | 23 | 50 (33/10/7) | 2 | 46 | 2 | `riot.refused` 2 |
| seize | 1 | 0 (0/0/0) | 0 | 0 | 0 |  |
| seize_place | 14 | 13 (4/4/5) | 9 | 4 | 0 |  |
| speak | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| succeed | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| survey | 43 | 42 (9/13/20) | 14 | 20 | 8 | `survey.refused` 8 |
| tend | 59 | 126 (75/20/31) | 11 | 29 | 86 | `tend.refused` 86 |
| tell | 34 | 139 (27/70/42) | 37 | 86 | 16 | `tell.refused` 16 |
| examine | 46 | 35 (9/10/16) | 8 | 4 | 23 | `inquiry.refused` 23 |
| interview | 45 | 237 (141/62/34) | 18 | 50 | 169 | `interview.refused` 169 |
| interrogate | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| research | 38 | 68 (21/21/26) | 32 | 31 | 5 | `inquiry.refused` 5 |
| surveil | 46 | 31 (16/14/1) | 14 | 17 | 0 |  |
| thread_read | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| reconstruct | 0 | 0 (0/0/0) | 0 | 0 | 0 |  |
| tie | 46 | 85 (29/35/21) | 5 | 16 | 64 | `tie.refused` 64 |
| knot | 46 | 0 (0/0/0) | 0 | 0 | 0 |  |
| train | 46 | 126 (26/57/43) | 17 | 27 | 82 | `train.refused` 82 |
| recruit | 2 | 112 (37/19/56) | 63 | 49 | 0 |  |
| form_unit | 2 | 10 (4/1/5) | 6 | 4 | 0 |  |
| assign_troops | 2 | 112 (37/19/56) | 11 | 56 | 45 | `assign_troops.refused` 45 |
| disband_unit | 2 | 0 (0/0/0) | 0 | 0 | 0 |  |
| discharge_troops | 2 | 0 (0/0/0) | 0 | 0 | 0 |  |
| order_unit | 2 | 0 (0/0/0) | 0 | 0 | 0 |  |
| transfer | 15 | 5 (0/0/5) | 2 | 2 | 1 | `transfer.refused` 1 |
| utter | 45 | 146 (48/40/58) | 67 | 75 | 4 | `utter.refused` 4 |
| work | 3 | 32 (9/13/10) | 7 | 18 | 7 | `work.unavailable` 7 |
