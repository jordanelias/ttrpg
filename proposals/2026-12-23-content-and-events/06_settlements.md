# Settlements, territories and households

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.

"Observed" or [run] means seen in the running game, mostly at one world seed; other marks mean read in code or in a document. Anything marked PROPOSED INFILL is neither canon nor Jordan's statement. The Valoria wiki, the root of the lore (ED-WR-0081), has not been read, so a difference from early writing is a lead to check against it.

Read-only research, 2026-12-24. Branch `claude/hopeful-heisenberg-8v2k8d` at cc2f75c8e. No tracked file changed (three branches were fetched).
Marks: **[run]** seen by building the world (`build_realm`, seed 0 unless said); **[code]** read in code or data; **[doc]** read in a document (intent only, CLAUDE.md §0.05).

## Main findings

1. Two towns mostly differ only in name. On buildings, sites and stores the 37 canon settlements are 15 kinds; 8 towns are exact copies. [run]
2. The Varfell seat (Sigurdshelm) is a copy of the capital, with a "Royal Court", "Chancery" and "Cathedral". [run]
3. A settlement record holds an id, a kind and stores. Its name, description, stats and controller never enter the world. [run, code]
4. No canon settlement, quarter or household has an official or holder, though Mayor, Community Leader and Family Head were ruled as titles (2026-09-02). [run, code]
5. The design has local officials, magistrates, guild forums, sub-places (ford, shrine, parliament, lodge) and per-settlement temperament. None is in the game. [doc, run]
6. Nobody has designed what a place looks like, its year (market days, feasts), its local law, its households, or its past. [doc search]

## (a) A settlement in the running game

### Counts [run]

| thing | count | note |
|---|---|---|
| settlements | 38 | 37 canon, 1 foreign (Altonian) |
| quarters ("community") | 60 | set by settlement type |
| buildings ("hearth") | 211 | set by settlement type |
| sites | 335 | dwelling 211, worship 37, garrison 37, harbour 15, seam 15, field 13, school 3, barracks 3, templar quarters 1 |
| persons | 100 | 46 named, 54 population cohorts |
| offices | 34 | 23 seated at a territory, 5 duchy, 4 realm, 2 settlement (both foreign) |
| propositions (goals, claims about what ought to be) | 71 | 1 is about a settlement |
| records | 7 | 5 planned works, 2 armies |
| dated things | 0 | |

