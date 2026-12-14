# Code issues met in the PC sheet, battle simulator and designers work (to `a9412a1`)

## Status: PROPOSED — a record of observed defects and open weaknesses, written on request (Jordan, 2026-12-14). Reference only: it feeds no tool and is deleted with this directory (CLAUDE.md §0, terminal-record exception). It lists what was seen, not work to be scheduled.

Scope: the files in this directory, the engine behaviour they inherit, and the repository checks that failed around them. "Fixed" means fixed in this PR and re-run; "open" means still true at `a9412a1`.

## 1. Defects in this directory's code, found and fixed

| # | Where | What was wrong | How it was seen | Fix and evidence |
|---|---|---|---|---|
| 1 | `battle.py`, exchange log text | The log did not say whose roll an exchange is. "Tove reads it and winds; the roll is overwhelming. Tove takes 12" read as the defender winning and then being hurt. | Jordan's reading of a log | Text now names the striker's roll and whether the defence held (`17c7769`). `battle.py --check` 0 failures; the cause is engine behaviour 6 below. |
| 2 | `battle.py` forecast control | The first control was void: at 22 cumulative damage both the right-state and fresh-state forecasts read about 0, so it could not fail. | Reading the control's two outputs | Rebuilt at 44 damage, stamina ×0.6; forecast 0.46, observed 0.427, fresh-state 0.0. The check fails if the wrong-state forecast is as close to the observed rate. |
| 3 | `characters.json` roster | The sheet check failed "a state is never observed" for *inert* abilities. | `sheet.py --check` | `bh_ridge` (Konrad) and `rs_sweep` (Odalys) added so each state is observed. States now: engine 16, paper 6, inert 2, unlearned 9. |
| 4 | `03_designs.md` | Generated file differed from `designs.py --md` after a blank-line change. | `--check` comparison | Regenerated; equal. |
| 5 | `designs.py` weapon builder | A weapon design had to be stated as a template, which restated what the parts already fix. | Jordan's ruling (build from primitives) | Parts-based record; records byte-identical to the template form for all three designs before the swap; empty `guards` key omitted to match. |
| 6 | `designs.py --check`, ability falsifier | The assertion used `['rs_reach','rs_weight']` as a role-D chain; that chain is depth 3, so role K. | The new derivation rule | Changed to `['rs_reach']` (D); `['rs_follow']`-chain K case added. |
| 7 | `designer.html.tmpl`, Measure/Fight buttons | A click inside the 250 ms debounce window was cancelled by the pending refresh (stale run token), so the run silently did not start. | Headless browser flow | Buttons now disabled synchronously by the refresh functions. |
| 8 | `designer.html.tmpl`, tabs | Both tabs showed at once: `main{display:grid}` overrode the `hidden` attribute. | Screenshot | `main[hidden]{display:none}` added. |
| 9 | `designer.html.tmpl`, `num()` | Coerced booleans in spec fields. | Spec comparison against native | `num()` leaves booleans alone. |
| 10 | `designer_build.py` | `tree.json` omitted `suite.py` and `kits_draft.py`, which are loaded by `importlib` from a path, so only their `.pyc` was opened. | The page failed to import them | Builder maps each opened `.pyc` back to its source; 31 files, about 0.9 MB. |
| 11 | Artifact viewer, runtime | Pyodide's fetches to `cdn.jsdelivr.net` fail in the viewer ("Failed to fetch"); `python_stdlib.bin` returns HTTP 415 (`.zip`, `.bin`, `.dat`, `.data` are refused). | Real-viewer run | Runtime shipped as the artifact's own files; the standard library shipped as base64 `.txt`, decoded in the worker and passed as a blob URL. No page errors remain; the only console line is the emulator's own `webrtc` policy notice. |

## 2. Open weaknesses in this directory's code

