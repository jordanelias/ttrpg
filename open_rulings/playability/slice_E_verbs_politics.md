# Slice E: verb menu, time, governance, factions, strife (tree 303638db)

"Ran" = I executed it (seed 1, one season, `harness.play_surface`, scenario `life`; King = p_npc_020, commoner = p_npc_001). "Read" = code/data opened, not executed. Paths are under `engine/season/` unless shown.

## 1. Map
- `verb_table.yaml`: 75 verbs (`:157` to `:3705`), 5 strata. Each row: eligibility (`own` / `remit:<act>` / `hold` / `presence`), `requires`, writes, emits.
- The offer is verb × operands × choice fan (`decision/options.py:2157`, `:2204`, `:2269`) × seat it is done through. `decision/sheet.py:329` returns one flat ranked list.
- Time: season = 90 days in 5 stretches; 5 meetings/fights and 5 written pieces (`data/fixtures.py:342-355`); 9 act "forms" (`data/days.py`, `MET…WORK`); roads cost days.
- Governance: 32 seats in `offices.yaml:208` + 3 in `offices/orders.yaml`; 6 remit acts; 5 conferral bases; 5 revocation bases; 3 successions; 9 ranked ladders (`offices.yaml:179`); 14 instrument forms (`instruments.yaml`).
- Drama: 6 tensions, 3 deck files, strife kind lists (`rosters.yaml: strife_kinds`), eras computed, not stored.

## 2. Player contact (ran)
| seat | offers at 5 deliberations | verbs per offer | questions listed |
|---|---|---|---|
| commoner | 16, 43, 91, 108, 36 | 8–14 (15 in all) | 1, 95, 29, 51, 54 |
| King | 1,234, 2,509, 2,960, 3,078, 4,949 | 24–38 (41 in all) | 24, 312, 127, 164, 141 |

(Later offers depend on the pick; I used the printed control pick, `take_ranked`, `sheet.py:234`.)
- Commoner rows are mostly `train` (138 of 294) and `interview` (46). No `work`, `craft` or `petition` row was offered.
- King rows: `covenant` 7,144 of 14,730 (48%), `issue` 2,464, `forge` 1,431.
- 34 of 75 verbs were offered to neither seat (many are condition-gated; one seed, one season).
- The player sees per row: ids, six score terms, sometimes a believed chance, form and days. `Situation` shows the meeting budget only (`sheet.py:273`); the five-written-pieces count is not in it.
- `proposals/2026-12-25-gameplay-read.md` §4.2 and §9 row 4 reported the same explosion independently (reference only).

## 3. Item table
Classes: CUST customization, STRAT strategic choice, DRAMA world drama, SIM realism sim, BOOK bookkeeping.

