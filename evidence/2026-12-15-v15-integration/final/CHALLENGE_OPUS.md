# Opus challenge to workplan v16 (first draft, commit 44e376c)

Subject: `proposals/2026-12-15-workplan-v16-definitive.md` and `_part2`, `_part3`, `_part4` (1,710 lines) on branch `claude/v16-workplan-1781500000`, with `final/CHANGES_v15_to_v16.md` and `final/CHECKS.md`. Brief: `verify/01_BRIEF_OPUS_CHALLENGE.md`. Read-only; this file is the only write. My scripts and their outputs are in `/tmp/claude-0/s/289966943522/scratchpad/challenge/` (`v14parse.py`, `planparse.py`, `graph.py`, `apert.py`; `rows.json`, `place.json`, `edges.json`, `nonconf.txt`, `confcorr.txt`). I did not read Fable's scratch (`v16final/`), so CHECKS.md's own scripts were not run; every figure below comes from my own readers over `git show 81e389745:workplans/*`, the plan text, the tree at `44e376c` and `baseline_main_e041d6b/`. Plan cites are `part:line` (part 1 = the head file).

## Verdict

**Not yet.** Every track can start building on day one, but nothing would merge: the trunk's close has a stop condition the plan itself says will not be met, and one track holds a row whose dependencies sit at THE COUNT, which is a real track-level cycle. Both are small text fixes. Beyond them, the plan's parallelism figure (6 PRs deep, 11 serial steps) is right about what it counts. But it counts the wrong thing. The binding constraints are the one-at-a-time merge queue under union rule (b), the close tail (each close re-runs all nine rows' argvs, five of them `corpus_run`), and two 49-row single sessions. On efficacy, v16 fixes most of FABLE's falsifier defects. It still ends in a better-instrumented engine: a slice closes with its mechanisms reverted, THE COUNT has no success criterion, and nothing player-facing gates anything.

**The single most damaging defect:** the trunk close (part1:468, "No red but the named clause of `test_cr17_odds_weighting.py`") cannot pass. Rows 2, 3 and 5 of `tests/valoria/test_mass_battle_partition.py` (blocking `unit-tests` job) are red on merged `main` (V05-B21; the plan says so itself at part3:124). The plan routes "its reds listed by row for R09.mb" (part3:107), but R09.mb owns only row 1. So the trunk never closes, and §1.4.3 pt 1 bars every other PR from merging until it does.

## What holds (do not disturb)

- **Census and dispositions.** 343 placed + 239 deferred + 75 cut = 657, with no row in two states (my parse of §9 against the 657 `###` headings at `81e389745`; only `B44f.99`/`B44.99` differ, and that is a naming difference). There are 87 new handles and 430 placed handles in all. No handle is placed twice.
- **Every `FORK:` pointer resolves.** I checked 115 pointers: each handle's heading is in the named file.
- **The PR graph as declared has no cycle.** Its layers reproduce exactly from the cards' "Waits on" lines: 3 / 1 / 5 / 12 / 6 / 5, depth 6.
- **v15's five two-track cycles and its loop of eight are gone.** The 17 row moves do what §3.5 says (except I1 below). The cycle that 38.01 caused in the first fold is resolved.
- **Id blocks.** The blocks start at each lane's `next_free` (MB 105, PC 74, FI 16, SC 57, FA 59, WR 26, IN 412, GO 11, SE 66, read in `references/id_reservations.yaml`). No `track_blocks:` map exists yet. H-943 to H-946 are held twice, at `hole_register.yaml:9300-9339` and `:9391-9430`. H-951 is the highest id. Nothing outside the plan and v15 cites H-1101 or above.
- **§6 verb ledger.** All 630 numbers (formed, attempted and executed at 2 seasons; attempted and executed at 4; seeds 0, 1, 2) match `baseline_main_e041d6b`. These also check out: verbs executed 29/28/29 and 32/29/31; built out 20/18/23 and 23/19/…; the deletion test keeps only `research`, `restore` and `tie`; the 7 LIVE rows at 0 at some seed; `convene` and `surveil` at 0 in 2 of 3 at 4 seasons.
- **Findings coverage.** All 247 `HARMONISED.tsv` clusters appear in §10. All 131 PR #688 and ERS rows fall in a K cluster (the 11 unmatched lines are `#NOTES`).
- **Rulings.**
  - "Threadwork left dead for now": R05.thread is HELD, exempt from the deletion test, with C1 open.
  - J1 option B, with his words: the quote is in PR #683's files.
  - Nine slices are nine requirements.
  - No Jordan quotation is invented. "Relax exit rules." and "build eventually" are in v15.
- **FABLE's falsifier repairs are carried:**
  - S-R07 reads regard through T0.04, not `stance.moved`.
  - The c4 war clause becomes a fields line with a read control.
  - c4w is conditioned on a Won field, and S-R04.c4.02 deletes nothing without one.
  - c6 is judged by outcome.
  - c7 has an "inquiry ends" line.
  - S-R08's temperature reads the slate share.
  - S-R02 uses counterfactual scar.
  - Unowned clauses are owned or offered for a cut: hunger to petition is S-R01.motion.03; the beaten side leaving is S-R04.c4.05; a strand concluding is S-R01.motion.02.
- **The observer rule and T0.obs** (`read_arcs` with `on_thrust=ambition_thrusts(w)`; `RegardParts` per pair) answer a measured failure. The symbols exist: `harness/arc.py:172` and `:334`, `queries/person_q.py:946`.
- **Rules in force on orchestration.** `.claude/settings.json` (after PR #691) no longer denies `ScheduleWakeup`, which matches CLAUDE.md §11's "deliberately NOT denied". `create_session` and `send_message` are not denied. §4.1 polls no outside service and ends the turn between merges. The one mismatch (who arms the timer) is F5 below.

## Challenge 1. Interdependency (my own graph: whole `DEPENDS ON`, `GATE:` and "after/once/lands with" wording, WHERE lines, batch-named clauses)

**I1. BLOCKS. A track-level cycle through THE COUNT.**
- Where: `R04.c1/1` (part3:277) holds B41.13, "the contract freeze row". Its `DEPENDS ON` (`v12_part29_cont.md`, heading at :107) is "V12 B41.02 to B41.12 ('needs every contract item')". That range includes B41.08, .09 and .10, which v16 places at THE COUNT (part3:319).
- Why it is a cycle: THE COUNT opens after S-R04's close, which waits on `R04.c1/1` (part2:39). And GO.08 (`R04.c1g`) waits on B41.13 (part1:293).
- So §11 item 6's default, that the Godot seat opens after the trunk's close (part4:402), is false. CHECKS check 2 files these edges under "to or from close-time rows (6)" and decides nothing.
- Required: move B41.13 to THE COUNT with B41.08–.10 and .14, and GO.08 after THE COUNT. Or decide in §9.1 that the freeze covers only the contract half (B41.02–.07, .11, .12), and restate B41.13's gate. Its gate's "the last `ED-GO-` row is this one" is also unordered against the GO blocks of R04.c1g and R09.kernel.

**I2. BLOCKS. The trunk's falsifier contradicts the partition reds.**
- part1:468 allows no red but one `test_cr17` clause.
- Partition rows 1 (both roles), 2, 3 and 5 are red on `main`. That is V05-B21, and the plan says it at part3:124. The file is under `tests/valoria/`, so it runs in the blocking `unit-tests` job.
- T0.mb carries the reds to R09.mb (part3:107). R09.mb's line covers row 1 only (part3:124).
- T0.05 takes only reds "that no other row names" (part2:175), and R09.mb names these.
- `HANDOFF_MB.md` (B17 row) routes them to "v15 S-R09.mb with a measurement".
- Required: name rows 2, 3 and 5's owner (R09.mb, with a line each, or a reading-and-revert rule), and add them to the trunk falsifier's named exceptions.

**I3. SERIALISES. B19.71's re-run rule was dismissed, but it binds.**
- CHECKS files B19.71 → B19.67 as "NOT: a re-run rule". The rule (`v12_part27_cont.md` B19.71 `DEPENDS ON`) says: if any commit touches `modules/combat/*.py`, `engine/dice_engine/*.py` or `combat_engine_v1.json`, or B19.67 moves `contact.K`, `duel_key`, `sidearm` or `armour_tiers`, the table is re-measured.
- `tools/calibrate_mb_contact.py:95-110` hashes exactly those files.
- B52.05 adds `export_mb_contact.py --check` to CI (part3:111). So R04.c5, which edits `modules/combat/` and `troops.yaml` (part3:165-166), and R09.mb, which edits `references/troops.yaml`, each turn that check red after the trunk.
- Nobody owns the re-measure, and R04.c5's hash class says only "behaviour".
- Required: R04.c5 and R09.mb re-run `calibrate_mb_contact` and the export in their own PR when they touch those inputs, declared `MOVER (fields)`. Add an arrow or a free order between them on `troops.yaml` and `modules/mass_battle/battle_loop.py`, which they share and §1.4.9 does not list.

**I4. MISLEADS. Field-golden movers turn blocking CI red.**
- §1.3 (a) deselects only `shipped_pin` "so a MOVER's merge does not turn CI red" (part1:61).
- `field-goldens` (`valoria-ci.yml:528-552`) is a separate job in `ci-summary`'s `needs`, so it is blocking.
- R09.mb (MOVER fields), R04.c4/2 and R04.c5 move field goldens, which only closers re-record. That leaves `main` red from R09.mb's merge until S-R09's close, and again until S-R04's.
- Required: either the moving PR re-records the field goldens, declared in its body, or the plan states the red window and its owner under rule (e).

**I5. MISLEADS. "Its fields are named by no other track"** (part1:367, part1:379, used to justify relaxing the deletion group's third place) is false.
- B98.15's GATE reads `FIX(nerve_gain) → 0.0` (R02.ch; `v12_part44.md` B98.15). S-R05.01 deletes `nerve_gain`.
- B98.89's readings count `confidence.broken` Events (R07.fi). S-R05.01 deletes them with `telling_privacy`.
- B36.01 names `removal_arm` (R01.readers). S-R05.03 says "deleted after R01.readers merges" (part2:310), but no arrow exists: both sit in layer 2.
- Required: add the arrows `R01.readers` → `R05.del/1`, `R02.ch` → `R05.del/1` and `R07.fi` → `R05.del/1`. Or hold those three names out of S-R05.01 and S-R05.03 until those tracks merge, and restate B98.15's gate.

**I6. SERIALISES. A batch-named edge the handle reader cannot see.**
- B38.03 (R06.ch, layer 3) depends on "V12 Batch B11F2-flow-in (CR-97's strands span column, CR-99's strife guard as a function)" (`v12_part40.md`, heading :215; its gate step 2 reads the span column).
- Those are B11F2.03 and B11F2.06, both in `R01.motion/1` (layer 4). `harness/strife.py:411` already prints an incompatible span, so CR-97's half may be landed. No strife-guard function exists in the tree.
- Required: an arrow `R01.motion/1` → `R06.ch` (S-R06 then closes after layer 4, not 3), or a decision in §9.1.

**I7. WEAK. Other batch-named clauses are not read.**
- §3.10 admits a `DEPENDS ON` that names a batch is invisible. Scheduled rows name an open batch as a whole about 70 times; batches with many unplaced rows are B28, B31, B32, B33, B38 and B39.
- Concrete case: B98.54 (R04.c4/2) depends on "Batch B31 (… `MassBattleInput.entry_stamina`'s writers)". B31 is wholly deferred, and `entry_stamina` defaults to `(1.0, 1.0)` with no writer (`queries/inputs.py:1166`). So B98.54 ships inert or stops.
- Required: read the batch clauses of rows whose batch has deferred rows, and decide each in §9.1.

**I8. WEAK.**
- B38.71's GATE runs `storybar --world warden … B35.22's step (4)`. That is a HELD thread row. CHECKS lists it ("gate names B35.22[R05.thread]"), but the card neither drops nor gates it.
- 42 gates read "equal to <row>'s reading" where that row is cut or deferred: B38.62 → B38.61, B38.14 → B38.13, B32.22 → B32.21, B33.51 → B33.50.
- Required: one rule in §1.2 pt 8 — such a gate reads against the parent sha — and drop the warden clause.

**I9. MISLEADS. R01.readers is not a harness-only PR.**
- It is exempt from the slate rule as "(harness, EQUAL)" (part1:80).
- But moved-in B38.01's WHERE edits `decision/choose.py` (`deliberation_memo`) and `rosters.yaml` (`held_readings`). §1.4.3 pt 3 orders every PR that edits `choose.py` after `R08.in/1`, and §1.4.9's `choose.py` list omits R01.readers.
- Depth does not change either way.
- Required: either R01.readers waits on `R08.in/1`, or the exemption names this EQUAL edit.

**I10. WEAK. §1.4.9 against the write sets.**
- `choose.py` is also in the write sets of R01.readers, R04.c3 and R04.c6. `options.py` is also in R04.c6's. `battle_loop.py` is in R04.c5's and R09.mb's. `troops.yaml` is also in R04.c5's.
- Eight cards have no write set: T0.in, T0.obs, T0.mb, R02.ch, R07.fi, R09.engine, R04.c1g and R09.kernel. §1.4.1 requires one on every card.
- H182 (R05.del's write set +10 reader files) and H224 (drop `score_parts.py`, add `roll.py`) are marked landed in §10 but are not applied: R05.del's write set has 4 files (part2:303), and R08.in still lists `score_parts.py` (part2:185).

**I11. WEAK. Edge counts.**
- §9.1 says 41 edges, 16 to cut rows. B19.67's "B19.51 to B19.64" adds a 42nd: B19.52, cut R.
- The "127 hidden edges" claim: my reader finds 129 over all 657 rows, but only 76 among scheduled, non-HELD rows. The 127 is a census-wide figure, not the schedule's.
- Of the 15 named non-orders, 14 read as stated. B19.71 → B19.67 is not an order, but it is an unowned obligation (I3).

**I12. WEAK. B98.15 waits behind something unreachable.** It "waits behind" B49.06 (b) (part2:213), which no track holds. §1.2 pt 5 allows a wait only behind a reachable trigger. Required: defer it now.

## Challenge 2. Parallelization

My layers from the cards reproduce the plan's: depth 6, widths 3 / 1 / 5 / 12 / 6 / 5. The critical path as a count of merge layers is correct. It is not the binding constraint.

**P1. SERIALISES. The merge queue, not depth, sets elapsed time.**
- §1.4.3 pt 2 merges "one at a time". §1.4.2 (b) has each PR merge `main` and re-read its realm line on the merged tree before every merge.
- With 31 PRs, that is 31 serial cycles of: merge `main`, run its lanes, read `aperture 2 --seeds 0 1 2`, then CI. The heavy shard took 22m40s in run 45650553649 (`valoria-ci.yml:402`), and the validators job has a 10-minute timeout.
- Layer 3 alone is 12 such cycles in a row, and every merge invalidates the next PR's merged-tree reading.
- Required: keep (b) for the slate repair and for MOVER PRs whose line is read at merge. Let EQUAL PRs, and PRs that touch no realm-reading function, merge on green lanes without a re-read. The closer's union reading is the integration test (§1.4.2 (c)).

**P2. SERIALISES. The close tail is unpriced.**
- Amended A-114 re-runs every conjunct of all nine rows at every close. From `requirements.yaml`, that includes:
  - `corpus_run --seasons 2` five times (R-01.a, R-05.a, R-06.a, R-08.a, R-09.c). It "timed out at 900 s in the audit" (`evidence/2026-12-14-state-of-the-union/fable_rewrite.md:64`), and V07-C49 and V08-43 could not run it.
  - `storybar --remove` over 3 seeds, twice (R-01.c, R-02.b).
  - `governance_spine play 0 8` (8 seasons).
  - Four `pytest engine/season/tests -k` collections.
- That is 10 closes plus THE COUNT in series. §1.4.7 prices only the aperture reading.
- Required: run each distinct argv once per close and run them concurrently. Measure the close's duration at the trunk's close and state it.

**P3. SERIALISES. The two longest sessions are single and splittable.**
- R04.c3 and R01.motion have 49 rows each. Their longest internal row chains are 6 and 10 (my topological pass over in-track `DEPENDS ON` lines, excluding the plan's named non-orders). R04.c4's is 16, as §3.2 says.
- `R01.motion/1` is "the track less two rows" (47 rows), not the "small first PR" §3.5 claims.
- R07.ch and `R04.c1/2` need only its in-track closure of B38.04, .05, .57–.60 and .62–.64 (9 rows).
- Required: make `R01.motion/1` those 9 rows, and run R04.c3 and R01.motion as two sessions each along their internal chains.

**P4. SERIALISES. `R08.in/1` is a single point of failure for 22 PRs.** It carries a reading (S-R08.01), "at most one edit" (S-R08.02) and a repair round, with no fallback. Required: if it is not on `main` when the first layer-3 PR is ready, the slate rule becomes read-gates for that PR.

**P5. The most effective depth cut.**
- Read-gate R04.c3/1's three rows past the slate, as `R04.c1/1`'s already are. They are MOVERs whose lines can be read later.
- Recomputed layers: 0: 3 · 1: 1 · 2: 6 · 3: 14 · 4: 8. Depth is 5, and the serial steps to THE COUNT fall from 11 to 10.
- Splitting R01.motion (P3) alone leaves depth at 6, but it frees R07.ch and `R04.c1/2` from waiting on a 47-row session.
- Combined with P1 and P2, these three are the largest gains available without touching a ruling.

**P6. MISLEADS.**
- §3.5's "three trunk tracks with disjoint write sets": T0.in (T0.01) and T0.mb (B52.05) both edit `.github/workflows/valoria-ci.yml` ("T0.in splices first", part3:106).
- T0.mb's B52.06 re-records the field goldens in its own PR, while §1.4.2 (d) reserves that to the trunk's close.

**P7. SERIALISES. Two close-time ordering gaps.**
- S-R07 "waits on three PRs" (part1:368), but its B98.48 line is read-gated on `R04.c3/3` (part1:420). Either the close waits for `R04.c3/3`, or that Outcome clause is unread at the close.
- S-R08.04 changes `choice_temperature` at S-R08's close (part2:196). That is a realm-wide behaviour change taken mid-train, so readings before and after it are on different choosers.
- Required: put S-R08.04 in `R08.in/2` (ordered before readings) or at THE COUNT, and list `R04.c3/3` in S-R07's wait list or mark B98.48 as read at S-R04's close.

**P8. Not verified.** `gh pr merge` is not on the settings allow list, so in default mode each of 31 merges may raise a permission prompt.

## Challenge 3. Efficacy

**E1. MISLEADS. A close can pass with nothing meaningful happening.**
- §1.2 pt 4 reverts a mechanism that reads 0 after one repair round, and "the slice still closes".
- S-R02 can close having changed only two hole-register rows:
  - S-R02.02 and S-R02.03 are "register edit only".
  - B98.08 is repair-then-revert.
  - B98.15 waits on an unplaced row.
- S-R03 likewise: S-R03.01 is a design row, and B36.09 is HAND by construction.
- THE COUNT "reads" the nine (part3:313) but states no success criterion and no consequence if a row reads `no`.
- FABLE's reason 1 (§A) stands for v16. Required: state at the plan's head what a close certifies (each Outcome clause true, or its reversion reported). Give THE COUNT a pass rule: all nine `met`, or each `no` with its owner and the decision it goes to.

**E2. MISLEADS. The head (part1:9) claims the nine "exist to make a fully NERS-compliant emergent-narrative videogame".**
- It does not say that closing them does not make one (FABLE G.7).
- C3 lists the absences honestly: procedural generation, economy, character creation, an ending, saving, onboarding, pause and zoom. That is an improvement on v15.
- But nothing player-facing gates anything:
  - GO.08 is outside the train, and by I1 it cannot start before THE COUNT.
  - The chain reading of C2 (FABLE G.6) is drafted, not applied.
  - "A person continues his own line" has no owner.
- Required: one sentence in the head — THE COUNT certifies an engine that carries the nine, not the game — and move C3's question to the adoption step.

**E3. WEAK. Lines conditioned on an event no row must produce.**
- c4w's lines need a Won field. `field.won` reads 0 at every seed and horizon.
- R04.c4's field line passes on `field.lost` alone (1, 0, 0 today).
- So "the beaten side leaves" can reach S-R04's close unread.
- Required: R04.c4/2 owns a line of `field.won` above 0 in 2 of 3 at 4 seasons.

**E4. NERS applied to the plan's shape (E last, as a ratio).**
- **N holds** for its devices: trunk, realm line with a read control, verb ledger, nothing at control, observer shown to read, small first PRs, one owner per function. Each answers a measured failure.
- §9's table, §10's 274 rows, §1.4.10 and §3.5's history are not N: no session acts on them, and CLAUDE.md §2 says finished positions leave the plan. About 430 lines belong in `CHANGES`.
- **R fails at its extremes:** I1, I2, P4.
- **S has two ladders for one quantity:**
  - `oblige`'s "share of acts" (48.3%, 60.5%, 49.9%) is a share of attempted acts (513 of 1,063); a share of executed acts reads 49.5%, 63.0%, 53.0%.
  - Depth is counted in layers while the merge rule is serial.
- **E as a ratio:** roughly a quarter of the text is record rather than instruction, and the devices N found are sound. The shape is right; the bulk is not earned.

## Challenge 4. Fidelity

**F1. (a) Verifier rows.**
- 161 of 762 rows are not plain CONFIRMED.
- Of the 52 WRONG, CHANGED, NOT REPRODUCED or PARTLY rows, 51 are absent, corrected or tagged in the plan.
- **One miss (MISLEADS):** V03-70 says the display words are B41.11, not B41.07. §7.9 has it right, but §10 still names B41.07 as owner in H082 (part4:137) and in H162 ("B41.07; c6 card", "B41.07's word", part4:138).
- CONFIRMED rows carrying a correction: of the 72 I listed (`confcorr.txt`), I checked V01-05, V06-16, V06-65, V07-C43, V07-C45, V08-54, V08-74, V09-13, V09-16, C22 and X27, and all are carried. Two are not:
  - V07-C35's extra: `04` §B.9 lists none of `changes`, `contests`, `stratum` or `reads`, so S-R05.02's "only if `04` §B.9 does not list them" is already met (part2:309). WEAK.
  - V06-32: the key is at `verb_table.yaml:1544`, not the `:1545` that H167 cites. Trivial.
- The UNVERIFIABLE rows I sampled (8-season dumps, R-02.b 550, the 99.8% figure, corpus_run) are tagged.

**F2. (b) Sample of over 60 items, spread across lanes.**
- The 630 numbers in §6.
- §4.2's base reading.
- `next_free` and the ledger maximums.
- Line cites: `options.py:315`, `choose.py:406`, `choose.py:534-541`, `person_q.py:2897`, `fixtures.py:1040`, `predicates.py:222`, `HANDOFF_PC.md:15`.
- Shipped values: `occasion_steps` 4.5, `choice_temperature` 0.1, `season_spell_draw` `()`, `turmoil_vassal_war_on` False, `illness_rate` and `age_step` 0, `larder_walk` "through", `withheld_verbs` 10, `scruple_temperature` 0.0, `said_choices` 1, `famine_loss` 0, `body_mend` False.
- `larder_draw` raising outside first/through; `scarce.governed` pinning "first" (`scarce.py:151`).
- Symbols: `CUT_A_VERBS`, `test_go07_canonical_digest.py`, and the absence of `test_squad_field.py` and `test_due_date_in_the_past_fires_once`.
- 19 degree-sweep importers of `sweep_core`; `FACTION_CREED` at `data/rosters.py:2435`; `_items_of`, `false_items`, `refused_before:1170`, `dispatching_chooser`.
- The contact fingerprints (V09-43); elected seats 9 of 34; 36/36/36 and 41/39/39 distinct verbs attempted; the funnel counts for `fight`, `accept`, `capture` and `challenge`; `conspire` 97/87/101.
- Misses:
  - §6's "`knot` … `[not in the aperture table]`" is false: PER VERB lists `knot` formed 86, offered 0 at each seed.
  - The `oblige` share's denominator (E4).
  - §13's tag counts (22, 1, 37, 12, 3) do not match the text: 24, 2, 38, 14, 5.
  - B47.04 flips the shipped `rival_precedence="draw"` (`fixtures.py:611`) to `hash` on `ED-IN-0405` (1), which still reads `proposed`, `needs_jordan: true`, and is not in §11.

**F3. (c) Clusters.**
- All are placed (above). Of my 40 spot-checks against the §7 cards, four fail:
  - H074 names an owner "S-R04.c1.03" that no card holds, against C10's "neither drafts nor builds".
  - H182, H224 and H229 are marked landed but are not applied (I10).
  - H086: T0.03 deletes H-294 (part2:173), while B43.04 says "R04.c2's closer … closes H-294" (part3:63). R04.c2 has no closer.

**F4. (d) Assumptions not listed for correction.**
- §11 and §13's lists omit:
  - R03.in's "for every verb" refusal line (part2:227);
  - S-R08.04's temperature (part2:196);
  - S-R01.motion.02's owner (part2:409);
  - B47.04's flip.
- No invented id or ruling was found.

**F5. (e) CLAUDE.md.**
- **§11, MISLEADS.** The coordinator "arms nothing but the 20-minute checkpoint timer" (part1:89, part1:453). §11 allows that timer only while a `methodology-execute` run is in flight, to checkpoint producer worktrees. The coordinator runs none and owns no worktree: track sessions run in their own `create_session` containers. The skill already arms it per session (`skills/methodology-execute/SKILL.md:180`). Required: the coordinator arms nothing; each track session's skill arms its own.
- **T0.01's report-only CI job has no reader.** §0.4 pt 1 and §11 bar sessions from reading CI results, yet §1.4.2 (e) reads "the report-only job" against the mover list. Closers already run `-m shipped_pin` locally. Under "nothing ships inert", delete T0.01 or name Jordan as its reader.
- **§2's re-pin rule** ("only after a GROUP of batches has closed … and names its groups", which applies after v14) is not cited. §1.3 (b) re-records other open slices' movers. Required: name the slices as the groups, and list re-recording open slices' movers for Jordan.
- Figures without horizon or seed: "30 lies read 0", "1,018 of 4,330 candidates", "46 of 46 cast", "2 of 86 persons", "4 of 4 refused".
- **CHECKS.md cannot be reproduced from the tree.** Its scripts (`v16final/`) live in session scratch, not in `evidence/…/scripts/`.
- `isolation: worktree` is not a `create_session` parameter (part1:451).

**F6. (f) Internal consistency.**
- §3.1 says layer 3 has width 12 but lists 13 items, including `R09.kernel`.
- CHECKS check 2 says "12 not an order" but lists 13 NOT plus 2 READ.
- "The last R04 track to merge" as S-R04's closer leaves the closer unknown until merge time.
- H-294 has two owners (F3).
- B41.07 versus B41.11 (F1).

## Required changes (in order a rewriter can execute)

1. **Trunk falsifier.** Name owners for partition rows 2, 3 and 5 (R09.mb lines, or read-and-revert), and add them to the trunk's named exceptions beside `test_cr17` (I2).
2. **B41.13.** Move it to THE COUNT with B41.08–.10 and .14, and GO.08 after THE COUNT. Or decide in §9.1 that the freeze covers the contract half only. Correct §11 item 6 (I1).
3. **Arrows.** Add `R01.readers`, `R02.ch` and `R07.fi` → `R05.del/1` (or hold `removal_arm`, `nerve_gain` and `confidence.broken` out of S-R05), and correct part1:367 and :379 (I5). Add `R01.motion/1` → `R06.ch`, or decide B38.03 → B11F2.03 and .06 (I6).
4. **Contact table.** R04.c5 and R09.mb re-run `calibrate_mb_contact` and the export when they touch its inputs; declare them `MOVER (fields)`; order them on `troops.yaml` and `battle_loop.py` (I3). State the field-goldens red window or have the mover re-record (I4).
5. **Read batch-named `DEPENDS ON` clauses** for batches with deferred rows and decide each in §9.1. Defer B98.54 (Batch B31) and B98.15 (B49.06 (b)) now (I7, I12).
6. **Gates.** One rule for "equal to <unplaced row>'s reading" gates (read against the parent sha). Drop B38.71's `--world warden` clause (I8).
7. **Slate rule.** Make R01.readers wait on the slate or name its EQUAL `choose.py` edit (I9). Read-gate `R04.c3/1` past the slate (depth 6 → 5, P5). Add a fallback if `R08.in/1` stalls (P4).
8. **Split.** Make `R01.motion/1` the 9-row closure (B38.04, .05, .57–.60, .62–.64). Run R04.c3 and R01.motion as two sessions each (P3).
9. **Rule (b).** Relax it for EQUAL and non-realm-reading PRs (P1). Make each close run each distinct argv once and concurrently, and record the close duration at the trunk's close (P2).
10. **S-R08.04** into `R08.in/2` or THE COUNT. Put `R04.c3/3` in S-R07's wait list, or read B98.48 at S-R04 (P7).
11. **The head.** One sentence on what THE COUNT certifies. Give THE COUNT a pass rule. Have R04.c4/2 own a `field.won` line (E1–E3).
12. **Coordinator and T0.01.** The coordinator arms no timer. Delete T0.01 or name its reader. Cite CLAUDE.md §2's re-pin rule and name the slices as groups (F5).
13. **Text corrections.**
    - H082 and H162 → B41.11.
    - H074's phantom "S-R04.c1.03".
    - Apply H182, H224 and H229 to the write sets, and add write sets to the 8 cards without one.
    - H-294's one owner.
    - The `knot` tag.
    - The `oblige` share's denominator.
    - §13's tag counts.
    - The layer-3 width.
    - The 42nd §9.1 edge.
    - S-R05.02's resolved condition.
    - Add the missing assumptions and `ED-IN-0405` (1) to §11 (F1–F4, F6).
14. **Records.** Move §9's table, §10 and §3.5's history to `CHANGES` or the evidence folder; keep in the plan only open owners (E4). Commit CHECKS' scripts beside their output, or mark CHECKS unreproducible.

## Not verified

- I ran no pytest and no realm run. So these rest on V05 and V09 and on the plan: the reds counted on `main` (T0.05's nine season-loop reds, the five `test_strife_execution` reds, the partition reds) and `test_cr17`'s grid.
- Close and CI durations beyond the workflow's own comments and timeouts. Session lengths are unknown, as the plan says; row counts are my proxy.
- Whether CR-97's span column (I6) has already landed. `strife.py:411` prints a span, so I6 may reduce to the strife guard alone.
- Whether `gh pr merge` would prompt in the coordinator's permission mode.
- CHECKS.md's own scripts (not run; they sit in scratch I was told not to read).
- The claim-by-claim text of `CHANGES_v15_to_v16.md` beyond its use as the plan's change map.
- Whether `ED-IN-0405` (1) was ruled anywhere outside the ledgers.
