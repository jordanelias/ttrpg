# CHECKS on workplan v16 (definitive), second pass

Run 2026-12-15 on the working tree of branch `claude/v16-workplan-1781500000` (HEAD `cc034b2`; `main` `55a9fc3` plus evidence commits), by `checks.py` over the five written plan files. Every block below is the script's output, verbatim. **The scripts are not in the repository:** they are in the session scratchpad (`/tmp/claude-0/s/289966943522/scratchpad/fable2/`: `base.py`, the v14 text and edge readers; `final_map.py`, the track map and the hand-stated edges; `dag.py`; `where2.py`; `disp.py`; `f2audit.py`, the audit fold; `build2.py` and the `gen_*.py` it calls, which write the plan; `checks.py`). Until the orchestrator copies them beside this file (plan §12 item 10), this file can be re-run only from that folder. The first draft's checks read a range written "B41.02 to B41.12" as its two ends; `base.py::handles_in` now expands it, which is why check 2 counts more edges than the first draft's file did.

Files checked: `2026-12-15-workplan-v16-definitive.md` (725 lines), `2026-12-15-workplan-v16-definitive_part2.md` (450 lines), `2026-12-15-workplan-v16-definitive_part3.md` (389 lines), `2026-12-15-workplan-v16-definitive_part4.md` (553 lines), `2026-12-15-workplan-v16-definitive_part5.md` (258 lines)

## Check 1. Placed handles: count and uniqueness

