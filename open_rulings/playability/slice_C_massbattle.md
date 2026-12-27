# Slice C: mass battle, armies and unit design (tree at 303638db, read-only)

"RUN" = I ran it (scripts in `/tmp/claude-0/s/236039572914/scratchpad/C_probe/`, PYTHONHASHSEED=0, shipped data unless said; hand-built armies, n=40-60 seeds, no walls or terrain, not a balance instrument; other agents may have been loading the machine, so times are rough). "READ" = read in code, not run.

## 1. Map
- Season state: one `army` Record per faction, keys faction, strategy, trained, units, commander_post, doctrine, footing (`engine/season/rosters.yaml:221`).
- Six army verbs (`rosters.yaml:4006-4016`), all drawn on the commander's `command` (`rosters.yaml:1808-1813`) → `engine/season/loop/effects_army.py` → `modules/mass_battle/armyrecord.py`.
- Player surface: `engine/season/harness/military_menu.py` (Python only). NPC/start armies: `engine/season/boot/army_presets.py` + `modules/mass_battle/troop_types/presets.py`; recruit limits in `troop_types/recruitment.py`.
- `march` → `engine/season/seam/wrappers/mass_battle.py::resolve` → `modules/mass_battle/massbattle.py::resolve_field` (cell engine: hierarchy/units.py, orchestration.py, battle_loop.py, core/*).
- Data owner for troop, arm, armour, formation, doctrine, contact, rout and aftermath rows: `references/troops.yaml`. Melee lethality comes from a measured personal-combat duel table (`modules/mass_battle/core/contact_table.py`, `references/mb_contact/duel_grid.json`).

## 2. Player contact
**Can choose (READ, `military_menu.py:90-118`, `armyrecord.py::order`):** raise a troop type from a named cohort, in a count; form and name a unit (one type each); assign/release men; disband/discharge; per unit a role (type's menu), posture, target, standing orders (closed sets, capped), officer, post, depth and width (depth/width accepted by `order`, not listed by the menu); army formation (line / envelopment / refused_flank, `troops.yaml:238`); doctrine (14 named, `troops.yaml:339`); peace/war footing; commander's post; at battle windows signal/order/rally/withdraw.
**Cannot choose:** a unit's weapons or armour (fixed by the troop row; a second weapon is a separate troop type), a mixed-type unit, a saved unit template, a custom formation or allocation grid (ED-907's grid is deferred), veterancy or experience.
**Sees:** a text menu; after a field, won/lost/drawn and a phase summary; no positions in the season (`massbattle.py:778`, `tracing(spatial=False)`). `proposals/2026-12-25-gameplay-read.md:407-427` (READ, not re-run by me): no play surface fills the army menu or answers a window; an unplayed commander answers every window with nothing.
**At game start (RUN, `build_realm(0)`):** 3 barracks, 0 archery ranges, 0 stables, 0 siege workshops, so no cavalry or missile troop can be raised anywhere until built. The menu prints 18-43 "can raise" rows per faction (cohort × type).
**Can predict:** little (findings 1-3).

## 3. Item table
Class: CU customization, SC strategic choice, WD world drama, RS realism sim, BK bookkeeping.

| id | item | distinguishes | writes | read for an outcome | chooses / sees | class | candidate | ruling |
|---|---|---|---|---|---|---|---|---|
| C01 | Troop type | 19 rows: skill, discipline, morale, strength, mounted, charge, wheel, cap, depth, arms, armour, roles, site (`troops.yaml:432-523`) | armyrecord | resolve_field, throughout | yes / yes | CU | KEEP and make differences legible (F3) | A-59 (units own prowess from troops and equipment); Jordan 2026-12-25 asked for RTK-like units |
| C02 | Second-weapon variants | pikes_with_swords, archers_with_spears, archers_with_swords (`troops.yaml:505-519`) | roster | only under an `in_hand` order or a struck flank; else carry cost | yes / no | CU | FOLD: one "carries a second weapon" choice on a unit, not 3 types. RUN: unordered, each matched its base (pike 29/10/1 both; archers 0/39/1 ×3) | A-rows protect mixed weapons with a cost (AUDIT_BRIEF "Mixed weapons per unit") |
| C03 | Arm and armour primitives | 11 arms, 4 weapon classes, 4 armour tiers (`troops.yaml:70-99`) | data | contact draw via duel table | NO / no | CU (hidden) | DEEPEN: expose as unit design over the existing arm and tier sets. A new weapon needs the duel table re-measured (`tools/calibrate_mb_contact.py`) | A-100 "abstraction of personal combat" |
| C04 | `modules/mass_battle/equipment/` | a second weapon and armour catalogue with damage_type, weight, keywords | seeds | only `reach` (melee/ranged) and `dr_vs_piercing` (`core/contact_draw.py:23,110`); I grep'd modules/engine/tools and found no reader of the keywords or damage types | no / no | BK | CUT; fold the two read facts into `troops.yaml` | Jordan 2026-06-30 (in file docstring) asked for separate weapon/armour modules so they can be remapped: adjudicator to weigh |
| C05 | Missile arms | bow, crossbow, sling, javelin, siege | data | only bow and crossbow have hit/felling rows; sling, javelin, siege shoot with bow numbers (`core/volley.py:74-82`) | type yes | CU | PROXY honestly (one missile row + range) or DEEPEN (rows). Today artillery is a shorter-ranged bow | — |
| C06 | Roles | 15 role names, 4 shapes, instruction sets; 4 off every menu; `Screen/Harass/Feint/Kite` effects partly absent (`troops.yaml:47-64`) | order_unit | deploy/stand/charge | yes / weakly | SC | CUT names with no primitive; keep ~6 | — |
| C07 | Doctrines and standing orders | 14 doctrines; triggers/behaviours closed sets | order_unit / preset | orchestration | yes / no | SC | KEEP; show consequence. RUN (40 seeds vs same army, no doctrine 12-21-7): others 8-16 wins, `pursue_to_destruction` identical to none | ED-907 |
| C08 | Army formation | 3 | strategy | placement | yes / no | SC | KEEP | ED-907, ED-909 |
| C09 | Depth, width, post | cells | order | geometry | depth/width not listed | CU | KEEP depth; width follows men | ED-MB-0102 "grid is nominal" |
| C10 | Posture, target | 2 more per-unit enums | order | engine | yes / no | SC | FOLD into role + standing order (three ways to say how a unit behaves) | ED-907 names roles and tactics |
| C11 | Officer, commander post, command record, officer duels | person per unit; nested personal combat each window | order | obedience draw, duel | yes / partly | SC+WD | KEEP officer; duel is RS at scale | A-59; A-2 |
| C12 | Obedience and order draw in battle | pool from command | — | `_window_hook` | odds shown via `window_menu` | SC | KEEP | A-59 (Jordan) |
| C13 | Draw on muster verbs | recruit/form/assign/order can fail or half-apply | `effects_army.py:101-172` | the draw row | no / only as a refusal | BK | CUT the roll for recruit, form, assign, disband (keep for battle orders). F4 | the muster draw is a session `[ASSUMPTION]` (`14_VERBS_MILITARY_C:159`); A-59 speaks of orders; A-104 makes them menu orders |
| C14 | Cohort-level recruiting and `drawn` ledger | every man tagged with the cohort person he came from; trained pool and unit rows both keyed by cohort | recruit/assign | caps, casualty write-back | yes (forced) / yes | BK | FOLD to territory/province levy: "raise N from here"; keep one source tag per unit. Jordan 2026-12-26 (no counting what a territory can just "have lots of") | ED-IN-0306: population and training infrastructure bound troops |
| C15 | Recruit → form → assign (3 verbs), release, discharge | 2-stage pool | armyrecord | unassigned men do not fight | yes | BK | FOLD to "raise a unit" | — |
| C16 | Training sites | 4 site kinds, condition as fraction of cap, 0.5 floor for elites | works, wear | `recruit_limit` (`recruitment.py:66-99`) | yes / yes | SC | PROXY condition to present/absent (or two levels); "this territory can train horse" is Jordan's proxy shape | ED-IN-0306 (Jordan): specific infrastructure per kind of troop (protects the kinds, not a condition integer) |
| C17 | Materials behind troops | works cost `timber 10, ore 10` (`rosters.yaml:2797-2800`); no per-man equipment stock; `arms` matter is not read by mass battle | economy | building the site only | yes | RS | PROXY: territory has timber/iron, so site may be built. No unit needs counted ore. | Jordan 2026-12-26 verbatim: "I don't want to be concerned about how fast trees grow ... or the ability to mine iron deposits when we can just say some territories have lots of wood and some have lots of iron." |
| C18 | Army rations | grain debited per season for an army abroad (`standing_ration` True, `loop/matter.py:552-590`); field provisioning off; `upkeep` column read by nothing | matter | treasury stores, shortfall claims | no / shortfall | RS | PROXY by Prosperity; CUT `upkeep`; decide the off arm | food may abstract into Prosperity (brief's standing example); ED-MB-0103 open |
| C19 | Peace/war footing, share 0.25/1.0 | 2 | order | `target`, doctrine step | yes | SC | KEEP (cheap) | — |
| C20 | Per-cell geometry (50 men, about 6 m), octagon facing, live positions | hundreds of cells | engine | contact, arcs | no / no (positions dropped) | RS | KEEP inside a watched/played battle; PROXY for unwatched (F5) | ED-MB-0167 (Jordan): "each cell in contact rolls individually"; 2026-07-24 "each cell has its own capacity to receive and issue damage" |
| C21 | Per-cell morale and break-point; fatigue by column; lull recovery; reserves pour | per cell | engine | yes | no / no | RS | KEEP (played); not to be shown | ED-MB-0042; cells-as-network doc is PROPOSED only |
| C22 | Stand draw | one roll per whole unit at charge/flank/commander fall (`orchestration.py:982-1040`) | engine | routs a unit | no / no | — | DEEPEN to ED-MB-0167 or soften (F1) | ED-MB-0167: "One roll DOES NOT DECIDE" |
| C23 | Aftermath: dead, injured, fled, taken; per-entry per-season return draws; desertion window 3; unheld-army dispersal; fled_far/fled_hostile terms (`effects_combat.py:727-792`, `world_q.py:4110-4140`, `troops.yaml:184-200`) | 4 loss kinds + history | march/reads | army strength | no / counts | RS+WD | PROXY: losses now, a fixed share of injured+fled back next season; keep the four kinds as the battle report | A-69, A-78 (Jordan) protect losses written and partial return; not the per-entry draws |
| C24 | Fatigue carried between battles | stamina per unit | `last_field` | `fatigue.carry: 'off'` (`troops.yaml:163`) | no | RS | ship it or delete it (nothing should ship off) | A-69: "armies carry fatigue and losses back" says ship |
| C25 | `raw` unit (-1 Discipline), Partial half-moves | flag | army step | `_spec_for` | no | BK | CUT with C13 | — |
| C26 | Captured share, rally rolls by armour tier, mounted rally step | several tables | — | pursuit/rally | no | RS | FOLD into one rout-severity table | A-78 (taken are permanent) |
| C27 | Troop scale | 1 cohort weight = 10,000 people, a tenth under arms (`recruitment.py:42-55`); floor 1,000 | — | army size, cost | sees counts | SC | KEEP | ED-MB-0101 (Jordan: minimum 1000, typical 5000-10000) |
| C28 | Odds estimates | 400 full battles for the player display, 40 for a commander's belief (`fixtures.py:1244,1258`) | — | display/AI | player | — | PROXY for large armies (F5) | — |

## 4. Top findings (worst first)

**F1. The per-body stand roll and the way men are cut into units swing results more than unit choice does.** RUN, heavy_infantry 1,500 (attacker) vs levy 3,000, `stand.arm` on/off (patched in memory):
| split | stand on (heavy wins-levy wins-neither) | off |
|---|---|---|
| 1 heavy v 2 levy units (2,000+1,000), n=60 | 4-56-0 | 60-0-0 |
| 1 v 1, n=40 | 40-0-0 | 40-0-0 |
| 3 v 3 | 19-12-9 | 40-0-0 |
| 6 v 6 | 36-2-2 | 40-0-0 |

In the first row (3 seeds traced) the single heavy unit fails its stand draw at tick 4 and the army is gone with 0-2 of 1,000 men lost. Pike v cavalry 2,000 a side: on, 16-37-7 and (seats swapped) 17-10-33; off, 60 of 60 undecided both ways, so every decision there comes from this draw. One roll for a whole body contradicts ED-MB-0167's "One roll DOES NOT DECIDE" (the casualty draw is now per cell, `contact_draw.py:142,390`; the stand draw is still per body, `orchestration.py:982-1040`). Overturned by: Jordan saying a body's morale break may be one roll, or a wider run showing the swing averages out at typical army sizes (5,000-10,000, not run).

**F2. Admin rolls leave the start armies half-organised.** RUN, `build_realm(0)`: `assign_troops.refused` 8/16/19 and `levy.shirked` 6/15/10 for Hafenmark/Valorsmark/Varfell; unassigned (will not fight) 1,225 / 2,200 / 3,750 men; Varfell has no units; Valorsmark's heavy_infantry unit has 0 men; the church gets no army (`record.spoiled`). The player's own menu orders take the same draw (READ, `effects_army.py`). Overturned by: showing the refusals are caps, not draws (the `shirked`/`balked` kinds are the draw clause; `assign.refused` may include caps, not separated).

**F3. A player cannot predict which troop wins.** RUN, 3×700 a side (equal numbers, equal unit count), 40 seeds, "wins-losses-neither" against heavy_infantry: spearmen 40-0, armoured_foot 37-1-2, hammermen 40-0, templars 40-0, pike 29-10-1, light_infantry 0-39-1, heavy vs heavy 0-0-40. Seats swapped gave the same winners (spearmen, armoured_foot, levy). Heavy (skill 4, discipline 4, medium armour, the preset's first pick) loses 80/80 to the cheaper spearmen (3/3/light). Arm-pair duel data evidently outweighs the stat line. Not diagnosed further; the duel table was recorded stale on 2026-12-17 (ED-MB-0117). This is calibration and legibility, not excess detail. Overturned by: an intended counter (spear beats falchion) shown to the player.

**F4. Muster is bookkeeping, not design.** Cohort-by-cohort recruiting (up to 43 rows), a trained pool, forming, assigning, releasing, discharging, raw flags and half-moves. The design choices Jordan welcomes (weapons, armour, mix) are absent from the same menu (C03). Recommendation: "raise a unit of type X, size N, from this territory", then design it (primary, secondary, armour, role, standing orders).

**F5. Scale: the cell battle is affordable when rare, not as an estimator or at volume.** RUN `resolve_field`, per battle: about 0.1-0.2 s at 1,000 a side, 1 s at 3,000, 4.5-5 s at 10,000 (the ruled typical size is 5-10k). Unwatched, 50 such battles a season is 4 minutes of Python (arithmetic). The 400-sample odds display would be about 1 minute at 1,000 and about 30 minutes at 10,000 (arithmetic, not run). Today it is small: one field in a 2-season realm run (0.05 s of 564 s); ED-MB-0105 recorded seven on an earlier tree. Coarsening cells is NOT a neutral proxy: RUN, identical mirrored armies, attacker-defender wins 23-33 at 50 men a cell, 7-53 at 100, 24-35 at 250; pike v cavalry undecided 7, 2, 29. (Cell size also changes frontage.) So an unwatched-battle proxy should be a separate strength-and-stance formula graded against the cell engine, not coarser cells. ED-MB-0167 governs "each cell in contact rolls individually"; whether it binds unwatched battles is a question for Jordan.

**F6. Variety in name only.** Second-weapon types (C02) identical without orders; three missile arms shoot with bow numbers (C05); some role names have no behaviour (C06); NPC and start armies can field only barracks foot and levy, so most of the 19 types never appear (RUN, site counts).

**F7. Two or three owners for one thing.** Weapon/armour facts in `equipment/` and `troops.yaml` (C04); how a unit behaves in posture, role and standing orders (C10); army strength read through body condition, unit losses and absent-men draws (C23).

## 5. Fine as it is
- Troop type as the unit of design, one type per unit, a unit as a data row (A-2): legible and cheap.
- Population and infrastructure bounding recruitment: Jordan's own rule (ED-IN-0306); it is already a proxy (no per-man materials).
- No material stocks for unit equipment: already satisfies the 2026-12-26 ruling at unit level.
- Scale constants (10,000 per weight, floor 1,000): protected by ED-MB-0101.
- Formations (3) and doctrines as data: small, named after things a player recognises; doctrines did move outcomes, modestly.
- Using personal-combat duels to price melee (A-100): one method for both scales; the problem is surfacing it, not having it.
- Per-cell simulation inside a played battle: ruled for by Jordan; cost per battle is acceptable when watched.
- Window-based command with obedience odds (ED-907, A-59): the right granularity of control; it needs a surface.

## 6. Not checked
- No multi-unit (5+ a side) stand-arm comparison; no terrain, walls, river or commander/officer arms; no windows/decider run; `field_estimate` not timed directly.
- Did not diagnose why spearmen beat heavy infantry; did not run `export_mb_contact.py --check`.
- Did not separate draw refusals from cap refusals among `assign_troops.refused`.
- percell.py, perimeter.py, geometry.py, squad.py, terrain.py and most of units.py not read; squad fields (named persons only) not examined.
- Did not re-run the gameplay-read's surface claims.
- proposals/2026-12-25-mb-movement parts 1-3 not read; parts 4-5, unit-roster and cells-as-a-network read in excerpts only.
