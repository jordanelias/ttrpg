# Adjudication of the ten decisions, 2026-12-14 (taken on Jordan's behalf)

Reference only (CLAUDE.md §0.05). Read-only: nothing here is applied. Tree: `main` at `454f262b2`.

## Verdict

All ten decisions are settled by Jordan's own rulings, the plan's precedents, or what clearly suits the code. **None needs Jordan.** The tree is redder than the audit reported. Fourteen tests fail. On top of those, the field-goldens CI job (blocking) is red on three modes. One repair batch goes first. After it, "shipping on" means flipping now every setting whose inputs already exist, deleting what nothing will justify, and drafting content values and shipping them for correction. Pins are re-recorded only at named group boundaries, and the stored realm goldens wait for B99, as P15 already says.

**Re-run by me, at `PYTHONHASHSEED=0`:**
- The four red files: 14 failed, 29 passed (`test_cr27_lie` ×7, `test_cr17_odds_weighting` ×3, `test_cr37_deposition` ×1, `test_export_mb_contact` ×3).
- H-96's temperature sweep, seeds 0 to 2.
- `ci_golden_modes_check.py` exits 1: `unit_field_mor0`, `cell_field_mor0`, `cell_legacy_mor1` fail byte-exact. New; the audit missed it.
- `test_go07_…_two_hash_seeds` (two processes) passes in 46 s and is not deselected.
- `register --check`: R0 4, R2 24, CITATIONS 9. `freshness_gate`: 7 of 7 fresh. `-m shipped_pin`: 13 tests.

---

## DECISION 1 — One repair batch restores a green baseline before B22, B26, B28, B45 and B50 open

**DECISION.** Yes. Add one batch, `B52-in-green-baseline` (lane IN, cross-cutting). It opens on `main` once the batches now in flight have merged, and it gates B22, B26, B28, B45 and B50. Its close is pin group G0. It holds eight items:

1. **B52.01 — finish the shipped-pin marker.** This is the perturbation step of the deferred-pins proposal, §6 step 1, ratified by #643 and never done. Every realm-output literal outside `_realm_goldens.py` either reads from that file, so the marker selects it, or is rewritten as a control (Decision 7). Hash: unchanged.
2. **B52.02 — the hole register.** The four later duplicates (B25's H-943 to H-946, committed in `81e389745` after B20's and B27's rows) become H-952 to H-955. Their six `[JUSTIFIED]` tags in `data/fixtures.py` (comments) and `HANDOFF_FI.md` row 8 are re-pointed. The 9 CITATIONS findings are fixed: four line numbers corrected, four fabricated quotes deleted (H-119, H-136, H-173, H-174) and H-25 re-read. R0 must read 0. R2 must not rise above 24 (the plan's rule for the register's opening reading). Hash: unchanged.
3. **B52.03 — `test_cr27_lie` (SC).** The fixture makes the hearer someone the teller has seen since he last moved, because B49.04's `telling_hearers: seen_since_move` is the shipped rule. The fixture is stale; the game is right. Hash: unchanged.
4. **B52.04 — `test_cr37_deposition` (FA).** It reads 37 Failures in 40 draws; the heir's claim won 0 of 3 strips. Bisect from its last green. If a draw stream moved under an unchanged rule, the test reads a rate over its draws instead of one seed's outcome. If a rule moved, the item that moved it is reverted (P8). Hash: unchanged, or a revert.
5. **B52.05 — the contact table (MB).** Re-measure with `calibrate_mb_contact.py run … --workers 4` and re-export. The fingerprint has been stale since B18 (`5daf448d7`) and B42 (`224e09bb4`). The adopting PR also adds `export_mb_contact.py --check` to CI's exporter list; the registry has proposed this line since B19a. Hash: moves fields.
6. **B52.06 — the field goldens (MB).** Bisect between `8c054ba79` (the last pin edit) and HEAD; B20's `ee146e678` is the likely mover. Confirm it was declared, then re-record. The deferred-pins ruling (b) says the MB batch that moves the field goldens re-records them, and B20 did not. Hash: no world move, only the record.
7. **B52.07 — `choice_temperature` to 0.5** (Decision 5). Hash: moves (behaviour).
8. **B52.99 — the close.** One run of the union of the items' lanes: `-m "in_season or sc_season or fa_season or mass_battle or mb_season"`, plus `tests/valoria/test_export_mb_contact.py` and `ci_golden_modes_check.py`. Seeds 0 to 2 are read at base and close. Stop condition: no red outside the deselected `shipped_pin` set.

**Pin policy.** G0 re-records only non-P15 records (field goldens, the contact artifact, what B52.01 converts); SHIPPED, BUILD and CENSUS wait for B99.

**Ladder.** Step 4: P8 (a carried red is fixed or recorded, never silent) and P17's carried-red rule assume the causing batch owns its red; these have no owner. Step 5: every later close starts on a base it did not break.

**Evidence.** The 14 failures (cr27 line 103: "`lie` to p_other was not offered"; line 171: "the control must still offer `tell`"); the contact table's STALE CALIBRATION refusal; golden modes red; R0 naming H-943 to H-946; `git log -S'id:        H-943'` puts `ee146e678` (B20) before `81e389745` (B25).

**Overrules.** Amends §8.1's IN order (B52 first) and §8.2's edges. Nothing ratified is overwritten.

**Consequence.** About a day of IN work. Every later close starts green, and a red at a close then belongs to that batch.

## DECISION 2 — The deletion list

**DECISION.** Delete most of it. Four settings stay and are turned on. A handful of items stay because an earlier ruling already decided them. Every deletion follows the same discipline: delete it, re-point any hole row, test or plan item that cites it, and write an exact-file `FORK:` row for each deleted file. The deletions land in one commit group in G1 (Step 11), because the field deletions change how the world hash is encoded.

**Settings.**
- **Delete (11):** `attribute_level`, `effect_rate_gain` (with `pool.py::rate`), `entrenchment_seasons` (with `person_q.entrenchment`), `nerve_gain`, `competence_gain` (with its roster `gain:` row), `field_morale_loyalty_gain`, `intent_disclosure`, `rival_gain`, `telling_privacy` (with the `Claim.visibility` arm and `confidence.broken`), `fault_step`, and `record_concluders` (gated off; B98.19 has no target).
- **Keep and turn on (4):** `confliction_weight` joins B98.08, read on HZ-A's log (the decision premise-check names it as the first break: that is its justification). `distance_step` and `watch_step` become two B98.46 rows (the obstacle-step precedent, U10). `famine_loss` is drafted at B98.31 under D-19 and read on HZ-B's log.

**State fields.**
- **Delete:** `Rung.yield` (with its self-chaining `yield.taken` read), the `Date.fired` flag (the `date.fired` Event stays), the `Act[].returned` matrix row, `Proposition.support`, `Act.reads`, and the `record.staged` and `tenure.graded` matrix emits.
- **Delete `Rung.dates`, `Rung.sites` and `Rung.records`** with an A-97 amendment node to `04` §B.3 citing ED-IN-0409 (5). This follows ED-IN-0361's `Rung.envelope` precedent [CONFIDENCE: medium; listed for overrule].
- **Keep `Scene.decided`.** The chronicle is the player's text surface, the same reasoning that keeps `score_parts` and `sheet`.
- **`Act.changes`, `Act.contests` and `Act.stratum`:** delete only if `04` §B.9 does not list them. I could not verify that.

**Code.**
- **Delete:** `stubwire.py` (with `m1_acceptance`'s stub row, which cannot fail); `WEIGHT_CLASSES`, `agg_power`, `agg_dr`, `_cell_radius`; `foreign_kinds`, `_composed_terms`; `answers_first` and `cited_kinds`; `ending_verdicts`, `adjournments`, `commitment_kept`, `sittings_failed` (each with its test anchor); `room_as_held`, `witness_regard`, `removal_arm`; the `effective_ob` alias; `BandExtension` (ED-SC-0032 is only PROPOSED; the kernel retired at B24.33); the two unreferenced report functions; `harness/obligee_report.py`; `engine/reference/degree-sweep/` with `DEGREE_SWEEP_DIR`; `tools/definitions_store.py` with `conftest._build_the_layer`.
- **Keep:** the four report functions a data-invariant test anchors; `score_parts`, `sheet`, `boot/*` (the port's entry and surface); `piety_track`, `peninsular_strain` and the fieldwork `unplugged:` block (ED-IN-0283 keeps the `systems/` simulation scripts); `vocab_store.py` (it generates what the naming gate reads); `ENDINGS_CLASSIFIED.yaml` and its constant (the v13 review killed this cut, `dg_hygiene_gen.py:47-55`, "named input of Layer-1 checks W18/A2", and §0 forbids re-proposing an overruled fix); the 15 contract rows with no code (reference rows, not switches).

**The process-only blocking validators.** No sweep. Ruling (c) deletes a tool whose subject died. The 13 the survey lists are read once against their registry `role:` lines in Step 11. A dead one is deleted with its `FORK:` row. The naming, ED-citation, design-prose-quarantine and freshness gates stay, because CLAUDE.md names each as a rule. The rest are accepted as they stand (§0.1 pt 5).

**Ladder.** Step 1: ruling (a) supersedes keeping these. Step 4: B98.46, B98.08 and D-19 for the four turned on; K2 and ED-IN-0283 for what stays.

**Evidence.** `git grep` of every name; I re-opened the ten riskiest. The trace tables: `trace_settings.md` §3, `trace_state.md` §2, `trace_modules.md` §3.

**Consequence.** A world-hash move in G1, from the encoding changes. About 3,000 dead lines go.

## DECISION 3 — Build or delete for what is waiting

**DECISION.** The principle: **an item waits only behind a named open position whose trigger is reachable. It is re-read at the first group boundary after that position closes; if it is still off or never formed, it is deleted in the next deletion group.** There is no second wait. Applied:

**The 36 waiting settings.** The 23 `fold_*` wait for B27.28 and B33.51, unblocked once H-944's second row has its owner (below). `body_mend` waits for B37p; `rupture_*` and `lattice_coupling` for B35 then B98.21; `age_*` and `illness_rate` for B37 (A-15); `kin_bond` for B42.12; `road_*` for B98.95, once journeys complete. `risk_gain`, `risk_unknown_chance` and `scar_weight_shift` flip in G1: HZ-A was read at B49's close (`0e4737694`, tree `701c32b`), and B98.08's bound (`scar_season_cap: element`) lets `scar_weight_shift` come on.

**The 43 waiting verbs.** Every one has an open holder. `withheld_verbs` is emptied by them: B22 (the army verbs, `marshal`, `surrender`), B26.10 (`destroy_record`; H-156 measured that it does not wipe out records), G1's B98.35 (`craft`). Once the tuple is empty, the setting is deleted.

**The rulings that were waiting on Jordan, taken by the ladder.**
- **`construe`: kept, made live.** J-2 and the 2026-09-02 refraction ruling make it the receiver's reading of a writ. It is inert only because writs name creed Propositions; B32.05 gives writs terms people hold claims about (H-44). Dated test at M5.
- **`interrogate`: kept, with a dated test.** It needs B26.01 and a warrant that can name a man. If HZ-B reads 0 `detain` custodies at all seeds, the row is deleted [listed for overrule].
- **H-951 (a) and H-945 (B27), what a writ names:** a separate warrant row keyed on the accused, appended to `verb_table.yaml`, not a list-valued `referent_class`. It keeps the loader's single-class rule (ladder 5); both shapes give the same game. Owner B28. **(b), H-80:** follows from the warrant row (arrest gives custody).
- **(c), self-cases:** no man opens a case on himself; `open_case`'s formation refuses it. Owner B28 [CONFIDENCE: medium]. **(d):** as `construe`.
- **(e) and H-950, `tie`:** revert B25.19, .20 and .28 under P8. They were built past a STOPS IF that held (two-hop chains read 0/0/0), and `tie_gain` is inert. B98.47 retires.
- **H-944 (B25), the deed done to the judge:** M1 stands. B25.23 was ratified by its merge (ED-1094; step 3).
- **H-945 (B25):** an utterance with nobody present fires no `proposition.believed`; a confession's weight is not rounded up (fractional levels are the engine's form); a case file records its accuser; `pressed` goes to B26.01; the rest stand as designed (T-e).
- **H-944's second row, "`determine` never forms":** a supply problem. Nothing dockets a matter for a judge, and `open_case` is refused as `case.unauthorized`. **Owner: B28**, a new DESIGN-FIRST item: a seeded season dockets a matter for a judge who may decide it. Gate: `aperture 2 s` shows `determine` formed above 0 at one seed or more. B27.13, .18, .26, .28, .29, .33, .34 and B33.51 are re-pointed to it.

**Evidence.**
- `trace_verbs.md:48-90`.
- H-944 and H-951 rows at `hole_register.yaml:9235`, `9339` and `9404`.
- `HANDOFF_FI.md:8`.
- B49's close body (the HZ-A readings).

**Overrules.** Takes H-943 to H-945 (B25), H-950 and H-951 off Jordan's list.

**Consequence.** Every waiting item ends on a known date in a known state.

## DECISION 4 — Obeying and defying a writ must score differently

**DECISION.** Yes. The minimal change is one data row: `writ: {answered_by: [comply]}`. The writ gives a reason to obey. Defiance still forms on the same writ, because `writs_addressed` stamps it, but it is chosen on its own merits and no longer gets the occasion's bonus. The roster's own D-8 note sets the precedent: a reason the answerer already weighs is not rostered as an occasion. Visibility to the issuer (premise row 7) is not changed now. HZ-B shows whether the suspicion-to-recall chain completes within 8 seasons. If `recall` opens 0 times at all seeds, B43 makes the public half (`defy`, per K-24) reach the issuer.

**Owner.** A new item, B43.11 (FA), beside B43.04's after-reading.

**Reasoning.** NERS R: an order the same man obeys and defies in one season means nothing. Premise-check E5: refusal has a cost the issuer sees. Canon P-01 to P-15 are metaphysical and silent. Precedent: the `warrant` and `heir` rows each list one verb.

**Evidence.** `rosters.yaml:5216` and D-8 at `:5207`; `world_q.writs_addressed` clause 3 nets out an answer only once it is witnessed, so two can land in one season; `premise_governance.md` row 5 (both answers in 8 of 8 spine worlds and from 4 of 5 realm answerers); H-615 part (4), dropped in v13 as "not reproduced", now reproduced.

**Pins.** The hash moves (behaviour); it is recorded at G2.

**Falsifier.**
- (i) Spine, 8 worlds × 2 seasons at the shipped `occasion_steps`: no man gives both answers. The reverted row is the control, and it reproduces 8 of 8.
- (ii) Realm seeds 0 to 2, 2 seasons: `compliance.withheld` above 0 at one seed or more. If it reads 0 everywhere, defiance has died. Then the fix was wrong in the other direction: B43 adds a regard-toward-issuer term, and the twin is not restored.

[CONFIDENCE: medium]

## DECISION 5 — `choice_temperature`: re-derive to 0.5

**DECISION.** H-96's rule stands. Jordan ruled it (commit `aef4648c6`: "H-96's rule after B12c.12, ruled by Jordan"). Applied to today's tree, it no longer gives 0.1. The strict leader's share of 498 readings, by seed:

| temperature | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| 0.1 | 367 | 369 | 359 |
| 0.25 | 301 | 306 | 285 |
| 0.5 | 268 | 288 | 258 |
| 1.0 | 257 | 268 | **244** (below half) |

The largest grid value above half at all three seeds is **0.5**. B49's occasion term widened the gaps between scores, so the leader now wins more often at any given temperature.

**Where it lands.** B52.07. Fixture comment: "[ASSUMPTION; medium; revert 0.1]". H-96's `default:` is edited.

**Pins.** Every realm hash moves. After B52.01 the stored readings are deselected `shipped_pin` tests. The non-shipped tests that `aef4648c6` re-pinned are re-read and re-recorded once, at G0's close.

**Caution.** The curve is now flat from 0.25 to 1.0, so any chooser change can move the answer. Under ruling (b) it is re-derived only at group boundaries; a red of the test's "largest" clause between them is carried and named in the close body.

**Ladder.** Step 4: the ruled rule, applied.

**Evidence.**
- `test_cr17_odds_weighting.py:288-308`.
- `fixtures.py:365-367`.
- The sweep above, run on HEAD.

[CONFIDENCE: medium] that re-deriving now beats waiting for B98. The test is red today, and leaving it red has no owner.

## DECISION 6 — How v14 ships on

**DECISION.** "On" means the shipped value is live. A control value exists only inside a falsifier's sweep. Each category gets one rule:

| category | operationally |
|---|---|
| a B98 position whose gates have all closed (among them the HZ-A rows .07, .08, .14, .15; .42's Church Influence and turmoil switches, each on its own rule; .35 `craft`; .46) | **flip now**, in one settings group, **B98a** (B98 split; IN, right after B52). The exact list is derived mechanically from each row's "gates on" column against closed SHAs. |
| a mechanism in an open batch | **that batch ships it on** (D-22 allows "an item of its own batch"). No new `DIALS AT CONTROL` line, except a control arm swept inside a falsifier. |
| blocked as content (famine, winter, `notice_arm`, the strife trigger bands, `strand_lapse`, `npc_decider_roles`) | **draft and ship** under D-19 and P11 "drafted for his correction", marked `[ASSUMPTION; Jordan to correct]` and listed in the PR body |
| blocked as design with no target, or no reader | **delete** (Decision 2) |
| blocked on a carrier a named batch builds | waits under Decision 3's dated test |
| ED-IN-0408's three switches (`court_reads_strife`, `grievance_fades`, the gathering) | **B51 builds them on.** "Listed for overrule" means overrule by a revert commit, not a dormant switch. A switch survives only if a falsifier sweeps it. B51's head changes from HASH EQUAL to MOVER(behaviour). |
| B51.06, the court's strife carrier | unblocked. ED-IN-0408 (1) already excepted the court (ladder step 1). |
| `withheld_verbs` | emptied by its holders (Decision 3), then deleted |
| HZ-C | stays as G4's reading |

**Order and groups.** G0 (B52). G1 (B98a with the deletions). G2 (the HZ-B tree). G3 (M3 to M5, with B51). G4 (the B98 remainder plus HZ-C). Then B99.

**Controls that make "on" a measurement.** Each flip keeps B98's control arm (the setting at control reproduces the previous reading) and reads against its target on named seeds. G1 closes on the HZ command (8 seasons × seeds 0 to 2) for the all-on arm, against a seed-0 arm with every G1 setting at control. `register --requirements` is quoted at each boundary; no `status:` is edited before B99. A flip that fails its rule is deleted, not shipped off.

**Ladder.** Step 1: ruling (d) ("v14 should be shipping on") and ruling (a) supersede §3.B's "settings at control", D-22's placement of B98 at W23, and ED-IN-0408's "shipped off". Step 4: D-19 and B98's own control-arm form.

**Consequence.** B98's flip positions move from the end of the plan to now. The unmeasured conjuncts of THE NINE get on-state readings at every group boundary instead of only at B99.

## DECISION 7 — Pinning method: half sound; finish the deferral

**DECISION.** **Keep** the per-batch base and close hash readings in commit bodies (P14, P17 (3)), which show a batch moved only what it declared; the two-process determinism test; the test-lane caps; the `canonical_sha` pins. **Shrink** `_realm_goldens.py`'s docstring (40 paragraphs of re-pin history; `git log` holds them). **Replace** the inline realm literals and count pins elsewhere (B52.01). **Retire nothing else** before B99, which re-records the stored literals once (P15).

**Verdict on the stored whole-realm hash.** It observes only "a build moved". It was re-pinned 24 times between 2026-11-14 and 2026-11-27 (`git log -- _realm_goldens.py`), several of them twice for one batch on merge, and it has no control. Its one unique signal, cross-process determinism, is now carried by `test_go07_…_two_hash_seeds`. So the audit's "hash-order nondeterminism escapes every gate" is wrong: the seed-0 one-season realm is gated in CI. The narrower gap, code that the seed-0 realm does not reach in one season, gets no new guard (§0.1 pt 5).

**The group rule for plans after v14 (ruling (b)).** A plan names its groups. Each group's boundary is a milestone horizon reading on that group's closing tree. Pins are re-recorded only there, in one commit that names every mover in the group.

**The interim for v14.** P15 is unchanged for the stored literals. Everything else is re-recorded at G0 to G4.

**Evidence.**
- `conftest.py:64-137`: the marker is assigned by identity.
- `valoria-ci.yml:450-460`: CI deselects `shipped_pin`.
- `proposals/2026-11-26-defer-pins.md` §3.2 and §6 step 1: open.
- `aef4648c6` re-pinned 8 unmarked pins mid-plan.

## DECISION 8 — Goldens inventory

| golden | owner | regenerated by | state | load-bearing | decision |
|---|---|---|---|---|---|
| `_realm_goldens` SHIPPED/BUILD/CENSUS | IN, B99 | a hand edit | stale by ruling (13 deselected) | the port, through `oracle_pins` | re-record at B99 |
| inline realm literals and count pins | B52.01 | — | unmarked; go red mid-plan | no | mark or convert |
| `engine/season/runs/results.json` | IN, B99 | `harness/report` | stale by ruling | read by `delta.py` | B99 |
| field goldens (`ci_golden_modes_check` FIELD_PINS) | MB | the moving MB batch | **red, 3 modes** | yes (MB oracle) | B52.06 |
| `mb_contact.json` and `contact_table_data.py` | MB | calibrate + export | **red** | yes (runtime and port) | B52.05; add its `--check` to CI |
| `engine/tests/goldens/sigma_leverage_parity.json` | engine | `gen_sigma_parity_goldens.py` | not run by me | yes (dice) | keep |
| `engine_params` exports with `--check` | the item that edits the source | each exporter | green (agent's figure) | yes | keep; regenerate in the moving item (an export, not a pin) |
| `oracle_pins` | GO, B41 | `--build` | B99 | the port | B99 |

## DECISION 9 — Owners

B52 owns the 14 reds, the field goldens, the contact table, the duplicate ids and the 9 citations. H-944's second row goes to B28. H-317 (a finding's question lapses), H-456 (refusal memory), H-493 (the `oblige` flood) and H-952 (B25's retry finding) go to B45, each gaining its carrier in `cite:` as §16.11 promised. Hot files keep §8.4's sequencing. The orphans: Decision 10.

## DECISION 10 — The hole register: keep it, trim it, delete rows on close

**DECISION.** Keep it. It is load-bearing: `ci_sim_fabrication_check.py` resolves every `[JUSTIFIED: … H-nn]` tag against it, and `register`, `headless` and `run_cases` read it.

**Trim in G1.** Delete the 32 STALE-ROW, 9 SUPERSEDED and 5 IRRELEVANT rows, and every SETTLED row that no tag or test cites.

**The rule from now on.** It is P3b's rule applied to gaps: a closing commit deletes the row of a gap it closes. If code or a test cites that row, its `cite:` is cut to one line naming the closing commit. DIAL rows stay; they are what justifies a setting, and a flip edits them.

**The orphans, by ladder.**
- **Closed:** H-185, H-206's remainder, H-290 (step 2); H-262, H-288, H-322, H-346, H-436 (step 4); H-345, H-352 (step 3); H-333 (accepted, never built: deleted under ruling (a)); H-200 and H-343 (made irrelevant by Decision 2).
- **Homed:** FA (B32/B43): H-44, H-259, H-293, H-294, H-298, H-300, H-92, H-101 (content, drafted). SC (B28): H-136, H-270, H-284, H-285, H-310 (a confession reads the confessor's own claim of his deed). FI (B44f): H-318, H-323, H-324, H-334, H-335, H-336, as one DESIGN-FIRST item. IN (B45): H-283, H-307, H-316. PC (B42): H-350 (content, drafted). B98.46: H-554, H-555. WR (B51): H-186, H-351 (J-3 and J-4 answer both).
- **H-676** (the ceiling on the sum or on the score): B45 runs `resolution-diagnostic` and applies the ceiling where sibling rolls do (NERS S) [CONFIDENCE: low].
- **H-261** stays where v14 §8.6 holds it (L1-R10).

**The v13-review evidence** stays under its ruled exception. When it goes, the two rows citing it (`:7131`, `:9363`) are re-pointed to the commit.

---

## (i) Conflict table

| # | conflict | resolution (precedence) |
|---|---|---|
| 1 | (a) vs §3.B "settings at control", D-22's B98 at W23 | B98a flips now; the rest at their owners (latest ruling: (a), (d)) |
| 2 | (a) vs ED-IN-0408 "switch shipped off" | built on; overrule by revert ((a), (d) over the 12-12 row) |
| 3 | (b) vs P15 | P15 for stored literals; G0 to G4 for the rest ((b) exempts v14's P15) |
| 4 | (a) vs B51 "HASH EQUAL, at control" | B51 a mover ((a)) |
| 5 | (a) vs §8.6 "content for Jordan" | drafted, shipped for correction (D-19, P11) |
| 6 | (a) vs Layer-1 `04` §B.3 (L1-R8 held) | delete with an A-97 node, listed for overrule (ED-IN-0361 precedent; Layer 1 is not canon) |
| 7 | (a) vs K2's kill of the `ENDINGS_CLASSIFIED` cut | keep (§0: no overruled fix) |
| 8 | (a) vs ED-IN-0283 | keep the `systems/` scripts (the specific ruling) |
| 9 | (c) vs B98's "full gates" and P16 (4) "tests/valoria" | lanes only ((c), latest) |
| 10 | §0.1 pt 5 vs the 13 process validators | delete if the subject died, else accept; no sweep ((c); §0 scope) |
| 11 | B25.19 past a held STOPS IF | revert (P8) |
| 12 | P15 "no byte-check re-record" vs deferred-pins (b) | the moving MB batch re-records field goldens (the specific ruling) |
| 13 | P17 (1) vs B52 spanning four lanes | one run over the union of its lanes (P17, (c)) |
| 14 | H-96's rule vs (b) | re-derive at boundaries only ((b)) |
| 15 | recording rulings vs CLAUDE.md's 645-line cap | no CLAUDE.md edit (§1: rules only) |
| 16 | the mb_contact `--check` vs CODEOWNERS on CI | the PR adds it and holds it back loudly (ED-1094) |
| 17 | the audit's "nondeterminism ungated" vs `test_go07` | corrected; no new guard (§0.1 pts 3 and 5) |
| 18 | "B20 closed" vs field goldens red | B52.06 (deferred-pins (b)) |

## (ii) Sequenced work plan

| # | step | lane | files / owner | hash | tests run | boundary | stop when |
|---|---|---|---|---|---|---|---|
| 1 | record the decisions | IN | ledgers, plan, CURRENT.md (edits below) | equal | `grep -rl` readers only | — | rows land |
| 2 | B52.01 marker | IN | season tests, `_realm_goldens.py` | equal | the touched files | — | the perturbation leaves 0 unmarked reds |
| 3 | B52.02 register | IN | `hole_register.yaml`, `fixtures.py` comments, `HANDOFF_FI` | equal | `register --check`, `ci_sim_fabrication_check` | — | R0 = 0, CITATIONS = 0 |
| 4 | B52.03 cr27 | SC | `test_cr27_lie.py` | equal | that file | — | green |
| 5 | B52.04 cr37 | FA | test, or a revert | equal or revert | that file | — | green |
| 6 | B52.05 contact table | MB | `references/mb_contact/`, exports | mover | `test_export_mb_contact.py` | — | `--check` exits 0 |
| 7 | B52.06 field goldens | MB | `ci_golden_modes_check` FIELD_PINS | record | golden modes | — | mover named, digests equal |
| 8 | B52.07 temperature 0.5 | IN | `fixtures.py`, H-96 | mover | `test_cr17_odds_weighting.py` | — | the rule passes at seeds 0 to 2 |
| 9 | B52.99 close | IN | — | — | the union of lanes, once | **G0** | no red outside `shipped_pin` |
| 10 | B43.11 writ row | FA (amends B43) | `rosters.yaml:5216`, a new test | mover | `-m fa_season` at B43's close | read at G2 | falsifier (i) passes |
| 11 | B98a: the deletions plus the flips whose gates are closed, the register trim, the FORK rows | IN (amends B98) | `fixtures.py`, carriers, dead code, `restructure_ledger` | mover (encoding and behaviour) | `-m in_season` plus each flip's lane | **G1** (HZ command, all-on vs control) | each flip passes its rule or is deleted |
| 12 | open batches ship on: B45 (H-317/456/493/952/676), B22 (army verbs), B26 (`destroy_record`, `interrogate`), B28 (the `determine` supply, the warrant row, self-case, confession), B50 | per lane (amends each) | per batch | per batch | per P18 | — | each batch's own gate |
| 13 | HZ-B reading; dated deletions (`interrogate`, `withheld_verbs`); the hunger settings with drafted values | IN | — | per batch | the HZ command | **G2** | the readings quoted |
| 14 | B35, B36, B39, B51 (built on, mover); `construe`'s dated test | WR, IN | per batch | movers | per P18 | **G3** (M5) | M5 read |
| 15 | B98 remainder, HZ-C, then B99 re-records the stored literals and re-takes THE NINE | IN | as written | movers, then record | B99's own | **G4**, then B99 | B99's gate |

## (iii) Exact edits to record the decisions (not applied)

**Ledger rows.**
- **ED-IN-0410** (IN `next_free` 410 → 411): the ten decisions, `needs_jordan: false`, citing ED-IN-0409 and ED-IN-0408. The row lists for overrule: the temperature of 0.5, the Rung fields, the `tie` revert, `interrogate`'s dated test, self-case.
- **ED-FA-0059** (59 → 60): the writ row. Obeying is the occasion's answer.
- **ED-SC-0057** (57 → 58): the warrant row's shape, the self-case refusal, the confession's weight and its accuser, `determine`'s supply going to B28.
- **ED-FI-0016** (16 → 17): `construe` to B32.05; `interrogate`'s dated test; the `tie` revert; B25's H-944 settled as M1; H-945's answers.
- Co-commit `references/id_reservations.yaml`.

**Hole register.**
- B25's H-943, H-944, H-945 and H-946 become H-952, H-953, H-954 and H-955. Re-point the six `[JUSTIFIED]` tags in `fixtures.py` and `HANDOFF_FI.md:8`.
- H-944 (B27): `owner:` becomes B28's new item; `cite:` names the re-pointed B27 and B33 positions.
- H-317, H-456, H-493: carrier B45.
- H-96: `default: 0.5`.
- H-950 and H-951: closed by ED-FI-0016.

**Plan.**
- v14 §8.1 IN row: B52 first, then B98a. §8.2: edges B52 → B22, B26, B28, B45, B50, B98a. New block B52 in an IN part.
- §6 and part 44: split B98. B98a lists the positions whose gates are closed. B98.47 RETIRED. B98.08 gains `confliction_weight`; B98.46 gains `distance_step` and `watch_step`; B98.31 drafts `famine_loss`. B98.15, .16, .19, .37 and .90 drop their deleted settings.
- §3.A P15: one sentence naming the interim groups G0 to G4 under ED-IN-0410.
- §8.6: the strife bands, `strand_lapse` and B51.06 move to "taken, listed for overrule". Part 4 (B51): HASH EQUAL becomes MOVER; switches built on.
- Add B43.11 (v13 part 3); the `determine`-supply item and the warrant row to B28; the H-317, H-456, H-493, H-952 and H-676 items to B45; `interrogate`'s dated test to B26.

**`references/restructure_ledger.md` FORK rows.** `engine/reference/degree-sweep/` (exact files), `tools/definitions_store.py`, `engine/substrate/stubwire.py`, `engine/season/harness/obligee_report.py`.

**Other surfaces.**
- `CURRENT.md`: add `valoria_master_workplan_v14_part4` to the plan row.
- CLAUDE.md: no edit.

## (iv) Survived the ladder, for Jordan

**Nothing.** No decision here leaves two defensible options that make materially different games, and none overwrites ratified canon (`canon/`). The design calls already held in v14 §8.6 (pardon, the defender's way out of a war, who may declare, theft, the insult, the plot's terminal, threadwork's time, the Leap, kit) were not re-opened. Several of my choices are listed for overrule (ED-IN-0410), each reversible by one revert.

## Not verified

The cause of cr37's failure; which commit moved the field goldens; the other exporters and the sigma-parity golden; whether `04` §B.9 lists `Act.changes`, `.contests` and `.stratum`; which two report functions are unreferenced; whether defiance survives the writ change (falsifier (ii)); what 0.5 does to balance (no campaign instrument, CLAUDE.md §7); which validators' subjects died. The orphan triage is the agents'; I re-opened H-944, H-317, H-456, H-493, H-943 to H-946, H-950 and H-951.

[CONFIDENCE: medium] on Decisions 4, 5 and 6's B98a list, the Rung fields, the `tie` revert and self-case. [CONFIDENCE: low] on H-676.
