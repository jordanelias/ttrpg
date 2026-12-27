# Mass battle: stress test and historical cases

## Status: PROPOSED (2026-12-26, lane MB). A test plan and, in section 6, its results. Reference only: it resolves nothing at runtime. The two count fixes it reports (6.4) ship with it.

## 0. The request (Jordan, 2026-12-26)

> Please stress test mass battle across many scenarios while ensuring robust army unit and troop counts. Diagram every tick for visual analysis, and transcribe within each diagram what changed for provenance. Use historical battle analyses as case studies to simulate and test. Use Opus as required, and plan how to execute this properly

Added by Jordan the same day, while the run was under way (before any case or combined-arms army was fought):

> refer to diagrams from actual military conflicts, from war board games and from total war videogames for references on how to compose army

So every historical order of battle cites its battle diagrams, board-game set-ups and Total War counterparts, and
the combined-arms stress armies are sourced templates (`cases/compositions.json`), not a mix chosen by the author.
Where a game and the history differ, the history is followed and the difference noted.

What changes in `engine/season/`: nothing.

## 1. What is under test

`modules/mass_battle/` as merged on `main`, entered through `massbattle.resolve_field`, the one path the season
reaches. The baseline commit is stamped on every diagram.

The measured tree rolls each cell in contact on its own (`ED-MB-0167`, built 2026-12-26 in
`core/contact_draw.py`; the ledger row still reads `open`).

## 2. Rules fixed before anything runs

1. **Expectations first.** Each historical case states what history says should happen, with its source, as
   machine-checkable predicates in `systems/mass_battle/sim/cases/`, committed before that case is fought. A
   failed predicate is a result. Deployments and predicates are not tuned afterwards; a set-up error that is
   found and corrected is listed in section 6 with the old and new values.
2. **Every case has a control arm** that differs in the one thing the case is about (Cannae with the wings never
   released). A predicate that passes in the control too shows nothing.
3. **Rates need seeds.** A predicate is read over at least 20 seeded fields per arm. One field is an illustration.
4. **Counts are checked on every tick of every run**, diagrammed or not.
5. **No engine change for fit or balance.** A defect that breaks a troop or unit count is fixed, with a test that
   fails without the fix, because robust counts are the request. Everything else is reported.

6. **How a predicate is scored** (set after the case author attacked the first draft, before any case was fought).
   *Holds*: the history arm meets it (`usually`: at least 80% of fields; `rarely`: at most 20%), printed with its
   Wilson 95% interval. *Discriminates*: it holds and the control arm does not meet it; only these say anything
   about the case's cause. A predicate marked `order_check` tests that a standing order was carried out and counts
   for neither. `struck_on` uses the engine's own reading of the arc a unit is struck on
   (`orchestration._arc_of`). `gives_ground` follows the cells alive in both of two frames, so losses at the front
   do not read as a retreat.
7. **Limits known in advance.** One tenth scale leaves many units 1 to 4 cells. `wins` needs the enemy routed or
   conceded, so a field that runs out of bouts passes any "rarely wins". `breaks_before` passes when the second
   unit never breaks. `loss_ratio_at_least` compares shares of each army, not men. "Usually" asks a model to
   reproduce events that happened once. The case author had seen the earlier Cannae probe and knows the engine's
   rules, so the cases are not blind.

## 3. The count ledger (checked on every tick)

| id | invariant |
|---|---|
| C1 | at deployment, each unit holds the troops its order of battle names, and the army their sum |
| C2 | an army's `hp` equals the sum of its units' cell troops |
| C3 | the fall in an army's `hp` over a tick equals the losses attributed to it that tick (melee, volley, pursuit) |
| C4 | no unit gains men; no cell is negative |
| C5 | no cell holds more than its troop type's cap |
| C6 | the number and names of units never change |
| C7 | a unit with no men is routed; a routed flag is cleared only by a rally |
| C8 | the returned outcome agrees with the final state: each share is `hp / hp_max`; each part's `fight_loss` and `pursuit_loss` lie in [0, 1]; captured never exceeds pursuit losses |
| C9 | the same seed gives the same outcome and the same per-tick state, across processes and hash seeds |
| C10 | every cell lies on the field; no cell moves farther in a tick than its pace allows; opposing cells do not interpenetrate at tick's end |