| id | item | distinguishes | writes | reads / changes outcome | player chooses? sees? | class | candidate | ruling |
|---|---|---|---|---|---|---|---|---|
| E01 | 75 verbs as the menu unit | 9 player concepts (below) | verb_table | resolve | chooses rows | mix | FOLD to about 20 headline actions with parameters; keep rows underneath | D-36 kept three organising verbs "each survives the cut test by one band" |
| E02 | "through which seat" fan | the seat hat | options.py | purview; `modifier` before own bench (`offices.yaml:215` comment) | yes, as duplicate rows | BOOK | FOLD: auto-pick the seat that can do it; ask only if results differ | none found |
| E03 | Instrument forms (`issue`, `covenant`) | 14 forms, each with due/forbears clauses | options.py:2204 | `world_q.py:8015` on, `person_q.py:2906` (read) | yes, as separate rows with no clause text | CUST | KEEP forms; FOLD into one "draw up a writ/agreement" composer | — |
| E04 | `tell` / `lie` / `utter` | truth flag; audience; making a public Proposition | verb_table:934, 2828, 3667 | yes | yes | STRAT | FOLD "Say…" (true/false; to one / in public) | A-119: influence verbs call the contest |
| E05 | `examine` `research` `surveil` `reconstruct` `survey` `thread_read` (+`interview`, `interrogate`) | target type; thread gate; calm/press | `writes []` for most | findings via `finding.made` | yes | STRAT (method) / BOOK | FOLD "Investigate <target>" (method follows target); keep "Question (calm/press)" | A-25 calm/press |
| E06 | `petition` → `carry` → `open_case` → `speak` → `determine` → `comply`/`evade`/`construe` | steps of one legal process | Record.stages, DocketItem | court chain | yes | BOOK (`carry`) / DRAMA (`speak`, `determine`, `evade`) | FOLD `carry` into `petition`; KEEP speak/judge/answer | A-119; T3 petitions free |
| E07 | `issue` `warrant` `dispatch` `marshal` `order_unit` | five kinds of order | verb_table:1188, 1247, 686, 1739, 3574 | executors; standing order read by the field | yes | STRAT | FOLD "Give an order" (kind, to whom); management screen | A-104: management orders "do not cost scene budget"; R13, R15 |
| E08 | `recruit` `discharge_troops` `form_unit` `assign_troops` `disband_unit` `order_unit` | 6 army admin ops, all write `Record.subject_matter` | verb_table:3355–3574 | army | yes | CUST | FOLD into one army-design screen; keep every parameter | A-104 names "raise army" a menu order |
| E09 | `seize` vs `seize_place`; `arrest` vs `capture` | basis (warrant / occupation); by law or by force | verb_table:2567, 2614, 256, 1449 | yes | yes; names near-identical | STRAT | FOLD `seize`+`seize_place`; keep arrest/capture as "Detain (with warrant / by force)" | none found |
| E10 | `move` vs `migrate`; `work` vs `restore` | settle or visit; both write `Site.condition` | verb_table:1818/1876, 2163/3705 | same cells | yes | BOOK | FOLD each pair (a "stay" flag; "Work on a site") | S1: commons move only under need |
| E11 | `confer` `retain` `establish` `revoke` `oblige` `succeed` | appoint / hire / create post / strip / join / claim | Tenure | yes | yes | STRAT, DRAMA | KEEP (contestable); group as one "Offices" screen | ED-IN-0256; RS-27 heir claims; F3 |
| E12 | Meetings/fights cap (5) | scarcity | budget.py | packer | yes, shown | STRAT | KEEP | R8, R11, R23 |
| E13 | Written-pieces cap (5) with free first reply, free orders | second currency plus exceptions | days.py `LETTERS`, `first_reply` | packer | cap not shown in `Situation` | BOOK | KEEP as ruled; show the count, or folding exceptions into "orders are free" | R2, T3, R13 |
| E14 | Days (90) and 9 act forms | travel, long work, court days | days.py | packer, post | days shown per row | STRAT (travel, long work) / BOOK (the rest) | KEEP days; HIDE the 9 form names | R23 keeps lengths adjustable |
| E15 | March posture | ships one member `storm` (`rosters.yaml:1455-1472`) | payload | `Invested` only under besiege | no choice | STRAT | DEEPEN: add besiege | F3 licenses surrender |
| E16 | Store-move amount | ships one member `1000`‰, i.e. take everything (`rosters.yaml:1484`) | payload | `_amount_of_share` | no choice | STRAT | DEEPEN: 25/50/100 (the roster's own note names this flip) | A-56 |
| E17 | 9 faction ladders, 66 ranked posts | standing | `World._grant_remit` stamps `Tenure.post` | `person_q.py:3862, 3925` (regard), livery | no act assigns a rank | SIM as built | DEEPEN (promotion) or cut to 3–4 ranks per faction | CR-32 session assumption; no Jordan row found |
| E18 | Revocation bases | 5 values; seats: none 15, above-same-faction 14, above-in-holdings 2, joint 1; `same_rung` and `holder_of_rung` 0 (counted) | offices.yaml | `state/gate.py` | player sees only allowed rows | BOOK | KEEP 3; `same_rung`, `holder_of_rung` are unused by shipped seats | ED-IN-0256 "rung above of same faction" |
| E19 | Conferral bases | appointed 19, elected 9, inheritance 3, nominated 1, annex 0 | offices.yaml | `state/gate.py:760` FILLED_BY | yes | STRAT | KEEP (election, confirmation, claim are dramatic); `annex` has no seat and no act | ED-IN-0256 names annex |
| E20 | Concurrence (Holy See) deposition | 1 seat (`off_king`) | rosters | gate | rarely | DRAMA | KEEP: cheap, one high-drama route | CR-37 (a session assumption) |
| E21 | Rungs (8) and titles (11) | scale | world gen | purview | seen | STRAT | KEEP (scales to grand strategy) | Jordan 2026-09-02 ladder |
| E22 | Era / regime / strife / arc / story | 5 time spans | computed | strife attention stamps | seen only | DRAMA | KEEP (computed, no upkeep for the player) | R4, R24, R16–R29 |
| E23 | Event decks + 6 tensions | non-character events | `loop/matter.py:801-830` | yes | sees | DRAMA | KEEP, DEEPEN later | E1 (ED-IN-0517) |
| E24 | `knot`, `thread_read` | thread gate | `requires: —` | n/a | not offered in either run | — | leave to threadwork ruling | F3 "rules nothing on threadwork rows" |

**The nine concepts (15+7+4+8+12+11+6+10+2 = 75):** talk/bond (tell, lie, utter, argue, interview, conspire, construe, forgive, give, tie, knot, challenge, accept, commit, release); find out (examine, interrogate, research, surveil, thread_read, reconstruct, survey); paper (create_record, destroy_record, forge, conceal); court (petition, carry, speak, open_case, determine, pardon, comply, evade/defy); office/rule (confer, revoke, establish, retain, oblige, succeed, convene, declare, issue, warrant, dispatch, covenant); force (fight, capture, arrest, march, marshal, surrender, raze, riot, sabotage, seize, seize_place); army admin (6, E08); work/goods (work, craft, restore, build, found, exchange, transfer, requisition, tend, train); go (move, migrate).

## 4. Top findings, worst first

**F1. The ruler's menu is a cross-product, not a set of decisions (ran).** 1,234 to 4,949 rows per deliberation. At the first, 712 are `covenant` (6 forms × 5 subjects × up to 14 people × 2 seats) and they carry **2** distinct score vectors; `surrender`, `convene`, `establish` rows carry 1. Across all five, 1,700 of 1,700 form-variant groups had identical scores across forms. The player cannot tell the rows apart from anything printed. Precedent: Crusader Kings and similar grand-strategy games open an interaction from a person or a place, then pick terms (general knowledge, not checked). Candidate: target-first or intent-first menu; form, terms and seat as parameters. The data already allows it (the prior gameplay read says 2,818 rows concern 103 people and places, at most 11 verbs each). *Overturned by:* a shipped client that groups rows this way (none in this repo).

**F2. 36% of the King's rows are the same act offered twice under a second title (ran).** 5,269 of 14,730 rows duplicate another row except `through off_king` / `through off_duke_valorsmark`, with identical score terms and believed odds in all 5,269 pairs. Pure ceremony as presented. *Overturned by:* a resolution difference the row does not show (purview or the King's bench modifier can differ); then it should be shown, or auto-resolved.

