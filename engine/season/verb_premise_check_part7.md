# Verb premise check, part 7: office and authority

Part of `engine/season/verb_premise_check.md`; read that first.


10 verbs. Probes: `office_probes/office_*.py`.
Worlds: `governance_spine.build(0)` (a test fixture: 13 seats, one faction, all seats `appointed` / `rung_above_same_faction`), `build_realm(0)`, and the court world of `tests/test_proceedings_residue.py`. Band counts below are draws over distinct act ids in one fixed setup; they are measurements, not balance verdicts.
FORMS counts are `opening_set` over every person. One single season of `build_realm(0)` was run to get FORMS in a world with some history (not a FIRES measurement): in it, 3 `war.declared`, 1 `office.established` and 5 `office.unrecognised`, 1 `dispensation.issued` and 2 `dispensation.ignored`, 2 `compliance.withheld` and 1 `compliance.yielded`, `release` closed 3 edges, and nothing from confer, revoke, succeed, comply or warrant.
`run/aperture_4x3.txt` did not exist when this finished.

Common to all: eligibility is `loop/resolve.py:300-359` (a `remit:` verb needs the seat named on `Act.via`, held by the actor, not in custody); admission order is `resolve.py:420-517`.

### confer
**Premise:** a person with the right to grant an office gives it to an eligible person, who then holds it with its powers, publicly. (The row is bestowal; the "holds talks" sense in O is not this verb.)
**Verdict:** holds up to "the recipient holds it with its powers", then breaks at the recipient's say and at who hears of it. EXECUTES and FORMS.
**Inputs:** actor gate `remit:confer` through `via`. Operands: `subject` = the seat (an `Office` referent, narrowed to vacancy occasions, `decision/options.py:377-380`), `to` = a known person, the actor himself, or a held paper's addressee. Requires (`loop/predicates.py:122-223`): seat exists; has a conferral basis; term well formed; conferee is a living individual, not banned; `may_fill` (`state/gate.py:962-986`); nomination resolution for `nominated`; not himself across factions; not already the holder; incumbent has no live `commit`; `may_revoke` over an incumbent. Draw: charisma, `routine`, against the incumbent his ledger names (skill + will) or a stand-in (`seam/wrappers/sigma.py:1507-1526`).
**Outputs:** closes every live hold on the seat, opens the conferee's (`loop/effects_governance.py:134-171`); Partial gives a 2-season term (`:143-146`, H-611). Events `tenure.opened` / `tenure.closed`; Failure `appointment.resisted`; refusals keyed per clause. Read by `holders_named` and `vacant_named` (`queries/person_q.py:3105`, `:3199`); no named reader of `appointment.resisted` (extract grep).
**Ran:** positive: the seat moves and the new hold carries the seat's six remit acts. No-act: incumbent stays. Refused with the right clause: non-holder of `via`, former holder, other duchy's seat, superior's seat, own seat, ghost conferee, current holder, banned man, cohort. Same seed, same hash. FORMS: 0 at tick 0; after one season 9 candidates for 1 person (one of them a cohort guard, which the fold always refuses).
**Findings:**
1. The conferee has no say. Conferee will 1 and will 7 give identical results over 200 draws (24 S / 31 P / 9 O / 136 F both times), and conferring on yourself gives the same. What moves the draw is the incumbent being displaced (will 7: 183/200 fail). DEPARTS from "the other may decline" / COMPOSITION.
2. A vacant seat is "resisted" with nobody resisting: 107/200 Failures (`appointment.resisted`) with no holder and a stand-in opposite. DEPARTS / WORD.
3. The displaced incumbent learns of it in 11 of 60 landed conferrals (the appointee 60 of 60). DEPARTS / COMPOSITION.
4. A plain `confer` fills an `elected` seat (11 of 40 opened). known: H-292.
5. The computed act cannot reach most seats in play. known: H-207, H-203.

