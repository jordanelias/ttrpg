# State of the Union, 2026-12-14

Reference only (CLAUDE.md §0.05); feeds no tool. Kept under Jordan's exception of 2026-12-14 (ED-IN-0409). Written against `main` at `81e389745` plus the session branch. How it was made, and what I re-ran myself as against what an agent reported: `README.md`. Where a figure is an agent's and I did not re-run it, it is marked **(agent)**; where I re-ran it, **(checked)**.

## Verdict

The month widened what exists far more than what runs. 33 batches closed and 21 closed partly, yet THE NINE stands where it stood (3 met, 5 partial, 1 not met; 20 of 37 conjuncts held; 13 of the 17 unmet are `unread`, so most are unmeasured, not failed). The engine is deterministic and architecturally clean, but a populated realm of 86 people is static (no deaths or births in four seasons), 95% of its log is witness bookkeeping, and in all nine subsystems the mechanism works when hand-fed and breaks where the decision layer must offer it, or where a setting ships off. The tree is also not green: ten tests fail at HEAD that no batch owns **(checked)**; the later adjudication re-ran them and found 14, plus the blocking field-goldens CI job red on three modes.

## 1. The month, by batch

166 non-merge commits (14 Nov to 14 Dec). 67 batch cards: 33 closed, 21 partial, 9 plan- or design-only, 4 open defects or open items. Game code moved +122,867 / −55,770 lines; process documents (workplans, registers, proposals, references) +65,590 / −69,728; one further commit (`cfa325224`) added 944,333 lines of reference evidence **(agent)**. Cards: `batch_cards_1..4`.

Adjudicating by group, since the batches were built against each other:

| group | batches | state | what the union shows |
|---|---|---|---|
| Foundations | B00 to B07, B03g/c/a, B13, B14, B16L/M, B17 | closed (B05, B17 partial) | landed with listed reds (B05 3, B06 ~14, B07 10, B17 7 + 2 falsifiers); the realm hash was re-pinned eight times in seven days because B06 and B14 each pinned against the other's stream; B17's typed field outcome never executes at realm seeds 0 to 2 **(agent)** |
| Character and cast | B09, B10, BA1, B15, B08, B12a, B18, B29 | closed or partial | B08's draw is dormant; B12a has inert items; B18's three declared movers are inert with six goldens red; B15 missed its window; B29 closed with its gate unmet **(agent)** |
| Governance and law | B21, B21b/c/d, B24p, B24, B24a, B27, B43, B48, B49 | partial | B21d's three flips were all falsified; B21b passed only after ED-FA-0056 narrowed its R-05.b set; the B24 hearing is not reached by computed play; B27's gated items hang on one unowned row (H-944) **(agent)** |
| Material world | B11, B12b, B12c, B25 | partial | B12c closed part-finished with gates .14, .20, .21, .34 unmet and `found`/`build`/`work` never chosen; B12b's road is unreached; B11 fired five falsifiers; B25 closed with its BUILT OUT gate unmet **(agent)** |
| Military | B16L/M, B17, B19, B19a, B19.72 to .75, B20 | closed | B19 closed "as is" by ruling (ED-MB-0104), not by its gate; the contact table is stale after every combat change and `export_mb_contact --check` is red at HEAD **(checked)** |
| Plan and process | v12 adoption, v13, v14, B44 to B47, B50, B51, PC traditions, lane work | plan-only except process | B44f, B45, B47 and B50 are plan text only; v13 and v14 were rewritten while batches were being built on them; B51's design is ratified, nothing built **(agent)** |

**Interdependencies that only show in union:**

