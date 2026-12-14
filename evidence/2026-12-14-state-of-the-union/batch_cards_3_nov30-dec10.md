# BATCH CARDS, cluster A3 (2026-11-30 .. 2026-12-10)

Read-only; all hashes quoted are from commit bodies unless "opened" is stated. Window = 75 commits by `git log` (73 in the extract plus merge 46374bbe2 and PR-merge f22bdda1f). HEAD at time of reading: 81e389745. Kind legend: code / plan / process. "Unverified" = I did not open it.

---

## PART 1. CODE

ITEM B19-A mass-battle field calibration, partial close (#657) · code · MB · landed 2026-11-30 2846ea9dc · PARTIAL (B19.01-.66 and .70 built; .67-.69, .99 left)
Delivered: melee/pursuit/volley resolution moved into `modules/mass_battle/core/contact_draw.py` (+469) and `core/volley.py`; call site opened: `orchestration.py:66` imports `resolve_melee_pair`, called at `orchestration.py:676`. Contact table moved from `systems/` into `modules/`.
Gate/carry: golden digests red "until B99 re-pin"; partition rows and `test_realm_weight_pairs_vary_by_seed` red as calibration owned by B19.67/.68.
Pins: three golden-mode digests left red (still red today: I ran `tools/ci_golden_modes_check.py` at HEAD, all three `BYTE-EXACT FAIL`). Intentional, not re-pinned.
Shared surfaces: `sim_params.json` (+32k/-32k lines, a re-derived export), `season_registries.json`, `test_lane_caps.yaml`, `seam/wrappers/mass_battle.py`.
Unblocks: B19.72-.75 (grid), B20 (via ED-MB-0104).
Aftermath: #659, #663 repair the grid it left.
Flags: a blocking CI check (golden modes) has been red since this commit; 110 files, +40k/-35k, so "partial" is the size of a full batch.

ITEM cp_t03_08 tended-count re-record (#658) · code (pin) · FA · landed 2026-12-02 78d864356 · CLOSED
Delivered: pin `(40,31)` to `(40,18)` in `test_cp_t03_08_tend_on_the_wounded.py` (comment at :184-187 opened). Attribution by control: the x5 subsistence_weight arm alone moves it.
Gate/carry: 11 of 13 cohorts accounted for; why a refused `examine` outranks `tend` is "NOT explained", handed to B12b/B98 (HANDOFF_FA row).
Pins: one re-recorded, by hand, outside B99 (P15 precedent #656). Intentional.
Aftermath: re-pinned again to `(40,11)` by `aef4648c6` (choice_temperature 0.1, 12-12), so the unexplained residue is now two pins deep.
Flags: committed with `--no-verify` equivalent (hook red on `export_mb_contact`).

ITEM MB-grid mass-battle grid is nominal (#659) · code · MB · landed 2026-12-02 9dd9455b7 · CLOSED
Delivered: contact and stand arc read live float positions; `snap_cell`, `_oriented_abs_map`, `cells_to_orig_coords`, `support_engage_frac` deleted. Opened: `grep` finds them only in comments (`test_mass_battle_contact_draw.py:247`, `test_import_cycle_game_state_npe.py:172`); `ADJACENT_FILE` at `percell.py:299`.
Gate/carry: methodology-close ran in full (old numbering); body says reds are red on main or declared calibration. "No CI ran on the PR head."
Pins: none named; `sim_params.json` re-derived. Cheaper than it looks: `test_mass_battle_contact_draw` was later found red on CI and green locally (B43 body: "unplaced").
Shared surfaces: `units.py`, `contact.py`, `orchestration.py`, `percell.py` (also touched by B19-A, B19.72-.75).
Aftermath: ED-MB-0102 (ruling recorded 12-06); #663 finishes its open defects.
Flags: CI never observed on this change.

ITEM B19.72-.75 grid residue and cell-morale re-key (#663) · code · MB · landed 2026-12-06 8c054ba79 · CLOSED (these four positions; B46 folded into them)
Delivered: B19.73 nine dead names cut (opened: none remain in `modules/ engine/ tools/`); B19.74 `propagate_cell_breaks` by live position (`units.py:2153`, uses `ADJACENT_FILE` at :2178); B19.75 `close_ranks` along the block front (`units.py:912`); `rekey_cells` (`units.py:983`) and the S14 stress file added at the user's direction (beyond plan items).
Gate/carry: six lane reds (partition x5, army_phase5 x1), three golden digests (`cell_legacy_mor1` moved at B19.74), 16 Validator Unit Tests; all "red on main too".
Pins: no re-pin; `test_field_golden_pins.py` floor 77 to 76 (number edit).
Open: `close_ranks` moves men without morale (ED-MB-0028).
Flags: the re-key and stress-file work is outside the plan text.

ITEM B19-close "closed as is" (#667, ED-MB-0104) · process/code-status · MB · landed 2026-12-06 (ED row dated 12-07) f8e6d8f69 · CLOSED by ruling, not by gate
Delivered: nothing executes; a ruling ("mark it complete as is") closes the handle and writes the closing SHA into six dependent GATE lines (9 files, +9/-8).
Gate/carry: B19.71 (duel-table re-measure), .67, .68, .69, .99 stay unbuilt "in the plan". The gate's readings stay red: `export_mb_contact --check` (opened: still `REFUSED -- STALE CALIBRATION`, fingerprint now 32c4cee2531c), golden modes, partition tests. Item edge B19.68 to B20.23 NOT cleared.
Flags: the gate reads "met" only by ruling; B19.71 is unblocked since B42 merged (12-08) but unbuilt; B20 (#673) is the first batch to inherit the red.

ITEM B48 occasion carrier (#662) · code · IN · landed 2026-12-06 b9bfa3800 · CLOSED
Delivered: `Question.occasions` (`decision/questions.py:81-82`); `rosters.occasion_answers` (four rows); a seventh score term `occasion_term` (`choose.py:624`) at `Fixtures.occasion_steps` 0.0 (control). Opened: call sites exist. Profiling reading B48.04: season 8 costs x9.7 season 1; no single owner above half, so no fix item.
Gate/carry: WT-0 hash EQUAL (07563b79...); WT-4 (warrant) NOT written, `warrant` rostered nowhere (critic dropped it, later reversed by Jordan 12-07, noted in v14 §16.3).
Pins: none moved (dial at 0).
Shared surfaces: `choose.py`, `rosters.yaml`, `world_q.py`, `test_lane_caps.yaml`.
Unblocks: B49 (landed 12-13, outside window; flips `occasion_steps` to 4.5 at `fixtures.py:1700`).
Flags: its GATE line in B98/B99 names `09d331a`, a commit that does not exist in this clone (see INTERACTIONS).

ITEM B43 FA governance residue (#664) · code · FA · landed 2026-12-06 8e40956d4 · PARTIAL (B43.04 step 2a, the after-reading on B49's closing tree, stays in `v13_part3.md`)
Delivered: B43.01-.06, .08-.10, .99 and .07 (heir's occasion supply); 41 files in `engine/season/`; scene-budget Layer-1 repair in `decision/budget.py`.
Gate/carry: carried reds at open sha: `broken_dependency_checker`, golden modes, `export_mb_contact`, 15 Validator tests; one more, `test_mass_battle_contact_draw`, "red on CI, green locally, unplaced".
Pins: not stated in the squash body (title only); unverified.
Shared surfaces: `world_q.py`, `faction_q.py`, `person_q.py`, `hole_register.yaml`, `test_season_shape.py`.
Flags: squash body is one line, so no per-item evidence is in the commit; subject tag is `[fix]` for a feature batch; an unplaced CI-only red was merged.

ITEM B42 personal-combat residue (#665) · code · PC · landed 2026-12-08 224e09bb4 · CLOSED
Delivered: B42.01 spared/left-for-dead/shaken/rallied in the fight record; .09/.10/.13 doer attribution; .11 partial (reach row only); .12 `kin_bond` at 0.0; .04 `round_choices` text export. Two STOPS IF resolved by Opus adjudication: `READ_K` 0.5 to 0.025 (opened: `config.py:116`); `switch_wanted` deleted (opened: `wrapper.py:678` `round_switchers`). B42.08 retired.
Gate/carry: realm hash 07563b79... to 0000c55c... (seed 0, 1 season); B42.11 doer/cells and B42.13's Stage 2 (survivor's grudge) left in plan.
Pins: no golden re-recorded. Duel engine fingerprint moved again (675c61858ef0 to 55ff88c2487c to 32c4cee2531c): MB contact table stays stale.
Shared surfaces: `epistemic.py`, `effects_combat.py`, `test_combat_scene_shape.py`.
Flags: `READ_K` chosen "marginal" (0.05 misses by 0.08); the switch cut gives up B18.09's heavy-armour gain. Both ruled by an Opus adjudication, not Jordan (ED-PC-0072/0073 flipped to resolved 12-07). Its own Phase-1 broke `export_game_constants` (4 tests), fixed in-batch. Its GATE line names `8206a83c8`, absent from this clone.

ITEM B24a sc outside the room (#666) · code · SC · landed 2026-12-06 74fc1c032 · PARTIAL (B24a.01, .03, .04, .05, .99 built; .02 design only; .06 STOPPED; .07 HELD; .08 built nothing)
Delivered: consent licence conjunct on `give`/`requisition`; `may_appeal` (`gate.py:1108`); `seat_has_authority` (`gate.py:1034`); case file as a Record (`world_q.py:352`); `consent_acts` at `rosters.yaml:3288`. Opened: all exist.
Gate/carry: `give.unlicensed`/`requisition.unlicensed` count 0 at all seeds (no computed route reaches them); church `open_case` never chosen.
Pins: seed-0 hash 07563b79 to 4478919b (B24a.04, declared mover); no pin re-recorded (P15).
Shared surfaces: `world_q.py`, `rosters.yaml`, `test_u7_remit.py`, `gate.py`, `arrangements.yaml`.
Needs-before: B50 (licence route) added at Jordan's request; B12c.34/.13 raise `requisition` offers that this licence will refuse.
Aftermath: #669 (026d22076) repoints six GATE lines from a discarded branch SHA to 74fc1c032.
Flags: B24a.06 found the obstacle ceiling clips a `plea` operand (`roll.py::obstacle`) and stopped; unresolved.

ITEM B12c material verbs and valley (45 commits in window, 52 by the caller's count; unverified difference) · code · SE (plus WR lane tests) · landed 2026-12-06 .. 12-10, branch f71e34191 .. 813ce4372 · IN PROGRESS at window end (closed part-finished 12-12, #671 b1dce7415, outside the window)
Positions in window: .01 one Prosperity grain; .02 labour/`site_crew`; .03 `store_spoil`; .04 `_fall` family draw; .06 tend; .07 restore; .08 sabotage; .09 deed band; .10 HELD (D-18); .11 `distinct` column; .12 transfer; .13 requisition on larder; .14 exchange/migrate; .15 trade kinds; .16 `price_of`; .18 upkeep question; .19-.22 found/build/work drawn; .25 craft (withheld); .26 rate magnitude; .28-.29 valley scenario row; .30/.32/.33/.34 larder reach and stock report; .35 design only (24c); .99 reduced. Not in window: .05, .17 (HELD), .23, .24, .27 (reference), .31.
WIP checkpoints (6): c639afbd6 (.06), 3107b238a (.19), 794f2881a (.12), 1992e9f50 (.15), ec19344d1 (.25), da1a4c65d (premise-check fixes). Each is "Unreviewed", no Item trailer; a following item commit then carries only a registers row.
Premise-check fixes (8ed3de108 + da1a4c65d, 12-07, "not an Item", user's direction): winning band rounds up; `labour_mode` ships on, grain spoils 5 per mille, overriding the plan's DIALS AT CONTROL rows. Later `price_horizon` 1, `stock_report` season, `larder_stock_read` believed also ship on (opened: `fixtures.py:686,2074,2105,2112`).
Phase 1/2: `813ce4372` (12-10): three read-only reviewers in place of an antagonist; fixes `price_base` for all 13 matter kinds; retires two tests; 11 lane-cap warrants (`test_lane_caps.yaml`). `6d3e53cc9` .99: "No golden re-recorded".
Delivered, honestly: mechanisms exist (`price_of` at `world_q.py:2856`, `_eff_craft/_eff_transfer/_eff_exchange`, `valley.py` + `valley.yaml` + `scenarios.py` row opened). Realm reading (.99): `found/build/work` 0/0/0 chosen, exchange 1 clean at seed 0 only, `transfer/requisition/tend` 0. R-04.c6 "DOES NOT HOLD". Gates unmet in commit bodies: .14, .20, .21, .34.
Pins moved: realm seed-0 hash 07563b79 (open) to fd4cc3c7 (8ed3de1) to c2073365 to 4f91a151 to ba8cf847 (.34). Many tests re-isolated (0ee8801ff, 055e38ad7, 534cf47f4); `24d_i` pin re-recorded three times in-window.
Shared surfaces: `rosters.yaml`, `world_q.py`, `hole_register.yaml`, `fixtures.py`, `sigma.py`, `season_registries.json`, `test_season_shape.py` (all in `hot_files.txt`).
Aftermath: `fd87df6b3` (import failed under any PYTHONHASHSEED but 0), `56482a410` (import cycle); post-window: `181cc1613` (stock report reads level after spoilage, terminal critique F1), `ccd23d5cd`, 12-12 pin repairs, `choice_temperature` 0.1 (#676).
Flags: producers called reds "carried" wrongly at least four times (B12c.13, .34 checks, .12 timing); a hash-seed bug survived because every check ran at PYTHONHASHSEED=0.

ITEM PC-design PC tradition kits, jobs, esoteric levers (#600) · plan/design · PC · landed 2026-12-08 6a0af8592 · PLAN-ONLY
Delivered: 27 files, +4063, all under `proposals/` (opened: stat); includes `kits_draft.py`/`check_kits.py`/`calibrate_kits.py` harnesses against the live module. Nothing under `modules/` changes.
Gate/carry: five traditions, eight levers, decisions-for-Jordan files (`08_`, `09_`).
Pins: none. Hash: n/a.
Aftermath: `c821e30e2` (#679, 12-13, outside window) "a suite of thirteen traditions built"; whether it builds these proposals: unverified.
Flags: PR number 600 against window PRs 657-669 shows it sat open; `proposals/` is reference only.

---

## PART 2. PLAN-AUTHORING

ITEM v13-draft workplan v13 drafting (6 commits + critic pass) · plan · IN · landed 2026-12-05 17c7ae5b2, 70a3176db, cc842d8df, c58544494, d95a16014, c6aa9e175, ae4f824d7 · PLAN-ONLY (then adopted)
Delivered: nothing executes. Committed later work to: B47 plan-repair, B42 PC residue, B43 FA residue, B44 FI/WR/SE residue, B45 settings-and-nine, B46 MB grid residue; `ae4f824d7` folds B46 into B19 (B19.72-.75).
Gate/carry: "PROPOSED, not adopted" on each commit.
Shared surfaces: `proposals/` (dissolved at adoption), v12 part2 tables.
Flags: B47.07 "funnel reading" (added in c6aa9e175) was retired within 24 h by v14.

ITEM v13-adopt adopt workplan v13 (ED-IN-0406) · plan · IN · landed 2026-12-05 df9681f4d, ba20179e1, 13839fbd5; merged #660 f22bdda1f · PLAN-ONLY, ratified on merge
Delivered: head renamed to v13 (chapter 15); parts 1-5 (+ part 6 MB inserts); 97 gate SHAs rewritten to closing commits. Checked now: 45 `GATE: Batch <h> @<sha>` lines in `workplans/`, 5 non-ancestors of HEAD (see below).
Gate/carry: "244 of 244 gate lines are ancestors of HEAD" at 12-05; "No code was changed"; held back: chapter 15 V13 s8 and s11.2.
Needs-before/unblocks: opens B42, B43 and the B19 inserts.
Flags: step 1 and step 2 are separate commits, step 2 labelled WIP. The gate-SHA defect it repaired recurred within two days (B24a #669; B42, B48).

ITEM v14-adopt adopt workplan v14 (ED-IN-0407), inside #661 · plan · IN · landed 2026-12-06 cfa325224 · PLAN-ONLY, ratified on merge
Delivered: `valoria_master_workplan_v13.md` renamed to `_v14.md` (opened: head line 3), v14 parts 1 (B48) and 2 (B49), D-1..D-40 applied; ED-FA-0057 lifts "no seventh score term"; B39a split out of B39; B12c.04 reads `_scaled`. Evidence dir: 1,427 files, +944k lines (`evidence/2026-12-06-v13-review/`, still present), exception written into CLAUDE.md (+1 line; file now at its 645-line cap).
Gate/carry: Held back list in body (ED-IN-0405(2), J-03/07/10, B98 split, one-open-batch relaxation).
Flags: commit SUBJECT says "workplan v13: review amendments (ED-IN-0406)" but the content is the v14 adoption (ED-IN-0407 is the row). A reader of `git log` will not find v14.

ITEM B44-B47 batches B44f / B44w / B45 / B46 / B47 · plan · IN/FI/WR/SE · authored 2026-12-05 · STATUS: B46 folded into B19 and built (#663); B44w dissolved at v14; B47.07 retired at v14; B44f, B45, B47 PLAN-ONLY (parts `v13_part4/5/1.md` exist and are listed open at `v14.md` s14; no build commit in `git log` for them)
Delivered: none for B44f/B45/B47. B47.06 (delete `v12_part10.md`) was done by the adoption commit (file absent). B47.01-.05, .08 unbuilt.
Gate/carry: B47 has no gate; "fourth in the IN spine after B48, B49, B45" (v13_part1 head). B49 landed 12-13, B45 not.
Flags: v14 sequencing says B45 precedes B47, yet neither is built; B47.04 (`rival_precedence` `hash`) leaves ED-IN-0405 open.

ITEM B50 sc-licence-route · plan · SC · added 2026-12-06 with #666 (v14 part 3) · PLAN-ONLY
Delivered: a "very small batch" (Jordan, 12-07) to build and test the licence once prerequisites land. Depends on B12c.34 and B40.06.
Gate/carry: no build commit exists in `git log`.
Flags: B12c.34's own gate (`requisition.taken > 0`) is NOT met, so B50's prerequisite is unmet in practice.

ITEM B51-strife strife triggers proposal and B51 (v14 part 4) · plan · WR · 982b2ea2e, 8c39c502c, 1213bbcdd (WIP, "committed at the stop hook's request"), 1cbf0001d, 4091a145d · PLAN-ONLY at window end
Delivered: proposal head of five rulings (constitutions as availability, strand lapse, inputs to seats/offices/factions, per-code trigger, aggregates); batch B51 in `v14_part4.md` gated on B38; critic pass applied once (13 findings; B51.52 added).
Gate/carry: held for Jordan: trigger bands, `strand_lapse`, court strife/era deltas, constitution source, two names for "regime".
Aftermath (post-window): 12-12 `d5412d4a9`/`73ecdc78d` rewrite the batch "to the ruled design (positions .08, .10-.21; Stage 0b)"; ED-WR-0024/0025, ED-IN-0408 (three overwrites of Layer 1/ED-IN-0352, switches shipped off); ratified 12-14 `63c74e80e`.
Flags: the in-window B51 text was superseded in 5 days; the part-3 to part-4 rename (B50 took part 3) is recorded only in 1cbf0001d.

---

## PART 3. PROCESS / SKILL

ITEM methodology-close premise-check Phase 1 (#670) · process · IN · landed 2026-12-08 c8577c556 · CLOSED
Delivered: `skills/methodology-close/SKILL.md` and `methodology-execute/SKILL.md` renumbered so `premise-check` is Phase 1 (opened: SKILL.md:93); CLAUDE.md s9 row names it; v14 P5/P16 renumbered.
Gate/carry: "Not run: the pipeline itself."
Flags: commit messages before 12-08 use the OLD numbering (B24a, B42, B48, #659 "Phase 1 ... Phase 3 critic"); B12c's close (12-10) still writes "Phase 1 reviews, Phase 2 fixes", i.e. old numbering after the change. "Phase N" is not comparable across batches in this window.

ITEM lane-ratchet test-lane work · process · SE/SC/PC/IN · across B48.99, B43, B12c close 813ce4372 · CLOSED per batch
Delivered: `references/test_lane_caps.yaml` warrant rows: B12c adds 11 rows for 124 tests in `season_loop` after retiring two build-verification tests; B48 +5; B19-A +29 lines.
Flags: the season_loop lane grew by 126 over cap in one batch and was cleared by prose warrants; CLAUDE.md s0.1 pt 3 limits growth to what the test observes. Adjudicator should read the 11 warrants.

---

## INTERACTIONS WITHIN A3

1. Gate-SHA hygiene. v13 step 1 rewrote 97 gate SHAs that squash merges had orphaned; the same defect reappeared at once: B24a (fixed by #669), then B42 `8206a83c8` and B48 `09d331a` in `v12_part44.md:79,84`, `part44_cont3.md:73,78`, `part39_cont.md:19` (not objects in this clone; the FORK rows hold them). B31 and B98/B99 gate on B42/B48 and are unmeetable as written. B20, B25, B49 gate lines have the same defect.
2. Pin hazard. Four branches each measured movement against base 07563b79 (B24a, B42, B12c, B43). The union hash was never read in window; post-window repairs (12-12 `a1b7c0950`, `aef4648c6`) show the union moved pins.
3. Licence vs requisition. B24a.01 licences `requisition` on settlements; B12c.13/.34 offer them. Both sat on different branches; B50 is the unmeetable bridge.
4. MB: the MB contact table is stale after every combat change (B42 moved the fingerprint again); B19 was closed as is, B19.71 unbuilt.
5. Plan rewrite vs builds: B19.72-.75, B42, B43 opened at `cfa3252`, the same commit that created v14, so they were built on v14 text. B47.07, B44w, B43.04 branches (a)(b)(d) were retired by v14 after drafting; no code was built for them. Strife/B51 text was rewritten twice.
6. Hubs: `rosters.yaml`, `world_q.py`, `hole_register.yaml`, `fixtures.py`, `season_registries.json` are touched by B12c, B24a, B42, B43, B48 in one fortnight (hot_files.txt). V13 s4(5) sequencing rules rely on merge order that was not enforced.