### revoke
**Premise:** the issuer or a superior takes an office back; it stops at once, the holder loses it and learns, past acts stand.
**Verdict:** the removal holds; what people then believe does not. EXECUTES and FORMS.
**Inputs:** actor gate `remit:revoke` through `via`. Operand: `subject`/`office` = the seat; optional `keeps` (hand-built only). Requires (`predicates.py:672-740`): seat exists; basis has a disposal; `may_revoke` (`gate.py:939-951`); `keeps` well formed; somebody holds it; carried motion where the basis needs one. Draw: charisma against the holder (skill + will).
**Outputs:** closes the hold; on an `appointed` seat at Success/Overwhelming also opens a permanent `ban` from the man to the revoking seat (`effects_governance.py:430-447`); Partial unseats without the ban; `keeps` narrows the grant instead. Event `tenure.closed`; Failure `revocation.resisted`.
**Ran:** positive (holder gone, ban on Success). No-act: holder stays. Refused: peer duke, subordinate upward, non-holder of `via`, no `via`, seat with no basis, already empty (`revoke.no_holder`). Banned man refused re-conferral (`confer.banned`). `keeps=['issue']` leaves him seated with `issue` only. Over 120 draws: 97 F, 16 P, 5 S, 2 O. Holder will 1 vs 7 moves it as expected. FORMS tick 0: 15 candidates, 4 persons; 12 distinct ones pass admission.
**Findings:**
1. **After an appointed revocation, witnesses and the revoker himself believe the REVOKER's seat is empty.** The ban edge is read as its two ends (`epistemic.py:113-114`) under the act's one kind `tenure.closed`, so they deposit `(lo_duchy_a, tenure.closed)`; `vacant_named(ledger, 'lo_duchy_a')` goes False -> True for the Duke while he still holds it (Success and Overwhelming). Control: the same revocation of an `elected` seat (no ban) and any Partial leave it False. INVERTED / COMPOSITION. Probe `office_banclaim.py`, `office_belief.py`.
2. The man revoked learns of it in 7 of 60 landed revocations, and in the run inspected had no question afterwards. DEPARTS / COMPOSITION (H-295 records the same for `seize`, not for this).
3. No lawful `revoke` is chosen in the realm. known: H-1222.

