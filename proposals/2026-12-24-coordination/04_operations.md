# Operations, 2026-12-24 05:40 UTC to 2026-12-25 07:59 UTC

## Status: WORKING RECORD. Reference only; ratifies nothing.

Marks: **[V]** I ran it or read it at the place named. **[I]** inferred; act on it, expect to correct it.
Times are UTC and are targets, not measurements.

## 1. Launch now

Seven, beside the six repair sessions already running (an eighth, L8, has been added since: 1.6). All branch from `main`.

**1.1 Three that no design can change.** Merge each as soon as it passes (§3.4).

| # | title | model | may write | why it is certain |
|---|---|---|---|---|
| L1 | Make a season run faster, same result | Sonnet | see 1.6: `world_q.py::practice`, `sigma.py::odds_of`, `containment.py::descendants`, `queries/cache.py` | open, not started, in `HANDOFF_IN.md` (row "Test-suite and season-loop speed work"). Two seasons at one seed take minutes [V]. Every track reads three seeds, twice, so this is paid back many times |
| L2 | Re-measure the battle contact table | Sonnet | `references/mb_contact/duel_grid.json`, `engine/engine_params/mb_contact.json` | `python tools/export_mb_contact.py --check` refuses: table `32c4cee2531c`, tree `a42db1e31d15` [V]. `H-1325` says a full re-run is owed. 1,842 cells [V]. v16 took 5 to 8 hours (`03_planning_inputs.md` §2). Machine time, few tokens |
| L3 | Make two pass conditions readable | Sonnet | `engine/season/harness/decision_spread.py`, `harness/aperture.py`, and, only if the trace ends there, the loser's write in `loop/effects_army.py` | R-08.a stands `unread`: nothing prints a tied pair's score. R-07.c stands `no`: the losing side's receipt reads 0, 0, 0 while fields are fought 9, 4, 3 [V, `requirements.yaml`] |

**1.2 Three that Jordan has ruled and nobody has built.** The behaviour is ruled; how it works comes from
PR #772, which #773 is still interrogating. So: build now, **hold the merge** until the adjudication (§2) confirms
the mechanism. The risk is some rework.

| # | title | model | may write | ruling |
|---|---|---|---|---|
| L4 | Common people move only when hungry, homeless or in danger | Sonnet | `queries/world_q.py::WorldReader`, `epistemic.py::_ch_witness_key`, `rosters.yaml` (the new term and its row), `decision/options.py::_opening_set` | `ED-SE-0076`; #772 change 21 |
| L5 | Orders: read, obeyed by regard, and ignored at a cost | Sonnet | `rosters.yaml: read_to_addressee`, `data/rosters.py::check_record_verb_rosters`, `loop/witness.py` (beside the ignored-petition block), `decision/choose.py::stance_referent`, the rows `comply`, `evade / defy`, `construe` | `ED-FA-0059` ("Building it is owed"); #772 changes 3, 13, 14 |
| L6 | An heir keeps the title; a ruler's pardon is not the prisoner's to refuse | Sonnet | `loop/effects_governance.py::_eff_succeed`, `::_eff_pardon`; the rows `succeed`, `pardon` | `ED-FA-0080`; #772 change 5 (first row) and `05`, "pardon". Surrender is left out: it needs sieges first |

**1.3 One for the critical path.**