**F3. Depth is inverted: choices fan where they do not matter and collapse where they would (ran + read).** Counterpart × form × seat fans into thousands, but a march has one posture and a store move always takes the whole stock (E15, E16). Those two are the parameters a player would want. *Overturned by:* a run showing another route to besiege or to a part-amount.

**F4. `surrender` is offered hundreds of times and can never succeed in shipped play (read; 410 rows ran).** The effect needs a standing siege (`loop/effects_information.py:1755-1781`, `queries/world_q.py:4059-4065`); a siege needs a besiege posture; `march_postures` holds only `storm`. The King is offered to surrender each of six territories (to the place itself), at zero score. Jordan ratified surrender (F3, ED-FA-0080: "Yes, yes and yes"), so **do not cut**: add besiege, and offer surrender only when besieged. *Overturned by:* a run that produces an `Invested` band.

**F5. The court and office chains read as paperwork.** `petition` then a separate `carry` to move your own paper; `open_case`; `convene`; five "order" verbs; `seize`/`seize_place`; `move`/`migrate`; `work`/`restore` (E06–E10). The contestable moments (speak, judge, defy, construe, claim a throne, strip an office, elect) earn their depth; the hand-carrying steps do not. A-104 already rules management orders off the scene budget and onto a menu; `rosters.yaml: modules` names governance a `management_space` (`:5181`), which is not built. *Overturned by:* evidence that the gap between filing and carrying creates play (interception, delay) a player uses.

**F6. The question list and the season's limits are not legible (ran).** The King's first 24 "asked" items include 14 that say only that an acquaintance exists (`exists:Person = 1`); later lists reach 312. The five-written-pieces cap is not in `Situation`. The pick silently drops repeats and overflow (prior gameplay read §4.3; `loop/deliberate.py:448`). Candidate: list only items that ask something; show both counters.

**F7. One seat of 100 wins before the first season (ran).** Seating p_npc_052 prints `0 season(s) … ENDING fulfilled won`: their ambition `goal_varfell_oastad_gate` reads `met` at world build (`harness/scenarios.py:555-575`). Not a granularity item; a playability defect in this slice.

Secondary: **ladders** (E17) name 66 ranks; only 3 of 35 seats hold one (ran a count), and I found no act that promotes. This is customization-shaped depth with no verb to reach it.

