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
| Seed 0, 16 seasons: grain that people's own acts moved | 3 requisitions (1, 1 and 73 units) and 3 transfers (2, 2, 9): 88 units, against about 1,100 eaten each season. |
| Seed 0: amount asked for in each attempt | requisition 271 of 342 ask for 1 unit; transfer 48 of 82 ask for 1; exchange is 1 for 1. |
| Seat plays: rows offered to the Duke of Varfell | the row fixes the amount: 1, or later the whole reported shortfall (52, 46). No row lets the player choose. |
| Duchy starved, 3 seasons | no grain sent in by anyone. |
| Exchange, seed 0 | 1 grain-for-salt and 1 salt exchange succeeded in 16 seasons. |

## Slice 2: Places, buildings, health, migration

**Premise:** places can be made, mended and destroyed, people can be hurt and looked after, people can move home, and each changes how people live afterwards.
**Verdict: holds in part.** Harbours, fields and seams yield less as they wear; a hurt person gets fewer actions; households do move. It fails for recovery, for a razed town's people, and for several building kinds.

### What was run

| test | result |
|---|---|
| Seed 0, 16 seasons: health of named people | everyone starts at 1,000; average 627 after season 2, 386 at season 16. 23 of 40 living named people are below 100 (the lowest line) in every one of seasons 13 to 16. |
| What that costs (built realm, `budget`) | 5 actions a season when whole, 4 at 799, 3 at 499, 2 below 100; below 100 also no contest may be started. |
| Carin Vedel (a playable seat) | 925 after season 1, 1 after season 2, then 51, 1, 51 ... 99 to season 16; the drops are duels. |
| Seed 0: healing attempts | 1,208 tries, 90 heal. 565 of 586 refusals are a hurt person tending themself. |
| Goldenfurt, razed on day 3 of season 1 | its people stand in no place for all 16 seasons at full health (1,000), never go hungry, never move and take no action. |
| Seed 0: households that moved home | 113 moves by town populations; of 79 leaving a starving town, 51 landed in another starving one, 8 in an empty one, 20 in a fed one. 377 further attempts were refused because the destination had no room. |
| Seed 0: razings | 3 towns razed (Goldenfurt, Salgrund, Auerheim); none comes back. |

