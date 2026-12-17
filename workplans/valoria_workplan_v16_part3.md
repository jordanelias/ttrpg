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

### 7.7 Lane FI: Field investigation

**Purpose and scope.** The telling (what a teller chooses to say). It feeds R-07. Inquiry closed with S-R04.

**Tracks** (1): `R07.fi`. **Claims and next actions:** `registers/handoffs/HANDOFF_FI.md`, one in-flight row per track. **Ledger:** `registers/editorial_ledger_fi.jsonl`. A session of this lane reads this section, §1, its requirement's card in §5 and §4.5; each row's full text is at its pointer (`git show 81e389745:workplans/<file>`).

#### `R07.fi` · knowledge stays imperfect: tellers choose, notices are drawn

- **Lane** FI · **serves** R-07 · **tests** `fi_season` · **hash class** MOVER (behaviour) · **ids** FI-0026..0035; H-1461..1480 · **rows** 7.
- **PRs.** One PR: all rows.
- **Waits on** (the handle that needs it, and the handle needed):
  - `R07.fi` waits on `T0.in/1` (it moves a hash: the marker and the one base re-record first). Layer 1.
- **Provides** (who waits on which row): no other track waits on a row of this one.
- **Functions and keys** (owned or shared under §1.4.9): `queries/world_q.py` (`_of_stamped_class`, `own_referents_of_class`), `Fixtures` `said_choices`, `notice_arm`, `self_told_floor`.
- **Write set** (stated by hand, since some or all of its rows carry no `WHERE` line; under `engine/season/` unless rooted): `data/fixtures.py`, `queries/world_q.py`, `epistemic.py` (`notice`).
- **From the code audit** (PR #692; the critic's corrected figure and adjusted fix govern; a condition binds only when the row edits that function; §14): `notice_arm` ships `off`; B98.18 switches it on. The audit's other option, deleting the arm, contradicts this row and is not taken (AUD-L02-05).
- **Realm lines** (each with its control; FIRES unless marked): a teller's choice read in events (`said_choices` is a setting, not an observation) and a told claim that differs from the teller's own, in 2 of 3 (control: `said_choices` 1); a notice drawn (B98.18), read through T0.04.

| handle | one line | owner | source pointer |
|---|---|---|---|
| B98.17, .18, .19, .89, .94 | a teller chooses what he tells; `notice_arm` on; the notice obstacle at its gate (its `record_concluders` half is deleted by S-R05.01); the telling ships `unshared_first` and `seen_since_move` if not already; `self_told_floor` at its gate; B98.17's line reads the teller's choice in events; B98.94 is realm-inert by its own STOPS IF (hash equal; 2 of 86 persons marked unaware, by its own reading, seed and horizon not recorded `[UNVERIFIED]`): its gate restated or it is deferred at S-R07's close | `data/fixtures.py` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part44.md#B98.17` … `#B98.19`; `FORK:81e389745:workplans/valoria_master_workplan_v12_part44_cont2.md#B98.89`, `#B98.94` |
| B44.03, .09 | a man keeps his classed rows on one dead he has not heard of; the named teller on reach, designed first; B44.09 owns the teller chain (99.8% of hearsay named no teller on the 2026-12-06 review's tree: chains {0: 9,088, 1: 20}, seed 1, two seasons `[UNVERIFIED on merged main: a stored reading]`) | `queries/world_q.py`; design file | `FORK:81e389745:workplans/valoria_master_workplan_v13_part4.md#B44.03`, `#B44.09` |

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
