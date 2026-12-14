# Verbs and their effects: I/O trace (plane: verbs)

Tree: /home/user/ttrpg, `PYTHONHASHSEED=0`. Canadian English. Observed facts only; "unverified" where not run.

## Instruments run
- `python -m engine.season.harness.aperture 2 0` (151 s wall, one run): REALM seed 0, 2 seasons, 86 persons (33 seated); control line "populated.run acts 975 vs measured 975; content_hash EQUAL". SPINE world, 13 persons, all seated: **0 acts, 0 questions delivered, 0 verbs formed** (130 deliberations, "candidates/delib 0.00"). Realm funnel: 1063 acts attempted, 853 "executed", 602 refused, 63 neither; 20 of 72 verbs "BUILT OUT"; 184 of 263 declared event kinds NEVER EMITTED; 79 kinds emitted (`claim.deposited` 28838 events, no act).
- `python -m engine.season.harness.corpus_run` (default seasons): **NO OUTPUT**. Killed by `timeout 900` (real 15m0.019s, user 8m3s, CPU shared); output is printed only at the end, so nothing survived. Re-run as `corpus_run 0 --seasons 2` (the workplan's own invocation), `python -u`, `timeout 900`: also killed at 900 s with an empty file. See the tail section for the `--seasons 1` attempt.
- aperture seed 1: NOT RUN (CPU shared, one heavy run at a time). Every state below is a seed-0, two-season reading; where H-948/H-951 give pooled seeds 0-2 figures I cite them as the register's, not mine.
- The verb table has **72 rows** (`grep -c '^  - verb' engine/season/verb_table.yaml` = 72), not 56. Rows with no `@effect_for` (grep of `loop/effects_*.py` vs the table): `evade / defy, lie, tell, examine, interview, research, surveil, thread_read, reconstruct, knot`. Nine write nothing, so `row.effect_carried` (data/verbs.py:427) is true; `knot` writes `Tenure.since` with no effect, so it is outside `resolvable_verbs()` (aperture: "no : ['knot']"). Every `@effect_for` verb has a row (no orphan effect).

## State definitions
LIVE = x >= 1 (aperture `ex`, or BUILT-OUT `clean` >= 1). ATTEMPTED-NEVER-EXECUTED = a >= 1, x = 0. FORMED-NOT-ATTEMPTED = offered >= 1, a = 0. UNFORMED = formed 0 (clause named from the row's `referent_class`/`requires`/withheld list). UNREACHED = no effect wired. "executed" inflates: the aperture counts any emitted declared kind, so `oblige` reads 483 ex with 379 graded losses (clean 104) and `conspire` 97 ex with 74 graded losses (clean 21).
Output readers for LIVE verbs are found by grep of the written cell / event kind (file:line in the evidence column); that is a call-site read, not a run-level proof that the reader fired (unverified at run level).

## Table

| verb | state | observed evidence (seed 0, 2 seasons, realm; f/o = PERSONS who formed/were offered it; a/x/r = ACTS attempted/executed/refused) | holder (batch.pos / H-id / stub / none) | verdict |
|---|---|---|---|---|
| argue | LIVE | f39/o39/a86/x70/r16 clean70; writes Person.pursuits (+pursuit.moved); read decision/choose.py, score_parts.py, sigma.py (`.pursuits`); uncelled alignment (rosters.yaml uncelled: argue) | - | KEEP-ON |
| challenge | LIVE | f23/o23/a2/x2/r0 clean2; writes challenge Record, read by world_q.writs_held to form `accept`; the consumer verb `accept` has att 0 here; H-948: challenge ex 11 at B25 open | - | KEEP-ON (terminus `accept` is WAITING) |
| commit | LIVE | f85/o85/a20/x15/r5 clean15; writes commit Tenure edge; read world_q.py:4525-4550 (`side_in`), release, `fight` decline | - | KEEP-ON |
| comply | LIVE | f1/o1/a2/x2/r0 clean2; writes travel_leg/Tenure; compliance.given read person_q.py; 2 ex | - | KEEP-ON |
| conceal | LIVE | f46/o46/a9/x2/r0 clean2; writes cover Record; read state/attribution.py:162 `live_cover`; 7 `neither` = conceal.failed draws | - | KEEP-ON |
| confer | LIVE | f3/o3/a11/x4/r7 clean4; writes Tenure hold (tenure.opened/closed) read gate/epistemic; 4 ex all via seat; 7 refused (confer.across_chains 4) | - | KEEP-ON |
| conspire | LIVE | f38/o38/a97/x97/r76 clean21; writes Tenure/Proposition (plot.laid/joined) read effects_information; 97 ex but 74 are graded losses, clean 21 | - | KEEP-ON |
| convene | LIVE | f11/o11/a2/x2/r0 clean2; writes Date.due_at (read loop/matter.py), ConveningCondition (read loop/calendar.py); 2 ex via seat | - | KEEP-ON |
| covenant | LIVE | f17/o17/a33/x33/r0 clean33; 33 ex; mints dispensation Record read via `terms_sourced` (decision/options.py:225) so `commit` forms on it; "in force when both committed" reading is performed by nothing (loop/effects_information.py:337-340); uncelled alignment | B28.09 (in-force reading) | KEEP-ON (in-force reading WAITING:B28.09) |
| create_record | LIVE | f46/o46/a31/x30/r1 clean30; writes Record.exists/stages, read broadly (claims, research); 30 ex | - | KEEP-ON |
| declare | LIVE | f13/o13/a3/x2/r1 clean2; writes Proposition + Tenure; war.declared read loop/clocks.py, world_q sides; 2 ex via seat | - | KEEP-ON |
| establish | LIVE | f3/o3/a14/x14/r0 clean14; writes Office.exists/remit_acts/Tenure.payload read by gate remit; 14 ex via seat | - | KEEP-ON |
| evade / defy | LIVE | f1/o1/a2/x2/r0 clean2; NO effect fn (writes none); compliance.withheld read person_q.py; 2 ex | - | KEEP-ON |
| examine | LIVE | f38/o38/a4/x4/r0 clean4; NO effect fn (writes none); finding.made deposits claims through `look_reads` (rosters.yaml:4798); 4 ex, finding.none 20 events | - | KEEP-ON |
| forge | LIVE | f46/o46/a10/x2/r2 clean2; writes forged Record; forgery_quality read as obstacle in seam/wrappers/sigma.py; 2 ex of 10 att (6 forge.failed) | - | KEEP-ON |
| interview | LIVE | f33/o33/a6/x2/r4 clean2; NO effect fn; interview.asked read world_q.py:6940 `asked_questions`; 2 ex of 6 (4 refused clause:present) | - | KEEP-ON |
| issue | LIVE | f7/o7/a2/x2/r0 clean2; writes dispensation Record read by writs_held, loop scene; 2 ex; H-615(1) forms on a pair the fold refuses at seeds 1-2 (measured elsewhere) | H-615 (open) | KEEP-ON |
| lie | LIVE | f27/o27/a12/x12/r0 clean12; NO effect fn; news.told read witness.py; 12 ex; formed only while Fixtures lie_offered (decision/options.py (the `LIE_VERBS`/`lie_offered` gate, ~line 185)) | - | KEEP-ON |
| march | LIVE | f12/o12/a1/x1/r0 clean1; 1 ex; field.* read world_q (field_defender), chronicle | - | KEEP-ON |
| move | LIVE | f82/o82/a82/x2/r41 clean2; 82 att, 2 ex, 41 refused (travel.blocked, clause:write 38 post-admission), 39 neither (travel.failed): 2.4% execute | H-545/H-168; B48/B49 closed (v14 §16 table) | KEEP-ON (flag: 2 of 82) |
| oblige | LIVE | f85/o85/a513/x483/r409 clean104; 513 att, 483 ex of which 379 graded loss; clean 104; Tenure duty edges read by budget/duty decline; 30 refused duty.already | - | KEEP-ON |
| petition | LIVE | f11/o11/a1/x1/r0 clean1; 1 ex; petition Record (read world_q/probes petition.filed); its consumer `carry` has att 0 | B28.04 (carry) | KEEP-ON (consumer `carry` WAITING) |
| reconstruct | LIVE | f86/o86/a26/x25/r1 clean25; NO effect fn; conclusion.reached deposits claims (person_q `_concluded`, rosters.yaml:1652); 25 ex | - | KEEP-ON |
| release | LIVE | f66/o66/a7/x5/r2 clean5; writes Tenure.until; 5 ex of 7 | - | KEEP-ON |
| surveil | LIVE | f46/o46/a8/x1/r7 clean1; NO effect fn; 1 ex of 8 att; 7 refused (present_at=False 6) | - | KEEP-ON (1 of 8) |
| survey | LIVE | f86/o86/a14/x2/r6 clean2; writes faction-sheet Record read as `faction_sheet` operand source (rosters.yaml:178); 2 ex of 14 (6 refused, 6 survey.failed) | - | KEEP-ON |
| tell | LIVE | f35/o35/a10/x10/r0 clean10; NO effect fn; news.told deposits claims (witness.py); 10 ex | - | KEEP-ON |
| train | LIVE | f44/o44/a4/x1/r2 clean1; writes Person.capability (raised by 1), read seam/wrappers/pool.py; 1 ex of 4 | - | KEEP-ON |
| utter | LIVE | f85/o85/a25/x25/r0 clean25; writes Proposition.exists + hold, read by commit/claims; 25 ex | - | KEEP-ON |
| migrate | ATTEMPTED-NEVER-EXECUTED | f82/o82/a3/x0/r3; 3 att, 3 refused (migrate.refused 1, travel.blocked 2); H-168: executes only from hand-built acts | H-168 (open); v14 §16 row `move`/`migrate`: B11F1.08-.12 (open: need rows with destination knowledge for cohorts); B48/B49 closed; B44.04 RETIRED | WAITING:B11F1.08-.12 |
| open_case | ATTEMPTED-NEVER-EXECUTED | f8/o8/a2/x0/r2; 2 att, 2 refused case.unauthorized (clause:authority); H-951(4): every attempt refused after B27.30 | H-951 (c)/(b) Jordan rulings; B28.36, B51.20 (open) | WAITING:B51.20/B28.36 + H-951 |
| raze | ATTEMPTED-NEVER-EXECUTED | f13/o13/a4/x0/r2; 4 att, 0 ex: 2 refused (clause:write, post-admission), 2 raze.failed | B22.30, B22.31 (open) | WAITING:B22.30/B22.31 |
| restore | ATTEMPTED-NEVER-EXECUTED | f38/o38/a2/x0/r0; 2 att, 0 ex, 2 restore.failed (draw lost); CORPUS 1-season run: EXECUTED (corpus_run VERBS THAT EXECUTED) | B12c batch (REQUIREMENT line: restore built out, v12_part28.md:22); H-165 | WAITING:B12c |
| revoke | ATTEMPTED-NEVER-EXECUTED | f4/o4/a1/x0/r1; 1 att, refused revoke.unauthorized (clause:authority) | B32.14 (BYZ_E), B43.04 reading (v13_part3) | WAITING:B32.14/B43.04 |
| tie | ATTEMPTED-NEVER-EXECUTED | f44/o44/a13/x0/r13; 13 att, 0 ex, all tie.refused clause:present; H-948: draw wins ~1 in 6; CORPUS 1-season run: EXECUTED (corpus_run VERBS THAT EXECUTED) | H-951 (e) (H-946 dial); B98.47 (flip) | WAITING:B98.47 + H-951(e) |
| transfer | ATTEMPTED-NEVER-EXECUTED | f21/o21/a1/x0/r1; 1 att, 1 refused (clause:stores); H-948: ex 20 at B25 open, 0 at close | B11F1.09 (open, v12_part29_cont.md:331) | WAITING:B11F1.09 |
| accept | FORMED-NOT-ATTEMPTED | f1/o1/a0/x0/r0; formed 1 / att 0; H-948: ex 4 at B25 open, 0 at close; CORPUS 1-season run: EXECUTED (corpus_run VERBS THAT EXECUTED) | B28.05, B28.07, B28.14 (open) | WAITING:B28.07 |
| build | FORMED-NOT-ATTEMPTED | f1/o1/a0/x0/r0; formed 1 / att 0 | B12c batch (R-04.c6 `found`,`build`,`work` built out); H-166 (nobody pays/holds/ends them, no batch cites H-166) | WAITING:B12c |
| capture | FORMED-NOT-ATTEMPTED | f1/o1/a0/x0/r0; formed 1 (remit:dispatch seat) / att 0 | B37.14 (open, v12_part32.md:344) | WAITING:B37.14 |
| carry | FORMED-NOT-ATTEMPTED | f1/o1/a0/x0/r0; formed 1 / att 0; H-948: ex 1 at open; H-156 B-K note: always refused | B28.04, B33.07 (open) | WAITING:B28.04 |
| construe | FORMED-NOT-ATTEMPTED | f1/o1/a0/x0/r0; formed 1 / att 0; H-949: no reads_otherwise reachable; H-951(d) "what construe is for": Jordan | H-951 (a),(d) Jordan rulings; no batch item names a build (B25.16 closed) | WAITING:H-951 ruling, no build named (DELETE-CANDIDATE if (d) rules it out) |
| dispatch | FORMED-NOT-ATTEMPTED | f3/o3/a0/x0/r0; formed 3 / att 0 (seat-gated, grant in 4 persons); H-951: formed 6 attempted 0 at seed 1 | B51.21, B43.04 reading (open) | WAITING:B51.21/B43.04 |
| exchange | FORMED-NOT-ATTEMPTED | f26/o26/a0/x0/r0; formed 26 / att 0 (Market referent) | B28.14 (design-first; B12c.14 names the act) | WAITING:B28.14/B12c.14 |
| fight | FORMED-NOT-ATTEMPTED | f6/o6/a0/x0/r0; formed 6 / att 0; CORPUS 1-season run: EXECUTED (corpus_run VERBS THAT EXECUTED) | B28.07 (open) | WAITING:B28.07 |
| forgive | FORMED-NOT-ATTEMPTED | f12/o12/a0/x0/r0; formed 12 / att 0; uncelled alignment (rosters.yaml:5445) | B28.05, B28.09, B45.05 (open) | WAITING:B28.05 |
| found | FORMED-NOT-ATTEMPTED | f1/o1/a0/x0/r0; formed 1 / att 0 | B12c batch; H-166 | WAITING:B12c |
| give | FORMED-NOT-ATTEMPTED | f2/o2/a0/x0/r0; formed 2 / att 0; CORPUS 1-season run: EXECUTED (corpus_run VERBS THAT EXECUTED) | B28.02, B23.17 (open) | WAITING:B28.02/B23.17 |
| pardon | FORMED-NOT-ATTEMPTED | f8/o8/a0/x0/r0; formed 8 / att 0 (seat-gated) | B32.25, B32.26 (open); B27.35 BLOCKED on Jordan (design) | WAITING:B32.25 + B27.35 ruling |
| requisition | FORMED-NOT-ATTEMPTED | f10/o10/a0/x0/r0; formed 10 / att 0 (seat-gated, 17 eligible) | B33.04, B51.17 (open) | WAITING:B51.17/B33.04 |
| research | FORMED-NOT-ATTEMPTED | f5/o5/a0/x0/r0; formed 5 / att 0; CORPUS 1-season run: EXECUTED (corpus_run VERBS THAT EXECUTED) | B26.12 (open) | WAITING:B26.12 |
| retain | FORMED-NOT-ATTEMPTED | f4/o4/a0/x0/r0; formed 4 / att 0 (seat-gated) | B45.01 (open, v13_part5) | WAITING:B45.01 |
| tend | FORMED-NOT-ATTEMPTED | f1/o1/a0/x0/r0; formed 1 / att 0; H-948: ex 1 at open; uncelled alignment | B37p.04 (open) | WAITING:B37p.04 |
| thread_read | FORMED-NOT-ATTEMPTED | f4/o4/a0/x0/r0; formed 4 / att 0 | B35.07, B35.17, B36.10 (open) | WAITING:B35.07 |
| work | FORMED-NOT-ATTEMPTED | f1/o1/a0/x0/r0; formed 1 / att 0 | B12c batch (R-04.c6); B38.87 pointer | WAITING:B12c |
| arrest | UNFORMED | f0/o0/a0/x0/r0; formed 0 (13 seated eligible); writ terms name a creed Proposition, not a man (H-951 (1), options.py:369-386); `all` rule adds it (formed under `all` only) | H-951(a) Jordan ruling; B51.21 (open) | WAITING:H-951(a)+B51.21 |
| assign_troops | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs` (data/fixtures.py:1383) + command is act payload no Candidate carries (rosters.yaml:3634); uncelled alignment; reached only by hand-built menu acts (harness/military_menu.py) | B22.26, B22.23, B22.33 (open) | WAITING:B22.26 (switch ships OFF) |
| craft | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs` (data/fixtures.py:1383); executes via hand-built act (test_craft) | B98.35 (flip), B12c.25; H-561 | WAITING:B98.35 (switch ships OFF) |
| destroy_record | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs`; H-156 sink arm measured: executes 3, "does not flatten records per season" | B26.10 (open); H-75, H-156 | WAITING:B26.10 (switch OFF; measured not to flatten paper) |
| determine | UNFORMED | f0/o0/a0/x0/r0; formed 0 (8 seated eligible); referent_class Matter, requires fired Date with DocketItem; "judging_set D11 absent" (verb_table requires text) | B28.31 (READING), B32.24, B44.02 (open); H-951 | WAITING:B32.24/B44.02 |
| disband_unit | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs` (data/fixtures.py:1383) + command is act payload no Candidate carries (rosters.yaml:3634); uncelled alignment; reached only by hand-built menu acts (harness/military_menu.py) | B22.26, B22.23, B22.33 (open) | WAITING:B22.26 (switch ships OFF) |
| discharge_troops | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs` (data/fixtures.py:1383) + command is act payload no Candidate carries (rosters.yaml:3634); uncelled alignment; reached only by hand-built menu acts (harness/military_menu.py) | B22.21, B22.23, B22.33 (open) | WAITING:B22.21 (switch ships OFF) |
| form_unit | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs` (data/fixtures.py:1383) + command is act payload no Candidate carries (rosters.yaml:3634); uncelled alignment; reached only by hand-built menu acts (harness/military_menu.py) | B22.26, B22.23, B22.33 (open) | WAITING:B22.26 (switch ships OFF) |
| interrogate | UNFORMED | f0/o0/a0/x0/r0; formed 0 (8 eligible); requires live `detain` custody; 0 detain tenures made (H-951 (1)) | B26.01 (questioning approach/cost, open); H-951(a),(b) Jordan rulings (no custody route exists) | WAITING:B26.01 + H-951 ruling (DELETE-CANDIDATE if no custody route is ruled) |
| marshal | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs`; H-361: infantry menu cosmetic, 45-bag fan x3.7 candidates | B22.34, B22.32, B23.13 (open) | WAITING:B22.34 |
| order_unit | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs` (data/fixtures.py:1383) + command is act payload no Candidate carries (rosters.yaml:3634); uncelled alignment; reached only by hand-built menu acts (harness/military_menu.py) | B22.26, B22.23, B22.33 (open) | WAITING:B22.26 (switch ships OFF) |
| recruit | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs` (data/fixtures.py:1383) + command is act payload no Candidate carries (rosters.yaml:3634); uncelled alignment; reached only by hand-built menu acts (harness/military_menu.py) | B22.21, B22.23, B22.33 (open) | WAITING:B22.21 (switch ships OFF) |
| sabotage | UNFORMED | f0/o0/a0/x0/r0; formed 0; referent_class Resented (nobody aggrieved to that class); uncelled alignment | B51.11, B39.20 (open) | WAITING:B51.11/B39.20 |
| seize | UNFORMED | f0/o0/a0/x0/r0; formed 0 (17 eligible; formed only under `all` rule) | B26.11, B23.04 (open) | WAITING:B26.11/B23.04 |
| speak | UNFORMED | f0/o0/a0/x0/r0; formed 0 (33 seated eligible own); referent_class Matter needs a live occasion at the actor's venue; H-948: formed 252 -> 5 at B25.06 | B28.31 reading, B28.34 (open) | WAITING:B28.31/B28.34 |
| succeed | UNFORMED | f0/o0/a0/x0/r0; formed 0; referent_class Office needs a vacant seat the actor has the title to | B32.14, B37p.03, B10.71 (open) | WAITING:B32.14/B37p.03 |
| surrender | UNFORMED | f0/o0/a0/x0/r0; formed 0: in `withheld_verbs` | B22.34, B23.14 (open) | WAITING:B22.34/B23.14 |
| knot | UNREACHED | f86/o0/a0/x0/r0; formed by 86 persons, offered to 0: no effect fn and not in resolvable_verbs(); `effect_decline_note` at verb_table.yaml:2779; no producer binds a partner | B35.30 (design-first), B35.24, B35.02 (open) | WAITING:B35.30 (formed by 86 persons, offered to none) |


## Patterns (observed)
1. 10 verbs are held OFF by one tuple, `withheld_verbs=("destroy_record", *ARMY_VERBS, "marshal", "surrender", "craft")` (engine/season/data/fixtures.py:1383), each "flip a separate declared mover": the plan names a flip for each (B22.21/.26/.34, B98.35, B26.10). That is the "turned off" class the ruling targets; the plan is the only justification.
2. Verbs blocked on a Jordan design call, not a build: `construe`, `interrogate`, `arrest` (H-951 (a)-(d)), `pardon` (B27.35 BLOCKED). `construe` has no build named anywhere open.
3. `knot` is formed by 86 persons and offered to none: formation work with no effect.
4. 18 verbs are offered and never attempted: the chooser never ranks them first (plan v14 §3.2, "a verb offered and never attempted").
5. Thin execution: `move` 2 of 82 attempts, `surveil` 1 of 8, `tie` 0 of 13; `migrate` 0 of 3.
6. Three live verbs feed a consumer that never executes: `challenge` -> `accept`, `petition` -> `carry`, `covenant`'s in-force reading (effects_information.py:337-340, "a reading nothing performs yet").
7. No LIVE verb's output was found with zero readers.
8. The spine world exercises no verb.

## Counts
By state (72): LIVE 29 · ATTEMPTED-NEVER-EXECUTED 7 · FORMED-NOT-ATTEMPTED 18 · UNFORMED 17 · UNREACHED 1.
By verdict (72): KEEP-ON 29 (3 with a non-executing consumer) · WAITING 43 (named batch or register row; of these 10 are switched off in `withheld_verbs`; 1, `construe`, has no build named and reads DELETE-CANDIDATE if H-951 (d) rules it out) · DELETE-CANDIDATE with no holder at all: 0.

## Tail: `corpus_run 0 --seasons 1` (the only corpus_run that completed; ~5 min, `python -u`, `timeout 900`)
143 hand-built cases, 1 season each: 143 distinct worlds, 130 distinct executed sets. **VERBS THAT EXECUTED 20 of 72**: accept, argue, challenge, commit, conceal, create_record, examine, fight, give, interview, lie, reconstruct, release, research, restore, surveil, tell, tie, train, utter. **VERBS ONLY REFUSED 3**: forge, survey, tend. **48 "foldable but never even attempted"** (list in corpus3.txt line 41). "EMITS AND WRITES NOTHING 9 rows" (examine, reconstruct, research, surveil, tell deposit-only by ruling; evade / defy, interview, lie, thread_read untagged). RANKING EXCLUDES `conceal`, `interview`, `train` (no celled axis).
Cross-read, realm (29 live) against corpus (20): six verbs execute only in the corpus (accept, fight, give, research, restore, tie); the union of executed verbs is 35 of 72; **37 verbs execute in neither** (list below). Corpus worlds are hand-built fixtures, so they show the effect body runs, not that the game reaches it.
Executed in neither: arrest, assign_troops, build, capture, carry, construe, craft, destroy_record, determine, disband_unit, discharge_troops, dispatch, exchange, forgive, form_unit, found, interrogate, knot, marshal, migrate, open_case, order_unit, pardon, raze, recruit, requisition, retain, revoke, sabotage, seize, speak, succeed, surrender, tend, thread_read, transfer, work.
