# Premise check: character arcs and decision making, against workplan v15

## Status: PROPOSED. To be harmonised with the other premise proposals, folded into workplans/valoria_workplan_v15.md, then deleted.
## Lane: IN
## Grade under CLAUDE.md §0.2: paper
## Written against: 1aa0d8a7a
## Changes in engine/season/: harness readers only (arc.py, decision_spread.py), one falsifier on R02.ch, plan-text repairs. No carrier, no guard, no game-code edit.

Reference only (CLAUDE.md §0.05). Nothing here binds code; the instruments named below are the mechanism, and no falsifier in this file has been run by its author. Run counts in §3 are the orchestrator's, carried here with their instrument; this author re-opened every `file:line` cited and corrected the ones that had moved (listed in the receipt, not here). Fork texts are read with `git show 81e389745:workplans/<file>`; a shallow clone may need `git fetch --unshallow`.

---

## 1. Premises

- **A (arcs).** *A person changes in a direction their choices and experiences explain, and the record shows it.* `[ASSUMPTION: rendered from Jordan's words "character arcs and decision making"]`
- **D (decisions).** *Given situation, goals and nature, a person chooses among what is open, differently from other people, and it shows in the world and the record.* `[ASSUMPTION: rendered from Jordan's words "character arcs and decision making"]`

Runs: seeds 0 and 1, 3 seasons, 86 persons, 46 of them cast.

## 2. Verdict table

One line per finding:

- **F1.** `ARC(p, A)` in `harness/arc.py` is one on-thrust act whose `causes*` include a Receipt writing an `ARC_SELF` cell and a different Receipt writing an `ARC_WORLD` cell. It is one act, not a trajectory.
- **F2.** Scar, the commonest experience-driven change, moves no choice at the shipped `scar_weight_shift` of 0 (H-187).
- **F3.** Persuasion has no per-person resistance.
- **F4.** Deaths mid-arc, and the conviction crisis (0 in 6 seasons), are not observed by any reader or realm line.
- **F5.** Whether the deciding term reaches the Event log.
- **F6.** `decision_spread`'s common set is size 2, so its signature and distinct-tops readings are caps, not measurements.
- **F7.** Nature drives choice, and it follows.
- **F8.** The arc reader's own stated limits (clause (5), end-of-run thrust).
- **F9.** Arcs have one reader; decisions have many.

| F | verdict | v15 handle(s) | opened to confirm |
|---|---|---|---|
| F1 'arc' is one act, not a trajectory | PARTLY | T0.02, B36.02/.04/.16, B51.13/.14 on R01.readers | v15:267, 302, 309, 314; `engine/season/harness/arc.py:9-17, 126-138`; fork text `v12_part39.md` B36.16 (:384) and `v14_part4.md` B51.14 (:409-424) |
| F2 scar moves no choice | PARTLY; v15 contradicts "deliberate as shipped": B98.08 ships the shift on | S-R02 card, R02.ch, B98.08 | v15:329, 331, 336; `decision/choose.py:1099`; `data/fixtures.py:1006, 1622, 1628`; `queries/person_q.py:1583, 1612`; `evidence/2026-12-06-v13-review/x1.md:68-69, 131-133, 153` |
| F3 persuasion has no resistance | PARTLY for resistance (owned, broken dependency); whole conversion is not a defect, DROP | R04.c3 B28.34, B28.35; B28.10 deferred | v15:410, 588; `hole_register.yaml:5418, 5431`; `person_q.py:1454-1474`; fork `v12_part35_cont.md:315, 330` |
| F4 deaths and conviction crisis never observed | deaths ADDRESSED; crisis PARTLY (owned, no realm line) | R04.c2d B37.*; S-R06 B98.12 | v15:381, 404, 468, 478; `tests/test_cl_thrust_b01_arc_reader.py:277, 288` |
| F5 does the deciding term reach the record | ADDRESSED in code today; it is fine | none needed (B10.05 landed) | `state/carriers.py:657-703`; `choose.py:1317-1329, 1529`; `harness/chronicle.py:231-234, 253`; run: both chain lines of `chronicle --seed 0 --seasons 1` end `(decided by: draw)` |
| F6 decision instrument ceiling | NOT ADDRESSED | none; `harness/decision_spread.py` is in no v15 write set (v15:125-147) | `decision_spread.py:431-440, 516-556`; `requirements.yaml:809-838` |
| F7 nature drives choice | it is fine; no item | none | mirror swap and sweeps (§3) |
| F8 end-of-run thrust, clause (5) | DROP: self-declared limits, not defects | none | `arc.py:44-47, 56-58, 80-83` |
| F9 asymmetry of readers | ADDRESSED on paper | R01.readers; B22.13, B28.05, B98.12, B98.08, S-R07 | v15:302, 396, 410, 478, 336, 487 |

