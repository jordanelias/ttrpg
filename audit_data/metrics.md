# Metrics

Regenerate (from /home/user/ttrpg/audit_data): `PYTHONHASHSEED=0 python harness/metrics.py`
Code: origin/claude/snapshot-sim-1798254000 at 99fcb21e. Long runs = seed0 (16 seasons), seed1 (8 seasons), seed2 (8 seasons), seed3 (2 seasons). Acts written into the world at build (the armies' raising, day 0) are not counted as tries.

## Verbs (long runs together)

75 verbs in the table. 65236 acts in 34 season-runs: 18365 done, 4953 partial, 20958 lost the roll, 20871 refused, 89 left no event. 36% done or partial.
- never offered on any sheet (6): craft, interrogate, knot, sabotage, succeed, thread_read
- offered but never tried (2): pardon, seize
- tried and never once done or partial (6): arrest (3), capture (5), disband_unit (1), form_unit (1), order_unit (1), surrender (247)
- most tried: forge 15441 (56% done/partial), argue 4109 (18% done/partial), research 3653 (52% done/partial), conspire 3335 (5% done/partial), tell 3115 (33% done/partial), interview 3107 (5% done/partial), lie 2499 (35% done/partial), migrate 2269 (16% done/partial), commit 2215 (45% done/partial), tend 2062 (7% done/partial), covenant 2054 (35% done/partial), oblige 1977 (10% done/partial)

## Per run, per season

deaths | wars declared / wars still live at season end | fields fought (won+lost+drawn) / unopposed | cases opened / matters determined | councils convened (date.scheduled) | towns by hunger band at season end | persons | minutes

| run | season | deaths | war decl / live | fields / unopposed | cases / determined | councils | starving / hungry / fed / empty | persons | min |
|---|---|---|---|---|---|---|---|---|---|
| seed0 | 1 | 0 | 4 / 4 | 3 / 2 | 0 / 0 | 5 | 0 / 15 / 8 / 4 | 100 | 2.3 |
| seed0 | 2 | 0 | 0 / 4 | 0 / 7 | 2 / 2 | 9 | 3 / 13 / 14 / 4 | 100 | 7.1 |
| seed0 | 3 | 0 | 0 / 4 | 3 / 4 | 1 / 0 | 11 | 14 / 4 / 17 / 5 | 100 | 5.9 |
| seed0 | 4 | 1 | 0 / 3 | 3 / 4 | 0 / 0 | 7 | 16 / 0 / 18 / 5 | 99 | 10.4 |
| seed0 | 5 | 1 | 1 / 4 | 2 / 3 | 0 / 3 | 5 | 18 / 0 / 13 / 9 | 98 | 15.7 |
| seed0 | 6 | 0 | 0 / 3 | 2 / 5 | 1 / 0 | 6 | 15 / 0 / 16 / 8 | 98 | 13.6 |
| seed0 | 7 | 1 | 0 / 3 | 1 / 3 | 1 / 0 | 8 | 16 / 0 / 15 / 9 | 97 | 13.8 |
| seed0 | 8 | 1 | 0 / 3 | 2 / 5 | 0 / 0 | 5 | 19 / 0 / 14 / 7 | 96 | 14.5 |
| seed0 | 9 | 6 | 1 / 3 | 3 / 2 | 1 / 2 | 8 | 14 / 0 / 16 / 9 | 90 | 14.2 |
| seed0 | 10 | 8 | 0 / 3 | 1 / 2 | 0 / 1 | 9 | 12 / 0 / 11 / 16 | 82 | 16.6 |
| seed0 | 11 | 3 | 0 / 3 | 1 / 2 | 0 / 0 | 8 | 11 / 0 / 14 / 14 | 79 | 16.2 |
| seed0 | 12 | 5 | 0 / 3 | 0 / 2 | 0 / 2 | 8 | 10 / 0 / 14 / 15 | 74 | 17.0 |
| seed0 | 13 | 1 | 0 / 3 | 3 / 1 | 0 / 0 | 8 | 10 / 0 / 15 / 13 | 73 | 17.8 |
| seed0 | 14 | 4 | 0 / 2 | 1 / 1 | 0 / 0 | 6 | 11 / 0 / 15 / 12 | 69 | 18.4 |
| seed0 | 15 | 7 | 0 / 2 | 3 / 1 | 0 / 5 | 8 | 6 / 0 / 11 / 21 | 62 | 19.5 |
| seed0 | 16 | 1 | 0 / 2 | 2 / 1 | 0 / 0 | 7 | 4 / 0 / 14 / 20 | 61 | 19.0 |
| seed1 | 1 | 0 | 4 / 3 | 2 / 4 | 0 / 0 | 6 | 0 / 15 / 13 / 4 | 100 | 5.8 |
| seed1 | 2 | 0 | 0 / 3 | 2 / 8 | 0 / 0 | 7 | 2 / 13 / 18 / 4 | 100 | 8.0 |
| seed1 | 3 | 1 | 0 / 3 | 1 / 5 | 1 / 1 | 7 | 13 / 2 / 19 / 4 | 99 | 8.1 |
| seed1 | 4 | 0 | 0 / 3 | 2 / 2 | 0 / 1 | 8 | 17 / 0 / 17 / 5 | 99 | 19.1 |
| seed1 | 5 | 0 | 0 / 3 | 0 / 5 | 0 / 3 | 7 | 17 / 0 / 15 / 5 | 99 | 11.1 |
| seed1 | 6 | 0 | 0 / 3 | 1 / 4 | 0 / 1 | 9 | 17 / 0 / 15 / 6 | 99 | 12.3 |
| seed1 | 7 | 0 | 0 / 3 | 0 / 4 | 0 / 1 | 7 | 17 / 0 / 16 / 4 | 99 | 15.5 |
| seed1 | 8 | 3 | 0 / 3 | 1 / 5 | 0 / 1 | 6 | 13 / 0 / 17 / 7 | 96 | 15.4 |
| seed2 | 1 | 0 | 2 / 2 | 0 / 3 | 0 / 0 | 5 | 0 / 16 / 7 / 4 | 100 | 1.4 |
| seed2 | 2 | 0 | 0 / 2 | 3 / 3 | 0 / 0 | 9 | 0 / 16 / 13 / 4 | 100 | 3.4 |
| seed2 | 3 | 0 | 0 / 2 | 3 / 3 | 0 / 2 | 6 | 14 / 3 / 16 / 4 | 100 | 4.7 |
| seed2 | 4 | 0 | 0 / 2 | 3 / 3 | 1 / 2 | 7 | 20 / 0 / 16 / 4 | 100 | 7.6 |
| seed2 | 5 | 0 | 0 / 2 | 1 / 4 | 0 / 2 | 6 | 18 / 0 / 16 / 6 | 100 | 10.6 |
| seed2 | 6 | 0 | 1 / 3 | 1 / 3 | 0 / 3 | 7 | 19 / 0 / 14 / 7 | 100 | 12.6 |
| seed2 | 7 | 0 | 0 / 3 | 0 / 2 | 2 / 4 | 5 | 18 / 0 / 16 / 6 | 100 | 15.8 |
| seed2 | 8 | 4 | 0 / 3 | 0 / 4 | 1 / 1 | 6 | 20 / 0 / 12 / 8 | 96 | 21.2 |
| seed3 | 1 | 0 | 3 / 3 | 0 / 0 | 1 / 0 | 5 | 0 / 15 / 8 / 4 | 100 | 4.9 |
| seed3 | 2 | 0 | 1 / 4 | 0 / 0 | 0 / 0 | 10 | 0 / 15 / 16 / 4 | 100 | 10.8 |
| KingDies | 1 | 1 | 3 / 3 | 1 / 2 | 1 / 0 | 6 | 0 / 16 / 8 / 4 | 99 | 2.0 |
| KingDies | 2 | 0 | 0 / 3 | 2 / 4 | 0 / 0 | 7 | 3 / 13 / 15 / 4 | 99 | 4.9 |
| KingDies | 3 | 0 | 1 / 4 | 2 / 6 | 1 / 0 | 8 | 21 / 1 / 13 / 4 | 99 | 7.6 |
| KingDies | 4 | 0 | 0 / 4 | 4 / 3 | 2 / 2 | 7 | 23 / 0 / 13 / 5 | 99 | 9.2 |
| GreatOfficesVacated | 1 | 2 | 6 / 6 | 2 / 3 | 0 / 0 | 3 | 0 / 15 / 6 / 4 | 98 | 1.1 |
| GreatOfficesVacated | 2 | 0 | 0 / 6 | 0 / 3 | 1 / 0 | 5 | 5 / 12 / 13 / 4 | 98 | 3.7 |
| GreatOfficesVacated | 3 | 1 | 0 / 5 | 0 / 3 | 0 / 0 | 5 | 13 / 4 / 15 / 5 | 97 | 5.2 |
| GreatOfficesVacated | 4 | 1 | 0 / 5 | 1 / 3 | 0 / 2 | 8 | 25 / 0 / 9 / 5 | 96 | 7.3 |
| StoresEmptied | 1 | 0 | 4 / 4 | 3 / 1 | 0 / 0 | 4 | 28 / 0 / 6 / 4 | 100 | 1.9 |
| StoresEmptied | 2 | 0 | 0 / 4 | 2 / 3 | 4 / 0 | 8 | 19 / 0 / 16 / 4 | 100 | 4.2 |
| StoresEmptied | 3 | 9 | 1 / 5 | 3 / 0 | 3 / 2 | 9 | 12 / 0 / 16 / 11 | 91 | 6.6 |
| DuchyStarved | 1 | 0 | 4 / 4 | 3 / 2 | 0 / 0 | 5 | 10 / 12 / 6 / 4 | 100 | 1.6 |
| DuchyStarved | 2 | 1 | 0 / 4 | 1 / 5 | 6 / 3 | 7 | 10 / 11 / 10 / 4 | 99 | 3.8 |
| DuchyStarved | 3 | 5 | 0 / 4 | 1 / 4 | 2 / 0 | 9 | 17 / 3 / 14 / 5 | 94 | 5.8 |
| WarForced | 1 | 0 | 9 / 7 | 3 / 4 | 2 / 0 | 3 | 0 / 15 / 8 / 4 | 100 | 2.4 |
| WarForced | 2 | 0 | 1 / 7 | 4 / 6 | 2 / 0 | 4 | 5 / 12 / 13 / 4 | 100 | 5.5 |
| WarForced | 3 | 0 | 1 / 8 | 7 / 3 | 0 / 0 | 5 | 9 / 3 / 20 / 5 | 100 | 6.8 |
| GrievanceFlood | 1 | 0 | 4 / 4 | 3 / 2 | 0 / 0 | 4 | 0 / 15 / 8 / 4 | 100 | 1.4 |
| GrievanceFlood | 2 | 0 | 0 / 4 | 2 / 3 | 1 / 1 | 11 | 3 / 13 / 14 / 4 | 100 | 2.6 |
| GrievanceFlood | 3 | 0 | 0 / 4 | 2 / 4 | 2 / 4 | 11 | 15 / 4 / 16 / 4 | 100 | 4.4 |
| NobodyActs | 1 | 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 / 15 / 8 / 4 | 100 | 0.2 |
| NobodyActs | 2 | 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 5 / 13 / 14 / 4 | 100 | 0.2 |
| NobodyActs | 3 | 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 17 / 4 / 16 / 4 | 100 | 0.3 |
| NobodyActs | 4 | 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 30 / 0 / 7 / 4 | 100 | 0.3 |
| NobodyActs | 5 | 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 28 / 0 / 9 / 4 | 100 | 0.3 |
| NobodyActs | 6 | 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 29 / 0 / 8 / 4 | 100 | 0.3 |
| NobodyActs | 7 | 5 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 31 / 0 / 3 / 7 | 95 | 0.3 |
| NobodyActs | 8 | 7 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 21 / 0 / 6 / 14 | 88 | 0.3 |
| det_seed0_h12345 | 1 | 0 | 4 / 4 | 3 / 2 | 0 / 0 | 5 | 0 / 15 / 8 / 4 | 100 | 1.6 |
| det_seed0_h12345 | 2 | 0 | 0 / 4 | 0 / 7 | 2 / 2 | 9 | 3 / 13 / 14 / 4 | 100 | 3.9 |
| det_seed0_again | 1 | 0 | 4 / 4 | 3 / 2 | 0 / 0 | 5 | 0 / 15 / 8 / 4 | 100 | 1.9 |

Wars ended: seed0: 4 of 6, seed1: 1 of 4, seed2: 0 of 3, seed3: 0 of 4, KingDies: 0 of 4, GreatOfficesVacated: 1 of 6, StoresEmptied: 0 of 5, DuchyStarved: 0 of 4, WarForced: 3 of 11, GrievanceFlood: 0 of 4, det_seed0_h12345: 0 of 4, det_seed0_again: 0 of 4

Event kinds `peace.*` seen in any run: none
