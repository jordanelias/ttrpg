# Strife decks inventory, part three: factions, armies and war, the Church, outside powers, duchy and realm

## Status: PROPOSED, work in progress. Facts only, no design. Lane WR. Companion to `00_BRIEF.md`.

Read at branch `claude/strife-decks` (contains `origin/main`). Paths are under `engine/season/` unless given in full.
Line numbers for `queries/world_q.py` (long file) are the function's `def` line. "Not checked" means not opened.

**The run behind "varies in play".** One world, seed 0, `build_realm(seed=0)` + `SeasonDriver.season` with `probes.chooser`,
`PYTHONHASHSEED=0`, three seasons completed (the fourth hit the time limit). Cited below as "run S1/S2/S3". One seed only:
it shows that a state can move, not how often it does. "Build" means read off the freshly built world.

## 1. Factions by name

`rosters.yaml: factions` holds ten names (build: `FACTIONS`). A faction is a Proposition plus the live `commit` edges to it; it
never acts (`rosters.yaml:2903`-on). Everything a faction "can do" is what the person in one of its seats can do.

| Faction | Members at build | Head seat (holder) | Seats held | Territories held | Army record | Role template |
|---|---|---|---|---|---|---|
| Valorsmark (the Crown) | 11 | `off_king` (Almud Almqvist) | 17 | T1 T2 T3 T5 T6 T14 | 10,027 men, 8 units | sovereign |
| Hafenmark | 4 | `off_duchess_hafenmark` (Inge Baralta) | 8 | T7 T8 T10 T17 | 5,016 men, 5 units | mercantile-procedural |
| Varfell | 5 | `off_duke_varfell` (Magnus Vaynard) | 8 | T4 T11 T12 T13 | 8,056 men, 6 units | military-order |
| Church of Solmund | 7 | `off_confessor` (Arne Himlensendt) | 7 | T9 | 1,000 men, 4 units (held by Sæmund Haelgrund) | ecclesiastical |
| Löwenritter | 4 | `off_grand_master` (Lisbeth Ehrenwall) | 3 | none | 1,002 men, 3 units | military-order |
| Restoration Movement | 4 | `off_restoration_leader` (Yrsa Vossen) | 1 | none | none | reformist |
| Guilds | 4 | none | 2 | none | none | none |
| Altonia (foreign) | 3 | none | 2 | `terr_ALT` (outside the realm) | none | none |
| Schoenland (foreign) | 1 (Rikard Solberg) | none | 0 | none (T16 has no faction holder) | none | none |
| `faction x` (placeholder, names no polity) | 0 | none | 0 | none | none | none |

