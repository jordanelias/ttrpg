# Planning inputs for the next workplan

## Status: WORKING RECORD. Reference only; ratifies nothing and decides nothing.
## Written 2026-12-24, about 05:40 UTC. Game code read at `main` `806545a9` (no game code changed since THE COUNT's tree `191d1e9d`: `git diff --stat 191d1e9d..806545a9`).
## Time left to the hard stop (2026-12-25 07:59 UTC, `00_register.md`): about 26 hours.

Cites: `v16 §x` is `workplans/valoria_workplan_v16.md` or its `_part2` to `_part5`. `v16@adopt` is the file
as adopted, `git show 7702cbd0b:workplans/valoria_workplan_v16.md` (the file on disk has been narrowed by
closes). `[I]` marks my own inference or recommendation; everything else is a citation or a command I ran.

Contents: 1 the parallel method as copyable rules · 2 what failed or cost time · 3 what to change ·
4 the draft next plan · 5 the nine requirements.

---

## 1. v16's parallelism method, as rules

Scale at adoption: 26 tracks, 38 PRs, all startable on day one, longest chain of waiting PRs 4, widest
layer 17, one session per track (`v16@adopt` head, §3.3, §3.4, §4.1). The "5 tracks, depth 2" in the file
on disk is what was left after the closes.

### Units

| rule | cite |
|---|---|
| A **track** is the unit of parallel work: one session, one branch, a declared write set, one lane. A lane may run several tracks at once | §1.1, §1.4.1 |
| A track merges one PR, or two in a fixed order when the first is a small set of rows others wait on (`T0.in/1`, three rows) | §1.1, §3.5 |
| Every track card declares: lane, tests, write set, functions and keys owned or shared, id blocks, hash class (EQUAL or MOVER), PRs, what each waits on and what waits on it, read-gates, falsifiers with controls | §1.4.1; example §7.1 `T0.in` |
| A session is given only its card and row table, §1, one requirement card, its id blocks | §4.3 |

### Write sets

| rule | cite |
|---|---|
| Tracks are not file-disjoint. Ownership is by **function and key**: the first commit body names what it will edit in each shared file; two tracks never edit one function or key at once | §1.4.9 |
| An order between two editors is *fixed* (one edit builds on the other) or *free* (second to merge merges `main` and re-applies its splice) | §1.4.9 |
| A clash the table does not list is `STOPPED` to the coordinator, who names the order | §1.4.9, §4.1 item 7 |
| Generated files are never hand-merged: take `main`'s, re-run the exporter. Append-only files (hole register, ledgers, id reservations, caps lists): keep both, own ids only | §1.4.9 table |

### Arrows and read-gates

| rule | cite |
|---|---|
| Only three things may order two PRs: a row needs another row's code; one function or key with two editors building on each other; a reading needs another track's output | §1.4.2 |
| The first two are **arrows** (merge order). The third is a **read-gate**: it delays a reading, never a merge | §1.1, §1.4.2, §3.9 |
| Check the arrows for cycles by script, reading whole dependency lines and expanding ranges (the first cross-check missed 129 edges by cutting lines short) | §1.4.10, §3.1, §3.13 |
| A track opens on `main`'s tip and builds from day one whatever it waits on to merge | §1.4.2 (a) |
| Merge `main` into a branch only on a git conflict or when an arrow's PR has merged; never rebase or force-push | §1.4.2 (b) |
| A realm reading names its sha and stands until a PR edits the same function; no re-reading before every merge | §1.4.2 (c), §3.6 |

### Merge order

| rule | cite |
|---|---|
| No queue, no train, no trunk close. A PR merges when: its arrows are met; its lanes are green except named reds; its hash class is declared (MOVER names before, after, mover); each falsifier is read or read-gated by name | §1.4.3 |
| The one blanket arrow: a PR that moves a hash merges after the base pin re-record (`T0.in/1`) | §1.4.3 pt 1, §3.7 |
| Merge commit only, never squash or rebase | §1.4.4 |
| Gates name a handle and a reading, never a branch sha | §1.4.4 |

### Id blocks

