# Premise check of social contests: what workplan v15 covers, and two positions it lacks

## Status: PROPOSED. A proposal to be folded into workplans/valoria_workplan_v15.md by a harmonization session and DELETED in the fold commit, with an exact-file FORK: row in references/restructure_ledger.md (CLAUDE.md §1, §2). Resolves nothing at runtime (CLAUDE.md §0.05).

## Lane: SC, with IN for the workplan edits.

CLAUDE.md §0 normally bars a standing document that creates work for a future session. This one exists by Jordan's explicit request of 2026-12-14 and dies at the fold. It allocates no id; `SCPC-1` to `SCPC-3` are placeholders the harmonization session replaces with real handles and ids from R04.c3's blocks.

Measured on `1aa0d8a7a`; the engine, modules and systems trees are unchanged from `81e389745`, where the findings were first taken.

## 1. Summary

Six findings (F1 to F6) were taken against the social-contest premises. Workplan v15 or a ruling already answers F1, F4, F5 and all of F6 except (d). Two things are new and need a position each. SCPC-1: every refused `open_case` is a judge opening a case on a man who stands outside his own bench's scope, a cause no plan row or register row names. SCPC-2: a spoken lie reaches the sitting with no false item, so the hearer's Attunement cannot tell it from the truth, and the "caught" mechanism that is already built never runs for it. One pointer line is proposed for v15 §7 (SCPC-3). Nothing survives the ladder as a new question for Jordan.

## 2. What was checked

- Persuade: `argue`, and what an even argument does to the arguer and the hearer (F1, F4).
- Judge: the court chain `open_case`, `determine`, `speak`, `interrogate` in a seeded realm (F2, F6 d).
- Lie: `lie`, "doubted", "caught" and what the hearer's Attunement can do about it (F3, F5).

What the run showed to work (taken from the findings run on `81e389745`, not re-run here):
- The single roll's equals cell sits inside its calibration targets (`engine/season/tests/test_sc_calibration_targets.py:55-57`).
- A strong arguer against a weak hearer converts him; the backward step on failure is built and tested.
- The proceeding's own shown odds are tested for the verbs that proceed.
- `confidence.broken` is already slated for deletion; the "caught later" reader is already built.
- A seat granting `determine` is offered at the build; the failure is upstream of the seat.

## 3. Coverage

Searched: `workplans/valoria_workplan_v15.md` whole; `engine/season/hole_register.yaml` (each verb name with `scope`, `authority`, `sits_over`, `outside`; `false_items`, `insincer`, `hypocrite`, `backstep`); `registers/editorial_ledger_sc.jsonl`, `_sc_archive.jsonl` and `_in.jsonl`; `registers/handoffs/HANDOFF_SC.md`; `evidence/2026-12-14-state-of-the-union/` (grep `case.unauthorized`; `premise_socialcontest.md`); v14 item texts at `git show 81e389745:workplans/…` for B28.36 and B51.20.

