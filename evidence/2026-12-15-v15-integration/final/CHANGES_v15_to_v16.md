# CHANGES v15 to v16

Reference only (CLAUDE.md §0.05); feeds no tool; deleted with this folder. Written 2026-12-15; this is the second version of this file, for the plan as the second Fable rewrote it. It says where every harmonised cluster, every verified-wrong, changed or not-reproduced claim, every challenge item and every finding of the code audit landed in `proposals/2026-12-15-workplan-v16-definitive.md` (five parts), and what changed in the plan's shape. Why each challenge item was accepted, changed or rejected is in `JUDGMENT.md` beside this file.

## 0. What the second pass changed in the first draft

### 0.1 The shape

| first draft | this version | why |
|---|---|---|
| three trunk tracks and one trunk close; no PR merges before the close | three trunk tracks and NO close; the base reading is taken by `T0.obs` on its own branch; `T0.in` lands in two PRs, and `T0.in/1` (three rows) is the only PR every hash-moving PR waits on | Jordan, relayed: lanes not the whole suite; maximal parallelism. The close was a rule of the plan, not of CI (`main` has no required check) |
| the trunk's falsifier: no red but one clause of `test_cr17` | T0.06, the named-reds list: every red with an owner or the ruling that declares it (§4.2) | CHALLENGE I2 (it could never pass: five partition tests are red); Jordan's first note |
| the slate repair `R08.in/1` merges before the 22 PRs that read the realm | a read-gate for every realm line; four PRs of other tracks wait on it to merge, each for a row that needs its roster rows | it edits roster rows and one fixture value, no function another track edits; CHALLENGE P4, P5 |
| a PR merges `main` and re-reads its realm line before every merge; PRs merge one at a time | a reading stands until the same function is edited; no queue | CHALLENGE P1 |
| closes one at a time; each re-runs every conjunct of all nine rows | close readings side by side; each of the 28 distinct commands once, concurrently, one reading per sha; S-R05's commit last | CHALLENGE P2; measured: 30 min 29 s a reading. A-114 itself is Jordan's and stays in force (§11 C13) |
| 23 tracks, 31 PRs, 6 PRs deep, 11 serial steps | 26 tracks, 38 PRs, 4 PRs deep, 7 serial steps | §3.3 |
| `R01.motion` 49 rows; `R04.c3` 49 rows; `R04.c5` 26 rows; `R01.readers` 18 rows | `R01.era` + `R01.motion`; `R04.c3` + `R04.c3j`; `R04.c5` + `R04.c5g`; `T0.obs` (now 9 rows) + `R01.readers` (11) | CHALLENGE P3; §3.10 |
| T0.01 (a report-only CI job); B52.05 adds a CI line; the 13 pins watched by CI | deferred to THE COUNT with the other CI-only items (§1.4.7) | Jordan, relayed: CI advisory until the tracks are built |
| only closers re-record any pin | `T0.in/1` and `T0.mb` re-record the stale sets once; closers the stored pins no lane test reads; a PR re-records a pin its own lane reads (the contact table, the pin vector) | a PR's lanes must be green to merge; CHALLENGE I3, I4 |
| the coordinator arms the 20-minute timer | the coordinator arms nothing; each track session's skill arms its own | CHALLENGE F5; CLAUDE.md §11 |
| S-R04's closer: "the last R04 track to merge" | `R04.c2d` | CHALLENGE F6 |
| THE COUNT "reads" the nine | a pass rule; a statement of what it certifies; CI read again there | CHALLENGE E1, E2 |
| four parts | five: `_part5` is §14, the code audit | Jordan, relayed: fold PR #692 |

### 0.2 Rows

**Moved** (55 + 1): to `T0.obs`: B36.01, B36.02, B36.04, B36.16, B36.17, B38.01, B38.02 (the readers other tracks wait on; B38.01 came from `R01.readers`, where the first draft had put it); to `R04.c3`: B52.03 (from `T0.in`, beside S-R04.c3.07, which needs it); to the new `R01.era`: B11F2.03, B11F2.06, B38.04, B38.05, B38.57, B38.58, B38.59, B38.60, B38.62, B38.63, B38.64, B11F2.02, B11F2.05, B11F2.07, B11F2.08, B11F2.09, S-R01.motion.02, B38.71; to the new `R04.c3j`: S-R04.c3.01, S-R04.c3.02, S-R04.c3.03, S-R04.c3.04, S-R04.c3.05, S-R04.c3.06, B27.13, B27.17, B27.18, B27.26, B27.28, B27.29, B27.32, B27.33, B27.34, B32.22, B32.24, B32.25, B32.26, B33.51, B44.02, B98.93; to the new `R04.c5g`: B30.01, B30.02, B30.03, B30.04, B30.05, B30.06, B30.07. Between PRs of one track: B11F1.01 into `R04.c6/1` (B11F2.02 needs its `site_owner`); S-R08.04 into `R08.in/1` (one slate, one temperature); B51.05, .07, .10, .13, .14 into `R01.motion/2` (B51.05 needs B11F2.07).

**Deferred from placed** (2): B98.15 (its unblock, `fight_estimate`'s `actor_felled` tally, is held by no row: CHALLENGE I12); B98.54 (it reads `entry_stamina`, whose writers are deferred B31's: CHALLENGE I7). Placed 341, deferred 241, cut 75.

**New rows** (3): T0.06 (the named-reds list); AUD-L09b-01 and AUD-L09b-05 (two audit findings, in `R04.c4`). **Rows that left** (2, neither a census row): T0.01 (deferred, CI-only); B52.99 (cut: there is no trunk close).