## 5. Fine as it is
- **Five meetings/fights per season** (E12): a small, shown, ruled scarcity. It is the best decision-forcing number in the slice.
- **Days** (E14): needed for travel, long work and court dates; ruled (R8, R23). Only the form taxonomy need not surface.
- **Instrument forms** (E03): real terms (who owes what, who forbears what) with readers. Good customization; only the listing is wrong.
- **`confer`/`revoke`/`oblige`/`succeed`, elections, confirmations, concurrence** (E11, E19, E20): each changes who holds power and can be contested.
- **Heir as a title the heir must still claim** (`rosters.yaml: successions`): Jordan's words; creates a race.
- **Eras and the five spans** (E22): computed, never stored, cost the player nothing.
- **Event decks and tensions** (E23): small, ruled, supply events no character causes.
- **Strife kind lists**: an internal roster, not a player meter; no player-facing detail to cull.
- **`arrest` vs `capture`**: lawful versus forceful detention is a real choice once presented as one action.
- **The store, grain/salt amounts** as such are another slice's question; here only the take-all matters.

## 6. Not checked
- The Godot client (other repo): it may group rows; nothing here shows it.
- `scenarios` other than `life`; `--stdio`; seeds other than 1; more than one season; a mid-rank seat (commander, steward) beyond the prior read's figures.
- I did not run a forced `surrender`, `march` or `requisition` pick; F3/F4 rest on rosters and effect code.
- Effects of most verbs, contest internals, arrangements/proceedings (15 rows), `governance_spine.yaml`, `goals.yaml` (39), `venues.yaml`, `offences.yaml`, `telling.yaml`: opened only for sizes or not at all.
- Whether form variants resolve differently in outcome (I showed identical scoring, not identical effects; clause data says effects differ).
- "No act promotes a rank" rests on `_grant_remit` being the stamp named in `offices.yaml:176-177` and a grep of `.post` readers, not an exhaustive writer sweep.

## Appendix (Jordan, 2026-12-26): staff, rung hierarchy, institutions

