# Movement, formation and frontage in mass battles: the runs, statement by statement

## Status: PROPOSED (2026-12-25, lane MB; `ED-MB-0166`). Part 2 of 4. Reference only: it resolves nothing at runtime, and merging the pull request that carries it ratifies nothing in it.

What was run: `main` at `25ad388a`, on hand-built fields on `modules/mass_battle/` through the engine's own entries.
Every figure has a control. "PR 923" is the movement-and-routes pull request and "PR 919" the new-units one, both
unmerged, and each block says whether they change it. These are fixtures: evidence that the engine EXECUTES a thing on
a staged field, not that the game forms it in play. The scripts were hand-run and are not in the tree. The statements
S1 to S11 are Jordan's, set out verbatim and numbered in part 1, section 0
(`proposals/2026-12-25-mb-movement-formation-frontage-audit.md`). Three readers produced the runs, cited below as the
facing reading (S1, S3, S9, S10), the support reading (S2, S4 to S8, hollowing) and the shape reading (shapes,
formations, S11, the undecided armies).

## 1. The statements, in order S1 to S11

### S1. "each unit cell has its own facing even though the unit itself has its own centroid facing, which determines the general orientation of all cells in the unit and represents the command direction"

**Verdict on main: PARTLY.** Cells have their own facing and the unit has one, but the unit's is where its target
happens to be, not a command, and it does not orient the cells.

**What it would take to hold.** A run would show cells of one unit at different angles, and a unit angle that a
commander can set, that the cells follow, and that stays where it was ordered when the target is elsewhere. If not: one
shared angle, or a unit angle always equal to the bearing of the target, with no order that sets it.

**What the engine does.** Each cell has its own stored facing, and they differ. The unit has a second, separate facing
(`_node_facing`): the direction from the unit's anchor to the centre of the enemy unit it is targeting. It is not the
direction of travel, not the deployed front and not an order. The cells do not follow it: each cell turns by itself
toward the centre of the same target. Unit and cells agree because they aim at the same point, not because one leads the
other.

A third direction, the front of the block as laid out (`Unit.front()`), starts at the deployed front and turns only as
far as the unit's facing has turned since its FIRST reading. The first reading is taken whole, in one tick, wherever the
target is, and counts as no turn. So a unit whose first enemy is 90 or 180 degrees off has all its men facing that enemy
on tick 1 and its ranks still laid out for the old front, and they stay so.

A unit on `hold` never gets a unit facing at all. No order sets a facing: `facing`, `face`, `_node_facing` and
`advance_dir` are all refused. The nearest a commander has is `order_target_idx` (which enemy) and `route` (where to
walk); a unit marching a route sideways looks at its enemy while it walks.

**Runs.** One field each, seed 0, Discipline 5, 8 wide 4 deep, 18 ticks; geometry, no draw enters before contact.
Angles are off the deployed front. The control is the enemy straight ahead.

| staging | unit facing t1 / t18 | cells, lowest to highest, t1 | block front t18 | travel |
|---|---|---|---|---|
| enemy straight ahead (control) | 0 / 0 | -5 to 5 | 0 | 0 |
| enemy 45 off | 45 / 46 | 40 to 50 | 1 | 43 |
| enemy 90 off | 90 / 90 | 88 to 92 | 0 | 91 |
| enemy dead behind | 180 / 180 | 179 to 181 | 0 | 180 |
| ordered route sideways, enemy ahead | 1 / 12 | -4 to 7 | 11 | 90 |
| two enemies, nearest ahead, ordered to target the one at 90 | 90 / 90 | 88 to 92 | 0 | 90 |
| `hold`, enemy 90 off | none / none | none set (reads as deployed front) | 0 | none |

Target switched by order from ahead to 90 off on tick 5: cells turned 60 a tick, unit facing 48 then 24 then 12 (control
ticks 1 to 4: both 0). The cells lead and the unit lags, the reverse of the statement.

**Owner.**

- `hierarchy/units.py::_node_advance` (unit facing, lines 1720-1742 on main; first reading taken whole at 1725).
- `hierarchy/units.py::_commit_cell_position` (cell facing, 1812-1816: reads the target's centre, uses the unit facing
  only as a starting value).
- `Unit.front` 1832; `_ORDER_SAFE_FIELDS` 198 (no facing field).
- Switches: `MB_FACING_MODEL` = True, `MB_FACING_ATTENTION` = True (both read there).

**PR 923 / PR 919.** PR 923 does not change it (angles within about 1.5 degrees of main on the unit facing at every
stage). PR 919 does not change it (angles identical; the order list gains `in_hand`, still no facing).

**Not run, or not sure.** A unit with no enemy on the field at all.

### S2. "units have their front cells being supported by cells behind them, which means front cells continually get their troop count 'healed' at expense of supporting cells losing troops"

**Verdict on main: PARTLY (it holds in a frontal fight; it fails for a flank or rear contact).** The front is topped up
each tick by a men-conserving transfer from the rear, but from the unit's last cell instead of the cells behind, without
limit or delay, with almost no effect on the fight, and by a rule that reads no contact.

**What it would take to hold.** A run would show front cells falling under blows then rising in the same tick, and cells
behind falling by exactly that many men. If not: the front only falls, or rises with no fall elsewhere.

**What the engine does.** Every tick, after both sides' casualties are applied, `Unit.close_ranks` pours the unit's
living men back into its cells in one fixed order: foremost rank first (along `Unit.front()`, the way the BLOCK is laid
out), then by file label, each cell topped to its starting number until the men run out. So front cells are back to full
every tick, with no limit on men per tick, no delay, no cost.

It is a true transfer: the total does not move. The men do NOT come from the cell behind or from the file: the whole loss
appears in one place, the last file of the last rank, whichever file was struck; the ranks between never change until the
rank behind them is gone. The routine reads no contact at all: it does not know which cells are fighting. When the cells
behind are empty, the front rank thins from its high-numbered file inward while the other files are kept full. Men move
without their morale (each cell keeps its own).

**Runs.** Defender on hold, 8 wide, 50 men a cell; struck in front by heavy infantry 8x4x50.

| staging | control | n, seeds | figure |
|---|---|---|---|
| levy 8x4, tick 3 | same tick, cell by cell | seed 0 | each of 8 front cells 50.0 -> 48.77 (blows) -> 50.0; ranks 2 and 3 unchanged; rank 4 files 0-6 unchanged at 50, file 7 alone 27.56 -> 17.75 (= the 9.8 lost) |
| levy 8x4, whole fight (24 ticks) | men before against after refill | seed 0 | drift 0; rank 4 goes 400 -> 31 while ranks 1-3 stay 400 |
| levy 8x4 refill ON | refill OFF | 20, 0-19 | men per front cell at tick 12: 50.0 / 28.5; moved into the front 14.4 a tick / 0; LOST a tick 14.4 / 14.3; INFLICTED a tick 0.52 / 0.52; breaks at tick 20.2 / 20.7 |
| levy 8x1 refill ON | refill OFF | 20, 0-19 | front cell 32.0 / 35.8, net refill 0 (nobody behind); lost 17.4 / 16.6; breaks at tick 8.2 / 6.8 |
| heavy infantry 8x4 against its own kind | refill OFF | 8, 0-7 | the refill moves 0.22 men a tick in total; nothing else differs |

So the refill is real but changes little of what the unit suffers or deals: losses are drawn from the ATTACKER's front
men, and a thinned front is partly made up by the support term below (`mirror_refill.py`, light infantry, one tick:
front cells 50 -> 25 -> 10 men inflict 3.02 -> 2.17 -> 1.66, and suffer 0.48 in all three).

What else depth does for the front, each measured with its own switch thrown (levy 8x4, n 20):

- **Supporting ranks.** `core/exchange.py::_pair_troops` adds the men behind the contact cells, along the line of
  contact (so a flank is backed by the files beside it), weight 1.0 / 0.7 / 0.5 for the 1st / 2nd / 3rd rank behind,
  capped by weapon (`support_ranks`: sword-class, levy, archers 1; spear-class and heavy infantry 2; pike 3). Raises what
  the unit INFLICTS. SHIPS ON (`SUPPORT_STACK_ENABLED`, `MB_SUPPORT_RANK_CAP`). Off for both sides: lost 14.4 -> 5.4 a
  tick, inflicted 0.52 -> 0.33.
- **Stamina.** `percell.update_stamina`: an engaged file drains 12 / (its count of live ranks) a tick, and tired men are
  felled faster (`rounds_d`). SHIPS ON (`MB_DEPTH_ROTATE` 1.0). Mean stamina at tick 12: 4 deep 81, 1 deep 51; with
  depth ignored a 4-deep unit falls to 28 and loses 18.6 a tick instead of 14.4. This, not the refill, is where relief
  protects the front.
- **Absorbing a charge.** `percell._defender_depth`, subtracted from the charger's penetration and in the wall's
  preparedness (`resolution._wall_prep`). SHIPS ON; not exercised here (foot only).
- `MB_ENVELOP_DEPTH_RESIST` 0.3: depth softens an angle penalty that, with `MB_OCTAGON_DMG` on, only decides the
  "shocked" flag. Read, near-inert.
- **Morale.** No depth term. Breaking is on the share of the whole unit lost, so more ranks break later only because
  there are more men.

**Owner.** `hierarchy/units.py::Unit.close_ranks` (line 910), called `battle_loop.py::run_battle` (line 382); switch
`MB_CLOSE_RANKS` = True (`config.py`:51, read at both).

**PR 923 / PR 919.** PR 923 does not change it (`close_ranks` identical in source; `s2.py` output identical to the last
digit). PR 919: `close_ranks` identical in source; its stamina drain is multiplied by a carried-weight factor; `s2.py`
not run there.

**Not run, or not sure.** Mounted troops and charges; volley losses (same refill follows, by reading). Refill with cell
morale: that broken cells are refilled or drained without their morale is read, not measured.

### S3. "this means that if a unit is engaged with another unit, then all of the troops cells are actively turning towards the engaged cells in their unit"

