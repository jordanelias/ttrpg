# Final judgment on workplan v16, and what the rewrite did

Reference only (CLAUDE.md §0.05); feeds no tool; deleted with this folder. Written 2026-12-15 by the second Fable, which did not write the first draft. Subject: `proposals/2026-12-15-workplan-v16-definitive.md` and its parts as committed at `44e376c` (the first draft); `final/CHALLENGE_OPUS.md` (the challenge); PR #692's critic verdicts; and three notes from Jordan, relayed by the coordinator while this was being written. The rewritten plan is the same file and `_part2` to `_part5`. Scripts: `/tmp/claude-0/s/289966943522/scratchpad/fable2/` (not in the repository; see the end).

## 1. The judgment in five lines

1. **The challenge is right, and its two BLOCKS defects are real.** I re-ran or re-read each before accepting it. None of its 30 numbered defects is rejected; 12 are accepted in a different form from the one it asked for.
2. **The first draft's graph was sound for what it read, and it did not read enough.** Its edge reader took a range written "B41.02 to B41.12" as its two ends. Fixing that surfaced the cycle the challenge found by hand, one more inverted edge the challenge did not find (B51.52 on B32.02 to .04), and, once batch-named clauses were read, five real edges nobody held.
3. **Jordan's three notes change the plan more than the challenge does.** Closes by lane, CI advisory, and "maximize parallelization" remove the trunk close, the slate gate, the merge queue and the serial closes. The critical path goes from 6 PRs deep to 4, and from 11 serial steps to 7.
4. **The plan is now sound as a whole on interdependency and parallelism, by script.** On efficacy it is honest and no more: it still ends in an engine that carries the nine requirements, not in a game, and it now says so in its head and gives THE COUNT a pass rule.
5. **Three things are Jordan's to rule and none blocks a lane:** the nine-row re-read at every close (priced: 30 min 29 s a reading), CI's place, and the trunk without a gate (§11 C13 to C15).

## 2. Every numbered defect of the challenge

