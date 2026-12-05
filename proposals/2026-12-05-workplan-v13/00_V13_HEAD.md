# Valoria master workplan v13 — the head: what v13 changes in v12, the gaps folded in, the schedule, the layer and code-size account, adoption (lane IN)

## Status: PROPOSED. **Merging the pull request that lands this directory does NOT ratify it** (the exception CLAUDE.md §2 and ED-1094 require to be loud): v12 stays the one active plan until Jordan says to adopt v13, and adoption is its own commit (§9). Reference; resolves nothing at runtime (CLAUDE.md §0.05).
## Lane: IN (cross-cutting), covering all nine lanes. The successor of `workplans/valoria_master_workplan_v12.md` (+ `_part2` … `_part44`); on adoption it retires v12's head and carries v12's remaining batch bodies unchanged except where §2 and `07_V13_ERRATA.md` say.
## Written against: HEAD `9dd9455b7` (2026-12-05, a full clone: `git rev-parse --is-shallow-repository` → false). Author: the v13 orchestrator; five lane authors (Opus) wrote parts 02 to 06; every `file:line` quoted below was observed by the command named, either by the author or by a second reader (§10 says which).

**Directory.** `00_V13_HEAD.md` (this) · `01_V13_B47_PLAN_REPAIR.md` · `02_V13_B42_PC_RESIDUE.md` · `03_V13_B43_FA_GOVERNANCE_RESIDUE.md` · `04_V13_B44_FI_WR_SE_RESIDUE.md` · `05_V13_B45_IN_SETTINGS_AND_NINE.md` · `06_V13_MB_INSERTS_AND_B46.md` · `07_V13_ERRATA.md`.

---

## 0. What v13 is, and the evidence it rests on

**The request** (Jordan, 2026-12-05): fold the gaps into v12 as v13; "not only interdependent batch sequences with an emphasis on parallel work but that layer conformance and code architecture is strongly respected and that we build as little code as possible by using clean centralized techniques."

**The basis.** Four Opus readers reviewed v12 against every open register row and every non-register open item, in parallel, each on a disjoint slice (rows H-01 to H-176; H-177 to H-352; the 204 rows minted after the plan's own 2026-11-12 evaluation; and THE NINE, the open questions, the held table, the ledgers, the handoffs, `CURRENT.md` and the remaining batches' internal soundness). Their reports are model output; **before v13 took any gap I re-ran these claims myself** (each returned what the reviewers said):

| claim | probe | result |
|---|---|---|
| `budget` still pays `budget_office_bonus` for every live `hold` | `sed -n 50,54p engine/season/decision/budget.py`; `git grep -c budget_office_bonus -- workplans/` | `b = k + offices * fx.get("budget_office_bonus")`; 0 plan hits |
| gate lines name SHAs that cannot be met | `git cat-file -t` / `git merge-base --is-ancestor` over all 244 `GATE: Batch <h> @<sha>` lines | 147 ancestors, **87 missing from the repository, 10 present and not ancestors** |
| the five own-state verbs are brute and B28 never un-brutes them | `verb_table.yaml` rows; `grep -c brute` over part35 and part35_cont | `commit`/`forgive`/`give` `brute: own`, `challenge` `brute: counterparty`, `covenant` `brute: seat`; 0 mentions in B28 |
| settings ship with no B98 position | `git grep` of `ceiling_form road_hazard self_told_floor sworn_bond telling_privacy in_confidence` over the plan | 0 hits (`ceiling_form`: one, in a count) |
| no plan file mentions puppet rulers or `architecture/PLAN.md` | `grep -ci puppet`, `grep -c 'architecture/PLAN.md'` | 0, 0 |
| B19's gate cannot pass | `python tools/export_mb_contact.py --check` | `REFUSED -- STALE CALIBRATION` (fingerprint 675c61858ef0 vs e3394cacb70c) |
| the held-table triggers fired with no item | `git log`, `grep` per row (reviewer D; B43 re-read CR-38) | fired, uncarried |

Each author then re-ran its own gaps at HEAD before writing an item; the ones that no longer reproduced were dropped with a line (§3.4), and three reviewers' calls were **corrected by the authors**: R-04.c5 clause (i) already holds (B42.07: `challenge` executed 5/3/3 at seeds 0/1/2); R-04.c7 reads green only because three observers were retired at `70b3b617b` (B44.02 restores a green one); and the budget repair is a cut, not the "count only office holds" form I first expected (B43.01: Layer 1 refuses the term by name, `04` §A.3 row 15).

**What v13 is not.** It re-opens nothing that landed and adds no feature. Its five new batches (and one block folded into B19) are residue of landed batches (a measured defect nothing carried, a ruling nothing recorded, a row of data nobody authored); the four that touch code each cut or edit one owner.

