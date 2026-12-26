# What the game does now

Read and run on 26 December 2026 on `main`'s code at `303638db5` (Python 3.13.18; four processors shared with other
work, so times are upper readings). Where a line says "audit", it is the audit of an older snapshot (`99fcb21e`);
current state of each fault is in `issues.md`.

## 1. The commands

| command | result |
|---|---|
| `python -m engine.season.harness.register --requirements` | met 3, not met 1, partial 5. Every status is supported by its stored conditions. It runs nothing: the readings are typed in, and were taken on 18 December (`e519894b`) |
| `python tools/m1_acceptance.py --summary` (5 min 39 s) | **NOT MET**. Same seed gives the same world hash: pass. 24 seeds of 4 seasons plus 2 populated seasons, 8 invariants: 0 violations: pass. The nine requirements met: 3 of 9, fail (read from the file, not run) |
| a two-season run of the built realm at seed 0 (the game's own chooser, nobody playing) | finished; season 1: 108 processor seconds, 1,163 acts resolved; season 2: 227 seconds, 1,149 acts; world hash `01df447747ce32424ff2d2b3ebfdf014` |

The earlier figures for speed (running list: season 1 about 2.5 processor minutes, season 2 five to six) are higher
than these; the machines differ. Making the season faster is in hand (`claude/season-speed-1798319027`).

## 2. The nine requirements

| | requirement recorded | conditions | what moved since the reading |
|---|---|---|---|
| R-01 | partial | 2 of 3 | see section 4 |
| R-02 | met | 2 of 2 | |
| R-03 | met | 3 of 3 | |
| R-04 | partial | 5 of 9 | |
| R-05 | not met | 0 of 3 | |
| R-06 | partial | 2 of 3 | |
| R-07 | partial | 2 of 4 | |
| R-08 | partial | 2 of 3 | |
| R-09 | met | 5 of 5 | |

## 3. System by system, from the seed 0 run

The built world: 100 people, of whom 54 are crowds. **Nobody died in two seasons.** Counts are events in season 1 and
season 2. One seed, one run: a zero here does not show that a thing cannot happen.

| system | what happened (season 1 / season 2) | reading |
|---|---|---|
| Time and travel | dates fired 2 / 10; journeys ordered 0 / 6, set out 0 / 23, blocked 0 / 12 | The ninety-day season runs. Approaches are deferred, refused or lapse: 105 / 117 |
| Word and news | claims deposited 45,729 / 27,678; tellings 62 / 39, untold 88 / 43 | News spreads; more tellings fail than succeed in season 1 |
| Food and goods | yields taken 37 / 36; stores changed 94 / 95; hunger began 0 / 5; transfers 0 / 3, none succeeded | Towns eat by rule; hunger starts in season 2 |
| Places and building | wear 99 / 98; sites restored 2 / 4; restore failed 5 / 4; build failed 3 / 2; found refused 1 / 0 | |
| Health | body changes 11 / 42; wounds taken 42 / 56, healed 24 / 33; nursing: failed 5 / 12, done 0 / 3 | |
| Offices | offices established 5 / 4; appointments held or resisted 12 / 6; dismissals refused or resisted 9 / 3 | No office was taken away |
| Petitions, councils, courts | petitions 16 / 31; dockets formed 2 / 14; cases opened 1 / 2; rulings declared 0 / 1; warrants refused 0 / 9; no arrest | Courts barely decide |
| Orders and obedience | orders given 18 / 16; obeyed 7 / 11; failed 14 / 15; ignored dispensations 11 / 9 | |
| Plots and unrest | plots laid 6 / 11, joined 1 / 1; riots 0 / 6 put down | |
| Bonds and peace | agreements offered 25 / 24, failed 45 / 31; no agreement concluded; friendship or tie refused 108 / 52; commitments made 11 / 34 | No peace |
| Argument | arguments won 6 / 13, lost 15 / 34, refused 7 / 45 | |
| Investigation | findings 31 / 45, nothing found 39 / 58; interviews refused 418 / 161, disclosed 2 / 1 | Interviews are almost always refused |
| Forging | papers forged 77 / 188; forgery failed 70 / 135 | The largest visible act in season 2 |
| War | wars: marches declared 9 / 11, refused 7 / 17; armies arrived 4 / 6; fields fought 3 / 1; unopposed 2 / 6; surrender 0 done | |
| Duels | challenges issued 7 / 2; duels ended in a yield 4 / 1 | |
| Cards (events no one causes) | 2 / 2 drawn | |
| Endings | none | |

**The player's seat.** Not played in this collection. What #927 added is on `main` (read): each pick comes back as ran,
waited, refused or gone with a reason, the offer is paged, and the account is sent as data. No decision inside a fight,
battle or hearing reaches the pipe (`play_surface.py` calls `d.season(choose, None, ...)`, read). There is no Godot
client in this repository.

**Mass battle and personal combat** run inside the season (fields and duels above). Cannae is not reproduced (see
`issues.md`). Threadwork: `thread_read` and `craft` are withheld from play (`withheld_verbs`, read).

## 4. Where the nine have moved since the earlier evaluation

To be filled from the older evaluation (measured at `806545a9`).

## 5. Tests

Not run by this collection. The last full run, on `9c1cf3dd` (the combined tree merged as #937), is recorded as 5,823
passed and 28 failed, all 28 also failing on `main` before it (running list). Thinning the tests and explaining the 28
is in hand (`claude/tests-thin-1798319027`).
