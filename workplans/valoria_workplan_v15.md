# Valoria workplan v15: nine slices, one per requirement of THE NINE, run in parallel

## Status: RATIFIED on the merge of its adopting PR, which records the adoption as `ED-IN-0411` (ED-1094: the merge is the ratification; anything held back is named in the PR body). Jordan adopted it on 2026-12-14 (*"ADOPT v15 and retire v14"*; *"Ideally nine parallel slices as per the nine requirements"*; *"Ensure new workplan can run parallel sessions"*; each as relayed to the author). It replaces workplan v14 and the 51 body files v14 carried. Resolves nothing at runtime (CLAUDE.md §0.05): the code, the tests and the instruments are the mechanism; this file is reference.
## Lane: IN, covering all nine lanes (MB, PC, FI, SC, FA, WR, IN, GO, SE: `tools/ci_common.py::LANE_CODES`). The one active plan for every lane (CLAUDE.md §2).
## Grade under CLAUDE.md §0.2: `paper`. A plan. It moves no row of THE NINE (`engine/season/requirements.yaml`) except as a slice closer records, by re-running each conjunct on `main`'s tip.
## Written against: `73fd52c41` (2026-12-14). Design: `evidence/2026-12-14-state-of-the-union/fable_rewrite.md` §F, §G (outcomes, falsifiers and absorbed positions, here redistributed by requirement), amended by `decisions.md` (Opus's ten decisions, `ED-IN-0410`), `01_RECONCILED_PLAN.md` (R1 to R5) and `godot_decision.md` §7. Position census: a regex read of v14's 52 files, 657 open rows. A source pointer `v14:<file>#<handle>` names a row's text, which this plan does not copy; after the retirement commit it reads `FORK:81e389745:workplans/<file>`.
## Head length: about 200 lines (§1), widened from 150 for the parallel rules Jordan asked for (§1.4) and the critic's fixes.

**Reading order:** §1 the rules · §2 the verb ledger · §3 trunk T0 · §4 the nine slices S-R01 to S-R09 · §5 after the nine (THE COUNT; the engine port) · §6 every v14 batch's disposition · §7 for Jordan · §8 step 0 · §9 unplaced or uncertain.

---

## 1. The rules

### 1.1 Words (CLAUDE.md §4: ordinary words, defined once here)

| word | meaning here |
|---|---|
| **slice** | the work owed to one requirement of THE NINE (`S-R01` … `S-R09`). Its stop condition is its row's own conjunct `argv`s plus the realm falsifiers on its card. All nine may start at once. |
| **track** | the unit of parallel work: one session, one branch, one worktree, one PR, with a declared write set. Handle `R0n.<name>` (e.g. `R04.c3`). A track has a lane: it names the track's pytest markers and the `HANDOFF_<LANE>.md` that holds its claim row. |
| **trunk (T0)** | the one serial item: a green base, the id blocks, the legibility baseline. Every slice may start before T0 merges; no track merges before it. |
| **closer** | the one track of a slice that takes the slice's close reading on `main`, re-records its declared pins and flips its row's conjuncts. By default the slice's last track to merge. |
| **merge train** | the order in which tracks and closes land on `main` (§1.4.3). |
| **realm line** | a falsifier on the shipped realm: `PYTHONHASHSEED=0 python -m engine.season.harness.aperture <k> --seeds 0 1 2` (or the instrument the card names), a count above 0 in at least 2 of 3 seeds, beside a named **control arm** (the parent sha, or the new setting at its control value) that reads the old value. `<k>` = 2 unless the card says 4 (P10 exception (3)). |
| **FIRES / HAND** | a falsifier's depth: FIRES reads the shipped realm; HAND reads a hand-built world or the case corpus. A slice closes on FIRES; HAND tests are the author's inner loop. |
| **L and D tables** | `fable_rewrite.md` §C's legibility rows (L1 to L6) and depth rows (pressure to choice, consequence, memory written, memory read, a person continuing his own line), recorded by T0 and quoted as a delta by every closer. |
| **verb ledger** | §2: every row of `engine/season/verb_table.yaml`, with the track that starts it, `LIVE`, or its deletion test. |
| **new handle** | `S-R0n.<nn>` (or `T0.<nn>`) for a position no v14 batch owns; `GO.<n>` for a Godot step, numbered as `godot_decision.md` §7. `B52.nn` and `B43.11` keep the handles `decisions.md` gave them. A v14 handle keeps its meaning (P4). |

### 1.2 How a track and a slice are run

1. **The gate rule.** A position that makes a verb or mechanism START carries a realm line and lands, in the same position, the row or setting that switches it on. No position ships at control; `DIALS AT CONTROL` does not exist here (CLAUDE.md §0.2, RULED 2026-12-14).
2. **Authored content** (hostility, mortality, occasion worth, winter, famine, cast rows) is drafted, shipped on, marked `[ASSUMPTION; Jordan to correct]` and listed in the PR body (D-19, P11).
3. **One close per slice.** One `methodology-close` per slice, by its closer, on the union of its tracks' lanes (CLAUDE.md §0.4 cl. 2, RULED 2026-12-14). No per-item ledger commit; no `.99` commit.
4. **Stop condition.** The row's conjunct `argv`s re-run and written; each realm falsifier on the card met in 2 of 3 seeds; the L and D tables not below T0's. A mechanism whose realm line reads 0 after **one** repair round is reverted or deleted at the close and reported (P8); the slice still closes.
5. **A waiting item** waits only behind a named position whose trigger is reachable; re-read at the first close after it; deleted in the next deletion group if still off (Opus Decision 3). A setting whose only holder is DEFERRED (§6) is deleted in S-R05's closing deletion group unless a slice admits its holder first.
6. **A closed slice is deleted from this file** in its close commit; an unfinished position is placed on a named track in the same commit, or cut with its reason.
7. **A position sits in one slice only.** Where it moves two requirements, the other card's **also moves** line cross-references it.

### 1.3 The two amended rules (Jordan, 2026-12-14, question 2 of `fable_rewrite.md` §H: **"YES"**, as relayed)

- **A-114, amended.** No longer "only B99 edits `status:`". **At each slice close**, the closer re-runs every conjunct of its row by its own `argv` on `main`'s tip, writes `reading:`, flips `holds:` to what the reading shows (`no` included), and re-derives the row's `status:` with `python -m engine.season.harness.register --requirements`, quoting it. Only a row's closer edits that row; R-04.a, a bar across R-04's tracks, is flipped by S-R04's closer.
- **P15, amended.** No longer "re-recorded once at B99, 13 tests deselected". Stored pins (`engine/season/tests/_realm_goldens.py` SHIPPED, BUILD, CENSUS; `engine/season/runs/results.json`; the field goldens of `tools/ci_golden_modes_check.py`; `oracle_pins`) are **re-recorded at every slice close, by its closer only**, for the movers the slice declared, after `git diff` since the pin's commit shows the covered code moved (CLAUDE.md §7). The 13 `shipped_pin` tests are **re-selected in CI** at T0's close (`.github/workflows/valoria-ci.yml` drops `-m "not shipped_pin"`).

### 1.4 Running in parallel

Carried from v14 §7 where it still holds: lane tags (the nine-lane roster), the hot-file rule (different keys or functions, kept by hand, never regenerated), hash movers in merge order, ids up front, the permanent surface appended once per track, one branch/worktree/PR, the coordinator, no polling of an external service and no self-scheduled wake-up (CLAUDE.md §11). **Changed:** v14's "one open batch per lane" becomes **write-disjoint tracks**: two tracks of one lane may be open at once if their write sets are disjoint, each with its own claim row; waves and steps are gone.

**1.4.1 Tracks.** Every card declares, per track: lane; WRITE SET (owner files); HOT KEYS it may touch (§1.4.9); id blocks (T0's B52.02 table); hash class (EQUAL or MOVER, with kind); merge position.

**1.4.2 The union rules** (the fix for "each branch measured on a private base, merged, nobody read the union").
- (a) A track opens on `main`'s tip.
- (b) Before its realm line is read, the track merges `main` into its branch (a merge; never a rebase or force-push) and reads on that merged tree, quoting the sha.
- (c) A slice's close reading is taken on `main` after all its tracks have merged, by its closer.
- (d) Only a closer re-records pins (amended P15) and flips its row's `holds`/`status` (amended A-114). No other session edits `_realm_goldens.py`, `results.json`, or a `holds:`/`status:` line of `requirements.yaml`.
- (e) A red on the merged tree belongs to the track that merged last until a bisect says otherwise; a carried red is named in the close body with its owner (P17). A hash move no slice declared is a red owned by the last merger.
- (f) A closer does not start its close until the previous close on the train has merged and it has re-read `main`.

**1.4.3 Merge order (the merge train).** Nine slices start at once; merges queue:
1. **T0** first (no track merges before it).
2. **S-R08's slate repair** (`S-R08.01` to `.03`, B43.11, B51.17): every other realm line is read on the repaired slate. (`choice_temperature`, S-R08.04, is re-derived later, at S-R08's close.)
3. **S-R05's deletion group** (`S-R05.01` to `.04`): an encoding mover, landed early so later tracks build on the smaller tree.
4. Then any track, each after (b). The GO tracks in `valoria-game` are outside this train (another repository).
5. **Closes**, one at a time, in any order **except**: S-R05 closes last (it reads every verb row and carries the final deletion group); S-R07's close follows S-R04's track `R04.c4` (R-07.c reads a fought field). Each close re-reads `main`'s tip with every earlier close in it and re-records only its own declared movers.