Verdicts: **ACCEPT** (changed as asked), **ACCEPT-MODIFIED** (changed, differently), **REJECT**, **ROUTE** (Jordan's). "Checked" says how I established the defect before accepting it.

### Challenge 1. Interdependency

| item | verdict | checked | what the rewrite does |
|---|---|---|---|
| **I1** (BLOCKS) a cycle through THE COUNT: B41.13 needs B41.08 to .10 | **ACCEPT-MODIFIED** | `git show 81e389745:workplans/valoria_master_workplan_v12_part29_cont.md`: B41.13's line reads "V12 B41.02 to B41.12". B41.08 to .10 are at THE COUNT. The cycle is real on that reading | B41.13 is NOT moved to THE COUNT. `godot_decision.md` §7 steps 6 and 9 (recorded as `ED-GO-0010`, ratified 2026-12-14) is the later decision and places B41.13 with the contract half and the behaviour pins at THE COUNT: ladder step 1. The three edges are decided as not-orders in §9.1; B41.13's gate is restated (it drops "the last `ED-GO-` row is this one"; B41.09's `halts` roster writes its own row at THE COUNT under B41.13's own rule). Listed for overrule in §11. The Godot seat stays early, which answers part of E2. **Root cause fixed:** `base.py::handles_in` now expands a range written with both ends in full |
| **I2** (BLOCKS) the trunk close can never pass: partition rows 2, 3, 5 are red and unowned | **ACCEPT-MODIFIED** | `python -m pytest tests/valoria/test_mass_battle_partition.py -q`: 5 failed, 1 passed (row 1 in both roles, rows 2, 3, 5). `HANDOFF_MB.md` Open row 1: rows 1, 3, 5 "RED at close, owned by B19.67/B19.68 (declared, never skipped)", under `ED-MB-0104` | There is no trunk close any more, and no "no red" condition anywhere (Jordan's first note). T0.06 names every red with an owner or the ruling that declares it; §4.2 prints the list read on this tree. Rows 1, 3, 5: B19.67 and .68 (`R09.mb`), declared. Row 2: moved by PR #659 (PR #688's bisect table) and routed to the same rows by `HANDOFF_MB.md`'s nominal-grid row. `R09.mb`'s line is now all five rows. I then ran every lane once (8 + 48 + 0 reds; 11 of the 48 are stored pins): every one of the 56 maps to a row of the plan or to a mover PR #688 bisected; none is unowned |
| **I3** B19.71's re-run rule binds, and nobody owned the re-measure | **ACCEPT** | `tools/calibrate_mb_contact.py:95-110`: the fingerprint hashes `combat_engine_v1.json`, `modules/combat/*.py`, `engine/dice_engine/*.py`; B19.71's line carries the RE-RUN RULE | §1.4.9 has a row for the table: `T0.mb` first; then a PR that edits a hashed file or a contact input re-runs the measure and both exporters in that PR and declares `MOVER (fields)`. `R04.c5` and `R04.c5g` wait on `T0.mb`. The CI line for the check is deferred (CI-only), so no CI check turns red; the lane test `test_export_mb_contact.py` reads the same fingerprint |
| **I4** field-golden movers turn a blocking CI job red | **ACCEPT-MODIFIED** | `python tools/ci_golden_modes_check.py`: all three modes `[BYTE-EXACT FAIL]` today. `tests/valoria/test_field_golden_pins.py` reads the pin VECTOR, not the digests: the digests are read only by the tool | The digests are stored pins no lane test reads (§1.3 (b)): `T0.mb` re-records the stale set once (B52.06), closers after that; a mover quotes the three digests before and after. The red window between a mover's merge and the close is stated, with its owner, and under the CI posture nobody chases it |
| **I5** "its fields are named by no other track" is false | **ACCEPT-MODIFIED** | B98.15's GATE names `nerve_gain`; B98.89 quotes `confidence.broken` counts; B36.01's text keeps `removal_arm`. Then by script over every scheduled row's carried text (CHECKS 13) | No arrows added. `removal_arm`, and `telling_privacy` with `confidence.broken`, leave `R05.del/1` for the closing group (the second only on a "delete" to §11 C1). `nerve_gain` stays: its one reader row, B98.15, is deferred (I12). The script found one more that neither draft nor challenge saw: `decision/score_parts.py`, which the audit lists as dead, is what B43.04's reading prints from; it goes to the closing group too |
| **I6** B38.03 needs B11F2.03 and .06 by a batch-named clause | **ACCEPT-MODIFIED** | B38.03's line and gate; `harness/strife.py:411` already prints the span column; no strife-guard function exists | Not an arrow: only B38.03's gate step 2 reads them, so it is a read-gate on `R01.era/2`. `R06.ch` still merges in layer 1 |
| **I7** other batch-named clauses are not read | **ACCEPT** | Script: 52 such clauses on scheduled rows whose batch has open rows; each clause's symbols searched in the tree | §9.2 lists all 52 with a decision. Five were real edges and are now held (B11F2.02 on B11F1.01; B51.05 on B11F2.07; B32.04 on B28.09; B39.11 on B36.16; B98.55 on B22.16). B98.54 is deferred (its input's writers are B31's). 26 name symbols a word search finds in the tree; 11 name a design section and no symbol: RE-READ AT OPEN, not resolved further |
| **I8** gates that read "equal to <unplaced row>'s reading"; B38.71's warden clause | **ACCEPT** | B38.71's GATE read. The count of 42 was not re-derived | One rule in §1.2 pt 8; the warden clause is dropped on B38.71's row |
| **I9** R01.readers is not harness-only (B38.01 edits `choose.py`) | **ACCEPT-MODIFIED** | B38.01's WHERE names `decision/choose.py` (`deliberation_memo`) | The exemption it qualified no longer exists: the slate repair is a read-gate for everyone. B38.01 now sits in `T0.obs`; §1.4.9's `choose.py` row names it |
| **I10** §1.4.9 against the write sets; eight cards without one; H182, H224, H229 not applied | **ACCEPT** | read on the first draft | Eight cards carry a hand-stated write set; `R05.del` and `R09.mb` carry the added files; `R08.in` names `roll.py` and not `score_parts.py`; §1.4.9 has rows for `battle_loop.py`, `troops.yaml`, the contact table and the field digests |
| **I11** edge counts (42, not 41; the 127 is census-wide) | **ACCEPT** | script: 42 edges, 17 to cut rows, 25 to 17 deferred rows | §9.1 and H105 say 42 and 17 |
| **I12** B98.15 waits behind something unreachable | **ACCEPT** | B98.15's text: its unblock is `fight_estimate`'s `actor_felled` tally, which no row builds | Deferred, with its re-entry condition. R-02's outcome no longer says danger enters the choice; §11 lists it |

### Challenge 2. Parallelization

| item | verdict | checked | what the rewrite does |
|---|---|---|---|
| **P1** the merge queue, not depth, sets elapsed time | **ACCEPT**, and further | `.github/workflows/valoria-ci.yml:403` (22m40s) | The queue is gone, not relaxed. §1.4.2 (b), (c): a PR merges `main` on a conflict or when a PR it has an arrow from has merged; a reading stands until the same function is edited |
| **P2** the close tail is unpriced | **ACCEPT**, measured; **ROUTE** the rule | I ran all 28 distinct conjunct commands once: 30 min 29 s of wall time three at a time, 89 minutes of command time; `corpus_run --seasons 2` alone is 23 min 35 s | §1.3 runs each command once, concurrently, one reading per sha of `main`. §4.4 has the table. A-114 is Jordan's, so it stays in force and goes to him as §11 C13 with a recommendation |
| **P3** the two 49-row sessions are single and splittable | **ACCEPT-MODIFIED** | script: components and cross-batch edges inside each track | Split into tracks, not seats of one PR: `R01.motion` into `R01.era` and `R01.motion`; `R04.c3` into `R04.c3` and `R04.c3j`; and `R04.c5`'s squad grid into `R04.c5g`. `R01.era/1` is exactly the nine rows the challenge names. `R04.c4` (44 rows) is not split: 27 rows of its second PR are one connected component; §3.10 lists the components a second seat could take |
| **P4** `R08.in/1` is a single point of failure for 22 PRs | **ACCEPT-MODIFIED** | `R08.in/1`'s rows are roster rows and one fixture value | Moot: nothing merges behind it but four PRs with a row that needs its roster rows. Every other PR's line is read after it |
| **P5** read-gate `R04.c3/1` past the slate (depth 6 to 5) | **ACCEPT-MODIFIED** | script | Depth 4: `R04.c3/1` waits on `T0.in/1` only (B52.03 moved into it) |
| **P6** T0.in and T0.mb both edit the workflow file; B52.06 re-records in its own PR | **ACCEPT** | read | Both CI edits are deferred, so no trunk track edits a workflow. B52.06 is stated as what it is: the one base re-record of the field digests |
| **P7** S-R07's wait list and S-R08.04's timing | **ACCEPT** | read | S-R08.04 moves into `R08.in/1`, so there is one slate and one temperature. S-R07's reading waits on `R04.c3j/1` (the docket), not on all of `R04.c3/3` |
| **P8** `gh pr merge` may prompt | **noted** | not tried | §4.1 and §13 say so |

### Challenge 3. Efficacy

| item | verdict | what the rewrite does |
|---|---|---|
| **E1** a close can pass with nothing meaningful happening; THE COUNT has no success criterion | **ACCEPT** | §1.2 pt 4: a close body lists, clause by clause, what was read true, reverted or cut, or left unread; a close certifies that list. §8: THE COUNT's pass rule. The plan does not pretend this makes a reverted mechanism a success |
| **E2** the head claims the nine make the game | **ACCEPT-MODIFIED** | The head says what THE COUNT certifies and does not. C3 is NOT moved to the adoption step: nothing Jordan has to rule may block a lane (the brief). The Godot seat stays after `R04.c1/1`, the earliest it can be |
| **E3** lines conditioned on an event no row must produce | **ACCEPT** | `R04.c4` owns a `field.won` line; `R04.c4w`'s lines are read-gated on it |
| **E4** NERS on the plan's shape: a quarter of the text is record; two ladders for one quantity | **ACCEPT-MODIFIED** (one part rejected) | The two-ladder defects are fixed: `oblige`'s share is "of attempted acts" (513 of 1,063, 654 of 1,081, 544 of 1,090: checked on the baseline), and depth is no longer counted in layers while merges are serial. **Rejected:** moving §9 and §10 out of the plan. Jordan asked for "a full view of everything" and the first brief requires the full-view tables in the plan; the head now says they are record and that no session acts on them. §3.5's history is cut to the devices still in force |

### Challenge 4. Fidelity

| item | verdict | what the rewrite does |
|---|---|---|
| **F1** H082 and H162 name B41.07; V07-C35; V06-32 | **ACCEPT** | B41.11 in both; S-R05.02's condition stated as met; H167 cites the key, not a line |
| **F2** `knot`; the `oblige` denominator; §13's tag counts; B47.04 | **ACCEPT** | `knot`'s cell says what the aperture prints; the share is of attempted acts; §13's counts are computed over the five parts and CHECKS 12 compares them; B47.04's flip is §11 item 11 (`ED-IN-0405` is `proposed`, `needs_jordan: true`: checked in the ledger; the shipped value is `draw`: `fixtures.py:611`) |
| **F3** H074, H182, H224, H229, H086 | **ACCEPT** | H074 has no phantom owner; the three write-set clusters are applied; H-294 has one owner (T0.03) |
| **F4** assumptions not listed | **ACCEPT** | §11 item 5 lists them |
| **F5** the coordinator's timer; T0.01; the re-pin rule; figures without seed; CHECKS not reproducible; `isolation` | **ACCEPT-MODIFIED** | The coordinator arms nothing. T0.01 is deferred with the CI-only items. §1.3 (e) names the groups. Five figures carry their seed or an `[UNVERIFIED]` tag. `isolation: worktree` is gone from §4.1. **Modified:** I may not write the scripts into the repository (my write set is the plan and four files in `final/`); CHECKS says where they are, and §12 item 10 has the orchestrator copy them |
| **F6** internal consistency | **ACCEPT** | widths count this repository's PRs; S-R04's closer is named (`R04.c2d`); H-294; B41.11 |

### The fourteen required changes

1 trunk falsifier: **done differently** (I2). 2 B41.13: **the second option** (I1). 3 arrows: **none added; names moved, a read-gate** (I5, I6). 4 contact table: **done** (I3, I4). 5 batch clauses: **done** (I7, I12). 6 gates: **done** (I8). 7 slate rule: **replaced by a read-gate** (I9, P4, P5). 8 split: **done, as tracks** (P3). 9 rule (b) and the close tail: **done; A-114 routed** (P1, P2). 10 S-R08.04 and S-R07: **done** (P7). 11 the head, THE COUNT, `field.won`: **done** (E1 to E3). 12 coordinator and T0.01: **done** (F5). 13 text corrections: **done** (F1 to F4, F6). 14 records: **the scripts are routed to the orchestrator; §9 and §10 stay** (E4).

**Counts.** Of 30 numbered defects: 17 ACCEPT, 12 ACCEPT-MODIFIED, 0 REJECT, 1 noted (P8). One part of one defect is rejected (E4's removal of §9 and §10). One accepted defect also goes to Jordan (P2, as C13). Of 14 required changes: all done, 7 in a different form.

## 3. Jordan's three notes, and what they did to the plan

Relayed by the coordinator while the rewrite was under way. Each is applied; each is also put to him in §11, because a relayed note is not a ledger row.

| note | applied as | what it removed | listed in §11 |
|---|---|---|---|
| "why are we testing so much, and aren't we testing in lane based suites now?" | Every close runs the lanes its union diff reaches (`tools/tests_for_diff.py`), CLAUDE.md §0.4's own ruling. The trunk's deliverable is a named list of reds, not a green suite. A track runs its diff's lanes once before a PR (§1.2 pt 12) | "no red but one clause" as the trunk's condition; the whole suite at every close | C13 (the nine-row re-read, which is his ruling and stays until he changes it) |
| "CI seems largely superfluous until we have a built out plan." | A posture (§1.4.7): CI advisory; nothing waits on it; no workflow edited. Four CI-only items deferred to THE COUNT with their trigger | T0.01; B52.05's CI line; the "green base" condition | C14, with what it costs |
| "plan needs to maximize parallelization." | One test (§1.4.2): three things may order two PRs. Every other serial rule deleted or kept with its evidence (§3.6, §3.7) | the trunk close as a gate; the slate repair as a merge gate; the merge queue; the re-read before every merge; closes one at a time | C4 (the costs), C15 (the trunk without a gate) |

**Each item that existed only for CI, re-priced:**

| item | load-bearing for the game's plan? | disposition |
|---|---|---|
| T0.01, the report-only `shipped_pin` job | No. Its reader would have been a session reading CI, which CLAUDE.md §0.4 and §11 bar | Deferred to THE COUNT |
| B52.05's CI line for `export_mb_contact.py --check` | No: the lane test `test_export_mb_contact.py` already reads the fingerprint (3 of its tests are red today for exactly this) | Deferred to THE COUNT |
| B52.05's re-measure and export | **Yes.** The engine reads `mb_contact.json`, and a lane test reads its fingerprint | Kept in `T0.mb` |
| B52.06, the field-golden re-record | **Yes**, for attribution: the mass-battle tracks declare a mover by the digests before and after, and stale digests cannot show one. Not because CI is red | Kept in `T0.mb`, as the one base re-record |
| B52.01's one re-record of the 13 stored pins | **Yes**, for the same reason, and so that a mover does not redden realm literals still outside the marker | Kept, in `T0.in/1`; the one PR hash-moving PRs wait on |
| the trunk close's "green base" | No. What the lanes need is that a red has an owner | Replaced by the named-reds list (T0.06) |

**Is "nothing merges before the trunk closes" load-bearing?** No. It is a rule of the plan (v15 §1.4.3 pt 1), not of CI: `main` has no required check. What it protected has narrower homes: the base reading (taken by `T0.obs` on its own branch, which is the adopted realm plus EQUAL readers); the stale pins (re-recorded once by `T0.in/1`, before any PR that moves a hash); attribution (the named reds, and each PR's own lane run before it merges). An EQUAL PR endangers none of them, and no PR waits on the trunk as such.

## 4. The fold of PR #692

215 findings attacked by the critic: 135 CONFIRMED, 78 PARTLY, 2 REFUTED. The challenge did not see this material, so I checked the fold myself: 36 rows against the files and lines they cite; 31 held as written, five differed in a detail, none in substance (§14 of the plan lists them).

| disposition | n | rule |
|---|---|---|
| scheduled as a row | 2 | a logic bug or an inert branch on a premise of the nine, in a function a track owns: `place_posts` raises `NameError` (reproduced); terrain's speed half writes `Army.speed`, which nothing reads. Both in `R04.c4` |
| condition on a placed row | 24 | the finding is in a FUNCTION that row edits; it binds when the row edits it |
| already owned by a placed row | 5 | the audit adds no work |
| into lane IN's deletion group | 33 | dead code and unearned settings, each with the critic's corrected scope |
| deferred with the CI-only items | 5 | the fix needs a workflow line changed |
| held with threadwork | 3 | |
| fixed since | 1 | L12-01, by PR #691 |
| dropped as REFUTED | 2 | L15b-10; L16-02 |
| no action, on the critic's own word or a standing ruling | 22 | includes every fix the critic says cannot work as stated |
| audit residue: listed by owner, not scheduled | 118 | sits on no row of the plan |

Two judgments in the fold that a reader should know were judgments. **(a) File or function.** The brief's rule says a finding "in a file a lane's track already edits" enters that track. Read by file, about sixty cleanups would land on whichever track first opens `world_q.py`, `fixtures.py` or `rosters.yaml`, which a dozen tracks edit. I read it by function, the grain at which this plan assigns ownership (§1.4.9): 24 conditions, the rest residue. **(b) Refactors of hot files** (split `world_q.py`, re-house `pool.py` and `edge.py`, extract `_opening_set`) are residue whatever their merit: doing them while 26 branches are open on those files is the worst time.

**What the fold added to the critical path: nothing.** CHECKS 3 recomputes the PR graph without the two audit rows: identical layers and depth.

## 5. My own judgment on the first draft

**Sound, and to be kept as it was:**

- The census and its reconciliation (657 rows, each in exactly one state), the 107 `FORK:` pointers, the id blocks at each lane's `next_free`.
- The verb ledger's 630 numbers and the base reading; I re-used them unchanged.
- The falsifier repairs it carried from the efficacy critique: regard read through a per-pair reader, the Won-field conditioning, counterfactual scar lines, "an inquiry ends".
- The observer rule, and the trunk's readers shown to read on a planted positive.
- Its devices: a small first PR, one owner per function, rows moved to the track that needs them. Of its 25 row moves, 22 stand as they were and three moved on with the splits (B38.01 to `T0.obs`, B38.71 to `R01.era`, B44.02 to `R04.c3j`).
- Its treatment of Jordan's rulings: threadwork held, J1 option B, nine slices; no quotation invented.

**Not sound, beyond what the challenge found:**

- The edge reader's range bug (line 2 of §1 above). It is the reason the first draft's CHECKS could say "cycles: NONE" with a cycle in the plan.
- Nine edges held as merge orders "after the slate repair" (eight stated by hand, and B51.18's) were readings. `R08.in/1` is roster rows; it edits none of the functions those rows edit. They are read-gates.
- "Field goldens" was used for two different things: the pin vector, which a lane test reads, and the three digests, which only a CI tool reads.
- R-04.c1's conjunct command exits 2 on this tree (`chronicle --seed 0`: `--seasons` is now required). Found by running it for the price table. S-R04's closer owns the fix.

**What must not be disturbed by whoever audits this next:** the three-part test of §1.4.2 (everything in §3 follows from it); `T0.in/1` as the one PR ahead of hash-moving PRs (it is the remaining gate, and it is three rows); the function-level rule for audit conditions; the decision on B41.13, unless Jordan overrules it.

## 6. What I changed, in one table

| | first draft | this version |
|---|---|---|
| tracks in this repository | 23 | 26 (`R01.era`, `R04.c3j`, `R04.c5g` added) |
| PRs | 31 | 38 |
| longest chain of PRs | 6 | 4 |
| widest layer | 12 | 17 |
| serial steps to THE COUNT | 11 | 7 |
| what every PR waits on | the trunk's close; 22 also the slate repair | nothing; a PR that moves a hash waits on `T0.in/1` (3 rows) |
| closes | one at a time, each re-running 37 conjunct commands | readings side by side; 28 commands once, shared by sha |
| placed, deferred, cut (of 657) | 343, 239, 75 | 341, 241, 75 (B98.15 and B98.54 deferred) |
| rows no v14 batch owns | 87 | 88 (T0.06 and two audit rows in; T0.01 and B52.99 out) |
| rows moved between tracks | 25 | 22 kept as they were, 3 moved on; and 7 into `T0.obs`, B52.03 into `R04.c3`, the rows of the three new tracks, and B11F1.01 into its track's first PR |
| parts | 4 | 5 (`_part5` is the code audit) |

## 7. What I could not verify

- **Session lengths.** Row counts are a proxy; nothing has been timed. How long `calibrate_mb_contact.py` takes is unknown, and up to three tracks may re-run it.
- **The 179 audit rows I did not spot-check**, and the 26 audit-group reviews, which are not in the repository.
- **The 11 batch-named clauses** that name a design section and no symbol, and whether the 26 found by a word search mean what the clause means.
- **Whether a conjunct "holds".** I ran every conjunct command for its duration and exit code; I did not compare any output with its `expects`.
- **Whether `gh pr merge` prompts** in the coordinator's permission mode.
- **The count of 42 gates** that read against an unplaced row's reading (I8): the rule is written, the count was not re-derived.

## 8. The scripts

`/tmp/claude-0/s/289966943522/scratchpad/fable2/`. `build2.py` writes the five parts from `final_map.py` (the track map and the hand-stated edges), `rows2.py` (row text), `trk.py` (cards), `f2sec3.py`, `f2sec4.py`, `f2audit.py` and `txt/`. `checks.py` reads the written files and writes `CHECKS.md`. `price/price.py` timed the conjunct commands; `reds/` holds the lane runs. The plan is generated, so a hand edit to a part will be lost if it is rebuilt: edit the source, or stop using the generator. The adopting commit should copy the folder to `evidence/2026-12-15-v15-integration/scripts/v16final/` or say in the folder's README that CHECKS cannot be re-run from the tree.
