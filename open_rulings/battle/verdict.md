# Critic's verdict on COMPLETE

**LAND AFTER THESE CHANGES.** Recommended version: `patches/FINAL_on_unit_size_branch.patch` (on branch commit c1eac73e7; +390 -455 lines of `modules/mass_battle`), or `patches/CRITIC_on_COMPLETE.patch` on top of COMPLETE (+87 -52). It is tree `fine` below (`own`, `rec`, `last`, `final`, `filed` are steps on the way).
Before it lands: the feigned flight mended or withdrawn; the arrows' dice named for the army that shoots; the stale fixtures set right; four gates rewritten; main merged in and every stored battle recorded again.

## The one table (wins first-second; both = both sides broke; loss = men in 100)
| | main | COMPLETE | recommended |
|---|---|---|---|
| spears, six 500 v three 1,000 | 87-11 (89%) | 59-80 (43%) | 58-74, both 68 (44%) |
| levy, the same | 100-0 | 37-27, both 36 (58%) | 61-51, both 88 (54%) |
| heavy foot, the same | 60-10 (86%) | 37-36 (51%) | 35-38 (48%) |
| spears, ten 100s v 1,000 | 91-9 | 133-58 (70%) | 114-76 (60%) |
| spears, five 200s v 1,000 | not run | 85-93 (48%) | 79-102 (44%) |
| spears, two 500s v 1,000 | not run | 67-106 (39%) | 83-89 (48%); 45% with 200 more fields |
| one body of levy, 1,250 v 1,000 (80 fields) | erratic | 17-92 of 120 | 52-18 |
| one body of levy, 2,000 v 1,000 | erratic | 39-62 of 120 | 71-7 |
| 4,000 levy v 2,000 spears | levy run at once (2 fields) | levy win (2 of 2) | spears 60-0 |
| spears, two to one | not run | 80-0 | 80-0 |
| heavy foot, two to one | not run | 70-0, 10 undecided | 72-0, 8 undecided |
| heavy foot and horse v heavy foot | not run | 52-20 | 60-17 |
| spears struck: front / one flank / both flanks / front and rear (breaks him, of 80) | - | 19 / 41 / 73 / 80 | 20 / 44 / 76 / 80 |
| 900 spears v 300 spears, open / behind walls (of 20) | 20 / 20 | not run | 20 / 9 |
| 200 horse v 400 spears, unbraced / braced (of 60) | not run | not run | 41 / 10 |
| loser's loss, spears / levy / heavy | - | 15.4 / 14.6 / 1.4 | 15.4 / 15.2 / 1.3 |
| winner's loss, spears / levy / heavy (plan: 3 to 10) | - | not noted | 14.1 / 13.0 / 1.2 |
| named battles: marks of 60; out of time of 96; idle sightings | 13; 16; 21 | 18; 44; 738 | 19; 43; 461 |
| battle tests failing of 269 | not run | 24 | 24 (see the list) |
| own unit / friends / enemies standing in one another, deepest | - | 0.10 / 0.001 / 0 | 0.10 / 0.001 / 0 |
| same battle handed over both ways, same dice | differs | same (foot only tried) | same, mixed army too |
| the same battle moved a tenth of a step | - | same | same |

Both sides of equal spears break in about 3 of 10, of levy in 4 to 5 of 10.

## Q1. Is the diagnosis right? (my control: take rear ranks away from everyone, on the unit-size branch alone, no other repair)
| 100 fields, six 500 v three 1,000 | branch as it is | branch, no rear ranks for anyone | COMPLETE | COMPLETE, no rear ranks |
|---|---|---|---|---|
| spears | 14% | 48% (43-47, both 10) | 43% (200 fields) | 44% (37-47, both 16) |
| levy | 32% | 80% (66-16, both 18) | 58% | pending |
Taking the suspected thing away wholly gives an even spear fight on a tree with none of the other repairs. The support part is confirmed.
Levy need the other two parts as well (without support the small units lead 80%), as the finder said.