| # | title | model | writes | why |
|---|---|---|---|---|
| L7 | Map the code the ninety-day season must change | Opus subagent of the coordinator | `proposals/2026-12-24-coordination/07_days_season_map.md` | the season is ruled (`R14`, `R23`, #769 part 9 §2) and is the largest build. The words "lap" or "laps" appear in 39 season files outside the tests, most in `queries/person_q.py`, `queries/world_q.py`, `loop/driver.py`, `loop/witness.py`, `loop/deliberate.py` [V, by grep]. Nobody has listed what each use needs to become |

### 1.4 The briefs (paste as they stand)

**Common tail, on every build brief:**

> Repository jordanelias/ttrpg. Branch `claude/<handle>` from `main`'s tip. Read CLAUDE.md §0, §0.1, §0.4 and §10
> first. Commit and push at least every 30 minutes, work in progress included, `[skip ci]` in those subjects.
> Before you edit, name in a commit body the functions and keys you will change; change nothing outside your list:
> if you need to, stop and say so. Do not edit `CLAUDE.md`, `CURRENT.md`, `workplans/`,
> `engine/season/requirements.yaml`, `tests/_realm_goldens.py`, `references/test_lane_caps.yaml`. Allocate no
> `ED` or `H` number: put assumptions in the pull request body as `[ASSUMPTION; Jordan to correct]`. Never skip,
> delete or loosen a test to get green. Do not read CI, arm a timer, or spawn a second review. Write the test
> first and see it fail. When done, merge `main` into your branch, run what `python tools/tests_for_diff.py`
> names, open a pull request into `main` with the PASS block, and message the coordinating session
> `session_01Ub36iMCum4EvtmubSDHb6d`: `COMPLETE <handle> <PR> <head sha>`, or `STOPPED <handle> <the one question>`.
> If you cannot finish, push what you have and send `STOPPED`.
>
> PASS block: `base:` the `main` sha you merged. `files:` output of `git diff --name-only <base>...HEAD`.
> `lane:` the exact command and its last line. `failing:` every failing test id, each with the result of the same
> test on `<base>`. `hash:` seed 0, two seasons, before and after, and EQUAL or the change that moved it.
> `played:` the command, and its counts at seeds 0, 1, 2 beside the same command on `<base>`. `undone:` what is not
> done or not checked.

**L1** (superseded by 1.6). "Make a season cheaper to run with no change to any result. Profile first
(`python -m engine.season.harness.aperture 1 --seeds 0` under `cProfile`), and quote the profile. The recorded
suspect is `epistemic.py::observers_for`, about a fifth of a run when last measured; if the profile now names
something else within `epistemic.py` or `loop/witness.py`, take that. Proof: `World.content_hash()` equal before and
after at seeds 0, 1 and 2, two seasons, and wall time before and after on the same machine. A change that saves
under 5% is dropped. If the hot spot is outside those files, `STOPPED` with the profile."

**L2.** "`python tools/export_mb_contact.py --check` refuses because the table was measured on an older duel engine.
Re-measure with `tools/calibrate_mb_contact.py`, in chunks as its docstring describes, one background process at a
time, pushing each finished chunk to your branch. Time one small chunk first and report the total it implies. Merge
the chunks with `--complete`, export, run `--check` and `tests/valoria/test_export_mb_contact.py`. Change no code. Before
you start and before you finish, compare the tree's engine fingerprint: if a merge to `main` has moved it, `STOPPED`."

**L3.** "Two pass conditions in `engine/season/requirements.yaml` cannot be read. R-08.a: make
`decision_spread --decisions` print, for each tie at the top, both candidates and their choice scores. R-07.c:
`aperture 4` reports losing-side stance receipts of 0, 0, 0 while fields are won and lost. Trace one lost field at seed 0
by hand and say which it is: the reader misses a write that happens, or the game never writes it. Repair the
one that is wrong. Show each reader reading above 0 on a world where the thing must be present; run that once and do
not commit it. Do not edit `requirements.yaml`; put the readings in the pull request."

**L4.** "Build `ED-SE-0076` (branch `claude/epic-allen-o75h44`, `registers/editorial_ledger_se.jsonl`): common people
move only when hungry, homeless or in danger. The design is change 21 in
`proposals/2026-12-23-verb-design/02_changes.md` on branch `claude/friendly-cannon-gku8qu`. Two commits: (a, b) a person with no
location may set out, and learns their place was destroyed; (c) `migrate` is offered to the common people only on
one of the three needs. 'In danger' must read an existing fact, not a new number: name it. Report acts by verb
before and after at seeds 0, 1, 2, two seasons, and whether `restore` is now chosen. Do not merge."

**L5.** "Build `ED-FA-0059` (branch `claude/epic-allen-o75h44`, `registers/editorial_ledger_fa.jsonl`): regard for whoever gave
an order affects whether it is obeyed, and not obeying has consequences. The design is changes 3, 13 and 14 in
`proposals/2026-12-23-verb-design/02_changes.md` on branch `claude/friendly-cannon-gku8qu`. Open **two** pull requests:
change 3 alone first (a warrant, charge or order reaches the person it names), because courts and peace by letter wait for it;
then 13 and 14. Do not build change 15 or any motive aimed at dismissal. Do not merge either."

**L6.** "Build two repairs that `ED-FA-0080` needs (branch `claude/epic-allen-o75h44`). A half-won `succeed` must not
destroy the heir's title. A seat's `pardon` must not be decided by the prisoner's dice. The designs are
change 5 in `02_changes.md` and 'pardon' in `05_court_custody_seats.md`, both in
`proposals/2026-12-23-verb-design/` on branch `claude/friendly-cannon-gku8qu`. Pardon lifts custody and a ban, never
service, and leaves the verdict on record. Invent no motive for mercy: report that nothing prompts it. Do not merge."

**L7.** "Read `proposals/2026-12-23-season-time-model_part2.md`, `part9` and `part12` if it has landed (branch
`claude/quirky-davinci-5ti0g2`), and §7 of `proposals/2026-12-24-season-idea-adjudication.md` (branch
`claude/epic-allen-o75h44`). Write three things. (1) Every place under `engine/season/` that assumes five laps, one scene a
lap or once-a-season order: file, function, what it assumes, what the ruled season needs. (2) The build cut into pieces with
separate files where that is possible, naming the piece that cannot be divided. (3) The exact amended text for the
ratified rows part 9 §5 names (`04` §C.1, Part D rows 17 and 51, §A.3 row 15; `holonic_ARCHITECTURE.md:1210`), each
with the ruling it rests on. Redesign nothing. Mark whatever part 12 could change."