**Verdict on main: PARTLY.** Only the cells at the contact turn to it (0.12 of a held unit struck in flank, 0.00 struck
in rear); the depth turns toward one chosen enemy's centre, not toward the engaged cells.

**What it would take to hold.** After contact on any face, the share of the unit's cells within 45 degrees of the nearest
enemy contact would climb toward 1.00 at every depth. If not: only cells at the contact turn, or none, and the share
stays near its value before contact.

**What the engine does.** Two separate rules turn cells, and neither reads "where my unit is engaged".

1. A cell with an enemy cell within 2.0 pitches turns toward those enemies, unless they lie more than 105 degrees off its
   facing, when it does not see them and never turns. That reaches the contact rank and a few cells of the next one.
2. In a unit that is free to move, each cell not itself in contact turns toward the centre of the unit's ONE target, the
   enemy unit whose centre is nearest (or the ordered one), in contact or not. A unit on `hold` skips rule 2 altogether.

So a unit on hold struck in flank turns its contact cells and nothing behind them, and struck in rear turns nothing. A
free unit with a single enemy already has every cell facing it before contact. A free unit held in front and struck in
flank or rear by a second enemy keeps its depth facing the first, unless the second enemy's centre becomes the nearer
one, and then its depth swings to the second and away from the first.

**Runs.** D 8 wide 6 deep, attacker 6 by 6, Discipline 5, 20 seeds, 48 cells each; the shipped stand draw switched off
in process so the unit lives to turn, since it breaks most units on the tick of a flank or rear contact (see S10). The
control is a held unit struck in front.

| staging | share of all cells within 45 degrees, at contact / 9 ticks on | by distance from the contact, 9 ticks on (under 1.6, to 2.6, to 3.6, to 4.6, beyond) |
|---|---|---|
| hold, struck in front (control) | 1.00 / 1.00 | 1.00 1.00 1.00 1.00 1.00 |
| hold, struck in flank | 0.08 / 0.12 | 0.83 0.17 0.00 0.00 0.00 |
| hold, struck in rear | 0.00 / 0.00 | 0.00 0.00 0.00 0.00 0.00 |
| hold, flank, turn-to-aggressor off (ablation) | 0.00 / 0.00 | all 0.00 |
| free, one enemy, on the front / flank / rear from the start | 0.98 / 0.96, 1.00 / 0.98, 1.00 / 0.98 | already facing it before contact |

The front row is a weak test: those cells faced that way before anything happened. In the two-enemy runs (S10 c) the
depth stays on the front enemy when a second one 6 deep strikes flank or rear.

**Owner.**

- `hierarchy/units.py::turn_to_face_aggressors` (2392 on main; called at `battle_loop.py` 458, end of tick).
- `hierarchy/units.py::_commit_cell_position` (1812-1816); `hold` returns at `_node_advance` head, 1592.
- Target chosen by `core/contact.py::assign_targets` (533, nearest centre).
- Switches: `MB_FACING_ATTENTION` = True, `MB_FACING_FOV_GATE` = True, `OCTAGON_LOCAL_REACH` = 2.0, `FOV_HALF_DEG` = 105
  (all read there).

**PR 923 / PR 919.** PR 923 does not change it (contact shares after 9 ticks identical: flank hold 0.12, rear hold 0.00;
contact comes one tick earlier in four of six stagings). PR 919 does not change it (output identical).

**Not run, or not sure.** Units other than heavy infantry; shapes other than a block.

### The staging and master table shared by S4 to S8 and by hollowing (section 2)

Defender: levy, one Line of 12 files x 12 ranks, 25 men a cell (3600), Discipline 5, on hold. Attackers: heavy infantry,
50 a cell, 4 ranks, always 8 files and 1600 men IN ALL, Discipline 5, laid already facing the struck side and driving
straight in. No attacker broke in any arrangement. 3 bouts of 18 ticks at most. A square unit is used so front, flank
and rear are equally wide.

Three things the engine gives a flank or rear attacker, all shipping ON, thrown one by one in the reader's own process:

- **(a) ARC**, per struck cell: exposure x1.0 front, x1.5 flank, x2.0 rear, until the cell has turned
  (`OCTAGON_DMG_MULT`).
- **(b) STAND DRAW**: one will-to-stand roll per bout for the whole unit on the first flank or rear contact; a Failure
  routs it on the spot (`orchestration.stand_sites`).
- **(c) CROWDING**: exposure x(1 + 0.5 x (faces struck - 1)) (`MULTI_SIDE_SHOCK`).

(a) and (b) belong to the arc. (c) is the only term that ACTED on "struck on several sides". A second one exists and
ships on, the "shocked" flag (`MB_ENVELOP_SHOCK`: fixed in front by one body and struck on flank or rear by another,
then a Discipline check and a morale hit), but it fired in 0 of 1,031 contact ticks of front-and-flank, front-and-rear
and two-flanks fields, and the same fields with it off are identical (`shock.py`, n 10). Why it never fired was not
chased.

"Bare" below means (a), (b) and (c) all off: what remains is the support itself being shared or stretched. Loss = men
lost a tick, mean of the first 12 ticks with the stand draw off (with it on, 13 of 20 defenders are gone after tick 1 and
there is nothing to average). n = 20, seeds 0-19 for every row of the master table.

Master table (main):

| arrangement (same 1600 men) | SHIPPED: broke within one bout, of 20 | SHIPPED: mean tick of break (all broke, 20/20) | stand draw off: loss | stand draw off: tick of break | + crowding off: loss | BARE: loss | BARE: tick of break | mean arc | faces the engine counts |
|---|---|---|---|---|---|---|---|---|---|
| F1 one of 8 files, front | 0 | 38.1 | 12.8 | 38.1 | 12.8 | 12.8 | 38.1 | 1.00 | 1 |
| F2 two of 4, front, touching | 0 | 36.0 | 13.8 | 36.0 | 13.8 | 13.8 | 36.0 | 1.00 | 1 |
| F2e two of 4, front, at its two ends | 0 | 42.9 | 10.8 | 42.9 | 10.8 | 10.7 | 43.2 | 1.01 | 1 |
| F4 four of 2, front | 0 | 36.0 | 12.8 | 36.0 | 12.8 | 12.8 | 36.0 | 1.00 | 1 |
| F4e four of 2, front, spread | 0 | 36.0 | 15.2 | 36.0 | 15.2 | 13.3 | 36.0 | 1.14 | 1 |
| L1 one of 8, one flank | 13 | 8.2 | 15.2 | 42.0 | 15.2 | 12.7 | 43.2 | 1.19 | 1 |
| L2 two of 4, SAME flank | 10 | 10.0 | 23.4 | 34.6 | 15.3 | 14.1 | 42.6 | 1.09 | 2 (!) |
| LR two flanks | 13 | 7.3 | 17.8 | 36.1 | 17.8 | 13.6 | 36.4 | 1.30 | 1 (!) |
| LRx two flanks, both one row nearer the rear | 10 | 10.9 | 20.5 | 35.9 | 13.5 | 12.7 | 42.9 | 1.06 | 2 |
| FL front and flank | 13 | 7.3 | 25.1 | 29.7 | 16.4 | 14.3 | 35.7 | 1.15 | 2 |
| B1 one of 8, rear | 13 | 8.2 | 25.0 | 54 (13/20 broke) | 25.0 | 12.8 | 2/20 broke by 54 | 2.00 | 1 |
| B2 two of 4, rear | 13 | 7.3 | 25.0 | 54 (18/20 broke) | 25.0 | 13.8 | 0/20 broke by 54 | 2.00 | 1 |
| FB front and rear | 13 | 7.3 | 27.3 | 36.6 | 20.1 | 13.2 | 42.0 | 1.50 | 2 |
| FLR front 4, flanks 2 and 2 | 13 | 7.3 | 26.2 | 27.1 | 17.1 | 14.0 | 32.1 | 1.29 | 2 |
| FLRB four of 2, all round | 13 | 7.3 | 32.2 | 27.9 | 23.3 | 15.8 | 36.0 | 1.47 | 2 (!) |

L2 and LRx break less often at tick 1 because they read "flank", obstacle +1, where the others read "rear", +2. LRx
SHIPPED: broke at tick 1 in 10, tick 19 in 9, tick 37 in 1. Break ticks of every other flank or rear row: 1 and 19, one
field at 37 in L1 and B1. Those ticks are the once-a-bout stand draw. The seeds and draw keys are shared, so equal
counts across rows are the same rolls landing alike.

Two defects read off this table, both used below:

- **GHOST CONTACT.** A contact cell emptied of men stays "in contact": the attacker neither steps past it nor fells
  anyone. In B1 the rear rank is empty by tick 12-24 and the defender then loses 0.00 men a tick to the end (3300 of 3600
  left, exactly the rear rank gone).
- **THE FACE COUNT TURNS ON A FRACTION OF A CELL.** `_contact_face` calls a flank contact "rear" when the bearing passes
  90.01 degrees. Two flank attackers slid along the flank in steps (`faces.py`, one seed, 18 ticks each) read as two
  faces at -2, -1 and -0.25 rows and as ONE face ("rear") at -0.5, 0, +0.25, +0.5, +1 and +2; bearing 80 to 99 degrees.
  Four attackers all round never count more than 2.

### S4. "consequently units that are engaged on multiple sides are consequently trying to 'heal' their fronting cells from a reduced pool of support cells"

**Verdict on main: PARTLY.** The pool is common and empties sooner when more sides are struck, but no fighting cell on
the front or flank is ever short of men for it; a flat "faces struck" multiplier stands in for the strain.

**What it would take to hold.** With more faces engaged, the cells touching nobody would hold fewer men per fighting cell
AND the men reaching each fighting cell would fall short of its losses. If not: every engaged cell is topped up however
many faces are engaged.

**What the engine does.** There is one pool, the whole unit, and it does drain faster when more sides are struck, but
only because more men are being killed. The refill has no limit per tick and no notion of a face, so a second or third
engaged face costs the first nothing: front and flank cells are full (25.0) at the end of every tick in every
arrangement. The one face that is short is the REAR, and not from sharing: the fill order runs from the laid-out front
backward, so the rear rank is last in line and pays for the others. No quantity in the engine is "support per fighting
cell"; the strain a unit feels from several sides is the flat crowding multiplier (c), which reads the number of faces
and not the pool.