---

## 1. How v13 is run, and the rules it adds to v12's

v12 §1 stands (one invocation per batch, `/methodology-execute Batch <handle>`; the item forms; the states; `.99`; P15's deferral of every re-pin to B99). v13 adds seven rules. Each is a **reader's discipline** (CLAUDE.md §0.1 pt 5): none gets a guard.

| rule | what it says | the gap it closes |
|---|---|---|
| **V13-1 · least code, in this order** | Every item carries a `LEAST CODE:` line: (1) cut/retire, (2) a ruling by the five-step ladder with no code, (3) edit the single owner in place, (4) reuse an existing primitive, (5) new code, with the option taken and an honest line count. A value in a code-read artifact beats a branch. No new module, registry, roster, or second reader of a fact one owner holds (CLAUDE.md §8). | B12c.04 would have added `graded_amount` beside `effects_shared._scaled` (E-02): a second reader of `task_fraction` |
| **V13-2 · a `LAYER:` line** | Every item names the layer it binds, the `04` rows it read by path, and its one owner, and states that it adds no seam, import, Key-substrate or `.designs` read. Layer 1 is never edited to match code (CLAUDE.md §0.05). | ED-IN-0405 (1): the plan took `draw` against Layer 1's text |
| **V13-3 · a `PARALLEL:` line, and a gate only for a true edge** | A batch gate is a shared symbol or a read-after-write, never "merges first". Merge order is the coordinator's (v12 §7.3). Parallelism is across lanes (§4). | v12's 244 gate lines are partly merge-order edges (MB author's §6) |
| **V13-4 · a measured defect is minted with its carrier** | A row graded `measured` names, in its `cite:`, the batch item or the ledger row that owns the fix, or says `ACCEPTED, NOT BUILT` with the reopen condition (H-130 and H-139 are the model). | 19 of the 29 `measured` rows minted since 2026-11-12 had none (review C): B15's premise-check minted five, all orphans |
| **V13-5 · a revert reopens what it superseded** | A commit that supersedes a register row says so in its body (`Supersedes: H-n`); the revert of such a commit (P8's `git revert`) reopens the row in the same commit. | H-92, H-10, H-70, H-330: SUPERSEDED by B03.86's repair, which P8 reverted; four rows stayed SUPERSEDED |
| **V13-6 · a gate's SHA is the commit that deleted the boundary row** | `git log --format=%H -S"STOP. Batch <h> closes here" -- workplans` lists the commits that added or removed the row; the newest, and only when there are two or more (the oldest introduced it). Written at the expunge (v12 §2 rule 1). Deterministic; survives a squash; names no adopting commit, so it holds for v13's adoption too. | 97 gate lines unmeetable (E-01) |
| **V13-7 · a control setting has its position at the mint** | A setting shipped at control is in its batch's `DIALS AT CONTROL` AND in a B98 position in the same commit, or is set by its own batch (v12 D-22). | `ceiling_form`, `sworn_bond`, `self_told_floor`, `road_hazard` and eight rows promising "B98's sweep" (B45.03, B98.91 to .96) |

---

## 2. What v13 adds: five batches, one folded block, and the inserts into v12's

### 2.1 The new batches

Five batches, and one block folded into an existing batch: B46's four positions become B19.72 to B19.75 (B46.03 and B46.04 gate B19.67, an item of B19, and one MB batch may be open: as a batch of its own B46 would hold B19 back by its whole overhead; folded, the simulation reads +0.9 h on the calendar, §4).

Hash class and counts are the authors' receipts; "net code" counts source lines excluding tests, estimated (marked ≈).

| batch | lane | positions | what it holds | hash | net code |
|---|---|---|---|---|---|
| **B47-plan-repair** (`01`) | IN | 7 + `.99` | eight register rows say what the tree says; the held table's STOPPED rows; three ledger rows closed by the ladder and two re-stated; `rival_precedence` ships `hash`; the dangling `CURRENT.md` row; `architecture/PLAN.md` read and one `needs_jordan` row filed (never deleted by this plan); an empty part deleted; **B47.07, the funnel reading (§3.2)** | EQUAL | ≈ 0 (one fixture value; deletes a file) |
| **B42-pc-residue** (`02`) | PC | 7 + `.99` | the fight's record carries spared / left-for-dead / shaken / rallied and who prevailed (H-576, H-577); the mortal draw's helper is named for what it is (H-578); the default switch reads reach (H-590); round-choice text exported (H-759); the Perception slope held inside A-31's bound (H-575); H-576, H-579, H-581 settled by the ladder; R-04.c5 (i) read | 2 movers (behaviour) | ≈ +36 |
| **B43-fa-governance-residue** (`03`) | FA | 6 + `.99` | `budget` drops the office-bonus term (H-92, H-10, H-70, H-330); a puppet ruler, executed (H-108 residue); `faction_q.purview` cut (H-101); the governance loop's break read, then one edit or STOP (H-615, R-04.a, R-04.c2); H-353 and H-101 closed; CR-38 and CR-39 read STOPPED | 1 mover (+1 if B43.04 edits) | ≈ −35 to −50 (+35 test) |
| **B44-fi-wr-se-residue** (`04`) | FI + WR; **split at adoption** (§2.3) | 8 + 2 readings + `.99` | a confidence told and broken in computed play (H-494, H-204); the inquiry can end by a predicate (H-497, H-176, R-04.c7); a silent death keeps its classed rows (H-492); a journey's motive, designed then built (H-545, H-168); a tension's goal rows per world (H-550); an unopposed inquiry's obstacle (H-429); five rows answered by the ladder (H-546, 547, 171, 191, 198) | 1 mover + conditional | ≈ +40 (+90 test) |
| **B45-settings-and-nine** (`05`) | IN | 4 + `.99` + 6 B98 positions | alignment cells for `conceal`, `interview`, `sabotage`, `tend`, `train` (R-06.a, R-08.a); R-06.c deleted and R-06.b's false sentence corrected; eight register rows stop promising "B98's sweep"; J-10 raised as one `needs_jordan` row; B98.91 to .96; the B28 row inserts (§2.2) | 1 mover (the cells) | 0 (YAML ≈ +20 −22) |
| **B46-mb-grid-residue** (`06`), folded into B19 as B19.72 to B19.75 | MB | 4 + a reading | the ruled nominal grid gets its ledger row (ED-MB-0102); four dead grid names cut; two label reads become live-position reads | 2 conditional movers | ≈ −13 |

**Net.** The batches add about **+76 to +86 source lines** (B42 +36, B44 +40, B43.04's edit 0 to +10) and cut about **48 to 63** (B43 −35 to −50, B46 −13); B43's figure counts about 30 lines of tests removed with `faction_q.purview`, which this paragraph otherwise excludes, so the honest range for the net is **about +15 to +55 source lines**, against about +125 test lines (B43 +35, B44 +90). B43 and B46 are net cuts; B45 and B47 add none. No new module, registry, roster or guard. `[ASSUMPTION: the authors' line estimates; none was built, none measured]`.

### 2.2 Inserts into v12's remaining batches (applied at adoption, in place)

Exact texts are in the file named; none adds a batch.

| v12 site | change | text in | why |
|---|---|---|---|
| B19 | **B19.71 (new position):** re-run `calibrate_mb_contact.py run` in 20 chunks, `merge --complete`, `export_mb_contact.py`, `export_sim_params --build`; precedes B19.67; gate `export_mb_contact.py --check` exits 0 | `06` §1 | B19's own gate fails today; B19.67/.68 would calibrate against a stale table |
| B19.67 | DEPENDS ON gains B19.71 and the folded positions B19.72 to B19.75 (B46.01 to .04: ledger row, four dead names cut, two label reads made live) | `06` §1, §2 | read-after-write; one MB batch at a time |
| B20, B22 `REQUIREMENT:` | R-04.c4 / R-07.c's "above 0" reading moves from B20's close to B22's (read after B22.34) | `06` §1 | the author un-withheld `marshal` and `surrender` through `Fixtures.sweep`: realm hashes identical, fields 0 at every seed; `march` is formed and offered (6, 6, 3) and never attempted. That it holds at B22 is `[UNVERIFIED]` (`armies_at_build` does not exist yet) |
| B30.01 | clause (5): squad places are labels; the nominal grid (ED-MB-0102) applies; B30.05 gains one falsifier line | `06` §1 | Jordan's 2026-12-02 ruling (#659) post-dates every remaining block; no conflict of substance found |
| B31.20 | its GATE gains the re-measure precondition | `06` §1 | B30.09 and B39.23 edit fingerprinted files after B31.20: the duel table goes stale a third time. v12 schedules no re-measure after B31 (see §6, item 6) |
| B28.02, .03, .04, .05, .06, .08, .09, and B28's `CONTEST_OWED` line | step 0: `brute:` → `governing:`, the roster deletions, `contests:` corrected; B28.33's `IDS:` | `05` §"Inserts into v12 batches"; `07` E-05, E-13 | the loader refuses every one as written (B45's probe) |
| B98 | B98.05 → POINTER; B98.21's stop rule replaced; B98.90's heading; positions B98.91 to .96 | `05` §"B98 insertions and corrections" | `07` E-10, E-11 |
| B98.28 | GATE and DEPENDS ON name B44.07 (per-world goal rows) | `04` §"Inserts" | H-550 |
| B98.89, B37.99 | one reading line each | `04` §"Inserts" | broken confidences counted; the `life` row read once B37.10 makes natural death possible |
| B23 (:169), B38 (:71), B41 and the head's text | stale premises | `07` §2 and §3 | |

### 2.3 B44 is two batches

B44 holds FI and WR, so while it is open every WR batch (B35, B36, B37p, B38, B39) waits (v12 §7 point 1: one open batch per lane). Its author offered the split with every item's text unchanged (`04` UNDECIDED (1)); v13 takes it. **At adoption:** `B44f-fi-reach` (lane FI) = B44.01, .02, .03, .06, .08, .R1, .R2 and a `.99`, gated on B25 and B26; `B44w-wr-motive` (lane WR) = B44.04, .05, .07 and a `.99`, gated on B47 only (it reads B47.07's table; `data/goals.py` meets B38 by symbol, and B38 is WR so already serial). Position handles do not change; the two `.99` rows split the one's pins.

---

## 3. Every gap and its home

### 3.1 The map

"Home" is the item that builds, reads or records it; "ladder" = closed by CLAUDE.md §0's five steps with the reasoning in the item; "stale text" = the code is right and a row or plan sentence is wrong.

| gap (ids) | found by | home in v13 |
|---|---|---|
| the office-bonus term, four rows superseded by a reverted repair (H-92, H-10, H-70, H-330) | A, B | **B43.01** (a cut), V13-5 |
| puppet rulers (H-108 residue (1)) | A | **B43.02**: the residue's premise is stale (`off_king` declares `joint_concurrence`; a `revoke` with `keeps: []` already empties a grant while the holder stays seated); one test |
| the governance loop (H-615 parts 1, 2); `establish` (R-04.a); writ answers (R-04.c2); held row 78 | C, D | **B47.07** (the funnel) then **B43.04** (reading, then one edit or STOP) |
| H-101, H-353; `faction_q.purview` | A, C | **B43.03** (cut), **B43.05** (ladder) |
| CR-38 / CR-39; PC-22, CR-93, CR-95, CL-PERSON; seven stale carrier rows | A, D | **B43.06**, **B47.02** (`STOPPED`) |
| a fight's record (H-576, H-577), helper (H-578), switch (H-590), round text (H-759), Perception slope (H-575), H-579, H-581 | C | **B42.01** to **.06** |
| R-04.c5 (i) | D | **B42.07**: already holds (`challenge` executed 5/3/3); a reading |
| `ceiling_form` (H-430), `sworn_bond` (H-459), `self_told_floor` (H-483), `road_hazard` (H-541 to 545), eight rows promising "B98's sweep" (H-661 to 671) | C | **B45.03**, **B98.91 to .96** |
| privacy arm (H-494, H-204), window (H-224) | B, C | **B44.01**, **B44.R1** |
| the inquiry's ending (H-497, H-498, H-176, R-04.c7) | C, D | **B44.02**, **B44.R2**: the inquiry cannot be won as built (`determine` is missing from `CUT_A_VERBS`: 0 of 20 runs end; with it, 4 of 20) |
| a silent death (H-492); the unopposed obstacle (H-429); per-world goal rows (H-550); H-546, H-547, H-171 limit 1, H-191, H-198 | C | **B44.03**, **.06**, **.07**, **.08** |
| `move` / `migrate` never attempted (H-545, H-168) | C | **B47.07** → **B44.04** (design) → **B44.05** (build); `[UNDECIDED]` whether the same design serves §3.2's other verbs |
| the alignment cells (R-06.a, R-08.a); R-06.b, R-06.c | D | **B45.01**, **B45.02** |
| J-10, the five own-state verbs | D, B45 | **B45.04** (`ED-SC-0055`), the B28 inserts (§2.2) |
| stale calibration (B19's gate); the nominal grid; the R-04.c4 ordering | D, MB | **B19.71**, **B30.01** clause (5), **B19.72 to .75** (ex-B46), the B20/B22 `REQUIREMENT:` move |
| 97 unmeetable gate lines | D | `07` E-01 (applied at adoption by one rule: V13-6) |
| register rows whose text the code outran (H-314, 132, 140, 164, 119, 124, 217, 56; H-171's limit text is B44.08's) | A, B | **B47.01** |
| `rival_precedence` against Layer 1 (ED-IN-0405 (1)) | D | **B47.04** (a value; no Layer 1 edit) |
| `needs_jordan` rows answerable by the ladder (ED-IN-0351, 0403; ED-SE-0065 (4), (5)) | D | **B47.03** |
| `CURRENT.md:41`; `architecture/PLAN.md` (not in v12; Layer 1: read and a ledger row filed, not deleted); `…_part10.md` | D | **B47.05**, **B47.06** |
| stale premises in remaining items (B12c.04, B22.06/.08, B24a.06, B28.33, B35.10, B41, B23, B38, B98.05, B98.21) and head counts | A, B, D | `07` E-02 to E-12, E-20 to E-26 |

### 3.2 The one cross-lane finding: a verb offered and never attempted

Four lanes met one signature independently and no reviewer joined them: **`move`/`migrate` (formed 21 to 26, attempted 0), the governance verbs `establish`, `confer`, `revoke`, `requisition`, `dispatch`, `convene` (formed, offered, attempted 0 at seeds 0 to 2), `march` (offered 6, 6, 3; attempted 0) and `accept` (offered, never chosen).** It is **measured** for `move`/`migrate` only (B44.04: scores around zero against a top of order of 8.0; the Gumbel draw never lifts a tied zero into the person's first three; `n_scenes` is 1 to 3 for 239 of 387 releases) and **a hypothesis** for the rest. Three lanes re-deriving it, and a repair per lane, would put three owners on one fact. v13's response is the smallest one: **B47.07, one reading with no code** (a scratch wrapper on the two existing chooser functions, quoted once), classifying every such verb as (A) no term gives it value, (B) positive but beyond the scene budget, (C) refused earlier. B43.04, B44.04 and B46's `march` note then proceed from one table. If every verb is class (A) on one missing slot, one design (B44.04's) serves all and B43.04's edit is named from it. A standing "funnel instrument" is rejected (CLAUDE.md §0.1 pt 5).

### 3.3 THE NINE after v13 (`python -m engine.season.harness.register --requirements`: 3 met, 5 partial, 1 not met today; 16 conjuncts unmet)

| conjunct | v12 carrier | v13 |
|---|---|---|
| R-04.a `establish` and the five other governance verbs | none for `establish` (carrier B21 landed) | B47.07 → B43.04 (reading, then one edit or STOP); B12c, B25, B24a, B32 as in v12 |
| R-04.c2 | none (carrier B21 landed) | B43.04 |
| R-04.c5 (i) | none | B42.07: already holds |
| R-04.c7 | none | B44.02 (a green observer), B44.R2 |
| R-04.c4, R-07.c | B19, B20 | read at B22's close (§2.2) |
| R-06.a, R-08.a | none (held-table row 74: "Jordan or the CHAR content pass") | B45.01: 13 drafted values, `[ASSUMPTION; Jordan to correct]` |
| R-06.b, R-06.c | none | B45.02: R-06.b's sentence is false (`register.py:792-797` requires every conjunct `yes` before `met`, so an unread one blocks for ever); R-06.c always passes (`conviction_spread`'s `main` returns 0): deleted, `[ASSUMPTION]` |
| R-04.c1, c6; R-05; R-07.d; R-09.b | named batches | unchanged |

### 3.4 What was taken and then dropped, and what was not taken

Dropped after re-measurement (each has its line in its part): H-615 parts (3), (4), (5), (6), (8), (9) (not reproduced on the realm path, or unreachable); H-204's own code repair (`said_of` excluding `news.told`: the `unshared` slant already exists, so building it would be a second owner); `_distance_steps`, `BEHIND_LINE` (live floats, not label reads); the four symbols PR #659 deleted (gone); H-666/H-661/H-663/H-664/H-667/H-668/H-671 as sweep positions (they ship a first value, no source states a target). **Not taken:** the ~55 open flat ED rows neither v12 nor its intake carries (`07` §4); the `(slot, orig_c)` column ledger, `opening_rows: auto`, the mean-bin reads and `ADJACENT_FILE` on a wheeled body (MB: unverified deeply enough; still on HANDOFF_MB).

---

## 4. The schedule: what runs beside what

**The binding constraint is v12's own: parallelism is across lanes, never inside one** (v12 §7: the skill allows one open batch per lane's in-flight row). So the lever for parallel work is where batches sit, not how few gates they carry. Four facts follow.

1. **Where the new batches sit.** PC has nothing left in v12, so B42 opens at hour 0. FA's B43 opens before B32, B23, B33 and B40 (same lane, so before, not beside). B47 and B45 are IN, so they run one after the other with B11F2, B21s, B37 and B98/B99 (IN is not idle). WR's B44w runs before B35. MB gains no batch: B46's four positions are folded into B19 (§2.1), because B19.67 reads what they change and one MB batch may be open.
2. **The new edges.** B47 → B43 and B47 → B44w (B47.07's table); B44f → B25 and B26 (one FI batch; B44.03 and B25.03 edit one splice); B42 → B31 (B42 edits four files the contact calibration fingerprints, `calibrate_mb_contact.py:95-110`, and B31.20 is the re-measure); B43 → B35 (`decision/budget.py::budget`, B35.16) and B43 → B28 (`queries/faction_q.py`, B28.08, a neighbouring function: the hot-file rule, not a symbol edge, so this one is a lane-order convenience and may be dropped); B45 → B28 (J-10's ledger row must exist before B28 opens). Every new batch gates B98 and B99. Inside B19: B19.71, B19.72 to B19.75 → B19.67.
3. **A merge-order edge is not a gate** (V13-3). The MB author found v12's `B20 → B19` batch gate reduces to one item edge (`B19.68 → B20.23`) and `B22 → B19`, `B30 → B22` are merge-order only (`06` §6). Under the one-open-batch rule this buys nothing today (B20 cannot open while B19 holds the MB lane), so v13 **records the finding and changes no MB gate**; it matters only if the lane rule is relaxed (§6, item 5).
4. **The critic's catch, kept honest:** an earlier draft claimed the new batches landed "beside the chain, not on it". Folding B46 into B19 puts four positions on the MB chain that B32 reads (`B20 → B32`), and the simulation shows it.

**Simulation** (a list scheduler over the gates and v12's own per-batch `EST:` hours, the new batches at v12's formula 0.4 h × positions + 2.5 h (E-15), the lane rule, a concurrency cap of 6; scratch `sim.py`, not kept):

| | batches | build hours (serial sum) | makespan | critical chain |
|---|---|---|---|---|
| v12, remaining | 27 | 333.2 h | **163.6 h** | B12c → B25 → B32 → B35 → B36 → B38 → B39 → B40 → B98 → B99 |
| v13 | 33 (B44 split in two; B46 folded) | 365.8 h | **164.5 h** | the same |
| v13 + the B98 split (§6, item 4) | 34 | 368.3 h | **151.4 h** | the same, shorter tail |

**Reading.** v13 adds **32.6 build hours and 0.9 h of calendar**: the WR/FA content chain is unchanged and the new batches sit beside it, except B19's four folded positions. Five batches open at hour 0 (B12c, B19, B24a, B47, B42); B43, B45 follow B47. The chain is the WR/FA content line; shortening it is §6's decision, not this head's. `[ASSUMPTION: v12's hours estimate build time per commit; compute-bound runs (B19a's table took 8.9 h summed wall time; B19.71 repeats it) are in neither figure]`.

---

## 5. Layer conformance and code architecture

- **Layers (CLAUDE.md §0.05 table).** All five batches and the folded block edit **Layer 2** (the game code, its registries, its register) or **Layer 0** process surfaces (this plan, `CURRENT.md`, ledgers, the register). **None edits Layer 1** (B47.05 files a ledger row about a Layer 1 file and leaves the file). Where a plan decision and Layer 1 disagreed (ED-IN-0405 (1)), the code moves (B47.04), not the spec; where a Layer 1 edit would be the honest repair (the two `REF` rows, B41.03 step 4, `architecture/PLAN.md`'s deletion), it stays Jordan's (§8).
- **Single owners.** B43.01 edits `decision/budget.py` (one owner of the scene budget; `04` §A.3 row 15 names the term). B42's seam edits stay in `seam/wrappers/combat.py` and `effects_combat.py` (`04` §A.2, §C.12); the export reuses the existing battle-orders pattern. B44.02 edits one roster symbol (`harness/scenarios.py::CUT_A_VERBS`). B44.05 edits an existing `score_terms` slot reader, "no seventh term" (C3-L10). B46.03/.04 read `cell_positions()` instead of a label. Nothing re-implements a rule that lives once (CLAUDE.md §8).
- **Cuts** (the user's "as little code as possible"): the office-bonus term and its fixture and comment (B43.01); `faction_q.purview` and its two tests (B43.03); `CONTACT_REACH`, `COL_WIDTH`, `atom_max_width`, `role_at_contact` (B46.02, each read by nothing, verified by grep); R-06.c (B45.02); an empty plan part (B47.06); the `graded_amount` function v12's B12c.04 would have added (E-02).
- **Data over branches.** B45.01 is thirteen cells in the existing `tables.alignment`; B44.01 is two cells; B47.04 is one value; B44.07 re-derives the tension's rows per world, so no new `World` field.
- **No guard built** (CLAUDE.md §0.1 pt 5). The one "instrument" proposed (the funnel table) is rejected as a tool (B47.07); V13-1 to V13-7 are reader's disciplines.
- **No Key-substrate, `.designs` or `systems/*.md` input** is introduced: each item's `LAYER:` line says so, and the critic pass (§10) checked it.

---

## 6. What v13 does not decide (the questions that survive the ladder)

1. **J-03** (`release`'s class: stays owed a contest) and **J-07** (B41.03 step 4 adds a Layer 1 rule; B03.71's re-wording of Layer 1): Jordan's. The plan runs on its stated assumptions.
2. **J-10 / `ED-SC-0055`** (do `commit`, `forgive`, `give`, `challenge`, `covenant` roll?). The tree marks them brute; the plan assumed they roll; ED-IN-0379 (ratified 2026-11-18) lists them in its `INTERIM CELLS` as brute; B21.14 (merged 2026-11-25) flipped `confer` the other way. The critic pass read the interim cells as a ruling and objected that B28's inserts build against it; v13 reads them as the interim they are labelled, ships the plan's assumption (the rows roll, so B28 keeps its draws), names the one-line revert in each insert, and **asks Jordan to overrule here if he reads ED-IN-0379 as final**. B28 does not open until the row exists (B45.04).
3. **ED-IN-0405 (2)** (keep, revert `715f5f5` plus the `hangs_on` pieces of `44cdf60`, or restore SEQ edit 4), **ED-SE-0065 (2)**, **ED-PC-0064**, and every authored value (`02` B42.04/.05, `04` B44.01, `05` B45.01, `01` B47.04: D-19, ratified by each batch's merge unless its PR body holds it back).
4. **Splitting B98.** 41 of its 91 positions have owners that have landed; 31 of them are flips ready today. v12 D-22 keeps B98 whole and last so readings are taken on the full tree. Splitting off those 41 as `B98a` (gate: B45) cuts the makespan from 163.6 to 150.5 h in the simulation. It is a change to a ratified decision, so v13 states it and does not apply it.
5. **Relaxing the one-open-batch-per-lane rule** for a batch waiting on compute (B19.71's re-run is hours of wall time): a change to the skill and v12 §7 (Jordan permitted skill edits on 2026-11-23 for a stated purpose; this is not that purpose). With it, the MB gate relaxations of §4 (3) become real.
6. **After B31 the duel table is stale again** (B30.09 and B39.23 edit fingerprinted files): v12 has no re-measure after B31. B19.71 and B31.20's amended gate cover the first two; whether a third is a B99 item or a rule ("an edit to a fingerprinted file is a mover and the re-measure is B99's", consistent with P15) is for Jordan.
7. **The chain B12c → B25** is a gate in v12 (`B25` lists `GATE: Batch B12c`); no reviewer examined whether it is more than merge order. Unexamined, not endorsed.
8. **`architecture/PLAN.md`** (RATIFIED Layer 1, 2,097 lines, work items W0 to W32, named by no plan): B47.05 reads its W-items and files ONE `needs_jordan` row (`ED-IN-0406`) proposing disposal; it never deletes the file.

## 7. The open questions, after the ladder

| q | v12's assumption | v13 |
|---|---|---|
| J-03 | C: stays owed a contest | open (§6.1) |
| J-04 | A: over-cap items stand | **closed** (ladder step 2: plan form only; 40+ batches executed against over-cap items; nothing enforces the cap) |
| J-05 | merge commits where allowed, else one branch | **closed**: practice is squash-merge with the driver; V13-6 makes the gate form independent of the merge method |
| J-06 | one close per large batch | **closed** (precedent: partial closes at B12b, B16, B19, B21b) |
| J-07 | neither Layer 1 rewording lands | open (§6.1) |
| J-08 | A-80 C8 thresholds `[ASSUMPTION]` | **closed** (D-19: a drafted pick, ratified by its batch's merge) |
| J-09 | resisting arrest: body | **closed** (`verb_table.yaml`'s `arrest` row carries `governing: [attr.body.strength, attr.social.charisma]`; B29 built on it) |
| J-10 | the five verbs are not brute | **open, facts corrected** (§6.2) |
| J-SC-2 | misfit costs | **closed** (`modules/social_contest/proceeding.py:554,640`; ratified by B24p/B24's merge) `[UNVERIFIED: the PR bodies are not read, CLAUDE.md §2]` |

## 8. Held back from ratification by adoption (v12 §11.2, restated)

Unchanged from v12: canon lines and the Coup Counter wording (A-17); five sentences of the strife master (A-84); A-60's unlocated directive; `CLAUDE.md`'s preamble sentence on the engine version; GO-09's and B41.06's workflow lines; the Layer 1 `REF` rows; B03.71 and B41.03 step 4 (J-07); the 54 held entries. **Removed (spent):** the `pc_engine` seam row (B13 landed; `CLAUDE.md` §3 reads "no `sys.path` seam into a code root remains"). **Corrected:** B98's blocked count is the figure `07` E-20 prints, not 47. **Added (v13's):** every CONTENT value of §6.3; J-10 / `ED-SC-0055`; ED-IN-0405 (2); the disposal of `architecture/PLAN.md` (B47.05's one ledger row); the choice of §6.4 to §6.7.

## 9. Adoption (its own commit, on Jordan's word; not performed by this PR)

1. **Gates.** Apply `07` §1's rewrite (V13-6) to every `valoria_master_workplan_v12*.md`; re-run the census: 244 lines, 244 ancestors.
2. **Errata.** Apply `07` §2 to §3 in place.
3. **Inserts.** Apply §2.2's rows; apply §2.3's B44 split; add the new batches to the head's §14 index and to part 2's batch, serial-edge and id-block tables.
4. **Files.** `git mv workplans/valoria_master_workplan_v12.md workplans/valoria_master_workplan_v13.md`, folding §1, §2, §4 to §9 of this head into it; copy `01` to `06` into `workplans/valoria_master_workplan_v13_part1.md` to `_part6.md` (the v12 part files keep their names, as v12 §14 did for its `_cont` files); repoint the four citations (`CURRENT.md:19`, `references/lane_assignments.yaml:19`, `registers/handoffs/HANDOFF_IN.md:10`, the comment at `references/id_reservations.yaml:106`) and the 64 `…_v12.md` citations inside `workplans/` (`git grep -n 'valoria_master_workplan_v12\.md'`); write the `MOVED` row in `references/restructure_ledger.md`.
5. **Ids.** One `ED-IN-` allocation for the adoption (`references/id_reservations.yaml` `next_free`, bump, co-commit); the reserved blocks (PC 72–79, FA 57–64, FI 16–23, WR 24–31, SC 55–62, SE 66–73, IN 406–420, MB 102–109; H-941 onward) are used only as the authors' receipts say (B45.04 uses `ED-SC-0055`; B46.01, as B19.72, uses `ED-MB-0102`; B47.05 uses `ED-IN-0406` only if its reading reaches the row) and the rest are returned.
6. **CURRENT.md** "The plan" row names v13; `Last reconciled` is bumped.
7. **Verification:** `python tools/freshness_gate.py`; `python tools/currency_consistency_check.py`; `python tools/validate_ed_citations.py`; `python -m engine.season.harness.register --check` and `--requirements` (the nine rows' counts must not change: no `status:` is edited here); the census one-liner of step 1.

## 10. What was checked, by whom, and what was not

- **Reproduced by me** (§0's table): seven reviewer claims. **Reproduced by the authors** at HEAD with seeded probes: `aperture` rows for `move`, `migrate`, `march`, `challenge`; the loader's refusal of every B28 row as written and its acceptance with the inserts; the budget cut on a `git archive` extract (3 failed, 40 passed, in 1101 s: the three that assert the bonus; no control run on HEAD); `export_mb_contact --check`; the inquiry's 20-seed endings (0 as shipped, 4 with `determine`).
- **Independent critic pass** (one round, CLAUDE.md §0; Opus, read-only, ~32 claims opened). Fixed in the files: B44.08's H-171 text (limit (3) was closed by REM-44); the `_fall` half of B12c.04 step 3 (`effects_economy.py:137` still takes no `res`); E-06's third `unproduced:` line (`write_matrix.yaml:223`); B47.05 no longer deletes a Layer 1 file; B44.07's silent-loss site (it now STOPS); B44's B98.28 gate handle (`B44w-wr-motive`); the new batches' own stale gate SHAs (B21, B21b, B21c, B21d, B11); V13-6's rule; the double edit of H-171 (B44.08 alone owns it); B43 and B44w gain their gate on B47; B43 opens before B32/B23, not beside them; the idle-lane claim; B46 folded into B19; counts. **Not taken as a finding:** that B28's inserts build against a ratified ruling (§6.2 explains, and hands Jordan the overrule); the B44.07 alternative of keying `_SCENARIO_ROWS` by seed (the executor weighs it at the item's open). Nits left: B43's cited `choose.py` lines are corrected; the census of `queries/faction_q.py` also lists B11F1.01 and B11F2.02 (the hot-file rule covers it).
- **Not checked.** No test file was run on a code edit (no code was edited). Nothing here moves a row of THE NINE; `register --requirements` was read, not changed. The reviewers' unopened ~70 SUPERSEDED rows (B's range) and 6 DONE-IN-CODE rows stay as v12's evaluation left them. PR bodies were not read (CLAUDE.md §2). The line estimates in §2.1 are estimates. B44's probe `B44.03` at seeds 1 and 2; H-429's obstacle values (no instrument prints them); H-198's "no deposit holds a deed false" (read in `loop/witness.py` only); the R-04.c4 hold at B22; `corpus_run` after B45.01's cells; B46.02's `FIELD_PINS` route (the item tells the executor to read it first).