### 1.5 Considered and not launched

- **Splitting `world_q.py`** (10,972 lines [V]) so more sessions can work in it. It was in conflict in 23 of v16's
  245 merges [V, replayed], 321 Python files mention it [V], and five repair sessions are in it now. The split would cost more than it saves today.
- **Moving the army installer into `boot/`** (#772 change 19, first half): the people/history/boot repair session has it, since the red test is
  `test_boot_module.py` [I: confirm with that session].
- **The span reader** (#769 part 11 §5.1): ruled for the first stage, but part 12 is rewriting its statement. Part 12 landed at 05:42 and it is launched as L8.
- **Peace by letter or envoy** (`ED-FA-0058`): needs L5's first pull request and change 6. It is a plan track.
- **Four-season base readings:** wait until the repair sessions have merged; before that they measure broken play.
- **The Godot kernel and view client** (exempt from the port gate, `CLAUDE.md` §6): `valoria-game` is not attached (§5, J3).

### 1.6 Launched at about 05:43, and two messages still to send

**L1 is aimed at the wrong place, and needs this now.** I gave it the handoff's recorded suspect. A profile I ran since (two seasons, seed 0,
`harness/populated.py::run`, 433 s under `cProfile`) reads `observers_for` at 4.8 s, about 1% [V]. The time is in scoring what people might do:

| where (cumulative, overlapping) | seconds |
|---|---|
| `decision/choose.py::rank`, of which `settle_efforts` 168 | 307 |
| `seam/wrappers/sigma.py::odds_of`, about 199,000 calls | 199 |
| `queries/world_q.py::practice`, about 200,000 calls, **63 s in its own body** | 85 |
| `queries/world_q.py::questions_for` | 91 |
| `decision/options.py::_opening_set` | 49 |
| `state/containment.py::descendants` | 46 |

> Your target is wrong; it was mine. `observers_for` is about 1% of a run. Start with `queries/world_q.py::practice` (called about 200,000 times in two
> seasons, 63 of 433 s in its own body), then `seam/wrappers/sigma.py::odds_of` and `state/containment.py::descendants`. Your write set is now
> those three functions and `queries/cache.py`. Do not touch `decision/choose.py` or `epistemic.py`. A cached answer must be dropped by every write it depends on: name
> those writes. The proof is unchanged: equal `content_hash()` at seeds 0, 1 and 2, two seasons, and the time before and after.

L1 to L6 are running as sessions, L7 as a subagent (it writes `07_days_season_map.md`; `05` and `06` are collations), and the span reader as **L8**, since
#769 part 12 has landed. They got the tail above, which lacks four things the planning collation shows are needed. Send L1 to L6 and L8 this, and put it in every later brief:

> Four additions. (1) Run `python tools/session_provision.py` first, and read hashes under Python 3.11 (a `python` and `python3` shim to
> `/usr/bin/python3.11`, first on PATH): 3.13 gives different ones. (2) Before the pull request, run the test files covering your edit and the
> subsystem suites they belong to (`python tools/tests_for_diff.py --suite <names> --run`; `--list` names them), not the whole season lane, which can take
> three hours, but do say which suites you ran. (3) Cite a ruling that is not yet on `main` in the pull request, not in a file. (4) Run `methodology-close` once over
> your diff before you report `COMPLETE`.

## 2. The critical path to an adopted plan

Collations `01` to `03` are in, #771 handed back at 05:40 (`79b578b13`), and #769 part 12 landed at 05:42 (`43c59d319`). Only #773's verb interrogation still moves.
Reading and judging split by subject; only the last step is shared.

### 2.1 Two rules that keep it short

- **Do not judge a verb twice.** The #773 session is already running Fable over all 75 verbs. Its output *is* the verb
  adjudication; F3 only joins it to #772 and settles what the two disagree on.
- **Late work folds in, it does not hold.** At a node's cut-off it takes the last pushed head and lists what it did not see. What
  arrives later becomes a new queue item (§3.6), never a second round on an adopted card.

### 2.2 The nodes

All are subagents of the coordinator and write into `proposals/2026-12-24-coordination/`, except the plan files.

| node | model | reads | writes | starts | done by |
|---|---|---|---|---|---|
| **F1** conflicts and calls | Fable | `01` (C1 to C36, "Stated as ruled", "Still open"), the seven calls in #772 `00_head.md` | `10_decisions.md` | now | 06:30 |
| **F2** time and the five spans | Fable | `06_time.md`; #769 part 12 (the current statement) and part 2 (the rulings); #773 season adjudication §7; `07_days_season_map.md`, whose `[P12]` marks it settles | `11_time.md` | now | 07:00 |
| **F3a, b, c** verbs: courts, orders, seats · news, papers, bonds · force, land, goods | Fable, three at once | `02_verbs.md`; #772 `05`, `06`, `07`; the matching part of #773's interrogation | `12a`, `12b`, `12c` | each when its part of #773 is pushed, or 07:30 | +40 min |
| **F4** content, the world, institutions | Fable | `05_content.md`; #771 at `79b578b13` | `13_content.md` | as soon as `05` lands | 07:00 |
| **F5** join | Fable, one | `10` to `13` only | `20_reconciled.md` | when F1 to F4 are in, or 08:30 | +25 min |
| **O1** the plan's head | Opus | `03`, §3 below, v16 §1 and §4 | `workplans/valoria_workplan_v17.md`: rules, what passes, owners of shared functions, id blocks, the queue, known reds | now; it needs no adjudication | 08:00 |
| **O2 to O5** track cards: time · verbs · content and people · instruments and repairs | Opus, four | the F file it follows, the code it names | `_part2` to `_part5` | each when its F file lands; O5 now | +40 min |
| **O6** fit together | O1 continues | all parts | write sets compared pair by pair by a throwaway script; arrows; the launch order | 08:55 | 09:15 |
| **R** review | see 2.4 | the plan | findings | 09:15 | 09:35 |
| fixes, adoption, launch | O1; the coordinator | the findings | the adopting commit | 09:35 | **10:00** |

If the verb interrogation is thin at its cut-off, the plan is adopted at 10:00 without it. If it is early, every later node moves up; no clock time here is a reason to wait. About 22 hours then remain.

### 2.3 What each adjudication file must hold

One table row per item: handle; what will be built, in one sentence; its standing (Jordan's words and where, or
"our call"); the function that owns it; what it must land after; the test that would show it wrong; what it overrules. Then: what
was dropped and why. No history and no survey. F5 decides only collisions **between** files: one function claimed twice, one situation with two
prompt rows (only the first matching row of `occasion_answers` counts), one number set two ways, one ruling read two ways.

Anything only Jordan can answer gets a **default**, is built on it, and goes on one list. Nothing waits.

### 2.4 The review: one round, two readers, 20 minutes

- **Accuracy** (`valoria-critic`, Opus, read-only): opens every `file::function` and every ruling a card cites; checks that nothing
  called ruled is only a call, and that each "today" was read on `806545a9` or later.
- **Can it be built** (Sonnet, read-only): takes six cards from the largest parts, and says what it would do first, which
  file it would open and what it would have to decide for itself. **Each thing it would have to decide is a defect in the card.**

Fixes are applied once and not reviewed again (`CLAUDE.md` §0). A card that cannot be fixed by 10:00 leaves the plan and joins the queue
as "not ready".

### 2.5 The adopting commit

On the coordinating branch: v17 in, v16's five files deleted with exact `FORK:` rows, `CURRENT.md` and `HANDOFF_IN.md` pointed at it, id
blocks landed, and `methodology-execute`'s TRACKS section pointed at v17 (it names v16's paths and sections today). `main`
does not get this until Jordan says so (§5, J1); until then every brief carries its whole card, and names the coordinating branch for the rest.