## Q2a. Ten 100s against one 1,000
Discipline lost by the count of dead: no effect (identical fields). Rear ranks off: still 65%.
The cut matters: 2 x 500 v 1 x 1,000 = 35% (29-54); 5 x 200 = 46% (42-50); 10 x 100 = 70%.
A unit of 100 is ONE file of two cells. Ruling ED-MB-0101 (Jordan, 20 Nov 2026): "a unit is a minimum of 4 cells" = 200 men. The gate tests a unit the game's own rule forbids.

## NEW FAULT FOUND (not in the finder's report): the bigger single body loses to the smaller
One body of levy against one of 1,000, 120 fields (both ways round), COMPLETE: 1,250 men win 17 and lose 92; 1,750 win 21 and lose 82; 2,000 win 39 and lose 62. Same on the unit-size branch; main is worse (1,500 v 1,000: 1-59 one way round, 49-7 the other).
Traced (C/cellz.py): as soon as an end man of the wider line comes round the narrower line's end,
1. his own blow counts for nothing (his width is measured across the unit's front, not where he looks: 0.0);
2. the whole wide unit's rear-rank backing falls from 2.0 to 1.24, because depth is measured from the foremost struck man of the whole contact;
3. the enemy he came up beside, who is looking at someone else, "strikes him in the flank": he breaks at once.
Cure tried as one rule (tree `own`): each man in contact strikes where he looks, at his own width, backed by the men behind him, each rear man lent once.

## Ten against one: CURED, and not by facing
Q5 trial (tree `line`: a unit faces the enemy line, the mean bearing of each of its men's nearest enemies): ten v one 65% -> 65%, nothing gained; not recommended (it does not conflict with rule 1).
Counted tick by tick over 100 fields (C/agg.py): men, blows, backing, tiredness equal on both sides through tick 11. From the first broken files on, the 1,000's standing men strike weaker: a blow's force reads the AVERAGE spirit of the whole unit, broken men included, while a broken 100 simply leaves its friends untouched. Broken men strike nobody already; counting their fright again on their neighbours' blows is a double count.
Cure (3 lines, `resolution._morale_sigma`): a blow reads the spirit of the men still standing.

## Men who come round but never strike
In "one line one deep against a block of the same men" the line's end men come round the block's ends, turn in to face it, and stand half a pace out of touch for the rest of the fight (4 of 6 strike). A man only ever walks with his unit.
Cure tried (tree `close`, 3 lines in `_node_advance`): in a unit that is fighting, a man who has turned to an enemy near him walks the way he looks. All 6 strike; the line wins 3 of 40 (0 of 40 without; 0 of 100 in COMPLETE). This is Jordan's "cells move to support and engage the surrounding troop".
Tried and thrown away: one breaking rule at every size (unit breaks when half its men stand in broken files): no gain on any grouping.

## Walls (gate: 3,000 spears against 300 levy behind walls)
20 fields each, tree `fin` (all cures) and main; attacker's wins:
| attackers v 300 spears | fin open | fin walls | main open | main walls |
|---|---|---|---|---|
| 300 | 8 | 0 | 3 | 0 |
| 900 | 19 | 2 | 20 | 20 |
| 3,000 | 20 | 12 | 20 | 20 |
Against 300 LEVY the attacker wins 20 of 20 at every size, open or walled, on both trees, losing 0.0 to 0.1 in 100: the levy (Discipline 1) runs at the first touch and the wall gives its courage nothing.
So walls now work; the gate's defender is the wrong man. Rewrite: "300 spears behind walls against 900 and against 3,000 spears". The levy that runs from behind its own wall is a separate fault (walls do not enter the stand roll), for the card that owns walls.

## Q3. The eight untraced test failures
| test | trace | verdict |
|---|---|---|
| one-deep line wins 0 of 100 | end men come round and never step up (`_node_advance`); wide unit loses its backing (`_pair_troops` measures depth from the foremost man) | BUILD FAULT, half cured (see the section on the line one deep: 0 as the test stands it, 9 when centred) |
| a flank detachment does not help | same: the flanker's width was measured across his unit's front | BUILD FAULT, cured |
| charge draws the levy's stand in 0 of 200 | new `stand_sites` applies the rolls without writing the trace event that `stand_cells` wrote | BUILD FAULT (reporting only), cured |
| an enemy off the shoulder counts as front | fixture stands him 12 files away looking past the man he "strikes"; set facing him, it passes. But a real hole beside it: an enemy BEHIND who looked the other way read "front" | STALE TEST + small BUILD FAULT, cured (`_contact_face`: place first) |
| contact at gap 1.08 | fixture sets `cell_facing_vec`, which the field path no longer reads | STALE, passes when the front is set |
| flank contact drains no faster | same; 20 of 20 when the man's own turn is set | STALE |
| the chase ends otherwise | `chase_step` now asks for a move that the resolver commits; follows 4 of 4 ticks when committed | STALE |
| the brace does nothing | horse wins 1 v 2 of 400: nothing left for a brace to improve. Against 400 SPEARMEN the brace plainly works: 200 horse win 10 of 60 braced and 41 unbraced; 400 horse 37 and 53 | GATE AT THE FLOOR: set it against spearmen |

## Q4. No overlap at all inside a unit
Tried twice. (a) zero slack, letting a wheeling block's men pass where their straight paths cut a corner: deepest overlap 0.05, but blocks jam while turning: a flank attack never arrives (4-0, neither 76 of 80). (b) the same, with every man carried by the unit's turn as well as its step (so a ragged block does not shrink as it turns): the flank attack arrives (20-0, neither 20 of 40), but a wheel cut short by a meeting leaves up to 0.09, against 0.10 now. Not worth its lines. Enemies, and friends of different units, never overlap (0.000 to 0.001). Keep 0.1 within one wheeling unit and say so; the overlap test should judge the three kinds apart.

## Q5, corrected. The unit that faces the enemy LINE
Alone it does nothing for ten against one (65% to 65%; that lean was the average-spirit double count, above). But two 500s against one 1,000 still leaned to the 1,000 on every tree (COMPLETE 38%, my cures without it 34% of 340 decided). Cause: the lone 1,000 turned to the line but MARCHED on the middle of one of the two units, so it slid sideways, put its weight on one half and hung its other end round it.
Cure (tree `last`, 5 lines): each man of a unit finds his nearest standing enemy; the unit faces, and marches on, the mean of those bearings, laid off from its own centroid. An order that names one enemy still names him. Facing alone 34%, marching alone 39%, both 45% (151 of 336 decided over 400 fields; the last 200 are fresh seeds picked after the choice: 41%). A real cure in part; a small lean to the whole body is left.
Rule (1) is kept: the front is still the normal at the unit's own centroid. Only the point it is turned toward changes.

## A fault of my own, found by the battle tests and cured
"The grid is nominal": a field moved by a tenth of a step must fight the same. With my cures 17 of 100 did not (two men exactly at the edge of reach, settled by float drift). Three ties given a tolerance and the width rounded to a billionth: 0 of 100 differ.

## Q6. The pincer
The smallest honest rule was "one pool": each striking man is backed by the men behind him, along the way he looks, and a man who stands behind several is shared among them (`ranks_behind`). So men fighting back to back draw on the same middle. No bonus is written anywhere. See the pincer rows of the final table. Not covered: (7) says the penalty grows with the DISTANCE between the points. Here two contacts hurt because they share men; far apart on one long front they do not. True of the words for a block, not for a line.

## Q8. What can go
Delete with this card: `CASCADING_ENABLED`, `MAX_SUB_PHASES`, the truncation counters (`battle_loop`, `massbattle`, and the report field `truncated_troops`), `tests/valoria/test_subphase_truncation_counter.py` (three failing tests of a dead subject), `_pair_engaged_troops` once its four readers are moved, COMPLETE's own half-file patch to `_pair_troops` (already out in my patch), `cell_facing_vec` on the field path (it is written and read by nothing that fights; two tests went stale on it).
Of COMPLETE's parts, the single roll of all blows (ROLL, AFTERMATH) moved no result that anyone measured. It stays because Jordan ordered it and because it makes order of listing harmless.
Not kept: facing the line for ten against one alone, one breaking rule at every size, no overlap at all within a unit. Each was run and thrown away.

## Q7. Waiting friends, and battles out of time
Named battles (8 battles, history and control, 6 seeds each = 96), final version: 43 run out of time, 53 end in a rout (COMPLETE 44, main 16 out of time). Idle sightings 461 (COMPLETE 602 and 738 in its two logs; main 21).
Who stands idle (one seed read man by man): Pharsalus, all of them archers behind friends who are fighting. Zama, 372 of 414 the second and third lines waiting their turn; 42 behind a friend who is running. Agincourt, half behind their own unit's front, half behind a running friend.
So most of it is a reserve standing in reserve, which is history (Zama's third line did). Sending it round would be wrong. What is a fault: men held up by friends who are RUNNING AWAY. A runner should give way. That belongs to GROUND ("a broken unit leaves by whatever way is open"), not here.
Who runs out of time (before the last cure): Golden Spurs 12 of 12, Pharsalus 12 of 12, Zama 12 of 12, Leuctra 5 of 12, Agincourt 5 of 12, Hastings 1. Part of it was men held up by units already wiped out (see below). The rest: heavy foot against heavy foot, or a side with reserves unused. Heavy foot fells about 1 in 100 in a whole fight (see heavy row). That is ARMS (heavy arms scarcely hurt heavy armour, WAR-078). Until then a time-out is a drawn day: not this card's fault, but it is what a player will see most often.
Not cured by cells moving to support: with my cure for that in, idle and time-outs barely move.

## Q9. The plan
EVEN SIDES (#944) is superseded. The unit-size branch already holds its commits; its order of pushing is replaced by the meeting of bodies (`_meet`), its "the broken shake nobody" and its probe stay. Close #944 when this lands. UNIT SIZE becomes the card below. FRONT and RANKS shrink as listed after it.

### UNIT SIZE · track: battle · M  (replaces EVEN SIDES and UNIT SIZE)
- **Notice.** Both sides move, meet, strike and lose men at the same moment, whichever is named first. The same men in
  more or fewer units are near even. A man strikes the enemy he looks at, backed by the men behind him; those men are one
  pool, so a unit struck on two sides has fewer behind each front, and struck front and rear it goes first. Men who come
  round an enemy's end turn in and step up to him. A unit faces, and marches on, the enemy line and not one unit in it.
  A bigger body beats a smaller one, more surely the bigger it is.
- **Run.** `patches/FINAL_on_unit_size_branch.patch`, already read: grouping (ten, five and two against one; six against three)
  for spears, levy and heavy foot, 100 to 200 fields, both ways round; one body of 1,000 against 1,100 to 3,000; one enemy
  in front, one on the flank, one on each end, front and rear; the mixed army against itself with the armies handed over
  both ways on the same dice (identical); foot with horse against foot; BENCH's eight battles. **Control:** `main`, and the
  unit-size branch with nobody's rear ranks counted (six against three goes from 14 to 48 in 100, which shows the cause).
- **The bar.** The table of the old card stands, with four gates rewritten:
  1. Grouping, 35 to 65 in 100, judged on units of 200 men and up (ED-MB-0101: a unit is at least four cells). Ten 100s
     are read and reported, not judged.
  2. Numbers: at five to four the smaller side wins at least 1 in 10, at three to two sometimes; at two to one the larger
     wins at least 9 in 10 when men, order and ground are equal, and the smaller side wins when its men are plainly better
     (2,000 spears against 4,000 levy) or it holds a wall.
  3. Walls: 300 SPEARS behind walls. 900 spears beat them less often than in the open, 3,000 usually. Not levy.
  4. The brace: against spearmen and not pikes, which horse never beats in front, braced or not.
- **Owns.** Under `modules/mass_battle/`: `battle_loop.py::run_battle`, `::_face_point`, `::chase_step`;
  `hierarchy/units.py::_node_advance`, `::resolve_toi_and_commit`, `::_meet`, `::close_ranks`, `::turn_to_face_aggressors`;
  `core/contact.py::_cell_widths`; `core/exchange.py::ranks_behind`; `core/contact_draw.py::_side_rolls`; `geometry.py::looks_at`;
  `orchestration.py::_cell_shares`, `::_cell_arcs`, `::_contact_face`, `::stand_sites`, `::resolve_feigned_retreat`; `core/contact.py::_find_contacts_standoff` with
  `Unit.present`; `core/volley.py::volley_z` (an arrow's die is named for the army that shoots); `resolution.py::_morale_sigma`. Deletes `CASCADING_ENABLED`,
  `MAX_SUB_PHASES`, the truncation counters and their test.
- **Before it lands.** The feigned flight mended, or its order withdrawn. Main merged in. The stale fixtures set as the build reads a unit (its front, a man's turn, a move that
  is committed): the list and working copies are in the critic's `fixtures.py`. The four gates rewritten. Every other
  failure of the battle tests traced to a line or held back by name.
- **Waits for.** BENCH.
- **Wrong if.** Any grouping of units of 200 or more leaves 35 to 65 on fresh dice; a bigger body of the same men loses to a smaller; a side breaks that has lost under 1 in 100 while its enemy lost over 30; the same
  battle handed over the other way round differs in anything; a field moved by a tenth of a step fights differently;
  or two enemies, or friends of two units, stand in one another.
- **Rests on.** Jordan's words of 27 December; ED-MB-0167, 0031, 0018, 0101.
- **Rows.** `WAR-007`, `WAR-008`, `WAR-015`, `WAR-044`, `WAR-103`, `WAR-104`, `WAR-109`, `MBS-1`, and from FRONT `WAR-047`, `WAR-123`, from RANKS
  `WAR-046`, `WAR-050`, `WAR-052`. **Moves:** yes, every stored battle.

FRONT keeps: the horse reaching the Roman rear at Cannae (still 0 of 6), word of an attack running through a unit (today each man turns when an enemy is
near him), giving ground slower than a pursuer and keeping its shape, the wheel's price and the leaping ends of wide lines (`WAR-025`, `026`, `048`, `076`, `117`, `MBS-4`). Its "touching its corner is not a flank attack" is done.
RANKS keeps: relief between units, broken men's places and spirit in closing ranks, the shock of being surrounded, tiredness, roles, the killing figure (`WAR-045`, `049`, `051`, `093`, `110`, `111`). Its two-sided attack and idle ends are done.
GROUND gains: a man running away gives way to friends; walls steady the men behind them.
ARMS should come before RANKS and as soon as it can: until heavy foot can hurt heavy foot, half the named battles end at dusk.

## The line one deep, and which of my two versions
"One deep line against a block" wins between 0 and 10 in 100 on every version of my cures, and which one is decided by half a step of where it stands: `rec` (without the facing of the line) 5 as the test sets it, 1 when centred; `last` 0 as the test sets it, 9 when centred. The gate ("wins at least one of 100") sits on the floor and reads noise. What did change is solid: it loses 14 to 16 in 100 and costs the block 7 to 8, where in COMPLETE it lost 20 and cost 5. Rewrite: the line usually loses, and costs the block at least a third of what it loses itself. (AS WRITTEN IT STILL FAILS on the recommended version.)
I recommend `last` over `rec`: `rec` fails two 500s against one 1,000 (34%), and a unit that slides sideways onto half of what faces it is plainly wrong to the eye.

## A fault nobody had reported: men fight the empty places of the dead
Found by asking whether the smaller side can ever win at two to one with better men. 4,000 levy against 2,000 spearmen: the levy "won" 57 of 60, having lost 50 in 100 to the spears' 0.1 (COMPLETE the same; the unit-size branch and main not, since there the levy army routs at once).
Traced tick by tick: the spears wipe out the two levy units in front of them by tick 6. Those units, with no man left, stay in the lists of contacts. Twenty front blocks of spears stand halted, "fighting" nobody for twelve ticks, tire by 6 in 100 a tick, and at tick 18 the tired-men roll breaks 2,000 unhurt spearmen.
Three cures tried, on the eight named battles as well:
| what counts as nobody | battles out of time (of 96) | idle | living enemies standing in one another |
|---|---|---|---|
| nothing (as built, with my other cures) | 47 | 560 | 0 |
| a unit with less than one man left (`fine`, KEPT, 9 lines) | 43 | 461 | 0 (5 sightings, all of units with a fraction of a man) |
| a file with less than one man left | 40 | 457 | 105 |
| every emptied place | 29 | 416 | 705 |
The last ends far more battles, but emptied places are filled again from behind and then living men stand inside one another, against the ruling. Kept: the first. After it the spears win 16 of 16 against the 4,000 levy. The rest of the gain waits for a filling rule that looks whether an enemy stands there (RANKS, WAR-045).
LEFT OVER, not cured: the same shape with men still in it. Routed levy who do not run stay in contact, the victors tire on them, and 2,000 heavy foot who lost 0.7 in 100 collapse before 4,000 levy who lost 40. The broken must leave (GROUND) and the tiring figure must be fitted (RANKS). The winner losing far more than the loser is a check worth adding to the grouping table.

## Who is named first (EVEN SIDES), proved for a mixed army
The finder had proved it for five foot battles only. Mixed army of 5,200 against itself, same dice by owner, handed over both ways: identical to the last man in 8 of 8 (and 10 of 10 for levy six against three), once the arrows' dice also belong to the army that shoots. In the code as built an archer's die is keyed "A" or "B" by the list (`core/volley.py::volley_z`), so the two hand-overs draw different arrows: chance, not a lean, but "the same answer both ways" is not literally true with archers until that key names the army.

## The feigned flight no longer works
On the unit-size branch and everything built on it, 126 of 126 feints are "real" flights; none deceives anyone. The feint is only asked about once the whole side has routed, and an army now routs only when most of its files are truly broken, so the bait always is. Dropping the check on the `routed` flag cures 2 of 126 (tried): not the cause. The feint must be settled when the bait turns, not at the end. A player who orders it only loses men. Fault of the branch, not of COMPLETE. Mend it, or take the order away until it is mended.

## A small lean against the attacker's side of the field, where there is horse
Not the order of naming (that is identical). Mixed army against itself, wins by side of the field, attacker first: 27-45, then 36-43 on fresh dice. Horse against itself 72-94 over 1,600 fields. Together 43 in 100 of 317 decided, more than chance likely explains (about 1 in 100). COMPLETE and the branch lean the same way with horse (82-107; the branch 85-119 over 1,600). Foot alone does not lean (788-751 over the foot rows). NOT TRACED.

## The battle tests on the recommended version: 245 pass, 24 fail (COMPLETE also 24; the unit-size branch 15)
Cured: the flank detachment, the levy's stand. New: `test_fixed_by_other...` (same stale fixture as its neighbour: it turns a unit about by its old field; passes when the front is set) and `test_a_second_weapon...` (0.320 against 0.322 lost at the side: level, not better; fails on the branch too).
- STALE, proved by a corrected fixture (`patches/fixtures_as_the_build_reads_a_unit.py`, 7 of 7 pass): contact at the touch; both fixer tests; struck on both flanks; the struck arc; flank contact tires faster; the chase.
- STALE by what they name, not re-run: `_separate_bodies`, `_node_facing` (both gone); three tests of the cascade (dead subject, delete); the line's middle and the two units that "began within 1" (units now stand shoulder to shoulder). The overlap test needs three measures (own unit 0.10, friends 0.001, enemies 0) and must skip units with nobody left in them.
- GATES at the floor or wrong man: one-deep line, two to one, walls, brace.
- CHANCE: horse against itself 13 to 30 on the test's one set of dice; 72 to 94 over 1,600 fields (43%), 82 to 107 on COMPLETE. A small lean against the attacker is not excluded.
- STILL A FAULT: feigned flight (above). Relief: the van of the test enters at a tenth of its strength and breaks of tiredness before it can be relieved; whether that is the test or the tired-men rule I did not settle. Light foot sent round a side strikes the CORNER of the block and not its side (0 of 40 fields read as flanked on every tree): FRONT.