**Runs.** n 10, seeds 0-9, stand draw off, per tick, ticks 1-12; control = front only.

| staging | front: lost / moved in | flank: lost / moved in | rear: lost / moved in | men a fighting cell after refill | men in cells touching nobody, mean of ticks 1-12, then ticks 19-30 |
|---|---|---|---|---|---|
| F1 front only (control) | 13.0 / 13.0 | - | - | 25.0 | 3319, 3060 |
| F2 two in front (control) | 14.0 / 14.0 | - | - | 25.0 | 3274, 2989 |
| FL front and flank | 11.1 / 11.1 | 14.2 / 14.2 | - | 25.0 and 25.0 | 3230, 2664 |
| FB front and rear | 10.4 / 10.4 | - | 17.1 / 8.8 | 25.0 and 16.7 | 3248, 3004 |
| LR two flanks | - | 9.0 / 9.0 and 9.0 / 9.0 | - | 25.0 and 25.0 | 3284, 2894 |

With the arc, crowding and stand draw off, loss is 12.8 (front), 14.3 (front and flank), 13.2 (front and rear): sharing
the pool by itself adds nothing beyond the spread two bodies in front already show (12.8 to 13.8).

**Owner.** `hierarchy/units.py::Unit.close_ranks` (line 910) for the pool; `core/contact_draw.py::resolve_melee_pair`
(lines 289-293) with `orchestration.py::_compute_atom_sides` (line 283) for crowding; switches `MB_CLOSE_RANKS` = True,
`MULTI_SIDE_SHOCK` = 0.5, `MB_OCTAGON_DMG` = True (all read).

**PR 923 / PR 919.** PR 923 does not change it (n 10, loss: front 13.0 both; front and flank 25.3 -> 23.7; front and
rear 27.5 both; two flanks 18.0 -> 17.4). PR 919 does not (n 10, stand draw off: every figure of front, front and flank,
front and rear, two flanks equal to main: 13.0, 25.3, 27.5, 18.0).

**Not run, or not sure.** A defender free to turn (all are on hold). A body that wheels turns `front()`, and with it the
fill order.

### S5. "a unit that is fronted on opposite sides, then, is being pulled in opposite directions for 'healing' from the support cells"

Read, on the owner's clarification, as STRAINED, not split.

**Verdict on main: ABSENT; for front-and-rear the rear face is robbed to feed the front.** For front-and-rear, support
is pulled one way only, away from the rear face and out of it. For two flanks, both faces are kept full. (First written
as "opposite"; corrected after the critic's pass: the reverse of the statement would be a unit better supplied when
struck both ways, and no run shows that.)

**What it would take to hold.** The ranks between the two faces would give men to both, and each face would be refilled
less fully than when both attackers are in front. If not: the middle feeds one face, or neither.

**What the engine does.** The middle feeds neither for most of the fight: ranks 4 to 9 give up 0.00 men a tick, ticks
1-12 and 19-30 alike. All refill comes from the last rank, then the last but one, and flows one way, to the front. A unit
struck front and rear therefore draws its FRONT's replacements out of the very cells its REAR is fighting with. When the
rear rank is empty (by tick 12; about 20 with every bonus off) the rear fight simply stops: ghost contact, nobody felled
there, while the middle still stands at full strength behind the emptied cells. With two opposite FLANKS both faces are
kept full, again from the last rank.

**Runs.** n 10, seeds 0-9, stand draw off.

| staging | control | figure |
|---|---|---|
| FB front and rear, ticks 1-12: refill as a share of loss | two attackers both in front (F2) | front 100%, rear 51% / 100% |
| FB: men moved in per engaged cell per tick | F2 | 2.40 (front 2.61, rear 2.19) / 1.46; higher, not lower, because the arc and crowding kill more |
| FB ticks 19-30, rear | front of the same unit | lost 0.00, moved in 0.00, 0 men a cell / lost 14.2, moved in 14.2, 25 men a cell |
| B1 rear alone, ticks 1-12 | F1 | moved in 8.3 of 25.0 lost / 13.0 of 13.0; 53% of the men "moved" in B1 come out of cells that are themselves in contact |

**Owner.** `hierarchy/units.py::Unit.close_ranks` (line 910): sort key is depth along `front()` (line 1832); no contact
is passed to it. `MB_CLOSE_RANKS` = True.

**PR 923 / PR 919.** PR 923 does not (front and rear: loss 27.5, break at tick 37.0, identical). PR 919 does not (loss
27.5, break 37.0, identical).

**Not run, or not sure.** As S4.

### S6. "the more points of contact that a unit has with an opponent, the more points that stress the supporting cells"

**Verdict on main: PARTLY.** More FACES struck is worse, by a flat multiplier; more points of contact on a face is not,
and in neither case does the support carry the stress.

**What it would take to hold.** At equal total strength, loss and breaking would worsen from 1 to 2 to 4 attackers, on
one face as well as around. If not: only the faces matter, or nothing does.

**What the engine does.** The number of contacts by itself does nothing. One body of 8 files, two of 4 and four of 2 on
the same front cost the defender much the same (12.8 to 13.8 a tick) and break it at about the same tick; four spread to
the ends cost 15.2, of which 1.9 is the arc (the end bodies overlap the corners). The count of engaged enemies exists
(`count_engagements_per_atom`) but is read only when the octagon damage switch is off, and it ships on, so nothing reads
it. What is read is the number of distinct FACES, as exposure x1.5 for two, x2.0 for three, x2.5 for four; in these runs
it never got past two, because a flank contact is so easily read as "rear". The same count also multiplies the drain on
stamina.

**Runs.** n 20, seeds 0-19; control is 1 on the front.

| staging | loss (stand draw off) | tick of break | broke within a bout, SHIPPED | loss, BARE |
|---|---|---|---|---|
| 1 on the front | 12.8 | 38.1 | 0/20 | 12.8 |
| 2 on the front | 13.8 | 36.0 | 0/20 | 13.8 |
| 4 on the front | 12.8 | 36.0 | 0/20 | 12.8 |
| 4 on the front, spread to its ends | 15.2 | 36.0 | 0/20 | 13.3 |
| 4 around | 32.2 | 27.9 | 13/20 | 15.8 |
| 4 around, crowding off | 23.3 | 30.0 | not run | 15.8 |

So of the 19.4 extra men a tick that four-around costs over one in front: 8.9 is crowding (the face count), 7.5 the arc,
3.0 what remains with everything off (9.1 contact cells against 8.0 accounts for some of it).

**Owner.** `orchestration.py::_compute_atom_sides` (line 283), read by `core/contact_draw.py::resolve_melee_pair`
(289-293); `core/contact.py::count_engagements_per_atom` (738), read only under `if not MB_OCTAGON_DMG`
(`contact_draw.py`:220-221). `MULTI_SIDE_SHOCK` = 0.5 (read); `ENCIRCLEMENT_PENALTY` = 1 (never reached as shipped).

**PR 923 / PR 919.** PR 923 does not (four around, n 10: loss 34.4, break 28.1; main n 10 breaks at 28.8). PR 919:
four-around not run; the count and multiplier are unchanged in source.

**Not run, or not sure.** The support reading gives no separate list for S6.

### S7. "the further apart these points of contacts, then, the more the unit will suffer a penalty in being able to defend itself because the ability to coordinate 'healing' from support cells is further stressed"

**Verdict on main: ABSENT.** Distance between contacts is read by nothing, and the outcome does not follow it.

**What it would take to hold.** Harm would rise from touching, to the two ends of one face, to adjacent faces, to
opposite faces. If not: flat, or no order by distance.

**What the engine does.** Nothing measures the distance between two contacts; the reader read every reader of the pair
list on the melee path and none compares one contact's place with another's. Two attackers at the two ends of the front
do LESS harm than side by side. Front and flank does about as much a tick as front and rear and breaks the unit sooner,
because both read "two faces". With the arc, crowding and stand draw off there is no rise with distance.

**Runs.** Two attackers of 4 files each, n 20, seeds 0-19; control is touching, front.

| distance | loss (stand draw off) | tick of break | broke within a bout, SHIPPED | loss, BARE | tick of break, BARE |
|---|---|---|---|---|---|
| touching, front | 13.8 | 36.0 | 0/20 | 13.8 | 36.0 |
| two ends of the front | 10.8 | 42.9 | 0/20 | 10.7 | 43.2 |
| front and flank | 25.1 | 29.7 | 13/20 | 14.3 | 35.7 |
| two flanks | 17.8 | 36.1 | 13/20 | 13.6 | 36.4 |
| front and rear | 27.3 | 36.6 | 13/20 | 13.2 | 42.0 |

**Owner.** None.