## 3. The fan-out

### 3.1 How many at once

**About 17 to 20 sessions at launch, not more.** The limit is shared functions, not machines.

| measured | figure |
|---|---|
| merge commits reaching `main`, 15 to 18 December, replayed with `git merge-tree` | 245; **135 conflicted** [V] |
| of those, conflicts in a hand-written code or data file | **67**; the rest were only generated files, caps, ledgers, handoffs, plan files or the hole register [V] |
| most often in conflict | `sim_params.json` 61, `test_lane_caps.yaml` 53, `hole_register.yaml` 42, `world_q.py` 23, `season_registries.json` 20, `rosters.yaml` 17, `sigma.py` 13, `fixtures.py` 13 [V] |
| changes or verb repairs naming one function, `opening_set` | about 14 (`02_verbs.md` §4a) |
| the same for one table, `occasion_answers` | 7, change 16 being many rows |
| v16's widest layer of tracks that could start together | 17 (its §3.4) |

So half the conflicts go away by rule (3.3), and two hot points need one owner each. Past about 20, sessions queue at the
same functions [I].

### 3.2 The tracks

Provisional: O1 to O6 set the final list. Paths are under `engine/season/`. A bold name has one owner.

| track | owns | carries (labels as in `02_verbs.md`) | its merge waits on |
|---|---|---|---|
| **OFFER** | **`decision/options.py::_opening_set`** | *first pull request:* a verb row can state a need, read by one filter, so that others add rows and stay out of this function. Then 1, 5 (speech), the offer halves of the W items | L4 |
| **PROMPTS** | **`rosters.yaml: occasion_answers`** and its producers' stamps in `questions_for` | 8, 11, 15, 16, 17's row, #771's rows: one at a time, each read alone | OFFER/1; each row's producer |
| **REFUSE** | **`loop/resolve.py::_fold`**, `data/requires.py`, `WorldReader` | 4, then W-transfer, W-exchange | L4 |
| **NOTICE** | **`epistemic.py::notice`**, delivery in `loop/witness.py` | 2, W-surveil, 18 last (after 17; its saves with 19) | L4, L5 |
| **CHOOSE** | `loop/deliberate.py`, `decision/choose.py` | 10; what prompted each act, recorded on it (part 12 §B7 step 2; stories cannot be read without it); 9 after 4, read alone | L5 |
| **COURTS** | the court effects in `effects_information.py` and `effects_governance.py`; `world_q` venue functions | 7, W-carry, W-convene, W-determine, W-argue, W-warrant; 23 after 8 | L5/1 |
| **ORDERS** | order and seat effects | W-construe, W-defy, W-dispatch, W-confer, W-revoke, W-requisition, W-custody | L5/2 |
| **NEWS** | `person_q.said_of`, `lie_said_of`, `lossy_copy` | W-said_of first, then the paper and telling repairs | none |
| **BONDS** | `_covenant_strength` and the bond effects | 6, W-commit to W-forgive, then 17 | L5/1; 6 after 1 for its three rows |
| **ARMY** | `modules/mass_battle/`, `loop/effects_army.py`, `boot/realm.py` | A1, A2, 19 second half, W-order_unit, W-marshal | the boot repair; L3 |
| **WAR** | `loop/sides.py`, `loop/effects_combat.py`, the war functions of `world_q` | 20, W-march, W-surrender, W-capture, W-challenge, W-accept; 22 last | ARMY/1 |
| **GOODS** | `venues.yaml`, work and care rows | W-work, W-build, W-train, W-tend, the salt balance | none |
| **PEOPLE** | `goals.yaml`, `references/npc_registry.yaml` | wants, ties, the old grievance per world (`ED-WR-0077`) | F4 |
| **EVENTS** | the deck file, `loop/matter.py` | weather, disease, foreign instructions, as data | F4 |
| **SPANS** (L8, running) | `harness/chronicle.py`, `arc.py`, `strife.py` | the reader; no effect on play. Then the readers for dearth and schism, and the table of troubles (part 12 §B7 step 3) | none |
| **DAYS** | its own branch, see 3.7 | the ninety-day season | F2; the amended text |
| **READ-1, READ-2** | nothing in the game | the state of `main` (3.5) | none |
| **PINS** | `tests/_realm_goldens.py`, `test_lane_caps.yaml`, the two generated files after a bad merge | re-records only when a named group closes | a group |

