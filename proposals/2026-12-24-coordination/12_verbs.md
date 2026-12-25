# Verbs: the work items, adjudicated

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing. An input to the stage-4 plan; merging it ratifies no row.

The verbs are not judged again here. This file takes the work items of the verb interrogation
(`proposals/2026-12-24-verb-interrogation/00_head.md` on `claude/epic-allen-o75h44` at `d9834fa17`: §4 faults 0 to 8,
§5 items W0 to W7 and T0 to T6, §6 the 75 rows, §7, §8), corrects them where `10_decisions.md` decides otherwise, and
gives each one row. "Change N" is the earlier verb design's (`proposals/2026-12-23-verb-design/02_changes.md` on
`claude/friendly-cannon-gku8qu` at `562c3a578`). "W-name" is a row of `02_verbs.md` §2b. Paths are under
`engine/season/`. M and X handles are `11_time.md`'s; C, V, O are `10_decisions.md`'s.

**Read for this file:** the interrogation's `00_head.md` in full; its `01_court.md` on `pardon`, `comply`,
`evade / defy`, `succeed` and its shared-fault list; its `03_force_goods.md` on `migrate` and `raze`; changes 2, 3,
13, 14, 21 of the earlier design; `02_verbs.md` §1, §2, §2b, §4, §5; `10_decisions.md` in full; `11_time.md` §1, §2,
§3, §5, §6; `04_operations.md` on L4 to L6. **Not opened:** the interrogation's `02_information.md`; any game code.
No function name here was checked against the tree by this file; each is as its source gives it. Nothing was run.

## 1. What L4, L5 and L6 must change

The interrogation agrees with every change these three sessions are building (its §6 rows and group files say "as
#772" for changes 3, 13, 14, 21, `succeed` and `pardon`). It overturns none. It adds the following, and nothing else.

**L4 (changes 21a, 21b, 21c). Build as briefed, with three constraints.**

1. **21a must not key on "has no location".** `11_time.md` M.D1 will make a person who is riding stand in no place.
   If 21a reads "a person with no location may set out for any place", a rider in mid-journey may then set out for
   anywhere. Key the relation on what happened: the person's place was closed by an event (the same fact 21b reads in
   `_ch_witness_key`). If L4 has already keyed it on absence of a location, say so in the pull request; M.D1 then owes
   a journey state that the relation can tell from homelessness.
2. **21c's narrowing goes on the row, read by one filter.** Fourteen other changes edit `decision/options.py::opening_set`
   (`02_verbs.md` §4a), and W-release, W-conceal and W-craft need the same shape ("offered only to someone who has
   X"). Build "the `migrate` row states a need; one filter reads the need", not a `migrate` branch in the function.
   The others then add a row value and stay out of the function.
3. **One row in `rosters.yaml: occasion_answers`, `uprooted` to `migrate`, and no other.** Only the first matching
   row counts for a situation. Report where in the list the row sits and which existing rows a hungry person also
   matches.

Not L4's: the same people trying `migrate` again after a refusal in one season (the interrogation's run: 136 tries
by at most 87 people) is change 9, in `loop/deliberate.py::_closed_by_refusal`. L4 reports the figure and leaves
it. `migrate`'s days (7 a leg) are T3. L4 and L5 both add to `queries/world_q.py::WorldReader` and
`data/requires.py`: **L4 merges first, L5 takes it in.**

**L5 (changes 3, 13, 14). Build as briefed, with four additions.**

1. **Change 3: one delivery route.** Deliver the warrant and the charge through the existing delivery block in
   `loop/witness.py` keyed by `rosters.yaml: read_to_addressee`, and through nothing else. The interrogation (§3.2)
   makes that block the one place where the road's days will attach (T3, M.D2). Do not reach the addressee by the
   realm-wide reach of `dispensation.issued`, `order.given` or `warrant.issued` in `epistemic.py`, and add no
   second fan. Add the one row `dispensation: [warrant, open_case]`; the peace row is change 17's, not L5's (C29).
2. **Change 13: "unanswered" is read from the roster of answers, not from two verb names.** W-construe will add a
   won reading to `rosters.yaml: writ_answers`, and M.D5 adds "put off" as an answer. A literal test for `comply`
   or `evade / defy` would count both as silence. The rest stands as V4: delivered and unanswered at the last
   stage counts once, as an open refusal does; never delivered counts nothing; the claim is private;
   `person_q.suspicions` is not edited. The deadline stays the paper's own last stage, in whole seasons (X24).
