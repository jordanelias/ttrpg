# Verb premise check, part 6: violence and coercion

Part of `engine/season/verb_premise_check.md`; read that first.


World for every run unless said: `harness/probes.tiny_world` (test fixture, not canon), hand-built acts through `SeasonDriver.resolve` then `encounter` (and `witness` where claims are read). Probes: `probes_violence/violence_*.py` beside this file (shared helpers `violence_common.py`). FIRES was not run here.

### fight
**Premise:** A person fights another with physical force: both must be there and able, arms and skill matter, someone may be hurt, yield or die, the attacker can lose, and witnesses learn of it.
**Verdict:** holds up to "witnesses learn", then breaks: EXECUTES and FORMS; the fight itself behaves like a fight, but most people standing in the same room do not learn that a man was killed.
**Chains by scale:** module (`combat.fight`): two fighters, arms, weapon and body decide, either can be hurt, yield or die, the attacker can lose -- holds; flight and refusal are absent (yield only), equipment is never damaged. Season: presence and a context of violence gate it and the same result is written -- holds until others learn of it.
**Inputs:** actor gate `own`. Operand: `subject` = the question's referent (`decision/options.py:252`, `:516`); formed only on a subject the actor believes is with him (`options.py:507-529`), never himself (`:549`), and only with a context of violence (war, crime, duel, defence, enmity: `options.py:348-359`), which rides the act and sets the terms (`seam/wrappers/combat.py:234-263`). requires_typed (subject exists as Person; subject `with`; both `individual`) is read at `loop/resolve.py:420` (`_admits`, world truth). Dice: not the season's `d` ladder; `combat_input` (`seam/wrappers/combat.py:330-424`) builds kit (`world_q.kit_of`, holdings then residence, else unarmed), skill score on `arms`, endurance less body band, attributes, opener edge; the module `modules/combat/fight.py:322` fights it. `contests: the body`, fought at ENCOUNTER.
**Outputs:** `_eff_kill` (`loop/effects_combat.py:75-282`): each party by his own band: body, body_ceiling (lasting mark), +1 `arms` to each survivor of a bloody fight, death via `World.remove_person` (tenures close). Events by band: person.died / tenure.closed / body.changed / capability.raised / duel.yielded / contest.undecided; refusal `fight.refused`. **Read by:** body/ceiling by `combat_input` and the body-band offer gate (`options.py:205-222`); claims of the deed by `person_q.attackers_of` (defence context, `options.py:962-969`); person.died, body.changed are `covert_kinds` (`rosters.yaml`), which `epistemic.notice` makes harder to see (`epistemic.py:1033`, `steps`).
**Ran:** Positive: act 1 gave body.changed, p_low 575, p_mid 1; no-act world unchanged. Mirror n=400 (identical parties): actor worse off 194 of 366 decided, subject 172 (inside 2-sigma); 77 deaths, 217 yields, 34 undecided. Terms: with context `crime`, 278 yields and 4 deaths in 300. Negatives: other rung `fight.refused` (`with` False); self refused; unknown id refused (`exists` 0); cohort refused (`individual`). Skill, module scale (`combat.fight`, n=400, other party 3): score 1/3/5/7 gives wins 89/180/287/344 against 282/180/72/24. Weapon, module scale: sword against fists 394 to 6. Season scale carries both: stocking `arms_sword` at the home changes the kit; arms 0/3/5/7 gave target deaths 18/27/41/45 in 200. FORMS: 0 with no context, 1 with an enemy stamp; a wounded survivor is offered `fight` back under `defence`.
**Findings:**
1. DEPARTS / BEHAVIOUR. A bystander in the same hearth learns of a killing 20 times in 70 (n=700 acts, `violence_witness.py`); with `notice_arm: off` 15 of 15. The cause is that the deed is drawn for notice and `person.died`/`body.changed` count as covert, one difficulty step harder (`epistemic.py:1033`; `rosters.yaml: covert_kinds`), for an open brawl or an ambush alike. The draw itself is a deliberate mechanism (B11.66, `notice`); its result for an open killing is what departs.
2. DEPARTS / BEHAVIOUR [GENRE]. A person held under `detain` fights normally (probe: `body.changed`, `duel.yielded`). Custody is not read by this row (the readers of `DETAIN_KIND` are move, march muster, seat remit, `mustered`, arrest, capture, pardon; grep over non-test `.py`). known: H-293 (custody stops travel and little else; H-257 for the detained victim).
3. ASSERTED [GENRE]. No flight and no refusal by the one attacked; yielding is a die, not a choice (`modules/combat/wrapper.py:742-766`). Equipment is never damaged; no legal consequence is opened by the act.
4. AMBIGUOUS. Module and season scale agree on skill, weapon and yield. 89 of 100 persons in `build_realm(0)` hold no `arms` rank, so at season scale skill mostly differs only after someone has fought (content, not wiring).