Part 12 §B7 puts ways for troubles to end (BONDS, WAR, COURTS here) before the era rule, the season in days, the cards and the ending. This list keeps that order. The era rule and
the ending are not tracks yet: they wait for those three and for J8.

All start at 10:00 and build at once; only a *merge* waits. PROMPTS is the one long chain: its rows follow OFFER and their producers.

**Groups for re-recording pins** (`CLAUDE.md` §2): (1) repairs and L1 to L6; (2) the corrections; (3) the prompts; (4) DAYS; (5) content.

### 3.3 Rules that remove the avoidable conflicts

1. No track edits `test_lane_caps.yaml`, `CURRENT.md`, a handoff, `requirements.yaml` or the goldens. It puts the line it would have written in its pull
   request; PINS writes the caps and goldens, and the coordinator the rest, once per group. The lane-count check reads red in between; that is expected.
2. `sim_params.json` and `season_registries.json` are never merged by hand: take either side, then run the exporter's `--build`.
3. The adopting commit puts one comment line per track in `hole_register.yaml` ("block ORDERS"), and a track adds its rows under its own
   line. Two branches appending under separate lines merge cleanly [V, tried on a small file].
4. A shared file is edited only in the functions, rows or keys the card names. Needing another is a `STOPPED`.
5. A new helper goes beside the function it serves, not at the end of the file.