### succeed
**Premise:** a person with a claim takes a vacant office, and the office and its powers pass to him.
**Verdict:** holds up to "takes it", breaks at keeping it on a Partial. EXECUTES and FORMS (planted vacancy). AMBIGUOUS word: the "achieve a goal" sense is not this verb.
**Inputs:** eligibility `own`. Operand: `subject` = the vacant seat (or a dead man's estate object). Forms only on a seat whose `successions` title he holds and which his ledger names vacant (`options.py:370-373`). Requires (`predicates.py:227-253`): seat or estate; not banned; individual; `may_claim` (`gate.py:845-862`). Draw: charisma, `routine`, stand-in opposite (nobody).
**Outputs:** opens a hold on every vacant seat his title claims, lays down a title that only passes a seat, gives each other living title-holder a -1 stance toward the winner (`effects_governance.py:203-244`); Partial: 2-season term. Events `succession.claimed`, `tenure.closed`; Failure `succession.contested`. `succession.claimed` is read by `world_q.py:9637`, `:10172`.
**Ran:** after the King's `release` of `off_king`: heir claims (positive); no-act leaves it empty; refused on a held throne, non-claimant, non-seat, seat with no succession, and a second claimant once filled. Heir bands over 100: 27 O, 28 S, 13 P, 32 F. FORMS after release + witness: offered to the heir only (1 of 5 title holders; the other four had not heard).
**Findings:**
1. **A Partial claim destroys the claim.** The heir's title `off_heir` is closed in the same write, the throne hold carries `term=2`; at the third season the throne is empty, he holds neither, and `succeed` refuses him (`succession.refused`, clause claim); the Princess then takes it. Control: a Success claim is still held after three seasons. INVERTED in effect (claiming leaves him worse off for good than not claiming) / COMPOSITION. The two halves are each deliberate (B21.14, B21.16); H-611 records only the term length. Probe `office_succeed2.py`.
2. A claim nobody rivals can be `succession.contested` (32 of 100). DEPARTS / WORD.

### establish
**Premise:** a person with authority sets up a new durable office that others can then fill; duplicates are refused.
**Verdict:** holds; duplicates are refused by id only. EXECUTES and FORMS. (The "prove a fact" sense in O is not this verb.)
**Inputs:** actor gate `remit:confer` through `via`. Operand: `subject` = a rung he himself holds, strictly below the seat's rung, directly under it (`founds_over`, `queries/world_q.py:6786-6811`). Overlay keys are hand-built only. Requires (`predicates.py:374-495`), seven clauses. Draw: charisma, `demanding`, stand-in opposite.
**Outputs:** writes a new `Office` (post from the rung's kind, the founder's grant less `confer` and `revoke`, fewer on Partial) or a re-remit (`effects_governance.py:286-315`). Events `office.established` / `remit.changed` / `tenure.payload_set`; Failure `office.unrecognised`. No holder is seated.
**Ran:** positive: `off_count_lr_province_a`; no-act: none. Refused: not holding the rung, peer duke, two rungs down, own rung, non-holder of `via`, a remit cut on a held seat. Second founding on the same holding: draws, then `establish.refused` or `unrecognised`. Over 100: 2 O, 14 S, 18 P, 66 F. Follow-on: the founder is then offered `confer` on the new seat, and it can be filled. FORMS tick 0: 20 candidates, 3 persons; 14 of 20 distinct pass admission.
**Findings:**
1. A second "Count" is founded over a province that already has a seated Count (`lo_province_a` and `off_count_lr_province_a`, both Count on `lr_province_a`); nothing compares post and rung. AMBIGUOUS (a second seat, or a duplicate).
2. A hand-built overlay founding is a separate arm. known: H-291 (now checks purview).

### declare
**Premise:** a person with standing declares something formally and publicly, it takes effect, and those concerned learn.
**Verdict:** holds for one thing only, war. EXECUTES and FORMS.
**Inputs:** actor gate `remit:dispatch` through `via`. Operand: `subject` = a faction's Proposition. Requires: it exists (typed); the effect then asks: a faction not his own, with members; he is a member who may wage; not already at war (`loop/effects_information.py:1972-1978`). No draw (`brute: seat`).
**Outputs:** mints a WAR Proposition and the declarer's `commit` (`:1979-1986`). Event `war.declared`, public; refusal `declare.refused`. Read by `at_war` (`world_q.py:6923-6955`) through live commits of seated wagers.
**Ran:** positive: `at_war` False -> True; no-act stays False. Refused: again, own faction, a non-faction proposition, a person, no seat, non-holder. Ending it: the declarer releases his commit -> False; releasing one of his two waging seats leaves True, both -> False. The `release` of the war is offered to him. FORMS tick 0: 44 candidates, 13 persons, none on own faction or a non-faction.
**Findings:**
1. The row's words ("declare", `requires: the target is an existing Proposition`) cover any claim or status; only a declaration of war is admitted. WORD.
2. One public declaration reached 27 of 100 people, and 1 of the 3 seat holders of the faction declared on. DEPARTS from "those concerned learn" / COMPOSITION.
3. Only the declarer's side can end it (`at_war` needs a waging commit to that Proposition; only his was opened). AMBIGUOUS: no peace act for the target was found (searched: `at_war`, `side_in` note, `release` formation).

### issue
**Premise:** a person with power over others issues an order; a binding instrument exists, the addressee learns of it and can obey or defy; issuing does not itself perform it.
**Verdict:** holds up to "addressee can answer", breaks at "the draw means something" and "binding". EXECUTES and FORMS.
**Inputs:** actor gate `remit:issue` through `via`. Operands: `subject` = a Proposition he holds a claim of, `to` = a person the exercised seat commands, optional `form`. Requires: `to` is a person; command basis; claim in own ledger. Draw: charisma, `routine`, against `to`.
**Outputs:** mints a `dispensation` `{terms, to, at, force}` held by the issuer, at EVERY band including Failure, with three one-season stages (`effects_information.py:346-386`). Events `dispensation.issued` / `.ignored`. Content is proclaimed to whoever learns of it (`rosters.yaml:3386`). `dispensation.ignored` is counted against the issuer (`rosters.yaml:5656`, ARC-47's tally).
**Ran:** positive; refused with `issue.refused`: peer duke, superior, other duchy's man, ghost, self, no claim of the terms, non-holder of `via`. Over 80: 62 ignored, 11 S, 3 P, 4 O, a writ minted every time. Addressee then holds the terms and is offered `comply` and `evade / defy` on both a Success and a Failure writ. FORMS tick 0: 4 persons; 545 of 608 distinct candidates pass admission.
**Findings:**
1. **The draw changes nothing for the man ordered.** `comply` and `evade` outcomes over 80 acts are identical on a Failure, Success and Overwhelming writ (29/51 given/failed; 43/37 withheld/yielded). `force` is read only for covenants (`world_q.py:7070`) and for challenge and citation lapses (`loop/witness.py:1527`). So a decree announced `dispensation.ignored` is delivered, offered and obeyed like any other, while still counting as ignored. INERT and WORD / BEHAVIOUR. Probe `office_issue2.py`.
2. The writ cannot be withdrawn. known: H-259 (its "never lapses" half is stale: `comply` now lapses after the third stage).
3. Reach is by rung, not faction. known: H-261. The paper stays with the issuer. known: H-203. Shortfalls of forming against the fold: known: H-615.

### warrant
**Premise:** (warrant sense; the "vouch" sense is not this verb) a ruling authority empowers an officer against a named person on grounds; nothing happens to the target yet; execution is separate.
**Verdict:** holds up to "a warrant exists naming him", breaks at reaching the officer. EXECUTES and FORMS.
**Inputs:** actor gate `remit:issue` through `via`. Operands: `subject` = a docketed accused (`Docketed` referent), `to` = a commanded executor. Requires: as `issue`. Draw: as `issue`.
**Outputs:** the same `dispensation` as `issue` with `terms` = the accused (`effects_information.py:389-394`), minted at every band. Events `warrant.issued` / `.ignored`. Read by `warrants_for` (`world_q.py:5971-5996`), then `arrest`.
**Ran:** refused: peer duke, no claim of the accused, non-holder of `via`. Over 80: 62 ignored, 18 landed. Court world: 0 offers before a case is opened, offered to the Duke on the accused only after. FORMS realm tick 0 and after one season: 0. Downstream: nothing happens to the target at issue; `arrest` with it opens `detain` on the issuing seat.
**Findings:**
1. **A warrant never tells its officer whom to arrest.** `warrant` is not on the proclaimed list (`rosters.yaml:3386`, `dispensation: [issue, dispatch]`), so the executor learns `warrant.issued` but not the content and is offered no `arrest`. It works after a hand-over with `give` (arrest then offered). The control, an ordinary `issue` whose subject is the same man, delivers the content and offers `arrest` at once. DEPARTS / BEHAVIOUR (`issue` does the warrant's job better than `warrant`). Probes `office_warrant.py`, `office_warrant3.py`.
2. A Failed warrant arrests as well as a good one (11/40 made, 29 resisted, both arms). INERT `force` / BEHAVIOUR.
3. Grounds: a docketed case is asked at formation only; a hand-built `warrant` needs only a claim about the man. known: H-945 for the formation half.

### comply
**Premise:** a person does what an order addressed to him demands, and the obligation closes.
**Verdict:** does not hold as worded for a decree; holds for a travel order. EXECUTES and FORMS.
**Inputs:** eligibility `own`. Operand: `subject` = a writ (`Record.dispensation`). Requires: it is one; a claim of its terms in his ledger; a stage still unmatured (`world_q.py:9357-9364`). Draw: focus, `routine` plus how far the order leans against his pursuits.
**Outputs:** opens an `oblige` from him to the issuing seat (not if seatless, held by him, or already owed); if `at` names a place and he is an addressee, he travels (`loop/effects_migration.py:157-184`). Events `compliance.given`, `travel.ordered`; `compliance.failed`, `.impossible`. `compliance.given` is read by `suspicions` (`person_q.py:2731`).
**Ran:** positive: oblige opens; `dispatch` with `dest` moves him (23 of 60, the rest `compliance.failed`; content planted, since in that run the order's content had not reached him). Refused: unheard person, no claim, after the third stage. Over 60 by the addressee: 22 given, 38 failed. Issuer learns 30 of 30. FORMS: 0 at tick 0; 2 after one season.
**Findings:**
1. Obeying a decree performs nothing it orders; it writes an obedience edge and an announcement. known: H-260 (the "writes nothing" half is now stale), H-44.
2. A man who chooses to obey fails to more often than not (38/60), with nothing he lacks and nothing to perform. DEPARTS / DELIBERATE (the row marks the draw an assumption).
3. A writ can be answered any number of times: `comply` is still offered after `comply`, and `evade / defy` is accepted after it. DEPARTS from "the obligation closes" / BEHAVIOUR.
4. A man the writ does not name, who merely heard its terms (the sovereign included), can `comply` and becomes obliged to the issuer's seat; the addressee test is applied only to travel (`effects_migration.py:165-171`). Hand-built only: he is not offered it. EDGE, EXECUTES only.
5. With the issuer out of office it still opens an obedience to the empty seat. known: H-259.

### evade / defy
**Premise:** a person slips out of, or openly refuses, a binding order; the order stays unmet and consequences become possible.
**Verdict:** open refusal holds weakly; evasion does not exist; refusing is worse than ignoring. EXECUTES and FORMS.
**Inputs:** as `comply` without the unmatured-stage conjunct. Draw: grace and charisma, `routine`.
**Outputs:** no state (`writes: []`, no effect). Events `compliance.withheld`; on a lost draw `compliance.yielded`. Read by `suspicions` -> `recalls` (`world_q.py:5620-5647`): at 3 seasons of withholding the issuer gets a `revoke` occasion.
**Ran:** over 60: 32 withheld, 28 yielded. No state differs. Issuer learns 30 of 30. Suspicion 1 after one withholding (four in one season still 1, the ruled cap). FORMS: as `comply` (0, then 2).
**Findings:**
1. Ignoring the writ is free and strictly better than refusing: five seasons unanswered leaves no suspicion, no edge, no event about the man (only `term.matured`). DEPARTS / COMPOSITION.
2. `compliance.yielded` ("he gave way") changes nothing: no obedience opens and he may refuse again at once. INERT / WORD.
3. There is no covert evasion: one row, and the issuer learned of every one (30/30). WORD (the "evade" half).
4. A writ already lapsed (`comply` refused) can still be defied, and raises suspicion. DEPARTS / BEHAVIOUR (`requires: "as comply"`, and the `stage_open` conjunct is absent).
5. The recall it feeds has not been seen to fire. known: H-1222.

### release
**Premise:** a holder or creditor lets go what he holds (prisoner, hostage, obligation); the other is then free.
**Verdict:** holds as "give up what is mine"; does not hold as "set another free". EXECUTES and FORMS.
**Inputs:** eligibility `own`. Operand: `subject` = the object of a live edge he owns (`hold`, `commit`, `oblige`, `succeed`, `tie`, `knot`, `kin`). Forms only on such a referent (`options.py:386-401`), plus his own commitments (`:277-284`). Requires (`predicates.py:499-535`): owns a releasable edge toward it; not one a bench imposed. No draw.
**Outputs:** `until` on every such edge (`effects_governance.py:357-364`). Events `tenure.closed`, plus `commitment.ended` when a `commit` closes; `release.refused`.
**Ran:** resign a seat (positive; no-act keeps it); release a tie, a holding of land, an oath. Refused: another's seat, twice, captor releasing his prisoner, the prisoner himself, a lord releasing his sworn man. FORMS realm tick 0: 141 distinct person-subject pairs, all admitted: 110 commitments, 14 land holdings, 12 kin, 5 papers, 0 offices.
**Findings:**
1. A captor cannot release a prisoner and a lord cannot release a man from his oath; custody and oaths are the other party's edges (custody ends by `pardon` through the issuing seat). WORD.
2. Kinship can be released: one side's `kin` edge closes, the other's stays, and it is offered 12 times at tick 0. DEPARTS / BEHAVIOUR.
3. Resigning an office executes but was offered to nobody in either world at tick 0. INERT at FORMS (NOT OBSERVED beyond tick 0).
4. A sworn man walks away from his oath with only `tenure.closed`, no `commitment.ended`. AMBIGUOUS.
