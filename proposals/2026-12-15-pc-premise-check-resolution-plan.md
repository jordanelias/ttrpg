# Personal combat premise-check: resolution plan against workplan v15

## Status: PROPOSED — a planner's report (model output, not a ruling), saved on Jordan's request, 2026-12-15. Reference only: it feeds no tool. Written for the session that harmonises PR #682 with the sibling premise PRs and folds the result into `workplans/valoria_workplan_v15.md`. Nothing here is ratified.

Source: the report of the `fable` planner agent (read-only run) launched from the session that produced PR #682. Sections 0 to 6 below are its text, reproduced as delivered. The final section, "Since the plan was written", is the saving session's record of what was then done and what was measured; it is not the planner's.

Bases the planner read: the checkout at `da2e41c` (PR #682 head, base `81e3897`) and `origin/main` at `1aa0d8a7a` (v15 adopted).

---

## Planner's report

Read-only run. Nothing edited, committed or pushed. One slip: `python tools/export_season_registries.py --help` wrote the artifact (it treats an unknown flag as `--build`); `git status` is clean afterwards because the bytes were identical.

`git diff --stat 81e3897 origin/main -- engine modules tests tools systems` is empty, so **no later `main` commit fixed any red in F9**.

### 0. Four corrections to the brief (each observed)

1. **F1 is not fixed for the one shipped person it cites.** `kit_of` orders weapons by source first (holdings, then residence; `engine/season/queries/world_q.py:5754`) and by rank only inside a source. `p_npc_089` holds `terr_ALT` (sword) and lives in `set_alt_1` (spears): his kit is `('arming', 'spear', 'medium')` on the PR head at seeds 0, 1 and 2. With the old ranks patched in-process, **0 of 344 kits differ** across `build_realm` seeds 0 to 3 (control: a hand-built single-source holder flips from `('arming','spear')` to `('spear','arming')`). The re-rank is correct for a single-source two-kind stock, which no shipped person has. H-350's new text ("1 spear with an arming sword in medium") states his kit backwards. PR #650's HELD BACK item 4 had already flagged both the spear's rank and the source ordering.
2. **F7's break is at choice, not at forming.** `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 0` on this tree: `fight` formed 6, offered 6, attempted 0, executed 0; `challenge` 23 / 23 / 2 / 2; `accept` 1 / 1 / 0 / 0 (control line: `content_hash EQUAL`). H-264's "formed 0" is stale; v15 §2's "formed 6" matches.
3. **F5's ruling is not in `HANDOFF_PC.md`.** It is at `engine/season/hole_register.yaml:1357` and `modules/combat/wrapper.py:830` (Jordan, 2026-06-02: no automatic tiebreak).
4. **F9's local red set is two classes.** The fourteen "realm-hash pin" tests are `shipped_pin`, deselected in CI. The rest are red in CI as well.

### 1. Coverage matrix

| finding | v15? | where, and what it says | status |
|---|---|---|---|
| F1 ranks | PARTLY | S-R04.c5.04 (H-350, PC content drafted); §7 item 5 (drafted content ships for correction) | done in PR #682 for a single-source stock; shipped kits unchanged; H-350 text wrong |
| F2 stale rows | YES | T0.03 register trim. `gap_triage_2.md:131-134` classes H-263, H-265, H-266 STALE-ROW; H-98, H-123, H-348, H-349, H-575, H-581 SETTLED; H-350 ORPHAN (S-R04.c5.04); H-264 homed at B37.13; H-97 a setting | owned by T0; #682's edit to H-263 will meet T0's deletion |
| F3 `kill.refused` | NO | v15 silent. §1.4.9 gives the `fight` row to R04.c5 | unowned |
| F4 reach | NO | v15 silent on a re-tune. B52.05/B19.71 re-measure the duel grid only. Two `HANDOFF_PC.md` rows carry the finding | unowned decision |
| F5 heavy stalemate | NO | v15 silent | ruled; no work |
| F6 flee | YES | S-R04.c5.02, .03 (Jordan, 2026-12-14: build, design first; does not gate S-R04's close) | owned |
| F6 `accepted=None` | n/a | `modules/combat/wrapper.py:592-594`: under `death` terms what follows a yield is the host's | answered; no work |
| F7 `fight` never fires | YES | §2 row `fight` (R04.c5: B28.07, B37.13); c5 realm line "`fight` executed above 0, control parent 0" | owned |
| F8a self-fight | NO | silent (S-R04.c3.03 is `open_case` only) | hand-built only; no work |
| F8b floor, F8c NaN | n/a | `modules/combat/core.py:37` `POOL_FLOOR = 5` | deliberate; no work |
| F9 i six `unarmed` fixtures | PARTLY | T0's falsifier allows one red only; no position names the three files; T0's lanes omit `combat` | unowned |
| F9 ii contact table | YES | T0 B52.05 (with B19.71) | owned |
| F9 iii partition x5 | PARTLY | T0's `mass_battle` lane runs the file; no handle | unowned by name |
| F9 iv season shape | PARTLY | duplicate ids: B52.02. The 72-against-71 count and the alignment sweep: no handle | split |
| F9 v fourteen pins | YES | B52.01, T0's pin boundary, T0.01 report-only job | owned |
| F9 vi rest0 | PARTLY | `test_cr27_lie`: B52.03. `test_cr37_deposition`: B52.04. Nine other files: no handle; `test_cr81` is `fi_season`, outside T0's lanes | split |
| F9 vii rest2 | PARTLY | `fa_season`, `sc_season` are T0's lanes; no handle | unowned by name |
| F9 viii field goldens | YES | T0 B52.06 | owned |
| F10 | n/a | merge with `main` is clean today | see §5 |

### 2. Resolution plan

No package touches P-01..P-15 (`canon/02_canon_constraints.md:42-56`: all fifteen concern threadwork, rendering and coherence). No package edits `architecture/`.

**WP-1. Make PR #682 say what the code does (PC, now).**
- Root cause: the PR measured a single-source stock and described the shipped cross-source person with it.
- Owner: `engine/season/hole_register.yaml` row H-350 (text) and the PR body.
- Fix: text only. No change to `kit_of`: holdings-before-residence is its stated design (`world_q.py:5726-5733`).
- Falsifier: the kit census in block A. Control: the hand-built holder reads `('spear','arming','light')`.
- Blast radius: none. Size: about ten lines.

**WP-2. `kill.refused` becomes `fight.refused` (PC, R04.c5's first commit).**
- Root cause: the 2026-09-29 rename of the verb left its refusal kind behind (`verb_table.yaml:1015-1021`).
- Owner: `engine/season/verb_table.yaml:1138`, `emits_on_refusal`. No Python literal carries the string outside comments and tests.
- Layer 1: `04` §C.5 (typed refusal) and loader invariant 4 (every failable clause has a refusal kind) still hold; one kind is renamed, none removed. §0.05: the owner is edited and `season_registries.json` re-derived.
- Falsifier: `test_strife_execution.py:174` and `test_g3_not_yours.py:197` read `fight.refused` on a refused hand-built fight. Control: `:153`, an admitted fight reads `fight.declared` and no refusal.
- Blast radius: `engine/engine_params/season_registries.json` (re-export); four test files that assert the string (`test_strife_execution.py`, `test_g3_not_yours.py`, `test_g4_no_op_receipt.py`, `test_told_by_channel.py`); comments at `loop/resolve.py:1783`, `loop/effects_combat.py:89, 283`, `hole_register.yaml:1400`, `test_season_shape.py:3688, 8515`.
- Hash: no `kill.refused` event in `build_realm(0)` over 3 seasons (1,409 acts, `fight` attempted 0), so no shipped realm pin moves at that horizon. Hand-built logs that carry the kind do move.
- **Serial edge: land it before B37.13 or B28.07 make `fight` fire.** After that the kind is in realm logs and the rename becomes a realm mover.
- `_eff_kill` keeps its name: an identifier, not log vocabulary, and a test scans for it by name.

**WP-3. The six `unarmed` fixture reds (hand to T0 as `T0.04`).**
- Root cause: B18.03 added `unarmed` as a startable weapon; three fixtures enumerate the roster.
- Owners: the generators. `systems/combat/combat_engine_v1/workbench/armour_participation.py --update` is named in the test's own failure text; the other two generators must be found (`test_combat_units_refactor.py:13` says never hand-edit).
- §7 evidence step, required: `git log -S"unarmed" -- modules/combat/weapons.py` shows the mover; after regeneration every key but `unarmed` is byte-identical (that is the control).
- Blast radius: three JSON files under `tests/valoria/` and under the workbench.
- **T0's card needs two edits:** add those files to its write set, and add `combat`, `pc_season` and `fi_season` to its lanes. Its falsifier ("no red but the `test_cr17` clause") cannot be read on lanes it does not run.

**WP-4. The un-named reds (hand to T0; triage only).**
- F9 iii (5), iv (count pin; alignment sweep), vi (`test_cr81`, `test_in10_record_operands`, `test_in12_arrest`, `test_in12_give_rung`, `test_in53_vacancy_need`, `test_odds_of`, `test_sc01_the_bar`, `test_scene_store` x2 non-pin, `test_vb_d_orders`), vii (2).
- Under §1.4.2 (e) a red belongs to the last merger until a bisect says otherwise.
- Per red: name the mover, then repair the fixture if a shipped rule moved on purpose (B52.03's shape) or revert the mover (P8). Never edit an expectation first.
- The partition reds, observed: "the smaller side won 0 of 100", "the attacker won 100 of 100", split rows outside the band. Re-run after B52.05's re-export before bisecting.

**WP-5. FORMS reading for R04.c5 (no build).** The aperture already prints formed / offered / attempted / executed per verb. R04.c5's realm line should quote all four for `fight`, `accept` and `capture`. A position that adds a context (B37.13) moves "formed"; the break today is "attempted".

**No work, reasoning recorded here only:**
- F5: undecided is a ruled outcome, and no shipped person wears heavy armour (kits: light 41, medium 5). Re-read when content gives someone plate.
- F6 `accepted=None`: deliberate; the season host ends the scene with the yielder alive.
- F8a: the seam refuses `actor == target` (`seam/wrappers/combat.py:448`); `fight` is attempted 0 times in computed play. If R04.c5's aperture ever shows a self-subject candidate, the existing `distinct:` column is the primitive.
- F8b, F8c: deliberate and unreachable.
- F1 derived order: not built. The PR's test already fights every shipped pair and fails on drift; `kit_of`'s output crosses into the engine, so it is a kept test under §0.1 pt 5. A load-time derivation would be new apparatus for one roster column.

### 3. Ladder verdicts

| decision | verdict | step |
|---|---|---|
| Derive the rank order? | No. Keep the hand rank and PR #682's test | 5 (edit, do not build); 4 (drafted content ships for correction, D-19) |
| Primary weapon across both sources? | No change | 3 (`kit_of`'s home: holdings, else residence); joins v15 §7 item 5's list |
| Rename `kill.refused`? | Yes | 4 (every sibling is `<verb>.refused`: `capture`, `tend`, `challenge`, `accept`, `march`); ED-IN-0288 (`kill` and `wound` are not verbs); CLAUDE.md §4 |
| Re-record the three fixtures? | Yes, additively, by T0 as closer | 1 (the v14 P15 hold is superseded by the amended P15, v15 §1.3 (b)); 3 (T0's falsifier) |
| Heavy stalemate | Nothing | 1 (ruled); 2 (no shipped plate) |
| Yield acceptance record | Nothing | 3 (`wrapper.py:592-594`) |
| Flee | Already answered | 1 (Jordan, 2026-12-14) |
| Self-fight | Nothing | 2 |
| `fight` never fires | R04.c5 owns it | 3 |

**One item survives, and it blocks nothing: the reach edge (F4).**
- What is measured: against an arming sword in light armour, 28 reach weapons win 77 to 100%; a weapon class outweighs about ten points of skill. 41 of 46 shipped persons wear light armour.
- Why the ladder does not close it: B18's admission rule (a kind is admitted if an armour answers it) settles the shipped content, not whether the unarmoured duel is meant to be decided by weapon. The 55 to 75% target lives in the quarantined audit corpus, which is not authority. `HANDOFF_PC.md` leaves it to "the PC lane".
- **Option A, keep.** A spear beats a sword unless the swordsman is armoured. Who owns mail and plate decides duels; skill decides between like weapons. Once R04.c5 makes fights fire, the two spear-holders beat nearly anyone in the realm.
- **Option B, re-tune to a band.** Weapon choice tilts a fight and skill can overturn it. It costs an engine-scale recalibration that moves every combat pin and the mass-battle contact table.
- Recommendation: A through S-R04's close, read again on B37.18's integrated reading. If recorded, it is one `needs_jordan` row from R04.c5's block (`ED-PC-0074`), written by the harmonising session.

### 4. Sonnet instruction blocks

**Known red before you start (do not chase; identical on `81e3897`):**
- `tests/valoria`: `test_combat_armour_reference.py` (2), `test_combat_heft_percussion_snapshot.py` (3), `test_combat_units_refactor.py` (1), `test_export_mb_contact.py` (3), `test_mass_battle_partition.py` (5).
- `engine/season/tests`: `test_season_shape.py` (3: the 72-row count, duplicate `H-943..H-946`, the alignment sweep); `test_cr27_lie.py` (7); one or two each in `test_cr37_deposition`, `test_cr81_realm_acquaintances`, `test_in10_record_operands`, `test_in12_arrest`, `test_in12_give_rung`, `test_in53_vacancy_need`, `test_odds_of`, `test_sc01_the_bar`, `test_scene_store`, `test_vb_d_orders`, `test_cp_t09_allegiance`, `test_sc_hearing_ballots`; every `shipped_pin` test when run without `-m "not shipped_pin"`.
- Tools: `tools/export_mb_contact.py --check`; `tools/ci_golden_modes_check.py` (three modes).
- Quirk: `tools/export_season_registries.py` writes on any flag but `--check`.

#### Block A: correct PR #682's text (tier: sonnet; census step: haiku)
- **Goal:** H-350 and the PR body state the shipped kits as `kit_of` returns them.
- **Read first:** `engine/season/queries/world_q.py` (`kit_of`, `_ranked_arms`); `engine/season/hole_register.yaml` row H-350; `engine/season/tests/test_cp_t03_03_kit.py` (`_holders`, `_felled_shares`).
- **Steps:**
  1. `git merge origin/main` into `claude/eager-cannon-uir9dk` (a merge, never a rebase). No conflict is expected.
  2. Census: for seeds 0, 1, 2, count `world_q.kit_of(w, pid)` over the non-cohort persons of `build_realm(seed)`. Expect `('dagger', None, 'light')` 39, `('arming', 'dagger', 'medium')` 4, `('spear', None, 'light')` 2, `('arming', 'spear', 'medium')` 1.
  3. In H-350's `hole:` replace "1 spear with an arming sword in medium" with "1 arming sword with a spear carried, in medium (`p_npc_089`: holdings before residence)". Add that the re-rank moves no shipped kit.
  4. In the second new test's docstring, say the stock is on one rung.
  5. Amend the PR body's first paragraph the same way.
- **Control:** `kit_of(_holders(("arms_spear","arms_sword"), ()), ACTOR)[:2] == ("spear", "arming")`.
- **Run only:** `python -m pytest engine/season/tests/test_cp_t03_03_kit.py -q`; `python -m engine.season.harness.register --check` (R0 stays 4 until T0).
- **Unchanged:** `rosters.yaml`, `kit_of`, every pin.
- **Stop if** the census differs from step 2, or the merge conflicts.
- **Commit:** `[bugfix] H-350 names the shipped kits as kit_of returns them`

#### Block B: rename the refusal kind (tier: sonnet; grep sweep: haiku; opus only if a stored hash fails)
- **Goal:** a refused `fight` emits `fight.refused`.
- **Read first:** `engine/season/verb_table.yaml:1012-1140`; `engine/season/loop/resolve.py:1776-1792`; `engine/season/tests/test_strife_execution.py:140-176`.
- **Before:** on `P.tiny_world()`, resolve `Act(id="k0", actor="p_low", verb="fight", payload={"subject": "p_absent"})` through `SeasonDriver.resolve`; record the event kinds and `w.content_hash()`. Run `build_realm(0)` for two seasons; record its hash and `sum(e.kind == "kill.refused" for e in w.log)`, which must be 0.
- **Steps:**
  1. Edit `verb_table.yaml:1138` to `["fight.refused"]`; correct the comment at `:1020`.
  2. `python tools/export_season_registries.py`, then `--check`.
  3. Replace the string in the four asserting test files and in the comments named in WP-2.
  4. `git grep -n 'kill\.refused' -- engine modules tools references tests` must return nothing. Leave `proposals/`, `research/` and `.audit/` alone.
- **After:** the hand-built act reads `fight.refused`; the realm hash is equal to before.
- **Run only:** the four test files, `test_cp_t03_03_kit.py`, and what `python tools/tests_for_diff.py` names. No full suite.
- **Unchanged:** `_eff_kill`'s name; `write_matrix.yaml`; any stored hash literal.
- **Stop if** the realm hash moves, any stored hash fails, or `kill.refused` occurs in a realm log. Report the file; do not re-record (closers only, v15 §1.4.2 (d)).
- **Commit:** `[bugfix] fight's refusal kind is fight.refused (ED-IN-0288)`. Body: hash before and after; "MOVER for hand-built logs carrying the kind; realm EQUAL at seed 0".

#### Block C: T0.04, the three fixtures (tier: sonnet; the key comparison: haiku)
- **Goal:** the three combat fixtures carry `unarmed` and nothing else moves.
- **Read first:** the three test files' headers; `armour_participation.py`; PR #650's body, HELD BACK 1.
- **Steps:**
  1. Record `git log -S"unarmed" --oneline -- modules/combat/weapons.py`.
  2. Copy the three JSON files aside.
  3. Regenerate each by its generator.
  4. Compare old with new: the key set gains `unarmed` only, and every other value is equal.
- **Run only:** the three test files, then `python -m pytest -m combat -q -n auto` once.
- **Stop if** any existing row differs, or a generator cannot be found. A hand-edit is not an option.
- **Commit:** `[fix] T0.04: unarmed joins three combat fixtures (ED-IN-0411)`. Body: the §7 evidence and the comparison's counts.

#### Block D: triage of the un-named reds (tier: sonnet per file; opus for the mover verdict; no commit)
- **Goal:** one line per red: test, first bad commit, mover, proposed disposition.
- **Steps:** `cat .git/shallow`; if present, `git fetch --unshallow`. Per file: `git log --oneline -5 -- <test>`, run the file at `81e3897`, bisect toward the test's last edit. For the partition file, re-run after B52.05's re-export first.
- **Stop:** report only. No fixture, expectation or code edit.

#### Block E: the FORMS reading (tier: haiku to run, sonnet to read)
- **Goal:** the four funnel counts for `fight`, `accept`, `capture`, `challenge` at seeds 0, 1, 2.
- **Command:** `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2` (about 150 s a seed).
- **A valid reading needs** the `CONTROL ... content_hash EQUAL` line and `challenge` with formed ≥ attempted ≥ executed > 0 in the same run. A count taken at build time, before any season, is not a reading.

### 5. Harmonisation notes

- **Shared files and keys:**
  - `hole_register.yaml`: H-263 (T0.03 deletes it; #682 edits it), H-350 (S-R04.c5.04).
  - `verb_table.yaml`: the `fight` row (R04.c5 only).
  - `rosters.yaml`: `arms_kinds`, `arms_at_build` (R04.c5; no other track names them).
  - `references/test_lane_caps.yaml`: append-only; keep both.
  - `engine/engine_params/season_registries.json`: take `main`'s and re-export.
  - `test_season_shape.py`: the 72-row count will collide with any sibling PR that adds or removes a verb row.
- **Merge order:** #682 with block A, before T0 trims the register (it is hash-equal: 0 of 344 kits move). Then T0 (with T0.04 and the wider lanes), S-R08's slate repair, then R04.c5 with block B as its first commit. If T0 lands first, drop #682's H-263 hunk and take T0's deletion.
- **Dedupe key for hole rows:** the `id`, then `(owner symbol, kind)`. Two premise PRs describing one gap under different ids keep the older id. New rows come only from the track's block (R04.c5: H-1321..1340).
- **S-R04.c5.04 shrinks.** B18.04 already ships seven kinds and four distinct kits; what remains is the content correction listed for Jordan.
- **Text to fold into v15, in its idiom:**

> **T0.04** | the three combat roster fixtures gain the `unarmed` record, by their generators; every other row byte-identical (the control) | `tests/valoria/r3_identity_golden.json`, `golden_heft_percussion_snapshot.json`, `combat_armour_reference.json` | PR #650 HELD BACK 1; §1.3 (b). **T0's lanes** add `combat`, `pc_season`, `fi_season`. **T0.05** | every red no item names is bisected to its mover, then its fixture repaired or its mover reverted (P8), never its expectation edited first | reading | PR #682's comments. **S-R04.c5.05** | `fight`'s refusal kind is `fight.refused`; lands first in R04.c5, before B37.13 or B28.07, while no realm log carries it (EQUAL on the realm; MOVER for hand-built logs) | `verb_table.yaml` row `fight` | ED-IN-0288. **c5's realm line** quotes formed / offered / attempted / executed for `fight`, `accept`, `capture`: at T0 the break is at attempted (6 / 6 / 0 / 0, seed 0). **§7 item 5** gains: the arms ranks and `arms_at_build` counts (B18.04; PR #682), and `kit_of`'s holdings-before-residence order.

### 6. Risks and what was not verified

- `454f262b2` and `73fd52c41` are not in this shallow clone. Which merge reddened the un-named tests is not established.
- The partition reds' cause is unknown. `[ASSUMPTION: downstream of the stale contact table or of B20 - basis: the test last passed at #657; not bisected]`
- `[ASSUMPTION: the amended P15 reaches module-scale roster fixtures - basis: v15 §1.3 (b) says "every stored literal", though its list names realm and field literals only]`. If Jordan reads it more narrowly, WP-3 returns to him as the existing handoff row.
- Realm hash-equality for WP-2 rests on seed 0 at 2 and 3 seasons, plus the brief's seeds 0 to 3. The thirteen `shipped_pin` tests' own seeds and horizons were not enumerated. Hand-built hash literals that carry the kind were not counted.
- The generators for `r3_identity_golden.json` and `golden_heft_percussion_snapshot.json` were not located.
- F4's and F5's figures are the brief's; only the spear and arming-sword direction was cross-read against `premise_combat.md` on `main`. The measured order was not tested at medium or heavy armour, so the single rank is known to hold at light armour only.
- `test_cr17_odds_weighting.py` (v15's one allowed red) was not run here.
- The planner did not open `architecture/meta/04_CODE_ARCHITECTURE.md`; the two rows cited for WP-2 are as `verb_table.yaml:1134-1137` quotes them.

---

## Since the plan was written (the saving session's record, 2026-12-15)

**PR #682 landed with blocks A, B and C** (merged by Jordan; merging ratified the re-rank, which was a held-back item).

- **A (`3a289ffb6`).** Census on seeds 0, 1, 2 over 46 non-cohort persons each matched the plan: 39 / 4 / 2 / 1. `H-350`'s text and the second kit test's docstring corrected; the PR body gained a correction paragraph. The planner's "0 of 344 kits move" claim was not re-run; only the shipped-kit census was.
- **B (`177079865`).** `kill.refused` is `fight.refused` in `verb_table.yaml`, `season_registries.json` re-derived, tests and comments follow. `build_realm(0)`, 2 seasons: `content_hash` `bdd3f78322d6184fb3c89bd56d50bb99` before and after, no refusal events. Five tests in `test_strife_execution.py` fail identically with the change stashed (`fight` does not form on the held party in those fixtures), so they cannot observe the rename.
- **C (`962e897e9`).** `unarmed` added to the three fixtures. The armour table by its own generator (`--update`; only `unarmed` added, no row changed). The other two have no generator: `unarmed`'s rows were computed with the calls the tests make, after the procedure reproduced five existing rows (arming, spear, rapier, dagger, bardiche) at 1e-9; additions only. This departed from block C's "stop if a generator cannot be found". The three test files pass; `-m combat` 501 passed.
- **E (aperture, 2 seasons, seeds 0 to 2; control `content_hash EQUAL` at each seed).** Pooled formed / offered / attempted / executed: `fight` 6 / 6 / 0 / 0 (formed 6, 0, 0 by seed); `accept` 4 / 4 / 0 / 0; `capture` 2 / 2 / 0 / 0; `challenge` 67 / 67 / 6 / 6.
- **D (bisect, report only; first-parent history of `origin/main`, then inside #672 and #677 by fetching their heads).**

| red | mover | evidence |
|---|---|---|
| `test_cr27_lie` (`tell` and `lie` not offered), `test_cr81_realm_acquaintances`, `test_cp_t09_allegiance`, `test_in12_give_rung`, `test_vb_d_orders` | #672, item B49.04 (`7c0108b31`) | last good `a61f8c18b` |
| `test_in10_record_operands` | #672, item B49.02 (`275715691`) | last good `b82c6ab35` |
| `test_cr37_deposition`, `test_odds_of` | #672, item B49.07 (`c8060340e`) | last good `0140c11b5` |
| `test_in53_vacancy_need[hazard]` | #672, item B49.08 (`701c32b81`) | last good `4d04a5151` |
| `test_scene_store` (2) | the merge of `main` into the #672 branch (`ab43f4037`) | good on the branch tip `eed96745b` and on `b1dce7415`; red once merged; an interaction |
| `test_in12_arrest`, `test_sc01_the_bar`, `test_sc_hearing_ballots`; `test_season_shape`: row count, alignment sweep, graded-by-contest | #677 (`81e389745`) | last good `c821e30e2`; `in12_arrest` fails on a `case` Record missing `terms`, `charge`, `arrangement` |
| `test_mass_battle_partition::test_shape_one_rank_loses_more_than_wins` | #659 (`9dd9455b7`) | passes at `78d864356` |
| the other four partition tests | #657 (`2846ea9dc`) | red at the commit that created the file |

  - `[CORRECTION: §6 and WP-4's partition note]` Four of the five partition reds were already red at #657 itself; only one is a later mover.
  - `[ASSUMPTION]` The five other `test_cr27_lie` reds share B49.04's mover (same symptom; not bisected one by one).
  - `[GAP]` Whether the B49 items moved these tests on purpose was not read. The partition tests' relation to the stale contact table (B52.05) is untested.
  - `[UNVERIFIED]` The bisect assumes each red is monotone through history.
- **Not bisected.** Nine reds in CI's Season Loop Tests (rest1), identical on `main` and on the PR head: `test_cp_t03_08` (1), `test_cr17_odds_weighting` (3), `test_cr28_propositions_heard` (1), `test_sc_hearing_sitting` (2), `test_u7_own` (2). Block D never covered them.
- **Still open for the harmonisation session.** F4 (the reach edge, as one `needs_jordan` row if recorded); WP-4 as T0.05; T0's lanes `combat`, `pc_season`, `fi_season`; the `H-263` hunk if T0.03 trims first.