**PR 923 / PR 919.** PR 923 does not (two ends of the front, n 10: loss 11.5, break 40.8, below front alone's 13.0). PR
919: two-ends not run; front and rear against front and flank identical to main (27.5 and 25.3).

**Not run, or not sure.** Why two ends of a front is milder than side by side (the engaged width differs: 8.8 attacker
cells in contact against 9.6). Not chased.

### S8. "consequently a pincer attack on a unit has the biggest negative impact"

**Verdict on main: PARTLY.** Front and rear costs the most men a tick of any two-body attack, by the arc and face
multipliers, but it does not break a unit soonest (front and flank does), and as shipped it breaks it no more often than
one body in the rear.

**What it would take to hold.** Front-and-rear (or two flanks) would be worst of all arrangements of two bodies, on every
figure. If not: another arrangement is as bad or worse.

**What the engine does.** As shipped the pincer is not singled out. Any contact on a flank or rear rolls the same
once-a-bout stand draw, and that roll decides the field: a single body in the rear breaks the unit within a bout as often
(13/20) as front and rear, front and flank, two flanks, or four around. Take the draw away and front and rear has the
highest loss of any two-body arrangement in the first 12 ticks (27.3), narrowly over front and flank (25.1), but then the
rear fight dies in the emptied rear rank and the unit lasts to tick 36.6, no sooner than under two bodies in front
(36.0). Front and flank breaks it at 29.7. A pincer on the two flanks is milder still, and usually counts as one face.

**Runs.** From the master table above (n 20, seeds 0-19).

- Ranking by tick of break, stand draw off (worst first): front + both flanks 27.1; four around 27.9; front and flank
  29.7; two on one flank 34.6; two flanks one row back 35.9; two or four in front 36.0; two flanks 36.1; front and rear
  36.6; one in front 38.1; one on a flank 42.0; two ends of the front 42.9; rear alone 54 or never.
- Ranking by loss a tick: four around 32.2; FRONT AND REAR 27.3; front + both flanks 26.2; front and flank 25.1; rear
  alone 25.0; two on one flank 23.4; two flanks one row back 20.5; two flanks 17.8; one flank 15.2; front, all layouts,
  10.8 to 15.2.
- Arc bonus against support stretch, apart (loss a tick over one body in front, 12.8): front and rear +14.5 = crowding
  7.2 + arc 6.9 + support shared or stretched 0.4. Two flanks +5.0 = crowding 0 + arc 4.2 + stretch 0.8. Front and flank
  +12.3 = crowding 8.7 + arc 2.1 + stretch 1.5. Two bodies in front, no stretch possible, already read +1.0. So the
  stretch term is no larger than what dividing one attacking body in two does on a single face.
- Two exceptions noted, not explained: with everything off, front + both flanks breaks at 32.1 and front and flank at
  35.7, against 36.0 for two in front.

**Owner.** `orchestration.py::stand_sites` (1107), `stand_draw` (979): base 1, `struck_flank` +1, `struck_rear` +2, no
term for a second attacker or an opposite face; STAND arm = on. Crowding as S6.

**PR 923 / PR 919.** PR 923 does not (n 10, stand draw off: tick of break front and flank 30.0, front and rear 37.0, two
flanks 36.5; main 30.0, 37.0, 36.1; SHIPPED mean break 10.0 for all three on both). PR 919 does not (30.0, 37.0, 36.1;
shipped mean break 10.0 for all three: identical to main).

**Not run, or not sure.** Other defender shapes in these arrangements (a 16x4 line has a 4-cell flank); other troop
types. Heavy infantry against its own kind loses 0.2 men a tick in front, so there only the stand draw could decide.

### S9. "individual cells that are part of a troop that is currently engaged are not able to instantaneously change their facing upon engagement due to command/coordination"

**Verdict on main: HOLDS, for a struck cell that can see its attacker.** The turn is rate-limited and slower at lower
Discipline, which is the test set out below and the coordination the statement names. Beside it: the turn starts on the
tick of contact with no pause for a command; a unit with no target yet takes its first turn whole in one tick, normally
before contact; and a cell struck from behind never turns at all, which is a fault of S3 and S10 and not an
instantaneous turn. (First written as "partly"; corrected after the critic's pass.)

**What it would take to hold.** A struck cell would turn by a limited angle a tick, slower at lower Discipline, perhaps
after a pause. If not: the whole 90 or 180 degrees in one tick.

**What the engine does.** A cell turns at most 60 degrees a tick times a Discipline step (5 and up: 1.0; 3 and 4: 0.7;
below 3: 0.4). It starts at once: the turn runs at the end of the tick of contact, and earlier if the enemy is already
within 2.0 pitches. There is no pause for a command.

A cell in contact and a cell out of contact turn at the same rate, with two differences. A cell in contact turns only
toward enemies it can see (within 105 degrees), so one struck from behind never turns; a cell out of contact turns toward
the unit's target through any angle. And a cell near an enemy but not held by contact is subject to both rules in one
tick, so it can turn twice or be pulled two ways.

The unit's own facing is limited separately, not by an angle but by a share of the turn still to make: each tick it makes
0.5 of it at Discipline 5, 0.35 at 3 and 4, 0.2 below 3. The exception is the first look: a unit that has not yet had a
target takes its whole turn in one tick, unit and cells together, at any Discipline.

**Runs.** Hold, struck by 6 by 6; seed 0; stand draw off in process; the turn is deterministic, no draw enters it. Mean
degrees the struck cells stand off their old facing, by tick from contact (+0 is the end of the contact tick). The
control is an enemy on the front.

| staging | Discipline 5 | Discipline 4 | Discipline 2 |
|---|---|---|---|
| struck from 90 | 60, 91 (2 ticks) | 42, 81, 91 (3 ticks) | 24, 48, 72, 90 (4 ticks) |
| struck from 180 | 0 at every tick | 0 at every tick | 0 at every tick |
| most any struck cell turned in a tick | 60 | 42 | 24 |
| control: enemy on the front | 0 needed | | |
| out of contact, target switched by 90 on tick 5 (`s1b`) | cells 60, 96; unit 48, 72, 84, 90 | cells 42, 84, 93; unit 33, 54, 67, 76, 82 | cells 24, 48; unit 18, 33 |
| no target yet, enemy comes up behind | about 165 in ONE tick | not run | about 164 in ONE tick |

Discipline 2 out of contact speeds up at tick 7: the unit's Discipline had risen at the phase boundary. On a marching
unit of Discipline 4 whose attention was ordered on the enemy ahead, the one struck cell stood at 7, 35, 7, 7, 35, 77
degrees over six ticks: the two rules undoing each other.

**Owner.**

- `hierarchy/units.py::_slew_facing` (173 on main; rate at 185-186), called from `turn_to_face_aggressors` (2430) and
  `_commit_cell_position` (1816).
- Unit turn in `_node_advance` (1734; first look 1725-1726).
- Switches: `MB_FACING_SLEW_BASE` = 60.0, `MB_FACING_FOV_GATE` = True.
- `FACING_REACTION_TICKS` = 2 is NOT a delay in turning: it is read only in the damage step
  (`orchestration.py::_octagon_cell_mods`, 627), where it forgives the exposure of a cell on its second tick in contact
  whether or not it has turned.

**PR 923 / PR 919.** PR 923 does not change it (hold flank Discipline 5: 50, 80 with 6 cells struck instead of 4, because
the attacker arrives square; same caps; rear 0; first look about 160 in one tick). PR 919 does not change it (output
identical).

**Not run, or not sure.** Whether the 164 degrees at first look is reachable in a season field, where targets are taken
on tick 1 and so the first look usually falls before contact.

### S10. "there is a ripple effect of troops needing to re-orient when facing multiple points of contact, which means that attacking from side or from behind has a period of time on top of the unit support cell stress whereby they have a specific advantage against the cells in which they have contact"

**Verdict on main: PARTLY.** A side or rear attacker does have an advantage against the cells it touches, but there is no
ripple, the timed window exists only for a flank on a unit not already engaged in front, and the outcome rests on one
roll at contact.

**What it would take to hold.** Cells further from the contact would turn later; the struck cells would take more hurt
than in the front control for some ticks, decaying as they turn. If not: all or none turn together; or the extra hurt
lasts for ever; or it falls in one stroke at contact.

**What the engine does.** (a) No ripple. In a held unit only the struck cells turn. In a free unit whose target changes,
every cell not in contact starts on the same tick at the same rate.

(b) There are three separate advantages.

1. **Exposure.** Casualties to a struck body are scaled 1 for front, 1.5 for side, 2 for rear, cell by cell. For a held
   unit struck in flank this decays in 1 tick at Discipline 5 and 3 at Discipline 2. Two things end it, either
   sufficient: the cell turning, or the two-tick forgiveness of S9. For a unit struck in rear neither ever applies and it
   lasts as long as the attacker stands there. It also lasts for a free unit already engaged in front and then struck in
   flank: its outer files look inward at the front enemy's centre, which puts the flanker in their blind arc.
2. **The blows the struck unit returns.** They are counted on its front width measured across the UNIT's facing. A held
   unit struck in flank returns almost nothing (0.01 cells of front against 6) and still returns nothing after its struck
   cells have turned; a held unit struck in rear returns full blows with its men's backs turned.
3. **The stand draw.** One roll of Discipline when a unit is first struck on flank or rear, once a bout, which can break
   it outright. This third one decides the field; the first two move about one man in a thousand.

**Runs, exposure and men lost.** D 8 by 6 on hold, attacker 6 by 6, 20 seeds, stand draw off and morale 60 so nothing
breaks; exposure is the mean over the struck cells. Control is a front contact.

| contact | exposure at +0 +1 +2 +3 +12 | D men lost, first 15 ticks | attacker men lost, first 15 ticks |
|---|---|---|---|
| front (control), Discipline 5 | 1.00 1.00 1.00 1.00 1.00 | 2.29 | 2.40 |
| flank, Discipline 5 | 1.88 1.17 1.17 1.17 1.17 | 2.72 | 0.06 |
| flank, Discipline 2 | 1.88 1.58 1.50 1.17 1.17 | 2.77 | 0.06 |
| rear, Discipline 5 | 2.00 2.00 2.00 2.00 2.00 (still 2.00 at +30) | 3.63 | 2.44 |
| flank, cells stopped from turning (ablation) | 1.88 1.50 1.17 1.17 1.17 | 2.74 | 0.07 |
| flank, forgiveness off (ablation) | 1.88 1.17 1.17 1.17 1.17 | 2.72 | 0.06 |
| flank, both off (ablation) | 1.88 1.92 1.92 1.92 1.92 | 3.85 | 0.07 |

D's losses per tick, +0 to +3: front .145 .127 .144 .210; flank .201 .155 .131 .149; rear .208 .177 .196 .285. The flank
contact touches 4 cells then 6; front and rear 6 to 7. One flank cell of the 6 sees its attacker beyond 105 degrees and
stays exposed, hence 1.17 and not 1.00.

**Runs, outcome.** The run that decides time, position or one-off: up to three bouts, 40 seeds, shipped morale 6.

| contact | stand draw as shipped (on): D routs, median ticks after contact | stand draw off: D routs | D men lost of 2400, draw off |
|---|---|---|---|
| front (control) | 0 of 40 | 0 of 40 | 8.8 |
| flank | 33 of 40, 0 ticks | 0 of 40 | 11.5 |
| rear | 39 of 40, 0 ticks | 0 of 40 | 16.9 |

Over 100 seeds and 8 ticks: front 0, flank 77, rear 74 routed. Both columns of draws were made at the REAR obstacle: see
the arc note below.

**Runs, (c) two contacts.** 20 seeds, exposure of the cells the SECOND attacker touches at +0 +1 +2 +4 +9 +15.

| struck unit, second attacker | exposure | what the cells between do |
|---|---|---|
| hold, rear | 2.00 throughout | nothing: ranks 1 to 4 from the rear stay at 0 degrees |
| hold, flank | 1.25 1.25 1.12 1.08 1.17 1.17 | nothing beyond the outer file |
| free, rear, second body 6 deep | 2.00 throughout | stay on the front enemy, 14 to 26 degrees off the deployed front |
| free, flank, second body 6 deep | 2.00 2.00 1.75 1.75 1.75 1.75 | stay on the front enemy |
| free, flank, second body 2 files wide | 2.00 throughout | stay on the front enemy |
| free, rear, second body 2 deep (its centre becomes the nearer) | 2.00 2.00 1.75 1.33 1.20 (contact gone by +15) | ALL swing round: 18 degrees at +0, about 80 at +1, 130 at +2, 150 at +3; the contact rank in front stays at 24 |

So the cells between follow ONE enemy, the one whose centre is nearest; they do not divide by which contact is near them.
The front contact stayed at 1.00 in every row. In the hold runs the unit's target flipped between the two enemies with no
effect on any cell. No wholesale turning back and forth was seen; only the single cell of S9.

**Time, position or one-off.** The one-off draw at first contact decides (flank 33 and rear 39 of 40 routed with it, 0
and 0 without). Beneath it, a flank on a held unit is TIME (1 to 3 ticks), and a rear, or a flank on a free unit already
engaged in front, is POSITION (no decay in the ticks watched).

**Arc note.** The stand draw judges the arc on the block's laid-out front, not on the men's facing (`_arc_of`).

- (i) A square-on flank attack was drawn as REAR in 100 of 100 fields: the attackers' mean leans about 7 degrees past
  abeam and the tolerance is 0.01 degree.
- (ii) A free unit whose men all already face an enemy behind it (exposure front) is still drawn as struck in the rear:
  77 of 100 routed.
- (iii) The attacker is judged the same way: a flanker marched round by a route, its men facing its foe, was itself drawn
  as struck on its flank in 40 of 40, and broke on that first draw in 22 against 17 for the unit it flanked (`s10h`; both
  arcs read `flank` there).

**Owner.**

- Exposure: `orchestration.py::_octagon_cell_mods` (558 on main, read by `core/contact_draw.py::resolve_melee_pair`).
- Returned blows: `core/contact.py::_find_contacts_standoff` (728, `engaged_frontage` across the unit facing).
- Stand draw: `orchestration.py::stand_sites` (1107), `stand_draw` (979), `_arc_of` (949).
- Turning as S9.
- Switches: `stand.arm` = on (troop file, read by `resolve_engagements`), `struck_flank` = 1, `struck_rear` = 2,
  `FACING_REACTION_TICKS` = 2, `MB_FACING_FOV_GATE` = True, `MB_OCTAGON_DMG` and `MB_CELL_DAMAGE` on.

**PR 923 / PR 919.** PR 923 does not change it (flank 1.92 then 1.17; rear 2.00 throughout; outcome routs front 0, flank
33, rear 40 of 40, and 0 without the draw). Two rows move: free unit, thin body in rear, exposure 1.75 1.10 1.00 instead
of 2.00 2.00 1.75; and the marched flanker (`s10h`) is drawn as struck on its own flank in 16 of 40 and breaks on that
draw in 5, against 40 and 22 on main. PR 919 does not change it (output identical on every script).

**Not run, or not sure.** Horse; any charge; other Disciplines on the stand draw. `s10f` was meant as a marched-round
flanker, but its route was cut to nothing by the route budget and it struck a corner: disregard it.

### S11. "the unit cell is not a 100% static block in shape. An Arrowhead formation, for example, will not only fight from the very front cell--that is just the first point of contact. Units will have their cells, as time progresses in conflict, move to support and engage the surrounding troop while ensuring that they very roughly keep enough depth in their shape to ensure troop rotation and support"

**Verdict on main: PARTLY.** The point of a wedge is only the first contact and the shoulders do come up, and front cells
are kept filled from the rear; but both come from a fixed layout being pressed against a wall of bodies. No cell ever
moves to engage the surrounding enemy: overlapping files do not wrap, a column never opens out, and in the game itself
the wedge does not exist.

**What it would take to hold.** Contact would spread from the first cells over many ticks as idle cells leave their slots
and come round the enemy's ends; the unit would grow wider and shallower, with at least a rank kept behind each fighting
cell. If not: the contact set is fixed by the slots, idle cells keep their place beside their neighbours, width and depth
are constant.

**What the engine does.** A cell in contact is frozen where it stands. Every other cell is pulled to its own fixed slot
(its place in the starting layout), measured from the average position of the cells that are not frozen, and that average
tries to step forward each tick. So a wedge pressed on a line flattens against it: the slots push the shoulders forward
until bodies touch, within 3 ticks when it charges and over about 24 at an ordinary pace. After that nothing moves. The
point does not stay the only contact, but the wedge never becomes wider than its own base. Where a line overlaps a
narrower one, the overlapping files slide straight forward about a row and a half and stop beside the enemy: they never
move sideways and never turn in on the end. A column stays a column: the 44 cells behind its front four do nothing but
supply men. No rule tells an idle cell where the enemy is.

**Runs.** All 20 seeds unless said; "+n" is ticks after first contact; contact held for 53 to 54 ticks (three bouts). The
stand draw was switched off for the long watch. With it on, line, overlap and column gave the same contact counts and the
same width and depth at every tick compared (+0 and +36); the charging wedge broke the line at once in 8 of 20 and gave
the same picture in the other 12.

| staging | cells in contact: first, +6, +36 | width x depth of the body, first -> +36 | idle cells | nobody behind (fighting cells) |
|---|---|---|---|---|
| (a) wedge of 600 (12 cells), charging, on a 12 x 2 line of 1,200 on hold | 4, 7, 7 | 6.1 x 2.9 -> 6.9 x 3.0 | still from +6 | 2 of 7 |
| (a) the same wedge at ordinary pace | 1, 3, 5 | 6.0 x 3.6 -> 6.5 x 3.2 | still by +24 | 1 of 5 |
| (b) 16 x 4 on 8 x 4 (on hold) | 8, 10, 10 | 16 x 4 -> 16 x 5.5 | 54 of 54 still from +6 | 0 |
| (b) the wide line is the one on hold | 8, 8, 8 | unchanged | 56 of 56 still throughout | 0 |
| control: 16 x 4 on 16 x 4 | 16, 16, 16 | unchanged | still | 0 |
| (c) column 4 x 12 on the middle of 16 x 4 | 4, 4, 4 | 4 x 12 -> 4 x 12 | 44 of 44 still | 0 |

The overlap in detail (seed 0): of the 32 overlapping cells, 2 ever touch the enemy (one at each corner, one tick after
first contact). The three outermost files on each side end 0.5 of a row past the enemy's front rank. The largest sideways
move of any overlapping cell in 54 ticks is 0.0.

Controls and one-change arms:

| change | result |
|---|---|
| step doubled (aggressive stance), (b), seed 0 | outer files stop 2.4 rows past the front instead of 0.5; 12 cells ever in contact, not 10; sideways still 0.0. The advance is the size of the step, not a wrap |
| slots switched off in the reader's process (each cell's slot is where it stands), field path kept, 5 seeds | (b) the outer files march straight on past the enemy, body 13 rows deep, 12 in contact: still no wrap. (a) 6 in contact by +3. (c) the column pushes into the line and 6 of its cells are in contact at +36 |
| the turn-in rule off (`MB_WHEEL` False), 5 seeds | (b) identical: the rule never fires here |
| the engine's own switch: `MB_NODE_COHESION`, `FIELD_MOVEMENT`, `FIELD_CONTACT` all off (the assert forbids the first alone), the old grid path, 5 seeds | (b) the overlap DOES close in: body 16 wide -> 10 wide, all 64 cells in contact by +6, but piled on one rank with nobody behind. (c) all 48 cells of the column on one rank by +12 |

**Depth behind the fighting cells: partly by a rule, partly by accident.** The rule moves men, not cells:
`Unit.close_ranks` refills the front cells to their starting strength from the rear, so with half its men gone a 4 x 12
column still holds 4 files by 6 ranks and a 16 x 4 line 16 files by 2 ranks (set by hand, `s11d.py`); no cell moved. How
many ranks stand behind a fighting cell is only where the slots are: nothing checks it, which is why the flattened wedge
fights with 2 of its 7 cells unsupported.

**Every rule that moves a cell relative to its unit once contact is made:**

| rule | owner (main) | ships | moves a cell |
|---|---|---|---|
| a cell in contact halts | `battle_loop.py::run_battle` lines 162-166; `units.py::_node_advance` line 1748 | on, no switch | keeps it where it stands |
| pull to slot | `units.py::_node_advance` line 1767, strength by Discipline (1.0 / 0.7 / 0.4) | on (`MB_NODE_COHESION` True) | to its slot; toward the enemy only as far as the slot is |
| the slots' origin is the mean of the unfrozen cells | `units.py::resolve_toi_and_commit` line 2540 | on, no switch | gives the 1 to 2 row creep of the overlap; not aimed at the enemy |
| overhang turn-in | `units.py::_resolve_maneuver_goal` line 1352 | on (`MB_WHEEL` True) | TOWARD, but only when the WHOLE unit lies beyond the enemy's ends; never for overlapping files |
| go round the flank (`envelop`; `sweep`, `kite` likewise) | `units.py::_resolve_maneuver_goal` | on, needs the instruction (the preset's cavalry has `envelop`) | steers the whole unit, not a cell |
| closing ranks | `units.py::close_ranks` line 910 | on (`MB_CLOSE_RANKS` True) | moves men forward, no cell |
| stop at first touch, enemy | `units.py::resolve_toi_and_commit` | on, no switch | stops it |
| stop at first touch, own side | same, line 2515 | on (`MB_CELL_EXCLUSION` True) | stops it, and jams marching units (section 5) |
| push overlapping bodies apart | `units.py::_separate_bodies` line 2296, `separate_all_bodies` line 2349 | on | AWAY from the body it presses on: sideways or back; this is what spreads the wedge's shoulders |
| turn to face attackers | `units.py::turn_to_face_aggressors` line 2392 | on | turns the facing, moves nothing |
| body wheel | `units.py::_node_advance` line 1734 | on | turns all slots about the centre toward the target's centre |
| giving ground | `units.py::_yield_goal` line 1526, entered by a Partial stand draw or an order | on | AWAY, whole unit; cells in contact stay frozen |
| re-form order | `core/contact.py::_apply_order` line 487 | read by nothing | nothing |
| losing the shape | `units.py::check_drift` line 2813 | on; needs a hand-built shape | re-lays all cells as a Line about the centre |

**Owner.** `modules/mass_battle/hierarchy/units.py::Unit._node_advance` (line 1568) and `resolve_toi_and_commit` (line
2437).

**PR 923 / PR 919.** PR 923 does not change it (overlap 8 -> 10 and column 4 -> 4 identical; charging wedge 1 -> 7 at +6,
ordinary wedge 1 -> 4 -> 6 against 1 -> 3 -> 5: only the pace of flattening). PR 919 does not (identical figures).
Overlap and column on 5 seeds on both PR trees.

**Not run, or not sure.** Losses in these fields are under 4% in 54 ticks, so what the body looks like after heavy loss
was set by hand, not fought. All bodies here are Discipline 5; a lower one relaxes to its slots more slowly.

## 2. Hollowing

Jordan's clarification, verbatim:

> I never said splits apart--just that it gets increasingly strained and hollowed out

From the support reading. Staging as for S4 to S8 above.

**Verdict on main: ABSENT.** The body thins from one fixed edge, its laid-out rear, in every arrangement; the interior is
not drawn toward the engaged faces.

**What it would take to hold.** Interior strength would fall while the engaged ring stays manned, faster with more faces
and with faces further apart, the men coming from the interior toward each engaged face.

**What the engine does.** The unit does not hollow. It is eaten from its last rank forward, one rank at a time, whatever
side it is struck on. The interior figure falls only when the receding rear edge reaches rank 11, then rank 10; ranks 1
to 9 stay at full strength to the end of the fight, so the core is never thinner than the shell in front of it. How fast
it recedes follows the men lost, not where or how far apart the contacts are.

**Runs.** n 10, seeds 0-9, stand draw off; ring = the 44 laid-out edge cells, 1100 men; interior = the other 100, 2500
men; control = front only.

| arrangement | ring left at t12 / t24 | interior left at t12 / t18 / t24 / t30 | engaged cells with no men, t24 | refill taken from: last rank / interior (ranks 11 then 10) / side edges | does it hollow? |
|---|---|---|---|---|---|
| front only | 86% / 73% | 100 / 100 / 98.7 / 94.9% | 0 of 8 | 56 / 40 / 4% | No: thins from the rear edge, the side away from the enemy. |
| front and flank | 73% / 68% | 99.7 / 94.3 / 88.0 / 81.3% | 0 of 11 | 39 / 52 / 8% | No: the same rear edge recedes, about twice as fast; nothing is drawn sideways to the flank from the files beside it. |
| front and rear | 71% / 69% | 99.8 / 96.9 / 94.0 / 91.1% | 4 of 8 | 39 / 50 / 12% | No: the rear edge goes first though it is fighting (8% of the men moved come out of cells in contact), then the rank in front of it. |
| two flanks | 80% / 70% | 100 / 99.8 / 95.2 / 90.3% | 0 of 10 | 42 / 49 / 10% | No: thins from the rear edge, a side nobody is attacking. |
| front and both flanks | 73% / 67% | 99.2 / 93.1 / 86.0% / broken | 0 of 12 | 40 / 52 / 8% | No: rear edge, fastest with the next. |
| four sides | 70% / 66% | 97.4 / 92.0 / 86.9 / 80.9% | 3 of 12 | 34 / 55 / 12% | No: rear edge, and the rear face is left unmanned. |
| rear only | 73% / 73% | 100% throughout | 8 of 8 | 100 / 0 / 0% (53% out of cells in contact) | No: the rear rank empties, the interior never sends a man to it. |

Faces further apart do not hollow it more: front and rear leaves MORE interior at tick 30 (91.1%) than front and flank
(81.3%).

**Owner.** `hierarchy/units.py::Unit.close_ranks` (line 910).

**PR 923 / PR 919.** PR 923: same pattern (`hollow_923.txt`, n 4). PR 919: the function is identical in source; not run.

## 3. What decides a fight on main today

Each sentence carries the reading it is from.

### The one-off draw at first flank or rear contact

- The stand draw is one roll of Discipline when a unit is first struck on flank or rear, once a bout, which can break it
  outright; it decides the field, and exposure and returned blows move about one man in a thousand (facing).
- With the draw on, a held unit routed in 33 of 40 (flank) and 39 of 40 (rear), median 0 ticks after contact, against 0
  of 40 struck in front; with the draw off, 0 of 40 in all three (facing, 40 seeds, up to three bouts, shipped morale 6).
- Over 100 seeds and 8 ticks: front 0, flank 77, rear 74 routed (facing).
- A single body in the rear breaks the unit within a bout as often (13/20) as front and rear, front and flank, two
  flanks, or four around (support, n 20); the table row for two on the same flank is 10 of 20, and for two flanks one row
  nearer the rear 10 of 20 (support).
- One failed stand draw at tick 1 routs a 12-deep, 3600-man unit in 13 of 20 fields before it has lost 2% of its men
  (support).
- Armies are decided by the stand draw, and in the reader's fields every stand draw was on a flank or rear contact (85 in
  20 headcount fields, 75 in 20 army fields; none from the front) (shape).
- With the draw off, the 5-unit army runs out of time in 6 of 6 fields (shape).

### Fronts do not decide between like units

- An outmatched unit struck in front does break, by casualties: levy against heavy foot, 20 fields of 20, at a mean
  tick of 36 to 43 (the master table under S4 to S8, rows F1 to F4e). What follows is like against like.
- 16 x 4 on 16 x 4, 16 on 8, and the column on the line: 0 of 60 fields decided in 53 ticks with everything shipped on,
  losses about half a percent on each side (shape).
- A melee between two blocks of heavy infantry kills about 0.15 of a man a tick a side (8.8 of 2400 in three bouts)
  (facing).
- Heavy infantry against its own kind loses 0.2 men a tick in front, so there only the stand draw could decide (support).
  (The two readers differ: 0.15 and 0.2 a tick; their stagings are not the same.)

### Damage multipliers beside the draw

- A heavy-infantry melee kills so few that any damage multiplier, side or rear, is close to nothing beside the stand draw
  (facing).
- Exposure and returned blows move about one man in a thousand (facing).
- With a levy defender and the stand draw off, front and rear loses 27.3 a tick against 12.8 for one body in front:
  +14.5 = crowding 7.2 + arc 6.9 + support shared or stretched 0.4 (support).

### The arc note: what the draw measures its arc from

- The stand draw judges the arc on the block's laid-out front, not on the men's facing (`_arc_of`) (facing).
- A square-on flank attack was drawn as REAR in 100 of 100 fields: the attackers' mean leans about 7 degrees past abeam
  and the tolerance is 0.01 degree (facing).
- A free unit whose men all already face an enemy behind it is still drawn as struck in the rear: 77 of 100 routed
  (facing).
- A flanker marched round by a route, its men facing its foe, was itself drawn as struck on its flank in 40 of 40, and
  broke on that first draw in 22 against 17 for the unit it flanked (facing).
- In the levy fields, two-on-one-flank and two-flanks-one-row-back read "flank", obstacle +1, where the other flank and
  rear rows read "rear", +2 (support).

## 4. Shapes and formations that exist, and which the game reaches

From the shape reading.

**Unit shapes the engine can build:** four, `Line`, `Arrowhead`, `GappedLine`, `Column` (`geometry.py::_build_shape_n`;
`CELL_PATTERN_FN`). There is no square and no shape that faces outward on all sides.

**None but the rectangle is ever built on the game's path.** `orderofbattle.py::cells_for` (line 319) gives every unit a
`width` and a `depth` (`deployment.arm: grid`, shipped), and `geometry.py::footprint_for` returns a plain width x depth
rectangle whenever both are set, ignoring the shape. Run (`inv.py`), 600 men:

| asked for | shape field | cells actually laid |
|---|---|---|
| role Shock (cavalry), order of battle | Arrowhead | 6 x 2 rectangle |
| role Skirmish (skirmishers), order of battle | GappedLine | 6 x 2 rectangle, no gap |
| all 15 roles on a headcount side | Line / Arrowhead / GappedLine | 6 x 2 rectangle, all 15 |
| hand-built, no width or depth named | Arrowhead | 1 / 3 / 5 / 3 wedge |
| hand-built | Column; GappedLine | 2 x 6; 2 blocks of 2 x 3 with a one-file gap |

What the shape field still does on a rectangle: it sets the Discipline below which `Army.check_drift` renames the unit a
Line. Read, not run.

**Who names a shape or formation:**

| thing | reached by |
|---|---|
| Arrowhead | role Shock only; no preset gives it (`registry.ROLE_OF` gives cavalry Flanker, a Line) |
| GappedLine | roles Skirmish, Kite, Harass; the preset gives Skirmish to skirmishers, and the default role of mounted archers is Kite; laid as a rectangle |
| Column | no role, no preset; hand-built units only |
| roles Screen, Pursue, Feint, Harass | on no troop type's menu |
| role Reserve | on menus and in the preset (levy), but its one keyword is read only by the workbench's multi-turn loop (`systems/mass_battle/sim/multi.py::unit_in_reserve`): in a real field it changes nothing (section 5, levy arm: identical to the last figure) |
| army formation `line` | every army seen |
| formations `envelopment`, `refused_flank` | valid strategies an `order_unit` act may name; used by no preset and by no army seen |
| doctrine `balanced` | every army seen; it gives no order and no post |
| doctrines `foot`, `horse`, `missile` | may be named when an army is raised; they change who is raised, not how it stands; none seen in use |
| the nine manoeuvre doctrines | may be named; `presets.plan` turns them into orders; none seen in use |

"Seen" is the shipped realm at seed 0 (3 armies: all `line`, `balanced`, no post, no width or depth, no standing orders)
plus 15 fields of the harness scene `field_scene` (3 policies, seed 0): every unit in all 15 was a `Line` two cells deep.
A longer realm was not run.

**What sets a unit's width and depth:** the troop type's `depth` (2 cells for all, 4 for pike) and width = men / (depth x
50). 600 heavy foot is 6 x 2, 3,000 is 30 x 2, 600 pike 3 x 4. A unit row has optional `width` and `depth`, but the
season's `order_unit` act does not carry those two keys (`engine/season/loop/effects_army.py::_eff_order_unit`, line
186), so no commander can set them.