3. **Change 14: add the `stage_open` conjunct to `evade / defy`**, as `comply` has it. The interrogation found
   this missing from the earlier design: a lapsed order can be defied today. It is the same typed cell L5 is
   already editing. Test: a lapsed order cannot be defied.
4. **Change 14: `decision/choose.py::stance_referent` is the one owner of regard in obedience.** `11_time.md` X14
   and M.D5 name `settle_answers` for the same thing. They do not get a second regard term (`20_reconciled.md`).
   Keep the guard the ruling names: after the sign flip, defiance must still occur (0 in 40 was the earlier failure).

Not L5's: change 15 and V5 (the dismissal prompt) stay out, as briefed; they are W7. Do not put `brute: seat` on
`issue`, `revoke`, `confer` or `establish`: the interrogation withdrew that (§7.1; a lost roll is not re-rollable
within the season, so the ruled rolls stay). W-defy (a failed defiance leaves the order standing and says so) is
W4's follow-up, not this pull request.

**L6 (`succeed`, `pardon`). Build as briefed. Nothing changes; two tests are sharpened.**

1. **`succeed`:** keep the title when the win is provisional. The interrogation agrees. `02_verbs.md` §5 lists as
   unverified whether the gate admits a kept title, so the test is not only "the claimant still holds the title
   three seasons after a half win" but "and is offered the claim again when the short hold ends".
2. **`pardon`:** `brute: seat` stands; the interrogation kept it explicitly (§7.1). Test: no pardon is denied by a
   roll (`tests/test_in12_step9.py`). Keep `detention.ended` and `ban.ended` as the events written: O9 and
   `11_time.md` S3d read a lifted restraint to decide that a trouble is over. Lifts custody and a ban, never
   service; the verdict stays (O5).

Not L6's: an unlicensed pardon is refused by W1 in `loop/resolve.py::_fold`; L6 adds no decline path of its own.
Neither row gets a `time:` value yet (T1 adds the column). Nothing prompts mercy; report it, as briefed.

## 2. Corrections to the interrogation, from the decisions

