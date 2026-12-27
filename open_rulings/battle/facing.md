# Is a unit's facing the normal of its own front, through its own centre?

## In plain words

**No, not today.** A unit "looks" at the centre of its enemy, not straight out from its own front line. In a plain head-on fight of three
blocks against one wide line, the outer blocks look 76 to 78 degrees away from the way they really stand. A block attacking from the side
never turns at all. The trial makes facing what the director asked: one front, square to the line, through the centre.

**It is a real fault, but only one of several.** Put right, it does this:
- It ends the false "struck in the flank". Today, when many small units meet few large ones head on, one corner touching one corner
  counts as a flank attack, and both units test whether they run. That is why six small units beat three large ones 87-11 (spears) and
  100-0 (levy) in 3 to 5 turns.
- It makes a real flank attack worth more than a frontal one. Today an attack from the front breaks the defender as surely as one from the side.

**It does not do these:**
- With the false flank gone, a second fault that it was hiding shows, and spears swing the other way (19-66). When a large unit fights
  several small ones, ALL its rear ranks back EACH contact at once: they are counted two or three times over. Counting only the ranks
  behind the contact brings spears to 46-44 on this trial. That fault is about support, not facing.
- It does not cure the advantage of the army listed second. Mixed armies: 9-31 today, 1-32 with the trial.
- It does not make heavy foot settle a battle. Without the false flanks heavy foot never decides at all: that needs the new breaking rule.
- It does not help ten units of 70 against two of 350 (0-100): small units fall under the 80-man floor. The new breaking rule cures that.
- A pincer is still hardly worse than one flank attack.

**No version tried meets every target at once.** See table 3.

## 1. Every place that writes or reads a front (main, eabe4eeb; the live field path)

| place | what it takes as "the front" | measured from | the normal of the unit's real front? |
|---|---|---|---|
| `units.py::_node_advance`, writes `_node_facing` | the bearing to the target's centre | the point the unit is to reach this tick (`nar, nac`), itself the mean of the cells NOT in contact | **no.** On the first move it is set outright to that bearing, with no turn |
| same, `_node_facing0` | the first such bearing | same | **no** |
| `_wheel` | the turn from the first bearing to the present one | - | it is the turn ordered; whether the cells have turned is never read |
| `front()` | the deployed front `(advance_dir, 0)` turned by `_wheel` | direction only | only while the cells keep up; wrong when the front is held in contact |
| `_node_advance`, the slots | `_wheel` | the mean of the free cells (`resolve_toi_and_commit` writes it), with offsets taken from the whole unit's centre | **no**: when one half of a front is held, the free half is sent about a quarter of the unit's width further out |
| `_commit_cell_position` | a cell turns to `_node_facing` | - | **no**: the bearing, not the normal |
| `turn_to_face_aggressors` | a cell turns to the middle of the enemy cells within 2 | the cell | right for a cell (ED-MB-0169); a second writer of the same thing in the same tick |
| `get_cell_facing`, `_cell_heading`, `cell_bodies_for`, `reach_reaches` | the cell's own vector, absolute (falls back to `_node_facing`) | the cell | inherits the fault above: a line walks and points its weapons aslant |
| `contact.py::_find_contacts_standoff` (`head_a/b`), `_cell_widths` | `_node_facing` | - | **no**: the width of front in contact is measured across the bearing |
| `exchange.py::_contact_axis` (fallback) | `_node_facing` | - | **no** |
| `contact.py::_visible_enemy_cells` | `_node_facing` | unit centre | **no** |
| `battle_loop::_escort_facing` | `_node_facing` | escorted unit's centre | **no** |
| `orchestration::_contact_face`, `_arc_of`, `_compute_atom_sides`, `close_ranks` | `front()` | the mean of the struck unit's cells in contact | a normal, but taken at the place of contact, not the centre: one corner touching one corner is "the flank" |
| `_compute_front_fixers` | `front()` | centre to centre | a normal through the centre, but a second rule for the same question |
| `_octagon_cell_mods`, `_per_cell_angle_mod` | the cell's own facing | the cell to the near enemy cells | right in kind; also keeps a second clock of turning (`_react_since`) beside the real turn |
| `_cascade_depth_key` | `advance_dir`, first army's unit only | field rows | **no** |
| `_reserve_behind`, `contact._forward`, `_envelop_wheel_goal` ("rear") | `advance_dir` | centre | the deployed front, never the present one |
| `perimeter.py` faces | outward normals of the enemy's hull | enemy centre | true normals; used only to choose a goal for an enveloping foot unit |
| `core/volley.py` | none | - | missiles read no facing at all |

