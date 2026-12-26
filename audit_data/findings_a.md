# Audit A: "Food and goods" and "Places, buildings, health, migration"

Game code audited: this checkout (99fcb21e plus the data commit). "main" = origin/main, "wave 3" = origin/claude/integrate-wave3-1798264200, as fetched for this audit. Written slice by slice.

## Premises (written before reading the code)

- **Food and goods:** Each town holds food and goods; people eat from them, fields and work refill them, and people can give, trade, move or demand them, so that who has food matters and someone can act on a shortage.
- **Places, buildings, health, migration:** Places can be founded, built, repaired and destroyed; people can be hurt or ill and be looked after; people can move home; and each of these changes how the people there live afterwards.

All code cited was run or read on 99fcb21e. The same lines were compared with main (cfdf0bdd) and wave 3; where they differ it is said in the row. The hunger counts in the data predate the fed-or-not ruling and are not reported as findings.

## Slice 1: Food and goods

**Premise:** people can act on who has food, and it matters.
**Verdict: fails on the acting half.** Eating, running short and going hungry work. What people do about food changes almost nothing.

### What was run

| test | result |
|---|---|
| Built realm: what one season needs | grain 1,100, salt 550 (54 town populations). |
| Built realm, one town: empty every store it can reach, then add grain to the town | starving; +1 grain: starving; +30: starving; +60 (its whole need): "lean". |
| Seed 0, 16 seasons: grain that people's own acts moved | 3 requisitions (1, 1 and 73 units) and 3 transfers (2, 2, 9): 88 units asked for (about 46 moved, as several were half successes), against about 1,100 eaten each season. |
| Seed 0: amount asked for in each attempt | requisition 271 of 342 ask for 1 unit; transfer 48 of 82 ask for 1; exchange is 1 for 1. |
| Seat plays: rows offered to the Duke of Varfell | the row fixes the amount: 1, or later the whole reported shortfall (52, 46). No row lets the player choose. |
| Duchy starved, 3 seasons | no grain sent in by anyone. |
| Exchange, seed 0 | 2 swaps succeeded in 16 seasons: one dagger for grain, one salt for grain. |

### Findings

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| F1 Food and goods | top-down, vertical, lateral | premise, N | weakens play | Under the fed-or-not ruling, taking, sending or swapping grain changes nothing in peacetime. The one use left, stocking a town before it is cut off, cannot be done: the offer is one unit and there is no choice of amount. | Wave 3 code: moving each of 25 towns' granaries up to its lord fed no town worse. With each of 37 towns cut off in turn: own store as built feeds 12; after a levy 0; after one unit sent 0; with 100 grain and 100 salt laid in, 37. In the seat plays every transfer row is 1 grain. A quarter / half / all choice exists in `rosters.yaml:1484-1495` but only "all" is listed (same on main and wave 3). | War; councils | Yes. Offer the amounts, so stocking up before a siege is a decision, or retire the grain-moving acts. |
| F2 Food and goods | horizontal, lateral | N, E | weakens play | Most goods do nothing. Ore, timber and salt pile up, there is no coin, the workshop act is switched off, and a player is never offered a weapon. | Seed 0, start to season 16: ore 750 to 3,638, timber 150 to 607, salt 1,870 to 3,141. `craft` is withheld on 99fcb21e, main and wave 3; what it would make is not on the list a fighter can use, and it makes nothing in the realm as built. Spears 82 to 80. All 529 swap rows in the seat plays return grain or salt. | Personal combat; war | Yes. Make workshop arms usable and tradeable, or cut craft, mint, smithy and coin (nothing is meant to ship switched off). |
| F3 Food and goods | lateral, diagonal | N, S | weakens play | An empty treasury costs a duke nothing in war. | All three ducal stores reach 0 grain by season 6. `field_provisioning` is off (99fcb21e, main, wave 3). The same march with stores full and emptied fielded the same men with the same result. An unfed army abroad is only reported (`matter.py:563-590`). | War | Yes. Should food limit armies? The code notes an earlier try left the King fielding nobody. |
| F4 Food and goods | bottom-up, horizontal | R, S | weakens play | Crowd size does not interact with hunger in any visible way: a hungry town stays the same size for years, then its people vanish at once. | 53 of 54 town populations are two people. Wave 3 code, nobody acting: 18 towns starve from season 5 and heads stay at 114-115 to season 13, then 110, 103, 100, 90, 86 by season 18. A crowd of two gains about one head in 100 seasons. | War (levies) | Yes. Start crowds at sizes that can shrink and grow, or accept all-or-nothing towns. |
| F5 Food and goods | top-down | R, S | weakens play | A lord can order grain sent, which the ruling made unnecessary, but cannot order a harbour mended. | `order_kinds.yaml` has a mend order but only "send grain" is ever offered (`options.py`, `_ERRAND_ORDER`; same on main and wave 3). Seeds 0-2: 92 send-grain orders, 0 mend orders; all 6 transfers made followed a store report, not an order. | Orders | Yes. Offer the mend order; it bears on the decline already with the owner. |
| F6 Food and goods | vertical | premise, S | small | People are offered levies, sends and swaps that are refused nearly every time. | Seed 0 and stress runs: levy refusals are the missing council licence (`consent:`), transfer refusals mostly that the actor does not keep the source store (`keeps:`). Long runs: 732 of 788 levies, 250 of 316 transfers refused (`by_slice.md`). | Choosing; councils | No. The licence rule stands; offering what the person knows will be refused is a choosing fault. |

