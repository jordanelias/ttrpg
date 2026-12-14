# BATCH CARDS, cluster A4 (2026-12-12 .. 2026-12-14)

Read-only. HEAD read: 81e389745. Window = 28 non-merge commits plus 8 merges. "Ran" = I ran it at the named tree (PYTHONHASHSEED=0, single files, extracted via `git archive`, nothing written to the repo). "Unverified" = not opened or not run. Squash PRs carry sub-commit bodies, read from `git log -1 --format=%B`.

Merge order on main (first-parent): #671 B12c (b1dce7415, 12-12 00:35 CST) -> #672 B49 (0e4737694, 12-13 06:25) -> #678 py rule (d03f67309) -> #673 B20 (ee146e678) -> #676 tau re-pin carrying B12c's boundary and critique fixes (93f86c36a, 20:17) -> #668 B51 (e47e9ef8c, 20:19) -> #675 B27 (5bc9401a0, 20:39) -> #679 PC suite (c821e30e2, 20:44) -> #677 B25 (81e389745, 20:59). Seven of nine landed in one 45-minute span on 12-13.

---

ITEM B12c-close · SE+WR · landed 2026-12-12 b1dce7415 (#671); boundary + critique fixes 2026-12-13 in #676 · PARTIAL (closed part-finished; B12c.10, .17 held; .99 re-record to B99)
Delivered: merge repairs only (batch body is pre-window, A3). Executes: `loop/matter.py::_stock_report(..., spoiled=)` (181cc1613, F1), `test_store_spoil.py:61` observes it; exchange draw note names par (3c76bdc07, F2; `verb_table.yaml`).
Gate/carry: c3c06005e expunged finished positions; HANDOFF_SE row "CLOSED PART-FINISHED (cfa3252..b1dce74)". Carried: `found/build/work/requisition` built but chooser never selects them; design question 24c (stock report as management order) to Jordan.
Pins: test_n3 reads `_covers_logged` (76e457f77); module_contracts pin a6ddd64f0428c30d -> 9b6988524cf411c3 (9107cfd23, freshness gate failed first CI run); claim_fade 6869 -> 8651; 24d_i (308,306) -> (284,284), assertion flipped `!=` to `==` (2c5152aff, 8c7aa60eb); seeds re-picked: in22, demand_delivery, steward 7 -> 9/10 (1fbd72039).
Shared: test_season_shape, test_governance_build, claim_fade, matter.py, season_registries.json, canonical_sources.yaml.
Needs-before / unblocks: B50 (read-after-write on B12c.34); B25.15 STOPS IF.
Aftermath: every B12c push was `[skip ci]`; first CI run was the merge.
Flags: four test files now force the OLD dial (`stock_report` crossing, `labour_mode` off) via autouse fixtures, so shipped-mode is unobserved there. Three "WIP checkpoint ... Unreviewed" commits (2c5152aff, 8c7aa60eb, 2fce1f77e) are in history. F1 (matter.py, behaviour) landed `[skip ci]` six minutes AFTER the tau re-pins were measured (07:28 vs 07:34): unverified whether it moves them. A Python-3.11 skip was added where per-role counts need `sys.monitoring`.

ITEM tau-0.1 · IN · landed 2026-12-13 93f86c36a (#676) · CLOSED as a commit; its pins are not green on main
Delivered: `choice_temperature=0.1` (`data/fixtures.py:367`), sim_params re-derived (`--check` current, ran). Rule: H-96, largest grid value with strict top above half; B12c.12 had made 0.05 fail it. Same change committed three times: 814b211f7 (inside #671), reverted 03c59c637, re-landed d5b90c1e8.
Gate/carry: eight non-shipped pins re-pinned in aef4648c6: tend (40,18)->(40,11); claim_fade 8651->7950; 24d_i (281,280); in62 floor 300->250; r7_m6 two->three sets; custody seeds 14-25 -> 36-47; arms seeds 2 -> 15, 2 -> 55.
Pins on a merged tree no branch produced: a5d6713b1 put r7_m6 BACK to two sets after merging B49. Tend, 24d_i, claim_fade were not re-read after the B49 merge. Ran: tend reads (40,19) at 93f86c36a, (40,9) at HEAD, pinned 11: RED, and not shipped_pin.
Flags: the tau rule test (`test_cr17_odds_weighting` tau-largest, x3 seeds) passed at 93f86c36a and 5bc9401a0, and is RED at HEAD: tau 0.25 reads 306/285/301 of 498, above half. B25 broke it; B25's lane (fi_season) never selects it. Jordan must say whether 0.1 still stands.

ITEM B49-chooser-movers · IN · landed 2026-12-13 0e4737694 (#672) · CLOSED (risk_gain held at 0.0); landed red
Delivered: ships `regard_unit=stance`, `stance_clamp=True`, `telling_hearers=seen_since_move`, five weights (`confer_fit_weight` 0.5, `rank_step` 0.25, `cross_chain_step` 1.0, `faction_power_step` 1.0, `temper_gain` -0.5), `occasion_steps=4.5` (all read at fixtures.py:1240-1700); `stance_referent` at `decision/choose.py:223`; `vacant_named` at `person_q.py:2853`; accept `regard_sign: -1` (verb_table.yaml:1250).
Gate/carry: HZ-A soak: grade_mix PASS, grade_cost FAIL x3 (5.57-6.30 vs 2.0, reported). WT-7 oblige ~18% above control, ruled "passes for now" by Jordan. WT-5/WT-6 unreachable. Values and held `risk_gain` to Jordan (HANDOFF_IN:9).
Pins: hashes seeds 0-2 moved at each item (listed in 0e4737694 body); no stored golden re-recorded (P15).
Shared: choose.py, options.py, fixtures.py, rosters.yaml, test_season_shape.
Needs-before: B48. Unblocks: B98.07/.14/.42, B43.04 reading.
Aftermath: HANDOFF_IN:8 records "29 reds on main at 0e47376".
Flags: all readings were taken on 6a0af85, BEFORE B12c merged; the squash's parent is b1dce74. Ran at 0e47376: `test_cr27_lie` x7 RED (all green at b1dce74), tend red. HANDOFF_IN leaves re-recording to "B49's owner". Not a fixed state.

ITEM B20-mb-orders · MB · landed 2026-12-13 ee146e678 (#673) · CLOSED (PR title says "in progress"; body ends with B20 expunged, gate 3 built)
Delivered: `UnitRow.standing_orders` (`orderofbattle.py:138`), exports `battle_orders.json` + `engine/substrate/battle_orders.py` (both exist; `export_battle_orders --check` OK, ran), window orders by draw, report, `field_scene` harness; gate-3 test `test_mass_battle_officers.py:209`.
Gate/carry: lane 453 -> 493 tests; 9 build tests and `lever_probe.py` retired. Carried reds: test_mass_battle_partition x5 (B19's), w15.
Pins: none. One-season hashes seeds 0-2 byte-equal to open (6a0af85): the realm folds no fought field, so the batch is invisible to every realm pin.
Shared: season_registries.json, sim_params.json, rosters.yaml, test_lane_caps.yaml.
Needs-before: B19. Unblocks: B22, B30.
Aftermath: CI repairs on the branch: coverage_matrix co-file, a `rally` literal, two import cycles, a bare `Person.weight` write.
Flags: dormant as shipped: obey arm off, `window_responses` empty, and "no post costs anything" (H-943 MB). Python 3.11 vs 3.13 float sums differ in modules/mass_battle (a seed test rewritten to counts). Stale `fall_back_at` comments remain (units.py 1, massbattle.py 2).

ITEM B27-sc-proceedings · SC · landed 2026-12-13 5bc9401a0 (#675) · PARTIAL (B27.13/.18/.26 falsified; .28/.29/.33/.34 gated; .17 on B25; .32 falsified; .35 on ED-SC-0056)
Delivered: B27.01-.12, .14-.16, .19-.25, .27, .30, .31: verdicts, `determine` docketed-operand rule (`DOCKET_PREDICATES`), `open_case` referent class Accusable (B27.30), `epistemic._public_edge_ends` (renamed). 70 files, +4178/-1588; four new test files.
Gate/carry: remainder recorded in part31 rows 43-50 and hole rows H-944..946. H-944 (B27's): `determine` never forms in a seeded season (measured at FORMS).
Pins: no golden re-record stated; the commit gives no per-item hashes (unverified).
Shared: world_q.py (+269), person_q.py, effects_information.py, verbs.py, season_registries.json.
Unblocks: B28, B50 (shared symbols).
Aftermath: B25 repaired two of its tests to B27.30 after landing.
Flags: PR text: CI red "only on failures that also fail on main" (self-reported). Six `proposals/v12_B27_*.md` files (+1,836 lines) landed, `## Status: PROPOSED`. H-944..H-946 collide with B25's (see EXTRA-1).

ITEM B25-fi-questioning · FI · landed 2026-12-13 81e389745 (#677), last of the nine · PARTIAL (closed with BUILT OUT gate unmet)
Delivered: oblige as draw against the seat (B25.04), petition to a seat-holder, interview present-person rule, `utter` cites (re-open, H-947 wired: 0 -> 20 of 20 runs hold a supported Proposition), `tie`, `construe`, `knot`, refusal names its clause (B25.27).
Gate/carry: construe 0/3 seeds, interrogate 0/3, tie 1/3 BUILT OUT (H-948). H-950 and H-951 are RULING, needs_jordan. B25.19 built past a STOPS IF that held. Plan file expunged; FORK row.
Pins: none re-recorded (P15); `len(VERB_TABLE)` 70 -> 72 reads red until B99. After merging tau: arms seeds 15 and 55 both re-swept to 26 (tau's picks failed on the merged code); `research` floor to a total; module_contracts pin re-synced again.
Shared: sigma.py, options.py, world_q.py, person_q.py, verb_table.yaml, rosters.yaml (all hot).
Needs-before: B12c (B25.15), B48. Unblocks: B26, B27.17.
Flags: its last full-suite verdict (2e31fdf) predates the merges of tau and B27; the merged head was not suite-read. Ran at HEAD: tau-rule test red x3 (see tau card); tend (40,19) -> (40,9) between 5bc9401a0 and HEAD.

ITEM B51-era-regime-strife · WR · landed 2026-12-13 e47e9ef8c (#668; branch commits 12-12/14) · DESIGN-ONLY, RATIFIED
Delivered: nothing executes. `git show --stat d5412d4a9`: proposals, registers, references, workplans; no `architecture/`, no code.
Ratified: ED-WR-0024, ED-IN-0408 (91ad199eb, with the PR), ED-WR-0025 (three calls first held, then ruled on delegation "opus to adjudicate", 2fd0660fb; ledger reads ratified, needs_jordan false); proposal head, `10_design_ruled_part1..4`, workplan v14 part 4 flipped PROPOSED -> RATIFIED by 63c74e80e on Jordan's "ratify the design and merge entirety" (12-14). Held: nothing in ledger; requisition licence stays with B50 (B51.19 withdrawn), `turmoil_vassal_war_on` off (B98's flip), aggrieved steps 2.0 drafted [ASSUMPTION].
Pins: none ("all hashes EQUAL with switches off", unrun here).
Needs-before: B38 (unbuilt; plan parts only), B50.02. Unblocks: B98 rows.
Flags: ED-IN-0408 overwrites Layer 1 (R-15) by an exception; its text is "unapplied to architecture/". ED-WR-0025's three rulings are Opus's under delegation, each "overrulable". Local gate bypassed (`--no-verify`).

ITEM PC-tradition-suite · PC · landed 2026-12-13 c821e30e2 (#679) · DESIGN-ONLY (PROPOSED)
Delivered: `proposals/2026-12-14-pc-tradition-suite/` (00_head, 01_suite_tables, probe.py, suite.py). `suite.py --check` ran: 0 failures, 13 traditions, 52 abilities.
Gate/carry: 32 abilities on live levers, 17 on nine levers that do not exist, 3 open an action; roster, six actions, ten levers, skill tiers held back.
Pins: none. Shared: none (proposals only).
Flags: merging ratifies nothing. Built on 6a0af85 and measured there; HEAD changes outside modules/combat are untested against it. The directory is dated 2026-12-14.

ITEM py-style-rule · IN · landed 2026-12-13 d03f67309 (#678) · CLOSED
Delivered: `.claude/rules/python.md` (paths tools/, tests/, systems/, skills/ only), Layer 0 row of CLAUDE.md names `.claude/rules/`; orchestration.md rejected. CLAUDE.md still 645 lines (at cap).
Pins: none. Flags: committed `--no-verify` (export_mb_contact stale, reproduced at HEAD: REFUSED, STALE CALIBRATION). No code reads the rule.

ITEM EXTRA-1 hole-register id collision · cross-lane · introduced 12-13 by B20/B25/B27 merges · OPEN DEFECT
Observed: `hole_register.yaml` holds H-943, H-944, H-945, H-946 twice each (lines 9300-9339 vs 9391-9430); `register --check` ran: R0 "4 violation(s): duplicate id". B20 (H-943 MB gaps), B25 (H-943 retry odds, H-944 slight, H-945 premise round, H-946 dials), B27 (H-944 determine, H-945 warrant, H-946 departures) each took the next id in parallel. Cites are now ambiguous: fixtures.py (H-946), test_mass_battle_officers.py (H-943), HANDOFF_FI. v14 §8.4 point 6 ("tail appends, keep both rows") covers text conflicts, not ids; id_reservations has no hole lane.
Flags: B20/B25 close bodies each reported R0 ok on their own branch.

ITEM EXTRA-2 standing reds on main · cross-lane · measured 12-14 · OPEN
Ran (single files): at b1dce74 cr27_lie green, tau-rule red x3, tend green. At 0e47376 (+B49): cr27_lie x7 red, tau-rule x3, tend red. At 93f86c36a (+B20, tau): cr27 x7, tau-rule green, tend (40,19) vs 11. At 5bc9401a0: tau-rule green. At HEAD: cr27 x7, tau-rule x3 red, tend (40,9), 24d_i (432,431) vs (281,280) (shipped_pin), claim_fade 12268 vs 7950 (shipped_pin). Green at HEAD: in62, custody 36-47, arms, r7_m6. `freshness_gate` and three exporter `--check`s pass. CI also reports Golden Modes red since A3 (B25, B27 bodies; unverified by me).

---

## INTERACTIONS WITHIN A4

Seven batches built on trees that did not contain each other. B49 was measured entirely at 6a0af85 and squashed onto B12c; B25 measured on b1dce74 and finished on a main that had gained tau, B27 and B49. Nothing ran on any merged tree until a later PR, and every PR that did say so left the previous PR's reds as "carried".

What broke: B49 onto B12c turned `test_cr27_lie` x7 and the tend pin red (0e47376, ran). The tau PR measured its eight re-pins before B49, merged main twice, and repaired only r7_m6; tend went from 11 to 19 and cr27 stayed red. B27.30 superseded B25.03's premise; B25 repaired it after landing. B25 then made the tau-rule test red at HEAD. The hole register took duplicate ids from three parallel authors. HANDOFF_IN:8 hands the re-recording to "B49's owner", yet #676's pins were "re-read then", and nobody has.

Repaired: B12c's merge pins (test-side only), r7_m6, freshness pins, B25's two mirror tests, B20's four CI repairs. Fragile: tend, cr27_lie x7, tau-rule x3, R0 duplicates, 24d_i and claim_fade (shipped_pin, hide behind `-m "not shipped_pin"`), Python 3.11 against 3.13 float order, `[skip ci]` plus `--no-verify` on most of the window.

Next batch (v14 §8.1: B22, B26, B28, B45, B50 each open one lane): read HANDOFF_IN:8, EXTRA-1 and EXTRA-2 first; renumber the hole ids before citing any; re-measure H-96's rule at HEAD; re-run tend, cr27 and arms at HEAD before reading any `choose.py` effect.