**What a unit can do in battle to change its width or depth:** nothing by order. The `reform` order (shape, depth, width)
validates and then does nothing (`core/contact.py::_apply_order`, line 487 `continue`). No rule extends a line, doubles
files or closes files. Two things change it without an order: men are moved forward from the rear cells as the front
loses men (S2, S11), and `check_drift` re-lays a hand-built wedge or column as a Line when Discipline falls.

## 5. Why organised armies run out of time

From the shape reading.

**Reproduced in shape, not in every figure.** `massbattle.resolve_field`, six bouts (108 ticks), 20 seeds, main. "Preset
army" is the balanced doctrine's mix (45% heavy foot, 25% crossbow, 20% cavalry, 10% levy). "Headcount" is the same
number of men with no order of battle, which the engine cuts into three units of `infantry` (it calls them
`light_infantry` when the other side has an order of battle).

| attacker v defender | attacker / defender / undecided | median ticks | first contact, main foot | loss % A, B |
|---|---|---|---|---|
| headcount 2,000 v headcount 1,500 | 19 / 1 / 0 | 12 | tick 4 | 3.9, 7.7 |
| preset army 2,000 v headcount 1,500 | 18 / 2 / 0 | 72 | tick 72, in 12 of 20 (horse tick 15) | 0.8, 25.1 |
| preset army 2,000 v preset army 1,500 | 8 / 3 / **9, all out of time** | 90.5 | tick 56 | 5.9, 15.6 |
| headcount 2,000 v preset army 1,500 | 5 / 12 / 3 | 85 | tick 17 to 71 | 11.8, 4.5 |

