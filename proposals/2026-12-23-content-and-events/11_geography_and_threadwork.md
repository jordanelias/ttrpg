# Geography and maps; metaphysical stability and threadwork

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.
"Observed" or [run] means seen in the running game, mostly at one world seed; other marks mean read in code or in a document. Anything marked PROPOSED INFILL is neither canon nor Jordan's statement. The Valoria wiki, the root of the lore (ED-WR-0081), has not been read, so a difference from early writing is a lead to check against it.

Read-only research on `/home/user/ttrpg`, 2026-12-24. Nothing in the repository was changed.

Marks: **[run]** observed by running; **[code]** read in code or data; **[doc]** read in a document; **[hist]** historical or
physical-geography source; **PROPOSED INFILL** = my suggestion, nobody's ruling.

Path shorthands: `geo.yaml` = `systems/settlements/valoria_geography_v30.yaml`; `R/` = `.designs/systems/` (hidden, bannered
ARCHIVED-NOT-CANON); `season/` = `engine/season/`.

---

## 0. First findings

1. **The map picture is stale.** `systems/settlements/valoria_map_v30.svg` draws 36 settlements on an old numbering; `geo.yaml`
   has 37 on a new one. The same ID names different places. [run: rendered; code]
2. **The game loads very little geography:** each province's faction, and each settlement's name, territory and type. Coordinates,
   terrain, adjacency, water and the Calamity zones were not read in a build plus two seasons. [run]
3. **The game has no working stability measure or threadwork.** The old world-stability number was deliberately removed; its
   replacement is switched off; there is no Coherence; the one threadwork verb writes nothing and was never chosen in a
   four-season run. [code, run]
4. **Much is written.** Most gaps are "written but not held by the game".
5. **The owner has ruled** that threadwork is in scope (ED-WR-0010, 2026-09-15), that events no character causes are needed,
   including weather, climate, threadwork events and foreign powers (ED-IN-0517, 2026-12-23), and that the Calamity site is a
   former populated region (ED-WR-0076). None of the three is built.

---

## 1. Geography: what is written

| What | Where | Status |
|---|---|---|
| Coordinates, 17 territories, 37 settlements, 26 territory links, 55 settlement links, 8 terrain types and costs, one lake, one river, two bridges, two land passes plus a naval route, Forgetting zone, radiation bands, points of interest (counts only), vision and march budgets | `geo.yaml` | data file; marks itself PROVISIONAL (ED-779/PP-707/PP-709) |
| Physical geography in prose: peninsula narrowing south, northern mountain wall with Lowenskyst (NE) and Spartfell (NW) passes, Swiss-like Hafenmark highlands, Norwegian-like western fjords, Italian-like eastern lowlands, Lake Eidursjø, Southernmost, Altonia east and north, unnamed nations to the north-west, maritime Forgetting | `R/world/reference/geography_v30.md` + `_infill.md` | marked CANONICAL 2026-04-05, then archived: reference only |
| Settlement types, facilities, sub-features | `R/settlements/reference/settlement_layer_v30.md`, `valoria_political_hierarchy_v30.md`, `generation_sourcebook_v1.md` | design; archived |
| March and adjacency rules, territory temperaments | `R/settlements/reference/march_layer_v30.md`, `settlement_adjacency_v30.md`, `territory_temperaments_v30.md` | design; archived |
| Drawn maps | `valoria_map_v30.svg` (stale); `systems/world/adjacency_map.jsx` (territory graph, 26 links identical to `geo.yaml` [run]) | presentation |
| Earliest maps | map v2 (commit `b7226c0b5`, 2026-04-02: 16 territories, rivers Valoris and Vargard, "names provisional"); compilation Stage 7 (`4d1e3d0a5`, 2026-03-26: 15 territories, different names) | retired |
| Old-to-new name map | PP-493: Arcansheld→Ehrenfeld, Vargstad→Grauwald, Eidursjo→Rendstad, Nordhelm→Kronmark, Mittelmark→Feldmark (`registers/archive/editorial_ledger_archive_601_800.yaml`) | applied |

