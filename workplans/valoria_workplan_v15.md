# Valoria workplan v15: nine slices, each closed on what a seeded realm does

## Status: RATIFIED on the merge of its adopting PR, which records the adoption as `ED-IN-0411` (ED-1094: the merge is the ratification; anything held back is named in the PR body). Jordan adopted it on 2026-12-14 (*"ADOPT v15 and retire v14"*, as relayed to the author). It replaces workplan v14 and the 51 body files v14 carried (v12 parts 2 to 44, v13 parts 1 and 3 to 6, v14 parts 3 and 4). Resolves nothing at runtime (CLAUDE.md §0.05): a plan is reference; the code, the tests and the instruments are the mechanism.
## Lane: IN, covering all nine lanes (IN, SC, SE, MB, PC, FI, WR, GO, FA). The one active plan for every lane (CLAUDE.md §2).
## Grade under CLAUDE.md §0.2: `paper`. A plan. It moves no row of THE NINE (`engine/season/requirements.yaml`) except as a slice close records, by re-reading each named conjunct on that close's tree.
## Written against: `73fd52c41` (`git rev-parse --short HEAD`, 2026-12-14). Design: `evidence/2026-12-14-state-of-the-union/fable_rewrite.md` §F and §G, amended by `decisions.md` (Opus's ten decisions, `ED-IN-0410`), `01_RECONCILED_PLAN.md` (R1 to R5) and `godot_decision.md` §7. Position census: a regex read of v14's 52 files (657 open rows); a source pointer `v14:<file>#<handle>` names the row's text, which this plan does not copy.

**Reading order:** §1 the rules · §2 the verb ledger · §3 the slices 0 to 9 and the GO lane · §4 the disposition of every v14 batch · §5 what stays for Jordan · §6 step 0 (the adoption edits) · §7 unplaced or uncertain.

---

## 1. The rules

### 1.1 Words used in this plan (CLAUDE.md §4: each is ordinary English, defined once here)

| word | meaning here |
|---|---|
| **slice** | a unit of work that ends in something a seeded realm visibly does. It spans lanes. It is built, closed once and deleted from this file; its closing commit is its record. Slices replace v14's batches, waves and lane order. |
| **realm line** | the falsifier every slice and every starting position carries: a seeded run of the shipped realm (`PYTHONHASHSEED=0 python -m engine.season.harness.aperture <k> --seeds 0 1 2`, or the instrument the card names), a count that must read above 0 in at least 2 of 3 seeds, and a named **control arm** (the parent sha, or the new setting at its control value) that reads the previous value. `<k>` is 2 unless the card names 4 (P10 exception (3)). |
| **FIRES / HAND** | the depth of a falsifier: FIRES reads the shipped realm; HAND reads a hand-built world or a case corpus. A slice closes on FIRES only; a HAND test is the author's inner loop. |
| **verb ledger** | §2: one line per row of `engine/season/verb_table.yaml`, saying which slice starts it, `LIVE`, or the slice close at which it is deleted if it is still not executing. |
| **pin boundary** | what a slice re-records at its close, in its one closing commit that names every mover (Jordan's 2026-12-14 group rule; amended P15 below). |
| **deletion group** | the deletions taken at one slice close, each with its exact-file `FORK:` row in `references/restructure_ledger.md` and every citing row, test and tag re-pointed in the same commit. |
| **new handle** | `S<slice>.<nn>` for a position no v14 batch owns; `GO.<n>` for the Godot steps, numbered as `godot_decision.md` §7. `B52.nn` and `B43.11` keep the handles `decisions.md` gave them. A v14 handle keeps its meaning (P4). |

### 1.2 How a slice is run

1. **Open on `main`'s tip.** Each slice opens on `main` after the previous slice merged, re-reads its base (V1: by symbol, from the last recorded reading) and re-reads the realm line of the slice before it on the merged tree before building.
2. **The gate rule.** A position that makes a verb or a mechanism START carries a realm line with named seeds and a control arm, and the setting or row that switches it on lands **in the same position**. No position ships "at control"; the line `DIALS AT CONTROL` does not exist in this plan (CLAUDE.md §0.2, RULED 2026-12-14: nothing ships inert or turned off).
3. **One close per slice.** One `methodology-close` per slice, on the test lanes its card names (CLAUDE.md §0.4 cl. 2, RULED 2026-12-14: the lane, never the whole suite where a lane owns the edit). Items commit as they are built, with no per-item ledger commit and no `.99` ceremony commit; the close is one commit carrying the readings, the pin boundary and THE NINE re-read.
4. **Stop condition (every slice).** The card's realm falsifier met in 2 of 3 seeds; the legibility and depth tables (slice 0's L and D rows) not below the previous close; every conjunct the card names re-read and its `holds:` written. A mechanism whose realm line reads 0 after **one** repair round is reverted or deleted at that close and reported in the close body; the slice still closes (P8).
5. **A closed slice is deleted from this file** in its closing commit. Nothing it carried moves to another slice silently: an unfinished position is placed on a named later card in the same commit, or cut with its reason.
6. **Order.** 0 alone. Then 1 and 2 together, each re-read on the merged tree. Then 3, 4 and 6 (lane-disjoint; at most three in flight). Then 5. The GO lane's contract half runs beside everything from slice 0's close; slice 7's close and slice 8 are last; slice 9 follows slice 8. Critical path: 0, 1, 4, 5, 7, 8.
7. **A waiting item** waits only behind a named open position whose trigger is reachable; it is re-read at the first slice close after that position closes; if still off or never formed, it is deleted in the next deletion group (Opus Decision 3). There is no second wait.
8. **Authored content** is drafted, shipped on and marked `[ASSUMPTION; Jordan to correct]`, and listed in the slice's PR body (D-19, P11). It is never left off for want of his word.

