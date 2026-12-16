---
name: methodology-execute
description: >
  METHODOLOGY-EXECUTE — invoked as `/methodology-execute <free-text task>`, or, under workplan v16,
  `/methodology-execute Lane <L> Track <t> [PR <n>]`. Builds every item a task or workplan area names,
  as ordered BATCHES, then verifies once per batch (`methodology-close`'s Phases 1–4 plus an accretion
  pass) instead of once per item; between batches the finished positions are deleted from the plan and the context window is cleared. The run order, the approval stop and
  the status line a driver reads are in the body. Use for: "run methodology-execute",
  "/methodology-execute <task>", "build out this phase/area", a workplan position, phase or free-text
  area of work that has not been built yet and needs both building and verifying before `/close`.
  Not for: a diff that already exists and only needs verifying (`methodology-close`); design-quality
  grading (`ners`); a target that resolves by a draw (`resolution-diagnostic`); Layer placement with
  no build to do (`layer-conformance`).
---

# METHODOLOGY-EXECUTE — build, then close

Split out of `methodology-close` 2026-09-29 so the pipeline also orchestrates the build. A batch is a
partition by shared files and gates and is the unit of context (2026-10-06). Every agent assignment
of a batch is planned when the batch opens (2026-11-12). Invocable as a project skill through the
symlink `.claude/skills/methodology-execute`; dated history beyond this line is in `git log`.

## What this skill owns, and what it copies

| the content | its single owner |
|---|---|
| the build phase — dispatching producers, sizing the fan, integrating parallel write lanes | **this file** |
| the assignment plan — every agent dispatch of a batch, planned at BATCH OPEN | **this file**; the tiers it reads are CLAUDE.md §10's (producers) and `methodology-close`'s (critics) |
| batching — partition, context sets, where the boundary falls, what is deleted and cleared | **this file**, except a plan's own batch structure (§BATCHES) |
| the status line and the `approved:` prefix | **this file**; `tools/methodology_drive.py` reads and writes them by this spelling and defines neither |
| deleting a finished position from the plan | **CLAUDE.md §2** (*"Finished positions leave the plan; the commit is their record"*); this file adds the pre-deletion reference check (§BOUNDARY) |
| the sequence, tiers, checklists, handshake, guardrails and falsifiers for verifying the batch diff | **`methodology-close`**, by reference, never copied |
| the producer contract — full toolset, a receipt not a transcript, no commit, no full suite mid-lane | **`.claude/agents/valoria-author.md`** |
| model tiers, the effort ladder, the fan-out sizing rule ("ask what N-1 would miss") | **CLAUDE.md §10** |
| a workplan position's INSTRUCTION / WHERE / FALSIFIER / GATE | **that position's own content-owner file** — never restated here |

**Roles.** A Phase 0 dispatch is a `valoria-author` **producer**; a fanned build is merged by the
**integrator** (the orchestrator); *agonist* and *antagonist* are `methodology-close`'s read-only
review roles and never name a producer. **This skill's BATCH-CLOSE *is* `methodology-close`'s Phases
1–4, unmodified**, plus the accretion pass; a change to that sequence is made once, in that file.

**Cadence.** The expensive pass — the premise-check run, the agonist/antagonist fan, `/code-review`→`/simplify`→
`layer-conformance`, the batch's lane suite, the terminal critique — runs once per batch, never per item
(plan v16: once per slice, by its closer, TRACKS pt 6; CLAUDE.md §0.4; RULED, Jordan 2026-10-06:
*"code review and simplify to be at batch close"*). Every item still gets its own commit. Deferred is not skipped: a batch whose items were built and which
never reached BATCH-CLOSE has closed nothing, and reporting it "closed" is the false claim
`methodology-close`'s falsifier table already catches.

---

## THE SHAPE OF A RUN

```
  BATCH k    OPEN ──▶ item 1 ──▶ BUILD ──▶ commit ─┐
  (as a      (orient  item 2 ──▶ BUILD ──▶ commit ─┼─▶ BATCH-CLOSE (once per batch):
  session    from        ⋮  (every item)           ┘     PHASE 1 · PREMISE-CHECK (where the batch changes engine behaviour)
  opens)     disk, then                                    PHASE 2 · AGONIST FAN → ANTAGONIST (+ the one suite run, in the background)
             PLAN ALL                                      PHASE 3 · MECHANICAL GATES (+ the covering files of Phases 1–3's edits, CLAUDE.md §0.4)
             AGENTS)                                       ACCRETION PASS
                                                           PHASE 4 · TERMINAL CRITIQUE
                                                                  │
                                                  (last batch: /close)
                                                                  │
                                                  EXPUNGE ◀───────┘  (delete the batch from the plan)
                                                      │
       BOUNDARY — reload C(k) ∩ C(k+1) from disk · never reload C(k) ∖ C(k+1) · load C(k+1) ∖ C(k)
                                                      │
  BATCH k+1  OPEN ──▶ …
```

## RUN ORDER

One spine, in execution order. Steps 0–3 happen once per invocation; 4–8 once per batch.

### 0. Resume check — the first act of any invocation

If the lane's Open table (`registers/handoffs/HANDOFF_<LANE>.md`) holds an in-flight row (§THE IN-FLIGHT
ROW) for this invocation, that batch is the one to continue, whatever the invocation text says. An invocation
whose text does not match it stops and reports it (`STOPPED`); it never opens a second batch.

**Workplan v16 runs tracks in parallel (its §1.4, §4; TRACKS below).** An invocation `Lane <L> Track <t>`
(with `PR <n>` where the track has several) names a TRACK, and a lane's Open table may hold SEVERAL in-flight
rows at once, one per track, keyed by its handle (`R04.c3`), pre-registered on `main` by the coordinator's claims
commit. The resume check keys on THIS track's row and PR: continue it if it is in flight; a row for another
track is not yours (leave it alone, never continue it); an invocation whose track has no row on `main`, or whose
row names another session, stops (`STOPPED`: *no claim*). One track never opens a second track. A position's
source pointer may read `FORK:<sha>:workplans/<file>#<handle>`: its instruction text is `git show
81e389745:workplans/<file>`; a shallow clone runs `git fetch --unshallow` (or `git fetch origin 81e389745`) first.

1. **Check the row against the tree.** Every `built` handle must have a commit in `open..HEAD`
   carrying `Item: <handle>`, and every such trailer there must be in the row. Where they disagree the
   commits win: correct the row and say so; if they cannot be reconciled, ask.
2. **Look at the tree.** A killed run leaves residue in a producer's worktree (`git worktree list`) or
   in the working tree (`git status`). Find the item's latest `[<scope>] WIP checkpoint: <handle>`
   commit (`git log --all --grep='WIP checkpoint:'` — unanchored, since the subject opens with the
   `[scope]` tag; `--all`, since a checkpoint sits on its producer's worktree branch). Where one
   exists, `git stash push -u` the residue (reversible) and CONTINUE from that checkpoint, naming its
   SHA in the producer's brief; where none exists, stash and rebuild. A handle with a checkpoint but
   no `Item:` commit is "continue", not "build whole". A `Falsified: <handle>` trailer marks an attempt
   its own falsifier rejected and a revert undid: it is not rebuilt, and the hole row it cites is its
   record. Never commit residue as an `Item:`; a checkpoint is the only unreviewed commit. Instrument
   worktrees (detached, named for their instrument) are removed and the instrument re-run, not
   integrated; each remaining producer worktree is verified and integrated (step 5) or removed; a set member's worktree is integrated only if no committed member's receipt records the set dropped — otherwise it is removed and the member rebuilt (§5.3); a mover-set member's two readings are read back from its receipt, never re-taken. A
   BATCH-CLOSE suite tree whose verdict a `suite verdict:` commit already records at the snapshot SHA is not re-run.
3. **Re-enter.** Run BATCH OPEN items 1 to 4 (currency, context set, gate check, assignment
   plan — read back from the batch-open commit, not re-derived); **never item 5**: `open` stays the
   row's, or the range BATCH-CLOSE reads silently shrinks. Build only the items not in `built`; run
   BATCH-CLOSE from the phase after `close` (over the commits after `reviewed`, where a range close ran).
4. **Built but not closed.** A position the plan or handoff records as BUILT with its close not run
   enters at BATCH-CLOSE: write the row with `built` filled and `open` the range start that record
   names; if it names none, ask.

No row: continue to step 1. (The row is committed at BATCH OPEN, before any dispatch, so a death in
item 1 still leaves one — step 4.)

### 1. Scope — resolve the free text before touching anything

`/methodology-execute <task>` hands this skill free text, not a position handle. A vague area is not
one buildable unit, and this file does not guess which was meant.

1. **Search the live workplan.** Run `/currency` and follow `CURRENT.md` to the live plan (no filename
   is written here: it would be the stale pointer CLAUDE.md §1 exists to prevent). Check it, any
   workplan it carves out by name (CLAUDE.md §2), and the lane's Open table (where an ad hoc task's
   batches live), for a position whose handle or `what runs` plausibly matches.