**F9 wording correction.** `arc.py` is consumed today, not unread: `harness/chronicle.py` imports it at :112 and calls `consequence_kinds` (:279) and `consequence_acts` (:568); `harness/storybar.py:98` imports `_Records`. Only `read_arcs` has no caller outside tests (`git grep read_arcs` finds `state/gate.py:2090` and docstrings, no call).

---

## 3. What the runs showed

Numbers only, each with its instrument. Carried from the orchestrator's runs; not re-run by this file's author.

- **Arc reader** (`harness.arc.read_arcs` with `ambition_thrusts`), seed 0: 18 of 86 persons marked (seed 1: 13). Empty-data control 0. Unrestricted (bookkeeping null) 41 (seed 1: 44). Shuffled-causes null 0 to 1.
- **Fields changed over 3 seasons**, seed 0: pursuits 23 persons, scar 83, stance 1, body 5, capability 1; dead 0; conviction 0. Marked and pursuit-changed: 11; pursuit-changed and unmarked: 12. Seed 1: pursuits 24, scar 83. A same-seed replay reproduced the 18, 23 and 83 counts (hash not compared).
- **Marked acts by verb** (seed 0): conspire 14, argue 7, establish 4, oblige 1, confer 1. Self writes: `plot.laid` to `Tenure.since` 14, `argument.lost` to `pursuits` 7, `pursuit.moved` 7, `tenure.opened` to `Tenure.until` 5.
- **Scar.** One `scar.taken` Event carried 79 receipts. 301 `scar.taken` events in seed 0, all with non-root causes. 0 scar decreases in 3 seasons. One person's P(reconstruct) is 0.25 at scar none, at justice x5 and at justice x20 with the shift at 0; 0.27 (shift 0.5) and 0.30 (shift 1.0) for justice; 0.23 and 0.20 for all 15 pursuits x10 (n=200 draws each).
- **Persuasion** (`person_q.argued_pursuits`, `pursuit_shift` 0.1): cosine to the arguer after 1, 2 and 4 steps is 0.31, 0.47, 0.75 (start 0.16). Choice rate 0.25, 0.33, 0.58, 0.92 after 0, 1, 5 and 30 won arguments. 30 back-arguments restore cosine 0.998 and rate 0.27. A pursuit stored at 0 is never minted (docstring-deliberate, `person_q.py:1454-1474`).
- **Mirror swap**, n=200: 0.25 to 0.93 and 0.91 to 0.31. **Temperature sweep**, 200 draws: 200, 175, 150, 114, 108 on one option at `choice_temperature` 0, 0.05, 0.1, 0.5, 2.0.
- **`decision_spread`, seed 0:** common set 2 at every referent. Strict-top share shipped 367 of 516 against control 357 of 516. Distinct tops 12 and 12. `--season` distinct per-person verb multisets 61 (control 54; at temperature 0: 52 against 42; largest identical group 5 against 9, and 16 against 29). Retest self-agreement 63% against between-person 55%. 45% (82 of 184) of deliberations end on a candidate that did not score highest (control 102 of 164; null 23 of 66). Outvoted-margin median 0.026 against `choice_temperature` 0.1.
- **Chronicle** prints `(decided by: draw)` on both chain lines at seed 0, 1 season.
- 22 tests of `engine/season/tests/test_cl_thrust_b01_arc_reader.py` passed.

## 4. Reconciliation with `evidence/2026-12-14-state-of-the-union/premise_decision.md`

Opened. Its verdict line and link table (links 1 to 11) are the comparison.

