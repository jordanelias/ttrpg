# Movement and routes in mass battles: premise check, record, research, design

## Status: PROPOSED (2026-12-25, lane MB, `ED-MB-0165`). Part 1 of 3. Reference only: it resolves nothing at runtime.

**Parts.** This file: what was asked, the verdict, the premise check at battle scale, Cannae staged in the engine, the
premise check at season scale, and what is built but unread or switched off. `_part2`: the repository's own record
(which statements are rulings) and the research, with what was read and where sources disagree. `_part3`: the
design for waypoints, minimum distances, turning angles, frontage and encirclement; what this pull request builds;
what goes to Jordan as consequences; the critic's pass.

**What was asked (Jordan, relayed by the coordinating session, verbatim).** "have Fable interrogate how movement and
routes work in mass battles. we have work across repository where we talk about setting waypoints and minimum
distances and turning angles and encircling etc which are all components you would expect from real military
battles and consequently available to be analyzed in academic works and realistic war games. ensure premise check
at start and methodology close". Then: "eg cannae". And: "approve for now so long as it is rational and complies
with premise".

## 0. The verdict

**At battle scale the premise holds for routes, bodies and arcs taken one at a time, and breaks where they
compose.** A unit follows waypoints in order, bodies never overlap, and a strike on the flank or rear draws the
struck unit to stand where one in front does not. But a unit in an army of several units side-slips by half its own
width as it advances; a unit whose enemy is first seen off its front never turns its block to face it and is itself
read as struck in flank; a broken unit stands where it broke, pins the unit that beat it and delivers that unit a
flank shock; and a surrounded force that breaks leaves with its men. Staged with the orders a unit row offers,
Cannae does not happen: the wings turning inward changes the outcome in no arm, and a plain line does better than
the envelopment. **At season scale the premise holds for who may order a march and breaks at the route**: the links
are in section 4.

Four defects, each with one owner, are fixed in this pull request, and two more repairs were built, measured and
withdrawn (part 3, section 6). The rest are design choices and are put to Jordan as consequences (part 3, section 7).

## 1. Method

The `premise-check` skill, slice scope, by execution. The ordinary account of each link was written before any
design note or implementing file was opened, and a second, blind account was written by a reader given only the
premise sentences (CLAUDE.md §10: the reading is shared, the oracle is forked). The two accounts agree on every
link; no link is ambiguous on the words alone.

Depths, as the skill names them: **EXECUTES** (a hand-built field given the right state produces the effect),
**FORMS** (the decision layer offers the act), **FIRES** (it appears in a seeded season with no hand in it).
Everything in sections 2 and 3 is EXECUTES: hand-built fields on the module (`modules/mass_battle/`), which are
fixtures and not canon. Section 4 reaches FORMS and FIRES. Seeds, counts and the fixture are stated with each
figure. Every figure in this part is from the tree at `ff0896b6`, before the fixes; the figures after them are in
part 3, section 6.

Scale, from `references/troops.yaml: deployment.scale`: a cell is 6 m, a tick 6 s, a bout 18 ticks, a field at most
6 bouts. A cell holds 50 men at deployment. The field is 387 cells square (2.3 km).

## 2. Battle scale: the links

Premise: *in a mass battle a commander orders a formation to move along a route through waypoints; formations keep
their spacing, take time to turn, and one that gets round an enemy's side flanks it; a force closed in on all sides
is encircled, and that changes the battle.*

