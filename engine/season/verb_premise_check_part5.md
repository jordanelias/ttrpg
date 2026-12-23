# Verb premise check, part 5: speech and inquiry

Part of `engine/season/verb_premise_check.md`; read that first.


Premise sentences are the blind ones in `O_blind.md`. Probe scripts: `probes_info/` (run with `/usr/bin/python3.11` from `/home/user/ttrpg`).
"Realm" is `build_realm(0)`, offers counted before and after ONE season (`forms_realm.py`, `realm_acts.py`). Hand-built acts show EXECUTES only.
Paths are under `engine/season/`.

### tell
**Premise:** A person tells another something they know; the hearer then holds it, sourced to the teller.
**Verdict:** holds up to link 3 then breaks -- EXECUTES, FORMS. Gates and delivery on success work; most tellings deliver nothing at all.
**Inputs:** eligibility `own`; operands `subject` (what it is about), `to` (hearer), `said` (his own claim), fanned over known persons and held claims by `decision/options.py::opening_set`; requires `own_ledger(subject)` and `with(to)` (`verb_table.yaml:2680` block); contest "a standing", proceeds `conversation`/abridged; roll takes the `argue` rank (`seam/wrappers/sigma.py:2580`, `rosters.yaml:4910`) against the hearer.
**Outputs:** no state written (`writes: []`); events `news.told` (+`confidence.broken` only when a circle is broken, `loop/resolve.py:927-933`) or `news.untold`; refusal `tell.refused`. Deposits: event claim (`loop/witness.py:1018`) and a told copy of the cell on everyone present except the teller (`loop/witness.py:1290-1431`). Read by: `queries/person_q.py::said_of` (retelling), `belief_contradicts` (:3258), a `claim_landed` question for the hearer.
**Ran:** `tell_lie.py`, 80 draws: Failure 63, Partial 10, Success 6, Overwhelming 1. Success: hearer gets `(Hh, stores:grain, 8) told_by p_low`; Partial drifts the number; Failure gives no content. Co-located bystander gets the same copy; a person elsewhere gets nothing. No act: nothing. Negatives: no claim, absent hearer, self, no `to` all `tell.refused`. FORMS realm: 0 offers at season 0, 77,078 (35 people) after one season; 10 attempted, 3 told, 7 untold.
**Findings:**
1. DEPARTS / DELIBERATE. An honest report of a firsthand fact is a persuasion contest, and on Failure (about 2 in 3 at base skill, `tell_odds.py`: 135/200) the hearer does not receive the words at all, so cannot hear and doubt them.
2. DEPARTS / STALE-PROSE. The row declares `capability: copying` (`verb_table.yaml:2684`); the roll does not read it. `copying 6` leaves the 200-draw distribution identical; `argue 6` changes it (77/15/48/60 F/P/S/O).
3. DEPARTS / BEHAVIOUR. The hearer's regard barely enters: hates the teller 140/25/30/5, loves him 137/24/33/6. known: H-267.
4. DEPARTS / DELIBERATE. Everyone in the room learns it, not only the hearer. known: row `counterparty_note`, `telling_privacy` shipped 0.0 (`data/fixtures.py:1363`).