### 3.4 What "pass" means

Jordan, 24 December: "yes, merge them into main yourself as they pass". The coordinator reads no CI. A build session's pull request passes when all of these hold,
each checked with one command when the session's message arrives:

| # | condition | check |
|---|---|---|
| 1 | it is a build session's, and the message's sha is its head | the claims table; `git rev-parse origin/claude/<handle>` |
| 2 | it holds a recent `main` and merges cleanly | `git merge-tree --write-tree origin/main origin/claude/<handle>` exits 0, and no *function* it edits changed on `main` since its `base:` (`git diff <base> origin/main -- <its files>`). If one did, it goes back to its session |
| 3 | it stayed inside its write set | `git diff --name-only <base>...origin/claude/<handle>` against its card |
| 4 | its tests ran and add no failure | the PASS block quotes the command and its last line; every id under `failing:` also fails on `<base>` |
| 5 | no test was weakened | the diff of its test files, read for removed asserts, added `skip`, `xfail` or `approx`, looser bounds. Each has a stated reason or it goes back |
| 6 | the effect on play is declared | `hash:` says EQUAL, or names the change that moved it; `played:` shows the act in 2 of 3 seeds beside the same command on the base, or names what the reading waits for |
| 7 | what it rests on is settled | its standing is a ruling or a row of `20_reconciled.md`. L4 to L6 wait for this |
| 8 | one close was run | the PASS block says so (`ED-IN-0502`; J4) |

A test-repair session shows, for 6, the test's result before and after and the cause it found.

Then `gh api -X PUT repos/jordanelias/ttrpg/pulls/<n>/merge -f merge_method=merge -f sha=<head>`: the `sha` refuses a head that moved. Merge
commit only. `gh pr merge` may be refused here (`03_planning_inputs.md` §3.1).

Conditions 4, 6 and 8 rest on the session's word. READ-1 and READ-2 are the check on it: a session whose reported result does not reproduce on `main`
has its next pull request re-run before it merges.

**Why suites and not the whole season lane.** That lane took from 36 minutes to 3 hours 10 in v16 (`03` §2), and one per pull request would eat the day. A pull request
runs its subsystem suites (105 to 891 of the 4,077 tests [V]); READ-1 runs the whole lane on `main`. The cost: a break outside a suite is
seen after the merge, not before.

### 3.5 Knowing the state of `main`