| # | link | expected, from the words | observed | verdict · cause | owner |
|---|---|---|---|---|---|
| A1 | the field has places and distances | positions on one field, distances that change with movement | continuous positions on a 387-cell field; contact and halting read live positions | FOLLOWS | `hierarchy/units.py` (`_node_pos`, `_node_anchor`) |
| A2 | a formation has a footprint and a facing | frontage and depth from head-count; front, flanks, rear from its facing | width by depth in cells; a block front (`Unit.front`) and a separate facing for each cell | FOLLOWS | `geometry.footprint_for`, `Unit.front` |
| A3 | a commander gives the order | an event with an author; refusals visible | a unit row carries at most four standing orders from closed sets, written before the field; each applied order is traced (`orders_fired`); orders are obeyed without a draw as shipped (`ORDER_OBEY.arm` is `off`) | FOLLOWS, with a known limit confirmed (`H-943` item 2) | `orderofbattle.validate_standing_orders`, `core/contact.check_orders` |
| A4 | the order carries a route through waypoints | an ordered list, visited in order; the path matters | three waypoints three cells apart reached in order (ticks 6, 12, 18 for foot; 1, 2, 7 for horse); a waypoint counts as reached within half a cell. **(a)** the budget is 9 cells (54 m) for foot and 27 for horse, one bout's worth: a 20-cell route was cut to nothing, with a trace, and the unit moved 0.8 cells sideways in 72 ticks; **(b)** a waypoint not reached within 18 ticks of trying is dropped, whether or not the unit is closing on it; **(c)** a unit that finished a route 6 cells to one side stood 5.6 cells over at tick 10 and 4.9 at tick 18: it walks back toward the file it deployed in. Waypoints are absolute field coordinates only | FOLLOWS in order; **DEPARTS · BEHAVIOUR** for (a), where the ruling's record counts the whole battle (part 2, A1 and A2), and for (b) and (c) | `Unit._resolve_route_goal`, `Unit._route_speed_budget`, `config.ROUTE_BUDGET_TICKS` |
| A5 | it moves at a speed | distance is speed times time; horse faster than foot, light faster than heavy | heavy horse 3 cells a tick; the headcount body (`infantry`, Discipline 5) and the knights 1.0. **(a)** a diagonal is 29% slower than an axis: 0.707 cells against 1.0 (the step is normalised by the sum of the two offsets); **(b)** the code's own note and `ED-MB-0011` say a Discipline 4 body moves 0.7 cells a tick and it moves 0.49 (0.16 at Discipline 1 or 2): the Discipline factor is applied to the unit's step and again to each cell's; **(c)** every mustered foot type ships at Discipline 4 or below, so heavy foot, pike, spearmen, light foot and archers march at 0.49, skirmishers and levy at 0.16, the slowest troops on the field, and light horse (1.47) at half the pace of heavy; **(d)** a line marching by its flank stalls on alternate ticks | **DEPARTS · BEHAVIOUR** for (a), against `ED-MB-0102` (positions and geometry are continuous), and for (b); **INVERTED · WORD** for (c): "light" and "skirmisher" name the slowest | `Unit._node_advance` |
| A6 | minimum distances are kept | no two bodies on the same ground; friends keep an interval | no pair of cells, friend or foe, was closer than one cell in any tick of any probe; a unit routed through a standing friend stops one cell short and its waypoint is dropped with a trace. Intervals exist at deployment only: one cell between neighbours, two more for a wing, one clear row between lines | FOLLOWS for bodies. An interval kept in motion is ASSERTED (no owner) | `units.resolve_toi_and_commit`, `units.separate_all_bodies`, `armies.DEPLOY_GAP` |
| A7 | turning is limited by a turning angle | a turn costs time in proportion to its angle and to the frontage that has to swing | a cell's facing turns at most 60 degrees a tick at Discipline 5, 42 at 3 or 4, 24 below (the ruled "at least a couple ticks", `ED-MB-0018`). The block wheels a fixed share of the remaining angle each tick (half at Discipline 5), the same for a line 4 cells wide and one 48 wide; while it wheels, cells of the 48-wide line moved up to 3.35 cells in a tick at a speed of 1. A unit moves in any direction without turning: it side-steps at its marching speed | FOLLOWS for the cell; **DEPARTS · BEHAVIOUR** for the block: frontage costs nothing and the outer files outrun the unit's own speed | `units._slew_facing`, `Unit._node_advance` |
| A7b | the block faces what it fights | a unit turns to face its enemy | **(a)** in an army of several units each unit steers its centre at the column of its own corner, so it side-slips by half its width as it advances (a 16-cell unit: 0.24 cells sideways for every 0.25 forward), skews 33 degrees and meets its target obliquely. **(b)** the wheel's zero is the first bearing to the target, not the deployed front: a unit whose first target is abeam keeps its block side-on and slides in sideways | **DEPARTS · BEHAVIOUR**: (a) is fixed here; (b) is reported, and its repair is a question for Jordan (part 3, sections 2 and 6) | `Unit._node_advance` (the file-holding goal; the first-bearing branch) |
| A8 | contact engages | units that touch fight; a locked unit cannot walk away | a cell in contact halts; giving ground and retreat are orders | FOLLOWS (halting only was run) | `battle_loop.run_battle` |
| A9 | only the men at the contact line fight | the number fighting is bounded by the shared frontage | 1,600 men against 1,600 on a 16-cell front: as 8 by 4 cells they exchange about 70% of the casualties per exchange that they do as 16 by 2; the files of one unit that overhang the enemy do nothing | FOLLOWS. Only a whole unit beyond the enemy's span turns in (`MB_WHEEL`) | `core/contact_draw.py`, `Unit._resolve_maneuver_goal` |
| A10 | flanking | front, then flank, then rear, each worse for the struck | one attacker on one defender, 30 seeds an arc: struck in front the defender never draws to stand; struck on the flank it draws in 30 fields and fails 24; in the rear it draws in 30 and fails 18. The damage multiplier on the defender reads 1.0 in front, 1.0 on the flank (its men have turned to face by the time blows land) and 2.0 in the rear | FOLLOWS for front against the other two; flank against rear is not separated at this n | `orchestration._octagon_cell_mods`, `orchestration.stand_draw` |
| A10b | the record of a flank means a flank | a unit reported struck in flank was struck in its side | **(a)** the attacker of A10's flank strike, laid abeam of its target (A7b (b)), is itself drawn as struck in flank in 30 of 30 fields and fails 20; the flanked defender wins 3 fields and the flanker 7. **(b)** a unit that breaks its enemy and turns to the next is drawn as struck in flank by the unit it broke: horse that had beaten its opposite number drew to stand in 7 of 20 fields with no order and in 15 of 20 when told to hold. **(c)** three units against three, opposite one another and nobody overhanging (20 seeds): 51 stand draws for flank strikes, 31 of them on the middle units; half a unit out of step (three against four), 60 on the middle units, 40 of those as struck in the rear | **DEPARTS · BEHAVIOUR**: (b) was repaired, measured and withdrawn (part 3, section 6); (c) comes from the side-slip of A7b (a) and is measured again after its fix (part 3, section 3); (a) is reported | `orchestration._pair_reads`, `orchestration._contact_face` |
| A11 | encirclement | closed on all sides it cannot leave; if it breaks it is destroyed or taken | a body of 3,200 on hold, struck by bodies of 400 placed three cells off its faces (20 seeds, three bouts): in front only it broke in 0 fields; front and rear 20; front and both flanks 17; all four 20. When it broke it left with 3,198 to 3,200 men, was pursued by nobody (only mounted troops chase) and rallied in 11 of the 57. More faces struck means more stand draws and a damage factor of 1 + 0.5 for each face past the first | FOLLOWS for "worse than one flank"; **DEPARTS · BEHAVIOUR** for the state: nothing reads whether the broken have a way out | `orchestration.rout_exits`, `core/contact_draw.py` (crowding) |
| A12 | it changes the battle | same armies, same seed: wings that turn beat wings that stand | section 3 | **DEPARTS** as shipped | section 3 |
| A13 | the engine forms the orders | an unplayed commander tries a flank and answers one | section 4, links B8b to B8d | section 4 | section 4 |
| A14 | the record says what happened | who moved, turned, was flanked or surrounded | orders fired, every named draw, the order of breaking and a per-phase "flanked" flag are recorded. Nothing records a waypoint reached, a wheel, or a unit with no way out | FOLLOWS in part | `massbattle._report` |
| A15 | determinism | same seed, same battle; identical sides come out even | 40 of 40 same-seed pairs identical; 40 mirror fields, 40 drawn | FOLLOWS | `rngsource` |