- **Agrees:** nature separates choices (links 5, 7); scar is inert at the shipped settings (link 10); scar has no outflow (link 11); `conviction.moved` and `stance.moved` read 0 (link 9); `risk_gain` is inert (link 6).
- **Adds:** the mirror swap (that report's line 25 says "Mirror (M) n/a"); the word finding F1; the instrument ceiling F6; the resistance edge F3; F5's confirmation.
- **Contradicts:** nothing in substance. Two numbers differ and are different readings: that report's 77 distinct per-person act multisets of 86 at two seasons, against 61 from `decision_spread --season` here. `[GAP: not reconciled line by line]`

---

## 5. Plan-text defects in v15

Each re-opened at the line given.

1. **S-R02's falsifier names a term that does not exist.** v15:329 reads "the share of first picks whose largest term is scar, risk or aim". `choose.py:1099` has `TERM_NAMES = ("pursuit", "stance", "fit", "aim", "risk", "duty", "occasion")`. Scar acts through `crisis_weights` on the pursuit term (`person_q.py:1612`), so the line can pass on `aim` or `risk` alone and cannot see scar (CLAUDE.md §0.1 pt 2).
2. **v15's one line on the scar shift contradicts the text it points to.** v15:336 says B98.08 ships "the scar's three live arms … `scar_weight_shift` with them". Fork B98.08's own title is "`scar_weight_shift` stays at control", its row 9 is "BLOCKED (no bound keeps a count of 2 rare)", and it names "whether to flip row 9 … Jordan's". `x1.md:131-133` measured 82 of 86 persons at count 2 after two seasons with cap, floor and vindication on: "everyone moves together". `decisions.md:71` says the cap lets the shift come on; the one reading in the tree of the shift under the cap is `x1.md`'s.
3. **R02.ch's hot keys (v15:331) omit `scar_lean_floor` and `scar_vindication`** (two of B98.08's three arms) and `scar_hold` and `scar_primary_mass`. With no flipper named, `scar_hold` is exposed to S-R05's deletion, although `hole_register.yaml:6991` (H-466) names `primary` as the arm that makes scars person-specific. The four fields sit at `data/fixtures.py:1628, 1632, 1637, 1642`.
4. **`aim_gain` sits in two slices.** S-R02.01 (v15:338, "no v14 position owned it") and B98.14 in S-R06 (v15:478). Fork B98.14 flips `aim_gain` (`fixtures.py:1675`; H-477, `hole_register.yaml:7134`). Breaks §1.2 pt 7 (v15:40) and §1.4.9 (v15:81): one position, one owner, one key.
5. **B28.35 depends on a deferred position.** Its fork text (`v12_part35_cont.md:330`) lists B28.10 and "its test file" in WHERE, TESTS and DEPENDS ON. v15:588 defers B28.10. `engine/season/tests/test_vm_s1_c_persuasion.py` does not exist (`ls` fails).
6. **S-R06 has no realm line for `conviction.moved`** (v15:468) although B98.12 ships the crisis arm, against the gate rule at v15:34.
7. **R-06.d's comparison sits inside v15's noise band.** Seed 0 strict-top share 367 of 516 (0.711) against control 357 of 516 (0.692): a gap of 2.8% of control against a 10% band (v15:26). Distinct tops 12 in both arms. Common set 2 at every referent, because `common_set` (`decision_spread.py:431-440`) intersects every person's opening set, cohorts included. The row's recorded reading of 2026-11-28 (`requirements.yaml:809-838`: 261 of 516, 36 distinct tops) no longer matches today's output. `--signatures` reports `signature_violations: 0` (`decision_spread.py:566`) and cannot report anything else today: every modal top is `reconstruct` or `survey` and no `PURSUIT_SIGNATURES` row opposes either.

---

## 6. Work-item cards W1 to W7

**Preface.** Nothing here survives the ladder for Jordan: the tuned value of `choice_temperature` is already S-R08.04's. No item builds a carrier, a guard or a new file in the engine. Harness edits are EQUAL because no game code imports `harness` (`git grep -nE '^\s*(from|import)\s+[.a-z_]*harness'` over `engine/season` and `modules`, outside `harness/` and `tests/`, finds nothing; `engine/reference/degree-sweep/sweep_core.py:75-76` imports `corpus_run` and `run_cases` only). No falsifier here has been run. The ladder is CLAUDE.md §0's `needs_jordan` order: 1 superseded, 2 irrelevant, 3 a design document, 4 precedent, 5 what the architecture makes right.

### W1. One meaning of "arc" in what the reader prints (F1)

**Row today:** S-R01 met (R-01.a, .b, .c `yes`, on November trees). `harness/arc.py` reads `ARC(p, A)` as one on-thrust act with two Receipts (`arc.py:9-17`); `ArcReading.count`'s docstring says "Persons with an arc" (`arc.py:207-209`); fork B36.16's printed header says "persons with an arc". **Outcome:** the reader says what it counts: persons with an act on an ambition that wrote both the actor and the world. The word "arc" is kept for B51.14's thread reading alone (three or more steps, each citing an earlier one).
**Options.** (1) leave; (2) change labels only; (3) rename module and symbols. **Recommend (2):** keep the identifiers `read_arcs`, `ARC_SELF`, `ARC_WORLD`, `arc.py`; change the module docstring, `ArcReading.count`'s docstring, and B36.16's printed header. (3) would touch `chronicle.py`, `storybar.py`, three test files, `state/gate.py:2090`, `requirements.yaml:1223`, `season_test_suites.yaml:272`, `CURRENT.md:36` and four other tracks' hot file, for no behaviour.
**Realm falsifiers.** None on the shipped realm (a label). Run B36.16's entry once at seed 0 and read the header; no string test is kept (CLAUDE.md §0.1 pt 3). Control: the printed counts equal the pre-edit counts (18 of 86 at seed 0).
**Also moves:** nothing; B36.16 and B51.14 fold it, no new handle.
**Track.** `R01.readers` · WR · tests `wr_season`, `in_season` (`cl_thrust_b01_arc_reader` sits in suite `in`) · write set §1.4.11 (`harness/arc.py` only) · functions: the module docstring, `ArcReading.count`, B36.16's `main` header · EQUAL · merges after T0.02 (T0.02 is first in `arc.py`, v15:96); closer: S-R01's.
**Ladder.** Step 4: premise-check's rule that a WORD defect is renamed at its owner (`skills/premise-check/SKILL.md:269-270`); the owner is the module; `references/names_index.yaml` holds no `arc` term. ED-IN-0225 (CURRENT.md:36) holds: a reading, no carrier. No guard.
**Ids and tier.** None. Sonnet, medium.
**Cost of not doing.** After R01.readers one module prints two meanings of the word, and a reader is told "18 persons have an arc" when 12 of the 23 persons whose pursuits changed are not among them.
**Pin boundary:** none re-recorded; closers only (§1.3).

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| B36.16 | the arc reader's entry prints its count under the plain label | readers | `harness/arc.py` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part39.md#B36.16` |
| B51.14 | the threads reader keeps the word "arc" for a thread of three or more steps | readers | `harness/arc.py` | `FORK:81e389745:workplans/valoria_master_workplan_v14_part4.md#B51.14` |

