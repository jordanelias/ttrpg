# BATCH CARDS, cluster A2 (2026-11-21 .. 2026-11-28)

Basis: the commit bodies in commits_A2.md plus full squash/branch messages read via `git show -s`, FORK rows in references/restructure_ledger.md, ED rows, and call-site greps at HEAD. "Unverified" means I did not open it. Nothing was run to completion: no suite; `tools/ci_golden_modes_check.py` timed out (not read); `python tools/export_mb_contact.py --check` was run and its output quoted under B19a. Hashes are short prefixes (PYTHONHASHSEED=0, realm seed 0, one season unless stated). Whether a red test is still red at HEAD is unverified unless stated.

---

BATCH B09-memory · IN · landed 2026-11-21 2e95f6736 (#626) · CLOSED
Delivered: scar.taken Events and a filled Receipt.delta, the opening Event in `causes`, a seat's closing names its holder, shipped refusal_memory and weigh_confidence, and a `watch=` hook on the chooser (choose.py:1166; resolve.py:566 SCAR_TAKEN).
Gate/carry: 14 gate files 156 passed; R-01/02/07 re-read, no `status:` edited. Held in the PR body: aperture.py still calls opening_set itself rather than passing `watch=`; one planted test is the only observer of a failure.
Pins: B09.99 re-recorded once: _realm_goldens SHIPPED+CENSUS (BUILD unmoved), scene_store, season_weather 11937->11821, task_draw ARM_OFF, claim_fade 11936->11848, season_shape wd 6->8. Intentional, movers declared.
Shared surfaces: choose.py, resolve.py, carriers.py, fixtures.py, rosters.yaml, hole_register, the goldens.
Needs-before / unblocks: B00, B01, B02, B07; unblocks B10 (its gate sha).
Aftermath: none found.
Flags: test_24d_i rewritten: with no wear claim, 0 of 211 dwellings are named by any question (called "a design consequence"). Five test_season_shape tests were already red at base.

BATCH B10-character · IN/CH · landed 2026-11-23 c21e451f1 (#629) · CLOSED
Delivered: regard, scar, crisis, refusal, temper, aim, risk, voices, manner, self-knowledge. `Person.manner_offset` is read by cast.py:424, but references/npc_registry.yaml carries 0 `manner:` rows at HEAD, so the mechanism ships with no authored content.
Gate/carry: B10.32 landed as a reading only (B98 owns the arming). B10.80-.82 HELD. commitment_kept 0 of 32. Reported to Jordan: seeded `self:` claims evict first at ledger_cap.
Pins: B10.99 re-pinned in checkpoints 02d5f5c92 and 9962cb71a (seed 0 faf327b7; 1 and 2 9e763785, b1489dab). Intentional, but B10.72's release formed on faction memberships and dropped GATE1 'carry' to 8 of the 9-verb floor, which bisect caught (4aac919e3).
Shared surfaces: choose.py, options.py, person_q.py, carriers.py, sigma.py, fixtures.py, rosters.yaml, verb_table.yaml, the goldens.
Needs-before / unblocks: B09; unblocks BA1, B21, B24p, B11, B15.
Aftermath: pins superseded by BA1.99 within a day.
Flags: a CI fabrication-gate fix was needed after merge (`_words`). Four tests re-planted ("premise not behaviour"); two deleted as build-verification.

BATCH BA1-cast-content · CH · landed 2026-11-23 ce61cbf30 (#630); close 2026-11-24 6b7abf31c (#631) · PARTIAL (the authored values held)
Delivered: `stats:` on 42 cast rows and `capabilities:` on 40 (npc_registry.yaml, 45 `stats:` lines at HEAD), six `relations:`, two `unaware:` marks, and the `--signatures` mode (decision_spread.py:14).
Gate/carry: HELD: BA1.02's ten `manner:` rows (0 `manner:` rows at HEAD), BA1.05's verb alignment cells, BA1.07 the signature refusal, BA1.13. Carried red: test_cp_t03_04_arms control test (order-dependent under xdist; `data.verbs` reload).
Pins: BA1.99 moved all six SHIPPED/CENSUS pins (BUILD 4c6a3a99->e7085d8c). After BA1.02 was withdrawn (8d32955b1) a second re-pin followed: BUILD->f8f4cb23, seed 0 e279b27a. Intentional.
Shared surfaces: person_q.py, boot/realm.py, fixtures.py, rosters.yaml, the goldens, test_cp_t03_04_arms.
Needs-before / unblocks: B10; unblocks B21 (BA1's after-reading is B21's before-reading).
Aftermath: pins overwritten at B21.99 (e279b27a->fbc82e79).
Flags: values landed "UNCORRECTED, under D-19" from the IS-A-11 draft, with `# [ASSUMPTION]` marks. The close commit has the Phase 3 reconcile of a false requirements stamp (R-08.a).

BATCH B15-pc-calibration · PC · landed 2026-11-24 9be2363f6 (#632) · PARTIAL (calibration built; its own window missed)
Delivered: the calibrated duel: YIELD_OB {'blood':4,'yield':2,'death':0} (modules/combat/config.py:281), scale_census.py, round_probe.py, armour reference, a rewritten wrapper.py (+331).
Gate/carry: merged with test_combat_opposed_rule_shape cell (7,5) red on purpose (0.7169 against a 0.72 floor; live mirror about 3.4 rounds against a [4.0, 5.0] window). ED-PC-0064 (provisional, needs_jordan true at HEAD). B15.14 design PROPOSED, BUILD held; H-575..579.
Pins: "one re-record" (_realm_goldens, task_draw, scene_store, claim_fade), intentional; superseded by B21.99 and B16.99.
Shared surfaces: combat.py wrapper, inputs.py, world_q.py, fixtures.py, verbs.py, the goldens.
Needs-before / unblocks: B10, B14; unblocks B16, B18, B29.
Aftermath: #643 retired the red (7,5) test on 11-27; it is absent at HEAD (grep empty).
Flags: ED-PC-0064 is open with no falsifier left in the tree. The plan's 0.743 came from scratchpad readers "not in the tree".

BATCH B21-fa-governance · FA · landed 2026-11-25 52f923a4a (#634) · PARTIAL (R-04.a and R-04.c2 not met)
Delivered: a seat row may name its term (B21.01; `_declared_term`, cited at rosters.py:242), drawn verbs (issue is drawn, B21.56), a command basis, bench custody (`judging_set` world_q.py:1246; `may_dismiss` gate.py:942).
Gate/carry: R-04.a NOT met: pooled, only `issue` (3) of the six B21 verbs reads via >= 1. R-04.a and R-04.c2 set `holds: no`. H-610..615 (realm FIRES gap). B21.70 and .75 HELD; B21.76 -> B23.19.
Pins: B21.99 re-recorded on its own base c21e451: build 4c6a3a99->7eb6293a, seed 0 c8e57653->fbc82e79 (acts 563->425). Intentional; its own before-reading was BA1's after-reading.
Shared surfaces: offices.yaml, rosters.yaml, verb_table.yaml, world_q.py, options.py, sigma.py, gate.py, state/world.py, the goldens, test_task_draw.
Needs-before / unblocks: B10, BA1; unblocks B21b, B21c, B21d, B29.
Aftermath: B24p's merge forced GATE1 floor 9->7 and a re-pin (hash 38044624).
Flags: the batch gate was not met and the batch was merged and expunged with the miss recorded (pointer row, H-615). The realm hash moved at many items; each was read against its parent (unverified count).

BATCH B24p-sc-proceeding · SC · landed 2026-11-25 5497f488b (#633) · PARTIAL (V2 built; several gate readings outside bounds)
Delivered: modules/social_contest/proceeding.py: a run of exchanges, a close drawn by each adjudicator on his own track; argue, lie, speak, tell and interrogate resolve through it (sigma.py `proceeding_input`).
Gate/carry: B24p.23 centre check missed (16.6% against 25%); Jordan ruled ship and record (H-940, for B98.87). Full conversation 4.4% of sittings (5-30% expected); no Reason slope in legal_trial; perception 0.0037 against +-0.002. B24p.24 ADVANCES (10) unmet: no rig ever offered; lie is mechanically a tell. [ASSUMPTION] on speak routing (ED-SC-0054).
Pins: realm seed 0 c8e57653 -> 38044624 on the merge with B21; GATE1_VERBS_FLOOR (Jordan ruled 9) re-pinned to 7; two more pins moved with the merged world.
Shared surfaces: sigma.py, world_q.py, options.py, effects_information.py, carriers.py, rosters.yaml, verb_table.yaml, the goldens.
Needs-before / unblocks: B05, B10; unblocks B24, B27.
Aftermath: floor 7 became 4 at B12a.99 (test_task_draw.py:280).
Flags: a 19-minute test dropped on Jordan's instruction; heavy CI shard cancelled at the 40-minute cap, "merged head verified locally, not on CI".

BATCH B11-fi-readers · FI · landed 2026-11-25 8142371d0 (no PR number in subject) · PARTIAL (five falsifiers fired)
Delivered: referents and tellings read from the asker's ledger; reach channel replaces chronicle; notice draw; inquiry readers and scenario registry (rosters.yaml:4748 inquiry_modules; :449 seat_founding_kinds, added at the merge with B24p and B21).
Gate/carry: red on purpose: season_weather thread_read (H-493), playable_inquiry x2 and shortest_case cut_a (H-497), rumour two-hop (B11.85; B98.89). Open items in HANDOFF_FI.
Pins: realm pins re-recorded on the merged tree (values not in the extract; unverified).
Shared surfaces: choose.py, options.py, person_q.py, world_q.py, inputs.py, sigma.py, realm.py, rosters.yaml, verb_table.yaml, the goldens.
Needs-before / unblocks: B10, B21, B24p; unblocks B08, B12a, B24, B21b.
Aftermath: #643 retired four of the five reds on 11-27; absent at HEAD (grep empty).
Flags: the squash body is 7 lines; the record points to `Item:` commits on the branch (8e30e9462 is not an ancestor). The same four reds were "carried" by B08, B12a, B21b and B24 closes.

BATCH B08-scene-order · IN · landed 2026-11-25 842026ea3 (#638) · CLOSED (its draw is dormant)
Delivered: scenes fold in the chooser's own order (388 of 388 multi-interaction scenes against 97 before); `Act.after` has one reader (resolve.py:1402; deliberate.py:338); rival_precedence ships `draw` (fixtures.py:611).
Gate/carry: R-03.c holds. B08.05 forms 0 rivalry groups at seeds 0-2, so the draw never runs. B08.04's `after` is set nowhere in the realm once hangs_on needs the same counterparty (SEQ falsifier reads 0). ED-IN-0405 (proposed, needs_jordan true at HEAD).
Pins: B08.99 re-pinned six SHIPPED/CENSUS, ARM_OFF, scene_store, claim_fade 9318->7802, 24d_i (392,391)->(377,376); seed 0 94dc5293->6a394d86. Intentional. The thread_read arm now equals the shipped season (test changed in kind).
Shared surfaces: sigma.py, choose.py, resolve.py, fixtures.py, verb_table.yaml, the goldens.
Needs-before / unblocks: B11; unblocks B12a, B16.
Aftermath: pins overwritten by B12a.99, B16.99.
Flags: shipped despite P8's "revert" rule for a falsified B08.04; keyed precedence draw contradicts Layer 1 (04 C.4, F.26).

BATCH B12a-world-motion-and-ground · SE+WR · landed 2026-11-25 602d737a2 (#636) · CLOSED (several items inert)
Delivered: settlement-motion reader (populated.py:81), endowment_mode uniform->ground (fixtures.py:268), granary_seasons 0->4, hunger and wear draws, same-place move refused (B12a.15). B12a.03 STOPPED.
Gate/carry: movers that move the realm: .15, .54, .55. Inert at the shipped realm: .05 .06 .08 .14 .56 .62 .66 .69. ED-SE-0065 (five calls, proposed, needs_jordan true at HEAD); the CR-47 residue (the chooser never forms a works act).
Pins: B12a.99, once, on the tree merged with B08: seed 0 56d183c1, 2-season a2e6baef, build ba0ecd0e. 25 reds fixed by pinning tests to non-shipped arms (`uniform`, `larder_walk first`, severity draw False), so those tests no longer observe the shipped arm. GATE1_VERBS_FLOOR 7->4.
Shared surfaces: world_q.py, inputs.py, realm.py, driver.py, matter.py, fixtures.py, rosters.yaml, the goldens, test_task_draw.
Needs-before / unblocks: B08, B11; unblocks B21b.05+.
Aftermath: none repairing; `tended` count later re-recorded by B12b.
Flags: works_dwelling_court is unpayable under `ground`; two [ASSUMPTION] test loosenings (test_task_draw floor and UNBUILT_OK; test_season_shape WORLD_DRAWS); "NOT RUN: aperture before/after lines".

BATCH B21b-fa-war · FA · landed in three pieces: partial 2026-11-26 ac899f123 (#637); remainder 2026-11-27 8f317ec02 (#651); re-open 2026-11-27 fa040e476 (#652), closed at 03b3fd6e1 · CLOSED, after a gate failed and was redefined
Delivered: march cap of one per territory (fixtures.py:1996; `marches_into`), guards on, town plurality; B21b.05-.25 (faction/creed, declare, retain, conspire, claim to territory, delegation); .28 BUILT OUT over folded acts; .30 regard sign and backer decline. .26 BLOCKED (content); .29 STOPPED (war_targets).
Gate/carry: remainder merged with "R-05.b gate FAILS" (covenant 3/3 seeds; march, declare, retain, conspire 0/3). ED-FA-0056 (Jordan 11-28) then set R-05.b to conspire and covenant only, which pass; declare, march, retain go to B22.29, B23.12, B98. Superseded in part by ED-FA-0057 (12-06).
Pins: partial: seed 0 08a3ac15->a0d8c06a, goldens re-pinned. Remainder B21b.99: SHIPPED (0,1) bd82f41c->b8b82988, etc. Re-open: none (defer-pins).
Shared surfaces: world_q.py, options.py, effects_information.py, verb_table.yaml, rosters.yaml, sigma.py, gate.py, requirements.yaml, the goldens.
Needs-before / unblocks: B11, B21, B12a; unblocks B21c, B21d.
Aftermath: the partial left `DECLARED` unimported in world_q.py; about 60 NameErrors in CI; fixed in #644, #643 and the B12b branch (import now at world_q.py:42).
Flags: the gate was met by editing its set. `declare` forms but is never attempted. B21b.29's occasion "no remaining batch names it".

BATCH B24-sc-hearing · SC · landed 2026-11-26 fdfd350b6 (#641) · PARTIAL (hearing built; not reached by computed play)
Delivered: the played hearing and evidence cycle (`DOCKET_CASE`, world_q.py:289; `case_file_of`); a docket item names its case file; the SC05 kernel deleted (systems/social_contest/sim absent: observed); 7 test_sc_hearing_* files.
Gate/carry: R1 reading (B24.39): 0 matter.determined with an exchange at seeds 0-2, so the hearing is not reached by computed play; B24.40 STOPPED at the chooser, carried to B28.31 (G-14); B24.42 not run. ED-SC-0045.
Pins: B24.99 re-recorded all realm goldens (seed 0 94dc5293->94daa1b1) but the squash diff contains none of _realm_goldens, task_draw, scene_store or claim_fade (observed: `git show --stat`), so the landed pins were stale. B16.99 (#644) re-pinned.
Shared surfaces: sigma.py, options.py, world_q.py, inputs.py, resolve.py, witness.py, rosters.yaml, verb_table.yaml, module_contracts.yaml.
Needs-before / unblocks: B11, B24p, B21; unblocks B34, B28.
Aftermath: CI found two regressions after the close (options.py `held` clobbered; sigma shell traits), fixed in-branch; #644, #645.
Flags: the stale pins are a merge artefact. Many item subjects exceed 72 characters (stated).

BATCH B16-pc-round · PC · landed 2026-11-26 96f90bbc8 (#640); boundary 8c4741c59 (#642); re-pins 1e8df3e0a (#644), eefaa43d9 (#645) · PARTIAL (B16.01-.04 stand; the menu retired)
Delivered: `fight_round` (fight.py:270; `fight` loops over it, fight.py:368), composition role `combat.round` (module_contracts.yaml:91), the per-round key (A-30).
Gate/carry: B16.05-.07 built, then reverted when B16.08's STOPS IF held (menu does not pay; H-580); .08 unbuilt; .09 and .11 retired by the user ("Menu not shipped: close B16 now"). Aperture: combat.fight 9901/7200/10984 (plan falsifier 0 does not hold).
Pins: #640 re-pinned on the merge with B08 only (seed 0 0f7f42a3->9dc970e9); the tree had gained B12a, B21b-partial and B24, so #644 re-read it (661aa7a5 ...) and #645 re-picked two seeded picks.
Shared surfaces: wrapper/combat.py, inputs.py, the goldens, module_contracts.yaml (freshness pin).
Needs-before / unblocks: B15, B08; B16.99 waited on B12a and did not rebase on it.
Aftermath: three follow-on PRs to repair one batch's pins.
Flags: the boundary commit message lost backticked fragments to the shell (a record commit restores them).

BATCH B29-pc-custody · PC · landed 2026-11-27 f4fb27769 (merge, #648; 13 commits aa63303ce..474a84dc9, boundary a6d34b082) · PARTIAL (gate NOT MET)
Delivered: `warrants_for` and `warrants_heard` (world_q.py:5272, :5348), `_warrant_custody_seat` (effects_information.py:1476); capture forms on war or crime. test_arrest_on_an_addressed_and_heard_warrant (test_vm_phy_a_custody.py:304).
Gate/carry: BUILT OUT: arrest 0 of 3, capture 0 of 3; no computed act mints a Person-named dispensation (B29.03, no code). Residue named; the batch was nonetheless expunged. payload_note not built (declared).
Pins: none (P15). Seed 2 moved 4ffb39de->a6012dad at B29.02 (declared); deef51223 re-traced test_cp_t03_04 seed 5->2.
Shared surfaces: world_q.py, rosters.yaml, verb_table.yaml, options.py, effects_information.py, effects_combat.py.
Needs-before / unblocks: B16, B15, B21; ran before B12b and B21c, which now hand-merge its hot files.
Aftermath: its Phase 1 corrected its own wrong B29.03 claim ("arrest rank is not the gap", withdrawn).
Flags: five [CORRECTION] notes in the bodies. Eleven of 13 commits [skip ci]; CI's first run read red twice (ratchet +2, arms test).

BATCH B12b-weather-arcs-population · SE+WR · partial 2026-11-27 35fddb7a9 (#649); remainder 2026-11-28 19ba197c9 (#655) · CLOSED (road unreached)
Delivered: season_terms (world_q.py:1802), terrain owner, drawn harvest, hunger bound (x5 per head, B12b.44), Tensions receiver (tensions.yaml, data/tensions.py) with six [ASSUMPTION] cards, supply arm on in the shipped realm via a build_realm sweep (realm.py:1502); `Rung.envelope` deleted.
Gate/carry: partial built 31 of 48. B12b.12 (travel) still unreached: H-545 "no reason to travel", road_hazard off. B12b.43 first falsified (H-549), then ruled live with band set D.
Pins: partial re-pinned BUILD[0] bc0df867->5f180996 and SHIPPED/CENSUS (2bd6991c->ccf4a237). Remainder none (P15; readings only); stale at its own base.
Shared surfaces: world_q.py, realm.py, rosters.yaml, verb_table.yaml, fixtures.py, driver.py, matter.py, the goldens.
Needs-before / unblocks: B24 (base fdfd350), B12a (merge-order pair with B21b); B34 took its tree.
Aftermath: 78d864356 (#658, 12-02) re-recorded the tended count (B12b.44); 89674f48b fixed a B21d collision.
Flags: B12b.47 built past an unmet gate (stated); the commit says the harness subscribed the PR to activity against CLAUDE.md 11. ci_golden_modes_check and cp_t03_08 (40,18) left red.

BATCH B19a-mb-contact-instrument · MB · landed 2026-11-27 28044a573 (#646) · CLOSED (EQUAL; table stale)
Delivered: references/troops.yaml contact block; tools/calibrate_mb_contact.py (8.9 h against a 2 h estimate; trust 7/7, spot 20/20); tools/export_mb_contact.py.
Gate/carry: realm hash EQUAL at seeds 0-2; nothing reads the table at runtime until B19. Held for Jordan: the fabrication gate flags generated literals; sim_params.json carries a 1.1 MB copy.
Pins: none; EQUAL.
Shared surfaces: sim_params.json only.
Needs-before / unblocks: B15, B17; unblocks B19, B31.
Aftermath: B18 changed modules/combat the same day, which stales the table's fingerprint. Carried as red by B12b, B21d and B34.
Flags: at HEAD `export_mb_contact.py --check` prints "REFUSED -- STALE CALIBRATION: fingerprint 32c4cee2531c is not the table's e3394cacb70c" (run by me). The fingerprint covers modules/combat and dice_engine, so any PC change stales it.

BATCH B18-pc-content · PC · landed 2026-11-27 5daf448d7 (#650) · PARTIAL (three declared movers inert; six goldens red)
Delivered: starter inventory, an `unarmed` record (combat_engine_v1.json:3495), slot interface, carry rule, secondary weapon with `switch` (wrapper.py:332), `census(n)` (balance.py:98).
Gate/carry: B18.05, .08, .09 are declared movers that left the realm hash equal (no cast row uses a martial lifepath). H-590 opened (default switch over-fires, one-way). Six tests/valoria golden tests red since B18.03's `unarmed` record, "the user's ruling", an Open row in HANDOFF_PC.
Pins: none re-recorded (P15). Realm seed 0 base 2bd6991c.
Shared surfaces: combat.py wrapper, inputs.py, world_q.py, rosters.yaml, test_combat_module.
Needs-before / unblocks: B15, B16; unblocks B19.
Aftermath: B42.03 later cut the default switch as inverted in light armour (ED-PC-0073, 12-07).
Flags: Part B values [ASSUMPTION; low]; the CI "unfiltered tests/valoria" step cannot deselect the six reds.

BATCH B34-go-surface · GO · landed 2026-11-27 dd2333bd8 (#647) · PARTIAL (two gate arms unmet)
Delivered: Situation and Offer, account, one transcript runner (harness/play_surface.py), explain, the spine menu is the Offer, management orders, the scene contract, the seat-news draw (B34.24).
Gate/carry: B34.24 gate 3 "learns later" and gate 1 NOT MET (H-758). B34.07 combat half H-759; `duel` fixture H-760; B34.18 -> B20.21; B34.09's arm -> B23.19.
Pins: B34.99 no re-pin. B34.24 re-recorded three test-local pins and hand-marked three `shipped_pin` (the detector misses their path). B34.24 moves the build: BUILD[0] bc0df867->1e585386.
Shared surfaces: realm.py, fixtures.py, choose.py, options.py, sigma.py, carriers.py, requirements.yaml.
Needs-before / unblocks: B03, B21, B24; unblocks B20, B23.
Aftermath: none repairing.
Flags: B34.24 asks Jordan about A-32 "the realm does not start blind": about 44% of pairs start unheard at `elsewhere` 0.5. The closing merge shows the same 52 reds as main.

BATCH B21c-fa-seats · FA · landed 2026-11-28 441d779c8 (#653) · PARTIAL (B21c.03 stopped)
Delivered: nine rank ladders and 66 posts (offices.yaml:179), elected-seat bench and contested succession (.02), nomination and confirmation (.04), throne stripped on the Holy See's concurrence (.05), bench design (.06, design only).
Gate/carry: B21c.03 STOPPED (STOPS IF read literally); B21c.07 and .08 HELD (rows 79-80); five findings recorded not fixed (e.g. contest polarity step 6 unbuilt; B24a.01 cannot reuse the Record site).
Pins: none (P15). Seed 0 4f556eb8 -> 9173ab43 -> 3144fb5e -> d86c64c5 (f47c4ba8 after fixes); declared movers .01, .04, .05.
Shared surfaces: world_q.py, person_q.py, gate.py, rosters.yaml, verb_table.yaml, sigma.py, carriers.py.
Needs-before / unblocks: B21, B21b (gate waived: "Jordan: treat B21b as complete"); unblocks B24a.
Aftermath: merged with B12b and B21d (base fa040e4).
Flags: carried red test_24d_i act pair (442,439) is another batch's.

BATCH B21d-fa-arc · FA · landed 2026-11-28 ad84aab31 (#654); fix 89674f48b (#656) · PARTIAL (all three flips falsified)
Delivered: two clocks as rows (church_influence, turmoil) and `clock_fold` (queries/clock.py:41), the clock-marks instrument, duty of office with `grievance_against` (person_q.py:267) as a sixth score term (the only hash mover).
Gate/carry: B21d.07-.09 flips read equal arms, FALSIFIED and reverted; switches stay off, on B98's list. The theocratic declare cannot form. betrayal_band control is None, not +inf.
Pins: none (P15). Seed 0 4f556eb8->bfceb151.
Shared surfaces: world_q.py, person_q.py, options.py, choose.py, sigma.py, carriers.py, rosters.yaml, fixtures.py.
Needs-before / unblocks: B11, B21b; unblocks B98 flips.
Aftermath: two import cycles fixed after CI. 89674f48b: tensions card rows selected by id (B12b.45 vs B21d.06 `switched_goals`); 24d_i (443,440)->(380,377), claim_fade 9776->11372.
Flags: plan text (re-pin) conflicts with P15. Five reds carried (test_u8_*, export_mb_contact).

---

NON-BATCH PRs in the window that govern the above: #627 43da21c37 (about 600 tests cut, lane ratchet); #628 bad8d24ed (v12 PARALLEL ITEMS); #639 d3850ec7d (shard split, 38 tests retired, `shipped_pin` marker); #643 70b3b617b (P15 defers all stored goldens to B99; seven slow files dropped; season_test_suites.yaml; DECLARED fix; five carried reds retired on 11-27).

## INTERACTIONS WITHIN A2

1. Pin churn. Each batch re-pinned on a private base (B09, B10, BA1 twice, B21.99, B08.99, B12a.99, B21b twice) and each merge overwrote the last. B24's squash carries no golden diff, so #644 and #645 repaired it. P15 (#643) then deferred everything; _realm_goldens.py was last touched by 8f317ec02, so B21c, B12b remainder, B29, B18, B34 and B21d moved the world with no re-record.
2. Hub overlap: world_q.py, rosters.yaml, verb_table.yaml, options.py, sigma.py. `DECLARED` (B21b) was fixed three times (#644, #643, B12b). B12b.45/46 collided with B21d.06 (89674f48b).
3. B19a's fingerprint covers modules/combat, so B18, merged afterwards, stales its table (observed REFUSED).
4. B29 merged ahead of B12b and B21c, reversing the plan's order.
5. The Jordan-ruled GATE1 floor eroded 9->7 (B24p) ->4 (B12a).
6. #643 retired the red falsifiers of B15 and B11; ED-PC-0064 stays open without one.
7. B21b passed only after ED-FA-0056 shrank its set; ED-FA-0057 later undid its premise.
8. B21c, B12b and B21d shared base fa040e4.
