# Slice B — personal combat and personal equipment (tree 303638db, read-only)

"I ran" = a script in this session; "I read" = opened file:line. Paths are repo-relative. `season/` = `engine/season/`.

## 1. Map
1. Verbs `fight`, `capture`, `accept` contest "the body" → `season/seam/contest.py:250` `contest()` → provider `season/seam/wrappers/combat.py:589` `resolve`.
2. `combat_input` (`wrappers/combat.py:333` to ~440) builds a typed record: two ids, `end`, kit, skill score, addends, attributes, carried wound, terms, mortal operands, yield decisiveness, opener edge.
3. Kit = `queries/world_q.py:7679` `kit_of`: best `arms_*`/`harness_*` kind in stores he holds, else where he lives. 7 kinds (`rosters.yaml:2548-2579`): dagger, arming, longsword, spear; light, mail, plate.
4. Module `modules/combat/fight.py:278` `fight` loops `fight_round` (up to 12 rounds) over `wrapper.engagement`; physics from `weapons.py` → `weapon_physics.py` → `combat_systems.py` → `core.py`; constants `config.py`.
5. Back comes `CombatOutcome`: wounds, surrender, decisive beat, shape, trace, mortal draw.
6. `season/loop/effects_combat.py:77` `_eff_kill` writes `Person.body` (0–1000), `body_ceiling`, death, grown `arms`, forgiveness, and `Event.observed`.
7. `season/loop/encounter.py:185` adds an access draw (guards) before a declared attack.
8. Second consumer: mass battle damage is a 3,600-row table generated from duels (`tools/calibrate_mb_contact.py:5-10`, `engine/engine_params/mb_contact.json`; troop arms map onto duel weapons, some flagged `proxy`, `engine_params/troops.json: arms`).
`modules/bodies/spell.py` is illness, not combat (not examined further).

Size (I ran a count): 51 weapon records + 4 half-sword forms, 2,898 numeric leaves; `cfg` 236 constants; 30 abilities in 7 traditions.

## 2. Player contact today
- **Chooses:** which existing person to be (fixes attributes, skill, kit); whether to challenge, accept, fight, capture; a challenge's stakes (yield / blood / death, `rosters.yaml:1298-1316`); `train` arms; `tend`. **Chooses no weapon, armour, tradition, technique, stance or approach.**
- **Inside a fight:** nothing on any player surface. The only choice the module takes is per-round engage / withdraw / switch (`modules/combat/wrapper.py:659-669`) through `PlayHost`, built only in harnesses (`harness/scene.py:142`, `scenarios.py:651` hearing only, `field_scene.py:380`). `DuelRoundInput.plans` is read by no round (`fight.py:189-190`, docstring). Approach menu measured and not shipped (`hole_register.yaml` H-580, ruled 2026-11-26: "Menu not shipped: close B16 now").
- **Sees:** one odds figure per row (`harness/play_surface.py:311`, sampled 60 fights on believed kit), then "(n rounds, first blood X, k lead changes)" (`harness/act_render.py:65-82`). The blow trace is returned and read by nothing (comment at `wrappers/combat.py:681`).
- **Can predict:** only via the odds figure. Which weapon or armour he or the other carries is not on the sheet (grep of `decision/sheet.py` for weapon/kit/armour: none).

## 2b. What a season actually fights (I ran: `build_realm(seed)`, one season, seeds 0–2)
| seed | dealt fights | verbs | terms | weapons/armour | deaths |
|---|---|---|---|---|---|
| 0 | 6 | accept 6 | yield 6 | dagger/light v dagger/light 6 | 0 |
| 1 | 6 | accept 6 | yield 6 | same 6 | 0 |
| 2 | 9 | accept 8, fight 1 | yield 9 | dagger v dagger 8, dagger v arming/medium 1 | 0 |