Method: parse every row table under a `#### track` heading in the plan (and §8's tables); expand handle cells; compare with the track map the graph was computed from

```
handles parsed from the plan      : 429
handles in the track map           : 429
placed more than once in the plan  : NONE
in the map, not in the plan        : NONE
in the plan, not in the map        : NONE
track differs (plan vs map)        : NONE
PR number differs (plan vs map)    : NONE
by track: COUNT 13, R01.era 18, R01.motion 31, R01.readers 11, R02.ch 4, R03.in 4, R04.c1 21, R04.c1g 1, R04.c2 16, R04.c2d 14, R04.c3 28, R04.c3j 22, R04.c4 44, R04.c4w 12, R04.c5 19, R04.c5g 7, R04.c6 32, R04.c7 23, R04.closer 1, R05.del 7, R05.thread 35, R06.ch 11, R07.ch 9, R07.fi 7, R08.in 8, R09.engine 2, R09.kernel 2, R09.mb 6, T0.in 9, T0.mb 3, T0.obs 9
of them v14 census rows            : 341 | rows no v14 batch owns: 88 | HELD: 36
```

What it cannot see: a handle written in prose and not in a row table; B44.08, B47.01 and B45.03 are counted from T0.03's "Absorbs" clause.

## Check 2. Every DEPENDS ON edge and every card-stated edge, classified

Method: whole `DEPENDS ON` line of each scheduled v14 row at 81e389745 (no cut at EXISTS-IN-TREE), plus the edges new rows' cards state; classified under the plan's track and PR assignment

```
  243  same PR
   71  other track, ordered (a path of arrows exists)
   33  same track, earlier PR
   31  read-gate (orders a reading, not a merge)
   13  named on the line but not an order (listed below)
    9  to or from close-time rows (THE COUNT, S-R04's closer)
    1  to or from the closing deletion group (taken at S-R05's close)
  401  edges in all, from 248 rows
UNORDERED or inverted: NONE

edges to or from close-time rows, each with its direction and its decision:
  B41.08[COUNT] needs B41.06[R04.c1]: a close-time row needs a scheduled row: met by construction (THE COUNT and the closer read after every PR)
  B41.09[COUNT] needs B41.03[R04.c1]: a close-time row needs a scheduled row: met by construction (THE COUNT and the closer read after every PR)
  B41.09[COUNT] needs B41.06[R04.c1]: a close-time row needs a scheduled row: met by construction (THE COUNT and the closer read after every PR)
  B41.09[COUNT] needs B41.08[COUNT]: both at close time
  B41.10[COUNT] needs B41.08[COUNT]: both at close time
  B41.13[R04.c1] needs B41.08[COUNT]: NOT AN ORDER: the freeze covers the contract half: `godot_decision.md` section 7 steps 6 and 9, recorded as `ED-GO-0010`, place B41.13 with the contract items and the behaviour pins at THE COUNT
  B41.13[R04.c1] needs B41.09[COUNT]: NOT AN ORDER: the same decision; the `halts` roster B41.09 builds is added under B41.13's own rule (a change to a contract item writes an `ED-GO-` row)
  B41.13[R04.c1] needs B41.10[COUNT]: NOT AN ORDER: the same decision; a behaviour pin re-runs `--build` in its own commit and writes no ledger row
  B41.14[COUNT] needs B41.13[R04.c1]: a close-time row needs a scheduled row: met by construction (THE COUNT and the closer read after every PR)

edges named on a DEPENDS ON line that are not orders (23):
  B19.71 -> B19.67: NOT: a re-run rule, not a dependency
  B22.05 -> B22.16: NOT: its own text: "until then" the term reads false; B22.05 lands first
  B22.05 -> B22.21: NOT: its own text: "until then" the recall arm reads nothing; B22.05 lands first
  B22.05 -> B22.26: NOT: its own text: "until then" the recall arm reads nothing; B22.05 lands first
  B22.29 -> B23.05: NOT: its own text: an absent term, not a blocker
  B22.29 -> B28.08: NOT: ships with the leave clause reading "no leave" until then
  B22.29 -> B28.10: NOT: named as a precedent in the same clause
  B37.19 -> B37.08: NOT: its own text: B37.08 lands after it
  B38.51 -> B38.82: NOT: its own text: B38.82 is built after it
  B38.57 -> B38.59: NOT: named as the user of a deferred row's symbol, not as a dependency
  B41.13 -> B41.08: NOT: the freeze covers the contract half: `godot_decision.md` section 7 steps 6 and 9, recorded as `ED-GO-0010`, place B41.13 with the contract items and the behaviour pins at THE COUNT
  B41.13 -> B41.09: NOT: the same decision; the `halts` roster B41.09 builds is added under B41.13's own rule (a change to a contract item writes an `ED-GO-` row)
  B41.13 -> B41.10: NOT: the same decision; a behaviour pin re-runs `--build` in its own commit and writes no ledger row
  B44.06 -> B22.01: NOT: cited as a precedent
  B45.03 -> B98.94: NOT: a register row naming the item it describes
  B51.06 -> B51.15: NOT: "(lane order)": v14's one-batch queue, dropped with it
  B51.18 -> B51.17: READ: a reading: `requisition` through a seat is read once the larder row is on `main`
  B51.52 -> B32.01: READ: a design file; "through Batch B38"; it reads the registry once merged
  B51.52 -> B32.02: READ: a design file; "through Batch B38"; it reads the registry once merged
  B51.52 -> B32.03: READ: a design file; "through Batch B38"; it reads the registry once merged
  B51.52 -> B32.04: READ: a design file; "through Batch B38"; it reads the registry once merged
  B51.52 -> B32.05: READ: a design file; "through Batch B38"; it reads the registry once merged
  B98.94 -> B45.03: NOT: it names a register row's text (H-483), which T0.03 edits; B98.94 cites the row by id and reads the realm

edges to open rows the plan does not place: 42 (17 to cut rows, 25 to 17 deferred rows; each decided in the plan's section 9.1)
control, v15's own placement with each line cut at EXISTS-IN-TREE (the first cross-check's method): 41 edges, 16 to cut rows, 25 to 20 deferred rows (V10 verified 40 / 15 / 25 to 20)
edges to open rows that a cut at the first EXISTS-IN-TREE clause would hide: 129 (the first cross-check read 502 edges that way)

GATE: lines (handles named on a row's GATE line; informational):
   43  gate names a row not placed (or closed)
   37  gate names a row of the same track
    5  gate names a row of another track, NOT ordered (a read-gate candidate)
    3  gate names a row of another track, already ordered before it
    B37.14[R04.c5] gate names B37.08[R04.c2d/1]
    B37.14[R04.c5] gate names B37.10[R04.c2d/1]
    B38.52[R06.ch] gate names B38.51[R01.motion/1]
    B38.71[R01.era/3] gate names B35.22[R05.thread]
    B98.71[R07.ch] gate names B99.01[COUNT]
```

What it cannot see: an order that no `DEPENDS ON` line and no card states; a `DEPENDS ON` clause that names a batch, a document or a symbol and no handle; whether a named handle is a true need (the 23 overrides above were read by hand, clause by clause).

## Check 3. Cycle detection over the PR graph, and the track and lane views of it

Method: Tarjan strongly connected components over every arrow: the one rule arrow (`T0.in/1` before every PR that moves a hash), the HARD edges of check 2 lifted to PRs, and each track's own PR order; then the same edges collapsed to tracks and to lanes

```
PRs 40; cycles: NONE
layer 0 (width 3): R09.engine, T0.in/1, T0.obs
layer 1 (width 18): R01.era/1, R01.readers, R02.ch, R04.c1/1, R04.c2, R04.c2d/1, R04.c3/1, R04.c3j/1, R04.c4/1, R04.c6/1, R04.c7, R05.del/1, R06.ch, R07.fi, R08.in/1, R09.kernel, T0.in/2, T0.mb
layer 2 (width 14): R01.era/2, R01.motion/1, R03.in, R04.c1/2, R04.c1g, R04.c3/2, R04.c3j/2, R04.c4w, R04.c5, R04.c5g, R04.c6/2, R07.ch, R08.in/2, R09.mb
layer 3 (width 5): R01.era/3, R01.motion/2, R04.c2d/2, R04.c3/3, R04.c4/2
one longest chain: T0.in/1 -> T0.mb -> R09.mb -> R04.c4/2  (4 landings)
landings on the last layer: R01.era/3, R01.motion/2, R04.c2d/2, R04.c3/3, R04.c4/2
arrows in all: 78 | of them rule arrows only: 31
the same graph with the two audit rows (AUD-L09b-01, AUD-L09b-05) removed: identical layers and depth: True
track-level view (a track's PRs collapsed into one node): cycles: NONE
   a track-level cycle is expected wherever a track was cut into PRs to break one: the PR graph above is the merge order, and it has none
lane-level view (all of a lane's PRs collapsed): cycles: [['IN', 'MB', 'PC', 'SC', 'SE', 'WR']]
   lanes are not merge units; every cross-lane arrow is listed here:
     WR R01.era/1 -> GO R04.c1/2: B38.75 needs B38.04; B38.75 needs B38.05; B38.75 needs B38.58; B38.75 needs B38.62; B38.76 needs B38.57; B38.76 needs B38.58; B38.76 needs B
     WR R01.era/1 -> IN R07.ch: B38.07 needs B38.04
     WR R01.readers -> GO R04.c1/2: B38.76 needs B36.06
     SC R04.c3/1 -> WR R01.motion/1: B51.01 needs S-R04.c3.07; B51.06 needs S-R04.c3.07
     SC R04.c3/1 -> PC R04.c5: B28.06 needs B28.02; B28.06 needs B28.05; B28.37 needs B28.05
     SC R04.c3/2 -> WR R01.era/3: S-R01.motion.02 needs B28.09
     SC R04.c3/2 -> WR R01.motion/2: B51.15 needs B50.02; B51.15 needs B51.20
     MB R04.c4/1 -> FA R04.c4w: B23.04 needs B22.28; B23.04 needs B22.30; B23.10 needs B22.29; B23.10 needs B22.30; B23.10 needs B22.31; B23.12 needs B22.29; S-R04.c4.05 ne
     PC R04.c5 -> IN R04.c2d/2: B37.16 needs B37.14
     SE R04.c6/1 -> WR R01.era/2: B11F2.02 needs B11F1.01
     SE R04.c6/1 -> MB R04.c4/2: B22.11 needs B22.06; B22.11 needs B22.08; B98.55 needs B98.33
     IN R08.in/1 -> WR R01.motion/2: B51.15 needs B51.17
     IN R08.in/1 -> SC R04.c3/2: B51.20 needs B51.17
     IN R08.in/1 -> SE R04.c6/2: B11F1.08 needs B51.17
     IN R08.in/2 -> SC R04.c3/3: B28.03 needs B43.11
     IN R09.engine -> GO R09.kernel: GO.04 needs GO.03
     MB T0.mb -> PC R04.c5: B98.38 needs B52.05
     WR T0.obs -> GO R04.c1/1: B39.11 needs B36.16; B39.12 needs B36.16
     WR T0.obs -> IN R04.c2d/1: B37.04 needs B36.17
     WR T0.obs -> IN R06.ch: B38.03 needs B38.01; B38.03 needs B38.02
```

What it cannot see: the row-level graph inside one PR is checked apart (a topological sort over the 393 scheduled rows found no cycle once the overrides of check 2 were applied).

## Check 4. Same function, same key: every identifier two or more tracks name

Method: (file, identifier) pairs from the `WHERE` lines of scheduled v14 rows and the owner cells of new rows, grouped by PR under the plan's map; each must have one owner or a named order (the plan's section 1.4.9 table prints the order)

