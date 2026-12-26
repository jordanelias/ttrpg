# Verb premise check, part 9: armies

Part of `engine/season/verb_premise_check.md`; read that first.


Run 2026-12-23 on the working tree at the repository. Worlds: `build_realm(seed)` (shipped fixtures: armies `mustered`, task draw on) unless said otherwise; acts are hand-built and folded through the real driver (EXECUTES). FORMS is `opening_set` over `questions_for`. FIRES not run here (`run/aperture_4x3.txt` was not present). Probes: `probes/army_*.py`. Paths below are under `engine/season/` unless they start `modules/`.

## Shared by the six army-record verbs (recruit, form_unit, assign_troops, disband_unit, discharge_troops, order_unit)

- One record per faction (kind `army`): `trained` (cohort, type, count), `units`, `doctrine`, `footing`. No place; "an army is where its commander is" (`queries/world_q.py:3763`).
- Admission: subject exists as `army` and the actor holds it (`verb_table.yaml` rows 3207-3460), then the actor's faction is the army's (`loop/effects_army.py:52-59`). The effect is the module's (`modules/mass_battle/armyrecord.py:719`).
- Draw: `capability: command`, `routine`, governing Charisma/acuity, no opponent. A failed draw writes nothing and emits the row's `draw` kind (`loop/resolve.py:795-797`). Neither realm commander has a `command` value at seed 0, so the untrained pool rolls; measured over 200 acts each with the commander `p_npc_020`: Failure recruit 108, form 115, assign 120, disband 118, discharge 118, order 111 (54-60%).
- A command with named payload is hand-built (or the menu, `harness/military_menu.py`); a computed act names none and is the doctrine's step (`armyrecord.step`, `modules/mass_battle/armyrecord.py:647`).
- FORMS, seed 0 at tick 0: the 2 commanders are offered all six (recruit and discharge twice for one of them), 0 other persons are offered any.
- Known: a detained commander still forms, disbands and orders (ran: `army.formed`, `army.disbanded`, `army.ordered`), while recruit and discharge are refused at the seat (`state/gate.py:1253-1262` via `_seat_grants`). Same class as known H-293, whose text does not list army verbs.
- The army roll is a Record: the commander can `give` it to a seatless faction member (ran: `record.given`), who then orders and disbands the army; a man of another faction is refused. Deliberate (`loop/effects_army.py:57-58`).

### recruit
**Premise:** A commander raises men into the army from people who can be spared, within what the place can give.
**Verdict:** holds - EXECUTES and FORMS; bounds and the cohort cap hold, but the built army is raised far above its own peace target.
**Inputs:** actor gate `remit:dispatch` through `Act.via` (`loop/resolve.py:333`) plus `may_levy` (seat of the army's faction, purview reaches the cohort's home, `state/gate.py:1326-1342`) and `raisable_by`; `subject` = the held army Record; payload `cohort`, `troop_type`, `count` (hand-built) or nothing (doctrine step); requires existence-army and `held_by`; limit from cohort weight and training Sites, other armies' claims counted (`armyrecord.py:757-767`); draw command/routine; Partial halves the count (`loop/effects_army.py:126-127`).
**Outputs:** `Record.subject_matter` (`loop/effects_army.py:91-93`); `army.recruited` / `levy.shirked` / `recruit.refused` / `recruit.unauthorized`. **Read by:** `under_arms` takes the men out of the cohort's labour (`queries/world_q.py:2022,2036`; ran: 500 men gave under_arms 1 weight unit); field order of battle (`seam/wrappers/mass_battle.py:216`); the Event's Observations feed the `muster_room` belief (`decision/options.py:694`).
**Ran:** Success/Overwhelming +40, Partial +20; at a winning draw, over cap and a one-person "cohort" `recruit.refused`; no `via` and detained `recruit.unauthorized`; payload-less step `army.recruited`. Cohort weight unchanged (men are counted, not removed).
**Findings:**
1. DEPARTS, COMPOSITION: the shipped `mustered` army is raised at full cap (`modules/mass_battle/troop_types/presets.py:51-99`, no footing factor) but recorded `footing: peace`, which the doctrine keeps at a quarter (`armyrecord.py:73`). Seed 0 Valorsmark: the discharge step wants 10,900 of 15,350 sent home while the recruit step wants 7,050 more (`muster_room` and `surplus` both True); the computed discharge took 15,450 to 4,550 (`army_probe.py`, `army_probe2.py`).
2. No consent from the people raised; the cohort's resentment/commitment terms ship absent (the row's difficulty_note). Recorded assumption.