### challenge
**Premise:** A person challenges another to a contest over a wrong: the challenged learns of it, nothing is fought until he answers, and leaving it unanswered costs him.
**Verdict:** holds up to the last link: EXECUTES and FORMS; issuing and hearing work, but declining costs nothing unless the challenger also hands the paper over by a separate `give`, and the issue itself fails about four times in five.
**Inputs:** actor gate `own`; `subject` = a `Disputant`-stamped man beside him (`queries/world_q.py:7768`), `to` the same, `stakes` fanned yield/blood/death. requires: existence, `with`, `dispute` (a judged deed in the actor's ledger, `person_q.py:242`; a grudge alone does not count), `individual` of both. Dice: social roll, `argue`, governing charisma/will against will, `plain`.
**Outputs:** `_eff_challenge` (`loop/effects_information.py:449`) mints a `challenge` Record held by the challenger (terms, to, stakes, challenger, force, grounds). Events: challenge.issued / challenge.failed; refusal challenge.refused. **Read by:** `challenges_heard` (`world_q.py:5962`, forms `accept`); `_duel_context` (`options.py:953`, licenses `fight`); `stakes_of` sets the duel's terms; `challenge_declined_by` (`world_q.py:5842`) then WITNESS (`loop/witness.py:1522`) gives holders a `challenge.declined` deed judged by their pursuits (`rosters.yaml` `deed:challenge.declined` cells).
**Ran:** Positive (wrong planted as a deed claim): `challenge.issued`, Record in his hand, challenged man holds the content; bodies unchanged. n=200 acts: 42 issued, 158 failed. Negatives: no wrong, other rung, self, unknown id, cohort, each `challenge.refused`, no Record. FORMS: 3 (one per stakes) with wrong and stamp, 0 without the wrong. A man given pursuits and then beaten by `fight` holds the dispute 40 of 40 (the wrong can arise in play; with the fixture's empty pursuits, 0 of 40).
**Findings:**
1. DEPARTS / BEHAVIOUR. A challenge put to a man's face never reads as declined: 4 ticks, `served_at` None, nobody learns of a decline. After the challenger also `give`s the Record (even a refused give) it reads declined at tick 1 (`violence_decline.py`). Cause: service counts only a tender claim (`world_q.py:5832`), not the challenge itself. I did not measure how often a computed challenger takes the extra `give`.
2. DEPARTS / BEHAVIOUR (documented as intended in `_eff_challenge`'s docstring, B28.06 "he laughed it off"; `[INTENT UNDETERMINED]` against the word). Sending a challenge is a die: 158 of 200 produce no challenge at all.
3. ASSERTED [GENRE]. No explicit decline act; declining is silence.

### accept
**Premise:** A person accepts a live offer addressed to him, and the offered thing takes effect.
**Verdict:** holds for a duel challenge only, and breaks at "still live": EXECUTES and FORMS; a declined challenge can still be accepted.
**Inputs:** actor gate `own`; `subject` = a challenge Record he has heard is addressed to him, `to` = its challenger. requires: existence kind challenge, `names:to`, `names:actor`, `with` on the challenger, `individual` both. Dice: the combat module, terms from the challenge's `stakes`, else `accept: blood`.
**Outputs:** `_eff_kill` as `fight` (both parties' bands), plus a `spent` stage on the Record and, where an ending is decided, a forgiveness row each way (`effects_combat.py:189-199`). Events: accept.declared then fight's kinds; refusal accept.refused. **Read by:** `spent` by `challenges_heard` only; forgiveness by `forgiven_since` (both disputes read False after).
**Ran:** Positive: p_mid body 675, `duel.yielded`, dispute gone both ways; no-act arm unchanged. n=150 per stakes: none/blood 138 yields, 0 dead; yield 119 yields, 5 dead; death 32 dead, 57 yields. Negatives: third party, challenger elsewhere, challenger removed, a petition as subject, each `accept.refused`. FORMS: 1 fresh, 0 after spent, 1 after declined.
**Findings:**
1. DEPARTS / BEHAVIOUR. After `challenge.declined` has been deposited the challenged man is still offered `accept` and the fold fights it (`violence_accept.py`, `violence_decline.py`). Neither `challenges_heard` nor the cell reads the decline.
2. DEPARTS / BEHAVIOUR (hand-built only). A second `accept` of a spent Record fights again: `spent` is read at formation, not by the fold (`effects_combat.py:198`, `world_q.py:5969`).
3. WORD. `accept` accepts nothing but a duel: gifts, terms, offices and surrenders have no `accept` (`verb_table.yaml` `referent_class: Record.challenge`).
4. AMBIGUOUS. "death" stakes end in a yield 57 of 150: the yield roll runs under lethal terms too (`modules/combat/wrapper.py:742-766`), so a duel to the death often stops at surrender. The same is true of lethal `fight` (217 yields in 400).

### capture
**Premise:** A person takes an enemy or wrongdoer alive by force: the two must meet, either may be hurt or killed, the loser is held and stops acting freely. (O block says no legal authority is needed; the row requires a seat with `dispatch`.)
**Verdict:** holds up to "the loser is held" and breaks there for an officer whose seat cannot close a custody, and after holding the man is still free to fight: EXECUTES and FORMS.
**Inputs:** actor gate `remit:dispatch`; `subject` a `Person`-classed referent the actor holds a `war` or `crime` context against (`rosters.yaml: violence_contexts`, `capture: [war, crime]`; `options.py:347-359`), `via` his seat. requires: existence, `with`. Dice: combat module, terms `capture: yield`.
**Outputs:** `_eff_capture` (`loop/effects_combat.py:544-615`): `fight`'s wounds, plus one `detain` edge prisoner to seat only if the SUBJECT yielded; the seat is the warrant's issuing seat, else `via`, and its holder must be able to close it (`effects_information.py:1754`). Events capture.declared, body.changed, person.captured, person.died; refusal capture.refused. **Read by:** `restrained` (`world_q.py:2794`): move and migrate, march muster, seat exercise, arrest, capture, pardon, the `Detainee` referent class.
**Ran:** n=400 (seat with `dispatch` and `determine`): prisoner yields 190 and is held 190; captor yields 184, nothing follows for him; 5 deaths; 2 `capture.refused`. Held man: `move` gives `travel.blocked`; `fight` runs and he stays held. Negatives: no seat and seat without `dispatch` (`clause:eligibility`), other rung (`with` False). FORMS: 1 with Person and Enemy stamps, 0 without Enemy, 0 without a seat.
**Findings:**
1. DEPARTS / BEHAVIOUR (documented in the effect's docstring). With `dispatch` but no `determine` and no warrant, 100 captures held nobody: 98 wounds only, 2 deaths. In `offices.yaml`, 13 of 32 seats grant `dispatch`, 6 of those also `determine`.
2. DEPARTS / BEHAVIOUR [GENRE]. The captive is not moved or disarmed; custody is one edge. He fights his captor as before (fight finding 2; known: H-293).
3. AMBIGUOUS. Against an equal opponent the officer is as likely to be the one yielding (184 against 190), with no result beyond wounds.

### arrest
**Premise:** An officer with a warrant takes a man into custody; he must reach him, the man may resist and be overpowered, without authority it is refused.
**Verdict:** holds up to "must reach him", then breaks: EXECUTES and FORMS; the man need not be there, and an attempt with no warrant plays out as "resisted".
**Inputs:** actor gate `remit:dispatch`; `subject` named by a warrant he holds or has heard addressed to him (`options.py:440-468`, `:516`). requires: existence of the subject ONLY (no `with`). `counterparty: subject`, `contests: a standing`, capability `arms`, `routine`, governing strength and charisma against strength.
**Outputs:** `_eff_arrest` (`loop/effects_information.py:1762-1800`): one `detain` edge to the warrant's issuing seat; checks warrant, not already held, issuer able to close, `may_warrant` (purview over where the man stands). Events arrest.made / arrest.resisted; refusals arrest.unauthorized / arrest.refused. **Read by:** as capture's `detain`; `arrest.resisted` feeds the turmoil clock (`rosters.yaml`).
**Ran:** n=200: made 14, resisted 186. Positive: edge on `off_duke`, no wounds, `move` blocked. Prisoner in another hearth from the watchman: made 7 of 100. No warrant, and warrant naming another: 186 `arrest.resisted`, 14 `arrest.refused` each; the same split for a man outside the seat's purview. No seat: `arrest.unauthorized`. Retry: further attempts in the same season are accepted and drawn again. FORMS: warrant held, the named man only; none without.
**Findings:**
1. DEPARTS / BEHAVIOUR. No presence test: a man is arrested from another room or village inside the purview (`verb_table.yaml` arrest requires; `violence_arrest.py`).
2. DEPARTS / COMPOSITION. The draw comes before the licence checks, so an attempt with nothing to licence it reports `arrest.resisted`, a deed laid on the target, on 93 of 100 tries (`violence_arrest2.py`); only a won roll reaches the refusal.
3. DEPARTS / BEHAVIOUR [GENRE]. Resisting costs nothing and injures no one, and no followers enter the draw (the obstacle is the one man's skill plus strength, `seam/wrappers/sigma.py:158-167`). Between equals an arrest succeeds about 7 in 100.

[CORRECTION: a warrant he has only heard of does not license an arrest, because its content never reaches him (part 7, warrant). He must hold the paper, or have heard an order (`issue`, `dispatch`) addressed to him.]

### surrender
**Premise:** A person gives up resistance, or a thing or place, to the one pressing him; the fighting stops and it passes to the other.
**Verdict:** does not hold in play: EXECUTES only by hand, FORMS but can never succeed; nothing a person chooses creates the siege it answers, and no person can surrender himself.
**Inputs:** actor gate `remit:dispatch`; `subject` a `Rung` referent; requires basis `purview`. Effect needs: a held settlement, `siege.pressed` naming it THIS season (`world_q.py:3726`), a besieger of another faction, the seat of the holder's faction. Uncontested, no draw.
**Outputs:** `_eff_surrender` (`loop/effects_information.py:1704-1743`): the besieger's `hold` on the town opens, a direct yielding hold closes. Events place.surrendered; refusals surrender.unauthorized / surrender.refused. **Read by:** `holder_faction_of` (the hold); the obligees' `post_remit` channel; `rosters.yaml` tallies it under military and rule failures.
**Ran** (`build_realm(0)`, `march` folded at a planted `Invested` band): positive `place.surrendered`, town passes to Valorsmark. Negatives: no siege `surrender.refused`; next season refused; besieger himself and no seat `surrender.unauthorized`; a person as subject refused. FORMS: the holding duchess is offered 4 territories, unbesieged or not; the besieged town is not among them, and she holds no claim of the siege (10 others do).
**Findings:**
1. INERT / COMPOSITION. `march_postures` is `[storm]` (`rosters.yaml:1468`), a one-member list is not offered (`decision/options.py:2082-2096`), so no computed `march` is ever `besiege`, the only source of `siege.pressed`. Every computed `surrender` must be refused. The one-member roster is a recorded choice (`rosters.yaml:1462-1468`, `besiege` waits for `restore` to execute); the dead `surrender` it leaves is not recorded there.
2. WORD. It cedes a besieged settlement only. A beaten man, a prisoner, a thing cannot be surrendered; yielding in a fight is a die inside the combat module, not this verb.
3. DEPARTS / EDGE. It is offered on places under no threat, to be refused (row note states this cost for wrong-faction seats; this is every seat).

### seize
**Premise:** A person takes a thing, or a person, from its holder without consent, by force or claimed authority; the holder can resist and knows he has lost it.
**Verdict:** holds up to "possession moves", then breaks: EXECUTES and FORMS for documents; the holder neither resists nor, mostly, finds out.
**Inputs:** actor gate `remit:issue`; `subject` a `Warranted` referent (`world_q.papers_warranted`, `world_q.py:6157`: Records only). requires: basis `purview`. Effect: a warrant he holds or has heard naming the Record, and `may_seize` against the holder. `contests: a task` (nobody opposite), `routine`, charisma against will.
**Outputs:** `_eff_seize` (`loop/effects_information.py:1572`): the holder's `hold` ends, the actor's opens; Overwhelming also reveals where the holder's other papers lie. A non-Record goes to `_seize_rung` (`:1621`). Events record.seized / rung.seized / seize.resisted; refusals seize.unauthorized / seize.refused. **Read by:** whatever reads `hold` (document cites and warrants); `record.seized` feeds `dominance` and strife (`rosters.yaml`). `seize.resisted`: no roster entry.
**Ran:** n=200: seized 50, resisted 150; holder in the next room, the same 50 and 150. Holder's home at the realm rung: `seize.unauthorized` 200. No warrant and own paper: 78 resisted, 22 refused, hold unmoved. No seat, seat without `issue`: unauthorized. A person as subject: 94 resisted, 6 refused. Of 97 seizures the dispossessed man, in the same hearth, learned of 19; a third person 22. FORMS: formed on a warranted Record.
**Findings:**
1. DEPARTS / BEHAVIOUR. The holder is not a party: no prize against him, nothing of his is read, nothing tells him (`verb_table.yaml` seize has no `counterparty`; `violence_seize4.py` 19 of 97). known: H-295 (the dispossessed is not told and holds no grudge).
2. INERT / STALE-PROSE. The settlement half is never offered by `seize`: a held warrant naming a town leaves `papers_warranted` empty (`violence_seize2.py`), while `_seize_rung`'s docstring says it forms. Towns change hands through `seize_place`.
3. DEPARTS / COMPOSITION. As `arrest`: with no licence the draw still reports `seize.resisted` on most tries.
4. WORD. No person and no goods can be seized.

### seize_place
**Premise:** A person takes control of a place by force: armed followers there, defenders overcome or absent; alone and unarmed should not do it.
**Verdict:** holds up to "control passes", then breaks: EXECUTES and FORMS; force is a head count, arms are not read, and the one giving the order need not be there.
**Inputs:** actor gate `remit:issue`; `subject` an `Occupied` referent (`world_q.places_occupied`, `world_q.py:6588`). requires: basis `purview_or_occupation`. Effect: `occupying_faction` (`world_q.py:3657`): strictly more of the seat faction's people there than the holder's (or a won field this season), actor committed to that faction, `may_seize`. `contests: a task` (nobody opposite), `routine`, charisma against will.
**Outputs:** `_seize_rung` (`loop/effects_information.py:1621`): the actor's `hold` on the town opens, the holder's closes, `holder_of_rung` seats fall vacant. Partial: garrison Sites worn. Events rung.seized / seize.resisted; refusals seize.unauthorized / seize.refused. **Read by:** `holder_faction_of` (territory, march targets, purview); `rung.seized` in `dominance`, strife and clocks; it arms the holder's `raze` (`world_q.py:6549`).
**Ran** (`build_realm(0)`, people placed by planted `contain` edges; the town had no Hafenmark member on it): one Crown person with no skills, actor elsewhere: 10 `rung.seized` in 60, 50 resisted; holder faction becomes Valorsmark. Nobody there: unauthorized 60. At planted Success: 1 unarmed against 1 with arms 7, unauthorized; 2 unarmed against that 1, seized; 2 against 2, unauthorized. FORMS 1 with one Crown person there, 0 with none. 3 persons learn of it.
**Findings:**
1. DEPARTS / BEHAVIOUR. One unarmed person standing in an undefended town lets an absent officer take it (`violence_place.py`).
2. DEPARTS / BEHAVIOUR. Defenders are counted, not fought: no skill, weapon or body is read and nobody is hurt (`violence_place2.py`).
3. DEPARTS / BEHAVIOUR. No time or siege: one act, repeated until the draw lands. History mismatch already noted in `hole_register.yaml` at the H-1641/H-1642 rows (title after unopposed arrivals).

### raze
**Premise:** A person levels a town or building with a force that controls it: it and its stores are destroyed, people are driven out or killed, it is widely known.
**Verdict:** holds up to "town and stores gone", then breaks: EXECUTES and FORMS; the people are left nowhere, unharmed, and almost nobody learns of it.
**Inputs:** actor gate `remit:dispatch`; `subject` an `Occupied` referent (`towns_occupied`, `world_q.py:6567`). requires: existence of a Rung. Effect licence `may_ruin` (`world_q.py:6547`): faction mustered there and occupying, or holding it by its own `rung.seized`. `contests: a task`, `routine`, `command`, charisma against will.
**Outputs:** `_eff_raze` (`loop/effects_founding.py`): per-mille of each store to the seat's rung; Overwhelming/Success delete the town and its Sites and close every live edge naming it; Partial lowers Sites. Events rung.razed, site.razed / site.ravaged / raze.resisted; refusal raze.refused. **Read by:** everything that walks rungs; `rung.razed` in strife and turmoil, `site.ravaged` in fabric news (`rosters.yaml`).
**Ran** (`build_realm(0)`, march then raze): n=60 drawn: 7 razed, 3 ravaged, 50 resisted. At planted Success: town and 2 Sites gone, half of each store moved to the seat's rung; population 100 before and after, bodies unchanged; 8 of 8 who were under the town have no `contain` edge; 1 of 100 persons learned `rung.razed`. Negatives: unoccupied, a Site as subject, no seat, a long-held own town with troops there: `raze.refused`. FORMS 1 after occupation, 0 before.
**Findings:**
1. DEPARTS / COMPOSITION. Nobody is re-homed or hurt; the survivors stand in no place (`violence_raze.py`). known: H-228.
2. DEPARTS / COMPOSITION. The razing reaches 1 person: the razer's own `contain` there closes in the same write, so the Event has no place and co-presence reaches nobody. known: H-231 (1) (cause as recorded there; my run shows the count, `violence_raze.py`).
3. WORD. It cannot level a building; a lord cannot level a town he has long held.

### riot
**Premise:** A person, as one of a crowd with a grievance, breaks the peace where he is: damage and injuries follow, authority is weakened, guards may put it down.
**Verdict:** does not hold past "damage or a beating": EXECUTES and FORMS; no crowd, grievance or presence is needed by the act itself, and nobody but the rioter can be hurt.
**Inputs:** actor gate `own`; `subject` a `Restive` referent (`world_q.riot_place`, `world_q.py:7900`: short of something where he stands, under a seat). requires: existence of a Rung, nothing else. `contests: a task`, `demanding`, strength and endurance.
**Outputs:** `_eff_riot` (`loop/effects_economy.py:187`): Overwhelming/Success lower ONE Site at or beneath the place (highest condition, ties by id); Failure lowers the rioter's body to the next band floor; Partial writes nothing but emits `riot.made`. Events riot.made / riot.put_down; refusal riot.refused. **Read by:** `dominance`, strife, turmoil (`rosters.yaml`).
**Ran** (`build_realm(0)`): a lord who is not in the town and lacks nothing, hand-built: n=100, 9 `riot.made`, 91 `riot.put_down`; a townsman 15/85. One drawn Overwhelming: a chapel quarter's dwelling Site 1000 to 0. Failure: rioter's body 1000 to 800; no other person changed. Negatives: unknown place, a person as subject: `riot.refused`. 10 persons learned of a planted Success. FORMS: nobody in the built realm is `Restive` at the start (0 of 100); with a shortfall claim planted, 1.
**Findings:**
1. DEPARTS / BEHAVIOUR (hand-built). The act checks only that the place exists: an absent, content person can riot there. Formation alone holds the grievance.
2. DEPARTS / COMPOSITION. A successful riot by one person with nobody standing at the fabric takes it from full to zero (`_fall`'s share is whole when no one is there; `violence_riot2.py`).
3. DEPARTS / BEHAVIOUR [GENRE]. No crowd size, no injury to others, no looting, no arrest; "put down" is a die, not guards.

### sabotage
**Premise:** A person secretly damages another's works; he needs access and can be caught, and the damage is learned of but not necessarily who did it.
**Verdict:** holds up to "can be caught", then breaks: EXECUTES and FORMS (on a planted stamp); being caught names nobody.
**Inputs:** actor gate `own` or presence; `site` and `subject` a `Resented` site (`world_q.fabric_resented`, `world_q.py:7547`). requires: Site exists, actor `present_at`, individual. `contests: a task`, `demanding`, agility and acuity.
**Outputs:** `_eff_sabotage` (`loop/effects_economy.py:168-185`): stages a fall on `Site.condition`, scaled by the share standing there and the band; never removes the Site. Events site.damaged, sabotage.seen; refusal sabotage.refused. **Read by:** condition by production, garrison and repair readers; `site.damaged` in strife and fabric news, covert kind (`rosters.yaml`). `sabotage.seen`: no roster entry.
**Ran** (`tiny_world`, harbour at 900): n=300: 230 Failure (`sabotage.seen`, no change), 36 Partial (both events, -149), 34 Success or better (-297). Negatives: actor elsewhere, unknown site: `sabotage.refused`; a Site already at 0: 49 `sabotage.seen`, 11 refused. A bystander at the site learned of `sabotage.seen` 97 times in 266, of `site.damaged` 8 in 70. FORMS: none in the fixture unprompted, 1 with a `Resented` stamp.
**Findings:**
1. INERT / EDGE. A witness to `sabotage.seen` holds the Site as its subject and a separate `seen` claim naming the actor, but the kind is unpaired, so no deed is attributed to him: `deed_doer` None, `attributed_deeds(ledger, saboteur)` empty (`violence_sabotage3.py`). No grievance can follow.
2. WORD. Only a Site can be harmed; supplies, records and plans cannot.
3. DEPARTS / BEHAVIOUR [GENRE]. A botched attempt never injures the saboteur, and being seen has no effect on the act.

### Not covered
- FIRES for every verb: the central run file `scratchpad/run/aperture_4x3.txt` was empty when this was written, so no number here says how often a verb happens in play.
