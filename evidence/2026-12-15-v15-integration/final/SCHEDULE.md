# SCHEDULE for workplan v16 (the final assignment)

Reference only (CLAUDE.md §0.05); feeds no tool; deleted with this folder. Cut verbatim from §3 of `proposals/2026-12-15-workplan-v16-definitive.md` as rebuilt on 2026-12-15, so that the schedule can be read on one page. The plan governs; if the two differ, this file is stale. Recomputed by script on the final track map (CHECKS 2 and 3).

## In five lines

26 tracks in this repository (and two in `valoria-game`) land in 38 PRs, and every one of them can start on the day the plan is adopted. Only three things may order two PRs: a row that needs another row's code, one function or key with two editors, and a reading that needs another track's output; the last orders a reading and never a merge. Under that test the longest chain of PRs that must wait on one another is **4 deep** (the first draft of this plan had 6, with 11 serial steps to THE COUNT; v15 as written had no valid merge order). A PR merges when its own test lanes are green against a named list of known reds. Nothing waits on CI or on a trunk close, and only the four PRs of other tracks with a row that needs the slate repair's roster rows wait on it to merge. Closes are readings and are taken side by side; only S-R05's lands last, and then THE COUNT.

**Layers** (a PR sits one layer below the deepest PR it waits on; PRs in a layer are independent of one another and merge in any order, each as soon as it is ready):

| layer | PRs | width (this repository) | rows |
|---|---|---|---|
| 0 | `R09.engine`, `T0.in/1`, `T0.obs` | 3 | 14 |
| 1 | `R01.era/1`, `R01.readers`, `R02.ch`, `R04.c1/1`, `R04.c2`, `R04.c2d/1`, `R04.c3/1`, `R04.c3j/1`, `R04.c4/1`, `R04.c6/1`, `R04.c7`, `R05.del/1`, `R06.ch`, `R07.fi`, `R08.in/1`, `R09.kernel` (other repository), `T0.in/2`, `T0.mb` | 17 | 148 |
| 2 | `R01.era/2`, `R01.motion/1`, `R03.in`, `R04.c1/2`, `R04.c1g` (other repository), `R04.c3/2`, `R04.c3j/2`, `R04.c4w`, `R04.c5`, `R04.c5g`, `R04.c6/2`, `R07.ch`, `R08.in/2`, `R09.mb` | 13 | 146 |
| 3 | `R01.era/3`, `R01.motion/2`, `R04.c2d/2`, `R04.c3/3`, `R04.c4/2` | 5 | 67 |

### 3.3 The critical path, before and after

**4 PRs deep** (layers 0 to 3). The first draft of this plan was 6 deep and counted 11 serial steps from the first trunk merge to THE COUNT: three trunk tracks, a trunk close, the slate repair, three more layers, then closes one at a time. v15 as written had no valid merge order at all (five two-track cycles and a loop of eight tracks). The longest chains now:

- `T0.in/1` (3) → `R01.era/1` (9) → `R01.era/2` (7) → `R01.era/3` (2)
- `T0.in/1` (3) → `R01.era/1` (9) → `R01.era/2` (7) → `R01.motion/2` (6)
- `T0.in/1` (3) → `R01.era/1` (9) → `R01.motion/1` (25) → `R01.motion/2` (6)
- `T0.in/1` (3) → `R04.c3/1` (4) → `R01.motion/1` (25) → `R01.motion/2` (6)
- `T0.in/1` (3) → `R04.c3/1` (4) → `R04.c3/2` (6) → `R01.era/3` (2)
- `T0.in/1` (3) → `R04.c3/1` (4) → `R04.c3/2` (6) → `R01.motion/2` (6)
- `T0.in/1` (3) → `R04.c3/1` (4) → `R04.c3/2` (6) → `R04.c3/3` (18)
- `T0.in/1` (3) → `R04.c3/1` (4) → `R04.c5` (19) → `R04.c2d/2` (1)
- `T0.in/1` (3) → `R04.c6/1` (8) → `R01.era/2` (7) → `R01.era/3` (2)
- `T0.in/1` (3) → `R04.c6/1` (8) → `R01.era/2` (7) → `R01.motion/2` (6)
- `T0.in/1` (3) → `R08.in/1` (5) → `R04.c3/2` (6) → `R01.era/3` (2)
- `T0.in/1` (3) → `R08.in/1` (5) → `R04.c3/2` (6) → `R01.motion/2` (6)
- `T0.in/1` (3) → `R08.in/1` (5) → `R04.c3/2` (6) → `R04.c3/3` (18)
- `T0.in/1` (3) → `R08.in/1` (5) → `R08.in/2` (3) → `R04.c3/3` (18)
- `T0.in/1` (3) → `T0.mb` (3) → `R04.c5` (19) → `R04.c2d/2` (1)
- `T0.in/1` (3) → `T0.mb` (3) → `R09.mb` (6) → `R04.c4/2` (40)
- `T0.obs` (9) → `R01.era/1` (9) → `R01.era/2` (7) → `R01.era/3` (2)
- `T0.obs` (9) → `R01.era/1` (9) → `R01.era/2` (7) → `R01.motion/2` (6)
- `T0.obs` (9) → `R01.era/1` (9) → `R01.motion/1` (25) → `R01.motion/2` (6)

(The number after each PR is its rows.) Every chain starts at `T0.in/1` (3 rows) or `T0.obs` (9 rows), and the middle links are small by design; the long sessions sit at chain ends or off the chains altogether.

**Serial steps from adoption to THE COUNT: 7**, against the first draft's 11: the 4 layers; the close readings, which run side by side and count as one step; S-R05's close commit; THE COUNT. Five of the nine closes can be read while later PRs are still in flight (S-R09 once `R09.engine` and `R09.mb` are in; S-R08, S-R02, S-R03 and S-R06 once their PRs are in), so the closes owed after the last layer are S-R01, S-R04 and S-R07, read at once, then S-R05.

| | first draft of v16 | this version |
|---|---|---|
| tracks in this repository (scheduled) | 23 | 26 |
| PRs | 31 | 38 |
| longest chain of PRs that wait on one another | 6 | 4 |
| widest layer | 12 | 17 |
| PRs that wait on a trunk close | all 28 non-trunk | none (there is no trunk close) |
| PRs that wait on the slate repair to merge | 22 | 4 (the PRs with a row that needs its roster rows) |
| serial steps to THE COUNT | 11 | 7 |
| closes | one at a time | readings side by side; S-R05's commit last |
| longest single session (rows) | 49 (two of them) | 44 (`R04.c4`: §3.10) |

### 3.4 The day-one start set, the width, and how many sessions can usefully run at once

- **Start on day one: all 26 tracks** of this repository (and both in `valoria-game`, once their one arrow is met). A track builds on its own branch whatever it waits on to merge; nothing in the graph holds a session back.
- **Merge with no wait at all: 3 PRs** (`R09.engine`, `T0.in/1`, `T0.obs`). **17 more wait only on those** (layer 1), and 12 of them wait on nothing but `T0.in/1`'s three rows.
- **Widest layer: 17 PRs.**
- **Sessions that can usefully run at once: 26**, one per track, from day one `[ASSUMPTION; Jordan to correct, §11 C4; v15 assumed nine and the first draft twelve rising to twenty]`. The basis:
  - *Cost.* Sessions started with `create_session` run in their own containers, so this container's four cores do not bound them. The cost is tokens and the coordinator's attention, not machines.
  - *Merge-conflict risk.* The tracks are not file-disjoint. The `WHERE` lines of the carried rows name `data/fixtures.py` for 17 tracks; `rosters.yaml` for 16, `verb_table.yaml` for 13, `queries/world_q.py` for 13, `decision/options.py` for 9, `queries/person_q.py` for 9, `seam/wrappers/sigma.py` for 8, `data/rosters.py` for 7 (rows with no `WHERE` line add more). The edits are by field, key and function (§1.4.9), so a conflict is textual and is settled when the later PR merges `main`. The 41 identifiers that two or more tracks name each have one owner or a named order (§1.4.9); a clash that table does not list is `STOPPED` to the coordinator.
  - *What does not bound it.* The graph: no PR waits on a slot. Splitting a long session further is possible where §3.10 lists separable components.
