# Movement and routes in mass battles: the design, what is built, what is Jordan's

## Status: PROPOSED (2026-12-25, lane MB, `ED-MB-0165`). Part 3 of 3. HELD BACK from ratification on merge (`ED-1094`): sections 1 to 5 are design and are not built, and section 7 is what needs Jordan's ruling; merging the pull request ratifies neither. Section 6 is what the pull request builds; section 8 is the critic's pass that the first draft of this part went through, and what it changed.

⚠ **After this part was written (`ED-MB-0166`, part 4 of the formation audit, section 6 row 2):** fix 6 below is replaced by one pace (Discipline does not slow a march; the carry of the whole step stays), and the own-side stop inside one unit is repaired. The fix 6 paces and the brake described here as unbuilt are superseded by that, and so are section 6's tables of re-staged tests, red tests and re-recorded readings.

## 0. The shape of the answer

The tree already owns four things a battle needs to do with space: a body that occupies ground (the cell, a circle
half a cell in radius), a speed, a facing, and contact. Jordan has ruled that manoeuvres are emergent and not shapes
(`ED-1088`), so nothing below adds a rule named for a manoeuvre. What is proposed is that three of those four read
the same way everywhere:

- **a body that cannot pass through another** decides what becomes of the broken (section 1);
- **one speed** governs every displacement of a unit's men, marching or turning (section 2);
- **a facing** is two things the code already keeps apart, the block's and the man's, and the rulings already say
  which is which (section 2).

Waypoints needed repair, not a mechanism (section 4). Minimum distances and frontage need neither (section 5).

**Read this first.** In the shipped season no field had more than one unit a side (22 fields, six seeds, two
seasons: part 1, section 4). Sections 1 to 3 change none of those fields. They decide what a field of several units
is, for the day the season can raise one and for any field a player arranges.

## 1. The broken, with and without a way out (encirclement)

**Today.** A unit that breaks inside a bout stands where it broke until the field ends (part 1, section 2). It
blocks its own side. Mounted troops with no order leave the fight for the rest of the bout and cut it down by a
draw, without moving (`battle_loop.chase_step`); a unit told to hold instead is halted against the broken bodies
and cannot reach its next target. When the field ends, the routed side's commander draws to rally and the other
side's mounted troops draw to pursue (`orchestration.rout_exits`). Nothing reads where anybody stands, so a force
with enemies on four sides fares as one with an open road behind it.

**Sources.** Every rule set read that produces encirclement uses one of two rules, and the stronger is "no way
out": a recoil or rout that is blocked destroys the unit (DBM, SPQR, Field of Glory). The one explicit definition
found is all lines of retreat cut within a stated distance (Kriegsspiel, 1824). Livy's and Delbrück's figures for
Cannae fit a ring that leaked about a fifth of the Romans; Polybius' fit a sealed one.

**Design: settle it when the unit breaks.**
1. When a unit breaks, ask whether it has a way out: is there a heading from its own outline along which no
   standing enemy body lies within reach? Its own side's bodies do not block it. The edge of the field is a way
   out.
2. If there is one, the unit leaves the field at once with the men it has. It is chased as now: mounted troops and
   units told to pursue make the chase's draw.
3. If there is none, it stays, and the enemy units touching it cut it down by that same draw, foot included: men
   who cannot run are caught by men who could not have caught them. The share taken alive is the existing draw's.
4. When a whole side routs, the same question is asked of each of its units before the rally draw, so an army of
   one unit, and a field that ends in one rout, are covered.

No flight is simulated. Encirclement is not a state anyone sets: it is the answer "none" to point 1.

**What changes for the player.** A unit that breaks its opposite number is free the same tick: it takes its next
target, which for a wing is the end of the enemy's line. A force broken with enemies all round it is destroyed or
taken where it stands; one with a way out gets away whole. Closing the enemy's way out, and keeping one's own, are
worth an order.

**What it does not give.** A winner arrives at the nearest enemy, which is the line's end and not its rear; the
rear needs a route (section 4). A ring with a gap lets the whole unit out, not a fifth of it. Routers do not foul
their own second line. Terrain is a row of dice in this tree, so no river closes a way out.

**What it costs.** A broken unit's later casualties come from the chase's draws and not from standing in contact
with its back turned. Fields in which a unit breaks while its army stands, and fields that end with a routed unit
enclosed, change; others do not. The test of "a way out" is new code: the one the tree has
(`Unit._yield_pocketed`) measures three cells from the unit's centre, misses an enemy against the back of a deep
block, and counts the field's edge as a wall.

