# COMPLETE

**Not ready to land: it cures most of the faults and fails some gates.** COMPLETE = the unit-size branch's breaking rule + the four-stage tick + the full facing trial +
rear ranks counted once + each file refilled from its own rear + two small cures below (a chase is a move like any other; a unit held up behind
fighting friends goes round them). My own aim change is dropped. Patch: `patches/COMPLETE_on_unit_size_branch.patch`, **342 lines added, 433 deleted**.
The gates ran on the copy just before dead code was removed (`C2/`); the two give identical results on 6 battles.
No trial switches are left in it. Nothing was tuned to pass.

100 fields a row unless marked; heavy rows, 2:1 and horse 80. Wins first - second (both broke; none = time ran out). Four ways round, fresh seeds each way.

| gate | main | branch | COMPLETE | passes? |
|---|---|---|---|---|
| spears 6x500 v 3x1000 | 87-11 (2) 89% | 11-66 (23) 14% | 25-46 (29); other seeds 34-32 (34). Together 43% | yes; the first run alone sat on the edge |
| levy 6 v 3 | 100-0 100% | 28-59 (13) 32% | 37-27 (36) 58% | yes |
| heavy 6 v 3 | 60-10 (10) 86% | 20-53 (7) 27% | 37-36 (7) 51% | yes |
| spears 10x100 v 1x1000 | 91-9 91% | 74-21 (5) 78% | 61-33 (6); other seeds 72-25 (3). Together **70%** | **NO** |
| spears 3 v 3, place A-B; listed first-second | 25-39; 37-27 (36) | 36-31; 33-34 (33) | 39-40; 45-34 (21) | yes |
| heavy 3 v 3, place; list | none decided | 39-31; 36-34 (10) | 39-37; 29-47 (4) | yes (38%, near the edge) |
| mixed v itself, place; list | 51-44; **35-60** (5) | 54-45; 51-48 (1) | 34-51; 42-43 (15); 60 more fields 25-23; 24-24 (12) | yes |
| 2:1 spears | 69-10 (1) | 80-0 | 80-0 | yes |
| 2:1 heavy | 75-3 (2) | 80-0 | 70-0 (none 10) | yes |
| heavy + 600 horse v heavy | 34-31 (14, none 1) | 60-17 (3) | 52-20 (7, none 1) | yes |
| decided, all rows above but the extra seeds | 749 of 900 (83%) | 805 of 900 (89%) | 764 of 900 (85%) | - |
| ran out of time, same rows | 81 of 900 | 0 | 11 of 900 | yes |
| loser's loss in 100: spears / levy / heavy (6 v 3) | 0.6 / 2.3 / 0.1 | 6.8 / 11.6 / 0.3 | 15.4 / 14.6 / 1.4 | spears, levy yes; **heavy NO** |
| partition test, 6 checks | not re-run (grouping rows failed before) | 4 fail, both grouping rows among them | 4 fail, grouping rows pass | **NO** |
| battle test files, 269 tests | not run | 15 fail | **24 fail** | **NO** |
| bench marks of 60 (8 of 9 cases, 6 fields an arm; full Cannae not run) | 13 | 18 | 22 | better |
| bench: overlaps; long steps; standing-rule breaks | 0; 67; 3 | 0; 211; 5 | 0; 96; 7 | the 7 not looked into |
| seconds a battle, mean of the rows | 0.87 | 1.14 | 0.82 | yes |

With the live shared dice COMPLETE gives spears 37-36 (27) and levy 27-39 (34).

**Where the attack comes from** (1,600 spears on 1,600 standing; 80 fields; "ticks" and losses are for fields where only the defender broke):

| | main | branch | COMPLETE | COMPLETE: ticks from first touch; he lost, they lost, in 100 |
|---|---|---|---|---|
| one body in front | 11-32 (none 33) | 16-55 | 19-53 | 31.5; 12.3, 11.8 |
| three bodies in front | 75-5 | 46-26 | 15-55 | 33.9; 12.6, 12.6 |
| one flank | 62-17 | 56-10 (none 10) | **41-8 (none 31)** | 27.1; 8.5, 4.2 |
| pincer | 79-1 | 70-7 | 73-5 (none 2) | 25.0; 12.9, 3.4 |
| rear | 80-0 | 80-0 | 80-0 | 21.2; 23.9, 1.1 |

