# premise-check: FIELDWORK / INVESTIGATION (SLICE)

**Verdict: the premise holds to link 5, then departs; "true or false depending on how well they look" does not hold as worded (a bad look finds nothing, never something false). Depth reached: EXECUTES at module scale and season scale, FORMS for all six inquiries, FIRES only for `examine`, `surveil`, `reconstruct`, `tell` (one realm seed, two seasons, so the rest are NOT OBSERVED, not INERT).**

PREMISE [ASSUMPTION, rendered from `CURRENT.md:29`]: "A person investigates a matter: they look, ask and follow a trail; what they find out is true or false depending on how well they look and who they ask; and they can tell others what they found, who may believe it or not." SLICE; boundary: entry verbs, exit claims/Events/hearer belief. O (the table of what a player expects) was written before any note or code was read; it is carried in the `O` column below.

**Where it lives.** `verb_table.yaml` has NO verb named `ask`, `question` or `inquire`. The six inquiry rows are `examine` (:2440), `interview` (:2479, the "ask"), `research` (:2572), `surveil` (:2610), `thread_read` (:2648), `reconstruct` (:2679); `tell` is :2322. None has an `effect_for` (grep over `engine/season`: 0): each writes `[]` and the finder's claims are minted at WITNESS (`loop/witness.py::_found_claims:427`), graded by `rosters.yaml: finding_terms:4809`. `modules/fieldwork/find.py` (34 lines) only maps band to terms over trail items the host projected (`epistemic.py::trail_of:336`, `seam/contest.py::find_trail:144`, called `loop/resolve.py:1833`); it says so itself ("THIN BY DESIGN", `find.py:20`). The real logic is the verb rows plus witness, not `effects_information.py` (no inquiry effect there) and not `queries/` beyond reads.

## Link table, season scale (fixtures: `probes.tiny_world`, `scenarios.trail_world`; realm `build_realm(0)`, 2 seasons)
| # | link | O (predicted) | N (notes) | C (observed) | verdict · cause | where |
|---|---|---|---|---|---|---|
| 1 | a person with ability to look | any person; zero skill rarely succeeds | pool from `inquiry` skill + perception/acuity | Success-or-better, shipped arm, n=40 per row: rank0 12.5%, rank2/attr3 32.5%, rank4 37.5%, rank6 55%, rank8/attr6 80% | FOLLOWS (EXECUTES; noisy, ordered) | `seam/wrappers/pool.py`; `pc_fieldwork/b_sweep.py` |
| 2 | a definite matter | nonexistent or absent target refused visibly | `requires_typed` existence | `examine` on `nosuch`: `inquiry.refused` | FOLLOWS | verb_table:2440 |
| 3 | act with standing | refused if not there | `present_at` conjunct | `examine` at a site elsewhere: `inquiry.refused`, read `present_at:p_low=False`; `reconstruct` holding no claim: refused. At FORMS: `surveil` formed for 46 of 86 persons, 8 attempts, 7 refused for presence ("last-read present_at=False": 6, no-read 1) | FOLLOWS at EXECUTES; DEPARTS at FORMS (BEHAVIOUR: formed then refused) | `verb_table.yaml:2610`; `H-75`, `H-943` already cover it |
| 4 | how well sets quality | ordered bands give ordered quality | bands: Partial withholds `who`/`held_by`; "depth has no carrier" (`rosters.yaml:4793`) | Partial 7 claims, Success 9, **Overwhelming 9, identical terms** (n=40, fixed arm); research Failure leaves 3 gating claims and `finding.none` | INERT at the top band (Overwhelming == Success), BEHAVIOUR | `rosters.yaml:4810-4812`; `a_research.py`, `i_module.py` |
| 5 | who they ask | asking a holder gives more than a non-holder | `interview` = draw to engage; the questioned answers by his own later `tell`/`lie` | unskilled asker engaged 10/60 (`declined` 50). Of the 10, all 10 questioned formed an answer (`tell`, `lie` or both); told value 12 landed with `chain=(p_mid,)`, conf 70; 30 `lie` attempts landed 0 | FOLLOWS at EXECUTES; source matters through what he holds | `test_vm_s2_c_case.py` world; `c_interview.py`, `e_lie.py` |
| 6 | true or false | a poor look can mislead | D-45 A: "no engine-authored wrong conclusions" (`workplans/valoria_master_workplan_v14.md:357`); reconstruct note says the wrong-conclusion half is unbuilt | every finding claim value is the true one; a Failure deposits nothing. Falsity enters only in the telling: Partial tellings of a true 12 landed 6..18 at the same confidence 80 as an exact Success (n=120: Success 19, Partial ~18, Failure 79) | DEPARTS from the words, DELIBERATE (ruling D-45) for the look; BEHAVIOUR for the telling (H-345 confirmed, no hearer-visible flag) | `witness.py::_told_value:205`; `k_tell.py` |
| 7 | finding in the finder's ledger | own ledger, with an Event and cause | FI-01/02 | `finding.made` Event `causes=['fi03_research_0']`; claims `holder=p_high`, firsthand/inferred (conf 63); no-act arm 0 such claims; same seed twice, equal `content_hash` | FOLLOWS (C control passes) | `j_ctrl.py` |
| 8 | tells others | needs a claim, a hearer present | `tell` typed `own_ledger`+`with` | refused without; executes with `said` carried; unskilled teller 79 of 120 `news.untold` | FOLLOWS | verb_table:2322 |
| 9 | "others" | a definite set | `counterparty: to` | one named hearer per act | FOLLOWS [GENRE: one hearer] | |
| 10 | hearer believes or not | graded by trust in the teller | `teller_weight` (`person_q.py:3392`), `told_weight` 0.5 | hearer holding own firsthand 3 (weight 0.75): told 12 weighs 0.35 hostile, 0.525 neutral, 0.70 trusting, so reads 3 in all three; unweighted reader reads 12 | FOLLOWS (monotone in regard); EDGE: at shipped 0.5 a told claim cannot overturn a held firsthand claim at any regard. No-prior-claim arm not run (unverified) | `d_belief.py` |
| 11 | shows in the world | log says who told whom | `news.told` | told claim carries chain `(teller,)`, conf 70 vs teller 80; whether it changes what the hearer then does: not run (unverified) | FOLLOWS | |