### lie
**Premise:** A person says what they believe false in order to be believed.
**Verdict:** holds up to link 3 then breaks -- EXECUTES, FORMS. The false value is delivered as ordinary news and ranked against what the hearer knows; nothing can ever expose it.
**Inputs:** as `tell` (`verb_table.yaml:808` block); `said` comes from `person_q.lie_said_of` (:2593): a held number moved one drift step, or a truth value flipped; offer gated by `lie_offered` (True). Same contest and roll as `tell`.
**Outputs:** no state written; `news.told` / `news.untold`, `tell.refused`-shaped refusals; told copy to those present. Read by: as `tell`.
**Ran:** `tell_lie.py` 80 draws: Failure 59, Partial 9, Success 10, Overwhelming 2; hearer receives 12 (or 9) from a held 8. Negatives refused as for `tell`; no act, no claim. `speech_extra.py` 200 draws: hearer who saw 8 himself vs one holding nothing give the identical distribution (142/21/27/10); after a Success he holds his own 8 at 100 and the lie's 12 at 40, and `said_of` returns 8; no stance row on him, no event but `news.told`. FORMS realm: 0 then 22,698 offers (35 people); 7 attempted, 5 told.
**Findings:**
1. DEPARTS / BEHAVIOUR. "If exposed, trust drops": no exposure exists for a cell lie. No reader found (searched: `belief_contradicts`, `doubted`/`impeaches` (papers only), `confidence.broken` (breach of a confidence only)).
2. DEPARTS / BEHAVIOUR. Lying to a man who saw the truth is no harder than lying to a man who knows nothing (identical draws); only his ledger ranking protects him.
3. Narrow by design: only a nudged number or a flipped truth value; a lie about a deed cannot be told. known: H-357, H-198.

### speak
**Premise:** A person says something aloud to those present, who learn what was said and by whom.
**Verdict:** does not hold on the ordinary meaning -- EXECUTES, FORMS (docketed world only). It is a speech on a docketed matter; a cited speech files evidence, an uncited one only rolls.
**Inputs:** eligibility `own`; referent class `Matter` (from a docket claim or a sitting, `queries/world_q.py:950-981`); requires the DocketItem to exist (`verb_table.yaml:2514` block; venue not typed); optional `cites`/`answers` claims; contest "a matter", proceeds docket/audience, `argue` rank.
**Outputs:** `Record.stages` on the case file when citing: Failure `excluded`, the rest `filed` (`loop/effects_information.py:1048-1078`); nothing when not citing. Events `matter.turned/held/advanced/carried` (+`impeachment.failed`), refusal `speech.unheard`. Read by: stages by `queries/world_q.py::filings` and the sitting's exhibits (`seam/wrappers/sigma.py:1033`); events by the witness deposit only.
**Ran:** `speak_utter.py`: undocketed `speech.unheard`; 60 uncited speeches (48/5/5/2 F/P/S/O) changed no docket, stage or stance; co-located man gets `(p_mid, matter.turned)`, judge in another rung gets nothing. `speech_bands.py` 80 cited: excluded 55, filed 25. `speech_extra2.py`: determination after a cited speech 133 dismissed of 300 vs 140 without. FORMS: `speech_forms.py` gives the seat-holder who holds the docket claim two candidates (bare and citing); realm 0 offers (no docket).
**Findings:**
1. DEPARTS / WORD. Ordinary speaking to the room is not this verb; hearers learn a band name about a matter, never what was said. known: row `referent_class`, `writes_note`.
2. INERT (uncited) / DELIBERATE. `carried`, `advanced`, `held`, `turned` name four movements and move nothing. known: H-63 step-12 clause.
3. STALE-PROSE. Declares `capability: copying` (`verb_table.yaml:2518`); `copying 6` changes nothing, `argue 6` does (`speak_skill.py`).
4. A speaker standing in another rung is still drawn. known: `requires_typed_note` (venue not typed).