- **READ-1** runs the season lane on the `main` sha the coordinator gives it, split by file. **READ-2** reads the pass conditions of requirements 4, 5, 7 and 8, each
  distinct command once. Each reports new failures with the first bad merge, found by re-running **that file only**, and stops. The coordinator answers
  with the next sha when there have been merges since.
- **The known-red list** is one file on the coordinating branch, written only by the coordinator: test id, owner, since which merge. It starts from the repair sessions' reports,
  not from a new run. A red on it is nobody else's to chase.
- **A new red** goes to the session that merged it, ahead of its next item. Not repaired in 90 minutes: the merge is reverted and the item returns to the queue.

### 3.6 How it runs without polling

- The coordinator acts only when a message arrives, and on each arrival does the whole round: fetch; check every
  `COMPLETE`; merge what passes; tell the sessions whose wait has ended; hand the sender its next item; end the turn.
- **Refill.** One claims table on the coordinating branch, written only by the coordinator. A finished session gets the next queue item whose write set nobody holds, so a
  session's reading of the code is used again. A session past about three items, or repeating itself, is replaced by a fresh one.
- **Messages** are `COMPLETE`, `STOPPED` or `RED`, one line each and a link. `STOPPED` is answered from the plan, or the item is dropped and the next one given.
- **A silent session.** In the same fetch, list last commit times (`git for-each-ref --sort=-committerdate refs/remotes/origin/claude`). A claimed branch with no
  push for 90 minutes gets one message; at the next wake with no push, its item is given to another session, starting from its last push.
- **A limit hit part way.** Everything pushed survives, at most 30 minutes lost. On resuming: read the claims table, wake the sessions in the order of the next line,
  and leave the rest stopped until those are moving.
- **What must not be starved.** Until 10:00: the F, O and R nodes, the six repair sessions and L1 to L8, nothing else. After it, if limits appear, stop from the bottom: GOODS, EVENTS and
  PEOPLE first; DAYS, REFUSE, OFFER and READ-1 last.

### 3.7 DAYS

It changes how often anyone acts, in the files every other track also reads. So it is built on `claude/days-spine` and merged once, not in
slices that leave half a calendar on `main` (nothing ships switched off, `CLAUDE.md` §0.2).

- One session holds the loop (`driver.py`, `deliberate.py`, `calendar.py`). Up to three beside it take what L7 finds separable: roads and
  lengths of long work as data; callers and answers; the limits of five; the readers that count laps. They merge into the spine, and the spine's owner takes `main` in every few hours.
- Decision point, 22:00: if a two-season run on the spine finishes at three seeds with its own tests green, and J6 is answered, it merges by 01:00. If not, it stays a branch with a
  written state and the game keeps five laps.
- Prompts are tuned to neither calendar: PROMPTS records "offered but outscored" readings and changes no row's worth (#772 `03_order.md`).

### 3.8 Clock

| UTC | |
|---|---|
| now | F1, F2, F4, O1, O5 beside L1 to L8 |
| 10:00 | plan adopted; tracks start |
| 16:00 | group 1 and most of group 2 on `main`; first pin record; first read of requirement 5 |
| 22:00 | DAYS decision; the stop test of #772 `03_order.md` §3: if requirement 5 has not moved past re-run spread, no more prompt rows, and those sessions move to §4 |
| 23:00 | nothing longer than two hours starts after this |
| 01:00 | last new item handed out |
| 04:00 | build merges end; unmerged work is left as draft pull requests with their state written |
| 04:00 to 07:00 | the final reading on one frozen sha, the season lane split by file over four to six sessions |
| 07:00 to 07:45 | handoff: what holds, what does not, every draft, every assumption for Jordan |
| 07:59 | stop |

## 4. If the tracks finish early

In this order. An item is taken only if it still holds when it is read.