**The alternative**, defensible and a different game: the broken stay abstract, as today, and encirclement is a
penalty on the rally and pursuit draws by a count of sides. It keeps the calibration. It leaves the winner where it
stands and needs a rule for counting sides.

## 2. The turn (turning angles)

**Today.** A man's facing turns at most 60 degrees a tick (42 or 24 at lower Discipline): the ruled "at least a
couple ticks". The block wheels by a fixed share of the remaining angle each tick, whatever its width, and its men
are carried to their new places however far that is. A unit moves in any direction without turning. What the block
turns toward is the centre of its target, counted from the first bearing it had, so a unit whose enemy was first
seen off its front never turns its block onto it and is itself read as struck in flank (part 1, A7b and A10b). No
number for any turn rate is Jordan's (part 2, A2).

**Sources.** Two movements with two prices: each man facing where he stands (seconds), and a line wheeling (the
outer man walks an arc as long as the front times the angle; the drill books pivot on one end). Rule sets price the
wheel by the distance the outer corner travels, by a flat charge per angle, or by risk of disorder.

**Two questions, kept apart.**

*(a) What a wheel costs.* **No man moves faster than his unit.** The turn in one tick is at most the unit's speed
divided by the distance of its farthest man from its centre. A quarter-turn then takes about 12.6 cells of marching
for a line 16 cells wide and 37.7 for one 48 wide: at the speeds of section 6, 13 and 38 ticks for troops at one
cell a tick, 18 and 54 for Discipline 4 foot, 31 and 94 for levy, in a field of at most 108. A column 2 wide and 6
deep turns in 5 to 13. This pivots on the centre, which is half the drill books' price for a wheel on one end. No
number is new. Giving ground, kiting, retreat and the broken keep today's movement and facing. A unit is held from
wheeling only when it is fixed in front, by the relation the tree already computes
(`orchestration._compute_front_fixers`); struck only on an end, it may turn, at the price.

*(b) What the block faces.* Three readings:
- **its enemy** (today), with the side-on defect unrepaired. Moving the wheel's zero to the deployed front repairs
  that defect and was built, measured and withdrawn (section 6): a unit then swings toward the centre of a target
  that may lie well to one side, and a line fighting a line gets worse;
- **its path**: Jordan's ruling of 2026-07-02, "The unit's face their movement path, but their field of vision is
  turned towards their target", deferred by him until envelopment and routing were confirmed to work. Part 1 shows
  they do not yet work, and this is one reason, so he is asked whether to lift the condition. The men's facing
  already turns to whoever strikes them (`ED-MB-0081`); read of the block and of the man, the two rulings do not
  conflict;
- **its front, while any enemy stands in front of it**, turning only when none does.

With the block facing its path, a unit moving under a route or a manoeuvre goal would advance only as far as it
faces the way it is going (its speed times the cosine of the angle between front and path, floored at zero), so a
waypoint a quarter-turn off is a wheel first and a march after, and side-stepping at marching speed ends. Units
giving ground are exempt, or they would stand still.

**What changes for the player** under (a) with the path reading of (b): width and depth are a choice paid for in
time. A wide line hits along its whole front and cannot be swung about; a column turns and marches and hits with a
narrow head. A wing meant to turn inward is deployed narrow and deep, as the modern reconstructions give the
Africans at Cannae. A flank march shows a flank.

**What it does not give.** His example was archers catching a unit on the march. Damage in contact reads the
man's facing; volleys read no facing at all (`core/volley.py`), so that half of his ruling would still be owed.
Facing by files (each man turns and a column becomes a line) is a change of width and depth; the standing-order
behaviour `reform` owns that and applies no change today.

**What it costs.** Every wheel in the tree slows: the wings of the envelopment preset, the turn of a unit with
nobody in front of it, the cavalry's closing turn. The seeded figures move.

**The alternative** to (a): the flat rate, as today and as SPQR, Field of Glory II and Lost Battles have it. It is
simpler, and frontage costs nothing.

## 3. What counts as a flank strike

The first draft proposed that a unit's flank be covered by the unit beside it. The critic's pass broke that
(section 8) and it is withdrawn. What stands is a measurement and one small question.