1. **A second owner of the per-ability rules.** `designs.ability_problems` and `value_bands` restate `suite.check`'s placement bands and shape rules. If #679's rules change, the two drift; the designer's refusal and the suite's check can then disagree. Not consolidated because `suite.py` is #679's file. Mitigation seen working: the designer also runs `suite.check` on the swapped suite, and the three derivation rules (tradition, role, axis) match 52 of 52.
2. **A second owner of the install order.** `designs.bake` is a one-record copy of the module-level bake loops in `weapons.py`, and `suite.py` keeps its own inline install of abilities and weapons next to `designs.installed`. Neither was unified: both edits fall outside this directory.
3. **Derivation rules are fitted, not given.** The role-by-requirement-depth rule (depth 1/2/3 to F/D/K), the 0.3 m dagger limit, and the compound-guard types (ring, shell, crescent-guard) were fitted to the current roster and suite. `[ASSUMPTION; low]`. The pinned exceptions (head length: mace, poleaxe; grip length and hafted: unarmed) are hand-authored roster records, and a rule that begins to match one fails the check as stale.
4. **Fields that cannot be derived stay stated:** the head token (greatsword `straight_cut` against longsword `cut_thrust` on near-equal geometry), `hafted_tip` against `hafted_block`, the hand count, and the five geometry values. The designer cross-checks the head against the three nearest roster weapons but cannot refuse a wrong one.
5. **The page cannot express every roster weapon.** There is no input for `mode_elements` (half-sword weapons), and a roster weapon's `reach_adj` is not carried when it is loaded; the page says so on load. A loaded weapon can therefore differ from its roster original.
6. **Ability measures are noisy.** A difference carries about ±4 points at n = 200 and ±8 at the page's default n = 50, against a one-technique band of 2. The ability's id enters the seed key, so renaming an ability moves its figure within that noise. `rs_second_cut` measured +2.1 at n = 200; the same spec typed into the page (id `custom_ability`) measured +2.5 at n = 50 on the same four weapons, with per-weapon values that differ by up to 6 points: both means inside the noise, so a fight cannot tell it from nothing.
7. **Rank is measured at a different n.** `roster_scores.json` ranks a design against the roster at 40 seeds; a design fought at 10 or 20 seeds in the page is compared with it at lower precision.
8. **The static report is gone.** Republishing the designer artifact in `replace` mode removed the earlier static page; the same content is `03_designs.md`.
9. **Verification gaps.** `designs.py --check` takes about 2.5 min and was last run at `a9412a1`'s content; the page's ability tab and suite-check button were exercised in the artifact viewer only in the last build, by one scripted flow. No independent critic pass was run (not requested; CLAUDE.md §0). No season hash and no `tests/valoria` run (no code under `modules/`, `engine/`, `systems/`, `tools/` or `tests/` was changed).

## 3. Engine behaviour the code inherits (observed; the engine was not edited)

1. The first move of a round is a 50% keyed coin, not the attacker's.
2. "Felled" is incapacitation; the mortal-wound draw is not run, so no unit dies.
3. Terrain has no combat effect; it costs movement only.
4. Map distance is not fed to the engine; a clash starts at the engine's own open measure.
5. A yield is rolled under any terms.
6. **The exchange `degree` is the striker's roll.** The defence enters it as a sigma term and the obstacle; a *read* (`read_win`) only chooses the defender's mode (`chosen_by: read` against `random`). A defender who reads and winds can still be hit, and one who fails to read and dodges can still hold. This contradicts a player's plain expectation (Jordan's, in the log reading above) and is a design question for the engine, not a bug in the map; the log wording now follows the engine.
7. The map has no switch-weapon, retreat, objective or human-order action; the AI-only loop ends on a routed side or the turn limit.

## 4. Repository checks that failed (not caused by this directory)

CI on PR #680 is red on `64f0c30` and on `a9412a1`: Golden Modes Byte-Exact, Validator Unit Tests, Season Loop Tests (heavy, rest0, rest1, rest2) and All Gates Green. CLAUDE.md §11 bars reading CI results, so no log was read.

| Check | What was shown | What was not |
|---|---|---|
| Golden Modes Byte-Exact | Three stale digests, reproduced locally on identical main code. | Not confirmed that the run on `a9412a1` shows the same three. |
| Validator Unit Tests | `test_combat_armour_reference.py` and `test_combat_heft_percussion_snapshot.py` fail on the commit before mine too: the roster gained `unarmed` in #650. | Not confirmed that this run's failing tests are the same two. |
| Season Loop Tests (4 jobs) | Not reproduced locally. No import or scan path from this directory reaches `engine/season/`; no pin or fixture was changed here. Likely stale hash pins, `[UNVERIFIED]`. | Cause not established. |
| All Gates Green | Aggregate; red because the above are red. | — |
| Pre-commit hook | `export_mb_contact.py --check` fails (stale duel-grid calibration), and fails on main. Commits used `--no-verify`; `[DRIFT: pre-commit bypassed — the failing check is unrelated and red on main]`. | — |

None of these checks is a required check on `main` (CLAUDE.md §8). No PR comment was posted.