| finding | verdict | where | falsifier that shows it landed |
|---|---|---|---|
| F1 even match moves the arguer | SUPERSEDED by ruling and built design; no v15 position owed | A-79, A-80 (`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md:105`, `:107`); `…/proposals/16_PESSIMIST_SC_D_an_argument_moves_someone.md:57`, `:84-87`; H-695 (`hole_register.yaml:9378`); read as DELIBERATE at `evidence/2026-12-14-state-of-the-union/premise_socialcontest.md:42` | `test_sc_calibration_targets.py` (C1) and `test_argue_failure_moves_the_arguer.py`, both existing |
| F2 court chain never offered | PARTLY | Covered: `determine`, `speak` by S-R04.c3.01 (v15 `:405`), verb rows `:209`, `:235`; `open_case` by `:223`, B28.36 (`:410`), B51.20 (`:413`), S-R04.c3.03 (`:407`); `interrogate` by `:219`, S-R04.c7.03 (`:440`); realm falsifier `:382`; H-944 (`hole_register.yaml:9404`), H-951 (`:9235`). Not covered: why `open_case` is refused | v15 `:382`: `petition.carried`, `case.opened`, `matter.determined` above 0 in 2 of 3 seeds |
| F3 lying: doubted, caught, the word | PARTLY | `confidence.broken`: deleted by S-R05.01 (v15 `:455`). "Caught later": built (`queries/person_q.py::record` `:3330`, `queries/world_q.py::contradicted_tellers` `:6905`); its tests return with B52.03. Not covered: the lie's false word never reaches the sitting. Deed lie: unbuilt by H-198's own note (`hole_register.yaml:4475`); no slice asks for it | S-R05's close: the kind gone from `verb_table.yaml`; B52.03: `test_cr27_lie.py` green |
| F4 `argue` admits an arguer who never heard the proposition | IRRELEVANT to play; no work | Formation is the person-side gate; the fold answers `argument.moot` or `argument.refused`; v15 `:196` (`argue` LIVE), B28.34 and .35 (`:410`) | none owed |
| F5 `test_cr27_lie.py` 7 red | ADDRESSED | T0, B52.03 (v15 `:261`), write set `:125` | the file green on T0's tree at the shipped `telling_hearers` |
| F6 (a) NaN in `roll` | IRRELEVANT as found (reachability not shown); no work | none | none owed |
| F6 (b) shown odds for proceeding verbs | ADDRESSED by existing tests | `test_sc_proceeding_module.py:568`, `:656`; `test_sc_proceeding_host.py:462`, `:623`; `sigma.py:1676` returns `None` on purpose | those four tests (4 passed) |
| F6 (c) one obstacle above about 19 points | ADDRESSED (deliberate; re-read planned) | H-213 (`hole_register.yaml:4663`); B98.92 (v15 `:540`); S-R08.05 (`:522`) | S-R09's and S-R08's closes |
| F6 (d) why `open_case` is refused | UNADDRESSED until this proposal | same gap as F2 | SCPC-1 below |

Notes on the map.
- F5's cause, by a control arm: B49.04 flipped `Fixtures.telling_hearers` to `seen_since_move` (`engine/season/data/fixtures.py:1240`). The test's world (`test_cr27_lie.py:56-67`) gives the teller "known person" claims and no sighting since his move, so `tell` and `lie` do not form. With the setting at `known` the file read 19 passed; at `seen_since_move`, 7 failed and 12 passed (section 7). All seven reds are this one cause. B52.03's one line names exactly this repair. `[GAP]` I did not test whether reds in other files share it.
- A stale word beside it: the docstring of `telling_hearers` (`queries/person_q.py:2897`, the words at `:2899`) still calls `known` "(the control, SHIPPED)". B52.03 may correct it in passing; it is not a position.
- The id `H-944` is held by two rows of `hole_register.yaml`. The one this proposal means (`determine` never forms in a seeded season) is the row at `:9404`; the row at `:9326` is a different one (a slight done to the judge).

## 4. Positions to fold

Placeholders `SCPC-1` to `SCPC-3` are this proposal's; the harmonization session assigns real handles (v15 §1.1 "new handle") and ids from R04.c3's blocks (v15 `:284`).

### SCPC-1. A judge is offered a case only on a man his bench sits over

**Diagnosis (run 2026-12-14/15, `1aa0d8a7a`, `PYTHONHASHSEED=0`, two seasons).**
- No matter ever reaches the docket (section 7, probe 2). `determine` and `speak` form only on a `Matter`-classed referent (`verb_table.yaml:461`, `:2166`), which only `world_q.docket_question` (`queries/world_q.py:825`) supplies. So the seat is offered (eight persons hold a seat granting `determine` at seed 0's build) but there is nothing to judge. This is H-944, and S-R04.c3.01 owns it. `interrogate` needs a custody and none is made (H-951 (1)); B26.01 and S-R04.c7.03 own it. Covered; no new position.
- Why `open_case` is refused (probe 3, seeds 0 and 1, two seasons): 4 of 4 refused acts are a judge with a live seat (`via` set), holding a charge, naming a man who stands outside his bench's scope: the senior jarl and the skald chief of T12 on the Duke of Varfell, who stands in T1; the lords of T17 and T8 on `p_npc_020` (the King), who stands in T1. `state/gate.py::sits_over` (`:1008`) reads False for the opener and True for five other benches. The refusal key is `authority` (`verb_table.yaml:1652-1653`; the aperture's `clause:authority`).
- Formation is wider than admission. `open_case` forms on `Accusable` (`verb_table.yaml:1628`), "a man the judge holds a dispute with, wherever he stands" (`queries/world_q.py::accusables_held`, `:6410`). Probe 4: formed (distinct season, opener, accused) 97 / 52 / 84 at seeds 0 / 1 / 2, of which 51 / 16 / 46 name a man the opener's bench sits over (place read at the end of the run, not at formation: a bound on precision). So about half of what a judge is offered cannot be admitted, and all four cases actually tried were of that half.

