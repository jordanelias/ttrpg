# Part 10 — every verb tried

## Status: COMPLETE. Reference only; it changes no game behaviour and creates no queue.

Measured at `806545a9`, 2026-12-23. Every one of the 75 verbs was tried three ways, with each
input, draw, event, state change and resulting claim logged (the logs are not in this repository; they are in
`verb_premise_logs.tar.gz`, given to the person who asked, sha256
`ff60d595d5894342a98da21f148a3d063e9111ebdafe1abe825b492591f37cd5`).

- **In play:** the built realm, seeds 0 to 2, four seasons each: 4246 acts. 1121 succeeded (26%),
  1643 lost the draw (39%) and 1482 were refused (35%).
- **On operands the game itself formed:** up to 48 offers per verb, taken from saved worlds and
  carried out whether or not the chooser would have picked them.
- **In arranged worlds:** hand-built acts aimed at each success, band and refusal. Their counts
  include cases meant to be refused, so they are not success rates.

**Result:** 73 verbs succeeded at least once. `surrender` succeeded only with its siege set by hand.
`knot` cannot run.

"Succeeded" means the act produced its own result and not only a failed draw, a refusal or a
failure event. A march that is fought and lost counts as succeeded. Refusals are compared by event
kind, so two refusal rules that emit one kind are not told apart.