**Measured.** Three units against three, opposite one another, nobody overhanging (20 seeds): at `ff0896b6` 51
stand draws were made for flank strikes, 31 of them on the middle units; with fix 1 of section 6 there are none.
The draws came from units side-slipping and skewing, not from a line being a line. With the two lines half a unit
out of step (three against four), the middle units were drawn 60 times at `ff0896b6`, 40 of those as struck in the
rear, and 14 times with fix 1, 9 of those as struck in the rear.

**The question that remains.** A contact is read as a flank strike when the bearing between the two bodies' cells
in that contact is 45 degrees or more off the struck unit's front (`orchestration._contact_face`), and a test
asserts that reading for a body beside a unit and a little ahead of it. The other reading is by position: a strike
is on the flank only if the attacker is past the line of the struck unit's front rank, and in the rear only if it
is past its rear rank. That is the function's own description of itself ("the end of its files or its back"), and
it is what DBM and Field of Glory require of a flank attack (the attacker starts behind the line of the target's
front). It would remove the remaining corner draws and change the asserted case.

## 4. Waypoints

A route is an ordered list on a standing order; each waypoint is reached within half a cell and in order (part 1,
A4). Three things about it were wrong and are repaired in section 6: the budget counted one bout, a waypoint more
than 18 ticks of marching away was dropped on the way to it, and a unit that had finished a route walked back to
the file it deployed in. Two things are missing and are not built:

- **A route has no end.** No order says "march there and stand": `hold` stops a unit marching at all, and no
  trigger fires on arrival.
- **Reaching a rear after a win** takes a route given by hand. A unit freed by section 1 takes the nearest enemy.
  No unplayed commander can give a route: waypoints are field coordinates, and a doctrine does not know where its
  units will stand (the troop file says so of its own rows: "`route: inward` (a route is waypoints)").

Neither is proposed for building now. In play no unplayed commander chooses a doctrine (part 1, B8c), so a
relative waypoint or an arrival trigger would have no reader until one does.

## 5. Minimum distances, frontage, and the opening distance

**Minimum distances.** Bodies keep theirs: no two cells were ever closer than one cell. Between units the tree has
deployment gaps and nothing in motion; the sources' intervals (30 to 60 m between blocks, 200 m and more between
lines) are five to ten cells and more, against the tree's one. No mechanism is proposed. A formation row already
sets each post's place (`formations.<name>.posts.<post>`: `across`, `gap`, `forward`), and the values are
Jordan's.

**Frontage.** It follows: men fight along the shared front and depth buys endurance (part 1, A9). An overlap
inside one unit does nothing; a whole unit past the enemy's end turns in.

**The opening distance.** Three cells (18 m) when neither side has a missile arm; the longest missile range (40
cells for archers) when either does. The recorded reason for three, "the season runs ONE 18-tick engagement"
(`orderofbattle.py`), has not held since fields ran to six bouts. Two armies of foot begin a battle already joined,
and no route or wheel has ground to happen on. The sources give a bowshot as 133 to 329 m and the last rush of a
charge as 150 to 200 m. At the speeds of section 6, two bodies of Discipline 4 foot 40 cells apart meet in about 29
ticks and two of levy in about 50.

## 6. What this pull request builds

Four defects, each on its existing owner, each with a test that executes it
(`tests/valoria/test_mass_battle_movement.py`). None adds a mechanism. Two behaviours had to be chosen where no
record states one, and both are this note's reading: a unit holds the column its last route left it on, and a
waypoint is given up when a bout's ticks pass without the unit coming nearer to it than it has yet been.

| # | defect | owner | fix |
|---|---|---|---|
| 1 | a unit with siblings steers its centre at the column of its own corner, and side-slips by half its width; and a unit that has finished a route walks back to the file it deployed in | `Unit._node_advance` (the file-holding goal), `Unit._resolve_route_goal`, `Unit.translate`, `core/contact.py::_apply_order` | it holds the column its centre stands on: the one it deployed on, then the one a route left it on (finished, given up, or replaced), or the one a relief moved it to |
| 3 | a diagonal step is 29% short | `Unit._node_advance` | the step is the straight-line distance on the field (`ED-1096`, whose audit lists direction-dependent speed as a finding; `ED-MB-0102` for the continuous reading); the legacy grid arm keeps its own sum |
| 4 | the route budget counts one bout, and a waypoint more than one bout's marching away is dropped on the way | `Unit._route_speed_budget`, `massbattle._run_and_grade`, `Unit._resolve_route_goal`, `core/contact.py::_apply_order` and `_exchange_lines` | the budget counts the field's bouts, which is the ruling as its audit reads it ("the full multi-turn battle window", `ED-1096`); a waypoint is given up after one bout of ticks without a new closest approach |
| 6 | Discipline is counted twice in a march: the note in the code and `ED-MB-0011` say Discipline 4 moves 0.7 cells a tick, and it moved 0.49 | `Unit._node_advance` | each man is carried by his unit's whole step, and Discipline loosens only the shape; a Discipline 5 body takes the same expression as before |