**Also confirmed.** `thread_read`: refused 30/30 with sensitivity None or 10; at 50 it executes (20/20: 12 `finding.made`, 8 `thread_read.failed`). Realm: 4 of 86 persons hold sensitivity >= 30, `thread_read` formed for exactly those 4, attempted 0. `research` formed for 5, attempted 0. `interrogate` formed for 0 (custody). `interview`: 6 attempts, 4 refused `present`, 2 `declined`, `interview.asked` 0. Realm Events (seed 0, two seasons): `finding.made` 1, `finding.none` 20, `conclusion.reached` 9, `news.told` 14, `news.untold` 8, `record.forged` 2, `record.given` 0.

## Link table, module scale (`modules.fieldwork.find.find`, called directly)
| # | link | O | C observed | verdict |
|---|---|---|---|---|
| M1 | no band, or Failure | uncovers nothing | `Findings(())` both | FOLLOWS |
| M2 | Partial | less than Success | terms drop `who`, `held_by` | FOLLOWS |
| M3 | Overwhelming vs Success | more | identical term tuples | INERT (as 4) |
| M4 | several trail items | stable order | sorted by `(emitted_at, event_id)` | FOLLOWS |
| M5 | no items | nothing | `Findings(())` | FOLLOWS |
No draw is taken (`find` has no rng parameter): the roll is the host's. The season-scale module path is reached only when a covert trail item exists: in `trail_world` (a hand `give`, as `HANDOFF_FI.md` says) it works; in the unscripted realm `record.given` is 0, so the module's trail branch is NOT OBSERVED to fire.

## Play-back (control P, `trail_world`)
"A forger drew up a false sheet of the Valorsmark's members and handed it to the investigator. The investigator studied the paper; at a good look she learned the paper was forged and by whom, at a middling one that it was forged but not by whom, and at a bad one only that the paper exists and that she was holding it. Nothing she learned was ever wrong. Told to someone who trusted her she might be believed; told to someone who did not, the listener keeps what he already held." The surprises: a bad look is silent, never misleading; and the best look is no better than a good one.

## Proposed fixes (read-only; none needs a ruling except where marked)
1. `finding_terms` (`rosters.yaml:4809`): give Overwhelming a term Success lacks (the note at :4793 admits "depth has no carrier"), or state in the premise that the top band is a tie. No holder found in `workplans/` (grep "depth has no carrier": 0 files).
2. Formation vs presence for `surveil`/`interview` (7 of 8 surveil attempts refused): owner `decision/options.py::opening_set`; covered by `H-75`/`H-943`, add no row. Test: realm count of `inquiry.refused` for `surveil` falls toward 0.
3. Partial telling (H-345): carry the drift in the hearer's confidence (`options.py::refracted_confidence`) rather than leave it at the teller's 80. Needs the lie/drift ruling H-357 read first.
4. Premise wording: replace "true or false depending on how well they look" with "more or less, depending...", citing D-45 (answered by ruling, no `needs_jordan`).
5. Stale prose: `scenarios.py::trail_world` docstring says Success-or-better is 1.95% a draw at the shipped arm; measured here 7 of 60 (12%) shipped, 25 of 40 fixed (different arms to its figures). Edit the docstring figures or drop them.

## inert / waiting / delete
- INERT, no holder: Overwhelming band on all graded inquiries (identical to Success, module and season); `thread_read` and `research` formed yet 0 attempts in the realm sample (NOT OBSERVED, n=1 seed).
- WAITING: interview completion and cost (`B26-fi-inquiry`, B26.01/B26.06; `B44f-fi-reach` B44.02 for `determine`); unopposed-inquiry obstacle never varies (H-429 -> B44.06); who-told-it on reach (B44.09, H-271/272); `thread_read` product (B35 per `fixtures.py` `withheld_verbs` note; not currently withheld).
- DELETE-CANDIDATE: none found; `modules/fieldwork/find.py` is thin but called; `ask`/`question`/`inquire` do not exist as verbs, so nothing to delete.

Scratch: `/tmp/claude-0/s/743960779744/scratchpad/pc_fieldwork/` (a_research, b_sweep, c_interview, d_belief, e_lie, g_six, h_thread, i_module, j_ctrl, k_tell, f4_realm).