| rule | cite |
|---|---|
| The adopting commit lands every track's ED block (10) and hole-register block (20) before any session cites a number; an exhausted block gets a new disjoint one from the coordinator; renumbering never resolves a collision | §1.4.5, §4.5 |

### How a track runs, closes and stops

| rule | cite |
|---|---|
| A row that starts a mechanism ships it switched on, with its falsifier, in the same row | §1.2 pt 1 |
| Authored content is drafted, shipped on, marked `[ASSUMPTION; Jordan to correct]`, listed in the PR body | §1.2 pt 2 |
| A falsifier reader is shown to read a planted positive once before its 0 counts; one reader repair, then one mechanism repair, then revert or cut and report | §1.1 observer, §1.2 pt 4 |
| Realm line: above 0 in 2 of 3 seeds beside a named control; 2 seasons for a track, 4 for a close; every "today" figure states seeds, horizon, tree | §1.1 |
| Mid-work run the covering test file; before the PR run the diff's lanes once; never `--all`; do not wait for or read CI | §1.2 pt 12, §1.4.7 |
| One close per slice by one named closer: a reading (lanes, realm lines, its requirement row), then a small commit. Readings run side by side. A close certifies only the list its body carries | §1.2 pt 3, §1.4.3, §4.4, §5 |
| Stored pins are re-recorded once at the base, then only by closers, each naming the movers; a pin a lane test reads is re-recorded by the PR that moves it | §1.3 |
| THE COUNT: one session reads all nine rows after the last close, runs the full gates once | §8 |

### The coordinator's duties (§4.1)

1. Adopt: id blocks, retire the old plan with `FORK:` rows, ledger rows (§12).
2. Land claims commits on `main` before sessions start: one in-flight row per track in the lane handoff; a session stops if its row is missing or names another.
3. Open one session per track with `create_session`, giving lane, base sha, id blocks, PRs and waits.
4. Merge ready PRs in any order, checking arrows; merge commit only.
5. `send_message` each session whose arrow or read-gate a merge satisfies.
6. End the turn between merges; arm no timer; do not read CI (CLAUDE.md §11).
7. Answer `STOPPED`: order a clash, issue a block, give a long session a second seat on a separable component, park a row that needs Jordan.
8. Tell each closer when its PRs are all in.

### Known-red list (§4.2 `T0.06`, §1.1 "named reds")

One run of every lane on the adopting commit; every red written in that commit's body with an owner or the
ruling that declares it; no parser, no file, no guard (§3.11). A track chases a red only if it is the named
owner, or the red is in its own lanes, not on the list and not red on its open sha (§4.2 end; CLAUDE.md §0.4).

### The track session's skill

`skills/methodology-execute/SKILL.md`, section TRACKS: invocation `Lane <L> Track <t> [PR <n>]`; resume
keyed on the track's in-flight row; producers are `valoria-author` in worktrees; 20-minute checkpoint timer
per session; final line `READY` / `STOPPED <reason>`. It names `workplans/valoria_workplan_v16.md` and its
section numbers directly.

---

## 2. What failed or cost time when v16 ran