```
41 identifiers named by two or more tracks
   1  a key name in different verb rows: no clash
   8  append-only block
  11  one function / **fixed**
  18  one function / free
   1  one row / free
   1  one setting / **fixed**
   1  one setting / free
identifiers of this list absent from the plan's table: NONE
  `boot/realm.py::build_realm`: `R01.era/1` (B38.04), then `R04.c2d/1` (B37.19), then `R04.c6/1` (B47.08) [one function; free]
  `boot/realm.py::seat_cohorts`: `R06.ch` (S-R06.ch.04), then `R04.c6/2` (B11F1.03) [one function; free]
  `data/fixtures.py::held_reading`: `T0.obs` (B38.01), then `R06.ch` (B38.03) [one setting; **fixed**]
  `data/fixtures.py::withheld_verbs`: `R04.c7` (B26.06, B26.10, B26.13), then `R04.c4/2` (B22.23, B22.27, B22.34) [one setting; free]
  `data/verbs.py::KIND_VERB`: `R04.c4/1` (B22.31), then `R04.c4w` (B23.04) [one function; **fixed**]
  `decision/options.py::opening_set`: `R04.c3j/1` (S-R04.c3.06), then `R04.c7` (B26.08, B26.11, B26.13, B26.15), then `R04.c4w` (B23.17), then `R01.motion/2` (B51.10), then `R04.c4/2` (B22.20) [one function; free]
  `harness/aperture.py::report`: `T0.obs` (B36.17), then `R04.c2d/1` (B37.05) [one function; **fixed**]
  `harness/chronicle.py::lines`: `R01.readers` (B36.03, B36.06), then `R04.c1/2` (B38.76) [one function; **fixed**]
  `harness/chronicle.py::main`: `T0.obs` (B36.01), then `R01.readers` (B36.06) [one function; **fixed**]
  `harness/storybar.py::ARMS`: `T0.obs` (B36.01), then `R01.readers` (B36.12), then `R01.era/3` (B38.71) [one function; **fixed**]
  `harness/storybar.py::drive`: `T0.obs` (B36.01), then `R01.readers` (B36.12) [one function; **fixed**]
  `harness/storybar.py::main`: `T0.obs` (B36.04), then `R01.readers` (B36.05, B36.15) [one function; **fixed**]
  `harness/storybar.py::overlaps`: `T0.obs` (B38.02), then `R01.readers` (B36.13) [one function; **fixed**]
  `harness/strife.py::strands_block`: `T0.obs` (B36.02, B36.04), then `R01.era/1` (B38.57, B38.59, B38.64), then `R01.era/2` (B11F2.03) [one function; **fixed**]
  `loop/driver.py::_questions_at_barrier`: `R01.era/2` (B11F2.07), then `R01.motion/1` (B51.04) [one function; free]
  `loop/effects_combat.py::_eff_march`: `R04.c6/1` (B22.07), then `R04.c4w` (B23.05, B23.09), then `R04.c4/2` (B22.04) [one function; free]
  `loop/effects_information.py::_eff_create_record`: `R04.c7` (B26.07), then `R04.c4/2` (B22.22) [one function; free]
  `loop/effects_information.py::_eff_determine`: `R04.c3/2` (B50.02), then `R04.c3j/2` (B27.28) [one function; free]
  `loop/effects_information.py::_eff_give`: `R04.c3/1` (B28.02), then `R04.c4w` (B23.17) [one function; free]
  `loop/effects_information.py::_eff_open_case`: `R04.c3j/2` (B27.33), then `R04.c3/3` (B28.33) [one function; free]
  `loop/effects_information.py::_take_hold`: `R04.c4w` (B23.02), then `R04.c4/2` (B23.14) [one function; free]
  `queries/person_q.py::_bond`: `R04.c2` (B37p.02), then `R07.ch` (S-R07.02) [one function; free]
  `queries/person_q.py::deeds_judged`: `R04.c3/1` (B28.05), then `R04.c3j/2` (B27.29) [one function; free]
  `queries/person_q.py::legitimacy`: `R04.c2` (B32.07), then `R04.c3j/2` (B33.51) [one function; free]
  `queries/world_q.py::field_defender`: `R04.c4/1` (B22.29), then `R04.c4w` (B23.10) [one function; **fixed**]
  `queries/world_q.py::questions_for`: `R04.c7` (B26.12), then `R01.era/2` (B11F2.07), then `R01.motion/1` (B21s.03), then `R04.c3j/2` (B27.18) [one function; free]
  `queries/world_q.py::reception`: `R04.c2` (B32.14), then `R04.c3/1` (B28.05) [one function; free]
  `queries/world_q.py::strand_state`: `R01.era/1` (B38.64), then `R01.motion/2` (B51.05) [one function; **fixed**]
  `rosters.yaml::choice_sourced`: `R04.c7` (B26.01, B26.13), then `R04.c5` (B28.06), then `R04.c3/3` (B32.05) [append-only block]
  `rosters.yaml::contest_owed`: `R04.c7` (B26.11), then `R04.c3j/2` (B32.26), then `R04.c4/2` (B23.14) [append-only block]
  `rosters.yaml::covert_kinds`: `R04.c7` (B26.10, B26.14), then `R01.motion/1` (B39.20) [append-only block]
  `rosters.yaml::graded_tasks`: `R04.c3/1` (B28.05), then `R04.c4/1` (B22.31), then `R04.c7` (B26.09, B26.13), then `R04.c3/3` (B28.03) [append-only block]
  `rosters.yaml::observation_terms`: `R04.c2d/1` (B37.04), then `R04.c6/1` (B22.07), then `R04.c4/2` (B22.05) [append-only block]
  `rosters.yaml::occasion_answers`: `R04.c7` (B26.18), then `R08.in/1` (B51.17), then `R04.c3j/2` (B27.32), then `R04.c6/2` (B11F1.08) [append-only block]
  `rosters.yaml::record_kinds`: `R04.c5g` (B30.04), then `R04.c3/3` (B32.03) [append-only block]
  `rosters.yaml::referent_classes`: `R04.c4/1` (B22.29, B22.30), then `R04.c7` (B26.10), then `R04.c3j/2` (B32.24, B32.25), then `R04.c3/3` (B32.04), then `R04.c4/2` (B23.13, B23.14) [append-only block]
  `seam/wrappers/mass_battle.py::resolve`: `R04.c4w` (B23.09), then `R04.c5g` (B30.03, B30.05) [one function; free]
  `seam/wrappers/sigma.py::contest_input`: `R04.c3/1` (B28.02), then `R04.c2` (B32.14), then `R04.c6/1` (B22.13), then `R04.c3j/2` (B32.26), then `R04.c5` (B28.06), then `R04.c3/3` (B28.03) [one function; free]
  `seam/wrappers/sigma.py::proceeding_input`: `R04.c3/1` (S-R04.c3.07), then `R01.motion/1` (B51.01, B51.06), then `R04.c3/3` (B28.13, B28.35) [one function; free]
  `verb_table.yaml::emits_on_refusal`: `R04.c2d/1` (B37p.04), then `R01.motion/1` (B51.02), then `R04.c3j/2` (B27.13) [a key name in different verb rows: no clash]
  `verb_table.yaml::surveil`: `R04.c7` (B26.15), then `R04.c6/2` (B12c.10) [one row; free]
```