- **If fewer sessions are run** than tracks, start the longest first so the long poles never wait for a slot: `R04.c4`, `R04.c6`, `R01.motion`, `R04.c3`, `R04.c7`, `R04.c3j`, `R04.c1`, `R01.era`, `R04.c5`; the trunk tracks and `R08.in` are short and go first in any case, because other PRs wait on them.

### 3.7 Serial constraints kept, each with its evidence

| constraint | kind (§1.4.2) | evidence |
|---|---|---|
| a PR that moves a hash merges after `T0.in/1` | 2 (one key: the stored realm pins) | 11 of the 13 stored realm pins read red on this tree (the full run of 2026-12-15, §4.2): they are stale. Re-recorded together with a new mover, the mover would be absorbed into the old drift unnamed, which is how the realm hash came to be re-pinned eight times in a week in November. B52.01 also finishes the marker (six realm literals still sit in `test_task_draw.py` and not beside `SHIPPED`, AUD-L14c-03), so that a later mover turns no lane test red outside it. `T0.in/1` is three rows |
| the 41 arrows of §3.1 | 1 and 2 | each names the row that needs and the row needed; all read from `DEPENDS ON` lines or card statements, none inferred from a file alone |
| `T0.obs` before `R01.readers`, `R01.era/1`, `R06.ch`, `R04.c1/1`, `R04.c2d/1` | 1 | their rows build on B36.01, .04, .16, .17 and B38.01, .02 |
| `T0.mb` before `R09.mb`, `R04.c5`, `R04.c5g` | 2 (the contact table; the field digests) | both are stale today (`export_mb_contact.py --check` refuses: `32c4cee2531c` against `e3394cacb70c`; `ci_golden_modes_check.py` fails all three modes); a second track measuring on the stale base would absorb the old mover into its own |
| `R08.in/1` before `R03.in`, `R04.c3/2`, `R04.c6/2`, `R01.motion/2`, `R08.in/2` | 1 | S-R03.01 is a design row that reads the repaired slate before it is written; B51.20, B11F1.08 and B51.15 need the `larder` row B51.17 |
| a track's own PRs, in order | 1 | the later PR holds rows that need the earlier one's |
| S-R05's close commit lands last | 3, and a deletion | its deletion test reads every verb row after every track and every repair round that could start one: read on merged `main` today it would delete 40 of the 43 rows below the LIVE line |
| THE COUNT after the nine close commits | 3 | it is the one reading of the whole, the one full-suite run, and where CI is read again (§1.4.7) |
| a close commit merges `main` before it re-records | 2 (the pin files) | two re-records made against different tips would each overwrite the other's movers (the eight re-pins of November) |

Nothing else is ordered. Two tracks that edit one function with no need of each other's edit merge in either order (§1.4.9, *free*). Collapsed to whole tracks the graph still has no cycle. Collapsed to lanes it has one (IN, MB, PC, SC, SE and WR each wait on another at some PR): lanes are not merge units, and the check output lists every arrow that crosses a lane.

### 3.8 The schedule

A wave is the set of PRs that can merge once the wave before it has. Its PRs merge in any order, each as soon as what it waits on is in and its lanes are green; a PR does not wait for the rest of its wave. Sessions start on day one, not in their wave.