With posts, against the SAME defender (3 x 500 heavy foot, no missiles):

| attacker, 2,000 men | attacker / defender / undecided | median ticks | first contact |
|---|---|---|---|
| 5 units: centre 800, wings 300 + 300, bows 300 rear, levy 300 reserve | 20 / 0 / 0 | 94.5 | centre 51, wings 44 and 45; bows never, levy never (0 of 20) |
| one heavy-foot unit | 15 / 4 / 1 | 35 | 4 |
| headcount side | 14 / 4 / 2 | 12 | 5 to 6 |

So 3 of the 5 units ever reach contact. The reader did NOT reproduce "organised attackers win less often" as a general
rule: it depends on the defender. The levy's role changes nothing: Reserve or Support gives identical figures on every
line (20 seeds), because in a field no code reads the Reserve keyword. A levy that names no post stands in the centre
line anyway.

**Cause: three things, in order of size.**

1. **The start line is 40 rows away as soon as either side has bows or crossbows, 3 rows otherwise.**
   `orderofbattle.py::_place`, `opening_rows: auto`, reads the longest missile range present. A headcount side has no
   missiles, so it starts almost in contact. One change:

   | run | median ticks | first contact |
   |---|---|---|
   | 5-unit army, as shipped | 94.5 | 44 to 51 |
   | the same, opening set to 3 rows | **15** | 4 to 5 |
   | the same, bows swapped for heavy foot | 17.5 | 4 to 5 |
   | one heavy unit, opening set to 40 rows | 56 (was 35) | 42 (was 4) |
   | headcount side, opening set to 40 rows | 55 (was 12) | 44 to 48 (was 5 to 6) |

   At main's real pace (heavy foot makes 0.45 of a cell a tick, a levy at its own Discipline of 1 about 0.16) those 40
   rows are 40 to 50 of the 108 ticks.