### Coverage

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding F1 | finding F1 | finding F1: six acts, almost no felt result | finding F1: no choice of amount | finding F5 |
| bottom-up | holds: shortage is reported and raises petitions, councils and lies | holds: 1,315 acts elsewhere follow a change in stores, 602 of them petitions, councils or courts | holds: fed or starving is easy to read on wave 3 | finding F4 | holds: more hands, bigger harvest (`labour_ratios`) |
| vertical | finding F6 | finding F1 | holds: own town, then neighbours, then the lord's store (wave 3 `larder.py`) | finding F3 | holds: towns drew on the stores above them in every draw run; no negative store in any run |
| lateral | finding F2 | findings F2, F3 | finding F2 | finding F2: no way to get arms | finding F3 |
| horizontal | holds: harvest, eating and spoilage carry over each season | finding F2 | finding F2 | finding F4 | holds: harvest, spoilage and wear carry over |
| diagonal | holds: a hungry town raises a named person's chance of illness (x1.5, starving x2.5) | holds: same | does not apply: no such effect is shown to the player as a rule | finding F3 | holds: refused levies set off lies about how much grain a town has |

Elegant was scored last and fails: of 13 kinds of goods two are eaten, timber and ore pay for a handful of buildings, weapons sit still, three acts move grain with no felt result and a fourth is switched off.

## Slice 2: Places, buildings, health, migration

**Premise:** places can be made, mended and destroyed, people can be hurt and looked after, people can move home, and each changes how people live afterwards.
**Verdict: holds in part.** Harbours, fields and seams yield less as they wear; a hurt person gets fewer actions; households do move. It fails for recovery, for a razed town's people, and for several building kinds.

### What was run

| test | result |
|---|---|
| Seed 0, 16 seasons: health of named people | everyone starts at 1,000; average 627 after season 2, 386 at season 16. 23 of 40 living named people are below 100 (the lowest line) in every one of seasons 13 to 16. |
| What that costs (built realm, `budget`) | 5 actions a season when whole, 4 at 799, 3 at 499, 2 below 100; below 100 also no contest may be started. |
| Carin Vedel (a playable seat) | 925 after season 1, 1 after season 2, then 51, 1, 51 ... 99 to season 16. The first fall is a sickness, later ones duels, and the last 99 is a permanent limit left by a duel. |
| Seed 0: healing attempts | 1,208 tries, 90 heal. Of 586 refusals, 548 are a hungry town population tending itself (refused for short rations) and 17 are a named person. |
| Goldenfurt, razed on day 3 of season 1 | its people stand in no place for all 16 seasons at full health (1,000), never go hungry, never move and take no action. |
| Seed 0: households that moved home | 113 moves by town populations; of 79 leaving a starving town, 51 landed in another starving one, 8 in an empty one, 20 in a fed one. 377 further attempts were refused because the destination had no room. |
| Seed 0: razings | 3 towns razed (Goldenfurt, Salgrund, Auerheim); none comes back. |