What it cannot see: a function a `WHERE` line does not name (a row that names only a file); two tracks editing different functions that call each other.

## Check 5. Every FORK pointer resolves

Method: every `FORK:81e389745:workplans/<file>#<handle>` in the plan: `git cat-file -e 81e389745:workplans/<file>`, then the handle must be a heading of that file; then, for every scheduled v14 row, the file that holds its heading must be named in its own row's pointer cell

```
explicit pointers: 108 | distinct files: 33 | unresolved: NONE
other FORK: forms in the plan (prose, not row pointers): ['FORK:81e389745`', 'FORK:<adopting-parent-sha>:<path>`']
scheduled v14 rows whose source file is not named in their row's pointer cell: 0
```

What it cannot see: whether the heading's text is the text the row summarises.

## Check 6. Id blocks against references/id_reservations.yaml and the lane ledgers

Method: parse the plan's section 4.5 table; read `next_free` per lane; read the highest ED id per lane over registers/**/editorial_ledger*.jsonl; read the hole register's ids

```
next_free today: {'MB': 105, 'PC': 74, 'FI': 16, 'SC': 57, 'FA': 59, 'WR': 26, 'IN': 412, 'GO': 11, 'SE': 66}
track_blocks map present in the file: False
highest ED id per lane in the ledgers: {'FA': 58, 'FI': 9, 'GO': 10, 'IN': 411, 'MB': 104, 'PC': 73, 'SC': 56, 'SE': 65, 'WR': 25}
FA: blocks [(59, 59), (60, 69), (70, 79)] | starts at next_free 59: True | contiguous: True | no id twice: True | above ledger max 58: True | next_free after: 80
FI: blocks [(16, 25), (26, 35)] | starts at next_free 16: True | contiguous: True | no id twice: True | above ledger max 9: True | next_free after: 36
GO: blocks [(11, 20), (21, 30), (31, 40)] | starts at next_free 11: True | contiguous: True | no id twice: True | above ledger max 10: True | next_free after: 41
IN: blocks [(412, 421), (422, 431), (432, 441), (442, 451), (452, 461), (462, 471), (472, 481), (482, 491), (492, 501)] | starts at next_free 412: True | contiguous: True | no id twice: True | above ledger max 411: True | next_free after: 502
MB: blocks [(105, 114), (115, 124), (125, 134), (135, 144)] | starts at next_free 105: True | contiguous: True | no id twice: True | above ledger max 104: True | next_free after: 145
PC: blocks [(74, 83)] | starts at next_free 74: True | contiguous: True | no id twice: True | above ledger max 73: True | next_free after: 84
SC: blocks [(57, 66), (67, 76)] | starts at next_free 57: True | contiguous: True | no id twice: True | above ledger max 56: True | next_free after: 77
SE: blocks [(66, 75)] | starts at next_free 66: True | contiguous: True | no id twice: True | above ledger max 65: True | next_free after: 76
WR: blocks [(26, 35), (36, 45), (46, 55), (56, 65), (66, 75)] | starts at next_free 26: True | contiguous: True | no id twice: True | above ledger max 25: True | next_free after: 76
hole blocks: 27 blocks H-1101..H-1640 | contiguous: True | no id twice: True | above the register's highest id H-951: True | next free after: H-1641
all lanes pass: True
```