## 4. Scenarios

**Stress (synthetic).**

- Size ladder: mirrored armies at about 200, 1,000, 5,000, 20,000, 50,000 and 100,000 a side.
- Boundaries: each side of the cell floor, the unit rout floor, the four-cell minimum, the unit ceiling and the
  unit cap; fractional headcounts; a one-man unit; an empty side.
- Asymmetry: 3 to 1, 10 to 1, 100 to 1.
- Every troop type against heavy infantry, both seats; mirrored fields with seats swapped.
- Terrain: open, uphill, river crossing, walls.
- Long fields (many bouts), pursuit, rally, capture, missile exhaustion.
- The headcount path (no order of battle), which is what the season runs today.

**Historical.** Cannae (216 BC), Agincourt (1415), Hastings (1066), Zama (202 BC), Pharsalus (48 BC), the Golden
Spurs (1302), Leuctra (371 BC) and Carrhae (53 BC), at one tenth of the sources' numbers, with Cannae also at
full strength. A case is dropped, and said so, if the engine's vocabulary cannot express its deployment.

## 5. Execution

| step | who | output |
|---|---|---|
| 1. Cases and predicates, from sources | one Opus researcher, which does not run the engine | case files and a source note |
| 2. Recorder, ledger, diagrams | main session | tools under `systems/mass_battle/sim/` |
| 3. Stress matrix | main session | ledger violations and anomalies |
| 4. Historical cases, arms and seeds | main session | predicate rates |
| 5. Visual review | Sonnet readers over contact sheets; main session | observations, each naming a tick |
| 6. One adversarial pass | Opus critic over the findings, not over my reasoning | findings that survive |

**Diagrams.** Every tick of one seeded field of each historical arm and each stress scenario. Each frame carries
the map (cells with strength, facing, contacts, broken units), a per-unit table, and the transcript of what
changed since the frame before, each line naming the event or state it came from. Seed sweeps are not drawn; a run
that violates the ledger is. Frames are derived output: they are regenerated by the tools, not committed.