**Ladder.** Step 4 (precedent): S-R04.c2.02 for `revoke` ("read why 4 of 4 are refused, then one edit at the owner", v15 `:400`), and B27.09 / S-R04.c3.03 for a case nobody should be offered (v15 `:407`). Step 5: a judge knows the ground of his own bench. No Jordan question. H-951's option (c) is already half taken by B27.30, and this answers the question H-951 left open.

- **Owner:** `engine/season/decision/options.py::opening_set`, beside the self-counterparty decline (`:548-549`, the one owner the fold asks too). Not `world_q.accusables_held`: the duel occasion composes on it and must keep the man "wherever he stands".
- **Change, in words:** when forming `open_case`, decline a Candidate whose accused stands, by the opener's own belief, outside the scope of every seat he would exercise. The scope rule is the write gate's own (`sits_over`); nothing is copied. Where the opener holds no belief of the man's place the Candidate still forms, and the fold's `authority` refusal stands as it is. `[ENTRY: the person-side reader of where he believes a man stands, read by symbol at the track's open]`. `[UNVERIFIED]` I did not check whether a `case.unauthorized` refusal already deposits the `scope` read so the same case is not formed twice; the track reads that first, and if it does, the edit is still owed for the first attempt (a scene of five spent on a case that cannot open).
- **Executing test (HAND, one season or none):** a hand-built world with one judge, one accusable inside his bench's scope and one outside.
  - Positive: `open_case` forms on the inside man.
  - Negative: it does not form on the outside man.
  - Counterfactual: move the outside man inside (or widen the seat's `scope_rung`) and it forms.
  - Mirror: a second judge whose bench does sit over that man is offered the case.
  - The loop asserts it checked at least one Candidate of each kind.
- **Realm line (FIRES, the gate rule v15 `:34`):** `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2`, the DECIDING READ line for `open_case` shows `clause:authority` 0 at 2 of 3 seeds. Control arm: the parent sha, which reads 2 (seeds 0 and 1 today).
- **Falsifier:** revert the decline; the negative arm forms the outside man's case and the test goes red.
- **Lane at close:** `sc_season` (and `in_season` if `tools/tests_for_diff.py` names it for `decision/options.py`); the track runs `python tools/tests_for_diff.py` and follows it.
- **Moves:** the realm hash (behaviour: fewer formed Candidates changes the slate). The track quotes the seed-0 hash before and after and names the mover; S-R04's closer re-records (v15 §1.3 (b), (c)). No setting, no param export, no new Event kind.
- **Depends on:** T0 merged; S-R08's slate repair merged (v15 `:91`: `options.py` is S-R08's first).
- **Parallel safety (v15 §1.4.9):** same function as S-R04.c3.03, same track, so no clash; the track names `opening_set`'s `open_case` branch in its first commit.
- **Placement:** S-R04, track `R04.c3`, before S-R04.c3.01's design is written and before B28.36's lever is chosen. Both must read a slate on which the doomed cases are gone: B28.36's three levers were written for "the case is never picked", which is no longer the state.
- **Also amend, by one clause each:** S-R04.c3.01's line (`:405`) gains "(reading 2026-12-14: no matter reaches a docket; the seat is offered)"; B28.36's line (`:410`) gains "(re-read after SCPC-1)".

### SCPC-2. A spoken lie carries its false word into the sitting

**What already carries "doubted" and "caught" (precedent; no new state).**
- Caught by a later look. `person_q.record` (`:3330`) lowers a teller's record with a hearer whose own firsthand claim contradicts him, and that lowers the weight of what he tells next; `world_q.contradicted_tellers` (`:6905`) makes the caught liar a question the hearer can answer with `tell`, `petition`, `challenge` or `forgive`. Nothing is stored. The tests that execute this are the red ones in `test_cr27_lie.py`; B52.03 returns them. `[GAP]` whether a liar question ever forms in the shipped realm was not measured.
- Caught at the telling. The sitting already has it: a speaker's false item makes `insincerity` 1 (`modules/social_contest/proceeding.py:534`), each hearer deducts `ploy_step` weighted by his own Attunement, and a hearer whose deduction turns the result is listed in `caught` (`:941-944`); WITNESS then gives those hearers a `hypocrite` claim about the speaker (`engine/season/loop/witness.py:515-516`). This is the mechanism Jordan's ruling asks for: "attunement also helps you determine if someone is telling the truth" (`ED-IN-0327`), with `lie` "worth writing, belongs alongside forging documents" (`ED-IN-0329`).