What it cannot see: an id cited in a file outside the ledgers and the register (v10 found the highest H id any v14 file cites is H-1030, below H-1101; not re-read here); a `next_free` that moves between this check and the adopting commit (the plan has the commit re-read it).

## Check 7. Duplicate hole-register ids

Method: read every `id:` line of engine/season/hole_register.yaml; list ids held by more than one row, with line numbers and the first words of each row's `hole:` text

```
rows: 560 | highest id: H-951
  H-943 at line 9313: "A REFUSED ATTEMPT IS RETRIED AT THE SAME ODDS, AND NO RANKING FACTOR REACHES IT. Realm, s
  H-943 at line 9391: "THE COMMANDER'S BATTLE IS BUILT AND MOSTLY UNREACHED -- B20-mb-orders' measured gaps at i
  H-944 at line 9326: "A SLIGHT DONE TO THE JUDGE READS AS 0 FOR MOST OF THE REALM, NOT AS A WRONG. B25.23 joins
  H-944 at line 9404: "`determine` NEVER FORMS IN A SEEDED SEASON, SO B27'S HELD POSITIONS HAVE NO TRIGGER -- me
  H-945 at line 9339: "THE SECOND PREMISE-CHECK ROUND'S DESIGN CALLS (2026-12-09), EACH A CHOICE BETWEEN TWO DEF
  H-945 at line 9417: "A DOCKETED ACCUSED CANNOT BE AN OCCASION FOR A WARRANT -- B27.32 (v14 D-22 (3); c_justice
  H-946 at line 9300: "SIX B25 DIALS SHIP AS ASSUMED VALUES, NOT MEASURED ONES. `dissent_step` 0.25 (`utter`'s o
  H-946 at line 9430: "B27'S RECORDED DEPARTURES AND LATENT ITEMS, none reaching shipped play (no seeded row aut
free ids the rename uses: H-952..H-955 present in the register: NONE (free)
the plan says which set is renamed: True
```

What it cannot see: which of the two sets is "B25's": the plan takes the first set (about lines 9300 to 9339) from the verifiers' reading of the rows' text (V02-C35, V10).

## Check 8. Counts reconcile: placed + deferred + cut = 657

Method: re-derive v15's own table from v15's placement as a control; then count the plan's placement over the 657 census rows; compare with the totals the plan prints in section 9

```
control, v15 as written: placed 329 | deferred 255 | cut 73 (v15 states 329 / 255 / 73)
v16 from the plan's tables: placed 341 (HELD 35) | deferred 241 | cut 75 | sum 657 | census 657
a cut row that is also placed: NONE
the plan's printed totals (open, placed, HELD, deferred, cut): ('657', '341', '35', '241', '75')
match: True
```

What it cannot see: an open v14 row whose heading the census regex does not match (v15 section 9 named B12c and B43 items as likely closed).

## Check 9. Thread rows are exempt from the deletion test

Method: list the HELD handles; check the plan marks the thread track and the three verb rows HELD and says they are exempt

```
HELD handles: 36 | on R05.thread: 35 | elsewhere: ['S-R05.05']
  verb row `knot`: HELD marked: True; exempt stated: True
  verb row `thread_read`: HELD marked: True; exempt stated: True
  verb row `tie`: HELD marked: True; exempt stated: True
the deletion test names the exemption: True
S-R05.05 is HELD in its row: True
```

What it cannot see: whether a HELD setting is named by a scheduled row (S-R05.01's `confidence.broken` is flagged in the plan's C1).

## Check 10. Verified-WRONG, CHANGED and NOT REPRODUCED claims are absent from the plan

Method: case-sensitive search of the five parts for the wording of each false or superseded claim; 0 hits wanted