I found no climate description per region, no named roads, and no interior geography for any neighbouring land.

## 2. Geography: what the game holds

- `season/data/geography.py` is the one loader [code]. It offers neighbours, shortest path, terrain-priced routes and bordering
  territories.
- `season/boot/realm.py::build_realm` makes 17 territory places (plus one for Altonia, `terr_ALT`, from a roster) and 38
  settlement places [run].
- What a territory's ground produces (harbour, mine seam, field) is **not** in `geo.yaml`. It is a second table,
  `site_endowment` in `season/rosters.yaml` [code].
- Terrain travel pricing is shipped off (`route_pricing="off"`) [code]. Journeys still happen (4 seasons: 27 arrived, 68 blocked,
  100 turned back) [run], but distance on the map does not price them.
- Battles can read terrain and the river (`modules/mass_battle/terrain.py`) [code]; I did not observe it read in a tracked run.
- Weather is one random harvest draw per territory plus a year-long regional spell (`season/data/fixtures.py`
  `season_factor_draw`, `season_spell_draw`, both on). Every territory has the same odds, and **winter is identical to summer**
  (`season_terms` in `rosters.yaml`: all 1.0; a harsh-winter arm is written and not shipped) [code].
- No reader found for: `poi_catalog`, `radiation_bands` (tests only), `forgetting_zone`, `altonian_passes`, `march_budget`,
  `vision_range`, `scale_anchors`, `bridges`, lakes, province `fort_level`, `spiritual_weight`, `proximity_calamity` [code, grep].

## 3. Geography: contradictions

