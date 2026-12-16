# The `riot` verb row: the design B38.84 builds (B38.51, D-18)

## Status: PROPOSED. Design only; resolves nothing at runtime (CLAUDE.md §0.05). The cells are content (D-19), Jordan's to correct at the merge. Every drafted value is `[ASSUMPTION; Jordan to correct]`; the revert for all of them is: drop the row, its roster members, its class and its term.
## Lane: WR (Batch B38: B38.51 designs, B38.84 builds, B38.88 switches the cohort restriction on). Source: `proposals/2026-11-12-subsystem-audit-suite/proposals/U5d_SE_cohort_heavy_moves_and_caste.md` edit 3 (A-56, A-80, A-81). The lines owed by ED-WR-0024 are R-23 part 2 and the parity round (`10_design_ruled_part4.md`) and R-15 (`10_design_ruled_part3.md`).
## Read against the tree at `42e8e5374`: `data/verbs.py::_load_verb_table`, the `verb_table.yaml` rows `sabotage`, `petition` and `migrate`, `queries/world_q.py::questions_for`, and `seam/wrappers/sigma.py::contest_input`.

**The source's cells, copied:** *"eligibility `own`, formed only by a cohort; subject a Site or a seat's rung of the place the cohort resides in; contested on the one ladder (pool: the cohort's body and weight; obstacle: the place's garrison condition, `settlements.fortification`, plus the composer's named terms); bands: Overwhelming and Success wear a Site and emit `riot.made`; Partial emits `riot.made` and wears nothing; Failure emits `riot.put_down` and writes the cohort's body. `riot.made` joins `UNREST_KINDS`. … What forms it: a cohort short at the last MATTER (`World._subsistence_shortfall`) or holding a grievance claim against the place's holder."*

## 0. Where this departs from the source, and which step of the CLAUDE.md §0 ladder decides it

- **D1. The subject is one Rung per (person, place), never a Site** (parity M2, R-23 part 2). *The place* is the rung of the nearest seat whose purview reaches where he stands: `world_q.seats_over(w, person_q.containing_rung_of(p))[0]`, read as that `Office.rung`. A hearth-homed cohort therefore riots at its settlement, which is R-23's presence requirement. Which Site the riot wears is the fold's choice (§1, `writes`). Decided by: the ruling.
- **D2. The row gets a class of its own, `Restive`, not `Rung`.** `Rung` is stamped by `places_named`, `larders_in_purview`, `war_fields`, `holdings_to_found` and others, and a `Rung` row forms on every one of them: that is fan-out over subjects, which M2 forbids. Decided by precedent: `Larder` (B12c.13), `Holding` (B21.08), `Resented` (B12c.08) and `Settlement` (B12c.14) were each split off `Rung` for this reason. The consequence for B51.11 is in §3.
- **D3. No actor conjunct for "formed only by a cohort".** Decided by supersession: R-15's in-play reading has canons, who are named persons, riot; R-23 names "a cohort or a hearth-homed commoner"; and the source itself says *"this plan limits cohorts only"*. Decided also by the architecture: `data/requires.py::REQUIRES_STEMS` has `individual` and no negation, so a cohort-only conjunct would need a new stem. The cohorts reach `riot` through B38.83's roster (`COHORT_MOVES`, "the one formation conjunct" of B38.51 (1)) and through the stamp. A named person is offered `riot` only where the stamp puts the place on his question.
- **D4. The presence test sits in the stamper, not in a typed conjunct.** `present_at` is exact-rung presence (`world_q.presence` reads a live `contain` whose object is that rung), so on the settlement it refuses a hearth-homed cohort, which is R-23's defect over again. No stem answers "stands at or under this rung". Residual: a hand-built act naming a foreign rung is admitted.
- **D5. The source's `settlements.fortification` is `world_q.fortification_of(w, rung)`** in the tree (garrison Sites' condition, in [0, 1]).
- **D6. Weight does not enter the pool** (§4, ruling 2).

## 1. The row (`verb_table.yaml`, at the end of the contested-physical block)

