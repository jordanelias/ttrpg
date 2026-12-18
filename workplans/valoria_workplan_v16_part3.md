# Valoria workplan v16, part 3 of 5: lanes MB, FI and GO; after the nine

## Status: RATIFIED (2026-12-16, `ED-IN-0412`); part of `workplans/valoria_workplan_v16.md`, whose head (§1) governs. Resolves nothing at runtime (CLAUDE.md §0.05).

### 7.5 Lane MB: Mass battle

**Purpose and scope.** The contact table and field goldens (trunk). The armies and the squad grid closed with S-R04.

**Tracks** (1): `T0.mb`. **Claims and next actions:** `registers/handoffs/HANDOFF_MB.md`, one in-flight row per track. **Ledger:** `registers/editorial_ledger_mb.jsonl`. A session of this lane reads this section, §1, its requirement's card in §5 and §4.5; each row's full text is at its pointer (`git show 81e389745:workplans/<file>`).

#### `T0.mb` · trunk: the contact table and field goldens

- **Lane** MB · **serves** every lane (trunk) · **tests** `mass_battle`, `mb_season` · **hash class** MOVER (fields: the contact table; record: the three field-golden digests, re-recorded once) · **ids** MB-0125..0134; H-1541..1560 · **rows** 3.
- **PRs.** One PR: all rows.
- **Waits on** (the handle that needs it, and the handle needed):
  - `T0.mb` waits on `T0.in/1` (it moves a hash: the marker and the one base re-record first). Layer 1.
