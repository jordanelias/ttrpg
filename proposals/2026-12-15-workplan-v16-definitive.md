# Valoria workplan v16: nine lanes, nine requirements, built in parallel

## Status: PROPOSED. Reference only until adopted (CLAUDE.md §0.05); it resolves nothing at runtime. On adoption it is RATIFIED by the merge of its adopting PR (ED-1094), which retires workplan v15 and the merged proposal files it folds (§12), each by an exact-file `FORK:` row.
## Lane: IN, covering all nine lanes (MB, PC, FI, SC, FA, WR, IN, GO, SE: `tools/ci_common.py::LANE_CODES`). On adoption, the one active plan for every lane (CLAUDE.md §2).
## Grade under CLAUDE.md §0.2: `paper`. A plan. It moves no row of THE NINE (`engine/season/requirements.yaml`) except as a slice closer records, by re-running each conjunct on `main`'s tip.
## Written against: `main` at `e041d6b` (2026-12-15), with PRs #682 to #689 merged. Sources: workplan v15 (adopted 2026-12-14, `ED-IN-0411`); the premise checks of its nine slices and the cross-check; PRs #682 to #688; the 247 finding clusters made from them and the 131 rows of PR #688 and the era, regime and strife file; and eleven verifier reports that re-established each load-bearing claim on the merged tree. Every figure marked "today" was read on merged `main` with `PYTHONHASHSEED=0` at seeds 0, 1, 2, at the horizon stated beside it; a figure that could not be re-established is tagged `[UNVERIFIED]` with its horizon and gates nothing.
## Parts: this file (§1 to §4), then `_part2` (§5 to §7.2), `_part3` (§7.3 to §8), `_part4` (§9 to §13), in reading order (CLAUDE.md §4).

**The goal (Jordan, relayed 2026-12-15):** *"A definitive new workplan that integrates all findings such that we have a full view of everything while ensuring it is all factually correct and logically planned out as a whole"*, built **by lane, with the interdependencies checked**, and orchestrated *"such that parallelization is possible so that we can build our game as fast as possible."* The nine requirements exist to make a fully NERS-compliant emergent-narrative videogame (CLAUDE.md §0.06).

**Reading order:** §1 the rules · §2 the full view: requirements, lanes, tracks · §3 the parallelism analysis · §4 orchestration, the trunk and the id blocks · §5 the nine acceptance cards · §6 the verb ledger · §7 the nine lanes (IN, WR, SC, FA, MB, PC, FI, SE, GO), each readable alone · §8 after the nine · §9 every v14 row's disposition · §10 where each finding landed · §11 for Jordan · §12 adoption · §13 unverified and uncertain.

**In one paragraph.** Twenty-three tracks in this repository (and two in `valoria-game`) land in 31 PRs. Three trunk tracks run side by side and close once; then one PR, the slate repair, lets every realm reading be taken on a slate that will not move under it. The longest chain of PRs that must wait on one another is **6 deep** (v15 as written had no valid merge order; the first fold of the findings needed a chain eight whole tracks long), because a track now lands what others need in a small first PR, 17 more rows moved to the track that needs them, and four of v15's serial rules were relaxed (§3.6). Then nine closes, one at a time, S-R05's last, and THE COUNT.

---

## 1. The rules

### 1.1 Words (CLAUDE.md §4: ordinary words, defined once here)

| word | meaning here |
|---|---|
| **requirement, slice** | one of THE NINE (`R-01` … `R-09` in `engine/season/requirements.yaml`) and the work owed to it (`S-R01` … `S-R09`). A slice's stop condition is its row's own conjunct `argv`s plus the realm lines of the tracks that feed it (§5). |
| **lane** | one of the nine id lanes. A lane owns its tracks, its `registers/handoffs/HANDOFF_<LANE>.md`, its ED ledger and its pytest markers. §7 has one section per lane. |
| **track** | the unit of parallel work: one session, one branch, one worktree, with a declared write set. Handle `R0n.<name>` (the requirement it mostly serves) or `T0.<lane>` (a trunk track). A track belongs to one lane. |
| **PR** | what a track merges. Most tracks merge one PR; seven merge two or three in a fixed order, written `R04.c3/1`, `R04.c3/2`: the first holds the few rows other tracks wait on, so they wait on a small merge and not on the whole track. Each PR is opened from `main`'s tip after the track's earlier PR has merged. |
| **trunk** | the three tracks `T0.in`, `T0.mb`, `T0.obs` and their one close (§4.2); v15's single `T0`, and what a carried row means by "T0" without a suffix: a green base, the shipped pins watched, the contact table and field goldens re-recorded, the readers that later falsifiers count with, and the base reading. **Nothing new happens in the realm** in the trunk. Tracks may start before it closes; no other PR merges before it. |
| **slate repair** | `R08.in/1`: `oblige` stops flooding every person's list of candidates (§7.1). Every PR that reads a realm line or edits the chooser merges after it. |
| **closer** | the one track of a slice that takes the slice's close reading on `main`, re-records the stored pins and flips its row's conjuncts (§5). |
| **merge train** | the order in which PRs and closes land on `main` (§1.4.3). |
| **arrow** | "merges before": PR A has an arrow to PR B when a row of B needs a row of A, or both edit one function and the order is fixed. The arrows are computed, printed in §3 and checked to hold no cycle. |
| **read-gate** | a realm line that can be read only after another track's row has merged. It orders a reading, not a merge: the PR merges when ready, and its line is read (and its mechanism not deleted for a 0) only once the named row is on `main`. |
| **THE COUNT** | the final integration reading after all nine closes (§8). Not a slice. |
| **realm line** | a falsifier on the shipped realm: `PYTHONHASHSEED=0 python -m engine.season.harness.aperture <k> --seeds 0 1 2` (or the instrument the card names), a count above 0 in at least 2 of 3 seeds, beside a named **control arm** (the parent sha, or the new setting at its control value) that reads the old value. `<k>` = 2 for a track; a close reads at 4. A control is a real control only if it was read: every "today" on a card names its seeds, horizon and tree, and a control that already reads above 0 is stated as its count, never as "0 today". |
| **observer** | the reader a falsifier counts with (an instrument, a counter, a test). An observer is **shown to read** once: on a planted positive (a hand-built world or arm where the thing must be seen) it reads above 0, and that reading is quoted in the PR body. The plant is run once and not kept as a test, and nothing checks that it was done (CLAUDE.md §0.1 pt 2, pt 3, pt 5). |
| **noise band** | a threshold stated against a base ("above the parent's") counts only if, at each of the 2 of 3 seeds, the move exceeds the larger of half the base's spread across seeds 0 to 2 (max minus min) and 10% of the base's value `[ASSUMPTION; basis: no parent-versus-parent spread has been measured; Jordan to correct]`. On a base near 1%, a line states a count against the parent's count instead. |
| **FIRES / HAND** | a falsifier's depth: FIRES reads the shipped realm; HAND reads a hand-built world or the case corpus. A slice closes on FIRES; HAND tests are the author's inner loop. |
| **L and D tables** | `fable_rewrite.md` §C's legibility rows (L1 to L6) and depth rows (pressure to choice, consequence, memory written, memory read, a person continuing his own line), recorded at the trunk's close and quoted as a delta by every closer. Their reader is built by T0.02 (it is not in the tree today). |
| **verb ledger** | §6: every row of `engine/season/verb_table.yaml`, with the track that starts it, `LIVE`, `HELD`, or its deletion test. |
| **HELD** | a row kept on its card but not scheduled, not built, not counted as a defect, and exempt from §6's deletion test until Jordan rules on it (threadwork, §11 C1). |
| **new handle** | a row no v14 batch owns: `S-R0n.<nn>` and `T0.<nn>` from v15, `S-R0n.<track>.<nn>` from v16, **provisional** until the track opens; `GO.<n>` is a Godot step, numbered as `godot_decision.md` §7; `B52.nn` and `B43.11` keep the handles `decisions.md` gave them. A v14 handle keeps its meaning (P4). Ids come only from the track's block (§4.5); this plan allocates none. |

### 1.2 How a track and a slice are run