1. Items marked "not ready" at the review, and late hand-backs, once a card is written.
2. New reds from READ-1; then failing season tests that survive the repair sessions (52 of 78 had no recorded cause, `00_register.md`).
3. The era rule as ruled in R18, R19 and R29 (#769 part 12 §B5; §B7 step 4), once wars can end. It changes play. The ending follows it, if J8 is answered.
4. Conditions 4.a, 4.c2, 4.c4 and 4.c5, one session each, following one failed instance by hand to its first missing fact.
5. Content that is data only: offences, kinds of order, cards, institutions (F4), each shipped on and marked `[ASSUMPTION; Jordan to correct]`.
6. Work held only for want of a design: the admitting side of joining a faction, flight from a fight (ruled 14 December), a council's grant of a levy.
   Fable or Opus writes one page; it is built only if Jordan answers.
7. Readings v16 left unrun: `H-1596`'s dose grids and the settings' sweeps (`03` §3.4). Machine time, few tokens.
8. The two mass-battle tests recorded as known red (`tests/valoria/conftest.py`, `ED-MB-0061`).
9. Constants still read from `systems/` (106 rows of `sim_params.json`: mass battle 53, threadwork 28, fieldwork 15, characters 5, overview 5 [V]), leaving threadwork, which is held.
10. The Godot kernel and view client, if J3 is granted.

When this list is empty the work is finished. Unused tokens are then the right result: no audit, second review or new proposal is
started to use them (`CLAUDE.md` §0).

## 5. Risks, and what only Jordan can decide

### 5.1 For Jordan

| # | question | if no answer, I would | consequence |
|---|---|---|---|
| **J1** | May the coordinator also merge #768 to #774, so that the rulings and the adopted plan are on `main`? | keep them open; put the plan and rulings in each brief | `main` runs code whose ruling rows are not there, and `CURRENT.md` there still names v16. Sessions work, but the record is split |
| **J2** | If the account's limit stops everything, will you write "continue" when it resets? Nothing here may set its own alarm | assume nobody will; keep the state readable from the branches alone | work stops until you write, however much time is left |
| **J3** | Add `jordanelias/valoria-game` to the sessions? | leave Godot out | the tracks least tied to the rest are not available |
| **J4** | v16's rule was a full close on every session (`ED-IN-0502`). Does it bind this run? | yes: one close for each pull request, none after | slower and dearer per item, and fewer items land |
| **J5** | Only a faction's head may declare war: is that yours? The collation found no words of yours for it | build it last, in one change that can be removed | four of the five wars seen in saved runs would not have happened |
| **J6** | The ninety-day season amends ratified architecture. You approved the amendment, not its text. May it merge before you have read the text? | build on the branch; hold its merge until you have | the largest piece may miss the deadline waiting for you |
| **J7** | Requirement 1 is judged on one run. Read it as two of three? | leave the condition as it is and report both readings | requirement 1 may read unmet for a reason that is not in the game |
| **J8** | #769 part 12 §A asks three: how your game ends if someone else brings the peace; whether prisoners a court sentenced keep a war open; which treaties count as control | take its three recommendations wherever a built item needs one, and leave the ending unbuilt | the ending cannot be reached today in any case, because no trouble ever ends |

### 5.2 Risks

| risk | sign | answer |
|---|---|---|
| Verb mechanics change under L4 to L6 while #773 is interrogating them | #773's part names the same function differently | their merge is held; the session gets the new row and one hour, or the change is dropped |
| New prompts hide each other | several prompt rows land together | PROMPTS alone merges them, one at a time, each read alone |
| Common people stop moving (about a quarter of all acts, L4), and nothing fills the gap | act counts fall and nothing rises | it merges alone and READ-2 reads next. The ruling stands either way |
| Six repair sessions and L1 to L6 meet in the same functions | condition 2 fails | the repairs merge first; the others take `main` in again |
| A test is repaired by recording what the broken game now does | condition 5; a pin moved with no cause named | goes back |
| The season is too slow to read often | two seasons at one seed took 433 s under the profiler, and a plain `aperture 2` reading was stopped unfinished at 110 s [V] | L1 first; readings at two seasons; four seasons only at the end |
| The coordinator's own context fills | it repeats a check or loses a claim | its state is the claims table, the known-red list and this file, all pushed; a successor can start from them |
| The plan is not finished by the stop | expected: v16 needed about 40 hours to its last track (`03` §3.1) | the order in §3.6 and §4 decides what is lost |

### 5.3 Not verified

- Whether a session may push to a branch other than its own (DAYS needs it); whether the merge call in 3.4 works here.
- Any limit on concurrent sessions, or how much of the account's allowance is left.
- That about 20 sessions is right: it is read from v16's conflicts and the owners #772 names, not from a trial.
- Every clock time. No node of this kind has been timed.
- What the six repair sessions are changing in game code; I read no branch of theirs.