### utter
**Premise:** A person utters words (an oath, formula, declaration); those present hear them. (Blind block marks the word AMBIGUOUS; the tree means "state a held claim aloud to the room".)
**Verdict:** holds up to link 2 then breaks -- EXECUTES, FORMS. Words are spoken and a proposition is made at every band; the room learns the content only on a success.
**Inputs:** eligibility `own`; requires `own_ledger(subject)` (`verb_table.yaml:3494` block); operands `said`, `mood` (HOLDS from a claim-landed question, OUGHT from a need), `cites`; contest "a standing" against the room, no proceeding; `copying` skill, charisma vs will.
**Outputs:** mints `Proposition(prop:<act>)` at all four bands (`loop/effects_information.py:1856-1918`); events `proposition.uttered` (+`proposition.believed` Success/Overwhelming, only if someone else is present, `loop/resolve.py:982`); refusals `utterance.empty`, `utter.refused`. Read by: `decision/options.py` offers `commit`, `argue` and others on the new proposition; told copy on `proposition.believed` (`rosters.yaml: told_on_kinds`).
**Ran:** `speak_utter.py` 80: Failure 53, Partial 12, Success 13, Overwhelming 2. Bystander gets `(speaker, proposition.uttered)`; on Success also the cell, told_by; a person elsewhere gets nothing; alone, only `uttered`. Holding nothing: `utterance.empty`, no proposition. Computed act minted a HOLDS proposition (`speech_extra2.py`). FORMS realm: 174 offers (44 people) at season 0, 2,790 (41) after; 10 attempted, 4 believed.
**Findings:**
1. DEPARTS / DELIBERATE. On Failure and Partial the people standing there do not learn what was said (`told_on_kinds` assumption).
2. DEPARTS / WORD. Speaking aloud is rolled on the scribe's skill: `copying 6` moves F/P/S/O from 97/23/26/4 to 54/15/31/50; `argue` has no effect, the reverse of `tell` and `speak` (`speak_skill.py`).
3. An oath or formula of one's own cannot be uttered: the act needs a claim already held. DEPARTS / WORD.