### form_unit
**Premise:** A commander organises men into a new named unit.
**Verdict:** holds as "open a unit" (assign puts men in) - EXECUTES, FORMS.
**Inputs:** actor gate `own`; `subject` = held army; payload `name`, `troop_type`, `role` or nothing; requires army + held_by; draw command/routine; no men or equipment needed.
**Outputs:** empty unit (`modules/mass_battle/armyrecord.py:198-213`), `raw` on Partial (`:778`); `army.formed` / `unit.unformed` / `form_unit.refused`. **Read by:** field drops a unit with no men (`armyrecord.py:515`); `unformed` belief.
**Ran:** adds `probe2` with 0 men; duplicate name refused at a winning draw.
**Findings:** none.

### assign_troops
**Premise:** A commander moves men who are in no unit into a unit; none are made or lost.
**Verdict:** holds up to "the unit can fight", then breaks - EXECUTES, FORMS.
**Inputs:** actor gate `own`; `subject` = held army; payload `name`, `cohort`, `count` (negative releases) or nothing; requires army + held_by; draw command/routine; Partial moves half (`armyrecord.py:782`). No co-location needed.
**Outputs:** `trained` down, unit `assigned` up (`armyrecord.py:216-237`); `army.assigned` / `assign.balked` / `assign_troops.refused`. **Read by:** field (`armyrecord.py:502`); `unassigned` belief.
**Ran:** 60 asked: Success 60, Partial 30, totals by type unchanged; too many or wrong type refused; `-10` releases; doctrine step put all 10,450 waiting men into units.
**Findings:**
1. DEPARTS, EDGE (worst): the doctrine step pours every waiting man of a kind into one unit per kind (`armyrecord.py:628-636`) with no size ceiling and `validate` accepts it; the battle module refuses a unit over 10,000 (`modules/mass_battle/config.py:209`, `massbattle.py:136-150`), so the march is `march.refused` (`scale_gap`). 9,999 fight, 10,001 refused (`army_neg.py`). No row for it found in `hole_register.yaml` (searched `scale gap`, `MAX_TROOPS_PER_UNIT`, `10,000`). Shipped seed 4 has a 13,650-man levy unit and its commander's march is refused.
2. EDGE, COMPOSITION: the shipped preset folds these drawn verbs once each, so most men are never assigned: seeds 0-9, 79% of raised men sit in no unit and do not fight (seed 3 Valorsmark: 27,550 men, no unit) (`army_preset_seeds.py`).

[CORRECTION: two of seeds 0 to 9 ship such a unit (seed 2 Varfell, 14,000; seed 4 Valorsmark, 13,650), and only marches on a defended town are refused: unopposed ones go through.]

### disband_unit
**Premise:** A commander dissolves a unit; its men return to the pool, none vanish.
**Verdict:** holds - EXECUTES, FORMS.
**Inputs:** actor gate `own`; `subject` = held army; payload `name` or nothing (step: units under 80 men with none waiting); requires army + held_by; draw command/routine.
**Outputs:** unit removed, men and absent men back to `trained` (`armyrecord.py:240-252`); Partial returns half, the rest sent home as Observation `discharged` (`loop/effects_army.py:82`). `army.disbanded` / `unit.balked` / `disband_unit.refused`. **Read by:** `army.disbanded` kind: no reader found (searched engine and modules: write_matrix.yaml and effects_army only); the record is read by field and labour.
**Ran:** Success: 5,000 back to pool, totals unchanged; Partial 14,000 to 11,500; unknown unit at a winning draw `disband_unit.refused`.
**Findings:**
1. AMBIGUOUS: the draw is lost before the command is checked, so an order about a unit that does not exist reports `unit.balked` (as if the men refused) whenever the draw fails (`loop/resolve.py:795-797`; `army_probe.py` `db_nounit`; same for order_unit).

### discharge_troops
**Premise:** A commander releases soldiers from service; they become civilians.
**Verdict:** holds - EXECUTES, FORMS; one band is mis-scaled.
**Inputs:** actor gate `remit:dispatch` + `may_levy`; `subject` = held army; payload `cohort`, `troop_type`, `count` or nothing; requires army + held_by; unassigned men only; draw command/routine.
**Outputs:** `trained` down (`armyrecord.py:263-271`); `army.discharged` / `discharge.balked` / refusals. **Read by:** `under_arms` and the cohort cap; `harness/storybar.py:907`. No pay owed, no resentment.
**Ran:** Success -50; too many refused; no `via` unauthorized; doctrine step sent 10,900 home.
**Findings:**
1. DEPARTS, BEHAVIOUR: a named discharge is not scaled by the band: Partial sends all 50 home like Success, while recruit, assign and disband halve on Partial (`loop/effects_army.py:126-127`; `armyrecord.py:790-791`; `army_probe2.py`).