**Looking at them.** The ledger and the anomaly detectors read every tick. Eyes (a model's) read contact sheets
of the historical cases and the ticks the detectors flag, not every frame of every stress run.

## 6. Results

### 6.1 Verdict

Troop and unit counts held on every tick after two defects were fixed. As a model of the nine battles the
module does badly: the history arm meets 13 of 64 scored predicates (one of the 13 an effect of the set-up, 6.6),
and only 2 of them (both at Hastings) fail when the battle's cause is taken out. Units mostly break having lost
almost nothing.

### 6.2 What was run

- 889 synthetic fields (terrain, sourced army templates, sizes from the floor to 100,000 a side, matchups,
  orders, headcount mode, boundaries) and 360 historical fields (nine cases, two arms, 20 seeds each).
- The count ledger ran on every tick of every field. A diagram and a sourced change transcript were written for
  every tick of seed 1 in each arm and of each seed that broke a ledger rule.
- The same field gives the same per-tick digest under four `PYTHONHASHSEED` values, and recording changes no
  outcome.

### 6.3 What held

- No unit gained men, went below zero, or disagreed with the army's total; no cell did. Order-of-battle limits
  (10,000 men to a unit, one man a side) refuse with a named reason; up to 11 units are accepted.
- One exception to "state agrees with counts", with no effect on any outcome seen: after the rally at the end of
  a bout, a unit of 0 men can read as not routed. 18 historical fields and 1 synthetic; all historical instances
  were checked to be at that step. Left as it is.
- A twelfth unit raises `ValueError` rather than returning a typed refusal.

### 6.4 Count defects, fixed

Both are in `modules/mass_battle/battle_loop.py`; each has a test in `tests/valoria/test_mass_battle_overkill.py`
that fails without the fix.

1. Two volleys on one unit in a tick, or a chase and then a volley, charged the army's total for men the unit no
   longer had.
2. Melee charged the army more than the struck front held.

The army is now charged only what its cells gave. Of 42 synthetic fields compared with the code before the fix,
32 are identical tick for tick and the 10 that differ are the ones whose counts broke.

### 6.5 Findings not fixed, worst first

1. **Units break with almost no casualties.** In the eight one-tenth-scale history arms, leaving out the six
   units deployed below the 80-man floor (6.6), there were 1,109 unit breaks and 58% of the units had lost under 1%.
   - 612 were the unit's own failed stand roll: median loss 0.2%, 412 of them under 1%. The one stand roll for a
     unit is already recorded as a stand-in (`2026-12-26-mb-cells-as-a-network.md`, section 3, stand-in 2); this
     half is its measured consequence.
   - 328 came with the whole army routing that tick, and 169 from morale, discipline or a break-point.
   - At full strength, Carthage's 50,000 at Cannae (seed 1) rout on tick 5 having lost 46 men; 100,000 a side
     ends on tick 4 with about 38 lost.
2. **The historical winner usually loses or nothing is decided** (table below). See 6.6 for how much of that is
   the cases' own limits.
3. **Small forces rout unfought.** An army under 100 men routs on tick 2 with no contact. A hand-given order of
   battle may split 200 men into seven units of 25 to 40: it is accepted and routs at tick 2 untouched, 20 of
   20 seeds. The 80-man unit floor is designed; accepting units under it is what surprises.
4. **A `tick:N` standing order with N above 18 never fires.** The order is accepted; the tick count restarts
   each bout (`core/contact.py`, `check_orders`).
5. **`pursue: false` does not stop the pursuit at the end of a bout** (`orchestration.rout_exits` reads
   `may_pursue` only).
6. **The ends of wide lines jump.** The headcount body, pace 1 cell, is moved up to 11.5 cells in a tick as a
   66-cell line turns. `ED-MB-0166` A2a already rules that no man moves faster than his unit; `_node_advance` still turns
   by a share of the remaining angle, so that ruling is not built. One routed slinger cell moved 19.3 cells in a
   tick on the 20,000-a-side field; not traced.
7. **Cost.** One field takes about 40 s unrecorded at 70,400 against 50,000, and about 30 s at 20,000 a side
   synthetic.
8. Seen and not investigated: units standing idle while friends fight (mostly missile units at Hastings and the
   Golden Spurs; Caesar's lines in a few Pharsalus fields);
   three overlaps of opposing cells at 100,000 a side; `test_persubunit_stress.py` fails two checks and
   `mirror_probe.py` exits 1; `walkthrough.py` (`KeyError: 'pool'`) and `stress.py` (`ModuleNotFoundError`) in
   `systems/mass_battle/sim/` do not run.

### 6.6 The historical cases

History arm, 20 seeds, final code. "Holds" and "discriminates" as section 2 item 6 defines them.

| case | historical winner | what happened here | holds / scored | discriminate |
|---|---|---|---|---|
| Cannae, one tenth | Carthage | Carthage routs 17 of 20 | 2 / 7 | 0 |
| Cannae, full | Carthage | Carthage routs 17 of 20 | 1 / 7 | 0 |
| Zama | Rome | Carthage routs 15 of 20 | 1 / 7 | 0 |
| Leuctra | Boeotia | Boeotia routs 19 of 20 | 1 / 8 | 0 |
| Pharsalus | Caesar | undecided when the bouts run out, 19 of 20 | 0 / 6 | 0 |
| Carrhae | Parthia | Parthia routs 20 of 20 | 0 / 8 | 0 |
| Hastings | Normandy | England routs 18 of 20 | 4 / 6 | 2 |
| Agincourt | England | England routs 20 of 20 | 2 / 8 | 0 |
| Golden Spurs | Flanders | Flanders routs 13 of 20, else undecided | 2 / 7 | 0 |

The two that discriminate are Hastings P1 (Normandy wins 0.90 when the English wings may leave the wall to
pursue, 0.10 when they may not) and P5 (the English line is struck on a flank or rear: 0.85 against 0.00).

**Set-up effect, disclosed and not retuned (section 2 item 1).** Six units were deployed below the 80-man floor and
rout on tick 1 untouched in every field: Agincourt `horse_l` and `horse_r` (50 each), the Golden Spurs `renesse`
and `ypres` (50 each) and the French `rearguard` (70), and Leuctra `theban_horse` (70). Agincourt P2 (the horse
fails before the van, 1.00 in both arms), one of the 13 that hold, is produced by the floor alone. The Flemish
reserve that should plug the breach at the Golden Spurs, and the Theban horse, never take part.

A miss does not by itself convict the module. Each case file lists what it cannot express, and some of it is the
battle's main cause: at Agincourt the mud, the stakes and the narrowing field do nothing here
(`forest_broken` applies nothing); Cannae's crescent and Hasdrubal's ride round the rear cannot be ordered;
Carrhae's feigned flight and arrow resupply are missing. Within what could be expressed, taking the cause out
rarely changes who wins or turns a failed predicate into a held one. Several rates do move:

| predicate | history | control |
|---|---|---|
| Pharsalus P4 and P5 | 0.00 | 0.95 |
| Leuctra P2 | 0.00 | 0.60 |
| Agincourt P6 | 0.70 | 0.00 |
| Carrhae P3 | 0.55 | 0.05 |
| Carrhae P6 | 0.60 | 0.15 |

At Pharsalus the control meets two predicates that the history arm fails.

Ordered retreats seldom show. Cannae P2 (the centre gives 3 cells) is met in 4 of 20 fields at one tenth and none
at full size; in seed 1 the centre gives a little over 2 and breaks on contact. Hastings P2 and Pharsalus P2 are
met in none. The Bretons' order fires at 15% lost, which for 110 men is only about 13 men above the floor: in the
history field traced they break first, in the control field traced the order fires while they still stand.

### 6.7 Departures from the plan, and limits

- Long steps and overlaps are reported as anomalies, not ledger violations; no bound for them was ever ruled.
- The separate visual-reading pass over the diagrams was not run. I read contact sheets for Cannae (both sizes),
  Carrhae and Pharsalus, not every frame.
- A recorder fault found late (ordered retreats were not labelled "giving ground") was fixed and the affected
  frames redrawn; no number depended on it.
- The diagrams' provenance footer carries the commit they were drawn at, not the final one.
- Sources: Hastings, Agincourt and the Golden Spurs are the thinnest; some published battle diagrams were read
  only as their text; no usable Total War unit roster with sizes was found for more than the retinue template.
- The break shares in 6.5 item 1 are from the eight tenth-scale cases, which have small units; its two
  large-army figures are one field each.

### 6.8 A third arm: the per-cell standing build (added after the runs above)

`ED-MB-0167` rules that each cell rolls its own standing; 6.5 item 1 should have said so. The build of it
(`ED-MB-0168`) is not on `main`. The eight one-tenth cases were run again on `claude/mb-standing` at `2ae70355`,
20 seeds an arm, with 6.4's count fix applied to a local copy and not committed. Without the fix that branch's
army totals go wrong in many frames. It also lacks later `main` work (`ED-MB-0170`, among others), so not all of
the difference is the standing rule.

| history arms, eight cases | this branch | per-cell standing |
|---|---|---|
| predicates held | 12 of 57 | 15 of 57 |
| discriminating | 2 | 0 |
| unit breaks having lost under 1% | 58% of 1,109 | 42% of 1,045 |
| breaks by the unit's own failed stand roll | 612 | 188 |
| cases whose fields run longer | | 7 of 8 (Zama 10 to 72 ticks) |

The historical winner does no better. Carthage, Boeotia, Parthia and England still lose as they did at Cannae,
Leuctra, Carrhae and Agincourt. Hastings turns over (Normandy now routs 16 of 20) and so does Zama (Rome routs 10,
Carthage 2, 8 undecided). Pharsalus and the Golden Spurs run out of bouts in all 20 fields; at the Golden Spurs the French contingents now
break and lose over four times as heavily, meeting 6 of 7 predicates, but the Flemish never win the field.
