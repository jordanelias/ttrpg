# The runs, slice by slice

Regenerate (from /home/user/ttrpg/audit_data): `PYTHONHASHSEED=0 python harness/by_slice.py` (tables are computed from runs/; the direction notes are in harness/notes_by_slice.md).
Code: origin/claude/snapshot-sim-1798254000 at 99fcb21e. Slices, their verbs and their code are from ../audit_plan/map.py. (map.py itself reports `engine/season/data/days.py` and `engine/season/loop/post.py`, journeys and letters, as belonging to no slice.)

**Runs used.** Long (nobody seated, the realm as built): seed0 16 seasons, seed1 8 seasons, seed2 8 seasons, seed3 2 seasons; 34 season-runs, 14833 deliberations. Stress (see stress.md): KingDies 4 seasons, GreatOfficesVacated 4 seasons, StoresEmptied 3 seasons, DuchyStarved 3 seasons, WarForced 3 seasons, GrievanceFlood 3 seasons, NobodyActs 8 seasons. Forced (everyone takes only the named verbs whenever offered, else nothing): forced_rare 4 seasons, forced_army 3 seasons.

**Reading the tables.** *rows offered* = lines on people's choice sheets (one deliberation can hold many rows of a verb); *tried* = acts made; *done / partial / lost the roll / refused / no event* = what the log holds for each act. Acts written into the world at build (day 0, the armies' raising) are not counted. In a stress cell, `a/b` = tried / done-or-partial.

Event and write counts are attributed to the slice of the act's verb; an event with no act behind it goes by its kind's first word (table `KIND_SLICE` in harness/analyze.py).

## Food and goods

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| requisition | 16500 | 1811 | 788 | 21 | 7 | 28 | 732 | 0 |
| transfer | 7177 | 1012 | 316 | 11 | 2 | 53 | 250 | 0 |
| exchange | 21560 | 3221 | 172 | 3 | 2 | 41 | 126 | 0 |
| give | 37172 | 3688 | 255 | 28 | 9 | 90 | 127 | 1 |
| work | 514 | 384 | 57 | 9 | 7 | 30 | 11 | 0 |
| craft | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| requisition | 135/0 | 43/0 | 85/2 | 94/0 | 68/3 | 73/0 | 0/0 | 0/0 | 0/0 |
| transfer | 175/4 | 22/0 | 8/0 | 34/0 | 1/0 | 27/1 | 0/0 | 0/0 | 19/2 |
| exchange | 33/3 | 18/0 | 9/0 | 7/1 | 17/5 | 15/2 | 0/0 | 0/0 | 0/0 |
| give | 25/4 | 6/3 | 13/2 | 8/3 | 7/2 | 26/9 | 0/0 | 0/0 | 0/0 |
| work | 3/0 | 1/0 | 4/0 | 5/0 | 4/0 | 2/0 | 0/0 | 0/0 | 6/0 |
| craft | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |

### Events it produced, long runs

`stores.changed` 2732, `yield.taken` 992, `requisition.unlicensed` 678, `transfer.refused` 250, `hunger.began` 130, `exchange.refused` 126, `give.declined` 90, `hunger.ended` 68, `transfer.failed` 53, `give.refused` 50, `approach.refused` 42, `exchange.declined` 41, `requisition.refused` 31, `work.failed` 30, `record.given` 30, `act.ineligible` 30, `requisition.resisted` 28, `requisition.unauthorized` 23, `give.unlicensed` 15, `approach.lapsed` 14, `site.worked` 14, `requisition.taken` 13, `work.unavailable` 11, `record.protested` 9, `transfer.made` 6, `approach.deferred` 6, `exchange.made` 3, `rung.ceded` 3, `scar.taken` 2, `scar.healed` 1

### State it wrote, long runs (kind of thing . field, number of writes)

town.stores 2536, town.yield 992, territory.stores 127, other.until 84, duchy.stores 79, other.stores 29, paper.until 17, person.until 9, other.condition 8, person.scar 6, site.condition 6, building.stores 5, cohort.until 1

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (163 acts): Knowledge, rumour, records, secrets 51, Petitions, councils, law and courts 47, Places, buildings, health, migration 36, Offices, seats, succession 7, Argument and social contest 5, War and armies across a season 5, Time, turn order, world setup, ending 5, Orders, obedience, loyalty, unrest 3
- e.g. [seed0 s1] after conceal.failed from Joren Bergvall's conceal (season 1) → Dalla Virke give the challenge paper (terms Joren Bergvall, to [Joren Bergvall]) (to=Joren Bergvall) (lost roll)
- e.g. [seed0 s2] after matter.docketed about the petition paper (terms Niedersol, to [Torvi Heljason]) (season 2) → Björn Holdar give the challenge paper (terms Rikard Solberg, to [Rikard Solberg]) (to=Rikard Solberg) (refused)
- e.g. [seed0 s3] after site.built from Gerik Strand's build about the dwelling at the court at Valorsplatz, Tiefental (season 2) → Gerik Strand work the dwelling at the court at Valorsplatz (to=dwelling:works_dwelling_court) (done)

*Acts in another slice prompted by something from here* (1315 acts): Petitions, councils, law and courts 602, Knowledge, rumour, records, secrets 191, Orders, obedience, loyalty, unrest 169, War and armies across a season 165, Places, buildings, health, migration 81, Argument and social contest 70, Bonds, pledges, peace and factions 32, Offices, seats, succession 4
- e.g. [seed0 s1] after stores.changed about Gelbgrund (season 1) → Frieda Kessler convene Gelbgrund [as the guild leader] (done)
- e.g. [seed0 s1] after requisition.unlicensed from Lenneth Almqvist's requisition (season 1) → Wilhelm Voss lie Königsbrück (to=Nessa Grindvold, said={subject: Königsbrück, predicate: stores:grain, value: 39, confidence: 63}) (lost roll)
- e.g. [seed0 s3] after stores.changed about Geirsvik (season 3) → the people of Geirsvik riot Geirsvik (to=Geirsvik) (lost roll)

*Events here whose recorded cause is in another slice*: Places, buildings, health, migration 69, Knowledge, rumour, records, secrets 54, Petitions, councils, law and courts 49, Offices, seats, succession 8, War and armies across a season 6, Argument and social contest 5, Time, turn order, world setup, ending 5, Orders, obedience, loyalty, unrest 4
*Events elsewhere whose recorded cause is here*: Petitions, councils, law and courts 626, Places, buildings, health, migration 542, Knowledge, rumour, records, secrets 194, Orders, obedience, loyalty, unrest 169, War and armies across a season 165, Argument and social contest 70, Bonds, pledges, peace and factions 41, (other) 18

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `transfer.refused` 170/5, `exchange.refused` 29/9, `approach.refused` 8/1, `requisition.unlicensed` 125/131, `requisition.refused` 10/4, `stores.changed` 397/392, `give.declined` 8/4
- **GreatOfficesVacated** (4 seasons): `requisition.unlicensed` 31/131, `stores.changed` 379/392, `transfer.refused` 17/5, `exchange.refused` 17/9, `act.ineligible` 1/6, `requisition.unauthorized` 9/4, `transfer.failed` 5/1
- **StoresEmptied** (3 seasons): `stores.changed` 211/299, `requisition.unlicensed` 80/102, `hunger.began` 34/17, `yield.taken` 94/109, `hunger.ended` 11/2, `transfer.refused` 8/2, `act.ineligible` 2/6
- **DuchyStarved** (3 seasons): `stores.changed` 208/299, `yield.taken` 79/109, `transfer.refused` 31/2, `requisition.unlicensed` 93/102, `act.ineligible` 1/6, `exchange.declined` 0/3, `transfer.failed` 3/0
- **WarForced** (3 seasons): `requisition.unlicensed` 65/102, `stores.changed` 296/299, `act.ineligible` 8/6, `hunger.began` 19/17, `exchange.declined` 5/3, `work.failed` 1/3, `requisition.refused` 0/2
- **GrievanceFlood** (3 seasons): `requisition.unlicensed` 71/102, `transfer.refused` 17/2, `transfer.failed` 9/0, `give.declined` 9/4, `record.given` 5/1, `approach.refused` 5/1, `approach.deferred` 3/0
- **NobodyActs** (8 seasons): `requisition.unlicensed` 0/224, `stores.changed` 739/680, `transfer.refused` 0/35, `yield.taken` 281/247, `exchange.refused` 0/25, `requisition.refused` 0/9, `transfer.failed` 0/9

### Observed by direction

- **Top-down:** an office's demand for grain reaches a town as `requisition`; most are stopped before they reach it (`requisition.unlicensed`, the council-licence rule) and a few are `requisition.taken`. A giver's `give` of a province or a hearth moves who holds it (`rung.ceded`).
- **Bottom-up:** a town's stores changing (`stores.changed`, `hunger.began`) is one of the things that sets off acts above: councils convened, petitions, lies about how much grain there is, surrender attempts, riots (from season 4 on).
- **Vertical:** yields are taken up (`yield.taken`) without an act; grain held on public rungs in seed 0 by season: 2078, 1765, 1573, 1552, 1691, 1693, 1538. Grain inside households under the towns is nil for most towns in most seasons.
- **Lateral:** hunger feeds Petitions/councils, Knowledge (lies, forgeries about stores), Orders (riot), Places (migration).
- **Horizontal:** `hunger.began` by season 0, 5, 12, 15, 1, 4, 7; `hunger.ended` 0, 0, 2, 3, 4, 7, 4. With nobody acting at all it goes the same way (stress.md, NobodyActs).
- **Diagonal:** a famine in a town is what a cardinal, a clerk or a duchess answers with a requisition of one unit of grain (`amount=1`) as often as with a large one (see chronicles).
- **Under stress:** every store emptied: 28 towns starving at once, townspeople die in season 3; one duchy starved: no grain is sent in by anyone (0 transfers, 0 requisitions taken), the neighbouring result is riots put down and petitions.
- **Sixteen seasons (seed 0):** grain on public rungs 2078 falls to 925-950; towns with empty stores 4 to 20; town populations die from season 8 (persons 100 to 61).

## Places, buildings, health, migration

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| found | 52 | 52 | 13 | 4 | 2 | 7 | 0 | 0 |
| build | 102 | 102 | 23 | 7 | 3 | 13 | 0 | 0 |
| restore | 1999 | 1928 | 533 | 138 | 77 | 318 | 0 | 0 |
| raze | 4129 | 1067 | 72 | 8 | 2 | 25 | 37 | 0 |
| sabotage | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| migrate | 71590 | 7587 | 2269 | 211 | 172 | 907 | 979 | 0 |
| tend | 11132 | 6508 | 2062 | 111 | 51 | 771 | 1129 | 0 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| found | 4/0 | 5/1 | 6/1 | 5/0 | 4/0 | 4/0 | 0/0 | 0/0 | 0/0 |
| build | 11/0 | 6/2 | 7/0 | 8/1 | 7/1 | 7/1 | 0/0 | 0/0 | 0/0 |
| restore | 59/28 | 22/13 | 29/11 | 30/14 | 31/13 | 32/16 | 0/0 | 0/0 | 0/0 |
| raze | 16/2 | 14/4 | 8/1 | 8/1 | 13/1 | 8/1 | 0/0 | 0/0 | 0/0 |
| sabotage | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| migrate | 126/15 | 90/18 | 369/38 | 147/11 | 44/6 | 28/2 | 0/0 | 0/0 | 0/0 |
| tend | 77/17 | 107/27 | 340/12 | 162/11 | 95/31 | 59/16 | 0/0 | 0/0 | 0/0 |

### Events it produced, long runs

`condition.worn` 3304, `body.changed` 1721, `migrate.refused` 1165, `tend.refused` 994, `travel.set_out` 902, `tend.failed` 771, `travel.moved` 748, `condition.band_crossed` 453, `restore.failed` 318, `site.restored` 212, `residence.changed` 202, `body.tended` 158, `travel.blocked` 135, `approach.refused` 107, `scar.taken` 93, `card.drawn` 50, `scar.healed` 49, `raze.refused` 37, `approach.deferred` 28, `raze.resisted` 25, `build.failed` 13, `site.built` 10, `rung.razed` 8, `site.razed` 8, `found.failed` 7, `act.ineligible` 7, `rung.founded` 6, `card.spell` 6, `travel.turned_back` 5, `approach.lapsed` 4

### State it wrote, long runs (kind of thing . field, number of writes)