### A. What reaches the King (ran: 753 distinct question records, one season, seed 1)
| class | n | who could answer today |
|---|---|---|
| observed events, talk | 418 | nobody needs to |
| failures and refusals (mostly own acts') | 74 | nobody |
| bare facts (someone or something exists, bonds) | 65 | nobody |
| reports on orders and oaths | 63 | King; a subordinate only for people that seat itself commands |
| land and stores | 46 | a seat with `issue` (`transfer`, `requisition`) |
| documents (28 of 29 are writ texts) | 29 | the writ's addressee |
| petitions, covenant offers, sittings, war | 25 (12 petitions) | petitions: `transfer` (issue seats) or `open_case` (needs `determine`); sittings, vacancies (`confer`), war: among Crown seats only the King's two |
| own aims | 4 | King |
| other | 29 | mixed |

Offers form on one question (`question_aggregation: first`, `rosters.yaml:1006`) plus classed "standing occasions" (`rosters.yaml:5782`); the other listed records are not decisions.

**Household (ran, at build).** Family, Lord Steward, Royal Marshal, a Riskbreaker and two others live with the King; Spymaster, Treasurer, Clerk, Guard Captain sit at T1. Only three great vassals and a guard cohort are sworn (`oblige`) to `off_king`. No household seat holds `determine` or `confer`. The Church's head (`off_confessor`) has nobody sworn and nobody under the same roof.

**Carriers that exist.** A second seat by `establish`, `confer`, `revoke` (`state/gate.py:353-366`); no shipped row declares its early-dismissal basis, and I saw no computed use. The IN-48 `delegate` edge was built and reverted (`proposals/2026-10-14-in48-delegation-carrier.md`, Status). `give` can pass a petition Record; its holder is then offered `carry` (`world_q.py:6931`). Staff hear a seat's business through `post_remit` only if sworn (`world_q.py:4998`). Orders to people under you are already free (`world_q.py:5054`).

**Rulings.** A-104/`ED-IN-0360`: management orders cost no scene. R3 (`ED-IN-0518`): "Yes, seat holders get extra answering slots"; not built (`decision/budget.py`: "No seat buys a scene"). R2: first reply free. A-64, Jordan: visitors ranked by rung; "someone is trying to petition but can't get through to person meanwhile the petition content intensifies". `ED-IN-0285` (16): governance is a management space.

**Filtering with existing objects.** (1) "Needs you" = sitting summons (`attention_key` tier 0) plus occasion-stamped items; digest the rest with counts. Failure: no occasion class is "threat", so war news can sink. Do not use tier 1 (own purview): the King's purview is the realm. (2) A staffer as a person who hears first and passes on by `tell`/`give`: has own leanings, can withhold or lie, which is drama if the player can discover it, unfairness if not. (3) Silent drops already exist: ledger cap 3200 (`data/fixtures.py:366`), dropped picks (`deliberate.py:448`), docket lapse. `skills/ners/SKILL.md:256` "SILENCE BEATS REFUSAL": anything filtered needs a visible line (who held it) and ignoring it must cost.

### B. Rungs and ranks
`rung_kinds`: person, hearth, community, settlement, territory, province, duchy, realm (`rosters.yaml:301`). `scale_hierarchy_v1` (archived reference; ratified 2026-07-13): settlement, territory, conditional province, duchy, country; popular support gates whether rule sticks. Provinces are computed (`world_q.py:4492`), none is built.

Seats filled/total (ran):
| rung (count) | at build (37 seats) | after one season (46) |
|---|---|---|
| realm (1) | Valorsmark 4/4 | 4/4 |
| duchy (3) | Valorsmark 1, Hafenmark 1, Varfell 1, Guilds 2 | 5/5 |
| territory (18) | 23/26: Church 7, Valorsmark 6, Löwenritter 3/6, Hafenmark 3, Varfell 3, Restoration 1 | 33/35 |
| settlement (41) | Altonia 2 | 2/2 |
| community (64), hearth (263) | 0 | 0 |
(Faction taken from the holder's allegiance where the seat names none.)

The tree narrows downward where Jordan wants it to widen. Only 6 of 18 territories have a seat at build (several "territory" seats are central court posts anchored at T1); 40 of 41 settlements have none. 16 territories are held as holdings, no settlement is. NPCs add territory lords in play; sworn edges go 7 to 32.

**Up.** `petition` → `_eff_carry` → `petition_venue` (`world_q.py:834`: walks up rungs to the first bench admitting petitions, appeals go higher) → docket → `slot_for` → `determine`. Ran: 18 petitions filed, 1 carried, 0 matters determined. It climbs benches, not superiors; there is no "refer upward" act.
**Down.** `issue`/`warrant`/`dispatch` → `commands` (`world_q.py:5026`: sworn, dismissible seat-holders, unseated residents) → `comply`/`evade`. One hop: a duke cannot forward a writ; they issue their own, or `tell` it. Ran: 8 issued, 12 compliances, 3 withheld, 21 ignorings (per recipient), 8 dispatches refused.

**Ladders.** 9 ladders, 66 ranks; 3 seat rows carry one. Promotion needs: a seat (or a seatless rank) for each step, since a rank is stamped only from `Office.post` (`world.py:1273`); founding mints title posts only (`world_q.py:7738`); gates and criteria were never transcribed (`offices.yaml:176`); an effect beyond regard and livery (`person_q.py:3862`).

### C. Institutions of nameless members
| object | what it is | hold a seat | receive / decide / order |
|---|---|---|---|
| cohort (`Person`, weight > 1) | a crowd | no (`may_sit`, `state/gate.py:861`) | forms only petition, migrate, work, tend, comply, evade (`options.py:292`); issues nothing |
| guard cohort | authored crowd sworn to a seat (`boot/realm.py:834`) | no | obeys; hears the seat's business |
| council = seat + sworn members | stated design (`world_q.py:4998`) | the named holder | members hear and obey; only the holder's grant counts on a bench (`judging_set`, `:1508`) |
| Court Parliament | derived from seats at territory or above (`members_of`, `:3828`) | each member their own | `parliamentary_debate` and `council_of_state` yield a `resolution` Record; a levy can need its count. Decides, never issues |
| `office_bodies` | a label giving faction | n/a | only Parliament has membership; Holy See may concur |
| leaders' inner councils and ministries | written, deliberately not read (`rosters.yaml:3188-3204`) | n/a | n/a |

Today no body acts as one. A player seated on a crowd is offered nothing but answering an order (`play_surface.py::creation_lines`). Speaker for a body = the seat holder.

**Cheapest route (candidate, not built):** author a council seat per territory with one named holder and one sworn cohort, on the guard-row pattern. Gives a speaker, staff hearing and a command set with no new carrier. **Missing:** petitions addressed to a seat rather than a person; a body that sifts and escalates (needs a rule for what reaches the holder); member weight counting in a decision; cohorts joining by their own act (`effects_governance.py:678` refuses).

**Not checked:** I did not test a petition addressed to a cohort, a player-built regent seat, more than one season, or other factions' incoming.