### 1.3 The two amended rules (Jordan's authorisation, 2026-12-14)

Jordan, 2026-12-14, answering question 2 of `fable_rewrite.md` §H (*"Authorise the rewrite's two rule changes"*): **"YES"** (as relayed to the author; the adopting PR body carries his words).

- **A-114, amended.** v14 let only B99 edit a row's `status:` in THE NINE. Now **at every slice close**, each conjunct the card names is re-run on the closing tree by its own `argv`; its `reading:` is written and its `holds:` flipped to what the reading shows; each row's `status:` is re-derived by `python -m engine.season.harness.register --requirements` and quoted in the close body. A conjunct may be flipped back to `no` by the same rule.
- **P15, amended.** v14 re-recorded stored goldens once, at B99, and deselected the 13 `shipped_pin` tests in CI. Now **stored pins (`_realm_goldens.py` SHIPPED, BUILD, CENSUS; `engine/season/runs/results.json`; the field goldens; `oracle_pins`) are re-recorded at every slice close**, in the closing commit, naming every mover; and the 13 `shipped_pin` tests are **re-selected** in CI (`valoria-ci.yml`'s `-m "not shipped_pin"` deselection removed) by the slice-0 close, so realm drift between slices is seen. A pin is re-recorded only after `git diff` since its commit shows the code it covers moved (CLAUDE.md §7).

### 1.4 Rules carried, changed, dropped

v14's rule rows (§3.A, §3.B), its decision rows that bear on a build, and its held-back list (§8.6). **J** marks a Jordan ruling.

| rule | v15 | why |
|---|---|---|
| P1 one status column | changed: the status is the slice card's position table; the instrument wins over the row | positions are rows, not blocks |
| P2 `GATE: none` is buildable | carried | — |
| P3b finished positions leave | carried, per slice (§1.2 pt 5) | — |
| P4 handles keep their meaning | carried; new handles in §1.1 | — |
| P5 one item one commit; per-batch phases | changed: items commit as built; one `methodology-close` per slice; no `.99` commit | the close ceremony outweighed the build (`fable_rewrite.md` §A pt 5) |
| P6 forward sweep | carried inside the slice close | — |
| P7 mid-batch cadence, `[skip ci]` | carried (file mid-slice; lane at close) | CLAUDE.md §0.4 |
| **P8 stopping rule** (J) | carried, plus §1.2 pt 4's one-repair-round rule; the `shipped_pin` exception ends at slice 0 | Jordan's P15 amendment removes the exception |
| P9 restoration rule (J, 2026-10-13) | **changed**: a verb item is not built until its realm line reads above 0 in 2 of 3 seeds | P9's hand-built exit certified 85% of gates that never observed a realm (`fable_rewrite.md` §A pt 1); needs no new ruling: Jordan's 2026-12-14 "nothing ships inert" supersedes it (ladder step 1) |
| **P10 horizon** (J) | carried: items at 2 seasons; a slice close is exception (3)'s horizon reading (4 or 8 seasons × seeds 0 to 2, as the card says); exception (2), arcs, stands | — |
| **P11 content is not the plan's** (J) | carried: drafted for correction (§1.2 pt 8) | — |
| P12 the telling rulings | carried | — |
| **P14 hash movers** (J) | carried: every position names its movers; before-reading = last recorded after-reading | — |
| **P15** (J) | **changed by Jordan, §1.3** | — |
| P16 build economy (J) | carried (1), (2); (3) one continuous run per slice; (4) changed: the close runs the slice's lanes, not `tests/valoria` whole | CLAUDE.md §0.4 cl. 2 (RULED 2026-12-14) |
| **P17 close economy** (J) | carried, read per slice; (3) "EQUAL item records no hash" carried | — |
| **P18 tests follow the lane** (J) | carried: each card names its pytest markers | — |
| V1 re-base at entry | carried, per slice | — |
| V2 a reading is a reader, never a guard | carried; the realm line is a reading quoted in the close body, not a test asserting a realm count | — |
| V3 asks answered by the ladder | carried | — |
| V4 / A-114 | **changed by Jordan, §1.3** | — |
| risk 4 defaults in force (v14 §9) | carried by reference: v14 §9's table stands at the FORK ref until a slice changes a row | — |
| risk 6 content is Jordan's | carried (P11) | — |
| one open batch per lane; waves W0 to W24 | dropped | slices replace them (`fable_rewrite.md` §G (d)) |
| 3.B one item, one commit | carried, without the `[skip ci]` per-item ledger commit | — |
| 3.B encoding movers | carried | — |
| 3.B two seasons | carried, with slice closes as exception (3) | — |
| 3.B design first | carried; the "ship the machinery at control" clause dropped | §1.2 pt 2 |
| 3.B authored values (D-19) | carried | — |
| 3.B settings at control (D-22) | dropped; B98 is cut as a batch, each flip moves to its mechanism's slice | Opus Decision 6; R5 |
| 3.B registry order; cite by symbol; the hash reading; the register's opening reading; the corpus reading; keyed refusal rows; `contest_owed`; display names after B41.11 | carried | — |
| 3.B the glossary always matches | dropped | its file sits under `proposals/…/unified/`, prose; terms come from code (`references/names_index.yaml`, CLAUDE.md §0.05) |
| 3.B generated attributes, curves not centres (J, `ED-IN-0403`) | carried | — |
| D-13 milestone horizon readings HZ-A to HZ-C | changed: each slice close is the horizon reading; HZ-C becomes slice 8's | — |
| D-17 no gate past two seasons | carried as P10 | — |
| D-38 `recall → revoke` row, listed for overrule | carried; read in slice 2 | — |
| v14 §8.4 hot files | carried for the files it names, within a slice; across slices the order is §1.2 pt 6 | — |
| v14 §8.6 design calls (J-held) | carried unchanged to §5 | they survive the ladder |
| v14 §8.6 content values | carried: drafted per slice (§1.2 pt 8) and listed in §5 | Opus Decision 6 row 3 |
| ED-IN-0408's three switches "shipped off" | changed: built on (B51, slice 5) | Opus Decision 6; RULED 2026-12-14 |
| R-05.b "a row leaves the table only by a ruling" | carried; `ED-IN-0409` (5) is read as that ruling for a row still not executing at slice 8 [ASSUMPTION; Jordan to correct] | §5 |

---

## 2. The verb ledger

(written below, after the slices it points into)

---

## 3. The slices

### Slice 0. A base that reads true

**Outcome.** Nothing new happens in the realm. The tree is green, the log can be read as an account (the chronicle says what each act was about and ends on a close), the instruments that read stories exist before anything they read, and dead settings and code are gone.

**Realm falsifier (FIRES).** At 4 seasons × seeds 0, 1, 2: the L and D tables of `fable_rewrite.md` §C recorded as the base every later close is read against; B36.14's planted stories read above 0 and the edge null reads 0 (control: B36.01's edge null arm); no red test but the one named clause of `test_cr17_odds_weighting.py` (carried to slice 1, R1). The deletion group's control: tallies equal (an encoding mover), seed 0 at 2 seasons, `aperture`'s executed-verb list unchanged.