**The broken stand where they broke.** A unit that routs inside a bout does not leave: a body routed by hand at tick 1
had moved 0.6 cells by tick 12, and the unit of its own side behind it advanced 2 cells in those ticks, blocked by
it. Its victor fares no better. With the enemy horse broken at the start and enemy foot standing 9 cells to one
side (20 seeds, three bouts), the winning horse reached the enemy foot in 0 of 20 fields whatever its order on
`enemy_broken`. Traced: its cells halt against the broken unit's bodies; once it turns toward its next target the
broken unit is read as striking its flank and it draws to stand (A10b (b)); and the bodies in front of it stop its
movement. The second of these is a defect; its repair was built, measured and withdrawn, because the larger side's advantage
in every field of unequal size turns out to rest on it (part 3, section 6 and question 6). The first and third are
one missing mechanism (part 3, section 1).

## 3. Cannae, staged

**The staging.** `massbattle.resolve_field`, the module's entry, with an order of battle for each side built only
from what a unit row offers: troop type and numbers, depth, post, posture, and standing orders from the closed sets.
Scale 1:10 of Polybius' figures. Rome: 7,050 heavy infantry in three units 4 cells deep (the same frontage as the
Carthaginian foot, as Polybius 3.113 implies: deeper, not wider) and 600 horse in two units, posture aggressive.
Carthage, formation `envelopment`: a centre of 2,400 spearmen in two units ordered to give ground
(`immediate: yielding`), two wings of 600 heavy infantry on `hold` and released when the enemy comes within 6 cells
(`enemy_range:6: stance aggressive`), 650 heavy and 350 light horse told not to chase (`enemy_broken: pursue
false`). Arms differ only in the Carthaginian order of battle: **plan** as above; **wings hold**, the control: no
release order; **no yield**: the centre stands; **bait**, Jordan's own description of 2026-07-24: the centre
advances and gives ground only when the enemy is within 4 cells (`enemy_range:4: yielding`); **line**: the same
troops in a plain line with no orders and no posts (the engine then deploys the two African units together on the
right of the centre, not one on each wing). A second set adds each side's light missile troops, which opens the field
from 3 cells to their range. 30 seeds an arm. No unit or side is special-cased.