### order_unit
**Premise:** A commander gives a unit an order and the unit fights that way.
**Verdict:** holds - EXECUTES (season and module), FORMS.
**Inputs:** actor gate `own`; `subject` = held army; payload name + role/posture/target/standing_orders/post/officer, or strategy/commander_post/footing/doctrine alone, or nothing (doctrine step plus war footing, `loop/effects_army.py:199-203`); requires army + held_by; draw command/routine. No distance.
**Outputs:** unit row (`armyrecord.py:365-412`); Partial sets only role and posture (`:812-816`); `army.ordered` / `order.unheeded` / `order_unit.refused`. **Read by:** `to_order_of_battle` carries role, posture, target, standing orders into the field (`armyrecord.py:515-518`).
**Ran:** season: `hold` written; bad posture and unknown unit refused. Module scale: captured input of a real march, 60 keyed draws: unordered attacker routed 60/60; `posture hold` 54/60 with 5 reversals; `strategy envelopment` and `role None` changed nothing for one levy unit (`army_field.py`).
**Findings:** known: H-943 (orders obeyed automatically as shipped); H-361 (role menu cosmetic for a plain line).

[CORRECTION: the verdict holds for an order named by hand. The act the game forms names none, and none of 24 such trials succeeded.]

### march
**Premise:** A person leads a body of troops to another place, where it may meet a fight.
**Verdict (season scale):** holds up to "a body of troops" then breaks - EXECUTES, FORMS (0 of 13 `dispatch`-seat holders at build; 5 of 13 after the Crown declares war on Hafenmark). **Module scale** (`resolve_field` with the army's order of battle): holds - the units' strength and posture decide the field.
**Inputs:** actor gate `remit:dispatch` (custody refuses it); `subject` = a target of referent class `Field`; requires existence-Rung and `march.nth <= march.cap` (one march per territory per season); marchers = the seat's people present at the actor's origin (`loop/sides.py:66` onward), army units only if the army's commander is among a side (`seam/wrappers/mass_battle.py:216-245`); defender `field_defender` (`queries/world_q.py:6341-6354`); payload posture storm/besiege; draws are the field's.
**Outputs:** on arrival marchers' `contain`/`travel_leg`; loser `body`, `stance` rows; army rows' losses; treasury ration; `march.declared`, then `field.won/lost/unopposed/drawn`, `army.arrived`, `siege.pressed`, `person.died`, or `march.refused` (`loop/effects_combat.py:790` onward). No title moves (deliberate). **Read by:** cap counter (`queries/world_q.py:3634`), storybar, field_scene, telling.
**Ran:** enemy town with nobody there: `field.unopposed` + `army.arrived`, 7-8 people move, army rows unchanged. Contested `set_s_036` with army: `field.lost`, levy 5,000 to 1,739 in line + 3,253 absent. Negatives: non-seat, no via, detained, hearth, person target, own town where standing, second march same territory: all `march.refused`.
**Findings:**
1. INVERTED-looking, COMPOSITION (worst): having an army makes the march weaker. With an army the commander's side is only its assigned units and the marching people are not counted; seed 0 the same march is `field.lost` with the army (5,000 levy, 10,350 raised men unassigned) and `field.won` with no army record (headcount 11 people = 11,000 troops vs 6,000) (`army_field.py`, `army_withwithout.py`; 1 flip in 5 seeds, the rest lost both ways or refused). When no unit holds men the side falls back to the headcount line, so 23,000-27,550 raised men field nothing (seeds 2, 3).
2. DEPARTS, BEHAVIOUR: march needs no troops. A lone seat holder (`p_npc_005`, a covert riskbreaker) marched on `set_alt_1` against 3 defenders: `field.lost`, his body to 1 (`army_custody.py`). O predicted "no troops -> refused".
3. EDGE: an over-size unit refuses the march (see assign_troops 1), and the refused march still uses up that territory's one march for the season (`march.nth 2 > cap 1`, `army_misc.py`).
4. No time or distance: the farthest town on the containment ladder is reached in the same season (`army_march.py`: `set_s_037`, tick 0). Adjacency is gone (H-186 names its retirement); the only cost read is the field ration and the travel leg on the person's budget. ASSERTED for "over time, consuming food".
5. Cohorts (the soldiers) never move; "an army is where its commander is" (`seam/wrappers/mass_battle.py:223-228`). Deliberate and documented.

[CORRECTION: the flip does not reproduce at `set_s_036`, where the march is lost with and without the army. It does at `set_alt_1` and `set_s_018` in the unchanged seed 0 world. Over eight world seeds an arm, opposed marches won 33 of 72 with the army and 62 of 72 without; seeds 1 to 3 gave the same result in both arms.]

### marshal
**Premise:** A commander gathers troops and makes them ready to fight. (What the row does: leaves a standing order about a place.)
**Verdict:** does not hold - EXECUTES and FORMS (0 at tick 0; 6 candidates after one planted `march.declared` claim: 3 `retreat_at` values x 2 seats), but nothing is gathered and the order changed no fight I ran.
**Inputs:** actor gate `remit:dispatch` through `Act.via`; `subject` = a front, a place a `march.declared` claim in his own ledger names (`queries/world_q.py:6372`); requires authority (purview); payload `retreat_at` in none / 0.5 / 0.25; draw `plain`, no capability, governing acuity+charisma, no opponent. No troops or army needed.
**Outputs:** a `standing_order` Record `{at, retreat_at}` held by the marshal (`loop/effects_information.py:498`); `order.marshaled` / `marshal.failed` / `marshal.refused` / `marshal.unauthorized`. **Read by:** `world_q.standing_order` (`queries/world_q.py:3964`), then `seam/wrappers/mass_battle.py:311,367`, then `modules/mass_battle/massbattle.py:214`. The army record is not touched.
**Ran:** 100 acts: 50 failed, 50 orders held; no `via` and outside purview: `marshal.unauthorized`; army record equal before and after; a `retreat_at` outside the set raises `Forbidden` at a winning draw (hand-built only).
**Findings:**
1. INERT, DELIBERATE: a side that holds an army, or faces one, never applies the order: `modules/mass_battle/massbattle.py:1042-1043` builds both sides without `retreat_at` (its docstring says so). A real march with armies, 20 draws each of no order / none / 0.5 / 0.25: identical (`army_marshal_field.py`). The shipped worlds have armies.
2. INERT, BEHAVIOUR: between headcount sides, no order, 0.5 and 0.25 gave identical outcomes and survivor shares (weights 6v6, 12v6, 6v12, 8 draws each; the no-army march input, 20 draws each). Sides rout with 86-99% of their men left, so the trigger at half or a quarter was not reached at these sizes (`army_retreat2.py`, `army_marshal_field.py`).
3. INERT, EDGE: the attacker's order is read about the march's origin (`seam/wrappers/mass_battle.py:367`), but `marshal` is offered on a front, which is the march's target. Ran: order about the target, the attacker's field got no order; order about the origin, it was read (`army_retreat2.py`).
4. STALE-PROSE: `verb_table.yaml:1617` and `:1627` still describe a `role` on the order; the effect writes none (B22.32, known: H-361).

[CORRECTION: the order is dropped when a side actually fields an army (commander present, men in units), not merely holds one. On `set_alt_1` at seeds 1 to 3 the shipped march does carry it, and none, 0.5 and 0.25 gave identical outcomes there too.]

### requisition
**Premise:** A person in office takes goods from a place under his authority for official use.
**Verdict:** holds - EXECUTES (hand-built) and FORMS (0 at tick 0; 2 after one planted stock claim).
**Inputs:** actor gate `remit:issue` (the `presence:` alternative is unevaluable, H-75); `subject` = a larder he has been told of (H-243, H-563); requires authority (purview), stores >= amount, and a council resolution for a settlement, territory or duchy (`queries/world_q.py:6044`, `rosters.yaml:3494`); payload `kind`, `amount` (both candidates formed had amount 1); draw `routine` plus stake and residents' regard terms, governing charisma, no capability.
**Outputs:** stock moves from the place to the seat's rung (`loop/effects_governance.py:666`); `requisition.taken` / `requisition.resisted` / `requisition.refused` / `requisition.unauthorized` / `requisition.unlicensed`. **Read by:** `rosters.yaml:5130` (standing routes), `instruments.yaml:52,64`, `telling.yaml:54`. No promise of payment.
**Ran:** at tick 0 all 102 (seat, stocked place) pairs in reach needed a council count, so the positive control used a hearth with 9 grain planted. Ask 9: Success moved 9 (treasury 80 to 89), Partial moved 4, conserved. Over stock refused; no `via` and outside purview unauthorized; settlement without a count unlicensed; no act, no movement. 15 seat holders, 60 draws each, ask 3 of 9: 302 of 900 taken, from 9/60 (charisma 1) to 31/60 (charisma 5) (`army_req.py`, `army_req2.py`).
**Findings:**
1. DEPARTS, BEHAVIOUR: a Partial on an ask of 1 takes `floor(0.5) = 0` and reports `requisition.refused` (`loop/effects_governance.py:666` calls `_scaled` without `ceil`; 15 of 200 at ask 1, `army_marshal_field.py`). The computed candidates I formed ask 1, even against a believed stock of 9,000 (`army_req_forms.py`).
2. Not tested: whether the holder or residents come to resent the taking (no witness step run).

### train
**Premise:** A person teaches someone who is with him, and the pupil gets better.
**Verdict:** holds - EXECUTES, FORMS (174 offers, 25 persons).
**Inputs:** actor gate `own`; `subject` = a person (self allowed); requires he exists, is with the actor, and the actor is an individual (`verb_table.yaml:3147`); payload `kind` = argue, arms, command, copying, healing or inquiry; draw "a task", `routine`, governing attunement; the roll reads the teacher's rank in the taught skill (`seam/contest.py:316`). No time beyond the act, money or equipment; no health condition on either.
**Outputs:** pupil's `capability[kind]` +1 on Success or Overwhelming (`loop/effects_combat.py:1270`, `:290`); Partial `training.practised` and Failure `training.fruitless` write nothing; `train.refused`. **Read by:** the dice pools that read capability; `queries/person_q.py:556` reads `capability.raised`. No reader found for `training.practised` / `training.fruitless` (searched engine `.py`/`.yaml` outside tests, harness, verb table and hole register).
**Ran:** 200 draws each, teacher argue 0 / 6 against pupil argue 0 / 6: raised 27, 103, 27, 103. Pupil absent refused; at the ceiling (7) no raise; unknown skill refused at a winning draw; 100 hand-built lessons in one tick took a pupil from nothing to 7 (`army_civil.py`, `army_last.py`).
**Findings:**
1. DEPARTS from the ordinary meaning, DELIBERATE: the teacher need not hold the skill. A teacher with no argue raised a pupil from 6 to 7 (27 of 200). The effect asks only the pupil's ceiling (`loop/effects_combat.py:1270` docstring: the actor's capability gates nothing).
2. EDGE, known H-1341: 138 of the 174 computed offers name a pupil who is elsewhere and would be refused (`army_train_forms.py`).