site.condition 3516, cohort.under_way 1818, person.body 980, cohort.body 899, cohort.scar 242, person.scar 68, person.under_way 39, town.card 29, town.stores 29, building.card 21, site.stores 20, town.exists 17, other.exists 16, territory.stores 10, territory.card 6

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (314 acts): Food and goods 81, Personal combat and duels 80, Petitions, councils, law and courts 58, Knowledge, rumour, records, secrets 42, War and armies across a season 18, Orders, obedience, loyalty, unrest 16, Argument and social contest 8, Bonds, pledges, peace and factions 6
- e.g. [seed0 s4] after stores.changed about Rendstad (season 4) → the people of Geirsvik migrate Rendstad (to=Rendstad) (lost roll)
- e.g. [seed0 s1] after body.changed from Dalla Virke's accept about Dalla Virke, Annika Feldhaus (season 1) → Annika Feldhaus tend Annika Feldhaus (to=Annika Feldhaus) (lost roll)
- e.g. [seed0 s3] after date.scheduled from Almud Almqvist's convene about d40c8957b9522733 (season 3) → Elske Almqvist tend Almud Almqvist (to=Almud Almqvist) (done)

*Acts in another slice prompted by something from here* (2396 acts): Knowledge, rumour, records, secrets 1090, Bonds, pledges, peace and factions 557, War and armies across a season 477, Petitions, councils, law and courts 123, Orders, obedience, loyalty, unrest 103, Food and goods 36, Argument and social contest 6, Offices, seats, succession 3
- e.g. [seed0 s1] after body.changed about Yrsa Vossen (season 1) → Arnlod Olafsson interview Yrsa Vossen (to=Yrsa Vossen) (refused)
- e.g. [seed0 s1] after body.changed about Yrsa Vossen (season 1) → Yrsa Vossen utter Yrsa Vossen (to=Yrsa Vossen, mood=HOLDS, said={subject: Yrsa Vossen, predicate: tenure.closed, value: True, confidence: 100}) (done)
- e.g. [seed0 s1] after body.changed about Yrsa Vossen (season 1) → Yrsa Vossen train Yrsa Vossen (to=Yrsa Vossen, kind=argue) (lost roll)

*Events here whose recorded cause is in another slice*: Food and goods 542, Personal combat and duels 248, Petitions, councils, law and courts 58, Knowledge, rumour, records, secrets 42, War and armies across a season 18, Orders, obedience, loyalty, unrest 16, Argument and social contest 8, Bonds, pledges, peace and factions 6
*Events elsewhere whose recorded cause is here*: Knowledge, rumour, records, secrets 1132, Bonds, pledges, peace and factions 566, War and armies across a season 477, Petitions, councils, law and courts 124, Orders, obedience, loyalty, unrest 103, Food and goods 69, Offices, seats, succession 56, Argument and social contest 6

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `tend.failed` 39/73, `body.changed` 114/139, `travel.set_out` 36/53, `travel.moved` 29/43, `travel.blocked` 20/7, `site.restored` 26/16, `condition.band_crossed` 24/33
- **GreatOfficesVacated** (4 seasons): `body.changed` 112/139, `migrate.refused` 46/69, `restore.failed` 9/28, `travel.moved` 25/43, `travel.set_out` 38/53, `condition.band_crossed` 21/33, `body.tended` 24/15
- **StoresEmptied** (3 seasons): `tend.refused` 266/2, `body.changed` 235/78, `migrate.refused` 152/20, `travel.blocked` 123/6, `condition.band_crossed` 115/20, `travel.set_out` 86/16, `travel.moved` 75/13
- **DuchyStarved** (3 seasons): `tend.refused` 109/2, `condition.worn` 221/293, `travel.blocked` 71/6, `body.changed` 135/78, `condition.band_crossed` 60/20, `migrate.refused` 50/20, `travel.set_out` 23/16
- **WarForced** (3 seasons): `body.tended` 27/9, `body.changed` 94/78, `tend.failed` 55/43, `tend.refused` 6/2, `travel.moved` 9/13, `travel.set_out` 12/16, `act.ineligible` 4/0
- **GrievanceFlood** (3 seasons): `migrate.refused` 5/20, `travel.blocked` 18/6, `travel.set_out` 5/16, `travel.moved` 4/13, `site.restored` 16/10, `tend.failed` 37/43, `restore.failed` 16/21
- **NobodyActs** (8 seasons): `migrate.refused` 0/424, `tend.refused` 0/274, `travel.set_out` 0/222, `tend.failed` 0/211, `travel.moved` 0/180, `restore.failed` 0/78, `body.changed` 410/483

### Observed by direction

- **Top-down:** an officeholder can raze a town (`rung.razed`; in seed 0 Lisbeth Ehrenwall razed Goldenfurt on day 3 of season 1) or order works founded; `raze.resisted` is the losing side of the same draw.
- **Bottom-up:** bodies wearing down (`body.changed` 15, 38, 43, 65, 87, 108, 88 by season) and buildings wearing (`condition.worn` about 98 a season) prompt tending, mending, moving away.
- **Vertical:** `migrate` moves households between towns and is mostly refused (`migrate.refused`); a founded hearth becomes a new holding that can later be given and given back.
- **Lateral:** the largest single feeder of other slices: being hurt prompts interviews, utterances, training.
- **Horizontal:** mean building condition 941, 934, 932, 927, 924, 916, 909 of 1000; wear accumulates faster than `restore` repairs it. Razed towns do not come back in any run.
- **Diagonal:** nothing observed of a building's state reaching a war or a court, beyond the prompts counted above.
- **Under stress:** a starved duchy: `migrate.refused` 50 against 20 in the control; deaths of whole town cohorts by wasting.

## Offices, seats, succession

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| confer | 13024 | 257 | 289 | 62 | 24 | 40 | 163 | 0 |
| revoke | 5733 | 553 | 167 | 17 | 14 | 55 | 81 | 0 |
| establish | 529 | 176 | 117 | 31 | 14 | 39 | 33 | 0 |
| release | 29814 | 6614 | 1062 | 1058 | 0 | 0 | 4 | 0 |
| oblige | 26062 | 4002 | 1977 | 129 | 69 | 992 | 787 | 0 |
| succeed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| confer | 14/6 | 22/12 | 47/22 | 66/20 | 75/13 | 37/17 | 0/0 | 0/0 | 0/0 |
| revoke | 15/2 | 21/2 | 29/8 | 32/9 | 29/8 | 21/7 | 0/0 | 0/0 | 0/0 |
| establish | 16/3 | 23/8 | 34/13 | 34/10 | 27/10 | 29/9 | 0/0 | 0/0 | 0/0 |
| release | 155/155 | 124/124 | 95/95 | 88/88 | 85/84 | 95/95 | 0/0 | 0/0 | 0/0 |
| oblige | 273/38 | 293/75 | 306/31 | 249/37 | 251/37 | 270/34 | 0/0 | 0/0 | 0/0 |
| succeed | 1/1 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 1/1 | 0/0 |

### Events it produced, long runs

`tenure.closed` 1102, `duty.declined` 992, `commitment.ended` 823, `duty.own_seat` 273, `scar.taken` 272, `duty.no_seat` 189, `duty.banned` 134, `confer.held` 124, `duty.already` 115, `duty.lapsed` 110, `scar.healed` 109, `duty.taken` 104, `tenure.opened` 86, `revoke.unauthorized` 81, `duty.probation` 69, `revocation.resisted` 55, `person.died` 47, `office.established` 45, `approach.deferred` 44, `appointment.resisted` 40, `office.unrecognised` 39, `approach.refused` 39, `act.ineligible` 37, `establish.no_office` 33, `confer.banned` 29, `approach.lapsed` 7, `release.refused` 2, `confer.across_chains` 2, `confer.unauthorized` 1

### State it wrote, long runs (kind of thing . field, number of writes)

other.until 1606, cohort.scar 1583, person.scar 1469, tie.until 610, other.since 173, office.exists 58, cohort.exists 39, person.exists 8

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (636 acts): Bonds, pledges, peace and factions 362, Knowledge, rumour, records, secrets 201, Petitions, councils, law and courts 21, Time, turn order, world setup, ending 18, Argument and social contest 11, War and armies across a season 7, Orders, obedience, loyalty, unrest 7, Food and goods 4
- e.g. [seed0 s2] after proposition.uttered from Torben Almqvist's utter about the HOLDS word 'Gustav Linder tenure.opened 1' (season 1) → Edeyja release the HOLDS word 'Gustav Linder tenure.opened 1' (done)
- e.g. [seed0 s1] after cover.assumed from Edeyja's conceal about the cover paper (terms Edeyja) (season 1) → Edeyja release the cover paper (terms Edeyja) (done)
- e.g. [seed0 s4] after date.scheduled from Arne Himlensendt's convene about d787dc5aa245da99 (season 4) → Magnus Klapp release Church Of Solmund (done)