| arm | Rome routed | Carthage routed | wings touched a Roman flank or rear (fields) | horse struck the Roman foot's rear (fields) | centre gave ground (cells, mean) | fields the centre broke | bouts (mean) |
|---|---|---|---|---|---|---|---|
| plan | 20 | 11 | 12 | 0 | 0.9 | 24 | 1.07 |
| wings hold (control) | 21 | 9 | 0 | 0 | 0.9 | 24 | 1.03 |
| no yield | 19 | 11 | 9 | 0 | 0.0 | 27 | 1.00 |
| bait | 17 | 17 | 4 | 0 | 0.8 | 30 | 1.13 |
| line | 28 | 4 | 30 | 0 | 0.0 | 30 | 1.00 |
| plan, light troops | 26 | 6 | 22 | 0 | 3.8 | 18 | 1.80 |
| wings hold, light troops | 24 | 6 | 12 | 0 | 2.8 | 29 | 1.80 |
| no yield, light troops | 17 | 18 | 2 | 0 | 0.3 | 28 | 1.03 |
| bait, light troops | 24 | 12 | 4 | 0 | 0.8 | 28 | 1.23 |
| line, light troops | 27 | 4 | 20 | 0 | 0.0 | 21 | 1.33 |

In some fields both sides rout, so a row's two counts can pass 30. "Touched" is geometric: a wing's cell within 1.6
cells of a Roman foot cell, at 60 degrees or more off that unit's line of advance; a wing that stands while the
Romans come up beside it counts.

**Link by link.**

| link | can it happen today | what it needs |
|---|---|---|
| the centre gives ground | yes: the `yielding` order moves it back while it faces the enemy, 0.9 cells (5 m) with the armies 3 cells apart, 3.8 with room | room behind and time: the field ends in about one bout (two minutes) |
| ... without breaking | no: the centre broke in 24 of 30 fields, on a stand draw in the first ticks | A10b (c): nearly every stand draw of the first five ticks is for a flank strike between units of two lines, which the side-slip produces |
| the wings hold | yes: the order fired in 30 of 30 | nothing |
| ... and then turn inward | in part: released wings touched a Roman flank or rear in 12 of 30 fields (22 with room), by the rule that turns in a unit with nobody in front of it | A7b (b): a wing released with the enemy beside it slides in side-on and is drawn as flanked itself; a turn that costs what its frontage implies (part 3, section 2) |
| the cavalry wins on a flank | yes: the Roman horse broke in 19 to 30 of 30 fields | nothing |
| ... and returns into the rear | no: 0 of 30 in every arm | the broken stand where they broke and pin their victor (section 2); nothing sends a unit across the field after its first target (part 3, section 4) |
| the encirclement changes the outcome | no: plan against wings hold is 20 against 21 Roman routs of 30 (26 against 24 with room). The plain line is the best Carthaginian arm (28, 27) | everything above; and a broken force with no way out is not destroyed (A11) |

**The repository's own preset** (`systems/mass_battle/sim/engine.py::build_envelopment`: a centre of 1,600 that
pins, two wings of 400 released at tick 4 into the `envelop` instruction, against one line of 1,600 on hold; its
`freeze_wings` switch is the control), 30 seeds, three bouts:

| wings | released: defender routed | frozen (control): defender routed | fields a wing got behind (released) |
|---|---|---|---|
| horse | 30 | 27 | 30 |
| foot | 10 | 27 | 0 |

The control routs the defender 27 times of 30 with no wing engaged, and foot that envelops does worse than foot that
stands. Both come from A7b (a): the centre side-slips, skews 33 degrees, meets the defender obliquely and the
defender is drawn as struck in flank.

## 4. Season scale: the links

Premise: *an army is ordered to march from one place to another along a route; it arrives after a time that follows
from the distance; if it meets an enemy army they fight a field battle, and how the armies are composed and
manoeuvre decides it.* Run by a second reader holding the same ordinary account, on `engine/season/` at `ff0896b6`.
Another branch (`claude/days-spine`, pull request 813) changes how long a march takes; the time link is reported as
this tree has it.

**Verdict.** The premise holds at B1 and B2 and first breaks at B3: a march has no route, takes no time over any distance and passes through enemy armies without meeting them; a hand-given order of battle does change a field, but in the shipped season (22 fields over 6 seeds x 2 seasons) no side carried more than one unit, a formation other than `line`, a standing order or a route, so composition and manoeuvre decide nothing there.

**Fixtures.** Two: the hand-built two-army scene of `engine/season/harness/field_scene.py`, which is a fixture and not canon (`FS`), and the shipped realm of `build_realm(seed)` (`REALM`), at the seeds and seasons stated in the rows and under the table.

Owners are `file::function`, with the `engine/season/` prefix dropped.