**Names moved out of the first deletion group to the closing one:** `removal_arm` (B36.01's text keeps it); `telling_privacy` with `confidence.broken` (B98.89 quotes its counts; the held thread rows build on it; deleted only on a "delete" to §11 C1). `decision/score_parts.py`, which the audit lists as dead, goes to the closing group and not the first, because B43.04's reading prints from it.

### 0.3 Edges

| edge | first draft | this version | why |
|---|---|---|---|
| B41.13 → B41.08, .09, .10 | not seen (the range "B41.02 to B41.12" was read as its two ends) | seen; decided NOT AN ORDER under `ED-GO-0010` (§9.1) | CHALLENGE I1 |
| B51.52 → B32.02, .03, .04 | not seen (the same range bug) | READ-GATES, like B32.01 and .05 | found by the fixed reader |
| B19.67 → B19.52 | not seen | counted: 42 edges to unplaced rows, 17 to cut rows | CHALLENGE I11 |
| B11F2.02 → B11F1.01; B51.05 → B11F2.07; B32.04 → B28.09; B39.11 → B36.16; B98.55 → B22.16 | not seen (each is a batch-named clause) | arrows, or in-track orders (§9.2) | CHALLENGE I7 |
| B38.03 → B11F2.03, .06 | not seen | a READ-GATE on `R01.era/2` | CHALLENGE I6 |
| S-R04.c3.06, S-R04.c2.01, .02, S-R04.c5.01, S-R02.03, B98.08, S-R06.ch.04, S-R01.motion.03 → S-R08.02 or .03; B51.18 → B51.17 | merge orders | READ-GATES | `R08.in/1` edits none of their functions |
| B98.94 → B45.03 | a merge order (`T0.in` → `R07.fi`) | NOT AN ORDER: it names a register row's text | read at the clause |
| B36.01 → T0.02 | a merge order | dropped: B36.01's `WHERE` names no function of `arc.py`; both rows are now in `T0.obs` | read at the clause |
| T0.mb → R04.c5, R04.c5g | none | arrows: one key each (the contact table; the field digests) | CHALLENGE I3 |
| T0.in/1 → every PR that moves a hash | the trunk close before every PR | one rule arrow | §3.7 |

### 0.4 Text corrections (CHALLENGE F1 to F4, F6, and what the rewrite found)

- H082 and H162: the display words are B41.11's, not B41.07's. H074: no owner (B98.32 is deferred; §11 C10). H086: H-294 is T0.03's alone. H167: cites the key, not a line. H105: 42 edges, 17 to cut rows.
- `oblige`'s share is of attempted acts (513 of 1,063; 654 of 1,081; 544 of 1,090), wherever it is quoted.
- `knot` is in the aperture's PER VERB table: formed 86, offered 0, at seed 0, two seasons.
- S-R05.02: `Act.contests` and `.stratum` are deleted; the condition v15 set is met.
- B47.04 flips a shipped value on a ledger row that is still `proposed`: listed in §11 (item 11).
- R-04.c1's conjunct command exits 2 on this tree (`--seasons` is required): §4.4, §5, §11 (item 12).
- Five figures now carry their seed, or an `[UNVERIFIED]` tag where none was recorded.
- §13's tag counts are computed over the five parts, and CHECKS 12 compares them.

### 0.5 The code audit (PR #692)

215 findings; the critic left 135 CONFIRMED, 78 PARTLY, 2 REFUTED. Where they went (§14 of the plan has one row for each): 2 rows; 24 conditions on placed rows; 5 already owned; 33 into the deletion group; 5 deferred with the CI-only items; 3 held with threadwork; 1 fixed since (AUD-L12-01, by PR #691); 22 with no action on the critic's own word or a standing ruling; 118 listed as residue and not scheduled.

**Dropped as REFUTED** (the reason is the critic's): AUD-L15b-10 (the docstring does state the scope; rooting the scan on `MODULE_CODE_DIRS` would drop `engine/season` and `engine/dice_engine`); AUD-L16-02 (`config.rebind` IS called, from `systems/mass_battle/sim/variant.py:82`; the `combat.round` half was inconclusive and is not carried).

**Not carried from a PARTLY finding** (the half the critic found wrong): the petition half of AUD-L01a-05 (`PETITION_RECORD_KIND` exists); the holder-query unification of AUD-L01a-06 and AUD-L01b-05 (it cannot work through `edges_of`); the delete option of AUD-L02-05 (the plan switches `notice_arm` on); the delete advice of AUD-L02-09 (the coherence row is held with threadwork); the `eff_ob` and `sigma_space_ob_shift` deletions of AUD-L04-04; the `partition_lookup` deletion of AUD-L05a-09; AUD-L03-10, AUD-L05a-04 and AUD-L05b-06 (`SystemExit` is the loader convention).

## 1. The shape, v15 to v16 (as it now stands)

| v15 | v16 | why |
|---|---|---|
| cut by slice (nine cards), tracks listed under each | cut **by lane** (§7.1 to §7.9), each lane section readable alone; the nine acceptance cards kept as §5 | Jordan: by lane, interdependencies checked |
| one serial trunk `T0`, and no track merges before it | three trunk tracks (`T0.in`, `T0.mb`, `T0.obs`), no trunk close, one small PR (`T0.in/1`) ahead of the PRs that move a hash | §3.6, §3.7 |
| a track is one PR | ten tracks land in two or three numbered PRs; 38 PRs in all | a dependant waits on a few rows |
| merge order: T0, slate repair, deletion group, then whole tracks in a partial order (no valid order as written: five two-track cycles and one loop of eight) | arrows between PRs, computed, no cycle; the longest chain is 4 PRs | §3 |
| S-R07 closes after S-R04 closes; the deletion group merges third; closes one at a time | S-R07's reading waits on four PRs; the deletion group merges when ready; close readings side by side | §3.6 |
| edges read from `DEPENDS ON` lines cut at the first `EXISTS-IN-TREE` clause (502 edges) | the whole line read, ranges expanded; 129 more edges to open rows found, and the ones that are not orders named | the cut had hidden real edges |
| the whole suite at a close; CI as the gate | the lanes a diff reaches; CI advisory until THE COUNT | CLAUDE.md §0.4; Jordan, relayed 2026-12-15 |

**Rows moved by the first draft** (17; three of them moved on in the second pass, §0.2): B38.01 to `T0.obs`; B37.11 to `R04.c5`; B37.12 to `R04.c5`; B22.13 to `R04.c6`; B47.08 to `R04.c6`; B36.07 to `R01.readers`; B39.37 to `R04.c1`; B28.14 to `R04.c3`; B98.92 to `R04.c3`; B32.33 to `R04.c2`; B37p.02 to `R04.c2`; B23.18 to `R04.c4w`; B23.13 to `R04.c4`; B23.14 to `R04.c4`; B44.02 to `R04.c3j`; B37p.04 to `R04.c2d`; B37p.05 to `R04.c2d`.

**Rows moved by the first fold (r1) and kept** (8): B51.21 to `R01.motion`; B38.71 to `R01.era`; B51.13 to `R01.motion`; B51.14 to `R01.motion`; B41.06 to `R04.c1`; B37p.01 to `R04.c2`; B28.03 to `R04.c3`; B98.14 to `R02.ch`.

**Rows re-entered from deferred** (20), **deferred** (6), **cut** (2), **done on `main`** (2): listed under the table of §9.

**New rows of v16:** T0.05 (red triage; PR #688 WP-4); T0.06 (the named reds); S-R01.motion.04 (a `duty.*` kind for a matured term); S-R04.c2.06 (the plot terminal, design only); S-R04.c5.06 (the reach reading); AUD-L09b-01, AUD-L09b-05. New rows of the first fold, kept: T0.04; S-R01.readers.01; S-R01.motion.02, .03; S-R04.c2.04, .05; S-R04.c3.06, .07; S-R04.c4.05; S-R04.c6.03, .05; S-R04.c7.05; S-R06.ch.03, .04; S-R09.mb.02 to .04. Not carried from the PRs because already on `main`: PR #688's T0.04 (unarmed fixtures) and S-R04.c5.05 (`fight.refused`).

## 2. The 247 harmonised clusters

| cluster | disposition | owner in v16 | status |
|---|---|---|---|
| H001 | OBSERVER-REPAIR | T0.02 (extended) | planned in `T0.obs` |
| H002 | OBSERVER-REPAIR | T0.02 (extended) | planned in `T0.obs` |
| H003 | FALSIFIER-REPAIR | B36.14 (card line) | planned in `R01.readers` |
| H004 | CONDITION-ON-POSITION | B52.01 | planned in `T0.in` |
| H005 | CONDITION-ON-POSITION | B52.03 | planned in `R04.c3` |
| H006 | CONDITION-ON-POSITION | B52.05 (+B19.71) | planned in `T0.mb` |
| H007 | REGISTER-ROW | T0.03 | planned in `T0.in` |
| H008 | REGISTER-ROW | B52.02 | planned in `T0.in` |
| H009 | REGISTER-ROW | B52.02 | planned in `T0.in` |
| H010 | TEXT-CORRECTION | §1.1 realm line | landed in the plan's rules (§1) or cards |
| H011 | READING | — | reading; no build |
| H012 | FALSIFIER-REPAIR | S-R01 card (2) | planned: R01.motion |
| H013 | READING | — | reading; no build |
| H014 | CONDITION-ON-POSITION | B36.06 | planned in `R01.readers` |
| H015 | FALSIFIER-REPAIR | B36.06 | planned in `R01.readers` |
| H016 | CONDITION-ON-POSITION | B36.06, B51.14 | planned in `R01.readers` |
| H017 | CONDITION-ON-POSITION | B36.04 | planned in `T0.obs` |
| H018 | CONDITION-ON-POSITION | B36.08 | planned in `R01.readers` |
| H019 | FALSIFIER-REPAIR | S-R04.c1 card | planned: R04.c1 |
| H020 | CONDITION-ON-POSITION | B36.14 | planned in `R01.readers` |
| H021 | FALSIFIER-REPAIR | B36.14, B36.15 | planned in `R01.readers` |
| H022 | FALSIFIER-REPAIR | B36.01 | planned in `T0.obs` |
| H023 | TEXT-CORRECTION | B36.01, B36.14 | planned in `T0.obs` |
| H024 | CONDITION-ON-POSITION | B36.16 | planned in `T0.obs` |
| H025 | POSITION-NEW | S-R01.01 | planned: R01.readers |
| H026 | CONDITION-ON-POSITION | S-R08.04 close reading; B51.14 | planned in `R08.in` |
| H027 | FALSIFIER-REPAIR | B98.12, B36.16 | planned in `R06.ch` |
| H028 | TEXT-CORRECTION | — | planned: R01.readers |
| H029 | READING | — | reading; no build |
| H030 | CONDITION-ON-POSITION | B21s.04, B38.60 | planned in `R01.motion` |
| H031 | TEXT-CORRECTION | — | landed in the plan's rules (§1) or cards |
| H032 | FALSIFIER-REPAIR | S-R01 card (2) | planned: R01.motion |
| H033 | POSITION-NEW | S-R01.02 (provisional) | planned: R01.motion |
| H034 | READING | — | reading; no build |
| H035 | CONDITION-ON-POSITION | B51.01, B51.06 | planned in `R01.motion` |
| H036 | CONDITION-ON-POSITION | B51.04, B51.08 | planned in `R01.motion` |
| H037 | POSITION-NEW | S-R01.03 (provisional) | planned: R01.motion |
| H038 | CONDITION-ON-POSITION | B28.04, B28.02 | planned in `R04.c3` |
| H039 | CONDITION-ON-POSITION | B51.11, B38.84 | planned in `R01.motion` |
| H040 | CONDITION-ON-POSITION | B51.15, B51.16 | planned in `R01.motion` |
| H041 | CONDITION-ON-POSITION | B38.57, B38.58, B38.59 | planned in `R01.era` |
| H042 | CONDITION-ON-POSITION | B38.59 | planned in `R01.era` |
| H043 | FALSIFIER-REPAIR | S-R01 card (2) | planned: R01.motion |
| H044 | FALSIFIER-REPAIR | S-R01 card | planned: R01.motion + R01.readers |
| H045 | TEXT-CORRECTION | B51.01-.19 | planned in `R01.motion` |
| H046 | TEXT-CORRECTION | B98.42, B98.77, B98.29, B98.31 | planned in `R01.motion` |
| H047 | TEXT-CORRECTION | B11F2.10, B11F2.11 | planned: R01.motion |
| H048 | ROW-MOVE | B51.13, B51.14, B38.71 | planned in `R01.motion` |
| H049 | TEXT-CORRECTION | S-R05.03 | planned in `R05.del` |
| H050 | FALSIFIER-REPAIR | B98.08 | planned in `R02.ch` |
| H051 | TEXT-CORRECTION | B98.08 | planned in `R02.ch` |
| H052 | TEXT-CORRECTION | R02.ch hot keys | planned: R02.ch |
| H053 | ROW-MOVE | B98.14 (from R06.ch); S-R02.01 deleted | planned in `R02.ch` |
| H054 | CONDITION-ON-POSITION | B98.14 | planned in `R02.ch` |
| H055 | CONDITION-ON-POSITION | B98.15 | deferred with B98.15 (§9) |
| H056 | TEXT-CORRECTION | B98.15 | deferred: B98.15 (§9); its unblock is held by no row |
| H057 | FALSIFIER-REPAIR | B98.08 | planned in `R02.ch` |
| H058 | REGISTER-ROW | S-R02.02 | planned in `R02.ch` |
| H059 | TEXT-CORRECTION | S-R02.03 | planned in `R02.ch` |
| H060 | OBSERVER-REPAIR | T0.02 (D table: memory read) | planned in `T0.obs` |
| H061 | FALSIFIER-REPAIR | R-02.b reading | planned: R02.ch (closer) |
| H062 | THREADWORK-HELD | S-R02 card | held with threadwork (§11 C1) |
| H063 | CONDITION-ON-POSITION | S-R03.01 | planned in `R03.in` |
| H064 | TEXT-CORRECTION | S-R03.01 | planned in `R03.in` |
| H065 | FALSIFIER-REPAIR | S-R03.01 | planned in `R03.in` |
| H066 | CONDITION-ON-POSITION | S-R03.01, S-R03.02, S-R03.03 | planned in `R03.in` |
| H067 | CONDITION-ON-POSITION | S-R03.02 | planned in `R03.in` |
| H068 | CONDITION-ON-POSITION | S-R03.02 (with S-R02.02) | planned in `R03.in` |
| H069 | FALSIFIER-REPAIR | B36.09 | planned in `R03.in` |
| H070 | READING | — | reading; no build |
| H071 | DROP | — | cut: documented design D-21; nothing to build (ladder 3) |
| H072 | FALSIFIER-REPAIR | R-03.a | planned: R03.in (closer) |
| H073 | READING | — | reading; no build |
| H074 | TEXT-CORRECTION | — (B98.32 is deferred) | held for Jordan: §11 C10 (v16 neither drafts nor builds it; no row) |
| H075 | TEXT-CORRECTION | R-04.a | planned: S-R04 closer |
| H076 | READING | R-04.a | reading; no build |
| H077 | FALSIFIER-REPAIR | S-R04.c1.01 | planned in `R04.c1` |
| H078 | ROW-MOVE | B41.06 (from COUNT) | planned in `R04.c1` |
| H079 | TEXT-CORRECTION | GO.07 | planned in `R04.c1` |
| H080 | FALSIFIER-REPAIR | B22.13 | planned in `R04.c6` |
| H081 | TEXT-CORRECTION | GO.08 | planned in `R04.c1g` |
| H082 | CONDITION-ON-POSITION | B41.11 | planned in `R04.c1` |
| H083 | CONDITION-ON-POSITION | B28.03 | planned in `R04.c3` |
| H084 | CONDITION-ON-POSITION | S-R04.c2.02 | planned in `R04.c2` |
| H085 | READING | B37.17, B43.04 | reading; no build (read on `R04.c2d`) |
| H086 | REGISTER-ROW | T0.03 (H-294); `R04.c2`'s B43.04 (H-259, H-615 (2)) | planned in `T0.in` (H-294) and `R04.c2` (H-259, H-615 (2)): one owner each |
| H087 | POSITION-NEW | S-R04.c2.04 | planned in `R04.c2` |
| H088 | DROP | — | cut: optional by its own text; no row edits `_eff_requisition` (ladder 5) |
| H089 | POSITION-NEW | S-R04.c2.05 (waiting) | planned in `R04.c2` |
| H090 | READING | B43.04 | reading; no build (read on `R04.c2`) |
| H091 | REGISTER-ROW | — | planned: a register or ledger row (T0.03, or adoption §12) |
| H092 | POSITION-NEW | S-R04.c6.05 (waiting) | planned in `R04.c6` |
| H093 | READING | — | reading; no build |
| H094 | RULING-FOR-JORDAN | — | held for Jordan: §11, design calls held |
| H095 | DROP | — | cut: hand-built only, deliberate, or one cause (ladder 3) |
| H096 | REGISTER-ROW | — | planned: a register or ledger row (T0.03, or adoption §12) |
| H097 | CONDITION-ON-POSITION | B22.31 | planned in `R04.c4` |
| H098 | ROW-MOVE | B37p.01 (from R07.ch) | planned in `R04.c2` |
| H099 | TEXT-CORRECTION | B37p.03, B32.33 | planned in `R04.c2` |
| H100 | RULING-FOR-JORDAN | S-R04.c2.06 (design only, waits) | held for Jordan: §11 C7 |
| H101 | READING | B37.01-.19 | reading; no build (read on `R04.c2d`) |
| H102 | FALSIFIER-REPAIR | B37.10 | planned in `R04.c2d` |
| H103 | FALSIFIER-REPAIR | B37.10, B37p.03 | planned in `R04.c2d` |
| H104 | TEXT-CORRECTION | B37p.05, B37.10 | planned in `R04.c2d` |
| H105 | TEXT-CORRECTION | B32.14, B32.21, B98.60, B23.08, B23.10, B38.88, B51.07, B36.14, B38.71 and others | planned in `R04.c2` |
| H106 | TEXT-CORRECTION | — | landed in the plan's rules (§1) or cards |
| H107 | ROW-MOVE | B28.03 (from R04.c2) | planned in `R04.c3` |
| H108 | ROW-MOVE | B51.21 (from R04.c3) | planned in `R01.motion` |
| H109 | TEXT-CORRECTION | — | landed in the plan's rules (§1) or cards |
| H110 | TEXT-CORRECTION | B22.04, B22.07, B23.09 | planned in `R04.c4` |
| H111 | TEXT-CORRECTION | — | landed in the plan's rules (§1) or cards |
| H112 | POSITION-NEW | S-R04.c3.06 (was SCPC-1) | planned in `R04.c3j` |
| H113 | CONDITION-ON-POSITION | B28.36 | planned in `R04.c3` |
| H114 | TEXT-CORRECTION | S-R04.c3.03 | planned in `R04.c3j` |
| H115 | READING | — | reading; no build |
| H116 | CONDITION-ON-POSITION | B27.13, B27.26, B27.34, B36.07 | planned in `R04.c3j` |
| H117 | POSITION-NEW | S-R04.c7.05 (provisional) | planned in `R04.c7` |
| H118 | TEXT-CORRECTION | B44.02 | planned in `R04.c3j` |
| H119 | FALSIFIER-REPAIR | B36.07 | planned in `R01.readers` |
| H120 | FALSIFIER-REPAIR | R-04.c3 | planned: R04.c3 (closer) |
| H121 | FALSIFIER-REPAIR | R-04.c7 | planned: R04.c7 |
| H122 | FALSIFIER-REPAIR | B26.12 | planned in `R04.c7` |
| H123 | TEXT-CORRECTION | S-R04.c7.01 | planned in `R04.c7` |
| H124 | TEXT-CORRECTION | S-R04.c3.01 first | planned in `R04.c3j` |
| H125 | READING | B51.20 | reading; no build (read on `R04.c3`) |
| H126 | CONDITION-ON-POSITION | B28.02, B28.09 | planned in `R04.c3` |
| H127 | POSITION-NEW | S-R04.c3.07 (was SCPC-2) | planned in `R04.c3` |
| H128 | DROP | — | cut: lying is covered: record, contradicted tellers, caught (ladder 3) |
| H129 | DROP | — | cut: ruled and built (A-79, A-80, H-695); the backstep size is §11 item 8 (ladder 1) |
| H130 | TEXT-CORRECTION | — | landed in the plan's rules (§1) or cards |
| H131 | DROP | — | cut: reachability not shown; the ceiling is deliberate (H-213); no guard (ladder 3) |
| H132 | DROP | — | cut: one round, then stop (CLAUDE.md §0; ladder 4) |
| H133 | CONDITION-ON-POSITION | B28.34, B28.35 | planned in `R04.c3` |
| H134 | ROW-MOVE | B26.07, B26.09 (from deferred) | planned in `R04.c7` |
| H135 | FALSIFIER-REPAIR | S-R04.c4.01, c4 card | planned in `R04.c4` |
| H136 | READING | c4 card | reading; no build |
| H137 | CONDITION-ON-POSITION | B22.21, B22.23, B22.33 | planned in `R04.c4` |
| H138 | DROP | — | cut: departs, as ruled (LF-3; ladder 1) |
| H139 | CONDITION-ON-POSITION | B22.29 | planned in `R04.c4` |
| H140 | POSITION-NEW | S-R04.c4.05 (provisional) | planned in `R04.c4w` |
| H141 | TEXT-CORRECTION | S-R04.c4.02 | planned in `R04.c4w` |
| H142 | FALSIFIER-REPAIR | c4w card | planned: R04.c4w |
| H143 | FALSIFIER-REPAIR | S-R04.c4.03 | planned in `R04.closer` |
| H144 | OBSERVER-REPAIR | S-R07.01 (R-07.c) | planned in `R07.ch` |
| H145 | TEXT-CORRECTION | B98.44, B98.53, B98.29, B98.30, B98.31, B98.95 | planned in `R04.c4` |
| H146 | CONDITION-ON-POSITION | B22.36 (PR's S-R04.c4.04 withdrawn) | planned in `R04.c4` |
| H147 | CONDITION-ON-POSITION | S-R09, S-R04 closers | planned: R09.mb / S-R04 closer |
| H148 | CONDITION-ON-POSITION | S-R04.c5.01 (with S-R08.03) | planned in `R04.c5` |
| H149 | FALSIFIER-REPAIR | B28.07, B28.38, S-R04.c5.01 | planned in `R04.c5` |
| H150 | CONDITION-ON-POSITION | B28.06 | planned in `R04.c5` |
| H151 | CONDITION-ON-POSITION | B37p.05 | planned in `R04.c2d` |
| H152 | CONDITION-ON-POSITION | B28.07, B28.37 | planned in `R04.c5` |
| H153 | READING | B37p.04 | reading; no build (read on `R04.c2d`) |
| H154 | FALSIFIER-REPAIR | B37p.05 line | planned in `R04.c2d` |
| H155 | FALSIFIER-REPAIR | B28.07 line | planned in `R04.c5` |
| H156 | ROW-MOVE | B30 grid rows (from deferred) | planned: R04.c5 |
| H157 | TEXT-CORRECTION | S-R04.c5.04 (dropped), B98.38 | built: PR #682 closed H-350; the row leaves the plan |
| H158 | DROP | — | cut: owned by S-R04.c5.02, .03 under the flee ruling (ladder 1) |
| H159 | CONDITION-ON-POSITION | B11F1.08-.11 | planned in `R04.c6` |
| H160 | FALSIFIER-REPAIR | B11F1.09, c6 card | planned in `R04.c6` |
| H161 | CONDITION-ON-POSITION | B11F1.09 | planned in `R04.c6` |
| H162 | CONDITION-ON-POSITION | B41.11; c6 card | planned in `R04.c1` |
| H163 | FALSIFIER-REPAIR | B98.31, c6 card | planned in `R04.c6` |
| H164 | FALSIFIER-REPAIR | R-04.c6 | planned: R04.c6 (closer) |
| H165 | TEXT-CORRECTION | B11F1.08 | planned in `R04.c6` |
| H166 | TEXT-CORRECTION | — | landed in the plan's rules (§1) or cards |
| H167 | TEXT-CORRECTION | B22.06 | planned in `R04.c6` |
| H168 | CONDITION-ON-POSITION | S-R04.c6.01 (absorbs PR's S-R04.c6.04) | planned in `R04.c6` |
| H169 | POSITION-NEW | S-R04.c6.03 | planned in `R04.c6` |
| H170 | DROP | — | cut: each named gap is owned by a placed row (ladder 3) |
| H171 | CONDITION-ON-POSITION | B51.17, B51.18 | planned in `R08.in` |
| H172 | READING | §9 convene | reading; no build |
| H173 | READING | S-R05.06 | reading; no build (read on `R05.del`) |
| H174 | TEXT-CORRECTION | S-R05.06, S-R05.05 | planned in `R05.del` |
| H175 | FALSIFIER-REPAIR | R-05.b | planned: R05.del |
| H176 | READING | — | reading; no build |
| H177 | READING | S-R05.06 | reading; no build (read on `R05.del`) |
| H178 | TEXT-CORRECTION | S-R05.06 | planned in `R05.del` |
| H179 | THREADWORK-HELD | B35.* | held with threadwork (§11 C1) |
| H180 | THREADWORK-HELD | S-R05.05, S-R05.01 | held with threadwork (§11 C1) |
| H181 | TEXT-CORRECTION | S-R05.03 | planned in `R05.del` |
| H182 | TEXT-CORRECTION | R05.del | landed: `R05.del`'s write set (§7.1) |
| H183 | TEXT-CORRECTION | S-R05.04 | planned in `R05.del` |
| H184 | TEXT-CORRECTION | S-R05.01 | planned in `R05.del` |
| H185 | TEXT-CORRECTION | S-R05.02 | planned in `R05.del` |
| H186 | FALSIFIER-REPAIR | S-R05.01, S-R05.06 | planned in `R05.del` |
| H187 | TEXT-CORRECTION | S-R05.01, B98.16 | planned in `R05.del` |
| H188 | READING | — | reading; no build |
| H189 | CONDITION-ON-POSITION | B38.03 | planned in `R06.ch` |
| H190 | POSITION-NEW | S-R06.04 (provisional) | planned in `R06.ch` |
| H191 | READING | R-06.a | reading; no build |
| H192 | CONDITION-ON-POSITION | B45.01 | planned in `R06.ch` |
| H193 | POSITION-NEW | S-R06.03 (provisional; IN block) | planned in `R06.ch` |
| H194 | CONDITION-ON-POSITION | B98.88 | planned in `R06.ch` |
| H195 | FALSIFIER-REPAIR | B98.88 line | planned in `R06.ch` |
| H196 | CONDITION-ON-POSITION | B39.37 | planned in `R04.c1` |
| H197 | TEXT-CORRECTION | B38.14 | planned in `R06.ch` |
| H198 | TEXT-CORRECTION | S-R06.01 | planned in `R06.ch` |
| H199 | TEXT-CORRECTION | B98.88, B38.07, B38.01, B98.32 | planned in `R06.ch` |
| H200 | OBSERVER-REPAIR | S-R07.01 (F1) | planned in `R07.ch` |
| H201 | CONDITION-ON-POSITION | B32.33 | planned in `R04.c2` |
| H202 | RULING-FOR-JORDAN | S-R07.02 | held for Jordan: §11 C8 |
| H203 | CONDITION-ON-POSITION | B38.07 | planned in `R07.ch` |
| H204 | CONDITION-ON-POSITION | B98.48 | planned in `R07.ch` |
| H205 | CONDITION-ON-POSITION | B37p.01, B37p.02 | planned in `R04.c2` |
| H206 | CONDITION-ON-POSITION | B45.05 | planned in `R07.ch` |
| H207 | FALSIFIER-REPAIR | B98.17 | planned in `R07.fi` |
| H208 | FALSIFIER-REPAIR | S-R07 card | planned: R07.ch / R07.fi |
| H209 | CONDITION-ON-POSITION | B44.09 | planned in `R07.fi` |
| H210 | TEXT-CORRECTION | B98.94 | planned in `R07.fi` |
| H211 | TEXT-CORRECTION | R07.ch | landed in the plan's rules (§1) or cards |
| H212 | CONDITION-ON-POSITION | S-R08.01, S-R08.02 | planned in `R08.in` |
| H213 | FALSIFIER-REPAIR | S-R08 card | planned: R08.in |
| H214 | TEXT-CORRECTION | S-R08 Outcome | planned: R08.in |
| H215 | TEXT-CORRECTION | S-R08.02 | planned in `R08.in` |
| H216 | CONDITION-ON-POSITION | S-R08.01 | planned in `R08.in` |
| H217 | CONDITION-ON-POSITION | B43.11 | planned in `R08.in` |
| H218 | FALSIFIER-REPAIR | S-R08.04 | planned in `R08.in` |
| H219 | CONDITION-ON-POSITION | S-R06.04 | planned in `R06.ch` |
| H220 | TEXT-CORRECTION | B47.04 | planned in `R08.in` |
| H221 | FALSIFIER-REPAIR | S-R08.03 | planned in `R08.in` |
| H222 | FALSIFIER-REPAIR | S-R08 falsifier 3 | planned: R08.in |
| H223 | TEXT-CORRECTION | B51.17, S-R08.03 | planned in `R08.in` |
| H224 | TEXT-CORRECTION | S-R08.05 | landed: `R08.in`'s card (§7.1) names `roll.py::obstacle` and no longer `score_parts.py`, which goes in S-R05.06 after B43.04's reading |
| H225 | TEXT-CORRECTION | S-R08.03 | planned in `R08.in` |
| H226 | FALSIFIER-REPAIR | S-R09.01, R-09.b | planned in `R09.engine` |
| H227 | READING | S-R09 closer | reading; no build |
| H228 | TEXT-CORRECTION | GO.04 | planned in `R09.kernel` |
| H229 | TEXT-CORRECTION | R09.mb | landed: `R09.mb`'s write set (§7.5) |
| H230 | FALSIFIER-REPAIR | B19.68 | planned in `R09.mb` |
| H231 | FALSIFIER-REPAIR | S-R09 card | planned: R09.mb |
| H232 | READING | GO.03, GO.04 | reading; no build (read on `R09.engine`) |
| H233 | READING | S-R09 card | reading; no build |
| H234 | POSITION-NEW | S-R09.02 | planned: R09.mb |
| H235 | POSITION-NEW | S-R09.03 | planned: R09.mb |
| H236 | POSITION-NEW | S-R09.04 | planned: R09.mb |
| H237 | RULING-FOR-JORDAN | ED-MB-0115 | held for Jordan: §11 C5 |
| H238 | CONDITION-ON-POSITION | B19.67 (ED-MB-0116) | planned in `R09.mb` |
| H239 | TEXT-CORRECTION | S-R09 card | planned: R09.mb |
| H240 | REGISTER-ROW | — | planned: a register or ledger row (T0.03, or adoption §12) |
| H241 | DROP | — | cut: each overlap is carried by its own cluster |
| H242 | DROP | — | cut: procedure and extractor notes, carried by the clusters they name |
| H243 | DROP | — | cut: scar saturation is owned by B98.08's cap (§11 C6; ladder 3) |
| H244 | DROP | — | cut: out of scope or not defects (ladder 3) |
| H245 | RULING-FOR-JORDAN | — | held for Jordan: §11 C1 |
| H246 | RULING-FOR-JORDAN | — | held for Jordan: §11 C2 |
| H247 | RULING-FOR-JORDAN | — | held for Jordan: §11 C3 |

## 3. The 27 clusters of PR #688 and the era, regime and strife file (131 rows)

| cluster | rows | status | where it landed |
|---|---|---|---|
| K01 | PC688-1, 6, 26, 38, 39, 40, 48, 56, 61, 67 | built | PR #682 corrected the row and the ranks; S-R04.c5.04 leaves the plan; the rank order and `kit_of`'s holdings-before-residence order join §11's drafted-content list |
| K02 | PC688-2, 13, 33, 52, 60, 70 | planned | R04.c5's realm line quotes the four funnel counts for `fight`, `accept`, `capture`, `challenge`; B28.07, B37.13 own the verb |
| K03 | PC688-3, 10, 12, 14, 15, 34, 35, 36, 37, 43 | cut | ladder steps 1 and 3: ruled (Jordan, 2026-06-02) or deliberate; nothing to build |
| K04 | PC688-4, 5, 16, 17, 18, 19, 20, 21, 22, 23, 31, 32, 46, 51, 58, 62, 63, 71, 72, 73, 74, 75, 76 | planned | T0.05 (T0.in); the partition gate is re-run by T0.mb after the contact table's export and read by R09.mb |
| K05 | PC688-7, 53, 55 | planned | T0.03 trims them; new rows come only from a track's block (§4.5) |
| K06 | PC688-8, 27, 28, 41, 49, 59, 68 | built | PR #682 renamed it `fight.refused`; the realm hash did not move (seed 0, two seasons). Two of its named falsifiers sit in tests that already fail at `fight` formation: T0.05 re-arms them |
| K07 | PC688-9, 44, 45, 77 | held for Jordan | §11 C11; S-R04.c5.06 reads it at B37.18; no re-tune is built |
| K08 | PC688-11 | planned | S-R04.c5.02, .03 (design first; does not gate S-R04's close) |
| K09 | PC688-29, 42, 50, 57, 64, 69 | built | PR #682 added it (two fixtures were computed by hand where no generator was found, a departure its own plan flagged); whether amended P15 reaches module-scale fixtures is §11 item 7 |
| K10 | PC688-30 | planned | T0.06 runs every lane once to name the reds; each trunk track then runs the lanes its own diff reaches |
| K11 | PC688-54 | built | PR #682 merged first; T0.03 deletes the rewritten H-263 and H-350 rows |
| K12 | PC688-24, 25 | reading | no build |
| K13 | PC688-47 | reading | §1.4.9's generated-file rule names it; no row owns a fix `[UNVERIFIED: the PR's reading, not re-run]` |
| K14 | PC688-65, 66 | reading | §13 |
| K15 | ERS-1, 2, 11, 26, 27, 39, 40, 49 | planned | B51.06 (`R01.motion/1`), read-gated on a B38.59 condition emitter |
| K16 | ERS-3, 10, 12, 13, 32, 41, 50, 51 | planned | B38.57 to .59 with the war-reader edit `[ASSUMPTION; Jordan to correct]`; B51.01's line is HAND until B51.52's Record route |
| K17 | ERS-4, 5, 14, 24, 28, 35, 36, 42, 46 | planned | B38.60 as written, plus its covenant clause in R01.era/3 after B28.09; S-R01.motion.02. To Jordan only if the clause cannot avoid touching `concludes` (§11) |
| K18 | ERS-6, 22, 23, 30, 43 | planned | S-R01.motion.04 (a `duty.*` kind in `never`) `[ASSUMPTION; Jordan to correct]`; B21s.04's instrument refinement |
| K19 | ERS-7, 15, 34, 44 | planned | B21s.04 reclassed MOVER where a kind enters `opens` or `joins`; default placements drafted `[ASSUMPTION; Jordan to correct]` |
| K20 | ERS-9, 21, 45 | cut | B38.61 and B98.77 are cut (ladder step 1); no code to delete: the setting does not exist |
| K21 | ERS-16, 37, 38 | reading | no build |
| K22 | ERS-17, 18, 48 | reading | their own realm lines (R01.motion) |
| K23 | ERS-8, 19, 20 | reading | no build |
| K24 | ERS-25 | held for Jordan | §11 C12 |
| K25 | ERS-29, 31, 54 | reading | §13: `[UNVERIFIED]`, dumps not kept |
| K26 | ERS-33 | planned | S-R01's falsifier (2) control restated; a read-gate on R04.c6's B98.29 |
| K27 | ERS-47, 52, 53 | planned | the regime-and-strife lines of `R01.motion` and the era-turn line of `R01.era` `[ASSUMPTION; Jordan to correct]`; regime as a camp of shared opinion is untraced `[GAP]` (§11 C3) |

## 4. Every WRONG, CHANGED and NOT REPRODUCED verifier row

67 rows of V01 to V11 (results that are not a plain CONFIRMED or UNVERIFIABLE, including "confirmed with a correction"). UNVERIFIABLE rows are carried only as `[UNVERIFIED]`; §13 of the plan lists them by horizon.

| claim | verifier result | how v16 reflects it |
|---|---|---|
| V01-05 | CONFIRMED (unit correction) | corrected: B36.04's row says 6 of the 15 close-cell writes, by 13 Events |
| V01-10 | CONFIRMED (line numbers CHANGED) | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V01-24 | CHANGED | carried at its new value: the era-turn line is on R01.era's card and the regime-and-strife lines on R01.motion's (§7.2) |
| V01-35 | CHANGED | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V01-37 | CONFIRMED (premise false) | corrected: B51.06 is a MOVER and waits on no docket; the 1,012-call reading is on its row |
| V01-44 | CONFIRMED (BR-1 step 4 as written is wrong) | removed: no kind leaves `concludes`; B38.60's covenant clause replaces the list move |
| V01-51 | WRONG (overstated) | a statement of a source document retired at adoption; no plan text carries it (S-R01.motion.04 names the three `duty.*` kinds that are in `never`) |
| V01-55 | WRONG (at seed 0) | corrected: R04.c4's line states the fields as read (1, 0, 0; unopposed 1, 1, 2) and no "0 as today" control |
| V01-62 | NOT REPRODUCED (rank); mechanism CONFIRMED | removed: no rank is claimed for `conspire`; §11 C7 quotes its counts |
| V01-69 | NOT REPRODUCED | a statement of a source document retired at adoption; no plan text carries it |
| V02-C85 | WRONG | removed: "seven to eight" is gone; R03.in's card gives 16.2% and 12.5%, tagged `[UNVERIFIED]` |
| V03-04 | WRONG | corrected: §11 C10 says v15 listed `management_orders` as drafted content |
| V03-13 | WRONG | removed: the "4 of 9" record is not carried; R-04.a's card states the five verbs at via 0 as read on merged `main` |
| V03-42 | WRONG | corrected: B28.03's owner is `loop/effects_migration.py::_eff_comply`, and no `_eff_evade_defy` exists |
| V03-50 | CHANGED | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V03-55 | WRONG | corrected: S-R04.c2.05 says 9 of 34 seats are elected |
| V03-65 | NOT REPRODUCED | removed: PR #683's revoke rates are not carried |
| V03-67 | NOT REPRODUCED | removed: "5 of 27" is not carried; `confer` reads 9, 13, 5 executed of 27, 35, 22 attempted |
| V03-70 | WRONG | corrected: the display words are B41.11's |
| V03-71 | CHANGED | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V03-83 | CHANGED | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V04-25 | CHANGED | corrected: S-R04.c7.01's owner names the band lists, no line |
| V04-29 | WRONG | corrected: S-R04.c7.02's owner is `proposal` |
| V05-A11 | CHANGED | carried at its new value on R04.c4's card and in §4.2 |
| V05-A17 | WRONG | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V05-B08 | NOT REPRODUCED | carried as a kind, not a number: S-R09.mb.03 says no trace exists at the shock site today |
| V05-B15 | NOT REPRODUCED | carried tagged `[NOT REPRODUCED]` on S-R09.mb.02: a residual is expected and parity is not claimed |
| V05-B19 | WRONG | corrected: B19.68 names the stale sigma 1.1 row of `HANDOFF_MB.md`, no line |
| V05-B21 | WRONG | corrected: five partition tests are red (rows 1 in both roles, 2, 3, 5): R09.mb's lines, §4.2 |
| V05-B22 | WRONG | removed: no "row 6"; R09.mb's line names row 1 |
| V05-B23 | WRONG | a statement of a source document retired at adoption; no plan text carries it (`ED-MB-0101` is in the ledger) |
| V05-B27 | WRONG | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V05-C03 | WRONG | the same correction as V01-55 |
| V06-06 | WRONG | removed: "every kit is the default" is not carried; S-R04.c5.04 leaves the plan (K01) |
| V06-16 | CONFIRMED (with a correction) | corrected: B28.37 needs B28.05 only (R04.c5's row) |
| V06-19 | CHANGED (line only) | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V06-25 | CHANGED (line only); claim CONFIRMED | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V06-27 | NOT REPRODUCED (one count) | removed: the `weight.changed` count is not carried |
| V06-48 | CONFIRMED (shape); per-seed ticks NOT REPRODUCED | removed: the per-seed death ticks are not carried |
| V06-57 | NOT REPRODUCED | corrected: 14 test files import `scarce` (S-R04.c6.03) |
| V06-62 | PARTLY CONFIRMED | carried: `accept` 4/4/0/0 at four seasons on merged `main`; the longer reading tagged `[UNVERIFIED]` |
| V06-74 | CONFIRMED (code); rosters line CHANGED | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V07-C08 | WRONG | removed: "17 offered to nobody" is not carried; §6 reads the table per seed |
| V07-C22 | WRONG | corrected: §6 and §11 C1 say `thread_read` executes at some seeds |
| V07-C28 | CONFIRMED with a correction | corrected: S-R05.05 says B35.09 and B35.30 build on the split, B35.24 and .28 through them |
| V07-C34 | CHANGED | corrected: S-R05.01 names the roster gain row by its `use:` key |
| V07-C35 | WRONG (line cite; fact holds) | corrected: S-R05.02 says `Act.changes` has two readers, named by file |
| V07-C43 | CONFIRMED (one path wrong) | corrected: S-R05.03 says the stubwire regex is in the repository-root `conftest.py` |
| V08-04 | CHANGED | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V08-14 | NOT REPRODUCED | removed: the line count is not carried |
| V08-16 | WRONG | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V08-18 | NOT REPRODUCED | removed: R-06.b is removed as a conjunct; its test count is not carried |
| V08-33 | WRONG | corrected: B98.14 reaches 25 of 641 deliberations |
| V08-46 | WRONG | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9) |
| V08-63 | CHANGED | carried: the fought-field counter reads 0 stance receipts at seed 0 (T0.04) |
| V09-19 | WRONG | corrected: S-R08.04 and R08.in's line say the clause is red at every grid value today |
| V09-32 | CHANGED | a line cite only: the plan cites the key or symbol, not the line (§1.2 pt 9); B43.11's row is named by key |
| V09-37 | WRONG | corrected: the one blind verb is `argue` (R09.engine's line; B28.34 owns its pool) |
| V09-55 | NOT REPRODUCED | corrected: B51.14 adds the draw kind to `arc --threads`; it is not printed today |
| V09-60 | NOT REPRODUCED | the same as V03-67 |
| V10-X06 | WRONG | corrected: §9.1 counts 16 edges to cut rows and 25 to 17 deferred rows, on the whole-line read |
| V10-X31 | NOT REPRODUCED | removed: the "42 settings" figure is not carried |
| V10-X35 | WRONG | removed: `crossing_step` is not called BLOCKED; R04.c4's and R04.c6's rows name the rows that are (B98.30, .44, .53, row 37 of B98.31, and B98.95 on its carrier) |
| V10-X44 | CHANGED (text only) | carried: falsifier (4), the per-verb refusal line and R03.in's two optional functions are on their cards |
| V11-C18 | NOT REPRODUCED | a statement of a source document retired at adoption; no plan text carries it |
| V11-C37 | NOT REPRODUCED | removed: no rank magnitude is carried; §11 C11 says the direction is confirmed and the magnitudes are not |
| V11-D17 | WRONG | the same as V06-06 |

## 5. v15 statements removed because they were false

| v15 said | what is true (merged `main`) |
|---|---|
| c4 control: "the hostility rows removed, 0 wars, as today" | `war.declared` 2, 1, 2 at seeds 0, 1, 2, at two and four seasons |
| c7 control for `research`: "parent sha, 0" | 0, 2, 4 at two seasons; 3, 3, 5 at four |
| S-R03: "about one act in seven to eight" | 16.2% and 12.5% on dumps that were not kept (unverified) |
| S-R08: "`oblige`: 48% of acts at a worth of 0.03" | 48.3%, 60.5%, 49.9% of attempted acts; median candidate worth 0.0255, median picked worth 0.47 |
| S-R07: "`stance.moved` is 0 today, so the regard that leads four picks in five is fixed at build" | regard is computed when read; 769 of 7,310 pairs move (seed 0, two seasons) |
| S-R06 hot key `scruple_temper` | the setting is `scruple_temperature` |
| S-R04.c7.02 owner (as the reports read it): `[ENTRY]` | `proposal` |
| "the retreat built in B22.29" | B22.29 holds no retreat: S-R04.c4.05 builds it |
| `crossing_step` drafted against a BLOCKED row | B98.65 is a BUILD flip on a thread row, HELD |
| B52.02 writes the id blocks | the adopting commit lands them; they start exactly at each lane's `next_free` |
| "H-943 to H-946 become H-952 to H-955" (as if one row each) | each id is held by two rows; B25's four are renamed by line |
| S-R05.01 deletes `rival_gain`; S-R05.02 deletes `Act.changes`; S-R05.03 deletes `engine/reference/degree-sweep/` | `rival_gain` is kept on by B98.16; `Act.changes` has two readers; the degree-sweep reference has 19 importers and is kept |
| R-06.e "n of n" holds | 83 of 86 hold a vector |
| R-03.c holds today | `test_scene_sequence.py` reads 6 passed, 1 failed |