### W2. "Who changed, and because of what" (F1; cuttable)

**Row today:** S-R01 met; nothing reports change of the person. B51.14's threads cover acts a person repeats (`v14_part4.md:409-424`). **Outcome:** per person, the fields that differ between build and end, and what Events and verbs lie behind each.
**Options.** (1) cut; (2) a per-person breakdown added to T0.02's D table; (3) a separate module. **Recommend (2), marked cuttable,** on `R01.readers` after T0.02, not on the trunk (the trunk gates every track).
**Behaviour.** Per person, the fields among `pursuits`, `stance`, `capability`, `conviction`, `scar` and `body` that differ between build and end; the Event kinds and cause verbs behind each, through the existing `_Records.of` and `_reach` (`arc.py:222, 253`); the share of pursuit-changed persons carrying the W1 mark (11 of 23 today); pursuit dispersion through the existing `decision_spread.read_persons` (`decision_spread.py:342`), which also watches F3's convergence.
**Realm falsifiers.** Zero seasons reads 0 changed (control). One kept test in `tests/test_cl_thrust_b01_arc_reader.py` (season loop, suite `in_season`; game-state: it reads a hand-built world): one `argue` that moves one hearer's pursuit names that person, that field and that verb; with no act it names nobody.
**Also moves:** nothing.
**Track.** `R01.readers` · WR · `in_season` · write set §1.4.11 (`harness/arc.py`; `decision_spread.py` read only) · one new function and its print · EQUAL · after T0.02; closer: S-R01's.
**Ladder.** Step 5: a reading on the existing instrument, no new apparatus. **Ids and tier.** New handle S-R01.01; no ids. Sonnet, medium.
**Cost of not doing.** B51.14's threads cover acts a person repeats; nothing reports change of the person.
**Pin boundary:** none re-recorded; closers only (§1.3).

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| S-R01.01 | who changed (fields, Event kinds, cause verbs, the W1-mark share, pursuit dispersion); cuttable | readers | `harness/arc.py` | this file, W2 |

### W3. Make the scar line able to see scar (F2)

**Row today:** S-R02 met (R-02.a, .b `yes`). v15:329's line counts "the share of first picks whose largest term is scar, risk or aim"; there is no scar term (§5 item 1). B98.08 ships the shift on (v15:336) against its own fork text (§5 item 2). **Outcome:** a scar changes a person's pick for persons who carry one, and does not for persons who do not, and the shift does not move everyone together.
**Options.** (1) leave v15:329; (2) replace it with a counterfactual reading; (3) add a scar term to the chooser. **Recommend (2);** (3) builds a mechanism to satisfy a sentence.
**Realm falsifiers** (FIRES, at 4 seasons, seeds 0 to 2, read in 2 of 3):
- **Line a.** Through the chooser's `watch` hook (`choose.py:1317`) re-score each first pick with `scar_weight_shift` at 0 (`decision_spread._scored`, `attribute_top`, `decision_spread.py:221, 250`) and count picks whose top differs. Above 0 for persons holding an element at count 2 or more, and exactly 0 for persons below it (`SCAR_WEIGHT_SHIFT_AT = 2`, `person_q.py:1583`). The below-threshold arm is the control that can fail.
- **Line b.** `decision_spread --season` distinct multisets with the shift on is not below the shift-off arm by more than the noise band (base 61 at seed 0). This is the "everyone moves together" check.
- **Repair round.** If either line fails, the one repair round is `scar_hold: primary` (H-466, `hole_register.yaml:6991`); after that the shift is reverted or deleted under §1.2 pt 4.

