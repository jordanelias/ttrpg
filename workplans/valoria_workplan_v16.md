# Valoria workplan v16: nine lanes, nine requirements, built in parallel

## Status: RATIFIED on the merge of its adopting PR (ED-1094), which records the adoption as `ED-IN-0412`. Jordan adopted it on 2026-12-16 (*"Retire v15. Adopt v16. Approve rulings. Merge and close session."*): v15 and the merged proposal files it folds are retired in that commit, each by an exact-file `FORK:` row (§12). Resolves nothing at runtime (CLAUDE.md §0.05): the code, the tests and the instruments are the mechanism; this file is reference.
## Lane: IN, covering all nine lanes (MB, PC, FI, SC, FA, WR, IN, GO, SE: `tools/ci_common.py::LANE_CODES`). The one active plan for every lane (CLAUDE.md §2).
## Grade under CLAUDE.md §0.2: `paper`. A plan. It moves no row of THE NINE (`engine/season/requirements.yaml`) except as a slice closer records, by re-running each conjunct on `main`'s tip.
## Written against: `main` at `e041d6b` (2026-12-15), with PRs #682 to #689 merged; re-read for this version on the branch tree at `8e3b90c` (`main` `55a9fc3` with PRs #690 to #692, which change no game code). Sources: workplan v15 (adopted 2026-12-14, `ED-IN-0411`); the premise checks of its nine slices and the cross-check; PRs #682 to #688; the 247 finding clusters made from them and the 131 rows of PR #688 and the era, regime and strife file; eleven verifier reports that re-established each load-bearing claim on the merged tree; an independent challenge of the first draft (interdependency, parallelization, efficacy, fidelity); and the critic verdicts on the code audit of 2026-12-15 (PR #692: 215 findings). Every figure marked "today" was read on merged `main` with `PYTHONHASHSEED=0` at seeds 0, 1, 2, at the horizon stated beside it; a figure that could not be re-established is tagged `[UNVERIFIED]` with its horizon and gates nothing.
## Rulings of 2026-12-16 are in force (§11, "Ruled"): where a card or rule below still says "put to Jordan", "pending", "drafted, not applied" or "until he rules" on one of them, §11 governs and the ruling is applied below at §1.2 pt 4, §1.3 and §4.4.
## Parts: this file (§1 to §4), then `_part2` (§5 to §7.2), `_part3` (§7.3 to §8), `_part4` (§9 to §13), `_part5` (§14, the code audit), in reading order (CLAUDE.md §4).

**The goal (Jordan, relayed 2026-12-15):** *"A definitive new workplan that integrates all findings such that we have a full view of everything while ensuring it is all factually correct and logically planned out as a whole"*, built **by lane, with the interdependencies checked**, and orchestrated *"such that parallelization is possible so that we can build our game as fast as possible."* The nine requirements exist to make a fully NERS-compliant emergent-narrative videogame (CLAUDE.md §0.06). His three notes on the first draft, as relayed, set this version: tests are run by lane, not as a whole suite; CI is *"largely superfluous until we have a built out plan"*; and *"plan needs to maximize parallelization."*

**Reading order:** §1 the rules · §2 the full view: requirements, lanes, tracks · §3 the parallelism analysis · §4 orchestration, the trunk and the id blocks · §5 the nine acceptance cards · §6 the verb ledger · §7 the nine lanes (IN, WR, SC, FA, MB, PC, FI, SE, GO), each readable alone · §8 after the nine · §9 every v14 row's disposition · §10 where each finding landed · §11 for Jordan · §12 adoption · §13 unverified and uncertain · §14 the code audit of 2026-12-15, finding by finding. A session reads §1, its lane's part of §7 and its card in §5; §9, §10 and §14 are the record of where everything went, kept so the view is whole, and no session acts on them.

**In one paragraph.** 26 tracks in this repository (and two in `valoria-game`) land in 38 PRs, and every one of them can start on the day the plan is adopted. Only three things may order two PRs: a row that needs another row's code, one function or key with two editors, and a reading that needs another track's output; the last orders a reading and never a merge. Under that test the longest chain of PRs that must wait on one another is **4 deep** (the first draft of this plan had 6, with 11 serial steps to THE COUNT; v15 as written had no valid merge order). A PR merges when its own test lanes are green against a named list of known reds. Nothing waits on CI or on a trunk close, and only the four PRs of other tracks with a row that needs the slate repair's roster rows wait on it to merge. Closes are readings and are taken side by side; only S-R05's lands last, and then THE COUNT.

**What this plan delivers, and what it does not.** A slice's close certifies that each clause of its outcome (§5) was read true on the shipped realm, or names the clause that was reverted, cut or left unread (§1.2 pt 4). THE COUNT certifies an engine that carries the nine requirements. It does not certify the game: no row builds an ending, saving, onboarding, character creation or the passage between scales (§11 C3), and the first thing a person can play is the Godot seat (GO.08), which opens after `R04.c1/1` and gates nothing.

---

## 1. The rules

### 1.1 Words (CLAUDE.md §4: ordinary words, defined once here)

