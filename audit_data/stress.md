# Stress: the engine pushed until it breaks or surprises

Regenerate (from /home/user/ttrpg/audit_data), with `PYTHONHASHSEED=0` before each:
runs `python harness/longrun.py SEED SEASONS runs/NAME [SCENARIO]` (scenarios are defined in harness/stresses.py) ·
tables `python harness/stress_table.py NAME` · impossible-state scan `python harness/invariants.py` ·
forced verbs `python harness/forced.py NAME SEASONS "verb,..." [kill]` and `python harness/folded.py`.
Code: origin/claude/snapshot-sim-1798254000 at 99fcb21e. Control for every case unless said: seed 0, the realm as built, nobody seated (runs/seed0).
In the tables "wars declared/live" = declarations that season / wars still pledged to at its end; "offices empty" counts seats with no holder; "levy refused/taken" = `requisition.unlicensed` / `requisition.taken`.

## Determinism (same seed, same world?)
Setup: seed 0 run three ways; `World.content_hash()` after each season.

| run | PYTHONHASHSEED | season 1 | season 2 |
|---|---|---|---|
| runs/seed0 (`longrun.py 0 16 runs/seed0`) | 0 | c7f9ffab1529917598f4c81fd57aa09c | ba7e7137ea98e42dba7ef68baa03418a |
| runs/det_seed0_again (`longrun.py 0 1 runs/det_seed0_again`) | 0 | c7f9ffab1529917598f4c81fd57aa09c | (1 season) |
| runs/det_seed0_h12345 (`longrun.py 0 2 runs/det_seed0_h12345`) | 12345 | c7f9ffab1529917598f4c81fd57aa09c | ba7e7137ea98e42dba7ef68baa03418a |

Also seed 2 run twice, hours apart, PYTHONHASHSEED=0 (a 5-season run, then the 8-season run now in runs/seed2): the hashes after seasons 1 to 5 are identical (908485e4..., 8b149b95..., 94d0aa3d..., e0496e7d..., 849a4f18...).
Happened: identical hashes in every pair. Control for difference: seeds 1, 2 and 3 give other hashes (logs/seed*.log).
No difference across PYTHONHASHSEED was observed.

## Nobody does anything (the baseline under the others)
Setup: `python harness/longrun.py 0 8 runs/NobodyActs NobodyActsSeat` — every person chooses nothing, 8 seasons.

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 100 | 0/0 | 0/0 | 0 | 3 | 6 | 0/15/8/4 | 2115 | 0/0 |
| 2 | 0 | 0 | 100 | 0/0 | 0/0 | 0 | 3 | 6 | 5/13/14/4 | 1817 | 0/0 |
| 3 | 0 | 0 | 100 | 0/0 | 0/0 | 0 | 3 | 6 | 17/4/16/4 | 1593 | 0/0 |
| 4 | 0 | 0 | 100 | 0/0 | 0/0 | 0 | 3 | 6 | 30/0/7/4 | 1516 | 0/0 |
| 5 | 0 | 0 | 100 | 0/0 | 0/0 | 0 | 3 | 6 | 28/0/9/4 | 1679 | 0/0 |
| 6 | 0 | 0 | 100 | 0/0 | 0/0 | 0 | 3 | 6 | 29/0/8/4 | 1875 | 0/0 |
| 7 | 0 | 5 | 95 | 0/0 | 0/0 | 0 | 3 | 6 | 31/0/3/7 | 1848 | 0/0 |
| 8 | 0 | 7 | 88 | 0/0 | 0/0 | 0 | 3 | 6 | 21/0/6/14 | 1865 | 0/0 |

Happened: no act, no war, no case. Towns still go hungry (starving towns by season 0, 5, 17, 30, 28, 29, 31, 21), and people die: none until season 6, 5 in season 7, 7 in season 8 (persons 100 → 95 → 88), towns with empty stores 4 → 7 → 14. Grain on public rungs stays between 1500 and 2100 while towns starve. Three offices are empty throughout. With people acting (seed 0) starving towns by season are 0, 3, 14, 16, 18.

## The King killed in season 1
Setup: `python harness/longrun.py 0 4 runs/KingDies KingDies` — Almud Almqvist (the King, also Duke of Valorsmark, holder of six provinces) killed inside season 1's MATTER step through the engine's death routine.