### Findings

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| P1 Places, health, migration | horizontal, lateral, diagonal | premise, R, S | breaks play | A duel nobody dies in can cripple a person for life: highest possible health drops to 799, 499 or 99 of 1,000, and neither rest nor healing lifts it. At 99 they get 2 meetings a season instead of 5 and may start no contest. The player's sheet does not show the limit. | Seed 0: at least 9 of 43 named people limited to 99 by season 8, at least 19 of 40 by season 16; seed 1 at least 3 of 45, seed 2 at least 9 of 45 at season 8; nobody acting, 0 of 46. A live replay read 10 by season 3. `_marks` never looks at the duel's terms (`effects_combat.py:663-701`); recovery stops at the limit (`matter.py:1306`, `effects_combat.py:1263`). Meetings per season: 12.6 for people under 100 against 23.1 when whole. Same on main and wave 3. | Personal combat; choosing | Yes. (a) Only fights to the death leave a permanent mark; (b) marks heal slowly; (c) keep it, and about half the named cast is crippled by year four. |
| P2 Places, health, migration | horizontal, top-down | premise, R, N | breaks play | Building runs out. The world opens with five building plans; once used, nobody is offered building or founding again, and a razed town cannot be replaced. | Plans stay at 5 in every season of seeds 0-2; last build or founding in season 4, 2, 2, none to season 16. The rules can make a plan (`effects_information.py:121`) but no chosen act asks for one; the hole register (line 3297) records it as awaiting a ruling. Same on main and wave 3. | War; player seat | Yes. Let people draw up new plans (which kinds, who may), or accept building as an opening set piece and cut the rest. |
| P3 Places, health, migration | vertical, horizontal | premise, S | weakens play | A razed town is not gone. Its other buildings stand and people go on living in them, inside no town. A crowd left standing nowhere takes no action again and never goes hungry. | Goldenfurt, razed season 1 day 3: four named people live in its buildings to season 16; its population stands nowhere at health 1,000 with no act. It knows of no place it can move to (`world_q.py:8745`, `7011`). Salgrund's population, razed later, did move on. `effects_founding.py:361-370`, same on main. | War | No. The code already names it as a gap. |
| P4 Places, health, migration | lateral | N, E | weakens play | The condition of a church, school, smithy or house changes nothing for its people, yet churches get the largest share of repairs. | 314 of 402 buildings worn to nothing before season 1: town hunger identical, 2,009 of 2,213 acts the same, the visible difference less news of wear. Room counts houses, not their condition (`housing.py`). Seed 0: 97 of 260 repair tries went to churches. | Knowledge | Yes. Give these buildings an effect, or stop them wearing and being offered for repair. |
| P5 Places, health, migration | bottom-up | E | weakens play | The sheet shows a 100% chance for moving house and founding; both often fail. | King's sheet: 667 move rows and 19 founding rows, all 1.00. Seeds 0-2: named people settled 6 times in 88 tries; founding worked 5 times in 10 (`choose.py:340-380`). Founding is the same on main; moving house on main counts differently and may differ. | Player seat; choosing | No |
| P6 Places, health, migration | diagonal | premise, N | small | Sabotage is never on anyone's list. | 0 rows in 34 season-runs; every person with a grudge stood in every town (840 cases) got 0 offers. One must have seen the town change hands (`person_q.py:3247-3275`). Same on main and wave 3. | Bonds; knowledge | No |
| P7 Places, health, migration | vertical | S | small | A whole town population keeps trying to move into a single court or hall that cannot hold it. | 173 of 377 "no room" refusals in seed 0 were for a single building; each single home holds one and the smallest population is two. | Choosing | No |
| P8 Places, health, migration | vertical | premise | small | A hungry town population is offered rest it is always refused. | Seed 0: 548 of 586 healing refusals. The rule that food, not nursing, mends hunger is deliberate (`verb_table.yaml`, `tend`); the offer is what wastes the choice. | Choosing | No |

### Coverage

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding P2 | finding P2 | holds: razing by a commander is one clear act with odds shown | finding P2, F5 | finding F5 |
| bottom-up | holds: worn fields and harbours yield less; all 516 repair tries followed news of wear | holds: same | finding P5 | holds: named people mend unasked (206 of 516 tries worked) | holds: wear, news, repair chain runs |
| vertical | finding P3, P8 | holds: a razed town's field, harbour and garrison go with it | holds: room is houses less people | finding P3 | findings P3, P7 |
| lateral | finding P1 | finding P4; holds for walls (protection falls as the garrison wears) | finding P4 | holds: healing can close half the gap at once, about ten seasons of rest for the worst hurt | finding P1 |
| horizontal | findings P1, P2, P3 | finding P2 | finding P1: the limit is not shown | findings P1, P2 | finding P3 |
| diagonal | finding P6 | finding P6 | does not apply: no such effect is shown on the sheet | finding P1: Hafenmark's duchess limited for good by two duels in season 6 | holds: a storm lowers one harbour, a fever one household (52 cards in seeds 0-2) |

Elegant was scored last and fails: the parts are simple one by one, but most buildings have a condition that does nothing, and the act that would add buildings is gone by season 4.

## Extra question: beyond food, what makes these matter to a player?

- **Goods: almost nothing today.** Weapons set what you fight with but cannot be obtained; timber matters until the five plans are built. The two cheapest sources of meaning are already written: stocking a town before a siege (F1) and food limiting armies (F3).
- **Buildings: three groups.** Fields, harbours and seams give harvest and materials; garrisons protect in battle and against riots; barracks and the like train soldiers. They can be lost but never added (P2).
- **Illness and wounds: the most.** Health sets how many meetings a person gets and whether they may start a contest; hungry towns bring more illness; healing is worth a turn. The permanent limit spoils it (P1).
- **Moving house: it matters for town populations, not for the player,** who can move only themself and cannot invite, settle or house anyone.

## Method and limits

One NERS reviewer (one round) scored both slices and attacked the premise results. It corrected three of them (who is refused healing, what was swapped, asked against moved), now fixed above.

Not done: wave 3 was run on the built world and with nobody acting, not with everyone choosing; "cut off by war" was imposed by hand, not reached by a siege; the worn-buildings test covers one season; the health limits are lower bounds; seed 3 and most stress runs were not re-read for P1. The realm's decline from wear was not re-measured, as instructed.