Skill scores 2 v 2 in 17 of 21. Seed-0 kits over 100 persons: spear/light 56, dagger/light 39, arming+dagger/medium 4, arming+spear/medium 1; no longsword, no plate. Scores: 89 at 2.
So in the sampled seasons, 21 of 21 fights used 2 weapons of 51, under terms where nobody dies (`mortal_wound_ob["yield"] = -99`, `data/fixtures.py:976`).


## 3a. Sensitivity (I ran)
Paired seeds on the season's module entry `modules.combat.fight.fight`, one value changed on side A, n=600 per cell; A's win-share change in points. Clone control: 0.0 in all five matchups. `*` = |Δ| > 2.6 SE; typical noise ±2–6 pts. Matchups: D = dagger mirror (the season's case), A = arming mirror, L = longsword v arming, S = spear v arming/medium, M = arming v longsword, both medium. Equal attributes (4/4/4, Per 3), skill 2–3. Scripts and rows: `scratchpad/sens/`.

| change | D | A | L | S | M |
|---|---|---|---|---|---|
| swap weapon (dagger→arming; arming→longsword; longsword→arming; spear→longsword) | +38* | +26* | −26* | −27* | +29* |
| armour one tier up (side A)  | −3 | +17* | +10* | +4* | +14* |
| skill +1 / −1 | +12*/−13* | +8*/−12* | +8*/−8* | +2/−4* | +9*/−4* |
| Strength +1 | +9* | +12* | +8* | +3* | +13* |
| Perception +1 | +13* | +10* | +9* | 0 | +9* |
| Agility / Spirit / Endurance +1 | +9/+8/+4 | +8/+8/+7 | +7/+7/+5 | +2/+2/+1 | +8/+7/+5 |
| Focus +1 | +3* | 0 | +2 | 0 | +1 |
| disposition +2 | +3 | +2 | +6* | 0 | +4 |
| part: all mass +10% | +2* | +2 | +2 | +1 | +2* |
| part: blade mass +25% | +2 | +2 | +5* | +3* | +6* |
| part: mass moved 15% tipward | +2 | 0 | +1 | 0 | +2 |
| part: pommel/butt +25% | −1 | −2 | 0 | 0 | −1 |
| part: guard +50% | +2* | 0 | +3* | 0 | 0 |
| part: head length +8% / grip +15% | +2/+1 | 0/+1 | +6*/+3 | +1/0 | +7*/0 |
| reach +0.15 m | +4 | +2 | +6* | +3 | +9* |
| geometry: point concentration −0.2 / +0.2 | −3*/+1 | −18*/0 | 0/+1 | −9*/+3 | −11*/+4* |
| geometry: curvature +0.3 / cross-section −0.2 | 0/−1 | −10*/−7* | 0/0 | −2/−9* | −5*/−4* |
| geometry: edge keenness −0.3 (also =0) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| material = wood | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

Constants zeroed (both sides). Symmetric terms cancel in net, so read "share of fights bit-identical to base" (max change across matchups): grab edge 100%; bind spine+vibration 100% (no single-edge or wavy weapon tested); facing ≥98% identical; choke accuracy ≥99%; net change ≤0.2 for all four. Stamina cost: net ≤0.7, 73%+ identical. Legibility edge-line+distraction ≤0.7; guard terms ≤0.7; initiative ≤1.4; poise ≤2.0; concentration ≤2.1; weapon-moment terms ≤5.4. Wound penalty off: net ≤3.6 but mean rounds 2.8→3.3 and 3.4→4.1. (Agility-constant zeroing was a fake control at equal Agility; not counted. Strike concentration untested: no blunt weapon.)

## 3b. Item table
C=CUSTOMIZATION, SC=STRATEGIC CHOICE, R=REALISM SIM, B=BOOKKEEPING. "see" = shown to the player.

| id | item | distinguishes | written | read → outcome | chooses? sees? | class | candidate | ruling |
|---|---|---|---|---|---|---|---|---|
| B1 | weapon identity | 51 records + 4 half-swords; season 7 arms kinds → 4 weapons; battle table's duel keys: arming, falchion, mace, spear | `weapons.py`; `rosters.yaml:2548-2599` | `kit_of` `world_q.py:7679`; large | no / no | C | DEEPEN (pick, commission) | 2026-12-14 direction (weapon designer); ED-900 |
| B2 | located parts: position, mass, extent; guards, haft, pommel, butt | ~2,900 numbers over records | `weapons.py` | `weapon_physics.py:142 derive`; ≤6 pts | no / no | C substrate | KEEP the records; knobs: PROXY to a few derived figures (weight, reach, balance, guard) | 2026-12-14 (5) "build the weapon designer from primitives" |
| B3 | head length, reach adjustment | metres | `weapons.py` | `combat_systems.py:43`; up to 9 | no / no | C | KEEP; show reach | ED-PC-0074 |
| B4 | grip length | metres | parts | small, ns | no / no | R | FOLD into one-/two-handed | — |
| B5 | point concentration, curvature, cross-section | 3 continua | `weapons.py`→`geometry.py:66` | large (0–18) | no / no | C | DEEPEN: they are the legible "thrust v cut v armour" trade | — |
| B6 | edge keenness | continuum | same | NONE for dagger/arming/longsword (finding 2) | no / no | C (broken) | fix or FOLD | 2026-07-29 cutter ruling, `core.py:310` |
| B7 | part material | tokens | `weapons.py` elements | NONE (docstring says inert; run 0.0) | no / no | R | CUT field, or leave as label; do not add ore grades | ED-SE-0099 (resources are territory properties) |
| B8 | guard/hilt scores | 0–1 | parts | ≤3 | no / no | R | FOLD into guard classes | — |
| B9 | armour tier × resist | none/light/medium/heavy × 3 damage types | `core.py:179` | large vs blade | no (inherited) / no | SC | KEEP; DEEPEN to a choice | — |
| B10 | skill at arms | one integer | `train` `effects_combat.py:1273` | large | yes (`train`) / display not checked | SC | KEEP | A-98, A-106 |
| B11 | six attributes | 1–7 | world gen | large, except Focus | by picking a person / sheet | SC | KEEP; Focus candidate FOLD into Spirit | A-98 |
| B12 | disposition | scalar, no registry key | not filled by `combat_input` | ≤6 in module; NONE in season | no / no | R | CUT, or fill from an existing temperament fact | — |
| B13 | tradition, familiarity | 7+none; only familiarity .85/.93/1.0 read; set/mode flavour read by nothing (`traditions.py`) | workbench only | NONE in season | no / no | C | DEEPEN (carrier, PC-21) | AR-43a; 2026-12-14 tradition direction |
| B14 | abilities, levers, axes | 30 / 15 / 4 (all IN_FLUX) | workbench only | NONE in season | no / no | C | DEEPEN the levers that move; CUT/merge spine_press, edge_grab, edge_read, anti_overcommit, counter_select (≤2 pts in `proposals/2026-12-14-pc-tradition-suite`, their run, n=300) | ED-PC-0024 (investment levels in techniques) |
| B15 | stamina, concentration, poise meters | 3 pools | `combatant.py` | ≤2 pts | no / no | R | FOLD into Endurance/Spirit/Focus | — |
| B16 | initiative (Vor) | scalar + gains/steals/decay | `combat_systems.py:955` | ≤1.4 net, ~35% trajectories | no / no | R | KEEP unless Jordan revisits | `combat_systems.py:953-955`: "load-bearing… (Jordan, 2026-06-05)" |
| B17 | facing, choke, grab-edge, bind spine/vibration, legibility | several constants | `config.py` | ≤0.7, mostly never fire | no / no | R | CUT (facing, choke first) or make each a visible technique | — |
| B18 | wounds in fight + body 0–1000 + `body_ceiling` | Wound Interval, max wounds, health | `combatant.py`; `effects_combat.py:77,617` | decides | no / body yes | WORLD DRAMA | KEEP; see finding 7 | A-8 |
| B19 | stakes: death/blood/yield; duel/context/challenge terms; mortal Ob | 3 terms | `rosters.yaml:1251-1316`; `fixtures.py:976` | decides; yield, blood never kill | yes (challenge) / yes | SC | KEEP | A-125; ED-IN-0336 (direction, not enacted) |
| B20 | scene observations: rounds, first blood, lead changes, blows, shaken, rallied | 6 | `effects_combat.py:470-490` | first three rendered (`act_render.py:65-82`); blows/shaken/rallied: no reader by name found (grep) | — / 3 of 6 | B | render or CUT the other three | — |
| B21 | blow-by-blow trace | full | `wrappers/combat.py:589-682` | NONE | — / no | B→C | DEEPEN: it is the feed for the requested bout view | A-130/A-133; 05_two_modes |
| B22 | per-round engage/withdraw/switch | 3 | `wrapper.py:668` | harness only | no / no | SC | DEEPEN | ED-PC-0073 (switch only on host answer) |
| B23 | `arms` recipe: ore 1 + timber 1 at a smithy floor 500 | a stock | `rosters.yaml:2810-2828`; `craft` withheld `fixtures.py:1473` | NONE for any fight (`rosters.yaml:2536-2538`) | no / stock | B / R | CUT the two inputs or remap `arms` to what `kit_of` reads; either way use territory proxy | ED-SE-0099 (quoted below) |
| B24 | 236 `cfg` constants | — | `config.py` ("calibrated against the harness, not canon") | mixed, not tested one by one | no / no | R | adjudicate by family (rows above), not singly | — |

Ruling quotes. ED-SE-0099 (2026-12-26), Jordan: "I don't want to be concerned about how fast trees grow and how many there are or the ability to mine iron deposits when we can just say some territories have lots of wood and some have lots of iron." The row says it does not by itself settle finished goods; the ore/timber-smithy sentence was put tentatively, not ruled. Jordan, `proposals/2026-09-30-character-and-play-surface/05`: "I want there to be a grid map-based version where you choose to attack and then in fire emblem style you see the bout, but it's my personal combat engine resolving there for a round — and then a duel version where you actually decide at each step/beat."

## 4. Top findings (worst first)
1. **The customization Jordan asked for exists in the module and reaches no player.** `combat_input` (`wrappers/combat.py:333` on) fills no traditions, techniques, axes or dispositions; nothing builds or picks weapon or armour; no duel `PlayHost` on the play surface. So 30 abilities, 15 levers, 7 traditions and all but 4 of the 51 weapons are unreachable in a season. Against ED-IN-0285 (personal combat is a playable container), A-133 and the 2026-12-14 directions. NERS R (customization, impact). *Overturned by:* a season or play path that writes those fields or passes a combat host.
2. **The common swords never cut.** `core.py:362` `cut_thrust_arm` prices thrust above cut on damage; dagger, arming and longsword came out thrust against none/cloth/mail/plate (arming, longsword at Str 1/4/7 and three grips; dagger cuts unarmoured only at Str 7). In 1,200 spied fights every arm choice was puncture, including ~6,700 on unarmoured. 8 of 18 cut-and-thrust records never cut (Str 4). Hence edge keenness does nothing. Documented, not a crash: `core.py:377` and ED-PC-0050's closing row record that this reverses ED-PC-0036's "cut the unarmoured man", decided at ladder step 4, not by Jordan. It sits badly with the 2026-07-29 ruling "cutters need to be excellent in contexts where they can CUT ie unarmoured and light armour" (whether an arming sword is a "cutter" is the open reading). A designer's edge choice would be a dead knob. *Overturned by:* a fight trace showing shear for these weapons, or Jordan saying swords should thrust.
3. **The weapon model's knobs are mostly below what a player could notice.** Single-part changes of 8–50% move 0–7 pts; a weapon swap moves 26–38, a tier of armour 4–17, a point of skill or an attribute up to 13. None of it is displayed. This argues for proxying the *interface* (a few derived figures a player reads and trades), not deleting the parts, which a designer needs. Geometry point/cross-section/curvature are the exception (up to 18). *Overturned by:* matchups (blunt, pole, heavy) where part changes move >5 pts.
4. **As it stands, weapon choice would be a ladder, not a trade.** `rosters.yaml:2569` records spear beating longsword 0.915 and arming 0.987 (their n=600, light armour); my spear v arming/medium base is ~90%. `kit_of` simply takes the highest rank. ED-PC-0074 deliberately keeps reach's weight "unless bearer armoured", so this is not a tuning error by itself; but offered as customization it has one right answer on foot, one-on-one. *Overturned by:* a context where swords win (closed ground, armour, half-sword) reachable in play.
5. **The season fights one fight.** 21 of 21 dealt fights in seeds 0–2 were `accept`/yield, dagger-dagger but one, skill 2 v 2 in 17, no death. Against that: 2,900 weapon numbers and 236 constants. The detail is not costing the player anything today except maintenance, and buys nothing either. *Overturned by:* longer runs or a played seat showing variety (I ran one season per seed).
6. **The smithy chain ends nowhere.** ore+timber → `arms`, which no kit reads; `craft` is withheld from the shipped game; I found `arms_*`/`harness_*` only as matter kinds, prices, ranks and world-build stock (grep of `engine/season`), so who carries what is fixed at world generation (movable only by stores moving). This is Jordan's example in its worst form: granular inputs, no product choice. Economy slice should co-own. *Overturned by:* any recipe or effect that writes an `arms_*` or `harness_*` kind (grep covers literal names, not a kind built from a string).
7. **Two sizings for a wound.** New wounds cost σ by count (`combat_systems.py:925`, 0.15 attack / 0.25 defence, ED-1041); a wound carried in costs a level (`wrappers/combat.py:139`, `wound_level` minor = 0.25 per third of body, A-8). NERS S, "calculations consistent in methodology". Small, but an adjudicator can fold the older into the level. *Overturned by:* a ruling that in-fight and carried wounds are meant to differ (not found; not exhaustively searched).

## 5. Fine as it is
- Skill, attributes (bar Focus), armour, weapon class: each moves outcomes in the intuitive direction and is a thing a player can understand.
- Wound penalty: removing it lengthens fights by about 17–20%; earned.
- Stakes (yield/blood/death) as three words chosen at challenge: legible, cheap, decisive.
- Parts-based weapon record: the substrate the requested designer needs; the 2026-12-14 work derives mass 51/51, hand protection 51/51, head length 49/51 from parts (their figures).
- One duel engine feeding mass battle through a generated table (A-100): already the proxy pattern the task asks for. Note the cost: any change to `modules/combat` changes the fingerprint and forces regeneration.
- Odds from the believer's picture (`combat_input` with believed kit): the player sees a forecast without omniscience.
- Material being inert is documented and harmless as a label.

## 5b. Precedents (general knowledge, not verified this session)
- Fire Emblem shows a forecast (damage, hit chance, weapon advantage) before commitment; Jordan named this style. Here the player gets one odds figure and no reasons.
- Mount & Blade II smithing: pick blade, guard, grip, pommel; each visibly moves a handful of stats. Supports part-based design with few displayed figures.
- Crusader Kings duels: prowess number plus named moves; personal combat as a sub-scale of grand strategy stays abstract.
- Dwarf Fortress: part-level simulation earns its cost only because the log is read; here the trace is not shown.
- Practice drawn from these: a choice needs a legible before/after number, a real trade-off, and an effect above noise.

## 6. Not checked
Capture's effects; contact/grapple outcome frequency; half-sword switching in play; blunt, pole and heavy-v-heavy matchups; strike concentration; carry shortfall frequency; `combat_engine_v1.json` export against module; the 236 constants one by one; mass-battle sensitivity to weapon changes; multi-season variety; a human-played duel; the odds figure's calibration; `modules/bodies/` beyond noting it is illness; Godot port.