Sources: counts and holdings from a build (`queries/faction_q.py:123 resolve`); head seats `rosters.yaml: factions.head_seat`
(`rosters.yaml:2939`); leaders `rosters.yaml:3005`; templates `rosters.yaml:2963`; army sizes `world_q.py:4702 army_men`.
`Ministry of the Peninsula`, `People's Revolution` and `Niflhel` are excluded or superseded by the roster's own note.
`npcs.yaml` (institutions, homes, ties) was not read row by row: membership here is the built world's `commit` edges.
`venues*.yaml` also tag buildings `serves: [Einhir]` (Varfell's lands); Einhir is not a faction.

54 cohorts (weight 156 heads or weight units, with the guards) commit to no faction, so no faction's member count or weight includes them
(`boot/realm.py:756 seat_cohorts`). Guards: 4 sworn to the King, 2 each to the Duchess and the Duke of Varfell (`cohorts.yaml: guards`).

### 1.1 What any seat may do, by remit act (`verb_table.yaml` eligibility)

| Remit act | Verbs it opens |
|---|---|
| `dispatch` | `dispatch`, `arrest`, `capture`, `march`, `marshal`, `surrender`, `raze`, `recruit`, `discharge_troops`, `declare` |
| `issue` | `issue`, `warrant`, `covenant`, `requisition`, `seize`, `seize_place`, `transfer` (also `own` or `hold:<store>`) |
| `determine` | `determine`, `open_case`, `pardon`, `interrogate` |
| `confer` | `confer`, `establish`, `retain`, `declare` |
| `convene` | `convene` |
| `revoke` | `revoke` |

Gates that narrow by faction: only the head seat may `declare` where a faction has one, else any muster-holding member
(`state/gate.py:1434 may_declare`); a war stands only while a muster-holder of either side is committed (`gate.py:1421 may_wage`);
who admits a joiner (`gate.py:1453 may_admit`); who may be levied (`gate.py:1490 may_levy`); whom a seat may order
(`world_q.py:5665 commands`: the sworn, holders of seats it may dismiss, and a third class not checked).

### 1.2 Faction by faction

"Only" means no other faction has it in the data as built. The verbs above are not exclusive; seats, bases and data rows are.

| Faction | Seats and remit acts (`offices.yaml`, `offices/orders.yaml`) | Holds | How the leader is chosen; what bars it | Only this faction |
|---|---|---|---|---|
| Valorsmark | King and Duke of Valorsmark (both Almud): all six. 6 territory lords (determine, convene, mostly issue). Royal Marshal (issue, convene, dispatch). Treasurer, Spymaster, Steward, Clerk (issue). Guard Captain (dispatch). Heir, Widow Regent, Princess (none). | Sites it owns: 109 dwelling, 15 garrison, 13 field, 3 harbour, 2 barracks, 1 smithy. Arms and grain in realm, duchy and territory stores. | King: `inheritance`, claimed by `succeed` by a holder of a title in `rosters.yaml: successions` (`rosters.yaml:4770`), never conferred. Bars: ban, custody, a filled seat. Regent title only for the named ward (`gate.py:1062 may_fill`, `regent_for`). | Throne and its duchy by one claim; deposition only by `joint_concurrence` with the Holy See (`concurring_bodies`); the sovereign against which `civil_war` is read (`faction_q.py:196`); regime 1 of `world_q.regimes`; Parliament and Ministries are its bodies (`office_bodies.faction`). |
| Hafenmark | Duchess: all six. 4 territory lords. Military Commander (convene, dispatch). Legal Advisor and Commune Representative (none). | 68 dwelling, 10 garrison, 3 harbour, 3 smithy, 1 barracks. 280 grain, 140 salt in the duchy store. | Duchess: `inheritance`; strippable by the King only if the duchy is in his holdings (`rung_above_in_holdings`). No `successions` row for this head seat: claimants are the house's officers (`gate.py:846 claim_titles`). | Barred to the Church's bench (not in `church_reach`, `rosters.yaml:4994`); the only goal to suppress Church influence (`goals.yaml`); the elected commune representative. |
| Varfell | Duke: all six. 4 territory lords. Senior Jarl West and Skald-Chief (determine). Military Jarl (convene, dispatch, determine). | 71 dwelling, 10 garrison, 7 harbour, 2 field, 1 smithy. 140 grain, 100 salt. | Duke: `elected` (electors are the seats with `determine`; election arrangement not traced). Bars as above. | An elected duke and elected Jarl seats; goals on the Southernmost (T15) and Oastad; on the Church's reach list although canon has it resisting. |
| Church of Solmund | Confessor (issue, determine, confer, revoke, convene; no dispatch). Cardinals: Fortitude (issue, convene, determine), Justice (issue, determine, convene, dispatch), Prudence and Temperance (issue, determine). Senior Inquisitor (determine, dispatch). Archbishop's Representative (issue). | T9 Himmelenger; all 41 `worship` Sites wherever they stand, 4 schools, templar quarters, 8 dwellings, 1 field, 1 garrison (`rosters.yaml: site_owner`, `faction_q.py:85`). Army of 1,000. | Confessor: `elected`, not revocable. Only seat of the head opens `excommunication_deliberation` (`loop/effects_information.py:592`). | Church courts and the `ban` sentence; bench reach by land; CI clock; `theocracy` constitution; theocratic war as ground for a claim (`world_q.py:6793`); concurrence in deposing the King; worship Sites; creed poles `solmund_orthodoxy`. |
| Löwenritter | Grand Master (convene, dispatch). Two Riskbreakers (dispatch). Vacant: Knight of the Peace (dispatch, determine), Royal Investigator (issue, convene), Riskbreaker Commander (dispatch, convene). | No land, no store of its own. Army of 1,002. | Grand Master: `appointed`, not revocable. Sworn to `off_king` (`offices.yaml:223`); releasing that oath is the authored "Split". | A landless army whose raising right is only the men already on its rolls (`world_q.py:4281 raisable_by`); Riskbreaker and Loyalty goals. |
| Restoration Movement | Leader (issue only). One sworn follower (Aldric Hann). | Nothing: no land, no store, no army, no muster seat. | `elected`, not revocable. It can `declare` but no seat of it can wage, so `may_declare` is false (`gate.py:1434`). | `einhir_restoration` creed pole; goal of evading the Cardinal of Justice; 3 cohorts are labelled its side but commit to nothing. |
| Guilds | Guild Comptroller (no remit act), Guild Leader (convene). | No land, store, army, head seat or creed (`HOLDS`, not `OUGHT`). | Both `elected` (Guild Forum, prose). Any live member admits joiners only if no seat admits (`gate.py:1453`). | Its authority is `guild`, which no arrangement in `arrangements.yaml` uses, so no court is its own. |
| Altonia | Katepano (dispatch, issue), Kommerkiarios (issue). `conferral: null`, `revocation: null`: neither seat can be filled or stripped. | `terr_ALT`, `set_alt_1`, outside the realm (`rosters.yaml:3042`). No army record. | No head seat; `head` is `None`. War declared by any muster-holding member (the Katepano). | A war against it is `foreign_war` (`world_q.py:12903`); authored aim to conquer the realm; excluded from the realm's victory and control counts. |
| Schoenland | No seat. | No faction holding; a root territory T16, the port settlement and `harbour` buildings. | None. | On `rosters.yaml`'s roster as foreign but not in `foreign_cast`, so it is present even in the control arm. No goal, leader or template. |

## 2. Faction strength, shape and standing

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Who belongs to a faction | realm | live `commit` edges; `queries/world_q.py:3712 members` | `commit`, `release`, `conspire`, death; `declare` opens a commit to a war, not a membership | yes, dated tenures (a dead person's edges are removed, `state/world.py`) | build counts above; total unchanged S1-S3 |
| Faction weight: members' weight times home territory weight times strength of word | realm | `queries/faction_q.py:244 weight` | membership; `Tenure.degree` on the commit; `tables.territory_weight` ships empty (all 1.0) | can be re-read from dated tenures only approximately (residence and weight are current) | equalled member count S1-S3 |
| Territories and settlements the members hold | territory | `faction_q.py:123 resolve` (`holdings`) | `seize`, `seize_place`, `surrender`, `give`, `confer`, `succeed`, `revoke`, death | yes, `hold` tenures are dated and closed ones kept | yes: Hafenmark 5 to 4, Church 1 to 2 (S1-S2) |
| Seats the members hold | office | `faction_q.py:123` (`seats`) | `confer`, `succeed`, `revoke`, `release`, `establish`, death, `duty` terms | yes, dated tenures | yes: Valorsmark 20, 16, 18; Löwenritter 3 to 4 |
| Faction head | realm | `queries/world_q.py:8910 head` (graded `commit`, else the head seat's holder) | head seat changes hands; no build writes a graded faction commit | yes via the seat's tenures | not observed to change S1-S3 |
| Footprint, presence, largest holder's share, provinces held | settlement to realm | `faction_q.py:161 standing`; `world_q.py:3868`, `:3905`, `:5084`, `:5129` | holds and movement | partly (holds dated; presence is `contain`, dated) | not checked. Read only by `harness/` and the play surface |
| Places the faction's institution reaches from an office | rung | `faction_q.py:99 influence_rung` | holdings, seats, owned Sites | as holdings | not checked. Read only by `harness/strife.py` |
| Sites a faction owns | settlement | `faction_q.py:92 owned_site_rungs`, `:85 owner_of` | the rung's holder changes; `worship` is fixed to the Church; `build`, `raze` | Site existence yes by Events; condition is current only | not checked |
| Persons sworn to a seat (its establishment) | office | `faction_q.py:185 subordinates`, `world_q.py:5637` | `oblige`, `release`, term lapse, death | yes, dated | yes: `duty.taken` 13 by S1, `duty.lapsed` 13 by S3 |
| Upkeep a seat owes each sworn person | office | `Office.upkeep` else `default_upkeep` 1; `world_q.py:6179` | fixed at the start; `transfer` pays and renews the term (`oblige_term` 4, half on a Partial oath) | payments are Events; arrears not stored | `upkeep_due` is off: `upkeep_lead` is `None` |
| A frozen faction sheet: members, holdings, seats, head | realm | Record `faction_sheet` minted by `survey` (`loop/effects_information.py:1501`) | only a new `survey`; goes stale | yes, as dated snapshots, where someone made one | yes: `faction.surveyed` 7 by S1, 11 by S3 |
| What one person thinks of a faction, -3 to +3 | person | `queries/person_q.py:2145 opinion` | their claims and convictions | no, computed from the ledger | not checked |
| Cohesion or internal split | realm | not stored. Nearest: each member's commit strength (`world_q.py:8955 commit_weight`), `opinion`, plots | n/a | n/a | n/a. See "Looked for and not found" |

## 3. Leadership, succession, oaths and pacts

Succession is being built on `claude/v19-joining`; only its states are listed.

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| A seat is vacant | office | no live `hold` on the Office | death, `revoke`, `release`, filled by `confer`/`succeed` | yes, dated tenures | 3 seats vacant at build (the order seats) |
| Who may claim an inherited seat | office | `state/gate.py:846 claim_titles`; `rosters.yaml:4770` | title holders change | yes via tenures | not checked |
| Two claims on the head seat (`contested`) | realm | `world_q.py:12763` region, `_contested_opens`; second `succession.claimed` | `succeed` | yes, Events | not seen S1-S3 |
| The head is held, vacant or captive (`minority` rostered) | realm | `rosters.yaml:5518 era_rule_standings`; replay in `world_q` | death, `detain`, pardon | yes, replayed from the log | no change seen; no emitter for `minority` |
| A vassal is sworn upward to the sovereign | duchy | `oblige` to `off_king`: Duchess, Duke of Varfell, Grand Master and household (`offices.yaml:223`) | `release` closes it; new `oblige` | yes, dated | build: 8 sworn to the King |
| Allegiance broken (an oath or commitment ended) | person to realm | `tenure.closed`, `commitment.ended`, `duty.lapsed` Events | `release`, lapse, death | yes, Events | yes: `commitment.ended` 14 by S1, 30 by S3 |
| A house left takes back its posts and land | office | on branch `claude/v19-joining`, not merged | `release` | yes | not checked |
| Admission to a faction | realm | `gate.py:1453 may_admit`; `admitted_to` on `claude/v19-joining`, not merged | seats change | n/a | `commitment.refused` 99 by S3 (all commits, not only factions) |
| A plot against a seat holder, and its members | person | Proposition `plot:...`; `conspire`; `plot.laid`, `plot.joined` | `conspire`, `release` | yes, Events and dated commits | yes: `plot.laid` 9 by S1, `plot.joined` 14 by S3 |
| A plot is ripe (members outnumber the holder's sworn) | office | on branch `claude/v19-motion`, not merged (`world_q.plot_ripe`) | plot and oath changes | yes | not checked |
| A covenant offered, and how strongly it binds | person to realm | Record from `covenant`; `world_q.py:9063 covenant_in_force` | `covenant`, both parties' `commit`, `release` | Record yes; strength computed now | yes: offered 148, failed 159, refused 54 by S3 (fail/refuse count per attempt) |
| A covenant was broken | realm | `world_q.py:9070 breach_strength` | a `commitment.ended` on its terms | yes, Event | not checked |
| An instrument in force (writ, decree, charter, title, covenant) and what each person still owes under it | rung | `world_q.py:9153 in_force`, `:9216 dues` | `issue`, `covenant`, term runs out | Record yes; `dues` computed for the current period only | build: 6 `dispensation` Records; `dispensation.issued` 62 by S3 |
| An ally on one side of a war | realm | `world_q.py:8881 side_in` (invited by a writ from a party's seat, plus own `commit`) | writ, `commit`, `release` | yes | not checked |
| Orders refused or defied | person | `compliance.withheld`, `terms.declined`, `march.refused` (the last is a gate refusal, not a choice) | `evade / defy`, `comply` | yes, Events | yes: withheld 6 by S1, 42 by S3 |
| Persons banned from seats of a purview | office | `ban` tenure; `world_q.restrained` (near `:3405`) | verdict, revocation of an appointed or nominated seat (`gate.py:708`), `pardon` | yes, dated | yes: `duty.banned` 9 by S3 |
| Persons detained | person | `detain` tenure; `world_q.py:9281 detainees_held` | `arrest`, `capture`, field capture, verdict, `pardon` | yes, dated | not seen S1-S3 (`arrest.refused` 1) |

## 4. War, occupation, conquest and peace

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Two factions are at war | realm | `world_q.py:8717 at_war`, `:8749 war_between`; a WAR Proposition with a live muster-holder commit | `declare`; `commit`; `release`; death; a newer declaration; passes with the seat (`:8788`) | yes: Proposition with `when`, dated commits, `war.declared` Event | yes: 6 wars in S1, 7 by S3; none at build |
| Civil or foreign war | realm | `world_q.py:12903`; `faction_q.py:196 civil_war` | as above | yes | S1: 3 civil, 3 foreign (all Altonia) |
| Seasons a war has stood | realm | `troubles` row `opened_season` (`world_q.py:13140`) | time; closes when nobody wages it | yes, computed from log; a dormant war revived reads as unbroken (stated limit) | yes |
| War is waged anywhere by this faction | realm | `world_q.py:4323 at_war_anywhere` | as war | yes | yes |
| What a war was declared over (claims to rungs) | territory | `world_q.py:6936 claimed_rungs` | `utter` a claim; the rung changes hands | yes | not checked |
| Grounds on which a claim may be uttered (lost land, seat once held, refused succession, theocratic war) | territory | `rosters.yaml:1570`; `world_q.py:6793` on | the Events named | yes | not checked |
| An aim to take land, or unheld land claimed, as grounds | territory | on branch `claude/v19-war-aim`, not merged (`_aimed_at`, `claimed_unheld`) | commits, claims | yes | not checked |
| Places a commander knows his side may fight (fronts) | settlement | `world_q.py:8162 fronts_known`, from his own ledger | `march.declared` claims | per ledger; claims age out | not checked |
| A march under way, and who is in it | settlement | `Person.under_way`; `world_q.py:4813 marching_host`, `:4839 march_origin`, `:5026 army_days` | `march`, arrival, turning back | the current march only; `march.declared`, `army.arrived` Events remain | yes: declared 5/15/23, arrived 3/7/9 |
| Battles fought, won and lost | settlement | `field.won`, `field.lost`, `field.unopposed` Events | `march` | yes | yes: won 3 by S1, 7 by S3 |
| A siege stands, and its host | settlement | `world_q.py:4539 besiegers`, `:4544`, `:4556` | `march`, peace heard, unfed besieger (`loop/matter.py:555`) | `siege.pressed` Events; the live siege is current state | yes: `siege.pressed` 2 by S3, `travel.turned_back` 3 |
| A faction occupies a place (soldiers marched in) | settlement, territory | `world_q.py:4017 occupies` | marching in or out | current reading; arrivals are Events | yes: 3 `occupation` troubles at S1, still open S3 |
| Occupation as a standing trouble, with who holds against whom | settlement | `troubles` kind `occupation` | arrival, taking, hand-over, release | yes, replayed from the log | yes (set_s_019, 024, 028) |
| Occupying and taking: a right to seize or raze | rung | `world_q.py:4439 occupying_faction` | occupation | current | `rung.seized` 2/3/3, `rung.razed` 1 |
| A place surrendered or ceded | settlement | `loop/effects_information.py:1911 _eff_surrender`; `give` | `surrender` (needs a siege) | yes, Event | not seen |
| Peace offered to a committer, or a peace accepted | person | `world_q.py:7104 peace_offered`, `:4758 peace_heard`, `person_q.py:3303 peace_letters`, `peace.accepted` | `covenant`, letters, `commit`, `release` | yes, Events and Records | no `peace.accepted` seen S1-S3 |
| Realm at peace or not, and era cuts | realm | `world_q.py:13295 _peace_cuts` | major troubles and time (`era_war_seasons`, `era_quiet_seasons`) | yes, computed from log | not checked |
| Plunder or levy taken from a town by a seat | settlement | `requisition.taken`, `.resisted`, `.unlicensed` | `requisition` | yes, Events | yes: taken 5, resisted 3 by S3 |
| Men of named factions posted as walls or garrison building | settlement | `world_q.py:4390 garrison_sites` (a Site, not soldiers) | `work`, `sabotage`, `raze`, cards | condition current only | cards can cut it; not checked |

## 5. Armies

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| An army's units, troop types, and which cohorts fill them with how many men | realm | `army` Record; keys `modules/mass_battle/armyrecord.py:63`; `world_q.py:4702`, `:4714` | `recruit`, `form_unit`, `assign_troops`, `disband_unit`, `discharge_troops`, battle losses | no: the Record is overwritten; `army.*` Events mark that it changed | yes: `army.recruited` 1/2/3 |
| Fewest men that count as an army, most in a unit | realm | `world_q.py:4295 army_floor`, `:4299`-on `unit_cap` | fixed by the module | n/a | n/a |
| Who commands it (the Record's holder) | person | `world_q.py:4594 army_commander` | `give`, death, holder moves | yes, dated `hold` | build holders in section 1 |
| Commander's post, doctrine, footing (peace a quarter, war full) | realm | `armyrecord.py:63`, `FOOTING_SHARE` | army verbs; footing wanted follows `at_war_anywhere` | no, overwritten | not checked |
| Standing order an army fights a place under | settlement | `world_q.py:4930 standing_order` | `marshal` | yes: older orders are kept | `order.marshaled` not seen |
| Men absent (injured or fled) and men who deserted | realm | computed on read, `world_q.py:4607 army_read`; `aftermath.recuperation: 'on'`, window 3 (`references/troops.yaml:184`) | battle losses, then time | losses dated on the Record; deserters are observations on the next write | not checked |
| A leaderless army thins away | realm | `world_q.py:4684 _dispersed` (one keyed draw a season since unheld) | no holder | computed, not stored | not checked |
| Casualties and prisoners of a field | person, cohort | cohort `body` and army row; `detain` tenures (`loop/effects_combat.py:375`-on) | battle, `capture`, `pardon` | person deaths yes; a cohort's captured are only a count in the fold | not checked |
| An army is away from its faction's land, and which treasury feeds it | province | `world_q.py:4894 away` | marching | current only | not checked |
| An army abroad went short of food | settlement | shortfall observation on the treasury's `stores.changed` (`loop/matter.py:555`); `standing_ration` True | store falls | yes, Events | not checked |
| A besieger went home unfed | settlement | `travel.turned_back` (`matter.py:555`) | as above | yes | 3 `turned_back` by S2 (cause not separated) |
| Cohorts a commander may levy, and what trains them | settlement | `world_q.py:4309 levy_cohorts`, `:4281 raisable_by`, `:4565 training_sites` | holds, commits, seats | current | not checked |
| Raising barred (besieged or enemy-held town) | settlement | `world_q.py:4300` region `barred_from_raising` | siege, occupation | current | not checked |
| Days of road from an army to a place; place marched from | realm | `world_q.py:5026 army_days`, `:4839` | roads cut, movement | current | not checked |
| An army's whole road is blocked | realm | `army_days` returns `None` | sieges, war | current | not checked |
| Doors shut against a lord's soldiers by a risen town | settlement | on branch `claude/v19-rising`, not merged (`risen`, `soldiers_in`, `shut_to`) | petition refused, rising, soldiers | yes, read from log | not checked |
| A muster or hold-the-town errand is due | office | on branch `claude/v19-orders`, not merged (`musters_due`, `holds_due`) | war, siege heard | current | not checked |

## 6. The Church, creeds and doctrine

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Church influence (CI), 0 to 100, start 28, at most 5 a season | realm | `queries/world_q.py:6867 clock`; `rosters.yaml:7280` region, row `church_influence` | seizures, offices, cases and determinations by a churchman; commitments to the creed; arrests, seizures, departures against it | yes: a fold of the log at any season (`tick=`) | yes: 33, 38, 43 at S1-S3 |
| Which CI band is reached (40, 55, 60, 65, 80) | realm | `rosters.yaml` bands; fixtures `ci_assertive` to `ci_ascendant` | CI | yes | 40 passed by S3. No band triggers anything; readers are `harness/` only |
| CI as one person believes it | person | `queries/person_q.py:1829 believed_clock` | claims heard | per ledger | not checked; no game-loop reader found |
| Church seats' reach over an accused (by whose land they stand on) | territory | `state/gate.py:1150 _church_reaches`; `church_reach` = Church and Varfell lands | land changes hands | yes via holds | not checked |
| A sentence of the Church (`ban`) on a person | person | `ban` tenure; `arrangements.yaml:463` region `disposes: ban`; `offences.yaml` `church:` column | `determine` in a church court, `pardon` | yes, dated | `duty.banned` 9 by S3 (bans not split by issuer) |
| Offences known and charged (killing, forgery, conspiracy, defiance, ...) | person | `offences.yaml`; claims in ledgers; case files | the offending Events; `open_case` | yes, Events and Records | `case.opened` 1 by S2; `matter.determined` 2 by S3 |
| Inquiry into a matter (findings, confessions) | person | `finding.made`, `confession.*`; `examine`, `interview`, `interrogate`, `research` | those verbs | yes, Events | not checked |
| Church sites and their condition | settlement | `worship`, `school` Sites; `faction_q.py:85` | `work`, `restore`, `sabotage`, `riot`, `raze`, `build` | existence by Events; condition current | build: 41 worship, 4 schools |
| Who in a town holds which creed, by share, and how divided it is | settlement | `world_q.py:2330 creed_shares`, `:2340 creed_divide`; two creeds `rosters.yaml:4309` | `argue`, conviction crisis, `speak`, movement, births | no: current convictions; moves are Events (`pursuit.moved`, `conviction.moved` not checked) | not checked here |
| Commitments to the Church creed or the Restoration creed | person | `commit` tenures to `fac_church_of_solmund`, `fac_restoration_movement` | `commit`, `release` | yes, dated | total `commitment.made` 40 by S1 (not split) |
| Utterances of doctrine and whether the room believed | person | `proposition.uttered`, `.believed`; `argue` | `utter`, `argue`, `speak` | yes, Events | yes: uttered 115 by S3 |
| Holders of authored religious aims (find heresy, raise tithes, keep archives, free the Templars) | person | `goals.yaml`; Propositions `prop_npc_*` | fixed at the start; commits can be released | yes | build |
| A theocratic declaration of war | realm | `war.declared` by a Church actor; `harness/clocks.py:102` | `declare` by the Confessor | yes | Church is a party to 2 wars at S1 (actor not checked) |

## 7. Law, Parliament, courts

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Who sits in Parliament: every holder of a seat at territory rung or higher | realm | `world_q.py:4254 members_of`; `rosters.yaml: office_bodies.members` | seats filled or emptied | re-derivable from dated holds | not checked |
| Sittings: what was docketed, carried, advanced, determined, failed to dispose | realm | `DocketItem`, `matter.*` Events; `world_q.py:6890` region `sitting_events`, `:990 sittings_before` | `carry`, `convene`, `speak`, `determine`; lapse | yes, Events | yes: `petition.carried` 2, `matter.determined` 2, `matter.docketed` 1 by S3 |
| Breaking point: turmoil at 7 or more and recent sittings disposing of nothing, as a person believes | person | `person_q.py:1862 believed_breakdown` | clock and sittings | per ledger | readers found: `harness/` only |
| A court has too few judges, or none may judge this accused | rung | `loop/effects_information.py:595 _court_for` (`unheard` on the case file) | seats, ground, ban | yes, on the Record | not checked |
| Which court claims a matter (authority: polity or church; venue rung) | rung | `_court_for`; `state/gate.py:1205 may_determine`; `rosters.yaml:5007` | seat and ground | n/a | no dispute between courts is a state |
| Court faults: who refused an order, whether a speech was made on a matter | person | on branch `claude/v19-court-faults`, not merged (`order_refuser`, `sole_addressee`) | answers to papers | per ledger | not checked |
| An upheld complaint orders the accused to answer | person | on branch `claude/v19-complaints`, not merged | verdict | yes | not checked |
| Petitions filed and waiting, ignored or granted | rung | `petition` Records; `petition.filed`, `.ignored`, `plea.granted` | `petition`, `carry` | yes, Events | yes: filed 2/20/35 |
| The constitution in force (which proceedings are lawful): default `crown`, or `theocracy` under a churchman | realm | `world_q.py:13791 constitution_of`, `constitution_in_force`, `lawful` | head seat holder's faction | computed; holds dated | not seen to change |
| Decrees and licences in force at the start (Himmelenger charter, three duchy titles, guild licence, oath of the order) | realm, duchy | seeded `dispensation` Records (`boot/realm.py`, `claims/charters.yaml`) | `issue`, `destroy_record`, `forge` | yes, Records | build: 6 |
| Forged and protested paper in circulation | person | `record.forged`, `record.protested` | `forge` | yes | yes: forged 51, protested 5 by S3 |

## 8. Outside powers

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| A foreign power is at war with a domestic faction | realm | `troubles` `foreign_war`; `data/rosters.py:2782` | `declare` | yes | yes: Altonia in 3 wars at S1 |
| Altonia's standing aim on the realm and on Valorsplatz | realm | `goals.yaml:470`, `:486` | fixed at the start | yes | build |
| Altonian officers, their homes and stores | settlement | `set_alt_1`; optional `stores` key ships absent | movement | yes | Altonia holds 1 territory throughout |
| Foreign soldiers in the realm | rung | `occupies` over Altonian members; no Altonian army Record | `march` | yes if it happens | not seen |
| Schoenland's port and buildings | settlement | T16/S-037, `venues.yaml`; no `contain` into the realm (`boot/realm.py:1870`) | not checked | n/a | not seen |
| A sealed instruction from the Emperor to the Katepano (tutor the Prince; befriend an unhappy duke); a late Schoenland ship | settlement | on branch `claude/v19-sites`, not merged (`deck/outside.yaml`) | a card draw; paper to the seat holder | yes, Record and card Event | not checked |

## 9. Duchy and realm as political bodies; era; regime

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| Which territories lie in which duchy | duchy | `contain` edges set by the builder from the starting holder (`boot/realm.py:1847`-on) | fixed at the start: a seizure moves the `hold`, not the containment (no writer found) | yes | no |
| Who holds a duchy or the realm (governing hold) | duchy, realm | `world_q.governing_hold`; `rung_holder` chain | `succeed`, `confer`, `seize` | yes, dated | build holds; not seen to move |
| Share of the realm held by the largest holder; rungs nobody holds | realm | `world_q.py:5084 sovereign_fraction` | holds | re-derivable | not checked |
| Provinces (territories grouped by common holder) | province | `world_q.py:5129 provinces_of` | holds | re-derivable | not checked |
| Stores of the realm, duchy and territory rungs (grain, salt, arms, harness) | duchy, realm | `Rung.stores`; build values in `boot/realm.py:1335 seed_stores` | `transfer`, `requisition`, spoilage, army rations | current only; writes are `stores.changed` Events | yes: `stores.changed` 77 to 243 |
| Turmoil, 0 to 10 (tension 3, crisis 7, collapse 9) | realm | `clock(w,'turmoil')`; `data/fixtures.py:2286` | seizures, battles, razings, deaths, resisted arrests, marches, undetermined and dismissed matters; lowered by `matter.determined` and `succession.claimed` | yes, fold of the log | yes: 10 (the ceiling) from S1 |
| Every open or closed trouble of the realm (contested, civil war, foreign war, occupation, dearth, hunger) with place, sides, seasons | realm | `world_q.py:13140 troubles` | the Events each reader row names | yes | yes: 9 at S1, 10 at S2-S3 |
| Era conditions and era cuts | realm | `rosters.yaml:5529`; `world_q.py:13340` region; `person_q.py:3675 era_known` | major troubles | yes | not checked |
| Regimes: a new one when another faction takes the highest office or the constitution changes | realm | `world_q.py:12801 regimes` | head seat | yes, computed from log | one regime (Valorsmark) through S3 |
| Which truth tests are lawful (a proxy, not a "regime of truth") | realm | `arrangements.yaml: context.constitutions` (`unlawful`, `admits_add`, `admits_drop`) | constitution in force | computed | not seen to change |
| Endings reached (victory selectors) | realm | `world_q.py:5370`-`5480` region | holds, troubles | computed | not checked |

## 10. Torn ground at realm scale

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| The torn-ground Sites (`locked_ground`, `snapped_ground`, `oscillating_ground`) and their condition | settlement | Sites; `loop/matter.py:769 GROUND_HARMS` | wear and pull (`matter.py:238`), works | existence and ruptures by Events | build: one of each; not checked |
| Territories next to a broken Site | territory | `loop/matter.py:216`, `:666` | Site condition | current | not checked |
| Site rupture announced | settlement | `site.ruptured` (`matter.py:317`) | a draw beside a broken Site | yes | not seen S1-S3 |
| A person's Thread sensitivity and reading | person | `Person.thread_sensitivity`; `thread_read` | fixed at the start | n/a | no |
| The Calamity's source (the T15 wound) | territory | `build_realm(wound=False)` default: not built | n/a | n/a | absent in play |

## 11. The Southern Einhir and others held lower

| state, in plain words | rung | where held or worked out (`file:line`) | what changes it | course over seasons survives? | varies in play? |
|---|---|---|---|---|---|
| A person's or cohort's descent (`southern_einhir` 16, northern 25, central 10, schoenlander 2, altonian 2, none 45) | person | `Person.heritage`; `cohorts.yaml:81` | fixed when made (census gives it to newborns, `rosters.yaml:1655` region) | n/a | no |
| Southern Einhir cohorts live in Varfell's T4, T12, T13 | territory | `cohorts.yaml:81` | movement | contain edges dated | not checked |
| How one person regards another by descent | person | `queries/person_q.py:1940 heritage_regard` | the regarder's creed | no | not checked |
| Political weight of a territory (hook for lowering the Einhir lands) | territory | `tables.territory_weight` | ships empty | n/a | no |
| Authored aims of Einhir restoration and suppression | person | `goals.yaml`; `rosters.yaml:3281` | commits | yes | build |

## Looked for and not found

| Expected state | What was searched |
|---|---|
| Faction mandate, legitimacy, influence or standing clock | `mandate` in `.py`/`.yaml`: only case prose. The only clocks are `church_influence` and `turmoil`. `FactionStanding` is a reading, not a clock. |
| Stored legitimacy | `person_q.py:2036 legitimacy` is computed per person and read (`sigma.py:406` reception of a claimant, `world_q.py` near `:9910`, `storybar`). No faction figure. |
| `legitimacy+/-`, `faction+/-`, `precedent` disposals | Declared (`arrangements.yaml: disposal`, `rosters.yaml:5068`); no code that performs them found (grep over `loop/`, `queries/`, `seam/`). |
| Cohesion, factional split, loyalty | `loyalty` is a build input only (`boot/realm.py` turns it into a stance, `data/cast.py:724`). The `Split` is one `release` by the Grand Master, with no reader for it found. |
| Truce, armistice, war exhaustion, war score, reparations | `truce|treaty|alliance` over rosters, verbs, npcs, offices: only `treaty` as a matter kind (`rosters.yaml:5058`). Peace is a released commit or a letter. |
| War aims as a field of a war | A WAR Proposition names two factions only; aims are inferred from claims and goals. |
| Vassalage or feudal obligation as a state (tribute, levy owed to the throne) | Only the `oblige` edge; `covenant_in_force`'s tribute consumer is named and not wired. |
| Army morale, discipline carried between seasons, stamina | No stored morale on the army Record; `fatigue.carry: 'off'` (`troops.yaml:163`). |
| Army pay, arrears, provisions held by an army | No key in `armyrecord.py:63`. Food comes from the marching seat's rung; upkeep is per sworn person and the arrears reading is off. |
| Seasons under arms, seasons from home, homesickness | Not stored; `march_origin` and `army_days` give distance now only. |
| Refusal to march by soldiers, mutiny | `mutin|refus.*march` in `loop/`, `queries/`: `march.refused` is a gate refusal; `duty` and `compliance` are individual. Desertion is only the computed one above. |
| Tithes, Church levy, Church treasury, Church land request | `tithe` in verb, roster and arrangement data: only goal text. Church ground moves by `seize`, `give`, `confer` like any land. |
| Excommunication as its own state, inquisition tribunal record, disputation verb or standing | The sentence is a plain `ban`; `disput` in code means a grievance (`disputes_held`); no disputation verb in `verb_table.yaml`. |
| Laws as a stored code, repeal | Only `dispensation`/`covenant` Records and the constitution reading. |
| Parliament votes, divisions, motions lost, who is unheard | Sittings decide by the judging bench and draws (`bench_quorum` 1); "unheard" in code is a speech or case refusal, not an unrepresented group. |
| Jurisdiction disputes between courts | `_court_for` picks by the opening seat's authority; no contest of jurisdiction. |
| Foreign envoys, embassies, trade demand, scheduled arrivals | `rosters.yaml: foreign_cast` note says not built; envoy paper only on `claude/v19-sites`. |
| "Regime of truth" reading | Not found under that name. |
| A garrison of soldiers billeted without leave | `garrison` is a wall Site; `offences.yaml` has no such offence. |

## Names that mislead

| Name | What it does |
|---|---|
| `faction_q.standing` | Footprint, presence, largest holder's share and provinces at a rung. Not reputation or legitimacy. Harness and play surface only. |
| `decision/options.py:2656 standing_of` | The gap between what others told about a person and what they saw themselves; 0 is good. |
| `world_q.standing_at` | Which faction members are physically at a rung. |
| `sovereign_share` | The share held by whoever holds most at that rung, not by the sovereign or the faction asked about. |
| `faction_q.weight` | Head count with multipliers. Not armed strength (`fixtures.py:1552`, `sigma.py:1215`). |
| `faction_q.head` | Reads a graded `commit` that no build writes; in practice the head seat's holder, `None` for Guilds, Altonia, Schoenland. |
| `faction_q.civil_war` | Needs both heads sworn to the sovereign; its only reader is `harness/clocks.py`. The `troubles` civil/foreign split is a different rule. |
| `church_influence`'s bands `mass_seizure`, `dominant` | Labels only; no band does anything. |
| `army_read`'s docstring "recuperation off (shipped)" | `references/troops.yaml:185` ships it `'on'`. |
| `garrison` Site | Walls, not men; `garrison_loss` cards cut the Site. |
| `influence_rung` | How far an institution's holdings reach, not influence over anyone. |
| `office_bodies.members` | Only Court Parliament has a membership rule; every other body refuses. |
| `terr_T16` / Schoenland | On the foreign roster but outside `foreign_cast`, so the control arm still has it. |
| `disposal` writes `legitimacy+`, `faction+` | Declared names with no performer found. |
| `world_q.clock` | A fold of Events, not a timer; only two clocks exist. |
