# Slice A — material economy and settlements (tree 303638db, read-only)

Handles the three rulings of 2026-12-26: ED-SE-0099 (§5), ED-SE-0100 (§6), ED-SE-0101 (§7). The smithy trace is §3.

R = `engine/season/rosters.yaml`, F = `engine/season/data/fixtures.py`, M = `loop/matter.py`, FX = `loop/effects_economy.py`.
"Ran" = `build_realm(0)` + 3 seasons, automatic chooser, one seed. Everything else is "read".

## 1. Map
- One stock: `Rung.stores` (kind -> int, per place). 13 `matter_kinds` (R:2524): grain, salt, timber, ore, coin, `arms`, 4 weapon kinds, 3 harness kinds.
- `Site` (kind, place, condition 0..1000); 18 kinds. Yields (R:5967-5977): harbour grain 40 + salt 45; field grain 40; seam ore 50 + timber 10.
- Each season MATTER: cohorts eat grain 10 / salt 5 per weight (R:2904) -> hunger, body, death; Sites yield base x condition x weather x hands (`modules/settlements/produce.py:52`); Sites wear; grain spoils 5%.
- Acts: transfer, exchange, requisition, found, build, work, restore, sabotage, raze, riot, march; `craft` withheld (F:1473).
- Readers of matter: hunger (grain, salt), field ration (grain, F:1050), price_of (trade rate), works price (timber, ore, grain), kit_of (weapons/harness, personal fights only).

## 2. Player contact
- Chooses: the act, from a ranked list. Operands are filled for them: kind from their news else `grain`, amount 1, return kind `salt`, return amount 1 (`decision/options.py:2071-2081`; F:712-725).
- Sees: claims about stores; the automatic stock report carries only `grain` (M:92-104).
- Cannot choose: what a place produces, what is built (only 5 authored works, `venues.yaml` planned_works), what weapon anyone carries, any price or money.
- Can predict: little. Yield is a 4-way weather draw x condition x hands.

## 3. Smithy -> weapon, traced
What it takes today:
1. A `smithy` Site. 5 exist at build from venue rows (`boot/realm.py:1987`); a sixth is a planned works (`venues.yaml:222`), price timber 10 + ore 10 (R:2804).
2. `craft`: actor present, condition >= 500, the Site's OWN rung holds ore 1 + timber 1 per unit (R:2828; FX `_eff_craft`). Product: `arms`.
3. `craft` is in `withheld_verbs` (F:1473; `decision/options.py:278`): nobody can form it.
4. Ran: the 5 smithies stand on building-hearths holding only one dagger; `makeable` = 0 at all five, nobody present. Ore and timber sit on settlement rungs.
5. `arms` is read by nothing: `arms_kinds` maps no Combatant field to it (R:2545-2580 names only `arms_*`/`harness_*`); only its `price_base` row mentions it.

So a smithy produces no weapon that exists in play. What fights read is different: `world_q.kit_of` takes the highest-ranked `arms_*`/`harness_*` kind stocked where a person holds or lives (`world_q.py:7679-7713`). Those are seeded once at build (`seed_arms`, `boot/realm.py:2705`), never made, eaten or spoiled. Ran: kits = 56 spear+light, 39 dagger+light, 5 others; totals unchanged after 3 seasons (one spear and one harness gone). Battles do not read them (troop loadouts come from the troop table; `kit_of` is called only by `seam/wrappers/combat.py` and an armed check).