| verb | chosen in play (succeeded / lost / refused) | trials on game-formed operands | arranged cases: tries, succeeded | result bands seen | refusal events never produced |
|---|---|---|---|---|---|
| carry | 1 (0 / 0 / 1) | 25: 5 done, 14 lost, 6 refused | 48, 25 | Overwhelming, Success, Partial, Failure | — |
| argue | 265 (71 / 149 / 45) | 48: 19 done, 24 lost, 5 refused | 48, 13 | Overwhelming, Success, Partial, Failure | — |
| arrest | never | 40: 7 done, 10 lost, 23 refused | 145, 19 | Overwhelming, Success, Partial, Failure | — |
| commit | 50 (4 / 1 / 45) | 48: 12 done, 13 lost, 23 refused | 204, 93 | Overwhelming, Success, Partial, Failure | — |
| comply | 11 (6 / 5 / 0) | 13: 2 done, 8 lost, 3 refused | 113, 38 | Overwhelming, Success, Partial, Failure | — |
| conceal | 90 (36 / 50 / 4) | 48: 27 done, 21 lost, 0 refused | 181, 78 | Overwhelming, Success, Partial, Failure | — |
| confer | 16 (4 / 1 / 11) | 48: 14 done, 17 lost, 17 refused | 97, 35 | Overwhelming, Success, Partial, Failure | — |
| convene | never | 48: 48 done, 0 lost, 0 refused | 14, 7 | — | — |
| covenant | 141 (64 / 77 / 0) | 48: 25 done, 23 lost, 0 refused | 146, 50 | Overwhelming, Success, Partial, Failure | — |
| create_record | 214 (108 / 98 / 8) | 48: 28 done, 20 lost, 0 refused | 152, 73 | Overwhelming, Success, Partial, Failure | — |
| destroy_record | never | 48: 26 done, 22 lost, 0 refused | 85, 28 | Overwhelming, Success, Partial, Failure | — |
| determine | never | none formed | 62, 52 | Overwhelming, Success, Partial, Failure, Declared | — |
| dispatch | 34 (33 / 0 / 1) | 48: 38 done, 0 lost, 10 refused | 13, 4 | — | person.demanded |
| establish | 28 (14 / 14 / 0) | 48: 3 done, 27 lost, 18 refused | 77, 14 | Overwhelming, Success, Partial, Failure | establish.no_rung, establish.unauthorized |
| declare | 5 (5 / 0 / 0) | 48: 35 done, 0 lost, 13 refused | 9, 1 | — | — |
| evade / defy | 11 (6 / 5 / 0) | 13: 6 done, 7 lost, 0 refused | 113, 49 | Overwhelming, Success, Partial, Failure | — |
| exchange | 2 (0 / 0 / 2) | 48: 1 done, 2 lost, 45 refused | 283, 42 | Overwhelming, Success, Partial, Failure | — |
| forge | 213 (127 / 70 / 16) | 48: 29 done, 18 lost, 1 refused | 225, 68 | Overwhelming, Success, Partial, Failure | — |
| lie | 48 (15 / 30 / 3) | 48: 14 done, 32 lost, 2 refused | 266, 91 | Overwhelming, Success, Partial, Failure | — |
| forgive | 3 (0 / 3 / 0) | 48: 15 done, 33 lost, 0 refused | 201, 42 | Overwhelming, Success, Partial, Failure | — |
| found | 13 (4 / 9 / 0) | 13: 4 done, 9 lost, 0 refused | 163, 9 | Overwhelming, Success, Partial, Failure | — |
| build | 25 (6 / 14 / 5) | 24: 6 done, 7 lost, 11 refused | 183, 3 | Overwhelming, Success, Partial, Failure | — |
| give | 3 (1 / 2 / 0) | 48: 4 done, 27 lost, 17 refused | 207, 50 | Overwhelming, Success, Partial, Failure | — |
| issue | 7 (2 / 5 / 0) | 48: 15 done, 26 lost, 7 refused | 62, 25 | Overwhelming, Success, Partial, Failure | — |
| warrant | 1 (1 / 0 / 0) | 8: 3 done, 5 lost, 0 refused | 109, 53 | Overwhelming, Success, Partial, Failure | — |
| fight | 1 (0 / 0 / 1) | 5: 4 done, 0 lost, 1 refused | 148, 132 | Declared, Wounded, Felled | fight.stopped |
| capture | never | 38: 0 done, 0 lost, 38 refused | 58, 18 | Declared, Wounded | — |
| challenge | 24 (4 / 8 / 12) | 48: 15 done, 33 lost, 0 refused | 56, 9 | Overwhelming, Success, Partial, Failure | — |
| accept | 2 (2 / 0 / 0) | 4: 4 done, 0 lost, 0 refused | 58, 52 | Declared, Wounded, Felled | — |
| requisition | 186 (5 / 14 / 167) | 48: 0 done, 1 lost, 47 refused | 88, 21 | Overwhelming, Success, Partial, Failure | — |
| march | 78 (51 / 0 / 27) | 48: 39 done, 0 lost, 9 refused | 125, 104 | Declared, Won, Lost, Unopposed, Drawn | — |
| marshal | never | none formed | 114, 37 | Overwhelming, Success, Partial, Failure | marshal.refused |
| surrender | 1 (0 / 0 / 1) | 48: 0 done, 0 lost, 48 refused | 9, 0 | — | — |
| migrate | 1102 (165 / 310 / 627) | 48: 12 done, 12 lost, 24 refused | 261, 44 | Overwhelming, Success, Partial, Failure | — |
| move | 16 (3 / 12 / 1) | 48: 17 done, 21 lost, 10 refused | 262, 57 | Overwhelming, Success, Partial, Failure | — |
| oblige | 165 (14 / 132 / 19) | 48: 7 done, 38 lost, 3 refused | 145, 59 | Overwhelming, Success, Partial, Failure | duty.bad_binds |
| open_case | 10 (3 / 0 / 7) | 48: 29 done, 0 lost, 19 refused | 10, 2 | — | — |
| pardon | never | none formed | 178, 25 | Overwhelming, Success, Partial, Failure | — |
| petition | 57 (57 / 0 / 0) | 48: 48 done, 0 lost, 0 refused | 13, 7 | — | — |
| construe | never | 5: 0 done, 0 lost, 5 refused | 56, 15 | Overwhelming, Success, Partial, Failure | — |
| release | 20 (20 / 0 / 0) | 48: 48 done, 0 lost, 0 refused | 14, 4 | — | — |
| restore | never | 48: 21 done, 27 lost, 0 refused | 344, 43 | Overwhelming, Success, Partial, Failure | — |
| craft | never | none formed | 126, 14 | Overwhelming, Success, Partial, Failure | — |
| retain | never | 48: 7 done, 35 lost, 6 refused | 126, 8 | Overwhelming, Success, Partial, Failure | — |
| conspire | 268 (48 / 208 / 12) | 48: 6 done, 38 lost, 4 refused | 225, 9 | Success, Partial, Failure | — |
| revoke | never | 48: 4 done, 23 lost, 21 refused | 87, 18 | Overwhelming, Success, Partial, Failure | — |
| sabotage | never | none formed | 55, 12 | Overwhelming, Success, Partial, Failure | — |
| raze | never | 48: 14 done, 34 lost, 0 refused | 113, 8 | Overwhelming, Success, Partial, Failure | — |
| riot | 50 (2 / 46 / 2) | 48: 6 done, 41 lost, 1 refused | 143, 22 | Overwhelming, Success, Partial, Failure | — |
| seize | never | 18: 2 done, 13 lost, 3 refused | 84, 8 | Overwhelming, Success, Partial, Failure | — |
| seize_place | 13 (8 / 5 / 0) | 48: 14 done, 23 lost, 11 refused | 134, 20 | Overwhelming, Success, Partial, Failure | — |
| speak | never | 48: 8 done, 40 lost, 0 refused | 165, 54 | Overwhelming, Success, Partial, Failure | — |
| succeed | never | none formed | 88, 59 | Overwhelming, Success, Partial, Failure | — |
| survey | 42 (14 / 20 / 8) | 48: 16 done, 30 lost, 2 refused | 243, 63 | Overwhelming, Success, Partial, Failure | — |
| tend | 126 (11 / 29 / 86) | 48: 13 done, 21 lost, 14 refused | 223, 39 | Overwhelming, Success, Partial, Failure | — |
| tell | 139 (37 / 86 / 16) | 48: 21 done, 25 lost, 2 refused | 266, 83 | Overwhelming, Success, Partial, Failure | — |
| examine | 35 (8 / 4 / 23) | 48: 26 done, 18 lost, 4 refused | 85, 26 | Overwhelming, Success, Partial, Failure | — |
| interview | 237 (18 / 50 / 169) | 48: 2 done, 8 lost, 38 refused | 145, 19 | Success, Partial, Failure | — |
| interrogate | never | none formed | 127, 33 | Overwhelming, Success, Partial, Failure | — |
| research | 68 (32 / 31 / 5) | 48: 23 done, 24 lost, 1 refused | 124, 37 | Overwhelming, Success, Partial, Failure | — |
| surveil | 31 (14 / 17 / 0) | 48: 26 done, 22 lost, 0 refused | 65, 11 | Overwhelming, Success, Partial, Failure | — |
| thread_read | never | none formed | 202, 106 | Overwhelming, Success, Partial, Failure | — |
| reconstruct | never | 17: 8 done, 9 lost, 0 refused | 162, 39 | Overwhelming, Success, Partial, Failure | — |
| tie | 85 (5 / 16 / 64) | 48: 2 done, 8 lost, 38 refused | 86, 12 | Success, Partial, Failure | — |
| knot | never | 48: 0 done, 0 lost, 0 refused, 48 error | 4, 0 | — | — |
| train | 126 (17 / 27 / 82) | 48: 3 done, 6 lost, 39 refused | 134, 34 | Overwhelming, Success, Partial, Failure | — |
| recruit | never | 36: 20 done, 16 lost, 0 refused | 126, 20 | Overwhelming, Success, Partial, Failure | — |
| form_unit | never | 24: 10 done, 11 lost, 3 refused | 102, 23 | Overwhelming, Success, Partial, Failure | — |
| assign_troops | never | 24: 7 done, 13 lost, 4 refused | 122, 35 | Overwhelming, Success, Partial, Failure | — |
| disband_unit | never | 24: 3 done, 10 lost, 11 refused | 82, 22 | Overwhelming, Success, Partial, Failure | — |
| discharge_troops | never | 36: 22 done, 14 lost, 0 refused | 134, 34 | Overwhelming, Success, Partial, Failure | — |
| order_unit | never | 24: 0 done, 8 lost, 16 refused | 132, 25 | Overwhelming, Success, Partial, Failure | — |
| transfer | 5 (2 / 2 / 1) | 48: 4 done, 35 lost, 9 refused | 284, 98 | Overwhelming, Success, Partial, Failure | — |
| utter | 146 (67 / 75 / 4) | 48: 30 done, 18 lost, 0 refused | 203, 91 | Overwhelming, Success, Partial, Failure | — |
| work | 32 (7 / 18 / 7) | 43: 7 done, 28 lost, 8 refused | 264, 28 | Overwhelming, Success, Partial, Failure | — |
