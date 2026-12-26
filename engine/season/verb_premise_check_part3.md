# Verb premise check, part 3: bonds and handovers

Part of `engine/season/verb_premise_check.md`; read that first.


Oracle: `O_blind.md`. EXECUTES = hand-built act on `probes.tiny_world`, folded through `SeasonDriver.resolve` + `encounter` (`tests/test_u7_remit.py::_fold`), `PYTHONHASHSEED=0`. FORMS = `opening_set` watched on `build_realm(0)` (100 persons), played seasons as noted (`bonds_forms.py`). Probes: `bonds_*.py` in this directory. File:line are under `engine/season/`. Band counts are over 200 act ids in fresh worlds unless stated. Event counts for the 2 seasons are whole-log counts from `bonds_forms2.py`.

### commit
**Premise:** A person pledges himself to a cause or undertaking; the pledge then binds and shows.
**Verdict:** holds — EXECUTES and FORMS; the edge is written, read, and breaking it is witnessed. One oddity: giving your word is a dice roll he loses about half the time.
**Inputs:** actor gate `own` (anyone). Operand `subject` = a Proposition-classed referent of the question he answers (`verb_table.yaml` `referent_class: Proposition`), also a Proposition named as `terms` by a writ addressed to him (`decision/options.py:356-376`); declined if he already holds a live `commit` to it (`options.py:454-457`). Requires: Proposition exists; `admitted` (rostered faction with members needs a standing admission, `queries/world_q.py:3149`). Draw: `spirit.will`, no skill (untrained `pool_default`), difficulty `plain` plus terms-against-own-pursuits and contrary pledges.
**Outputs:** one `commit` Tenure, actor to Proposition, `degree` = band (`loop/effects_information.py:2040-2090`). Events `commitment.made` / `commitment.failed` (lost draw) / `commitment.refused`. **Read by:** `ambitions` (`world_q.py:4742`, raises the next question), `members` (`world_q.py:3122`), faction strength via `commit_weight` (`queries/faction_q.py:251-259`), `covenant_in_force` (`world_q.py:7052`); `release` of it emits `commitment.ended`, weighed by `loop/witness.py:571` and creed deed cells (`rosters.yaml:6891`).
**Ran (`bonds_commit.py`):** positive: `commitment.made`, edge `('commit','p_low','prop:x', band)`, `ambitions` goes from `[]` to `['prop:x']`. Negative: no such Proposition → `commitment.refused`; a person as subject → `commitment.refused`; faction with a member and no admission → `commitment.refused`; faction with no member → joined. Bands over 200 ids: 23 Overwhelming, 47 Success, 34 Partial, 96 Failure (`commitment.failed`, no edge). FORMS: 44 persons, 832 candidates, 35 chosen over 2 seasons; whole log 3 `commitment.made`, 12 `commitment.refused` (refusing clause not read in the realm).
**Findings:**
1. AMBIGUOUS / DELIBERATE: a person's own pledge fails 48% of the time (96/200) at the plainest setting, because no skill covers it (`verb_table.yaml` commit `capability: none`; row note marks the draw an assumption, J-10 unanswered). The ordinary word takes only the person's will.
2. DEPARTS (hand-built only) / BEHAVIOUR: the fold does not refuse a second `commit` to the same Proposition; it opens a second live edge (`bonds_commit.py` "second commit to same": two identical `Overwhelming` edges). The person side declines it (`options.py:454-457`), so computed play does not reach it.