| wave | PRs that merge | each waits on (the rule arrow from `T0.in/1` is marked *) | close readings that can then be taken |
|---|---|---|---|
| 0 | `R09.engine`, `T0.in/1`, `T0.obs` | `R09.engine`: nothing; `T0.in/1`: nothing; `T0.obs`: nothing | — |
| 1 | `R01.era/1`, `R01.readers`, `R02.ch`, `R04.c1/1`, `R04.c2`, `R04.c2d/1`, `R04.c3/1`, `R04.c3j/1`, `R04.c4/1`, `R04.c6/1`, `R04.c7`, `R05.del/1`, `R06.ch`, `R07.fi`, `R08.in/1`, `T0.in/2`, `T0.mb` | `R01.era/1`: `T0.in/1`*, `T0.obs`; `R01.readers`: `T0.obs`; `R02.ch`: `T0.in/1`*; `R04.c1/1`: `T0.obs`; `R04.c2`: `T0.in/1`*; `R04.c2d/1`: `T0.in/1`*, `T0.obs`; `R04.c3/1`: `T0.in/1`*; `R04.c3j/1`: `T0.in/1`*; `R04.c4/1`: `T0.in/1`*; `R04.c6/1`: `T0.in/1`*; `R04.c7`: `T0.in/1`*; `R05.del/1`: `T0.in/1`*; `R06.ch`: `T0.in/1`*, `T0.obs`; `R07.fi`: `T0.in/1`*; `R08.in/1`: `T0.in/1`*; `T0.in/2`: `T0.in/1`; `T0.mb`: `T0.in/1`* | S-R02, S-R06 |
| 2 | `R01.era/2`, `R01.motion/1`, `R03.in`, `R04.c1/2`, `R04.c3/2`, `R04.c3j/2`, `R04.c4w`, `R04.c5`, `R04.c5g`, `R04.c6/2`, `R07.ch`, `R08.in/2`, `R09.mb` | `R01.era/2`: `R01.era/1`, `R04.c6/1`; `R01.motion/1`: `R01.era/1`, `R04.c3/1`; `R03.in`: `R08.in/1`; `R04.c1/2`: `R01.era/1`, `R01.readers`, `R04.c1/1`; `R04.c3/2`: `R04.c3/1`, `R08.in/1`; `R04.c3j/2`: `R04.c3j/1`; `R04.c4w`: `R04.c4/1`; `R04.c5`: `R04.c3/1`, `T0.mb`; `R04.c5g`: `T0.mb`; `R04.c6/2`: `R04.c6/1`, `R08.in/1`; `R07.ch`: `R01.era/1`; `R08.in/2`: `R08.in/1`; `R09.mb`: `T0.mb` | S-R03, S-R08, S-R09 |
| 3 | `R01.era/3`, `R01.motion/2`, `R04.c2d/2`, `R04.c3/3`, `R04.c4/2` | `R01.era/3`: `R01.era/2`, `R01.readers`, `R04.c3/2`; `R01.motion/2`: `R01.era/2`, `R01.motion/1`, `R04.c3/2`; `R04.c2d/2`: `R04.c2d/1`, `R04.c5`; `R04.c3/3`: `R04.c3/2`, `R08.in/2`; `R04.c4/2`: `R04.c4/1`, `R04.c6/1`, `R09.mb` | S-R01, S-R04, S-R07 |
| after wave 3 | — | — | S-R05's close commit (last), then THE COUNT |

`R04.c1g` and `R09.kernel` (in `valoria-game`) follow `R04.c1/1` and `R09.engine` and are outside this order. A close reading listed in a wave may also wait on a read-gate (§3.9); S-R01's waits on `R04.c6/2` and `R04.c4/2` for that reason.

### 3.9 Read-gates

These order a reading, not a merge (§1.1). **Every realm line in this plan is read-gated on the slate repair (`R08.in/1`)**; that one gate is not repeated row by row. The others:

| the line of | is read once this is on `main` | why |
|---|---|---|
| B38.03 (`R06.ch`) | B11F2.03 (`R01.era/2`) | its gate step 2 reads the span column against CR-97's control (CHALLENGE I6) |
| B38.03 (`R06.ch`) | B11F2.06 (`R01.era/2`) | CR-99's strife guard, read with the same gate |
| B98.48 (`R07.ch`) | S-R04.c3.01 (`R04.c3j/1`) | no sentence is pronounced until a matter is docketed |
| S-R07.01 (`R07.ch`) | B23.18 (`R04.c4w`) | R-07.c reads a fought field with the loser's write |
| S-R07.01 (`R07.ch`) | B22.29 (`R04.c4/1`) | R-07.c reads a fought field |
| B38.59 (`R01.era/1`) | B98.29 (`R04.c6/2`) | `dearth` has no emitter until the year's spell is drawn |
| B51.52 (`R01.motion/1`) | B32.01 (`R04.c3/3`) | a design file; "through Batch B38"; it reads the registry once merged |
| B51.52 (`R01.motion/1`) | B32.02 (`R04.c3/3`) | a design file; "through Batch B38"; it reads the registry once merged |
| B51.52 (`R01.motion/1`) | B32.03 (`R04.c3/3`) | a design file; "through Batch B38"; it reads the registry once merged |
| B51.52 (`R01.motion/1`) | B32.04 (`R04.c3/3`) | a design file; "through Batch B38"; it reads the registry once merged |
| B51.52 (`R01.motion/1`) | B32.05 (`R04.c3/3`) | a design file; "through Batch B38"; it reads the registry once merged |
| B51.06 (`R01.motion/1`) | B98.29 (`R04.c6/2`) | its line reads once a B38.59 condition can open |
| B28.36 (`R04.c3/3`) | S-R04.c3.06 (`R04.c3j/1`) | a re-reading: why the in-scope openers never attempt `open_case`, read once the formation decline is on `main` |
| B28.31 (`R04.c3/3`) | S-R04.c3.01 (`R04.c3j/1`) | its reading needs `determine` executing |
| B51.20 (`R04.c3/2`) | S-R04.c3.06 (`R04.c3j/1`) | re-read after the formation decline lands; cut if that closes the gap |
| B27.17 (`R04.c3j/2`) | B32.05 (`R04.c3/3`) | `construe` is live only once the instruments registry has merged |
| B51.18 (`R04.c2`) | B51.17 (`R08.in/1`) | a reading: `requisition` through a seat is read once the larder row is on `main` |
| S-R04.c2.05 (`R04.c2`) | S-R04.c3.01 (`R04.c3j/1`) | waits on an election's `determine` |
| B37p.03 (`R04.c2`) | B37.10 (`R04.c2d/1`) | an estate passes only once a holder dies |
| B32.33 (`R04.c2`) | B37.10 (`R04.c2d/1`) | a landed claim follows a death |
| B11F1.09 (`R04.c6/2`) | B50.02 (`R04.c3/2`) | relief by `requisition` is refused until the licence route exists |
| the era-turn line and the strife line (`R01.era`, `R01.motion`) | a spell Event (B98.29, `R04.c6/2`) and a war the realm fights (`R04.c4/2`) | the era and strife lines need an emitter |
| R04.c3j's case line and "a verdict read by a later act" | B36.07 (`R01.readers`) | the case thread is the reader |
| R04.c4w's lines ("the beaten side leaves", `seize_place`) | a Won field in the realm (`R04.c4`'s `field.won` line) | a 0 cannot tell "no retreat" from "no Won field" |
| S-R06's ARC-47 line; S-R07's rival, kin and loser lines | B39.37 (`R04.c1/1`); B32.33, B37p.02 (`R04.c2`); B23.18 (`R04.c4w`) | rows that serve one requirement on another's track (§2.1) |

### Every arrow

**The 41 arrows that no other path implies:**