**Fix 2, built, measured and withdrawn.** The wheel's zero was moved from the first bearing to the deployed front.
It repaired the case it was built for: an attacker laid abeam of its target stopped being drawn as flanked (30
draws in 30 fields before, none after). It also made units in a line swing toward the centre of a target lying to
one side: in the three-against-four fight of section 3 the middle units were drawn as struck in flank 51 times, against 5
with fix 1 alone (14 counting the 9 read as struck in the rear). Two narrower aims (the enemy's cells in front of the unit; no turn while any enemy is in front) gave 60 and
more. The defect stands, reported in part 1 (A7b, A10b), and its repair is question 2 (b) of section 7.

**Fix 5, built, measured and withdrawn.** A broken unit was made to deliver no stand shock and to count as no
struck face (`orchestration._pair_reads`, `_compute_atom_sides`). It did what it says: the winning horse of part 1
(A10b) drew to stand against the unit it had just broken in no field of 20. Then it was read at the scale the
season fights. Three units of 2,000 men in all against 1,000 behind the same line, 200 fields: the larger side won
77% on `ff0896b6`, 73.5% with the four fixes above, and **41.5%** with fix 5 added (it lost 56%). Against 4,000 it
won 5%, 5% and 22%. On the tree as it stands, the stand draw against an already-broken body is what breaks the
smaller side's units once the first of the larger side's has gone; take it away and the larger army routs whole
when one of its units breaks, because a broken unit's morale goes on falling below zero and is averaged into its
army's (35 of 60 fields; in 16 of them one unit of three had broken, 500 men of 2,000). The rule is right, and the
advantage of numbers in every field rests on its absence, so it is not changed here without a ruling (question 6).
The review found two more readers of a broken body, neither changed: the envelopment shock (in ten staged fields 55
of 105 such flags came from a striker that had already routed) and the arc that sets how fast the victor's files
tire. Without fix 5 the four fixes make the first of these more frequent in one probe: the winning horse draws to
stand against the unit it broke in 20 of 20 fields, from 7 with no order and 15 told to hold.

**Measured, before and after.** The instruments are in the tree, hand-run and in no gate:
`systems/mass_battle/sim/movement_probe.py` and `systems/mass_battle/sim/cannae_probe.py`. Before is `ff0896b6`;
after is this branch. One row has no instrument in the tree: the share of fields won at two to one, and with it
the figures for fix 5 above, came from a diagnostic run that is not kept (200 fields keyed one by one on the two
believed fields of `engine/season/tests/test_march.py::_small_field`, a commander told the defence is 1 and told
it is 4); the after figure was repeated once on the final tree (147 fields of 200 won against 1,000 men, 10 of 200
against 4,000).

| instrument | before | after | fix |
|---|---|---|---|
| three units against three, opposite one another, 20 seeds: stand draws for a flank strike | 51 (31 on the middle units) | 0 | 1 |
| three against four, half a unit out of step, 20 seeds: draws on the middle units | 60 (40 as struck in the rear) | 14 (9 as struck in the rear) | 1 |
| the envelopment preset, horse wings, 30 seeds: defender routed, released against frozen | 30 against 27 | 30 against 0 | 1 |
| the envelopment preset, foot wings | 10 against 27 | 30 against 0 | 1 |
| a unit that has finished a route 6 cells to one side, the enemy straight ahead of where it ended: its column when the route ended and twenty ticks on | 5.5, then 5.1 (walking back) | 6.0 and 6.0 (the column stored is 5.9) | 1 |
| distance covered in a tick on a diagonal, against 1.0 along an axis | 0.707 | 1.0 | 3 |
| a 20-cell route for foot in a six-bout field | cut to nothing; 0.8 cells in 72 ticks | marched in full, across the end of a bout; the unit, with nobody then in front of it, turned in on the nearest enemy | 4 |
| cells marched in a tick: levy and skirmishers; other mustered foot; light horse and mounted archers | 0.16; 0.49; 1.47 | 0.4; 0.7; 2.1 | 6 |
| cells marched in a tick: the headcount body, knights, heavy horse | 1.0; 1.0; 3.0 | the same | 6 |
| the larger side's share of fields won at two to one (2,000 against 1,000, 200 fields) | 77% | 73.5% (inside the sampling error of 200 fields) | all four |

**What the fixes do not change.**

- The winning horse still reaches the enemy foot in 0 of 20 fields, and is still drawn to stand against the unit it
  broke (fix 5, above).
- A unit laid abeam of its target is still drawn as flanked itself, 30 fields of 30 (question 2 (b)).
- A unit that finishes a route with an enemy off to one side edges toward that enemy, on both trees (5.7 cells
  becomes 6.3 before and 6.5 after, with the enemy 14 cells further over): the turn-in of section 2, not the walk-back.
- A broken body of 3,200 with enemies on four sides still leaves with all but a few of its men (20 seeds: it broke
  in all 20, rallied in 5, 3,197 men left on average).
- A line 48 cells wide still wheels as fast as one 4 wide.
- **Units of one side brake one another when a block turns.** A Discipline 5 body sent 20 cells at 30, 45 and 60
  degrees off its facing makes 0.48, 0.31 and 0.61 cells a tick where it should make 1.0, and at 30 and 45 degrees
  has not arrived after 60 ticks; a Discipline 4 body makes its full 0.7 at every angle, so on an oblique leg it
  outmarches the better troops. `ff0896b6` is as slow or slower (10.1, 9.7 and 8.8 cells made by tick 20, against
  11.9, 11.1 and 12.8). The owner is the same-side check in `units.py::resolve_toi_and_commit`: neighbours that
  touch by construction are meant to be left alone (its own comment says so) and are capped once the block has
  turned a few degrees, because the straight-line path of a turning pair dips inside one pitch. Found and measured
  at the close; **not built here**, because it moves every turning body and so every seeded reading again.
- While part of a unit is held in contact, the point the engine steers is the mean of its free cells, not the
  body's centre, so fix 1 holds a column only while no cell is halted (read from the code at the review; not run).
- A waypoint never once approached is given up after 17 ticks, one short of a bout. A Discipline 2 body can be
  given a route longer than it can march in the field (the budget is reckoned at the troop's undegraded speed, by
  the existing rule), and so can any unit ordered late: a route given in the last bout is still budgeted for the
  whole field. An over-long route is still cut at issue and reported in the trace, where `ED-1096` says it
  should be refused when the order is written; that waits on what a waypoint is measured from (section 4).
- The workbench's multi-turn loop (`systems/mass_battle/sim/multi.py`) never tells an army how long its field is,
  so a route there is still budgeted for one bout. Nothing there issues a route.
- The side a sweep goes round is still chosen from the unit's corner column at deployment
  (`Unit._sweep_goal`), the same corner-for-centre slip as defect 1. No role and no standing order carries a sweep,
  so nothing reaches it in play.
- Read at the review and not run: a unit that has turned in on an enemy steers for the column it holds again once
  the turn-in rule lets go of it, as it steered for its deployment column before.

**Cannae staged again**, after the fixes (30 seeds an arm; before in brackets):

| arm | Rome routed | Carthage routed | fields the centre broke | centre gave ground (cells) |
|---|---|---|---|---|
| plan | 25 (20) | 9 (11) | 15 (24) | 2.1 (0.9) |
| wings hold (control) | 25 (21) | 6 (9) | 16 (24) | 3.2 (0.9) |
| no yield | 25 (19) | 18 (11) | 29 (27) | 0.5 |
| bait | 23 (17) | 15 (17) | 25 (30) | 1.4 (0.8) |
| line | 24 (28) | 9 (4) | 23 (30) | 0.2 (0.0) |
| plan, light troops | 14 (26) | 16 (6) | 26 (18) | 3.1 (3.8) |
| wings hold, light troops | 23 (24) | 8 (6) | 25 (29) | 3.0 (2.8) |

The centre now holds more often while it gives ground (it broke in 15 fields of 30, from 24). The wings turning
inward still does not beat the wings standing: 25 against 25 with the armies three cells apart, and with room to
manoeuvre it does worse, 14 against 23. The horse returns into the rear in no field of any arm. On an earlier tree
of this branch the plan arm made 226 stand draws in 30 fields, 204 of them in the first five ticks, every horse
unit drawing in every field (not tallied again after fix 5 was withdrawn): the battle is settled at first contact
on the wings. What separates the staging from the preset, where envelopment now decides the field, is what
section 7 asks.

**Existing tests the fixes moved.** Nine tests that are green on `ff0896b6` were red with these four fixes. None is
skipped; no assertion, threshold, comparator or sample size was changed in any of them.

*Re-staged: the field changed, the assertion did not.*

| test | old field, new field | why the old field stopped exercising its subject |
|---|---|---|
| `tests/valoria/test_mass_battle_maneuvers.py::test_relieve_brings_the_fresher_unit_forward` | units of 300 against 900 heavy foot; now 600 against 1,800 light foot | On `ff0896b6` it passed because the relief made side A **worse**: the test compares an absolute difference, and relieving cost A 702 of 100,000 against a spread of 329 (38 fields of 40 worse) through routs the side-slip caused. With the fixes the relief helps (25 of 40 fields better; 140 of 200) but by 78, under the spread of 209, in a field that costs three men. On the new field it saves 1,418 against a spread of 903, 37 fields of 40 better. The field was found by trying stagings; four other seed keys give the same verdict. |
| `tests/valoria/test_mass_battle_officers.py::test_a_forward_post_buys_obedience_and_costs_exposure` | side A gains a right wing of horse, and its centre stands three deep | The foe's unopposed right horse, stepping its full length on the diagonal, reaches the centre's flank at tick 1, and the field ends before the first window: the order is drawn on in 32 fields of 400 an arm, where the test needs 100 and had 132. New field: 280 draws an arm, obedience z 3.5, exposure 310 fields against 29. |
| `tests/valoria/test_conditional_orders.py::test_three_issuers_equal_outcomes` | the ordered unit stands one deep, six files wide | Three files wide, it is lapped on both ends at tick 5 and the field ends at tick 6, before the first window opens, in 168 fields of 200. The equality the test is about held at every seed whose window opened, on both trees. |
| `engine/season/tests/test_march.py::test_an_unchosen_estimate_leaves_the_hash` | world seed 0; now 2 | Its last line is a control on one seed's four fields, and seed 0 now gives both beliefs 0.0. `ff0896b6` reads 0.0 and 0.0 at seeds 6, 7 and 18. Over 30 seeds the commander told the weaker defence is the surer in 25 and the less sure in none (26 and none before). |

*Left red, on purpose.* Each was green for a reason that does not survive the fix, and the only edit that would
turn it green is a weaker assertion.

- `engine/season/tests/test_field_scene.py::test_a_fall_back_point_changes_some_battle`. On `ff0896b6` the
  fall-back order fired in 130 fields of 200, every time on a crossbow unit that had **already routed**, which the
  side-slip had carried into the front rank. With the unit holding its file behind the line, no unit of that army
  falls below 0.60 of its strength and the order, offered at 0.5 and 0.25, never fires. A unit breaks at 15 to 30%
  casualties, so a standing unit does not reach either mark; at 0.75 the order fires on a standing unit and changes
  the result (8 fields of 12). The test is now red for the defect it was written to catch: a fall-back point that a
  player can set and that changes nothing.
- `tests/valoria/test_body_no_interpenetration.py::test_no_two_bodies_interpenetrate_and_the_armies_fight`
  (scenario `S03_cannae_double_envelopment`, seed 1). Its line "someone took a hit" reads losses rounded to a tenth
  of a percent, about three men. With fix 1 the horse wings reach the flank; a wing is then drawn as struck on its
  own flank in the same tick (question 2 (b)) and breaks at first contact in half the fields (54 wings of 120 over
  60 seeds, 30 before; counted on the tree that still held fix 5, which plays no part at this seed), and the Roman columns stall on the same-side brake above. Two thirds of a man falls. The
  same line fails on `ff0896b6` at seeds 10, 16, 17, 36 and 60; over 60 seeds it fails in 5 fields before and 13
  after. On neither tree do the two centres meet.
- `engine/season/tests/test_mass_battle_module.py::test_every_field_folds_to_won_lost_or_drawn_from_end_state_alone`.
  It assumes that switching the stand arm off removes only the stand draw. The arm also switches which enemy a unit
  picks, the chase, the captured draw and the feint's bait. At seed 7 the two arms now end differently through the
  target pick, with no stand draw to list (traced on the tree that still held fix 5; the seed fails the same way
  without it). `ff0896b6` has the same counter-example at seed 11, hidden there because
  an unrelated stand draw happened to be listed.

*Seeded readings re-recorded.* One:
`engine/season/tests/test_cp_t03_08_tend_on_the_wounded.py::test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige`,
a seed-0 realm reading, (54, 30) to (54, 29). `ff0896b6` reads (54, 30), and so does this branch with any one of
fixes 1, 3 and 6 reverted alone; the three together read (54, 29). No other reading that is green on `ff0896b6`
moved.

*Red on `ff0896b6` too, and unchanged in kind:* five tests of `test_mass_battle_partition.py`; six of
`tests/valoria/test_oracle_pins.py`; sixteen season tests whose pins were stale already (in `test_staged_goals.py`,
`test_strife_credit.py`, `test_task_draw.py`, `test_go07_canonical_digest.py`, `test_claim_fade_as_read.py`,
`test_governance_build.py`, `test_regard_unit.py`, `test_cr17_odds_weighting.py`, `test_cr81_realm_acquaintances.py`,
`test_sc02_typed_ids_and_loader.py`, `test_scene_sequence.py`, `test_scene_store.py`, `test_in62_decision_spread.py`;
each run on `ff0896b6` and red there); the two field golden digests of `tools/ci_golden_modes_check.py` (their pins
were stale already; the digests they read have moved again); the test-lane ratchet (`season_loop` over by 273;
`mass_battle` over by 3 after this pull request's warrant for its ten tests). The legacy golden digest is unmoved.

## 7. For Jordan: the rulings, as consequences

In the shipped season no field has more than one unit a side, so questions 1 to 3 change no field the season fights
today. They decide what a field of several units is. The recommendation is first; nothing here is built.

1. **What becomes of the broken, and of a beaten side with no way out?** (section 1) *Recommended: settle it when a
   unit breaks. With a way out it leaves the field at once; with none it is cut down or taken by the units touching
   it.* Then the unit that beat it is free to turn on the next, and a surrounded force is destroyed where an
   unsurrounded one escapes. *If not:* the broken stand where they broke until the field ends, the unit that beat
   them stays with them, and encirclement would need a counted penalty of its own. The same question stands at
   season scale, where it is another lane's: an army beaten with every road closed is today offered a way out to a
   duchy, or is left free in the town (part 1, B7c).
2. **(a) Does a wheel cost what its frontage implies?** (section 2) *Recommended: yes.* A line 16 cells wide then
   takes 13 to 31 ticks to turn a quarter, by its troops' speed, and one 48 wide cannot be swung about inside a
   field; today each takes three or four. Every wheel in the tree slows.
   **(b) What does the block face: its path, its enemy, or its front while an enemy is before it?** *Recommended:
   its path, which is your ruling of 2026-07-02. You deferred it until envelopment and routing were confirmed to
   work; they are not, and this is one reason, so the question is whether to lift that condition.* Then a flank
   march shows a flank and side-stepping ends. Volleys would still read no facing.
3. **Is a flank strike read by angle or by position?** (section 3) Today by angle, and a test says so; by position
   (the attacker is past the line of my front rank) a unit met at its corner by an enemy in front of it is struck in
   front. *Recommended: by position.*
4. **How far apart do two armies of foot begin: three cells, so battles begin joined, or a bowshot (40 cells) for
   every field, as already happens when either side has archers?** *Recommended: a bowshot.* It lengthens every
   foot-only field by one to three bouts of approach.
5. **Does Discipline slow a march, or do all foot share one pace and all horse another, less what they carry?**
   Fix 6 makes Discipline count once, as the ledger says it should. Even so, skirmishers and levy (0.4 cells a tick)
   stay the slowest troops on the field and light horse (2.1) slower than heavy (3.0). An earlier proposal in the
   tree found no source separating formed heavy foot from light and gave all foot one pace
   (`26_MASS_BATTLE_movement_and_fatigue_as_data`, proposed). *Recommended: one pace for foot, one for horse, less
   load.* The loadout work on another branch adds a cost in speed for what a unit carries; the two should land on
   one speed.
6. **Does a unit that has broken still shock the unit that beat it?** Today it does, and that shock is what gives
   the larger side its advantage: with it removed (fix 5, section 6) 2,000 men beat 1,000 in 41.5% of fields
   where they now win 73.5%, because the larger army then routs whole when one of its units breaks. *Recommended:
   remove it together with question 1, not before.* Once the broken leave the field or are taken where they
   stand, there is no broken body left beside the victor to shock it, and none whose falling morale is averaged
   into its army's; one probe of the second half alone (a broken unit counted as nothing, not as less than
   nothing) recovered a third of the lost ground (41% to 53% of 100 fields). *If not:* the victor goes on drawing
   to stand against what it has beaten, in every field of the horse probe since the movement fixes.

**Found, and another lane's.** At season scale (part 1, section 4): a march has no route, takes no time and passes
an enemy army unmet (the days branch owns the march); an army Record can field fewer men than the people it stands
for and lose a field its side wins without it; the preset orders of battle run at every build and mostly fail to
form; no season actor can name a formation, a doctrine, a post or a standing order, so no manoeuvre reaches a field
in play. Found at the close, by the runs that diagnosed the red tests: the fall-back points a player is offered
(0.5 and 0.25 of a unit's strength) lie below the 15 to 30% of casualties at which a unit breaks, so the order
fires only on units already routed; a standing order is applied to, and reported for, a unit that has routed
(`core/contact.py::check_orders`), and a routed unit goes on marching at the enemy
(`orchestration._is_moving_atom`); and the believed chance of a field is sampled on one random stream handed to
every sample, so twelve samples gave the same result eleven times
(`engine/season/seam/wrappers/mass_battle.py::field_estimate`). Each is reported to the coordinating session with
its measurement.

## 8. The critic's pass

CLAUDE.md §0: a design proposal is put to an Opus critic for an adversarial steelman before Jordan sees it. The
first draft of this part made five proposals and listed five fixes. The critic, read-only and run once, built the
strongest form of each proposal and of what it rejected and attacked both. Its verdict: "the diagnosis is sound and
nothing in the design is overruled, but no design item should go to Jordan as written." It could read code and
ledgers and could not run anything, so it checked no seeded count. Canon (P-01 to P-15) bears on none of the items.

| item, as first drafted | verdict | strongest objection | what was done |
|---|---|---|---|
| waypoints, distances and frontage need no new mechanism | stands with a change | a waypoint more than 18 ticks of marching away is dropped on the way, and a finished route is walked back | both confirmed by a run and repaired (fixes 1 and 4); section 4 rewritten |
| the broken flee, as moving bodies | stands with a change | the flight never runs when a whole army breaks, which is every army of one unit; the tree's test of "no way out" measures from the unit's centre and counts the field's edge as a wall; the broken would run from the nearest enemy and not for the gap | redesigned as section 1: settled when the unit breaks, from its outline, and asked again when a side routs |
| the turn | stands with a change | advancing only as far as it faces its path stops a unit that is giving ground; the prices were quoted at a speed most shipped foot did not have; a centre pivot is half the drill price; the condition Jordan set on his own ruling is unmet | section 2: the exemptions, held only when fixed in front, prices at shipped speeds, two questions, the condition named |
| a flank covered by the unit beside it | **falls** | it was measured on a tree skewed by defect 1; between square, level lines a corner strike of 45 degrees cannot occur; the rule makes a line fall like dominoes, reads one contact two ways, and lets a small unit at each end make a block immune | withdrawn; re-measured (section 3): fix 1 removes every such draw between aligned lines |
| the opening distance | stands with a change | no options and no recommendation | asked as three cells or a bowshot |
| speed | half of it is a defect, not a question | `ED-MB-0011` and `ED-MB-0017` already settle the double count; "no foot type ships at Discipline 5" was false (the headcount `infantry` and the knights do) | built as fix 6; the claim corrected; the question narrowed |
| fix 2 (the wheel's zero) | a real defect, not yet right | the wheel aims at the target's centre, so a unit square to one end of a wide line swings toward the far centre | measured and withdrawn (section 6) |
| fix 4 (the route budget) | the reading holds; the fix was unfinished | the 18-tick drop made the longer budget unusable, and its test passed on a dropped waypoint | both repaired |
| fix 5 (the broken strike nobody) | stands, incomplete | a broken unit was still counted as one more face its victor is struck on | completed, then withdrawn on the reading at season scale (section 6, question 6) |

**Where this note departs from the critic, and on what measurement.** It proposed repairing fix 2 by aiming the
wheel at the target's nearest cells. That aim and two others were measured in the three-against-four fight: each
raised the flank draws on the middle units (51, 60 and more, against 5 with fix 1 alone), so none was built. It held
that reading a flank by position needs no ruling; it is asked (question 3), because a test in the tree asserts the
angle reading.

**What it said the premise needs and the first draft left out.** The end of a route and the rear after a win
(section 4), and Jordan's own description of Cannae, in which the centre moves forward, baits and then withdraws:
that staging was added (part 1, section 3, the arm called *bait*).
