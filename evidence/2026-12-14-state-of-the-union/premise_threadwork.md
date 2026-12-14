# PREMISE-CHECK SLICE: THREADWORK (working file; STEP 2 written before notes/code)

STEP 0. Premise [ASSUMPTION, rendered by orchestrator from CURRENT.md name "Threadwork"]: "A practitioner works a thread: they spend something of themselves (coherence) to change something in the world, the stronger the working the greater the cost, and a practitioner who works too much comes apart."
Scope: SLICE. Boundary: entry = any verb/effect/oracle call that works a thread; exit = practitioner's coherence + the world change.
Head: CURRENT.md row 28: `systems/threadwork/sim/` (oracle; Coherence per ED-WR-0010). Names seen in scoping: verb_table has `thread_read`, `tie`/`knot`; sim files coherence, collective, operations, opposing, params, rendering.

## STEP 2 table O (predicted, blind)
| # | O (ordinary expectation) |
|---|---|
| 1 | E9: a coherence number per practitioner, floor 0 / ceiling fixed; non-practitioners have none or cannot work |
| 2 | E1: only a practitioner may work; non-practitioner refused visibly |
| 3 | E2: one event, author+time, in the log |
| 4 | E4: the target changes in the direction worked; no working, no change (zero) |
| 5 | E8: coherence drops by the cost; the cost goes somewhere/has a name (no free working) |
| 6 | E4: proportion: strength k+1 costs >= strength k, strictly more somewhere; monotonic |
| 7 | E9/E12: at low coherence a hard-to-recover state (impaired, refused, unravelled), not a silent clamp; there should be a reachable exit or a deliberate permanent loss; at 0 workings stop or the practitioner is lost |
| 8 | E10: log shows who spent how much and what changed (causes[]) |
[GENRE] rest restores; a failed working still costs. (Written before notes/code were read.)

---
# STEP 7 REPORT

**VERDICT: the premise does not hold at season scale (ASSERTED: nothing in `engine/season/` or `modules/` reaches threadwork; FIRES never reached), and at the oracle's own scale it EXECUTES the first half only (spend, graded cost, coming apart) and stops short of "changes something in the world" (ASSERTED even there).**

STEP 0: premise [ASSUMPTION], SLICE, boundary as given; head `systems/threadwork/sim/` (CURRENT.md:28). O was written before notes/code (above).

## REACH (the first question)
- `import engine.season.loop.resolve` + `harness.probes` loads no `threadwork` module (`sys.modules` scan, `pc_threadwork/reach.py`: `[]`). No file under `engine/` or `modules/` imports `systems.threadwork` (grep); the one hit is a comment, `modules/mass_battle/battle_loop.py:456` ("rally/reform/threadwork remain empty"). `references/module_contracts.yaml:324-327` registers the module with `sim_module: systems/threadwork/sim/operations.py`, but no composition row (modules/ has no `threadwork/`); the engine's runtime reads only the `rosters.yaml:5122` `thread_operations` name list.
- 72 verb rows; rows with an `operation:` set = 0; rows writing `coherence` = 0; rows emitting `coherence.changed` = 0 (`pc_threadwork/rows.py`). `rosters.yaml:5130`: "NO SHIPPED ROW NAMES ONE YET". `verbs.py:231-233`: same.
- `Person` has no `coherence` attribute at all (`getattr` -> no attr, tiny_world); `write_matrix.yaml:217-223` row exists, `unproduced:` H-47/H-62; `world.py:1585-1595` refuses any writer but `Seam`; `hole_register.yaml` H-47 "row present, producer absent". `cast.py:87`/`rosters.yaml:1904`: `coherence` is an "unread key". Season `World` has no `practitioners` (hasattr False).
- Adjacent verbs only: `thread_read` (a read, TS>=30 gate; `verb_table.yaml:2648-2690`; its coherence cost is "NOT EXPRESSED HERE") and `knot` (writes `Tenure.since`, no producer, `:2765-2780`). Neither works a thread nor costs coherence.

## Link table, SEASON scale
| # | link | O | N says | C observed | verdict · cause | where / call |
|---|---|---|---|---|---|---|
| 1 | practitioner holds a coherence stock | a per-person number | "unread key" | no `Person.coherence` field; cast value is read by nothing | ASSERTED (waiting B35.10) | cast.py:87; rosters.yaml:1904 |
| 2 | standing to work | non-practitioners refused visibly | thread_read gated on TS | `thread_read` at TS 29/None: not formed, not resolved; TS 30/60: formed, `finding.made` | FOLLOWS (EXECUTES+FORMS, tiny_world) but it is a *read* | `pc_threadwork/tr.py`; test_k3 helpers |
| 3 | works a thread | one event | no row | no verb performs a working | ASSERTED (waiting B35.10/.11/.14) | rows.py: 0 rows with `operation` |
| 4 | changes the world | target changes | none | n/a | ASSERTED/UNREACHED | |
| 5-8 | cost, proportion, coming apart, feedback | | | no coherence writer; `coherence.changed` emitted by nothing | UNREACHED / ASSERTED | |
FIRES: `build_realm(0)`, 2 seasons: 4 of 86 persons have TS>=30; 30,594 events; `coherence.changed` 0; `thread_read.failed` 0; n=1 seed, so for `thread_read` firing this is NOT OBSERVED, not INERT (FORMS shown only on tiny_world). Seed 1 killed for load, not run.