## 4. Item table
| id | item | distinguishes | writes | read and changes an outcome | chosen / seen | class | candidate | ruling |
|---|---|---|---|---|---|---|---|---|
|E1|grain|food stock|produce, debit, spoil, moves|hunger, famine, field ration, price, hearth stake|seen via claims|STRATEGIC|KEEP as Food|SE-0097, 0101|
|E2|salt|2nd food need (5 vs grain 10)|harbour yield; debit|hunger per kind; `exchange` default return|seen as claim rarely|REALISM|PROXY into Food unless wanted as a trade good (see T7)|SE-0097/0098 name "food and salt"; 0099 leaves open|
|E3|timber|raw stock|seam yield|works price only (+ withheld craft)|no|REALISM|CUT stock; territory "wood" level|SE-0099|
|E4|ore|raw stock|seam yield|works price of 7 kinds (+ withheld)|no|REALISM|CUT stock; territory "iron" level|SE-0099|
|E5|coin|money|nothing (no mint Site; craft withheld)|price_of/exchange only if held|no|missing|DEEPEN as money/wealth|SE-0101|
|E6|`arms`|smithy product|withheld craft|NONE|no|BOOKKEEPING|CUT, or make it the `equip` input|—|
|E7|4 weapon kinds|fight physics, ranked|build seed only|personal fights (large effect: spear beats longsword .915, R:2557)|NO choice; auto best|CUSTOMIZATION held as inventory|DEEPEN: a person's/unit's chosen loadout, gated by place access; drop unit counts|brief's presumption|
|E8|3 harness tiers|armour|build seed|personal fights|no|CUSTOMIZATION|DEEPEN with E7|—|
|E9|store counts of arms (263 daggers)|quantity|seed|only ">0" read (`_ranked_arms`)|no|BOOKKEEPING|PROXY presence flag|—|
|S1|Site kinds harbour/field/seam|what a place yields|world-gen|produce|no|STRATEGIC|field+harbour -> territory arable/fishing level; seam -> CUT|SE-0099/0100|
|S2|Site condition on producers|0..1000|wear 10/season, work, restore, sabotage, riot, raze, storm card|yield|acts choose restore/work|REALISM (soil/deposit state)|CUT wear on field/seam/harbour; keep damage-by-act as temporary|SE-0099, 0100|
|S3|wear_per_season (R:2636)|rate per kind|—|M:1459-1479|no|REALISM|CUT for producers; fabric wear is a separate call|SE-0099/0100|
|S4|site_crew 2 + labour ratio (R:2670)|hands|M via `labour_ratios`|every yield; levies cut farm output|no|mixed|FOLD into cohort size: one "men away at war" penalty; drop crew table|SE-0097 "interact with cohort size"; note at R:2673: stocks fell 14-15%, no hunger band moved|
|S5|store_spoil (grain 50 per mille)|loss|M spoil step|grain stock|no|BOOKKEEPING|KEEP only as the surplus sink, or PROXY cap on stores|assumption (R:2674-2690)|
|S6|price_base / price_of (R:2692)|13 equal bases x need/stock|—|`_eff_exchange`, `unfair` obstacle|no|STRATEGIC|KEEP the query; CUT the 13-row base table (all 1000)|—|
|S7|works_cost (R:2759)|per plan, always 10|—|found/build|no|BOOKKEEPING|PROXY: one wealth cost + territory access check|SE-0099 by implication|
|S8|works_outlay bands, carried/consumed split|8 per-mille cells|—|`_cost`|no|BOOKKEEPING|FOLD: success builds, failure loses the price|—|
|S9|recipes (R:2810)|2 rows|—|withheld craft|no|BOOKKEEPING|CUT (both)|SE-0099 by implication; finished goods not settled|
|S10|capacity_floor / dwellings (263 Sites)|1 per hearth; never wears|world-gen, build|`capacity` -> migrate refusal|no|BOOKKEEPING|PROXY: a capacity number per settlement (8+ zero rows in table)|`ED-SE-0055` (Jordan: capacity counts dwelling Sites) protects|
|S11|garrison condition|fort strength|march Invested, restore|`fortification_of` in battle|yes (besiege/restore)|STRATEGIC|KEEP|ED-IN-0279(a)|
|S12|training Sites ×4|which troops trainable|endowment|`recruit_limit`|indirect|STRATEGIC/CUSTOMIZATION|KEEP|ED-IN-0306|
|S13|church kinds ×3 floors, mint, calamity grounds ×3|flavour kinds|—|owner; no yield; floors emit crossings|no|WORLD DRAMA|out of slice; no material effect|—|
|H1|hunger bands starving/fed/empty; famine_loss 250; body_step 10; severity draw|hunger|M|growth, sickness, death, migration|seen|WORLD DRAMA|KEEP bands; severity draw + per-head body are finer than "enough or not"|SE-0097, H-529|

### Would merging a good change any outcome?
- timber with ore: only the split "fabric wants timber; military wants timber+ore". Both are always supplied together by every seam in a 5:1 ratio, so no place can have one without the other. No visible difference.
- salt into grain: yes. Unmet is per kind (`world_q.py:3215-3231`). Ran (next draw, settlements): season 1: 1 town short of salt only, 4 of grain only, 2 of both, 29 fed; season 2: 3 salt only, 1 grain only, 3 both, 25 fed; season 3: 1 salt only, 4 grain only, 1 both, 25 fed. Settlements with no eaters rose 4 -> 9 over the three seasons (cause not checked: death or migration). A single Food would remove the salt-only famines; whether a player could tell why is not shown by the band (`starving` names no kind).
- coin: no outcome (none exists). `arms`: none. Weapon kinds: yes (fights). Harness tiers: yes (fights).