**1.4.4 Gates by handle and reading; the merge method.** A gate names a handle and a reading (`GATE: T0 closed; its close body quotes the L and D base`), never a closing sha (v14's squash merges orphaned B42's `8206a83c8` and B48's `09d331a`). Where a git reference is unavoidable it must be a commit reachable from `main` (`git merge-base --is-ancestor <sha> main`). **Merge method (rule, the coordinator enforces at merge): merge commit only — never squash, never rebase-and-merge** (`gh pr merge --merge`), so every sha a track or close cites stays on `main`. `FORK:` pointers name `81e389745`, an ancestor of `main`.

**1.4.5 Ids up front.** T0's B52.02 allocates every track's ED block and hole-register block before any session cites a number (table on its card). A track uses only its blocks; one that exhausts a block asks the coordinator, who appends a new disjoint block. Renumbering never resolves a collision (CLAUDE.md §4).

**1.4.6 The coordinator and the claim.** One session in the orchestrator's role. Per track it opens a session with `create_session` (not denied: `.claude/settings.json`'s deny list read 2026-12-14; CLAUDE.md §11), prompt `/methodology-execute Slice R0n Track <t>`, with the lane, `isolation: worktree`, the base sha, the id blocks and the merge position; it may correct a session with `send_message`; it reads each session's status line (`NEXT`, `COMPLETE`, `STOPPED`); it merges PRs in train order. A session **claims** its track with an in-flight row in `registers/handoffs/HANDOFF_<LANE>.md`'s Open table; a second session finding that row stops. A conflict with a sibling is `STOPPED` and reported, never a silent rebase. **Concurrency cap: nine tracks live at once, one per slice, the rest queued** `[ASSUMPTION; the coordinator may lower it]`. Basis: sessions started by `create_session` run in their own containers, so the cap is set by merge-conflict risk and cost, not by this container (`nproc` 4 here; v14 assumed six; the audit's agents ran slowly at about fourteen on one container). Local runs in this container stay at four.

**1.4.7 CI and test cadence** (v14 §7.9 left it open; taken under Jordan's ruling of 2026-12-14, *run the lane that owns an edit, never the whole suite*): each track runs its own lanes' files mid-work, then its lanes once and its realm line on the merged tree (b); CI runs on each PR; the closer runs the slice's union of lanes once on `main`'s tip plus the slice's realm falsifiers. THE COUNT runs the full gates once (§5).

**1.4.8 Skill and clone notes.** `methodology-execute` must accept `Slice R0n Track <t>` and resolve a position's text from its pointer with `git show 81e389745:workplans/<file>` (owed: §8). A fresh cloud clone is shallow: run `git fetch --unshallow` (or `git fetch origin 81e389745`) before reading a `FORK:` pointer (`cat .git/shallow` tells you).

**1.4.9 Conflict forecast (author-time; who edits which key).** Generated and append-only files never regenerate a sibling's rows.

| file | key | owner | others | rule |
|---|---|---|---|---|
| `engine/season/rosters.yaml` | `occasion_answers` existing rows, `steps:` worth | S-R08 | — | others never edit an existing row |
| same | `occasion_answers` new rows | the track that needs the row (c2, c3, c6, c7, R01.motion) | each other | append at the block's end; keep both on conflict |
| same | alignment and `regard_sign` cells | S-R06 (alignment), R07.ch (`regard_sign`) | — | distinct rows |
| `engine/season/data/fixtures.py` | one `Fixtures` field per setting | the track whose position names it | all | distinct fields; S-R05.01 deletes only fields no other track names |
| `engine/season/queries/world_q.py` | `questions_for` | S-R08 | c2, c3, c6, c7 | a named term appended at the end; one unmerged splice at a time (merge train) |
| `engine/season/decision/options.py` | `opening_set`, `OCCASION_NARROWS` | S-R08 | c6 (`move`), c3 | after S-R08 merges, by function |
| `engine/season/decision/choose.py` | temperature, scoring | S-R08 | c5 (`accept`'s price, one function) | **serialise: c5 after S-R08** |
| `engine/season/verb_table.yaml` | one row per verb | the track the verb ledger names | all | edit your verbs' rows only; new rows at the family block's end; deletions only by S-R05 |
| `engine/engine_params/season_registries.json`, `sim_params.json` | generated | — | all | never hand-merge: take `main`'s, re-run `tools/export_season_registries.py` / `tools/export_sim_params.py --build` on the merged source |
| `engine/season/hole_register.yaml` | rows by id | T0 trims first | all | append-only, own block only |
| `engine/season/requirements.yaml` | a row's `holds`/`status`/`reading` | that row's closer | — | union rule (d); S-R06 also deletes R-06.c and R-06.b |
| `_realm_goldens.py`, `results.json` | — | closers only | — | union rule (d) |
| permanent surface: ED ledgers, `references/id_reservations.yaml`, `references/restructure_ledger.md`, `CURRENT.md`, handoffs | — | each track appends | all | append-only, own ids only, keep both |

Pairs that must serialise: S-R08 before every track touching `choose.py`, `options.py` or `questions_for`; S-R05.01 to .04 before any track's second merge of `fixtures.py`; R01.readers before the harness edits of R04.c1, R04.c2d and R04.c3 (`chronicle.py`, `arc.py`, `aperture.py`); R04.c2 before R04.c4w (`state/gate.py`); R04.c4 before R04.c4w's `marshal`/`surrender` rows and before S-R07's close; GO.02 before every other `valoria-game` track. Shared by function (a conflict is STOPPED to the coordinator): `effects_combat.py`, `effects_governance.py`, `effects_information.py`, `seam/wrappers/sigma.py` (§9 lists the tracks).

**1.4.10 Failure modes this design closes.**

| observed (2026-11-14 to 12-13) | rule |
|---|---|
| each branch measured on a private base; the union never read | union rules (a), (b), (c) |
| 14 reds with no owner | (e); T0 makes the base green |
| the realm hash re-pinned eight times in seven days, by several sessions | (d), (f): closers only, one at a time |
| H-943 to H-946 duplicated by three authors taking "next free" | §1.4.5: blocks allocated before work |
| gate shas orphaned by squash merges | §1.4.4: handles and readings; merge commits only |
| ten executing verbs lost with no owner | the verb ledger; S-R05 closes last on every row |

### 1.5 Rules carried, changed, dropped

v14's rule rows (§3.A, §3.B), its decisions that bear on a build, and §8.6. **(J)** marks a Jordan ruling.

| rule | v15 | why |
|---|---|---|
| P1 one status column | changed: the card's position table; the instrument wins | — |
| P2 `GATE: none` buildable | carried | — |
| P3b finished positions leave | carried, per slice | — |
| P4 handles keep meaning | carried; new handles §1.1 | — |
| P5 phases per batch | changed: one `methodology-close` per slice; no `.99` | close ceremony outweighed the build (`fable_rewrite.md` §A pt 5) |
| P6 forward sweep | carried, in the slice close | — |
| P7 cadence | carried; §1.4.7 | — |
| **P8 stopping rule (J)** | carried, plus §1.2 pt 4; the `shipped_pin` exception ends at T0 | P15 amended |
| P9 restoration rule (J, 2026-10-13) | changed: a verb is built when its realm line reads above 0 in 2 of 3 | superseded by Jordan's 2026-12-14 "nothing ships inert" (ladder step 1) |
| **P10 horizon (J)** | carried: items at 2 seasons; a close is exception (3)'s reading; (2), arcs, stands | — |
| **P11 content (J)** | carried (§1.2 pt 2) | — |
| P12 telling rulings | carried | — |
| **P14 movers (J)** | carried; declared per track and per close | — |
| **P15 (J)** | changed by Jordan, §1.3 | — |
| P16 economy (J) | (1), (2) carried; (3) one run per track; (4) changed: lanes, not `tests/valoria` | RULED 2026-12-14 |
| **P17 close economy (J)**, **P18 lanes (J)** | carried | — |
| V1 re-base, V2 reader not guard, V3 ladder | carried | — |
| V4 / A-114 | changed by Jordan, §1.3 | — |
| one open batch per lane; waves; v14 §8.1 to §8.3 | dropped: write-disjoint tracks and the merge train | Jordan, 2026-12-14 |
| v14 §7.7 merge method | carried and made a rule the coordinator enforces | squashes happened regardless |
| v14 §7.9 CI cadence (open) | decided, §1.4.7 | RULED 2026-12-14 |
| 3.B one item one commit; encoding movers; design first; authored values (D-19); registry order; cite by symbol; the hash reading; the register's opening reading; the corpus reading; keyed refusal rows; `contest_owed`; display names after B41.11 | carried | — |
| 3.B design first's "ship the machinery at control" | dropped | §1.2 pt 1 |
| 3.B settings at control (D-22); B98 as a batch | dropped: each flip sits with its mechanism | Opus Decision 6; R5 |
| 3.B the glossary always matches | dropped | its file is proposal prose; terms come from code (`references/names_index.yaml`) |
| 3.B generated attributes, curves not centres (J, `ED-IN-0403`) | carried | — |
| D-13 horizon readings HZ-A to HZ-C | changed: each close is the reading; HZ-C is THE COUNT | — |
| D-38 `recall → revoke` row | carried, listed for overrule; read in R04.c2 | — |
| v14 §8.4 hot files | carried as §1.4.9 | — |
| v14 §8.6 design calls (J-held) | carried to §7 | they survive the ladder |
| v14 §8.6 content values | drafted per track | Opus Decision 6 |
| v14 §9 defaults in force | carried by reference at `81e389745` | — |
| ED-IN-0408's three switches "shipped off" | built on (R01.motion) | Opus Decision 6; RULED 2026-12-14 |
| R-05.b "a row leaves only by a ruling" | carried; `ED-IN-0409` (5) read as that ruling for a row still not executing at S-R05's close `[ASSUMPTION; Jordan to correct]` | §7 |

---

## 2. The verb ledger

All 72 rows of `engine/season/verb_table.yaml` (names read from the file). State is `trace_verbs.md`'s (seed 0, two seasons, at `454f262b2`): formed / attempted / executed. **Deletion test, for every row not LIVE:** S-R05's closer reads each row at 4 seasons × seeds 0, 1, 2; a row executed at 0 seeds in 2 of 3 is deleted in S-R05's closing deletion group (`ED-IN-0409` (5) as the R-05.b ruling), unless §7 holds its design for Jordan. A LIVE row that reads 0 at a close is reported by that closer and owned by the track that last touched it.

**LIVE (29), kept on; the flag names the track that changes it:** `argue`, `challenge` (its answer `accept`: R04.c5), `commit`, `comply` (B43.11 writ row: S-R08), `conceal`, `confer`, `conspire`, `convene`, `covenant` (in-force reading B28.09: R04.c3), `create_record`, `declare` (cells B45.01: S-R06), `establish`, `evade / defy` (one answer per writ: S-R08), `examine`, `forge`, `interview`, `issue`, `lie`, `march` (cells: S-R06), `move` (2 of 82 execute: R04.c6 reading), `oblige` (48% of acts: S-R08 narrows it), `petition` (its consumer `carry`: R04.c3), `reconstruct`, `release`, `surveil` (1 of 8: R04.c7), `survey`, `tell`, `train` (B22.13: R04.c1), `utter`.

| verb | today | starts in | positions |
|---|---|---|---|
| `accept` | formed 1, attempted 0 | R04.c5 | S-R04.c5.01 (its price paid); S-R08.03's `challenge → accept` row |
| `arrest` | unformed | R04.c3 | S-R04.c3.02 (warrant row); B51.21; B37.11, .12 |
| `assign_troops` | unformed, withheld | R04.c4 | B22.26, .27 |
| `build` | formed 1 | R04.c6 | S-R08.03's `works` row; S-R04.c6.02 |
| `capture` | formed 1 | R04.c5 | B37.14 |
| `carry` | formed 1 | R04.c3 | B28.04 |
| `construe` | formed 1 | R04.c3 | B32.01 to .05, B27.17 (Opus: kept, made live; dated test at S-R04's close) |
| `craft` | unformed, withheld | R04.c6 | B98.35 |
| `destroy_record` | unformed, withheld | R04.c7 | B26.10 |
| `determine` | unformed | R04.c3 | S-R04.c3.01 (a matter docketed for a judge); B32.24; B44.02 reads it (R04.c7) |
| `disband_unit` | unformed, withheld | R04.c4 | B22.26, .27 |
| `discharge_troops` | unformed, withheld | R04.c4 | B22.21, .23 |
| `dispatch` | formed 3 | R04.c2 | S-R04.c2.01 (its occasion) |
| `exchange` | formed 26 | R04.c6 | B28.14 (design first) |
| `fight` | formed 6 | R04.c5 | B28.07; B37.13 (enmity) |
| `forgive` | formed 12 | R04.c3 | B28.05 |
| `form_unit` | unformed, withheld | R04.c4 | B22.26, .27 |
| `found` | formed 1 | R04.c6 | S-R08.03's `works` row; S-R04.c6.02 |
| `give` | formed 2 | R04.c3 | B28.02, .33; B23.17 (a place, R04.c4) |
| `interrogate` | unformed | R04.c7 | B26.01; S-R04.c7.03 (dated test: 0 `detain` custodies at all seeds at S-R04's close → deleted) |
| `knot` | formed 86, offered 0 | R05.thread | B35.30, .28, .24 |
| `marshal` | unformed, withheld | R04.c4 | B22.34; B23.13 |
| `migrate` | attempted 3, executed 0 | R04.c6 | B11F1.08 to .11 |
| `open_case` | attempted 2, refused 2 | R04.c3 | B28.36; B51.20; S-R04.c3.03 (no self-case) |
| `order_unit` | unformed, withheld | R04.c4 | B22.26, .27 |
| `pardon` | formed 8 | R04.c3 | B32.25, .26 (its effect on a computed sentence is held: §7) |
| `raze` | attempted 4, executed 0 | R04.c4 | B22.30, .31 |
| `recruit` | unformed, withheld | R04.c4 | B22.21, .23 |
| `requisition` | formed 10 | S-R08 | B51.17 (`larder` row); B51.18 (R04.c2 reads it) |
| `research` | formed 5 | R04.c7 | B26.12 |
| `restore` | attempted 2, executed 0 | R04.c6 | S-R04.c6.02 (B12c's failed gate has no other successor) |
| `retain` | formed 4 | S-R08 | S-R08.03 row; B45.01 cells (S-R06) |
| `revoke` | attempted 1, refused | R04.c2 | B32.14, .21; S-R04.c2.02 (its authority path); D-38's row |
| `sabotage` | unformed | R01.motion | B51.11; B39.20 |
| `seize` | unformed | R04.c7 | B26.11 (papers); B23.04 (`seize_place`, R04.c4) |
| `speak` | unformed | R04.c3 | S-R04.c3.01; B28.34, .35 |
| `succeed` | unformed | R04.c2 | deaths (R04.c2d: B37.10); B32.14 |
| `surrender` | unformed, withheld | R04.c4 | B22.34; B23.14 |
| `tend` | formed 1 | R04.c5 | B37p.04; S-R08.03 row |
| `thread_read` | formed 4 | R05.thread | B35.07, .17; B36.10 |
| `tie` | attempted 13, executed 0 | R05.del | S-R05.05 (revert B25.19, .20, .28 under P8, Opus D3 (e)); then the deletion test |
| `transfer` | attempted 1, refused | R04.c6 | B11F1.09 |
| `work` | formed 1 | R04.c6 | S-R08.03's `works` row; S-R04.c6.02 |

`withheld_verbs` (`engine/season/data/fixtures.py`) is emptied by R04.c4 and R04.c6's positions above, then deleted by S-R05 (Opus Decision 3).

---

## 3. Trunk T0: a base that reads true (the only serial item)

**Outcome.** Nothing new happens in the realm. The tree is green, the id blocks exist, the shipped pins are watched again, and the L and D tables are recorded as the base every close quotes its delta against.
**Falsifier (FIRES).** No red but the named clause of `test_cr17_odds_weighting.py` (carried to S-R08, R1); `register --check` R0 = 0, CITATIONS = 0; the L and D tables at 4 seasons × seeds 0, 1, 2 printed by one command (T0.02); `-m shipped_pin` runs in CI.
**One track, `T0`.** Lane IN (tests: `in_season`, `sc_season`, `fa_season`, `mass_battle`, `mb_season`). Write set: the files in the table. Hot keys: `hole_register.yaml` (renumber and trim), `references/id_reservations.yaml` (blocks), CI workflow. Hash: MOVER (fields: the contact table; record: field goldens and the 13 shipped pins). Merge position: first. Closer: itself.
**Pin boundary.** Field goldens, `mb_contact.json`, `duel_grid.json`, and the stored realm pins (re-recorded once, then re-selected in CI).

| handle | one line | owner file | source pointer |
|---|---|---|---|
| B52.01 | finish the `shipped_pin` marker: every realm literal reads `_realm_goldens.py` or becomes a control | `engine/season/tests/_realm_goldens.py`, `conftest.py` | `decisions.md` D1 item 1 |
| B52.02 | the hole register: B25's H-943 to H-946 become H-952 to H-955; the nine citation findings fixed; **and the id blocks below written into `references/id_reservations.yaml`** (a new `track_blocks:` map plus each lane's `next_free` bumped past its blocks), landed on `main` before any track cites a number | `engine/season/hole_register.yaml`, `references/id_reservations.yaml` | D1 item 2; §1.4.5 |
| B52.03 | `test_cr27_lie`: the hearer is one the teller has seen since he moved (the shipped rule) | `engine/season/tests/test_cr27_lie.py` | D1 item 3 |
| B52.04 | `test_cr37_deposition`: bisect; a rate over draws, or revert the mover (P8) | `engine/season/tests/test_cr37_deposition.py` | D1 item 4 |
| B52.05 | the contact table re-measured and exported; `export_mb_contact.py --check` added to CI (held back loudly if CODEOWNERS gates CI) | `tools/calibrate_mb_contact.py`, `references/mb_contact/` | D1 item 5 |
| B19.71 | the duel table re-measured on the current duel engine: **merged into B52.05**, one measure, one export | `references/mb_contact/duel_grid.json` | `v14:valoria_master_workplan_v12_part27_cont.md#B19.71` |
| B52.06 | field goldens: bisect the mover (likely B20's `ee146e678`), confirm declared, re-record | `tools/ci_golden_modes_check.py` | D1 item 6 |
| T0.01 | CI re-selects the 13 `shipped_pin` tests (amended P15) | `.github/workflows/valoria-ci.yml` | §1.3 |
| T0.02 | the L and D tables as one reading over `arc.read_arcs`, `storybar.read` and the chooser's `watch` hook (Fable's scratch `legib.py`, landed so nine closers can re-run it) `[ASSUMPTION: its home is `arc.py`]` | `engine/season/harness/arc.py` | `fable_rewrite.md` §C |
| T0.03 | register trim: 32 STALE-ROW, 9 SUPERSEDED, 5 IRRELEVANT rows and uncited SETTLED rows deleted; from now a closing commit deletes the row it closes. Absorbs B44.08, B47.01, B45.03 (register rows) | `engine/season/hole_register.yaml` | D10; `v14:valoria_master_workplan_v13_part4.md#B44.08`, `v13_part1.md#B47.01`, `v13_part5.md#B45.03` |
| B52.99 | T0's close: the union of its lanes, once; not a separate commit | — | D1 item 8 |

**B52.02's id blocks** (ED blocks of ten from each lane's `next_free` read 2026-12-14, after `ED-IN-0411`; hole-register blocks of twenty from H-1101, above the highest id any plan file cites, H-1030):

| track | lane | ED block | hole block | | track | lane | ED block | hole block |
|---|---|---|---|---|---|---|---|---|
| T0 | IN | IN-0412..0421 | H-1101..1120 | | R04.c4w | FA | FA-0070..0079 | H-1301..1320 |
| R01.readers | WR | WR-0026..0035 | H-1121..1140 | | R04.c5 | PC | PC-0074..0083 | H-1321..1340 |
| R01.motion | WR | WR-0036..0045 | H-1141..1160 | | R04.c6 | SE | SE-0066..0075 | H-1341..1360 |
| R02.ch | IN | IN-0422..0431 | H-1161..1180 | | R04.c7 | FI | FI-0016..0025 | H-1361..1380 |
| R03.in | IN | IN-0432..0441 | H-1181..1200 | | R05.thread | WR | WR-0046..0055 | H-1381..1400 |
| R04.c1 | GO | GO-0011..0020 | H-1201..1220 | | R05.del | IN | IN-0452..0461 | H-1401..1420 |
| R04.c1g | GO | GO-0021..0030 | none (other repository) | | R06.ch | IN | IN-0462..0471 | H-1421..1440 |
| R04.c2 | FA | FA-0060..0069 | H-1221..1240 | | R07.ch | IN | IN-0472..0481 | H-1441..1460 |
| R04.c2d | IN | IN-0442..0451 | H-1241..1260 | | R07.fi | FI | FI-0026..0035 | H-1461..1480 |
| R04.c3 | SC | SC-0057..0066 | H-1261..1280 | | R08.in | IN | IN-0482..0491, FA-0059 | H-1481..1500 |
| R04.c4 | MB | MB-0105..0114 | H-1281..1300 | | R09.engine | IN | IN-0492..0501 | H-1501..1520 |
| R09.mb | MB | MB-0115..0124 | H-1521..1540 | | R09.kernel | GO | GO-0031..0040 | none |

`next_free` after B52.02: IN 502, WR 56, GO 41, FA 80, SC 67, MB 125, PC 84, SE 76, FI 36; hole register H-1541. `ED-GO-0010` (`godot_decision.md` §8) is written by step 0 if not already. Opus's lane rows land in these blocks: the writ row `ED-FA-0059` (R08.in), the warrant row `ED-SC-0057` (R04.c3), construe/interrogate `ED-FI-0016` (R04.c7).

---

## 4. The nine slices

Each card: the requirement (its `statement:` in `requirements.yaml`), its row today, its outcome, realm falsifiers, conjuncts, **also moves**, tracks, pin boundary, positions. Every track opens on `main`'s tip on day one; merges follow §1.4.3. **Owner paths are under `engine/season/` unless they start with another root.** Seeds are 0, 1, 2 throughout; "2 of 3" means at least two of them.

### S-R01. Decisions must propagate

**Row today:** met (R-01.a, .b, .c `yes`, on November trees). **Outcome:** the log reads as an account (each act says what it was about; a chronicle starts from a close; a person has a journal; stories are counted), and the world moves when nobody acts: wrongs and hunger become petitions, a gathering and defiance; an era turns; a strand concludes.
**Realm falsifiers.** (1) B36.14's planted stories above 0 and the edge null 0 (control: B36.01's edge-null arm); a `chronicle --pick close` line names a subject for every act. (2) At 4 seasons: strands concluded above 0 (0 today); the world-antecedent share of acts (L1) above T0's in 3 of 3; one chain where a hunger season precedes a gathering (control: the `dearth` row off). (3) R-01.a, .b, .c re-run by their `argv`s.
**Also moves:** R-04.c1 (the chronicle half: B36.06 here; R04.c1's closer reads it); R-02 (B36.16's fourth link); R-05.c (B38.71); R-05 (`sabotage`).
**Tracks.**
- `R01.readers` · WR · write set `harness/storybar.py`, `chronicle.py`, `aperture.py` (B36.17), `arms.py`, `arc.py` (after T0.02), `queries/person_q.py::journal` · hot keys none · EQUAL · merge any.
- `R01.motion` · WR · write set `arrangements.yaml`, `data/arrangements.py`, `harness/strife.py`, `harness/strife_data.py`, `harness/strife_moves.yaml`, `harness/loops.py`, `seam/wrappers/sigma.py::STRIFE`, `data/goals.py`, `queries/faction_q.py` · hot keys: its own `Fixtures` fields (strife, strands, cohorts, `grievance_fades`); `world_q.py` named terms appended (era, strand, `lawful`, `aggrieved_at`); `person_q.py` (`aggrieved_toward`, `era_known`, `_deed_grievance`); `rosters.yaml` `event_reach`, `cohort_moves`, `tables.clocks.turmoil.feeders`, era rows, new `occasion_answers` rows; `verb_table.yaml` rows `riot` (new), `sabotage` · MOVER (behaviour) · merge any; closer.
**Pin boundary:** stored realm pins for `R01.motion`'s movers.

| handle | one line | owner | source pointer |
|---|---|---|---|
| B36.01, .03, .05, .06, .11 | the story bar's forcing arms and edge null; the chronicle prints why, what each act was about, starts from a close, takes a focalizer; situations; the turn | `harness/storybar.py`, `chronicle.py` | `v14:valoria_master_workplan_v12_part39.md#B36.01` (and #B36.03, #B36.05, #B36.06, #B36.11) |
| B36.04, .16 | closes by act and by clock; the arc reader's entry, which reads the fourth link (a later act of a person citing his own arc act) | `harness/arc.py` | `v14:valoria_master_workplan_v12_part39.md#B36.04`, `#B36.16` |
| B36.08 | the focalized journal, `journal(p, since)` | `queries/person_q.py` | `v14:valoria_master_workplan_v12_part39.md#B36.08` |
| B36.14, .15 | the story count (shapes, first table, plants) and its switches and seat reading | `harness/storybar.py` | `v14:valoria_master_workplan_v12_part39.md#B36.14`, `#B36.15` |
| B36.17 | `foreign_kinds` printed where `unrowed_acts` is (so S-R05.03 keeps `foreign_kinds`) | `harness/aperture.py` | `v14:valoria_master_workplan_v12_part39.md#B36.17` |
| B38.12 | the chronicle and census read the closed door (moved here from the door chain: it edits `storybar.py`) | `harness/storybar.py`, `chronicle.py` | `v14:valoria_master_workplan_v12_part40.md#B38.12` |
| B38.71 | the cascade census (R-05.c's reader) | `harness/storybar.py` | `v14:valoria_master_workplan_v12_part41.md#B38.71` |
| B51.13, .14 | the balance instrument (`arms.py`, any dial set, four arms); the threads reader `arc.py --threads` | `harness/arms.py`, `arc.py` | `v14:valoria_master_workplan_v14_part4.md#B51.13`, `#B51.14` |
| B36.02 | the strand shape line and routes taken | `harness/strife.py` | `v14:valoria_master_workplan_v12_part39.md#B36.02` |
| B51.51, .52 | design first: what channel 6 reads under era, regime and strife; the Records that change availability | proposal file only | `v14:valoria_master_workplan_v14_part4.md#B51.51`, `#B51.52` |
| B51.01, .02, .04, .05, .06, .07, .08, .10, .11, .12, .15, .16 | the constitution in force; unlawful acts not offered; a person's own grievance as trigger; strands lapse; the court reads the era; the dose reading; grievance fades; lowest body band; the gathering (one Layer-1 exception); the reach row; the holder's `defiance` occasion; neutral `turmoil` feeders. **Built on** (ED-IN-0408's switches; Opus D6), drafted values `[ASSUMPTION; Jordan to correct]` | `arrangements.yaml`, `queries/world_q.py`, `person_q.py`, `rosters.yaml`, `data/fixtures.py`, `seam/wrappers/sigma.py` | `v14:valoria_master_workplan_v14_part4.md#B51.01` … `#B51.16` |
| B38.04, .05 | everyone under a held seat knows who holds it; a change of holder reaches everyone the Event reaches | `boot/realm.py`, `epistemic.py`, `loop/witness.py` | `v14:valoria_master_workplan_v12_part40.md#B38.04`, `#B38.05` |
| B38.51, .82, .83, .84, .88 | the `riot` row designed then built; the common people's heavy moves as a roster, formed, and the restriction switched on | `verb_table.yaml`, `rosters.yaml`, `decision/options.py` (after S-R08) | `v14:valoria_master_workplan_v12_part40.md#B38.51`; `v14:valoria_master_workplan_v12_part41_cont.md#B38.82` … `#B38.88` |
| B38.57 to .64 | the era and its turn rule; what a person believes it to be; named conditions; a strand concludes on its closing move's degree; a vacant head seat is a mandatory question (switch on); strands about subjects; the bounded link rule on; a strand's state | `queries/world_q.py`, `person_q.py`, `rosters.yaml`, `data/fixtures.py` | `v14:valoria_master_workplan_v12_part41.md#B38.57` … `#B38.64` |
| B98.24, .42, .77 | endings reached by a draw; the Church Influence bands and the untested triggers (each on its own rule); the vacant head seat's question flipped with B38.61 | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44_cont.md#B98.24`, `#B98.42`; `v14:valoria_master_workplan_v12_part44_cont2.md#B98.77` |
| B21s.01 to .04 | a natural shock bites; a religious sanction through a church seat; the starving town is asked about its governor (`person_q.stability` fed); the strife instrument reads the kinds the game emits | `queries/world_q.py`, `harness/strife_moves.yaml` | `v14:valoria_master_workplan_v12_part35_cont.md#B21s.01` … `#B21s.04` |
| B11F2.02, .03, .05 to .11 | an office's reach; plot points measured; the loops as rows; the strife guard; the unaware's field and its salience, office influence, the field route under a fixed rule, a choice bias toward what is at stake — each shipped on or deleted at the close (§1.2 pt 1) | `queries/faction_q.py`, `world_q.py`, `harness/strife.py`, `loops.py`, `rosters.yaml` | `v14:valoria_master_workplan_v12_part32_cont.md#B11F2.02` … `#B11F2.11` |
| B39.20 | a burned granary: `sabotage` of a store | `verb_table.yaml` (`sabotage`), `loop/effects_economy.py` | `v14:valoria_master_workplan_v12_part42_cont.md#B39.20` |
| B47.08 | a tension's goal rows belong to the world that drew them | `data/goals.py`, `boot/realm.py` | `v14:valoria_master_workplan_v13_part1.md#B47.08` |

### S-R02. Decisions affect subsequent decisions

**Row today:** met (R-02.a, .b `yes`). **Outcome:** what was done to a person weighs on his later choices: scars, danger and aims enter the choice, a refused answer is remembered, and a person continues his own line.
**Realm falsifiers.** The D table's "memory read by a later choice": the share of first picks whose largest term is scar, risk or aim above 0 (0 today) in 2 of 3, with `scar_season_cap` bounding the outflow (control: each setting at its control value); "a person continues his own line" above T0's (2.6% at seed 0) in 2 of 3; R-02.a, .b re-run.
**Also moves:** R-06 (aims), R-07 (refusal memory).
**Track.** `R02.ch` · IN (tests `ch_season`, `in_season`) · write set: the named settings, the carriers H-456 and H-317 name `[ENTRY: by symbol at the open]` · hot keys: `Fixtures` fields `scar_weight_shift`, `scar_season_cap`, `confliction_weight`, `risk_gain`, `risk_unknown_chance`, `aim_gain`; any `decision/choose.py` term after S-R08 merges · MOVER (behaviour) · merge after S-R08; closer.
**Pin boundary:** stored realm pins for these flips.

| handle | one line | owner | source pointer |
|---|---|---|---|
| B98.08 | the scar's three live arms ship on, `scar_weight_shift` with them, bounded by `scar_season_cap`; `confliction_weight` joins (Opus D2, D3) | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44.md#B98.08` |
| B98.15 | what an act risks enters the choice: `risk_gain`, `risk_unknown_chance` | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44.md#B98.15` |
| S-R02.01 | `aim_gain` ships on with a realm line (H-477; no v14 position owned it) | `data/fixtures.py` | `analysis_fable.md` §2 (decision layer row) |
| S-R02.02 | H-456, refusal memory, gains its carrier (Opus D9) | `[ENTRY]` | `decisions.md` D9 |
| S-R02.03 | H-317, a finding's question lapses, gains its carrier (Opus D9) | `[ENTRY]` | `decisions.md` D9 |

### S-R03. Seasons tick scene by scene

**Row today:** met (R-03.a, .b, .c `yes`). **Outcome:** a season's five scenes go to what matters: where nothing on a slate has worth the lap does not pick by how many copies of a verb exist; a lost duty is not retried; what is overdue fires.
**Realm falsifiers.** On slates whose top score is at or below 0.04, the share of picks taken by the most-copied verb falls below the parent sha's in 2 of 3 (the chooser's `watch` hook; control: parent sha); repeated `oblige` acts on one opportunity 0 (40 of 257 today, seed 0, season 0); B36.09's overdue dues fire above 0 (control: parent); R-03.a, .b, .c re-run.
**Also moves:** R-08 (the draw), R-04 (every slate).
**Track.** `R03.in` · IN (tests `in_season`, `sc_season`) · write set `loop/deliberate.py`, `loop/calendar.py`, `loop/driver.py` (the refusal record) · hot keys `verb_table.yaml` row `oblige` key `emits_on_refusal` only; `Fixtures` `scene_budget`, `scenes_per_lap`; `decision/choose.py` (the draw) after S-R08 merges · MOVER (behaviour) · merge after S-R08; closer.
**Pin boundary:** stored realm pins for its movers.

| handle | one line | owner | source pointer |
|---|---|---|---|
| S-R03.01 | DESIGN FIRST (`opus`, `ners` critic), then build: what the lap draws over when no candidate has worth (verbs or instances; RC6), and whether `scene_budget` 5 and `scenes_per_lap` 1 stand; what the ladder cannot settle goes to §7 | `loop/deliberate.py`, `decision/choose.py` | `analysis_fable.md` §1 row 6, RC6 |
| S-R03.02 | `duty.refused` leaves `oblige`'s `emits_on_refusal`; a refusal is recorded as realised | `verb_table.yaml`, `loop/driver.py` | `analysis_fable.md` §3 issue 4 |
| S-R03.03 | H-952 (B25's retry finding) gains its carrier (Opus D9) | `[ENTRY]` | `decisions.md` D9 |
| B36.09 | CALENDAR fires what is due, not only what is due today | `loop/calendar.py` | `v14:valoria_master_workplan_v12_part39.md#B36.09` |

### S-R04. Strategic and management actions at differing scales

**Row today:** partial (R-04.b, .c3 `yes`; R-04.a, .c2 `no`; R-04.c1, .c4 to .c7 `unread`). **Outcome:** each scale runs in a seeded realm: a player at a seat changes others' later seasons and can read how; a holder dies and an heir claims; a wrong becomes a case a judge rules on; lords raise armies, a war is fought and the beaten side leaves; a challenged man fights and the wounded mend; grain moves to a short town or people thin; an inquiry ends.
**R-04.a, a bar across the tracks:** every seat-gated remit verb (`requisition`, `issue`, `open_case`, `determine`, `convene`, `dispatch`, `confer`, `establish`, `revoke`) executed via a seat at `aperture 2 --seeds 0 1 2`; flipped by S-R04's closer.
**Also moves:** R-07.c (R04.c4's field; S-R07 reads it); R-05 (most rows of §2); R-01 (deaths, verdicts and fields are the closes the L4 row counts).
**Closer:** the last of the ten tracks to merge. **Pin boundary:** stored realm pins for every track's declared movers; the field goldens if R04.c4 moves them.

**Tracks** (write sets are disjoint files except the shared keys of §1.4.9 and the harness rows noted there):

| track | lane · tests | write set (main files) | hash | merge |
|---|---|---|---|---|
| `R04.c1` seat | GO · `engine`, `in_season` | `manifest/`, `gaps.py`, `harness/play_surface.py`, `harness/port_oracle.py` (new), `tools/export_oracle_pins.py` (new), `tools/export_names.py`, `references/names_index.yaml`, `decision/questions.py`, `decision/sheet.py`, `harness/corpus_run.py`; `chronicle.py`, `arc.py` after R01.readers | EQUAL (B41 half), MOVER (B38.74, B22.13) | B41's contract half and GO.07 from T0's close; B38.74 to .77 after S-R01's close |
| `R04.c1g` client | GO · `valoria-game` CI | `valoria-game` `game/` | n/a | after GO.02 and B41.13's contract freeze |
| `R04.c2` governance | FA · `fa_season` | `offices.yaml`, `state/gate.py`, `effects_governance.py` (revoke, dispatch), `state/world.py` (estate) | MOVER | any |
| `R04.c2d` deaths | IN · `in_season`, `wr_season` | `modules/bodies/` (new), `npcs.yaml`, `loop/matter.py` (spell), `boot/realm.py` (ages); `aperture.py` after R01.readers | MOVER (encoding: ages) | any |
| `R04.c3` courts | SC · `social_contest`, `sc_season` | `loop/effects_information.py` (proceedings), `instruments.yaml` (new), `data/instruments.py` (new), `data/files.py`, `data/verbs.py`; `chronicle.py::case_thread` after R01.readers | MOVER | any |
| `R04.c4` armies | MB · `mass_battle`, `mb_season` | `loop/effects_army.py`, `effects_combat.py` (field), `seam/wrappers/mass_battle.py`, `harness/military_menu.py`, `harness/army_presets.py` (not `modules/mass_battle/`: R09.mb's) | MOVER | any; before S-R07's close |
| `R04.c4w` war and land | FA · `fa_season`, `mb_season` | `seam/ladder.py`; `queries/world_q.py` (`places_occupied`, `field_defender`, `fronts`, `rungs_held`, appended); `state/gate.py::REVOCATION_RULES` (shared file with c2, c3: distinct keys); `effects_combat.py::_eff_march` (shared with c4, c5: distinct functions) | MOVER | after R04.c2, and after R04.c4 for the `marshal`, `surrender` rows |
| `R04.c5` duel | PC · `combat`, `pc_season` | `loop/encounter.py`, `seam/wrappers/combat.py`, `modules/combat/` | MOVER | after S-R08 (`choose.py`) |
| `R04.c6` settlements | SE · `se_season` | `loop/effects_migration.py`, `effects_economy.py`, `effects_founding.py`, `venues.yaml`, `cohorts.yaml`, `loop/witness.py` (stock reach), `data/requires.py` | MOVER | any |
| `R04.c7` inquiry | FI · `fi_season` | `harness/scenarios.py`, inquiry sites in `loop/resolve.py` | MOVER | any |

**Realm falsifiers, by track** (each with its control; FIRES unless marked):
- **c1:** two pick policies at one seat: others' acts differ in a later season in 2 of 3 (control: the same policy twice, 0); the seat's journal names a subject on every line; the recap lists a strand he moved; GO.07's scripted client over the pipe gives the same realm hash as in-process `take_ranked` at seeds 0 to 2 (control: another policy differs); R-04.c1's `argv` with its sheet and `train` halves.
- **c2, c2d:** `person.died` above 0 at 4 seasons (control `illness_rate` 0); `succession.claimed` above 0 after a holder's death; `dispatch` and `revoke` executed via a seat; `governance_spine play 0 8 --world realm` closed at seeds 0 to 2 (R-04.c2).
- **c3:** `petition.carried`, `case.opened`, `matter.determined` above 0 in 2 of 3; one chain crosses person, office and verdict (control: parent sha); `open_case`, `determine` via a seat; R-04.c3's `argv`.
- **c4, c4w:** at 4 seasons, `war.declared` and `field.won + field.lost` above 0 in 2 of 3; one defender re-homes after a won field; R-04.c4's `argv` (after S-R04.c4.03).
- **c5:** `accept` then a duel ending in a wound or a yielding in 2 of 3; `fight` executed above 0; wounded persons fewer at season 2 than at season 1 with `body_mend` on (control off); R-04.c5 (i) to (iii).
- **c6:** `transfer.made` above 0; hunger deaths above 0 with `famine_loss` on (control off); `found`, `build`, `work` executed above 0 in 2 of 3; R-04.c6's `valley` `argv`.
- **c7:** R-04.c7's two test files (HAND; the conjunct is written that way); `research` and `destroy_record` executed above 0; the Overwhelming band's writes differ from Success's.

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| B41.02 to .05, .07, .11 to .13 | the contract half: one provider list and typed refusals; the public canonical encoder; the offer digest per deliberation; the `surface` block; display words for every verb and Event kind; no module reads the environment; the contract freeze row (`GO.06`) | c1 | `manifest/`, `gaps.py`, `state/world.py`, `harness/play_surface.py`, `harness/port_oracle.py`, `tools/export_names.py` | `v14:valoria_master_workplan_v12_part29.md#B41.02` … `_part29_cont.md#B41.13` |
| GO.07 | the loop's entry point: JSON lines on stdio (one `Situation`/`Offer` out, one pick in), on `play_surface.dispatching_chooser` and B41.04's encoder | c1 | `harness/play_surface.py` | `godot_decision.md` §7 step 7 |
| S-R04.c1.01 | the seat-impact reading: two policies at one seat, others' later acts compared (composed on `storybar`'s `--remove` reading; no new instrument file) | c1 | `harness/play_surface.py` | `fable_rewrite.md` §D, §G slice 7 |
| S-R04.c1.02 | B34's two unmet gate arms `[ENTRY: read from B34's close body]` | c1 | `harness/play_surface.py` | `fable_rewrite.md` §G slice 7 |
| B38.74 to .77 | the `View` carries what the surfaces read; the era marker, stories, portents, recap; the names table and the chronicle's era; the end reveal | c1 | `decision/questions.py`, `decision/sheet.py`, `chronicle.py`, `play_surface.py` | `v14:valoria_master_workplan_v12_part41_cont.md#B38.74` … `#B38.77` |
| B39.11 to .14 | the case runner and its player proxy; a case as a delta on the realm; NPC-088's and seven cases' beats (content drafted) | c1 | `harness/corpus_run.py`, `arc.py`, `cases/` | `v14:valoria_master_workplan_v12_part42.md#B39.11` … `#B39.14` |
| B98.32, B22.13 | `management_orders` drafted and on; `train` is a lesson that may or may not take | c1 | `data/fixtures.py`; `verb_table.yaml` (`train`) | `v14:valoria_master_workplan_v12_part44_cont.md#B98.32`; `v14:valoria_master_workplan_v12_part33.md#B22.13` |
| GO.08 | the Godot seat: scenes render `Situation`, `Offer`, journal, recap; the pick goes through the pipe; view only; Jordan plays one season | c1g | `valoria-game` | `godot_decision.md` §7 step 8 |
| B43.04, B51.18 | which governance acts a seat-holder's scenes reach (read on S-R08's tree); whether MATTER's stock report reaches the rulers who levy | c2 | readings | `v14:valoria_master_workplan_v13_part3.md#B43.04`; `v14:valoria_master_workplan_v14_part4.md#B51.18` |
| S-R04.c2.01 | `dispatch`'s occasion: a new `occasion_answers` row and its producer | c2 | `rosters.yaml`, `queries/world_q.py` | `fable_rewrite.md` §F add (3) |
| S-R04.c2.02 | `revoke`'s authority path: read why 4 of 4 are refused (`revoke.unauthorized`), then one edit at the owner, composing B32.14, B32.21 and D-38's row | c2 | `state/gate.py` | `fable_rewrite.md` §B; v14 §8.5 |
| B32.07, .14, .21, B98.60 | standing passes down the seat at a discount (flipped on); `succeed` and `revoke` read the room; the head of a faction may strip an officer | c2 | `queries/person_q.py`, `world_q.py`, `offices.yaml`, `state/gate.py` | `v14:valoria_master_workplan_v12_part34.md#B32.07`, `#B32.14`, `#B32.21`; `v14:valoria_master_workplan_v12_part44_cont.md#B98.60` |
| B37p.03, B28.03 | an estate passes by its heir's claim; an order is obeyed, botched, evaded or defied by a draw | c2 | `state/world.py`; `rosters.yaml` | `v14:valoria_master_workplan_v12_part34_cont.md#B37p.03`; `v14:valoria_master_workplan_v12_part35.md#B28.03` |
| S-R04.c2.03, B44.R2 | DESIGN FIRST: a route to GD-1's ending (default by architecture: a territory's holder is derived from who holds its settlements; no new verb; H-176); then a life won or lost and a realm ending read at the narrative horizon | c2 | proposal, then `queries/faction_q.py` read-only | `fable_rewrite.md` §F add (2); `v14:valoria_master_workplan_v13_part4.md#B44.R2` |
| B37.01 to .06, .08 to .10, .16, .17, .19 | spells, illness, mortal terms, the death census, ages authored and drafted (46), natural death live, where seat-holders live, the four owed gate readings; mortality drafted `[ASSUMPTION; Jordan to correct]`; B37.10's gate reads deaths above 0, not "if any" | c2d | `modules/bodies/`, `npcs.yaml`, `loop/matter.py`, `boot/realm.py`, `data/fixtures.py` | `v14:valoria_master_workplan_v12_part32.md#B37.01` … `#B37.19` |
| S-R04.c3.01 | DESIGN FIRST then build: a seeded season dockets a matter for a judge who may decide it (H-944's second row); gate `determine` formed above 0 at one seed or more; B27.13, .18, .26, .28, .29, .33, .34 and B33.51 read it | c3 | `loop/matter.py`, `queries/world_q.py` | `decisions.md` D3 |
| S-R04.c3.02 | the warrant row keyed on the accused, appended to `verb_table.yaml` (H-951 (a), H-945); arrest gives custody (H-80) | c3 | `verb_table.yaml` | D3 |
| S-R04.c3.03, .04 | no man opens a case on himself; a confession: no `proposition.believed` with nobody present, weight not rounded up, the case file records its accuser | c3 | `decision/options.py` (formation), `effects_information.py` | D3 (c), H-945 |
| S-R04.c3.05 | SC orphans H-136, H-270, H-284, H-285, H-310 homed (a confession reads the confessor's own claim of his deed) | c3 | `[ENTRY]` | D10 |
| B27.13, .17, .18, .26, .28, .29, .32, .33, .34; B33.51 | appeal on new grounds; a construal against the terms loses; a crossing raises a judge's question; a sentence's `oblige` consequences; a proceeding's writes bounded and fading; a failed impeachment's cost; the warrant occasion; a witness's case rests on his testimony; the record links verdict to crime; standing, legitimacy and strife bounded (the `fold_*` readers) | c3 | `effects_information.py`, `queries/person_q.py`, `loop/witness.py` | `v14:valoria_master_workplan_v12_part31.md#B27.13` … `_part31_cont.md#B27.34`; `v14:valoria_master_workplan_v12_part38_cont.md#B33.51` |
| B28.02, .04, .05, .09, .31, .33 to .36 | a document reaches its addressee; a petition is carried by a draw; forgiveness drawn; a covenant in force; the `covenant`/`determine` reading; a citation served by `give`; the persuasion terms designed then on; `open_case` against effort acts | c3 | `rosters.yaml`, `arrangements.yaml`, `data/verbs.py`, `decision/options.py` (after S-R08) | `v14:valoria_master_workplan_v12_part35.md#B28.02` … `_part35_cont.md#B28.36` |
| B45.04 | J-10 (do `commit`, `forgive`, `give`, `challenge`, `covenant` roll?): answered by the ladder first (step 1: `ED-IN-0379` rules a brute verb does not roll); raised only if it survives; B28's draws on brute verbs follow the answer | c3 | ledger | `v14:valoria_master_workplan_v13_part5.md#B45.04` |
| B50.01 to .03 | the licence's mint route designed, the council's count reaching the owner, read in computed play | c3 | `effects_information.py`, `world_q.py` | `v14:valoria_master_workplan_v14_part3.md#B50.01` … `#B50.03` |
| B51.20, .21, B37.11, .12 | a computed `open_case` naming a person; the `arrest.made` reach row; one roster of who guards a place; the `detention` basis | c3 | `rosters.yaml`, `world_q.py`, `state/gate.py` (after c2) | `v14:valoria_master_workplan_v14_part4.md#B51.20`, `#B51.21`; `v14:valoria_master_workplan_v12_part32.md#B37.11`, `#B37.12` |
| B32.01 to .05, .24 to .26 | the instruments registry, its forms and readers; `issue` and `covenant` may name a form (makes `construe` live: Opus D3); `determine` forms only on a party before the bench; `pardon` formed on a restrained person and drawn | c3 | `instruments.yaml` (new), `data/instruments.py` (new), `data/verbs.py`, `effects_governance.py::pardon` | `v14:valoria_master_workplan_v12_part34.md#B32.01` … `_part34_cont.md#B32.26` |
| B36.07 | the case thread | c3 | `harness/chronicle.py` | `v14:valoria_master_workplan_v12_part39.md#B36.07` |
| B98.02, .58, .93 | `stakes_ob`'s first values; six social obstacle steps leave 0; `sworn_bond` binds the judge | c3 | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44.md#B98.02`; `v14:valoria_master_workplan_v12_part44_cont.md#B98.58`; `v14:valoria_master_workplan_v12_part44_cont2.md#B98.93` |
| B22.01 to .05, .11, .12, .14 to .37 (less .13) | armies: losses by kind, stamina, sieges and `besiege`, cohorts under arms, an army abroad eats, training sites, doctrine, the levy and organising verbs leave `withheld_verbs`, `march` on a field and who defends, `raze`, armies mustered at build, `marshal` and `surrender` released, the levy sizes a field, a marcher weighs his believed chance; **the retreat built in B22.29** (R3) | c4 | `effects_army.py`, `seam/wrappers/mass_battle.py`, `verb_table.yaml` (army rows), `data/fixtures.py` | `v14:valoria_master_workplan_v12_part33.md#B22.01` … `_part33_cont.md#B22.37` |
| B98.39, .40, .44, .53 to .57; B39.19 | an order obeyed by a draw; contact obeys less; `window_responses` and army recovery drafted and on; fatigue carried; treasury feeding; a leaderless army thins; the military obstacle terms; a besieged town's larder | c4 | `data/fixtures.py`; `effects_economy.py` | `v14:valoria_master_workplan_v12_part44_cont.md#B98.39` … `#B98.57`; `v14:valoria_master_workplan_v12_part42_cont.md#B39.19` |
| S-R04.c4.01 | drafted war content: one landed faction hostile to one reachable neighbour; members resident at the defended settlements `[ASSUMPTION; Jordan to correct]` | c4w | `rosters.yaml` (`factions`), `npcs.yaml` | `01_RECONCILED_PLAN.md` S6; WAR-001, WAR-006 |
| S-R04.c4.02 | the retreat's dated test: no cross-faction defender re-homes after a won field at S-R04's close → `field_aftermath` and `_withdrawal` deleted | c4w | reading | R3 |
| S-R04.c4.03 | R-04.c4's and R-07.c's `argv` read at 4 seasons, 2 of 3 (one season today) `[ASSUMPTION; Jordan to correct]` | c4w | `requirements.yaml` (`argv`, `expects` only) | `fable_rewrite.md` §G rules table |
| B23.02, .04, .08 to .10, .12 to .14, .17; B98.61 | seized places close their seats; `seize_place`; the land a seat may take; which end state passes land; who defends reads leave; the acts that give a march its occasion (on); `marshal` on a front; `surrender` on a besieged place; `give` of a place; a grievance can occasion a march | c4w | `queries/world_q.py`, `state/gate.py`, `data/verbs.py`, `verb_table.yaml` (`seize_place` new), `data/fixtures.py` | `v14:valoria_master_workplan_v12_part37.md#B23.02` … `#B23.17`; `v14:valoria_master_workplan_v12_part44_cont2.md#B98.61` |
| S-R04.c5.01 | `accept` is priced and never paid: pay it at the owner (`choose.py:534-541`), one function | c5 | `decision/choose.py` (after S-R08) | `analysis_fable.md` §3 issue 8 |
| B28.06, .07, .37, .38 | a challenge drawn with its stakes; an accepted challenge spent by its fight; a decided duel settles the dispute; the challenge names its grounds | c5 | `effects_combat.py`, `rosters.yaml` | `v14:valoria_master_workplan_v12_part35.md#B28.06` … `#B28.38` |
| B37.13 to .15, B98.50, .51 | enmity can move a man to kill (floor in B98.50's band, on); getting to a target is a draw and a Failure forms capture; the opener's edge (on) | c5 | `decision/options.py`, `loop/encounter.py`, `seam/wrappers/combat.py` | `v14:valoria_master_workplan_v12_part32.md#B37.13` … `#B37.15`; `v14:valoria_master_workplan_v12_part44_cont.md#B98.50`, `#B98.51` |
| B37p.04, .05 | `tend` heals a share of the headroom; the wounded mend over seasons (`body_mend` on) | c5 | `effects_combat.py`, `loop/matter.py` | `v14:valoria_master_workplan_v12_part34_cont.md#B37p.04`, `#B37p.05` |
| B98.03, .04, .38, B37.18 | `wound_step` read against its range; `body_mark_model` drawn; `CARRY_CLOSE_K` swept; the integrated combat reading | c5 | `data/fixtures.py`, `modules/combat/` | `v14:valoria_master_workplan_v12_part44.md#B98.03`, `#B98.04`; `v14:valoria_master_workplan_v12_part44_cont.md#B98.38`; `v14:valoria_master_workplan_v12_part32.md#B37.18` |
| S-R04.c5.02, .03 | FLEE (Jordan, 2026-12-14: build it): DESIGN FIRST (`opus`, `ners` critic) what flight computes and when; then the build, gated on the design's merge, with its own realm line (a wounded fighter flees above 0) | c5 | proposal; `modules/combat/`, `effects_combat.py` | `01_RECONCILED_PLAN.md` "For Jordan" |
| S-R04.c5.04 | H-350 (PC content) drafted | c5 | `[ENTRY]` | D10 |
| B11F1.01 to .05, .08 to .11 | the Church's buildings; several cohorts a settlement and their rows; the Schoenland heritage; need is an occasion for relief; a computed `transfer` with a real recipient; the stock report reaches siblings; a cohort's death is known | c6 | `rosters.yaml`, `venues.yaml`, `cohorts.yaml`, `loop/matter.py`, `loop/witness.py` | `v14:valoria_master_workplan_v12_part29_cont.md#B11F1.01` … `#B11F1.11` |
| S-R04.c6.01 | one reading of why 80 of 82 `move` attempts and 3 of 3 `migrate` fail, then one edit at the owner | c6 | `effects_migration.py` | `01_RECONCILED_PLAN.md` S7 |
| S-R04.c6.02 | `found`, `build`, `work`, `restore` read above 0 after S-R08.03's rows; one edit at the owner if not (B12c's failed gate has no other successor; H-166) | c6 | `effects_founding.py` | `analysis_fable.md` §3 issue 7 |
| B22.06 to .09 | `move` forms only on places; the journey's Event; one draw by band; a refusal on `with` teaches | c6 | `effects_migration.py`, `data/requires.py`, `verb_table.yaml` (`move`) | `v14:valoria_master_workplan_v12_part33.md#B22.06` … `#B22.09` |
| B12c.10, B28.14 | finding what is hidden (the place half); a negotiated exchange of stores, designed then built (`exchange`) | c6 | `[ENTRY]` | `v14:valoria_master_workplan_v12_part28.md#B12c.10`; `v14:valoria_master_workplan_v12_part35.md#B28.14` |
| B98.23, .25, .27 to .31, .33, .35, .36, .43, .95 | wear drawn; arriving teaches the place; a journey priced by its route; a tension drawn; the year's spell; winter and `famine_loss` drafted and on; hands make the yield and grain spoils; `craft` released; the upkeep question; the Church's buildings wear; the road drawn (dated: once journeys complete) | c6 | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44_cont.md#B98.23` … `_part44_cont2.md#B98.95` |
| B26.01, .06, .10 to .15, .18 | questioning's approach and cost; inquiry rows with no product leave formation; `destroy_record`, `seize` (papers), `research`, `reconstruct`, `examine`, `surveil` built out; a lead is an occasion | c7 | `rosters.yaml`, `verb_table.yaml` (these verbs), `seam/wrappers/sigma.py`, `options.py` (after S-R08) | `v14:valoria_master_workplan_v12_part33_cont.md#B26.01` … `#B26.18` |
| B44.02, .06, .R1; B98.06 | `determine` joins the Cut A verb set; an unopposed inquiry's obstacle designed; H-224's window reading; a witness may connect what he holds | c7 | `harness/scenarios.py`; `data/fixtures.py` | `v14:valoria_master_workplan_v13_part4.md#B44.02`, `#B44.06`, `#B44.R1`; `v14:valoria_master_workplan_v12_part44.md#B98.06` |
| S-R04.c7.01 | the Overwhelming band gets a product or is removed (no reader today) | c7 | `loop/resolve.py` | `01_RECONCILED_PLAN.md` S10 |
| S-R04.c7.02 | FI orphans H-318, H-323, H-324, H-334, H-335, H-336, one DESIGN-FIRST item | c7 | proposal | D10 |
| S-R04.c7.03 | `interrogate`'s dated test (0 `detain` custodies at all seeds at S-R04's close → row deleted) | c7 | reading | D3 |
| S-R04.c7.04 | `surveil`: why 7 of 8 are refused for presence, then one edit at the owner | c7 | `queries/world_q.py` | `analysis_fable.md` §1 fieldwork row |

### S-R05. All verbs must be built out

**Row today:** not met (R-05.a, .b, .c `unread`; v14 §8.5 read 21 / 19 / 21 of 70 built out). **Outcome:** every row of the verb table executes in a seeded realm or is gone; threadwork reaches a season; dead settings, fields and code are deleted with their `FORK:` rows.
**Realm falsifiers.** At S-R05's close, every row of §2 executed in 2 of 3 at 4 seasons, or deleted; R-05.a (`corpus_run --seasons 2`), R-05.b and .c (`aperture 2 --seeds 0 1 2`) re-run. Thread: `thread_read` formed, attempted and executed in 2 of 3 (B35.07's gate); `coherence.changed` above 0 (control: parent sha). The deletion group (S-R05.01 to .04): an encoding mover whose control is tallies equal and the executed-verb list unchanged at seed 0, two seasons.
**Also moves:** R-04 (the deletions shrink every slate); R-06, R-07 (B35.08, .09, .13, .25 make thread claims witnessable).
**Tracks.**
- `R05.del` · IN · `in_season` · write set: the deleted files and fields; `write_matrix.yaml`; `references/ci_checks_registry.yaml`; `references/restructure_ledger.md` (`FORK:` rows); `architecture/meta/04_CODE_ARCHITECTURE.md` (one A-97 node) · hot keys: deleting `Fixtures` fields no other track names; `verb_table.yaml` row deletions at the close only · MOVER (encoding) · **merges its deletion group third (§1.4.3); closes last;** closer.
- `R05.thread` · WR · `threadwork`, `wr_season` · write set `modules/threadwork/` (new: B35.05 moves the oracle there), the thread rows of `verb_table.yaml` and `rosters.yaml`, `Person.coherence`'s one writer · MOVER (encoding and behaviour) · any.
**Pin boundary:** the stored realm pins at the deletion group's merge (encoding) and at the close.

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| S-R05.01 | delete 11 settings: `attribute_level`, `effect_rate_gain` (with `pool.py::rate`), `entrenchment_seasons` (with `person_q.entrenchment`), `nerve_gain`, `competence_gain`, `field_morale_loyalty_gain`, `intent_disclosure`, `rival_gain`, `telling_privacy` (with `Claim.visibility`'s arm and `confidence.broken`), `fault_step`, `record_concluders` | del | `data/fixtures.py` and each carrier | `decisions.md` D2, settings |
| S-R05.02 | delete `Rung.yield`, `Date.fired`, `Act[].returned`, `Proposition.support`, `Act.reads`, the `record.staged` and `tenure.graded` emits; `Rung.dates/sites/records` with an A-97 node citing `ED-IN-0409` (5), listed for overrule; `Act.changes`, `.contests`, `.stratum` only if `04` §B.9 does not list them | del | `state/`, `write_matrix.yaml` | D2, state fields |
| S-R05.03 | delete the dead code D2 lists (`stubwire.py` with `m1_acceptance`'s stub row, `WEIGHT_CLASSES`, `agg_power`, `agg_dr`, `_cell_radius`, `_composed_terms`, `answers_first`, `cited_kinds`, `ending_verdicts`, `adjournments`, `commitment_kept`, `sittings_failed`, `room_as_held`, `witness_regard`, `removal_arm`, `effective_ob`, `BandExtension`, two report functions, `harness/obligee_report.py`, `engine/reference/degree-sweep/`, `tools/definitions_store.py` with `conftest._build_the_layer`), **less `foreign_kinds`** (B36.17 reads it); exact-file `FORK:` rows | del | the files named | D2, code |
| S-R05.04 | the 13 process-only blocking validators read once against their `role:` lines; a dead one deleted with its `FORK:` row (RULED 2026-12-14); the naming, ED-citation, prose-quarantine and freshness gates stay | del | `references/ci_checks_registry.yaml` | D2, validators |
| S-R05.05 | revert B25.19, .20, .28 under P8 (built past a held STOPS IF; `tie_gain` inert); `tie` then faces §2's test | del | the reverted commits | D3 (e) |
| B98.46 | four obstacle steps of the word verbs leave 0, with `distance_step` and `watch_step` as two more rows (D2: kept and on) | del | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44_cont.md#B98.46` |
| S-R05.06 | the closing deletion group: every §2 row failing its test; every setting still at control whose holder is deferred or failed; `withheld_verbs` once empty; `FORK:` rows; `ED-IN-0409` (5) cited as R-05.b's ruling | del | `verb_table.yaml`, `data/fixtures.py` | §1.2 pt 5; D3 |
| B35.01 to .20, .22 to .30 | the thread ground's amounts and a knot's strain designed; a Leap not charged for failing (its risk is §7's); the session dataclasses; the oracle in `modules/threadwork/`; `thread_read` stages 1 and 2; sensitive hearers; witnessing through a knot; the one working host and writer of `Person.coherence`; `weave`, `lock`, `mend`, `ward`; equilibrium by place; every thread row witnessable and celled; recovery; the crossing; resilience; the Warden's season; a played working suspends; strain and rupture; zero coherence; each territory's ground; Askeheim's wound; `knot` designed (B35.30) then given its effect (B35.28); R-05 re-taken (B35.29) | thread | `modules/threadwork/`, `verb_table.yaml` (thread rows), `rosters.yaml` | `v14:valoria_master_workplan_v12_part36.md#B35.01` … `_part36_cont.md#B35.30` |
| B36.10, B98.21, .63 to .66 | `thread_read` aimed at a place; the Calamity's weight; three thread settings on their own readings; `legibility_curve` drafted; the seed values and `crossing_step`; the ground's amounts | thread | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part39.md#B36.10`; `v14:valoria_master_workplan_v12_part44.md#B98.21`; `v14:valoria_master_workplan_v12_part44_cont2.md#B98.63` … `#B98.66` |

### S-R06. Characters robustly built: goals, ambitions, convictions, moral values

**Row today:** partial (R-06.a `no`; .b, .c `unread`; .d, .e `yes`). **Outcome:** every candidate a person is offered carries a reason from what he believes; he holds what he stands for; a goal leans on its own question; a man refuses what he holds wrong, and gives way only by a draw; one arc can be followed on the realm.
**Realm falsifiers.** R-06.a (`corpus_run --seasons 2`, RANKING DISCRIMINATION: every offered candidate a nonzero conviction term); R-06.d, .e re-run; scruple refusals above 0 in 2 of 3 (control: `refusal_axis` at control); ARC-47's beats met on the realm (B39.37; control: starved of news).
**Conjuncts.** R-06.c **deleted** (B45.02: `conviction_spread` exits 0 unconditionally, so "passes" observes nothing; CLAUDE.md §0.1 pt 2; this corrects `fable_rewrite.md` §B, which counted it as holding). R-06.b **removed** as non-counting: unread, it blocks R-06's `met` for ever; its own text left the choice open `[ASSUMPTION; Jordan to correct]`. R-06 then has three conjuncts.
**Also moves:** R-08.a (B45.01's cells; the tie measure is S-R08's); R-02.
**Track.** `R06.ch` · IN · `ch_season` · write set `goals.yaml` (`axis:`), `cases/exercises/ARC-47.yaml` (new), the R-06 block of `requirements.yaml` · hot keys `rosters.yaml` `tables.alignment` cells; `Fixtures` `held_reading`, `refusal_axis`, `scruple_temper`, goal-lean settings; `queries/person_q.py` (`stands_for`, `confliction`) · MOVER · any; closer.
**Pin boundary:** stored realm pins for its flips.

| handle | one line | owner | source pointer |
|---|---|---|---|
| B45.01 | the five uncelled verbs get alignment cells; `declare`, `march`, `retain` re-read | `rosters.yaml` (`tables.alignment`) | `v14:valoria_master_workplan_v13_part5.md#B45.01` |
| B45.02 | R-06.c deleted; R-06.b's false sentence corrected, then the conjunct removed | `requirements.yaml` | `v14:valoria_master_workplan_v13_part5.md#B45.02` |
| B98.12, .14, .88 | the crisis of faith drawn at a calibrated obstacle; a goal leans on its own question; a man will not do what he holds wrong, and gives way by a draw | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44.md#B98.12`, `#B98.14`; `v14:valoria_master_workplan_v12_part44_cont2.md#B98.88` |
| B38.01, .03, .14, .52 | one owner of a person's affiliations; a person holds what he stands for; a faction's poles read by the conviction term; the goal rows' `axis:` drafted | `queries/person_q.py`, `data/fixtures.py`, `rosters.yaml`, `goals.yaml` | `v14:valoria_master_workplan_v12_part40.md#B38.01`, `#B38.03`, `#B38.14`, `#B38.52` |
| B39.37 | ARC-47 on the realm: her resolve armed by news, starved of it, armed by a lie | `cases/exercises/ARC-47.yaml` | `v14:valoria_master_workplan_v12_part42.md#B39.37` |
| S-R06.01 | BA1's held manner rows drafted and shipped `[ASSUMPTION; Jordan to correct]` | `npcs.yaml` | `fable_rewrite.md` §D |
| S-R06.02 | the PC tradition content (13 December's suite) drafted so a practitioner's arc can be followed; thread is one tradition among others (Jordan, 2026-12-14) | `[ENTRY: the suite's owner file]` | `fable_rewrite.md` §H item 3 |

### S-R07. Memories, feelings, attitudes, relationships; only imperfect knowledge

**Row today:** partial (R-07.a, .b `yes`; .c, .d `unread`). **Outcome:** regard moves in a realm (`stance.moved` is 0 today, so the regard that leads four picks in five is fixed at build): a beaten rival holds a grudge, an unmet due or a closed door lowers regard, a sentence moves its hearers, harm to kin weighs as harm to oneself; knowledge stays imperfect: a teller chooses what he tells, notices are drawn, a man doubts what a distrusted teller says of him.
**Realm falsifiers.** `stance.moved` above 0 in 2 of 3 (control: the regard writers at control); R-07.d's `argv` (passes today: `-k r07`, 1 passed) re-run and flipped; R-07.c at 4 seasons in 2 of 3 after R04.c4 merges (losers' stance receipts above 0); R-07.a, .b re-run; `said_choices` above 1 and a told claim that differs from the teller's own in 2 of 3.
**Also moves:** R-02 (memory read), R-01 (kin chains).
**Tracks.**
- `R07.ch` · IN · `ch_season` · write set: the regard writers (`person_q.py::dues_unmet`, `kept_waiting`, `_bond`, `regard`), `effects_governance.py::_eff_succeed` (shared file with c2: distinct function), `advantage_sources` · hot keys `Fixtures` `dues_valence`, `waiting_valence`, `waiting_level`, `stance_scale`; `verb_table.yaml` keys `regard_sign` on hostile rows; `rosters.yaml` `tenure_kinds: kin`, `kin_roles`, `rebuff_kinds` · MOVER · after S-R08; closer only after R04.c4 has merged.
- `R07.fi` · FI · `fi_season` · write set: the telling and notice sites (`epistemic.py`, `loop/witness.py` telling arm), `world_q.py::_of_stamped_class` · hot keys `Fixtures` `said_choices`, `notice_arm`, `self_told_floor` · MOVER · any.
**Pin boundary:** stored realm pins for both tracks' movers.

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| B32.33, B23.18 | a landed claim leaves its beaten rivals a grudge; the loser's grudge names the victor | ch | `effects_governance.py::_eff_succeed`; `effects_combat.py` (field fold, after R04.c4) | `v14:valoria_master_workplan_v12_part34_cont.md#B32.33`; `v14:valoria_master_workplan_v12_part37.md#B23.18` |
| B38.07 to .11, .13; B98.71 | a lapsed due lowers regard for the believed holder (on); what a petition has been through; kept waiting lowers regard (on, not "a valence shipped 0"); a lapsed paper is a due unmet; a paper turned away is heard hard; the door made live | ch | `queries/person_q.py`, `world_q.py`, `rosters.yaml`, `data/fixtures.py` | `v14:valoria_master_workplan_v12_part40.md#B38.07` … `#B38.13`; `v14:valoria_master_workplan_v12_part44_cont2.md#B98.71` |
| B98.07, .10, .16, .48 | a strong loyalty restrains, rarely not always; what is done to a man orders his regard for the doer; a rival's report discounted; a sentence moves the hearers' regard | ch | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44.md#B98.07`, `#B98.10`, `#B98.16`; `v14:valoria_master_workplan_v12_part44_cont.md#B98.48` |
| B45.05 | a grudge pulls toward a hostile act: drafted `regard_sign` cells | ch | `verb_table.yaml` (`regard_sign:` keys) | `v14:valoria_master_workplan_v13_part5.md#B45.05` |
| B37p.01, .02 | kin: a releasable `kin` kind and its edges; harm to kin weighs as harm to oneself (`kin_bond` drafted, on) | ch | `rosters.yaml`, `queries/person_q.py::_bond` | `v14:valoria_master_workplan_v12_part34_cont.md#B37p.01`, `#B37p.02` |
| B98.17, .18, .19, .89, .94 | a teller chooses what he tells; `notice_arm` on; the notice obstacle at its gate (its `record_concluders` half is deleted by S-R05.01); the telling ships `unshared_first` and `seen_since_move` if not already; `self_told_floor` at its gate | fi | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44.md#B98.17` … `#B98.19`; `v14:valoria_master_workplan_v12_part44_cont2.md#B98.89`, `#B98.94` |
| B44.03, .09 | a man keeps his classed rows on one dead he has not heard of; the named teller on reach, designed first | fi | `queries/world_q.py`; design file | `v14:valoria_master_workplan_v13_part4.md#B44.03`, `#B44.09` |

### S-R08. Decisions not omniscient and not perfectly rational

**Row today:** partial (R-08.a `unread`; .b, .c `yes`). **Outcome:** people stop spending half their season pressing duties on one another (`oblige`: 48% of acts at a worth of 0.03); the slate offers verbs with a reason; a writ is obeyed or refused, not both; the draw's temperature suits the repaired slate; a tie is between equal, nonzero scores.
**Realm falsifiers** (control: parent sha unless named). `oblige` at or below 24% of acts; distinct verbs attempted above 36 of 72; no verb above half of chain ends (88% today); each new occasion row's verb attempted above 0 in 2 of 3 (control: `occasion_steps` 0; its execution is read by the owning R-04 track); B43.11: 8 spine worlds × 2 seasons, no man gives both answers (control: the reverted row, 8 of 8) and `compliance.withheld` above 0 at one seed (if 0 everywhere, defiance died: add a regard-toward-issuer term, not the twin); `test_cr17_odds_weighting.py`'s "largest" clause green at seeds 0 to 2; R-08.a, .b, .c re-run.
**Also moves:** every slice (all realm lines read on this slate); R-03 (the lap draw); R-04.a, .c2 (`requisition`, the writ).
**Track.** `R08.in` · IN · `in_season`, `ch_season`, `fa_season` · write set `decision/options.py` (`OCCASION_NARROWS`, `opening_set`), `decision/choose.py`, `decision/score_parts.py` · hot keys `rosters.yaml` `occasion_answers` existing rows and `steps:`; `world_q.py::questions_for` (owner); `Fixtures` `choice_temperature`, `occasion_steps`, `rival_precedence` · MOVER (behaviour) · **merges second (slate repair)**; closer.
**Pin boundary:** stored realm pins at the slate merge and at the close (the temperature).

| handle | one line | owner | source pointer |
|---|---|---|---|
| S-R08.01 | a READING of what fans `oblige` to about 30 candidates on a median slate of 60 (H-493) | — | `01_RECONCILED_PLAN.md` G1 step 3 |
| S-R08.02 | then at most one edit at the owner so `oblige` forms only on a named occasion (B49.02's precedent) | `decision/options.py` | the same |
| S-R08.03 | occasion rows drafted: `challenge → accept`, `works → found, build, work`, `tend`, `retain` `[ASSUMPTION; Jordan to correct]` | `rosters.yaml` | G1 step 4 |
| B51.17 | the `larder` row: a ruler who knows a stocked larder is offered `requisition` on it | `rosters.yaml` | `v14:valoria_master_workplan_v14_part4.md#B51.17` |
| B43.11 | the writ row lists `comply` only: `writ: {answered_by: [comply]}`; ledger row `ED-FA-0059` | `rosters.yaml` | `decisions.md` D4 |
| S-R08.04 | `choice_temperature` re-derived by H-96's rule on the repaired slate (replaces B52.07, R1); re-read at THE COUNT; `[ASSUMPTION; medium; revert 0.1]` | `data/fixtures.py`, H-96 | D5; R1 |
| S-R08.05 | H-676: `resolution-diagnostic` on the ceiling (on the sum or the score), then the ceiling where sibling rolls put it | `[ENTRY]` | D10 |
| B47.04 | `rival_precedence` ships `hash` (the tie order; ED-IN-0405 (1)) | `data/fixtures.py` | `v14:valoria_master_workplan_v13_part1.md#B47.04` |

### S-R09. Chains of events within a scene are probabilistic

**Row today:** partial (R-09.a, .c, .d, .e `yes`; .b `unread`). **Outcome:** two people doing the same act roll differently because they differ; every draw is one keyed owner's, and its second implementation (Godot) is bit-exact; the mass-battle calibration reads its targets.
**Realm falsifiers.** R-09.b: `POOLS ROLLED` prints "two actors at different pools: yes" on a non-combat verb, beside its default-pool control (`cast_attributes=False`, authored capabilities stripped) run once and quoted; R-09.a, .c, .d, .e re-run; GO.04: every draw vector bit-exact in headless gdUnit, keys at or above 2^63 included (control: one flipped key bit changes the word); B19.68's six-arm criterion met; `ceiling_form` becomes `soft` only if the calibration grid reads green at it.
**Also moves:** R-04.c4, .c5 (the contact table and field draws).
**Tracks.**
- `R09.engine` · IN · `engine` · write set: a new kernel-vector JSON under `engine/engine_params/` and its exporter with `--check` `[ASSUMPTION: file names chosen at the open]`, `engine/tests/test_draw.py`, `engine/tests/test_fmath.py` · hot keys `Fixtures` `ceiling_form` · EQUAL (vectors), MOVER only if `ceiling_form` flips · any; closer.
- `R09.mb` · MB · `mass_battle`, `mb_season` · write set `modules/mass_battle/orchestration.py`, `battle_loop.py`, `tests/sim/gauge_mb.py`, `references/troops.yaml` · MOVER (fields) · any.
- `R09.kernel` · GO · `valoria-game` CI · write set: `valoria-game` (all of it, first) · n/a · outside the train.
**Pin boundary:** the field goldens if R09.mb moves them; the stored realm pins for `ceiling_form`.

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| S-R09.01 | R-09.b's default-pool control run once and quoted, then `holds` flipped by the closer | engine | reading | `requirements.yaml` R-09.b `does_not_show` |
| GO.03 | the kernel vectors (`U_VECTORS`, `SAMPLER_VECTORS`, the `fmath` vectors) exported as JSON behind `--check`; the tests read it | engine | `engine/engine_params/`, `engine/tests/` | `godot_decision.md` §7 step 3 |
| B98.92 | `ceiling_form` becomes `soft` only if the calibration grid reads green | engine | `data/fixtures.py` | `v14:valoria_master_workplan_v12_part44_cont2.md#B98.92` |
| B19.67 to .69 | the calibration read (exposure, levels, seeds); the side-wide multiplier leaves (six-arm table, criterion, licensed commit); the targets read last | mb | `modules/mass_battle/`, `tests/sim/gauge_mb.py`, `references/troops.yaml` | `v14:valoria_master_workplan_v12_part27_cont.md#B19.67` … `#B19.69` |
| GO.02 | retire `valoria-game`'s tree (Jordan, 2026-12-14: delete it; the orchestrator executes); new `project.godot` on ED-GO-0002's series; gdUnit4 vendored; compile job zero-tolerance | kernel | `valoria-game` | `godot_decision.md` §7 step 2 |
| GO.04 | port the kernel (`H`, `H2`, `Draw.u`, samplers, `fmath`, `degree_from_net`, `sigma_leverage`); `sigma_leverage_parity.json` reproduced; if BLAKE2b proves impractical, the oracle's mix moves to SHA-256 at the next close (one named re-pin) | kernel | `valoria-game` | §7 step 4 |

---

## 5. After the nine

**THE COUNT** (the final integration read, not a tenth slice; the old B99 re-take). Opens when all nine closes have merged; taken on `main`'s tip by one session the coordinator names. It reads: every conjunct by its own `argv` (B99.01, at its source horizon, P10 exception (1)); every §2 row started or deleted; 8 seasons × seeds 0, 1, 2 all-on against T0's base (HZ-C); the six roles' fifty-five settings re-read (B98.87); `choice_temperature` by H-96's rule; the L and D tables against T0's. Then the full gates once (`pytest tests/valoria -n auto`, `engine/season/tests`, `engine/tests`), and **GO step 9**: B41's behaviour pins (B41.06, .08 to .10, .14) recorded on the count's tree; their exit lines name the engine port's layers as consumers. Its commit re-records nothing a closer did not declare; a red is owned by the last close (union rule (e)).

| handle | one line | owner | source pointer |
|---|---|---|---|
| B99.01 | every conjunct of the nine read once, longer | `requirements.yaml` (readings) | `v14:valoria_master_workplan_v12_part44_cont3.md#B99.01` |
| B98.87 | the six roles' fifty-five settings re-read on the finished realm | reading | `v14:valoria_master_workplan_v12_part44_cont2.md#B98.87` |
| B41.06, .08 to .10, .14 | the oracle pins export and its CI line; each module pinned at its own entry; the halt roster; the scenario worlds; the first behaviour pin and the exit lines | `tools/export_oracle_pins.py`, `harness/port_oracle.py` | `v14:valoria_master_workplan_v12_part29.md#B41.06` … `_part29_cont.md#B41.14` |

**The engine port** opens only after THE COUNT (`godot_decision.md` §7 step 10 onward; called "slice 9" there). Producers in worktrees in `valoria-game`; a red is fixed in the port, or in canon via the ledger and re-exported, never hand-edited (ED-1050).

| handle | one line | falsifier |
|---|---|---|
| GO.10a | data loaders on `season_registries.json`, `sim_params.json`; twelve boot invariants abort on failure | loaders equal the oracle's at seeds 0, 1, 2 |
| GO.10b | state and boot | `build_realm(s).content_hash()` equal at s = 0, 1, 2 |
| GO.10c | queries and decision | B41.05's offer digests equal per deliberation |
| GO.10d | loop, seam, manifest | the one-season realm hash equal |
| GO.10e | modules at their own entries (B41.08), the contact table as JSON | the realm hash equal at 4 seasons |
| GO.11 | the Godot seat calls the GDScript engine; the pipe client and GO.07's entry point deleted if nothing else reads them | GO.08's two-season run gives the same hashes with no Python process; a GDExtension only past a time ceiling Jordan names |
| GO.12 | Jordan decides the oracle's future (retire it, or keep it), on a one-page reading of game-code churn per month and whether THE NINE holds on the ported engine | his word; if retired, exporters and parity tests leave with `FORK:` rows |

---

## 6. Every v14 batch's disposition

Counts are of the 657 open rows the census found (`positions.json`; v14 §14's batches plus B39a, B43, B44f's `B44.*` items). Every census row is placed exactly once (checked by script: 657 of 657). **Cut** reasons: **P** a pointer row with no work; **R** retired in v14; **N** a `.99` close (the slice close takes its readings); **D** its subject deleted or given no target by Opus D2/D3/D6; **S** superseded by its own text; **T** plan-text repair whose subject dies with v14. **Deferred** rows stay readable at `FORK:81e389745`; one re-enters only when a slice's coordinator adds it to a card, naming the slice outcome it serves; meanwhile any setting it alone would flip is deleted by S-R05.06.

| batch | open | placed (track: n) | deferred | cut |
|---|---|---|---|---|
| B19-mb-field-calibration | 9 | T0 1 (.71); R09.mb 3 | 1 (.16, HELD: re-enters when a position adds a per-cell map) | 4 (.27 R, .52 R, .65 P, .99 N) |
| B12c-material-verbs-and-valley | 3 | R04.c6 1 | 1 (.17 `offer`: re-enters with a computed producer of an offer) | 1 N |
| B41-go-port-gate | 15 | R04.c1 8 (contract half); THE COUNT 5 (pins) | 0 | 2 (.01 P, .99 N) |
| B11F1-flow-se | 12 | R04.c6 9 | 1 (.07, HELD cohort commitment) | 2 (.12 P, .99 N) |
| B27-sc-proceedings | 10 | R04.c3 9 | 1 (.35 pardon of a computed sentence: §7) | 0 |
| B37-happenings | 20 | R04.c2d 12; R04.c3 2; R04.c5 4 | 0 | 2 (.07 P, .99 N) |
| B11F2-flow-in | 12 | R01.motion 9 | 0 | 3 (.01 P, .04 P, .99 N) |
| B22-mb-armies | 38 | R04.c4 31; R04.c6 4; R04.c1 1 | 0 | 2 (.10 P, .99 N) |
| B26-fi-inquiry | 19 | R04.c7 9 | 9 (.02 to .05 doubted papers, .07 to .09 refinements of live verbs, .16, .17 survey bounds: re-enter if R-07's imperfect-knowledge reading or R-04.c7 needs them) | 1 N |
| B32-inst-kit | 34 | R04.c2 3; R04.c3 8; R07.ch 1 | 20 (.06, .08 to .13, .15 to .17, .19, .20, .22, .23, .27 to .32: dignities, Church benches, the warrant list, convening; re-enter if R-04.a reads `convene` or `confer` at 0) | 2 (.18 P, .99 N) |
| B37p-wr-kin-and-life | 6 | R04.c2 1; R04.c5 2; R07.ch 2 | 0 | 1 N |
| B28-social-verbs | 39 | R04.c3 9; R04.c5 4; R04.c2 1; R04.c6 1 | 22 (.01, .08, .10 to .13, .16 to .30, .32: scene access and appointments, refinements of live verbs; re-enter through S-R03 if the lap needs access rules) | 2 (.15 P, .99 N) |
| B21s-strife-supply | 5 | R01.motion 4 | 0 | 1 N |
| B35-wr-thread | 31 | R05.thread 29 | 0 | 2 (.21 P, .99 N) |
| B23-land | 21 | R04.c4w 9; R07.ch 1 | 7 (.01, .05 to .07 the entry draw; .16 treaties; .19 scenario rows; .20 the defender's way out: §7) | 4 (.03, .11, .15 P; .99 N) |
| B30-mb-nested | 11 | — | 10 (squads and nested duels: re-enter if R-04.c5 (iii) needs grid combat) | 1 N |
| B33-inst-economy-hands | 53 | R04.c3 1 (.51) | 51 (money institutions, levy, hands: none names a conjunct) | 1 N |
| B36-wr-story-instruments | 18 | R01.readers 11, R01.motion 1; R03 1; R04.c3 1; R05.thread 1 | 2 (.12 noise floor, .13 overlaps: re-enter if B36.14's count needs a noise floor) | 1 N |
| B31-mb-loadout-economy | 21 | — | 20 (loadouts, party economy) | 1 N |
| B38-narrative-regimes | 65 | R01 17; R04.c1 4; R06 4; R07.ch 6 | 28 (opinion axes, accord, sway, caste tiers, stakes, LOOP rows: the "shipped 0 / switch off" half; re-enter only built on) | 6 (.06, .54, .69, .86, .87 P; .99 N) |
| B39a-case-runner | 1 | (its items are B39.11 to .14, .37, below) | 0 | 1 N |
| B39-procgen-and-cases | 35 | R04.c1 4; R04.c4 1; R01.motion 1; R06 1 | 25 (procgen, prologue, cards, births, majority, abandonment: re-enter if a slice's realm line needs a generated world) | 3 (.16, .33 P; .99 N) |
| B40-inst-scenarios | 28 | — | 27 (scenarios) | 1 N |
| B98-dials | 97 | spread: R01 3, R02 2, R04 32, R05 6, R06 3, R07 10, R09 1, THE COUNT 1 | 24 (.22, .34, .41, .45, .49, .52, .59, .62, .67 to .69, .72 to .76, .79 to .86: their holders are deferred) | 15 (.01, .05, .09, .11, .13, .20, .70 P; .26 R; .37, .78, .90, .91, .96 D; .47 D (tie revert); .99 N) |
| B99-nine-retake | 2 | THE COUNT 1 | 0 | 1 N |
| B47-plan-repair | 9 | T0 1 (.01); R08 1 (.04); R01.motion 1 (.08) | 0 | 6 (.02, .03, .05 T; .06 P; .07 R; .99 N) |
| B43-fa-governance-residue | 1 | R04.c2 1 (.04); new B43.11 in R08 | 0 | 0 |
| B44f-fi-reach (`B44.*`) | 9 | T0 1 (.08); R04.c7 3; R04.c2 1 (.R2); R07.fi 2 | 0 | 2 (.01 D: `telling_privacy` deleted; .99 N) |
| B45-settings-and-nine | 6 | T0 1 (.03); R04.c3 1 (.04); R06 2; R07.ch 1 | 0 | 1 N |
| B50-sc-licence-route | 5 | R04.c3 3 | 0 | 2 (.04 S; .99 N) |
| B51-wr-context-inputs | 22 | R01 16; R04.c2 1; R04.c3 2; R08 1 | 0 | 2 (.19 R; .99 N) |
| **total** | **657** | **335** | **249** | **73** |

Placed by slice: T0 4 (plus 10 new), S-R01 63, S-R02 2 (plus 3 new), S-R03 1 (plus 3 new), S-R04 183 (plus 25 new), S-R05 36 (plus 6 new), S-R06 10 (plus 2 new), S-R07 23, S-R08 2 (plus 6 new), S-R09 4 (plus 4 new), THE COUNT 7.

---

## 7. For Jordan (what survived the ladder; each with a recommendation)

**Answered on 2026-12-14 and applied:** v15 adopted, v14 retired; A-114 and P15 amended (§1.3); the player is any seated person and thread one tradition among others (S-R06.02, R05.thread); flee is built, design first (S-R04.c5.02, .03); `valoria-game`'s stale tree deleted (GO.02); nine parallel slices by requirement; parallel sessions (§1.4).

**Design calls held from v14 §8.6, unchanged** (each leaves its position deferred or its effect off, and S-R05.06 deletes nothing they hold): pardon lifting a computed sentence (SOCIAL-057; B27.35) — recommend: a pardon lifts the sentence's live effects and leaves the verdict on record; the defender's way out of a war (WAR-050; B23.20) — recommend: a peace offer the attacker may accept, built in R04.c4w once a war is fought; who may declare (WAR-055, GOVERN-052) — recommend: a faction head only; theft in scope (SOCIAL-063, EMERGENCE-069) — recommend: out of scope until R-04.c6 holds; the insult as an act (COMBAT-018) — recommend: a `challenge` ground, not a verb; the plot's terminal (GOVERN-042, ED-IN-0337) — recommend: the plot ends in a named act it was laid for; threadwork's temporal dimension (COMBAT-048) and the Leap's risk (COMBAT-049) — recommend: decide before R05.thread's B35.03 merges; kit production and loss (COMBAT-041) — recommend: defer with B31; L1-R1 to L1-R10 (Layer-1 readings; L1-R8's `Rung.dates/sites/records` is now S-R05.02's deletion, listed for overrule).

**Decide or confirm:**
1. **GD-1's ending route** (S-R04.c2.03). Recommend the default: a territory's holder is derived from who holds its settlements; no new verb.
2. **Portrait retirement.** No plan file carries it (`fable_rewrite.md` §C). Recommend: name its owner or retire it by `FORK:` row; nothing here builds it.
3. **R-04.c4's and R-07.c's horizon** (S-R04.c4.03: one season to four, 3 of 3 to 2 of 3) and **R-06.b's removal**: both drafted for your correction.
4. **R-05.b's ruling:** confirm `ED-IN-0409` (5) is the ruling that lets S-R05.06 delete a row still not executing.
5. **Drafted content shipped for your correction:** which factions start hostile to which neighbour and where members live (S-R04.c4.01); mortality and the 46 ages (R04.c2d); the occasion rows' worth (S-R08.03); winter, `famine_loss`, `notice_arm`, `kin_bond`, the strife bands and `strand_lapse` (each on its track's card). Recommend: let them ship and correct from the close readings.
6. **The Godot seat's timing.** Default taken (no answer given): B41's contract half, GO.07 and the Godot seat (GO.08) open after T0's close; the seat's era and recap surfaces (B38.74 to .77) after S-R01's close. Say if you want it later.
7. **The concurrency cap** of nine live tracks (§1.4.6).

---

## 8. Step 0: what the adopting commit owes (the orchestrator does these)

1. Retire v14's 52 files (`workplans/valoria_master_workplan_v14.md`, `_v14_part3.md`, `_v14_part4.md`, `_v13_part1.md`, `_v13_part3.md` to `_part6.md`, `_v12_part2*.md` (five), `_v12_part26.md` to `_part44_cont3.md`): delete each, one exact-file `FORK:81e389745:workplans/<file>` row per file in `references/restructure_ledger.md` (CLAUDE.md §1, §2), and rewrite this file's `v14:<file>#<handle>` pointers to that form.
2. `CURRENT.md`'s plan row names this file; root `HANDOFF.md` and each lane's `HANDOFF_<LANE>.md` re-point their Open rows to this plan's tracks.
3. Ledger row `ED-IN-0411` (adoption, citing ED-IN-0409, ED-IN-0410, `ED-GO-0010`) and `references/id_reservations.yaml` IN `next_free` 411 → 412 (B52.02 then allocates the track blocks). `ED-GO-0010` if not yet written (`godot_decision.md` §8 item 1).
4. **CLAUDE.md §6:** replace "porting beyond the combat slice waits on the port gate (batch `B41-go-port-gate` of the active master workplan, which `CURRENT.md` names)" with "porting the engine waits on THE COUNT of the active plan, which `CURRENT.md` names; the parity kernel and the view client are exempt". No line added (cap 645).
5. **`methodology-execute`** (`skills/methodology-execute/SKILL.md` and `.claude/skills/methodology-execute/SKILL.md`, whichever is the owner): accept `Slice R0n Track <t>`, resolve a position's text with `git show 81e389745:workplans/<file>`, read the track's write set and id blocks from this file, and take one close per slice by the closer (§1.4).
6. `godot/godot_conversion_strategy_v1.md` retired with its `FORK:` row (`godot_decision.md` §8 item 7).

---

## 9. Unplaced or uncertain

- **The census is a regex.** It found 657 rows; rows whose headings use another form were missed (B12c lists 3, B43 1; v14 §16 names B43.07 to .10 and several B12c items, which I take to be closed). A missed open row is not placed; the first closer to find one places it on a card.
- **Not found in any plan file:** `B42.13` (Fable's "survivor's grudge"; B42 is closed); "B20's remainder"; B43.08 (closed). S-R04.c4.01 carries B43.08's drafted hostility instead.
- **Owner files marked `[ENTRY]`** (H-456, H-317, H-952, H-676, H-350, the SC orphans, the PC tradition suite, B12c.10, B28.14): read by symbol at the track's open.
- **T0.02's home** (`arc.py`) is my choice; Fable's reader is a scratch script.
- **Shared harness files:** `chronicle.py` (R01.readers, R04.c1's B38.76, R04.c3's B36.07), `arc.py` (T0.02, R01.readers, R04.c1's B39.11, .12) and `aperture.py` (R01.readers, R04.c2d's B37.05) are edited by several tracks in distinct functions; R01.readers merges first among them. `state/gate.py` (c2, c3, c4w), `effects_combat.py` (c4, c4w, c5, R07.ch), `effects_governance.py` (c2, c3, R07.ch), `effects_information.py` (c3, c5), `seam/wrappers/sigma.py` (R01.motion, c1, c3, c7), `decision/options.py` (R08 first, then c2, c3, c5, c6, c7, R01.motion) are shared by function: a conflict there is STOPPED to the coordinator.
- **Changes against the coordinator's suggested distribution:** Godot steps 2 to 4 sit in S-R09 (kernel), 6 to 8 in R04.c1; deaths (B37) in R04.c2d, not S-R01; `B43.11` in S-R08 (it edits an existing `occasion_answers` row, which S-R08 owns), cross-referenced from R04.c2; B36.02, B38.12 and B38.71 moved to keep `strife.py` and `storybar.py` single-track; B28.03 in R04.c2.
- **Against Fable:** R-06.c is deleted, not flipped (B45.02); B44.01 is cut because Opus D2 deletes its subject; B36.09, .12, .13 were not in Fable's slice 0 (B36.09 placed in S-R03; .12, .13 deferred).
- `.claude/settings.json` denies `ScheduleWakeup`, which CLAUDE.md §11 says is deliberately not denied; outside this plan, noted only.
- No falsifier here has been run; every count is a count above zero, not a balance claim (CLAUDE.md §7).