- On buildings + sites + stores: **15 distinct kinds**; the largest is **8 identical towns** (S-002, 003, 019, 020, 028, 032, 033, 034). Adding cohort creed, heritage and temperament gives 29. [run]
- The rung (the world's object for a place) carries `id`, `kind`, `stores`. The name survives only in the cohort's display name (`engine/season/boot/realm.py:2497`). [code]
- Buildings come from `engine/season/venues.yaml` by **type**, not by place. Sites come from `rosters.yaml: site_endowment` by **territory**; its per-settlement override map is empty. [code]
- Every population cohort has weight 2: the capital's people are the same size as a hamlet's. [code]
- Stores at the start are one season of the site's yield. There is no food difference beyond site type. [code]

### Written in the data and never read [code, grep over engine/, modules/, tools/, systems/*.py]

In `systems/settlements/valoria_geography_v30.yaml`: every `description`; settlement `stats` [Prosperity, Defense, Order]; `controller`, `controller_subordinate`; territory `region`, `sub`, `fort_level`, `spiritual_weight`, `proximity_calamity`; `poi_catalog` (counts only, no names); `radiation_bands`, `altonian_passes`, `bridges`, `forgetting_zone`, `vision_range`, `march_budget`, `scale_anchors`. Code to price a journey from `settlement_adjacency`, settlement `coords` and the terrain cost table exists (`engine/season/data/geography.py`, `route_over`) but is switched off (`route_pricing="off"`); an older list (`proposals/2026-11-04-content-parameters-docket/03_geography_territory.md`) still calls those unread.

### Territory and household

- **Territory:** id, kind, stores, one holder (a `hold` tie from the geography's `faction`), and a temperament (two numbers) that every cohort in it inherits. Region, spiritual weight and calamity nearness are unread. [run, code]
- **Household:** a household is a building. 21 of 211 have anyone living in them; one holds 10. Cohorts live at the settlement, not in households. There are 14 kin ties in the whole realm. No household has a head seat. [run]

### Troubles

One "tension" card of six is drawn per world (`engine/season/tensions.yaml`). The six touch: the royal seats, a lean harvest on Feldmark's territory, Valorsplatz, Gransol, Grauwald and Oastad's territories, and the parliamentary clerk. So one trouble per world, and most settlements can never start with one. [code] Later troubles can only come from the general systems (hunger, war); I did not run seasons to see which arise.

### Worked example 1: Goldenfurt (S-006, town) [run]

- **Has:** 7 buildings (moot hall, chapel, guildhall, market, workshop, inn, cottage); a field, a chapel (worship, condition 650), a garrison, 7 dwellings; grain 40, 2 spears, 2 light harness; 4 named people (Joren Bergvall, Dalla Virke, Annika Feldhaus, Vidar Haldorsen); a northern-Einhir, orthodox cohort.
- **Data says of it and the world lacks:** "Tolled river-ford town; Guild toll dispute is the settlement's defining tension." There is no ford, river, toll or dispute. [run, code]
- **Design has for it and the world lacks:** a whole worked slice (`.designs/systems/settlements/goldenfurt_slice/`): magistrate Hedda Vorn, grainmaster Orsk Tallow, a curate, a smuggler, a Restoration elder, a bailiff, 28 event cards. None of those people exist in the game. [doc, run]

### Worked example 2: Oastad (S-034, town) beside Sigurdshelm (S-031, seat) [run]

- **Oastad has:** the standard town buildings; harbour (grain 40, salt 30), chapel 650, garrison, 7 dwellings; two cohorts (southern Einhir leaning to the Restoration, and northern); no named person.
- **Lacks:** the shrine the design gives it (§2.2 sub-features), fishing, any sign that it is the southern gate to the ruined land.
- **Sigurdshelm has:** Royal Court, Chancery, Cathedral, barracks, guildhall, river wharf, market hall, scriptorium, townhouse; harbour, school, worship, garrison. **Identical to Valorsplatz.** Its own description ("Varfell seat. Vaynard's court. Private Collection housed here") changes nothing.

## (b) Described somewhere, missing from the game

Status: **R** = ruled by the owner; **D** = designed, not built; **N** = no design found. "Reader" is what would use it. There is no player view in this repo, so "how a player meets it" means the scene, person or choice the engine could then offer.

| content | where written | status | data file that should own it | reader, and how a player meets it |
|---|---|---|---|---|
| Mayor per settlement | `offices.yaml` `titles:` (owner, 2026-09-02) | R, no seats | `offices.yaml` seats (or generated per type) | seat verbs (issue, determine, convene): someone to petition, accuse before, or unseat |
| Community leader, family head | same | R, no seats | same | a quarter's or household's spokesman |
| Lord per territory / Count per province | same | R; only holds exist, no Lord or Count seat | `offices.yaml` | conferral and revocation chain |
| Settlement's own temperament, aggregating upward | generator §7 (ruled 2026-07-13) | R, waits on the scale ladder ruling | `cohorts.yaml` | `decision/`: towns in one territory would argue and choose differently |
| Troops levied from a settlement as its own stock | SE research M-SE-9 quoting owner 2026-10-16 | R, unbuilt | `cohorts.yaml` / settlement record | `levy`, mass battle |
| 1-2 local actors per settlement (elder, magistrate, merchant, priest, artisan, farmer, fisher, miner, healer) | `settlement_layer_v30` §4.5 (canonical 2026-04-17) | D. 16 of 37 have any named person, 21 none | `npcs.yaml` / cast | decisions, contests: a face and a witness in every place |
| Civil magistrates and Praefectures (local government), Rectorates (courts) | `worldbuilding_v30` §6.1 | D | `offices.yaml` | hearings (`determine`); today no local bench |
| Löwenritter arms: Knights of the Peace (road patrol, local disputes, law), Royal Investigators | `worldbuilding_v30` §4 | D | `offices.yaml`, garrison sites | patrols, a second law-keeper against the local one |
| Guild Forum per city, five-master Council per guild, burgher status, membership roll | `worldbuilding_v30` §5-6; integration v1 §5 | D. Only two guild seats at duchy level | `offices.yaml`, `npcs.yaml` | guild contests, `tie` to a trade, admission as a goal |
| Sub-places: Valorsplatz palace/riverside/cathedral; Gransol parliament/market/lake harbour; Ehrenfeld citadel/Riskbreaker barracks; Grauwald hidden lodge; Oastad shrine; Himmelenger cathedral/city/seminary; mines | `settlement_layer_v30` §2.2 (PP-726 made them districts) | D. Himmelenger partly (by type); the rest generic or absent | `venues.yaml`, keyed by settlement id (no such block today) | scene venues; who is present; what can be searched |
| Ford, toll, bridge, market, granary as working places | geography descriptions; §4.3a granary 0-3; governance redesign | D. Site kinds lack them; Feldmark's planned "granary" is built as a household | `rosters.yaml` site kinds and yields | `transfer`, a toll as a standing rule. An open verb proposal notes no verb changes a standing rule |
| Church infrastructure on four axes (building rank, Templar station, inquisitor base, Church governor); parish social services | `settlement_layer_v30` §1.5-1.7 | D. Only a chapel/church/cathedral condition number and one templar quarters | `venues.yaml`, `offices.yaml` | church contests, charity, heresy search |
| Einhir sites with a state (intact, damaged, destroyed) that the Church can destroy | early territory compilation (2026-03-26); threadwork and fieldwork design | D, lost from geography | geography record + site kind | investigation, practitioners, a reason to fight over a hill |
| Secret societies and hidden houses: black market, information broker, thread exploitation site | §4.7-4.9 | D | `venues.yaml`, `npcs.yaml` | investigation |
| Charters and privileges (and their revocation), patron privileges, hereditary district councils | §3.3a-c | D (marked PROPOSED) | geography record or claims | contests over rights; revocation cost |
| Dearth chain, grain routes and food dependency | §4.3a-b | D (PROPOSED) | `rosters.yaml`, geography | hunger politics between towns |
| Settlement stats and legitimacy/popular support | §1.3, §1.8; geography `stats` | stats written, unread; per-settlement legitimacy retired (ED-SE-0007) | geography | none now; either read or delete |
| Named points of interest (2-6 per territory) | geography design; ED-507 | D, counts only | geography `poi_catalog` | search and discovery |
| Per-place starting history and troubles ("ledger": precedent, grudge, debt, compact) | governance redesign §1.6 | D | starting claims and `goals.yaml` | what people remember and cite in an argument |
| Local customs for ten places (toll weighing, harvest count, night vigil, mine descent rite, swearing of the burgher roll, shore shrine, weaving circle) and five local notables | `proposals/2026-07-17-cast-and-culture-expansion.md` C.3, B.3, deleted at cadf9c756 (`git show cadf9c756^:...`) | proposal, never ruled; dropped with no replacement found (`git grep` for its names finds nothing) | geography record, `venues.yaml`, `npcs.yaml` | the difference a visitor would feel |

### What earlier writing held that later rewrites dropped [doc, git history from 2026-03-25]

I walked the settlement-relevant files I could identify; this is not every commit.

- **Territory "special property"** (2026-03-26): one distinct effect per territory, with Stability and Guild Favour beside it. The April geography redesign gives none. No current per-place equivalent.
- **Einhir site states and Guild Favour per territory:** still mentioned in other design files, in no data.
- **Places:** Sudwald ("Thread Wound"), Korntal ("Einhir Heartland") and Schwarzmarkt (black market) are not in the current 17 territories.
- **Worldbuilding integration, v1 to v30:** privy councils of dukes and counts, county counts per duchy, the Riskbreaker recruitment pool (former criminals, guild dropouts, southern Einhir, disgraced nobles) do not appear in the current text.
- **Naval arm (Lions' Helm):** named, marked "no mechanics".
- **Settlement layer, first version to current:** section structure was kept and grew; I saw no dropped section at heading level.
- **Parliament:** later work on it is about moving territory by motion, not about who represents which town.

## (c) What nobody has designed

Searched `.designs/`, `canon/`, `proposals/`, `research/`. "None found" means those searches, not proof.

| gap | what I looked for | result |
|---|---|---|
| What a place looks like: materials, layout, walls, skyline | timber-framed, thatch, slate roof, palisade, town wall, brick | none found |
| A local year: market days, fairs, saint and harvest feasts | festival, feast day, market day, fair | a few general mentions; no per-place calendar outside the deleted proposal |
| Local law and custom: tolls, commons, inheritance, sanctuary, weights | bylaw, local law, custom | none per place |
| What a household is: size, head, servants, lodgers, inheritance | household | in the lines I sampled: ducal education and unit counting; nothing on what a home is |
| What ordinary people do: occupations inside a cohort | cohort fields | cohorts have heritage and creed only; labour does not feed output (research M-SE-5) |
| A past for each settlement: founding, sieges, fires, famines | founded in, founding of; settlement names in `canon/` | none found; canon names almost no settlement |
| Speech, dress, food by region | dialect, costume, cuisine | naming styles per duchy exist (Latinate, Hanseatic, Norse); nothing per place |
| The dead and the sick: burial ground, healer, almshouse | cemetery, burial, hospital | scattered mentions, nothing per place |
| Population size per settlement | cohort weight | a size tier exists in design (Weight, §1.8); no headcounts |
| Faiths other than the Church with a physical place | worship site kinds | only Church buildings; no Einhir shrine or Altonian rite |

### PROPOSED INFILL (the owner has stated nothing on these; none is canon)

| proposal | historical analogue | owner file |
|---|---|---|
| Officers by type: village reeve and hayward; town mayor, constable and churchwardens; fortress castellan; cathedral dean. Chosen yearly, so turnover is a local event | English manor courts elected reeve, constable, hayward, woodward yearly, fining for failure ([Yalding](https://spartacus-educational.com/YALDmanorcourt.htm)); churchwardens worked across parish and manor ([Cambridge](https://cambridge.org/core/services/aop-cambridge-core/content/view/B54CAEE9A3B92A11CF7629BC90EC129A/9781009311830c4_144-175.pdf/manorial_officeholding_and_village_governance_misconduct_and_landscape_control.pdf)) | `offices.yaml` |
| A weekly market and one dated fair for each town, held by custom or by charter; the difference is something to argue in court | chartered and prescriptive markets; fairs on a saint's feast ([gazetteer glossary](https://archives.history.ac.uk/gazetteer/glossary.html); Portsmouth 1194, [BHO](https://www.british-history.ac.uk/node/43505)) | geography record |
| Toll exemption as a named privilege some towns hold and Goldenfurt's collector contests | burgess freedom from toll, e.g. Southampton 1199 ([BHO](https://archive.british-history.ac.uk/node/43506)) | geography record; needs a standing-rule carrier |
| Mining towns (Halvarshelm, Erzbach, Schmiedhof) under their own mining law and court | Freiberg mining law (written 1307), Bergmeister, mining freedom ([Bergmeister](https://en.wikipedia.org/wiki/Bergmeister), [Bergordnung](https://en.wikipedia.org/wiki/Bergordnung)) | `offices.yaml`, `venues.yaml` |
| Households of about five with a head, sometimes servants or lodgers; fjord kin farms and lowland tenancies inherit differently | average size near five across different systems, with strong regional variation in form ([Hajnal](https://www.cambridge.org/core/books/family-forms-in-historic-europe/two-kinds-of-preindustrial-household-formation-system/4FB26592AACB692E6ED8137F53961F49), [Poland-Lithuania](https://resolve.cambridge.org/core/journals/continuity-and-change/article/rethinking-eastern-europe-householdformation-patterns-in-the-polishlithuanian-commonwealth-and-european-family-systems/F26526BB770FA50B028EA2D58EFD659C)). The fjord/lowland split is my extrapolation | cohort split into hearths at build |
| Two or three dated past events per settlement, written as claims people hold | town charters and their confirmations; `research/fa_se_historical_precedent_research_v1.md` (charters, granaries, conquest terms) | starting claims |
| Building stock by region: highland timber, fjord turf and boat-sheds, lowland brick, pass-fort stone | from my general knowledge; no source fetched or checked | geography record |
| Salt-pan village (Salgrund): shared boiling house with turns by household | from my general knowledge; my search did not cover it | geography, `venues.yaml` |

A cheap first step using slots that already exist: fill `site_endowment.settlement` overrides, add a per-settlement block to `venues.yaml`, and read `description`/name into the world. Each new site kind also needs a verb or yield that reads it, or it is decoration.

## (d) Contradictions

1. Geography design says Hafenmark is landlocked with no coast; Gransol is "West sea trade. Schoenland route" and gets a harbour. The only sea link in the map data is Valorsplatz to Schoenland. [doc, code]
2. Parliament: `venues.yaml` and §2.2 put it at Gransol; the worldbuilding Court Parliament sits with the Imperial Court in the capital; the one parliamentary seat (clerk) is at the capital's territory. [code, doc]
3. Löwenritter base is Ehrenfeld; the Grand Master and both Riskbreaker seats are at the capital's territory (T1). [code]
4. The Restoration leader is seated at T15, which has no settlement. [code]
5. Sigurdshelm, the Varfell seat, has a "Royal Court" and a "Cathedral" because both seats share one building list by type. [run]
6. Settlement types: the ratified list (§1.2: Seat, City, Town, Fortress, Port, Cathedral, Mine, Outpost) is not the data's (Seat, City, Town, Village, Fortress, Fortress-City, Cathedral-City). No Port or Mine exists. [doc, code]
7. Himmelenger, a cathedral city, is endowed as a mountain seam: it starts with ore and timber and no grain. [run]
8. Descriptions versus sites: Königsbrück "river-bridge" (no bridge), Salgrund "salt-pan" (same harbour as any port), Geirsvik and Oastad "fishing" (harbour yields grain and salt). [code, run]
9. Geography file keys territories as `provinces:`; province is also a different, unbuilt rung. [code]

## For social contests

A contest set in a town needs a bench or audience, people with standing there, a grievance, and something remembered. A settlement today supplies venues and a cohort; it has no local bench, rarely a local person, no local grievance and no local memory. This is my reading of the counts above; I did not audit the contest code. [run for counts]

## (e) Not checked

- Seeds other than 0 (except reading the six tension cards), and no seasons were run, so I do not know how places diverge during play.
- `systems/settlements/sim/`, mass-battle terrain beyond a grep, the Godot implementation repo.
- `valoria_political_hierarchy_v30`, `scale_hierarchy_v1` and the goldenfurt slice were skimmed or only partly read; `southernmost_v30` not read.
- Most of `.audit/` and `research/governance/`; most of `research/by_lane/SE_…` beyond verdict, sources and gap tables.
- The other two open branches beyond a keyword search of their changes; none appeared to add settlement content.
- History: I traced named files and terms, not every commit; the early `designs/batch_*` files were listed, not read for settlement content.
- Web sources were read as search summaries, not full pages.