2. **A marching unit is stopped by its own cells.** The rule that stops a cell at first touch with its own side
   (`units.py::resolve_toi_and_commit`, line 2515) also applies between cells of ONE unit. In a rigid block they never
   close on one another; once the block turns while it marches they do, by hair's breadths, and each stops the next. Seen
   directly (`stall.py`): a unit with nothing near it stands still for 60 ticks with most of its cells capped at zero.
   One change, that stop removed inside a unit only:

   | run (20 seeds) | as shipped | own-cell stop removed |
   |---|---|---|
   | preset v preset, undecided | 9 | **0** |
   | preset v preset, median ticks | 90.5 | 61 |
   | 5-unit army v 3 foot, median ticks | 94.5 | 49 |
   | one unit alone, Discipline 5, enemy 50 rows off and 20 columns aside: cells made in 36 ticks | 20.2 | 28.6 |
   | the same, enemy straight ahead (control) | 34.3 | 34.3 |

   It bites harder the faster a unit marches. Giving every unit the pace of Discipline 5 on main makes the fault WORSE:
   preset v preset 16 undecided of 20 (9 before); 5-unit army v 3 foot 11 undecided (0 before). With the own-cell stop
   also removed those fall to 3 and 2.

3. **Once lines are locked front to front, almost nobody dies and nobody breaks.** 16 x 4 on 16 x 4, 16 on 8, and the
   column on the line: 0 of 60 fields decided in 53 ticks with everything shipped on, losses about half a percent on each
   side. Armies are decided by the stand draw, and in these fields every stand draw was on a flank or rear contact (85 in
   20 headcount fields, 75 in 20 army fields; none from the front). With the draw off, the 5-unit army runs out of time
   in 6 of 6 fields. So a field that joins late has few ticks left for a flank contact to appear.

**What it is not, or only partly:** the side-slip on main (each unit beside others steers its centre onto its own left
edge's column, line 1677, and drifts 1 to 3 columns on the way) costs about 25 ticks in the 5-unit army (94.5 -> 69.5
with it corrected in the reader's process), not the result. A rear or reserve post that never joins is real (bows and
levy 0 of 20) but putting the levy in the line did not help (15 / 5 / 0 against 20 / 0 / 0).

**PR 923: helps the simple army, does not cure the fault.** 20 seeds:

| run | main | PR 923 |
|---|---|---|
| 5-unit army v 3 foot, median ticks (first contact) | 94.5 (44 to 51) | 41 (29) |
| preset v headcount, median ticks | 72 | 43 |
| **preset v preset, undecided** | **9 of 20** | **10 of 20** |
| the same, own-cell stop removed as well | 0 | 1 |
| preset v preset, first contact of the foot | 56.5 | 32 |
| one unit alone, enemy 20 columns aside, Discipline 5: cells in 36 ticks | 20.2 | 11.0 |

Its faster march brings lines together sooner and its column fix removes the side-slip, but it leaves the own-cell stop
in, and that jam is worse at the higher pace. It also turns the one-heavy-unit arm from 15 / 4 / 1 to 2 / 18 / 0; traced
in section 6. PR 919: no change (the seven field arms run there are identical to main).

**Not run, or not sure.** The 36 season fields behind the report of this fault; the branch `origin/mb-army-formations`
exists (head `47c9474ae`, a rename fix, 58 files, 4,337 lines added) but neither its message nor the last five states
these figures, so the reader cannot say it is the report's source. The share of unit-ticks lost to the jam (43% of 88 on
main, 56% of 108 on PR 923, 6 fields) is a small sample. That the Discipline-5 pace arm also speeds the unit's turning is
part of that arm.

(The shape reading gives the first contact of the foot in preset v preset on main as tick 56 in its first table and 56.5
in its PR 923 table.)

## 6. Pull request 923, attacked

Everything in the three readings that bears on PR 923, for and against.

### Statement by statement

| where | what PR 923 does to it | reading |
|---|---|---|
| S1 | no change: angles within about 1.5 degrees of main on the unit facing at every stage | facing |
| S2 | no change: `close_ranks` identical in source; `s2.py` output identical to the last digit | support |
| S3 | no change in contact shares after 9 ticks (flank hold 0.12, rear hold 0.00); contact comes one tick earlier in four of six stagings | facing |
| S4 | verdict unchanged; n 10 loss: front 13.0 both; front and flank 25.3 -> 23.7; front and rear 27.5 both; two flanks 18.0 -> 17.4 | support |
| S5 | no change: front and rear loss 27.5, break at tick 37.0, identical | support |
| S6 | verdict unchanged; four around, n 10: loss 34.4, break 28.1; main n 10 breaks at 28.8 | support |
| S7 | verdict unchanged; two ends of the front, n 10: loss 11.5, break 40.8, below front alone's 13.0 | support |
| S8 | verdict unchanged; n 10, stand draw off, tick of break: front and flank 30.0, front and rear 37.0, two flanks 36.5 (main 30.0, 37.0, 36.1); SHIPPED mean break 10.0 for all three on both | support |
| S9 | verdict unchanged; hold flank Discipline 5: 50, 80 with 6 cells struck instead of 4, because the attacker arrives square; same caps; rear 0; first look about 160 in one tick | facing |
| S10 | verdict unchanged; flank 1.92 then 1.17; rear 2.00 throughout; routs front 0, flank 33, rear 40 of 40, and 0 without the draw; two rows move (below) | facing |
| S11 | verdict unchanged; overlap 8 -> 10 and column 4 -> 4 identical; charging wedge 1 -> 7 at +6, ordinary wedge 1 -> 4 -> 6 against 1 -> 3 -> 5: only the pace of flattening | shape |
| Hollowing | same pattern (`hollow_923.txt`, n 4) | support |