1. **The gate rule.** A row that makes a verb or mechanism START carries a realm line and lands, in the same row, the row or setting that switches it on. Nothing ships at control; `DIALS AT CONTROL` does not exist here (CLAUDE.md §0.2, RULED 2026-12-14). Where a carried `FORK:` text's GATE or CONTROL ships a setting at control, the card's "built on" governs.
2. **Authored content** (hostility, mortality, occasion worth, winter, famine, cast rows, a share such as high ground's) is drafted, shipped on, marked `[ASSUMPTION; Jordan to correct]` and listed in the PR body (D-19, P11). A row whose `FORK:` text says `BLOCKED` (content) or "stays empty" states its drafted value, owner and realm line on the card, or is deferred. Content Jordan holds as his own (`management_orders`, §11 C10) is not drafted.
3. **One close per slice.** One `methodology-close` per slice, by its closer, on the union of the lanes of the tracks that feed it (CLAUDE.md §0.4). No per-row ledger commit; no `.99` commit.
4. **Stop condition.** The row's conjunct `argv`s re-run and written; each realm line of the slice met in 2 of 3 seeds at 4 seasons (the close horizon); the L and D tables not below the trunk's base by more than the noise band. **Each observer a falsifier relies on is shown to read (§1.1) before its reading counts; a 0 from an observer not yet shown to read gets ONE observer-repair round (the reader fixed, EQUAL) before the next sentence applies.** A mechanism whose realm line reads 0 after **one** repair round is reverted or deleted at the close and reported (P8); the slice still closes. A stronger rule is drafted for Jordan, not applied (§11 C2).
5. **A waiting row** waits only behind a named row whose trigger is reachable; it is re-read at the first close after it and deleted in the next deletion group if still off (Opus Decision 3). A setting whose only holder is DEFERRED (§9) is deleted in S-R05's closing deletion group unless a slice admits its holder first. A `DEPENDS ON` that names a row this plan does not place is decided in §9.1.
6. **A closed slice is deleted from this plan** in its close commit; an unfinished row is placed on a named track in the same commit, or cut with its reason.
7. **A row sits on one track only.** Where it serves another requirement than its track's, that requirement's card lists it under *also read here* and its closer reads the line; the track changes no other row's `holds:`.
8. **Horizons and gates in carried text.** A carried `FORK:` text that reads at a retired horizon (HZ-A, HZ-B, 8 seasons) reads at the 4-season close horizon unless its row says why 8; a gate that names a sha is restated by handle and reading (§1.4.4).
9. **Cites go stale.** A track re-reads, at its open, every figure and symbol its rows cite. This plan cites `rosters.yaml` and other long files by key or symbol, not by line: PR #682 moved every `rosters.yaml` line after 2391 by six.
10. **On-premise first.** Within a PR, rows that repair a broken link of the slice's premise are scheduled before those that move none; this is an order, not a deletion.
11. **A row moved to another track keeps its handle and its `FORK:` text** (P4). The text may name its old track's files; the new track names the functions it edits in its first commit (§1.4.9).

### 1.3 The two amended rules (Jordan, 2026-12-14, question 2 of `fable_rewrite.md` §H: **"YES"**, as relayed)

- **A-114, amended.** **At each slice close**, the closer re-runs **every conjunct of all nine rows** by its own `argv` on `main`'s tip and quotes the held count in the close body, so a regression in another row is seen; it writes `reading:` and flips `holds:` (`no` included) **only for its own row**, and re-derives that row's `status:` with `python -m engine.season.harness.register --requirements`. Only a row's closer edits that row; R-04.a, a bar across R-04's tracks, is flipped by S-R04's closer; R-07.c's `argv`/`expects` change is S-R07's closer's. Each closer states what its conjunct observes, and where the support differs from the claim (R-02.b, R-03.a, R-04.c3, R-04.c6, R-05.b) says so in the close body.
- **P15, amended: THE PIN AND CI RULE** (one rule; every card uses it). Jordan's words: re-record stored pins at every slice close and re-select the 13 tests. A parallel plan follows them so `[ASSUMPTION; Jordan to correct]`:
  - (a) **During the parallel phase** the 13 `shipped_pin` tests stay **deselected in the blocking CI jobs** on track PRs and on `main`, so a MOVER's merge does not turn CI red. T0.01 adds a **report-only** CI job (`continue-on-error: true`) that runs `-m shipped_pin` on every push. They become **blocking at THE COUNT**.
  - (b) **A slice closer re-records the UNION** on `main`'s tip: every stored literal (`_realm_goldens.py` SHIPPED, BUILD, CENSUS; `engine/season/runs/results.json`; the field goldens of `tools/ci_golden_modes_check.py`; `oracle_pins`) that moved since the last re-record, including movers of other slices that merged and have not closed. The close body **names every mover in that union and the track that moved it**, and quotes `-m shipped_pin` green on the re-recorded tree. A pin is re-recorded only after `git diff` since its commit shows the covered code moved (CLAUDE.md §7).
  - (c) A track that moves a hash **reads**, never re-records: its PR body quotes the seed-0 hash before and after and names the mover (P14).

### 1.4 Running in parallel

**1.4.1 Lanes, tracks, PRs.** Every track card (§7) declares: lane; tests; write set; the functions and keys it owns or shares (§1.4.9); id blocks (§4.5); hash class (EQUAL or MOVER, with kind); its PRs; what each PR waits on and what waits on it, by handle. Several tracks of one lane may be open at once, each with its own claim row.

**1.4.2 The union rules.**
- (a) A track opens on `main`'s tip.
- (b) Before a realm line is read, and before every merge, the track merges `main` into its branch (a merge; never a rebase or force-push) and reads on that merged tree, quoting the sha.
- (c) A slice's close reading is taken on `main` after every PR that feeds it has merged, by its closer.
- (d) Only a closer re-records pins (§1.3 (b)) and flips its row's `holds`/`status` (amended A-114). No other session edits `_realm_goldens.py`, `results.json`, or a `holds:`/`status:` line of `requirements.yaml`. The trunk's close is the one exception: it re-records once, before any mover has merged.
- (e) **A red other than a pin** on the merged tree belongs to the PR that merged last until a bisect says otherwise; a carried red is named in the close body with its owner (P17). **A pin movement** (the report-only job) is read against the next close body's mover list: a movement no track declared is owned by the last merger of the code it covers.
- (f) A closer does not start its close until the previous close on the train has merged and it has re-read `main`.

**1.4.3 The merge train.** Every track may START on day one. Merges:
1. **The trunk.** `T0.in`, `T0.mb` and `T0.obs` merge in any order; then the trunk closes (§4.2). No other PR merges before the trunk's close.
2. **Then any PR whose arrows are met**, one at a time, each after (b). The arrows and the layers they give are printed in §3; a track's own PRs merge in their numbered order. PRs in one layer wait on nothing in that layer and merge in whatever order they are ready.
3. **The slate repair, `R08.in/1`,** is the PR most others wait on: every PR that reads a realm line, or edits `decision/choose.py`, `decision/options.py` or `world_q.py::questions_for`, merges after it. Five PRs do not wait on it: `R01.readers` (harness, EQUAL), `R09.engine` (vectors, EQUAL), `R09.mb` (the mass-battle module; its field goldens are re-recorded at S-R09's close), `R05.del/1` (deletions read as equal tallies against their own parent) and `R04.c1/1` (the contract half, EQUAL; its seat-impact reading is taken after the repair, as a read-gate).
4. **Read-gates** order readings, not merges; each is named on its card and listed in §3.
5. **Closes**, one at a time (f), each when every PR that feeds its slice has merged (§5 lists them), in any order **except**: S-R05 closes last (it reads every verb row and carries the final deletion group); S-R07's close needs `R04.c2`, `R04.c4/2` and `R04.c4w` on `main` (R-07.c reads a fought field and the loser's write), not S-R04's close. Each close re-reads `main`'s tip with every earlier close in it and re-records the union (§1.3 (b)). **THE COUNT** opens when all nine have closed.
6. The GO tracks in `valoria-game` (`R04.c1g`, `R09.kernel`) are outside this train (another repository).

**1.4.4 Gates by handle and reading; the merge method.** A gate names a handle and a reading (`GATE: the trunk closed; its close body quotes the L and D base`), never a closing sha (v14's squash merges orphaned B42's `8206a83c8` and B48's `09d331a`). Where a git reference is unavoidable it must be a commit reachable from `main` (`git merge-base --is-ancestor <sha> main`). **Merge method (rule, the coordinator enforces at merge): merge commit only; never squash, never rebase-and-merge** (`gh pr merge --merge`), so every sha a track or close cites stays on `main`. `FORK:` pointers name `81e389745`, an ancestor of `main`.

**1.4.5 Ids up front.** The adopting commit lands every track's ED block and hole-register block (§4.5) in `references/id_reservations.yaml` before any session cites a number (§12). A track uses only its blocks; one that exhausts a block asks the coordinator, who appends a new disjoint block. Renumbering never resolves a collision (CLAUDE.md §4).

**1.4.6 The coordinator and the claim.** §4.1. In short: one coordinating session opens one session per track with `create_session`, lands one claims commit per lane before that lane's sessions start, merges PRs in train order, and arms nothing but the 20-minute checkpoint timer CLAUDE.md §11 allows.

**1.4.7 CI and test cadence** (Jordan's ruling of 2026-12-14, *run the lane that owns an edit, never the whole suite*): each track runs its own lanes' files mid-work, then its lanes once and its realm line on the merged tree (b); CI runs on each PR with `shipped_pin` deselected in its blocking jobs and run in the report-only job (§1.3 (a)); the closer runs the union of the lanes that feed its slice once on `main`'s tip, `-m shipped_pin` on the re-recorded tree, and the slice's realm lines. THE COUNT runs the full gates once with `shipped_pin` blocking (§8). Cost: a season grows from about 26 s to about 185 s by season 7, so a 4-season, 3-seed close reading is minutes and THE COUNT's 8 × 3 is longer `[CONFIDENCE: low; one reader's timing]`.

**1.4.8 Skill and clone notes.** `methodology-execute` is owed an edit to accept `Lane <L> Track <t>` (§12 item 7). A fresh cloud clone is shallow: run `git fetch --unshallow` (or `git fetch origin 81e389745`) before reading a `FORK:` pointer (`cat .git/shallow` tells you).

**1.4.9 Who edits which function and key.** The tracks are **not** file-disjoint: most game files are shared (`data/fixtures.py`, `rosters.yaml`, `queries/world_q.py` by a dozen tracks or more). The rule is by function and by key. **Every track names, in its first commit's body, the functions and keys it will edit in each shared file; two tracks never edit one function or one key at once; a clash this table does not list is `STOPPED` to the coordinator, who names the order.** Generated and append-only files never regenerate a sibling's rows. An order marked *fixed* is an arrow of §3; an order marked *free* is a default the coordinator may swap, because neither PR needs the other's edit: the second to merge merges `main` and re-applies its splice.

| file (under `engine/season/` unless rooted) | key or function | owner | others | rule |
|---|---|---|---|---|
| `rosters.yaml` | `occasion_answers` existing rows, `narrows:` rows, `steps:` | R08.in | — | others never edit an existing row |
| same | `occasion_answers` new rows | the track that needs the row | R01.motion (S-R01.motion.03), R04.c2 (S-R04.c2.01), R04.c3 (B27.32), R04.c6 (B11F1.08), R04.c7 (B26.18) | appended at the block's end after `R08.in/1`; keep both on conflict |
| same | `strife_kinds.lists` | R01.motion | R04.c3, R04.c4w | a kind is appended once by the track that emits it; moving a kind between lists is R01.motion's |
| same | any other block (`graded_tasks`, `referent_classes`, `record_kinds`, `choice_sourced`, `contest_owed`, `covert_kinds`, `observation_terms`) | — | the tracks listed below | append-only blocks: append at the block's end, keep both on conflict |
| `verb_table.yaml` | one row per verb | the track §6 names | — | edit your verbs' rows only; new rows at the family block's end; deletions only by R05.del |
| `data/fixtures.py` | one `Fixtures` field per setting | the track whose row names it | twenty tracks | distinct fields; S-R05.01 deletes only fields no other track names; `rival_gain` is R07.ch's (B98.16 keeps it on) |
| same | `withheld_verbs` (one key) | R04.c4 | R04.c6 (`craft`), R04.c7 (B26.06, .10, .13) | each track removes only its own verbs, one unmerged splice at a time; S-R05.06 deletes the key once empty |
| `queries/world_q.py` | `questions_for` | R08.in | R01.motion, R04.c2, R04.c3, R04.c4, R04.c7 | a named term appended at the end, one unmerged splice at a time, after `R08.in/1`; other functions by function, new functions appended |
| `decision/choose.py`, `decision/options.py` | `OCCASION_NARROWS`, `opening_set`, temperature, scoring | R08.in | choose: R01.motion, R02.ch, R03.in, R04.c5; options: R01.motion, R04.c2, R04.c3, R04.c4, R04.c4w, R04.c5, R04.c7 | **`R08.in/1` merges first** (fixed); then one unmerged splice at a time in `opening_set` (free) |
| `arrangements.yaml`, `data/arrangements.py` | all | R01.motion | R04.c3 | one owner: R04.c3 submits B28.04's `petition_venue` rows by name to R01.motion, which appends them |
| `npcs.yaml` | keys per person | — | R04.c2d (ages, `home:`), R04.c4 (members resident, S-R04.c4.01) | append-only rows keyed by person; one key set by two tracks is STOPPED |
| `references/npc_registry.yaml` | `manner:` keys | R06.ch (S-R06.01) | — | one owner |
| `loop/calendar.py` | `Date` due test; `Date.fired` | R03.in | R05.del (S-R05.06 deletes `Date.fired`) | **R03.in merges first** (fixed) |
| `loop/matter.py` | `matter()` | R04.c2d (the body pass, the spell) | R01.motion (the matured-term close, S-R01.motion.04); R04.c3 (the docket producer: a new function); R04.c4 and R04.c6 (provisioning and stock hunks) | one owner of the body pass; each other track names its hunk in its first commit; one unmerged splice at a time (free order) |
| `harness/storybar.py`, `strife.py`, `arc.py`, `chronicle.py`, `aperture.py` | the functions on R01.readers' card | T0.obs, then R01.readers | R01.motion, R04.c1, R04.c2d | **T0.obs, then R01.readers, merge first** (fixed); the others then add or edit by function |
| `references/test_lane_caps.yaml`, `references/season_test_suites.yaml`, `conftest.py` | lines | — | every track adding a test file; T0.in (`shipped_pin` marker), R05.del (`_build_the_layer`) | append-only; keep both on conflict; each track names its added warrant lines in its PR body |
| `references/module_contracts.yaml`, `descriptor_registry.yaml`, `troops.yaml` | rows | — | the tracks whose write sets list them | by key; `troops.yaml`: R09.mb before `R04.c4/2` (fixed) |
| `engine/engine_params/*.json` | generated | — | all | never hand-merge: take `main`'s and re-run its exporter on the merged source |
| `engine/engine_params/mb_contact.json`, `tools/ci_golden_modes_check.py` | the contact table; `FIELD_PINS` | T0.mb | R09.mb | T0.mb first (fixed); R09.mb reads, S-R09's closer re-records (§1.3) |
| `hole_register.yaml` | rows by id | T0.in renames and trims first | all | append-only, own block only |
| `requirements.yaml` | a row's `holds`/`status`/`reading`/`argv` | that row's closer | — | union rule (d); S-R06's closer deletes R-06.c and R-06.b; B22.35's own re-pin and reading lines are void (§1.3) |
| `_realm_goldens.py`, `results.json` | — | closers only (the trunk's close once) | — | union rule (d) |
| permanent surface: ED ledgers, `references/id_reservations.yaml`, `references/restructure_ledger.md`, `CURRENT.md`, handoffs | — | each track appends | all | append-only, own ids only, keep both |

**Every identifier that two or more tracks' rows name** (32; read by script from the `WHERE` lines at `81e389745` and the owner cells of new rows, under this plan's track map; the first PR listed owns the function or key; a `WHERE` line that names a function loosely may hide a clash only a track's first commit reveals):

| identifier | PRs that edit it, in order (rows) | kind; order |
|---|---|---|
| `boot/realm.py::build_realm` | `R04.c2d/1` (B37.19), then `R04.c6/1` (B47.08), then `R01.motion/1` (B38.04) | one function; free |
| `boot/realm.py::seat_cohorts` | `R06.ch` (S-R06.ch.04), then `R04.c6/2` (B11F1.03) | one function; free |
| `data/fixtures.py::held_reading` | `R01.readers` (B38.01), then `R06.ch` (B38.03) | one setting; **fixed** |
| `data/fixtures.py::withheld_verbs` | `R04.c7` (B26.06, B26.10, B26.13), then `R04.c4/2` (B22.23, B22.27, B22.34) | one setting; free |
| `data/verbs.py::KIND_VERB` | `R04.c4/1` (B22.31), then `R04.c4w` (B23.04) | one function; **fixed** |
| `decision/options.py::opening_set` | `R04.c7` (B26.08, B26.11, B26.13, B26.15), then `R01.motion/1` (B51.10), then `R04.c4/2` (B22.20), then `R04.c4w` (B23.17), then `R04.c3/3` (S-R04.c3.06) | one function; free |
| `harness/aperture.py::report` | `R01.readers` (B36.17), then `R04.c2d/1` (B37.05) | one function; **fixed** |
| `harness/chronicle.py::lines` | `R01.readers` (B36.03, B36.06), then `R04.c1/2` (B38.76) | one function; **fixed** |
| `harness/storybar.py::ARMS` | `R01.readers` (B36.01, B36.12), then `R01.motion/1` (B38.71) | one function; **fixed** |
| `harness/strife.py::strands_block` | `R01.readers` (B36.02, B36.04), then `R01.motion/1` (B11F2.03, B38.57, B38.59, B38.64) | one function; **fixed** |
| `loop/effects_combat.py::_eff_march` | `R04.c6/1` (B22.07), then `R04.c4/2` (B22.04), then `R04.c4w` (B23.05, B23.09) | one function; free |
| `loop/effects_information.py::_eff_create_record` | `R04.c7` (B26.07), then `R04.c4/2` (B22.22) | one function; free |
| `loop/effects_information.py::_eff_give` | `R04.c3/1` (B28.02), then `R04.c4w` (B23.17) | one function; free |
| `loop/effects_information.py::_take_hold` | `R04.c4/2` (B23.14), then `R04.c4w` (B23.02) | one function; free |
| `queries/person_q.py::_bond` | `R04.c2` (B37p.02), then `R07.ch` (S-R07.02) | one function; free |
| `queries/person_q.py::legitimacy` | `R04.c2` (B32.07), then `R04.c3/3` (B33.51) | one function; free |
| `queries/world_q.py::field_defender` | `R04.c4/1` (B22.29), then `R04.c4w` (B23.10) | one function; **fixed** |
| `queries/world_q.py::questions_for` | `R04.c7` (B26.12), then `R01.motion/1` (B11F2.07, B21s.03), then `R04.c3/3` (B27.18) | one function; free |
| `queries/world_q.py::reception` | `R04.c2` (B32.14), then `R04.c3/1` (B28.05) | one function; free |
| `rosters.yaml::choice_sourced` | `R04.c7` (B26.01, B26.13), then `R04.c5` (B28.06), then `R04.c3/3` (B32.05) | append-only block |
| `rosters.yaml::contest_owed` | `R04.c7` (B26.11), then `R04.c4/2` (B23.14), then `R04.c3/3` (B32.26) | append-only block |
| `rosters.yaml::covert_kinds` | `R04.c7` (B26.10, B26.14), then `R01.motion/1` (B39.20) | append-only block |
| `rosters.yaml::graded_tasks` | `R04.c3/1` (B28.05), then `R04.c4/1` (B22.31), then `R04.c7` (B26.09, B26.13), then `R04.c3/3` (B28.03) | append-only block |
| `rosters.yaml::observation_terms` | `R04.c2d/1` (B37.04), then `R04.c6/1` (B22.07), then `R04.c4/2` (B22.05) | append-only block |
| `rosters.yaml::occasion_answers` | `R08.in/1` (B51.17), then `R04.c7` (B26.18), then `R04.c6/2` (B11F1.08), then `R04.c3/3` (B27.32) | append-only block |
| `rosters.yaml::record_kinds` | `R04.c5` (B30.04), then `R04.c3/3` (B32.03) | append-only block |
| `rosters.yaml::referent_classes` | `R04.c4/1` (B22.29, B22.30), then `R04.c7` (B26.10), then `R04.c4/2` (B23.13, B23.14), then `R04.c3/3` (B32.04, B32.24, B32.25) | append-only block |
| `seam/wrappers/mass_battle.py::resolve` | `R04.c4w` (B23.09), then `R04.c5` (B30.03, B30.05) | one function; free |
| `seam/wrappers/sigma.py::contest_input` | `R04.c3/1` (B28.02), then `R04.c2` (B32.14), then `R04.c6/1` (B22.13), then `R04.c5` (B28.06), then `R04.c3/3` (B28.03, B32.26) | one function; free |
| `seam/wrappers/sigma.py::proceeding_input` | `R04.c3/1` (S-R04.c3.07), then `R01.motion/1` (B51.01, B51.06), then `R04.c3/3` (B28.13, B28.35) | one function; free |
| `verb_table.yaml::emits_on_refusal` | `R04.c2d/1` (B37p.04), then `R01.motion/1` (B51.02), then `R04.c3/3` (B27.13) | a key name in different verb rows: no clash |
| `verb_table.yaml::surveil` | `R04.c7` (B26.15), then `R04.c6/2` (B12c.10) | one row; free |

**1.4.10 Failure modes this design closes.**

| observed (2026-11-14 to 12-15) | rule |
|---|---|
| each branch measured on a private base; the union never read | union rules (a), (b), (c) |
| 14 reds with no owner | (e); the trunk makes the base green and T0.05 names every red's mover |
| the realm hash re-pinned eight times in seven days, by several sessions | (d), (f): closers only, one at a time |
| H-943 to H-946 each held by two rows, taken as "next free" by different authors | §1.4.5: blocks allocated before work |
| gate shas orphaned by squash merges | §1.4.4: handles and readings; merge commits only |
| ten executing verbs lost with no owner | the verb ledger; S-R05 closes last on every row |
| several tracks writing one file blind | §1.4.9: named functions and keys, one owner or a named order |
| a falsifier whose reader could not see the thing it counted (the arc base read 0 for everyone; a stance counter read the wrong label) | §1.1 observer; §1.2 pt 4's observer-repair round; T0.obs |
| a control written "0 today" that read above 0 (`war.declared`, `research`, a fought field) | §1.1 realm line: every "today" is a read count with its seeds, horizon and tree |
| a merge order checked on `DEPENDS ON` text cut short at its first tree-symbol clause, which hid 127 edges | §3: the whole line is read, and each edge that is not an order is named |

### 1.5 Rules carried, changed, dropped

v14's rule rows (§3.A, §3.B), its decisions that bear on a build, and §8.6, as v15 carried them, with v16's changes. **(J)** marks a Jordan ruling.

| rule | v16 | why |
|---|---|---|
| P1 one status column | the track card's row table; the instrument wins | — |
| P2 `GATE: none` buildable | carried | — |
| P3b finished rows leave | carried, per slice | — |
| P4 handles keep meaning | carried; new handles §1.1; a moved row keeps its handle (§1.2 pt 11) | — |
| P5 phases per batch | one `methodology-close` per slice; no `.99` | close ceremony outweighed the build (`fable_rewrite.md` §A pt 5) |
| P6 forward sweep | carried, in the slice close | — |
| P7 cadence | carried; §1.4.7 | — |
| **P8 stopping rule (J)** | carried, plus §1.2 pt 4 with one addition (an observer is shown to read once; a 0 from one not yet shown gets one observer-repair round first); the `shipped_pin` deselection stays in blocking CI until THE COUNT, with the report-only job beside it (§1.3 (a)) | the addition is the maintainer's; a stronger rule is drafted for Jordan (§11 C2) |
| **P9 restoration rule (J, 2026-10-13: *"Relax exit rules."*)** | changed: a verb is built when its realm line reads above 0 in 2 of 3 | read as superseded by Jordan's 2026-12-14 "nothing ships inert"; **a change to a ruling of his, listed in §11 for his word** |
| **P10 horizon (J)** | carried: rows at 2 seasons; arcs (2) stand; a close reads at 4 seasons (§1.1 realm line) | — |
| **P11 must-not (J)** | carried in full: in any track, do not edit `.designs/` or `.audit/`; cite a `.md` as the reason a behaviour is correct; build a guard whose subject is process (CLAUDE.md §0.1 pt 5); create a directory or standing document (a code package a row names, such as `modules/bodies/`, is not one); author a cell, an engine version, or an answer to a Jordan item that no source, taken decision or recorded ruling gives (authored values are drafted for his correction, D-19, §1.2 pt 2); build in `engine/mc_v18.py`; `git add` a file another track is editing (use `isolation: worktree`); re-fetch from the GitHub API; write a count into `CURRENT.md` or `HANDOFF.md`; write a `.md` under `systems/` | — |
| P12 telling rulings | carried | — |
| **P14 movers (J)** | carried; declared per PR and per close | — |
| **P15 (J)** | changed by Jordan, §1.3 | — |
| P16 economy (J) | (1), (2) carried; (3) one run per PR; (4) lanes, not `tests/valoria` | RULED 2026-12-14 |
| **P17 close economy (J)**, **P18 lanes (J)** | carried | — |
| V1 re-base, V2 reader not guard, V3 ladder | carried | — |
| V4 / A-114 | changed by Jordan, §1.3 | — |
| one open batch per lane; waves; v14 §8.1 to §8.3 | dropped: tracks with named functions and keys (§1.4.9), the merge train | Jordan, 2026-12-14 |
| v15's one serial trunk; the deletion group merged third; S-R07's close after S-R04's; whole-track merge order | changed: three trunk tracks and one close; the deletion group merges when ready; S-R07's close waits on three PRs; arrows between PRs (§3) | none of the four was load-bearing as written (§3.5) |
| v14 §7.7 merge method | carried and made a rule the coordinator enforces | squashes happened regardless |
| v14 §7.9 CI cadence (open) | decided, §1.4.7 | RULED 2026-12-14 |
| 3.B one item one commit; encoding movers; design first; authored values (D-19); registry order; cite by symbol; the hash reading; the register's opening reading; the corpus reading; keyed refusal rows; `contest_owed`; display names after B41.11 | carried | — |
| 3.B design first's "ship the machinery at control" | dropped | §1.2 pt 1 |
| 3.B settings at control (D-22); B98 as a batch | dropped: each flip sits with its mechanism | Opus Decision 6; R5 |
| 3.B the glossary always matches | dropped | its file is proposal prose; terms come from code (`references/names_index.yaml`) |
| 3.B generated attributes, curves not centres (J, `ED-IN-0403`) | carried | — |
| D-13 horizon readings HZ-A to HZ-C | changed: each close is the reading; HZ-C is THE COUNT | — |
| D-38 `recall → revoke` row | carried, listed for overrule; read in R04.c2 | — |
| v14 §8.6 design calls (J-held) | carried to §11 | they survive the ladder |
| v14 §8.6 content values | drafted per track | Opus Decision 6 |
| v14 §9 defaults in force | carried by reference at `81e389745` | — |
| ED-IN-0408's three switches "shipped off" | built on (R01.motion) | Opus Decision 6; RULED 2026-12-14 |
| R-05.b "a row leaves only by a ruling" | carried; `ED-IN-0409` (5) read as that ruling for a row still not executing at S-R05's close `[ASSUMPTION; Jordan to correct]` | §11 |

---

## 2. The full view

Three tables: what each requirement needs and who feeds it; every track by lane; and the counts. §10 lists every finding with its owner and status; §9 every v14 row.

### 2.1 The nine requirements and the tracks that feed them

A track is named for the requirement most of its rows serve. A row on another track that serves the requirement is listed under *also read here*: that requirement's closer reads its line (§1.2 pt 7). **Closers read the union on `main`; pins are re-recorded by closers only.**

| requirement | row today (`requirements.yaml`) | tracks that feed it (lane) | also read here (rows on other tracks) | closer | the close waits on |
|---|---|---|---|---|---|
| **R-01** Decisions must propagate | met (R-01.a, .b, .c `yes`, on November trees). | `R01.readers` (WR), `R01.motion` (WR) | B47.08 (`R04.c6`) | R01.motion | `R01.readers`, `R04.c6/1`, `R01.motion/1`, `R01.motion/2` |
| **R-02** Decisions affect subsequent decisions | met (R-02.a, .b `yes`). | `R02.ch` (IN) | — | R02.ch | `R02.ch` |
| **R-03** Seasons tick scene by scene | met (R-03.a, .b, .c `yes`). | `R03.in` (IN) | — | R03.in | `R03.in` |
| **R-04** Strategic and management actions at differing scales | partial (R-04.b, .c3 `yes`; R-04.a, .c2 `no`; R-04.c1, .c4 to .c7 `unread`). | `R04.c2d` (IN), `R04.c3` (SC), `R04.c2` (FA), `R04.c4w` (FA), `R04.c4` (MB), `R04.c5` (PC), `R04.c7` (FI), `R04.c6` (SE), `R04.c1` (GO), `R04.c1g` (GO) | B36.07 (`R01.readers`) | the last R04 track of this repository to merge | `R01.readers`, `R04.c1/1`, `R04.c2`, `R04.c2d/1`, `R04.c3/1`, `R04.c4/1`, `R04.c6/1`, `R04.c7`, `R04.c3/2`, `R04.c4/2`, `R04.c4w`, `R04.c5`, `R04.c6/2`, `R04.c1/2`, `R04.c2d/2`, `R04.c3/3` |
| **R-05** All verbs must be built out | not met (R-05.a, .b, .c `unread`; built out reads 20, 18, 23 of 72 at seeds 0, 1, 2 at two seasons and 23, 19, 24 at four, on merged `main`; R-05.a's `corpus_run --seasons 2` is unread on every tree). | `R05.del` (IN), `R05.thread` (WR) HELD | B38.71 (`R01.motion`) | R05.del | `R05.del/1`, `R01.motion/1` |
| **R-06** Characters robustly built: goals, ambitions, convictions, moral values | partial (R-06.a `no`; .b, .c `unread`; .d, .e `yes`). | `R06.ch` (IN) | B98.14 (`R02.ch`); B38.01, B38.02 (`R01.readers`); B39.37 (`R04.c1`) | R06.ch | `R01.readers`, `R02.ch`, `R04.c1/1`, `R06.ch` |
| **R-07** Memories, feelings, attitudes, relationships; only imperfect knowledge | partial (R-07.a, .b `yes`; .c, .d `unread`). | `R07.ch` (IN), `R07.fi` (FI) | B32.33, B37p.01, B37p.02 (`R04.c2`); B23.18 (`R04.c4w`) | R07.ch | `R04.c2`, `R07.fi`, `R04.c4/2`, `R04.c4w`, `R07.ch` |
| **R-08** Decisions not omniscient and not perfectly rational | partial (R-08.a `unread`; .b, .c `yes`). | `R08.in` (IN) | — | R08.in | `R08.in/1`, `R08.in/2` |
| **R-09** Chains of events within a scene are probabilistic | partial (R-09.a, .c, .d, .e `yes`; .b `unread`). | `R09.engine` (IN), `R09.mb` (MB), `R09.kernel` (GO) | — | R09.engine | `R09.engine`, `R09.mb` |

THE COUNT (§8) reads all nine after the last close. The trunk (§4.2) feeds every requirement: it is the base each closer quotes its delta against.

### 2.2 The nine lanes and their tracks

| lane | track | what it is | serves | rows (HELD) | PRs | hash class | layer of its first and last PR (§3) |
|---|---|---|---|---|---|---|---|
| IN | `T0.in` | trunk: a green base | the trunk | 11 | 1 | MOVER | 0 |
| IN | `R08.in` | the slate: what a person is offered, and how he draws | R-08 | 8 | 2 | MOVER | 2 to 3 |
| IN | `R02.ch` | what was done to a person weighs on his later choices | R-02 | 5 | 1 | MOVER | 3 |
| IN | `R03.in` | a season's scenes go to what matters | R-03 | 4 | 1 | MOVER | 3 |
| IN | `R04.c2d` | bodies: death, illness, mending | R-04 | 14 | 2 | MOVER | 3 to 5 |
| IN | `R06.ch` | character: a person holds what he stands for and refuses what he holds wrong | R-06 | 11 | 1 | MOVER | 3 |
| IN | `R07.ch` | regard moves for reasons a reader can name | R-07 | 9 | 1 | MOVER | 5 |
| IN | `R05.del` | dead settings, fields and code leave | R-05 | 7 (1) | 2 | MOVER | 2 |
| IN | `R09.engine` | the draw kernel as data | R-09 | 2 | 1 | EQUAL | 2 |
| WR | `T0.obs` | trunk: the readers falsifiers count with | the trunk | 2 | 1 | EQUAL | 0 |
| WR | `R01.readers` | the log read as an account | R-01 | 18 | 1 | EQUAL | 2 |
| WR | `R01.motion` | the world moves when nobody acts | R-01 | 49 | 2 | MOVER | 4 to 5 |
| WR | `R05.thread` | threadwork | R-05 | 35 (35) | 0 | n/a | — |
| SC | `R04.c3` | courts and the social verbs: a wrong becomes a case a judge rules on | R-04 | 49 | 3 | MOVER | 3 to 5 |
| FA | `R04.c2` | governance: seats, standing, succession, kin | R-04 | 16 | 1 | MOVER | 3 |
| FA | `R04.c4w` | war and land: the beaten side leaves; land changes hands | R-04 | 12 | 1 | MOVER | 4 |
| MB | `T0.mb` | trunk: the contact table and field goldens | the trunk | 3 | 1 | MOVER | 0 |
| MB | `R09.mb` | the mass-battle calibration reads its targets | R-09 | 6 | 1 | MOVER | 2 |
| MB | `R04.c4` | armies and war: lords raise armies and a war is fought | R-04 | 43 | 2 | MOVER | 3 to 4 |
| PC | `R04.c5` | the duel: a challenged man fights | R-04 | 26 | 1 | MOVER | 4 |
| FI | `R04.c7` | inquiry: an inquiry ends | R-04 | 23 | 1 | MOVER | 3 |
| FI | `R07.fi` | knowledge stays imperfect: tellers choose, notices are drawn | R-07 | 7 | 1 | MOVER | 3 |
| SE | `R04.c6` | settlements: grain moves to a short town or people thin | R-04 | 32 | 2 | MOVER | 3 to 4 |
| GO | `R04.c1` | the seat: a player at a seat changes others' seasons and can read how | R-04 | 21 | 2 | EQUAL | 3 to 5 |
| GO | `R04.c1g` | the Godot seat (in `valoria-game`) | R-04 | 1 | 1 | n/a | outside the train |
| GO | `R09.kernel` | the kernel in Godot (in `valoria-game`) | R-09 | 2 | 1 | n/a | outside the train |

Lane IN also takes S-R04's close (one row, S-R04.c4.03, sits with that closer) and THE COUNT (§8: 13 rows).

## 3. The parallelism analysis

The aim is the shortest elapsed time to a playable, NERS-compliant game. Elapsed time is set by the longest chain of PRs that must wait on one another, and then by the longest single track. This section prints the graph, the chain, what was done to shorten it, and what stays serial. Every figure here is the output of a script over this plan's own track map; the outputs are kept verbatim in the review folder's `CHECKS.md` until adoption.

### 3.1 The graph between PRs

31 PRs in this repository, the trunk's close, and 2 PRs in `valoria-game`. An **arrow** `A → B` means B merges after A. Two rules give most arrows and are not listed one by one: every PR merges after the trunk's close; every PR that reads the realm merges after the slate repair `R08.in/1` (§1.4.3 pt 3). The other arrows come from the rows: each is a `DEPENDS ON` of a v14 row (read from the whole line at `81e389745`), a fixed order on one function (§1.4.9), or an order a new row's card states. **Checked: no cycle** (a strongly-connected-component search over all 82 arrows).

**The 28 arrows that no other path implies:**

| from | to | because |
|---|---|---|
| `R01.motion/1` | `R01.motion/2` | B51.15 needs B38.84; B51.15 needs B51.08; B51.15 needs B51.11 (+1) |
| `R01.motion/1` | `R04.c1/2` | B38.75 needs B38.04; B38.75 needs B38.05; B38.75 needs B38.58 (+5) |
| `R01.motion/1` | `R07.ch` | B38.07 needs B38.04 |
| `R01.readers` | `R01.motion/1` | B38.64 needs B38.02; B38.71 needs B36.14; B21s.04 needs B36.02 |
| `R01.readers` | `R04.c1/1` | B39.12 needs B36.16 |
| `R01.readers` | `R04.c2d/1` | B37.04 needs B36.17 |
| `R01.readers` | `R06.ch` | B38.03 needs B38.01; B38.03 needs B38.02 |
| `R04.c1/1` | `R04.c1/2` | same track, in order |
| `R04.c1/1` | `R04.c1g` | GO.08 needs GO.07e; GO.08 needs B41.13 |
| `R04.c2d/1` | `R04.c2d/2` | same track, in order |
| `R04.c3/1` | `R01.motion/1` | B51.01 needs S-R04.c3.07; B51.06 needs S-R04.c3.07 |
| `R04.c3/1` | `R04.c3/2` | B28.04 needs B28.02; B28.08 needs B28.02; B28.09 needs B28.02 (+3) |
| `R04.c3/1` | `R04.c5` | B28.06 needs B28.02; B28.06 needs B28.05; B28.37 needs B28.05 |
| `R04.c3/2` | `R01.motion/2` | B51.15 needs B50.02; B51.15 needs B51.20; S-R01.motion.02 needs B28.09 |
| `R04.c3/2` | `R04.c3/3` | B28.13 needs B28.09; B28.31 needs B28.09; B50.03 needs B50.02 (+4) |
| `R04.c4/1` | `R04.c4/2` | B22.37 needs B22.29; same track, in order |
| `R04.c4/1` | `R04.c4w` | B23.04 needs B22.28; B23.04 needs B22.30; B23.10 needs B22.29 (+5) |
| `R04.c5` | `R04.c2d/2` | B37.16 needs B37.14 |
| `R04.c6/1` | `R04.c4/2` | B22.11 needs B22.06; B22.11 needs B22.08; B98.55 needs B98.33 |
| `R04.c6/1` | `R04.c6/2` | B98.28 needs B47.08; same track, in order |
| `R08.in/1` | `R02.ch` | S-R02.03 needs S-R08.02; B98.08 needs S-R08.02 |
| `R08.in/1` | `R03.in` | S-R03.01 needs S-R08.02 |
| `R08.in/1` | `R04.c2` | B51.18 needs B51.17; S-R04.c2.02 needs S-R08.02; S-R04.c2.01 needs S-R08.03 |
| `R08.in/1` | `R06.ch` | S-R06.ch.04 needs S-R08.02 |
| `R08.in/1` | `R08.in/2` | same track, in order |
| `R08.in/2` | `R04.c3/3` | B28.03 needs B43.11 |
| `R09.engine` | `R09.kernel` | GO.04 needs GO.03 |
| `R09.mb` | `R04.c4/2` | B98.39 needs B19.68; B98.40 needs B19.68; B22.36 needs B19.68 |

**Layers** (a PR sits one layer below the deepest PR it waits on; PRs in a layer are independent of one another):

| layer | PRs | width |
|---|---|---|
| 0 | `T0.in`, `T0.mb`, `T0.obs` | 3 |
| 1 | the trunk's close | 1 |
| 2 | `R01.readers`, `R05.del/1`, `R08.in/1`, `R09.engine`, `R09.mb` | 5 |
| 3 | `R02.ch`, `R03.in`, `R04.c1/1`, `R04.c2`, `R04.c2d/1`, `R04.c3/1`, `R04.c4/1`, `R04.c6/1`, `R04.c7`, `R06.ch`, `R07.fi`, `R08.in/2`, `R09.kernel` (other repository) | 12 |
| 4 | `R01.motion/1`, `R04.c1g` (other repository), `R04.c3/2`, `R04.c4/2`, `R04.c4w`, `R04.c5`, `R04.c6/2` | 6 |
| 5 | `R01.motion/2`, `R04.c1/2`, `R04.c2d/2`, `R04.c3/3`, `R07.ch` | 5 |

### 3.2 The graph between rows

Over the 379 scheduled rows (HELD and close-time rows left out) the longest chain of rows that need one another is **16 rows**, all inside one track: B22.02 → B22.18 → B22.19 → B22.20 → B22.21 → B22.22 → B22.23 → B22.24 → B22.25 → B22.26 → B22.27 → B22.32 → B22.33 → B22.34 → B23.13 → B23.14. 156 rows need no other scheduled row; 259 sit within three steps of one. A chain inside a track costs no waiting on another session: one session builds it in order on its own branch. What costs waiting is a row that needs a row of another track, and those are the arrows of §3.1.

### 3.3 The critical path

**6 PRs deep.** Every longest chain starts at a trunk track and runs through the trunk's close, the slate repair and `R04.c3/1`:

- any trunk track → the trunk's close → `R08.in/1` → `R04.c3/1` → `R01.motion/1` → `R01.motion/2`
- any trunk track → the trunk's close → `R08.in/1` → `R04.c3/1` → `R01.motion/1` → `R04.c1/2`
- any trunk track → the trunk's close → `R08.in/1` → `R04.c3/1` → `R01.motion/1` → `R07.ch`
- any trunk track → the trunk's close → `R08.in/1` → `R04.c3/1` → `R04.c3/2` → `R01.motion/2`
- any trunk track → the trunk's close → `R08.in/1` → `R04.c3/1` → `R04.c3/2` → `R04.c3/3`
- any trunk track → the trunk's close → `R08.in/1` → `R04.c3/1` → `R04.c5` → `R04.c2d/2`

On each of them the two middle links are small by design: the slate repair is four roster rows (S-R08.01 to .03, B51.17), and `R04.c3/1` is three rows (B28.02, B28.05, S-R04.c3.07). The long poles are not on the chain's middle but at its ends: `R04.c3` (49 rows), `R01.motion` (49), `R04.c4` (43) and `R04.c6` (32) are the longest sessions, and two of the four (R04.c3, R01.motion) finish in a last-layer PR. **v15 as written had no valid merge order at all:** its cross-track `DEPENDS ON` edges held five two-track cycles and one loop of eight tracks. The first fold of the findings cleared them with seven row moves, at the price of a chain eight whole tracks long (the trunk, the slate repair, R04.c3, R01.motion, R04.c6, R04.c4, R04.c4w, R07.ch; nine merges with the deletion group's fixed third place).

After the last PR come the closes, one at a time (§1.4.3 pt 5). Five slices can close while later PRs are still in flight (S-R09 once layer 2 has merged; S-R08, S-R02, S-R03 and S-R06 once layer 3 has), so when layer 5 merges the closes still owed are S-R01, S-R07 and S-R04, then S-R05, then THE COUNT: five more serial steps, eleven in all from the first trunk merge to THE COUNT.

### 3.4 Width, and how many sessions can usefully run at once

The widest layer holds 12 PRs of this repository; 23 tracks exist here and every one may start on day one, because a track builds on its own branch and waits only to merge and to read its realm line. Nothing in the graph holds a session back. The cap is set by two costs, not by structure:

- **Merge-conflict cost.** `data/fixtures.py` is edited by twenty tracks, `rosters.yaml` and `queries/world_q.py` by a dozen or more. The edits are by field, key and function (§1.4.9), so conflicts are textual and each is settled when a track merges `main` (§1.4.2 (b)); every extra live track adds one such merge per hot file to every other.
- **Money and attention.** Sessions started with `create_session` run in their own containers, so this container's four cores do not bound them; the coordinator reads every status line and merges every PR.

**Recommended: twelve live at once to begin, rising to all twenty non-trunk tracks once the trunk has closed** `[ASSUMPTION; Jordan to correct, §11 C4; v15 assumed nine]`. Start order, longest first, so the long poles are never the ones waiting for a slot: the three trunk tracks; the five that merge straight after the trunk (`R08.in`, `R01.readers`, `R09.mb`, `R09.engine`, `R05.del`); and the four long poles (`R04.c3`, `R01.motion`, `R04.c4`, `R04.c6`). The trunk tracks are short; as each ends its slot goes to the next of `R04.c5`, `R04.c1`, `R04.c7`, `R04.c2`, `R04.c2d`, `R04.c4w`, `R06.ch`, `R07.ch`, `R07.fi`, `R02.ch`, `R03.in`. Local runs in one container stay at four.

### 3.5 The bottlenecks, and what was done about each

| bottleneck | device | effect |
|---|---|---|
| v15's trunk was one serial track holding ten rows of three lanes (pins and reds; the contact table and field goldens; the readers) | **three trunk tracks with disjoint write sets**, `T0.in`, `T0.mb`, `T0.obs`, and one close that re-records once (§4.2) | the trunk takes as long as its longest track, not the sum |
| every track waited on the whole of another track | **a small first PR** holding only what others wait on: `R04.c3/1` (3 rows), `R04.c4/1` (4), `R04.c6/1` (7), `R08.in/1` (4), `R01.motion/1` (the track less two rows) | a dependant waits on a few rows, not on forty |
| `R04.c3` → `R01.motion` → `R04.c6` → `R04.c4` → `R04.c4w` → `R07.ch` in series (v15 with its findings folded) | **rows moved to the track that needs them** (below), and R01.motion's two rows that truly need R04.c3 put in a second PR | the chain is cut to `R04.c3/1` → `R01.motion/1`; R04.c6 and R04.c4/1 no longer wait on either |
| `R07.ch` merged last of all (after R04.c2, R04.c2d, R04.c3, R04.c4w, R06.ch) | B32.33 and B37p.02 moved to `R04.c2`, B23.18 to `R04.c4w`; their lines are read by S-R07's closer | `R07.ch` waits only on `R01.motion/1` |
| one function edited by two tracks (`_eff_succeed`, `matter()`, the Won fold of `_eff_march`) | **one owner**: `_eff_succeed` to R04.c2, `matter()` to R04.c2d (B37p.04, .05 moved in), the Won fold to R04.c4w (B23.18 moved in) | three fixed orders between tracks removed |
| `marshal` and `surrender` were released by R04.c4 and formed by R04.c4w, so R04.c4w waited on nearly all of R04.c4 | B23.13, .14 moved to `R04.c4` | `R04.c4w` waits on `R04.c4/1` only |
| R04.c5 waited on R04.c3 for the guard roster and the detention basis; R04.c7 for the docket; R09.engine for two settings; R04.c6 for the negotiation | B37.11, .12 to `R04.c5`; B44.02, B98.92 and B28.14 to `R04.c3` | `R04.c7` and `R09.engine` wait on no track; `R04.c5` waits on `R04.c3/1` |
| R04.c1 waited on R04.c6 (`train`) and R06.ch on R04.c1 (ARC-47); R04.c6 on R01.motion (one row) | B22.13 and B47.08 to `R04.c6`; B39.37 to `R04.c1` | three arrows removed |
| R01.readers and R06.ch each needed a row of the other (B38.02 needs B38.01; B38.03 needs B38.02): a cycle in the first fold of the findings | B38.01 (EQUAL) moved to `R01.readers` beside B38.02 | no cycle; R06.ch waits on R01.readers |
| R04.c3's case line needed a reader in `chronicle.py`, which R01.readers owns | B36.07 moved to `R01.readers` | R04.c3 does not wait on R01.readers; its case line is a read-gate |
| the deletion group held the third place in the train, in front of every track | it merges when ready (its fields are named by no other track) | one serial step removed |
| S-R07's close waited on S-R04's close, which waits on sixteen PRs | it waits on the three PRs R-07.c reads (`R04.c2`, `R04.c4/2`, `R04.c4w`) | S-R07 can close before R04.c3/3, R04.c1/2 and the rest |
| a blind reader discovered at a close costs a repair round | **the observer repairs land in the trunk** (T0.02, T0.04), each shown to read on a planted positive | every close starts with readers that can see |

**Rows moved by v16** (17; each keeps its handle and `FORK:` text): B38.01 to `R01.readers`; B37.11 to `R04.c5`; B37.12 to `R04.c5`; B22.13 to `R04.c6`; B47.08 to `R04.c6`; B36.07 to `R01.readers`; B39.37 to `R04.c1`; B28.14 to `R04.c3`; B98.92 to `R04.c3`; B32.33 to `R04.c2`; B37p.02 to `R04.c2`; B23.18 to `R04.c4w`; B23.13 to `R04.c4`; B23.14 to `R04.c4`; B44.02 to `R04.c3`; B37p.04 to `R04.c2d`; B37p.05 to `R04.c2d`. **Rows moved by the first fold and kept** (8): B51.21 to `R01.motion`; B38.71 to `R01.motion`; B51.13 to `R01.motion`; B51.14 to `R01.motion`; B41.06 to `R04.c1`; B37p.01 to `R04.c2`; B28.03 to `R04.c3`; B98.14 to `R02.ch`. B38.71's move is not needed to break a cycle; it is kept because its `DEPENDS ON` names R01.motion's B38.57 and B38.64.

### 3.6 v15's serial rules, re-examined

| v15 rule | kept or relaxed | why |
|---|---|---|
| T0 first: no track merges before it | **kept**, as "before the trunk's close"; the trunk itself is three parallel tracks | a red on an unrepaired base has no owner (§1.4.2 (e)), and a mover merged before the one re-record would be absorbed into it unnamed |
| S-R08's slate repair merges second | **kept** for every PR that reads the realm or edits the chooser; **relaxed** for five PRs that do neither (§1.4.3 pt 3) | `oblige` is about half of all acts today (48.3%, 60.5%, 49.9% at seeds 0, 1, 2): a realm line read before the repair is read on a slate about to change. It is load-bearing for readings, not for harness, vector or module-scale PRs |
| S-R05's deletion group merges third | **relaxed**: when ready | it was an economy (a smaller tree), not a dependency; its fields are named by no other track, and its own reading compares tallies with its parent's |
| S-R07 closes after S-R04 closes | **relaxed** to the three PRs R-07.c reads | R-07.c needs a fought field and the loser's write on `main`, not S-R04's re-record |
| S-R05 closes last | **kept** | its deletion test reads every verb row after every track that could start one, and its closing group deletes what is still off |
| closes one at a time | **kept** | each re-records the union of pins on `main`'s tip; two at once would re-record against each other (the eight re-pins of November) |
| THE COUNT after all nine closes | **kept** | it is the one reading of the whole |
| whole tracks merge in a partial order | **relaxed** to arrows between PRs | §3.5 |

### 3.7 What stays serial, and why

1. **The trunk's close** before everything else (one step, after three parallel tracks).
2. **The slate repair** before the 22 PRs that read the realm.
3. **`R04.c3/1` before `R01.motion/1` and `R04.c5`**: R01.motion edits `proceeding_input` after S-R04.c3.07 hands it the act; R04.c5's challenge rows need a served document and a forgiveness (B28.02, B28.05).
4. **`R01.motion/1` before `R04.c1/2` and `R07.ch`**: the seat's era and recap surfaces read the era and strand rows; a lapsed due reads `believed_holder`.
5. **`R04.c4/1` before `R04.c4w`**; **`R04.c6/1` and `R09.mb` before `R04.c4/2`**; **`R04.c5` before `R04.c2d/2`**; **`R01.readers` before** the four PRs that edit its harness files.
6. **A track's own PRs**, in order.
7. **The nine closes and THE COUNT.**

Nothing else is ordered. Two tracks that edit one function with no need of each other's edit merge in either order, one at a time (§1.4.9, *free*).

### 3.8 The schedule

A wave is the set of PRs that can merge once the wave before it has: its PRs merge in any order, each as soon as the PRs it waits on are in. Sessions start earlier than their wave (§3.4).

| wave | PRs that merge | each waits on (beyond the trunk's close; "slate" is `R08.in/1`) | closes that can then be taken |
|---|---|---|---|
| 0 | `T0.in`, `T0.mb`, `T0.obs` | nothing (they start on `main`) | — |
| 1 | the trunk's close (the base reading, §4.2) | the three trunk tracks | the trunk's (it is the close) |
| 2 | `R01.readers`, `R05.del/1`, `R08.in/1`, `R09.engine`, `R09.mb` | `R01.readers`: nothing more; `R05.del/1`: nothing more; `R08.in/1`: nothing more; `R09.engine`: nothing more; `R09.mb`: nothing more | S-R09 |
| 3 | `R02.ch`, `R03.in`, `R04.c1/1`, `R04.c2`, `R04.c2d/1`, `R04.c3/1`, `R04.c4/1`, `R04.c6/1`, `R04.c7`, `R06.ch`, `R07.fi`, `R08.in/2` | `R02.ch`: slate; `R03.in`: slate; `R04.c1/1`: `R01.readers`; `R04.c2`: slate; `R04.c2d/1`: `R01.readers`, slate; `R04.c3/1`: slate; `R04.c4/1`: slate; `R04.c6/1`: slate; `R04.c7`: slate; `R06.ch`: `R01.readers`, slate; `R07.fi`: slate; `R08.in/2`: slate | S-R02, S-R03, S-R06, S-R08 |
| 4 | `R01.motion/1`, `R04.c3/2`, `R04.c4/2`, `R04.c4w`, `R04.c5`, `R04.c6/2` | `R01.motion/1`: `R01.readers`, `R04.c3/1`; `R04.c3/2`: `R04.c3/1`; `R04.c4/2`: `R04.c4/1`, `R04.c6/1`, `R09.mb`; `R04.c4w`: `R04.c4/1`; `R04.c5`: `R04.c3/1`; `R04.c6/2`: `R04.c6/1` | — |
| 5 | `R01.motion/2`, `R04.c1/2`, `R04.c2d/2`, `R04.c3/3`, `R07.ch` | `R01.motion/2`: `R01.motion/1`, `R04.c3/2`; `R04.c1/2`: `R01.motion/1`, `R04.c1/1`; `R04.c2d/2`: `R04.c2d/1`, `R04.c5`; `R04.c3/3`: `R04.c3/2`, `R08.in/2`; `R07.ch`: `R01.motion/1` | S-R01, S-R04, S-R07 |
| after wave 5 | — | — | S-R05 (last), then THE COUNT |

`R04.c1g` and `R09.kernel` (in `valoria-game`) follow `R04.c1/1` and `R09.engine` and are outside the train.

### 3.9 Read-gates

These order a reading, not a merge (§1.1). The reading is taken, and a 0 acted on, only once the named row is on `main`:

| the line of | is read once this is on `main` | why |
|---|---|---|
| B98.48 (`R07.ch`) | S-R04.c3.01 (`R04.c3/3`) | no sentence is pronounced until a matter is docketed |
| S-R07.01 (`R07.ch`) | B23.18 (`R04.c4w`) | R-07.c reads a fought field with the loser's write |
| S-R07.01 (`R07.ch`) | B22.29 (`R04.c4/1`) | R-07.c reads a fought field |
| B51.52 (`R01.motion/1`) | B32.01 (`R04.c3/3`) | a design file; "through Batch B38"; it reads the registry once merged |
| B51.52 (`R01.motion/1`) | B32.05 (`R04.c3/3`) | a design file; "through Batch B38"; it reads the registry once merged |
| B51.06 (`R01.motion/1`) | B98.29 (`R04.c6/2`) | its line reads once a B38.59 condition can open |
| B38.59 (`R01.motion/1`) | B98.29 (`R04.c6/2`) | `dearth` has no emitter until the year's spell is drawn |
| S-R04.c2.05 (`R04.c2`) | S-R04.c3.01 (`R04.c3/3`) | waits on an election's `determine` |
| B37p.03 (`R04.c2`) | B37.10 (`R04.c2d/1`) | an estate passes only once a holder dies |
| B32.33 (`R04.c2`) | B37.10 (`R04.c2d/1`) | a landed claim follows a death |
| B11F1.09 (`R04.c6/2`) | B50.02 (`R04.c3/2`) | relief by `requisition` is refused until the licence route exists |
| S-R01's falsifier (4)(a), (b) (`R01.motion`) | a spell Event (B98.29, `R04.c6/2`) and a war the realm fights (`R04.c4/2`) | the era and strife lines need an emitter |
| R04.c3's case line and 'a verdict read by a later act' | B36.07 (`R01.readers`) | the case thread is the reader |
| S-R04.c1.01's seat-impact reading (`R04.c1/1`) | the slate repair (`R08.in/1`) | a reading on the realm |
| S-R06's ARC-47 line; S-R07's rival, kin and loser lines | B39.37 (`R04.c1/1`); B32.33, B37p.02 (`R04.c2`); B23.18 (`R04.c4w`) | rows that serve one requirement on another's track (§2.1) |

### 3.10 What these checks cannot see

- **Edges are read from `DEPENDS ON` lines and from what a card states.** The whole line is read: the first cross-check cut each line at its first `EXISTS-IN-TREE` clause and so missed 127 edges to open rows, among them B37.13 and B37.14 on B37.11 and B37.12, B37.16 on B37.14, and B38.76, .77 on the era rows. Reading the whole line also picks up handles named in passing; the 15 that are not orders are listed with their reason in the check output. `GATE:` lines are read as well and reported apart: a gate that names another track's row is a read-gate candidate, not an arrow.
- **A clash on a function is seen only if a `WHERE` line names the function.** A row whose `WHERE` names a file alone can hide one; §1.4.9's first-commit rule is the backstop.
- **New rows have no `WHERE` or `DEPENDS ON` text.** Their edges are the ones their cards state, written by hand.
- **No session length is known.** Layers count merges, not hours; the long poles are named by row count, which is a proxy.

## 4. Orchestration

### 4.1 How the coordinator runs the lanes

One session holds the coordinator's role. It builds nothing; it opens sessions, lands claims, merges, and reads status lines.

1. **Adopt** (§12): the adopting commit lands the id blocks, retires v15 and the folded proposal files, and writes the ledger rows. Nothing below starts before it.
2. **Claims.** Before a lane's first session starts, the coordinator lands **one claims commit on `main` for that lane**: one in-flight row per track of the lane in `registers/handoffs/HANDOFF_<LANE>.md`'s Open table, keyed by the track's handle (`R04.c3`). A session finds its row on `main` and stops if the row names another session. A lane may hold several in-flight rows, one per track. A conflict with a sibling is `STOPPED` and reported, never a silent rebase.
3. **One session per track**, opened with `create_session` (not denied by `.claude/settings.json`; CLAUDE.md §11): prompt `/methodology-execute Lane <L> Track <t>`, with the lane, `isolation: worktree`, the base sha (`main`'s tip), the track's id blocks (§4.5), its PRs and what each waits on (its card in §7). A session of a track with several PRs opens each from `main`'s tip after its earlier PR has merged. The coordinator may correct a session with `send_message` and reads each status line (`NEXT`, `COMPLETE`, `STOPPED`).
4. **Start order:** §3.4. **Merge order:** §1.4.3 and §3.8. The coordinator merges with `gh pr merge --merge` only (never squash, never rebase), one PR at a time, each after the track has merged `main` into its branch and read on the merged tree.
5. **Between merges** the coordinator ends its turn. It arms no check-in and polls no outside service (CLAUDE.md §11). The one timer allowed is the 20-minute `ScheduleWakeup` while a `methodology-execute` run is in flight, whose wake checkpoints every producer worktree and the working branch and re-arms; it is not re-armed once the run's row is expunged. Jordan brings a CI failure or a review back himself.
6. **A `STOPPED` session** is answered by the coordinator from this plan: a clash §1.4.9 does not list gets an order; an exhausted id block gets a new disjoint block; a row that needs a Jordan answer waits with its §11 item and the track goes on without it.
7. **Closes** (§1.4.3 pt 5): the coordinator names the closer's session, which runs one `methodology-close` on the union of lanes that feed the slice, re-records the union of pins, re-runs every conjunct of all nine rows, flips its own row, deletes its slice from this plan, and quotes the L and D delta against the trunk's base.

### 4.2 The trunk: what it must contain so every lane starts on a green base it can read

**Outcome.** Nothing new happens in the realm. The tree is green, the shipped pins are watched again, the contact table and field goldens are true to the engine, the readers later falsifiers count with can see what they count, and the base reading every close quotes its delta against is recorded.

| part | lane | rows | what it leaves |
|---|---|---|---|
| `T0.in` | IN | B52.01, B52.02, B52.03, B52.04, T0.01, T0.03, T0.05 (and B52.99, the close) | every realm literal reads `_realm_goldens.py` or is a control; the four duplicated hole ids renamed by line; the register trimmed; `test_cr27_lie`, `test_cr37_deposition`, `test_scene_sequence` repaired; every other red bisected to its mover and repaired or the mover reverted; the report-only `shipped_pin` CI job |
| `T0.mb` | MB | B52.05 with B19.71, B52.06 | the contact table and the duel grid re-measured and exported once (`export_mb_contact.py --check` refuses today); the field goldens' mover bisected and the goldens re-recorded; the partition gate re-run after the export (five tests red today) |
| `T0.obs` | WR | T0.02, T0.04 | the L and D reader (absent today), calling `read_arcs` with `on_thrust=ambition_thrusts(w)`; the regard reader (`RegardParts` per pair, season against season); each row of each reader shown to read once on a planted positive, quoted in the PR body |
| **the close** | IN (`T0.in`'s session) | — | on `main` with all three merged: the 13 shipped pins and the field goldens re-recorded **once**; `-m shipped_pin` green and running in the report-only job (control: its first run on the parent sha reads the stale pins red); `register --check` R0 = 0, CITATIONS = 0; **the base reading**: the L and D tables at 4 seasons × seeds 0, 1, 2 with each row's spread across seeds (the noise band's base), the arc base above 0, and the aperture reading at 4 seasons that §5 and §6 quote as "today" re-taken on the green tree |

**Falsifier (FIRES).** No red but the named clause of `test_cr17_odds_weighting.py` (carried to S-R08: it is red at every grid value until the slate is repaired); the four lines of the close row above. **Pin boundary:** the field goldens, `engine/engine_params/mb_contact.json`, `references/mb_contact/duel_grid.json` and the stored realm pins, re-recorded once at the close; from then the report-only job watches them. The three tracks' cards are in §7.1 (IN), §7.2 (WR) and §7.5 (MB).

**The base reading on merged `main` today** (`e041d6b`, before any trunk repair, so it is a reading and not the base): at 4 seasons, seeds 0, 1, 2: acts 1,867, 1,889, 1,879; verbs executed 32, 29, 31 of 72; `war.declared` 2, 1, 2; `field.won + field.lost` 1, 0, 0; `field.unopposed` 1, 1, 2; `person.died` 0, 0, 0; `transfer.made` 0, 0, 0; `case.opened`, `matter.determined`, `petition.carried`, `succession.claimed`, `stance.moved`, `conviction.moved`, `army.recruited` 0 at every seed. The files are kept in the review folder until adoption.

### 4.3 What a track session is given

Its lane section of §7, which is written to be read alone: the track's card (tests, hash class, functions and keys, write set, PRs, what each PR waits on by handle, what waits on it, its realm lines with their controls) and its row table. With it: §1 (the rules), its requirement's card in §5, and the id blocks below. A row's full text is read at its pointer with `git show 81e389745:workplans/<file>`. The session's first commit names the functions and keys it will edit in each shared file (§1.4.9).

### 4.4 What a closer is given

Its requirement's card in §5 (the conjuncts, the lines to read with the tracks that own them, the *also read here* rows, the PRs the close waits on), §1.3, and the trunk's base reading.

### 4.5 The id blocks

Landed by the adopting commit (§12 item 1). ED blocks of ten from each lane's `next_free`; hole-register blocks of twenty from H-1101. **Checked on merged `main`, 2026-12-15:** `references/id_reservations.yaml` reads `next_free` MB 105, PC 74, FI 16, SC 57, FA 59, WR 26, IN 412, GO 11, SE 66 and holds no `track_blocks:` map; the highest id in each lane's ledgers is MB 104, PC 73, FI 9, SC 56, FA 58, WR 25, IN 411, GO 10, SE 65, so no id inside any block is taken; the hole register's highest id is H-951 and the highest any v14 file cites is H-1030. v15's blocks are kept as they were; the two new trunk tracks take new blocks at each lane's end. The adopting commit re-reads every `next_free`; if one has moved, it shifts that lane's blocks up past it before writing them.

| track | lane | ED block | hole block | | track | lane | ED block | hole block |
|---|---|---|---|---|---|---|---|---|
| T0.in | IN | IN-0412..0421 | H-1101..1120 | | R04.c4w | FA | FA-0070..0079 | H-1301..1320 |
| T0.mb | MB | MB-0125..0134 | H-1541..1560 | | R04.c5 | PC | PC-0074..0083 | H-1321..1340 |
| T0.obs | WR | WR-0056..0065 | H-1561..1580 | | R04.c6 | SE | SE-0066..0075 | H-1341..1360 |
| R01.readers | WR | WR-0026..0035 | H-1121..1140 | | R04.c7 | FI | FI-0016..0025 | H-1361..1380 |
| R01.motion | WR | WR-0036..0045 | H-1141..1160 | | R05.thread | WR | WR-0046..0055 (reserved, unused while HELD) | H-1381..1400 (reserved) |
| R02.ch | IN | IN-0422..0431 | H-1161..1180 | | R05.del | IN | IN-0452..0461 | H-1401..1420 |
| R03.in | IN | IN-0432..0441 | H-1181..1200 | | R06.ch | IN | IN-0462..0471 | H-1421..1440 |
| R04.c1 | GO | GO-0011..0020 | H-1201..1220 | | R07.ch | IN | IN-0472..0481 | H-1441..1460 |
| R04.c1g | GO | GO-0021..0030 | none (other repository) | | R07.fi | FI | FI-0026..0035 | H-1461..1480 |
| R04.c2 | FA | FA-0060..0069 | H-1221..1240 | | R08.in | IN | IN-0482..0491, FA-0059 | H-1481..1500 |
| R04.c2d | IN | IN-0442..0451 | H-1241..1260 | | R09.engine | IN | IN-0492..0501 | H-1501..1520 |
| R04.c3 | SC | SC-0057..0066 | H-1261..1280 | | R09.mb | MB | MB-0115..0124 | H-1521..1540 |
| R04.c4 | MB | MB-0105..0114 | H-1281..1300 | | R09.kernel | GO | GO-0031..0040 | none |

`next_free` after the blocks land (if unchanged at adoption): IN 502, WR 66, GO 41, FA 80, SC 67, MB 135, PC 84, SE 76, FI 36; hole register H-1581. Rows that take ids from these blocks: the writ row `ED-FA-0059` (R08.in), the warrant row `ED-SC-0057` (R04.c3) and S-R04.c3.06, .07's rows after it, construe and interrogate `ED-FI-0016` (R04.c7); and **the adopting commit's own rows** (§12 item 4).

---