**THE NINE.** R-07.d and R-09.b re-read, `holds` flipped (R-09.b with its default-pool control run once); R-01.a and R-04.c3 re-read (they rest on November trees); R-04.c1's chronicle half read through B36.06. **R-06.c is deleted, not flipped** (B45.02: `conviction_spread` exits 0 unconditionally, so "passes" observes nothing, CLAUDE.md §0.1 pt 2), and R-06.b leaves the table as non-counting (it can never hold and blocks R-06's `met`) `[ASSUMPTION; Jordan to correct]`.

**Lanes.** `in_season`, `wr_season`, `sc_season`, `fa_season`, `mass_battle`, `mb_season`, `engine` (GO.03).

**Pin boundary.** The field goldens and the contact table (B52.05, B52.06); the stored realm pins re-recorded once for the deletion group's encoding move; the 13 `shipped_pin` tests re-selected in CI.

**Stop.** No red outside the named `test_cr17` clause; `register --check` R0 = 0 and CITATIONS = 0; the L and D base recorded; THE NINE quoted.

| handle | one line | owner file | source pointer |
|---|---|---|---|
| B52.01 | finish the `shipped_pin` marker: every realm literal reads `_realm_goldens.py` or becomes a control | `engine/season/tests/_realm_goldens.py`, `conftest.py` | `decisions.md` Decision 1 item 1 |
| B52.02 | hole register: B25's duplicate H-943 to H-946 become H-952 to H-955; the nine citation findings fixed | `engine/season/hole_register.yaml`, `engine/season/data/fixtures.py` (comments) | Decision 1 item 2 |
| B52.03 | `test_cr27_lie`: the hearer is someone the teller has seen since he moved (the shipped rule) | `engine/season/tests/test_cr27_lie.py` | Decision 1 item 3 |
| B52.04 | `test_cr37_deposition`: bisect; a rate over draws, or a revert of the mover (P8) | `engine/season/tests/test_cr37_deposition.py` | Decision 1 item 4 |
| B52.05 | the contact table re-measured and exported; `export_mb_contact.py --check` added to CI (held back loudly: CODEOWNERS) | `tools/calibrate_mb_contact.py`, `references/mb_contact/` | Decision 1 item 5 |
| B19.71 | re-measure the duel table on the current duel engine; **merged into B52.05**: one measure, one export | `references/mb_contact/duel_grid.json` | `v14:valoria_master_workplan_v12_part27_cont.md#B19.71` |
| B52.06 | field goldens: bisect the mover (likely B20's `ee146e678`), confirm declared, re-record | `tools/ci_golden_modes_check.py` | Decision 1 item 6 |
| B52.99 | the slice-0 close run: the union of the lanes above, once; not a separate commit | — | Decision 1 item 8 |
| B45.02 | R-06.c deleted; R-06.b's false sentence corrected, and the conjunct removed as non-counting | `engine/season/requirements.yaml` | `v14:valoria_master_workplan_v13_part5.md#B45.02` |
| S0.01 | re-read R-07.d, R-09.b (default-pool control once), R-01.a, R-04.c3 on the slice-0 tree; flip `holds` (amended A-114) | `engine/season/requirements.yaml` | `fable_rewrite.md` §A pt 4, §B |
| B36.01 | the story bar's forcing arms and the edge null | `engine/season/harness/storybar.py`, `chronicle.py` | `v14:valoria_master_workplan_v12_part39.md#B36.01` |
| B36.02 | the strand shape line and the routes taken | `engine/season/harness/strife.py` | `v14:valoria_master_workplan_v12_part39.md#B36.02` |
| B36.03 | the chronicle prints why an act was taken | `engine/season/harness/chronicle.py` | `v14:valoria_master_workplan_v12_part39.md#B36.03` |
| B36.04 | closes by act and by clock | `engine/season/harness/arc.py` | `v14:valoria_master_workplan_v12_part39.md#B36.04` |
| B36.05 | open situations, the wear rule, idleness, the flat control | `engine/season/harness/storybar.py` | `v14:valoria_master_workplan_v12_part39.md#B36.05` |
| B36.06 | the chronicle says what each act was about, starts from a close, takes a focalizer | `engine/season/harness/chronicle.py` | `v14:valoria_master_workplan_v12_part39.md#B36.06` |
| B36.08 | the focalized journal, `journal(p, since)` | `engine/season/queries/person_q.py` | `v14:valoria_master_workplan_v12_part39.md#B36.08` |
| B36.11 | the turn: who closed what another opened | `engine/season/harness/storybar.py` | `v14:valoria_master_workplan_v12_part39.md#B36.11` |
| B36.14 | the story count: shapes, the first table, the plants; it also carries the L and D rows `[ASSUMPTION: their home]` | `engine/season/harness/storybar.py` | `v14:valoria_master_workplan_v12_part39.md#B36.14` |
| B36.15 | the story count's switches and the seat reading | `engine/season/harness/storybar.py` | `v14:valoria_master_workplan_v12_part39.md#B36.15` |
| B36.16 | the arc reader gets an entry; it reads the fourth link (a later act of the same person citing his arc act) | `engine/season/harness/arc.py` | `v14:valoria_master_workplan_v12_part39.md#B36.16` |
| B36.17 | `foreign_kinds` printed where `unrowed_acts` is (this keeps `foreign_kinds`: S0.04 does not delete it) | `engine/season/harness/aperture.py` | `v14:valoria_master_workplan_v12_part39.md#B36.17` |
| B51.13 | the balance instrument: `arms.py` reads any dial set in four arms | `engine/season/harness/arms.py` | `v14:valoria_master_workplan_v14_part4.md#B51.13` |
| B51.14 | the threads reader, `arc.py --threads` | `engine/season/harness/arc.py` | `v14:valoria_master_workplan_v14_part4.md#B51.14` |
| S0.02 | delete 11 settings (`attribute_level`, `effect_rate_gain` with `pool.py::rate`, `entrenchment_seasons`, `nerve_gain`, `competence_gain`, `field_morale_loyalty_gain`, `intent_disclosure`, `rival_gain`, `telling_privacy`, `fault_step`, `record_concluders`) | `engine/season/data/fixtures.py` and each carrier | Decision 2, settings |
| S0.03 | delete the dead state fields (`Rung.yield`, `Date.fired`, `Act[].returned`, `Proposition.support`, `Act.reads`, two matrix emits; `Rung.dates/sites/records` with an A-97 node citing ED-IN-0409 (5), listed for overrule) | `engine/season/state/`, `engine/season/write_matrix.yaml` | Decision 2, state fields |
| S0.04 | delete the dead code Decision 2 lists, less `foreign_kinds` (B36.17 reads it); `FORK:` rows for `stubwire.py`, `obligee_report.py`, `degree-sweep/`, `definitions_store.py` | the files named | Decision 2, code |
| S0.05 | read the 13 process-only blocking validators once against their `role:` lines; delete a dead one with its `FORK:` row (RULED 2026-12-14) | `references/ci_checks_registry.yaml` | Decision 2, validators |
| S0.06 | hole-register trim: 32 STALE-ROW, 9 SUPERSEDED, 5 IRRELEVANT rows and uncited SETTLED rows deleted; from now a closing commit deletes the row it closes | `engine/season/hole_register.yaml` | Decision 10 |
| S0.07 | CI re-selects the 13 `shipped_pin` tests (amended P15); held back loudly if CODEOWNERS gates the workflow | `.github/workflows/valoria-ci.yml` | §1.3 |

**GO lane beside slice 0** (each its own commit; not part of slice 0's close):

| handle | one line | owner file | source pointer |
|---|---|---|---|
| GO.02 | retire `jordanelias/valoria-game`'s tree (the orchestrator executes it on Jordan's go-ahead of 2026-12-14); new `project.godot` on ED-GO-0002's series; gdUnit4 vendored; compile job zero-tolerance | `valoria-game` (separate repo) | `godot_decision.md` §7 step 2 |
| GO.03 | export the kernel vectors (`U_VECTORS`, `SAMPLER_VECTORS`, the `fmath` vectors) as JSON behind an exporter with `--check`; the tests read it. Lane `-m engine` | `engine/engine_params/` (new JSON), `engine/tests/test_draw.py`, `test_fmath.py` | §7 step 3 |
| GO.04 | port the kernel (`H`, `H2`, `Draw.u`, samplers, `fmath`, `degree_from_net`, `sigma_leverage`): every vector bit-exact in headless gdUnit; control: one flipped key bit changes the word | `valoria-game` | §7 step 4 |

<!-- SLICES 1 TO 9 FOLLOW -->
