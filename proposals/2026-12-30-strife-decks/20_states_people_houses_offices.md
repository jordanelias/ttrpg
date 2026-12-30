# Strife decks inventory, third part: person, crowd, house, office

## Status: PROPOSED, work in progress. Facts only. Lane WR.

The second run for this file (same seed, two seasons) counted acts by verb; its figures are the "Probe" ones that name an act.
Paths are under `engine/season/` unless they begin otherwise. "Probe" means one run made for this file: `build_realm(0)` then two seasons
through `harness/populated.run` (46 named persons, 54 crowds, 51 offices). One seed, one world; it shows that a thing moves, not how often.
"Record" is the event log or a dated tenure (`since`/`until`), from which an earlier season can be recovered.
A claim a person holds is evicted at `ledger_cap` 3200 (`data/fixtures.py:373`), so a ledger is not a permanent history.

## 1. The person: body, age, death, captivity

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Age | person | `born` `state/carriers.py:1016`; `age_of` `queries/world_q.py:2512` | fixed at the start or at individuation; age is read off the clock. Default 140 seasons `data/fixtures.py:821` | yes: derived from `born` and the season | Probe: ages 13 to 66 years at build |
| Under age (under majority), and a regency | person / house | `_majority`, `under_regency`, `regency_ends` `state/gate.py:899-933`; `offices.yaml` `regent_for` | time only; a sitting regent blocks the child's claim | yes, derived | not checked |
| Health (body, 0 to 1000) | person, crowd | `body` `state/carriers.py:998`; bands 800/500/100 in `rosters.yaml: tables.band_floors` | hunger and illness (`loop/matter.py`), fights (`loop/effects_combat.py:227`), `tend`, seasonal mend | partly: `body.changed` events; the number is overwritten | Probe: 12 of 46 named and 25 of 54 crowds under 1000 after two seasons |
| Lasting wound (lowered ceiling of health) | person | `body_ceiling` `state/carriers.py:1005` | fights only (`loop/effects_combat.py:686-719`); never raised | no: current number (the change emits an event) | Probe: none in two seasons |
| Season of last new hurt | person | `hurt_at` `state/carriers.py:1008`; `hurt()` `:1093` | every write that lowers body | no: latest only | Probe: 12 named, 35 crowds |
| Chance of illness this season | person | `body_hazard` `queries/world_q.py:2529`; onset age 180 seasons `data/fixtures.py:829`, rate 0.04 `:820` | age, season, hunger of the town he stands in; 0 for a crowd | worked out on demand; past values not kept | not checked |
| Death | person | `_die` `loop/matter.py:461`; `remove_person` `state/world.py:1342`; `person.died` | hunger, illness, a fight, a march | yes: `person.died` event. The person object and his edges are deleted | Probe: none in two seasons |
| Cause of death | person | the `causes` chain of `person.died`; hunger passes the `body.changed` fall (`loop/matter.py:1288`, `:1413`); a spell records season, want, age (`world_q.py:2577`) | set at death; there is no cause field | yes, by walking the record | not checked |
| Captive (held in detention) | person | a `detain` tenure, person to seat; `restrained` `queries/world_q.py:3401`; `held_in_place` `:3395` | opened by `arrest`, `capture`, `march`, `determine` (`loop/effects_information.py:1987`, `:1453`; `effects_shared.py:160`); closed by `pardon` and terms | yes: dated tenure | Probe: 1 live detention after season 1 |
| Banned (from a seat's purview) | person | a `ban` tenure; `ban_reaches` `state/gate.py:929`; `restrained` | `determine` sentence; a revocation (`revocation_disposal` `state/gate.py:1031`); `pardon` | yes: dated tenure | Probe: 3 live after season 2 |
| Where he stands and where he lives | person | `contain` and `reside` tenures; `place_of` `world_q.py:1895`, `residence_of` `:3365` | `move`, `migrate`, `march`, capture | yes: dated tenures | Probe: 95 `contain` and 4 `reside` edges ended in two seasons |
| On a journey or at long work | person | `under_way` `state/carriers.py:1079` | `move`, `migrate`, `comply`, long works; ended by CALENDAR | no: current only | Probe: 13 named, 1 crowd |
| Uprooted: hungry, homeless, lodged away, or an army marched on his ground | person, crowd | `uprooted` `queries/world_q.py:9979` | hunger, razing, `migrate`, a march heard of | no: derived | not checked |
| Near death, kept to bed (body under 100) | person (never a crowd) | `bedridden` `state/carriers.py:947` | hurts and mending | no: derived | not checked |

## 2. The person: what he is, wants and has in mind

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Conviction: strength of each faith or affiliation, 0 to 5 | person, crowd | `conviction` `state/carriers.py:1035` | the cast at build; a crisis at three scars (`loop/resolve.py:1351-1396`, `:1480`) | partly: events only | Probe: held by 46 named and 51 crowds from build; changes not counted |
| Pursuits (what he cares about, weighted) | person, crowd | `pursuits` `state/carriers.py:983` | `argue`, `determine` (`loop/effects_information.py:1399`, `:1146`); `pursuit.moved` | partly: `pursuit.moved` | Probe: 74 `pursuit.moved` in season 1 |
| Scars (times he saw a thing he holds to violated) | person, crowd | `scar` `state/carriers.py:1026`; written `loop/resolve.py:1186` | observed acts add; vindication removes one | yes: `scar.taken`, `scar.healed` | Probe: named 7 at build, 37 after two seasons; crowds 3 to 30 |
| Faith a town's crowds stand for, and how divided | crowd / settlement | `creed_shares` `queries/world_q.py:2330`; `creed_divide` `:2340` | follows crowd conviction and weight | no: derived now | not checked |
| Descent (heritage, one of five) | person, crowd | `heritage` `state/carriers.py:1065`; `loop/census.py:34` | fixed when the person is made | fixed | Probe: 4 named, 51 crowds have one |
| Traits (what moves him) | person | `traits` `state/carriers.py:1071`; read `seam/wrappers/sigma.py:642` | fixed at the start | fixed | Probe: 36 named, no crowd |
| Attributes; manner offset; thread sensitivity | person | `state/carriers.py:1057`, `:1076`, `:1045` | fixed at the start | fixed | Probe: present; fixed |
| Skills | person | `capability` `state/carriers.py:981` | `train`, fights (`loop/effects_combat.py:224`, `:1397`) | partly: `capability.raised` | Probe: 38 raises in season 2 |
| Social rank | person | no field: highest office held, `own_station` `queries/person_q.py:676` | holds opening and closing | yes, from dated holds | not checked |
| "Standing": gap between what is said of him and what he says of himself | person | `standing_of` `decision/options.py:2656`; crossing event `loop/matter.py:352` | told claims | crossing events only | not checked |
| Goals that come with faction, body or seat | person | `commit` tenure to an OUGHT; `ambitions` `queries/world_q.py:6213`; `goals.yaml` | seeded at build; `commit`, `release` | yes: dated tenure | Probe: 153 live `commit` at build, 240 after two seasons (all kinds of commit) |
| Goal met or open | person | `aim_state` `queries/world_q.py:6431`; stages `current_stage` `:6317` | only rung goals can be "met"; stages read his ledger | no: derived | not checked; `current_stage` says no shipped goal has stages |
| Wants of one's own (for or against a person, or a seat or rung), open, met or lost | person | on branch `claude/v19-wants`, not merged: `want_state`, `_aim_stands` in `queries/world_q.py`; `npcs.yaml` | the person's beliefs: holder of a seat, a death | dated `commit`; state derived | not checked |
| Who took a seat from him | person | on branch `claude/v19-wants`, not merged: `supplanters` | his ended hold and who he believes now sits | derived | not checked |
| World-making strain drawn at the start (royal crisis, famine, ...) | realm, sets persons' goals | `tensions.yaml:35-132`; `boot/realm.py:1807` | one card drawn at build; no season step reads it | fixed at the start | by seed only |

## 3. The person: what he holds, remembers and thinks of others

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| What he has seen or been told (claims: subject, what, when, source, confidence, chain of tellers, doer) | person, crowd | `ledger` `state/carriers.py:986`, `Claim` `:363` | WITNESS deposits, letters, telling; capped at 3200 | partly: each claim is dated; evicted at the cap | Probe: 98,000 claims held after two seasons; at least one ledger already at the 3200 cap |
| Stance rows: who he is for or against, -5 to +5, weight 0 to 5 | person | `stance` `state/carriers.py:982`; `stance_toward` `queries/person_q.py:94` | fights, lost fields, lost claims to a seat, interviews, gifts, `forgive` | no: rows have no date (except forgiveness marks) | Probe: 37 named at build, 39 after two seasons; crowds 0 to 10 |
| Kept opinion and grudge from forgotten deeds | person | `remembered` `:989`; `kept_opinion` `queries/person_q.py:122`, `kept_grudge` `:129` | written when the ledger evicts; fades (`:189`); forgiveness | no | Probe: empty but for 1 person in two seasons |
| Regard for another (stance plus deeds judged, sentences, dues unmet, descent) | person | `regard` `queries/person_q.py:1727` | derived | no | not checked |
| How legitimate he reads a holder | person | `legitimacy` `queries/person_q.py:2036` | derived from stance and the holder's deeds he knows | no; the window is a choice of the caller | not checked |
| Wrong he holds another did him (grievance) | person | `grievance_against` `queries/person_q.py:590`; fades with claims `:583` | deeds heard, stance, rival creed | no: computed when read | not checked |
| Aggrieved toward a holder | person | `aggrieved_toward` `queries/person_q.py:628` | his ledger names the holder and the wrong passes `aggrieved_threshold` | no | not checked on its own |
| Holders over where he stands that he is aggrieved at | person | `aggrieved_at` `queries/world_q.py:10130` | as above | no | Probe: 9 persons after two seasons |
| Serious unanswered wrong (death or wound to him or kin) | person | `serious_wrong` `queries/person_q.py:384` | deeds heard | no | not checked |
| Has a ground for a fight with someone | person | `holds_dispute` `queries/person_q.py:361`; `dispute_grounds` `:426` | deeds heard | no | not checked |
| Has heard someone killed one who mattered to him | person | `bereaved_by` `queries/world_q.py:10339` | deaths heard this or last season | no | not checked; no deaths in probe |
| Opinion of a faction | person | `opinion_of` `queries/world_q.py:6490` | derived | no | not checked |
| Era as he believes it | person | `era_known` `queries/person_q.py:3675` (signature only; body not checked) | his ledger | no | not checked |

## 4. Oaths, pledges, promises, debts

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Service oath to a seat (termed; 4 seasons) | person to office | `oblige` tenure; `establishment_of` `queries/world_q.py:5637`; `oblige_term` `data/fixtures.py:1412` | `oblige`, `retain`, `release`, paid `transfer` renews, term runs out | yes: dated tenure | Probe: 16 live at build, 51 after two seasons |
| Obedience to an order (not a sworn oath) | person | `oblige` with `obeyed_writ`; `Tenure.obeyed` `state/carriers.py:84` class | `comply` | yes | Probe: 2 after two seasons |
| Pledge to a faction, creed, treaty, war or plot | person | `commit` tenure | `commit`, `release`, war calls, plots | yes: dated | Probe: 38 ended in two seasons |
| Tie (bond one declares) and knot | person to person | `tie`, `knot` tenures; `tie_live` `queries/world_q.py:355` | `tie`, `knot`, `release` | yes | Probe: 8 `tie` after two seasons, no knot |
| Covenant and how strongly it binds | two or more persons | dispensation Record; `covenant_in_force` `queries/world_q.py:9063`; `instruments.yaml` | `covenant`, both sides' `commit`, a refusal, `release` | yes: record and tenures; strength is derived now | Probe: 98 `covenant.offered` in season 2; 21 covenants in force after two |
| Promise broken | person | `breach_strength` `queries/world_q.py:9070` (a release); `breaches` `:9242` (read as broken by a party) | `release`; deeds against a `forbears` clause | yes for release events; the reading is derived | not checked |
| Dues owed this period and not done | person | `dues` `queries/world_q.py:9216` | instrument clauses; performing the deed | no: current period only | not checked |
| Accord that binds lands to the crown | faction / territory | `accords_in_force` `queries/world_q.py:9115`; `bound_to` `:9104` | covenant of form accord; `release`; loss of the highest office | derived now | not checked |
| Order run out unanswered | person | `order_ignored_by` `queries/world_q.py:10267`; `dispensation.ignored` | a writ's stages ripen | yes: event | Probe: 37 then 115 `dispensation.ignored` by season |
| Order or writ refused | person | `compliance.withheld` from `evade / defy`; `refused_this_season` `:9013` | the verb | yes: event | Probe: 6 then 23 |
| Who he has to pay the upkeep of | office holder | `upkeep_due` `queries/world_q.py:9771` | returns nothing as shipped: `upkeep_lead` is None (`data/fixtures.py:2246`) | no | never |
| Upkeep a seat pays each sworn person | office | `upkeep_of` `queries/world_q.py:6179`; `default_upkeep` 1 `data/fixtures.py:1425` | fixed; no seat declares its own | fixed | not checked |
| Meetings agreed and not yet held | two persons | `World.booked` `state/world.py:746` | agreed at RESOLVE, emptied on the day | no | Probe: 2 after season 2 |

## 5. Kin, houses and descent

A "house" in code is a faction Proposition with members by `commit` and a head seat (`rosters.yaml: factions.head_seat`, six of the factions).
There is no family or dynasty object. Kin is a per-person edge.

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Kin: spouse, parent, child, sibling (each side holds its own) | person | `kin` tenure; `seed_kin` `boot/realm.py:1242` | authored at build (14 edges); only `release` or a death ends one; nothing opens one in play | yes: dated | Probe: 14 live, unchanged |
| Bond or past relation authored at build | person | `seed_relations` `boot/realm.py:1225` (stance row plus `bond:` claim) | build only | claim dated 0 | fixed |
| Who belongs to which house | faction | `commit` to the faction; `faction_holding` `queries/world_q.py:5192`, `faction_of` `:5275`; two commitments read as none | `commit`, `release` | yes: dated | not checked |
| Head of a house | faction | the live `hold` on its head seat; `headed` via `rosters.yaml: factions.head_seat` | confer, succeed, revoke, release, death | yes: dated holds | Probe: 5 `confer` and 13 `revoke` acts on offices in two seasons |
| Members' sheet (head, members, holdings, seats) | faction | Record `faction_sheet`, made by `survey` | each survey writes a new one | yes: kept records | Probe: 12 after two seasons |
| A house's standing strength (computed sheet) | faction | `faction_q.resolve`, asked by `survey` (body not checked) | derived | no | not checked |
| Lord and sworn retainers, heirs who would carry a line on | person | `continuations` `queries/world_q.py:7330` | derived from `successions` titles and sworn `oblige`; only for the living | no | Probe: 19 persons have at least one |
| Who takes up a dead man's quarrel | person | `quarrel_heir_of` `state/gate.py:861`; stored `World.estates[dead]["quarrel"]` `state/world.py:1409` | at death | yes: kept | not checked; no deaths |
| What a dead man left and who inherits it | person | `World.estates` `state/world.py:741`; `heir_of` `state/gate.py:875`; `estates_named` `queries/world_q.py:10395` | written at death; claimed by `succeed` | yes | Probe: empty (no deaths) |
| Child, legitimacy of birth | person | no record; only age and a `child` kin role | none | n/a | n/a |
| Feud or rivalry between houses | faction | no store. Parts only: personal grievance, stance rows, war Propositions, `quarrel_heir_of` | | | |
| Debt in money or goods between houses | faction | none found; only instrument `due` clauses (section 4) | | | |

## 6. Crowds (one `Person` standing for a town's people, weight 2 or more)

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Size | crowd | `weight` `state/carriers.py:980`; `population` `queries/world_q.py:3429` | hunger thins (`loop/matter.py:1280`), yearly growth draw (`:1335`), a garrison card, migration of the person | partly: `weight.changed`, `body.changed` | Probe: 53 at 2 and 1 at 4, then 53 at 2 and 1 at 3 |
| Descent | crowd | `heritage` | fixed | fixed | 51 of 54 |
| Health and whether short of food | crowd | `body`; `World._subsistence_shortfall` `state/world.py:781` | the hunger pass | the shortfall map is last season only | Probe: 6 short after season 2 |
| Needs: hunger band of the town, what is short and why | settlement, felt by crowd | `hunger` `queries/world_q.py:3564`; `town_reading` `:2407`; `hunger_since` `:10014` | stores, harvest | hunger has begin and end events; the reading is now only | covered by the other inventory third |
| Whom the crowd sides with | crowd | `crowd_side` `queries/world_q.py:2274`; town-wide `backs` `:2301` | powers it has heard argue, weighed by its own creed | no: derived; claim can be evicted | not checked |
| Talk of the town | settlement | `town_talk` `queries/world_q.py:2313` | derived | no | not checked |
| What the crowd holds | crowd | `ledger`, `scar`, `stance` as for persons; no stores of its own (a crowd eats from the town or hearth larder) | | | Probe: crowds hold scars and some stances |

## 7. Offices, holders and succession

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Which offices exist, post, place, body, faction | office | `Office` `state/carriers.py:1349`; `offices.yaml` (46 rows plus 2 foreign) | `establish`, founding a place | `office.established` | Probe: 51 in the built world |
| Remit (acts the seat carries) and a holder's own grant | office / holder | `Office.remit_acts`; `Tenure.granted_acts` | `establish`, partial `revoke` (`loop/effects_governance.py:379`) | `remit.changed` | not checked |
| Holder | office | live `hold` tenure; `hold_force` `queries/world_q.py:290` | `confer`, `succeed`, `revoke`, `release`, `seize_place`, `give`, death, term end | yes: dated holds. A DEAD holder's holds are deleted with him; the log and `estates` keep the trace | Probe: 12 holds ended in season 1, 33 by season 2 |
| Vacant now, and since when | office | no field. Vacant: no live hold. Since when: the last ended hold's `until`, or `estates` for a death | as above | derivable, except a death deletes the dead man's edge | Probe: 3 vacant at build, 0 after season 1, 4 after season 2 |
| Who believes a seat is empty, and may fill it | person | `vacancies` `queries/world_q.py:7065` | his ledger and `may_fill` | no | Probe: 1 person after two seasons |
| Who may claim an empty seat (titles; kin first; bans; regency; earlier losers out) | office | `claim_titles` `state/gate.py:846`; `may_claim` `:938`; `rosters.yaml: successions` (King and Valorsmark Duke only; other head seats: any officer of the faction) | derived | derived now; the line has no stored order | not checked |
| Seats this person may claim and has heard are empty | person | `heirs_named` `queries/world_q.py:10351` | derived | no | Probe: 0 persons |
| Claimants: a claim made, contested claims on the head seat | office / realm | `succession.claimed`, `succession.contested` events; `_contested_opens` `queries/world_q.py:12859` (second claim opens a "contested" trouble) | `succeed` | yes: events. No standing list of claimants | Probe: no `succeed` act in two seasons |
| Beaten claimants' grudge | person | stance row written `loop/effects_governance.py:240-249` | a claim that lands | row has no date | not checked |
| Regent's or half-won claim, running to a date | office | `hold` with `term`; `regency_ends` `state/gate.py:886` | `succeed` | yes | not checked |
| How conferred (appointed, elected, annex, inheritance, nominated) | office | `Office.conferral` | fixed | fixed | Probe: 36 appointed, 9 elected, 3 inheritance, 1 nominated, 2 none |
| How revoked, and what it costs the man | office | `Office.revocation`; `may_revoke` `state/gate.py:1039`; `REVOCATION_DISPOSAL` `:1031` (appointed: permanent ban) | fixed | fixed | Probe: 23 seats have no revocation basis |
| Term of a post | office | `offices.yaml` `term:` rows (`:731`, `:745`, `:762`); `Tenure.term` | `confer`; matures at MATTER | yes | not checked |
| A nomination or council's consent held | office | resolution Record; `held_resolutions` `queries/world_q.py:7658`; `consented` `:7746` | `determine`, `give` | records kept | not checked |
| Parliament: who sits; whether it has worked in the last year | realm | `members_of` `queries/world_q.py:4254`; `parliament_sits` `:4212` (a stand-in: any realm bench has determined) | holds; determinations | determinations are events | not checked |
| Courts and benches: who judges a matter | settlement to realm | `judging_set` `queries/world_q.py:1637`; `courts_of` `:6099` | holds, place | derived | not checked |
| Rank of a seat | office | `seat_rank` `data/rosters.py:2610` (body not checked) | fixed | fixed | not checked |

## 8. Resigning, deposing, usurping, coup: what exists

| state or act | rung | where (`file:line`) | what it does | record left | seen in play |
|---|---|---|---|---|---|
| Laying down a post (resignation) | person | `release`, domain includes `hold` (`verb_table.yaml`); `_eff_release` `loop/effects_governance.py:330`; formed only on an edge he holds (`own_edge_declines`) | closes his `hold` | `tenure.closed` (and `commitment.ended` if a pledge closes too). No event named "resigned" | Probe: 27 `release` acts, 24 on pledges and 3 on papers, none on an office |
| Leaving a house takes its posts and land | faction | on branch `claude/v19-joining`, not merged: `house_left`, `headed_houses` | posts laid down, land passes to the head or highest member | `rung.ceded`, `tenure.closed` | not on main |
| Dismissal (removal from above) | office | `revoke` `loop/effects_governance.py:379`; some seats need a concurring body (`joint_concurrence`, the King's) | closes holds; may ban | `tenure.revoked`, `tenure.closed` | Probe: `revocation.resisted` in both seasons |
| Taking a town or a document by authority | settlement, record | `seize_place`, `seize` (`loop/effects_information.py:1885`, `:1778`) | moves a `hold` on a place or paper, never on an office | `rung.seized`, `record.seized` | Probe: 9 `seize_place`, no `seize` |
| Taking the realm's highest office (regime change) | realm | `regimes` `queries/world_q.py:12801` | a cut where another faction takes it; derived from the log, whatever the route | derived | not checked |
| Plot against a seat's holder | person to seat | `conspire` (`loop/effects_information.py:2224`); plot Proposition `plot_id` `queries/world_q.py:9877`; `target_seat` `:9883` | records who is in it; it takes no seat | `plot.laid`, `plot.joined` | Probe: `plot.laid` 9 in season 1 |
| Coup, deposition, abdication, usurpation as an act | | none | searched `verb_table.yaml`, `rosters.yaml`, `offices.yaml` for resign, abdicate, depose, usurp, coup, overthrow | | |

## 9. Petitions, cases, restraints

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Petitions sent | person to person | Record `petition`; `_eff_petition` `loop/effects_information.py:1463` | `petition` | yes: `petition.filed`, record | Probe: 2 then 21 records |
| Unanswered / ignored | person | `petition_ignored_by` `queries/world_q.py:10311`; `petition.ignored` | first stage matures | yes, event and the addressee's claim | not checked |
| Answered, part granted | person | `pleas_answered` `queries/world_q.py:2909`; `plea.granted`; `_answered` `:10199` | answering acts | yes: events | not checked |
| Carried to a bench, docketed matters, backlog | settlement to realm | `World.docket` `state/world.py:742`; `docketed` `queries/world_q.py:299`; `venue_backlog` `:961` | `carry`, `open_case`, MATTER docketing | `matter.docketed`; the list is current only | Probe: 2 on the docket after season 2 |
| Cases, filings, verdicts | person | Record `case`; `determine` writes `Tenure.degree` and sentence (`loop/effects_information.py:919`); `tried_before` `queries/world_q.py:6013` | `open_case`, `speak`, `determine` | yes: `matter.determined`, `matter.dismissed` | Probe: 1 case record after season 2 |
| Detentions, bans, who holds whom | person | section 1; `detainees_held` `queries/world_q.py:9281` | as section 1 | dated | as section 1 |
| Exile | person | none as such: `ban` is from a seat's reach; no "exiled" state | | | |
| On branch `claude/v19-complaints`: an upheld complaint orders the accused to answer | person | not merged; `_complainants_town` and court changes | determination | not checked | not on main |
| On branch `claude/v19-plea`: hunger plea, grant that failed, peace to open a road | settlement | not merged: `grant_failed`, `granted_at`, `road_enemies`, `stands_over` | plea answers, then a season | `plea.granted` events | not on main |

## 10. Orders, papers, plots, rumours

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Orders, decrees, warrants and their run of stages | person | dispensation Record with `to`, `at`, `force`, `stages`; `writs_addressed` `queries/world_q.py:7376` | `issue`, `warrant`, `dispatch`, `marshal`, `comply`, `construe`, `evade / defy` | yes: records and events | Probe: 116 then 315 dispensation records |
| Branches `claude/v19-orders`, `claude/v19-decrees`: standing orders by kind; which things may be ordered | office | not merged; `order_kinds.yaml`, `queries/world_q.py` | | | not on main |
| Charters and grants | office / place | no charter kind. Parts: instrument forms (`instruments.yaml`), `establish`, `found`, `give`, `plea.granted` | those acts | events | not checked |
| Forged papers and covers | person | Record `forgery_quality`; `_eff_forge` `loop/effects_information.py:1601`; `cover` record `:462` | `forge`, `conceal`; found by inquiry | yes: records | Probe: 19 `record.forged` in season 2; 16 cover records |
| Plots: who is in each | persons | `plot_held` `queries/world_q.py:9897`; OUGHT Proposition `plot:...` | `conspire`, `release` | dated `commit` | Probe: 11 plot Propositions after season 2 (not all opened) |
| Who knows what; who told whom | person | each ledger; `Claim.source`, `chain`, `confidence` `state/carriers.py:363` | `tell`, `lie`, letters, witness | dated claims until evicted | Probe: yes |
| Letters on the way | person to person | `World.under_way` `state/world.py:748` | post | no | Probe: 16 then 200 |
| Hidden places | settlement | `World.hidden_places` `state/world.py:735` | authored; none authored | fixed | never |
| Private cards (torn oaths, kin held, a secret of ours, two offers, plot, word due, last order) | person | on branch `claude/v19-private-cards`, not merged: `private_card`, `_card_*`; `rosters.yaml: card_ties` | derived from his ties, ledger, papers | no: derived | not on main |

## 11. Troubles already tracked from the record (read by persons and courts)

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| One row per standing or closed trouble: contested head seat, civil war, foreign war, occupation, dearth, hunger | place, sides | `troubles` `queries/world_q.py:13140`; kinds `rosters.yaml:5529` | derived from the log | yes: opening and closing event and season | Probe (rows open / closed): occupation 2 / 4, hunger 4 / 0, civil war 3 / 0, foreign war 3 / 0, contested none |
| The one "strife" a court reads now | realm | `strife_in_force` `queries/world_q.py:13819`; read `seam/wrappers/sigma.py:2705` | derived | no | Probe: `war` after two seasons |

Branch `claude/v19-succession-mends` adds nothing further: its two tests and `ban_reaches` are already in the working tree.

## Looked for and not found

- A resign, abdicate, depose, usurp or coup verb, event or field: searched `verb_table.yaml`, `rosters.yaml`, `offices.yaml`. Laying down is `release`.
- "Vacant since" on an office: `Office` has no such field; `unheld_since` is for armies (see below).
- A stored list or order of heirs: searched `successions`, `heir`. Only the title list for two seats and the kin order at death.
- Births of named persons, marriage as an act, children growing up: searched `verb_table.yaml` for marry and birth; crowds grow by `weight`, and `kin` is never opened in play.
- Legitimacy of birth, caste as law, serf or bond status: searched `rosters.yaml`, `state/carriers.py`; only `heritage` and office rank.
- Illness as a stored condition or a named disease: an illness is a lowered `body`.
- Exile; a charter record kind; money debts or loans between persons or houses.
- A feud or rivalry object between houses; a dynasty or family object.
- A trend or history of a person's health, stance or grievance beyond events and dated claims.

## Names that mislead

- `unheld_since` (`queries/world_q.py:4667`): season an ARMY record lost its holder, not an office.
- `Person.traits` comment (`state/carriers.py:1071`) says no reader reads it; `seam/wrappers/sigma.py:642` does.
- `standing_of` (`decision/options.py:2656`): a mismatch of accounts, not rank or reputation.
- `legitimacy` (`queries/person_q.py:2036`): one person's feeling about a holder, not a right to the seat; it is not birth legitimacy.
- `heir_of` (`state/gate.py:875`): answers only after a death, for one object in the estate. `continuations` is the living-side reading.
- `succeed` as a tenure kind sits in `release`'s domain and `rosters.yaml: tenure_kinds`; a claim opens a `hold`, never a `succeed` edge (no `Tenure(..., "succeed")` found in `loop/`, `boot/`, `state/`).
- `upkeep_due`: reads as arrears; returns nothing as shipped.
- `parliament_sits`: true if any realm-level bench decided something in the year, not a sitting of the Court Parliament.
- `strife_in_force`: only the mapped trouble kinds that a court reads, not all strife.
- `tensions.yaml`: a one-off draw at world build that sets goals, not a running tension.
