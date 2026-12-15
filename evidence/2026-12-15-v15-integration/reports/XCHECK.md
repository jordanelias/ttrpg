# Cross-system checks on workplan v15 (run before Fable, at Jordan's word)
Two readings by script over the plan and its v14 position texts (`git show 81e389745:workplans/*`), plus the code at HEAD a5271c2.
Scripts and raw outputs: scratchpad/xcheck/ (placed.py, edges.py, where.py, io.py; edge_classes.json). Read-only; nothing under the repo written.
Method limits [GAP]: edges are read from each position's `DEPENDS ON` line only (not `GATE:`); function clashes from backticked names on `WHERE` lines (a heuristic: a clash is a candidate until the two positions are read); event/setting tokens only where the plan backticks them as one token.

## Check 1. Interdependency (plan edges)
**1a. Plan arithmetic holds.** 329 placed census rows (§6) reconcile: 325 parsed from the card tables plus B44.08, B47.01, B45.03 (T0.03 absorbs) and B44.R2 (placed beside S-R04.c2.03) = 329. No position is placed twice. (Parser had 5 false duplicates until a mixed-prefix bug was fixed.)
**1b. Declared edges.** 502 `DEPENDS ON` edges from 224 placed positions:
| class | n |
|---|---|
| target in the same track | 226 |
| target is a closed row (absent from the 657 open rows) | 185 |
| target in another track, order enforced by the plan's pairs or T0 | 25 |
| **target in another track, order NOT enforced** | **26** |
| **target is an open v14 row that v15 does not place** | **40** (8 are `B98.99`, a cut close; B98.09, B98.11, B23.03 are cut pointer rows; the rest are substantive, below) |

**Unplaced targets that matter** (position → the open row it needs that no slice schedules): B32.14→B32.13 and B32.21→B32.19 (c2); B23.08, B23.10→B23.05 (c4w); B28.31→B28.13, B28.34→B28.10/.11, B28.35→B28.10, B28.09→B28.08, B98.58→B28.08 (c3); B28.14→B28.13 (c6); B26.06→B26.05, B26.10→B26.09 (c7); B32.24→B32.22 (c3); B36.14→B36.13 (readers); B37.10→B37.07 (c2d); B38.03→B38.02 (c6.ch); B38.88→B38.85, B51.07→B38.22/.23/.53, B51.51→B38.23, B39.20→B39.17, B51.15→B51.19 (motion); B39.11→B39.10 (c1); B47.04→B47.03 (R08.in); B98.60→B39.32 (c2); B98.36→B33.30 (c6); B98.07→B98.09/.11 (R07.ch). Each is a position whose own gate reads something v15 never builds. Whether a given edge is hard (gate) or soft (a setting's flip waits on its mechanism) needs the position read; the plan's §1.2 pt 5 says a waiting item waits only behind a named position, so a target outside the plan fails that rule as written.

**1c. Track-level merge-order cycles** (D-track must merge before A-track on a declared edge, A-track on another; a track is one PR, §1.1). Edges verified in the v14 text:
- R04.c2 ⇄ R04.c3: B28.03 (c2)→B28.02 (c3); B98.58 (c3)→B28.03 (c2).
- R01.motion ⇄ R01.readers: B51.13 (readers)→B51.10 (motion); B51.07 (motion)→B51.13 (readers); the plan also forces readers before motion (§1.4.9).
- R04.c1 ⇄ COUNT: B41.07, B41.11 (c1)→B41.06 (the oracle-pins exporter, placed in THE COUNT); B41.06→B41.03/.04 (c1). THE COUNT opens only after all nine closes, and S-R04 cannot close without c1.
- R04.c3 ⇄ R01.motion: B51.15 (motion)→B51.20, B50.02 (c3); B51.21 (c3)→B51.12 (motion).
- R07.ch ⇄ R04.c2: B37p.03 (c2)→B37p.01 (R07.ch); B32.33 (R07.ch)→B32.14 (c2). Longer loops close through the plan's own pairs (c4→c4w→R07.ch→c2→c3→motion→c6→c4).
Resolution is the coordinator's: split a track into two PRs, or drop a soft edge. As written (§1.4.3's train, one PR per track) no merge order satisfies them.