| word | meaning here |
|---|---|
| **requirement, slice** | one of THE NINE (`R-01` … `R-09` in `engine/season/requirements.yaml`) and the work owed to it (`S-R01` … `S-R09`). A slice's stop condition is its row's own conjunct `argv`s plus the realm lines of the tracks that feed it (§5). |
| **lane** | one of the nine id lanes. A lane owns its tracks, its `registers/handoffs/HANDOFF_<LANE>.md`, its ED ledger and its pytest markers. §7 has one section per lane. |
| **track** | the unit of parallel work: one session on one branch, with a declared write set. Handle `R0n.<name>` (the requirement it mostly serves) or `T0.<lane>` (a trunk track). A track belongs to one lane; a lane may run several tracks at once. |
| **PR** | what a track merges. Most tracks merge one PR; 10 merge two or three in a fixed order, written `R04.c3/1`, `R04.c3/2`: the first holds the few rows other tracks wait on, so they wait on a small merge and not on the whole track. Each PR is opened from `main`'s tip after the track's earlier PR has merged. |
| **trunk** | the three tracks `T0.in`, `T0.mb`, `T0.obs`: what every lane needs in order to start. `T0.obs` lands the readers falsifiers count with and takes the base reading; `T0.in/1` takes the named-reds list, finishes the pin marker and re-records the stale stored pins once; `T0.in/2` repairs and trims; `T0.mb` re-measures the contact table and re-records the field goldens. **Nothing new happens in the realm** in the trunk. It has no close of its own and it is not a gate: only the arrows of §3 order anything after it. A carried row that says "T0" without a suffix means these tracks. |
| **slate repair** | `R08.in/1`: `oblige` stops flooding every person's list of candidates, and the draw's temperature is re-derived on the result (§7.1). Every realm line in this plan is READ on a tree that holds it (a read-gate). No merge waits on it but the rows that need its roster rows (§3.1): it edits no function another track edits. |
| **closer** | the one track of a slice that takes the slice's close reading on `main`, writes its own row's conjuncts and lands the close commit (§1.3, §5). |
| **merge order** | the arrows of §3. There is no queue and no train: a PR merges when its arrows are met and its lanes are green (§1.4.3). |
| **arrow** | "merges before": PR A has an arrow to PR B when a row of B needs a row of A, or both edit one function and the order is fixed. The arrows are computed, printed in §3 and checked to hold no cycle. |
| **read-gate** | a realm line that can be read only after another track's row has merged. It orders a reading, not a merge: the PR merges when ready, and its line is read (and its mechanism not deleted for a 0) only once the named row is on `main`. The track's session reads it then; the coordinator tells it the row has landed (§4.1). |
| **test lane, suite** | a pytest marker owned by the root `conftest.py` (`python tools/tests_for_diff.py --list`: lanes `combat`, `mass_battle`, `social_contest`, `threadwork`, `season_loop`, `engine`, `process`; suites `ch_season`, `fa_season`, `fi_season`, `in_season`, `mb_season`, `pc_season`, `sc_season`, `se_season`, `wr_season`, a second marker on `engine/season/tests` files). `python tools/tests_for_diff.py` names the ones a diff reaches. Where a card says "its lanes" it means these, for its own diff. Not the same thing as an id lane. |
| **named reds** | the list `T0.06` takes on the adopting commit: every red test, with its owner (a track and row of this plan) or the ruling that declares it (§4.2). A red on the list is not chased by any other track. A red in a track's own lanes that is not on the list is that track's, unless it is red on the track's open sha too (CLAUDE.md §0.4). |
| **base reading** | the L and D tables and the 4-season aperture reading that `T0.obs` takes on its own branch (the adopting commit plus EQUAL readers) before it merges; every close quotes its delta against it (§4.2). |
| **THE COUNT** | the final integration reading after all nine closes (§8). Not a slice. |
| **realm line** | a falsifier on the shipped realm: `PYTHONHASHSEED=0 python -m engine.season.harness.aperture <k> --seeds 0 1 2` (or the instrument the card names), a count above 0 in at least 2 of 3 seeds, beside a named **control arm** (the parent sha, or the new setting at its control value) that reads the old value. `<k>` = 2 for a track; a close reads at 4. A control is a real control only if it was read: every "today" on a card names its seeds, horizon and tree, and a control that already reads above 0 is stated as its count, never as "0 today". |
| **observer** | the reader a falsifier counts with (an instrument, a counter, a test). An observer is **shown to read** once: on a planted positive (a hand-built world or arm where the thing must be seen) it reads above 0, and that reading is quoted in the PR body. The plant is run once and not kept as a test, and nothing checks that it was done (CLAUDE.md §0.1 pt 2, pt 3, pt 5). |
| **noise band** | a threshold stated against a base ("above the parent's") counts only if, at each of the 2 of 3 seeds, the move exceeds the larger of half the base's spread across seeds 0 to 2 (max minus min) and 10% of the base's value `[ASSUMPTION; basis: no parent-versus-parent spread has been measured; Jordan to correct]`. On a base near 1%, a line states a count against the parent's count instead. |
| **FIRES / HAND** | a falsifier's depth: FIRES reads the shipped realm; HAND reads a hand-built world or the case corpus. A slice closes on FIRES; HAND tests are the author's inner loop. |
| **L and D tables** | `fable_rewrite.md` §C's legibility rows (L1 to L6) and depth rows (pressure to choice, consequence, memory written, memory read, a person continuing his own line), recorded in the base reading and quoted as a delta by every closer. Their reader is built by T0.02 (it is not in the tree today). |
| **verb ledger** | §6: every row of `engine/season/verb_table.yaml`, with the track that starts it, `LIVE`, `HELD`, or its deletion test. |
| **HELD** | a row kept on its card but not scheduled, not built, not counted as a defect, and exempt from §6's deletion test until Jordan rules on it (threadwork, §11 C1). |
| **new handle** | a row no v14 batch owns: `S-R0n.<nn>` and `T0.<nn>` from v15, `S-R0n.<track>.<nn>` from v16, **provisional** until the track opens; `GO.<n>` is a Godot step, numbered as `godot_decision.md` §7; `B52.nn` and `B43.11` keep the handles `decisions.md` gave them. A v14 handle keeps its meaning (P4). `T0.06` is new in this version; `AUD-L…` is a finding id of the 2026-12-15 code audit (PR #692), used as the handle of the two findings this plan schedules as rows of their own. Ids come only from the track's block (§4.5); this plan allocates none. |

### 1.2 How a track and a slice are run

1. **The gate rule.** A row that makes a verb or mechanism START carries a realm line and lands, in the same row, the row or setting that switches it on. Nothing ships at control; `DIALS AT CONTROL` does not exist here (CLAUDE.md §0.2, RULED 2026-12-14). Where a carried `FORK:` text's GATE or CONTROL ships a setting at control, the card's "built on" governs.
2. **Authored content** (hostility, mortality, occasion worth, winter, famine, cast rows, a share such as high ground's) is drafted, shipped on, marked `[ASSUMPTION; Jordan to correct]` and listed in the PR body (D-19, P11). A row whose `FORK:` text says `BLOCKED` (content) or "stays empty" states its drafted value, owner and realm line on the card, or is deferred. Content Jordan holds as his own (`management_orders`, §11 C10) is not drafted.
3. **One close per slice.** One `methodology-close` per slice, by its closer, on the test lanes the slice's PRs reach: `python tools/tests_for_diff.py --base <sha> --run` over the union of those PRs' diffs names and runs them (CLAUDE.md §0.4, RULED: *"Run the lane, never the whole suite where a lane owns the edit"*). A close does not run the whole suite and does not require "no red anywhere": it requires its lanes green against the named-reds list. No per-row ledger commit; no `.99` commit.
4. **Stop condition.** The slice's lanes green against the named-reds list; the conjunct readings of §1.3 written; each realm line of the slice met in 2 of 3 seeds at 4 seasons (the close horizon); the L and D tables not below the base reading by more than the noise band. **Each observer a falsifier relies on is shown to read (§1.1) before its reading counts; a 0 from an observer not yet shown to read gets ONE observer-repair round (the reader fixed, EQUAL) before the next sentence applies.** A mechanism whose realm line reads 0 after **one** repair round is reverted or deleted at the close and reported (P8); the slice still closes, **and its close body lists, clause by clause of the slice's outcome (§5), which were read true, which were reverted or cut, and which were left unread behind a read-gate.** A close certifies exactly that list and nothing more. **Ruled (Jordan, 2026-12-16, §11 C2):** a realm line above 0 in 2 of 3 is a floor, not proof; at the close the slice's chain is followed by hand at one seed through `causes[]` and quoted in the close body, and the chain reader must see regard (T0.04's per-pair `RegardParts` beside `chronicle --chains`). It costs one hand reading per close.
5. **A waiting row** waits only behind a named row whose trigger is reachable; it is re-read at the first close after it and deleted in the next deletion group if still off (Opus Decision 3). A setting whose only holder is DEFERRED (§9) is deleted in S-R05's closing deletion group unless a slice admits its holder first. A `DEPENDS ON` that names a row this plan does not place is decided in §9.1.
6. **A closed slice is deleted from this plan** in its close commit; an unfinished row is placed on a named track in the same commit, or cut with its reason.
7. **A row sits on one track only.** Where it serves another requirement than its track's, that requirement's card lists it under *also read here* and its closer reads the line; the track changes no other row's `holds:`.
8. **Horizons and gates in carried text.** A carried `FORK:` text that reads at a retired horizon (HZ-A, HZ-B, 8 seasons) reads at the 4-season close horizon unless its row says why 8; a gate that names a sha is restated by handle and reading (§1.4.4). A gate that reads "equal to <row>'s reading" where that row is cut or deferred reads against the parent sha instead; a gate clause that names a HELD row is dropped (B38.71's `--world warden` clause names B35.22).
9. **Cites go stale.** A track re-reads, at its open, every figure and symbol its rows cite. This plan cites `rosters.yaml` and other long files by key or symbol, not by line: PR #682 moved every `rosters.yaml` line after 2391 by six.
10. **On-premise first.** Within a PR, rows that repair a broken link of the slice's premise are scheduled before those that move none; this is an order, not a deletion.
11. **A row moved to another track keeps its handle and its `FORK:` text** (P4). The text may name its old track's files; the new track names the functions it edits in its first commit (§1.4.9).
12. **What a track runs, and what it does not.** Mid-work, the test file covering the edit. Before a PR: `python tools/tests_for_diff.py --run` over its own diff (its lanes and suites, once), and its realm lines where no read-gate holds them. It does not run `--all`; it does not wait for CI or read it; it spends no effort on a red that is on the named-reds list or that is red on its own open sha (§1.4.7). CI runs every shard on every push whatever the diff; that is CI's work, not the session's.

### 1.3 The two amended rules (Jordan, 2026-12-14, question 2 of `fable_rewrite.md` §H: **"YES"**, as relayed), what they cost, and how they run side by side

- **A-114, amended twice, in force.** **At each slice close**, the closer re-reads **the conjuncts of its own row and of any row whose feeding tracks' write sets the slice's union diff touches** (`python tools/tests_for_diff.py --base <sha>` names the diff's lanes) by their own `argv` on `main`'s tip and quotes the held count in the close body; **all nine rows are read once, at THE COUNT** (second amendment: Jordan, 2026-12-16, §11 C13; the first, 2026-12-14, had every close re-read all nine), so a regression in another row is seen at the close that reaches it or at THE COUNT; it writes `reading:` and flips `holds:` (`no` included) **only for its own row**, and re-derives that row's `status:` with `python -m engine.season.harness.register --requirements`. Only a row's closer edits that row; R-04.a, a bar across R-04's tracks, is flipped by S-R04's closer; R-07.c's `argv`/`expects` change is S-R07's closer's. Each closer states what its conjunct observes, and where the support differs from the claim (R-02.b, R-03.a, R-04.c3, R-04.c6, R-05.b) says so in the close body.
  - **How it is run.** A reading of the nine rows (taken at THE COUNT; a close takes the part its diff reaches) holds 37 conjuncts on 28 distinct commands (five conjuncts share `corpus_run --seasons 2`; three share `aperture 2 0`). A closer runs **each distinct command once**, reads every conjunct that shares it from that one output, and runs the commands concurrently. **A nine-row reading belongs to a sha of `main`, not to a close:** closes that read the same sha share one reading and quote it by sha; a closer runs its own only if `main` has moved past the last one.
  - **What it costs** (measured 2026-12-15 on the branch tree, four cores, three commands at a time; §4.4 has the table). One nine-row reading, each of the 28 distinct commands run once: **30 min 29 s of wall time** with three running at a time; the commands sum to 89 min 13 s of command time. Run as the rule's words say, once per conjunct (37 runs), it would sum to 212 min 30 s: the repeats are worth 123 min 16 s. The five heaviest are `corpus_run --seasons 2` (23 min 35 s), `storybar --remove --base-seed 0 1 2 --seasons 2` (15 min 44 s), `governance_spine play 0 8 --world realm` (11 min 29 s), `pytest engine/season/tests -q -k test_u2_` (7 min 33 s), `aperture 2 --seeds 0 1 2` (6 min 07 s); together they are 72% of the command time. The plan has nine slice closes and THE COUNT, so at most ten such readings, about 5 hours of wall time in all if no two closes share a sha, and each sits beside its close's own lane run and 4-season realm lines. CI is separate and is not waited on: it runs every shard on every push (its heavy season shard took 22 min 40 s in the run the workflow file quotes).
  - **Ruled (Jordan, 2026-12-16, §11 C13):** the recommendation is adopted: at a slice close, re-run only the conjuncts of the closer's own row and of any row whose feeding tracks' write sets the slice's union diff touches; run all nine rows once, at THE COUNT. The figures above are the price of a full reading and now apply to THE COUNT and to a close whose diff reaches many rows.
- **P15, amended: THE PIN RULE** (one rule; every card uses it). Jordan's words: re-record stored pins at every slice close and re-select the 13 tests. A parallel plan follows them so `[ASSUMPTION; Jordan to correct]`:
  - (a) **The 13 `shipped_pin` tests stay deselected** in lane runs and in CI's blocking jobs, as they are today (Jordan, 2026-11-26), until THE COUNT, where they are re-selected. No CI job is added for them: the CI job the first draft planned to watch them (T0.01) is on the deferred CI list (§1.4.7).
  - (b) **Stored pins that no lane test reads** (`_realm_goldens.py` SHIPPED, BUILD, CENSUS; `engine/season/runs/results.json`; `oracle_pins`; the three field-golden digests of `tools/ci_golden_modes_check.py`): the stale sets are re-recorded once, the realm pins by `T0.in/1` before any PR that moves a hash merges, the field digests by `T0.mb` (B52.06; all three read `[BYTE-EXACT FAIL]` today). After that **a slice closer re-records the UNION** on `main`'s tip as the last step of its close commit: every such literal that moved since the last re-record, including movers of other slices that merged and have not closed. Before it re-records, it runs `-m shipped_pin` and lists the pins that moved; the close body **names every mover in that union and the track that moved it**. A pin that moved although only EQUAL PRs merged since the last re-record is an undeclared mover, owned by the last merger of the code it covers. A pin is re-recorded only after `git diff` since its commit shows the covered code moved (CLAUDE.md §7). If another close commit landed first, the closer merges `main` and re-records again; two closers never hold the pin files at once for longer than that.
  - (c) **A pin a lane test reads** (the contact table's fingerprint, through `tests/valoria/test_export_mb_contact.py`; the field pin vector `FIELD_PINS`, through `tests/valoria/test_field_golden_pins.py`; a module-scale fixture) is re-recorded **by the PR that moves it**, in that PR, with the mover named in its body, because a PR's lanes must be green for it to merge. This is the one thing a track re-records `[ASSUMPTION; Jordan to correct: §11 item 7]`.
  - (d) A track that moves the realm hash or a field digest **reads** and never re-records the stored value: its PR body quotes the seed-0 hash (or the three digests the tool prints) before and after and names the mover (P14). Between that merge and the next close the tool or the deselected pin reads red; that is a red of (b)'s kind, named in the PR body, and nobody chases it.
  - (e) **The groups** (CLAUDE.md §2: *a plan may re-pin only after a GROUP of batches has closed, and names its groups*): the nine slices, each re-recorded at its close, and the history before adoption, re-recorded once by `T0.in/1`. A close's union takes in movers of slices still open; that reading of the group rule is listed for Jordan (§11 item 7).

### 1.4 Running in parallel

**1.4.1 Lanes, tracks, PRs.** Every track card (§7) declares: lane; tests; write set; the functions and keys it owns or shares (§1.4.9); id blocks (§4.5); hash class (EQUAL or MOVER, with kind); its PRs; what each PR waits on and what waits on it, by handle; its read-gates; its conditions from the code audit. Several tracks of one lane may be open at once, each with its own claim row.

**1.4.2 The test: what may order two PRs.** Three things, and nothing else:

1. **A row needs another row's code:** a `DEPENDS ON` or `GATE` edge of a carried row, or an edge a new row's card states.
2. **One function or one key has two editors** and one edit builds on the other (§1.4.9, *fixed*). Where neither needs the other's edit the order is *free*: the second to merge merges `main` and re-applies its splice.
3. **A reading needs another track's output.** This orders the READING, never the merge: a read-gate (§1.1).

Every arrow of §3.1 is of kind 1 or 2; every read-gate of §3.9 is of kind 3. A serial rule that is none of these was deleted, or is kept in §3.7 with its evidence. What follows from the test:

- (a) **A track opens on `main`'s tip** and builds on its own branch from day one, whatever it waits on to merge.
- (b) **A PR merges `main` into its branch** (a merge; never a rebase or force-push) when git reports a conflict, or when a PR it has an arrow from has merged since it branched. It does not do so before every merge, and it does not re-read a realm line because an unrelated PR landed.
- (c) **A realm line is read on a tree that holds every PR its arrows and read-gates name,** and the PR body quotes that tree's sha. The reading stands until a PR that edits the same function merges. The integration test is the closer's: a slice's close reading is taken on `main` after every PR that feeds the slice has merged.
- (d) **Who writes what.** A closer writes its own row's `holds`/`status`/`reading` (A-114) and re-records the stored realm pins (§1.3 (b)); `T0.in/1` re-records them once before that; a PR re-records only a pin its own lanes read (§1.3 (c)). No other session edits `_realm_goldens.py`, `results.json`, or a `holds:`/`status:` line of `requirements.yaml`.
- (e) **Reds.** A red on the named-reds list belongs to the owner the list names. A red that is not on the list, in the lanes of a PR that has just merged `main`, belongs to the last merger of the code the test covers until a bisect says otherwise (P17): it can be placed, because every PR ran those lanes green before it merged. A carried red is named in the close body with its owner.

**1.4.3 The merge order.** Every track STARTS on day one. A PR merges as soon as these four hold; there is no queue, and PRs do not merge "one at a time" beyond git's own atomic merges:

1. **Its arrows are met** (§3.1, and its card). One of them is a rule and not a row: **a PR that moves a hash merges after `T0.in/1`** (the pin marker and the one base re-record), so that the stale stored pins (11 of 13 read red today) are re-recorded before the first new mover and not together with it, and so that no realm literal outside the marker turns a lane red when a mover lands. EQUAL PRs do not wait on it.
2. **Its lanes are green:** `python tools/tests_for_diff.py --run` over its own diff, except tests on the named-reds list and tests red on its open sha.
3. **Its hash class is declared** in the PR body: EQUAL (the seed-0, two-season content hash equal before and after), or MOVER with before, after and the mover named.
4. **Each realm line is read, or read-gated by name.** A line with no read-gate is read on the PR's own tree before it merges (2 of 3 seeds at 2 seasons, beside its control). A read-gated line is read by the track's session once the named row is on `main`; a 0 then gets the one repair round of §1.2 pt 4, as a follow-up PR of the same track.

**Read-gates** order readings, not merges; each is named on its card and listed in §3.9. **The slate repair is a read-gate for every realm line:** a line read before `R08.in/1` is on `main` is read on a slate about to change, so it is read after. Nothing merges later because of it.

**Closes** (§1.3). A close is a reading and then a small commit. The READING (the slice's lanes, its realm lines at 4 seasons, the row readings of §1.3, the L and D delta) changes nothing; any number of close readings run at once, each when every PR that feeds its slice has merged (§5 lists them). The CLOSE COMMIT (the closer's own row, the pin re-record, the slice deleted from this plan) lands like any PR. Two orders are kept: **S-R05's close commit lands last** (its deletion test reads every verb row after every track and every repair round that could start one, and its closing group deletes what is still off); **S-R07's reading** needs `R04.c2`, `R04.c4/2`, `R04.c4w` and `R04.c3j/1` on `main` (R-07.c reads a fought field and the loser's write; B98.48 reads a pronounced sentence), not S-R04's close. **THE COUNT** opens when all nine close commits have landed.

The GO tracks in `valoria-game` (`R04.c1g`, `R09.kernel`) are outside this order (another repository).

**1.4.4 Gates by handle and reading; the merge method.** A gate names a handle and a reading (`GATE: T0.obs merged; its PR body quotes the base reading`), never a closing sha (v14's squash merges orphaned B42's `8206a83c8` and B48's `09d331a`). Where a git reference is unavoidable it must be a commit reachable from `main` (`git merge-base --is-ancestor <sha> main`). **Merge method (rule, the coordinator enforces at merge): merge commit only; never squash, never rebase-and-merge** (`gh pr merge --merge`), so every sha a track or close cites stays on `main`. `FORK:` pointers name `81e389745`, an ancestor of `main`.

**1.4.5 Ids up front.** The adopting commit lands every track's ED block and hole-register block (§4.5) in `references/id_reservations.yaml` before any session cites a number (§12). A track uses only its blocks; one that exhausts a block asks the coordinator, who appends a new disjoint block. Renumbering never resolves a collision (CLAUDE.md §4).

**1.4.6 The coordinator and the claim.** §4.1. In short: one coordinating session opens one session per track with `create_session`, lands one claims commit per lane before that lane's sessions start, merges PRs as they become ready, tells a session when a row its read-gate names has landed, and arms no timer and no check-in of its own (CLAUDE.md §11).

**1.4.7 Tests, and CI's place** (Jordan, 2026-12-14, RULED: *"Run the lane, never the whole suite where a lane owns the edit"*; Jordan, 2026-12-15, relayed: *"CI seems largely superfluous until we have a built out plan"*).

- **The posture.** Until this plan's tracks are built, **CI is advisory.** No track, close or merge waits on a CI result: `main` has no required check (CLAUDE.md §8), so "nothing merges before X is green" was only ever a rule of the plan. A track proves its work by its own lanes, its realm line and its quoted falsifier. A CI check that is red on the base too is on the named-reds list, is reported once, and is never chased; sessions spend no effort on CI-only reds. No workflow file is edited and no job is disabled by this plan: that is Jordan's to rule (§11 C14).
- **What a session runs against what CI runs.** A track session runs the file covering its edit mid-work, then its diff's lanes and suites once before a PR (§1.2 pt 12). A closer runs the lanes its slice's union diff reaches, once. `T0.06` runs every lane once, to name the reds; THE COUNT runs the full gates once. CI, for its part, runs every shard on every push whatever the diff (CLAUDE.md §0.4 pt 1); nobody in this plan is asked to match it.
- **What the posture costs.** CI is the only tier that runs the whole suite on every change. With it advisory, a regression in a lane the PR's diff does not reach goes unseen until a reading that covers it: the next close whose union diff reaches that lane, or THE COUNT. The closers' union readings and the nine-row reading are what stand in for it between those points.
- **When CI is read again:** at THE COUNT, which runs the full gates locally once, re-selects the 13 `shipped_pin` tests, and reads CI on its own commit. From there CI gates what Jordan says it gates.
- **Deferred CI list** (items that exist only to make CI green or to add to CI; none is built before its trigger; trigger for all: the nine slices have closed and THE COUNT opens): **T0.01**, the report-only `shipped_pin` job; **B52.05's CI line** for `export_mb_contact.py --check` (the re-measure itself is not deferred: a lane test reads the table); re-selecting `shipped_pin` as blocking; and the audit findings that need a line of `.github/workflows/` changed: deleting `tools/ci_generation_consistency.py` with its workflow line (AUD-L11a-04), dropping `compliance_check.py`'s unused `--check-only` flag, which the workflow passes (AUD-L11a-08), the `lanchester-signature` job's `|| true` (AUD-L12-15), two stale `CODEOWNERS` rows (AUD-L12-11), and `export_names.py --check` missing from `valoria_local.py` (AUD-L12-10).
- **Cost of a realm reading:** a season grows from about 26 s to about 185 s by season 7, so a 4-season, 3-seed close reading is minutes and THE COUNT's 8 × 3 is longer `[CONFIDENCE: low; one reader's timing]`; `aperture 2 --seeds 0 1 2` took 6 minutes on this tree with two other commands running.

**1.4.8 Skill and clone notes.** `methodology-execute` is owed an edit to accept `Lane <L> Track <t>` (§12 item 7); it arms its own 20-minute checkpoint timer in each track session, which is the one use CLAUDE.md §11 allows. A fresh cloud clone is shallow: run `git fetch --unshallow` (or `git fetch origin 81e389745`) before reading a `FORK:` pointer (`cat .git/shallow` tells you).

**1.4.9 Who edits which function and key.** The tracks are **not** file-disjoint: most game files are shared (`data/fixtures.py`, `rosters.yaml`, `queries/world_q.py` by a dozen tracks or more). The rule is by function and by key. **Every track names, in its first commit's body, the functions and keys it will edit in each shared file; two tracks never edit one function or one key at once; a clash this table does not list is `STOPPED` to the coordinator, who names the order.** Generated and append-only files never regenerate a sibling's rows. This is the second of the three things that may order two PRs (§1.4.2). An order marked *fixed* is an arrow of §3; an order marked *free* is a default the coordinator may swap, because neither PR needs the other's edit: the second to merge merges `main` and re-applies its splice.

| file (under `engine/season/` unless rooted) | key or function | owner | others | rule |
|---|---|---|---|---|
| `rosters.yaml` | `occasion_answers` existing rows, `narrows:` rows, `steps:` | R08.in | — | others never edit an existing row |
| same | `occasion_answers` new rows | the track that needs the row | R01.motion (S-R01.motion.03), R04.c2 (S-R04.c2.01), R04.c3j (B27.32), R04.c6 (B11F1.08), R04.c7 (B26.18) | appended at the block's end; keep both on conflict; no order with `R08.in/1` (its line is read after it) |
| same | `strife_kinds.lists` | R01.motion | R01.era, R04.c3j, R04.c4w | a kind is appended once by the track that emits it; moving a kind between lists is R01.motion's; R01.era moves none (B38.60) |
| same | any other block (`graded_tasks`, `referent_classes`, `record_kinds`, `choice_sourced`, `contest_owed`, `covert_kinds`, `observation_terms`) | — | the tracks listed below | append-only blocks: append at the block's end, keep both on conflict |
| `verb_table.yaml` | one row per verb | the track §6 names | — | edit your verbs' rows only; new rows at the family block's end; deletions only by R05.del |
| `data/fixtures.py` | one `Fixtures` field per setting | the track whose row names it | most tracks | distinct fields; S-R05.01 deletes only fields no other track's row names (three names were moved out of it on that test: §7.1); `rival_gain` is R07.ch's (B98.16 keeps it on) |
| same | `withheld_verbs` (one key) | R04.c4 | R04.c6 (`craft`), R04.c7 (B26.06, .10, .13) | each track removes only its own verbs, one unmerged splice at a time; S-R05.06 deletes the key once empty |
| `queries/world_q.py` | `questions_for` | none: every editor appends | R01.motion, R04.c2, R04.c3, R04.c3j, R04.c4, R04.c7 | a named term appended at the end, one unmerged splice at a time (free); other functions by function, new functions appended. Not split or re-housed while tracks are open (§14, audit residue) |
| `decision/choose.py`, `decision/options.py` | `opening_set`; the terms of `score_terms` | none: by splice | choose: R01.motion, R02.ch, R03.in, R04.c5, T0.obs (`deliberation_memo`, EQUAL); options: R01.motion, R04.c2, R04.c3j, R04.c4, R04.c4w, R04.c5, R04.c7 | one unmerged splice at a time in `opening_set` (free). `R08.in/1` is roster rows and edits neither file, so nothing here waits on it; `OCCASION_NARROWS` and the temperature are R08.in's if a row must touch them |
| `arrangements.yaml`, `data/arrangements.py` | all | R01.motion | R04.c3, R04.c3j | one owner: R04.c3 submits B28.04's `petition_venue` rows, and R04.c3j any row its B27 rows need, by name to R01.motion, which appends them |
| `npcs.yaml` | keys per person | — | R04.c2d (ages, `home:`), R04.c4 (members resident, S-R04.c4.01) | append-only rows keyed by person; one key set by two tracks is STOPPED |
| `references/npc_registry.yaml` | `manner:` keys | R06.ch (S-R06.01) | — | one owner |
| `loop/calendar.py` | `Date` due test; `Date.fired` | R03.in | R05.del (S-R05.06 deletes `Date.fired`) | **R03.in merges first** (fixed): S-R05.06 is taken at the last close |
| `loop/matter.py` | `matter()` | R04.c2d (the body pass, the spell) | R01.motion (the matured-term close, S-R01.motion.04); R04.c3j (the docket producer: a new function); R04.c4 and R04.c6 (provisioning and stock hunks) | one owner of the body pass; each other track names its hunk in its first commit; one unmerged splice at a time (free order) |
| `harness/storybar.py`, `strife.py`, `arc.py`, `chronicle.py`, `aperture.py` | the functions on T0.obs's and R01.readers' cards | T0.obs, then R01.readers | R01.era, R01.motion, R04.c1, R04.c2d | **T0.obs merges first, then R01.readers** (fixed: the later rows build on them); the others then add or edit by function |
| `references/test_lane_caps.yaml`, `references/season_test_suites.yaml`, `conftest.py` | lines | — | every track adding a test file; T0.in (`shipped_pin` marker), R05.del (`_build_the_layer`) | append-only; keep both on conflict; each track names its added warrant lines in its PR body |
| `references/module_contracts.yaml`, `descriptor_registry.yaml` | rows | — | the tracks whose write sets list them | by key |
| `references/troops.yaml` | rows; `contact.K`, `duel_key`, `sidearm`, `armour_tiers` | R09.mb | R04.c4/2, R04.c5 | R09.mb before `R04.c4/2` (fixed: B19.68); R04.c5 free. A PR that moves one of the four contact inputs re-runs the measure (next row) |
| `engine/engine_params/*.json` | generated | — | all | never hand-merge: take `main`'s and re-run its exporter on the merged source |
| `engine/engine_params/mb_contact.json`, `references/mb_contact/duel_grid.json` | the contact table and its fingerprint (`tools/calibrate_mb_contact.py::engine_fingerprint`: `combat_engine_v1.json`, `modules/combat/*.py`, `engine/dice_engine/*.py`) | T0.mb | R04.c5 (`modules/combat/`), R09.mb and R04.c4/2 (`troops.yaml`), R09.kernel on the SHA-256 fallback | **T0.mb first** (fixed). After it, B19.71's RE-RUN RULE binds: a PR that edits a hashed file or a contact input re-runs `calibrate_mb_contact.py` and both exporters in the same PR, declares `MOVER (fields)`, and adds the `mass_battle` lane to its run. The second of two such PRs to merge merges `main` and re-runs |
| `tools/ci_golden_modes_check.py` | the three field-golden digests; the pin vector `FIELD_PINS` | T0.mb (B52.06) | R09.mb, R04.c5g, R04.c5, R04.c4/2 | **T0.mb first** (fixed: the stale digests are re-recorded once, with their mover named). After it, a PR that moves a field digest quotes the three digests before and after and declares it; S-R09's and S-R04's closers re-record them (§1.3 (b)). A PR that changes an `EngineConfig` default edits `FIELD_PINS` in the same PR (`tests/valoria/test_field_golden_pins.py` forces it) |
| `modules/mass_battle/battle_loop.py` | by function | — | R09.mb (the shock site), R04.c5g (the nested entry, the duel window) | distinct functions; free |
| `hole_register.yaml` | rows by id | `T0.in/1` renames four rows by line; `T0.in/2` trims | all | append-only, own block only; a rename or a trim touches no other track's block |
| `requirements.yaml` | a row's `holds`/`status`/`reading`/`argv` | that row's closer | — | §1.4.2 (d); S-R06's closer deletes R-06.c and R-06.b; B22.35's own re-pin and reading lines are void (§1.3) |
| `_realm_goldens.py`, `results.json` | — | `T0.in/1` once, then closers | — | §1.3 (b) |
| permanent surface: ED ledgers, `references/id_reservations.yaml`, `references/restructure_ledger.md`, `CURRENT.md`, handoffs | — | each track appends | all | append-only, own ids only, keep both |

**Every identifier that two or more tracks' rows name** (41; read by script from the `WHERE` lines at `81e389745` and the owner cells of new rows, under this plan's track map; the first PR listed owns the function or key; a `WHERE` line that names a function loosely may hide a clash only a track's first commit reveals):

| identifier | PRs that edit it, in order (rows) | kind; order |
|---|---|---|
| `boot/realm.py::build_realm` | `R01.era/1` (B38.04), then `R04.c2d/1` (B37.19), then `R04.c6/1` (B47.08) | one function; free |
| `boot/realm.py::seat_cohorts` | `R06.ch` (S-R06.ch.04), then `R04.c6/2` (B11F1.03) | one function; free |
| `data/fixtures.py::held_reading` | `T0.obs` (B38.01), then `R06.ch` (B38.03) | one setting; **fixed** |
| `data/fixtures.py::withheld_verbs` | `R04.c7` (B26.06, B26.10, B26.13), then `R04.c4/2` (B22.23, B22.27, B22.34) | one setting; free |
| `data/verbs.py::KIND_VERB` | `R04.c4/1` (B22.31), then `R04.c4w` (B23.04) | one function; **fixed** |
| `decision/options.py::opening_set` | `R04.c3j/1` (S-R04.c3.06), then `R04.c7` (B26.08, B26.11, B26.13, B26.15), then `R04.c4w` (B23.17), then `R01.motion/2` (B51.10), then `R04.c4/2` (B22.20) | one function; free |
| `harness/aperture.py::report` | `T0.obs` (B36.17), then `R04.c2d/1` (B37.05) | one function; **fixed** |
| `harness/chronicle.py::lines` | `R01.readers` (B36.03, B36.06), then `R04.c1/2` (B38.76) | one function; **fixed** |
| `harness/chronicle.py::main` | `T0.obs` (B36.01), then `R01.readers` (B36.06) | one function; **fixed** |
| `harness/storybar.py::ARMS` | `T0.obs` (B36.01), then `R01.readers` (B36.12), then `R01.era/3` (B38.71) | one function; **fixed** |
| `harness/storybar.py::drive` | `T0.obs` (B36.01), then `R01.readers` (B36.12) | one function; **fixed** |
| `harness/storybar.py::main` | `T0.obs` (B36.04), then `R01.readers` (B36.05, B36.15) | one function; **fixed** |
| `harness/storybar.py::overlaps` | `T0.obs` (B38.02), then `R01.readers` (B36.13) | one function; **fixed** |
| `harness/strife.py::strands_block` | `T0.obs` (B36.02, B36.04), then `R01.era/1` (B38.57, B38.59, B38.64), then `R01.era/2` (B11F2.03) | one function; **fixed** |
| `loop/driver.py::_questions_at_barrier` | `R01.era/2` (B11F2.07), then `R01.motion/1` (B51.04) | one function; free |
| `loop/effects_combat.py::_eff_march` | `R04.c6/1` (B22.07), then `R04.c4w` (B23.05, B23.09), then `R04.c4/2` (B22.04) | one function; free |
| `loop/effects_information.py::_eff_create_record` | `R04.c7` (B26.07), then `R04.c4/2` (B22.22) | one function; free |
| `loop/effects_information.py::_eff_determine` | `R04.c3/2` (B50.02), then `R04.c3j/2` (B27.28) | one function; free |
| `loop/effects_information.py::_eff_give` | `R04.c3/1` (B28.02), then `R04.c4w` (B23.17) | one function; free |
| `loop/effects_information.py::_eff_open_case` | `R04.c3j/2` (B27.33), then `R04.c3/3` (B28.33) | one function; free |
| `loop/effects_information.py::_take_hold` | `R04.c4w` (B23.02), then `R04.c4/2` (B23.14) | one function; free |
| `queries/person_q.py::_bond` | `R04.c2` (B37p.02), then `R07.ch` (S-R07.02) | one function; free |
| `queries/person_q.py::deeds_judged` | `R04.c3/1` (B28.05), then `R04.c3j/2` (B27.29) | one function; free |
| `queries/person_q.py::legitimacy` | `R04.c2` (B32.07), then `R04.c3j/2` (B33.51) | one function; free |
| `queries/world_q.py::field_defender` | `R04.c4/1` (B22.29), then `R04.c4w` (B23.10) | one function; **fixed** |
| `queries/world_q.py::questions_for` | `R04.c7` (B26.12), then `R01.era/2` (B11F2.07), then `R01.motion/1` (B21s.03), then `R04.c3j/2` (B27.18) | one function; free |
| `queries/world_q.py::reception` | `R04.c2` (B32.14), then `R04.c3/1` (B28.05) | one function; free |
| `queries/world_q.py::strand_state` | `R01.era/1` (B38.64), then `R01.motion/2` (B51.05) | one function; **fixed** |
| `rosters.yaml::choice_sourced` | `R04.c7` (B26.01, B26.13), then `R04.c5` (B28.06), then `R04.c3/3` (B32.05) | append-only block |
| `rosters.yaml::contest_owed` | `R04.c7` (B26.11), then `R04.c3j/2` (B32.26), then `R04.c4/2` (B23.14) | append-only block |
| `rosters.yaml::covert_kinds` | `R04.c7` (B26.10, B26.14), then `R01.motion/1` (B39.20) | append-only block |
| `rosters.yaml::graded_tasks` | `R04.c3/1` (B28.05), then `R04.c4/1` (B22.31), then `R04.c7` (B26.09, B26.13), then `R04.c3/3` (B28.03) | append-only block |
| `rosters.yaml::observation_terms` | `R04.c2d/1` (B37.04), then `R04.c6/1` (B22.07), then `R04.c4/2` (B22.05) | append-only block |
| `rosters.yaml::occasion_answers` | `R04.c7` (B26.18), then `R08.in/1` (B51.17), then `R04.c3j/2` (B27.32), then `R04.c6/2` (B11F1.08) | append-only block |
| `rosters.yaml::record_kinds` | `R04.c5g` (B30.04), then `R04.c3/3` (B32.03) | append-only block |
| `rosters.yaml::referent_classes` | `R04.c4/1` (B22.29, B22.30), then `R04.c7` (B26.10), then `R04.c3j/2` (B32.24, B32.25), then `R04.c3/3` (B32.04), then `R04.c4/2` (B23.13, B23.14) | append-only block |
| `seam/wrappers/mass_battle.py::resolve` | `R04.c4w` (B23.09), then `R04.c5g` (B30.03, B30.05) | one function; free |
| `seam/wrappers/sigma.py::contest_input` | `R04.c3/1` (B28.02), then `R04.c2` (B32.14), then `R04.c6/1` (B22.13), then `R04.c3j/2` (B32.26), then `R04.c5` (B28.06), then `R04.c3/3` (B28.03) | one function; free |
| `seam/wrappers/sigma.py::proceeding_input` | `R04.c3/1` (S-R04.c3.07), then `R01.motion/1` (B51.01, B51.06), then `R04.c3/3` (B28.13, B28.35) | one function; free |
| `verb_table.yaml::emits_on_refusal` | `R04.c2d/1` (B37p.04), then `R01.motion/1` (B51.02), then `R04.c3j/2` (B27.13) | a key name in different verb rows: no clash |
| `verb_table.yaml::surveil` | `R04.c7` (B26.15), then `R04.c6/2` (B12c.10) | one row; free |

**1.4.10 Failure modes this design closes.**

| observed (2026-11-14 to 12-15) | rule |
|---|---|
| each branch measured on a private base; the union never read | §1.4.2 (c): a closer reads the union on `main`; a realm line names the tree it was read on |
| 14 reds with no owner | the named-reds list (T0.06); every PR runs its own lanes before it merges, so a new red has a last merger; T0.05 bisects the reds nobody owns |
| the realm hash re-pinned eight times in seven days, by several sessions | §1.3 (b): the stored realm pins are re-recorded by `T0.in/1` once and then by closers only, each naming the movers in its union |
| H-943 to H-946 each held by two rows, taken as "next free" by different authors | §1.4.5: blocks allocated before work |
| gate shas orphaned by squash merges | §1.4.4: handles and readings; merge commits only |
| ten executing verbs lost with no owner | the verb ledger; S-R05 closes last on every row |
| several tracks writing one file blind | §1.4.9: named functions and keys, one owner or a named order |
| a falsifier whose reader could not see the thing it counted (the arc base read 0 for everyone; a stance counter read the wrong label) | §1.1 observer; §1.2 pt 4's observer-repair round; T0.obs |
| a control written "0 today" that read above 0 (`war.declared`, `research`, a fought field) | §1.1 realm line: every "today" is a read count with its seeds, horizon and tree |
| a merge order checked on `DEPENDS ON` text cut short at its first tree-symbol clause, which hid 129 edges; and a range written "B41.02 to B41.12" read as its two ends, which hid a cycle through THE COUNT | §3: the whole line is read, ranges are expanded, and each edge that is not an order is named with its reason |
| a serial rule kept because it had always been there (trunk first, slate second, one close at a time) | §1.4.2: three things may order two PRs; §3.7 lists every serial constraint kept, with its evidence |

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
| **P8 stopping rule (J)** | carried, plus §1.2 pt 4 with one addition (an observer is shown to read once; a 0 from one not yet shown gets one observer-repair round first); the `shipped_pin` deselection stays as it is until THE COUNT (§1.3 (a)); no CI job is added | the addition is the maintainer's; a stronger rule is drafted for Jordan (§11 C2) |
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
| one open batch per lane; waves; v14 §8.1 to §8.3 | dropped: tracks with named functions and keys (§1.4.9), the merge order (§1.4.3) | Jordan, 2026-12-14 |
| v15's one serial trunk and "no track merges before it"; the slate repair merged second; the deletion group merged third; S-R07's close after S-R04's; closes one at a time; whole-track merge order; each PR re-reading its realm line before every merge | changed: three trunk tracks with no close and no gate, and one small PR (`T0.in/1`) ahead of the PRs that move a hash; the slate repair as a read-gate; the deletion group merges when ready; S-R07's reading waits on the PRs it reads; close readings side by side; arrows between PRs (§3) | none passed the test of §1.4.2 as written (§3.6, §3.7); Jordan, 2026-12-15, relayed: *"plan needs to maximize parallelization"* |
| v14 §7.7 merge method | carried and made a rule the coordinator enforces | squashes happened regardless |
| v14 §7.9 CI cadence (open) | decided, §1.4.7: lanes by diff; CI advisory until the tracks are built | RULED 2026-12-14 (lanes); Jordan, 2026-12-15, relayed (CI), listed in §11 C14 |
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

A track is named for the requirement most of its rows serve. A row on another track that serves the requirement is listed under *also read here*: that requirement's closer reads its line (§1.2 pt 7). **Closers read the union on `main`** (§1.4.2 (c)); a closer writes its own row and re-records the stored realm pins (§1.3).

| requirement | row today (`requirements.yaml`) | tracks that feed it (lane) | also read here (rows on other tracks) | closer | the close reading waits on |
|---|---|---|---|---|---|
| **R-01** Decisions must propagate | met (R-01.a, .b, .c `yes`, on November trees). | `R01.readers` (WR), `R01.era` (WR), `R01.motion` (WR) | B36.01, B36.02, B36.04, B36.16, B36.17 (`T0.obs`); B47.08 (`R04.c6`) | R01.motion | `T0.obs`, `R01.era/1`, `R01.readers`, `R04.c6/1`, `R01.era/2`, `R01.motion/1`, `R01.era/3`, `R01.motion/2` |
| **R-02** Decisions affect subsequent decisions | met (R-02.a, .b `yes`). | `R02.ch` (IN) | — | R02.ch | `R02.ch` |
| **R-03** Seasons tick scene by scene | met (R-03.a, .b, .c `yes`). | `R03.in` (IN) | — | R03.in | `R03.in` |
| **R-04** Strategic and management actions at differing scales | partial (R-04.b, .c3 `yes`; R-04.a, .c2 `no`; R-04.c1, .c4 to .c7 `unread`). | `R04.c2d` (IN), `R04.c3` (SC), `R04.c3j` (SC), `R04.c2` (FA), `R04.c4w` (FA), `R04.c4` (MB), `R04.c5g` (MB), `R04.c5` (PC), `R04.c7` (FI), `R04.c6` (SE), `R04.c1` (GO), `R04.c1g` (GO) | B36.07 (`R01.readers`) | R04.c2d | `R01.readers`, `R04.c1/1`, `R04.c2`, `R04.c2d/1`, `R04.c3/1`, `R04.c3j/1`, `R04.c4/1`, `R04.c6/1`, `R04.c7`, `R04.c1/2`, `R04.c3/2`, `R04.c3j/2`, `R04.c4w`, `R04.c5`, `R04.c5g`, `R04.c6/2`, `R04.c2d/2`, `R04.c3/3`, `R04.c4/2` |
| **R-05** All verbs must be built out | not met (R-05.a, .b, .c `unread`; built out reads 20, 18, 23 of 72 at seeds 0, 1, 2 at two seasons and 23, 19, 24 at four, on merged `main`; R-05.a's `corpus_run --seasons 2` ran to exit 0 in 23 min 35 s on the branch tree on 2026-12-15, its output not compared with the conjunct's `expects`; no earlier run of it had finished). | `R05.del` (IN), `R05.thread` (WR) HELD | B38.71 (`R01.era`) | R05.del | `R05.del/1`, `R01.era/3` |
| **R-06** Characters robustly built: goals, ambitions, convictions, moral values | partial (R-06.a `no`; .b, .c `unread`; .d, .e `yes`). | `R06.ch` (IN) | B38.01, B38.02 (`T0.obs`); B98.14 (`R02.ch`); B39.37 (`R04.c1`) | R06.ch | `T0.obs`, `R02.ch`, `R04.c1/1`, `R06.ch` |
| **R-07** Memories, feelings, attitudes, relationships; only imperfect knowledge | partial (R-07.a, .b `yes`; .c, .d `unread`). | `R07.ch` (IN), `R07.fi` (FI) | B32.33, B37p.01, B37p.02 (`R04.c2`); B23.18 (`R04.c4w`) | R07.ch | `R04.c2`, `R04.c3j/1`, `R07.fi`, `R04.c4w`, `R07.ch`, `R04.c4/2` |
| **R-08** Decisions not omniscient and not perfectly rational | partial (R-08.a `unread`; .b, .c `yes`). | `R08.in` (IN) | — | R08.in | `R08.in/1`, `R08.in/2` |
| **R-09** Chains of events within a scene are probabilistic | partial (R-09.a, .c, .d, .e `yes`; .b `unread`). | `R09.engine` (IN), `R09.mb` (MB), `R09.kernel` (GO) | — | R09.engine | `R09.engine`, `R09.mb` |

THE COUNT (§8) reads all nine after the last close commit. The trunk (§4.2) feeds every requirement: `T0.obs`'s base reading is what each closer quotes its delta against. Close readings run side by side (§1.4.3); only S-R05's commit is ordered, last.

### 2.2 The nine lanes and their tracks

| lane | track | what it is | serves | rows (HELD) | PRs | hash class | layer of its first and last PR (§3) |
|---|---|---|---|---|---|---|---|
| IN | `T0.in` | trunk: the named reds, the pin marker and the register | every lane (trunk) | 9 | 2 | MOVER | 0 to 1 |
| IN | `R08.in` | the slate: what a person is offered, and how he draws | R-08 | 8 | 2 | MOVER | 1 to 2 |
| IN | `R02.ch` | what was done to a person weighs on his later choices | R-02 | 4 | 1 | MOVER | 1 |
| IN | `R03.in` | a season's scenes go to what matters | R-03 | 4 | 1 | MOVER | 2 |
| IN | `R04.c2d` | bodies: death, illness, mending | R-04 | 14 | 2 | MOVER | 1 to 3 |
| IN | `R06.ch` | character: a person holds what he stands for and refuses what he holds wrong | R-06 | 11 | 1 | MOVER | 1 |
| IN | `R07.ch` | regard moves for reasons a reader can name | R-07 | 9 | 1 | MOVER | 2 |
| IN | `R05.del` | dead settings, fields and code leave | R-05 | 7 (1) | 2 | MOVER | 1 |
| IN | `R09.engine` | the draw kernel as data | R-09 | 2 | 1 | EQUAL | 0 |
| WR | `T0.obs` | trunk: the readers falsifiers count with, and the base reading | every lane (trunk) | 9 | 1 | EQUAL | 0 |
| WR | `R01.readers` | the log read as an account | R-01 | 11 | 1 | EQUAL | 1 |
| WR | `R01.era` | the era and its strands: what time it is, and who knows | R-01 | 18 | 3 | MOVER | 1 to 3 |
| WR | `R01.motion` | the world moves when nobody acts: grievance, gathering, defiance, the constitution in force | R-01 | 31 | 2 | MOVER | 2 to 3 |
| WR | `R05.thread` | threadwork | R-05 | 35 (35) | 0 | n/a | — |
| SC | `R04.c3` | the social verbs: documents, petitions, covenants, the negotiation | R-04 | 28 | 3 | MOVER | 1 to 3 |
| SC | `R04.c3j` | courts: a wrong becomes a case a judge rules on | R-04 | 22 | 2 | MOVER | 1 to 2 |
| FA | `R04.c2` | governance: seats, standing, succession, kin | R-04 | 16 | 1 | MOVER | 1 |
| FA | `R04.c4w` | war and land: the beaten side leaves; land changes hands | R-04 | 12 | 1 | MOVER | 2 |
| MB | `T0.mb` | trunk: the contact table and field goldens | every lane (trunk) | 3 | 1 | MOVER | 1 |
| MB | `R09.mb` | the mass-battle calibration reads its targets | R-09 | 6 | 1 | MOVER | 2 |
| MB | `R04.c4` | armies and war: lords raise armies and a war is fought | R-04 | 44 | 2 | MOVER | 1 to 3 |
| MB | `R04.c5g` | the squad grid: a squad fights on the field's grid | R-04 | 7 | 1 | MOVER | 2 |
| PC | `R04.c5` | the duel: a challenged man fights | R-04 | 19 | 1 | MOVER | 2 |
| FI | `R04.c7` | inquiry: an inquiry ends | R-04 | 23 | 1 | MOVER | 1 |
| FI | `R07.fi` | knowledge stays imperfect: tellers choose, notices are drawn | R-07 | 7 | 1 | MOVER | 1 |
| SE | `R04.c6` | settlements: grain moves to a short town or people thin | R-04 | 32 | 2 | MOVER | 1 to 2 |
| GO | `R04.c1` | the seat: a player at a seat changes others' seasons and can read how | R-04 | 21 | 2 | EQUAL | 1 to 2 |
| GO | `R04.c1g` | the Godot seat (in `valoria-game`) | R-04 | 1 | 1 | n/a | other repository |
| GO | `R09.kernel` | the kernel in Godot (in `valoria-game`) | R-09 | 2 | 1 | n/a | other repository |

S-R04's close is R04.c2d's (one row, S-R04.c4.03, sits with that closer); THE COUNT (§8: 13 rows) is lane IN's.

## 3. The parallelism analysis

The controlling objective (Jordan, 2026-12-15, relayed: *"plan needs to maximize parallelization"*) is the shortest elapsed time to a playable, NERS-compliant game. This section starts from one test, prints the graph it leaves, and accounts for every serial rule the first draft carried: deleted, or kept with its evidence. Every figure here is the output of a script over this plan's own track map; the outputs are kept verbatim in the review folder's `CHECKS.md` until adoption.

### 3.1 The test, and the graph it leaves

**Only three things may order two PRs** (§1.4.2): a row that needs another row's code; one function or key with two editors where one edit builds on the other; a reading that needs another track's output. The first two give arrows (B merges after A). The third gives a read-gate (§3.9) and never an arrow.

38 PRs in this repository and 2 in `valoria-game`. One arrow is a rule: a PR that moves a hash merges after `T0.in/1` (three rows: the named-reds list, the pin marker with the one base re-record, the hole ids); it is not listed row by row below. The other arrows come from the rows: each is a `DEPENDS ON` of a v14 row (read from the whole line at `81e389745`, ranges expanded), a fixed order on one function (§1.4.9), or an order a new row's card states. **Checked: no cycle** (a strongly-connected-component search over all 78 arrows, the rule arrows included).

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

**Layers** (a PR sits one layer below the deepest PR it waits on; PRs in a layer are independent of one another and merge in any order, each as soon as it is ready):

| layer | PRs | width (this repository) | rows |
|---|---|---|---|
| 0 | `R09.engine`, `T0.in/1`, `T0.obs` | 3 | 14 |
| 1 | `R01.era/1`, `R01.readers`, `R02.ch`, `R04.c1/1`, `R04.c2`, `R04.c2d/1`, `R04.c3/1`, `R04.c3j/1`, `R04.c4/1`, `R04.c6/1`, `R04.c7`, `R05.del/1`, `R06.ch`, `R07.fi`, `R08.in/1`, `R09.kernel` (other repository), `T0.in/2`, `T0.mb` | 17 | 148 |
| 2 | `R01.era/2`, `R01.motion/1`, `R03.in`, `R04.c1/2`, `R04.c1g` (other repository), `R04.c3/2`, `R04.c3j/2`, `R04.c4w`, `R04.c5`, `R04.c5g`, `R04.c6/2`, `R07.ch`, `R08.in/2`, `R09.mb` | 13 | 146 |
| 3 | `R01.era/3`, `R01.motion/2`, `R04.c2d/2`, `R04.c3/3`, `R04.c4/2` | 5 | 67 |

### 3.2 The graph between rows

Over the 378 scheduled rows (HELD and close-time rows left out) the longest chain of rows that need one another is **16 rows**, all inside one track: B22.02 → B22.18 → B22.19 → B22.20 → B22.21 → B22.22 → B22.23 → B22.24 → B22.25 → B22.26 → B22.27 → B22.32 → B22.33 → B22.34 → B23.13 → B23.14. 158 rows need no other scheduled row; 255 sit within three steps of one. A chain inside a track costs no waiting on another session: one session builds it in order on its own branch. What costs waiting is a row that needs a row of another track, and those are the arrows of §3.1.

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

### 3.5 The bottlenecks, and what was done about each

| bottleneck | device | effect |
|---|---|---|
| every PR waited on a trunk close, which waited on three tracks | **no trunk close.** Each thing the close stood for has its own home: the base reading is taken by `T0.obs` on its branch; the stale pins are re-recorded once by `T0.in/1`; the reds are named by T0.06; the contact table and field goldens are `T0.mb`'s | no PR waits on a trunk close; EQUAL PRs wait on no trunk row they do not need |
| 22 PRs waited on the slate repair to merge, and it had no fallback | **the slate repair is a read-gate**: it is five roster and fixture rows and edits no function another track edits, so it orders readings, not merges | PRs merge when their lanes are green; their lines are read once the slate is on `main` |
| the two longest sessions held 49 rows each | **each split into two tracks along its batches**: `R01.motion` into `R01.era` and `R01.motion`; `R04.c3` into `R04.c3` (the social verbs) and `R04.c3j` (the courts); and `R04.c5`'s squad grid into `R04.c5g` | the hand-offs between them are small PRs (`R01.era/1`, 9 rows; `R01.era/2`, 7; `R04.c3j/1`, 2); the rest run side by side |
| R01.readers (18 rows) stood in front of four tracks, each of which needed a different row of it | **the seven reader rows other tracks wait on moved into `T0.obs`** (B36.01, .02, .04, .16, .17, B38.01, .02), beside T0.02 and T0.04 | `R06.ch`, `R01.era/1`, `R04.c1/1` and `R04.c2d/1` wait on a 9-row EQUAL PR; the base reading is taken with the close classifier it will be compared on |
| closes were serial and each re-ran 37 conjunct commands | **a close is a reading and a small commit**; readings run side by side; each distinct command runs once; a nine-row reading is shared by sha (§1.3) | the close tail is one step wide, not nine |
| every merge re-read its realm line on the merged tree | **a reading stands until a PR that edits the same function merges** (§1.4.2 (c)) | merges are not a queue |
| `R01.motion/1` was "the track less two rows" (47 rows) in front of R07.ch and R04.c1/2 | `R01.era/1`: the nine rows those two need, and that `R01.motion/1` needs | they wait on 9 rows |
| every track waited on the whole of another track (first draft, kept) | **a small first PR** holding only what others wait on: `R04.c3/1` (4 rows), `R04.c4/1` (4), `R04.c6/1` (7), `R08.in/1` (5), `T0.in/1` (3) | a dependant waits on a few rows, not on forty |
| one function edited by two tracks (first draft, kept) | **one owner**: `_eff_succeed` to R04.c2, `matter()` to R04.c2d, the Won fold to R04.c4w | three fixed orders between tracks removed |
| R04.c3/1 waited on T0.in for the `test_cr27_lie` repair | B52.03 moved to `R04.c3/1`, beside the row that needs it | one arrow removed |
| a blind reader discovered at a close costs a repair round (first draft, kept) | **the observer repairs land in the trunk** (T0.02, T0.04), each shown to read on a planted positive | every close starts with readers that can see |

**Rows moved by this version** (55; each keeps its handle and `FORK:` text): to `T0.obs`: B36.01, B36.02, B36.04, B36.16, B36.17, B38.01, B38.02; to `R04.c3`: B52.03; to the new track `R01.era`: B11F2.03, B11F2.06, B38.04, B38.05, B38.57, B38.58, B38.59, B38.60, B38.62, B38.63, B38.64, B11F2.02, B11F2.05, B11F2.07, B11F2.08, B11F2.09, S-R01.motion.02, B38.71; to the new track `R04.c3j`: S-R04.c3.01, S-R04.c3.02, S-R04.c3.03, S-R04.c3.04, S-R04.c3.05, S-R04.c3.06, B27.13, B27.17, B27.18, B27.26, B27.28, B27.29, B27.32, B27.33, B27.34, B32.22, B32.24, B32.25, B32.26, B33.51, B44.02, B98.93; to the new track `R04.c5g`: B30.01, B30.02, B30.03, B30.04, B30.05, B30.06, B30.07. **Rows moved by the first draft and kept** (17): B38.01 to `T0.obs`; B37.11 to `R04.c5`; B37.12 to `R04.c5`; B22.13 to `R04.c6`; B47.08 to `R04.c6`; B36.07 to `R01.readers`; B39.37 to `R04.c1`; B28.14 to `R04.c3`; B98.92 to `R04.c3`; B32.33 to `R04.c2`; B37p.02 to `R04.c2`; B23.18 to `R04.c4w`; B23.13 to `R04.c4`; B23.14 to `R04.c4`; B44.02 to `R04.c3j`; B37p.04 to `R04.c2d`; B37p.05 to `R04.c2d`. **Rows moved by the first fold and kept** (8): B51.21 to `R01.motion`; B38.71 to `R01.era`; B51.13 to `R01.motion`; B51.14 to `R01.motion`; B41.06 to `R04.c1`; B37p.01 to `R04.c2`; B28.03 to `R04.c3`; B98.14 to `R02.ch`.

### 3.6 Every serial rule, put to the test

| rule (v15, or the first draft) | verdict | why |
|---|---|---|
| trunk first: no PR merges before the trunk closes | **deleted** | It is a rule of the plan, not of CI (`main` has no required check). What it protected has a narrower home: the base reading (`T0.obs`, on its own branch), the one base re-record of the stale pins (`T0.in/1`, before hash-moving PRs: kept below), the owner of each red (T0.06). An EQUAL PR harms none of them |
| the slate repair merges second | **changed to a read-gate** | `oblige` is about half of all acts today (48.3%, 60.5%, 49.9% of attempted acts at seeds 0, 1, 2, two seasons), so a realm line read before the repair is read on a slate about to change: the READING waits. `R08.in/1` edits roster rows and one fixture value, no function of `choose.py` or `options.py`, so no merge needs to follow it except the rows that need its roster rows |
| each PR merges `main` and re-reads its realm line before every merge | **deleted** | No row needs it. A reading names its tree and stands until the same function is edited; the closer's union reading is the integration test |
| PRs merge one at a time | **deleted** | git merges are atomic; nothing else requires a queue once the re-read is gone |
| closes one at a time | **changed** | The reason was that each re-records the pins. The reading is separate from the commit: readings run side by side; a close commit merges `main` and re-records again if another landed first (minutes) |
| S-R05's deletion group merges third | **deleted** (first draft) | an economy, not a dependency. Three names other tracks' rows read were moved out of it to the closing group, so "no other track names its fields" is now true (checked against the carried texts: `removal_arm`, `telling_privacy` with `confidence.broken`; `nerve_gain`'s one reader row is deferred) |
| S-R07 closes after S-R04 closes | **changed to the PRs it reads** | R-07.c needs a fought field and the loser's write (`R04.c2`, `R04.c4/2`, `R04.c4w`), and B98.48 a pronounced sentence (`R04.c3j/1`); not S-R04's re-record |
| whole tracks merge in a partial order | **changed to arrows between PRs** (first draft) | §3.5 |
| S-R05 closes last | **kept** | §3.7 |
| THE COUNT after all nine closes | **kept** | §3.7 |
| only closers re-record pins | **kept for pins no lane reads; changed for pins a lane reads** | §1.3 (b), (c). It orders no two tracks |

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

### 3.10 The long sessions: what was split, and what can still be

A track was split only along a cut that leaves each part with its own rows' edges inside it or pointing one way. The splits made:

| was | now | the hand-off |
|---|---|---|
| `R01.motion`, 49 rows | `R01.era` (18 rows: the era, strands, who holds a seat and who knows it, the flow instruments) and `R01.motion` (31 rows: grievance, gathering, defiance, the constitution, the strife-supply rows) | `R01.era/1` (9 rows) merges first: B51.01, .04, .05, .06 and .51 need B38.57, .04, .64, .59 and .58; `R01.motion/2`'s B51.05 needs B11F2.07 (`R01.era/2`). No row of `R01.era` needs a row of `R01.motion` |
| `R04.c3`, 49 rows | `R04.c3` (28 rows: documents, petitions, covenants, the instruments registry, the negotiation) and `R04.c3j` (22 rows: the docket, proceedings, sentences, pardons) | none by merge: the two share files and no function. Three readings cross: B27.17 waits on the registry, B28.31 and B28.36 on the docket (read-gates) |
| `R04.c5`, 26 rows | `R04.c5` (19 rows: the duel) and `R04.c5g` (7 rows: the squad grid, B30.01 to .07) | none: the grid's rows form a component of their own and edit `modules/mass_battle/`, which the duel does not |
| `R01.readers`, 18 rows | `T0.obs` (9 rows) and `R01.readers` (11 rows) | `T0.obs` first: the later reader rows build on B36.01 and B36.04 |

**Still long, and why.** `R04.c4` holds 44 rows, and 28 of its second PR's 40 form one connected component (the levy, the organising verbs, the field and the siege, with the 16-row chain of §3.2 inside it): one session must build it in order. The other 12 rows of that PR fall in 8 small components (B22.11, B22.12, B39.19; B22.01, B98.57; B98.39, B98.40; the rest single rows) and could be a second seat. `R04.c6`'s second PR is 24 rows in 17 components, the largest of 4 (B11F1.08, B11F1.09, B11F1.10, S-R04.c6.05): it can be cut almost anywhere. `R04.c7` is 23 rows with one component of 14 (the inquiry verbs in order). **The device:** a session that is running long tells the coordinator, who opens a second session on one of these components with a new disjoint id block (§1.4.5); the cut is by component, so no arrow is added. No such split is made in advance, because row counts are a proxy for session length and nothing has been measured.

### 3.11 No device used here breaks a rule of CLAUDE.md

| device | the rule it could break | why it does not |
|---|---|---|
| the named-reds list | no guard whose subject is process (§0.1 pt 5); no standing document (§0) | it is a reading written into one commit's body, not a test, a tool or a file under `registers/`; nothing parses it; it dies with the trunk |
| the base reading | no standing document | written into the body of `T0.obs`'s commit; closers quote it; no file holds it |
| read-gates; realm lines read after a merge | nothing ships inert or turned off (§0.2) | the mechanism ships on and its switch lands in the same row (§1.2 pt 1); what waits is the reading, and a 0 still gets one repair round and then the revert |
| lane-scoped merges and closes | the suite is a close step, at most once (§0.4) | it is §0.4's own rule: run the lane where a lane owns the edit. The full gates run twice in the whole plan: T0.06 and THE COUNT |
| CI advisory | CI is the authoritative tier (§8) | §8 also records that `main` has no required check; the plan edits no workflow and disables no job; the posture is listed for Jordan (§11 C14) |
| the coordinator telling a session a row has landed | no self-scheduling, no polling of an outside service (§11) | `send_message` to our own sessions is permitted; the coordinator arms no timer and ends its turn between merges; each track session's `methodology-execute` arms the one 20-minute checkpoint timer §11 allows |
| 26 tracks under one plan | one active plan per lane (§2) | this plan is, on adoption, the one plan of all nine lanes; a track is a position of it, not a plan |
| a PR re-recording a pin its lane reads | a re-pin only after the covered code is shown to have moved (§7); re-pins by group (§2) | the PR that re-records is the PR that moved the code, and says so; the stored realm pins stay with the closers and their groups (§1.3 (e)) |
| the two audit rows and the audit conditions | change only what was requested; no audit-of-fixes round (§0) | folded once, on Jordan's word; findings that sit on no row of this plan are listed, not scheduled (§14) |

### 3.12 What maximal parallelism costs

Three costs, each listed for Jordan with a recommendation (§11 C4, C14):

1. **More merge-conflict surface.** 26 branches open at once over `data/fixtures.py` (17 tracks by their `WHERE` lines), `rosters.yaml` (16) and `queries/world_q.py` (13). Each conflict is textual and local, but each costs the later session a merge of `main`.
2. **More sessions at once.** 26 against v15's nine: more to pay for and more status lines for one coordinator to read.
3. **Later detection of a cross-lane regression.** A PR runs its own diff's lanes; a break it causes in a lane it does not run is seen at the next close whose union diff reaches that lane, or at THE COUNT. The first draft's serial re-reads would have seen it sooner, at the price of the queue.

### 3.13 What these checks cannot see

- **Edges are read from `DEPENDS ON` lines and from what a card states.** The whole line is read: the first cross-check cut each line at its first `EXISTS-IN-TREE` clause and so missed 129 edges to open rows. Reading the whole line also picks up handles named in passing; the ones that are not orders are listed with their reason in the check output. A range written with both ends in full ("B41.02 to B41.12") is now expanded; the first draft read only its ends, which hid B41.13's edges to rows at THE COUNT. `GATE:` lines are read as well and reported apart.
- **A clause that names a batch and no handle** ("V12 Batch B12c (`distance_step`)") is not an edge. §9.2 lists the 52 such clauses on scheduled rows whose batch still has open rows, with the symbols each names and whether they are in the tree.
- **A clash on a function is seen only if a `WHERE` line names the function.** A row whose `WHERE` names a file alone can hide one; §1.4.9's first-commit rule is the backstop.
- **New rows have no `WHERE` or `DEPENDS ON` text.** Their edges are the ones their cards state, written by hand.
- **No session length is known.** Layers count merges, not hours; the long poles are named by row count, which is a proxy.

## 4. Orchestration

### 4.1 How the coordinator runs the lanes

One session holds the coordinator's role. It builds nothing; it opens sessions, lands claims, merges PRs as they become ready, passes word between sessions, and reads status lines.

1. **Adopt** (§12): the adopting commit lands the id blocks, retires v15 and the folded proposal files, and writes the ledger rows. Nothing below starts before it.
2. **Claims.** Before a lane's first session starts, the coordinator lands **one claims commit on `main` for that lane**: one in-flight row per track of the lane in `registers/handoffs/HANDOFF_<LANE>.md`'s Open table, keyed by the track's handle (`R04.c3`). A session finds its row on `main` and stops if the row names another session. A lane may hold several in-flight rows, one per track. A conflict with a sibling is `STOPPED` and reported, never a silent rebase.
3. **One session per track, all 26 on day one** (§3.4), opened with `create_session` (not denied by `.claude/settings.json`; CLAUDE.md §11; each session runs in its own container on its own clone): prompt `/methodology-execute Lane <L> Track <t>`, with the lane, the base sha (`main`'s tip), the track's id blocks (§4.5), its PRs and what each waits on (its card in §7). A session of a track with several PRs opens each from `main`'s tip after its earlier PR has merged. The coordinator may correct a session with `send_message` and reads each status line (`NEXT`, `COMPLETE`, `STOPPED`).
4. **Merging.** A PR is ready when the four conditions of §1.4.3 hold; its session says so in its status line, with the four quoted. The coordinator checks the arrows against §3.1 and merges with `gh pr merge --merge` only (never squash, never rebase). There is no queue: ready PRs merge in whatever order they are ready. `gh pr merge` is not on the settings allow list, so each merge may ask for a permission: that is the coordinator's one standing cost per PR `[UNVERIFIED: not tried in the coordinator's permission mode]`.
5. **Passing word.** When a PR merges, the coordinator tells (`send_message`) each session that has an arrow or a read-gate on one of its rows, by handle. A session with an open read-gate reads its line then, and reports the reading.
6. **Between merges** the coordinator ends its turn. It arms no timer, no check-in and no poll of an outside service (CLAUDE.md §11); it does not read CI (§1.4.7). The 20-minute `ScheduleWakeup` that §11 allows belongs to a `methodology-execute` run and is armed by each track session's own skill to checkpoint its own worktree; the coordinator runs no such run and arms none. Jordan brings a CI failure or a review back himself.
7. **A `STOPPED` session** is answered by the coordinator from this plan: a clash §1.4.9 does not list gets an order; an exhausted id block gets a new disjoint block; a session running long gets a second seat on one of §3.10's components; a row that needs a Jordan answer waits with its §11 item and the track goes on without it.
8. **Closes** (§1.4.3): as soon as every PR that feeds a slice has merged, the coordinator tells the slice's closer (§5). Several closers may be reading at once. Each runs one `methodology-close` on its slice's lanes, reads its realm lines at 4 seasons, takes or quotes the row readings §1.3 names for its sha, quotes the L and D delta against the base reading, and lands its close commit: its own row, the pin re-record, its slice deleted from this plan. S-R05's is told last.

### 4.2 The trunk: what every lane needs in order to start

**Outcome.** Nothing new happens in the realm. The readers later falsifiers count with can see what they count; the base reading every close quotes its delta against is recorded; every red on `main` has a name against it; the stored pins are re-recorded once, so the next movement of one means something; the contact table and field goldens are true to the engine; the ids are landed (by the adopting commit). **It is not a green CI and it is not a gate:** there is no trunk close, and the only PR others wait on because of the trunk as such is `T0.in/1`, for PRs that move a hash (§3.7).

| part | lane | rows | what it leaves | who waits on it to merge |
|---|---|---|---|---|
| `T0.obs` | WR | B36.01, B36.02, B36.04, B36.16, T0.02, T0.04, B36.17, B38.01, B38.02 | the L and D reader (absent today), calling `read_arcs` with `on_thrust=ambition_thrusts(w)`; the regard reader (`RegardParts` per pair, season against season); the readers other tracks build on; each row of each reader shown to read once on a planted positive, quoted in the PR body; **the base reading** | `R01.readers`, `R01.era/1`, `R06.ch`, `R04.c1/1`, `R04.c2d/1` (rows of theirs build on its rows) |
| `T0.in/1` | IN | T0.06, B52.01, B52.02 | the named-reds list; every realm literal behind the `shipped_pin` marker or made a control; the 13 stored pins and `results.json` re-recorded once, their stale movers named; the four duplicated hole ids renamed by line | every PR that moves a hash (the rule arrow); `R03.in` (S-R03.03 cites a renamed row) |
| `T0.in/2` | IN | B52.04, T0.03, T0.05 | `test_cr37_deposition` repaired or its mover reverted; the register trimmed; every red the list marks unowned bisected to its mover, then repaired or the mover reverted | nothing |
| `T0.mb` | MB | B52.05 with B19.71, B52.06 | the contact table and the duel grid re-measured and exported once (`export_mb_contact.py --check` refuses today); the field goldens' mover bisected and the goldens re-recorded; the partition file re-run after the export | `R09.mb`, `R04.c5`, `R04.c5g` (one key each: the table, the field digests) |

**The base reading** (`T0.obs`, on its own branch, after its rows and before it merges; the tree is the adopting commit plus EQUAL harness readers, so the realm read is the adopted realm): the L and D tables at 4 seasons × seeds 0, 1, 2 with each row's spread across seeds (the noise band's base); the arc base above 0; and the aperture reading at 4 seasons that §5 and §6 quote as "today", re-taken. It is written into the body of `T0.obs`'s commit, so `git log` carries it, and is quoted from there. `T0.in/2`'s reverts and `T0.mb`'s re-measure are movers against this base like any other, declared in their own PR bodies.

**The same reading on merged `main` today** (`e041d6b`, with no reader yet, so the aperture half only): at 4 seasons, seeds 0, 1, 2: acts 1,867, 1,889, 1,879; verbs executed 32, 29, 31 of 72; `war.declared` 2, 1, 2; `field.won + field.lost` 1, 0, 0; `field.unopposed` 1, 1, 2; `person.died` 0, 0, 0; `transfer.made` 0, 0, 0; `case.opened`, `matter.determined`, `petition.carried`, `succession.claimed`, `stance.moved`, `conviction.moved`, `army.recruited` 0 at every seed. The files are kept in the review folder until adoption.

**The named reds on the branch tree today.** One run of every lane on the branch tree at `8e3b90c` (2026-12-15, `PYTHONHASHSEED=0`, four cores; this is the reading T0.06 re-takes on the adopting commit). `python -m pytest tests/valoria -q -n auto`: 8 failed, 1119 passed, 2 xfailed in 481.51s (0:08:01) (wall 482 s). `python -m pytest engine/season/tests -q -n auto --dist worksteal`: 48 failed, 3609 passed, 1 xfailed in 2196.12s (0:36:36) (wall 2197 s). `python -m pytest engine/tests -q`: 931 passed in 2.92s (wall 3 s). 56 tests are red; 11 of them are stored realm pins, which lane runs and CI deselect. Every red, with its owner or the ruling that declares it (commit ids from PR #688's bisect table; a shallow clone cannot open them):

| test file | tests red | owner | why it is red, or the ruling that declares it |
|---|---|---|---|
| `tests/valoria/test_export_mb_contact.py` | 3: `test_round_trip_is_clean`, `test_a_hand_edit_fails_check`, `test_a_changed_duel_engine_fails_check` | B52.05 (`T0.mb`) | the stored duel fingerprint is not the engine's; the re-measure and export repair it |
| `tests/valoria/test_mass_battle_partition.py` | 2: `test_partition_same_cells_inside_sampling_band[attacker]`, `test_partition_same_cells_inside_sampling_band[defender]` | B19.67, B19.68 (`R09.mb`) | row 1, both roles: DECLARED red under `ED-MB-0104` (`HANDOFF_MB.md`, Open row 1) |
| `tests/valoria/test_mass_battle_partition.py` | 1: `test_shape_one_rank_loses_more_than_wins` | B19.67, B19.68 (`R09.mb`) | row 2: moved by PR #659, the nominal grid (`9dd9455b7`; PR #688's bisect); not on the `ED-MB-0104` list, but `HANDOFF_MB.md`'s nominal-grid row (`ED-MB-0102`) routes the partition rows to B19.67 and .68 |
| `tests/valoria/test_mass_battle_partition.py` | 1: `test_size_two_to_one_smaller_wins_some` | B19.67, B19.68 (`R09.mb`) | row 3: DECLARED red under `ED-MB-0104` |
| `tests/valoria/test_mass_battle_partition.py` | 1: `test_no_certain_matchup_through_resolve_field` | B19.67, B19.68 (`R09.mb`) | row 5: DECLARED red under `ED-MB-0104` |
| `engine/season/tests/test_season_shape.py` | 3: `test_a_verb_is_graded_by_a_contest_or_by_its_task_draw_and_by_nothing_`, `test_w0_the_row_shape_cannot_grow_quietly`, `test_w5_the_alignment_table_is_swept_at_three_points_and_every_flip_is` | T0.05 (`T0.in/2`); B52.02 for the duplicate hole ids | bisected by PR #688 to PR #677 (`81e389745`): the row count, the alignment sweep, graded-by-contest |
| `engine/season/tests/test_claim_fade_as_read.py` | 1: `test_season_one_log_holds_no_fade_events` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_go07_canonical_digest.py` | 2: `test_go07_control_the_build_world_old_digest_is_unmoved`, `test_go07_control_the_world_did_not_move_only_its_digest` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_strife_credit.py` | 1: `test_the_realm_reaches_commensurate_at_the_value_given_and_never_at_th` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_strife_execution.py` | 5: `test_fight_forms_for_the_holder_on_a_held_party_as_crime_and_the_fold_`, `test_fight_forms_for_the_holder_on_a_held_party_as_crime_and_the_fold_`, `test_control_the_release_of_the_detain_withdraws_the_formation[arrest]`, `test_control_the_release_of_the_detain_withdraws_the_formation[capture` and 1 more | T0.05 (`T0.in/2`) | they fail at `fight` formation on the held party; red before PR #682; never bisected |
| `engine/season/tests/test_cp_t03_08_tend_on_the_wounded.py` | 1: `test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_obli` | UNOWNED BY ANY ITEM (placed by T0.05, `T0.in/2`: left red; for a closer or a ruling) | measured seed-0 realm reading `(40, 9)` against `(40, 11)`; moved by the B49 squash `0e4737694` (PR #672), no single knob (swept: `rank_step` 0 reads 12, `occasion_steps` 0 reads 10, `confer_fit_weight` 0 reads 10, the rest 8 to 9); re-recording it would bake in the drop |
| `engine/season/tests/test_cp_t09_allegiance.py` | 1: `test_a_holder_with_a_sworn_man_beside_him_forms_give_of_his_territory` | T0.05 (`T0.in/2`) | bisected by PR #688 to B49.04 (`7c0108b31`), the mover of `test_cr27_lie` too: repair the fixture if the rule moved on purpose, or revert |
| `engine/season/tests/test_task_draw.py` | 1: `test_task_draw_arm_off_reproduces_the_pinned_hash` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_cr17_odds_weighting.py` | 3: `test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_a`, `test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_a`, `test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_a` | S-R08.02, S-R08.04 (`R08.in/1`) | the "largest" clause is red at every grid value until the slate is repaired |
| `engine/season/tests/test_cr27_lie.py` | 7: `test_a_lie_to_a_hearer_who_holds_nothing_deposits_a_false_value_and_le`, `test_a_lie_to_a_hearer_who_holds_the_cell_firsthand_lowers_the_liars_r`, `test_the_control_tell_to_the_same_hearer_deposits_the_true_value`, `test_at_the_control_lie_is_absent_from_the_offered_candidates_and_tell` and 3 more | B52.03 (`R04.c3/1`) | the hearer rule moved on purpose (B49.04); the fixture is repaired |
| `engine/season/tests/test_cr28_propositions_heard.py` | 1: `test_cr28_c_a_cause_he_already_holds_forms_no_commit_and_argue_still_f` | T0.05 (`T0.in/2`) | never bisected (PR #688, Since "Not bisected") |
| `engine/season/tests/test_cr37_deposition.py` | 1: `test_carried_motion_and_concurrence_strip_the_throne_by_band` | B52.04 (`T0.in/2`) | bisect; a rate over draws, or revert the mover |
| `engine/season/tests/test_cr81_realm_acquaintances.py` | 1: `test_tell_forms_for_persons_it_formed_for_none` | T0.05 (`T0.in/2`) | bisected by PR #688 to B49.04 (`7c0108b31`), the mover of `test_cr27_lie` too: repair the fixture if the rule moved on purpose, or revert |
| `engine/season/tests/test_cr81_realm_acquaintances.py` | 1: `test_control_the_step_off_is_the_parent_realm_and_no_base_claim_is_pus` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_odds_of.py` | 1: `test_an_unauthored_hearer_is_not_harder_than_a_held_one` | T0.05 (`T0.in/2`) | bisected by PR #688 to B49.07 (`c8060340e`), the mover of `test_cr37_deposition` too |
| `engine/season/tests/test_governance_build.py` | 1: `test_24d_i_a_dwelling_is_silent_again_at_b0921` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_sc_hearing_sitting.py` | 2: `test_headless_hearing_auto_twice_same_hash`, `test_scripted_player_echoing_the_npc_reproduces_the_auto_hash` | T0.05 (`T0.in/2`) | never bisected (PR #688, Since "Not bisected") |
| `engine/season/tests/test_u7_own.py` | 2: `test_14_destroy_record_is_formed_by_nobody_while_a_13_is_held`, `test_14_give_forms_once_per_known_receiver_and_never_to_the_giver` | T0.05 (`T0.in/2`) | never bisected (PR #688, Since "Not bisected") |
| `engine/season/tests/test_in10_record_operands.py` | 1: `test_in10_a_channel_confer_onto_a_held_office_deposits_no_claim_about_` | T0.05 (`T0.in/2`) | bisected by PR #688 to B49.02 (`275715691`) |
| `engine/season/tests/test_in12_arrest.py` | 1: `test_a_witness_holding_a_petition_commits_to_the_charge_it_names` | T0.05 (`T0.in/2`) | bisected by PR #688 to PR #677 (`81e389745`) |
| `engine/season/tests/test_in12_give_rung.py` | 1: `test_the_loosened_cell_forms_only_on_what_a_person_holds` | T0.05 (`T0.in/2`) | bisected by PR #688 to B49.04 (`7c0108b31`), the mover of `test_cr27_lie` too: repair the fixture if the rule moved on purpose, or revert |
| `engine/season/tests/test_scene_sequence.py` | 1: `test_one_interaction_per_scene_hash_equals_today` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_scene_store.py` | 2: `test_the_driver_holds_no_scenes`, `test_every_stored_act_answers_scene_of` | T0.05 (`T0.in/2`) | red from the merge of `main` into the PR #672 branch (`ab43f4037`), green on both tips: an interaction (PR #688) |
| `engine/season/tests/test_scene_store.py` | 1: `test_the_realm_two_season_hash_is_the_shipped_pin_and_the_run_stores_s` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_season_shape.py` | 1: `test_w15_report_py_reproduces_every_committed_artifact_byte_for_byte` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_vb_d_orders.py` | 1: `test_d1_argue_gains_the_ambitions_and_commit_does_not` | T0.05 (`T0.in/2`) | bisected by PR #688 to B49.04 (`7c0108b31`), the mover of `test_cr27_lie` too: repair the fixture if the rule moved on purpose, or revert |
| `engine/season/tests/test_in53_vacancy_need.py` | 1: `test_a_succession_names_the_tenure_closed_that_opened_it[hazard]` | T0.05 (`T0.in/2`) | bisected by PR #688 to B49.08 (`701c32b81`) |
| `engine/season/tests/test_sc01_the_bar.py` | 1: `test_the_hearing_with_zero_authored_acts_runs_twice_byte_identical[4]` | T0.05 (`T0.in/2`) | bisected by PR #688 to PR #677 (`81e389745`) |
| `engine/season/tests/test_sc02_typed_ids_and_loader.py` | 1: `test_the_wrapper_leaves_the_content_hash_where_it_was` | B52.01 (`T0.in/1`) | a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once |
| `engine/season/tests/test_sc_hearing_ballots.py` | 1: `test_a_declared_determine_resolves_through_the_proceeding_at_no_exchan` | T0.05 (`T0.in/2`) | bisected by PR #688 to PR #677 (`81e389745`) |
| `python tools/ci_golden_modes_check.py` (a tool; CI job `field-goldens`) | 3 of 3 modes `[BYTE-EXACT FAIL]` (re-run 2026-12-15) | B52.06 (`T0.mb`) | the stored field digests are stale; the mover is bisected and they are re-recorded once |
| `python tools/export_mb_contact.py --check` (a tool; no CI job runs it) | refuses: `32c4cee2531c` against `e3394cacb70c` | B52.05 (`T0.mb`) | the same stale fingerprint as the three tests above |
| R-04.c1's conjunct command (`chronicle --seed 0`) | exits 2 | S-R04's closer (`R04.c2d`) | `--seasons` became a required argument; the conjunct's `argv` is corrected when it is read |

Two tests `HANDOFF_MB.md` lists as red under the same ruling are green on this tree (`test_mass_battle_module.py::test_realm_weight_pairs_vary_by_seed`, `test_army_phase5.py::test_a_lost_army_costs_the_cohorts_at_home_their_bodies`): they are not on the list. **What a track does with this list:** nothing, unless it is named as owner. A red that is not here, in a track's own lanes, is that track's unless its open sha shows it too.

### 4.3 What a track session is given

Its lane section of §7, which is written to be read alone: the track's card (tests, hash class, functions and keys, write set, PRs, what each PR waits on by handle, what waits on it, its read-gates, its conditions from the code audit, its realm lines with their controls) and its row table. With it: §1 (the rules), its requirement's card in §5, and the id blocks below. A row's full text is read at its pointer with `git show 81e389745:workplans/<file>`. The session's first commit names the functions and keys it will edit in each shared file (§1.4.9). **What it runs:** §1.2 pt 12.

### 4.4 What a closer is given, and what a close runs

Its requirement's card in §5 (the conjuncts, the lines to read with the tracks that own them, the *also read here* rows, the PRs the close reading waits on), §1.3, and the base reading. A close runs, **each command once, concurrently**:

1. its slice's lanes: `python tools/tests_for_diff.py --base <the sha before the slice's first PR> --run`, read against the named-reds list;
2. its slice's realm lines at 4 seasons, seeds 0, 1, 2 (one aperture run serves every line that reads the aperture);
3. the row readings §1.3 names for `main`'s sha (its own row and the rows its union diff reaches; all nine at THE COUNT), unless another close has already taken them at that sha;
4. the L and D reader, for the delta against the base reading;
5. `-m shipped_pin`, before the re-record, to list which pins moved.

**The nine-row reading, measured** (2026-12-15, the branch tree at `8e3b90c`, `PYTHONHASHSEED=0`, four cores, three commands at a time; exit code as the command returned it, expectations not compared):

| conjuncts | command | seconds | exit |
|---|---|---|---|
| R-01.b | `pytest engine/season/tests/test_realm_requirements.py -q -k r01` | 66 | 0 |
| R-02.a | `pytest engine/season/tests/test_realm_requirements.py -q -k r02` | 143 | 0 |
| R-03.a | `pytest engine/season/tests -q -k test_u2_` | 453 | 0 |
| R-03.b | `headless --case NPC-088 --seasons 2 --seed 0` | 1 | 0 |
| R-03.c | `pytest engine/season/tests/test_scene_sequence.py -q` | 20 | 1 |
| R-04.a, R-04.c5, R-09.b | `aperture 2 0` | 149 | 0 |
| R-04.b | `pytest engine/season/tests/test_faction_q.py -q` | 6 | 0 |
| R-04.c1 | `chronicle --seed 0` | 1 | 2 |
| R-01.c, R-02.b | `storybar --remove --base-seed 0 1 2 --seasons 2` | 945 | 0 |
| R-04.c3 | `headless --world hearing --seed 0 --auto` | 2 | 0 |
| R-04.c4, R-07.c | `aperture 1 --seeds 0 1 2` | 126 | 0 |
| R-04.c6 | `valley` | 2 | 0 |
| R-04.c7 | `pytest engine/season/tests/test_shortest_case.py engine/season/tests/test_playable_inquiry.py -q` | 7 | 0 |
| R-01.a, R-05.a, R-06.a, R-08.a, R-09.c | `corpus_run --seasons 2` | 1415 | 0 |
| R-05.b, R-05.c | `aperture 2 --seeds 0 1 2` | 368 | 0 |
| R-06.c | `conviction_spread` | 1 | 0 |
| R-06.d | `decision_spread --decisions --seed 0` | 2 | 0 |
| R-06.e | `decision_spread --persons` | 2 | 0 |
| R-04.c2 | `governance_spine play 0 8 --world realm` | 689 | 0 |
| R-07.a | `pytest engine/season/tests -q -k a_view_raises or a_view_is_capped or r7_two_persons or wa_a_planted_claim or decision_package_never_names_world or an` | 120 | 0 |
| R-07.d | `pytest engine/season/tests/test_realm_requirements.py -q -k r07` | 4 | 0 |
| R-08.b | `pytest engine/season/tests -q -k test_u4_the_choice_is_sampling` | 4 | 0 |
| R-07.b | `pytest engine/season/tests/test_told_by_channel.py::test_r07_realm_regard_differs_between_hearers_by_claim_not_stance_alone -q` | 117 | 0 |
| R-06.b | `pytest engine/season/tests -q -k ambitions or cast` | 263 | 1 |
| R-08.c | `pytest engine/season/tests/test_realm_requirements.py -q -k r08` | 111 | 0 |
| R-09.e | `pytest engine/tests/test_draw.py -q` | 2 | 0 |
| R-09.a | `pytest engine/season/tests/test_task_draw.py -q` | 183 | 1 |
| R-09.d | `pytest engine/season/tests/test_task_draw.py::test_converted_verb_resolves_in_at_least_two_bands -q` | 152 | 0 |

One nine-row reading, each of the 28 distinct commands run once: **30 min 29 s of wall time** with three running at a time; the commands sum to 89 min 13 s of command time. Run as the rule's words say, once per conjunct (37 runs), it would sum to 212 min 30 s: the repeats are worth 123 min 16 s. The five heaviest are `corpus_run --seasons 2` (23 min 35 s), `storybar --remove --base-seed 0 1 2 --seasons 2` (15 min 44 s), `governance_spine play 0 8 --world realm` (11 min 29 s), `pytest engine/season/tests -q -k test_u2_` (7 min 33 s), `aperture 2 --seeds 0 1 2` (6 min 07 s); together they are 72% of the command time. The plan has nine slice closes and THE COUNT, so at most ten such readings, about 5 hours of wall time in all if no two closes share a sha, and each sits beside its close's own lane run and 4-season realm lines. CI is separate and is not waited on: it runs every shard on every push (its heavy season shard took 22 min 40 s in the run the workflow file quotes). Two commands do not exit 0 today: R-03.c (`test_scene_sequence.py`: 1 failed, 6 passed; B52.01 owns the stale pin) and R-04.c1 (`chronicle --seed 0` exits 2: `--seasons` is now a required argument, so the conjunct cannot be read as written; S-R04's closer corrects its `argv`).

### 4.5 The id blocks

Landed by the adopting commit (§12 item 1). ED blocks of ten from each lane's `next_free`; hole-register blocks of twenty from H-1101. **Checked on the branch tree, 2026-12-15:** `references/id_reservations.yaml` reads `next_free` MB 105, PC 74, FI 16, SC 57, FA 59, WR 26, IN 412, GO 11, SE 66 and holds no `track_blocks:` map; the highest id in each lane's ledgers is MB 104, PC 73, FI 9, SC 56, FA 58, WR 25, IN 411, GO 10, SE 65, so no id inside any block is taken; the hole register's highest id is H-951 and the highest any v14 file cites is H-1030. v15's blocks are kept as they were; the trunk tracks and the three tracks this version adds take new blocks at each lane's end. The adopting commit re-reads every `next_free`; if one has moved, it shifts that lane's blocks up past it before writing them.

| track | lane | ED block | hole block | | track | lane | ED block | hole block |
|---|---|---|---|---|---|---|---|---|
| T0.in | IN | IN-0412..0421 | H-1101..1120 | | R04.c4w | FA | FA-0070..0079 | H-1301..1320 |
| T0.mb | MB | MB-0125..0134 | H-1541..1560 | | R04.c5 | PC | PC-0074..0083 | H-1321..1340 |
| T0.obs | WR | WR-0056..0065 | H-1561..1580 | | R04.c5g | MB | MB-0135..0144 | H-1621..1640 |
| R01.readers | WR | WR-0026..0035 | H-1121..1140 | | R04.c6 | SE | SE-0066..0075 | H-1341..1360 |
| R01.era | WR | WR-0066..0075 | H-1581..1600 | | R04.c7 | FI | FI-0016..0025 | H-1361..1380 |
| R01.motion | WR | WR-0036..0045 | H-1141..1160 | | R05.thread | WR | WR-0046..0055 (reserved, unused while HELD) | H-1381..1400 (reserved) |
| R02.ch | IN | IN-0422..0431 | H-1161..1180 | | R05.del | IN | IN-0452..0461 | H-1401..1420 |
| R03.in | IN | IN-0432..0441 | H-1181..1200 | | R06.ch | IN | IN-0462..0471 | H-1421..1440 |
| R04.c1 | GO | GO-0011..0020 | H-1201..1220 | | R07.ch | IN | IN-0472..0481 | H-1441..1460 |
| R04.c1g | GO | GO-0021..0030 | none (other repository) | | R07.fi | FI | FI-0026..0035 | H-1461..1480 |
| R04.c2 | FA | FA-0060..0069 | H-1221..1240 | | R08.in | IN | IN-0482..0491, FA-0059 | H-1481..1500 |
| R04.c2d | IN | IN-0442..0451 | H-1241..1260 | | R09.engine | IN | IN-0492..0501 | H-1501..1520 |
| R04.c3 | SC | SC-0067..0076 | H-1261..1280 | | R09.mb | MB | MB-0115..0124 | H-1521..1540 |
| R04.c3j | SC | SC-0057..0066 | H-1601..1620 | | R09.kernel | GO | GO-0031..0040 | none |
| R04.c4 | MB | MB-0105..0114 | H-1281..1300 | | | | | |

`next_free` after the blocks land (if unchanged at adoption): IN 502, WR 76, GO 41, FA 80, SC 77, MB 145, PC 84, SE 76, FI 36; hole register H-1641. Rows that take ids from these blocks: the writ row `ED-FA-0059` (R08.in), the warrant row `ED-SC-0057` and S-R04.c3.06's row after it (`R04.c3j`, which keeps v15's SC block because those two rows are its), S-R04.c3.07's row (`R04.c3`'s new block), construe and interrogate `ED-FI-0016` (R04.c7); B41.13's freeze row and, at THE COUNT, B41.09's `halts` row (both from `R04.c1`'s GO block); and **the adopting commit's own rows** (§12 item 4).

---