| cell | value | why the loader accepts it |
|---|---|---|
| `verb` | `"riot"` | must be unique |
| `public` | `true` (a riot is done to be seen) | required boolean (B11.65) |
| `stratum` | `"contested_physical"` (`raze`'s and `fight`'s) `[ASSUMPTION]` | must be in `STRATA`. `event_reach.from_stratum` maps only `binding_decision`, so this choice moves no reach |
| `difficulty` | `"demanding"` (`sabotage`'s level) `[ASSUMPTION; CALIBRATE]` | required on a rolled row; must be a `difficulty_levels` member |
| `capability` | `"none"`, with a `capability_note` (no skill covers it: `sabotage`'s note) | required on a contested row |
| `contests` | `"a task"` (shape (b): the bands write different cells) | the prize `rosters.yaml: contest_subsystems.prizes."a task"`; no `graded_tasks` route |
| `eligibility` | `["own"]` | one of the four kinds. `own` derives no `eligibility` refusal key |
| `beneficiary` | `"actor"` (the rioters act for their own redress) `[ASSUMPTION]` | must be a `beneficiary_kinds` member. `actor` is exempt from check (3) |
| `governing` | `[attr.body.strength, attr.body.endurance]` (the cohort's body) `[ASSUMPTION; Jordan to correct at BA1.13]` | `_check_governing_attributes` |
| `opposed_attribute` | `attr.spirit.will` (read by nothing: no one stands opposite in a task; `sabotage`'s note) | required on a `pool`-prize row |
| `referent_class` | `Restive` (D2) | must be a `referent_classes` value: **new member** (§2) |
| `requires` | `"the place exists"` | required prose cell |
| `requires_typed` | `all: [{form: existence, of: subject, kind: Rung}]` | `build_typed_requires`. Binds `subject` |
| `writes` | `Overwhelming: [Site.condition]`, `Success: [Site.condition]`, `Partial: []`, `Failure: [Person.body]` | each a `write_matrix.yaml` pair (`sabotage` writes `Site.condition` and `fight` writes `Person.body`, both by Act); the band set equals `emits`' band set |
| `emits` | `Overwhelming: [riot.made]`, `Success: [riot.made]`, `Partial: [riot.made]`, `Failure: [riot.put_down]` | the kinds reach `EVENT_KINDS` and `DEED_KINDS` by derivation, with no hand list |
| `emits_on_refusal` | `["riot.refused"]` (flat: a contested row keys one kind) | `riot.refused` is in no `emits:` column, so the two `riot.*` deeds stay deeds |
| `grade`, `source` | `"assumption"`; U5d_SE edit 3, B38.51, ED-WR-0024 | required |
| not set | `regard_sign`, `counterparty`, `brute`, `proceeds`, `scale` | J-6 forbids a private term. `scale:` is refused at load |

**The effect** (`loop/effects_economy.py`, a new `@effect_for("riot")` beside `_eff_sabotage`). The row writes, so `check_effects` needs either an effect body or an `effect_decline_note`.
- **Overwhelming and Success** wear one Site at the subject rung through `_fall` (`sabotage`'s accumulator, staged and clamped once). The fold chooses the Site: of the Sites whose `rung` is the subject, the highest `condition`, ties broken by id; it never draws `[ASSUMPTION]`.
- **Partial** writes nothing.
- **Failure** lowers the actor's `body` to the next `band_floors["body"]` floor beneath it. That is the hunger pass's ladder; the amount is content `[ASSUMPTION; CALIBRATE]`.
- **STOPS IF** a Success at a rung with no wearable Site is refused as a no-op write. The builder reports it and does not special-case it.

**Pool and obstacle** (A-5, A-6, A-7). The pool is `pool.faculty`: the governing body attributes, plus the existing `wounds` advantage source, which reads the actor's own body. No dice count is typed in the row. The obstacle is the one composer: `difficulty` (`demanding`), plus `opposition` at the untrained score, plus **one new member, `garrison`** = `Fixtures garrison_step × world_q.fortification_of(w, subject)`. It is bound in `sigma.py::OBSTACLE_TERMS` and read for the row offered to `Restive`, through a class test of `_guards_a_fabric`'s shape (never the verb's name). `garrison_step` is drafted at 1.0 `[ASSUMPTION; CALIBRATE; H NUMBER row]` and is not shipped at 0 (CLAUDE.md §0.2).

**Falsifier and control.** (a) A row missing `public:`, a band absent from one of `writes:`/`emits:`, or `referent_class: Restive` before the roster member exists: each is refused at import. (b) In a planted town at seed 0 with one cohort, a dice seed per band: Overwhelming or Success lowers exactly one Site's condition; Partial writes nothing and emits `riot.made`; Failure lowers the actor's body and emits `riot.put_down`. Control: the same town with no stamp forms no `riot` Candidate.

## 2. What forms it: the stamp (`queries/world_q.py::questions_for`)

- **One owner of the place**, `riot_place(w, p)` (name `[ASSUMPTION]`), which is D1's rule. A new held term `restive` (appended to `OCCASION_TERMS` and the splice) stamps `(riot_place, "Restive")` on a person whose own recent ledger holds a shortfall claim about where he stands. That test is `complaints_held`'s first half, **factored into one function that both read**. It is not read through `complaints_held` itself, whose `unfiled_matters` tail would withhold the stamp exactly while his petition goes unanswered.
- **The data edits:** `Restive` joins `rosters.yaml: referent_classes.values` and `occasion_only_classes.values` (only a term stamps it), and `data/verbs.py` gains `RESTIVE_CLASS` beside `RESENTED_CLASS`.
- **There is no `occasion_answers` row for `restive`** (J-6: a stamp is no lean). `complaint`'s row leans the same person toward `petition` at the shipped `occasion_steps`, so the chooser ranks `riot` against `petition`, `migrate` and `evade / defy` on their scores alone.
- **A grievance against the holder** (the source's second trigger) forms `riot` **only through B51.11's gathering** (R-23 revised: `aggrieved` is answered by `petition` alone).

**Falsifier and control** (B38.51 (1) and (2)). `test_riot_forms_one_group_per_place`: in a planted town with five Sites and a short hearth-homed cohort, the cohort's `riot` draw groups number 1 and the subject is the settlement's seat rung. Control: `petition`'s group count is unchanged with the row present or absent. Second falsifier: a person who is not short forms no `riot`.

## 3. Rosters joined in the row's commit

- **`cohort_moves.values`:** gains `riot`, in the same commit as the row. `data/verbs.py::_check_resolution_classes` refuses a member that is no row, so it cannot land earlier. The roster's note loses its "NOT a member until B38.84" sentence.
- **`UNREST_KINDS`:** `riot.made` joins it. `person_q.UNREST_KINDS` is an alias of `DOMINANCE_KINDS`, so the edit site is **`rosters.yaml: standing_routes.kinds.dominance`**, not `person_q.py`. Through that one roster, three readers move, as they did for `requisition.resisted` (B12c.13, the precedent): `stability` (B38.51 (5)), `reception`'s called-bluff erosion, and the `from_unrest: settlement` reach. Because the kind already has a reach there, `from_strife` adds nothing for it.
- **`strife_kinds.lists.opens`:** gains `riot.made`. `riot.put_down` stays out of every list, because no ruling names it there `[ASSUMPTION]`.
- **`tables.clocks.turmoil.feeders`:** gains `{kind: riot.made, sign: +1, weight: 1, actor_faction: any, against: any}` and the same for `riot.put_down`. Both outcomes of a contest of force count, as `field.won` sits beside `field.lost`. `check_clock_kinds` admits both, since the row emits them.
- **`tables.alignment.uncelled`:** gains `riot`, with the reason *"J-6: no lean"*. `_check_alignment_density` refuses a row that is neither celled nor declared uncelled.
- **No other term names `riot`:** no `pursuits` favours or opposes entry, no `done_to_holder`, no `covert_kinds` (it is public, so it leaves no trail; it is learned by presence and by the settlement reach).
- **`riot.put_down` is the cohort's deed, not the holder's** (B38.51 (5); A-81). The Event's doer is the act's actor, and the holder did no act. If the holder's suppression is to count against him, that has to be his own act (`arrest`, `fight`), not a band of `riot`.

**Falsifier and control** (B38.51 (5)).
- A planted `riot.made` and a planted `riot.put_down` each move a believed `turmoil` clock by +1.
- A witness's `stability` of the town falls by 1 for a `riot.made` whose claim subject is the rung. If, under `claim_subject_rules`, the Success claim is about the worn Site, `stability` counts only Partial; the builder records this and does not special-case it.
- Control: with the row reverted, the hash of B38.83 is reproduced.

**What B51.11's trigger needs from this row.**
- The gathering's place id is stamped **as `(riot_place, "Restive")` through `held_terms`**, from the same `riot_place` owner, **not as a plain `Rung` through `class_of`**. That amends B51.11's instruction (2). With a plain `Rung` stamp, `riot` never forms on it.
- With one owner, `_stamped`'s first-pair dedup keeps the shortfall stamp and the gathering stamp as one pair: one draw group.
- `occasion_answers.gathering: {answered_by: [petition, riot]}` is B51.11's to add. If B38.84 is HELD, `riot` leaves it.

## 4. The realm line, and the source's falsifier (B38.51 (6))

- **The realm line.** There is no gathering verb and no Event kind for one today, so the reading is 0. After B38.84 and B38.88, the count of `riot.made` + `riot.put_down` Events in `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2` reads **above 0 in at least one seed and not in every seed**. The `BUILT OUT` line for `riot` is quoted with the table's `n` (IS-A-08).
- **Falsifier:** *"a riot in every short town in every seed (a fixed outcome)"*. A count of 0 across every seed with the switch on means the row is inert, which is a failed gate and not a pass.
- **Control:** `cohort_moves_on` False with the row absent reproduces the hash.

**Rulings this design needs, each with the default it ships under:**
1. **Named persons may riot.** Default: yes, where stamped (D3). The alternative is a WORLD-ONLY `cohort` stem in `data/requires.py`.
2. **Cohort weight in the pool.** Default: none. The alternative is a weight addend registered in `seam/wrappers/pool.py::POOL_ADDENDS`, which would bear on every cohort act and not on `riot` alone.
3. **The garrison term.** Default: `fortification_of` (walls), as the source names. The alternative is to reuse the `watch` member (`guard_weight`, sworn men present), which ships at `watch_step` 0.