**1d. Cross-track order not enforced (26)**, beyond the cycles: B22.11 (c4)→B22.06/.08 (c6); B22.13 (c1)→B22.09 (c6); B28.06, B28.37 (c5)→B28.02/.05 (c3); B39.37 (R06.ch)→B39.12 (c1); B98.55 (c4)→B98.33 (c6); B98.28 (c6)→B47.08 (motion); B98.92 (R09.engine)→B98.02/.58 (c3); B51.52 (motion)→B32.01/.05 (c3); B41.06/.09/.14 (COUNT)→B41.03/.04/.13 (c1). Full list: edge_classes.json.

**1e. Two tracks naming one function (34 candidates; the plan's §1.4.9 declares some).** Not on the plan's list or contradicting it:
- `effects_combat.py::_eff_march`: c4 (B22.04), c6 (B22.07), c4w (B23.09). Plan §1.4.9/§4 says c4 and c5, "distinct functions".
- `effects_information.py::_eff_give`: c3 (B28.02), c4w (B23.17).
- `effects_governance.py::_eff_succeed`: c2 (B37p.03), R07.ch (B32.33). Card says "distinct function".
- `sigma.py::contest_input`: c1 (B22.13), c2 (B28.03, B32.14), c3 (B28.02, B32.26), c5 (B28.06). Listed only as "functions or keys".
- `world_q.py::field_defender`: c4 (B22.29), c4w (B23.10). `person_q.py::legitimacy`: c2 (B32.07), c3 (B33.51). `world_q.py::reception`: c2 (B32.14), c3 (B28.05).
- `fixtures.py::withheld_verbs`: c4 (B22.23/.27/.34) and c7 (B26.06/.10/.13); §2 says c4 and c6 empty it.
- `options.py::opening_set`: motion, c4, c4w, c7. `verb_table.yaml::surveil`: c6 (B12c.10), c7 (B26.15). `rosters.yaml` blocks `graded_tasks` (5 tracks), `referent_classes` (4), `occasion_answers` (5; declared append-only).
- Declared and serialised by the plan (so not defects): `strife.py::strands_block`, `chronicle.py::lines`, `REVOCATION_RULES` (distinct keys).

## Check 2. Input/output closure (what each falsifier reads vs who writes it)
**2a. Event kinds read by card falsifiers** (10 backticked tokens): `case.opened`, `compliance.withheld`, `matter.determined`, `person.died`, `petition.carried`, `succession.claimed`, `transfer.made`, `war.declared` each appear in `verb_table.yaml` and in code. `stance.moved` is declared by one verb row only (`forgive`, 0 of 12 formed attempted). **`coherence.changed` appears in neither** (a thread kind; under Jordan's "leave threadwork dead" it leaves with R05.thread). The readers add: `unit._friction` set and never read (S-R09); the `aperture.py:601` stance counter reads a Receipt label a loser's write does not carry (S-R07); `dearth` has no emitter (S-R01).
**2b. Settings the cards switch on, at their shipped value today** (all 42 that exist are read from `DEFAULT_FIXTURES.get`): control is the shipped value for age_step 0.0, illness_rate 0.0, famine_loss 0, body_mend False, aim_gain 0.0, risk_gain 0.0, scar_weight_shift 0, scar_season_cap None, confliction_weight 0, kin_bond 0.0, notice_arm 'off', refusal_axis None, said_choices 1, self_told_floor 0.0, rival_gain 0.0, sworn_bond 0.0, watch_step/distance_step 0.0. So the control arms the cards name ("the setting at its control value") are reproducible from the shipped fixtures; those controls are real controls. `occasion_steps` ships 4.5, not 0 (the S-R08 reader found B51.17's gate assumes 0.0). `choice_temperature` 0.1. `rival_precedence` 'draw'.
**2c. Settings named on cards that do not exist as Fixtures today:** `scruple_temper` (no position anywhere names it: 0 hits in all 52 v14 files), `dues_valence`, `held_reading` (created by positions, ship 0 / `any`), `window_responses` and `crossing_step` (BLOCKED in v14: "stays empty", the card says drafted and on), `management_orders` (a `rosters.yaml` key, empty), `effective_ob` and `removal_arm` (dead code S-R05.03 deletes).
**2d. Instrument flags the falsifiers use:** exist today: `--seeds` (aperture), `--chains` and `--min-depth` (chronicle), `--remove` (storybar), `--strands` (strife), `--case` (headless). **Not on the instrument the card implies:** `--pick` exists only on `governance_spine`, not chronicle (B36.06 adds it to chronicle); `--focus` and `--threads` exist nowhere (B36.06, B51.14 add them). Those falsifiers wait on their own positions.