**Four ideas of a unit's front are live at once:** the bearing to the enemy's centre (`_node_facing`), the deployed front plus the ordered turn (`front()`),
the direction of advance (`advance_dir`), and where the cells really stand (which nothing reads).

## 2. The angle, in degrees: the unit's look against the true normal of its front (median / worst, 5 seeds)

| scene | main | trial |
|---|---|---|
| head on, equal width | 0 / 0 | 0 / 0 |
| three blocks v one wide line: outer blocks | 77.6 / 80.9 and 75.6 / 79.9 | 0 / 0 |
| same: middle block; wide line | 17 / 52; 3.4 / 16.5 | 0 / 0 |
| oblique, ten columns aside | 33.7 / 33.7 | 0 / 1.1 |
| attacker from the side | 89.8 / 89.9 | 0 / 1.8 |
| uneven depth (two units) | 2.7 / 3.3, 2.4 / 3.9 | 4.2 / 5.9, 1.8 / 3.8 (one slightly WORSE: fits the whole block, not the front rank) |
| enveloping wing: foot; horse | 60.1 / 64.9; 83.7 / 107.4 | 0 / 8.2; 0 / 0.4 |

## 3. Fields: wins of the first army - wins of the second (both broke / none decided)

Same seeds down each row; different seeds for the two ways round. "Support" = count only the ranks behind the contact (`support_width.patch`).
"Rule" = the coordinator's breaking-rule tree (`../ideas/rule`).

| case (fields) | main | facing | facing+support | rule | rule+facing | rule+support | rule+facing+support |
|---|---|---|---|---|---|---|---|
| spears 3 v 3 (100) | 36-29 (35) | 38-38 (24) | 38-38 (24) | 31-40 (29) | 31-40 (29) | not run | 31-40 (29) |
| spears 6 v 3, same men (100) | 87-11 (2) | 19-66 (15) | 46-44 (10) | 12-63 (25) | 5-87 (8) | 40-46 (14) | 22-56 (22) |
| levy 3 v 3 (100) | 30-33 (37) | 40-31 (29) | not run | 35-35 (30) | 36-35 (29) | not run | not run |
| levy 6 v 3, same men (100) | 100-0 | 55-30 (15) | 67-17 (16) | 16-71 (13) | 11-71 (18) | 62-25 (13) | 49-28 (23) |
| spears 10x70 v 2x350 (100) | 0-100 | 0-100 | 0-100 | 54-42 (4) | 63-32 (5) | 97-1 (2) | 73-25 (2) |
| mixed v itself (40) | 21-19 | 17-16 (1, none 6) | not run | 19-18 (3) | not run | not run | not run |
| ... listed first - second | 9-31 | 1-32 | - | 20-17 | - | - | - |
| spears 2:1 (40; 24 for +support) | 37-3 | 40-0 | 24-0 | 40-0 | not run | not run | 24-0 |
| heavy 3 v 3 (24) | none 24 | none 24 | not run | 9-11 (4) | not run | not run | not run |
| heavy 6 v 3, same men (24) | 19-3 (2) | none 24 | none 24 | 3-20 (1) | 13-11 | 3-20 (1) | 13-11 |
| heavy + 600 horse v heavy (24) | 13-9 (2) | 1-0 (none 23) | not run | 19-5 | 24-0 | 17-7 | 24-0 |
| heavy 2:1 (24) | 23-0 (1) | 13-0 (none 11) | not run | not run | not run | not run | not run |