| from | to | because |
|---|---|---|
| `R01.era/1` | `R01.era/2` | same track, in order |
| `R01.era/1` | `R01.motion/1` | B51.01 needs B38.57; B51.04 needs B38.04; B51.06 needs B38.59 (+1) |
| `R01.era/1` | `R04.c1/2` | B38.75 needs B38.04; B38.75 needs B38.05; B38.75 needs B38.58 (+5) |
| `R01.era/1` | `R07.ch` | B38.07 needs B38.04 |
| `R01.era/2` | `R01.era/3` | same track, in order |
| `R01.era/2` | `R01.motion/2` | B51.05 needs B11F2.07 |
| `R01.motion/1` | `R01.motion/2` | B51.05 needs B21s.04; B51.05 needs B51.04; B51.05 needs B51.06 (+5) |
| `R01.readers` | `R01.era/3` | B38.71 needs B36.14 |
| `R01.readers` | `R04.c1/2` | B38.76 needs B36.06 |
| `R04.c1/1` | `R04.c1/2` | same track, in order |
| `R04.c1/1` | `R04.c1g` | GO.08 needs GO.07e; GO.08 needs B41.13 |
| `R04.c2d/1` | `R04.c2d/2` | same track, in order |
| `R04.c3/1` | `R01.motion/1` | B51.01 needs S-R04.c3.07; B51.06 needs S-R04.c3.07 |
| `R04.c3/1` | `R04.c3/2` | B28.04 needs B28.02; B28.08 needs B28.02; B28.09 needs B28.02 (+3) |
| `R04.c3/1` | `R04.c5` | B28.06 needs B28.02; B28.06 needs B28.05; B28.37 needs B28.05 |
| `R04.c3/2` | `R01.era/3` | S-R01.motion.02 needs B28.09 |
| `R04.c3/2` | `R01.motion/2` | B51.15 needs B50.02; B51.15 needs B51.20 |
| `R04.c3/2` | `R04.c3/3` | B28.13 needs B28.09; B28.31 needs B28.09; B50.03 needs B50.02 (+5) |
| `R04.c3j/1` | `R04.c3j/2` | B44.02 needs S-R04.c3.01; same track, in order |
| `R04.c4/1` | `R04.c4/2` | B22.37 needs B22.29; AUD-L09b-05 needs B22.29; same track, in order |
| `R04.c4/1` | `R04.c4w` | B23.04 needs B22.28; B23.04 needs B22.30; B23.10 needs B22.29 (+5) |
| `R04.c5` | `R04.c2d/2` | B37.16 needs B37.14 |
| `R04.c6/1` | `R01.era/2` | B11F2.02 needs B11F1.01 |
| `R04.c6/1` | `R04.c4/2` | B22.11 needs B22.06; B22.11 needs B22.08; B98.55 needs B98.33 |
| `R04.c6/1` | `R04.c6/2` | B11F1.02 needs B11F1.01; B98.28 needs B47.08; B98.43 needs B11F1.01 (+1) |
| `R08.in/1` | `R03.in` | S-R03.01 needs S-R08.02 |
| `R08.in/1` | `R04.c3/2` | B51.20 needs B51.17 |
| `R08.in/1` | `R04.c6/2` | B11F1.08 needs B51.17 |
| `R08.in/1` | `R08.in/2` | same track, in order |
| `R08.in/2` | `R04.c3/3` | B28.03 needs B43.11 |
| `R09.engine` | `R09.kernel` | GO.04 needs GO.03 |
| `R09.mb` | `R04.c4/2` | B98.39 needs B19.68; B98.40 needs B19.68; B22.36 needs B19.68 |
| `T0.in/1` | `T0.in/2` | B52.04 needs T0.06; T0.05 needs T0.06; same track, in order |
| `T0.mb` | `R04.c5` | B98.38 needs B52.05 |
| `T0.mb` | `R04.c5g` | B30.03 needs B52.06 |
| `T0.mb` | `R09.mb` | B19.67 needs B19.71; S-R09.mb.02 needs B52.05; S-R09.mb.02 needs B52.06 |
| `T0.obs` | `R01.era/1` | B38.64 needs B38.02 |
| `T0.obs` | `R01.readers` | B36.03 needs B36.01; B36.05 needs B36.04; B36.06 needs B36.04 (+6) |
| `T0.obs` | `R04.c1/1` | B39.11 needs B36.16; B39.12 needs B36.16 |
| `T0.obs` | `R04.c2d/1` | B37.04 needs B36.17 |
| `T0.obs` | `R06.ch` | B38.03 needs B38.01; B38.03 needs B38.02 |