### interview
**Premise:** A person interviews a willing, present other to learn what they know.
**Verdict:** holds up to link 3 then breaks -- EXECUTES, FORMS. Asking, declining and answering work when the two are together; the chooser mostly asks people who are elsewhere.
**Inputs:** eligibility `own`; referent `Person`, counterparty `subject`; requires exists, `with` (present), actor individual (`verb_table.yaml:2837` block); operands `on` (topic), `questioning` calm/press, `said` (asker's claim); contest "a standing", `inquiry` + attunement vs will.
**Outputs:** `Person.stance` -1 against the asker, only on `press` at the three engaged bands (`loop/effects_information.py:1132-1143`); events `interview.asked` (+`pressed` Overwhelming, +`disclosed` Partial), `interview.declined`; refusal `interview.refused` (not deposited). Read by: stance by `person_q.stance_toward` (:90) and the chooser/roll; `interview.asked` by `world_q.asked_questions` (:8481), which gives the questioned man a question to answer by `tell`/`lie`; `questioned_about` claim on him.
**Ran:** `questioning.py` 120: declined 70, asked 24, disclosed 17, pressed 9; the questioned man holds `questioned_about`, and his candidates include `tell` and `lie` to the asker. Negatives (absent, non-person, self, cohort asker): `interview.refused`. Press writes the stance row at all engaged bands, none on Failure (`questioning2.py`). FORMS realm: 58 offers (25 people), 30 (12) after; in one season 28 attempted, 24 refused, 4 admitted.
**Findings:**
1. INERT / COMPOSITION. 23 of those 24 refusals are because the man is in another place (`realm_acts.py`). `present` is a world-only fact, so the candidate is formed on anyone and refused at resolution; the refusal is in `undeposited_kinds`, so the asker holds nothing of it.
2. The interviewer learns nothing from the act itself; knowledge arrives only if the other then chooses `tell` and wins that draw. DELIBERATE (A-81), noted for the chain.
3. AMBIGUOUS / WORD. `interview.disclosed` is the ASKER passing his own claim to the questioned man (`rosters.yaml: told_on_kinds`), not the man disclosing; the asker's ledger reads `(questioned, interview.disclosed)`.

[CORRECTION: "answering works when the two are together" holds for hand-built acts only. In play 18 interviews were engaged, one reply was tried and none was delivered: the question the man was asked was never the first he answered (0 of 26 deliberations).]

### interrogate
**Premise:** A person with authority questions someone held, under pressure, to extract information.
**Verdict:** holds up to link 4 then breaks -- EXECUTES, FORMS (hand-built world only). Custody, seat and charge gate it and a confession weighs at the hearing; what is extracted is only a graded "confessed".
**Inputs:** eligibility `remit:determine`; referent `Detainee`; requires person, custody by the exercised seat, purview, a docketed charge (`loop/predicates.py:625` onward); `questioning` calm/press; contest "a proposition", proceeds `interrogation`; roll takes `argue` rank on both sides.
**Outputs:** `Record.stages` on the case file at the three winning bands (only for a founded claim where the charge names a deed, `loop/effects_information.py:1081-1158`), `Person.stance` on a press; events `confession.full/made/partial/withheld`; refusal `interrogation.refused`. Read by: the stage as a `confession` exhibit by the hearing (`seam/wrappers/sigma.py:1033`), proof weight `person_q.py:1016`.
**Ran:** `interrogate.py` 120: withheld 91, partial 11, made 15, full 3; custody and body unchanged. No custody, no charge, no `via`, non-remit actor: `interrogation.refused`. `confession_determine.py` 300: dismissal falls from 171 without a confession to 150 with one. FORMS: two candidates (calm, press) in the test world; realm 0 (no `detain`; known: H-226).
**Findings:**
1. A man whose ledger is empty "confesses" under a charge that names no deed (29 of 120). known: H-310.
2. STALE-PROSE. Row declares `capability: inquiry`; `inquiry 6` on either side changes nothing, the examiner's `argue 6` moves Failure 114 to 88 of 150.
3. DEPARTS / WORD. No information passes beyond the fact and grade of a confession.
4. STALE-PROSE. `loop/predicates.py:650` says a computed `utter` mints `OUGHT` only; it minted `HOLDS` here.

### examine
**Premise:** A person examines an object, body or scene closely and learns facts about it, leaving it unchanged.
**Verdict:** holds up to link 3 then breaks -- EXECUTES, FORMS. A scene (Site) only; a successful look teaches its state and finds a deed done there; a Partial look can report an impossible figure.
**Inputs:** eligibility `own`, `presence:<site>`; referent Site; requires the Site exists and the actor is present (`verb_table.yaml:2798` block); graded task (`rosters.yaml: graded_tasks`), `inquiry` skill, a live cover's quality as concealment (`seam/wrappers/sigma.py:775-783`).
**Outputs:** no state (`writes: []`); `finding.made` / `finding.none`, refusal `inquiry.refused`; `observes` deposits `condition` of the Site and `stores` of its rung (`loop/witness.py:1140-1216`, actor only); a trail is found through `modules/fieldwork` (`loop/resolve.py:1915-1925`, `epistemic.trail_of`). Read by: `condition` by `belief_contradicts` against `work`'s floor; `stores` by the same against stores thresholds; the trail claim like a witnessed deed.
**Ran:** `inquiry.py` 120: none 79, Partial 12, Success 22, Overwhelming 7; `inquiry 6` moves none to 40. Refused from another rung and on a missing Site. Before any act he holds nothing about the Site; a man elsewhere learns nothing. `trails2.py` 120 on a sabotaged Site: Success/Overwhelming learn the damage and who, Partial the damage only, Failure nothing. FORMS realm: 55 offers (43 people) then 1,647 (43); 2 attempted, 1 found.
**Findings:**
1. DEPARTS / BEHAVIOUR. The Partial lossy copy is not bounded to the condition scale of 1000 (`data/fixtures.py:325`): true 900, reported 463 to 1344, 88 of 220 above 1000 (`partial_condition.py`; `queries/person_q.py:2552-2559`). No register row found (H-155 covers the drift width).
2. DEPARTS / WORD. No object, body or document: a document is `research`, and no cause of death is read.

### research
**Premise:** A person researches a question in records and gains knowledge; the sources are unchanged and only they learn it.
**Verdict:** holds -- EXECUTES, FORMS. It consults one record that is at hand, tells him what it says and who has it, and catches a forgery.
**Inputs:** eligibility `own`, `presence:<site>`; referent Record; requires the Record exists and the actor is where it is (`verb_table.yaml:2933` block); `inquiry`, acuity and focus; the forger's cover as concealment.
**Outputs:** no state; `finding.made` / `finding.none`, `inquiry.refused`; deposits `held_by` (Success up), `content`, `holds`, and any trail on the record. Read by: `content` by the record-sourced operands, `record.forged` claims by `person_q.doubted` (its names stop being heard) and `impeaches` (exhibits).
**Ran:** `inquiry.py` 120: none 78, Partial 15, Success 21, Overwhelming 6; `inquiry 6` moves none to 32; the holder learns nothing; refused elsewhere and on a missing record. `trails.py` 120 on a forged sheet: 65 findings, all leaving the sheet doubted; 50 name the forger, the 15 Partial do not. FORMS realm: 7 offers (6 people) then 51 (21); 4 attempted, 3 found, 1 refused.
**Findings:**
1. Partial withholds `held_by` yet deposits `holds` about the same person, the same fact. known: `rosters.yaml: finding_terms` note (B24.34), deliberate.
2. A question cannot be researched, only a record he already stands beside. DEPARTS / WORD.

### surveil
**Premise:** A person secretly watches another person or place over time and learns what happens there, unnoticed unless spotted.
**Verdict:** holds up to link 2 then breaks -- EXECUTES, FORMS. A successful watch reports the stores at once and opens a season's watch that, as shipped, very seldom delivers a later deed.
**Inputs:** eligibility `own`, `presence:<rung>`; referent `Vantage`, the rung he stands in only (`verb_table.yaml:2980-2981`); requires Rung exists, present, individual; `inquiry`.
**Outputs:** no state; `finding.made` (the watch), `finding.none` + `watcher.seen` on Failure, `inquiry.refused`; observes `stores`, `held_by`; names hidden places below the rung (`epistemic.found_places`). Later deeds under the place reach him by channel `surveil` (`epistemic.py:725-782`, rate Overwhelming 1.0, Success 0.5, Partial 0.25, `data/fixtures.py:2141`). Read by: the witness deposit.
**Ran:** `surveil.py` 120: Failure 94, Partial 8, Success 16, Overwhelming 2; refused for a rung he is not in. `surveil2.py`, a gift under the place, 100 worlds per watch band, shipped rates: watcher holds it 9 (Overwhelming), 3 (Success), 2 (Partial), 0 (Failure, no watch). `surveil3.py` 200 Overwhelming: 17 with `notice_arm` on, 200 with it off. FORMS realm: 46 offers (46 people) then 45 (45); 5 attempted, 3 found, 2 seen.
**Findings:**
1. DEPARTS / COMPOSITION. A watch at rate 1.0 is then put through the passer-by's notice draw, one level harder because the channel is not presence (`epistemic.py:1033-1065`), so he misses about 9 deeds in 10. The test that pins the watch (`test_vm_phy_c_looking.py`) passes on one seed. No register row found joining `surveil` and `notice` (H-496 is the draw).
2. DEPARTS / WORD. He cannot watch a person, or any place but the one he stands in. known: `epistemic.py:389-391`, row `referent_class_note`.

[CORRECTION: the 200 in `surveil3.py` were `give` attempts, most of them refused, so most were no gift. Counting gifts only, the best watch saw 17 of 99 in the test world and 4 of 66 in the realm. The conclusion stands.]

### survey
**Premise:** A person surveys land or holdings to learn its condition.
**Verdict:** does not hold on the ordinary meaning -- EXECUTES, FORMS. It draws up a faction sheet; a survey of a place says who the holding faction is, nothing about the land.
**Inputs:** eligibility `own`; requires `own_ledger(subject)` and an individual actor, and the subject coheres under one faction (`verb_table.yaml:2602` block); `inquiry`, acuity and perception, plain task draw.
**Outputs:** `Record.exists` (kind `faction_sheet`, surveyor holds it; Partial empties members, holdings, seats; `loop/effects_information.py:1294-1392`); events `faction.surveyed`, `survey.failed`, `survey.refused`. Read by: the sheet's `proposition` and `head` answer `subject`/`to` (`rosters.yaml: record_sourced_operands.faction_sheet`); `forge` can copy it. No reader found for `members`, `holdings`, `seats` (searched: that roster; `faction_sheet`/`SHEET_KIND` in queries, loop, decision, seam).
**Ran:** `survey.py`, faction as subject, 100: failed 49, Partial 25, Success 19, Overwhelming 7; a held hearth reads the same way; surveyor gets the full sheet (two members, one holding, one seat) or the empty one. Never heard of it: `survey.refused`. A site, or himself sworn to nobody: failed or refused, no sheet (`survey_neg.py` 40 each). FORMS realm: 318 offers (44 people) then 1,837 (46); 2 attempted, 1 refused, 1 failed.
**Findings:**
1. DEPARTS / WORD. No size, yield, condition or defences; no presence at the place is needed.
2. INERT. Three of the sheet's five fields are read by no rule found. known: H-169.

### reconstruct
**Premise:** A person reconstructs what happened from the traces he holds, possibly wrongly; the past is unchanged.
**Verdict:** holds up to link 3 then breaks -- EXECUTES, FORMS. He names a doer from his own claims; the computed follow-up to assert it picks the wrong claim.
**Inputs:** eligibility `own`; requires `own_ledger(subject)`, individual (`verb_table.yaml:3044` block); forms only where his ledger names a doer, one candidate per suspect with `cites` (`decision/options.py:739-790`); `inquiry`, acuity and focus, demanding; extra independent roots are leverage.
**Outputs:** no state; `conclusion.reached` / `finding.none`, `inquiry.refused`; deposits `(victim, concluded:<deed>, doer)` to him alone, doer withheld at Partial (`loop/witness.py:1224-1233`). Read by: `tell`; `world_q.conclusions_held` (:6626), only after he has `utter`ed it.
**Ran:** `reconstruct.py`, two deaths and two suspects, 150: none 113, Partial 17, Success 16, Overwhelming 4; `inquiry 6` moves none to 48. No claim on the subject, or a cohort: `inquiry.refused`; no deed claim: nothing formed. Others learn at most that a conclusion was reached. FORMS realm: 0 then 2 offers (1 person); 0 attempted.
**Findings:**
1. INERT / COMPOSITION. After a Success the computed `utter` about the victim asserts `conclusion.reached` (the event claim, value True), never `concluded:person.died`; so `conclusions_held` stamps nobody and no accusation follows. Control: delete the event claim and `utter` asserts the conclusion (`reconstruct_utter.py`, this one world).
2. STALE-PROSE. `queries/world_q.py:6626` docstring says no computed act makes a `HOLDS` proposition; a computed `utter` did.
3. EDGE. A hand-built act with no traces still emits `conclusion.reached` (15 of 60) and concludes nothing; the chooser never forms it.

[CORRECTION: the computed `utter` never says who did it. It asserts `conclusion.reached` only where there are two suspects; with one it asserts the death itself. A computed `tell` does offer the conclusion where there are two suspects. In saved worlds people do hold knowledge that would form `reconstruct`, but not about the first question they answer (part 11).]

### thread_read
**Premise:** A person with the gift reads threads to perceive a hidden truth, at some cost.
**Verdict:** does not hold -- EXECUTES only; nobody is offered it (FORMS 0, withheld). A gated draw that finds what `examine` would find.
**Inputs:** eligibility `own`, `presence:<site>`; requires his own `thread_sensitivity` >= 30 (`verb_table.yaml:3013` block); capability none, will, plain task draw.
**Outputs:** no state, no cost; `finding.made`, `thread_read.failed`, `inquiry.refused`; no `observes`, so only a deed trail at that place reaches him. Read by: the witness deposit.
**Ran:** `thread.py` 150: identical at sensitivity 30 and 100 (failed 66, Partial 26, Success 40, Overwhelming 18); a reading of an untouched site teaches only that a finding was made. 29, or none: `inquiry.refused`. `thread3.py` on a sabotaged site: a winning reading learns the damage, and who at Success up. Realm holds 4 persons at or above the gate; 0 offers.
**Findings:**
1. INERT / DELIBERATE. Shipped in `withheld_verbs` (`data/fixtures.py:1476`), so no one forms it. known: the B26.06 note there, H-156.
2. STALE-PROSE (test). `tests/test_k3_thread_sensitivity.py::test_k3_a_the_gate_reads_...` asserts a gifted man forms it; calling its body raises `AssertionError (30, 'formation disagrees with the gate')`, and releasing the hold makes it form. Not run under pytest.
3. DEPARTS / BEHAVIOUR. Nothing Thread-specific is read, the depth of the gift changes nothing, and there is no strain. known for cost: H-85, H-239.
4. STALE-PROSE. `rosters.yaml` `inquiry_modules` note (near :5147) says this finding is ungraded and finds nothing; with `task_draw_arm` on it is graded and found the trail.

### conceal
**Premise:** A person conceals something (a fact, object, person or act) so others do not find or learn it.
**Verdict:** does not hold on the ordinary meaning -- EXECUTES, FORMS. It hides one thing: the actor's name on news of his later deeds.
**Inputs:** eligibility `own`; requires an individual actor only (`verb_table.yaml:285` block); `subject` is ignored; no skill, grace and focus, plain task draw.
**Outputs:** `Record.exists`: a `cover` naming the actor, quality 0 or 1 (`loop/effects_information.py:418-442`); events `cover.assumed`, `conceal.failed`, `conceal.refused`. Read by: `state/attribution.py::anchor_of` (:79-97, later events are about the cover's id, `seen.who` still names him), `person_q.doubted`, and the obstacle of an inquiry (`sigma.py:775-783`).
**Ran:** `conceal.py` 200: failed 99, Partial 33, Success 45, Overwhelming 23; nobody else learns of it; cohort refused. `conceal2.py`: a covered sabotage is anchored on the cover; a later successful `examine` still learns the doer and that he took a cover. FORMS realm: 467 offers (46 people) then 3,479 (42); 16 attempted, 5 assumed, 10 failed, 1 refused.
**Findings:**
1. DEPARTS / WORD. No thing, fact or other person can be hidden. DELIBERATE (the row is a cover identity).
2. COMPOSITION. Because `subject` is ignored, every referent offers the same act again (about 10 per person at season 0); the effect on which verb gets chosen was not measured. A failure is filed as `(subject, conceal.failed)`, about someone the act never touched.

### forge
**Premise:** A person forges a document, seal or token that passes as genuine.
**Verdict:** holds for papers -- EXECUTES, FORMS. An absent receiver reads it as genuine; research can catch it.
**Inputs:** eligibility `own`; referent `Paper` (a held exemplar of a forgeable kind), counterparty `to` (may be himself); requires exists, held by him, `to` is a person, individual (`verb_table.yaml:754` block); `copying`, agility and focus, plain task draw.
**Outputs:** a new Record copying the exemplar with the name it is about set to `to`, quality 1 at Success up and 0 at Partial (`loop/effects_information.py:1395-1421`); events `record.forged`, `forge.failed`, `forge.refused`, `scruple.overridden`. Read by: holders' content claims (operands), `research` trail, `person_q.doubted`, inquiry obstacle.
**Ran:** `forge.py` 200: failed 120, Partial 20, Success 46, Overwhelming 14; `copying 6` moves failed to 54. Not his exemplar, no such person, not a paper: refused; `to` already the true name: no new paper. A receiver absent at the forging read it and doubted it 0 of 49; one who had watched doubted it. `trails.py`: research of a forged sheet leaves it doubted on every finding. FORMS realm: 0 then 205 offers (16 people); 6 attempted, 4 forged, 1 failed, 1 refused.
**Findings:**
1. DEPARTS / WORD. Only the named person on a copy can be changed; no seal or token, nothing without an exemplar. DELIBERATE (B26.09).