### covenant
**Premise:** A person makes a solemn mutual promise with another that binds both.
**Verdict:** holds up to "a paper is drawn up", then breaks at "both consent" — EXECUTES and FORMS. It is in force whenever both happen to have committed to its terms, even if the other side never heard of it.
**Inputs:** actor gate `remit:issue` (through a seat). Operands: `subject` = Proposition referent (terms), `to` = a person he knows (fanned), `form` = an `instruments.yaml` form the seat may grant (`decision/options.py:2040-2054`). Requires: `to` is a Person, `subject` is a Proposition. No presence or consent conjunct. Draw: Grace + Presence, untrained, `routine` plus lean of terms against `to`, and `to`'s regard. At Success or better it also sits a `negotiation` (`verb_table.yaml` `proceeds:`; not traced here).
**Outputs:** a `dispensation` Record `{terms, to, at, force = band}` held by the maker alone (`loop/effects_information.py:397-416`). No `commit` by either party. Events `covenant.offered` / `covenant.failed` / `covenant.refused`. **Read by:** `covenant_in_force` (`queries/world_q.py:7052-7078`), then `in_force` (`world_q.py:7126-7150`), strand conclusion (`world_q.py:9650`), breach weight (`loop/witness.py:571-577`). Tribute and army consumers are named in the docstring and not wired (known: effect docstring).
**Ran (`bonds_covenant.py`):** positive: `covenant.offered`, Record held by `p_high` only, `in_force` 0.0. Refused: seatless, a non-holder, covenant with oneself, `to` a rung, no such Proposition. Bands over 200: 123 failed, 29 Partial, 37 Success, 11 Overwhelming. Counterfactual: counterparty commits to the terms → still 0.0; maker commits too → 0.5, although the counterparty never held the Record. Both committed beforehand, then one `covenant` → in force at once (0.5), counterparty has no claim about the Record; his later `release` of the Proposition scores as a breach (`breach_strength` 0.5). FORMS: 17 persons; 38,325 candidates over 2 seasons (8,690 where maker and `to` already both hold a `commit` to the terms); 86 chosen; 7 `covenant.offered`, 11 `covenant.failed`. Realm after 2 seasons (`bonds_forms2.py`): 7 covenant Records, 4 in force, 0 held by their counterparty.
**Findings:**
1. DEPARTS / BEHAVIOUR: a covenant can be imposed on a man without his knowledge or consent. `_covenant_strength` asks only for a live `commit` on the terms from each named party (`world_q.py:7063-7072`); nothing asks that the commitment came after the instrument or that he holds it. Terms are any Proposition (a faction creed is one; the FORMS examples are creeds), so two members of a creed are in covenant the moment one drafts it. This happens in the built realm, not only on the fixture.
2. ASSERTED: the drawing-up binds neither party, the maker included (no `commit` minted; `bonds_covenant.py` "maker commit? []"). "Acceptance is the counterparty's own act" is by design (row note); the maker's own side also needing a separate drawn `commit` is what the word does not suggest.

