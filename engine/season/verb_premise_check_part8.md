# Verb premise check, part 8: how often each verb happens in a seeded run

Part of `engine/season/verb_premise_check.md`; read that first.

The built realm (100 persons), four seasons, seeds 0, 1 and 2, on the game code of `806545a9`. Counted from logs of
every act chosen and every event it caused. **Check:** each instrumented run ends every season with the same state
hash as a run with no instrumentation.

[CORRECTION: the first version of this table said 4492 acts, 24 verbs never tried, and 1220 went through, 1736 lost and
1536 refused. It counted 246 acts carried out while the world is built (`recruit`, `form_unit`, `assign_troops`,
`create_record`) as if a person had chosen them, and it counted some failed draws as successes, `riot` most of all.
A second version said 1458 refused and 24 both: 12 refused `conspire` and 12 refused `march` acts were counted as
both. The figures below replace them.]

- **offered**: persons who were offered the verb at least once, seed 0 only (from `harness.aperture`).
- **tried**: acts chosen over the three seeds, with the per-seed figures in brackets.
- **succeeded**: the act produced its own result, a partial success included.
- **lost the draw**: admitted, and the dice went against it. Some still leave something behind.
- **refused**: not admitted; the last column gives the commonest refusal events.
- **both**: one act that did some of what it was asked and was refused the rest (none did).
- A `march` or `fight` that is declared and then refused counts as refused.

**Totals:** 4246 acts chosen: 1121 succeeded, 1643 lost the draw, 1482 were refused, 0 both.

**Never chosen in any seed (27):** arrest, convene, destroy_record, determine, capture, marshal, pardon, construe, restore, craft, retain, revoke, sabotage, raze, seize, speak, succeed, interrogate, thread_read, reconstruct, knot, recruit, form_unit, assign_troops, disband_unit, discharge_troops, order_unit. Why: part 11.

**Chosen and never succeeded (5):** carry, exchange, forgive, fight, surrender.