- **Provides** (who waits on which row): no other track waits on a row of this one (`R04.c5` and `R04.c5g`, which did, merged on it: `07bd1a3e`, `9d5b8cb4`).
- **Functions and keys** (owned or shared under §1.4.9): `tools/calibrate_mb_contact.py`, `references/mb_contact/duel_grid.json`, `engine/engine_params/mb_contact.json` (generated), `tools/ci_golden_modes_check.py` (`FIELD_PINS`), `tools/export_sim_params.py` (the row-level exclusion), `engine/engine_params/sim_params.json` (generated).
- **Write set** (stated by hand, since some or all of its rows carry no `WHERE` line; under `engine/season/` unless rooted): `tools/calibrate_mb_contact.py`, `tools/export_sim_params.py`, `tools/ci_golden_modes_check.py`, `references/mb_contact/duel_grid.json`, `engine/engine_params/mb_contact.json`, `engine/engine_params/sim_params.json`, `modules/mass_battle/core/contact_table_data.py` (generated).
- **From the code audit** (PR #692; the critic's corrected figure and adjusted fix govern; a condition binds only when the row edits that function; §14): B52.05 is the re-measure AUD-L13-02 names (hash class HIGH: mass-battle results and seeded pins may move; declared); it adds the row-level exclusion of AUD-L09c-01 and AUD-L13-04.
- **Realm lines** (each with its control; FIRES unless marked): `python tools/export_mb_contact.py --check` and `tests/valoria/test_export_mb_contact.py` green (control: both refuse on the parent sha, where the stored fingerprint `e3394cacb70c` is not the engine's `32c4cee2531c`); `python tools/ci_golden_modes_check.py` green on all three modes after the re-record (control: the parent sha, where `unit_field_mor0`, `cell_field_mor0` and `cell_legacy_mor1` each read `[BYTE-EXACT FAIL]`), with the mover named; the seed-0 realm hash before and after quoted (a MOVER if a field is fought); `tests/valoria/test_mass_battle_partition.py` re-run after the export and its reds listed by row against the named-reds list (all five are B19.69's, hole row H-1523, after `R09.mb` closed: rows 1, 3 and 5 declared red under `ED-MB-0104`, row 2 moved by PR #659 and routed there by `HANDOFF_MB.md`'s nominal-grid row).

| handle | one line | owner | source pointer |
|---|---|---|---|
| B52.05 | the contact table re-measured and exported; its CI line is CI-only and deferred to THE COUNT (§1.4.7): the lane test `tests/valoria/test_export_mb_contact.py` reads the same fingerprint, so the `mass_battle` lane sees a stale table without it; `export_mb_contact.py --check` refuses today (fingerprint `32c4cee2531c` against `e3394cacb70c`); the close line also quotes the gauge's RESULTS read; S-R09.mb.02 followed this and B52.06 (landed). A re-measure moves mass-battle results and may move seeded pins: declared `MOVER (fields)`, before and after quoted (AUD-L13-02; two commits since the stored fingerprint touched its inputs). `tools/export_sim_params.py` stops copying the generated contact table into `sim_params.json` (57,044 lines, 1,419,114 bytes today, read by nothing) by a ROW-LEVEL exclusion: the existing carve-out is whole-directory, and `test_export_sim_params.py` pins it (AUD-L09c-01, AUD-L13-04) | `tools/calibrate_mb_contact.py`, `references/mb_contact/`, `engine/engine_params/mb_contact.json` | D1 item 5 |
| B19.71 | the duel table re-measured on the current duel engine: **merged into B52.05**, one measure, one export | `references/mb_contact/duel_grid.json` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part27_cont.md#B19.71` |
| B52.06 | field goldens: bisect the mover (likely B20's `ee146e678`), confirm declared, re-record | `tools/ci_golden_modes_check.py` | D1 item 6 |

### 7.9 Lane GO: Godot

**Purpose and scope.** The two tracks in `valoria-game`: the Godot seat and the kernel. They feed R-04.c1's Godot seat and R-09's second implementation; the seat's contract half closed with S-R04.

**Tracks** (2): `R04.c1g`, `R09.kernel`. **Claims and next actions:** `registers/handoffs/HANDOFF_GO.md`, one in-flight row per track. **Ledger:** `registers/editorial_ledger_go.jsonl`. A session of this lane reads this section, §1, its requirement's card in §5 and §4.5; each row's full text is at its pointer (`git show 81e389745:workplans/<file>`).

#### `R04.c1g` · the Godot seat (in `valoria-game`)

- **Lane** GO · **serves** R-04 · **tests** `valoria-game` CI · **hash class** n/a · **ids** GO-0021..0030; none (other repository) · **rows** 1.
- **PRs.** One PR: GO.08; `R04.c1/1` (GO.07e and the contract half) landed in `d6a2cdfa`; outside the merge order of this repository.
- **Functions and keys** (owned or shared under §1.4.9): `valoria-game` `game/`.
- **Write set** (stated by hand, since some or all of its rows carry no `WHERE` line; under `engine/season/` unless rooted): `valoria-game` `game/` (another repository).
- **Realm lines** (each with its control; FIRES unless marked): GO.08 is not runnable in this repository and a person's play is a human act: it did not gate S-R04's close.

| handle | one line | owner | source pointer |
|---|---|---|---|
| GO.08 | the Godot seat: scenes render `Situation`, `Offer`, journal, recap; the pick goes through the pipe; view only; Jordan plays one season; not runnable in this repository, and a person's play is a human act: c1g did not gate S-R04's close; 'a player at a seat can read how' is met by the engine journal (B36.08) and the recap | `valoria-game` | `godot_decision.md` §7 step 8 |

#### `R09.kernel` · the kernel in Godot (in `valoria-game`)

- **Lane** GO · **serves** R-09 · **tests** `valoria-game` CI · **hash class** n/a · **ids** GO-0031..0040; none · **rows** 2.
- **PRs.** One PR: GO.04; GO.03 landed in `042b2669` (PR #697, merged); outside the train.
- **Functions and keys** (owned or shared under §1.4.9): `valoria-game`'s kernel files; if the SHA-256 fallback is taken, this repository's `state/draw.py` and `state/ids.py`, a MOVER of every pin, re-recorded at the next close.
- **Write set** (stated by hand, since some or all of its rows carry no `WHERE` line; under `engine/season/` unless rooted): `valoria-game` (another repository); on the SHA-256 fallback only, this repository's `state/draw.py` and `state/ids.py`.
- **Realm lines** (each with its control; FIRES unless marked): GO.04: every draw vector bit-exact in headless gdUnit, keys at or above 2^63 included (control: one flipped key bit changes the word).

| handle | one line | owner | source pointer |
|---|---|---|---|
| GO.02 | **DONE**: `valoria-game`'s stale tree retired (Jordan, 2026-12-14), `valoria-game` PR #3, recorded as `ED-GO-0010`; listed once here so R09.kernel and R04.c1g can cite it | `valoria-game` | `godot_decision.md` §7 step 2 |
| GO.04 | port the kernel (`H`, `H2`, `Draw.u`, samplers, `fmath`, `degree_from_net`, `sigma_leverage`); `sigma_leverage_parity.json` reproduced; if BLAKE2b proves impractical, the oracle's mix moves to SHA-256, re-recorded at the next close in its union (§1.3 (b)); the fallback edits this repository's `state/draw.py` and `state/ids.py`, which every seeded hash reads: they are in R09.kernel's write set and the fallback is a MOVER of every pin | `valoria-game` | `godot_decision.md` §7 step 4 |

---

## 8. After the nine

**THE COUNT** (the final integration read, not a tenth slice; the old B99 re-take). Opens when all nine closes have merged; taken on `main`'s tip by one session the coordinator names. It reads: every conjunct by its own `argv` (B99.01, at its source horizon, P10 exception (1)); every §6 row started or deleted; 8 seasons × seeds 0, 1, 2 all-on against the base reading (HZ-C); the six roles' fifty-five settings re-read (B98.87); `choice_temperature` by H-96's rule; the L and D tables against the base reading; the open items (an unfinished flee; the HELD threadwork rows; every `[UNVERIFIED]` figure of §13 that its 8-season reading settles) listed. Then the 13 `shipped_pin` tests are re-selected (§1.3 (a)), the full gates run once (`pytest tests/valoria -n auto`, `engine/season/tests`, `engine/tests`), and **GO step 9**: B41's behaviour pins (B41.08 to .10, .14; B41.06's export landed in `R04.c1/1`, `d6a2cdfa`) recorded on the count's tree; their exit lines name the engine port's layers as consumers. Its commit re-records nothing a closer did not declare; a red is owned by the last close (§1.4.2 (e)).

**Pass rule.** THE COUNT passes when all nine rows read `met` on its tree. A row that reads `partial` or `no` is listed with the conjunct that fails, the track that owns it and where it goes: back to that track for one repair round, or to Jordan with the reading. THE COUNT also reads the held thread rows once and decides them as §11 C1 (ruled 2026-12-16) says: revived by then, or deleted in a deletion group of their own, each row with its `FORK:` row. THE COUNT is not done on a list alone: the engine port below opens on a pass, or on Jordan's word.

**READ at `main` `191d1e9d` (tree `e519894b`), 2026-12-18, python 3.11, `PYTHONHASHSEED=0`: THE COUNT DOES NOT PASS (3 of 9 rows met).** The 26 distinct conjunct commands each ran once; all exit 0 except R-07.d (exit 1). The readings are in `engine/season/requirements.yaml`; each row below is the register's own derivation.

| row | reads | the conjunct that fails | owner and where it goes |
|---|---|---|---|
| R-01 | partial 2 of 3 | R-01.a: ARC lane `check R3` 90 of 97 (a one-seed boolean) | Jordan: the instrument or the claim |
| R-02, R-03 | met | none (R-03.c passes, 7 tests) | none |
| R-04 | partial 5 of 9 | a: 4 of 9 gated verbs execute; c2: `closed False` at seed 0; c4: the beaten side's leaving not re-read (carried 0); c5: `challenge` 0 at seed 0 | S-R04's tracks, one repair round; c4's leaving half needs a reader |
| R-05 | not met | a, b, c: 31 verbs never attempted, built out 26/26/25 of 75, null scenes 56/33/71 | Jordan: the 25 held verb-row deletions (PR B) |
| R-06 | partial 2 of 3 | a: 4..12 of 12 candidates carry a nonzero pursuit score, `examine` excluded | BA1 content (Jordan's cells) |
| R-07 | partial 2 of 4 | c: stance receipts on the losing side 0; d: red since PR #751 (R04.c7, bisected: `e5afc04d` green, `86760467` first red) | S-R07 (c); the R04.c7 owner (d), one repair round |
| R-08 | partial 2 of 3 | a: unread, no instrument prints a tied pair's choice score | needs a reader, or Jordan's ruling on the claim |
| R-09 | met | none (R-09.a passes at this tip, 10 tests; it read `no` at S-R09's close, the repairing merge not bisected) | none |

**L and D, eight seasons, seeds 0 | 1 | 2** (`arc --seed s --seasons 8 --tables`; the base reading of `b86d9e0bd` is four seasons, so the tip's four-season reading of S-R05's close stands beside it): acts 2746 | 2596 | 2679 (base 2143 | 2158 | 2130; tip at four 1496 | 1357 | 1393); L1 45.0 | 44.6 | 41.8% (base 40.4 | 36.5 | 30.1); L2 chain ends depth 3 or more 13 | 144 | 22 (base 232 | 23 | 45; seed 1 reaches depth 7); D choice to consequence 0.5 | 7.0 | 0.8% (base 11.1 | 1.2 | 2.3); own line 2.6 | 4.8 | 6.0% (base 3.5 | 1.9 | 2.6); deaths 25 | 15 | 5 (base 0; none before season 4); fields fought 11 | 9 | 3; strands concluded 0 at every seed; built out at eight seasons 30 | 30 | 31 of 75 (aperture CONTROL `content_hash EQUAL`, acts 1745 | 1769 | 1834). The act count fell by about half against the base mainly because #716 turned `cohort_moves_on` on (B38.88: oblige 345 to 0); seed 0's base chain depth was that flood (191 of 232 chains `oblige-establish-oblige`). Deltas are read against each seed's own base: the spread between seeds is as large as most of them.

**H-96 and the six roles.** `choice_temperature` 0.1 stays the largest grid value above one half (strict-top-decided of 276 readings: 54.0 | 50.4 | 54.0%; 0.25 reads 39.1 | 38.8 | 37.0); seed 1 clears it by one reading. The `pairs proceeding` slope readings (B98.87's instruction) ran for five arrangements at seeds 0, 1, 2 and are not summarised here.

**Gates, run once, locally.** `engine/tests`: 886 passed. `tests/valoria`: 1117 passed, 23 failed, 2 xfailed. `engine/season/tests` (`-n auto --dist worksteal`): 4010 passed, 78 failed, 1 skipped, 1 xfailed (3 h 10 min). Reds classed: BY DESIGN `test_export_mb_contact` x3; KNOWN `test_names_chain` x3, the mass-battle partition and contact-draw tests, `test_in62_decision_spread` x4, `test_cr17_odds_weighting` x3, `test_governance_build` h2 and 24d_i; NEW, not on the list: `test_engine_does_not_import_systems` x4 (three engine test files import `systems/`), `test_degree_ladder_single_owner`, `test_import_cycle_game_state_npe` (5 cycles, 3 declared), `test_oracle_pins` x5 (`season_registries.json` pin stale); of the season reds a sample of six was bisected by first-parent merge: three first red at #751 (`86760467`, R04.c7: `test_vm_mat_a_mending`, `test_cp_t01_05_npc_effort`, and R-07.d), two at #750 (`ee8fc137`, R04.c4/2: `test_boot_module`, `test_sc01_the_bar`), two red already at `e041d6b` (`test_kin`, `test_vm_mil_c_muster`); the rest of the 78 are unattributed. `-m shipped_pin`: 12 of 13 pass; `test_24d_i` is red (the dwelling arms part by 31 acts, bound 3), so the 13 are NOT re-selected.

**`restore` and `revoke`** (bisected on seed 0, four seasons, first-parent merges from `e041d6b`): `revoke` attempts 4 to 0 first at #704 (`5557c95a`, R04.c2, which narrowed its formation); `restore` 4 to 0 first at #716 (`72d57abb`, `cohort_moves_on`; its attempts were 88 at the merge before). Both are formed and offered, never attempted. Neither is a one-line cause, so neither is fixed here.

**Open items.** Flee: no verb row or code exists (S-R04.c5.02, .03 unbuilt). Threadwork (§11 C1, not revived): PROPOSED deletion in its own group, each row with a `FORK:` row: `tie`, `knot`, `thread_read` and their settings (`telling_privacy`, `confidence.broken`, `legibility_curve`); not done here, and `tie` is live (executes at all three seeds: 6 | 13 | 2 at four seasons, refused 23 | 22 | 19 times), so deleting it moves the realm hash. The 25 verb-row deletions (PR B) stay Jordan's. `[UNVERIFIED]` figures of §13 settled at eight seasons: deaths 25 | 15 | 5; `covenant.offered` 24 | 43 | 44; accept executed 1 | 1 | 0; `fight` executed 0 | 1 | 0. GO step 9 owes, in `valoria-game` and `oracle_pins.json`: `module_scenes` (B41.08), `halts` (B41.09), `scenarios` (B41.10), and the exit lines (B41.14); `slice1`, `slice2` and `surface` exist and their pins read stale (`test_oracle_pins`).

**Not run.** The R-04.c4 leaving half; R-08.a's tied-pair score; the 55 settings' three-point sweeps; `-m shipped_pin` before and after a re-record (no re-record was made); CI (read once on this commit's PR, not as a gate).

**What it certifies.** An engine that carries the nine requirements, each read on the shipped realm. Not the game: §11 C3 lists what no requirement names (an ending, saving, onboarding, character creation, the passage between scales), and nothing here builds them.

**CI is read again here** (§1.4.7): THE COUNT's commit is the first whose CI result the plan waits on, and the deferred CI list is built on it (the `shipped_pin` job, the `export_mb_contact.py --check` line, and the audit items that need a workflow line changed), each as Jordan rules. B41.09's `halts` roster, a contract item, writes its own `ED-GO-` row from the GO-0011..0020 block (R04.c1's, closed) under B41.13's rule; B41.08 and .10 re-run `--build` in their own commits and write none.

| handle | one line | owner | source pointer |
|---|---|---|---|
| B99.01 | every conjunct of the nine read once, longer | `requirements.yaml` (readings) | `FORK:81e389745:workplans/valoria_master_workplan_v12_part44_cont3.md#B99.01` |
| B98.87 | the six roles' fifty-five settings re-read on the finished realm | reading | `FORK:81e389745:workplans/valoria_master_workplan_v12_part44_cont2.md#B98.87` |
| B41.08 to .10, .14 | each module pinned at its own entry; the halt roster; the scenario worlds; the first behaviour pin and the exit lines (B41.06 landed in `R04.c1/1`, `d6a2cdfa`) | `harness/port_oracle.py` (landed with `R04.c1/1`, read) | `FORK:81e389745:workplans/valoria_master_workplan_v12_part29_cont.md#B41.08`, `#B41.09`, `#B41.10`, `#B41.14` |

**The engine port** opens only after THE COUNT (`godot_decision.md` §7 step 10 onward; called "slice 9" there). Producers in worktrees in `valoria-game`; a red is fixed in the port, or in canon via the ledger and re-exported, never hand-edited (ED-1050).

| handle | one line | falsifier |
|---|---|---|
| GO.10a | data loaders on `season_registries.json`, `sim_params.json`; twelve boot invariants abort on failure | loaders equal the oracle's at seeds 0, 1, 2 |
| GO.10b | state and boot | `build_realm(s).content_hash()` equal at s = 0, 1, 2 |
| GO.10c | queries and decision | B41.05's offer digests equal per deliberation |
| GO.10d | loop, seam, manifest | the one-season realm hash equal |
| GO.10e | modules at their own entries (B41.08), the contact table as JSON | the realm hash equal at 4 seasons |
| GO.11 | the Godot seat calls the GDScript engine; the pipe client and GO.07e's entry point deleted if nothing else reads them | GO.08's two-season run gives the same hashes with no Python process; a GDExtension only past a time ceiling Jordan names |
| GO.12 | Jordan decides the oracle's future (retire it, or keep it), on a one-page reading of game-code churn per month and whether THE NINE holds on the ported engine | his word; if retired, exporters and parity tests leave with `FORK:` rows |

---