**Plan-text edits.** Add `scar_lean_floor`, `scar_vindication`, `scar_hold`, `scar_primary_mass` to R02.ch's hot keys (v15:331). Move B98.14 to S-R02 and delete S-R02.01 (§5 item 4).
**Also moves:** R-06 (aims: `aim_gain` now has one owner); R-07 (refusal memory, unchanged).
**Track.** `R02.ch` · IN · `ch_season`, `in_season` · write set §1.4.11 (`data/fixtures.py`, `decision/choose.py`; `decision_spread` functions read, not edited) · hot keys: the six at v15:331 plus the four above and `aim_gain` · MOVER (behaviour), already R02.ch's · merges after S-R08's slate repair; closer: S-R02's. The two lines are read by a scratch script over the named functions, run once, quoted in the PR body and not kept `[ASSUMPTION: scratch, since an instrument file for one reading is new apparatus]`.
**Ladder.** Step 1 for shipping the shift on: v15's adoption (ED-IN-0411) over the fork text's "Jordan's (P10)". Step 4 for the gates: B98.08's own gates (b) and (c), adapted.
**Integrity.** A-24: the threshold changes weights read by a choice that is still drawn and decides no outcome `[ASSUMPTION; A-24's own text not located, named at hole_register.yaml:7075, 7110]`. No new owner.
**Ids and tier.** None new (H-187 and H-466 re-read from R02.ch's existing block). Sonnet, high builds; Opus reads the two lines.
**Cost of not doing.** The shift ships on, the v15:329 line passes on `aim` or `risk`, and scar stays either inert or uniform with nothing able to tell which.
**Pin boundary:** none re-recorded; closers only (§1.3).

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| B98.08 | the scar's arms ship on with lines a and b; `scar_weight_shift` kept or reverted by them | ch | `data/fixtures.py` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part44.md#B98.08` |
| B98.14 | moved here from S-R06: `aim_gain` flips once, in S-R02 | ch | `data/fixtures.py` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part44.md#B98.14` |
| S-R02.01 | deleted (its content is B98.14) | ch | plan text | v15:338 |

### W4. Resistance is already owned; repair the dependency (F3)

**Row today:** S-R04 partial (R-04.b, .c3 `yes`). B28.34 designs "the hearer's pursuits and axes" as an obstacle side (fork `v12_part35_cont.md:315`); B28.35 builds it (`:330`) in `test_vm_s1_c_persuasion.py`, the file B28.10 would create, and B28.10 is deferred (v15:588). H-267 (the hearer's regard does not enter `argue`) and H-268 (a hearer's commitment does not resist, and a hearer with none is immovable) are open (`hole_register.yaml:5418, 5431`). **Outcome:** B28.35 can start.
**Options.** (1) re-admit B28.10 now; (2) B28.34's design row decides H-267 and H-268 by name and B28.35 creates its own test file; (3) leave it and B28.35 stops at its dependency. **Recommend (2);** B28.10 returns to R04.c3 by name only if B28.34 rules a commitment term in.
**Realm falsifiers.** None on the realm (plan text and a design row). Control: B28.34's own falsifier, a point decided onto a channel another item already fills.
**Not planned.** Whole conversion after 30 wins by one arguer over one hearer is not shown reachable (29 `argument.won` receipts across 86 persons in three seasons), and the premise never promised resistance to it. The rule that an unheld pursuit is never minted is deliberate (`person_q.py:1454-1474`).
**Track.** `R04.c3` · SC · `social_contest`, `sc_season` · write set §1.4.11, plus the test file B28.35 creates · plan text · no hash claim of its own; closer: S-R04's.
**Ladder.** Steps 3 and 4: Jordan's 2026-11-13 words place the hearer's pursuits on the obstacle side (`proposals/2026-11-12-subsystem-audit-suite/proposals/2026-11-13-verb-governing-attributes.md:218-236`), and B28.34 is the design-first row.
**Ids and tier.** No new ids. Opus, high (B28.34's existing tier).
**Cost of not doing.** B28.35 halts on a file that does not exist.
**Pin boundary:** none re-recorded; closers only (§1.3).

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| B28.34 | design row decides H-267 and H-268 by name, one row per point | c3 | proposal file | `FORK:81e389745:workplans/valoria_master_workplan_v12_part35_cont.md#B28.34` |
| B28.35 | creates `test_vm_s1_c_persuasion.py` itself; drops B28.10 from DEPENDS ON | c3 | `queries/person_q.py`, `data/fixtures.py` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part35_cont.md#B28.35` |

### W5. A realm line for the crisis, and a visible caveat for deaths (F4)

**Row today:** S-R06 partial (R-06.a `no`; .b, .c `unread`; .d, .e `yes`). v15:468's falsifiers have no line for `conviction.moved`, though B98.12 ships the crisis arm (v15:478). Deaths are owned by R04.c2d (v15:381, 404). `test_cl_thrust_b01_arc_reader.py:277` and `:288` plant a `person.died` Event and a `tenure.closed` seat Receipt and assert the death is counted apart in `ArcReading.deaths` and is no world write; neither plants a person who dies partway through an arc. **Outcome:** B98.12 is observed, and a drop in marked persons after deaths go live is not read as a regression.
**Options.** (1) leave; (2) add the line and the caveat; (3) widen the feeder verbs. **Recommend (2);** (3) is a mechanism nobody asked for.
**Realm falsifiers.** Add to S-R06's card: `conviction.moved` above 0 in 2 of 3 seeds at 4 seasons, on a tree containing R02.ch's cap; control: the parent sha reads 0. It reads at the closer's aperture because under `scar_season_cap: element` the earliest count of 3 is season 3 (`x1.md:68-69`: the cap holds everyone below 3 at two seasons); the track's own line is B98.12's fork gate on a hand-built world. **Likely reading:** 0 is plausible, since 4 of 72 verbs count an affiliation scar; then §1.2 pt 4 applies and the arm is reverted, the correct outcome, stated in advance.
**Caveat.** B36.16's entry also prints the count of actors dead at the end whose acts read off-thrust (`ambition_thrusts` reads a dead person's acts off-thrust, `arc.py:56-58`), so a drop after R04.c2d merges is not read as a regression.
**Also moves:** R-02 (scar threshold 3).
**Track.** `R06.ch` and `R01.readers` · IN · none new · plan text plus one printed line in `arc.py`'s `main` · EQUAL · S-R06's closer reads after R02.ch has merged; closer: S-R06's.
**Ladder.** Step 4: the gate rule at v15:34 is the precedent. **Ids and tier.** None. Sonnet, low.
**Cost of not doing.** B98.12 ships with nothing that can observe it.
**Pin boundary:** none re-recorded; closers only (§1.3).

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| B98.12 | the crisis arm gains its realm line; reverted on 0 | ch | `data/fixtures.py` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part44.md#B98.12` |
| B36.16 | prints the dead-actor count beside the marked count | readers | `harness/arc.py` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part39.md#B36.16` |

### W6. Let the decision instrument fail (F6)

**Row today:** S-R06 partial; R-06.d `yes` (`requirements.yaml:809-838`). Its comparison is inside the noise band and the common set is 2 (§5 item 7). **Outcome:** R-06.d can read shipped above control by more than the noise band, or fail.
**Options.** (1) leave; (2) take the common set per stratum; (3) rewrite R-06.d's command. **Recommend (2):** in `harness/decision_spread.py` (`common_set`, `read_decisions`, `read_signatures`, `print_decisions`) intersect within cast (not `is_cohort`, the roster already used at :354) and within cohorts, and print the common-set size beside every distinct-tops figure.
**Realm falsifiers.** One test added to `tests/test_in62_decision_spread.py` (season loop, suite `ch_season`; game-state: it reads a played season): cast distinct tops under `--control` are fewer than shipped by more than the noise band, in 2 of 3 seeds (precedent: that file's temperature-zero test at :331). If shipped is not above control, S-R06's closer reports it and forces nothing green.
**Also moves:** R-06.d's recorded reading, re-based by the closer.
**Track.** `R06.ch` · IN · `ch_season` · write set §1.4.11 plus `harness/decision_spread.py` (not in any v15 write set) · functions `common_set`, `read_decisions`, `read_signatures`, `print_decisions` · EQUAL · merges after S-R08's slate repair (which changes opening sets); S-R06's closer re-reads R-06.d on it and records the reading.
**Ladder.** Step 4: the precedent is that file's own temperature-zero test. **Ids and tier.** New handle S-R06.03; 1 ED row from R06.ch's IN block (recording that R-06.d's reading is re-based); 0 hole rows. Sonnet, high; Opus reads the result.
**Cost of not doing.** S-R06's close re-records a green that cannot differ from its control.
**Pin boundary:** none re-recorded; closers only (§1.3).

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| S-R06.03 | the common set per stratum (cast, cohorts); its size printed beside every distinct-tops figure; one failing-arm test | ch | `harness/decision_spread.py`, `tests/test_in62_decision_spread.py` | this file, W6 |

### W7. Print the kind of draw (F5 residue; cut first)

**Row today:** S-R01 met. `deciding_term` computes `draw_kind` (tie or outvoted) at `choose.py:1143-1144`; the stamp keeps `decider` only (`choose.py:1529`), so `draw` merges 94 ties with 109 outvoted picks. **Outcome:** `--threads` prints which.
**Options.** (1) leave; (2) print `draw_kind` in `--threads`; (3) widen the stamp. **Recommend (2).** No carrier edit: B51.14 already recomputes `decider` and margin through the `watch` hook and prints `draw_kind` beside them.
**Realm falsifiers.** None (one printed word). Control: the engine hash is unchanged by running the reader (B51.14's own control).
**Track.** `R01.readers` · IN · none · `harness/arc.py` (`--threads`) · EQUAL · folds into B51.14. Sonnet, low. No ids. Cut first if the slice runs long.
**Pin boundary:** none re-recorded; closers only (§1.3).

| handle | one line | track | owner | source pointer |
|---|---|---|---|---|
| B51.14 | `--threads` prints `draw_kind` beside decider and margin | readers | `harness/arc.py` | `FORK:81e389745:workplans/valoria_master_workplan_v14_part4.md#B51.14` |

---

## 7. Sonnet brief per item, for the later build

Common to every item. **PR body:** copy the required items from v15 §1.2 (the gate rule, authored content, one close per slice, stop condition, a waiting item, a closed slice is deleted from the file, a position sits in one slice only) and §1.3 (A-114 amended; P15 amended, the pin and CI rule (a), (b), (c)) as written there; do not paraphrase them. A track that moves a hash reads, never re-records (§1.3 (c)): quote the seed-0 hash before and after and name the mover. Run only the one test file that covers the edit, with `--timeout=<budget>` taken from that file's slowest test in its last `--durations` reading `[GAP: no reading taken here; the builder takes one first and reports it]`. Fork texts: `git show 81e389745:workplans/<file>`.

**W1**

| row | content |
|---|---|
| inputs and files to open first | `engine/season/harness/arc.py:1-60, 207-209, 334-399`; fork B36.16 (`v12_part39.md:384-424`) |
| the edit | docstrings and printed labels only: module docstring, `ArcReading.count`, B36.16's printed header |
| test and its control | none kept; control: the printed counts equal the pre-edit counts |
| do not touch | any symbol name, the module name, any roster |
| verify | run the entry once at seed 0 and read the header |
| stop condition | a kept test asserts the old label |
| commit scope tag | `[infrastructure]` |
| PR body | common text above |

**W2**

| row | content |
|---|---|
| inputs and files to open first | `harness/arc.py` (`_Records`, `_reach`); `harness/decision_spread.py::read_persons`; `tests/test_cl_thrust_b01_arc_reader.py` |
| the edit | one function and its print |
| test and its control | one kept test: a hand-built world where one `argue` moves one hearer's pursuit names that person, field and verb, and with no act names nobody; control: zero seasons reads 0 changed |
| do not touch | carriers, game code, the rosters |
| verify | the one test file; a same-seed `World.content_hash()` comparison before and after |
| stop condition | the reading needs a stored field |
| commit scope tag | `[infrastructure]` |
| PR body | common text above |

**W3**

| row | content |
|---|---|
| inputs and files to open first | `decision/choose.py:1099-1146, 1166, 1317-1329`; `queries/person_q.py:1583-1700`; `evidence/2026-12-06-v13-review/x1.md:39-153`; fork B98.08; `data/fixtures.py:1006, 1622-1642` |
| the edit | build lines a and b through the `watch` hook; add four keys to R02.ch's hot-key list; move B98.14 to S-R02, delete S-R02.01 |
| test and its control | line a with the below-threshold arm as control (exactly 0); line b against the shift-off arm; scratch, quoted, not kept |
| do not touch | no new chooser term; no flip of any fixture beyond B98.08's arms and `aim_gain` |
| verify | both lines at 4 seasons, seeds 0 to 2, on the tree merged with `main`; hash before and after quoted |
| stop condition | line b fails after the `scar_hold: primary` round: stop and report; the shift is then reverted or deleted under §1.2 pt 4 |
| commit scope tag | `[simulation]` |
| PR body | common text above, plus the four assumption-tagged values listed (D-19) |

**W4**

| row | content |
|---|---|
| inputs and files to open first | `hole_register.yaml:5418-5457`; fork B28.34 and B28.35 (`v12_part35_cont.md:315-350`); `proposals/2026-11-12-subsystem-audit-suite/proposals/2026-11-13-verb-governing-attributes.md:218-236` |
| the edit | B28.34's design row names H-267 and H-268 and decides each; B28.35 creates its own test file and drops B28.10 from DEPENDS ON |
| test and its control | none (plan text and a design row); B28.34's own gate: `python tools/validate_ed_citations.py` and `git grep -n "def attributed_deeds\|def faction_of\|def regard\|def opinion_of\|def agreement" engine/season` |
| do not touch | no resistance term built ahead of that row |
| verify | both gate commands, output in the commit body |
| stop condition | the design row cannot decide H-267 or H-268 by name: report |
| commit scope tag | `[design]` |
| PR body | common text above |

**W5**

| row | content |
|---|---|
| inputs and files to open first | v15:468, 478; fork B98.12 (`v12_part44.md:359-380`); `x1.md:68-69`; `harness/arc.py` (B36.16's `main`) |
| the edit | the card line on S-R06; one printed dead-actor count in `arc.py` |
| test and its control | none kept; control: the parent sha reads `conviction.moved` 0 |
| do not touch | feeder verbs; the crisis arm's settings |
| verify | aperture at 4 seasons, seeds 0 to 2, on the merged tree |
| stop condition | a 0 reading: report it as 0 and apply §1.2 pt 4 |
| commit scope tag | `[infrastructure]` |
| PR body | common text above |

**W6**

| row | content |
|---|---|
| inputs and files to open first | `harness/decision_spread.py:342-360, 431-440, 516-566`; `tests/test_in62_decision_spread.py:331`; `requirements.yaml:809-838` |
| the edit | intersect the common set within cast and within cohorts; print the set's size beside each distinct-tops figure |
| test and its control | one failing-arm test: cast distinct tops under `--control` are fewer than shipped by more than the noise band, in 2 of 3 seeds |
| do not touch | R-06.d's `argv` or `expects` text; any `holds:` line (the closer's) |
| verify | the one test file; `decision_spread --decisions --control` at seeds 0 to 2 |
| stop condition | cast shipped is not above control: stop and report; force nothing green |
| commit scope tag | `[infrastructure]` |
| PR body | common text above |

**W7**

| row | content |
|---|---|
| inputs and files to open first | `choose.py:1143-1144`; `harness/arc.py` (`--threads`, once B51.14 has landed) |
| the edit | one printed word in `--threads` |
| test and its control | none kept; control: the engine hash is unchanged by running the reader |
| do not touch | `Scene.decided`, `carriers.py` |
| verify | run `--threads` once at seed 0 |
| stop condition | printing it needs a stored field |
| commit scope tag | `[infrastructure]` |
| PR body | common text above |

---

## 8. Harmonisation notes for the collector session

(a) `aim_gain` is in two slices (S-R02.01 and B98.14); W3 moves it to S-R02.
(b) The fork text left the scar shift's flip to Jordan; v15's adoption (ED-IN-0411) decided it. Name the conflict in the folded plan.
(c) R01.readers' ED lane is WR (v15:276) and this proposal's is IN; each row comes from its track's own block.
(d) W2 and W7 are cuttable.
(e) R-08.a's recorded reading (0 of 498, `requirements.yaml:1001-1030`) differs from today's output (18 of 516, 3 persons) `[GAP: today's figure carried from the orchestrator, not re-run here]`; S-R08 owns it; no item here.
(f) `premise_decision.md` calls `confliction_weight` a delete candidate; `decisions.md` D2 keeps it (`decisions.md:47`); out of scope here.

**Compare against sibling premise proposals:** shared owners (`harness/arc.py`, `harness/decision_spread.py`, R02.ch's hot keys, `person_q.py::argued_pursuits`); hash movers (only W3 moves a hash, and it is R02.ch's already); hot files (`data/fixtures.py`, `decision/choose.py`); duplicate positions (`aim_gain`; any sibling that also edits `common_set` or adds a realm line for `conviction.moved`).

## 9. Not planned, and why

- **F7, nature drives choice:** it is fine (mirror swap 0.25 to 0.93 and 0.91 to 0.31; temperature sweep falls from 200 to 108 of 200).
- **F8, the reader's self-declared limits** (`arc.py:44-47, 56-58, 80-83`): stated at the site; not defects.
- **F5, the deciding term in the record:** it is fine; B10.05 landed. Only W7's residue remains.
- **F3's whole conversion:** not shown reachable and never promised (W4).

## 10. Ids needed

1 ED row (W6, from R06.ch's IN block); 0 hole-register rows; no number is allocated in this document.

## 11. Unverified

- `[GAP: decision_spread --decisions --control was run at seed 0 only; R-06.d checked at one seed.]`
- `[GAP: why R-06.d's reading moved from 36 distinct tops (2026-11-28) to 12 today was not traced.]`
- `[GAP: the size of a cast-only common set was not run.]`
- `[ASSUMPTION: the 40 persons with opening sets of 2 or 3 are the cohorts; 86 minus 46 cast is 40, not checked by id.]`
- `[GAP: the scratch script behind fable_rewrite.md's L and D tables no longer exists, so which D row reads read_arcs is unverified.]`
- `[ASSUMPTION: A-24 does not bar the count-2 weight shift; basis is that v14's B98.08 was written after A-24 and kept it. A-24's own text was not located; it is named at hole_register.yaml:7075, 7110.]`
- `[ASSUMPTION: the merge of v15 (ED-IN-0411) answers the fork text's "whether to flip row 9 is Jordan's"; if read as still standing, it is the one item that would go to Jordan.]`
- `[ASSUMPTION: Scene.decided is unhashed, per its docstring at state/carriers.py:657-703; not confirmed by a hash comparison.]`
- `[GAP: whether whole conversion is reachable over a long campaign needs a campaign-level instrument, which has no live successor (CLAUDE.md §7).]`
- `[GAP: the orchestrator's dec_probe ended in a traceback at its last step (the choice draw @H-96); readings printed before it are used, the last step is not.]`
- `[GAP: whether the 22 arc-reader tests cover a death mid-arc.]` Opened: `test_cl_thrust_b01_arc_reader.py:277` plants a `person.died` Event and asserts `deaths == {"p_low": ("A0",)}` and that it is no world write; `:288` plants a `tenure.closed` seat Receipt and asserts it is skipped. Neither plants a person who dies partway through an arc and then has later acts read, so a death mid-arc is covered only as "a death is counted apart", not as "the arc before it is read correctly".
- `[GAP: R-18 and ED-WR-0024: the ledger row for ED-WR-0024 was not found to contain "R-18"; the statement that an arc has no stored carrier is cited here from fork B51.14's SOURCE line and CURRENT.md:36 (ED-IN-0225), not from that row.]`
- `[CONFIDENCE: medium on W2's size and on R01.readers over the trunk as its home; high on section 5 items 1, 3, 4, 5, 7, each read at the line cited.]`
