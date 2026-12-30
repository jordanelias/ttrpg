# Deck states, part: settlements and all logistics (settlement, territory/province, duchy, realm)

## Status: PROPOSED. Inventory (facts only) for `00_BRIEF.md` deliverable A. Lane WR.

Paths are under `engine/season/` unless they start with `modules/`, `engine/`, `systems/`. `wq` = `queries/world_q.py`, `matter` = `loop/matter.py`,
`fx` = `data/fixtures.py`, `ros` = `rosters.yaml`. "Run" = one run made for this file: `build_realm(0)`, chooser over `resolvable_verbs()`,
branch `claude/strife-decks`; see "The run". "not checked" means not opened or not observed.

## Food, eating, stores

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Stock of each matter kind (grain, salt, coin, arms) held at a place | household, community, settlement, territory, province, duchy, realm (`Rung.stores`) | `state/carriers.py` Rung.stores (not opened); written `matter:1083-1110` and effects | MATTER larder debit, yield credit, spoilage, army ration, cards; acts `transfer`, `requisition`, `exchange` | No: overwritten; each write leaves a `stores.changed` Event (`matter:1090`) whose level WITNESS holds only if `stock_report` (`season`) attaches it (`matter:80-111`) | Yes (run: settlement grain 6030 at start, then see "The run") |
| Grain spoiled each season (5 %), salt and coin 0 | every store | `ros:2656-2670`; `matter:131-142` | fixed rate; write at end of MATTER | No | Yes (follows stock) |
| What the people under a rung need of the larder this season | any rung (R-1 sum) | `wq:3057` `demanded`; want = cohort weight x (grain 10, salt 5) `ros:2835-2855` x season `want` (1.0 all four seasons, `ros:2879-2894`) | cohort heads; who lives where | No, computed; past value not recoverable | With headcount |
| What the draw would give them; unmet = need minus given | any rung | `wq:3092` `delivered`; `wq:2600` `subsistence_draw`; walk `modules/settlements/larder.py` | stores on the ladder, cut roads and war (`wq` `_beyond_towns`, not opened) | No | Yes (run: starving towns 0, 5, 2, 2) |
| Who went short at the last MATTER (per cohort, which kinds) | person (cohort) | `World._subsistence_shortfall`, written by MATTER, read `wq:2940`, `2966` | MATTER each season, overwritten | No: one season only; a `shortfall:<kind>` observation rides the `stores.changed` Event | Yes (not counted) |
| Hunger band of a town: `starving` (anything unmet), `fed`, `empty` | settlement only | `wq:3564` `hunger`; `ros:2856-2866` | the draw | Band no; start and end yes (next row) | Yes (run, fed/starving/empty: 37/0/4, 32/5/4, 34/2/4, 34/2/4) |
| Cover: seasons of food on hand at and under the town | settlement only | `wq:3564-3640`, second element of `hunger` (stores at and beneath the town / one season's need) | stores, heads | No | Computed; only `harness/` and tests read the value (`hunger` docstring `wq:3587-3592`) |
| Season a town's standing hunger began | settlement | `wq:10014` `hunger_since` reads `hunger.began`/`hunger.ended` | `matter:409-458` | Yes: dated Events | Yes (run: `hunger.began` 0, 4, 2; `hunger.ended` 0, 0, 4) |
| Why the town is hungry: cut off, harbour broken, harvest failed, short of hands, too many mouths | settlement | `wq:2830` `hunger_cause`; stored on `hunger.began` (`matter:444`) | war cutting roads, harbour condition, last harvest's weather, crowd heads | Yes, the cause at onset; later causes not recorded | Value not printed; not checked |
| Dearth of the realm: share of peopled towns in hunger at or above 1/2 opens, below 1/4 ends | realm | `matter:446-458`; `fx:604,606`; `dearth.began`/`dearth.ended` | hunger starts and ends | Yes: Events | Run: no `dearth.began` in 3 seasons |
| Harvest failed here with under 2 seasons of a grown kind put by | settlement | `wq` `failed_harvest_at` (just after `hunger`); `dearth_store_seasons` = 2 | weather draw, stores | Recomputable for past weather, not past stores | NO CALLER in `engine/` or `modules/` outside tests (grep) |
| A year of food in store, counting lords' and neighbour stores the town can reach | settlement (set of towns) | `matter:540-552` `_short_of_a_years_food` | stores, roads | No | Read by the births pass only (`matter:1339`); value not checked |
| Surplus / enough / short for each eaten kind and each material, with one-line cause | settlement | `wq:2407` `town_reading`; `_short_cause` `wq:2428` | as above plus works, levy (`requisition.taken` within a year), army abroad | No | not checked |
| Stores above two seasons of need (grain) | settlement | `matter:659` | stores | No | Used only as a card condition (rot) |
| Price of a kind: base 1000 x (need+1) // (stock+1) | any rung | `wq:3653` `price_of`; `ros:2672-2691` (all bases equal) | stock and need | No | Read only by `exchange` effect |
| Heads who eat abroad from the treasury of a march, and are fed short there | treasury rung | `matter:555-600` `_standing_ration`; `wq:4894` `away` | marches, army records | Only as `stores.changed` with shortfall observation | not checked (run: 3 `army.arrived` in s1) |

## Seasons of the year, weather, harvest

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Season of the year (spring, summer, autumn, winter) | world | `wq:2174` = tick mod 4; `ros:2867-2878` | the clock | Yes, derived from tick | Yes |
| Grain comes in only in autumn (`yield` 1.0, else 0); other yields (salt) every season at factor 1 | world | `ros:2546` `grown_kinds` = grain; `ros:2891-2894`; `modules/settlements/produce.py:51`; `wq:2347` | fixed | Yes | n/a |
| Season's weather over a territory: good / ordinary / bad (harvest x1.1 / 1.0 / 0.7) | territory | `wq:2354` `season_band_of`; `ros:2895-2905` | keyed draw on (seed, tick, territory) | Yes: any past tick recomputable from its key; `yield.taken` carries it (`matter:1055`) | Yes by seed; run: first harvest is season 3 (tick 2) |
| Regional year-long spell (-1, 0, +1 to obstacle) | region (parent of territory) | `wq:2204` `season_spell`; `fx:637` | keyed draw per year; drought card forces +1 (`wq:2188`) | Yes, recomputable | not checked |
| Drought fallen on a territory since last harvest | territory | `wq:2188` `drought_on` reads `card.spell` Event; card `deck/weather.yaml` | card draw | Yes | not checked |
| A scale on a territory's harvest from a tensions card | territory | `wq:2370`; fixture `territory_yield_scale` ships `()` | tensions card `yield_scale` at world build only | fixed at the start | not checked |
| What each rung brought in this season | rung with a Site | `Rung.yield`, written `matter:1050-1058`, Event `yield.taken` | MATTER | Field overwritten; Events remain (amounts in write spec; whether recoverable not checked) | autumn only |
| Hands short at a town: crowd heads now / heads at founding (cap 1) | rung with a Site | `wq:2460` `labour`, `wq:2471` `labour_ratios`; heads under arms subtracted | levies, deaths, flight, muster | No | not checked |

## People: households, headcount, births, deaths, movement, sickness

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Heads in a cohort (one Person standing for `weight` people) | person (crowd) | `Person.weight` | famine loss, birth, camp flux, march/field losses (effects_combat, not checked) | Yes if `weight.changed` Events kept (`matter:1283`, `1360`, `840`); field losses not checked | Run: 156 heads at start over 39 places; later seasons in "The run" |
| Famine thins a cohort: 250 per mille of heads when body is under the lowest body floor (100) | crowd | `matter:1275-1285`; `famine_loss` 250 `fx:798`; floor `band_floors.body` | hunger falls | Yes: `weight.changed` caused by the body fall | not checked |
| Births: once a year at harvest, each head 2 % chance, only if fully healthy, fed, town not short of a year's food, room left | crowd | `matter:1325-1365`; `growth_rate` 0.02 `fx:805` | MATTER | Yes: `weight.changed` | Autumn only; run s3 heads 155 to 158 |
| Deaths by hunger, spell of illness, combat | person, crowd | `matter:461-477` `_die`; `person.died` | MATTER; fight, march, capture effects | Yes: Event with cause chain; the dead person is removed from the world | Run: no `person.died` in 3 seasons |
| Body (health) 0-1000, with bands 800 / 500 / 100 | person, crowd | `Person.body`; floors `band_floors.body` (run of `fx`) | hunger falls, mends +10 a fed season, spells, cards, ground, combat | Yes: `body.changed` and `condition.band_crossed` | Yes (run: persons under 1000 are 25, 37, 30) |
| Sickness strikes a named person: chance 0.04 (x2.5 if town starving) + 0.001 per season past age 180 | person, never a crowd | `wq:2529` `body_hazard`; `matter:1150-1200`; `modules/bodies/spell.py`; `fx:819-835` | hunger of the town stood in, age | Yes: `body.changed` carries `spell:` observations (`wq:2577`) | Yes by rate; not counted here |
| Household fever card: hungry household at home drops one step (200) | household | `deck/sickness.yaml`; `matter:657`, `814-828` | card draw (one card per family per season, rest 4, recurrence 8) | Yes: `card.drawn` + `body.changed` | Run: 1 `card.drawn` each season (which card not printed) |
| Camp flux card: guards sicken and garrison loses a fifth | settlement | `deck/sickness.yaml`; `matter:830-843` | card draw | Yes | not checked |
| Sickness SPREADING from place to place, or ENDING as a state of a place | — | NOT HELD: a card acts once; no outbreak object, no contagion; a sick person mends by rest (`matter:1315-1323`) | — | — | — |
| Sickbed: too hurt to leave | person | `wq:3391` `held_in_place` (body under floor) | body | From body Events | not checked |
| Heads living under a rung (residents, by `reside`) | any rung | `wq:3429` `population`; `modules/settlements/housing.py` | `migrate`, births, deaths, weight | No (computed); move Events survive | With the above |
| Room: capacity = dwelling Sites at and below, floor 1 | any rung | `wq` `capacity` (after `population`), `has_room` | `found`, `build`, `raze`, sabotage does not remove the Site (not checked) | No | not checked |
| Who is standing where now (presence by `contain`) | any rung | `wq:3120` `presence`, `3126` `presence_map`; `home_of` | `move`, `migrate`, march | Yes: tenures are dated; `travel.moved` | Yes (run: 13, 26, 22 `travel.moved`) |
| Where a person lives (`reside`) | person to rung | `wq:3365` `residence_of` | `migrate` only | Yes: dated tenures, `residence.changed` | Yes (run: `residence.changed` 1, 1, 3; `migrate.refused` 1, 10, 11) |
| Leaving a hungry or unsafe town (migration) | person, crowd | verb `migrate`, `loop/effects_migration.py:330` | the person's own choice | Yes | Rare: see row above |
| Refugees as a state (displaced people, their number, where from) | — | NOT HELD: no refugee field or Event; a razing closes `contain` edges (`wq` `_walk_above` note) | — | — | — |
| On the road, days left | person | `Person.under_way` (read `matter:1345`) | `move`, `march`; loop/driver advances (not checked) | `travel.set_out`/`travel.moved` | Yes (run s1: 15 set out; blocked 14, 10, 14) |
| Age in seasons; old age from 180 | person | `wq:2512` `age_of` = tick - born | clock | Yes | Yes |

## Land, works, sites, damage, repair, founding

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Sites at a place (harbour, field, dwelling, garrison, smithy, worship, school, three kinds of broken ground, etc.) | rung | `World.sites`; kinds `ros:2489` | built/razed by `build`, `raze`; seeded at world start (`boot/realm.py`, not opened) | Yes: `site.built`, `site.razed` | Seeded; run s2: 1 `rung.razed` |
| Each site's condition, 0 to 1000 | site | `Site.condition`; written `matter:1053-1070` wear, `raze`, `sabotage`, `restore`, `riot`, `work`, cards | acts, wear, cards | Yes where an Event is emitted (`condition.worn`, `site.damaged`, `site.restored`) | Start: 340 at 1000, 25 at 650, 18 at 300, 4 at 900 (run) |
| Wear per season: 10 on snapped and oscillating ground only; every other kind 0 | site | `fx` `wear_per_season` | fixed | n/a | Nothing else wears by itself |
| Condition bands: harbour (bulk shipping 800, fishing 100), body, worship (100/500/800), school, Templar house; garrison and field have none | site | `fx` `band_floors`; `matter:145-190` `_crossings` | condition writes | Yes: `condition.band_crossed` | not checked |
| What a place yields: base per site kind x condition x weather x hands | rung with a Site | `ros` `site_yield`; `modules/settlements/produce.py` | condition, weather, labour | amounts in `Rung.yield` overwritten | grain in autumn, salt each season (run: 14, 14, 25 `yield.taken`) |
| Harbour broken enough to leave the town short | settlement | `wq:2830-2870` `hunger_cause` | storm card, sabotage, raze | only as the cause on `hunger.began` | not checked |
| Wood and iron available on a territory's ground (none/some/lots) or by road | territory | `systems/settlements/valoria_geography_v30.yaml` via `geography.material_levels` (not opened); `wq:2220` `without_material` | fixed at the start | n/a | Fixed levels; road access varies |
| Smithy standing gives arms | settlement | `wq:2241` `material_map` | build, raze | from site Events | not checked |
| Settlement razed or sacked; share of stores moved to the razer (100 / 50 / 25 %) | settlement | `loop/effects_founding.py:320-368` `_eff_raze`; `raze_sack_share` `fx:2257` | `raze` act on occupied or taken town | Yes: `rung.razed`, `site.razed`, `site.ravaged` | Run s2: 1 `rung.razed` |
| Riot damage to the best site in reach, or the rioter hurt | settlement | `loop/effects_economy.py:187-214` `_eff_riot` | `riot` act (by hungry) | `riot.made`, `riot.put_down`; `site.condition` | Run s2: 1 made, 1 put down |
| Founded rungs and built sites (new households, works) | rung | verbs `found`, `build` (`loop/effects_founding.py:149,257`) | acts; materials needed (`ros` `works_needs`) | Yes: `rung.founded`, `site.built` | Run: no `rung.founded` or `site.built` in 3 seasons |
| Calamity pull: strain and rupture beside broken sites | territory neighbours | `matter:238-344` | `lattice_coupling` = 0 | — | OFF: returns nothing at shipped value |

## Levies, dues, coin, trade

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Stores levied from a place into the levying seat's own rung | settlement/territory to seat | `loop/effects_governance.py:701-746` `_eff_requisition`; verb `requisition` | act; share by band; siege blocks | Yes: `requisition.taken`, `.resisted`, `.unauthorized`, `.unlicensed` | Run: taken 0, 1, 4; s3 also 3 resisted, 2 unauthorized, 2 unlicensed |
| Which share is asked (quarter, half, all of a store) | act | `ros:1493-1501` `amount_shares` | chooser | only in the act payload | n/a |
| Levy refused for want of a council's count, per (who, what) | realm | `wq:7725` `refusals`; `consented` `wq` after `_levy_standing` | refusals in log | Yes: `.unauthorized` Events | Run s3: 2 `requisition.unlicensed` |
| Levy that went unpaid (a lost draw on raising troops) | army/faction | `levy.shirked`, emitted by `recruit` draw (`verb_table.yaml:3347`), not by a tax | lost `recruit` draw | Yes | Run: 1, 0, 0 |
| "Levy" as a verb or a tax with a rate, tithe, rent, stipend, wage, arrears, debt | — | NOT HELD (searched `tithe`, `stipend`, `arrears`, `tax`, `rent`, `debt` in `rosters.yaml`, `verb_table.yaml`, `wq`); `cards`: deck yaml only has the "unpaid garrison" seeded fact | — | — | — |
| Pay owed to sworn men: 1 unit per obligee per term of 4 seasons | seat | `wq:6179` `upkeep_of` (`default_upkeep` 1 `fx:1425`; `oblige_term` 4 `fx:1412`); renewal `loop/effects_economy.py:390-455` | a `transfer` from the seat's rung | Yes: `term.renewed`, `duty.lapsed` | Run: 0 renewed in 3 seasons; 13 `duty.lapsed` in s3 |
| Upkeep about to fall due, per place | seat | `wq:9771` `upkeep_due` | — | — | OFF: `upkeep_lead=None` `fx:2246` (ships `None`) |
| Unpaid oath lapsed (the only "arrears" outcome) | household/seat | `matter:1020-1030`, `duty.lapsed` | term matures | Yes | Run s3: 13 |
| Unpaid garrison as a fact one captain knows | person | `deck/grievance.yaml` `card_unpaid_garrison` | seeded at world build only | fixed | fixed |
| Coin | every store | matter kind `coin` (`ros:2540`); yielded by no site, held by no rung (`fx:731-733` note) | transfers only | — | Run: no coin in any store |
| Dues from an instrument (covenant/writ) still undone this period, and who counts it broken | person | `wq:9216` `dues`; `breaches` | clauses of paper, deeds | deeds in log; clause dated | not checked |
| Goods moved between places by act (transfer, requisition, exchange) | settlement | `harness/populated.py` `settlement_motion` | acts | Yes: Events | Run: `transfer.made` 0, 0, 1; `transfer.failed` 1, 5, 6 |
| Trade: `exchange` at a price ratio of need and stock | two rungs | `loop/effects_economy.py:327-388`; `price_of` `wq:3653` | act | `exchange.made`/`declined` | Run: no `exchange.made` in 3 seasons |

### On unmerged branches (not merged)

| state | rung | where | what changes it | course survives? | varies? |
|---|---|---|---|---|---|
| Branch `claude/v19-money`: a holder trades from the store of each town they hold (`towns_kept`); adds `Kept` class; removes the old `default_return_kind` fixture | settlement | diff of `wq`, `decision/options.py`, `rosters.yaml` | `exchange` | as `exchange` | not checked |
| Branch `claude/v19-levy-want`: levy asks the least of the share, the want and what the giver is known to spare; one errand per want; taking reports the treasury's level; MATTER's stock report names each want | seat/settlement | diff of `decision/options.py`, `loop/matter.py`, `loop/effects_governance.py` | choice of levy | as `requisition` | not checked |

## Roads, travel, news, isolation

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Road graph between settlements, terrain cost; mountain ground cannot be entered | settlement | `systems/settlements/valoria_geography_v30.yaml`; `data/geography.py:83,133` | fixed at the start | fixed | no |
| Route and days of road between two places (traveller 7, rider 3, army 10 days a leg; season = 90 days) | settlement pair | `wq:4990` `route`, `wq:5014` `road_days`, `fx:2159-2163`, `fx:357` | fixed roads | fixed | no |
| Which towns feed a town from outside; a town is CUT OFF when war is in its territory, occupation or siege | settlement | `wq:2787` `_beyond_towns` | battles this or last season, occupations, sieges | Only via `hunger.began` cause; battle/siege Events | not checked |
| Walls/siege stand between two stores or rungs | rung pair | `wq:4770` `walls_between` | a siege (`march` band `Invested`) | `siege.pressed` Events | Run: `siege.pressed` 1, 0, 1 |
| A journey blocked (no road, border, custody, sickbed) | person | `travel.blocked`; `loop/effects_migration.py` | move acts | Yes | Run: blocked 14, 10, 14 |
| What each person has heard, and when (claims with source and time) | person | ledger claims; `loop/witness.py`; `rosters.yaml: witness_channels.event_reach` | every season's witnessing and telling | Claims dated; faded on read | Run: 39,212 / 48,001 / 44,110 `claim.deposited` |
| News reach of an event kind (presence, settlement, territory, realm) | rung | `ros:467-` `event_reach`; `epistemic.py:1044` | fixed table | n/a | fixed |
| A letter taken on the road by an enemy holding land between | settlement | `loop/witness.py:128` `letter_taker` | war, holdings, keyed chance `intercept_chance` | not recorded as such (not checked) | not checked |
| Isolation of a place as a named state | — | NOT HELD apart from cut-off above | — | — | — |
| On branch `claude/v19-roads`: only a design note commit (`c8f79279c`), no code | — | `git show --stat c8f79279c` | — | — | not merged |

## War on a place: armies, walls, garrisons, billeting, soldiers' draw

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course survives? | varies? |
|---|---|---|---|---|---|
| Fortification 0-1 from garrison Sites' condition | settlement | `wq:4359` `fortification_of`; `wq:4390`; `modules/settlements/fortification.py` | site condition | No (condition Events) | not checked |
| Who guards a place (sworn, seatless persons present) and their weight | rung | `wq:3138` `guard_weight`, `wq:3163` `guards_at` | oaths, moves, camp flux | No | not checked |
| Army members present / standing in a place | settlement / territory | `wq:3926` `mustered`, `wq:4265` `standing_at` | march, move | move Events | Run: `army.arrived` 3, 4, 2 |
| Soldiers under arms per home cohort | crowd | `wq:4870` `under_arms_exact`; army Records | `recruit`, discharge, losses | Army Record overwritten; `army.*` Events | Run: 1 recruit a season |
| Army abroad: units and which treasury feeds it | treasury rung | `wq:4894` `away` | marches | `army.arrived` Events | not checked |
| Occupation: a faction's people stand in another's place | settlement/territory | `wq:12966` `_occupation_opens`; `_read_troubles` | arrival, departure, seizure, cession | Yes: trouble with opening and closing Events | Run: 3, 6, 7 |
| Siege standing against a town | settlement | `wq:4539` `besiegers`, `towns_shut_by` | `march` | `siege.pressed`; live state from `under_way` | Run: 1, 0, 1 |
| Standing order a faction's line fights under | place | `wq:4930` | military verbs | not checked | not checked |
| Billeting, quarters, soldiers' food taken from a town where they stand | — | NOT HELD: armies abroad eat from the march's treasury only; `_standing_ration` docstring: "occupied settlement is read nowhere" (`matter:555-562`); searched `billet`, `quarter` | — | — | — |

### Branch `claude/v19-rising` (all not merged)

| state | rung | where (diff of `wq`, `rosters.yaml`, `effects_economy.py`) | what changes it | course survives? | varies? |
|---|---|---|---|---|---|
| Town has risen (`risen`): from a riot won or a town's own refusal (`town.refused`) until granted or its hunger two seasons gone | settlement | `wq` `_risings`, `risen`; kinds `town.refused`, `riot.made` | `riot`, `evade / defy` naming its petition; `plea.granted`; hunger ending | Yes, read from the log | not checked |
| Petition of one's own refused or unanswered a season, that one may rise over (`petitions_unmet`, `grievance_unmet`) | person to town | `wq` | petition and answer | Records + log | not checked |
| Soldiers of the holder's faction marched or posted into the town since its commander arrived (`soldiers_in`); walls count for nothing | settlement | `wq` | `march`, `dispatch` | move Events | not checked |
| Town's doors shut to a faction's seats: no levy, no recruits, no orders (`shut_to`) | settlement | `wq`; `state/gate.py`; levy refusal "the town has risen" | rising and soldiers | derived | not checked |
| Rising towns a lord has heard of, with what they ask (`shut_heard`) | realm | `wq` | telling | ledger | not checked |
| Riot won now changes no Site; a riot put down hurts the rioter only where soldiers stand | settlement | `loop/effects_economy.py` `_eff_riot` diff | `riot` | `riot.made`/`riot.put_down` | not checked |

## Order: riots, refusals, crime, watch, unrest

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course survives? | varies? |
|---|---|---|---|---|---|
| Riot made or put down at a town | settlement | verb `riot`; `loop/effects_economy.py:187`; garrison is in its obstacle `seam/wrappers/sigma.py:869` | the hungry's choice | Yes: `riot.made`, `riot.put_down` | Run s2: 1 and 1 |
| Where a person may riot | person to place | `wq:10001` `riot_place` (short, under some seat, crowd asked and ignored) | hunger, petitions | derived | not checked |
| Refusal of orders: `compliance.withheld` | person to seat | verb `evade / defy` | choice | Yes | Run: withheld 6, 17, 19; given 28, 48, 34 |
| Writs ignored (`dispensation.ignored`), appointments resisted, seizures resisted | seat | verb rows | draws | Yes | Run s1: 37 ignored, 1 appointment resisted, 2 seizures resisted |
| Crimes: 11 offence kinds read off Events (killing, laying waste, unlawful holding, defying order, forgery etc.) | person/place | `offences.yaml`; `wq:578` `charged_offence` | acts; only charged when a case is opened | Yes: Events and case files | cases in run: not counted |
| Watch: guard weight as an obstacle term on acts at a place | rung | `wq:3138`; `seam/wrappers/sigma.py:706-720,862-865` | guards | — | — |
| Ban and custody (a person barred from seats in reach, or held) | person, place reach | `wq:3401` `restrained` | verdicts, pardon | Yes: tenures dated | not checked |
| Unrest as a number of a PLACE | — | NOT HELD. Only person-side: `queries/person_q.py:2076` `stability` = minus the count of signs of unrest a person holds about a rung; `wq:10145` `unrest_governors` | what the person hears | Ledger claims dated | person-side only |
| Temper of a crowd or town as a measure | — | NOT HELD: `temper` in `rosters.yaml` is a choice-noise fixture and a hearing beat | — | — | — |
| Whom a town backs; how divided between two creeds | settlement | `wq:2301` `backs`, `wq:2340` `creed_divide` | crowd sides, told creeds | No (computed) | not checked |

## Who governs a place, by what right, hands changed

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course survives? | varies? |
|---|---|---|---|---|---|
| Who holds a rung: the `hold` on the nearest rung at or above | any place | `wq:5255` `governing_hold`, `wq:5230` `holder_faction_of`, `wq:290` `hold_force` | `confer`, `revoke`, `succeed`, `seize`, `give`, `found`, death | Yes: dated tenures and Events | Run: `rung.seized` 2, 1, 0 |
| Territories no faction holds (uncontrolled) | territory, realm | `wq:5290` `uncontrolled` | death, revoke, seizure | No (computed) | not checked |
| Province: territories held by one faction, exists only while so | province (computed) | `wq:5129` `provinces_of` | holds | No | not checked |
| Share of the largest holder under a rung, and undetermined count | any rung | `wq:5084` `sovereign_fraction` | holds | No | Read by `queries/faction_q.py:179`; value not checked |
| Seat or office with its rung, granted acts, upkeep | office | `World.offices`; `offices.yaml` | `establish`, confer, revoke | `office.established`, `remit.changed` | Run s1: none established |
| Who held a place at an earlier point in the record | place | `wq` `_governor_at` / `_held_at`, used inside `troubles` | — | Reconstructable from hold moves; limits stated at `wq` `_read_troubles` (dead holders) | — |
| Seizure of a place ("who seized it") | place | `rung.seized` Event, its causing act; claim ground `seized_from_faction` (`ros:1557`) | `seize`, `seize_place`, march | Yes | Run: 2, 1, 0 |
| How many times a place changed hands | place | NOT WORKED OUT for a place; only the realm's head seat (`wq:13325` `_changes_of_hand`, inside `_eras`) | — | Countable from Events | — |
| Standing of the realm's head seat: held, vacant, minority, captive; turns replayed | realm | `wq` `_rule_replay`; `ros` `rule_standings` | holds, detention | Yes: replay of log | not checked |
| Grounds for a claim to a territory (seized from us, once held, succession refused, church under theocratic war) | territory | `ros:1557-1570`; readers `CASUS_GROUND_READERS` in `wq` | log Events | Yes | fourth ground holds nowhere (nothing mints the war) |
| Charters and other instruments (homage, land grant, march, peace, accord, farm, charter, staple, immunity, tribute, wardship, capitulation, commission) | paper to person/place | `instruments.yaml:47-250`; `wq:9216` `dues`, `breaches`, `in_force` | `issue`, `covenant` | Records dated | not checked |
| "Charter broken" as a state | — | only `breaches` per person, from that person's ledger (`wq` `breaches`) | — | — | — |
| Accord in force binding land to a faction | faction, territory | `wq:9104` `bound_to`, `wq:9115` `accords_in_force` | covenant, breach | Records | not checked |
| Right of an heir to a dead man's estate (including a held rung) | person | `state/gate.py:875` `heir_of` | deaths; kin edges | dated | only after a death |
| Which institution owns a site: Church owns worship, Templar quarters, schools whoever holds the ground | site | `ros:6066-6080` `site_owner`; `queries/faction_q.py` `owner_of` | fixed | fixed | no |

## Church, holy places, torn ground

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course survives? | varies? |
|---|---|---|---|---|---|
| Worship site band: chapel (100), church (500), cathedral (800) as condition | settlement | `ros:6053-6056`; `fx` `band_floors.worship` | build, damage, riot, raze | condition Events | wear 0; not observed |
| Templar house (station, house, chapter) and school (school, monastery, university) bands | settlement | `fx` `band_floors` | as above | as above | not observed |
| Three kinds of torn ground (locked, snapped, oscillating) at three ruins; snapped and oscillating wear 10 a season and lower anyone who arrives | place | `matter:768-810` `_arrival_harm`; `ros` `site_endowment` | travel; wear | `body.changed` | not checked |
| Ground asked for or taken by the Church as a state of a place | — | NOT HELD: no verb or field for consecration or a Church claim (searched `church`, `consecrat`, `holy`, `chapel` in `rosters.yaml`, `verb_table.yaml`) | — | — | — |
| Creed sides of a town's crowds | settlement | `wq:2274-2345` `crowd_side`, `backs`, `creed_shares`, `creed_divide` | crowds told | computed | not checked |

## Troubles: every kind `world_q.troubles` reads (`wq:13140`, table `wq:13072`)

Each is `(kind, place, sides, opened Event and season, closed Event and season, major)`. Computed from the log, stored nowhere (`wq:13167`). Only strife
read from Events; `troubled` has no row. All rows close also by the restraint and wiped-out rules (`wq:13262` `_trouble_over`); silence closes nothing.

| state | rung | opens on (`file:line`) | closes on | course survives? | varies? |
|---|---|---|---|---|---|
| `contested` (head seat claimed twice) | realm seat | second `succession.claimed` on the head seat, `wq:12859` | a holder seated, `wq:12874`; or a claimant side wiped out | Yes | not in run |
| `civil_war` | none (between two factions) | first `war.declared` or counted `commitment.made` to a war Proposition between domestic sides, `wq:12919` | committers end or die, peace accepted, seat ceases to wage (`wq:12942`, `_war_row`) | Yes | Run: 3, 3, 4 |
| `foreign_war` | none | same, one side foreign (`_war_side`) | same | Yes | Run: 3, 3, 3 |
| `occupation` | rung | `army.arrived` on a rung another faction governs, `wq:12966`; accord exempts | all arrivals gone or dead, seized/razed, land handed to the occupier, `wq:13034` | Yes | Run: 3, 6, 7 |
| `dearth` (realm) | realm | `dearth.began`, `matter:451-456` | `dearth.ended` | Yes | not in run (needs half of peopled towns) |
| `hunger` (one town, not major) | settlement | `hunger.began`, `matter:442-445` (carries the cause) | `hunger.ended` when fed, empty or razed, `matter:446-449` | Yes | Run: troubles count 0, 4, 6 (ended ones included) |

Major (hold off a peace): contested, civil_war, foreign_war, occupation, dearth (`wq` `MAJOR_TROUBLES`). Only a war standing 2 seasons ends a peace; 2 quiet seasons restore it (`wq` `_peace_cuts`, `fx` `era_war_seasons`, `era_quiet_seasons`).

## Other unmerged work touching a place

| state | rung | where | what changes it | course survives? | varies? |
|---|---|---|---|---|---|
| `claude/v19-sites` (not merged): cards: ship late, half a harbour's landings for the season (`landings_short`) | harbour town | `deck/outside.yaml` on branch | card draw | `card.drawn` | not checked |
| same: fever carried home by a resident who stood in another town where sickness fell last season (`guest_from_a_sick_place`); still no carrier of disease | household | `loop/matter.py` diff `_guest_from_sick` | presence, cards | from tenures + card Events | not checked |
| same: crop comes up wrong next to torn ground (tenth of a grain store); river takes low fields (field loses a fifth, spring) | territory | `deck/tear.yaml`, `deck/weather.yaml` | card draw | Events | not checked |
| same: sealed letter from the Emperor to a seat (schooling the Prince; befriend an unhappy duke) | seat | `_card_paper_to` | card draw | Record | not checked |
| same: a store's need counted after common stores | rung | `matter` diff | stores | no | not checked |
| `claude/v19-provinces-2` (not merged): small places become `community` rungs under their town; roads and producing ground belong to the town | settlement | `boot/realm.py`, `data/geography.py` `town_of`, geography yaml | world build | fixed | fixed |
| `claude/v19-joining` (not merged): a post left empty is told to who may fill it (succession; not a place state) | seat | branch diff | — | — | not checked |
| `claude/v19-strife-deck`: its tip is an ancestor of `main` (no diff) | — | `git diff origin/main...` empty | — | — | — |

## The run

One world, `build_realm(0)`, `populated`'s pattern (one `SeasonDriver`, `probes.chooser` over `resolvable_verbs()`, `contest_max_depth` from fixtures).
Three seasons took 51 s, 117 s and 205 s, so it was stopped there. Columns: start, after season 1 (spring), 2 (summer), 3 (autumn, the harvest).

| measure | start | s1 | s2 | s3 |
|---|---|---|---|---|
| hearth stores, grain/salt/arms | 0/0/263 | 0/0/263 | 0/0/263 | 0/0/263 |
| settlement stores, grain/salt/arms | 6030/630/164 | 4613/691/164 | 3524/861/160 | 7689/1015/160 |
| territory stores, grain/salt/arms | 560/640/54 | 532/640/54 | 572/688/58 | 713/688/58 |
| duchy stores, grain/salt/arms | 560/600/6 | 532/600/6 | 380/600/6 | 359/600/6 |
| realm stores, grain/salt/arms | 0/0/2 | 0/0/2 | 0/0/2 | 0/0/2 |
| starving / fed / empty towns | 0/37/4 | 5/32/4 | 2/34/4 | 2/34/4 |
| starving towns named | none | not printed | set_s_023/024/025/030 (hunger on log) | set_s_021/022 (printed list) |
| cohort and named heads (100 persons) | 156 | 156 | 155 | 158 |
| persons in no settlement where they stand | 0 | 3 | 10 | 9 |
| persons with body under 1000 | not printed | 25 | 37 | 30 |
| troubles rows (civil/foreign/occupation/hunger) | 0 | 3/3/3/0 | 3/3/6/4 | 4/3/7/6 |
| events | - | 41,770 | 51,706 | 47,713 |
| of which `claim.deposited` | - | 39,212 | 48,001 | 44,110 |
| `stores.changed` / `yield.taken` | - | 77/14 | 79/14 | 87/25 |
| `requisition.taken` / `transfer.made` / `exchange.made` | - | 0/0/0 | 1/0/0 | 4/1/0 |
| `hunger.began` / `hunger.ended` / `dearth.began` | - | 0/0/0 | 4/0/0 | 2/4/0 |
| `body.changed` / `condition.band_crossed` / `person.died` | - | 4/0/0 | 30/7/0 | 35/4/0 |
| `card.drawn` / `card.spell` | - | 1/0 | 1/1 | 1/0 |
| `migrate.refused` / `residence.changed` / `travel.moved` / `travel.blocked` | - | 1/1/13/14 | 10/1/26/10 | 11/3/22/14 |
| `army.arrived` / `siege.pressed` / `rung.seized` / `rung.razed` / `riot.made` | - | 3/1/2/0/0 | 4/0/1/1/1 | 2/1/0/0/0 |
| `compliance.withheld` / `duty.lapsed` / `term.matured` | - | 6/0/0 | 17/0/158 | 19/13/394 |

The "hunger" count in the troubles rows includes ended rows. `hungry` in the printed line lists towns with a standing hunger on the log.
Full output: `/tmp/claude-0/s/620542526540/scratchpad/settlements_run.out` (session scratch, not kept).

## Looked for and not found

| state | what was searched |
|---|---|
| A count of seasons of stores left, per household, territory, duchy or realm | `hunger`'s `cover` is per settlement only and no decision reads it; `failed_harvest_at` (2 seasons) has no caller; `_short_of_a_years_food` is yes/no per town |
| A store TREND (stores falling for n seasons) | no field or query; `stores` is overwritten; grepped `trend`, `falling` in `wq` |
| Household-level hunger | `hunger` raises for any rung that is not a settlement (`wq:3600`) |
| Territory, province, duchy or realm hunger | only the realm `dearth` (share of towns) |
| Tax, tithe, rent, toll, tariff, debt, arrears, wage as a flow | `rosters.yaml`, `verb_table.yaml`, `wq`, `fixtures.py` |
| Refugees, displaced people, homelessness of a town | no field; `migrate` and razing only move or orphan edges |
| Epidemic or outbreak with spread and end | `deck/sickness.yaml`, `bodies.spell`, `body_hazard`: single-season card effects and per-person draws |
| Unrest, discontent or temper of a place | person-side `stability` only |
| Billeting, forage, requisition by an army where it stands | `matter._standing_ration` says the occupied town is read nowhere |
| A place's count of changes of hand | only the head seat's (`_changes_of_hand`) |
| Church land claim or holy place as a state | see the church table |
| Watch or police as a body | guards are sworn persons present (`guards_at`); no watch roster |
| Births or deaths counted by place over time | only `weight.changed` and `person.died` Events |

## Names that mislead

| name | what it promises | what it does |
|---|---|---|
| `hunger` (band `starving`) | famine | ANY unmet unit of any eaten kind (grain or salt) makes a town `starving` |
| `price_of` | a market price | a ratio read only by `exchange`; all base prices equal |
| `levy.shirked` | a tax unpaid | the Failure band of `recruit`: troops not raised (`verb_table.yaml:3347`) |
| `upkeep_due` | the upkeep a seat owes | always off: `upkeep_lead` ships `None` (`fx:2246`) |
| `lattice_coupling` / `_ruptures` | the land breaking | returns nothing at shipped 0 |
| `territory_yield_scale_of` | a territory's harvest scale | 1.0 unless a build-time tensions card set it |
| `stability` | how stable a place is | count of signs ONE person has heard about it |
| `fortification_of` | walls | garrison Sites' condition; on `v19-rising`, riots read soldiers instead |
| `seasons_of_year` `want`, `yield` | seasonal eating | `want` is 1.0 in all four seasons; only `yield` differs |
| `wear_per_season` | things wear | only two kinds of torn ground wear; fields, walls, harbours do not |
| `dues` (query) | taxes owed | deeds a paper's clause binds a person to, not yet done |
| `provinces_of` | a province rung | computed from current holders |
| `enclosing_province` | the province | the town's own territory today (`wq:4976-4981`) |
| `season_spell` | a spell of illness | the year's regional weather term (`spell` in `bodies.spell` is illness) |