Timeline (`git log --first-parent origin/main --merges`, UTC): claims merged 12-16 00:53; 26 sessions from
about 00:57 (PR #720 log); last track PR (#752) 12-17 16:22; slice closes 19:15 to 12-18 00:41; THE COUNT
merged 12-18 05:58. About **53 hours**, of which about **13.5 hours** came after the last track PR.

| what | evidence |
|---|---|
| The review rule changed mid-run. Jordan required a full `methodology-close` on every session's PR after sessions had opened PRs without one; 4 PRs were already merged; merges paused | `ED-IN-0502`; PR #720 body §1 items 7 to 9; no first-parent merge between 12-16 06:32 and 17:30 (that the pause is the cause is `[I]`) |
| THE COUNT did not pass: 3 of 9 rows met | commit `b15d24647`; PR #766; §8 |
| Regressions outside a PR's lanes were seen late, as §3.12 pt 3 predicted: 78 season tests and 23 in `tests/valoria` red at THE COUNT (13 of the 23 new), most season reds never attributed | §8 "Gates"; three first red at #751, two at #750 |
| At S-R04's close 82 lane reds were not red at the slice base; 52 of the 59 comparable ids were red only at the tip; not bisected | hole register `H-1247` |
| Two verbs that executed stopped executing: `revoke` (first bad #704), `restore` (#716) | §8; `ED-IN-0515` |
| `R-07.d` went red at #751 and is still red | `requirements.yaml` R-07.d |
| Rows built without the feed they needed: the court chain (seven rows stopped), ten army rows cut, bodies and inquiry lines reading 0 | `H-1601`, `H-1248`, `H-1251` |
| The verb-row deletion the plan owed could not be taken: rows not separable, 43 test files stopped collecting; Jordan kept all 25 | PR #765 body; `ED-IN-0515` |
| Instruments that could not decide: R-01.a is a one-seed boolean; R-08.a has no instrument; R-04.c2's `argv` runs seed 0 while it expects three; R-04.c1 passes on a chain of depth 1; R-04.c3 passes on determinism with 0 exchanges | `requirements.yaml` readings (`does_not_show`) |
| Merge traffic: 246 merge commits since 12-15 against 72 on `main`'s first-parent line; #701, #704, #706 refused for conflicts; conflict markers once committed | my `git log` counts; PR #720 §2; `cbafa84f9` |
| Closers contended for the stored pins and re-took each other's | commits `85becc55a`, `2a570dfc9`, `b1a2cfa4d` |
| `ci_test_lane_ratchet.py --tighten` conflicts every open PR | `HANDOFF_IN.md` "Instrument notes" |
| Python 3.11 against 3.13: a wrong "digests are identical" claim reached three sessions; a 3.13 re-read had to be reverted | PR #720 §4; `bcbcb3eae`; `HANDOFF_IN.md` |
| Stacked branches were needed, which neither plan nor skill allowed | PR #720 §3 |
| Coordinator faults: `create_session` refused a prompt beginning with `/`; a briefing gave one track another's rows; auto mode blocked a message relaying a `--no-verify` bypass | PR #720 §2, §3, §4 |
| The IN ledger came within 2 KB of its cap during the run | PR #720 body; today the IN **archive** ledger reads 236,385 of 250,000 (`ci_register_size_check.py`) |
| An id block ran out | `references/id_reservations.yaml` hole-register comment (`H-1701`, R01.motion's block full) |
| Slow instruments: whole season tests 3 h 10 min at THE COUNT (36 min on 12-15); contact table 5 to 8 h; `governance_spine` 689 s alone, 3648 s on a shared box; dose grids left partly run | §8, §4.2; PR #720 §5; R-04.c2 reading; `H-1596` |
| The contact table shipped stale; `export_mb_contact --check` and three tests are red by design | `H-1325`; `HANDOFF_IN.md` |

What worked `[I]`: claims-then-sessions launched 26 sessions in minutes; no id collision is recorded; no
merge-order deadlock is recorded; merge commits kept every cited sha.

---

## 3. What to change for tens of Sonnet sessions and a 26-hour stop `[I throughout, except where cited]`

### 3.1 Facts the plan has to start from

| fact | source |
|---|---|
| Sequence: collation, Fable adjudication, Opus plan, review, then Sonnet build. First-plan hand-backs close 08:00 UTC; groundwork any plan needs (failing tests, failing checks) starts at once | `00_register.md` "Stages", "Build order" |
| Jordan: spawn all agents once the plan is reviewed; maximize sessions; v16 as the example | `00_register.md`, verbatim |
| The coordinating session adopts the plan and may merge **build** PRs into `main` (merge commit, own tests green, nothing skipped or weakened, no pin without its mover). #768 to #774, the design and coordination PRs, are **not** covered | `00_register.md` "Merging" |
| `gh` GraphQL is refused here, so v16's `gh pr merge --merge` will not work (`gh pr view` returned 403; that `pr merge` uses the same API is my inference). REST: `gh api -X PUT repos/jordanelias/ttrpg/pulls/N/merge -f merge_method=merge`, as PR #720 did | run today; PR #720 §2 |
| Deny list: no scheduling, no PR subscription; sessions may not read CI | CLAUDE.md §11, §0.4; `.claude/settings.json` |
| A fresh container: `python` and `python3` are 3.13 with 3.11 at `/usr/bin/python3.11`; `pytest_timeout` absent until `python tools/session_provision.py` | run today |
| `engine/season/tests/test_boot_module.py`: 2 of 3 fail on this tree | run today (and `00_register.md`) |

With planning first, building has perhaps 20 hours; v16 needed about 40 to its last track PR. **The plan will
not be finished. Order it by value and make every merge leave `main` usable.**

### 3.2 Changes to the mechanics

| v16 | change to | why |
|---|---|---|
| Track of 1 to 40 rows, 1 or 2 PRs | One item, one PR, a few hours at most; independently mergeable | Unfinished work at the stop is lost to `main`; small PRs bound the loss |
| Arrows to depth 4 | Depth 2 at most. A needed shared change is its own first PR, done before fan-out | Nobody can wait hours |
| Session ends when its track ends | Session takes the next unclaimed item from an ordered queue, told by the coordinator | The goal is continuous work; v16 had no refill |
| Rows are pointers into retired files (`git show 81e389745:...`) | Self-contained cards: files and symbols, the failing test to write, expected before and after, control, the ruling relied on, what to do on a stop | Sonnet sessions should build, not decide; a shallow clone cannot follow pointers |
| Judgment calls left to sessions and settled by coordinator "rulings" (PR #720 §3) | Decided in the plan (stage 4). A session that meets an undecided one stops that item and takes another | Jordan's stage split puts judgment before the fan-out |
| Slice closes, then THE COUNT | No slice closes. One or two **reader sessions** re-read conjuncts on `main`'s tip as merges land; one final reading with a fixed start time | The close tail was 13.5 h of 53 |
| Named reds from one run before anything merges | Start from THE COUNT §8 and #768's list (78 season failures, 52 untraced, per `00_register.md`, not re-run); one session takes the fresh list on the launch sha; nobody waits for it | A 36 min to 3 h run must not be a gate |
| 4 to 26 sessions, sized by tracks | Size by disjoint write sets. Widest sources, below | |
| Claims as per-lane handoff rows edited by every track | One claims table edited only by the coordinator; sessions report handoff and caps-list lines in the PR body | Those files were recurring conflicts |
| Pins re-recorded by each closer | One named session re-records, at stated points; tracks quote before and after. The plan must name its groups | CLAUDE.md §2 (re-pin only after a group, groups named) |
| ED block 10, hole block 20 | Larger, and one spare block per lane | `H-1701` overflow |
| "Lanes by diff before the PR" | Keep (CLAUDE.md §0.4, RULED), but say: covering file mid-work; the lane once, in the background, `--timeout` set; `season_loop` takes tens of minutes | The season lane is the main per-PR cost |
| Python version noted late | In every brief: run the provisioner; read hashes and digests under 3.11 by a PATH shim; `git fetch --unshallow` before bisecting | §2 above |

### 3.3 Time boxes (a proposal)

- Groundwork (no plan needed): starts now.
- Last new item claimed: T minus 7 h (25 Dec about 01:00 UTC).
- Merges stop: T minus 4 h (about 04:00); unmerged work is pushed as draft PRs.
- Final reading on the frozen sha: T minus 4 h to T minus 1 h. At 3 h 10 min the whole season tests barely fit, so run them by file in parallel sessions.
- Stop rules that act on time, not only on readings: an item not green after its one repair is pushed, described and dropped.

### 3.4 Where tens of sessions can work without sharing much (all from the tree; no invented work)

| source of items | shape | cite |
|---|---|---|
| Failing season tests, one session per file or cluster; bisect then repair | file-disjoint tests; fixes may meet in engine code | §8 "Gates"; `H-1247`; `H-1525` |
| Named regressions: `R-07.d` (#751), `restore` (#716), `revoke` (#704) | one each | §8 |
| Verbs never tried or always refused: per verb family | own `verb_table.yaml` rows; `opening_set` and `predicates.py` shared, so one owner first | R-05.a reading; draft §3 |
| Missing readers: R-08.a tied-pair score, R-04.c4 leaving half, R-07.c receipts, a multi-seed R3 (needs Jordan) | new harness code, nearly disjoint; these also let later claims be checked | `requirements.yaml` |
| Unrun readings: 55 settings' sweeps, `H-1596` dose grids, contact-table re-measure | read-only or generated files; start early | §8 "Not run"; `H-1325` |
| Content in data files (wants, ties, deck, grievance) | own file or block each | draft §2, §3 |

Read-only and reading work spreads widest but is not a substitute for build items; a finding with nothing
observed behind it is banned (CLAUDE.md §0; `00_register.md`: "never findings made up to spend tokens").

### 3.5 Settle before launch (only the orchestrator or Jordan can)

1. **Where sessions read the plan and rulings.** The plan's adoption and the design branches are not covered by the merge permission; rows such as `ED-FA-0080` and `ED-SE-0076` sit on unmerged branches, so `main` code citing them is likely to fail citation validation (not tested). Ask Jordan, or have sessions read the coordinating branch.
2. **Whether `ED-IN-0502`** (every session, full `methodology-execute` with full close) binds this run. Recommend: assume yes, say so in every brief from the start, and keep PRs small so each close is cheap. CLAUDE.md §0 (one review round) still holds.
3. **The skill.** `methodology-execute` TRACKS is written around v16's paths and section numbers. Adopting the new plan deletes v16, so edit the skill in the adopting commit or give the whole method in the brief.
4. **How the coordinator is woken.** It has no timer, so every session's brief must end each item with `send_message` to the coordinator's id, carrying READY or STOPPED.
5. **Plain-prose briefs**: none may begin with `/`.
6. **Do not plan on `--no-verify`** (auto mode blocked a relay of it; the stale contact check is the known case).
7. **IN archive ledger** has about 13,600 tokens left; keep new rows short or archive first.

---

## 4. The draft next plan (input only, not adopted)

`git show origin/claude/bold-gauss-sswsdx:proposals/2026-12-24-next-plan.md` (head `292f6e574`, on #768).

### 4.1 Proposal

Goal: the nine requirements read on the running game; 12 of 35 conjuncts do not hold (its §6, matching
`requirements.yaml`). Work packages, each owning named files (its §3):

| stage | packages | starts |
|---|---|---|
| A | Groundwork (checks, red owners, readers, base reading, army installer into `boot/`) · Facts (who is told, who is there, refusals) · First repairs (reasons to act, merged one at a time) · Armies exist · Era and story reading | adoption; the reading also waits on its design |
| B | Courts · Orders and supply · News and inquiry · War and fighting · People and events | Facts merged (War also needs Armies) |
| Time | the ninety-day season: architecture amendments, then build, then re-tune | amendments written and shown to Jordan |
| C | counts, local offices, goods and trade, Southernmost, chronicle, character creation | the package each names |
| Final | all 35 conjuncts on one tree; opens the Godot port | B, C, Time merged |

- **Order constraints:** Facts owns `decision/options.py::opening_set` until it merges; shared files merge one at a time; new reasons to act merge and are measured one at a time; changes 18 and 19 land their save changes together; at most four sessions on game code (marked by the draft as assumed, not measured).
- **Done:** test written first and seen to fail; in 2 of 3 runs the act happens about the right person who knew the new fact, is carried out, does not happen without the change, and is read later; a count moves further than three re-runs of the unchanged game.
- **Stop rules:** after reasons-to-act changes 8, 10, 11, 13 to 16 and 23, re-read R4 and R5; if R5 has not moved beyond run-to-run spread, stop work on single acts and take up how people choose. A change with no effect after one repair is removed. Held: change 12, thread acts, `craft`, `survey`, forgiveness-by-amends.
- **Pins:** re-recorded when a group closes (A, B, Time, C).
- **Waits on Jordan:** rewritten pass conditions, the levy-council design, the Time amendments.

Worth carrying over `[I]`: the "done" test, the per-package file ownership, the defaults list in its §2, its
§6 owner table, the warning that new reasons to act compete with each other (so their measurement is serial
even when the building is not).

### 4.2 Where it is overtaken

| draft says | now | cite |
|---|---|---|
| Adoption left to the coordinating session; "nothing waits on you" | Adoption is this session's, but of a **stage-4 Opus plan** after Fable adjudication; this draft is an input | `00_register.md` |
| At most four sessions | Jordan: as many as possible, fan out once reviewed | `00_register.md` "Build order" |
| Stages with "starts when", no deadline | Hard stop 25 Dec 07:59 UTC: stages B, Time, C cannot all complete `[I]` | same |
| §8: merge #768, then #771; merge #769, #770, #772, #773 before packages that cite them | The merge permission does not cover #768 to #774 | `00_register.md` "Merging" |
| Time design per #769 part 9 §2 | #769 moved to `e54c34d8` (R29: a war lasting two seasons ends an era of peace); a Fable critique, part 12, will supersede parts 3 to 11: hold the time model | `00_register.md` "Hand-backs" |
| Verb changes per #772 at `72ac1d97` | #772 is at `562c3a57`; #773 is running a Fable interrogation of all 75 verbs that may change wiring and order | `00_register.md`; `git log` |
| #771 read at 04:35 | Not final; since then `ED-WR-0080` (trace full history) and `ED-WR-0081` (the wiki is the root of the lore), heads `7640da972`, `de945d0ba` | `00_register.md`; `git log` |
| Treats #772's calls as its changes | They are not rulings; change 22 ("only a head declares war") rests on a v16 recommendation and that session's own call | `00_register.md`; #772 `00_head.md` as reported there |
| Final reading gates the Godot port; per-session "designs shown to you wait for your word" | Still unruled either way; a session cannot wait on Jordan inside 26 h, so keep such items off the build queue `[I]` | |

---

## 5. The nine requirements today

`python -m engine.season.harness.register --requirements` (run today): **met 3 · partial 5 · not met 1**,
"every row's status is supported by its conjuncts". The register checks stored readings; it does not re-run
them. All were taken on tree `e519894b` (`main` `191d1e9d`, 12-18, python 3.11), and no game code has
changed on `main` since. Statements and readings: `engine/season/requirements.yaml`.

| row | requirement (short) | status | holds | fails or unread, with the reading | draft owner (its §6) |
|---|---|---|---|---|---|
| R-01 | decisions propagate | partial | b, c | **a**: ARC lane `check R3` 90 of 97, one seed (closer called it an instrument artifact; Jordan's question) | News and inquiry; rewritten condition |
| R-02 | decisions affect later decisions | **met** | a, b | none | |
| R-03 | seasons tick scene by scene | **met** | a, b, c | none | |
| R-04 | strategic and management actions at differing scales | partial | b, c1, c3, c6, c7 | **a**: 4 of 9 seat-gated verbs act (`requisition`, `open_case`, `determine`, `convene`, `revoke` do not). **c2**: `closed False`, no seat refilled. **c4**: fields fought 3 of 3 seeds, the beaten side leaving not re-read (carried 0). **c5**: `challenge` executed 0 at seed 0 | Courts, Orders, War |
| R-05 | all verbs built out | **not met** | none | **a**: of 75, 31 never attempted, 4 always refused, 1 no predicate, 39 executed (seed 0, 2 seasons). **b**: built out 26, 26, 25 of 75. **c**: null scenes 56, 33, 71 (`assign_troops`, `recruit`, `create_record`, `form_unit`) | each package for its acts |
| R-06 | characters robustly built | partial | d, e | **a**: 4 to 12 of 12 candidates carry a nonzero pursuit score; `examine` excluded | People and events, First repairs |
| R-07 | memory, feeling, imperfect knowledge | partial | a, b | **c**: fields fought, but stance receipts on the losing side 0, 0, 0. **d**: test fails (`changed` reads `[]`), first red at #751 | Groundwork, War |
| R-08 | not omniscient, not perfectly rational | partial | b, c | **a**: unread: nothing prints a tied pair's choice score | Groundwork |
| R-09 | chains within a scene are probabilistic | **met** | a, b, c, d, e | none (b clears by 23 of 30 rolled verbs; c by one seed) | |

Cheapest rows to move `[I]`: R-07.d (one bisected merge), R-08.a (a reader), R-04.c5 and c4 (a reading at
the stated horizon plus the leaving half). R-05 is the largest and depends on feeds (courts, orders, army
orders), not on 31 independent fixes (`ED-IN-0515`: "a missing feed, not a dead verb"). "Met" means the
`argv` passed; `does_not_show` in each reading says what it did not observe.