### dispatch
**Premise:** A seat holder sends a man under his command to a place, and the man goes.
**Verdict:** holds up to "the order is given", then breaks for computed play - EXECUTES (order, then `comply`, by hand), FORMS (16 offers, 3 persons, the sampled ones carrying no destination).
**Inputs:** actor gate `remit:dispatch`; `subject` = a person; requires he exists, the seat commands him, and any `dest` is in the seat's purview (`loop/predicates.py:744-767`, `queries/world_q.py:4680`); no draw.
**Outputs:** a `dispensation` Record `{terms, to, at, force: None}` held by the sender (`loop/effects_governance.py:48`); moves nobody; `order.given` / `dispatch.refused`. **Read by:** `comply` (`loop/effects_migration.py:132`) moves the man to `at`.
**Ran:** not commanded, no `via`, an army Record as subject: `dispatch.refused`. With `dest`, man standing with the sender: witness, `comply`, he moves (`b_s_001_court` to `set_s_001`). Same with no `dest`: `compliance.given`, he stays. Man elsewhere: `compliance.impossible`. A man in custody is still given the order; two orders to one man both given (`army_civil.py`, `army_last.py`).
**Findings:**
1. INERT, COMPOSITION: a computed dispatch names no destination (no source for `dest` found: searched `decision/*.py` and `rosters.yaml: choice_sourced`), so answered or not it moves nobody (`loop/effects_governance.py:57` says an order with no `dest` moves no one).
2. DEPARTS, EDGE: nothing carries the order. After one witness pass a man who is not with the sender has no writ to answer; 2 of the 15 men the King commands through `off_king` stand with him. Related: known H-203. Later telling over seasons not run.
3. STALE-PROSE (probable): `tests/test_dispatch_sends.py:6` says no `dispatch` forms in realm play; `opening_set` offers 16 at tick 0.