1. **Each batch measured on a private base, then merged.** Four branches measured against `07563b79` (B24a, B42, B12c, B43) and the union hash was never read in the window; B49 was measured entirely at `6a0af85`, squashed onto B12c, and turned `test_cr27_lie` red x7; H-96's tau test is red x3. I re-ran both files at HEAD: 10 failures **(checked)**. The cause of the cr27 reds is a stale fixture (B49.04's `telling_hearers` stops `tell` and `lie` being offered), not a game defect **(agent)**; `test_cr37_deposition` is also red **(agent)**.
2. **Reds are cleared by deletion or deferral.** #627 retired about 600 tests; #643 retired five carried falsifiers; CI deselects the 13 `shipped_pin` tests by your ruling of 2026-11-26. The stored `BUILD` pin reads `5f180996…` and `build_realm(0)` now hashes to `5f86aba7…` **(checked)**: stale by ruling, so nothing watches realm drift until B99.
3. **Hub files.** About 20 files were touched by 20 or more distinct batches (`rosters.yaml` 37, `hole_register.yaml` 37, `season_registries.json` 36, `fixtures.py` 33, `world_q.py` 30; `hot_files.txt` in the scratchpad). They are registration tables, so the cost is merge conflict and re-pinning, not a missing abstraction **[CONFIDENCE: medium]**. `DECLARED` was fixed three times.
4. **Gate SHAs rot after squash merges.** v13 rewrote 97; the defect recurred at once (B24a repaired by #669; B42 `8206a83c8` and B48 `09d331a` are not objects in this clone, and B31, B98 and B99 gate on them) **(agent)**.
5. **Gates closed by ruling or narrowing, not execution:** B01 (breached), B19, B21b, B25, B29.
6. **The hole register took duplicate ids** (H-943 to H-946, from B20, B25 and B27) **(checked: four ids appear twice)**; citations to them are ambiguous.

## 2. The 571 registered gaps against v14

`engine/season/hole_register.yaml` has 571 rows (567 distinct ids). It has no status field; status hides in the free-text `cite`. Four agents each triaged a slice **(agent)**; I totalled their TSVs (563 ids parse; the four duplicates were handled in prose):

| verdict | rows | meaning |
|---|---|---|
| HOME | 172 | an open batch builds, reads or records it |
| DIAL | 171 | a number shipped at an assumed default; 169 graded `assumption` |
| SETTLED | 122 | closed in code or by ruling, and the register says so |
| ORPHAN | 47 | live, and no open batch reaches it (38 graded `measured`) |
| STALE-ROW | 32 | closed in code, still reads open |
| SUPERSEDED | 9 | decided by a later ruling or commit |
| IRRELEVANT | 5 | its subject was retired |
| UNSURE | 5 | undetermined |

So future batches will address about 30% outright (HOME); another 30% are dials whose flips are mostly **not** scheduled: B98 carries a handful of positions per slice (S1: 4 of 29; S2: .04, .08, .16, .21 of 47; the settings trace finds ten dials with no B98 position). 168 rows (settled plus stale plus superseded plus irrelevant) need no build, 32 of them only a register edit. The 47 orphans need a home or a ruling.

The orphan that matters: **H-944's second row ("`determine` never forms")** has no owner, yet B27.13, .18, .26, .28, .29 and .33 and B33.51 are held behind it, as are the 23 `fold_*` settings that no code reads. v14 §16.11 also promises carriers for H-317, H-493 and H-456 that no open item names.

## 3. What is inert, off, dead or waiting (your ruling of today)

Four traces. Counts are seed 0 over two seasons unless stated **(agent)**; the settings figure was first measured by me, then refined.

| plane | measured | verdicts |
|---|---|---|
| Settings (317 in `DEFAULT_FIXTURES`) | 71 never read (68 across three runs); 49 sit at an off value, 10 more off by string or empty encoding | KEEP-ON 41, WAITING 36 (23 are `fold_*`), KEEP 18, **DELETE 14** |
| Verbs (72 rows, not the 56 cited elsewhere **(checked)**) | LIVE 29, formed-not-attempted 18, unformed 17, attempted-never-executed 7, unreached 1 (`knot`); ten verbs off by one `withheld_verbs` tuple (`fixtures.py:1383`) | KEEP-ON 29, WAITING 43, no holder 0 |
| State and events | 44 write-matrix rows: 33 live, 3 write-only, 3 unused, 3 seed-only, 1 read-never-written; 266 event kinds, 91 with no consumer | 8 fields with no holder anywhere |
| Modules and code | 26 composition roles: 20 live, 4 reached-but-off, 2 harness-only; of 23 contract rows, 15 have no code; 4,177 definitions censused | **42 dead-code candidates** |

Under "nothing inert or off", the WAITING column is the decision: each item is either built by its named batch or deleted. `deletion_candidates.md` lists the 46 rows the agents marked for deletion (settings, fields, dead code), for your approval; **nothing has been deleted**. Settings already dead by construction: `attribute_level`, `effect_rate_gain`, `nerve_gain`, `entrenchment_seasons`; unread files: `ENDINGS_CLASSIFIED.yaml`, `engine/reference/degree-sweep/`, `tools/vocab_store.py`. No verb lacks a holder, so deletion falls on settings, fields and code, not on verbs.

Two instrument findings: `stubwire` has no production callers, so `m1_acceptance`'s "stub invocations == 0" row passes by construction; and the loop has no entry point of its own (`boot/realm.py`, `boot/chooser.py`, `decision/sheet.py` and `decision/score_parts.py` are reached only from harness and tests), which the Godot port must supply.

## 4. Premise-check of each subsystem

Nine premises, each rendered by me in plain words from `CURRENT.md`'s names, predicted before reading code, then run **(agent)**. Files: `premise_*.md`.

| subsystem | holds to | first break | waits on |
|---|---|---|---|
| Personal combat | skill, weapon, armour, yield, death, wound, captive (executes) | nothing starts a fight in a realm; `fight`, `accept`, `capture` 0 in 4 seasons; "flee" unbuilt; wounds do not heal | B37 (A-16), B37p.05 |
| Mass battle | the field resolves at both scales | the loser never retreats (`field_aftermath: withdraw`, 6 of 6 defenders stayed); the realm has 0 armies, six army verbs withheld | B22.33/.34; withdraw has no holder |
| Social contest | skill, standing, evidence move an argument (executes) | `speak` and `determine` never offered; no hearing sits in a realm | H-944 (no owner) |
| Fieldwork | link 5 (who they ask) | Overwhelming equals Success on every inquiry; 7 of 8 `surveil` refused for presence; a bad look yields nothing, by design (D-45) | none for the first |
| Settlements | feeds people; hunger bites | trade, found, build: never chosen; the seam village starves in two seasons; `_eligible` makes `own` always true (`resolve.py:299`) | B12c remainder, B98, B37p |
| Governance | link 4: office, standing, order, addressee | obey and defy score identically (`rosters.yaml:5216`; 4 of 5 answerers gave both answers); no office elected, contested or deposed in 4 seasons; `revoke` 4 of 4 refused | B51, B43.04 |
| Decision layer | know, want, standing, differing picks | fear and what a person has lived through: `scar_weight_shift`, `confliction_weight`, `risk_gain` ship 0 while 82 of 86 persons hold 3 or more scars | B98.08/.15; `confliction_weight` has no holder |
| Threadwork | at oracle scale only | nothing in `engine/` or `modules/` reaches it; `coherence.changed` is emitted by nothing; `DEPTH_OB` lacks `Territorial`; a skill-0 non-practitioner can Weave | B35 |
| The world's motion | hunger bites; causal record | hunger, weather and Turmoil never touch; 37 of 2,143 acts have a world antecedent | B51 `dearth` row |

One pattern: **the mechanisms are built and the world never invokes them.** Offers, triggers and starting conditions are what is missing.

## 5. Code architecture and practices

**Holds, checked by an agent by running or reading:** `engine/` imports no subsystem (the subprocess-import test passes); the game core has no edge to `harness/`; modules import only a stdlib leaf; facts live in YAML with almost no inline constants; nine of ten exporter `--check`s are green; the lane ratchet binds exactly (5,716 collected = 5,716 cap); seven of eight sampled tests observe their failure.

**Does not hold:** `export_mb_contact --check` is red and outside CI's check list **(checked)**; `build_realm` is 949 lines, `witness` 816, `world_q.py` 8,758; `hole_register.yaml` is 1.95 MB, churned by 37 batches and read only by the harness; hash-order nondeterminism was reported as ungated, but the adjudication found `test_go07_…_two_hash_seeds` (two processes) passing and not deselected, so the seed-0 one-season realm is gated and this claim is withdrawn; no linter or type check; about 13 of 19 blocking validators govern only process (§0.1 pt 5); 52 workplan files across three generations against "one plan"; 66% of commit subjects over 72 characters, 37% `[skip ci]`; `README.md` points to a nonexistent `deprecated/`. The `fight_round` parameters `deciders=` and `plans` are inert.

## 6. The game, and what remains

A run is an audit trail of rolls, not a story: no prose layer exists, and no Godot project is in this repo. B34's surface is a text transcript with a scripted pick. B48/B49 did move the "offered, never attempted" finding (one seed, with a pre-B48 control): `establish`, `confer`, `convene`, `march`, `revoke` went from 0 attempts to 14, 11, 2, 1, 1; `move` from 0 to 82 attempts but 2 executed; `requisition`, `dispatch` and `accept` are still dark; `oblige` rose from 24% to 48% of all acts **(agent)**.

Remaining capability, by owner: a world that happens by itself (B37, B37p, B38, B51); governance built out (B43, B45, B32, B23, B33, B28, B50); military at cell scale (B20 done, B22, B30, B31); the port gate (B41). **Corrected by the later analysis (`fable_rewrite.md`):** narrative-text and legibility positions do exist (B36.06, .08, .14; B38.74 to .77; B41.11), all at waves 17 to 20 and the gate of nothing; only Portrait retirement is carried by no plan file.

## 7. Corrections to what I reported earlier in this session

- B12c's 52 commits is 45 in the window.
- 50 settings off is 49; ten more are off by encoding.
- 56 verbs is 72.
- I called `m1_acceptance`'s stub row a pass; it cannot fail.
- The practices agent's "stale goldens" omitted that you ruled the deferral.
- "Ten failing tests" is 14, and the field-goldens CI job is red too (`decisions.md`).
- "Hash-order nondeterminism escapes every gate" is wrong (`test_go07`).
- `ENDINGS_CLASSIFIED.yaml` and `vocab_store.py` are not deletion candidates.

## 8. Rulings and approvals needed, in order

**Since taken:** Opus adjudicated these on Jordan's delegation (`decisions.md`), Fable explained why nothing starts in a realm (`analysis_fable.md`), and `01_RECONCILED_PLAN.md` joins them. Only one question survives, flee. The list below is the original ask, kept as the record.

1. **A green baseline before the next lanes open** (B22, B26, B28, B45, B50). Ten reds plus `test_cr37_deposition` and three `export_mb_contact` tests are owned by no batch. I recommend one repair batch; your call whether it precedes them.
2. **Approve or strike the deletion list** (`deletion_candidates.md`): settings (14), fields (8), dead code (42), the two unread tools, and whether the process-only blocking validators go. (The adjudication keeps `ENDINGS_CLASSIFIED.yaml` and `tools/vocab_store.py`, which earlier rulings protect.)
3. **Build-or-delete for the WAITING items.** `construe` and `interrogate` wait on your design rulings (H-951), not on a build.
4. **Obey and defy must differ** in the writ roster row, or defiance stays free.
5. **Does `choice_temperature` 0.1 stand?** H-96's own test reads 301 of 498 at tau 0.25.
6. **v14 against your ruling:** B98's flip positions and ED-IN-0408's switches shipped off conflict with "nothing ships off". Named, unresolved.
7. **Which groups re-pin** in the next plan (ED-IN-0409 (2)).
8. **The hole register's future,** and the 944,333 lines of evidence.

[GAP: `jordanelias/valoria-game` was not attached; the Godot side is judged from design documents only.]
[GAP: CI results on `main` are unread (CLAUDE.md §11); every "red" above is a local run.]
[UNVERIFIED: agent figures are one to three seeds over two to six seasons; a rate needs the campaign-level instrument that CLAUDE.md §7 says has no live successor.]