**The defect (new; observed).** The season's `lie` never hands the sitting its false word. `person_q.false_items` (`:3618`) yields an item only where `believes` runs against the side he speaks for and `lie_said_of` has a false value to say of what he holds; for a lie about a held cell, `believes` reads 0.0 and it returns nothing. Measured, hand-built world, `telling_hearers` swept to `known` so the Candidate forms:
- Probe 6 (section 7): 30 lies, `false_items` called 30 times, returned an item 0 times; `insincerity` called 120 times, above zero 0 times. The same for 30 honest tellings.
- Probe 5, with only the hearer's Attunement at 1, 4, 7: a lie is taken in 60, 60, 60 times of 200 and an honest telling 59, 59, 59. Positive control (probe 7), all the hearer's attributes at 1, 4, 7: 103, 60, 30 and 108, 59, 32, so the instrument can see a hearer's effect.
- So to the dice a lie is an honest telling; the `lie` row's `proceeds: item: false` (`verb_table.yaml:743`) describes something that does not happen; `ED-IN-0327` has no effect on a spoken lie. No hole-register row names this (grep `false_items`, `insincer`: none). `[UNVERIFIED]` a truth-valued cell held False and told True was not run; `false_items`' own rule suggests it would bring an item.

**Ladder.** Step 3 (a ratified ruling names the behaviour), step 4 (the sitting's own mechanism is the precedent), step 5 (the single owner of "where a false item comes from" exists). No Jordan question: `ploy_step` (H-871, `hole_register.yaml:7522`, shipped 1.5 at `fixtures.py:1774`) is unchanged and remains his value.

- **Owner:** `engine/season/queries/person_q.py::false_items`, with its one caller `engine/season/seam/wrappers/sigma.py::_items_of` (`:2086`, the call at `:2111`).
- **Change, in words:** when the act being resolved is a lie (its row's `proceeds` names the item `false`), the liar's own false word, the `said` the act already carries set against what he holds on that cell, is the one false item he brings, weighing as much as he is sure of what it contradicts (the rule `false_items` already uses). An honest telling brings none. No new state, kind, setting or module; the row is not edited.
- **Executing test (HAND, in `test_cr27_lie.py` after B52.03, or beside `test_sc_roles.py:92-98`):**
  - Positive: at the shipped `ploy_step`, a lie is taken in less often by a hearer of Attunement 7 than of 1, over a stated n, with the loop asserting it ran n sittings per arm.
  - Negative: an honest telling's rate does not move with the hearer's Attunement alone (today's 59, 59, 59).
  - Counterfactual: `ploy_step` 0 makes the lie's rate equal the telling's.
  - Mirror: a man telling the truth he holds brings no item.
  - Then one assertion on the trace: a hearer in `caught` holds a `hypocrite` claim of the liar. `[UNVERIFIED]` whether `witness._sitting_claims` deposits for an abridged conversation; if the test shows it does not, that half goes to a design note in the same position and is not built blind.
- **Realm line (FIRES):** at `aperture 2 --seeds 0 1 2`, lies whose sitting saw insincerity above zero, counted above 0 in 2 of 3 seeds (`lie` is attempted 12 and 8 times at seeds 0 and 1 today). Control arm: the parent sha, which reads 0. `[ENTRY: the reader; the Event's `ending` beats carry it, read by symbol]`.
- **Falsifier:** revert the edit; the positive arm reads equal rates at Attunement 1 and 7 (today's 60 and 60) and the test goes red.
- **Lane at close:** `social_contest` and `sc_season`; confirm with `python tools/tests_for_diff.py`.
- **Moves:** the realm hash (behaviour: lies fail more often against attuned hearers, so deposits change). The track reads before and after at seed 0; S-R04's closer re-records. `test_sc_calibration_targets.py` is unaffected (it reads the single roll, not the proceeding). No param export moves.
- **Depends on:** T0's B52.03 (the test world).
- **Parallel safety:** `person_q.py::false_items` is claimed by no track in v15 `:90`; `sigma.py::_items_of` is a different function from R01.motion's `proceeding_input` and `STRIFE` (`:303`); the track names both in its first commit. If `proceeding_input` is the path that hands `_items_of` the act, serialise after R01.motion.
- **Placement:** S-R04, track `R04.c3` (lane SC; the `lie` row is LIVE in v15 §2 at `:196` with no track flagged, so the flag becomes `R04.c3`). Also moves R-07 (imperfect knowledge: S-R07's "a man doubts what a distrusted teller says of him", `:486`).
- **Canon:** no thread operation is involved; P-01 to P-15 (`canon/philosophy/10_constraints.md`) constrain none of this. NERS: N, cutting it leaves a ruled behaviour absent; R, attributes now matter to a lie on both sides; S, the lie uses the sitting's one method, not a second ladder; E, one edit at one owner.

**`confidence.broken`.** The word misleads (it means a confided secret was passed on, not that trust in the liar broke), and it is declared on the `lie` row (`verb_table.yaml:766-767`) but never emitted at the shipped `telling_privacy`. S-R05.01 (v15 `:455`) deletes the setting, its arm and the kind. Do not rename it: a rename would go through `verb_table.yaml`, move `World.content_hash` for any log using the kind, and be deleted weeks later.

### SCPC-3. One pointer line

Add `argue_backstep` (H-695, shipped 1.0 at `fixtures.py:527`) to v15 §7 item 8's list of shipped values kept for Jordan's correction (v15 `:626`). Owner: the workplan line. No code, no test, no hash. If the harmonization session judges even that unnecessary, drop it; nothing depends on it.

## 5. Answered without work

**F1. An even argument usually moves the arguer: no position (ladder steps 1 and 3).**
- (a) What a player sees. Two people of equal standing argue a routine matter. About three times in five the arguer loses and comes one step toward the hearer's view; about one time in four the hearer moves; otherwise the position holds. The findings run read Failure 0.620 and Success or better 0.235, n=400 (not re-run). A strong arguer against a weak hearer converts him (77%, same run). Someone who keeps arguing a matter he is not good at is talked round by the people he argues with.
- (b) The ladder. The odds are Jordan's: A-79, "an even argument on a routine matter fails 59%, half-lands 16%, carries 25%, so a position holds unless something moves it", with A-80, "entrenchment must still move the world" (`DECISIONS_ANSWERED.md:105`, `:107`). The backward step is the built design that serves A-80 (SC_D `:57`), and its source text states the price outright (`:84-87`): "a man who keeps arguing is talked round by the people he harangues. That is a price, and it is steep because the default pair is steep", so "the size of the backward step is therefore a fixture with a control". The size, `argue_backstep`, is H-695: shipped 1.0, graded `assumption`, swept 0 / 0.5 / 1.0. The composition is intended, not an accident of two rules meeting.
- (c) Options, in consequences.
  1. Leave it (recommended). The world keeps its churn: nearly nine arguments in ten move somebody (findings run, realm seeds 0 and 1, two seasons: won 35, lost 79, held 15; not re-run). It is ruled (A-79, A-80), built and tested, and the row's `writes_note` (`verb_table.yaml:151`) already says so.
  2. A smaller backward step. Arguing becomes cheaper for the unskilled; fewer people drift. This is a value for Jordan (H-695), not a builder's choice.
  3. A cost or memory on repeat arguments. New apparatus, and it works against A-80. Not proposed.
  4. Re-centre "even". Overwrites A-79. Not proposed.
- (d) What executes, whichever is chosen: `engine/season/tests/test_sc_calibration_targets.py` (C1 reads the equals cell on the closed form; `TARGET` at `:55-57`) and `engine/season/tests/test_argue_failure_moves_the_arguer.py`. At S-R04's close the realm's `argument.won / lost / held` counts are already in the aperture kind census.

**F4. `argue` admits an arguer who never heard the proposition: no work (ladder step 5).** The person-side gate is formation, which offers `argue` only on a Proposition the arguer holds; the fold checks world facts and answers `argument.moot` or `argument.refused` for the rest. Computed play cannot reach the case, and a seated player picks from offers (GO.07, v15 `:391`). `[UNVERIFIED]` that the pipe accepts nothing outside the offer; R04.c1's contract half (B41) owns that and nothing here adds to it. The hearer arguing a proposition back at the man who put it to him is lawful: he has heard it.

**F5. Covered by B52.03 (v15 `:261`).** No new position. The control-arm result (section 7, probe 1) is the evidence B52.03's author can cite. The falsifiers already in the file's docstring stand.

**F6 (a), (b), (c): no work.**
- (a) NaN into `roll`: its callers compose pools and obstacles from `Fixtures` numbers and integer attributes; no route by which the game produces a NaN was shown, by the findings run or by this one. `[UNVERIFIED]` not fully traced. CLAUDE.md §0.1 pt 5: no guard without a load-bearing defect. Dropped.
- (b) Shown equals dealt for verbs that proceed: `odds_of` returns `None` for them on purpose (`sigma.py:1676`); the proceeding's own odds are tested (4 passed, 2026-12-15, `1aa0d8a7a`). Dropped.
- (c) The obstacle ceiling: deliberate (H-213, `hole_register.yaml:4663`), and B98.92 (v15 `:540`) and S-R08.05 (`:522`) already re-read it. Dropped.
- (d) is SCPC-1.

## 6. Not to do

| rejected | why |
|---|---|
| re-tune C1's targets or `argue_backstep` | A-79 is Jordan's; the size is a value for Jordan (H-695) |
| a cooldown or memory on repeat arguments | new apparatus; works against A-80 |
| a new "doubted" or "caught" state, field or Event kind | `record`, `contradicted_tellers`, `caught` and the `hypocrite` claim already carry it |
| rename `confidence.broken` | S-R05.01 deletes it |
| build the deed lie (H-198 rule (ii)) | no slice outcome asks for it; the row's note records it as unbuilt |
| narrow `accusables_held` | the duel occasion composes on it |
| a NaN check in `roll`, or any guard over these findings | reachability not shown; CLAUDE.md §0.1 pt 5 |
| an `own_ledger` condition on `argue`'s subject | formation already gates it; the edge is unreachable in play |
| an `open_case` fix by widening seats' scope | authored content; would overwrite the bench rule (`scope`, B24a.04) |
| a second audit of these fixes | one round, then stop (CLAUDE.md §0) |
| fix `test_cr27_lie.py` outside T0 | B52.03 owns the file (v15 `:125`) |

## 7. Measurements

All taken 2026-12-14/15 on `1aa0d8a7a`, from `/home/user/ttrpg`, with `PYTHONHASHSEED=0`. The scratch scripts are not in the repo; each is described so a reader can rebuild it.
1. F5 control arm. A script that runs `engine/season/tests/test_cr27_lie.py` with `Fixtures.telling_hearers` set to `known`, then to `seen_since_move`. `known`: 19 passed. `seen_since_move`: 7 failed, 12 passed.
2. No matter on the docket (`f2_probe.py`, seed 0, 2 seasons). Builds a seeded realm and counts docket items naming a matter (0), persons holding a docket question (0 of the realm), `petition.filed` (1, nothing carried) and `docket.formed` (1, an empty slot).
3. Why `open_case` is refused (`f2_probe2.py`, seeds 0 and 1, 2 seasons). Lists each refused `open_case` act with its opener's seat, accused and the accused's place, and asks `sits_over` for the opener's bench and for every other bench: 4 of 4 refused are a man outside the opener's scope.
4. Formation against admission (`f2_probe3.py`, seeds 0, 1, 2, 2 seasons). Counts distinct (season, opener, accused) `open_case` Candidates formed (97 / 52 / 84) and how many of them name a man the opener's bench sits over, place read at the end of the run (51 / 16 / 46).
5. Attunement effect on a lie (`f3_probe.py 200`). A hand-built world, `telling_hearers` swept to `known`, one hearer whose Attunement alone is set to 1, 4, 7, 200 sittings per arm for a lie and for an honest telling: lie taken in 60, 60, 60; telling 59, 59, 59.
6. Items reaching the sitting (`f3_probe_items.py`). Wraps `false_items` and `insincerity` and counts calls and non-empty or above-zero returns over 30 lies and 30 honest tellings: `false_items` 30 calls, 0 items; `insincerity` 120 calls, 0 above zero.
7. Positive control (`ALL=1 f3_probe_all.py 200`). As probe 5 with all the hearer's attributes set to 1, 4, 7: lie 103, 60, 30; telling 108, 59, 32.
8. F6 (b) tests: `test_sc_proceeding_module.py:568`, `:656` and `test_sc_proceeding_host.py:462`, `:623` run one file at a time: 4 passed.
9. Realm `lie` and `open_case` attempts: `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2`: `open_case` attempted 2, refused 2 (v15 `:223`); `lie` attempted 12 and 8 at seeds 0 and 1.
10. Findings run (`81e389745`, not re-run here): the F1 band readings (Failure 0.620, Success or better 0.235, n=400; 77% conversion) and the realm kind counts (won 35, lost 79, held 15 at seeds 0 and 1, two seasons).

## 8. Fold procedure

1. Find the siblings. `ls proposals/2026-12-1*` and `git grep -l -i 'premise.check' -- 'proposals/*.md'`, keeping files dated 2026-12-14 or later whose Status line says they are to be folded into v15. Read each whole.
2. Tabulate before editing. One row per proposed position across all files: owner file and function, v15 track, verbs touched, what it moves. Two rows naming one function or one `verb_table.yaml` row are an overlap; merge them into one position or serialise them under v15 §1.4.9. Two rows that want opposite behaviour of one owner, or that differ on whether a thing is covered, are a contradiction: settle it by CLAUDE.md §0's ladder (re-run the cheaper reading; the run wins over the reading), and take to Jordan only what survives all five steps.
3. Check currency. Re-read v15 at `main`'s tip: a position a merged track has since built is dropped, not folded. Re-run this proposal's two realm readings only if `engine/season/decision/options.py`, `queries/person_q.py` or `seam/wrappers/sigma.py` moved since `1aa0d8a7a` (`git diff --stat 1aa0d8a7a -- <path>`).
4. Land the items, in this order.
   - (i) SCPC-1 as a new row on S-R04's card, track `R04.c3`, placed above S-R04.c3.01, with a new handle `S-R04.c3.<nn>`; add its realm line to the c3 falsifier bullet; add its clause to S-R04.c3.01's and B28.36's rows; in §2 the `open_case` row gains the handle.
   - (ii) SCPC-2 as a new row on the same card and track; in §2's LIVE list `lie` gains "(its false word: R04.c3)"; S-R07's Also moves line gains the cross-reference (v15 §1.2 pt 7: one slice only).
   - (iii) SCPC-3: `argue_backstep` added to §7 item 8, or dropped.
   - (iv) §1.4.11's `R04.c3` write set already lists `decision/options.py`, `queries/person_q.py` and `seam/wrappers/sigma.py`; confirm, add nothing. No id block changes: R04.c3's blocks cover both.
5. Delete. In the same commit: `git rm` each folded proposal and add one exact-file `FORK:<sha>` row per file to `references/restructure_ledger.md`, the sha being the last commit that holds the file. Run `python tools/valoria_local.py --staged`; the diff is prose and ledgers, so run only the test files that read what it touched (`grep -rl <path> tests/`, CLAUDE.md §0.4 pt 1). One commit, `[design]`, citing `ED-IN-0411`.
6. Stop. The fold is not itself audited, and its positions are verified when their track builds them.

## 9. Not verified

Each tag sits at its claim above; here is the list.
- `[GAP]` (section 3, F5 note) reds in other files may share F5's cause; not tested.
- `[GAP]` (SCPC-2) whether a liar question ever forms in the shipped realm; not measured.
- `[ENTRY]` (SCPC-1) the person-side reader of where he believes a man stands; read by symbol at the track's open.
- `[ENTRY]` (SCPC-2) the reader of lies whose sitting saw insincerity; the Event's `ending` beats carry it, read by symbol.
- `[UNVERIFIED]` (SCPC-1) whether a `case.unauthorized` refusal already deposits the `scope` read so the same case is not formed twice.
- `[UNVERIFIED]` (SCPC-2) a truth-valued cell held False and told True was not run; `false_items`' own rule suggests it would bring an item.
- `[UNVERIFIED]` (SCPC-2) whether `witness._sitting_claims` deposits for an abridged conversation.
- `[UNVERIFIED]` (F4) that the pipe accepts nothing outside the offer; owned by R04.c1's contract half (B41).
- `[UNVERIFIED]` (F6 a) NaN reachability into `roll`; not fully traced.
- Not re-run by the author of this file: the measurements in section 7 are the planner's readings, and the findings-run figures of probe 10 come from `81e389745`.