**Pincer against one flank.** They now differ, but in men and certainty and hardly in time. A pincer breaks him in 73 of 80 fields and one flank in 41;
where he does break it takes about the same time (25 ticks against 27), but he has lost half as much again (12.9 in 100 against 8.5), and loses men faster
(0.52 in 100 a tick against 0.31). The reason that fits the readings is that a pincer keeps three sides of him in contact at once and one flank only two.
I did not test the split of support by itself. On main the gap was not there to see: 12.1 ticks against 10.6, and 2.7 lost against 1.8, because a
flank touch ended the fight at once. Heavy foot show it in certainty alone: 34-2 against 15-0 of 80, at under 1 man in 100 lost either way.
**What still falls short of the director's point:** a blow from the rear with the front held costs him most of all (23.9), as opposite contacts should, but
two opposite flanks do not break him sooner than one. A flank attack also became LESS sure when files began to refill from their own rear: without that repair
one flank gives 30-4 (none 6) of 40, but levy six against three goes back to 17%.

**The gate that fails: 10x100 v 1x1000.** Switching off unit loss points, column loss points, morale pull, side blows or going round changes nothing (77 to 79% on
60 fields, against 79% with all on). With my old aim in place of the facing trial it is 61% on the same seeds. Read tick by tick in one field (so a lead, not a proof): the wide unit turns its whole front toward the one
small unit it has picked as target, though a full enemy line stands square before it. It comes in about 4 degrees askew, one end late. Likely cure, NOT TRIED: a unit
turns to the enemy line before it, not to one unit in it.

**Twelve list reversals, two mixed battles, two seeds each.** With `ident.py` as first written, reversing the armies or the units changed men and morale from tick 2: the dice
of SHOOTING are named by place in the list. With those dice named by unit too (`ident2.py`), the first battle is identical in all twelve and the second in ten.
In the other two (units, panic), one seed of two differs in the stored morale of four cells of units already routed; the winner is the same. Cause not found; my one guess
(panic rolled unit by unit) was tried and is not it. Three of the twelve (the two pushes, the depth levels) have nothing left to reverse.
**COMPLETE does not itself contain the naming of dice.** Until the live code names each die by army and unit, not list place, swapping the lists still swaps some luck. It is fair on
average but not identical.

**The two costs**
1. *Enemy overlaps* (126 sightings before the cure). Every one first appears in `chase_step`, which moved runner and chaser straight across the field outside the tick's
   collisions. Cure: the chase asks for its move like any march. Overlaps: 0. Two chasers on one runner also no longer carry it twice as far.
2. *Friends who wait for ever* (738 sightings, 44 of 96 bench battles timed out, before either cure). Cause: a unit holds its own file, so behind a fighting friend it can never move. Cure: it
   goes round the nearer end, then makes for its enemy. With both cures: 602 sightings, 44 timed out; main has 21 and 16, the branch 76 and 27. **Only partly cured.** What still blocks them, counted
   in a second run of six cases: a friend waiting, a friend fighting, the unit's own cells, routed men. The largest groups are bows and crossbows (Pharsalus, Golden Spurs), which I left alone on purpose. The chase cure alone raised timed-out battles to 55; going round brought them back to 44.

**The tests.** I ran the 28 battle test files (269 tests) on the branch and on COMPLETE, not the whole suite. Eleven fail on both, 4 only on the branch (both grouping rows,
the field shifted by a fraction, the second weapon), 13 only on COMPLETE. Of those 13, five read code this patch removes (the mutation control, the visible-cells fallback, three truncation
tests) and need rewriting. **Eight are about behaviour and I have not traced them:** a one-rank line against a block won 0 of 100; a flank detachment did not help (5 routs with it,
5 without); contact does not fire at a gap of 1.08 where the test wants it; an enemy off the shoulder counts as in front; a flank contact does not drain faster than
a frontal one; a braced pike does no better than an unbraced one (1 v 1); a chase ends otherwise than the test asks; a charge drew the levy's stand test in 0 of 200 fields.
Some may be fixtures that set facing the old way, some may be real; nobody should land this before they are read. In the partition test the certain results (2:1 won 100 of 100; 3,000 spears against
300 walled levy won 100 of 100) fail on the branch too.