2. **Read the prefix.** Text beginning `approved:` means a person already approved the sequence the
   stop below would present (an interactive first run, or a driver's `--approved`). It skips **only
   that stop**; the gate checks, the in-flight check and every other `STOPPED` condition still apply.
   **It never licenses a new task:** finished positions are expunged, so `approved:` text that matches
   nothing now is `STOPPED` (*finished, or the plan changed*). An optional trailing `[next: <handle>]`
   (a driver copies it from the previous `NEXT` line) fixes the batch to run; if the plan's next batch
   is not that handle, `STOPPED`.
3. **Classify what the search found** — four cases, exhaustive:
   - **One position, `GATE` met, and it is a whole batch of its own** — proceed to step 2. No
     confirmation: its gate establishes it is buildable now.
   - **One position inside a larger plan batch, or some but not all of one batch's positions, or a
     span of batches** — the §BATCHES stop: build the whole batch, or run a **partial batch**.
   - **More than one matching position** — a free-text area usually names a *cluster*. Resolve the
     ordered subsequence (each position's own `GATE` respected) and **stop and present it**, any unmet
     gate flagged. This is CLAUDE.md §0's own rule: *"Anything ambiguous or spanning lanes: get the
     plan approved or ask a focused question."*
   - **No matching position** — a new, unplanned task. Write the plan (`methodology-close` §2.1,
     CLAUDE.md §0's first bullet: what changes, in what order, how you will verify) and **stop and
     present it**, unless a one-sentence plan already fully states it. **An ad hoc plan names each
     item's edit set and its gates, or states "none"** — the partition (§BATCHES) reads them from
     there.

### 2. Express the sequence as batches

§BATCHES: the plan's own batches, where it has them; otherwise derived by the partition. Take them in
order. A single position or a one-sentence task is a one-item batch.

### 3. The approval stop — one stop, not several

Where step 1 required a stop, one presentation covers the sequence **and** its batches (handles in
order, gates flagged, each cut along a link stated with its reason, each conflict between a plan's own
sources stated). **The assignment plan is not part of this stop** — it is made per batch, at BATCH
OPEN, when that batch's gates are known to be met. If a later queued item's `GATE` turns out unmet when
its turn comes (outside this run's scope, or a `JORDAN` item), **stop there and report it**
(`STOPPED`); never skip it silently and continue, and never run BATCH-CLOSE on a batch that stopped
short without saying so.

### 4. BATCH OPEN — orient as a session opens

1. **Establish currency:** `/currency`, then the lane's handoff and the plan's rows for this batch
   only. Skip it when step 1 ran it in this same window.
2. **Load this batch's context set from disk**, the overlap with the last batch included
   (§THE CONTEXT SET). Do not rely on having read it.
3. **Check every item's gate against the tree**, never an earlier window's belief that it landed. By
   kind: a **SHA** is met iff `git merge-base --is-ancestor <sha> HEAD`; a **position** is met iff the
   plan no longer holds it and its landing SHA is written in the gate, or the plan's own status
   vocabulary marks it landed with the evidence named (a position recorded BUILT with its close not run
   is **not** landed); a **batch** is met iff its close landed (its rows gone or marked closed by the
   plan's own rule, its closing SHA in the gate and an ancestor of `HEAD`); a **ruling or decision** is
   met iff the ledger row that owns it (`registers/`, last row governs) records it resolved. A gate of
   none of these kinds is unmet — `STOPPED`.
4. **Plan every agent assignment the batch will make** (§THE ASSIGNMENT PLAN). Runs after item 3, so an
   unmet gate stops the batch before any planning is spent on it.
5. **Record the starting commit and commit the row, before any dispatch.** `open <sha>` is `HEAD` as
   items 1–3 found it. Write the in-flight row (§THE IN-FLIGHT ROW) — and, for a derived batch, its
   batch rows (§BATCHES, source 5) — and commit them **row-only, `[skip ci]`**, the body holding the assignment
   plan's one paragraph and the opening counts BATCH-CLOSE's accretion step 5 compares against, then arm the checkpoint timer (§CHECKPOINTS). A death anywhere after this resumes from step 0; a death
   before it loses nothing but the plan. The batch's diff is the **commit range `<open sha>..HEAD`**;
   every item commits at once, so the tree is clean when BATCH-CLOSE runs.

### 5. Build, once per item (the producer's work, then the orchestrator's)

For each item in order — **serial by default: each commits before the next builds; a fan lives inside an
item**. The one exception is **a set**: items whose WHERE and gate sets are disjoint, with no gate or serial edge between two members directly or through a chain, every member's gates met when the set is dispatched, and all declaring hash-EQUAL (or forming a mover set, below). Its members are built in parallel producer worktrees, dispatched as 5.2 dispatches a fan (the first alone, its first streamed token awaited), and **integrated one member at a time, in plan order, each its own commit** (5.3–5.4 per item). **Absent a live plan that names the set, every commit stays in plan order** (an item between two members builds and commits in its place) and the set shares no file and holds no mover. A live plan that names sets governs where they are listed, when one is dispatched and where the items between its members commit (v12: the batch's `PARALLEL ITEMS:` line, head §2.1 (f)), and may admit two things only: two members sharing a file in different top-level functions, classes or keys, or by rows appended to one registry or glossary block, kept in plan order — never a serial instrument file the plan names, a carrier `World.content_hash()` encodes, or a pin file; and a mover set — any number of members, each mover a plain `MOVER(behaviour)` (never encoding, conditional or a flip), every pair of members read by a critic for one reading off the realm what the other writes, each member's seed-0 reading taken twice: in its worktree against the base, and on the tree it commits on against that commit's parent (the first member's parent is the base). Comparing a tree with its parent isolates the member even when an earlier member moved the hash; two movers that interact while both still move are seen only by the critic's pairwise read — under the plan's further restrictions:

**5.1 Read the unit's instruction — never invented here.** A workplan position: read its
content-owner entry (INSTRUCTION / WHERE / FALSIFIER / GATE) in full. An ad hoc task: the plan
step 1 wrote. Either way that instruction **is** the plan Phase 2 checks fidelity against; hand the
producer the same text, not a paraphrase or a second draft.

**5.1a The producer is told, in its brief, the rule that stops accretion at the source** (Jordan, 2026-11-23: the
process must actively prevent unnecessary test and tool accretion): a test is kept only if it observes game state
and has a lane; a control or falsifier that only shows the item was built is run once, its outcome goes in the
receipt, and the file is not left behind; a new tool names its caller. `valoria-author.md` holds the contract; the
brief repeats it in one sentence so a producer that has read nothing else is bound by it.

**5.2 Dispatch what the assignment plan says** for this item, or state the deviation (§THE
ASSIGNMENT PLAN, *Deviating*). Every producer is `Agent({ subagent_type: "valoria-author", ... })` in
`isolation: worktree` (RULED 2026-10-13, the session's user: *"just batch the work so the tree is
clean"*): the working branch's tree stays clean between items, and only a verified result reaches it,
as the item's one commit. **One producer is the default.** Fan only when the instruction names
genuinely independent sub-parts that share no file (the live plan's hard-serial-edge table, reached
through `CURRENT.md`, catches the same thing); each producer is handed **only its own sub-part's
instruction**, returns a receipt (path, what changed, one line), and the first dispatch fires alone,
its first streamed token awaited, before the rest go in one message (CLAUDE.md §10 pt 3).

**5.3 Checkpoint, then integrate.** At every producer hand-back, before verifying it, commit a
checkpoint (§CHECKPOINTS). Then the **orchestrator**, not a subagent, verifies each worktree's result
(the covering test file, or a one- or two-season probe) and merges it into the working branch — when
fanned, in an order that respects any named serial edge. **Within an item's fan, if two lanes touched the same file, the
split was wrong, not the merge:** stop, do not resolve the collision by hand, and rebuild that file's
portion as one producer. A silent auto-merge of a same-file collision is what the FALSIFIERS table
catches. **A set** is integrated one member at a time: merge the first member's worktree, run its covering test files on that tree and commit it; then merge the next member's worktree onto that commit, run that member's covering files and commit it, and so on in plan order; no member is merged before the one before it is committed. A file the live plan admits as shared is not a fan's collision; any other shared file is. A covering file red on that tree and green in the member's worktree, a merge needing any hand resolution beyond keeping both of two appended rows in plan order, a producer that must touch a file or symbol outside its WHERE or one another member owns, a mover-set member whose moved-or-equal verdict on the tree it commits on differs from its worktree verdict, or a member's `STOPS IF` that holds, **drops the set for the run**: each member not yet committed is rebuilt from the last commit, one after another in plan order (its parallel worktree removed), and the receipt says so. Where a live plan has the items between a set's members commit after the set's block, it has checked that none of them gates a member.

**5.4 Commit the item as one commit**, subject `[scope] …` with the `Item: <handle>` trailer, the
in-flight row's `built` update, and the producer's receipt in the body (`NOT DONE` included, and each
new test's class, game-state or build-verification, its lane, and each falsifier's outcome; and each new tool's caller). **Never
one diff spanning several items.** Subject `[skip ci]` unless this is the batch's last `Item:` commit (§CI
CADENCE).

**5.5 What the phase must not do.** The producer never reviews its own output (verifying its edit runs
is not Phase 2's fidelity check). The **producer** never commits and never runs the full suite
mid-lane (`valoria-author`'s own file); the orchestrator commits (5.4). Never skip the gate check
because the instruction "looks buildable": a position gated on another position or on Jordan is not
this skill's to build around by reinterpreting its gate.

### 6. BATCH-CLOSE — `methodology-close`'s Phases 1–4, once, by reference

Run them **once**, against the commit range `<open sha>..HEAD` — not one item's diff, not a
working-tree diff. A batch has one close unless the live plan names a **range close** (RULED, Jordan 2026-11-06 and 2026-11-23, §BATCHES).

0. **Open the PR if none exists, then push the last `Item:` commit** (no `[skip ci]`): that push is
   the first CI run (§CI CADENCE). Write the range diff to a scratchpad file, since `valoria-critic`
   holds only Read, Grep and Glob and cannot run `git diff`; hand the critics its path. **Regenerate
   it before Phase 2 and again before Phase 4**: Phase 2 reads the diff with Phase 1's fixes in it and
   Phase 4 the post-Phase-3 diff, and a file written once is stale by then. **Take the suite's snapshot
   now** (`git worktree add --detach <scratchpad>/suite-<sha> HEAD`, no run yet): `HEAD` is the tree CI's
   first run reads, and a Phase 1 fix commit would move it. A resume (which runs from the phase after
   `close` and does not repeat this step) that finds the worktree gone re-creates it at the batch's
   last `Item:` commit, never at `HEAD`.
1. **Phase 1.** `premise-check`, placed, triggered, handed its input and reconciled as
   `methodology-close` §1 says. The range `<open sha>..HEAD` stands for the PR, and the premises come
   from the batch's own instructions together (the text Phase 2's fidelity lens reads) and the item
   commit messages, put in plain words, never from the diff's docstrings or notes. A batch that
   changes no code or data the game runs or reads at runtime skips it (`methodology-close` §1.2), and
   the report says so. Its blind predictor is dispatched as §1.3 says. **It runs before the suite
   starts**: it executes worlds, and the suite holds every core. Run each premise at the size the
   question needs (CLAUDE.md §0.4 cl.6), slow jobs per *Running a slow instrument*. A measured gap with
   no fix goes to the one `hole_register.yaml` row BOUNDARY item 1 allows, in the shape `premise-check`
   STEP 7 item 4 gives. A test a fix adds is judged by step 4's class rule, not kept because
   `premise-check` asked for it.
2. **Phase 2.** `methodology-close`'s precondition ("there must be a plan to check fidelity against")
   is satisfied by the batch's own instructions together — the plan's stated scope, the union of the
   positions step 1 resolved into it, or the concatenation of the ad hoc instructions. FIDELITY TO
   PLAN means fidelity to *that*, not to one item's `WHERE`. Fan sizing, dispatch order, cache priming
   and reconciliation (§2.2–2.5) apply as written there. **The roster is the one the assignment plan
   provisionally fixed (§THE ASSIGNMENT PLAN), confirmed now against the real range diff**: dispatch it
   as planned, or change it with the reason stated.
   - **The one suite run is the batch's lane suites, and nothing else; `tests/valoria` is not run whole** (Jordan,
     2026-11-26: *"i do not want there to be a batch being performed that tests something irrelevant to it"*, which
     replaces the 2026-11-22 rule that every batch ran `tests/valoria`; 2026-11-23: *"every batch concerns a lane ...
     identify them based on our lanes"*). A lane's `-m` expression runs over the three trees (`pytest tests/valoria
     engine/season/tests engine/tests -m "(<expr>) and not shipped_pin"`), so a subsystem lane still takes its `tests/valoria`
     files; the rest of `tests/valoria` is CI's. `shipped_pin` tests (the stored realm goldens, `conftest.py` `_reads_pin`) are deselected until
     B99 re-records them (P15; Jordan, 2026-11-26); no batch re-records a golden or runs one. The batch's lanes are the SUBSYSTEM SUITE the live plan maps its `lane` column to
     (v12: part 2 §1's table, mapped by the head's rule P18; every `engine/season/tests` file carries exactly one suite
     marker, placed in `references/season_test_suites.yaml`, so a batch runs its own lane's suite and never `-m season_loop` whole; Jordan, 2026-11-26)
     and any lane an item's `TESTS:` or `GATE:` line names. This skill chooses no lane and does not use `tools/tests_for_diff.py`, except in a v16 slice close (TRACKS pt 6), whose lanes are that tool's, `--base` over the slice's union diff. It runs at most once per
     batch, only if it can observe something CI will not (CLAUDE.md §0.4 cl.1), and no item runs it.
   - **It starts as Phase 2 opens, in the background**, on the snapshot step 0 took, launched as
     *Running a slow instrument* step 2 says: Phase 2's critics are read-only and need no CPU it holds,
     Phase 1 is not read-only and has finished, and the snapshot is the tree CI's first run reads.
   - **Each lane is a separate verdict.** Run each lane, one command after another; as
     each finishes, record its verdict and the snapshot SHA in a `suite verdict:` commit (§CHECKPOINTS), so a
     restart loses one run, not all.
   - **Flags.** Each command carries `--durations=30` (the accretion pass reads it) and `--timeout=<budget>`:
     a test's budget is a multiple of its last `--durations` reading, never a guessed number; the run's
     `--timeout` is the largest budget among the tests it covers; a tree with no reading yet runs without one
     and becomes the reading. A timed-out test is a measurement failure, not red or green (*Running a slow
     instrument* step 5). No `--maxfail`: it hides the red list Phase 3 reads.
   - **Wait on it with `Monitor`** on its log (CLAUDE.md §11 permits it for local jobs). Ending the
     turn is not waiting, and the 20-minute checkpoint timer never resumes a close.
3. **Phase 3.** Order and apply-before-next-reads (§3.1–3.4) as written there, against the cumulative
   diff. Phase 3's test runs wait until the background run has finished (it holds every core).
   - **Carried red.** A close-run red that fails the same way, with the same test id, when its file is
     run at `<open sha>` (a detached worktree) is CARRIED: it does not block this batch's close and is
     named in the close commit body. Only a red that passes at `<open sha>` blocks; it is fixed by
     CLAUDE.md §0.4 cl.4. Start from the previous close's quoted carried list and re-run at the base only
     ids not on it. Whether an item touched the test's file is no criterion: an item can break a test it
     never edits.
   - **Disposing of a carried red.** It is fixed if minimal (CLAUDE.md §0, *"fix it minimally"*). It is
     deleted only if its subject is superseded or retired (CLAUDE.md §0's ladder steps 1–2, citing the
     successor or what died), or if it is build-verification (step 4.2, class named in the commit body).
     Otherwise it becomes one `hole_register.yaml` row, or a ledger row if `needs_jordan` survives the
     ladder. A game-state red, or one asserting live design, is never deleted to reach green, and none is
     skipped, xfailed or quarantined (the live plan's stopping rule). Disposing of carried reds is
     out-of-scope work the batch plan states, never silent.
   - **After Phase 3**, re-run only the covering files of what Phases 1–3 changed since the snapshot (Phase 1's
     behaviour fixes are the newest edits the suite has not seen), with the flags above; an edit
     beyond every covering file's reach, or a snapshot-red fix that changes code beyond its failing file,
     gets the covering files in the lanes this close ran — never the whole suite again. That is CLAUDE.md
     §0.4 cl.4's "only what the fix diff reaches", read within the plan's lanes.
4. **The accretion pass — this skill's one addition, between Phase 3 and Phase 4** (the session's
   user, 2026-11-05: *"each batch creates its own specific tools and they accrete causing increasingly
   longer run times for test suites"*; *"as part of methodology execute close"*; Jordan, 2026-11-23:
   *"I care about unwanted accretion over batches."*). Phase 4 then grades the tree as it will be left.
   The orchestrator runs it in its own tree, over what the batch ADDED
   (`git diff --diff-filter=A --name-only <open sha>..HEAD -- tools tests engine`), the tests it
   edited, what it made redundant (an old tool or test an item replaced; CLAUDE.md §2 retires it in
   the same change), every test the suite run's `--durations` reading puts over its budget, **and every test of the batch's
   lane suite that has become superfluous, whoever added it** (Jordan, 2026-11-26: *"we should be removing any and all tests from
   suites as soon as they are irrelevant going forward esp ones that are being used to build mechanics but become superfluous once
   built"*): a test written to build a mechanic is retired the batch the mechanic is built, since its item's commit already records
   its falsifier; the lane suite is read at each close, not only the batch's additions.
   **A reader's discipline, with ONE mechanical backstop, `tools/ci_test_lane_ratchet.py` (Jordan,
   2026-11-23: *"Do NOT allow unwarranted accretion to happen"*): build no other guard (§0.1 pt 5); a retirement runs
   `python tools/ci_test_lane_ratchet.py --tighten` and commits `references/test_lane_caps.yaml`, and growth needs a warrant
   there; its output is deletions in
   the batch's close commit, never a document or a ledger row. For each such file:
   1. **A tool names its caller:** a CI step, a hook, a `ci_checks_registry.yaml` row, an import from
      `engine/` or `modules/`, or a named invocation in the plan. None: delete it; the commit is its
      record. A tool whose only consumer is this repository's own process is judged by §0.1 pt 5's
      predicate: delete it, or accept it and write nothing. It never earns a registry row because one
      batch needed it once.
   2. **A test stays only if it tracks where the game is** (Jordan, this rule's session: *"We don't
      need tests that keep confirming we built something correctly. We need tests that keep track of
      where our game is at."*). It is **game-state**, and stays, only if it observes (a) one of THE
      NINE requirements (`engine/season/requirements.yaml`; `python -m engine.season.harness.register
      --requirements`), (b) a behaviour of the season loop or a subsystem that a later batch could
      silently change, or (c) a pin the game's output crosses (a realm or corpus golden, an exported
      params round-trip, a compile gate). Everything else is **build-verification** — its subject is
      "this item was built as specified" (a planted-failure control or falsifier for that item's
      claim, an exact-shape check of a deleted or renamed symbol, a one-off migration check, a test
      whose only subject is a tool step 1 deleted), and scaffolding written to drive a build, an
      iteration or a patch is the same class — and it RETIRES here: its item's commit already records
      the falsifier and its outcome (CLAUDE.md §0.1 pt 3), so the close deletes the test file or
      function (where one file holds both, only the build-verification function). **Before deleting,
      confirm it is not the only observer of a game behaviour** — name the behaviour; if it is, it is
      game-state and stays. The producer's receipt names each new test's class (5.4); the orchestrator
      checks it, not trusts it.
   3. **A test's cost is read, not guessed**, from the suite run's `--durations` reading. A test over
      its budget, added by this batch or not, is judged first by step 2's class: build-verification is
      deleted, not rewritten; game-state is rewritten in-process or at no more than the live plan's
      test horizon, or deleted, unless it names what the cheaper form would miss. A test that starts a
      fresh interpreter (`subprocess`, `python -m engine.season…`) or runs seasons states the same.
      The reading is best-effort and never a baseline: record it in the close commit body (`reading
      @<sha>`); a per-test slowdown is located only by comparing two such readings.
   4. **Unearned, by `valoria-simplify`'s own list** (a second owner of a fact; apparatus where an edit
      to the existing owner would serve; dead or retired code), read at that skill. Its DISTIL mode is
      not run per batch.
   5. **No lane and no `tools/` ends the batch larger than it began without naming why.** BATCH OPEN
      item 5 recorded, as `reading @<open sha>`, each test lane's collected count (`python -m pytest
      tests/valoria engine/season/tests engine/tests --collect-only -q -p no:cacheprovider -m <lane>`:
      seconds, nothing runs) and `git ls-files tools | wc -l`; take both again now. A lane or `tools/`
      that grew names, per added test or tool, the game-state behaviour it observes or the caller it
      has, or retires it in this close; a net growth with nothing named fails the close. The next BATCH
      OPEN takes its own counts from the merged tree, so this close's counts are its baseline by
      construction and no figure lives in an index or handoff (CLAUDE.md §1).

   The close commit body names each deleted path with its class, and step 3's and step 5's readings; no
   other count or running total (CLAUDE.md §1).
5. **Phase 4.** Tier, escalation trigger, checklist and the top-down/bottom-up handshake (§4.1–4.7) as
   written there, against the post-Phase-3 diff. INTERDEPENDENCIES and the FORWARD/BACKWARD SWEEPS are
   likelier to find something real here than at single-item scale, because several items have landed
   together.
6. **Update the row** at each phase's end (`close <phase>`; a phase skipped by its trigger counts as finished), in a commit of its own if the phase edited
   nothing.

A CI result is **consumed only if it has already reported when its reconciliation step is reached**;
this skill never waits on GitHub (CLAUDE.md §11). A result not yet in is named in the report as
*unread*, and comes back through the user.

### 7. The last batch is also the run's `/close`

When the sequence is exhausted, BATCH-CLOSE is followed by `/close` (its suite step is BATCH-CLOSE's,
not run twice — lane validator, handoff, commit), **then** the BOUNDARY's expunge. The order is
deliberate: the in-flight row is deleted by the expunge, so it is the last thing to go and a death
anywhere earlier — the suite stretch included — still resumes from the row. A mid-run boundary does
not invoke `/close`.

### 8. BOUNDARY — expunge, merge `main`, then clear

Runs after BATCH-CLOSE's reconciliations are committed, after **every** batch including the last
(for the last, items 1 and 2 only, following `/close`).

1. **Expunge on disk — one commit.** **Before deleting anything, grep the tree for what points at it:**
   every remaining batch's rows (the plan and the lane handoff) for each handle and file about to go,
   and the code and registries for citations of the plan section it sits in (`git grep -n '<plan file>
   §<section>'` — `engine/season/requirements.yaml` cites plan sections and reads them). Delete only
   what nothing still needs. A **gate** naming a finished position or batch is satisfied: rewrite that
   reference, per the plan's own convention, to carry the landing SHA (a batch's: its closing commit)
   in this same commit. A position a remaining batch **reads**, or a section code cites, stays,
   narrowed, until that stops being true. Then remove the batch's finished positions and its `STOP …
   closes here` row, **by the plan's own rule for finished positions, edges and census rows**
   (CLAUDE.md §2); where that rule is a one-line evidence record in a history part, write it, once per
   position. This skill adds no row, count or narrative of its own (CLAUDE.md §1). In the lane
   handoff, remove the batch's handles from the Open rows that name them (a row naming only this
   batch goes; a spanning row is narrowed). Delete the in-flight row. Report the batch's record as its
   commit range, `<open sha>..HEAD`. A position the batch only part-finished stays, narrowed to its
   receipt's `NOT DONE`. A measured gap goes to the one `hole_register.yaml` row the plan's own rule
   allows; what BATCH-CLOSE found and applied is already in the commits; a finding nobody can apply
   without a decision becomes a ledger row only if it is `needs_jordan` after CLAUDE.md §0's
   five-step ladder, and is otherwise dropped — nothing is kept "for the next batch".
2. **Merge `main` into the branch — the run's last step before the stop** (a v16 track: TRACKS pt 3 instead).
   GitHub squash-merges each
   batch's PR, so `main` holds the previous close's squash while this branch still holds that close's
   commits one by one, and the files the expunge edits conflict with it. **`git fetch origin main`
   first, then skip when `git rev-list HEAD..origin/main` is empty** — a test against a ref not yet
   fetched is empty exactly when `main` has moved. Otherwise `git merge origin/main`: never a rebase,
   never a force-push. Read `git diff origin/main HEAD` on each conflicted file: where `main`'s side
   carries nothing the branch lacks, keep the branch side (`git checkout --ours`); where it carries
   something (a PR number written into a record, another session's edit), keep both. A conflict in
   code, or one that cannot be reconciled this way, is `STOPPED`. Commit the merge without `[skip ci]`
   and push it: **it is the head the confirming CI run reads** (§CI CADENCE).
3. **Clear the window.** This skill cannot clear its own context, so the boundary is a **stop**: report
   in a few lines the batch closed, its commit range, whether the confirming CI run was read or is
   unread, and the next batch's handle with whether its gates are met, then end with the status line
   (step 9). **A fresh process is the clear:** `tools/methodology_drive.py` starts one per batch and
   re-invokes as `approved: <the same text>`. Run by hand, tell the user to `/clear` (**not
   `/compact`**: a summary carries forward exactly the `C(k) \ C(k+1)` this rule discards) and
   re-invoke the same way. The finished positions are gone from the plan, so step 1 resolves only
   what remains. The driver is the operator's loop, outside any session; this skill never arms its
   own (CLAUDE.md §11).
4. **A batch is not handed to a subagent to obtain the clean window**: a delegate that cannot
   dispatch `valoria-author` and `valoria-critic` cannot run a batch. Whether a given agent type can
   is a probe to re-run before relying on it either way.
5. **If the invocation told the run to continue through several batches in one window**, do — and say
   at each boundary that **context was NOT cleared**: only the on-disk expunge happened, and every
   batch after the first carries the earlier ones' residue.

### 9. THE STATUS LINE — the one thing a driver reads

Every invocation ends its final message with exactly one line, last, plain text (no markdown), after
the human-readable report:

- `METHODOLOGY-EXECUTE: NEXT <batch handle, as its plan writes it>` — a batch closed and was expunged;
  at least one remains and its first item's gates are met. A driver copies the handle into the next
  invocation as `[next: <handle>]`.
- `METHODOLOGY-EXECUTE: READY <PR handle, as the plan writes it>` — a v16 track's PR is ready to merge (TRACKS
  pt 4); the coordinator reads it, not a driver, and the session ends its turn.
- `METHODOLOGY-EXECUTE: COMPLETE` — the sequence is exhausted, `/close` ran and the last expunge landed.
- `METHODOLOGY-EXECUTE: STOPPED <one-line reason>` — anything that needs a person: the approval stop;
  `approved:` text that matches nothing; an unmet gate or a `JORDAN` item; a `needs_jordan` ruling
  that survives CLAUDE.md §0's five-step ladder; an in-flight row that cannot be reconciled with the
  commits; a BATCH-CLOSE finding that can neither be applied nor rejected with a measurement; the next
  batch's gate unmet; **a partial batch closed** (its remainder shares the same text, which now
  matches nothing — name the remainder in the reason).

CI state goes in the report, never on this line. An invocation that dies before the line produces no
line, and **a driver treats absence as `STOPPED`**. The line is defined here and nowhere else.

## TRACKS — workplan v16 (`Lane <L> Track <t> [PR <n>]`)

Plan: `workplans/valoria_workplan_v16.md` (§1.4, §4.1 to §4.3), read there, never restated. A track's batch is a PR.

1. **Arguments.** `Lane <L> Track <t>`: the lane and the track's handle (`R04.c3`, `T0.in`). `PR <n>` is the
   track's n-th PR (`R04.c3/2`); a one-PR track omits it, a several-PR track that omits it is `STOPPED`. The
   coordinator's prompt also gives the base sha, the id blocks and what each PR waits on. The plan is the
   approved sequence: step 3's stop is skipped as `approved:` skips it.
2. **What is read, from the plan:** the lane's §7 section, the track's card (tests, hash class, functions and
   keys, write set, PRs, arrows, read-gates, audit conditions, realm lines with controls) and row table, §1, the
   requirement's card in §5, and the track's id blocks (§4.5; an exhausted block is `STOPPED`). Row text is
   read at its pointer (step 0). The PR's rows are the batch's items; the first commit's body names the
   functions and keys it will edit in each shared file (§1.4.9). An arrow orders the MERGE, not the build
   (§1.4.2 (a)): the ready line names one not yet met; a row that cannot be built without code not yet on the
   branch is `STOPPED`.
3. **Each PR opens from `main`'s tip** after the track's earlier PR has merged: `git fetch origin main`, then
   `git merge-base --is-ancestor <the earlier PR's last commit> origin/main`; if it is not, `STOPPED`. The
   branch's `open <sha>` is that tip. The in-flight row stays between a track's PRs; the last PR's BOUNDARY
   deletes it. A track expunges no plan row (a closed slice is deleted by its close commit, plan §1.2 pt 6).
   Merge `main` in only on a git conflict or when an arrow's PR has merged since the branch opened (§1.4.2
   (b)); never rebase or force-push.
4. **Report "ready to merge".** After its last `Item:` commit the session runs `python tools/tests_for_diff.py
   --run` over its own diff and the realm lines no read-gate holds (§1.2 pt 12), then ends its report with the
   four conditions of plan §1.4.3, each quoted as written there with the evidence that it holds, then the `READY`
   line. It never merges, never reads a CI result (plan §1.4.7) and never polls (CLAUDE.md §11).
5. **A read-gated line** is read only when the coordinator says the named row has landed. Then confirm it
   (`git fetch origin main`; the row's commit is an ancestor of `origin/main`), merge `main`, read the line
   there and report it; a 0 gets the one repair round, as a follow-up PR (plan §1.4.3 pt 4).
6. **One close per slice, by the closer plan §5 names** (`Closer:`), once the coordinator says every PR
   feeding the slice has merged; a track that is not the closer runs no BATCH-CLOSE. The closer runs it once,
   over `<the sha before the slice's first PR>..` `main`'s tip for `<open sha>..HEAD`, on the lanes `python
   tools/tests_for_diff.py --base <that sha> --run` names against the named-reds list (never the whole
   suite), with the other commands of plan §4.4.
7. **The 20-minute checkpoint timer stays this skill's own**, armed per track session; the coordinator arms none.

---

## THE ASSIGNMENT PLAN — every agent dispatch of a batch, planned at BATCH OPEN item 4

Jordan's directive, 2026-11-12: *"at the beginning of a batch it will carefully plan out all
agent assignments"*. It covers **both halves of the batch** — every Phase 0 producer and every
BATCH-CLOSE dispatch — because the close's roster is knowable from the same items' entries, and sizing
it only when the close arrives is how a batch ends with a fan nobody weighed. It reads only what the
batch already holds (each item's entry, the partition's edit and gate sets, `valoria-author`'s
contract, CLAUDE.md §10, `methodology-close` §2.2–2.4 and §4.2) and invents no tier, count or effort.

**The default needs no rows.** One producer per item, the orchestrator running `premise-check`
with its blind predictor (`methodology-close` §1.3), and `methodology-close`'s default Phase 2 roster,
antagonist and Phase 4 critic: the plan is one sentence saying so. **Rows are written only where the
plan departs from the default**, and for every producer a fan adds. Each row names:

- **item or lens** served · **agent type** · **model and effort**, set explicitly — producers by
  CLAUDE.md §10 (what the node does, not a habit); **critics as `methodology-close` §2.3, §2.4 and
  §4.2 fix them**, not re-judged · **isolation** (`worktree` for every producer; none for read-only
  critics and for a `valoria-measure` row) · **inputs handed** (the instruction text verbatim; the
  before-readings the baseline rule already holds; the commits it depends on) and **withheld**
  (another lane's instruction; any producer's reasoning) · **output form** (a receipt; a ruling per
  claim) · **what its absence would miss** (CLAUDE.md §10's *"ask what N-1 would miss"*). A row whose
  absence misses nothing is struck, not kept for symmetry.

**Order.** A shared-reading row first (a batched `valoria-measure` where several rows need the same
mechanical numbers — a census, a size sweep; CLAUDE.md §10 *"share the reading; fork only the
judgment"*; a single lookup is not a row), then Phase 0 rows in item order, then Phase 1 (only where the plan sizes more readers than
the orchestrator's own run, or skips the blind predictor), then Phase 2, then Phase 4. Phase 3 and the
accretion pass are the orchestrator's own and are not rows.

**Fans are decided here, not at dispatch** (the test is 5.2's). Two sub-parts, or two items, that name
the same file are a collision found at planning, where it costs a sentence: collapse to one producer — except two members of a set sharing a file only as §5 lets a live plan admit. A set is one row (its members; what serial building would cost).

**Recorded once, in the batch-open commit's body** (BATCH OPEN item 5) — one paragraph, no file,
ledger row or scratchpad note; the commit is its record and it dies with the range. It is **not an
approval stop**: it needs no confirmation, and an unattended driver is never blocked on it.

**Deviating.** A dispatch the plan does not list, or one that differs from its row (a producer
re-sized after a receipt, a lens added), is stated where it happens — the item's commit body, or
BATCH-CLOSE's report — with what the plan did not foresee. Re-planning the remaining rows is
permitted when a receipt shows the partition was wrong (state it in that commit); planning once and
then ignoring the plan is not.

---

## BATCHES — the unit of work, of verification and of context

**Whatever this skill is handed is a set of items, and the first thing done with it is to express it
as ordered batches.** A batch is three units at once: what is **built** together, **closed** together
(one BATCH-CLOSE), and **held in context** together.

### The partition — boolean intersection, not a headcount

Read each item's sets from its own content-owner entry (an ad hoc item: from the plan step 1 wrote,
which names them) — never guessed, never restated here:

- **edits** — what its WHERE writes;
- **gates** — what its GATE names (positions, decisions), any serial edge the plan states for it, and
  any item whose commit it needs. An ad hoc item's gates are those its plan names, or none.

Two items are **linked** when `edits(i) ∩ edits(j) ≠ ∅`, when `gates(i) ∩ gates(j) ≠ ∅` (the same
position or the same ruling), or when one gates on the other. What an item only *reads* goes into its
context set `C`: it decides what BATCH OPEN reloads, not which items share a diff. The **permanent
surface** links nothing, and is defined by kind, never by how many items name it: `CLAUDE.md`,
`CURRENT.md`, `HANDOFF.md` and the lane file, the plan's head, and the ledgers and registers every
position of the *plan* appends to (the hole register, the requirements register).

**By default a batch is a connected group of linked items**, ordered so every gate points from an
earlier item to a later one. Items with no link belong to different batches unless merged for a stated
reason; they commute, so the plan's order stands, or any order where there is none. Linked items read
and edit the same things, so they need one window, and their edits land in one diff where the batch's
reviewers see them together. A group may therefore be cut:

- **along any link, provided every cut link points forward** (the later batch's gates and files are
  met by the earlier batch's close and expunge having landed) and the cut is stated. Before cutting,
  name what carrying the whole group would risk (a long run with no verification checkpoint; a batch
  too large for Phase 2's fan or Phase 4's critique to hold; the suite's wall time, measured at the
  previous close, too long to wait on for one verdict); before not cutting, name what the cut
  costs (a re-read of shared files; an interaction only the joint diff shows). By judgment, never a
  fixed item-count.
- **Unlinked groups are kept apart or merged, by a stated reason either way.** Apart buys a cleared
  window and costs a full close each; merged saves a close and costs the union of their contexts, with
  nothing cleared between them.

### Where the batches live — follow whoever defined them; derive only what nobody did

**Sources, highest first; a lower source never overrides a higher one:**

1. **An in-flight row** (any session may have written it) — resume it (step 0).
2. **The live plan, and any scoped workplan it carves out by name** (CLAUDE.md §2: a carve-out's
   batches are its own and the plan schedules none of them). Recognise the forms plans actually write,
   and follow them as stated:
   - a **batch table or heading** (handle → positions, in dependency order) and a **`Batch` column**
     on a position table;
   - an explicit **boundary row** (`STOP. Batch N closes here`) — building stops there: BATCH-CLOSE,
     the boundary, the status line; the positions after it are the next batch;
   - a **gate that names a batch** (`GATE: Batch 1`) — met iff that batch's close has landed (BATCH
     OPEN item 3);
   - the plan's own **serial-edge and file-census tables** — they are the gates and edit sets, so
     derive nothing the plan states;
   - **per-batch discipline** the plan states (reading list, receipt, commit shape, tiers) — the
     plan's, and **below** CLAUDE.md and `methodology-close`: a plan-stated close, cadence or suite
     rule that differs from Phases 1–4, from the per-item rule here, or from CLAUDE.md §0.4 — lighter
     *or heavier* — is a conflict to state at the approval stop, never silently substituted and never
     silently adopted.
3. **Batch rows another agent or session left in the lane's handoff** for a task with no plan.
4. **A proposal or another agent's unratified plan** (`proposals/`, a delegate's report): input to the
   approval stop, presented and never adopted silently — a plan lives under `workplans/` (CLAUDE.md §2).
5. **Derived by the partition**, only where 1–4 are silent: present at the approval stop and, once
   approved, write into the plan that owns the positions or, for an ad hoc task with no plan, into the
   lane's `HANDOFF_<LANE>.md` Open table, one row per remaining batch (its items, files, gates); step 1
   reads both. That is an edit, committed with the in-flight row (BATCH OPEN item 5). A cleared window
   finds nothing else: no scratchpad file and no summary carries batch state across a boundary.

**The invocation text selects which batch to run; it never changes a batch's membership.** Text naming
a plan batch by its handle runs that batch. Text naming some but not all of one batch's positions, or
spanning batches, is stated at the approval stop: build the whole batch, or run a **partial batch** —
BATCH-CLOSE over just those items' range, the expunge removing just them; the plan's batch and its
boundary row stay.

Test every plan batch against the partition. A batch that gates on a later batch, or two of the plan's
own sources that disagree about a batch (a table against a column), is a conflict — say so at the
approval stop and leave the plan's grouping standing until it is ruled. Lumping more coarsely than the
partition would is the plan's judgment, not a conflict.

**A batch has ONE close (RULED, Jordan 2026-11-06: *"a batch is only supposed to have ONE close. if a
batch has multiple closes, then it is not a batch but a series of batches"*; *"methodology-execute
should only run the three-phase close once per batch"*).** A plan card that writes several closes
("close one", "close two") is a series of batches under one heading: this skill re-expresses its
remaining rows as batches of one close each, by the partition above, states the cut at the approval
stop, and runs the first; it never opens a second close inside a window, except a range close the plan names (below). Each close repeats the fixed
Phase 2 and Phase 4 floor, the expunge and a merge wait. **Amended (RULED, Jordan 2026-11-23: *"we can have more than one close if it makes process faster"*).** A live plan may name a **range close**: Phases 2 and 3 only, over a commit sub-range no later item edits. It runs while later items build; it makes no step-0 push, writes the diff file only, runs no premise-check, no suite, no accretion pass, no Phase 4 and no expunge, and its Phase 3 checks its own fixes with covering files only (no carried-red step). It never writes `close`: it records `reviewed <sha>`, its own last Phase 3 commit, so its fixes are inside what it reviewed. The batch's final close reads only commits after `reviewed` and runs the suite, premise-check (a premise is the element end to end, and a sub-range may hold only part of it), accretion pass and Phase 4 once over the whole range; it is the same review over disjoint commits, not a second wave, and every commit is reviewed once. The plan states the time the range close saves as an estimate; the close's measured wall time checks it. An unfinished range close resumes over `reviewed..` to its sub-range end. **A one-batch task writes no batch rows:** its
commits and its in-flight row are its record.

### THE CONTEXT SET — what each batch declares

A batch's **context set**, `C(k)`, is the reading list BATCH OPEN loads: its items' content-owner
entries, the files they edit and read, the registries their FALSIFIERS run against, the commits their
gates name, and the permanent surface. It is derived from the items' own entries — what *this* batch
needs. (A plan that keeps a per-batch reading list owns it.)

What persists across a boundary is the **intersection, `C(k) ∩ C(k+1)`** — in practice `CLAUDE.md` and
the user-level file, this skill and `methodology-close`, `CURRENT.md`, `HANDOFF.md` and the lane file,
the plan's head, and any registry both batches read. All of it is on disk, and a clear empties the
window's copy too, so BATCH OPEN reloads it: `C(k) \ C(k+1)` is never reloaded, `C(k+1) \ C(k)` is
newly loaded. **A fact one batch establishes and the next needs is not context, it is a dependency:**
it travels as a commit, a plan edit or a handoff pointer, and appears in the next batch's `C` as a
gate, never as a recollection. `valoria-author` is told the same: a fact worth keeping goes into the
artifact.

### THE IN-FLIGHT ROW — where a cleared window learns where the batch stands

While a batch is open, **one row in the Open table of the lane file its plan names** carries: the
batch handle, a pointer to the batch in the plan, **`open <sha>`** (`HEAD` before the batch-open
commit), **`built <handles>`** (each item's handle, appended **in that item's own commit**, which also
carries the trailer `Item: <handle>`, so a handle is listed if and only if its commit exists), and
**`close <none|1|2|3|4|final>`** (the last BATCH-CLOSE phase finished; `final` once `/close` has
committed); where the plan names a range close, **`reviewed <sha>`** (the last commit it read, its own fixes included; a range close never writes `close`). Handles and SHAs are ids and pointers, never a count or narrative (CLAUDE.md §1). In the
lane's three-column Open table (item | where it lives | next step): item `Batch <handle> — IN FLIGHT`;
where it lives, the batch's place in the plan plus `open <sha>`; next step, `built <handles> · close
<phase> · <what remains>`. For an ad hoc task with no batch row, the in-flight row is created whole
(items, files, gates, then these fields). **The expunge deletes the row with the batch: the ledger
exists only while the batch is open, which is why it is allowed** (CLAUDE.md §2 — a finished
position's record is its commit, not a mark).

---

## CHECKPOINTS AND BASELINES — Jordan's directive, 2026-10-09 (a container restart killed a running producer); CI cadence and baselines RULED 2026-10-13

**Checkpoints.** Work that exists only in a working tree is one restart from lost. At every producer
hand-back *before* verifying it, and before any long instrument run, the orchestrator commits a
checkpoint **on the producer's worktree branch** and pushes that branch (BATCH-CLOSE's suite run
instead records each tree's verdict and the snapshot SHA in an empty `[skip ci]` commit on the working
branch as that tree finishes, subject `[<scope>] suite verdict: <tree>`, never `WIP checkpoint:`): subject `[<scope>] WIP
checkpoint: <handle>` (CLAUDE.md §2's `[scope]` format, 72 characters at most, so keep the handle
short; "unreviewed" goes in the body), **no `Item:` trailer** (so the in-flight row never lists it; the
item's own commit is the verified merge, 5.3–5.4), trailers as any commit. Producers still never
commit — the orchestrator checkpoints. A checkpoint is recovery, not review, and starts no CI run
(*"A WIP checkpoint is just committing work so we don't lose it"*): BATCH-CLOSE reviews the whole
range, and a falsified attempt and its revert net to zero in that range (nothing to review; the hole
row is the record). A position its own falsifier rejects is committed with a `Falsified: <handle>`
trailer, then `git revert`ed, and the hole row cites both SHAs (the live plan's stopping rule). Dispatch
a long build in bounded pieces that return in tens of minutes, not one that returns in an hour. A
pre-commit validator that fails a checkpoint is fixed or reported, never bypassed with `--no-verify`.

**The checkpoint timer (CLAUDE.md §11, RULED: *"Allow 20 minute timers"*).** At BATCH OPEN item 5,
once the in-flight row is committed, arm a `ScheduleWakeup` of 20 minutes. Its wake does one thing:
commit a `WIP checkpoint:` on every live producer worktree branch and on the working branch, push them,
then re-arm. It is one-shot, never asks an external service anything, and is not re-armed once the
run's row is expunged (BOUNDARY). Any other use of it is CLAUDE.md §11's ban.

**CI cadence — RULED 2026-10-13 (the session's user: *"we don't need a CI run for a WIP checkpoint ...
A WIP checkpoint is just committing work so we don't lose it"*; *"We run CI at the end of a batch,
correct whatever is required then, implement all fixes and changes and everything as per the closing
sequence, and then we run CI again to confirm that we successfully did it"*; *"we also don't need to
re-run an entire CI if we can tell from one season or two if something isn't working"*).** CI runs
twice per batch:

1. **At the end of the batch** — the push of its last `Item:` commit, which opens BATCH-CLOSE.
2. **To confirm** — the push of the branch's head after every fix, CI's and the closing sequence's
   have landed: the BOUNDARY's merge commit, or, where no merge is needed, the last fix commit. There
   is one confirming head. A red confirming run is fixed with the failing file only (CLAUDE.md §0.4
   cl.4), then pushed once more.

**CI needs a PR.** This repo's CI triggers only on a push to `main` or a pull request into it, so
neither run starts unless a PR is open for the branch: BATCH-CLOSE step 0 opens it if it does not
exist, and no other push starts a run. Where the first run's place falls among the closing phases is
`methodology-close`'s ("Where CI runs"). **Neither
result is waited for** (CLAUDE.md §11): consumed if reported when its step is reached, otherwise
unread and returned through the user.

Every other commit of the batch — the batch-open row commit, checkpoints, earlier `Item:` commits,
`Falsified:` commits and their reverts — carries `[skip ci]` in its message. GitHub reads it from the
HEAD commit of a push or a pull request, so what matters is that no other push's head commit lacks it.
Between the two runs, judge a change with the cheapest instrument that can see it — the covering test
file, or a one- or two-season probe — never a full CI run, and never CI to find what a probe already
shows. How many seasons a probe runs, and when `aperture 4 0` runs at all, is the live plan's
test-horizon rule.

**Baselines — RULED 2026-10-13 (the session's user: *"Every previously run CI is a baseline to use for
the next run CI, so we don't need to constantly take baselines since we've already ran a CI"*).** The
readings of the previous CI run, and the after-reading each item records since, are the baseline: a
baseline already held is not re-taken. Every reading names its SHA (`reading @<sha>`) and is recorded
in the first commit made after it completes (an item's, in its commit body); the next item's
before-reading is that record, and producers are *given* their before-readings, never asked to
re-derive them. Re-measure only when `git diff <sha>..HEAD` touches what the instrument can reach AND
the item cannot be judged without it; then re-measure at the reading's own season count (a 1-season
hash cannot vouch for a 4-season reading), while an error is seen at the first season it occurs. No
new document holds the readings (CLAUDE.md §1, §0.1 pt 5).

**Running a slow instrument** (the live plan's caps and horizons govern; the unit of cost is seasons,
not "one realm, one season", and it is superlinear in them).
1. *Size it.* Time two sizes on the axis that will scale (1 and 2 seasons), fit the growth, extrapolate
   with a margin, and divide the CPU estimate by the CPU share the machine will give it. If the
   estimate exceeds the tool's background maximum, split the run (storybar by seed; re-merge the pooled
   rows only after checking the merge) or cap it: Jordan 2026-10-10, storybar at 3 realms.
2. *Launch.* `exec python -u … > log 2>&1`, so `$!` is python and not a wrapper shell; in the same call
   write `$!` and `ps -o lstart= -p $!` to a pid file; a reading counts only if the log ends with an
   `EXIT 0` line a wrapper appends. Export the same `PYTHONHASHSEED` to every process of a comparison.
   Parallel budget: `max(1, nproc - round(load average))`; the instruments are single-threaded, and
   producers' `pytest -n auto` already holds every core.
3. *Judge it.* CPU time (`ps -o cputime`) advancing separates a working process from a blocked one; it
   cannot separate a long run from a livelock, and these instruments print only at the end. The
   backstop is the size estimate: a process past 3x its estimate is examined, not assumed dead. Before
   trusting a PID, check `/proc/<pid>/cmdline` and the start time still match. `Monitor` (CLAUDE.md
   §11, allowed for local jobs) may watch the log and CPU time.
4. *Find it.* `pgrep -f '^python -m engine.season.harness.<name>'`, anchored: an unanchored or
   bracketed pattern matches the `bash -c` wrappers too. Never `pkill -f` from a shell whose own
   command line names the pattern.
5. *Say so.* State the measured runtime in the producer brief. Use the shell's `time`; `/usr/bin/time`
   is absent. A limit that kills a run, a pytest `--timeout` included, is a measurement failure,
   reported as one, never read as a result.

## GUARDRAILS

- **Phase 0 is additive, never a substitute** (see Cadence).
- **Nothing crosses a boundary but the tree.** A receipt, a finding, a SHA or a decision that is not in
  a commit, the plan, the handoff or the permanent surface does not exist for the next batch; if the
  next batch needs it, the partition missed a link — add the link or write the fact down, never
  reconstruct it from memory. No scratchpad file or summary carries state between batches. (Auto
  memory, where enabled, loads in every fresh process: fresh context, not fresh memory — treat it as
  permanent surface and put nothing batch-specific in it.)
- **Expunge deletes; it keeps no log of its own.** A "batch k done" row, count or narrative that the
  plan's own rule for finished positions does not prescribe is the growth CLAUDE.md §1 forbids; the
  only state this skill keeps is the in-flight row, and only while its batch is open.
- **The assignment plan is a paragraph in a commit body**, never a file, ledger row or scratchpad note.
- **No new roster entry.** Phase 0 dispatches `valoria-author`; BATCH-CLOSE dispatches
  `valoria-critic` for Phases 2–4, as `methodology-close` does, and whatever `premise-check` sizes for
  Phase 1 (`methodology-close` §1.3); `valoria-measure` where the plan names a
  shared reading.
- **Nothing here is a fixed count.** Producer-fan size, agonist-fan size and batch size are each read
  from the instruction (or the batch) at hand every time.
- **No self-scheduling** (CLAUDE.md §11, as always).
- **Produces edits, not documents.** No directory beyond `skills/methodology-execute/`, no findings
  file, no build log kept past the receipts Phase 0's producers already returned.

## FALSIFIERS

| the claim | what would show it false |
|---|---|
| "the agent assignments were planned at batch open" | a producer was dispatched before the batch-open commit existed (it precedes the first `Item:` commit in `git log`); or a dispatch ran, at Phase 0 or BATCH-CLOSE, that the plan neither lists nor defaults to, with no deviation stated; or two sub-parts or items of the plan share a file, beyond what §5 lets a live plan admit for a set, and the plan did not collapse them to one producer; or a critic row sets a tier or effort `methodology-close` fixes differently |
| "one producer was enough" | the instruction itself named independent, file-disjoint sub-parts, and only one dispatch ran with no stated reason to collapse them |
| "the build matched the instruction" | the produced diff's scope is broader or narrower than the instruction's own `WHERE`, or silently substitutes a different fix for the one named — what BATCH-CLOSE's FIDELITY TO PLAN lens exists to catch; if it passed anyway, name why |
| "fanned lanes integrated cleanly" | 5.3's merge resolved a same-file collision instead of stopping and rebuilding that file as one producer |
| "the parallel items were independent" | two members of a set shared a file of their WHERE beyond what §5 lets a live plan admit, a gate or a gate chain; or a member's gate was unmet when the set was dispatched; or a member was a hash mover outside §5's mover-set floor (a pair no critic read, or a member lacking either reading) and the live plan's restrictions; or a member was merged before the one before it was committed, or integrated from its parallel worktree after the set was dropped; or the members' commits landed out of plan order, or, with no live plan naming the set, any commit did |
| "the gate was met before building" | an item's gate (a workplan `GATE`, or the gates an ad hoc plan names) named a position or a Jordan decision that had not actually landed |
| "the batches were partitioned, not sized" | an item's gate is met only by a later batch, or a link was cut with no stated reason |
| "the batch size was right" | a linked group was carried whole through BATCH-CLOSE with no stated reason not to cut it along a link, or was cut with no stated reason the whole group would have been too large (a plan's own cut: stated at the approval stop) |
| "the plan's batches and boundaries were followed" | a batch, boundary row, batch-named gate or carve-out that a plan defines was re-derived, re-split, merged or crossed (building ran past a `STOP … closes here` row without BATCH-CLOSE) with no conflict stated at the approval stop; or a plan-stated close or suite rule was adopted over `methodology-close` or CLAUDE.md §0.4, or overridden, without that statement |
| "the context was cleared at the boundary" | the next batch's work cites a receipt, finding, SHA or fact that is neither on disk nor in the permanent surface; or two batches ran in one window and the report did not say context was NOT cleared |
| "the expunge took only what no remaining batch needs" | after the boundary commit, a remaining batch's gate or reading list names a handle or file that is gone from the tree, with no landing SHA written in its place |
| "the batch was expunged" | a finished position, or its in-flight row, is still present after the boundary commit, or that commit added a narrative, a "done" row or a count beyond what the plan's own rule for finished positions prescribes |
| "the batch resumed from its row" | a resumed batch rebuilt an item whose handle was in `built`, skipped one that was not, re-ran a BATCH-CLOSE phase at or before `close`, overwrote `open`, or trusted the row over the commits where they disagreed |
| "BATCH-CLOSE ran once per batch" | the full pytest suite, `/code-review`, `/simplify`, `layer-conformance`, the premise-check run, the agonist/antagonist fan, or the terminal critique ran between two items of the *same* batch (outside a range close the plan names), or the review phases (or a premise-check the trigger required) did not run before the batch's items were reported done (the suite runs per CLAUDE.md §0.4 cl.1, not unconditionally; its one run starts in the background as Phase 2 opens, on the snapshot of the last `Item:` commit that step 0 took, and Phase 3's covering-file re-runs are not a second run); or after a red, the whole suite ran again over trees the fix diff could not reach; or a tree's verdict was not recorded in a `suite verdict:` commit as it finished |
| "the close ran only what the plan names" | the close ran engine/season/tests, engine/tests or a `-m` lane that neither the batch's lane (the plan's P18 mapping) nor an item's `TESTS:` or `GATE:` line names, or (outside a v16 slice close) chose a lane by `tools/tests_for_diff.py`, or (in one) ran lanes other than `tests_for_diff.py --base`'s, or ran `tests/valoria` whole |
| "the red was carried, not blocking" | its file, run at `<open sha>`, passed, or failed another way or under another test id; or it is not named in the close commit body; or it was skipped, xfailed or quarantined, or deleted while game-state or asserting live design, or deleted with no successor, retired subject or build-verification class cited |
| "the timeout was a budget" | a `--timeout` value no `--durations` reading names a multiple of; or a timed-out test was reported as red or green rather than as a measurement failure; or the close run carried `--maxfail` |
| "CI ran twice per batch" | a CI run started on a commit other than the batch's last `Item:` commit or the confirming head (a pushed head commit without `[skip ci]`), no PR existed when the first run was due, or a full CI run was used to find what a covering test file or a one- or two-season probe could show |
| "the accretion pass ran" | a tool or test file in the batch's added list has no stated caller or observed behaviour and was neither deleted nor given a stated reason; or a build-verification test (or scaffolding) the batch added or edited survives the close, or a deleted one was the only observer of a named game behaviour, or a deletion's class is not in the close commit body; or a test over its budget in the close run's `--durations` reading was left as it was with no statement of what the cheaper form would miss; or the pass ran after Phase 4; or it added a file, row or document rather than deleting one |
| "accretion was stopped at the source and across batches" | a producer's brief lacked the 5.1a rule; or an item's commit left a build-verification test, a test with no lane, or a tool with no named caller in the tree; or the batch-open commit lacks the lane and `tools/` counts (`reading @<open sha>`); or a lane's collected count or `tools/`'s file count is larger at the close than in that reading and an added test or tool names no game-state behaviour or caller and was not retired; or a count was kept in an index or handoff rather than taken from the tree |
| "the v16 track ran as the plan says" | a PR opened from other than `main`'s tip, or before the earlier one's last commit was on `origin/main`; another track's row continued; a ready line missing one of §1.4.3's four conditions or its evidence; a read-gated line read before the coordinator said its row landed; or a close run by a session that is not the slice's closer |
| every Phase 1–4 claim, at BATCH-CLOSE | `methodology-close`'s own falsifier table, unchanged, checked against the batch's cumulative post-Phase-0 diff |

**If this skill's guidance conflicts with `CLAUDE.md`, `architecture/`, or `methodology-close`, they
win.** This file and `methodology-close` are methods; those are the rules, and `methodology-close` is
the senior method where the two overlap.