| # | link | expected, from the words | observed | verdict · cause | owner |
|---|---|---|---|---|---|
| B1 | an army is somewhere | a body of troops with a commander at a place on a map of routes | The army is a `Record` and stands where its holder stands. Its men stay at home as cohorts, so the army has a place only through him. A march by anyone but the Record's holder brings none of the army. | **FOLLOWS** (EXECUTES), with a note | `queries/world_q.py::army_commander`, `::march_origin` |
| B2 | someone with command orders it | only the holder of the right office; refusal visible; an event with an author | The positive case passes. 6 of 6 one-condition negatives are refused as `march.refused` with `clause:eligibility False`: seatless; borrowed seat; foreign holder; no seat named; seat without dispatch; seat vacated. A hearth target is refused `clause:party_gap`. | **FOLLOWS** (EXECUTES, FORMS, FIRES) | `loop/resolve.py::_eligible`, `loop/sides.py::sides_of` |
| B3 | the route | a path of adjoining places; choosable or shortest; closed ways unused; waypoints in order | No route on a march; `route`/`via_place` payload keys are ignored. `world_q.route` S-016 to S-013 runs through S-027 and S-026, both enemy-held, with the enemy's 4,000-man army in S-026: the march arrives at S-013 with no event and no meeting on the way. | **ASSERTED** (the path owner exists; the march does not read it) | would be `queries/world_q.py::route`, read by `loop/effects_combat.py::_eff_march` |
| B4 | time follows distance | longer is slower; on the road in between; a bigger army no faster | 5 distances (route cost 1.5, 4.5, 6, 9.5, 11.5; 1 to 7 edges): all declared and arrived at tick 0, one `travel_leg` each. Same with `route_pricing=on`, and with an army of 1 or of 4. FIRES: every declared-to-result pair falls in one tick. Seed 0: the same six Church officers fight or arrive at 6 towns in season 0 and 6 in season 1 (13 and 12 edges of road). | **DEPARTS · BEHAVIOUR** (possibly superseded by PR 813) | `loop/effects_migration.py::_relocate`, `::_legs`; `loop/effects_combat.py::_eff_march` |
| B5 | meeting the enemy | hostile armies at one place or on one road meet; friends do not; a side may decline | At the target: an enemy present gives a field, an own or empty town gives `field.unopposed`. On the road: never (B3). Seed 0: the Church leaves S-036 for Varfell's towns while two Varfell marches enter S-036 unopposed, so the two swap towns. The defender is never asked: no decline or withdrawal before the field. | target: **FOLLOWS**; road: **UNREACHED** (needs B3, B4); decline: **ASSERTED** | `queries/world_q.py::field_defender`, `loop/sides.py::sides_of` |
| B6a | the field uses the real army (EXECUTES) | actual units, numbers, commander | In `FS`, four units a side with types and roles reach the module. | **FOLLOWS** (EXECUTES) | `seam/wrappers/mass_battle.py::field_input`, `::_order_of_battle` |
| B6b | arrangement decides it (EXECUTES) | differently arranged equal armies get different results; enveloping flanks the enemy | Differs from the plain line on 40 of 40 paired seeds in every arm. Won of 40, walled / walls zeroed: line 14 / 11, `envelopment` formation **2 / 1**, `refused_flank` formation 0 / 0, `envelopment` doctrine 0 / 11, `refused_flank` doctrine 5 / 18, horse routed to the rear 16 / 12. Enveloper struck on the flank in 2.75 of 3 phases, enemy 1.62, same as under a plain line. | **INVERTED · BEHAVIOUR** for the `envelopment` formation (H-943 (7) known limit, confirmed and widened to the formation alone); otherwise FOLLOWS | `modules/mass_battle/orderofbattle.py::place_posts`, `references/troops.yaml` |
| B6c | does the difference trace to flank or rear contact | flank contact causes the gain | No. Routed horse, 10 fields: the defender's rear/flank contacts fall from 602 to 287; his extra losses are levy struck by levy from the front (46 men a field) and pursuit (177). In a plain line it is a shooting match: of men lost per field, volleys take 257 of 267 (attacker) and 138 of 142 (defender). | **DEPARTS · BEHAVIOUR** (module scale) | `modules/mass_battle/core/contact_draw.py::resolve_melee_pair` |
| B6d | having an army helps | more real troops, stronger side | With no army record each named person counts as 1,000 men; with one, only the Record's men are fielded. Seed 4: the King's army is 138 levies. The Duchess of Hafenmark marching on his capital wins 12 of 12; with his Record deleted, 0 of 12. The King attacking: 0 of 12 with his army, 9 of 12 without. It happens in play (seed 4, season 0). | **INVERTED · COMPOSITION** (EXECUTES and FIRES) | `modules/mass_battle/massbattle.py::resolve_field`, `::_oob_unit`; `seam/wrappers/mass_battle.py::_order_of_battle` |
| B6e | numbers matter | a bigger army wins more | One unit against one person's 1,000: heavy foot at 500 / 1,000 / 2,000 / 4,000 / 9,500 wins 1 / 11 / 19 / 20 / 20 of 20; levy 0 / 0 / 12 / 8 / 16. But 9,500 levy cut into 4 units wins 0 of 20 (20 draws), against 16 as one unit. | **FOLLOWS** for foot; **EDGE** for levy in several units | `modules/mass_battle/` (battle scale) |
| B7a | casualties come off the armies | off the units that lost them | Men do leave the row, but every unit is cut by the same share whatever it did: seed act x0, only the defender's cavalry broke, and the rows left are 0.966, 0.966, 0.968, 0.965. The module knows each unit's own losses (`_cohort_namer`'s `left`) and folds them to the cohort. | **DEPARTS · BEHAVIOUR** | `modules/mass_battle/massbattle.py::_cohort_namer`; `loop/effects_combat.py::_army_aftermath` |
| B7b | the loser retreats | to an adjoining place | The field moves nobody. The beaten commander stays in the town with the victor, his remaining 1,461 men with him. EXECUTES: he is offered one place and can `move` there. FIRES: offered in 1 of the 5 seeds hooked (0, 2, 3, 4, 5; the King's court, seed 4), taken by nobody. | **INERT** at FIRES (offered, never taken in n = 5 seeds x 2 seasons); FOLLOWS at EXECUTES | `queries/world_q.py::withdrawals`, `::withdrawal_rung`; `rosters.yaml: occasion_answers` (no `withdrawal` row) |
| B7c | a cut-off army is destroyed or captured | does not walk away | Surrounded (every town but the field and one far one given to the enemy): he is offered `duchy_varfell`, a tier of the map and not a place, and walks out to it at no cost. With nowhere to go at all he is offered nothing, stays free in the town, still holds it, and nobody is dead or detained. | **DEPARTS · EDGE** (the duchy exit); capture and destruction **ASSERTED** | `queries/world_q.py::withdrawal_rung` |
| B7d | what pursuit writes | pursued men lost, prisoners somewhere | `field:pursuit_loss` and `field:captured` ride the Event; the taken leave the row (up to 442 of 4,000 dead or taken in 5 won fields). `detain` edges are 0 before and after: no prisoner anywhere. | **FOLLOWS** for the loss; prisoners: known limit confirmed | `loop/effects_combat.py::field_observed`, `::_army_aftermath` |
| B7e | a beaten person is out of it | (none stated) | The body floors at 1. `REALM` seed 0: one defender (`p_npc_073`, S-027) is beaten in 4 fields over 2 seasons with share 0 each time, body 1,000 to 51 to 1, and is still at home defending the same town. | **DEPARTS · EDGE** | `loop/effects_combat.py::_eff_march` |
| B7f | the winner holds the field | (none stated) | The army arrives, `occupying_faction` names it, title unchanged: presence, never title (R-6). | **FOLLOWS** (EXECUTES) · DELIBERATE | `loop/effects_combat.py::_eff_march` |
| B8a | somebody orders a march | (none stated) | Offered in 5 of 6 seeds to 3 to 5 people (54, 61, 51, 0, 39, 3 offers); 62 attempted, 56 declared; 22 fields, 28 unopposed arrivals. | **FOLLOWS** (FIRES) | `queries/world_q.py::fields_in_reach`, `rosters.yaml: occasion_answers` |
| B8b | an unplayed commander has an order of battle | some order, not nothing | Every shipped build calls `army_presets.install`, though the contract note says "shipped off". Drawn tasks, no retry, so most of the plan fails: seeds 0 to 5, 15 armies, planned 122,500 men in 28 units, got 9,413 men in 9 units; **8 of 15 field nothing**; 2 of 15 field more than one unit; 0 have a formation but `line`, a post, an officer or a standing order. | **DEPARTS · BEHAVIOUR** (and STALE-PROSE in three notes) | `boot/army_presets.py::install` |
| B8c | he arranges it | standing orders, formation | The four organising verbs are offered 10 to 30 times a seed to 1 to 3 holders and attempted **0 times in 6 seeds x 2 seasons**; `recruit` likewise. If taken, `order_unit` would only restore `balanced`, whose `rows` are empty. No NPC act can name a strategy, doctrine, post or standing order. | **INERT** (FORMS for the choice, FIRES for the act) · BEHAVIOUR | `rosters.yaml: choice_sourced`, `occasion_answers`; `boot/army_presets.py::install` |
| B8d | manoeuvre reaches a real field (FIRES) | (none stated) | Of 22 fields: 16 dealt by `resolve_squad`, 6 by `resolve_field`; an order of battle on any side 2 (one unit of 138 then 111 levies); more than one unit 0; formation not `line` 0; standing order 0; `route` 0; `marshal` order 0; standing orders fired 0. Control, draws off at build (seeds 0, 2): 13 fields, 10 with an order of battle, 2 with more than one unit, still 0 formation, order or route. | **INERT · COMPOSITION** (FIRES) | as B8b, B8c; `seam/wrappers/mass_battle.py::squad_field` |
| B9 | the record | ordered, arrived, battle, result, with causes, in plain words | Declared, result and arrival are all logged and each cites the act; none cites another, and `field.won` precedes `army.arrived`. A bloodless draw is logged `march.refused` (1 of 8 fields of two named persons). `flanked` is true for both sides in 1.6 to 2.3 of 3 phases, plain line against plain line. | **DEPARTS · WORD / BEHAVIOUR** | `loop/effects_combat.py::_eff_march` (the `NO_CHANGE` return); `modules/mass_battle/massbattle.py::_flanked` |

**What each figure was measured on.** `FS` is `build(0)` of the hand-built scene: Hafenmark at S-016 against Varfell at S-026, 4,000 men each (1,800 heavy foot, 1,000 crossbow, 800 cavalry, 400 levy), S-026 walled (`fort_level` 1.0). `REALM` uses the shipped fixtures. "n" is different act ids on one world (a fresh forked copy each) unless seeds are named. On `FS`: B1, B2, B3, B4's five distances, B5 at the target, B6a, B6b (40 paired seeds, walled and with walls zeroed), B6c, B6e (the scene altered to one unit against one person; 20 draws), B7a, the EXECUTES cases of B7b and B7c, B7d, B7f and B9. On `REALM`: the FIRES lines of B4 and B5 (seed 0, 2 seasons), B6d (seed 4; 12 draws each way), the FIRES line of B7b and B7e, B8a, B8c and B8d (seeds 0 to 5, 2 seasons; the B8d control seeds 0 and 2), and B8b (seeds 0 to 5, at the build).

**Played back (realm seed 4, from the Event log).** The Duchess of Hafenmark sets out with her bodyguard and, in one season, occupies an undefended Crown town and is at the gates of the Crown's capital; no time passes between the order and the arrival. The King and six of his court are at home, but because he has an army on paper and most of it never formed, all that comes out to fight is 138 peasants. They break; the field for the capital is lost. Nobody is captured and nobody flees: the King and his court are offered a road out, do not take it, and stay in the palace. Next season she attacks the same people in the same palace again, and both sides break. No one on either side ever chose a formation.

"Wait, what?": instant travel (B4); 138 peasants instead of the court (B6d, B8b); the beaten court staying put (B7b).

**After a lost field.** The loser stays where he is; his flight is his own later `move`. A surrounded one leaves for a duchy; one with nowhere to go is left free. Pursuit writes a loss and a count of captured men who go nowhere.

Links B3 and B4 (no route, no time) belong to the days branch (`claude/days-spine`, pull request 813), which was not fetched; they are reported, not acted on, here.

## 5. Built, and unread or switched off

CLAUDE.md §0.2: nothing ships inert or turned off. On this path, as found:

Paths under `engine/season/` drop that prefix, as in section 4; battle-module paths are under `modules/mass_battle/`.

| mechanism | where | state, and the evidence |
|---|---|---|
| Preset orders of battle | `modules/mass_battle/troop_types/presets.py::plan`, `boot/army_presets.py::install` | **Not off**, though the contract note says "shipped off": called at every shipped build. Most of the effect is lost to failed draws (B8b). |
| Formations `envelopment`, `refused_flank` | `references/troops.yaml: formations` | No caller names one: `install` passes `line`, and there is no chooser source. 0 of 22 fields. |
| Ten manoeuvre doctrines (`stand_and_receive`, `hold_the_horse`, `refuse_to_chase`, `feigned_flight`, `envelopment`, `refused_flank`, `line_relief`, `reserve_against_a_turn`, `fighting_withdrawal`, `pursue_to_destruction`) | `references/troops.yaml: doctrines` | `install` passes `balanced`. The four doctrines that carry muster `shares` have empty order `rows`. |
| Three signal-gated orders (`charge`, `turn`, `close`) | `references/troops.yaml: doctrines` | `fire_signal` appears nowhere in the file and no unplayed commander signals, so that horse or foot holds for the whole battle. In the paired runs only `tick:0` and `immediate` ever fired. |
| Standing orders with a `route`, unit posts, officers, duels between officers | `modules/mass_battle/armyrecord.py::order`, `seam/wrappers/mass_battle.py::_duel_inputs`, `::_believed_officer_pools` | Written only by a hand-built `order_unit`; 0 units with an officer, post or order in 15 built armies. |
| Commander's choices at a window or lull | `seam/wrappers/mass_battle.py::_npc_window_decider`; `rosters.yaml: window_responses`; `Fixtures npc_decider_roles` | Off twice: `window_responses` is empty and `npc_decider_roles` is `()` (H-943 (3), confirmed). |
| Obedience draw on orders | `modules/mass_battle/config.py::ORDER_OBEY` | `arm` is `'off'`: an order whose trigger holds is applied with no obedience draw (`core/contact.py::check_orders`), so every order is obeyed (H-943 (2), confirmed). |
| Doctrine's commander post | `modules/mass_battle/armyrecord.py::commander_unit_for`, `troop_types/table.py::doctrine_commander_post` | `commander_unit_for` has no caller in `engine/`, `modules/`, `systems/` or `tools/`. |
| `marshal`'s `retreat_at` | `queries/world_q.py::standing_order`, `modules/mass_battle/massbattle.py::_retreat_orders` | Formed in 1 of 6 seeds (9 offers), attempted 0. EXECUTES: `resolve_field` ignores it when either side has an army; the squad entry is never given it; on a headcount side it is on the units but changed 0 of 8 fields at `0.5` and at `0.25`. |
| Siege | `rosters.yaml: march_postures` = `[storm]`; `loop/effects_combat.py::_siege` | `besiege` is built and not in the roster. |
| Surrender | `loop/effects_information.py::_eff_surrender` | Needs `siege.pressed`, which only `besiege` emits, so it can never succeed: offered 1,153 to 1,764 times a seed, attempted 5, refused 5. |
| Journey route and price | `queries/world_q.py::route`, `::leg_points`; `Fixtures route_pricing` | `off`, and a march is excluded even when on. |
| Hazard of the road | `queries/world_q.py::road_input`; `Fixtures road_hazard` | `off`. |
| Fatigue carried between fields | `references/troops.yaml: fatigue.carry`; `seam/wrappers/mass_battle.py::_entry_stamina` | Ships `'off'`: an army that fights 4 fields in a season enters each fresh. |
| Field supply | `Fixtures field_provisioning`, `data/fixtures.py::REALM_SWEEP` | `False`: off in the shipped realm. |
| Squad member's standing orders | `seam/wrappers/mass_battle.py::squad_input` | Always passes `()`; the squad entry deals 16 of 22 fields. |
| Standing-order behaviour `reform` | `modules/mass_battle/hierarchy/units.py::_ORDER_SAFE_FIELDS` (comment), `core/contact.py::_apply_order` | A unit row may set it (`ORDER_BEHAVIOURS` names it). It is accepted and applied as no change of shape: `_apply_order` skips it until a reader lands. |
| Stand draw's `reforming` term | `modules/mass_battle/orchestration.py::stand_draw`; `references/troops.yaml: stand` | Nothing sets `reforming` on a unit (searched `modules/`, `engine/`, `systems/`, `tools/`, `references/`), so the term never adds. |
| Role instructions `pin`, `loose`, `harass`, `screen`, `volley`, `shoot_move` | `modules/mass_battle/hierarchy/units.py::ROLE_INSTRUCTION_PRIMITIVES` | No primitive: each row is `None`, with the reason written. No role in `role_specs` carries any of them. |
| Roles `Screen`, `Pursue`, `Harass`, `Feint` | `references/troops.yaml: role_specs`, `troops:` | On no troop type's menu: `roles_for` over all 15 rows of `troops:` returns none of the four. |
| The `envelop` and `sweep` instructions | `references/troops.yaml: role_specs`; `modules/mass_battle/orderofbattle.py::ORDER_BEHAVIOURS` | `Flanker` (`envelop`) is on the menus of `cavalry` and `light_cavalry` only; no role carries `sweep`. `instructions` is not in `ORDER_BEHAVIOURS`, so a unit row's standing order can set neither. |
| Legacy envelopment goal | `modules/mass_battle/hierarchy/units.py::Unit._envelop_goal_legacy` | Reached only from `_envelop_goal`, by an enveloper that is not mounted, when `perimeter_faces` returns no face: fewer than 3 enemy cells, or all on one straight line. |
| Pool penalties for wrap, pocket and roll-up | `modules/mass_battle/orchestration.py::resolve_engagements`, inner `_per_cell_angle_mod` (`MB_ENVELOP_MOD`, `MB_POCKET_MOD`, `MB_ROLLUP_*`) | **Still read.** Computed for every contact pair. With `MB_OCTAGON_DMG` on, as shipped, it no longer weighs on the casualty draw (`core/contact_draw.py::resolve_melee_pair` applies it as levels only with the flag off). It still sets the envelopment-shock flag (value at or below -0.5, struck unit fixed in front by another body, attacker with no charge penetration), which `battle_loop.run_battle` turns into a Discipline check and, on a failure, a morale loss. |
| Perimeter face normals | `modules/mass_battle/perimeter.py`; `hierarchy/units.py::Unit._envelop_goal` | Faces are read only to choose which face a non-mounted enveloper aims at (the enemy cell nearest that face's midpoint). Nothing makes the unit approach along the face's normal: the comment in `_envelop_goal` calls the standoff approach "the next build", although its docstring says "approaches it SQUARE-ON". |
| Legacy lattice movement | `modules/mass_battle/hierarchy/units.py::Unit._lattice_cells`, legacy branch of `Unit.advance_cells`; `FIELD_MOVEMENT`, `MB_NODE_COHESION` | Ships off (both flags are on). `ED-MB-0102`'s row keeps it because three golden modes pin it. As read, `tools/ci_golden_modes_check.py` runs one mode with the flags off (`cell_legacy_mor1`); `systems/mass_battle/sim/bat.py` marks the other two legacy-lattice digests "gated by nothing". |

This pull request changes none of these mechanisms. They are listed because CLAUDE.md §0.2 rules that a setting, switch or code path with a justification is on and one without is deleted; each row's owner is its lane (the season rows are not this lane's), and part 3, section 7 names the ones that bear on movement.