```
  0  '0 wars, as today'  (V01-54: war.declared is 2, 1, 2)
  0  'seven to eight'  (V02-C85)
  0  '`scruple_temper`'  (the setting is scruple_temperature)
  0  'kill.refused'  (PR #682 renamed it)
  0  'effects_governance.py::_eff_comply'  (V03-42)
  0  '`effects_governance.py` (`_eff_comply`'  (V03-42)
  0  'rows 1 and 6'  (V05-B22: no row 6)
  0  '41 of 641'  (V08-33: 25)
  0  '8 of 34'  (V03-55: 9)
  0  "B41.07's display"  (V03-70: B41.11)
  0  'of the 18 test files'  (V06-57: 14)
  0  '40 of 257'  (V02-C37)
  0  'every kit is the default'  (V06-06)
  0  'kits are all the default'  (V11-D17)
  0  '5 of 27'  (V03-67, V09-60)
  0  '4 of 9'  (V03-13)
  0  '17 of 17'  (the reader's whole-cohort count, not carried)
  0  'offered to nobody'  (V07-C08)
  0  'never chosen'  (V07-C22)
  0  'control: parent sha, 0; `destroy_record`'  (V04-24)
  0  '`HANDOFF_MB.md:16`'  (V05-B19)
  0  'leaves `concludes`'  (V01-44)
  0  'out of concludes'  (V01-44)
  0  'read nowhere'  (V10-X33)
  0  'H-350 (PC content) drafted'  (V06-06: closed)
  0  'S-R04.c5.04 |'  (the row left the plan)
  0  '102 runs'  (not re-established)
  0  '42 existing settings'  (V10-X31)
  0  'RE:rosters\\.yaml:\\d'  (line cites into rosters.yaml)
  0  'rosters.yaml` (about :'  (line cites into rosters.yaml)
  0  'is fixed at build'  (S-R07: regard is computed when read)
  0  'built in B22.29'  (V05-A24)
  0  'any 0.5 turns'  (V09-19)
  0  'at a worth of 0.03'  (V09-07)
  0  'second most frequent'  (V01-62)
  0  'not found in the ledger'  (V05-B23)
  0  'era_mandatory_vacancy'  (V01-71: no such symbol)
  0  'a vacant head seat is a mandatory question'  (B38.61 cut)
  0  'no proceeding runs'  (V01-37)
  0  'No proceeding runs'  (V01-37)
  0  'person_q.py:990'  (line cite)
  0  '1 of 8 at seed 5'  (V09: restated as 3 of 40)
  0  '§6.1'  (old section number)
  0  '§1.4.11'  (old section number)
  0  "trunk's close"  (there is no trunk close)
  0  'merge train'  (there is no train)
  0  'report-only job'  (T0.01 is deferred (CI-only))
  0  'union rule ('  (replaced by section 1.4.2)
  0  '`isolation: worktree`, the base sha'  (not a create_session parameter)
  0  'arms nothing but the 20-minute'  (the coordinator arms no timer)
  0  'S-R04.c1.03'  (a handle no card holds (H074))
  0  "B41.07's word"  (V03-70: B41.11)
  0  'the last R04 track'  (S-R04's closer is named)
  0  '[not in the aperture table]'  (knot is in the PER VERB table)
  0  '49.9% of acts'  (the share is of attempted acts)
  0  'twelve live at once'  (the session count changed)
  0  'verb_table.yaml:1545'  (V06-32: cite by key)
  0  'closer amends H-259'  (R04.c2 has no closer)
  0  'No red but the named clause'  (the trunk does not require a green suite)
  0  'waits behind it, or is deferred at S-R02'  (B98.15 is deferred now)
  0  'delete 10 settings'  (S-R05.01 holds nine)
  0  'B52.99'  (cut)
  0  '| T0.01 |'  (T0.01 is not a row)
total hits in parts 1 to 4: 0
the same patterns in part 5, which quotes the critic's words and is not the plan's claim (informational): {'5 of 27': 1, 'RE:rosters\\.yaml:\\d': 1}
```

What it cannot see: a false claim worded differently from these 63 patterns. The claim-by-claim map is in CHANGES_v15_to_v16.md section 4.

## Check 11. The base reading the plan quotes as "today"

Method: parse evidence/2026-12-15-v15-integration/baseline_main_e041d6b/aperture_{2,4}seasons_seeds012.txt (PYTHONHASHSEED=0, seeds 0 1 2, merged main e041d6b; every CONTROL line reads content_hash EQUAL)

```
2 seasons: acts [975, 987, 992] | verbs executed [29, 28, 29] | fields (won+lost+drawn, unopposed, loser stance receipts) [[1, 0, 0], [0, 0, 0], [0, 1, 0]] | deaths [0, 0, 0]
   war.declared       [2, 1, 2]
   field.won          [0, 0, 0]
   field.lost         [1, 0, 0]
   field.unopposed    [0, 0, 1]
   transfer.made      [0, 0, 0]
   covenant.offered   [33, 46, 42]
   record.given       [0, 1, 0]
   scar.taken         [222, 169, 173]
   duty.refused       [379, 545, 454]
   date.fired         [1, 0, 0]
   accept       formed/offered/attempted/executed/refused [(1, 1, 0, 0, 0), (2, 2, 0, 0, 0), (1, 1, 0, 0, 0)] via a seat [0, 0, 0]
   fight        formed/offered/attempted/executed/refused [(6, 6, 0, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 0, 0)] via a seat [0, 0, 0]
   challenge    formed/offered/attempted/executed/refused [(23, 23, 2, 2, 0), (20, 20, 3, 3, 0), (24, 24, 1, 1, 0)] via a seat [0, 0, 0]
   capture      formed/offered/attempted/executed/refused [(1, 1, 0, 0, 0), (0, 0, 0, 0, 0), (1, 1, 0, 0, 0)] via a seat [0, 0, 0]
   oblige       formed/offered/attempted/executed/refused [(85, 85, 513, 483, 409), (85, 85, 654, 622, 577), (85, 85, 544, 526, 472)] via a seat [0, 0, 0]
   conspire     formed/offered/attempted/executed/refused [(38, 38, 97, 97, 76), (37, 37, 87, 87, 74), (39, 39, 101, 101, 85)] via a seat [0, 0, 0]
   move         formed/offered/attempted/executed/refused [(82, 82, 82, 2, 41), (85, 85, 12, 1, 8), (85, 85, 70, 0, 35)] via a seat [0, 0, 0]
   transfer     formed/offered/attempted/executed/refused [(21, 21, 1, 0, 1), (19, 19, 1, 0, 1), (19, 19, 0, 0, 0)] via a seat [0, 0, 0]
   open_case    formed/offered/attempted/executed/refused [(8, 8, 2, 0, 2), (8, 8, 2, 0, 2), (8, 8, 2, 0, 2)] via a seat [0, 0, 0]
   revoke       formed/offered/attempted/executed/refused [(4, 4, 1, 0, 1), (4, 4, 2, 0, 2), (4, 4, 1, 0, 1)] via a seat [0, 0, 0]
   research     formed/offered/attempted/executed/refused [(5, 5, 0, 0, 0), (8, 8, 2, 2, 0), (11, 11, 4, 4, 0)] via a seat [0, 0, 0]
   surveil      formed/offered/attempted/executed/refused [(46, 46, 8, 1, 7), (46, 46, 7, 0, 7), (46, 46, 7, 0, 7)] via a seat [0, 0, 0]
   convene      formed/offered/attempted/executed/refused [(11, 11, 2, 2, 0), (12, 12, 0, 0, 0), (11, 11, 0, 0, 0)] via a seat [2, 0, 0]
   confer       formed/offered/attempted/executed/refused [(3, 3, 11, 4, 7), (3, 3, 21, 8, 13), (3, 3, 14, 3, 11)] via a seat [4, 8, 3]
   thread_read  formed/offered/attempted/executed/refused [(4, 4, 0, 0, 0), (4, 4, 0, 0, 0), (4, 4, 2, 2, 0)] via a seat [0, 0, 0]
   tie          formed/offered/attempted/executed/refused [(44, 44, 13, 0, 13), (45, 45, 13, 1, 12), (46, 46, 29, 0, 29)] via a seat [0, 0, 0]
   tend         formed/offered/attempted/executed/refused [(1, 1, 0, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 0, 0)] via a seat [0, 0, 0]
4 seasons: acts [1867, 1889, 1879] | verbs executed [32, 29, 31] | fields (won+lost+drawn, unopposed, loser stance receipts) [[1, 1, 0], [0, 1, 0], [0, 2, 0]] | deaths [0, 0, 0]
   war.declared       [2, 1, 2]
   field.won          [0, 0, 0]
   field.lost         [1, 0, 0]
   field.unopposed    [1, 1, 2]
   transfer.made      [0, 0, 0]
   covenant.offered   [74, 87, 99]
   record.given       [0, 1, 0]
   scar.taken         [372, 302, 315]
   duty.refused       [820, 1047, 848]
   date.fired         [3, 0, 0]
   accept       formed/offered/attempted/executed/refused [(4, 4, 0, 0, 0), (4, 4, 0, 0, 0), (4, 4, 0, 0, 0)] via a seat [0, 0, 0]
   fight        formed/offered/attempted/executed/refused [(8, 8, 0, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 0, 0)] via a seat [0, 0, 0]
   challenge    formed/offered/attempted/executed/refused [(24, 24, 6, 6, 0), (20, 20, 9, 9, 0), (26, 26, 6, 6, 0)] via a seat [0, 0, 0]
   capture      formed/offered/attempted/executed/refused [(3, 3, 0, 0, 0), (0, 0, 0, 0, 0), (1, 1, 0, 0, 0)] via a seat [0, 0, 0]
   oblige       formed/offered/attempted/executed/refused [(85, 85, 1129, 972, 977), (85, 85, 1275, 1174, 1148), (85, 85, 1052, 977, 923)] via a seat [0, 0, 0]
   conspire     formed/offered/attempted/executed/refused [(39, 39, 174, 174, 140), (37, 37, 179, 179, 156), (40, 40, 192, 192, 170)] via a seat [0, 0, 0]
   move         formed/offered/attempted/executed/refused [(82, 82, 113, 2, 53), (85, 85, 19, 2, 13), (85, 85, 140, 1, 62)] via a seat [0, 0, 0]
   transfer     formed/offered/attempted/executed/refused [(26, 26, 1, 0, 1), (23, 23, 1, 0, 1), (26, 26, 1, 0, 0)] via a seat [0, 0, 0]
   open_case    formed/offered/attempted/executed/refused [(9, 9, 3, 0, 3), (8, 8, 3, 0, 3), (9, 9, 3, 0, 3)] via a seat [0, 0, 0]
   revoke       formed/offered/attempted/executed/refused [(4, 4, 4, 0, 4), (4, 4, 8, 0, 8), (4, 4, 9, 0, 9)] via a seat [0, 0, 0]
   research     formed/offered/attempted/executed/refused [(17, 17, 3, 3, 0), (17, 17, 3, 3, 0), (18, 18, 5, 5, 0)] via a seat [0, 0, 0]
   surveil      formed/offered/attempted/executed/refused [(46, 46, 11, 3, 8), (46, 46, 11, 0, 11), (46, 46, 10, 0, 10)] via a seat [0, 0, 0]
   convene      formed/offered/attempted/executed/refused [(12, 12, 3, 3, 0), (12, 12, 0, 0, 0), (11, 11, 0, 0, 0)] via a seat [3, 0, 0]
   confer       formed/offered/attempted/executed/refused [(3, 3, 27, 9, 18), (3, 3, 35, 13, 22), (3, 3, 22, 5, 17)] via a seat [9, 13, 5]
   thread_read  formed/offered/attempted/executed/refused [(4, 4, 3, 0, 0), (4, 4, 1, 0, 0), (4, 4, 4, 3, 0)] via a seat [0, 0, 0]
   tie          formed/offered/attempted/executed/refused [(45, 45, 27, 1, 26), (46, 46, 72, 1, 71), (46, 46, 88, 0, 88)] via a seat [0, 0, 0]
   tend         formed/offered/attempted/executed/refused [(14, 14, 1, 0, 1), (3, 3, 0, 0, 0), (4, 4, 0, 0, 0)] via a seat [0, 0, 0]
```

What it cannot see: anything at 8 seasons or at seeds 3 and 4; a reading on the tree after the trunk's repairs (the trunk's close re-takes it).

## Check 12. Tags and leftovers in the plan

Method: count tags over the five parts; search for review-provenance tags and unfilled placeholders that must not remain

```
  29  [UNVERIFIED
   2  [NOT REPRODUCED
  44  [ASSUMPTION
  13  [ENTRY
   5  [GAP
   4  [CONFIDENCE
provenance tags left ([from H..], [H..], [V..], [ERS..]): 0
placeholders left: NONE
"TBD" in the plan: 0
em dashes used as punctuation in hand-written sections are not checked; deprecated-name hits: 0
the counts section 13 prints: ('29', '2', '44', '13', '5', '4') | equal to the counts above: True
```

What it cannot see: prose quality.

## Check 13. The deletion lists against every other scheduled row

Method: each name S-R05.01, .02, .03 and the audit additions delete, searched as a whole word in the carried text (at 81e389745) of every scheduled row that is not R05.del's

```
names on the lists of `R05.del/1`: 48
  intent_disclosure: named by B44.08[T0.in/2]
  record_concluders: named by B98.19[R07.fi]
  obligee_report: named by B98.12[R06.ch]
  ENDINGS_CLASSIFIED: named by B11F2.03[R01.era/2]
names moved OUT of `R05.del/1` to the closing group because another row reads them:
  telling_privacy: named by no carried text (a card states the reader)
  confidence.broken: named by B98.89[R07.fi]
  removal_arm: named by B36.01[T0.obs]
  score_parts: named by B43.04[R04.c2]
```

What it cannot see: a reader the carried text does not name; `returned`, `stratum` and `holdings` are left out as ordinary words (each matches unrelated text). The four hits above are explained on the cards: `intent_disclosure` is named by a register row T0.03 trims; `record_concluders` by B98.19, whose half of it S-R05.01 deletes by that row's own text; `obligee_report` by B98.12 as a reader to adjust, which it now skips; `ENDINGS_CLASSIFIED` by B11F2.03, which says the file is read by nothing.

## Check 14. The fold of PR #692

Method: every finding id of the three extraction tables must appear exactly once as a row of part 5; dispositions counted; the two scheduled findings must be rows of a track

```
findings in the extraction tables: 215 | rows in part 5: 215 | distinct: 215 | missing: NONE | twice: NONE
critic verdicts: {'PARTLY': 78, 'CONFIRMED': 135, 'REFUTED': 2}
dispositions: {'condition': 24, 'deferred (CI)': 5, 'deletion': 33, 'dropped': 2, 'fixed': 1, 'held': 3, 'no action': 22, 'owned': 5, 'residue': 118, 'row': 2} | sum 215
scheduled as rows, and placed on a track by the plan's tables: {'AUD-L09b-01': 'R04.c4', 'AUD-L09b-05': 'R04.c4'}
PARTLY findings whose row prints the audit group's original sentence instead of the critic's correction: NONE
REFUTED findings scheduled, conditioned or deleted: NONE
findings whose risk note is HIGH and that are scheduled, conditioned or deleted: [('L09b-12', 'condition'), ('L13-02', 'condition')]
```

What it cannot see: whether a disposition is right: each was decided by hand. The HIGH-risk rows listed are AUD-L13-02 (the contact table's re-measure, which is B52.05 itself) and AUD-L09b-12 (a caution on a row that adds one trace call).

## Check 15. Batch-named DEPENDS ON clauses

Method: every clause of a scheduled row's DEPENDS ON line that names a batch and no handle, where the batch still has open census rows; the symbols it names searched in engine/, modules/, references/, tools/

```
clauses: 52
  B11F2.02 names symbols absent from the tree: ['site_owner', 'faction_q.owner_of'] -> EDGE ADDED
  B32.04 names symbols absent from the tree: ['covenant_in_force'] -> EDGE ADDED (in track)
  B39.11 names symbols absent from the tree: ['match_beats'] -> EDGE ADDED
  B51.05 names symbols absent from the tree: ['flow_stakes_within'] -> EDGE ADDED
  B98.55 names symbols absent from the tree: ['standing_ration'] -> EDGE ADDED (in track)
  26  FOUND IN THE TREE
  11  RE-READ AT OPEN
   5  EDGE ADDED
   2  NOT AN ORDER
   2  EDGE
   1  READ-GATE on `R01.era/2`
   1  READ-GATE on `R04.c3/3`
   1  SOFT by its own text
   1  moot
   1  DEFERRED
   1  MET by construction
```

What it cannot see: a clause that names a design section and no symbol (the RE-READ AT OPEN rows); a symbol that exists under the same name with another meaning (the search is by word).

## Check 16. The naming gate and the compliance check

Method: `git add -N` the new part, then `python tools/ci_naming_check.py` and `python tools/compliance_check.py --check-only --repo-state .` on the tree; `git grep` for the deprecated project name under proposals/ and evidence/

```
$ python tools/ci_naming_check.py   (exit 0)
   Naming check: no new use of a deprecated name.
$ python tools/compliance_check.py --check-only --repo-state .   (exit 0)
   [COMPLIANCE] CI mode — checking local repo state
   [COMPLIANCE ⚠] 1 warning(s):
     [WARN] size_exceeded: references/npc_registry.yaml (19,786 tokens, threshold 15,000)
   [COMPLIANCE ✓] 1 warning(s), 0 errors
$ git grep -c <the deprecated name> -- proposals evidence   (exit 1; 1 means no match)
```

What it cannot see: a file that is neither tracked nor added with `git add -N` (the naming check reads tracked content).