Main + support alone: 87-11, 100-0, 0-100: no change of result. While the false flank decides the fight in 3 ticks, the support fault cannot be seen.
Losses, facing alone, are higher because fights last: spears 3 v 3 22.6 (winner) / 23.9 (loser) in 100; 6 v 3 22.1 / 27.6.

## 4. Where the attack comes from (1,600 v 1,600 standing; defender broken - attackers broken - neither; ticks)

| | front | one flank | pincer | rear |
|---|---|---|---|---|
| main, spears (20) | 18-2-0; 8 | 18-2-0; 13 | 20-0-0; 13 | 20-0-0; 5 |
| facing, spears (20) | 0-20-0; 31 | 20-0-0; 16 | 20-0-0; 14 | 20-0-0; 5 |
| main, heavy (20) | 20-0-0; 8 | 19-0-1; 13 | 20-0-0; 13 | 20-0-0; 5 |
| facing, heavy (20) | 0-0-20; 54 | 20-0-0; 16 | 20-0-0; 20 | 20-0-0; 5 |
| rule, heavy (20) | 7-7-4 (both 2); 38 | 2-0-18; 54 | 6-0-14; 54 | 11-0-9; 39 |
| rule+facing, heavy (20) | 2-1-17; 54 | 5-0-15; 54 | 9-0-11; 54 | 11-0-9; 39 |

The 0-20 for spears in front is partly the support fault: the attackers are three bodies against one. One body of 16 gives 2-2, neither 6 (10 fields).

## 5. One part off at a time (facing+support, spears 6 v 3, 40 fields each)

| off | result |
|---|---|
| nothing | 13-20 (7) (the 100-field run gave 46-44: 40 fields are rough) |
| side/flank/rear from the one front, wholly | 38-1 (1) |
| only: two fronts meeting is not a flank | 25-14 (1) |
| only: "enveloped" needs a blow off the front | 31-9 |
| facing read back from the men (the normal) | 27-8 (5) |
| centre of all cells | 19-15 (6): within chance |
| capped rate of turn | 13-16 (11): within chance |
| aim at the enemy's centre, not the nearest point of its line | 33-5 (2) |
| turn only when the foe leaves the front arc | 29-6 (5); and one flank attack in 10 of 10 fields goes undecided |

So the judging of sides carries the result; the normal and the aim feed it; centre and rate are right in kind but show no measured effect here.

## 6. Is facing worked out from frozen positions?

Yes, on main and in the trial. Aims come from centroids stored before anyone moves; the front is read back once, after both sides' moves are
in; cells turn from one snapshot. `frozen.py` hands the same field over A-first and B-first (3 seeds of 3 cases): facings never differ before
positions do. Positions first differ at tick 2 (6 v 3) or 4 (mixed); equal heavy never. The order fault is therefore in where bodies end up
(the pushing apart, `separate_all_bodies`, is the suspect from reading, not proved by switching it off), not in facing.
One limit: cells turn BEFORE that pushing, so their angle is a push out of date.

## 7. Cost

16.3 / 16.4 ms a tick on main, 17.2 / 17.1 with facing, 17.5 / 17.5 with support too: about 5 and 7 per cent (processor time, 3 v 3 spears, 240 ticks, machine shared).
Battles last longer, so a field costs more: spears 6 v 3, 100 fields, 92 s.

## 8. Not checked, and limits

- The test suite was not run. Tests that set `_node_facing`, `_node_facing0`, `cell_facing_vec` or `_wheel` will need rewriting.
- The nine BENCH battles, sieges, the season and the grid arm were not run.
- Turning does not ripple through the unit from the struck side; each cell turns by itself. `_react_since`, a second clock of turning, stays.
- `advance_dir` is still read as the front by the reserve, forward and envelop-goal code.
- An earlier trial, before the "enveloped" correction, gave other figures (`trial_v1_before_fixed_rule.log`, `trial_wip.patch`): do not use them.
- `FACE_OFF` / `FACE_AIM` in the patch are for switching parts off; strip them before any merge.
- The two pairs of 100-field runs share seeds between columns, but a change re-routes the draws, so columns are not paired field by field.