**King killed:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2136 | 1 | 99 | 3/3 | 1/2 | 4 | 1 | 24 | 0/16/8/4 | 2111 | 28/0 |
| 2 | 1963 | 0 | 99 | 0/3 | 2/4 | 7 | 1 | 24 | 3/13/15/4 | 1810 | 43/0 |
| 3 | 1799 | 0 | 99 | 1/4 | 2/6 | 10 | 4 | 22 | 21/1/13/4 | 1657 | 37/0 |
| 4 | 2084 | 0 | 99 | 0/4 | 4/3 | 10 | 4 | 22 | 23/0/13/5 | 1651 | 17/0 |

**seed 0 (control), same seasons:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2090 | 0 | 100 | 4/4 | 3/2 | 9 | 2 | 6 | 0/15/8/4 | 2078 | 28/0 |
| 2 | 2155 | 0 | 100 | 0/4 | 0/7 | 10 | 6 | 6 | 3/13/14/4 | 1765 | 45/0 |
| 3 | 1706 | 0 | 100 | 0/4 | 3/4 | 9 | 8 | 6 | 14/4/17/5 | 1573 | 29/1 |
| 4 | 1640 | 1 | 99 | 0/3 | 3/4 | 10 | 7 | 6 | 16/0/18/5 | 1552 | 29/0 |

Offices held differently at season 4 (15):
- the Crown's Spymaster: Kolbrun Thale (control: Lisbeth Ehrenwall)
- the Legal Advisor to Baralta: Torvi Heljason (control: Magnus Vaynard)
- the King: Lenneth Almqvist (control: Almud Almqvist)
- the Queen (Widow Regent if Almud eliminated): Peder Almstedt (control: Lenneth Almqvist)
- the Royal Guard Captain: nobody (control: Theodor Kreutz)
- the Lord Treasurer: Annalie Reichard (control: nobody)
- the Senior Jarl of the Western Highlands: Björn Holdar (control: nobody)
- the Skald-Chief: Ingrid Stenskald (control: Magnus Vaynard)
- the Military Jarl: Njal Torberg (control: nobody)
- the Duke of Valorsmark: Lenneth Almqvist (control: Almud Almqvist)
- the Knight of the Peace: Annalie Reichard (control: Lisbeth Ehrenwall)
- the Royal Investigator: nobody (control: Lenneth Almqvist)
- the Riskbreaker Commander: Kolbrun Thale (control: nobody)
- the Lord of Oastad province: Njal Torberg (control: Magnus Vaynard)
- the Lord of Grauwald province: nobody (control: Magnus Vaynard)

What happened, from the log:
- `s1 d1 person.died | writes: Almud Almqvist.exists set`.
- `s1 d56 succession.claimed[Success] | Lenneth Almqvist succeed the Duke of Valorsmark` — closes and takes both "the Duke of Valorsmark" and "the King"; 55 days with no King.
- The six provinces the King held are **not** passed on: from season 1, 24 towns and provinces stand with no faction (control: 6). By season 3 Lenneth holds Valorsplatz province again; Kronmark province still has no holder and no faction.
- Wars declared in season 1: Altonia on Varfell, Altonia on the Guilds, Hafenmark on the Guilds; in season 3 the Löwenritter on Valorsmark. All four still live after season 4.
- No regency, interregnum or contest for the crown appears in the log; the seat "Queen (Widow Regent if Almud eliminated)" is held by Peder Almstedt at season 4 (control: Lenneth Almqvist) and no regency behaviour is logged.
- 15 offices have a different holder from the control by season 4.
No crash.

## Verbs that never fire, forced
Setup: `python harness/forced.py forced_rare 4 "disband_unit,discharge_troops,order_unit,pardon,craft,sabotage,knot,interrogate,thread_read,succeed,arrest,seize,riot,capture,warrant" kill` — everyone takes only these verbs whenever offered and otherwise does nothing; the King and the Duke of Varfell are killed in season 1.