1. **SVG vs data.** SVG: 36 settlements, two of them in Askeheim (S-033 "Askeheim Ruins", held by the Wardens; S-034 "Askeheim
   Gate"). Data: 37, none in Askeheim; S-033 is Sundfjord, S-034 is Oastad. [code]
2. **Stale IDs in the instability rules.** `calamity_radiation_v30.md` makes outposts S-011/S-033/S-034 feel effects early;
   `threadwork_v30.md` §5.6 lists "Thread-active" settlements by the same old numbers. Those IDs now name other places (S-011 is
   Spelzdorf, a farm village), and no settlement in the data has type Outpost, so the early-onset rule hits nothing. [doc, code]
3. **Rings vs lists.** `radiation_bands` gives circles and territory lists; 8 of 17 territory anchors fall outside their listed
   circle. [run]
4. **Distance from the Calamity.** `proximity_calamity` says 4 for Gransol (T8) and Halvarshelm (T17); the band list, the table
   and the link graph all say 5. [run]
5. **Is Hafenmark on the sea?** "Landlocked, no coastal access" (`geography_v30_infill`); "West sea trade. Schoenland route"
   (`geo.yaml` T8) with a harbour in `rosters.yaml`; "Gransol is on a lake" (`settlement_layer_v30.md`), though the only lake on
   the map is at the other end of the country; and the canon timeline calls Hafenmark's old province "west-coastal"
   (`canon/03_canonical_timeline.md`). [doc, code]
6. **Scale.** `geo.yaml` says 16 px ≈ 1 league. With a 4.8 km league (my assumption) the mainland is about 350 × 755 km and
   neighbouring territory centres are 55–270 km apart (mean 139). The old Stage 7 rule is "one territory per day"; the march
   budget (500 px a season for the Crown) is under 2 km a day. Large pre-modern armies made very roughly 13–24 km a day
   [[marching-rate notes](https://acoup.blog/2019/10/06/new-acquisitions-how-fast-do-armies-move/);
   [appendix citing Engels, second-hand](https://lerugray.github.io/wargame-design-book/appendix_d_march_rates.html)]. All three
   disagree. [run arithmetic, hist]
7. `geo.yaml`'s link comment says 55 links, and its own breakdown adds to 56. The list holds 55. [code]

## 4. Geography: content missing for play

Owner = the file that should hold it. All infill is **PROPOSED**.

| Missing | Owner | What calls it | What it changes | Proposed infill and analogue |
|---|---|---|---|---|
| Regional climate and winter | `geo.yaml`, a `climate` key per territory | the season's harvest draw and `season_terms` | regions fail and prosper differently; neighbours suffer together; winter matters | west fjords: wet, mild coast, poor grain (western Norway); Hafenmark uplands: short growing season, snowbound (Alpine valleys); eastern lowlands: rich grain, river floods (Po plain); south: cold, blighted near Askeheim. Turn on the already-written harsh-winter arm. [hist: general knowledge, not re-checked] |
| Pass closure | `geo.yaml` `altonian_passes` | `geography.route_over`, the march verb | invasion and trade get a season | high passes shut in winter, as Alpine crossings did [hist, not re-checked] |
| Sea lanes and coasts | `geo.yaml` links of type `sea` (today only one, to Schoenland) | route finding, trade, envoys | fjord settlements linked by boat; east and west stay separate (already written) | carriage by water far cheaper than by land; Roman price data put river near five times sea and land many times more again [[Scheidel on the Price Edict](https://www.ancientportsantiques.com/wp-content/uploads/Documents/ETUDESarchivees/MedNavigationRoutes/ORBISprices-Scheidel2013.pdf)] |
| One agreed distance scale | `geo.yaml` `meta` | route pricing, march, news travel | journeys cost seasons sensibly | pick the league reading; price a day at about 20 km on a road; a season of marching then crosses the country |
| Neighbouring lands | a `foreign` block in `geo.yaml` | foreign-power event deck (ED-IN-0517), envoys and trade (ED-WR-0079) | events come from somewhere | Altonia (heartland by the NE pass, thin periphery by the NW: written); Schoenland (written); the north-western nations: **nothing said** beyond existence |
| Former settlements of the Calamity site | `geo.yaml` settlements under T15, marked ruined and unpeopled | `build_realm` (wound sites), expeditions | the Calamity has places to go to; replaces the stand-in `wound: {kind: harbour}` | restore the two old posts (Askeheim Gate, Askeheim Ruins) as Warden footholds, plus ruined Einhir towns in Locked, Snapped and Oscillating ground. Witness: "Cities stand intact" (`R/world/reference/southernmost_v30_infill.md`) |
| Points of interest | `geo.yaml` `poi_catalog` (counts only; names were deferred on purpose) | the `survey` verb (chosen 9 times in the run) | a survey finds a particular thing | one named thing per counted slot, drawn from the rationale column already written |
| Second river, roads, crossings | `geo.yaml` `water`, `bridges` | routes, battle terrain, supply | choke points | restore the River Vargard from map v2, if the owner still wants it |

---

## 5. Threadwork and stability: what is written

| Subject | Where | Status |
|---|---|---|
| What threads are, practitioners' reach, co-movement, Coherence, Gaps, Locked Zones, Mending, the Calamity | `canon/philosophy/` (`02`, `05`, `06`, `07_drift`, `08_history`, `RULINGS.md`) | **ruled** canon, 2026-09-07 to 09-09 |
| Operations (Leap, Weave, Pull, Past-Pull, Lock, Dissolve, Mend), eligibility, pools, obstacles, fatigue, costs, visibility | `R/threadwork/reference/threadwork_v30.md` | design; its Coherence part is superseded by the rulings |
| Uses by subsystem (combat, trial, battle, investigation, politics, economy) | `threadwork_applications.md`, `_part2.md` | **proposed, held back** (ED-WR-0010); scope itself ruled in |
| World stability 100→0: Stable 100–80, Strained 79–60, Fragile 59–40, Fractured 39–20, Critical 19–1, Rupture 0; sources of loss and gain; how common people perceive each band; faction responses | `threadwork_v30.md` §5 | design |
| History of the number from the Calamity (5) to game start (72), Warden recovery, per-distance cultural memory | `R/world/reference/ms_trajectory_v1.md` | marked canonical, archived |
| What each band does at each distance from Askeheim; settlement-type buffering; a one-time Surge at ≤10 | `R/world/reference/calamity_radiation_v30.md` + `_infill` | design |
| The Southernmost: three kinds of damaged ground, expeditions, Forgetting, repair ritual | `R/world/reference/southernmost_v30.md` + `_infill` | design; still uses the older rising "Thread Tension" |
| Church response: heresy investigations, Inquisitor ladder, attention per territory, the doctrine that stops sensitivity developing | `R/factions/reference/faction_politics_v30.md`, `canon/philosophy/08` §8.8, `R/overview/reference/clock_registry_v30.md` | mixed |
| Wardens | `R/npcs/reference/edeyja_npc.md`, faction politics §2.7, campaign architecture Part 6 | design |

## 6. Threadwork: what the game holds

- One verb, `thread_read` (needs sensitivity 30): emits a finding, writes nothing, and states itself that co-movement and
  Coherence cost are not expressed (`season/verb_table.yaml`). Four of 100 people qualify (35, 50, 60, 75). In 4 seasons at
  seed 0 it was **never chosen**. [run; one seed]
- A list of the seven operations exists with no verb using it ("the thread rows are B35's") [code].
- Aims such as `heal_calamity`, `revive_einhir`, `hide_thread_truth` exist in the roster [code].
- **World stability:** no number. It was struck on purpose ("the season has no clock", plan positions 27/29a; the stored
  scalar was rejected as "a fourth clock"). Its replacement, **lattice coupling** (broken sites drag down sites in bordering
  territories), is built, shipped at weight 0, and has nothing to start it: no site stands in T15 and the world wound is off
  (`season/loop/matter.py`, holes H-235/H-236) [code, run].
- `references/module_contracts.yaml` still declares the stability clock as owned by `systems/overview/sim/ms_track.py` — a
  second, older account [code].
- Coherence: a model under `systems/threadwork/sim/` that the season loop does not call, and that is still the replaced
  "depleting track" shape (ED-WR-0010 says so). [code, doc]
- Church and Wardens: inquisition proceedings exist in the social-contest data; I found nothing in them that turns on
  threadwork. There is no Warden faction; I found only two named Wardens. [code]

## 7. Threadwork: contradictions

1. **Start value:** 72 (`canon/03`) vs 60 (`clock_registry_v30.md`, `glossary.md` TTRPG column), and the registry says it decays
   where the trajectory says it has been recovering for 250 years.
2. **What happens at 0:** "campaign ends" (`threadwork_v30` §5.3, glossary) vs a survivable "Post-Calamity era", with the only
   ending after 10 seasons at ≤5 (`peninsular_strain_v30` §6.4; `victory_v30` "No shared loss").
3. **Calamity mechanism:** `canon/03` still says the working's output inverted; `canon/philosophy/08` §8.1 rules that account
   **not canon** (tensile failure from sustained holding).
4. **Forgetting:** the ruling is that non-sensitives keep the facts but cannot make them knowledge (P-08 in
   `canon/philosophy/10`). The southernmost rules and `geo.yaml`'s Forgetting zone still make people lose memories.
5. **Who has Coherence:** ruled "everyone" (`RULINGS.md`, batch 6); `threadwork_v30` §3.1 says non-practitioners do not.
6. **Recovery and Coherence 0:** ruled: heal over time in a balanced environment, faster by mending; at the far end the person
   has become something else. `threadwork_v30`: +1 per season without practice; 0 is a "crisis" to be resolved by a roll.
7. **Cost of Mending:** the rulings say restorative work also moves the mender back toward rest; `threadwork_v30` only says it
   costs nothing.
8. Southernmost text gates expeditions on "Thread Tension ≥ 40", a measure that no longer exists.

## 8. Threadwork: content missing for play

| Missing | Owner | What calls it | What it changes |
|---|---|---|---|
| A source of damage at Askeheim (ruined, broken sites) | `geo.yaml` T15 + `build_realm` | lattice coupling (then a non-zero weight, H-235) | the Calamity spreads territory by territory unless people hold it back |
| A band per territory, read from the state of its sites (the reason the number was removed favours a query over a stored value) | the season's queries | condition of sites → Stable…Critical | omens, obstacles, harvests, Church alarm, without a fourth clock |
| Threadwork verbs (Leap, Mend first) and Coherence in the ruled two-quantity shape | `verb_table.yaml` rows; `systems/threadwork/sim/` rewritten | chooser; resolve | the player can act on the substrate; cost limits repetition |
| Threadwork **event deck** (shifting objects, Gaps, surfeit forms, dreams, animals, crops) | an event-card data file beside `tensions.yaml` | the season's event step (not built; ED-IN-0517) | things happen that no one chose, and people hold claims about them |
| What instability does to people and places: illness, fear, migration, lost trust, pilgrimage | event effects and `rosters.yaml` | band per territory | the south lives differently from the north |
| Church and popular response: what counts as a thread offence, who reports, what an inquisition may find, sanctuary | `arrangements.yaml`, `offices.yaml` | accusation → inquisition proceeding | the Church has something to prosecute; concealment matters |
| Wardens as a body with a seat and a duty at the two gates | `offices.yaml`, a faction row | `restore` near T15, expeditions | somebody is visibly holding the line |

**PROPOSED INFILL** (nobody has ruled it): warning signs by band can follow how pre-modern communities read and answered
slow environmental crisis — omen reports, processions, blame on a marked group, flight from marginal farms (the 1315–17 famine
and fourteenth-century settlement desertion are the obvious analogues) [hist, general knowledge, not re-checked]. The blame
target is already written: the southern Einhir (`canon/03`, "Catastrophe stigma").

---

## 9. Against the wiki root

The wiki was not read. Two kinds of witness:

- **W-lore:** `R/world/reference/worldbuilding_v30.md` (first version `49aeba760`, 2026-04-02), which names its source as
  "pre-project lore documents (Church, Löwenritter, Crown, Guilds, Economy, Governance)". This is the nearest witness. It covers
  conquest, the three nations, duchies and their lands. **I found nothing in it on the Southernmost, the Calamity's mechanism or
  threadwork.**
- **W-early:** the first project texts (2026-03-25 to 04-02) for those subjects. They may be session inventions, not wiki
  content; treat them as weaker witnesses.

### 9a. Departures from W-lore

| Lore as carried | Later | Judgment |
|---|---|---|
| Altonia conquers the peninsula **122 before Solmund** | conquest **after** Solmund, about 50 AG (`canon/03`; a note proposes 18) | **I found no record addressing 122. Looks like loss or drift. Check.** |
| Secession Wars at years 50–67 | 195–200 AG | deliberate (ED-NEW-08: the timeline governs; lore figures presumed draft). Check. |
| Three indigenous nations **worshipping the Einhir** | the Einhir are the people and civilisation themselves | **no record found. Check.** |
| Altonian provinces Valoria, Baiamont, Lupicco → Valorsmark, Hafenmark, Varfell | `canon/03` calls the indigenous nations "Valorsmark, Baiamont, Lupicco" | mixed names; small drift |
| Valorsmark: Valorsplatz, Lowenskyst, Himmelenger, Arcansheld, Stillhelm | Crown's six; Himmelenger to the Church; Arcansheld renamed Ehrenfeld | deliberate (map, PP-493). Lowenskyst went to Hafenmark on map v2 and back to the Crown on 04-05, now matching lore |
| Hafenmark: Gransol, **Eidursjo**, Spartfell | Eidursjo renamed Rendstad; Halvarshelm added; "Eidursjø" survives as a lake on the far side of the country | rename deliberate; the lake's placement looks like a side effect. Check. |
| Varfell: **Varfell city (capital)**, Sigurdshelm, Halvardshelm, Oastad | no Varfell city; Sigurdshelm is the seat; Grauwald added; Oastad moved to the Calamity's edge | **Varfell city lost**; a later review noticed the mapping collision and left it unresolved (`faction_politics_v30.md` §4.4). Check. |
| Counties: Valorsmark 3, Hafenmark 2, Varfell 3 | 14 "provinces"; no county in `geo.yaml` | likely silent loss. Check. |
| (digest's gloss) destroyed records are the source of the Forgetting | `canon/03`: explicitly **not** the source | deliberate |

### 9b. Departures from W-early (geography and threadwork)

| Early | Later | Judgment |
|---|---|---|
| Calamity about 250 years before year 0 | about 12 years before | deliberate (ED-722) |
| an earlier, now retired, name for the founder | Solmund | deliberate (ED-NEW-01) |
| game starts 45 AG | 245 AG | deliberate (`bdc3afadd`) |
| "Catastrophe" | "Calamity" | ruled; old word survives in places |
| inversion of the working | tensile failure | ruled; `canon/03` stale |
| 03-26 compilation: knowledge "simply not retained"; 03-29 foundations: "not forgotten, inert" (the two early texts disagree) | ruled inert | deliberate; game-design text stale |
| Thread Tension, rising, start 28; Leap needs TT≥20 | Mending Stability, falling, start 72 | deliberate inversion (ED-731); gates not converted |
| Rupture at TT 100 is "not a loss state" | at MS 0 "campaign ends" in threadwork text | **contradicts "no shared loss"; I found no ruling. Looks like drift.** |
| 15 territories (Himmelstift, Border Pass, Hafenstadt as major port, Sternhaven as northern port, Eisengrund, Schwarzmarkt, Sudwald with a Thread Wound, Korntal as Einhir heartland) | 17, renamed | mostly design-generated names (W-lore §11.2 says so); Sudwald's wound deliberately folded into distance-from-Askeheim; **the two ports' disappearance feeds contradiction 3.5**; Korntal and Sudwald still cited in `worldbuilding_v30` |
| River Vargard (map v2) | gone | no record found; silent |
| two Askeheim outposts, Wardens holding one | none ("Askeheim has 0 settlements", PP-726) | the zero was deliberate (no siege targets); the loss of the Warden foothold looks unintended |
| "Cities stand intact" in the Southernmost | geography: "No cities" | contradiction; the owner's ED-WR-0076 sides with a once-peopled region |

---

## 10. Where the owner appears to have said nothing

I searched ledgers, rulings and design text; I cannot prove silence over all history. I found no statement on: regional
climate; the nations beyond Altonia; how stability should show in the season loop now that the number is removed; what Church
courts may punish in threadwork; an owner ruling on how ordinary people respond band by band (design text exists); whether map
v2's second river should return.

## 11. What I did not check

- The wiki itself.
- Whole-history diffs of every geography or thread document. I compared first versions with current ones and searched selected
  terms; intermediate rewrites may have dropped more.
- `threadwork_v30_infill`, `threadwork_v25_historical`, the thread integration spec, the philosophical reference documents and
  the Niflhel material: not read.
- The settlement generator, sourcebook and march layer: only searched.
- `canon/philosophy/02–06`: known through `RULINGS.md` mostly.
- Game runs: one seed, 2 and 4 seasons, default switches. No run with the wound, lattice coupling or route pricing on.
- Marching and transport figures come from web summaries; climate, pass and famine analogues from general knowledge.