### conspire
**Premise:** A person plots secretly with at least one confederate against someone.
**Verdict:** holds up to "a plot exists", then breaks at "with others" — EXECUTES and FORMS. Winning the first invitation makes a plot of one; the man invited gets nothing, and may not even know.
**Inputs:** actor gate `own`. Operands: `subject` = a seat-holder he rates below 0, or his plot's target (`world_q.py:7847-7868`); `to` = a person he knows. Requires: both persons exist, `to` not a cohort; no `with` conjunct. Draw: Presence vs `to`'s Will, plus his regard for the plotter and ties to the target.
**Outputs:** first win: a plot Proposition and the PLOTTER's `commit` (`loop/effects_information.py:2016-2032`), `plot.laid`; later win: the invitee's `commit`, `plot.joined`; loss `plot.refused`. **Read by:** `ambitions` (raises the plotter's questions on the target), `plot_targets`/`plot_held`, `sigma.py:1406-1440`.
**Ran (`bonds_conspire.py`):** positive: `plot.laid`, commits = plotter only; second win: `plot.joined`, invitee's commit. Refused: target holds no seat, invitee = plotter, invitee = target, invitee a cohort. Bands over 200 (stranger invitee): 167 refused, 33 laid. Invitee in another rung (`p_king` at R, plotter at Hh): `plot.laid`, and after WITNESS he holds no claim of it. Bystanders in the plotter's room do get the `plot.laid` claims. FORMS: 29 persons, 3,415 candidates, 124 chosen over 2 seasons; 8 `plot.laid`, 4 `plot.joined`, 34 `plot.refused`.
**Findings:**
1. DEPARTS / DELIBERATE (docstring `effects_information.py:2003-2007`): "cannot conspire alone" fails. The first act is a contest against a man whose yes produces no membership; `plot.laid` leaves one committed person.
2. DEPARTS / BEHAVIOUR: no presence requirement. A man can be approached, and "agree", from another place with no letter or messenger; `tell`, `tie` and `give` all require `with`. `verb_table.yaml` conspire `requires_typed` has only `target`, `party`, `individual`.

### oblige
**Premise:** A person puts another under an obligation (compels him, or does him a favour).
**Verdict:** does not hold — EXECUTES and FORMS as "the actor swears himself into the service of a seat"; nobody else is bound, whatever the act names.
**Inputs:** actor gate `own`. Operand `subject` = a seat his own ledger names (`Office` class, `verb_table.yaml`). Requires: `_req_oblige` (`loop/predicates.py:539`): a seat, `binds` admits him, he does not hold it, no live oath, not banned. Draw: Presence vs the Will of the seat's believed holder (stand-in if unknown).
**Outputs:** `oblige` Tenure owned by the ACTOR, object the seat, `degree` = band, term `oblige_term` (half at Partial) (`loop/effects_governance.py:581-629`). Events `duty.taken` / `duty.probation` / `duty.refused` / `duty.already` etc. **Read by:** `establishment_of` (obligee channel, muster), upkeep renewal (`effects_economy.py:301-362`), lapse at MATTER.
**Ran (`bonds_oblige.py`):** positive: `duty.taken`, edge `p_low → off_duke` matures at 4, `establishment_of` = `['p_low']`. Refused: not a seat, a person as subject, own seat, second oath. An act with `to: p_mid` by `p_high` obliges `p_high`; `p_mid` gets nothing. Counterfactual lapse: unpaid, closed at MATTER at tick 4. Bands over 200: 125 refused, 38 taken, 28 probation, 9 overwhelming. FORMS: 42 persons, 1,544 candidates, 64 chosen over 2 seasons; `duty.taken` 2, `duty.probation` 1, `duty.refused` 30.
**Findings:**
1. INVERTED / WORD: "oblige" binds the one who does it. The row's behaviour is "swear to a seat". Known: H-298.

### retain
**Premise:** A person takes another into his service, and the other agrees.
**Verdict:** holds up to "an oath to the seat is opened", then breaks at "the other consents and knows" — EXECUTES and FORMS, never chosen in the 2-season run.
**Inputs:** actor gate `remit:confer` (through a seat). Operand `to` = the Person-classed referent of his question. Requires: `to` is a person and not a cohort; no presence conjunct. Draw: Presence vs `to`'s Will, plus his regard and ties elsewhere.
**Outputs:** `oblige` Tenure owned by `to`, object the seat exercised (`Act.via`), term 4 (`loop/effects_governance.py:632-666`). Events `retain.accepted` / `retain.declined` / `retain.refused`. **Read by:** same readers as `oblige`.
**Ran (`bonds_retain.py`):** positive: edge `p_mid → off_duke`, `establishment_of` = `['p_mid']`. Refused: seatless, non-holder, self, cohort. Bands over 200: 178 declined, 22 accepted. A man in another rung (`p_king` at R, duke at S) is retained; after WITNESS he has no new claim at all, while the patron has `retain.accepted`. He can close it with `release` (hand-built). A man who already holds another seat is still retained. FORMS: 4 persons, 721 candidates, 0 chosen; the first three examples printed include two naming a guard cohort, which the fold refuses.
**Findings:**
1. INVERTED / BEHAVIOUR: a man can be sworn into service while elsewhere and never learn of it. The "agreement" is a die on his Will. `verb_table.yaml` retain `requires_typed` has no `with`; no claim reaches him (`bonds_retain.py` "new claims for p_king: []").
2. DEPARTS / EDGE: a person who holds another seat is taken without any bar (only the draw's `rival_tie` terms); O expected an exclusive prior bond to block. AMBIGUOUS between "a second oath is lawful" (`oblige` is many per person) and "he is already bound".
3. DEPARTS / BEHAVIOUR (minor): candidates are formed on guard cohorts although the row says an offer must not reach one (`bonds_forms.txt`, `ex retain`); only the fold refuses them.

[CORRECTION: the man is not told only when he holds no seat: a retained man who holds one (`p_npc_031`) is told.]

### forgive
**Premise:** A person who was wronged lets the grievance go.
**Verdict:** holds — EXECUTES and FORMS; never chosen.
**Inputs:** actor gate `own`. Operand `subject` = a referent he holds a negative stance row against, or a wrong (`decision/options.py` `own_stance_declines`, `opening_set`). No precondition. Draw: Grace, untrained, `routine` plus `grievance` and `scar` obstacle terms.
**Outputs:** `Person.stance` of the actor only: negative rows against `subject` removed (halved at Partial), a forgiveness mark appended (`loop/effects_combat.py:1307-1358`). Events `stance.moved` / `forgive.failed` / `forgive.refused`. **Read by:** `stance_toward`, `forgiven_since`, `deeds_judged`, `holds_dispute`.
**Ran (`bonds_forgive.py`):** positive: `('p_mid',-4,3)` removed, `stance_toward` from -10.0 to +2.0, other rows kept. Bands over 200: 123 failed, 31 Partial (-4.0), 46 whole. With nothing held, hand-built: `forgive.failed` on a lost draw (`forgive.refused` only on a won one). A forgiven man in another rung learns nothing. FORMS: 26 persons, 114 candidates, 0 chosen. Failure count with a stance grudge of weight -1x1, -4x3, -5x5, -40x5: 127/200 each.
**Findings:**
1. DEPARTS / BEHAVIOUR: a larger grudge is not harder to forgive when it is a stored stance row, which is exactly what `forgive` removes. `_grievance_of` reads `deeds_judged` over claims only (`seam/wrappers/sigma.py:1661-1676`), not stance rows. The deed-claim arm was not run here.
2. Never chosen: known H-340.

### tie
**Premise:** A person makes a bond with another.
**Verdict:** holds, one-sided — EXECUTES and FORMS.
**Inputs:** actor gate `own`. Operand `to` = Person-classed referent. Requires: actor an individual, `to` with him, known to him, no live tie already. Draw: Attunement (`copying` skill) vs `to`'s Will.
**Outputs:** `tie` Tenure actor→partner, `degree` = band, none for the partner (`loop/effects_information.py:2093-2115`). Events `bond.formed` / `bond.refused` / `tie.refused`. **Read by:** `person_q.tied` (`queries/person_q.py:3675`, trust in what the partner tells him), `tie_live`, `release`.
**Ran (`bonds_tie.py`):** positive: edge `p_low → p_other`, partner none; `release` closes it. Refused: second tie, partner elsewhere, unknown, self, cohort actor. Bands over 200: 167 refused, 33 formed. FORMS: 46 persons, 2,827 candidates, 39 chosen over 2 seasons; `tie.refused` 12, `bond.refused` 4, 0 `bond.formed` in the log.
**Findings:**
1. AMBIGUOUS / DELIBERATE: the partner can refuse (167/200) a bond that gives him nothing and that he does not hold (`04` §A.3 row 9, docstring `effects_information.py:2097-2099`). "Bond" reads as mutual.

### knot
**Premise:** A person ties a binding knot (a durable, mutual or Thread bond).
**Verdict:** does not hold — no depth; the row has no effect.
**Inputs:** actor gate `own`; `requires: —`; no operand binds a partner.
**Outputs:** declared `writes Tenure.since`, emits `bond.formed`; no `@effect_for("knot")` owns it. **Read by:** `queries/cache.py:98` indexes `knot` edges for the witness-key channel (`epistemic.py:576`); nothing opens one.
**Ran (`bonds_tie.py`):** `resolvable_verbs()` excludes it. A hand-built `knot` does not refuse, it raises `Unspecified` out of `resolve` (`loop/resolve.py:821`), with a `subject` or bare. `opening_set` still forms it (46 persons, 352 candidates over 2 seasons); the chooser's verb filter drops it.
**Findings:**
1. INERT, known: H-182 (Thread lane).

### give
**Premise:** A person gives something he has to another.
**Verdict:** holds for a paper or a piece of land, not for goods — EXECUTES and FORMS.
**Inputs:** actor gate `own` or `hold:<record>`. Operands `subject` = a Record or a rung he holds, `to` = a known person (also the addressee of a paper he holds). Requires: `held_by` actor, `to` with him, council licence for listed rung kinds. Draw: Charisma + Grace vs `to`'s Will, `plain` plus regard and unwelcome terms.
**Outputs:** actor's `hold` closes and `to`'s opens in one write (`loop/effects_information.py:1444` on); Partial adds `record.protested`, Overwhelming a +1 stance row in the receiver; a `challenge` gets its answer window. Events `record.given` / `rung.ceded` / `give.refused` / `give.unlicensed`. **Read by:** `hold_force`, the content deposit (receiver reads the paper), `covenant`'s acceptance, `challenge` service.
**Ran (`bonds_give.py`):** positive: hold moves `p_high → p_mid`; after WITNESS he holds `content:dispensation`. Refused: not holding, absent receiver, self, an office, `subject: grain`; a settlement → `give.unlicensed`. A held hearth → `rung.ceded`. Overwhelming adds `('p_high', 1.0, 1.0)`. Bands over 200: 159 refused, 41 taken (23 under protest). FORMS: 9 persons, 658 candidates (595 rungs, 63 Records), 4 chosen over 2 seasons; 1 `record.given`, 2 `give.refused`, 0 `rung.ceded`.
**Findings:**
1. AMBIGUOUS / EDGE: a stranger hands over a plain paper and is refused 80% of the time (159/200) with no grudge in play; the refusal still counts as service (row note).
2. WORD: money, grain or arms cannot be given: the object is a Record or a rung only, and stores move by `transfer`, to a place, never to a person.
3. Known: rung cession never executes in computed play (H-229); writs offered to absent addressees (H-300).

### transfer
**Premise:** A person moves goods he controls from one holding to another.
**Verdict:** holds up to "the amount moves and is conserved", breaks at "goods he controls" — EXECUTES and FORMS, never chosen.
**Inputs:** actor gate `remit:issue`, `own` or `hold:<store>` (any one; `own` admits everyone). Operands `from` = where he stands, or the seat's rung (`decision/options.py` `_derive_operand`, `treasury_of`); `to` = a `Needy` place; `kind`, `amount` = shortfall claim or fixtures (`grain`, 1). Requires: stores(`from`) >= amount; `to` a rung. Draw: Endurance vs `plain` plus distance.
**Outputs:** `_shift` both rungs; through a seat, renews `oblige` terms (`loop/effects_economy.py:301-362`). Partial moves half. Events `transfer.made` / `term.renewed` / `transfer.failed` / `transfer.refused`. **Read by:** the larder draw, `stores` claims, lapse of oaths.
**Ran (`bonds_transfer.py`, `bonds_upkeep.py`):** positive: asked 4, Partial moved 2, totals conserved. Refused: more than held, to itself, `to` not a rung. Through a seat a retained man's term went 4 → 8. Bands over 200: 96 failed (nothing moves), 34 half, 70 whole. `p_low`, standing at Hh and holding nothing, moved 30 grain from settlement `S` into Hh. FORMS: 13 persons, 263 candidates, all `grain` 1, 0 chosen.
**Findings:**
1. DEPARTS / BEHAVIOUR: no conjunct asks any authority over `from`. A hand-built act takes from any rung in the world; computed play narrows `from` to the rung the actor stands in or his seat's rung, which he still need not hold (`verb_table.yaml` transfer `requires_typed`; `bonds_transfer.py` "from a store that is not his").
2. AMBIGUOUS: moving one's own grain fails about half the time (96/200) by the draw.
3. Computed amounts were 1 grain in every candidate seen (known: H-94, H-121 fixtures).

### exchange
**Premise:** Two parties swap something each holds, both agreeing.
**Verdict:** holds up to "both halves move or neither", breaks at "both agreeing" — EXECUTES and FORMS.
**Inputs:** actor gate `own`. Operands `from` = where he stands, `to` = a `Market` rung he has stores claims about, `kind`/`return_kind` from those claims, amounts from fixtures. Requires: each side's stores cover its side. Draw: Acuity + Charisma vs `routine`.
**Outputs:** `_shift` both ways; the return is priced at `to`'s prices, not the `return_amount` asked, scaled by band (`loop/effects_economy.py:364-437`). Events `exchange.made` / `exchange.failed` / `exchange.refused`. **Read by:** `stores` readers; `exchange.made` as a forbidden deed in an instrument (`instruments.yaml:177`, "no trade on his own account").
**Ran (`bonds_transfer.py`):** positive: Hh gives 2 grain, gets 1 salt, both totals conserved. Refused with nothing moved: either side short, same rung. Bands over 200: 77 made, 123 failed; identical (77/123) whether `S` is unheld or held by an absent man who hates him. `p_low` at Hh swapped the stores of `S` and `R`, holding neither. Asking 30 salt for 2 grain returned 1. FORMS: 27 persons, 702 candidates, 1 chosen over 2 seasons, 0 `exchange.made` (known: H-1249).
**Findings:**
1. DEPARTS / BEHAVIOUR: the other side is never asked; whoever holds `to` has no say and no opposition. Known: the row's `difficulty_note` ("NOT BUILT: the holder's opposition and regard").
2. DEPARTS / BEHAVIOUR: as `transfer` finding 1, no authority over `from` (or over `to`).