## 5. ED-SE-0099 (natural resources are a territory property) — every place the code does otherwise
| place | cite | coverage |
|---|---|---|
|seam yields counted ore/timber every season|R:5971-5973; produce.py:52|DIRECT (mined/grown, counted). Ran: ore 750 -> 2117, timber 150 -> 374 in 3 seasons; nothing draws them down to matter|
|a seam yields both, fixed 5:1|same; endowment R:2849, 2861|DIRECT: cannot express "lots of wood, no iron"; T4 "highland timber" is a seam|
|seam condition wears 10/season to 0, no regrowth|R:2638; M:1459-1479|DIRECT (depletion)|
|`deep_mining` 700 / `surface_gleaning` 50 floors, crossing Events|R band_floors (5978-)|DIRECT|
|work/restore/sabotage/riot raise or lower a seam|FX `_eff_work`, `_eff_restore`, `_eff_sabotage`, `_eff_riot`|BY IMPLICATION (extraction/upkeep as an act); sabotage-as-temporary-disruption is arguably fine|
|seam crew of 2, hands scale its yield|R:2670-2672|BY IMPLICATION|
|seam count per settlement (T17 two)|R:2833-2865|BY IMPLICATION: a count is an abundance level, but it sits on settlements, not territories|
|works_cost consumes raw stocks|R:2759-2809|BY IMPLICATION|
|recipes consume ore/timber|R:2810-2832|BY IMPLICATION (withheld anyway)|
|price_base rows, spoil rows (0) for ore/timber|R:2705-2706, 2688-2689|BY IMPLICATION|
|`valley.yaml` seeds ore/timber stores|`valley.yaml:20`|BY IMPLICATION|
|salt from harbours|R:5970|OUTSIDE (food/salt)|
|coin from ore at a mint|R:2824|OUTSIDE (money); input side by implication|
|garrison condition, building wear, calamity grounds|R:2636-2660|OUTSIDE (structures)|

Tension for the adjudicator: SE-0101 keeps per-settlement goods stores; SE-0099 removes resources "counted". Reading that satisfies both: abundance belongs to the territory; a settlement may still store traded goods.

## 6. ED-SE-0100 (food = arable land, season, weather good/ordinary/bad)
| mechanism | cite | inside / finer |
|---|---|---|
|field Sites per settlement (T5 two)|R:2850|INSIDE as arable amount; finer in being per-settlement Sites with ids|
|field/harbour condition, wear 10/season|R:2652, M:1479|FINER: soil state. At 10/season a field reaches zero yield in 100 seasons (25 years) unless someone restores it (arithmetic)|
|work/restore/sabotage/riot/raze on fields|FX|FINER (tending soil); war damage to a harvest is a judgement call|
|yearly season cycle|R:2944-2947: every `yield` 1.0|MISSING: the cycle is built and switched flat; 4 equal harvests a year. Swept arm winter 0.25 unshipped (R:2930-2943)|
|harvest draw per territory per season, 4 bands 1.25/1.0/0.8/0.4|R:2960; `world_q.py:2142`; F:623|FINER: four grades, ruling names three|
|regional one-year spell -1/0/+1 on the obstacle|F:630|FINER: a second weather term (but it gives persistence)|
|drought card|`deck/weather.yaml`; `drought_on`|INSIDE (bad weather) as an event|
|granary rot card, grain spoil|deck; R:2686|OUTSIDE growing (storage); finer than needed|
|storm on the quay (harbour condition down a band)|deck|FINER (infrastructure state)|
|hands ratio on crops|R:2672|OUTSIDE the three named; war-levy effect worth one line, not a crew table|
|harbour "grain" (fish), weather-scaled as `grown`|R:5969, R:2543|MISMATCH: sea food modelled as crop|
|`territory_yield_scale` (card scale)|F:642, `()`|inert|
|per-head hunger loss, severity draw, spoil, ration|F, M|eating side, not covered|