| # | the interrogation says | decided | by |
|---|---|---|---|
| K1 | `order` is a value of the `time:` column on `issue`, `warrant`, `dispatch`, `revoke`, `confer`, `recruit` and the army six | An order is a relation read on each act, not a list of verbs in a new place. `order` is not a stored class. Those rows store the form they have (a written piece, or an act in person); the price reads O1's relation and charges an act aimed at someone under you no days and no count. | O1, C5, C13 |
| K2 | a `desk` class, free, for `open_case`, the calling half of `convene`, `pardon`, `declare`, `succeed`; asked of Jordan as question 1 | No `desk` class, and the question is not asked. Each of the five that makes a paper or an announcement is a written piece and counts (C6: "no words of Jordan's narrow it"). When it answers something brought to the actor (a petition, a complaint, a plea) it is a first reply and free (C7). A call to a sitting is an order when everyone called is under the caller, otherwise one written piece (X6). One that makes no paper and no announcement is own work of no days, by the interrogation's own rule that the form decides (§7.7). | C6, C7, X6 |
| K3 | T1 deletes `management_orders` | It is deleted, with the test that reads the empty list, by the day core (M.C), not by T1: three functions M.C rewrites read it. Nobody fills it first. | O1; the plan's DAYS-DATA/2 card |
| K4 | T3 converts the challenge window to days | Not converted. Terms counted in seasons stay in seasons. | X24 (`10_decisions.md` is silent) |
| K5 | W7 is one row at a time, each after its producer | Stands. The dismissal row is V5: after V4 (L5's change 13) and after the `revoke` repair in W5, with the threshold at three. No weight is tuned before the day core lands. | V5, V4 |
| K6 | `declare` is corrected by change 22; no work item carries it | Carried as V6, below the table. | V6, J1 |
| K7 | the person ordered spends days and never one of their five; `arrest` and `seize` never count, since each needs an order (§2, §7.4, §9) | Not adopted as the default. A meeting or fight held on an order spends one of the five of whoever holds it: R11 caps what a person starts, and the one carrying the order starts it (`11_time.md` X7, already in the plan's DAYS-CORE card). `10_decisions.md` decides neither way (O3 gives the days only). The answer to the order stays free; the deed costs what its own row says. It goes to Jordan (`20_reconciled.md`). | R11's words; X7 |
| K8 | verb names in §6 | No name in code changes; screen words only. | V7 |
| K10 | one required `time:` column on every verb row, from a closed list of twelve classes, with day lengths in `Fixtures` | The fact is stored once, in the `reach:` block the plan's card DAYS-DATA/1 already carries (how the verb reaches, its days, whether it is a small thing), keyed by verb and off the rows so that tracks editing rows do not collide with it. No `time:` column is added beside it. Day figures are that card's (X12), each a configured value. | `11_time.md` M.B2, X12; O8 |
| K9 | question 2 (a verb that sets a toll or a law) and question 3 (called-up villagers lose their labour) | Neither is built in this plan and neither is asked: both are new features, recommended by the interrogation itself as later work. `establish`, `marshal` and `order_unit` are the rows that carry C13's free cost fact today. | C13 |

## 3. The work items

"Writes" lists functions and roster keys the item edits. "Waits on" names items of this table, M rows of
`11_time.md`, and the running sessions. No test named here exists yet; each must fail on today's code first. Model
is Sonnet unless the row says why not.

| handle | what is built | standing | writes | waits on | test that would show it wrong | model |
|---|---|---|---|---|---|---|
| W0 | Game start-up stops importing a test tool: the army installer moves from `harness/` to `boot/` (change 19a). | rule (`04` Part D row 53); red on `main` today | `boot/realm.py` | nothing. `04_operations.md` §1.5 gives it to a repair session: confirm before assigning | `tests/test_boot_module.py` stays red | Sonnet |
| W1 | An impossible act is refused, never "failed": on a lost roll the fold asks the effect whether it would have declined (change 4 step 1); a typed relation only where that cannot serve (step 2). Covers `arrest`, `seize`, `declare`, `pardon`, `confer`, `conspire`, `retain`, `forgive`, the army six. | rule (`04` §C.4) | `loop/resolve.py::_fold`; then `verb_table.yaml: requires_typed`, `data/requires.py`, `queries/world_q.py::WorldReader` | lands alone. Step 2 after L4 and L5 (same `WorldReader`, `data/requires.py`) | an unwarranted `seize` on a losing seed reports "resisted"; or computing every effect moves `World.content_hash()` | Opus: one rule that 65 effect functions must satisfy, helpers untraced |
| W2 | A lost roll gets its own event kind on three rows, so it is not retried at once and a "no" stays a deed of the person who said it. Data only. | the interrogation's run (6 retries, these three verbs only) | the `give`, `oblige`, `conspire` rows of `verb_table.yaml` and the event-kind lists in `rosters.yaml` that name their refusal kinds | nothing; before T1 | a lost pledge is formed again in the same season | Sonnet |
| W3 | Acts in person ask presence, and nobody is approached who is believed absent (changes 1, 6). The road is a separate `move`; it is not part of the act. | rule (`04` §C.3); author | typed cells of the `arrest`, `speak`, `interrogate`, `seize`, `retain`, `conspire`, `exchange`, `work`, `carry` rows; `decision/options.py::opening_set`; `queries/person_q.py::present_persons`; `queries/world_q.py::_covenant_strength` | W1; L4 (holds `opening_set`) | an officer in another town is not refused for absence; or `interview` is tried on a fresh claim of absence | Sonnet |
| W4 | A paper addressed to someone reaches them by one route. In order: change 3 (L5), change 7 (only a paper marked as a warrant licenses arrest), change 2 alone (someone an act is done to does not roll to notice it; `dispatch` names its counterparty), then `served_at` for a spoken challenge, the addressee key on an account, W-dispatch, W-defy. | changes 3, 13: `ED-FA-0059`; the rest author | `rosters.yaml: read_to_addressee`, `warrant_sourced`, `record_kinds`; `data/rosters.py::check_record_verb_rosters`; the delivery block in `loop/witness.py`; `epistemic.py::notice`; the `dispatch` row; `loop/effects_information.py::_eff_warrant`; `queries/world_q.py::served_at`, `errands`, `warrants_for` | L5 for change 3. Peace by letter (change 17, C29) adds its row after | a distant officer does not hold the warrant's text; or the accused holds it too | Sonnet |
| W5 | No success is announced for a write that did not happen: `create_record`, `speak`, `revoke`, `succeed`, `discharge_troops`, `requisition`, `tend` (change 5). | rule (`04` Part D row 5) | `loop/effects_information.py::_eff_create_record`, `_eff_speak`; `loop/effects_governance.py::_eff_revoke`, `_eff_succeed`, `_eff_requisition`; `loop/effects_army.py::_apply` (discharge); `loop/effects_combat.py::_eff_tend` | L6 for `succeed`. `revoke`'s before V5's row. `create_record`'s before W4's addressee key | an account emits `record.taken_up`; or hearers of a dismissal believe the dismisser's seat empty | Sonnet |
| W6 | Units are built under the module's ceiling with no dice in the builder, and a siege can begin (changes 19b, 20). `surrender` is offered only after a siege can exist (C27). | author; C27 for `surrender` | `modules/mass_battle/armyrecord.py::_organise`; `rosters.yaml: march_postures`; `queries/world_q.py::occupying_faction`, `fronts_known`; `loop/effects_combat.py::_siege` | W0. A siege's length in days is M.D7 | a unit above the ceiling on any of ten seeds; or a besieged place cannot be surrendered | Sonnet |
| W7 | A reason to choose, one row at a time, each after the thing that produces its situation (changes 8, 11, 15, 16). First: `fabric` to `restore` (the only row shown to work). The dismissal row is V5. No weight is tuned here. | rows route: `ED-FA-0057`; each row author; V5 | `rosters.yaml: occasion_answers` (one merge owner, see `20_reconciled.md`); producers in `queries/world_q.py::questions_for`, `matters_awaiting`, `rungs_lacking` | per row: its producer. V5 after L5 and W5. Court rows after W4 and W-open_case. Army rows after W6 | per row, against three re-runs of the same season: the situated person does not rank the act in their first three, or the row displaces an act that had a reason | Sonnet, one session holding the key |
| T0 | The four amendments to the ratified rows, before any code. Same edit as `11_time.md` M.A and C11. | R3, R9, R11, R13, R14, R15, R23 | `architecture/meta/04_CODE_ARCHITECTURE.md` (§B.9, §C.1, Part D rows 17 and 51, §A.3 row 15); `holonic_ARCHITECTURE.md` | nothing | row 15 still reads "refused" when day work opens | coordinator; Opus reads the words |
| T1 | The per-verb time fact, refused at load when missing. **Its home is the `reach:` block of `verb_table.yaml` that the plan's card DAYS-DATA/1 (M.B2) already specifies, not a new `time:` column on each row** (K10): one fact, one home, one session. The interrogation's §6 supplies corrections to that card's values, listed in `20_reconciled.md`. `management_orders` is deleted by the day core (M.C), which rewrites its three readers. | R23; O1, O8; the classes are the interrogation's reading | `verb_table.yaml: reach`; `data/verbs.py` (`VerbRow`, loader); `data/fixtures.py`; `rosters.yaml: management_orders` and its reader in `data/rosters.py` removed; the one "under you" query (`queries/world_q.py::under`, card DAYS-DATA/2) | W1, W2. Merged with its first reader (T2) | a row with no value loads; or the same verb costs the same aimed at a peer and at a subordinate | Sonnet |
| T2 | The price returns days, a count toward the five meetings or fights, a count toward the five written pieces. What came to you (a question, a paper, a challenge) is an answer or first reply and counts nothing. A scene holds one class. A free scene does not use the pass's one release. Part of M.C. | R1, R2, R8, R11; C1 to C7 | `state/carriers.py` `Scene.cost`; `decision/budget.py::budget`; `decision/choose.py::pack_scenes`; `loop/deliberate.py::deliberate` | T0, T1; inside M.C's one session | a sixth started meeting is released; an answered petition moves the written count; a free order waits for the pass's release | Opus (M.C is one piece and not a Sonnet piece, `11_time.md` §1.3) |
| T3 | Days on the road and on what is sent: delay attaches once, at the delivery block; road days from one function; a bad throw slows a journey and only an obstacle turns it back; `march_cap_per_territory` deleted; the siege test in days. The challenge window stays in seasons (K4). Same pieces as M.D1, M.D2, M.B3 and the march half of M.D7. | R9, R23; V3, C9, C10 | `loop/effects_migration.py::_relocate`, `_eff_move`; `data/geography.py`; `loop/witness.py` delivery block; `decision/choose.py::make_ranker`; `data/fixtures.py` | T2, W4 | an order written on day 10 over two legs is known on day 15; a clear journey next door fails to arrive | Sonnet |
| T4 | Being held by long work (`surveil`, `work`, `restore`, `train`, `raze`, a siege, an order carried out), ripening as a paper's stages do. Same piece as M.D8. | R23; X4 | one state on the person in `state/carriers.py`; `decision/budget.py::budget`; `loop/matter.py::matter` | T3 | a 20-day job leaves its worker free to start something in another place | Sonnet |
| T5 | An order names a deed and a place, a named person carries it out and spends their own days, and army orders gain a recipient. An order to an empty post lapses and the giver learns why. Same piece as M.D5 with X22. Whether the deed uses one of the carrier's five is K7. | R12, R13; O3; `ED-FA-0059` | `decision/choose.py::settle_answers`; `queries/world_q.py::errands`, `writs_addressed`; the army rows of `verb_table.yaml` | T4, W4, L5 | an order takes effect with nobody's days spent; an order to a vacant office produces an act | Sonnet |
| T6 | A sitting called and held in one season; an office holder hears several callers a day by rung. Same pieces as M.D6 and M.D4. | R3, R9; C8, C10 | `loop/effects_governance.py::_eff_convene`; `loop/calendar.py::calendar`; `decision/budget.py::budget` | T3; change 8 (courts are called at all); M.B4 | a sitting called on day 10 is first held next season; a realm seat and a settlement seat hear the same number of callers | Sonnet |

**Carried from `10_decisions.md`, in no W or T item.** Each is one more row of the plan, built by one session.

| handle | what is built | writes | waits on | test | model |
|---|---|---|---|---|---|
| V1 | A case carries a hearing form; crown courts sentence to custody, church courts to a ban (change 23). | `_eff_open_case`; `loop/matter.py::dock_petitions`; `data/arrangements.py::kind_at` | change 8 (W7's court rows); W-open_case | ten rulings under two forms give one sentence | Sonnet |
| V2 | A person may lie about who did a deed (W-lie c). | `queries/person_q.py::lie_said_of`; `queries/world_q.py::contradicted_tellers` | courts ruling in play | no court ever rules against the wrong person because of a lie | Sonnet |
| V6 | Only the holder of a faction's head seat declares war (change 22). Default; J1. | `_eff_declare`; one predicate beside `state/gate.py::may_wage`; `world_q.py::war_targets`, `grievance_creeds`, `claim_creeds` | read with W6 and the peace change | a jarl declares, or the Confessor is refused | Sonnet |

**Who builds which, in the plan's tracks** (`workplans/valoria_workplan_v17.md` §5). W0: the `boot/` repair, then
ARMY. W1: REFUSE. W2: BONDS, with the `give` row handed to it by GOODS. W3: OFFER, and each row's cell by the track
that owns the row. W4: NOTICE. W5: the track owning each effect (COURTS, ORDERS, ARMY, GOODS, NEWS). W6: ARMY, then
WAR. W7: PROMPTS. V1: COURTS. V2: NEWS. V6: WAR. **T0 to T6 are not a second set of items: they are part 2's cards**
(ARCH, DAYS-DATA, DAYS-CORE, DAYS-ROADS, DAYS-WORK, DAYS-ANSWER), built on `claude/days-spine`. Part 3 schedules
none of them. The head's §5.1 names this file as `12a`, `12b`, `12c`; it is one file, `12_verbs.md`.

The single-verb corrections of the interrogation's §6 not named above (`W-carry`, `W-argue`, `W-capture` and the
rest of `02_verbs.md` §2b) are unchanged by this file and by `10_decisions.md`. Each rides with the W item whose
function it shares, by `02_verbs.md` §4a.

## 4. What this file did not settle

- K2 and K7 are readings of rulings, not rulings. K7 is put to Jordan in `20_reconciled.md`. K2 is decided here and
  may be overruled: its cost in play is that a judge who charges people of their own motion has five such acts a
  season, shared with their letters.
- The interrogation's runs are seed 0, one or two seasons, and none is a rate (its §9). The retry counts and the
  free-order trial show direction only.
- Whether `pardon` and `succeed` make a paper or an announcement was not read from code here. K2 gives the rule;
  T1's session reads the two rows and applies it.