| verb | offered | tried (seeds 0/1/2) | succeeded | lost the draw | refused | both | commonest refusals |
|---|---|---|---|---|---|---|---|
| carry | 5 | 1 (0/0/1) | 0 | 0 | 1 | 0 | `carry.refused` 1 |
| argue | 36 | 265 (101/70/94) | 71 | 149 | 45 | 0 | `argument.refused` 45 |
| arrest | 2 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| commit | 44 | 50 (16/19/15) | 4 | 1 | 45 | 0 | `commitment.refused` 45 |
| comply | 3 | 11 (1/6/4) | 6 | 5 | 0 | 0 |  |
| conceal | 46 | 90 (24/37/29) | 36 | 50 | 4 | 0 | `conceal.refused` 4 |
| confer | 2 | 16 (4/7/5) | 4 | 1 | 11 | 0 | `confer.bad_conferee` 6, `confer.across_chains` 2 |
| convene | 11 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| covenant | 17 | 141 (39/54/48) | 64 | 77 | 0 | 0 |  |
| create_record | 46 | 214 (56/86/72) | 108 | 98 | 8 | 0 | `create_record.refused` 8 |
| destroy_record | 5 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| determine | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| dispatch | 3 | 34 (13/10/11) | 33 | 0 | 1 | 0 | `dispatch.refused` 1 |
| establish | 3 | 28 (9/8/11) | 14 | 14 | 0 | 0 |  |
| declare | 13 | 5 (3/1/1) | 5 | 0 | 0 | 0 |  |
| evade / defy | 3 | 11 (8/2/1) | 6 | 5 | 0 | 0 |  |
| exchange | 27 | 2 (0/0/2) | 0 | 0 | 2 | 0 | `exchange.refused` 2 |
| forge | 30 | 213 (47/75/91) | 127 | 70 | 16 | 0 | `forge.refused` 16 |
| lie | 33 | 48 (18/18/12) | 15 | 30 | 3 | 0 | `tell.refused` 3 |
| forgive | 27 | 3 (0/1/2) | 0 | 3 | 0 | 0 |  |
| found | 2 | 13 (8/2/3) | 4 | 9 | 0 | 0 |  |
| build | 3 | 25 (10/7/8) | 6 | 14 | 5 | 0 | `build.refused` 5 |
| give | 14 | 3 (3/0/0) | 1 | 2 | 0 | 0 |  |
| issue | 4 | 7 (3/3/1) | 2 | 5 | 0 | 0 |  |
| warrant | 0 | 1 (0/0/1) | 1 | 0 | 0 | 0 |  |
| fight | 3 | 1 (1/0/0) | 0 | 0 | 1 | 0 | `fight.refused` 1 |
| capture | 3 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| challenge | 21 | 24 (6/16/2) | 4 | 8 | 12 | 0 | `challenge.refused` 12 |
| accept | 1 | 2 (1/1/0) | 2 | 0 | 0 | 0 |  |
| requisition | 9 | 186 (50/72/64) | 5 | 14 | 167 | 0 | `requisition.unlicensed` 160, `requisition.refused` 4 |
| march | 4 | 78 (19/14/45) | 51 | 0 | 27 | 0 | `march.refused` 27 |
| marshal | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| surrender | 12 | 1 (1/0/0) | 0 | 0 | 1 | 0 | `surrender.unauthorized` 1 |
| migrate | 89 | 1102 (388/339/375) | 165 | 310 | 627 | 0 | `migrate.refused` 361, `travel.blocked` 266 |
| move | 43 | 16 (5/3/8) | 3 | 12 | 1 | 0 | `travel.blocked` 1 |
| oblige | 42 | 165 (74/47/44) | 14 | 132 | 19 | 0 | `duty.already` 14, `duty.own_seat` 5 |
| open_case | 8 | 10 (8/0/2) | 3 | 0 | 7 | 0 | `case.refused` 5, `case.unauthorized` 2 |
| pardon | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| petition | 37 | 57 (30/17/10) | 57 | 0 | 0 | 0 |  |
| construe | 2 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| release | 46 | 20 (7/5/8) | 20 | 0 | 0 | 0 |  |
| restore | 11 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| craft | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| retain | 4 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| conspire | 31 | 268 (96/68/104) | 48 | 208 | 12 | 0 | `plot.refused` 12 |
| revoke | 4 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| sabotage | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| raze | 10 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| riot | 23 | 50 (33/10/7) | 2 | 46 | 2 | 0 | `riot.refused` 2 |
| seize | 1 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| seize_place | 14 | 13 (4/4/5) | 8 | 5 | 0 | 0 |  |
| speak | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| succeed | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| survey | 43 | 42 (9/13/20) | 14 | 20 | 8 | 0 | `survey.refused` 8 |
| tend | 59 | 126 (75/20/31) | 11 | 29 | 86 | 0 | `tend.refused` 86 |
| tell | 34 | 139 (27/70/42) | 37 | 86 | 16 | 0 | `tell.refused` 16 |
| examine | 46 | 35 (9/10/16) | 8 | 4 | 23 | 0 | `inquiry.refused` 23 |
| interview | 45 | 237 (141/62/34) | 18 | 50 | 169 | 0 | `interview.refused` 169 |
| interrogate | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| research | 38 | 68 (21/21/26) | 32 | 31 | 5 | 0 | `inquiry.refused` 5 |
| surveil | 46 | 31 (16/14/1) | 14 | 17 | 0 | 0 |  |
| thread_read | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| reconstruct | 0 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| tie | 46 | 85 (29/35/21) | 5 | 16 | 64 | 0 | `tie.refused` 64 |
| knot | 46 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| train | 46 | 126 (26/57/43) | 17 | 27 | 82 | 0 | `train.refused` 82 |
| recruit | 2 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| form_unit | 2 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| assign_troops | 2 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| disband_unit | 2 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| discharge_troops | 2 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| order_unit | 2 | 0 (0/0/0) | 0 | 0 | 0 | 0 |  |
| transfer | 15 | 5 (0/0/5) | 2 | 2 | 1 | 0 | `transfer.refused` 1 |
| utter | 45 | 146 (48/40/58) | 67 | 75 | 4 | 0 | `utter.refused` 4 |
| work | 3 | 32 (9/13/10) | 7 | 18 | 7 | 0 | `work.unavailable` 7 |