## 7. ED-SE-0101 (trade; surplus and deficit in goods and money)
Exists today:
- Per-place stores; `transfer` (one way), `exchange` (two way, price = local need/stock ratio, `world_q.py` `price_of`, FX `_eff_exchange`), `requisition` (lord takes), raze sack share.
- Free automatic movement of food and salt between towns (`modules/settlements/larder.py` `beyond`; SE-0098), cut off by war. No payment, no debt, no exporter's consent.
- Ran, 3 seasons, 3,476 acts: transfer chosen 3 times, exchange 3, requisition 0; NO `transfer.made`, `exchange.made` or requisition success at all (transfer failed 3/refused 6; exchange declined 3/refused 11; requisition.unlicensed 100). No person moved any good.
- When formed, a computed trade is 1 unit for 1 unit (F:716, `options.py:2081`), normally grain for salt, since only grain is reported.
Money: a `coin` kind with a price, and nothing else. No source, no holder (ran: no coin key in any store at build or after), no tax, toll, wage, income, spending or debt. Office `upkeep` is 1 unit of any kind paid by transfer (`world_q.py:5389-5415`), and its own docstring says no computed act creates the obligation (`FX _renewals`; not re-verified).
Deficit: stores cannot go below zero; the only deficit represented is unmet food.
Missing for the ruling: (a) money or a wealth proxy with a source and a use; (b) income and spending per settlement; (c) deficit as a state (negative, debt, or a level); (d) a trade that happens without a person choosing 1 unit, or amounts sized to the need; (e) news of kinds other than grain; (f) a reason to hold non-food goods.
Note: no `prosperity` stat exists in `engine/season/` (grep), so "abstract into Prosperity" (`.audit/…/45_hidden_longfuse_stats.md:11`, a session's report of Jordan's ruling) has no target to fold into yet.

## 8. Top findings (worst first)
1. **The smithy chain is entirely dead, and weapons are not made at all.** §3. Overturned by: a run with `craft` unwithheld showing `goods.made` AND something reading `arms`. The second is impossible by the roster as written.
2. **No goods trade happens.** Trade verbs exist and never succeed; amounts are 1; money does not exist. Overturned by: a seed or seated play producing `exchange.made` at a size that changes hunger.
3. **Raw materials are pure accumulation.** Ore +456 a season against a lifetime demand of five authored works (ran). Nothing reads how much is held beyond ">= 10". Overturned by: a computed producer of new works (ED-IN-0297 is open: where a works comes from).
4. **The depth that should be customization is inventory.** Weapon and armour differences are strong in a fight, but the player cannot choose them: kit = best-ranked item in a building's store. No `equip` act (grep of verb table: none). Battles ignore it.
5. **The season cycle Jordan asked to respect is off, while finer things are on** (soil wear, four weather grades plus a spell, hands ratio, spoilage). §6.
6. **One quantity, two methods: arms.** `arms` (smithy) vs `arms_*`/`harness_*` (fights) vs troop-table loadouts (battle). Three representations of a weapon that never meet (§0.06 S).
7. **Production detail nobody chooses or reads as detail:** Site-per-resource with condition, wear, crew, floors, price bases (13 identical), works bands. All "[ASSUMPTION]" numbers; a territory level per resource would give the same player-visible result (salt split excepted).

## 9. Fine as it is
- Per-settlement stores: required by SE-0101, and by A-116 ("A town can hide grain").
- `hunger` three bands and cohort growth/loss: directly implements SE-0097; drama without the player.
- Cut-off by war/siege feeding into hunger: the strategic lever food should be (SE-0098).
- `price_of` as a computed query, stored nowhere: cheap, legible, needs only an actual trader.
- Garrison condition and training Sites: build choices that change battles and recruitment.
- Conservation in transfer/exchange: no defect found.
- `march` ration from stores: ties war to food (read only; field_provisioning is False, standing_ration True).

## 10. Not checked
- The second 3-season run (salt split) used the same seed and chooser; it also logged no `transfer.made`, `exchange.made`, `rung.founded`, `site.built` or `goods.made`. It is a repeat, not an independent sample.
- Seeds other than 0; runs beyond 3 seasons; a seated-player session; `play_surface` output (so "what the player sees" is read from the claim path).
- `march`'s ration debit amounts; `raze` sack in a run; calamity wear (coupling 0).
- Venue files beyond smithy/works rows; `modules/mass_battle` loadout code (read the recruitment head only).
- Whether `famine_loss`/growth make cohort size respond visibly to food (SE-0097's second sentence).
- Test suite not run. Nothing in the repo edited.