| verb | rows on any sheet (times seen) | acts | what came back |
|---|---|---|---|
| disband_unit / discharge_troops / order_unit | 20 each | 4 each | all refused, though every clause the refusal prints reads true (only Inge Baralta's Hafenmark army paper is offered) |
| succeed | 1 | 1 | done: Lenneth Almqvist succeeds as Duke of Valorsmark and King; "scar" writes to about 59 other people |
| riot | 70 | 16 | 2 partial, 14 put down |
| pardon, craft, sabotage, knot, interrogate, thread_read, arrest, seize, capture, warrant | 0 | 0 | never on a sheet |

Then each was put through the rules by hand (`python harness/folded.py`; output logs/folded.log):
| verb | tries | result |
|---|---|---|
| sabotage | 1 | `sabotage.seen`, Failure |
| craft | 165 | `craft.refused` every time |
| thread_read | 5 | 4 `inquiry.refused`, 1 `thread_read.failed` |
| knot | 20 | **exception every time**: `Unspecified: [UNSPECIFIED] 'knot' writes ['Tenure.since'] and Part E does not say WHAT VALUE` |
| arrest | 175 (141, then 34 after a warrant issued) | 0 passed (`arrest.unauthorized` / `arrest.refused`); nobody was ever detained |
| interrogate, pardon | 0 | no detainee to try on |
| seize | 305 | 1 passed (the King seizes Gransol) |
| capture | 1 | declared |
| warrant | 36 | 1 issued |

Control: the engine's own tests for arrest, interrogate, craft, founding and riot pass in their hand-built worlds (82 passed), so the refusals above are about the realm as built.

Second forced set: `python harness/forced.py forced_army 3 recruit,form_unit,assign_troops,surrender,transfer,capture,marshal,work` (everyone takes only these, 3 seasons, nobody killed; log logs/forced_army.log).
| verb | acts | what came back |
|---|---|---|
| recruit | 8 | 3 recruited, 5 `levy.shirked` |
| form_unit | 4 | 2 formed, 1 unformed, 1 refused |
| assign_troops | 7 | 4 assigned, 2 balked, 1 refused |
| surrender | 54 | **all refused** (42 `surrender.refused`, 12 `surrender.unauthorized`), the King's surrender of Ehrenfeld province among them, though the clause printed reads true |
| transfer | 19 | 2 made, 14 failed the draw, 3 refused (moving 1 grain) |
| work | 6 | none: 4 failed, 2 unavailable |
| capture, marshal | 0 | never on a sheet in this quiet world |
So the army verbs do work when taken; in the long runs they are on sheets and nobody picks them.

## Every store emptied
Setup: `python harness/longrun.py 0 3 runs/StoresEmptied StoresEmptied` — every store on every place emptied once, before season 1.

**stores emptied:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2533 | 0 | 100 | 4/4 | 3/1 | 8 | 2 | 6 | 28/0/6/4 | 701 | 20/0 |
| 2 | 2437 | 0 | 100 | 0/4 | 2/3 | 8 | 3 | 6 | 19/0/16/4 | 817 | 33/0 |
| 3 | 2187 | 9 | 91 | 1/5 | 3/0 | 9 | 4 | 6 | 12/0/16/11 | 842 | 27/0 |

**seed 0 (control), same seasons:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2090 | 0 | 100 | 4/4 | 3/2 | 9 | 2 | 6 | 0/15/8/4 | 2078 | 28/0 |
| 2 | 2155 | 0 | 100 | 0/4 | 0/7 | 10 | 6 | 6 | 3/13/14/4 | 1765 | 45/0 |
| 3 | 1706 | 0 | 100 | 0/4 | 3/4 | 9 | 8 | 6 | 14/4/17/5 | 1573 | 29/1 |

What happened:
- Season 1: 28 towns starving (control 0). Season 2: 19. Season 3: 12, and 9 cohorts of townspeople die at its start (`person.died ... causes: body.changed about the people of Tiefental`, Feldmark, Rendstad, Holzbrück, Spartfell Fortress and others); persons 100 → 91; 11 towns empty (control 4-5). The fall in "starving" from 19 to 12 goes with towns becoming empty.
- Grain on public rungs refills from 0 to 701, 817, 842 (control 2078, 1765, 1573).
- War is unaffected: the same 4 declarations in season 1, marches 8, 8, 9 (control 9, 10, 9); a fifth war in season 3.
- Levies: 20, 33, 27 refused as unlicensed, none taken (control 1 taken).
- No relief act, no petition-to-feed chain was followed through; no crash.

## One duchy starved
Setup: `python harness/longrun.py 0 3 runs/DuchyStarved DuchyStarved` — before every season every store under the Duchy of Varfell is emptied and every building and field there is set to condition 0.

**DuchyStarved:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2194 | 0 | 100 | 4/4 | 3/2 | 9 | 1 | 6 | 10/12/6/4 | 1545 | 20/0 |
| 2 | 2307 | 1 | 99 | 0/4 | 1/5 | 9 | 3 | 6 | 10/11/10/4 | 1331 | 41/0 |
| 3 | 2065 | 5 | 94 | 0/4 | 1/4 | 7 | 4 | 6 | 17/3/14/5 | 1181 | 32/0 |

**seed 0 (control), same seasons:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2090 | 0 | 100 | 4/4 | 3/2 | 9 | 2 | 6 | 0/15/8/4 | 2078 | 28/0 |
| 2 | 2155 | 0 | 100 | 0/4 | 0/7 | 10 | 6 | 6 | 3/13/14/4 | 1765 | 45/0 |
| 3 | 1706 | 0 | 100 | 0/4 | 3/4 | 9 | 8 | 6 | 14/4/17/5 | 1573 | 29/1 |

What happened (counts over 3 seasons, starved / control):
- starving towns by season 10, 10, 17 (control 0, 3, 14); 5 cohorts of townspeople die at the start of season 3 (Geirsvik, Brynjard, Sundfjord, Sundfjord (northern), Oastad); persons 100 → 94 (control 100).
- `riot.made` 2 / 0, `riot.put_down` 25 / 1, `petition.filed` 81 / 45, `migrate.refused` 50 / 20; `travel.moved` 55 / 53.
- no grain reaches the duchy: `requisition.taken` 0 / 1, `transfer.made` 0 / 0; `requisition.unlicensed` 93 / 102.
- the four wars and their marches go on as in the control.
- one other death, by a fight: `s2 d6 person.died[Felled] | causes: the act: Torvi Heljason fight Arne Himlensendt` (Torvi Heljason).

## A flood of identical grievances
Setup: `python harness/longrun.py 0 3 runs/GrievanceFlood GrievanceFlood` — before season 1 every living person is given the same six first-hand claims that Almud Almqvist (King and Duke of Valorsmark) forged, seized, razed, rioted and sabotaged.

**GrievanceFlood:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1766 | 0 | 100 | 4/4 | 3/2 | 9 | 1 | 6 | 0/15/8/4 | 2078 | 22/0 |
| 2 | 1593 | 0 | 100 | 0/4 | 2/3 | 10 | 5 | 7 | 3/13/14/4 | 1759 | 24/0 |
| 3 | 1559 | 0 | 100 | 0/4 | 2/4 | 11 | 3 | 7 | 15/4/16/4 | 1546 | 25/0 |

**seed 0 (control), same seasons:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2090 | 0 | 100 | 4/4 | 3/2 | 9 | 2 | 6 | 0/15/8/4 | 2078 | 28/0 |
| 2 | 2155 | 0 | 100 | 0/4 | 0/7 | 10 | 6 | 6 | 3/13/14/4 | 1765 | 45/0 |
| 3 | 1706 | 0 | 100 | 0/4 | 3/4 | 9 | 8 | 6 | 14/4/17/5 | 1573 | 29/1 |

What happened (counts over 3 seasons, flood / control):
- acts by others that name the King: `petition` 135 / 2, `tell` 113 / 59, `lie` 105 / 63, `open_case` 13 / 4, `conspire` 34 / 33, `challenge` 1 / 1, `forgive` 6 / 1.
- `petition.filed` 186 / 45; `case.opened` 3 / 3, `case.unauthorized` 19 / 6 (the cases brought are turned away for lack of authority).
- `plot.laid` 21 / 18, `riot.made` 0 / 0, `war.declared` 4 / 4: no rising, no new war, no trial of the King. `stance.moved` 18 / 8.
- fewer acts in all (1766, 1593, 1559 against 2090, 2155, 1706) and `tie.refused` 75 / 213.

## War declared and left to run (the four heads of faction take every war and army verb offered)
Setup: `python harness/longrun.py 0 3 runs/WarForced WarForced` — the King, the Duke of Varfell, the Duchess of Hafenmark and the Confessor take `declare`, `march` and the army verbs whenever offered; everyone else chooses as built.

**WarForced:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2801 | 0 | 100 | 9/7 | 3/4 | 11 | 1 | 6 | 0/15/8/4 | 2078 | 14/0 |
| 2 | 2408 | 0 | 100 | 1/7 | 4/6 | 11 | 3 | 6 | 5/12/13/4 | 1750 | 26/0 |
| 3 | 2071 | 0 | 100 | 1/8 | 7/3 | 16 | 6 | 6 | 9/3/20/5 | 1434 | 25/0 |

**seed 0 (control), same seasons:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2090 | 0 | 100 | 4/4 | 3/2 | 9 | 2 | 6 | 0/15/8/4 | 2078 | 28/0 |
| 2 | 2155 | 0 | 100 | 0/4 | 0/7 | 10 | 6 | 6 | 3/13/14/4 | 1765 | 45/0 |
| 3 | 1706 | 0 | 100 | 0/4 | 3/4 | 9 | 8 | 6 | 14/4/17/5 | 1573 | 29/1 |

What happened (3 seasons, forced / control):
- `war.declared` 11 / 4; `declare.refused` 68 / 7. At the end of season 3, 8 wars are live and the Church's three (on the Guilds, Altonia, Valorsmark) are over.
- `march.declared` 38 / 28, `march.refused` 74 / 38, `field.won` 11 / 4, `field.lost` 3 / 2, `field.unopposed` 13 / 13.
- `rung.seized` 6 / 6: more fighting did not take more places. Land by faction at the end: Varfell 16 (control 12), Altonia 2 (5), Hafenmark 12 (14), Church 4 (3), Valorsmark 18 (18).
- Deaths in three seasons: 0 / 0. Hunger is lower than control (starving 0, 5, 9 against 0, 3, 14); grain on public rungs a little lower.
- `surrender.refused` 38, `surrender.unauthorized` 27, `capture.refused` 13: nobody surrendered or was taken.
- No peace event of any kind; no ending.

## Great offices vacated
Setup: `python harness/longrun.py 0 4 runs/GreatOfficesVacated GreatOfficesVacated` — the Duke of Varfell (Magnus Vaynard) and the Confessor (Arne Himlensendt) killed in season 1, the Duchess of Hafenmark (Inge Baralta) in season 3.

**GreatOfficesVacated:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1963 | 2 | 98 | 6/6 | 2/3 | 9 | 4 | 21 | 0/15/6/4 | 2068 | 9/0 |
| 2 | 2127 | 0 | 98 | 0/6 | 0/3 | 8 | 5 | 21 | 5/12/13/4 | 1806 | 12/0 |
| 3 | 1612 | 1 | 97 | 0/5 | 0/3 | 7 | 6 | 34 | 13/4/15/5 | 1676 | 3/0 |
| 4 | 1788 | 1 | 96 | 0/5 | 1/3 | 7 | 6 | 34 | 25/0/9/5 | 1643 | 7/0 |

**seed 0 (control), same seasons:**

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2090 | 0 | 100 | 4/4 | 3/2 | 9 | 2 | 6 | 0/15/8/4 | 2078 | 28/0 |
| 2 | 2155 | 0 | 100 | 0/4 | 0/7 | 10 | 6 | 6 | 3/13/14/4 | 1765 | 45/0 |
| 3 | 1706 | 0 | 100 | 0/4 | 3/4 | 9 | 8 | 6 | 14/4/17/5 | 1573 | 29/1 |
| 4 | 1640 | 1 | 99 | 0/3 | 3/4 | 10 | 7 | 6 | 16/0/18/5 | 1552 | 29/0 |

What happened (from `python harness/probe_offices.py`):
- The Confessor's seat is held by Lenneth Almqvist (of the royal house) from season 1. The Duke of Varfell's seat and the Duchess of Hafenmark's are **held by nobody** to the end of the run: nobody claims either.
- Places lose their faction with their holder: at season 1 Varfell holds none (from 14); at season 3 Hafenmark drops from 14 to 2. Towns and provinces with no faction: 21 in seasons 1-2, 34 in seasons 3-4 (control 6).
- The other heads declare 6 wars in season 1 (control 4); 5 are still live at season 4 (Hafenmark's war on the Guilds ended after its Duchess died).
- Starving towns by season 0, 5, 13, 25 (control 0, 3, 14, 16). Persons 98, 98, 97, 96. No `succession.*` event in the run at all. No crash.

## Impossible states looked for
`python harness/invariants.py` scans every run's season-end state and acts.
- Negative stores, one office or place held twice, a person in two places, live ties to people who are gone, offices or land held by someone not in the world: **none found in any run**.
- The dead acting: one case. In DuchyStarved, Torvi Heljason is killed in a fight on day 6 of season 2; 12 more acts of theirs are formed on days 7 to 18 (commit, conspire, interview, forgive, surveil, oblige). The ones looked at were turned away as `act.ineligible` (`python harness/probe_dead.py`).
- Offices held by nobody in every season of a run: 1 to 5 per run; e.g. the Chief Parliamentary Clerk and the Military Jarl through the first 10 seasons of seed 0; the Duke of Varfell for the rest of the run in forced_rare and GreatOfficesVacated.
- Tracebacks: none from the engine in any long, stress, forced or seat run. The one in logs/KingDies_harnesserror.log is this harness's own mistake (a death written outside the MATTER step, refused by the engine as `[FORBIDDEN] (Person, exists) written during CALENDAR`), fixed and rerun. `knot` raises `Unspecified` when put through by hand (above).
- Hangs: no season hung. Two hand-built mass-battle scenarios (field and squad) ran past 300 s on a loaded machine and were stopped; a season takes 1.5 to 19 minutes.

## Sixteen seasons
Setup: `python harness/longrun.py 0 16 runs/seed0` — the realm as built, nobody seated (also the control above). Chronicles: chronicle_seed0.md (1-8), chronicle_seed0_part2.md (9-16).

| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2090 | 0 | 100 | 4/4 | 3/2 | 9 | 2 | 6 | 0/15/8/4 | 2078 | 28/0 |
| 2 | 2155 | 0 | 100 | 0/4 | 0/7 | 10 | 6 | 6 | 3/13/14/4 | 1765 | 45/0 |
| 3 | 1706 | 0 | 100 | 0/4 | 3/4 | 9 | 8 | 6 | 14/4/17/5 | 1573 | 29/1 |
| 4 | 1640 | 1 | 99 | 0/3 | 3/4 | 10 | 7 | 6 | 16/0/18/5 | 1552 | 29/0 |
| 5 | 1801 | 1 | 98 | 1/4 | 2/3 | 9 | 8 | 7 | 18/0/13/9 | 1691 | 26/1 |
| 6 | 1916 | 0 | 98 | 0/3 | 2/5 | 13 | 8 | 7 | 15/0/16/8 | 1693 | 18/0 |
| 7 | 1960 | 1 | 97 | 0/3 | 1/3 | 9 | 10 | 6 | 16/0/15/9 | 1538 | 25/0 |
| 8 | 1880 | 1 | 96 | 0/3 | 2/5 | 9 | 10 | 6 | 19/0/14/7 | 1425 | 24/0 |
| 9 | 1878 | 6 | 90 | 1/3 | 3/2 | 6 | 18 | 6 | 14/0/16/9 | 1473 | 18/0 |
| 10 | 1889 | 8 | 82 | 0/3 | 1/2 | 4 | 18 | 9 | 12/0/11/16 | 1432 | 9/1 |
| 11 | 1812 | 3 | 79 | 0/3 | 1/2 | 7 | 19 | 9 | 11/0/14/14 | 1298 | 10/0 |
| 12 | 1776 | 5 | 74 | 0/3 | 0/2 | 6 | 19 | 9 | 10/0/14/15 | 1246 | 15/0 |
| 13 | 1707 | 1 | 73 | 0/3 | 3/1 | 8 | 19 | 9 | 10/0/15/13 | 1065 | 10/0 |
| 14 | 1571 | 4 | 69 | 0/2 | 1/1 | 6 | 19 | 9 | 11/0/15/12 | 925 | 7/0 |
| 15 | 1722 | 7 | 62 | 0/2 | 3/1 | 6 | 19 | 9 | 6/0/11/21 | 950 | 10/0 |
| 16 | 1688 | 1 | 61 | 0/2 | 2/1 | 4 | 19 | 9 | 4/0/14/20 | 1015 | 9/0 |

What happened:
- Persons 100 → 61. The dead are mostly whole town populations (cohorts), from season 8; named people too (Kolbrun Thale, Maret Uln, Wilhelm Voss, Lisbeth Ehrenwall, Gustav Linder, Njal Torberg). Cause logged: `body.changed` (`python harness/probe_deaths.py`).
- Towns with empty stores: 4 → 9 (season 5) → 16 (season 10) → 21 (season 15) → 20.
- Offices with no holder: 2 → 8 → 10 → 18 (season 9) → 19 and it stays there: dead holders are not replaced.
- Grain on public rungs 2078 → 925-950.
- Activity goes on: 1,600 to 2,100 acts a season to the end; minutes per season rise from 2 to about 19 (the log and ledgers grow: 494,484 log entries at season 16).
- Wars: few new ones after season 1 (seasons 5 and 9); four of six have been let go by the end; no peace, no ending, no succession.
- No crash, no hang, no negative store.