The two S10 rows that move (facing):

| row | main | PR 923 |
|---|---|---|
| free unit, thin body in rear: exposure | 2.00 2.00 1.75 | 1.75 1.10 1.00 |
| marched flanker (`s10h`): drawn as struck on its own flank, of 40 | 40 | 16 |
| marched flanker (`s10h`): breaks on that draw | 22 | 5 |

### It helps the simple army and does not cure the fault (shape, 20 seeds)

| run | main | PR 923 |
|---|---|---|
| 5-unit army v 3 foot, median ticks (first contact) | 94.5 (44 to 51) | 41 (29) |
| preset v headcount, median ticks | 72 | 43 |
| **preset v preset, undecided** | **9 of 20** | **10 of 20** |
| the same, own-cell stop removed as well | 0 | 1 |
| preset v preset, first contact of the foot | 56.5 | 32 |
| one unit alone, enemy 20 columns aside, Discipline 5: cells in 36 ticks | 20.2 | 11.0 |

Its faster march brings lines together sooner and its column fix removes the side-slip, but it leaves the own-cell stop
in, and that jam is worse at the higher pace. The share of unit-ticks lost to the jam was 43% of 88 on main and 56% of
108 on PR 923 (6 fields, a small sample). It also turns the one-heavy-unit arm from 15 / 4 / 1 to 2 / 18 / 0.

### PR 923: one heavy unit against three (shape)

**Short answer.** The heavy unit breaks the end unit of the three, that broken unit stays standing in contact instead of
fleeing, and up to two bouts later the engine reads the broken unit as striking its victor on the flank. The victor draws
to stand, and breaks. That is an engine fault main also has; PR 923's fixes 1 and 3 together move the bodies into the
place where it fires. It is not a real overlap.

**1. Staging** (`army2.py` arm 2; `heavy.py`, `htrace.py`, `hcount.py`). `massbattle.resolve_field`, open ground, up to
six bouts of 18 ticks, seeds 0 to 19, `draw.seeded(H2("shape_army", seed))`.

| | attacker | defender |
|---|---|---|
| units | one, `body`: 2,000 heavy infantry | three, `d1` `d2` `d3`: 500 heavy infantry each |
| laid as | Line, 20 wide x 2 deep, columns 184 to 203 | Line, 5 wide x 2 deep each, one-file gaps, columns 185 to 201 |
| post, role, orders | centre, none, none | centre, none, none |
| stance, Discipline | balanced, 4 | balanced, 4 |

Neither side is on hold; both advance. Opening distance 3 clear rows (no missile troops). A win is: the other army routed
and this one did not. The heavy army is one unit, so ONE failed stand draw loses it the field; the three lose it when two
of them have broken. The three start wholly inside the heavy unit's width, so none of them can lap its ends. The heavy
unit overhangs `d3`'s outer end by two files.

**2. Attribution.** Scratch copy of the PR 923 tree at `b5172d09b` (`shape/t923`), one line reverted at a time by an
environment variable, 20 seeds:

| tree | heavy wins / three win / undecided | median ticks |
|---|---|---|
| main | 15 / 4 / 1 | 35 |
| PR 923 | **2 / 18 / 0** | 53 |
| PR 923, fix 1 reverted (steer on the corner column) | 15 / 0 / 5 | 105.5 |
| PR 923, fix 3 reverted (step measured as rows + columns) | 9 / 1 / 10 | 108 |
| PR 923, fix 6 reverted (Discipline counted twice) | 2 / 18 / 0 | 31 |
| all three reverted (check: must equal main) | 15 / 4 / 1 | 35 |

Fixes 1 and 3 are both needed for the flip; fix 6 is not. The pair is not additive (1 and 3 reverted together:
12 / 0 / 8; 1 and 6: 6 / 8 / 6; 3 and 6: 16 / 0 / 4).

**3. Mechanism.** Seed 0, which the heavy unit wins on main and loses on PR 923. Bearings are the engine's: under 45
degrees off the struck unit's front is front, 45 to 90 is flank.

| | main | PR 923 |
|---|---|---|
| first touch, all on the heavy unit's FRONT | d2, d3 tick 4; d1 tick 5 | d1, d2, d3 all tick 3 |
| draws | t6 d3, flank (45), stands; t34 d3, flank (49), gives ground; t34 d2, flank (46), **breaks**; t37 d3 **breaks** | t9 d3, flank (46), stands; t19 d3, flank, **breaks**; t49 HEAVY, flank (45), struck by the already broken d3, **breaks** |
| first to break | d2, tick 34; army gone at 37 | d3, tick 19; heavy at 49 |
| men lost: heavy; the three | 22; 35 | 23; 56 |

On MAIN the three steer on their left-hand corners and drift, `d3` most (2.7 columns on average), in toward the middle of
the heavy unit's front. `d3` breaks first in 18 of 20 fields, and its broken body then stands at a median of 36 degrees
off the heavy unit's front, which still counts as front. The heavy unit goes on to break a second unit, usually `d2`, and
wins. On PR 923 the three hold their own columns, so `d3` meets the heavy unit out near its end. `d3` breaks first in 17
of 20 and does not move afterwards (0.02 cells in 10 ticks). The heavy unit turns its front toward the units still
fighting, by a median of 21 degrees, so the broken `d3` it is still touching slides to a median of 45.3 degrees off its
front: just over the line. That is a flank contact, and it draws.

Every draw on the heavy unit, 20 fields:

| tree | struck by the already BROKEN d3 | struck by a live unit |
|---|---|---|
| main | 1 (it broke) | 12: 11 by d1 (4 broke it), 1 by d3 (gave ground) |
| PR 923 | **25 (15 broke it)** | 3, all by d3, all broke it |

One change, in the reader's process: a routed unit's contact may no longer call for a stand draw.

| tree | as shipped | routed bodies may not shock |
|---|---|---|
| main | 15 / 4 / 1 | 15 / 4 / 1 |
| PR 923 | 2 / 18 / 0 | **8 / 3 / 9** |
| PR 923, fix 6 reverted | 2 / 18 / 0 | 3 / 17 / 0 (now by live d1, on a heavy unit turned 34 degrees) |

So the broken body accounts for 15 of the 18 losses. The other 3, and the last row, are live units; the 9 undecided are
the locked fronts of section 5, where nothing further breaks.

Owner: `orchestration.py::_pair_reads` skips a STRUCK unit that has routed (line 1037) but not a routed STRIKER, and
`stand_sites` (line 1107) draws on whatever it is handed. Target choice does drop a broken enemy
(`core/contact.py::assign_targets`, line 540), which is why the heavy unit turns away from it.

**4. Which result is right.** A player would call the heavy unit's win right: it has a third more men of the same kind, a
wider front that laps the end of the enemy line, and no enemy beyond either of its own ends. Its loss on PR 923 is wrong,
because in 15 of 18 fields it is broken, with about 1% of its men lost, by a unit it has already beaten that is standing
still in front of it.

What this says about PR 923: its fixes are not wrong in themselves, but they expose a fault main hides by the side-slip.
Main's 15 wins are not clean evidence for main either: they rest on the drift, and on `d2`, the MIDDLE unit, being read
as flanked at 46 degrees. In both trees who breaks often turns on bearings of 45 to 49 degrees, a few degrees at most
past the line (read off seed 0 and the medians above). The reader did not test whether other fields flip the same way;
any field where a victor stays touching a broken unit can.

## 7. Defects seen in passing

### From the readers' lists

| defect or observation | owner | reading |
|---|---|---|
| **Ghost contact:** a contact cell emptied of men stays "in contact"; the attacker neither steps past it nor fells anyone (B1: 0.00 men a tick once the rear rank is empty, 3300 of 3600 left) | not recorded | support |
| **The face count turns on a fraction of a cell:** a flank contact is called "rear" when the bearing passes 90.01 degrees; two flank attackers read as two faces or one by their offset in rows; four attackers all round never count more than 2 | `_contact_face` (file and line not recorded) | support |
| Cells emptied by the refill count as casualties for the per-cell break check (it reads men left over men at the start), so a rear cell nobody touched can "break". Read, not measured apart | `check_cell_breaks` (file and line not recorded) | support |
| One failed stand draw at tick 1 routs a 12-deep, 3600-man unit in 13 of 20 fields before it has lost 2% of its men | `orchestration.py::stand_sites` (1107), `stand_draw` (979), as given under S8 | support |
| A melee between two blocks of heavy infantry kills about 0.15 of a man a tick a side (8.8 of 2400 in three bouts), so any damage multiplier, side or rear, is close to nothing beside the stand draw (compare 0.2 a tick in the support reading: the two readers differ) | not recorded | facing |
| A levy's Discipline of 1 climbs to 4 by about tick 19 of the march (`trace.py`), before any contact, so troop types converge in pace and steadiness during the approach | not recorded | shape |
| Bows at the rear post and levy behind them march into the back of the centre and stand there; a cavalry wing arrives at tick 11 to 15, some 45 ticks before its foot | not recorded | shape |

### Faults reported inside the blocks above

| fault | owner | where | reading |
|---|---|---|---|
| A routed STRIKER can still call a stand draw on its victor | `orchestration.py::_pair_reads` (line 1037), `stand_sites` (line 1107) | section 6 | shape |
| A marching unit is stopped by its own cells | `units.py::resolve_toi_and_commit` (line 2515) | section 5 | shape |
| The `reform` order validates and then does nothing | `core/contact.py::_apply_order` (line 487) | section 4 | shape |
| The stand draw reads the arc from the laid-out front, not the men's facing | `orchestration.py::_arc_of` (949) | S10, section 3 | facing |
| The "shocked" flag ships on and fired in 0 of 1,031 contact ticks; why was not chased | `MB_ENVELOP_SHOCK` | before S4 | support |