*Acts in another slice prompted by something from here* (925 acts): Knowledge, rumour, records, secrets 560, Bonds, pledges, peace and factions 235, Orders, obedience, loyalty, unrest 70, War and armies across a season 38, Food and goods 7, Petitions, councils, law and courts 6, Places, buildings, health, migration 5, Argument and social contest 4
- e.g. [seed0 s1] after duty.declined from Joren Bergvall's oblige (season 1) → Joren Bergvall conceal the guildhall at Goldenfurt (to=the guildhall at Goldenfurt) (lost roll)
- e.g. [seed0 s1] after commitment.ended from Björn Holdar's release about Björn Holdar's pledge to the OUGHT word 'Askeheim province Varfell holds the Southernmost dominion -- Askeheim, the region the two gates open on Varfell' (season 1) → Magnus Vaynard utter Sigurdshelm province (to=Sigurdshelm province, mood=HOLDS, said={subject: Sigurdshelm province, predicate: held_by, value: Magnus Vaynard, co…) (partial)
- e.g. [seed0 s1] after commitment.ended from Björn Holdar's release about Björn Holdar's pledge to the OUGHT word 'Askeheim province Varfell holds the Southernmost dominion -- Askeheim, the region the two gates open on Varfell' (season 1) → Magnus Vaynard dispatch Björn Holdar [as the Duke of Varfell] (done)

*Events here whose recorded cause is in another slice*: Bonds, pledges, peace and factions 714, Knowledge, rumour, records, secrets 218, Places, buildings, health, migration 56, Petitions, councils, law and courts 37, Time, turn order, world setup, ending 19, Argument and social contest 16, War and armies across a season 12, Orders, obedience, loyalty, unrest 10
*Events elsewhere whose recorded cause is here*: Knowledge, rumour, records, secrets 561, Bonds, pledges, peace and factions 258, Orders, obedience, loyalty, unrest 70, War and armies across a season 39, Petitions, councils, law and courts 17, Food and goods 8, Argument and social contest 5, Places, buildings, health, migration 5

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `duty.declined` 118/179, `commitment.ended` 133/108, `tenure.opened` 6/23, `confer.held` 3/19, `duty.banned` 3/19, `duty.already` 23/8, `appointment.resisted` 1/14
- **GreatOfficesVacated** (4 seasons): `duty.declined` 120/179, `act.ineligible` 52/17, `duty.banned` 0/19, `tenure.closed` 126/143, `confer.held` 4/19, `commitment.ended` 95/108, `tenure.opened` 12/23
- **StoresEmptied** (3 seasons): `duty.declined` 182/158, `act.ineligible` 0/17, `person.died` 9/0, `tenure.closed` 105/113, `duty.already` 11/6, `duty.probation` 16/12, `duty.own_seat` 38/34
- **DuchyStarved** (3 seasons): `confer.held` 35/14, `tenure.closed` 94/113, `commitment.ended` 74/89, `duty.declined` 146/158, `duty.own_seat` 27/34, `appointment.resisted` 5/12, `act.ineligible` 11/17
- **WarForced** (3 seasons): `confer.held` 55/14, `tenure.closed` 94/113, `commitment.ended` 75/89, `appointment.resisted` 1/12, `duty.own_seat` 26/34, `duty.declined` 151/158, `office.established` 6/13
- **GrievanceFlood** (3 seasons): `commitment.ended` 74/89, `tenure.closed` 99/113, `act.ineligible` 7/17, `appointment.resisted` 3/12, `duty.already` 13/6, `duty.no_seat` 6/13, `duty.probation` 17/12
- **NobodyActs** (8 seasons): `tenure.closed` 0/246, `duty.declined` 0/236, `commitment.ended` 0/183, `scar.taken` 0/67, `duty.own_seat` 0/57, `confer.held` 0/46, `duty.banned` 0/38

### Observed by direction

- **Top-down:** the King and dukes `establish` lordships (mostly in seasons 1 and 2: 5, 5, 3, 1, 0, 0, 0), `confer` and `revoke`; many are resisted (`appointment.resisted`, `revocation.resisted`). `confer.held` recurs against seats already held.
- **Bottom-up:** subjects decline duties (`duty.declined`, by far the commonest event of the slice) and drop pledges (`release` always succeeds when tried).
- **Vertical:** `succeed` fired only when a seat was vacated by a death (KingDies, forced runs); the new holder's followers take a "succession scar".
- **Lateral:** releases and declined duties feed Knowledge and Bonds.
- **Horizontal:** some offices are empty in every season of a run (see stress.md, invariants); vacancies from deaths are not filled unless someone happens to `confer`.
- **Diagonal:** a revocation in the Crown's chain setting off a gathering or a riot elsewhere: nothing observed.
- **Under stress:** King killed: claimed by Lenneth on day 56; Duke of Varfell and Duchess of Hafenmark killed: never claimed, their faction's places drop to no faction (stress.md).
- **Sixteen seasons (seed 0):** offices with no holder 2, 6, 8, 7, 8, 8, 10, 10, 18, 18, then 19 to the end: the dead are not replaced.

## Petitions, councils, law and courts

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| petition | 5479 | 2842 | 756 | 756 | 0 | 0 | 0 | 0 |
| carry | 22746 | 3104 | 177 | 4 | 2 | 27 | 144 | 0 |
| convene | 90143 | 1800 | 348 | 241 | 0 | 0 | 107 | 0 |
| open_case | 3747 | 1191 | 148 | 12 | 0 | 0 | 136 | 0 |
| determine | 993 | 162 | 187 | 36 | 14 | 45 | 92 | 0 |
| examine | 16065 | 6620 | 885 | 205 | 56 | 221 | 403 | 0 |
| arrest | 4 | 4 | 3 | 0 | 0 | 0 | 3 | 0 |
| pardon | 1195 | 305 | 0 | 0 | 0 | 0 | 0 | 0 |
| construe | 2170 | 780 | 486 | 9 | 0 | 1 | 476 | 0 |
| warrant | 3779 | 182 | 142 | 5 | 2 | 12 | 123 | 0 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| petition | 95/95 | 59/59 | 145/145 | 81/81 | 57/57 | 187/187 | 0/0 | 0/0 | 0/0 |
| carry | 13/1 | 3/0 | 8/1 | 16/1 | 2/1 | 72/2 | 0/0 | 0/0 | 0/0 |
| convene | 37/28 | 54/21 | 25/21 | 25/21 | 21/13 | 26/26 | 0/0 | 0/0 | 0/0 |
| open_case | 25/5 | 16/1 | 16/7 | 28/8 | 5/4 | 26/3 | 0/0 | 0/0 | 0/0 |
| determine | 9/2 | 8/2 | 13/2 | 13/3 | 3/1 | 18/8 | 0/0 | 0/0 | 0/0 |
| examine | 79/23 | 65/7 | 84/14 | 66/8 | 48/17 | 80/25 | 0/0 | 0/0 | 0/0 |
| arrest | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| pardon | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| construe | 32/6 | 100/0 | 108/2 | 99/1 | 193/1 | 40/0 | 0/0 | 0/0 | 0/0 |
| warrant | 2/0 | 2/1 | 21/3 | 21/2 | 8/0 | 27/0 | 0/0 | 0/0 | 0/0 |

### Events it produced, long runs

`petition.filed` 752, `construal.impossible` 476, `inquiry.refused` 403, `docket.formed` 349, `finding.made` 260, `date.scheduled` 241, `date.fired` 237, `finding.none` 221, `matter.docketed` 166, `carry.refused` 144, `warrant.refused` 123, `convene.refused` 107, `matter.lapsed` 106, `determine.refused` 101, `determine.declared` 93, `case.unauthorized` 71, `case.refused` 65, `scar.healed` 55, `scar.taken` 51, `matter.dismissed` 45, `matter.determined` 37, `matter.voided` 32, `pursuit.moved` 30, `carry.failed` 27, `act.ineligible` 17, `case.opened` 12, `warrant.ignored` 12, `duty.lapsed` 8, `warrant.issued` 7, `petition.carried` 5

### State it wrote, long runs (kind of thing . field, number of writes)

paper.exists 783, person.scar 380, other.due_at 241, territory.matter 231, paper.matter 166, territory.fired 139, cohort.scar 133, duchy.matter 116, paper.stages 77, realm.matter 62, duchy.fired 54, town.matter 41, paper.due_at 39, paper.since 35, person.since 30, other.since 26, town.fired 23, realm.fired 20, other.exists 12, other.until 8

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (1302 acts): Food and goods 602, Orders, obedience, loyalty, unrest 494, Places, buildings, health, migration 123, Personal combat and duels 35, Knowledge, rumour, records, secrets 14, War and armies across a season 12, Argument and social contest 9, Bonds, pledges, peace and factions 7
- e.g. [seed0 s1] after stores.changed about Gelbgrund (season 1) → Frieda Kessler convene Gelbgrund [as the guild leader] (done)
- e.g. [seed0 s1] after order.given from Almud Almqvist's dispatch about the dispensation paper (terms Kolbrun Thale, to [Kolbrun Thale]) (season 1) → Kolbrun Thale construe the dispensation paper (terms Kolbrun Thale, to [Kolbrun Thale]) (to=the dispensation paper (terms Kolbrun Thale, to [Kolbrun Thale])) (refused)
- e.g. [seed0 s1] after body.changed about Orm (season 1) → Orm examine Orm (to=Orm) (refused)

*Acts in another slice prompted by something from here* (3801 acts): Knowledge, rumour, records, secrets 2235, Argument and social contest 928, Bonds, pledges, peace and factions 228, Orders, obedience, loyalty, unrest 173, War and armies across a season 90, Places, buildings, health, migration 58, Food and goods 47, Personal combat and duels 21
- e.g. [seed0 s1] after petition.filed from Kolbrun Thale's petition about the petition paper (terms Lisbeth Ehrenwall, to [Almud Almqvist]) (season 1) → Halvar Brandt research the petition paper (terms Lisbeth Ehrenwall, to [Almud Almqvist]) (to=the petition paper (terms Lisbeth Ehrenwall, to [Almud Almqvist])) (lost roll)
- e.g. [seed0 s2] after date.scheduled from Arne Himlensendt's convene about 604b731474248d36 (season 2) → Aldric Tormann move Himmelenger province (to=Himmelenger province) (refused)
- e.g. [seed0 s2] after matter.docketed about the petition paper (terms Niedersol, to [Torvi Heljason]) (season 2) → Uta Falkenrath tie Inge Baralta (to=Inge Baralta, said={subject: Inge Baralta, predicate: tenure.opened, value: 1, confidence: 85}) (refused)

*Events here whose recorded cause is in another slice*: Food and goods 626, Orders, obedience, loyalty, unrest 504, Places, buildings, health, migration 124, Knowledge, rumour, records, secrets 65, Personal combat and duels 36, Argument and social contest 19, Offices, seats, succession 17, Bonds, pledges, peace and factions 15
*Events elsewhere whose recorded cause is here*: Knowledge, rumour, records, secrets 2240, Argument and social contest 934, Time, turn order, world setup, ending 783, Bonds, pledges, peace and factions 244, Orders, obedience, loyalty, unrest 173, War and armies across a season 90, Places, buildings, health, migration 58, Food and goods 49

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `construal.impossible` 26/137, `inquiry.refused` 36/64, `petition.filed` 94/67, `finding.made` 23/7, `docket.formed` 31/46, `warrant.refused` 2/9, `case.refused` 7/0
- **GreatOfficesVacated** (4 seasons): `construal.impossible` 100/137, `convene.refused` 33/5, `docket.formed` 28/46, `finding.none` 8/22, `inquiry.refused` 50/64, `date.fired` 19/31, `date.scheduled` 21/32
- **StoresEmptied** (3 seasons): `petition.filed` 145/45, `inquiry.refused` 61/31, `construal.impossible` 105/119, `finding.made` 14/4, `finding.none` 9/16, `warrant.refused` 16/9, `date.fired` 19/25
- **DuchyStarved** (3 seasons): `petition.filed` 81/45, `construal.impossible` 98/119, `inquiry.refused` 41/31, `carry.failed` 10/0, `case.unauthorized` 15/6, `warrant.refused` 16/9, `date.fired` 20/25
- **WarForced** (3 seasons): `construal.impossible` 192/119, `docket.formed` 13/34, `date.fired` 12/25, `date.scheduled` 12/25, `finding.made` 15/4, `inquiry.refused` 21/31, `petition.filed` 55/45
- **GrievanceFlood** (3 seasons): `petition.filed` 186/45, `construal.impossible` 40/119, `carry.refused` 64/2, `finding.made` 23/4, `warrant.refused` 27/9, `case.unauthorized` 19/6, `determine.declared` 12/4
- **NobodyActs** (8 seasons): `petition.filed` 0/181, `construal.impossible` 0/176, `inquiry.refused` 0/128, `docket.formed` 0/88, `date.fired` 0/56, `date.scheduled` 0/56, `finding.none` 0/55

### Observed by direction

- **Top-down:** `convene` sets a date; on the date, matters can be `determine`d by the seat that sits. Determinations are rare (seed 0 by season: 0, 2, 0, 0, 3, 0, 0).
- **Bottom-up:** petitions are cheap and always succeed (`petition.filed` 16, 19, 10, 22, 29, 53, 17); few become a decision. `matter.carried` (speakers advancing a petition) grows 0, 0, 3, 4, 8, 10, 14.
- **Vertical:** petition → docket → sitting → determination paper; the chain completes for a handful per run. Arrest → custody → interrogation → pardon never starts in play (no arrest succeeds).
- **Lateral:** Orders and Food are what most often bring a person to this slice (construing an order, petitioning about stores).
- **Horizontal:** a docketed petition is spoken for season after season (the same paper, the same few speakers: see the `matter.carried` lines).
- **Diagonal:** `open_case` is almost always refused (66 of 73): a wrong a person has seen rarely becomes a case.
- **Under stress:** a flood of grievances: petitions against the King 135 against 2; cases brought against him are turned away for lack of authority; nothing decides them.

## Orders, obedience, loyalty, unrest

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| dispatch | 1556 | 344 | 255 | 219 | 0 | 0 | 36 | 0 |
| issue | 284405 | 742 | 833 | 195 | 76 | 339 | 223 | 0 |
| comply | 3194 | 1166 | 1107 | 425 | 138 | 544 | 0 | 0 |
| evade / defy | 3194 | 1166 | 302 | 90 | 36 | 176 | 0 | 0 |
| riot | 1216 | 1216 | 212 | 14 | 15 | 183 | 0 | 0 |
| conspire | 69312 | 4018 | 3335 | 127 | 54 | 698 | 2418 | 38 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| dispatch | 19/18 | 37/31 | 49/48 | 48/44 | 30/24 | 39/39 | 0/0 | 0/0 | 0/0 |
| issue | 60/7 | 153/51 | 128/35 | 168/61 | 371/155 | 95/20 | 0/0 | 0/0 | 0/0 |
| comply | 60/29 | 283/156 | 204/98 | 214/84 | 595/354 | 106/45 | 0/0 | 0/0 | 0/0 |
| evade / defy | 9/3 | 52/15 | 54/28 | 86/28 | 97/45 | 35/12 | 0/0 | 0/0 | 0/0 |
| riot | 2/1 | 7/3 | 92/14 | 30/5 | 3/0 | 1/0 | 0/0 | 16/2 | 0/0 |
| conspire | 563/87 | 401/22 | 445/21 | 480/37 | 352/29 | 342/27 | 0/0 | 0/0 | 0/0 |

### Events it produced, long runs

`plot.refused` 1450, `approach.refused` 717, `plot.declined` 698, `compliance.failed` 544, `compliance.given` 399, `dispensation.ignored` 339, `issue.refused` 223, `dispensation.issued` 217, `order.given` 214, `riot.put_down` 179, `defiance.failed` 176, `approach.deferred` 170, `scar.healed` 149, `compliance.deferred` 144, `act.ineligible` 127, `compliance.withheld` 124, `scar.taken` 123, `travel.ordered` 121, `travel.moved` 118, `approach.lapsed` 93, `plot.laid` 91, `duty.lapsed` 61, `plot.joined` 44, `dispatch.refused` 36, `riot.made` 29, `riot.refused` 4

### State it wrote, long runs (kind of thing . field, number of writes)

paper.exists 770, cohort.scar 765, person.scar 680, other.since 317, person.under_way 292, cohort.body 177, other.under_way 74, cohort.under_way 68, other.until 61, site.condition 14, person.body 2

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (962 acts): Bonds, pledges, peace and factions 322, Petitions, councils, law and courts 173, Food and goods 169, Places, buildings, health, migration 103, Offices, seats, succession 70, Knowledge, rumour, records, secrets 65, Argument and social contest 35, War and armies across a season 18
- e.g. [seed0 s1] after tie.refused from Halvar Brandt's tie (season 1) → Kolbrun Thale conspire Almud Almqvist (to=Theodor Kreutz) (refused)
- e.g. [seed0 s3] after matter.docketed about the petition paper (terms Gransol, to [Uta Falkenrath]) (season 3) → Torvi Heljason conspire Gustav Linder (to=Uta Falkenrath) (refused)
- e.g. [seed0 s3] after stores.changed about Geirsvik (season 3) → the people of Geirsvik riot Geirsvik (to=Geirsvik) (lost roll)

*Acts in another slice prompted by something from here* (1610 acts): Knowledge, rumour, records, secrets 922, Petitions, councils, law and courts 494, Bonds, pledges, peace and factions 133, War and armies across a season 30, Places, buildings, health, migration 16, Offices, seats, succession 7, Argument and social contest 5, Food and goods 3
- e.g. [seed0 s1] after dispensation.ignored from Almud Almqvist's issue about the dispensation paper (terms Valorsmark, to [Magnus Vaynard]) (season 1) → Torben Almqvist tell Almud Almqvist (to=Almud Almqvist, said={subject: Almud Almqvist, predicate: bond.refused, value: True, confidence: 1…) (refused)
- e.g. [seed0 s1] after order.given from Almud Almqvist's dispatch about the dispensation paper (terms Kolbrun Thale, to [Kolbrun Thale]) (season 1) → Kolbrun Thale construe the dispensation paper (terms Kolbrun Thale, to [Kolbrun Thale]) (to=the dispensation paper (terms Kolbrun Thale, to [Kolbrun Thale])) (refused)
- e.g. [seed0 s1] after order.given from Magnus Vaynard's dispatch about the dispensation paper (terms Ingrid Stenskald, to [Ingrid Stenskald]) (season 1) → Maret Uln forgive Magnus Vaynard (to=Magnus Vaynard) (lost roll)

*Events here whose recorded cause is in another slice*: Bonds, pledges, peace and factions 322, Petitions, councils, law and courts 173, Food and goods 169, Places, buildings, health, migration 103, Offices, seats, succession 70, Knowledge, rumour, records, secrets 65, Argument and social contest 35, War and armies across a season 18
*Events elsewhere whose recorded cause is here*: Knowledge, rumour, records, secrets 931, Time, turn order, world setup, ending 648, Petitions, councils, law and courts 504, Bonds, pledges, peace and factions 158, War and armies across a season 30, Places, buildings, health, migration 16, Offices, seats, succession 10, Argument and social contest 5

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `compliance.failed` 31/119, `compliance.given` 16/71, `defiance.failed` 6/52, `dispensation.ignored` 11/56, `plot.declined` 158/116, `dispensation.issued` 7/43, `order.given` 18/46
- **GreatOfficesVacated** (4 seasons): `approach.refused` 49/98, `act.ineligible` 2/47, `dispensation.ignored` 96/56, `plot.refused` 165/126, `approach.deferred` 8/39, `compliance.deferred` 64/34, `issue.refused` 6/29
- **StoresEmptied** (3 seasons): `plot.refused` 187/108, `riot.put_down` 78/1, `approach.refused` 113/67, `act.ineligible` 4/46, `defiance.failed` 26/43, `dispensation.ignored` 71/54, `riot.made` 14/0
- **DuchyStarved** (3 seasons): `plot.refused` 200/108, `act.ineligible` 9/46, `plot.declined` 120/89, `compliance.failed` 130/101, `dispensation.ignored` 80/54, `riot.put_down` 25/1, `dispensation.issued` 61/39
- **WarForced** (3 seasons): `dispensation.ignored` 201/54, `compliance.given` 202/58, `compliance.failed` 241/101, `dispensation.issued` 155/39, `compliance.deferred` 129/27, `order.given` 23/43, `compliance.withheld` 37/21
- **GrievanceFlood** (3 seasons): `approach.refused` 109/67, `compliance.failed` 61/101, `act.ineligible` 6/46, `compliance.given` 26/58, `issue.refused` 45/19, `dispensation.ignored` 30/54, `defiance.failed` 23/43
- **NobodyActs** (8 seasons): `plot.refused` 0/350, `approach.refused` 0/195, `plot.declined` 0/176, `compliance.failed` 0/154, `compliance.given` 0/97, `dispensation.ignored` 0/73, `riot.put_down` 0/62

### Observed by direction

- **Top-down:** `dispatch` and `issue` send orders; the addressee reads them after the road days (premises.md P12) and complies, fails, defers, withholds, defies or ignores (`dispensation.ignored`).
- **Bottom-up:** `conspire` is tried very often and mostly refused or declined; `riot` appears late and is put down (riot.put_down 0, 0, 1, 3, 8, 16, 20 against riot.made 0, 0, 0, 1, 0, 4, 3: in the later seasons most "put down" lines are answers to riots that failed).
- **Vertical:** order given → journey → compliance; the orderer learns of it by report (`tell`/`lie` prompted by `dispensation.ignored`).
- **Lateral:** orders are a main source of Petition/court acts (`construe`, which is refused as impossible 421 of 431 times).
- **Horizontal:** `dispensation.ignored` 18, 35, 1, 2, 4, 2, 8 and `plot.laid` 7, 7, 4, 2, 1, 1, 1: plotting and order-ignoring die away after the first two seasons.
- **Diagonal:** hunger low in a town reaching a plot against the King: nothing observed as a logged chain.
- **Under stress:** a starved duchy: riot.put_down 25 against 1. A universal grievance against the King: no rising (riot.made 0, plots as usual).

## Bonds, pledges, peace and factions

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| tie | 25365 | 5137 | 1533 | 45 | 15 | 178 | 1295 | 0 |
| knot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| covenant | 6471222 | 2528 | 2054 | 505 | 228 | 865 | 454 | 2 |
| commit | 102928 | 6960 | 2215 | 763 | 250 | 670 | 532 | 0 |
| forgive | 2508 | 2476 | 208 | 47 | 24 | 137 | 0 | 0 |
| retain | 6637 | 529 | 180 | 2 | 0 | 8 | 170 | 0 |
| utter | 3621 | 3342 | 890 | 375 | 114 | 393 | 8 | 0 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| tie | 284/19 | 277/21 | 219/4 | 225/13 | 268/16 | 101/5 | 0/0 | 0/0 | 0/0 |
| knot | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| covenant | 285/95 | 343/121 | 288/91 | 233/56 | 255/91 | 208/58 | 0/0 | 0/0 | 0/0 |
| commit | 371/169 | 281/134 | 232/89 | 226/109 | 244/119 | 237/91 | 0/0 | 0/0 | 0/0 |
| forgive | 43/18 | 32/18 | 27/11 | 26/9 | 23/7 | 35/19 | 0/0 | 0/0 | 0/0 |
| retain | 6/0 | 30/0 | 26/0 | 22/0 | 27/0 | 14/0 | 0/0 | 0/0 | 0/0 |
| utter | 134/77 | 130/81 | 102/54 | 85/45 | 103/43 | 120/70 | 0/0 | 0/0 | 0/0 |

### Events it produced, long runs

`tie.refused` 1101, `commitment.made` 910, `proposition.uttered` 872, `covenant.failed` 865, `covenant.offered` 720, `commitment.failed` 670, `commitment.refused` 532, `scar.taken` 298, `approach.refused` 277, `scar.healed` 247, `approach.deferred` 238, `proposition.believed` 202, `bond.refused` 178, `retain.refused` 169, `act.ineligible` 151, `forgive.failed` 137, `covenant.refused` 127, `stance.moved` 69, `bond.formed` 39, `approach.lapsed` 23, `utter.refused` 8, `retain.declined` 8

### State it wrote, long runs (kind of thing . field, number of writes)

proposition.exists 1074, other.since 949, paper.exists 720, person.scar 685, cohort.scar 291, other.exists 98, person.stance 69

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (1877 acts): Places, buildings, health, migration 557, Knowledge, rumour, records, secrets 344, Offices, seats, succession 235, Petitions, councils, law and courts 228, Argument and social contest 150, Orders, obedience, loyalty, unrest 133, Personal combat and duels 94, War and armies across a season 76
- e.g. [seed0 s1] after body.changed about Yrsa Vossen (season 1) → Yrsa Vossen utter Yrsa Vossen (to=Yrsa Vossen, mood=HOLDS, said={subject: Yrsa Vossen, predicate: tenure.closed, value: True, confidence: 100}) (done)
- e.g. [seed0 s1] after interview.declined from Joren Bergvall's interview (season 1) → Dalla Virke utter the guildhall at Goldenfurt (to=the guildhall at Goldenfurt, mood=HOLDS, said={subject: the guildhall at Goldenfurt, predicate: held_by, value: Almud Almqv…) (lost roll)
- e.g. [seed0 s1] after commitment.ended from Björn Holdar's release about Björn Holdar's pledge to the OUGHT word 'Askeheim province Varfell holds the Southernmost dominion -- Askeheim, the region the two gates open on Varfell' (season 1) → Magnus Vaynard utter Sigurdshelm province (to=Sigurdshelm province, mood=HOLDS, said={subject: Sigurdshelm province, predicate: held_by, value: Magnus Vaynard, co…) (partial)

*Acts in another slice prompted by something from here* (2728 acts): Argument and social contest 1350, Knowledge, rumour, records, secrets 565, Offices, seats, succession 362, Orders, obedience, loyalty, unrest 322, War and armies across a season 111, Petitions, councils, law and courts 7, Places, buildings, health, migration 6, Food and goods 3
- e.g. [seed0 s1] after proposition.uttered from Kolbrun Thale's utter about the HOLDS word 'Valorsmark proposition.uttered 1' (season 1) → Halvar Brandt argue the HOLDS word 'Valorsmark proposition.uttered 1' (to=Kolbrun Thale) (refused)
- e.g. [seed0 s1] after proposition.uttered from Almud Almqvist's utter about the HOLDS word 'Valorsplatz province held_by Almud Almqvist' (season 1) → Elske Almqvist tell Almud Almqvist (to=Sigrid Torsvald, said={subject: Almud Almqvist, predicate: bond.refused, value: True, confidence: 1…) (refused)
- e.g. [seed0 s2] after proposition.uttered from Torben Almqvist's utter about the HOLDS word 'Gustav Linder tenure.opened 1' (season 1) → Edeyja release the HOLDS word 'Gustav Linder tenure.opened 1' (done)

*Events here whose recorded cause is in another slice*: Places, buildings, health, migration 566, Knowledge, rumour, records, secrets 388, Offices, seats, succession 258, Petitions, councils, law and courts 244, Argument and social contest 169, Orders, obedience, loyalty, unrest 158, Personal combat and duels 99, War and armies across a season 88
*Events elsewhere whose recorded cause is here*: Argument and social contest 1913, Offices, seats, succession 714, Time, turn order, world setup, ending 652, Knowledge, rumour, records, secrets 568, Orders, obedience, loyalty, unrest 322, War and armies across a season 111, Petitions, councils, law and courts 15, Places, buildings, health, migration 6

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `act.ineligible` 86/41, `tie.refused` 224/262, `commitment.refused` 95/65, `commitment.failed` 107/78, `retain.refused` 6/30, `commitment.made` 109/124, `proposition.uttered` 126/112
- **GreatOfficesVacated** (4 seasons): `tie.refused` 199/262, `approach.deferred` 9/46, `covenant.failed` 165/128, `approach.refused` 6/33, `bond.refused` 50/25, `covenant.offered` 112/88, `covenant.refused` 27/7
- **StoresEmptied** (3 seasons): `covenant.failed` 139/95, `tie.refused` 175/213, `covenant.offered` 91/57, `act.ineligible` 9/40, `commitment.refused` 88/60, `approach.deferred` 36/46, `commitment.made` 85/93
- **DuchyStarved** (3 seasons): `tie.refused` 174/213, `commitment.made` 74/93, `approach.refused` 47/30, `act.ineligible` 54/40, `proposition.uttered` 78/89, `scar.taken` 26/34, `covenant.refused` 8/1
- **WarForced** (3 seasons): `covenant.offered` 85/57, `tie.refused` 190/213, `act.ineligible` 55/40, `commitment.failed` 70/59, `approach.refused` 41/30, `covenant.failed` 102/95, `proposition.uttered` 95/89
- **GrievanceFlood** (3 seasons): `tie.refused` 75/213, `commitment.made` 65/93, `proposition.uttered` 115/89, `commitment.refused` 84/60, `bond.refused` 12/22, `stance.moved` 18/8, `covenant.failed` 85/95
- **NobodyActs** (8 seasons): `tie.refused` 0/345, `covenant.failed` 0/258, `commitment.made` 0/216, `covenant.offered` 0/189, `proposition.uttered` 0/189, `commitment.failed` 0/171, `commitment.refused` 0/87

### Observed by direction

- **Top-down:** covenants are offered downwards (homage, farm, tribute) from seats; `covenant` is by far the largest block on a ruler's choice sheet.
- **Bottom-up:** `utter` puts a proposition into the world that others `argue`, `commit` to, or plot over.
- **Vertical:** `commit` / `release` are how a person joins or leaves a war; a war ends only when its last holder releases it (seed 0: Altonia's war on Varfell ended in season 4 when the Katepano let it go). No peace event of any kind in any run.
- **Lateral:** feeds Argument (someone argues against an uttered word) and Knowledge.
- **Horizontal:** `tie.refused` 101, 93, 19, 49, 29, 25, 15; `commitment.ended` 59 in season 1 (the pledges written into the world at build being dropped), then about 13 to 19. `forgive` succeeds about a third of the time and rewrites the forgiver's stance.
- **Diagonal:** forgiveness changing who wages war on whom: nothing observed.
- **Under stress:** faction membership of places follows the living holder of the seat: killing three great holders empties Varfell and Hafenmark of their lands.

## Knowledge, rumour, records, secrets

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| tell | 31136 | 4128 | 3115 | 789 | 269 | 1422 | 628 | 7 |
| lie | 17342 | 3448 | 2499 | 669 | 210 | 1129 | 486 | 5 |
| conceal | 4855 | 4420 | 217 | 60 | 28 | 129 | 0 | 0 |
| surveil | 6841 | 6841 | 566 | 215 | 61 | 289 | 1 | 0 |
| research | 211313 | 5846 | 3653 | 1490 | 420 | 1476 | 267 | 0 |
| interview | 28294 | 3043 | 3107 | 128 | 40 | 247 | 2692 | 0 |
| interrogate | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| survey | 2478 | 2408 | 85 | 25 | 11 | 43 | 6 | 0 |
| reconstruct | 79 | 79 | 24 | 10 | 3 | 11 | 0 | 0 |
| thread_read | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| create_record | 6152 | 5828 | 1132 | 419 | 147 | 566 | 0 | 0 |
| destroy_record | 5122 | 1519 | 78 | 29 | 20 | 29 | 0 | 0 |
| forge | 6894212 | 6294 | 15441 | 6903 | 1819 | 5382 | 1337 | 0 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| tell | 258/111 | 180/72 | 257/95 | 287/123 | 317/154 | 274/93 | 0/0 | 0/0 | 0/0 |
| lie | 218/91 | 172/51 | 239/87 | 233/77 | 296/134 | 232/73 | 0/0 | 0/0 | 0/0 |
| conceal | 59/26 | 54/21 | 46/16 | 62/17 | 48/17 | 42/17 | 0/0 | 0/0 | 0/0 |
| surveil | 76/30 | 84/39 | 62/31 | 71/35 | 67/32 | 60/31 | 0/0 | 0/0 | 0/0 |
| research | 252/125 | 430/245 | 257/117 | 264/113 | 184/93 | 346/166 | 0/0 | 0/0 | 0/0 |
| interview | 727/42 | 630/50 | 732/26 | 609/50 | 1014/58 | 80/6 | 0/0 | 0/0 | 0/0 |
| interrogate | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| survey | 25/10 | 14/7 | 25/12 | 17/10 | 18/7 | 24/8 | 0/0 | 0/0 | 0/0 |
| reconstruct | 2/2 | 1/0 | 1/0 | 7/2 | 2/0 | 3/1 | 0/0 | 0/0 | 0/0 |
| thread_read | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| create_record | 144/76 | 171/76 | 133/58 | 129/62 | 114/54 | 104/36 | 0/0 | 0/0 | 0/0 |
| destroy_record | 15/9 | 14/8 | 8/3 | 4/1 | 3/1 | 8/3 | 0/0 | 0/0 | 0/0 |
| forge | 1797/1121 | 1574/934 | 715/394 | 966/545 | 655/388 | 645/315 | 0/0 | 0/0 | 0/0 |

### Events it produced, long runs

`record.forged` 8598, `forge.failed` 5382, `interview.refused` 2629, `news.untold` 2551, `finding.made` 2135, `news.told` 1867, `finding.none` 1776, `forge.refused` 1337, `tell.refused` 993, `scar.taken` 633, `record.spoiled` 566, `record.created` 557, `act.ineligible` 307, `watcher.seen` 289, `inquiry.refused` 268, `interview.declined` 247, `scar.healed` 195, `conceal.failed` 129, `interview.asked` 118, `approach.refused` 115, `cover.assumed` 85, `approach.deferred` 62, `record.destroyed` 49, `destroy.seen` 49, `survey.failed` 43, `interview.disclosed` 40, `faction.surveyed` 36, `interview.pressed` 32, `approach.lapsed` 22, `conclusion.reached` 13

### State it wrote, long runs (kind of thing . field, number of writes)

paper.exists 9345, person.scar 881, cohort.scar 415, person.stance 154, cohort.stance 16

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (7778 acts): Petitions, councils, law and courts 2235, Places, buildings, health, migration 1090, Personal combat and duels 1060, Orders, obedience, loyalty, unrest 922, Argument and social contest 817, Bonds, pledges, peace and factions 565, Offices, seats, succession 560, War and armies across a season 275
- e.g. [seed0 s1] after petition.filed from Kolbrun Thale's petition about the petition paper (terms Lisbeth Ehrenwall, to [Almud Almqvist]) (season 1) → Halvar Brandt research the petition paper (terms Lisbeth Ehrenwall, to [Almud Almqvist]) (to=the petition paper (terms Lisbeth Ehrenwall, to [Almud Almqvist])) (lost roll)
- e.g. [seed0 s1] after body.changed about Yrsa Vossen (season 1) → Arnlod Olafsson interview Yrsa Vossen (to=Yrsa Vossen) (refused)
- e.g. [seed0 s1] after challenge.failed from Elske Almqvist's challenge about the challenge paper (terms Nessa Grindvold, to [Nessa Grindvold]) (season 1) → Hedda Kronvald research the challenge paper (terms Nessa Grindvold, to [Nessa Grindvold]) (to=the challenge paper (terms Nessa Grindvold, to [Nessa Grindvold])) (done)

*Acts in another slice prompted by something from here* (827 acts): Bonds, pledges, peace and factions 344, Offices, seats, succession 201, War and armies across a season 82, Orders, obedience, loyalty, unrest 65, Food and goods 51, Places, buildings, health, migration 42, Argument and social contest 24, Petitions, councils, law and courts 14
- e.g. [seed0 s1] after interview.declined from Joren Bergvall's interview (season 1) → Dalla Virke utter the guildhall at Goldenfurt (to=the guildhall at Goldenfurt, mood=HOLDS, said={subject: the guildhall at Goldenfurt, predicate: held_by, value: Almud Almqv…) (lost roll)
- e.g. [seed0 s1] after cover.assumed from Edeyja's conceal about the cover paper (terms Edeyja) (season 1) → Edeyja release the cover paper (terms Edeyja) (done)
- e.g. [seed0 s1] after news.told from Aldric Hann's lie (season 1) → Osten Jarnstal train Aldric Hann (to=Aldric Hann, kind=argue) (lost roll)

*Events here whose recorded cause is in another slice*: Petitions, councils, law and courts 2240, Places, buildings, health, migration 1132, Personal combat and duels 1078, Orders, obedience, loyalty, unrest 931, Argument and social contest 821, Bonds, pledges, peace and factions 568, Offices, seats, succession 561, War and armies across a season 278
*Events elsewhere whose recorded cause is here*: Time, turn order, world setup, ending 556, Bonds, pledges, peace and factions 388, Offices, seats, succession 218, War and armies across a season 82, Petitions, councils, law and courts 65, Orders, obedience, loyalty, unrest 65, Food and goods 54, Places, buildings, health, migration 42

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `record.forged` 1080/662, `forge.failed` 627/384, `interview.refused` 634/758, `forge.refused` 49/96, `news.told` 189/144, `finding.made` 145/176, `act.ineligible` 98/68
- **GreatOfficesVacated** (4 seasons): `record.forged` 934/662, `interview.refused` 495/758, `forge.failed` 505/384, `finding.made` 278/176, `act.ineligible` 21/68, `interview.declined` 80/37, `forge.refused` 135/96
- **StoresEmptied** (3 seasons): `record.forged` 394/486, `news.told` 181/121, `news.untold` 238/183, `forge.failed` 264/314, `interview.refused` 672/717, `act.ineligible` 19/56, `finding.made` 144/123
- **DuchyStarved** (3 seasons): `interview.refused` 517/717, `news.untold` 259/183, `news.told` 187/121, `record.forged` 535/486, `forge.failed` 353/314, `finding.none` 161/128, `act.ineligible` 80/56
- **WarForced** (3 seasons): `interview.refused` 896/717, `act.ineligible` 209/56, `record.forged` 380/486, `forge.failed` 224/314, `news.untold` 267/183, `news.told` 149/121, `finding.none` 105/128
- **GrievanceFlood** (3 seasons): `interview.refused` 64/717, `record.forged` 312/486, `news.untold` 279/183, `forge.failed` 229/314, `finding.none` 193/128, `finding.made` 182/123, `forge.refused` 101/61
- **NobodyActs** (8 seasons): `record.forged` 0/1693, `forge.failed` 0/919, `interview.refused` 0/812, `news.untold` 0/572, `finding.made` 0/491, `finding.none` 0/397, `news.told` 0/387

### Observed by direction

- **Top-down:** an order or declaration is learned by those present the same day, others by letter later (`news.told`, `news.untold`).
- **Bottom-up:** reports, lies and forgeries travel upward to seat-holders (`tell`/`lie` prompted by ignored orders and by stores).
- **Vertical:** `interview` is refused about 9 times in 10; `interrogate` and `thread_read` never happen in play.
- **Lateral:** nearly every other slice's events end up as something researched, told or forged here: it is the largest receiver of cross-slice prompts (4,131 acts).
- **Horizontal:** forging grows with the seasons (`record.forged` 76, 139, 271, 176, 203, 225, 288) and is the single most common thing that happens; the same person forges the same paper many times over (see How characters choose).
- **Diagonal:** a forged paper being acted on as genuine by a court or an army: nothing observed.

## Argument and social contest

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| argue | 426943 | 5402 | 4109 | 546 | 207 | 1235 | 2085 | 36 |
| speak | 4703 | 783 | 903 | 303 | 93 | 445 | 62 | 0 |
| move | 71791 | 4831 | 508 | 59 | 29 | 153 | 267 | 0 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| argue | 423/99 | 325/95 | 301/53 | 294/53 | 259/67 | 277/78 | 0/0 | 0/0 | 0/0 |
| speak | 19/8 | 5/2 | 33/14 | 8/4 | 2/2 | 21/11 | 0/0 | 0/0 | 0/0 |
| move | 63/15 | 59/8 | 72/5 | 39/8 | 48/8 | 32/6 | 0/0 | 0/0 | 0/0 |

### Events it produced, long runs

`pursuit.moved` 1727, `argument.lost` 1235, `argument.refused` 1130, `approach.refused` 781, `argument.won` 492, `matter.turned` 445, `travel.blocked` 267, `travel.set_out` 232, `travel.moved` 229, `argument.held` 207, `matter.carried` 157, `matter.advanced` 145, `approach.deferred` 100, `matter.held` 93, `approach.lapsed` 85, `speech.unheard` 62, `act.ineligible` 59, `scar.healed` 5, `scar.taken` 5

### State it wrote, long runs (kind of thing . field, number of writes)

person.pursuits 3510, paper.stages 840, person.under_way 461, cohort.pursuits 152, cohort.scar 12, person.scar 6

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (2394 acts): Bonds, pledges, peace and factions 1350, Petitions, councils, law and courts 928, Food and goods 70, Knowledge, rumour, records, secrets 24, War and armies across a season 7, Places, buildings, health, migration 6, Orders, obedience, loyalty, unrest 5, Offices, seats, succession 4
- e.g. [seed0 s1] after proposition.uttered from Kolbrun Thale's utter about the HOLDS word 'Valorsmark proposition.uttered 1' (season 1) → Halvar Brandt argue the HOLDS word 'Valorsmark proposition.uttered 1' (to=Kolbrun Thale) (refused)
- e.g. [seed0 s2] after date.scheduled from Arne Himlensendt's convene about 604b731474248d36 (season 2) → Aldric Tormann move Himmelenger province (to=Himmelenger province) (refused)
- e.g. [seed0 s2] after stores.changed about Himmelenger province (season 2) → Arne Himlensendt move Himmelenger province (to=Himmelenger province) (refused)

*Acts in another slice prompted by something from here* (1072 acts): Knowledge, rumour, records, secrets 817, Bonds, pledges, peace and factions 150, Orders, obedience, loyalty, unrest 35, War and armies across a season 34, Offices, seats, succession 11, Petitions, councils, law and courts 9, Places, buildings, health, migration 8, Food and goods 5
- e.g. [seed0 s1] after argument.refused from Yrsa Vossen's argue (season 1) → Yrsa Vossen create_record the market at Kronmark (to=the market at Kronmark, said={subject: the market at Kronmark, predicate: finding.made, value: True, confi…) (lost roll)
- e.g. [seed0 s1] after argument.refused from Yrsa Vossen's argue (season 1) → Yrsa Vossen utter the market at Kronmark (to=the market at Kronmark, mood=HOLDS, said={subject: the market at Kronmark, predicate: finding.made, value: True, confi…) (done)
- e.g. [seed0 s3] after pursuit.moved from Arnlod Olafsson's argue about Arnlod Olafsson (season 3) → Frieda Kessler conspire Arnlod Olafsson (to=Arne Himlensendt) (refused)

*Events here whose recorded cause is in another slice*: Bonds, pledges, peace and factions 1913, Petitions, councils, law and courts 934, Food and goods 70, Knowledge, rumour, records, secrets 25, War and armies across a season 8, Places, buildings, health, migration 6, Offices, seats, succession 5, Orders, obedience, loyalty, unrest 5
*Events elsewhere whose recorded cause is here*: Knowledge, rumour, records, secrets 821, Bonds, pledges, peace and factions 169, Orders, obedience, loyalty, unrest 35, War and armies across a season 34, Time, turn order, world setup, ending 33, Petitions, councils, law and courts 19, Offices, seats, succession 16, Places, buildings, health, migration 8

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `pursuit.moved` 218/171, `argument.lost` 160/117, `argument.refused` 57/99, `approach.refused` 81/58, `matter.turned` 9/30, `travel.blocked` 15/29, `matter.advanced` 2/15
- **GreatOfficesVacated** (4 seasons): `approach.refused` 12/58, `argument.refused` 56/99, `matter.turned` 3/30, `approach.deferred` 35/15, `pursuit.moved` 190/171, `matter.advanced` 0/15, `argument.lost` 127/117
- **StoresEmptied** (3 seasons): `travel.blocked` 44/20, `argument.refused` 84/63, `pursuit.moved` 136/118, `argument.lost` 102/86, `act.ineligible` 2/14, `approach.deferred` 17/10, `speech.unheard` 7/0
- **DuchyStarved** (3 seasons): `argument.refused` 82/63, `argument.lost` 102/86, `pursuit.moved` 134/118, `travel.blocked` 12/20, `approach.refused` 46/38, `matter.turned` 4/11, `matter.advanced` 0/4
- **WarForced** (3 seasons): `pursuit.moved` 95/118, `argument.lost` 64/86, `approach.refused` 50/38, `matter.turned` 0/11, `act.ineligible` 24/14, `travel.blocked` 26/20, `travel.set_out` 18/24
- **GrievanceFlood** (3 seasons): `pursuit.moved` 154/118, `argument.refused` 31/63, `argument.lost` 110/86, `argument.won` 44/32, `travel.set_out` 13/24, `approach.refused` 47/38, `travel.moved` 13/22
- **NobodyActs** (8 seasons): `pursuit.moved` 0/408, `argument.lost` 0/281, `argument.refused` 0/244, `approach.refused` 0/148, `argument.won` 0/127, `matter.turned` 0/80, `travel.blocked` 0/62

### Observed by direction

- **Top-down:** a sitting (a date convened by a seat) is where arguments are heard.
- **Bottom-up:** `argue` shifts the hearer's pursuits (`pursuit.moved`, written about 1,600 times), which is how talk below reaches what people want.
- **Vertical:** `speak` advances a petition toward its decision (`matter.carried`, `matter.turned`).
- **Lateral:** fed mostly by Bonds (uttered words to argue with) and Petitions.
- **Horizontal:** pursuits keep moving each season; nothing observed of a debate being settled and closed. Note from the hand-built hearing (battles.md 3): most hearings on the accuser's own matter end `dismissed` with no exchanges.
- **Diagonal:** argument won changing an office or a war: nothing observed.

## War and armies across a season

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| declare | 45971 | 2128 | 194 | 17 | 0 | 0 | 177 | 0 |
| march | 16830 | 781 | 580 | 184 | 0 | 0 | 396 | 0 |
| recruit | 686 | 366 | 5 | 2 | 0 | 2 | 1 | 0 |
| train | 97842 | 3339 | 1584 | 232 | 67 | 227 | 1058 | 0 |
| form_unit | 328 | 328 | 1 | 0 | 0 | 0 | 1 | 0 |
| assign_troops | 348 | 348 | 2 | 1 | 0 | 1 | 0 | 0 |
| disband_unit | 328 | 328 | 1 | 0 | 0 | 0 | 1 | 0 |
| discharge_troops | 666 | 356 | 5 | 1 | 1 | 2 | 1 | 0 |
| order_unit | 328 | 328 | 1 | 0 | 0 | 0 | 1 | 0 |
| surrender | 82240 | 1982 | 247 | 0 | 0 | 0 | 247 | 0 |
| capture | 727 | 250 | 5 | 0 | 0 | 0 | 5 | 0 |
| seize | 28 | 18 | 0 | 0 | 0 | 0 | 0 | 0 |
| seize_place | 3931 | 1204 | 66 | 27 | 8 | 25 | 6 | 0 |
| marshal | 4917 | 547 | 42 | 13 | 6 | 23 | 0 | 0 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| declare | 35/5 | 20/6 | 11/5 | 19/4 | 79/11 | 7/4 | 0/0 | 0/0 | 0/0 |
| march | 78/31 | 73/17 | 54/15 | 47/17 | 103/32 | 57/19 | 0/0 | 0/0 | 0/0 |
| recruit | 0/0 | 1/0 | 0/0 | 0/0 | 8/5 | 0/0 | 0/0 | 0/0 | 8/3 |
| train | 368/41 | 381/102 | 428/33 | 235/45 | 406/85 | 70/13 | 0/0 | 0/0 | 0/0 |
| form_unit | 0/0 | 0/0 | 0/0 | 0/0 | 6/3 | 0/0 | 0/0 | 0/0 | 4/2 |
| assign_troops | 0/0 | 0/0 | 0/0 | 0/0 | 8/5 | 0/0 | 0/0 | 0/0 | 7/4 |
| disband_unit | 0/0 | 0/0 | 1/0 | 0/0 | 3/0 | 0/0 | 0/0 | 4/0 | 0/0 |
| discharge_troops | 0/0 | 1/0 | 0/0 | 0/0 | 4/1 | 0/0 | 0/0 | 4/0 | 0/0 |
| order_unit | 0/0 | 0/0 | 0/0 | 0/0 | 6/2 | 0/0 | 0/0 | 4/0 | 0/0 |
| surrender | 41/2 | 27/0 | 7/1 | 5/0 | 65/0 | 5/0 | 0/0 | 0/0 | 54/0 |
| capture | 0/0 | 0/0 | 1/0 | 0/0 | 13/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| seize | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| seize_place | 21/11 | 14/8 | 8/6 | 7/6 | 17/8 | 10/5 | 0/0 | 0/0 | 0/0 |
| marshal | 8/3 | 3/0 | 0/0 | 0/0 | 5/2 | 0/0 | 0/0 | 0/0 | 0/0 |

### Events it produced, long runs

`train.refused` 1030, `march.refused` 412, `march.declared` 271, `training.fruitless` 227, `capability.raised` 203, `declare.refused` 177, `surrender.refused` 161, `army.arrived` 128, `field.unopposed` 107, `surrender.unauthorized` 86, `scar.taken` 71, `training.practised` 67, `seize.resisted` 33, `act.ineligible` 33, `scar.healed` 29, `rung.seized` 26, `approach.refused` 25, `field.won` 24, `marshal.failed` 23, `field.lost` 19, `order.marshaled` 19, `war.declared` 17, `travel.turned_back` 9, `field.drawn` 7, `capture.refused` 5, `seize.unauthorized` 5, `approach.deferred` 2, `discharge.balked` 2, `army.discharged` 2, `army.recruited` 2

### State it wrote, long runs (kind of thing . field, number of writes)

person.until 348, cohort.scar 280, person.capability 182, person.body 175, person.scar 122, cohort.body 32, other.until 26, cohort.capability 21, paper.exists 19, proposition.exists 17, other.exists 17, person.under_way 9, site.condition 8, army.body 8, cohort.until 6, army.subject_matter 5

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (1162 acts): Places, buildings, health, migration 477, Food and goods 165, Personal combat and duels 134, Bonds, pledges, peace and factions 111, Petitions, councils, law and courts 90, Knowledge, rumour, records, secrets 82, Offices, seats, succession 38, Argument and social contest 34
- e.g. [seed0 s1] after body.changed about Yrsa Vossen (season 1) → Yrsa Vossen train Yrsa Vossen (to=Yrsa Vossen, kind=argue) (lost roll)
- e.g. [seed0 s2] after stores.changed about Erzbach (season 2) → Theodor Kreutz surrender Erzbach (to=Erzbach) [as the Royal Guard Captain] (refused)
- e.g. [seed0 s1] after body.changed from Nessa Grindvold's accept about Nessa Grindvold, Lenneth Almqvist (season 1) → Yrsa Vossen train Lenneth Almqvist (to=Lenneth Almqvist, kind=argue) (refused)

*Acts in another slice prompted by something from here* (423 acts): Knowledge, rumour, records, secrets 275, Bonds, pledges, peace and factions 76, Orders, obedience, loyalty, unrest 18, Places, buildings, health, migration 18, Petitions, councils, law and courts 12, Offices, seats, succession 7, Argument and social contest 7, Personal combat and duels 5
- e.g. [seed0 s1] after war.declared from Zoe Palaiologina's declare about the war declared by Altonia on Guilds, Zoe Palaiologina's pledge to the war declared by Altonia on Guilds (season 1) → Stephanos Doukas tell Zoe Palaiologina (to=Alexios Laskaris, said={subject: Zoe Palaiologina, predicate: record.spoiled, value: True, confidenc…) (lost roll)
- e.g. [seed0 s1] after train.refused from Nessa Grindvold's train (season 1) → Torben Almqvist utter Gustav Linder (to=Gustav Linder, mood=HOLDS, said={subject: Gustav Linder, predicate: tenure.opened, value: 1, confidence: 90}) (done)
- e.g. [seed0 s1] after train.refused from Olaf Geirson's train (season 1) → Kolbrun Thale conspire Almud Almqvist (to=Olaf Geirson) (refused)

*Events here whose recorded cause is in another slice*: Places, buildings, health, migration 477, Food and goods 165, Personal combat and duels 134, Bonds, pledges, peace and factions 111, Petitions, councils, law and courts 90, Knowledge, rumour, records, secrets 82, Offices, seats, succession 39, Argument and social contest 34
*Events elsewhere whose recorded cause is here*: Knowledge, rumour, records, secrets 278, Bonds, pledges, peace and factions 88, Time, turn order, world setup, ending 27, Orders, obedience, loyalty, unrest 18, Places, buildings, health, migration 18, Petitions, councils, law and courts 14, Offices, seats, succession 12, Argument and social contest 8

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `train.refused` 280/206, `declare.refused` 30/8, `surrender.refused` 24/5, `surrender.unauthorized` 15/1, `act.ineligible` 16/7, `march.declared` 31/38, `seize.resisted` 10/3
- **GreatOfficesVacated** (4 seasons): `capability.raised` 86/31, `training.fruitless` 66/39, `surrender.unauthorized` 14/1, `army.arrived` 12/22, `march.refused` 58/48, `surrender.refused` 13/5, `training.practised` 13/5
- **StoresEmptied** (3 seasons): `train.refused` 351/173, `army.arrived` 4/17, `field.unopposed` 4/13, `field.drawn` 5/0, `scar.taken` 4/8, `field.won` 0/4, `march.declared` 25/28
- **DuchyStarved** (3 seasons): `train.refused` 154/173, `act.ineligible` 16/6, `march.refused` 30/38, `declare.refused` 15/7, `march.declared` 25/28, `army.arrived` 15/17, `field.unopposed` 11/13
- **WarForced** (3 seasons): `train.refused` 275/173, `declare.refused` 68/7, `march.refused` 74/38, `surrender.refused` 38/4, `surrender.unauthorized` 27/1, `capability.raised` 47/21, `act.ineligible` 26/6
- **GrievanceFlood** (3 seasons): `train.refused` 42/173, `training.fruitless` 13/29, `capability.raised` 10/21, `army.arrived` 10/17, `approach.refused` 0/7, `scar.healed` 7/2, `field.unopposed` 9/13
- **NobodyActs** (8 seasons): `train.refused` 0/284, `march.refused` 0/105, `march.declared` 0/78, `training.fruitless` 0/62, `capability.raised` 0/49, `army.arrived` 0/41, `field.unopposed` 0/33

### Observed by direction

- **Top-down:** only a faction's head can `declare`; season 1 of every seed opens with 2 to 4 declarations; `march` sends people and armies; followers then `release` or `commit` to the war.
- **Bottom-up:** bodies broken on a march (body to 1) and places seized are what reach those above; nobody is seen suing for peace.
- **Vertical:** declare → march → arrive (days later) → `field.won`/`lost`/`unopposed` → `rung.seized`. `recruit`, `form_unit`, `assign_troops`, `order_unit`, `disband_unit`, `discharge_troops` are offered and (almost) never taken: the armies are the ones written at build.
- **Lateral:** takes prompts from Places (wounds), Personal combat, Food.
- **Horizontal:** marches 9, 10, 9, 10, 9, 13, 9 a season; wars declared mostly in season 1 and left standing; `train.refused` 98, 68, 7, 33, 31, 22, 12.
- **Diagonal:** a war changing a town's hunger or a court's docket: nothing observed as a logged chain.
- **Under stress:** forced war: 11 declarations and 38 marches in 3 seasons, no more places seized than in the control, no death, no surrender, no peace.
- **Sixteen seasons (seed 0):** marches fall from 9-13 to 4-6 a season; four of six wars are let go; `recruit` is first tried by choice in season 9.

## Mass battle

This slice has no verbs.

### Fields and armies in the long runs

`army.arrived` 128, `field.unopposed` 107, `field.won` 24, `field.lost` 19, `field.drawn` 7, `army.discharged` 2, `army.recruited` 2, `army.assigned` 1

- [seed0 s1] `s1 d32 field.won[Won] | Zoe Palaiologina march Sundfjord (to=Sundfjord) [as the Katepano] | writes: Njal Torberg.body 1000→1; Alexios Laskaris.body set; Zoe Palaiologina.body set; Stephanos Doukas.body set`
- [seed0 s1] `s1 d37 field.lost[Lost] | Theodor Kreutz march Valorsplatz province (to=Valorsplatz province) [as the Royal Guard Captain] | writes: Theodor Kreutz.body 1000→1; Lisbeth Ehrenwall.body 1000→789`
- [seed0 s1] `s1 d76 field.won[Won] | Sigrid Torsvald march Ehrenfeld (to=Ehrenfeld) [as the TS Riskbreaker (Covert)] | writes: Kolbrun Thale.body 1000→1; Sigrid Torsvald.body set`
- [seed0 s3] `s3 d11 field.won[Won] | Sigrid Torsvald march Ehrenfeld province (to=Ehrenfeld province) [as the TS Riskbreaker (Covert)] | writes: Kolbrun Thale.body 101→1; Sigrid Torsvald.body set; Halvar Brandt.body set`
- [seed0 s3] `s3 d32 field.won[Won] | Zoe Palaiologina march Auerheim (to=Auerheim) [as the Katepano] | writes: Maret Uln.body 1000→1; Zoe Palaiologina.body set`
- [seed0 s3] `s3 d40 field.lost[Lost] | Inge Baralta march Spartfell province (to=Spartfell province) [as the Duchess of Hafenmark] | writes: the people of Gelbgrund.body 1000→976; the people of Erzbach.body 1000→976; Frieda Kessler.body 1000→992; the army paper (faction Hafenmark).body set`

Controlled battles (equal, outnumbered, flanked, surrounded, one blow by blow) are in battles.md section 1.

### Events it produced, long runs

nothing observed

### State it wrote, long runs (kind of thing . field, number of writes)

nothing observed

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (0 acts): nothing observed

*Acts in another slice prompted by something from here* (0 acts): nothing observed

*Events here whose recorded cause is in another slice*: nothing observed
*Events elsewhere whose recorded cause is here*: nothing observed

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

nothing observed

### Observed by direction

- **Top-down:** a march onto a defended place is what starts a field; the field resolves inside the act with no choice by anyone on the ground.
- **Bottom-up:** losses write back as body damage to the people who marched.
- **Vertical:** season act → module → degree and losses → place seized or not.
- **Lateral:** nothing observed.
- **Horizontal:** the losers march again the next season; no army is observed running out.
- **Diagonal:** nothing observed.
- **Under stress:** forced war: fields won or lost 14 against 6; no army destroyed.

## Personal combat and duels

### Verbs, long runs

| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |
|---|---|---|---|---|---|---|---|---|
| fight | 78 | 78 | 5 | 2 | 0 | 0 | 3 | 0 |
| challenge | 9204 | 1640 | 412 | 132 | 35 | 216 | 29 | 0 |
| accept | 1115 | 930 | 221 | 186 | 0 | 0 | 35 | 0 |

### The same verbs under stress and forcing (tried / done or partial)

| verb | KingDies | GreatOfficesVacated | StoresEmptied | DuchyStarved | WarForced | GrievanceFlood | NobodyActs | forced_rare | forced_army |
|---|---|---|---|---|---|---|---|---|---|
| fight | 1/1 | 0/0 | 3/0 | 1/1 | 5/1 | 1/0 | 0/0 | 0/0 | 0/0 |
| challenge | 51/18 | 78/28 | 59/21 | 59/21 | 44/20 | 54/21 | 0/0 | 0/0 | 0/0 |
| accept | 35/29 | 29/21 | 29/22 | 34/28 | 18/17 | 24/23 | 0/0 | 0/0 | 0/0 |

### Events it produced, long runs

`challenge.failed` 216, `accept.declared` 185, `body.changed` 183, `capability.raised` 175, `challenge.issued` 157, `scar.taken` 141, `duel.yielded` 84, `accept.refused` 35, `challenge.refused` 23, `scar.healed` 19, `act.ineligible` 11, `approach.deferred` 4, `fight.refused` 3, `fight.declared` 2, `approach.refused` 2

### State it wrote, long runs (kind of thing . field, number of writes)

person.body 637, paper.exists 373, person.scar 216, cohort.scar 84

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (38 acts): Petitions, councils, law and courts 21, War and armies across a season 5, Knowledge, rumour, records, secrets 4, Argument and social contest 3, Bonds, pledges, peace and factions 2, Time, turn order, world setup, ending 1, Food and goods 1, Places, buildings, health, migration 1
- e.g. [seed0 s3] after matter.docketed about the petition paper (terms Auerheim, to [Wilhelm Voss]) (season 3) → Theodor Kreutz challenge Annalie Reichard (to=Annalie Reichard) (lost roll)
- e.g. [seed0 s2] after army.arrived from Zoe Palaiologina's march about Alexios Laskaris, Zoe Palaiologina (season 2) → Alexios Laskaris challenge Zoe Palaiologina (to=Zoe Palaiologina) (refused)
- e.g. [seed0 s3] after news.told from Annalie Reichard's lie (season 3) → Theodor Kreutz fight Annalie Reichard (to=Annalie Reichard) (done)

*Acts in another slice prompted by something from here* (1412 acts): Knowledge, rumour, records, secrets 1060, War and armies across a season 134, Bonds, pledges, peace and factions 94, Places, buildings, health, migration 80, Petitions, councils, law and courts 35, Orders, obedience, loyalty, unrest 6, Offices, seats, succession 2, Food and goods 1
- e.g. [seed0 s1] after challenge.failed from Elske Almqvist's challenge about the challenge paper (terms Nessa Grindvold, to [Nessa Grindvold]) (season 1) → Hedda Kronvald research the challenge paper (terms Nessa Grindvold, to [Nessa Grindvold]) (to=the challenge paper (terms Nessa Grindvold, to [Nessa Grindvold])) (done)
- e.g. [seed0 s1] after body.changed from Nessa Grindvold's accept about Nessa Grindvold, Lenneth Almqvist (season 1) → Yrsa Vossen train Lenneth Almqvist (to=Lenneth Almqvist, kind=argue) (refused)
- e.g. [seed0 s1] after body.changed from Nessa Grindvold's accept about Nessa Grindvold, Lenneth Almqvist (season 1) → Maret Uln tie Lenneth Almqvist (to=Lenneth Almqvist, said={subject: Lenneth Almqvist, predicate: tenure.opened, value: 1, confidence: 90}) (refused)

*Events here whose recorded cause is in another slice*: Petitions, councils, law and courts 21, Knowledge, rumour, records, secrets 7, War and armies across a season 5, Argument and social contest 3, Bonds, pledges, peace and factions 2, Time, turn order, world setup, ending 1, Food and goods 1, Places, buildings, health, migration 1
*Events elsewhere whose recorded cause is here*: Knowledge, rumour, records, secrets 1078, Time, turn order, world setup, ending 314, Places, buildings, health, migration 248, War and armies across a season 134, Bonds, pledges, peace and factions 99, Petitions, councils, law and courts 36, Orders, obedience, loyalty, unrest 6, Offices, seats, succession 2

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `accept.declared` 29/21, `scar.healed` 8/2, `challenge.issued` 14/19, `capability.raised` 27/22, `challenge.failed` 31/35, `body.changed` 26/22, `scar.taken` 15/19
- **GreatOfficesVacated** (4 seasons): `challenge.issued` 28/19, `challenge.failed` 43/35, `scar.taken` 12/19, `challenge.refused` 7/2, `act.ineligible` 1/4, `capability.raised` 20/22, `body.changed` 20/22
- **StoresEmptied** (3 seasons): `challenge.failed` 30/24, `challenge.issued` 20/14, `accept.declared` 22/17, `challenge.refused` 6/2, `capability.raised` 22/18, `body.changed` 22/18, `scar.taken` 19/16
- **DuchyStarved** (3 seasons): `accept.declared` 28/17, `challenge.failed` 34/24, `capability.raised` 28/18, `body.changed` 25/18, `scar.taken` 19/16, `duel.yielded` 9/7, `accept.refused` 7/5
- **WarForced** (3 seasons): `scar.taken` 11/16, `challenge.failed` 20/24, `accept.refused` 1/5, `fight.refused` 4/1, `act.ineligible` 7/4, `challenge.refused` 4/2, `body.changed` 16/18
- **GrievanceFlood** (3 seasons): `accept.declared` 23/17, `challenge.issued` 19/14, `capability.raised` 23/18, `challenge.failed` 28/24, `accept.refused` 1/5, `body.changed` 22/18, `duel.yielded` 9/7
- **NobodyActs** (8 seasons): `challenge.failed` 0/65, `accept.declared` 0/55, `capability.raised` 0/54, `body.changed` 0/53, `challenge.issued` 0/51, `scar.taken` 0/35, `duel.yielded` 0/21

### Observed by direction

- **Top-down:** nothing observed.
- **Bottom-up:** a challenge accepted and lost wounds a person (`duel.yielded`, `body.changed`) who is then tended, talked about, plotted over.
- **Vertical:** `challenge` is a paper handed or sent; `accept` starts the fight; answer windows run on MATTER. `fight` as a verb is rare (4 tries).
- **Lateral:** a major feeder of Knowledge (662 acts), War (111) and Bonds.
- **Horizontal:** duels continue at a low rate (3, 1, 3, 3, 2, 4, 1 yields a season); deaths from them in the long runs: none directly observed (deaths come from `body.changed` at the season's start).
- **Diagonal:** a duel between officers moving a faction's war: nothing observed.

## Dice, odds and shared foundations

This slice has no verbs.

### Degrees the draws produced, by verb (long runs; verbs with 100 or more graded events)

| verb | Overwhelming | Success | Partial | Failure | other |
|---|---|---|---|---|---|
| forge | 3314 | 3465 | 1819 | 5382 | 0 |
| argue | 182 | 802 | 207 | 2470 | 0 |
| research | 712 | 741 | 420 | 1476 | 0 |
| tell | 363 | 391 | 269 | 1422 | 0 |
| lie | 291 | 343 | 210 | 1129 | 0 |
| covenant | 186 | 306 | 228 | 865 | 0 |
| commit | 265 | 395 | 250 | 670 | 0 |
| migrate | 57 | 154 | 172 | 907 | 0 |
| oblige | 30 | 74 | 69 | 992 | 0 |
| create_record | 181 | 229 | 147 | 566 | 0 |
| utter | 251 | 316 | 114 | 393 | 0 |
| comply | 88 | 260 | 172 | 544 | 0 |
| tend | 32 | 75 | 51 | 771 | 0 |
| surveil | 89 | 112 | 61 | 578 | 0 |
| speak | 157 | 145 | 93 | 445 | 0 |
| conspire | 21 | 60 | 54 | 698 | 0 |
| accept | 0 | 0 | 0 | 0 | 622 |
| march | 0 | 0 | 0 | 0 | 572 |
| issue | 33 | 108 | 76 | 339 | 0 |
| restore | 46 | 89 | 77 | 318 | 0 |
| train | 100 | 103 | 67 | 227 | 0 |
| examine | 104 | 100 | 56 | 221 | 0 |
| interview | 64 | 46 | 80 | 247 | 0 |
| challenge | 58 | 64 | 35 | 216 | 0 |
| evade / defy | 27 | 61 | 36 | 176 | 0 |
| move | 16 | 39 | 29 | 153 | 0 |
| tie | 6 | 18 | 15 | 178 | 0 |
| conceal | 14 | 43 | 28 | 129 | 0 |
| determine | 30 | 32 | 14 | 45 | 93 |
| riot | 1 | 13 | 15 | 183 | 0 |
| forgive | 11 | 34 | 24 | 137 | 0 |
| give | 10 | 14 | 18 | 90 | 0 |
| confer | 32 | 30 | 24 | 40 | 0 |

### Events it produced, long runs

nothing observed

### State it wrote, long runs (kind of thing . field, number of writes)

nothing observed

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (0 acts): nothing observed

*Acts in another slice prompted by something from here* (0 acts): nothing observed

*Events here whose recorded cause is in another slice*: nothing observed
*Events elsewhere whose recorded cause is here*: nothing observed

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

nothing observed

### Observed by direction

- **Top-down / bottom-up / lateral / diagonal:** not separately observable from outside; see the degree table.
- **Vertical:** the same four degrees come back from the season's verbs; field results use Won/Lost/Drawn/Unopposed and `Declared`/`Wounded` appear as further labels.
- **Horizontal:** failure is the commonest degree throughout.

## How characters choose

This slice has no verbs.

### Deliberations (long runs)

What asked the question: claim_landed 53956, need 2302, asked 1307. Rows on the sheet per deliberation, mean: 1035.
Acts that repeat the same (person, verb, object) within one run: 45389 of 65600 acts. The most repeated:
- [seed0] Annalie Reichard: `forge` on the account paper (terms Almud Almqvist, to [Almud Almqvist]) — 376 times
- [seed0] Björn Holdar: `forge` on the account paper (terms Theodor Kreutz, to [Magnus Vaynard]) — 295 times
- [seed0] Annalie Reichard: `forge` on the account paper (terms Almud Almqvist, to [Almud Almqvist]) — 273 times
- [seed1] Elske Almqvist: `forge` on the account paper (terms Almud Almqvist, to [Almud Almqvist]) — 270 times
- [seed0] Gerik Strand: `forge` on the account paper (terms Almud Almqvist, to [Almud Almqvist]) — 242 times
- [seed2] Annalie Reichard: `forge` on the account paper (terms Almud Almqvist, to [Almud Almqvist]) — 208 times
- [seed1] Björn Holdar: `forge` on the account paper (terms Osten Jarnstal) — 203 times
- [seed0] Björn Holdar: `forge` on the account paper (terms the account paper (terms Magnus Vaynard, to [Magnus Vaynard])) — 195 times
- [seed1] Kolbrun Thale: `forge` on the petition paper (terms Olaf Geirson, to [Inge Baralta]) — 183 times
- [seed0] Björn Holdar: `forge` on the account paper (terms Magnus Vaynard, to [Magnus Vaynard]) — 181 times

### Events it produced, long runs

nothing observed

### State it wrote, long runs (kind of thing . field, number of writes)

nothing observed

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (0 acts): nothing observed

*Acts in another slice prompted by something from here* (0 acts): nothing observed

*Events here whose recorded cause is in another slice*: nothing observed
*Events elsewhere whose recorded cause is here*: nothing observed

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

nothing observed

### Observed by direction

- **Top-down:** an order or a date on someone's calendar narrows what they are asked about.
- **Bottom-up:** 9 in 10 deliberations are asked by a claim that has just landed (something seen or heard).
- **Vertical:** nothing observed beyond the above.
- **Lateral:** nothing observed.
- **Horizontal:** the same person repeats the same act on the same thing, many times within one run (list above).
- **Diagonal:** nothing observed.

## Time, turn order, world setup, ending

This slice has no verbs.

### Days, journeys and turn order (long runs)

Acts by stretch of the season (1 to 5): 1: 18692, 2: 12975, 3: 11464, 4: 11379, 5: 11090
Days between an act and the arrival it caused: 0 days ×9, 7 days ×134, 10 days ×53, 14 days ×316, 20 days ×33, 21 days ×228, 28 days ×186, 30 days ×22, 35 days ×67, 40 days ×7, 42 days ×13, 49 days ×2, 50 days ×1, 60 days ×1, arrived in a later season ×151
Journey events: `approach.refused` 2105, `travel.set_out` 1134, `travel.moved` 1095, `approach.deferred` 654, `travel.blocked` 402, `approach.lapsed` 249, `travel.ordered` 121, `travel.turned_back` 14
No `ending.*` event in any run.

### Events it produced, long runs

`term.matured` 7635, `weight.changed` 8

### State it wrote, long runs (kind of thing . field, number of writes)

paper.matured 7537, works.matured 50, other.matured 27, army.matured 21, cohort.weight 8

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (0 acts): nothing observed

*Acts in another slice prompted by something from here* (117 acts): Knowledge, rumour, records, secrets 63, Bonds, pledges, peace and factions 28, Offices, seats, succession 18, Food and goods 5, Orders, obedience, loyalty, unrest 1, War and armies across a season 1, Personal combat and duels 1
- e.g. [seed0 s5] after term.matured about the challenge paper (terms Zoe Palaiologina, to [Zoe Palaiologina]) (season 5) → Alexios Laskaris create_record the challenge paper (terms Zoe Palaiologina, to [Zoe Palaiologina]) (to=the challenge paper (terms Zoe Palaiologina, to [Zoe Palaiologina]), said={subject: the challenge paper (terms Zoe Palaiologina, to [Zoe Palaiologina])…) (done)
- e.g. [seed0 s7] after term.matured about the account paper (terms the market at Valorsplatz) (season 7) → Orm utter the account paper (terms the market at Valorsplatz) (to=the account paper (terms the market at Valorsplatz), mood=HOLDS, said={subject: the account paper (terms the market at Valorsplatz), predicate: for…) (lost roll)
- e.g. [seed0 s4] after term.matured about the petition paper (terms Almud Almqvist, to [Wilhelm Voss]) (season 4) → Nessa Grindvold release the petition paper (terms Almud Almqvist, to [Wilhelm Voss]) (done)

*Events here whose recorded cause is in another slice*: Petitions, councils, law and courts 783, Bonds, pledges, peace and factions 652, Orders, obedience, loyalty, unrest 648, Knowledge, rumour, records, secrets 556, Personal combat and duels 314, Argument and social contest 33, War and armies across a season 27, Food and goods 11
*Events elsewhere whose recorded cause is here*: Knowledge, rumour, records, secrets 63, Bonds, pledges, peace and factions 29, Offices, seats, succession 19, Food and goods 5, Orders, obedience, loyalty, unrest 1, War and armies across a season 1, Personal combat and duels 1, Petitions, councils, law and courts 1

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

- **KingDies** (4 seasons): `term.matured` 645/808, `weight.changed` 1/2
- **GreatOfficesVacated** (4 seasons): `term.matured` 859/808, `weight.changed` 2/2
- **StoresEmptied** (3 seasons): `term.matured` 592/452, `weight.changed` 0/1
- **DuchyStarved** (3 seasons): `term.matured` 505/452, `weight.changed` 0/1
- **WarForced** (3 seasons): `term.matured` 817/452, `weight.changed` 1/1
- **GrievanceFlood** (3 seasons): `term.matured` 603/452, `weight.changed` 1/1
- **NobodyActs** (8 seasons): `term.matured` 24/1967, `weight.changed` 3/3

### Observed by direction

- **Top-down / bottom-up:** not applicable.
- **Vertical:** an act made on one day arrives 7 to 30 days later if it needs a road; a letter is read after the rider's days.
- **Lateral:** `term.matured` (papers, works, armies ripening) is the commonest actorless event and prompts other slices.
- **Horizontal:** 90-day seasons in five stretches; no ending of any kind is reached in any run, and no `ending.*` event is logged.
- **Diagonal:** nothing observed.
- **Under stress:** no setup tried ends the game.
- **Long run:** in seed 0 the population falls 100, 100, 100, 99, 98, ..., 96 (season 8), 90, 82 (season 10); see stress.md.

## The player seat

This slice has no verbs.

### Seat played: copyist (seat_copyist.md)

10 stops; rows offered per stop: smallest 29, largest 242. Verbs never offered to this seat (50): accept, arrest, assign_troops, build, capture, carry, comply, confer, construe, convene, covenant, craft, declare, destroy_record, determine, disband_unit, discharge_troops, dispatch, establish, evade / defy, fight, form_unit, found, give, interrogate, issue, knot, march, marshal, open_case, order_unit, pardon, raze, reconstruct, recruit, requisition, restore, retain, revoke, riot, sabotage, seize, seize_place, speak, succeed, surrender, thread_read, transfer, warrant, work.

### Seat played: duke (seat_duke.md)

11 stops; rows offered per stop: smallest 696, largest 2077. Verbs never offered to this seat (23): accept, arrest, build, carry, challenge, confer, craft, destroy_record, determine, fight, found, interrogate, knot, marshal, pardon, reconstruct, riot, sabotage, seize, succeed, tend, thread_read, work.

### Seat played: king (seat_king.md)

19 stops; rows offered per stop: smallest 1243, largest 9566. Verbs never offered to this seat (22): accept, arrest, build, carry, comply, construe, craft, destroy_record, evade / defy, fight, interrogate, knot, pardon, petition, restore, riot, sabotage, seize, speak, succeed, thread_read, work.

### Events it produced, long runs

nothing observed

### State it wrote, long runs (kind of thing . field, number of writes)

nothing observed

### Cause chains that cross into or out of this slice, long runs

*Acts here prompted by something from another slice* (0 acts): nothing observed

*Acts in another slice prompted by something from here* (0 acts): nothing observed

*Events here whose recorded cause is in another slice*: nothing observed
*Events elsewhere whose recorded cause is here*: nothing observed

### What stress did to it (event counts, stress run / seed 0 over the same number of seasons)

nothing observed

### Observed by direction

- **Top-down:** the seated King's sheet is over a thousand rows, most of them `covenant` and `issue` variants.
- **Bottom-up:** people come to the seat asking (`tend`, `train`, `tie`), answered yes or no.
- **Vertical:** results come back at the next stop, one line per pick with its fate and the reason when there is one.
- **Lateral / diagonal:** nothing observed.
- **Horizontal:** 20 stops over 4 seasons; see each seat file for what carried over (calendar, letters and orders out).