**A fault of mine: a unit's own ranks overlap by a tenth of a body.** The collision step lets cells of one unit stand 0.9 apart (`_SAME_UNIT_SLACK`), against the ruling that
troops cannot overlap. The branch does not (0.001, rounding). The enemy-overlap count of the bench does not see it. With the allowance at zero the overlap goes (0.001 in all
four test scenarios), spears 6 v 3 read 41-53 (6), 10x100 read 53-31 (1), but 15 of 100 of those ran out of time where none did. NOT put into the patch: it needs the whole gate read again.

**What could be deleted from main if it lands** (some already gone in the patch): `_separate_bodies`, `_pair_toi_scale`, the first-touch loops of `resolve_toi_and_commit`, the push at the end of the tick,
`_cascade_depth_key`, `_merge_cell_damage` and the body of `resolve_engagements_cascading`. Still there and removable next: the 25-line shell of `resolve_engagements_cascading`,
`CASCADING_ENABLED`, `MAX_SUB_PHASES`, the truncation counters in `battle_loop.py`, `massbattle.py` and the season's inputs, and `test_subphase_truncation_counter.py` (174 lines).
`_relax_bodies` and `separate_all_bodies` (95 lines) serve only deployment and the start of a bout.


---

# Are we down a rabbit hole, and what has nobody tried?

## In plain words
Yes, for the six-against-three fault. Every cure since May changed who is served first, when a unit breaks, or how a break spreads. None checked
whether two halves of a line hit as hard as one whole, and they did not.

Three faults hid behind one another:
1. **A front line meeting a front line was read as a flank attack** (main). Units walk at the middle of the enemy unit, so units of different
   width meet about 40 degrees askew, corner to corner. Whole units then break in about 3 ticks with 1 man in 100 dead. That favours many small units.
2. **A wide unit's rear ranks were counted once against each enemy it met.** A 1,000 facing two 500s backed its front with its whole second rank
   twice. That favours few big units. With fault 1 gone (the unit-size branch), this one decides.
3. **Every loss in a unit was charged to its last file.** Men stepped forward across the whole unit, left to right, so one end was hollow however
   the blows fell. Each unit has one such end, so six units had twice as many as three.

The order of the lists and the pushing-apart are a different fault. They decide which PLACE wins a battle of mixed arms, not six against three.
The four-stage tick cures that one, and by itself does nothing for six against three.