## Link table, ORACLE scale (hand-built practitioners, `draw.seeded` keys, 300 trials per cell; `pc_threadwork/oracle.py`, `obj.py`)
| # | link | O | N says | C observed | verdict · cause | file:line |
|---|---|---|---|---|---|---|
| 1 | coherence stock | a number with floor/ceiling | a DISTANCE from equilibrium, two quantities (resting point + elastic); nothing depletes | starts 0, grows outward, no ceiling: resting point reached 87 after 40 Structural workings | DEPARTS-by-WORD, DELIBERATE (ED-WR-0010) · EDGE: unbounded after crossing | coherence.py:11-20; params unbounded |
| 2 | standing | stranger refused | Leap needs TS>=30; depth TS minima "read by nothing until CR-13 (B35)" | TS 0 Weaving at Structural resolves: pool 17, Failure, -3 coherence charged to a non-practitioner; TS 0 Leap refused | DEPARTS · BEHAVIOUR (WAITING B35.03) | params.py DEPTH_TS_MINIMUM; operations.py:243 |
| 3 | one act, author, trace | event in log | `OperationResult` + `CoherenceLogEntry` | returned and logged per actor | FOLLOWS (EXECUTES) | operations.py:93; coherence.py CoherenceLogEntry |
| 4 | changes the world | target changes | "reported, written nowhere" | a Structural Weaving wrote nothing to the world but the actor's `practitioners` entry (attrs diff False); `OperationResult` has no world field | ASSERTED · known limit confirmed | operations.py:98-103; no `world.` writes |
| 5 | spends self | coherence drops | cost by scale/degree | Success: Object 0, Personal 0, Relational -1, Field -1, Territorial -1, Structural -2, Foundational -2; Partial/Failure one more | FOLLOWS | params.py COHERENCE_COST_BY_SCALE |
| 6 | stronger = costlier | monotone | | non-decreasing, but FLAT in pairs (Object=Personal=0, Structural=Foundational=-2 at every degree; Ob 8 vs 13); Object/Personal Success is free | EDGE / DELIBERATE(?) [INTENT UNDETERMINED] | params.py:60-68 |
| 6b | Territorial scale | between Field and Structural | priced -1 | `DEPTH_OB` has no `Territorial`: Ob falls to default 1 (same Overwhelming 266/300 as Object), though priced like Relational/Field (Ob 3/5) | DEPARTS · BEHAVIOUR (EDGE: the obstacle for a bigger scale is the smallest) | params.py:44 vs :53; operations.py `DEPTH_OB.get(scale, 1)` |
| 7 | too much = comes apart | permanent, visible | elastic then plastic; crossing = "Coherence failure" | spirit-7/TS-90 Structural: crossed in 6 workings (7 rest, 6 elastic), Relational in 12; Object never in 400 (Fragmented, rest 0, 5 stress events); spirit-1/TS-30 Object crossed in 400. Rest after 10 seasons returns elastic 0 but rest stays 87; Mending refuses past the crossing | FOLLOWS (EXECUTES). Control: no workings -> no state (`get_state('nobody')` None) | coherence.py:104-110, 258-295 |
| 7b | consequence of coming apart | something happens | "NOT BUILT HERE ... no carrier" (§7.5) | a crossed practitioner keeps working: pool 26, resolves, -3 charged, no refusal, label only | INERT beyond the label · WAITING B35.18/.25 | coherence.py docstring "WHAT IS NOT BUILT" |
| 8 | recovery | rest restores | time + equilibrium | `recover(seasons=10, in_equilibrium)` returns elastic only; nothing in the sim passes seasons | FOLLOWS (EXECUTES); caller owed | coherence.py recover |

WORD: "coherence" runs opposite to its ordinary meaning (a distance, 0 = healthy; `game_constants.json` `coherence_bands`; the port's retired 10-0 track is a second ladder). DELIBERATE (ED-WR-0010).

## Play-back
A weaver of great spirit works a mountain-sized weaving; the mountain does not change, but the weaver is told he strains by two. After six such workings he has permanently moved off the human equilibrium and is labelled "Coherence failure"; resting does not bring him back, yet he can go on weaving with the same pool and the same penalty and nobody refuses him. A man with no gift for threads can do the same and is charged. In the season game none of this happens: no one is ever offered a working, the world has no field to hold his coherence, and the only thread act is reading. The premise's three halves (spend, change the world, come apart) exist as a numeric oracle detached from the world it should change.

## Proposed fixes (read-only; none applied)
1. Territorial: add `Territorial` to `DEPTH_OB` (and `DEPTH_TS_MINIMUM`) at a value between Field 5 and Structural 8, or drop it from `COHERENCE_COST_BY_SCALE`; behaviour fix with a test that asserts Ob rises with scale across all seven keys (falsifier: current Ob 1). Tuned value is Jordan's; the ordering is not.
2. Gate Weaving/Pulling/Locking/Dissolution/Mending on TS like Leap (B35.03 already owns "the depth gate's reader"); probe: TS 0 Weaving must refuse, not charge.
3. No change proposed to the oracle's world-effect gap until B35.10/.11/.14 build the host; do not build an effect writer ahead of them (scope).

## Inert / waiting / delete
- WAITING on B35-wr-thread (open; heads the WR lane, v14.md:256): season reach (B35.10 host + sole writer of `Person.coherence`), world effect (B35.11/.14), TS depth gate (B35.03), consequence of crossing (B35.18/.25), resilience gain (B35.20); `thread_operations` roster, `Operation` column, `(Person, coherence)` write-matrix row, `Person.coherence` cast key, `DEPTH_TS_MINIMUM`, `RESILIENCE_GAIN*`.
- INERT, no named holder in B35: `knot` (writes `Tenure.since`, no producer; B35.28 HELD on B35.30 design item, so waiting on that); Territorial Ob default (bug, not inert).
- DELETE-CANDIDATE: none found with no holder; I could not tell whether `modules/threadwork/` rename (B35.05) still stands under v14 (v12 text only; unverified).