"Unit-size branch" below = origin/claude/v19-unit-size (decision A's breaking rule). Nothing here repairs main without it.

## 1. What was tried
Shares are of decided fields for the six (heavy / spears / levy). Rows marked * are earlier sessions' figures, not re-run by me.

| when | cure | what it assumed | what it gave |
|---|---|---|---|
| 11 May b8e652f22* | mirrored halt | a coding slip favours side A | equal fight 80-20 to 52-48 |
| 14 May 805f5f2d3* | both read positions before moving; losses together | order of moving | list order harmless until 1 Nov |
| 31 May 538ab4a30* | equal widths never wrap | the wrap | mirror even |
| 1 Nov 6db8fbdd0 (#540)* | push bodies apart pair by pair | overlap | order fault returned |
| 30 Nov 2846ea9dc (#657)* | one stand roll a unit | breaking too weak | six went from 29 of 80 to 56 of 61 |
| Dec 9dd9455b7 (#659)* | live positions; deployment mirrored | stale grid | equal spears all undecided |
| Dec ED-MB-0166, 0169* | one unit's cells do not stop each other; cells face the unit's way | crowding, facing | six still win |
| Dec #944* | push pairs by place; broken shake nobody by envelopment | push order, spread of a break | 88 / 85 / 96 |
| Dec decision A* | cell-by-cell standing, drawn breaking points | unit headcount sets breaking | averaged push 61 / 31 / 46; list order 57 / 22 / 16; port 25 / 22 / 25 |
| Dec* | keep the line | gaps | 18 / 9 / 17, reverted |
| Dec* | higher thresholds, no 80-man floor, no gap, sides by place, strain by share, reserve till the lull | breaking and spread | none held on every gate |
| Dec 4a7ac3e82* | all pushes from one state | push order | list-swap identical; six against three not run then |

**The assumption they share:** the blow itself is fair, so the fault must be in the order, the breaking or the spread. Main hid the truth, because
the false flank ends the fight before blows matter.

**The measurement nobody made:** men lost in the first 5 ticks, before breaks matter (levy, 12 fields, unit-size branch + four-stage tick, units
kept square on):

| | six lose per man the three lose | support behind each front man, six / three |
|---|---|---|
| as it was | 1.45 | 1.95 / 2.93 |
| rear ranks counted once | 0.96 | 1.97 / 1.96 |
| three against three (control) | 0.95 | 1.97 / 1.96 |

## 2. The mechanism
- **Main, spears 6 v 3 (16 fields):** every stand roll was for a flank or rear blow; 74 of 103 broke. Units met about 40 degrees askew.
- **Unit-size branch (16 fields):** halted front cells are overrun by their own rear cells; the push throws some out the far side, through the enemy.
  36 per 1,000 cell-ticks stood past an enemy front rank. The winner had thrown more cells through in 14 of 14 decided fields.
  That looked like the cause and was not: with it at zero (four-stage tick) the three still won 45-11.
- **Switching rules off one at a time (40 fields a kind)** on that tree: no unit loss point, no morale pull: no real change. No panic: spears 2-37,
  levy 4-34, heavy never decided. So breaking and its spread are not the source.
- **All repairs in:** units meet at 0 degrees, no roll for a flank or rear blow, nobody through the line.

## 3. The four-stage tick
Built as asked: WANT (already frozen on main but for ties for nearest enemy), MEET (`_meet`, by time of collision, enemies stop, friends wait),
ROLL (every contact from one state), AFTERMATH (close up, then break).

**What was read after something earlier changed it (main, one list reversed, heavy 6 v 3, 6 seeds, dice held to their owners):**

| reversed | identical | winner changed | what it is |
|---|---|---|---|
| push-apart, in the move | 0 of 6 | 3 | `_relax_bodies` |
| push-apart, end of tick | 0 of 6 | 0 | `separate_all_bodies` |
| armies in the commit | 0 of 6 | 1 | the push again |
| units in the commit | 3 of 6 | 1 | the push again |
| strikes; depth levels | 3 of 6 each | 0 | stand rolls empty morale before later pairs roll; `resolve_engagements_cascading` does roll later levels after earlier ones |
| turning, breaking, panic | 6 of 6 | 0 | already together |

**With the tick: identical under all twelve reversals** (levy 6 v 3, 3 of 3; spears 3 v 3, 2 of 2). Control: the same instrument sees the
differences above on main. This needs `ident.py`, which ties each die to its owner. The live code draws from one shared stream in list order, so
that stream must change too. Without it the shares are the same: spears 20-21, levy 18-17.

**What it is worth.** Mixed army against itself, wins by place A-B:

| tree (all with the three repairs) | place A - B |
|---|---|
| no four-stage tick | 2-34, then 4-18 on other seeds |
| ROLL only, no MEET | 2-28 |
| frozen push (4a7ac3e82) + ROLL, no MEET | 6-25 |
| MEET only, no ROLL | 14-10 |
| both | 26-23, and on MEET-only's seeds 14-10 |

So MEET carries it. Taking ROLL away changed not one result in those 32 fields, though the switch was working (counted: 146 joint readings against
356 separate ones over two fields). ROLL is right in kind and is what makes strikes and levels reverse cleanly; it does not move these outcomes. The frozen push makes list order harmless but leaves the place lean, here.
Without the repairs, main leans 20-20 by place and 14-26 by list, and the unit-size branch 20-15.

- `_relax_bodies` has nothing to do in the tick under MEET. It is skipped there; only the call at deployment is left.
- Overlaps: none between enemies in 6 v 3. In the nine-battle bench 103 sightings of enemy overlap in R_full against 0 on main and the branch.
  Not traced; the chase, which moves bodies outside MEET, is my suspect.
- **Cost: friends who wait can wait for ever.** Bench: 857 sightings of a unit idle while its friends fight, against 21 on main and 76 on the
  branch; 55 battles run out of time against 16 and 27. A rule for stepping round or relieving is needed.

**Both armies breaking.** Already honest: `run_battle` names no winner. Equal spears: 18 of 48 on main, 21 of 48 on the branch, 24 of 60 with
everything in. Most fall on tick 18, the lull at the end of a bout, when breaking is judged for all together.

**Where unit size still enters a roll (listed, not removed):** main's one stand roll for a whole unit; support per front man (the fault above);
panic by share of neighbours; loss points drawn per unit and per column; strain by share of the unit struck; width in the wrap test; crowding by
faces per unit; morale pull between units; discipline check per block of losses; army break by share of men.
Effect measured only for: support (large), unit loss point and morale pull (none).

## 4. The trials
Fields are wins six - wins three (both broke); share of decided for the six. Four ways round, fresh seeds each way. "All five" = unit-size branch +
four-stage tick + rear ranks counted once + files refilled from their own rear + aim at ground. Target 35 to 65.

| trial (all on the unit-size branch unless said) | spears 6 v 3 | levy 6 v 3 | heavy 6 v 3 |
|---|---|---|---|
| main as it is | 51-8 (1) 86 | 60-0 100 | 45-8 (7) 85 |
| main + tick | 58-2 97 | 60-0 100 | 45-8 (7) 85 |
| main + tick + three repairs | 59-0 (1) 100 | 60-0 100 | 60-0 100 |
| branch as it is | 8-40 (12) 17 | 12-41 (7) 23 | 17-41 (2) 29 |
| branch + tick | 11-45 (4) 20 | 5-48 (7) 9 | 43-6 (1, none 10) 88 |
| branch + rear ranks once, only | 21-35 (4) 38 | 36-18 (6) 67 | not run |
| **all five** | **28-35 (37) 44** | **35-32 (33) 52** | **36-56 (8) 39** |
| all five, live shared dice | 20-21 (19) 49 | 18-17 (25) 51 | not run |
| all five less the tick | 14-18 (28) 44 | 18-17 (25) 51 | 17-20 (3) 46 |
| all five, frozen push for MEET | 14-18 (28) 44 | 19-18 (23) 51 | 23-32 (5) 42 |
| all five less rear ranks once | **1-56 (3) 2** | **1-58 (1) 2** | 18-20 (2) 47 |
| all five less refill by file | 21-24 (15) 47 | **12-39 (9) 24** | 16-19 (5) 46 |
| all five less aim | 32-23 (5) 58 | **37-3 (20) 92** | not run |
| last arm: tick + facing + support width | 37-23 (20) 62 | **11-52 (17) 17** | 21-21 (5, none 1) 50 |

The last arm fails levy, with the same sign and size as "all five less refill by file". It has no refill repair; that is the likely reason, not proved.

| other gates | main | branch | all five | last arm |
|---|---|---|---|---|
| spears 3 v 3, place A-B; listed first-second (both) | 10-20; 12-18 (18) | 9-18; 13-14 (21) | 13-23; 22-14 (24) | 18-18; 19-17 (24) |
| heavy 3 v 3, place; list | never decided (48) | 23-19; 23-19 | 25-31; 25-31 | 12-17; 13-16 |
| mixed v itself, place; list | 20-20; 14-26 | 20-15; 15-20 | 26-23; 22-27 (none 7) | 18-12; 15-15 (both 10) |
| 2:1 spears | 23-0 | 24-0 | 60-0 | 24-0 |
| 2:1 heavy | not run | not run | 16-0 | not run |
| 10x70 v 2x350 | 0-48 | 20-26 | 18-40 | 32-14 |
| 10x100 v 1x1000 (same cells) | not run | 43-13 | 29-25 | not run |
| heavy + horse v heavy | 11-15 | 25-6 | 30-17 | 16-8 |
| loser's loss, in 100: spears 3 v 3 | 22.9 | 12.7 | 14.9 | 12.6 |
| loser's loss, in 100: heavy 3 v 3 | - | 1.3 | 1.2 | 1.2 |

Same 1,600 on 1,600, only the direction differs (25 fields; defender broken - attackers broken):

| | front | one flank | pincer | rear |
|---|---|---|---|---|
| main | 23-2 | 21-4 | 25-0 | 25-0 |
| branch | 14-8 | 20-3 | 22-2 | 25-0 |
| all five | 6-15 | 9-3 (13 neither) | 22-0 | 25-0 |
| last arm | 1-21 | 23-0 | 24-1 | 25-0 |

The facing trial makes one flank pay; my small aim change does not do enough. The front row is still not fair: three bodies against one.

**The repository's own grouping test** (`test_mass_battle_partition.py`, 100 fields an arm). Both grouping rows fail on main and on the branch and
**pass with all five**. Still failing with all five: a one-deep line against a block won 0 of 100 (fails on main, passes on the branch), and the
smaller side at 2:1 won 0 of 100 (fails on all three). The walls row could not run in my folder layout for the branch and all five.

**Nine-battle bench** (8 of the 9 run, 6 fields an arm; cannae_full not run). Marks met of 60: main 13, branch 18, all five 16. No real gain or loss; see the idling cost above.

**Ranked**
1. Rear ranks counted once (patch 2; the facing agent found the same fault independently). Without it 2 in 100.
2. Units meet square on: the facing trial in full rather than my aim (patch 4). Carries levy and the flank.
3. Files refilled from their own rear (patch 3). Carries levy; nobody else had it.
4. MEET (patch 1). Cures the place lean; leaves idle units to solve.
5. ROLL and AFTERMATH together. Right in kind; no measured effect on who wins.

**Best next step, NOT RUN:** the last arm plus patch 3. I stopped at one further arm as told.

## 5. Ideas thought of
Tested: four-stage tick; rear ranks once; refill by file; aim at ground; remove panic; remove unit loss point; remove column loss point;
remove morale pull. The removals were on the tick tree only.
Not tested, with the reason: the line marches as one body (removes per-unit steering; the square-on aim gets most of it); contact as shared length of
front rather than cell pairs (larger rewrite); a flank counts only past the end of the adjoining friendly unit (the facing trial covers it);
judge breaking every tick, not at the lull (would cut double breaks; next worth trying); half steps (a control only; MEET removes the need);
solving all pushes together as physics solvers do (from memory, unverified; MEET does it without pushing).

## 6. Is six against three the right test?
Yes, in this form. Six of 500 and three of 1,000 make the same 30 files, two deep, 50 men a cell, under one order. Nothing differs but the lines drawn on the map,
so a lean is a fault. In life smaller units turn, relieve and withdraw better, but that needs orders this test does not give. Where units manoeuvre,
an advantage is right and should not be tuned away.
**10x70 v 2x350 is not the same test:** ten files of 35 men a cell against eight of 44. It mixes grouping with thin cells. Use 10x100 v 1x1000.

## 7. Not checked
- The test suite, apart from the partition file; sieges; the season; terrain; the speed of the tick.
- All five on mounted, pike or missile armies cut into more units.
- Why heavy foot lose about 1 in 100: a separate fault in how hard they hit. Losses of 10 to 20 are met by spears and levy only.
- Where the bench's enemy overlaps come from. How long idle units wait.
- Whether double breaks fall if breaking is judged every tick.
- The last arm on the bench, the partition file, heavy 2:1 and live shared dice.
- Reversal proof covers 5 battles (all five) and 3 (last arm), no mixed army.
