# Code changes required: the trace

## Status: A trace for builders and the coordinator, 28 December 2026. Not a plan. Nothing here is built, ruled or scheduled by being written; merging it ratifies nothing.

Two tracers read the code on the main branch at `160a328dc`: one for the gaps found by the earlier maps, one for
the findings of `2026-12-28-state-graphs.md`. **The findings were attacked by a critic; the traced changes
were not.** A builder should confirm each cause before changing it. Line numbers are approximate. Scripts
named `sg/...` were run in the tracing session and are not in the repository.

## 1. In plain words

- Most gaps are already owned by a card in the plan. Do not design a second fix for those.
- **Fourteen faults have no owner** and can be built now, two of them after another (section 2).
- **A few cards do not fully cover what they were thought to** (section 3).
- **Questions for the director** are in section 4; two were answered on 28 December.

## 2. No owner: can be built now

| order | fault | size | note |
|---|---|---|---|
| 1 | The Grand Master commands no Riskbreaker | S | one data row |
| 2 | A court can be called on a fellow officer unasked, against a standing decision | S | one data row |
| 3 | A town never hears its own smithy was begun | S | one data row |
| 4 | Food in a hall or granary feeds nobody | S | one function |
| 5 | A grant that asks nothing cannot be turned down without counting as disobedience | S | must come before item 12 |
| 6 | A person a court elects reads as sentenced | S | |
| 7 | Goods are offered from a store the person does not keep | S | one clause |
| 8 | An unpaid one-off fee or yearly due is never held against anyone | S | the number of seasons is a guess to label |
| 9 | Onlookers learn who broke a bond, never with whom | M | ruled, not built |
| 10 | Nobody can believe anything about another's arms, wounds or walls | M | |
| 11 | A grant never says which place it covers | M | with the province map work |
| 12 | A refused order cannot be taken to court | S/M | sits in code the sentences card owns |
| 13 | An army whose commander dies is left in their estate | M | the armies card has landed without it |
| 14 | No higher bar for attacking the head of your own house | S | after item 2 |

Smaller or later: an unread list of beliefs (delete or use), an offer of unheld land that reads the true world,
"read it my own way" offered to people who agree (ride with the orders card), how well a decree is drawn (after
orders), a leftover summons paper, two foreign posts with no way to fill them, and paper that piles up (measure
its cost before building).

## 3. Cards that do not fully cover their gap

| gap | card | what is missing |
|---|---|---|
| a stalled war never ends | war and peace | it prompts peace only when the aim is met or on an heir |
| prisoners | war and peace, petitions | a holder who cannot judge has no way to free an uncharged captive |
| verdicts on complaints all give service | sentences | the card speaks of charged wrongs only |
| prisoners offered journeys | arrest | covered on paper; one clause would fix it sooner |

## 4. Rulings and open questions

**Ruled by Jordan, 28 December**

1. **A great officer who quits their house does not take the land with them. "They can try to seize the land
   but that has consequences."** The consequences are not named. That the post is laid down on leaving is
   assumed from the coordinator's provisional answer. To build, before joining:
   - leaving closes the leaver's posts in that house and leaves its land with the house (today only the
     membership closes, and the land then belongs to no house);
   - a way to try to seize the land. The `seize` act needs a seat that may issue papers, so someone who has
     laid down their post cannot use it as it stands;
   - consequences for trying: a charge in court (no offence covers taking land today), the house's enmity, and
     the plan's cards for a seized town.
2. **The bar on unseen pressure covers troubles too.** Nobody is moved by a trouble they have not heard of.
   To change: remove the setting `stamp_flow_within` (`data/fixtures.py`, about line 1303), which is on today
   and prompts people with troubles they merely live inside, together with the reading it calls
   (`queries/world_q.py::flow_stakes_within`), rather than leave it switched off. The version the plan holds in
   reserve for people who have not heard is dropped. Expect runs of three seasons or more to change.

**Answered by the coordinator** (not by the director, who may overrule)

- A war that goes nowhere prompts both leaders to talk.
- Unpaid dues are a grievance, not an offence.

**Still open, held for the next plan**

- May a public card be told in the teller's words? (framework, question 1)
- May a named person be prompted to answer the name, and may followers give a rival name? (framework,
  questions 2 and 3)
- Should elections be pulled back into the plan? Today nothing calls one.
- Should walking out on an oath be an offence? The plan leaves it out.

Also yours, later and large: what counts in the measure of an era, and whether each office gets aims of its own.
A banned officer keeps office and keeps judging, on purpose; say if you do not want that.

---

## 5. Detail: findings from the state graphs


Read on an export of origin/main 160a328dc (workplan now has parts 12, 13). Paths are under `engine/season/`.
Rows A1-A10, B and C of section 6 are not repeated. Nothing in the repo was edited.

### Priority rows

#### 2.1 Leaving a house keeps the post and the land, and the land reads as nobody's  (no card)
- (a) `loop/effects_governance.py:331-377` `_eff_release` closes only the `commit`; no `hold` is touched.
  `queries/world_q.py:4941-4976` `faction_holding` reads land through the holder's one faction commit, so a holder with
  none gives `None` to `holder_faction_of` (:4979). `state/gate.py:1453` `may_admit` lets whoever sits in a head seat
  admit even as a non-member. Re-run on this export (`sg/probe/leaveland.py`): duke releases Varfell; towns read as
  Varfell 10 -> 0, holdings 4 -> 0, he keeps the ducal seat and all four territories.
- (b) Depends on the ruling. **Keep-or-lose answer (smallest):** one clause in `loop/predicates.py:501` `_req_release`:
  a faction `commit` is not released while the actor holds a seat of that faction or land that reads as its
  (resign the post, hand the land over with `give`, then leave); the same test person-side where `release` is formed
  (`decision/options.py` ~385-399, off his own `hold`s). No new edge kind. **Take-it-with-you answer:** no change to
  `release`; the land already follows the holder's next pledge (`faction_holding`); what is missing is that a house
  seat (`seat_faction` = the old house) closes on leaving, in `_eff_release` (`_closing` already writes a list of edges).
- (c) Should land before JOINING, which ends an old pledge when a new one is taken: without a rule, a lord who joins
  another house silently moves his land there while keeping the old house's post. PROVINCES part 3 moves land holds but
  not this reading.
- (d) `leaveland.py` on the changed tree: under the first answer the release is refused and the 10 towns stay; after
  giving up seat and land it succeeds. Under the second: the seat closes, the towns count for the new house.
- (e) **Ruled 28 December (section 4, item 1):** neither answer below as written; the land stays with the house and the leaver may try to seize it, with consequences. The question as traced, in plain words: when a great officer quits their house, do they lose what the house gave
  them (quitting is a sacrifice), or do they walk off with their lands (lords can defect and carry territory across)?
  The reference design says forfeiture for treason (`faction_politics_v30.md:96`, reference only). Either way, today's
  third state (land that belongs to no house while its lord still sits as duke) is a plain fault.

#### 1.2 No grant says which place it covers  (no card)
- (a) `loop/effects_information.py:393-406` `_mint_dispensation` writes `at` from the act's payload only;
  nothing derives it (`decision/options.py:2022` says `at` is deliberately not an operand), and
  `_form_fan` (`options.py:2347-2363`) adds `form` but no `at`. So `person_q.instrument_ground` returns nothing and
  every `over: grant_ground` / `to: grant_ground` clause in `instruments.yaml` (land_grant, march, staple, immunity,
  commission, farm, capitulation) is owed nowhere.
- (b) `decision/options.py::_form_fan`: for a form with a `grant_ground` clause, put `at` on the bag from the granter's
  own holds (the land held for `land_grant`; the seat's `seat_rung` otherwise), one bag per place; drop the form if he
  has none. `queries/world_q.py:8924-8933` `_deed_done`: let a deed that names a **site** count for the site's rung,
  else `march` (due `site.restored`, whose act names a site, not a place) would read as broken every year once `at`
  is set. Matching is exact-id on both sides (`person_q.py:3263-3270`), so `at` must be the level levies and seizures
  name (a town); `immunity`'s `case.opened over grant_ground` will still never match (a case names no place): leave it.
- (c) Nothing hard. PROVINCES part 3 changes which rung a lord holds, so do it on the new map or re-run after.
- (d) `sg/probe/s1_ground.py`: 0 of 108 today, >0 after. Hand world: immunity on town T, then the granter levies T:
  the grantee's `breaches` names the granter. Control: levy on a town outside the grant.
- (e) Plain fault. Which town a grant names is a builder's assumption, not a director question.

#### 1.3 Turning down a free gift counts as disobedience  (no card)
- (a) `queries/world_q.py` `declines_offer` (~6927-6932) calls a "no" harmless only when the paper's maker verb is in
  `TERMS_DRAFTED` (covenant). Grants are minted by `issue`, so a decline emits `compliance.withheld`; `recalls`
  (:6983-6984) repeats the same `TERMS_DRAFTED` test and counts it toward dismissal.
- (b) One predicate, `is_offer(w, rid)` beside `declines_offer`: the maker verb is drafted terms, **or** the paper's
  `form` asks nothing of the grantee (no `due` or `forbears` clause `by: grantee` in `instruments.yaml`). Use it in
  `declines_offer`, `recalls.commanded`, `loop/witness.py` (~1045, the answer's road) and `decision/options.py` ~150.
- (c) Nothing. **Must precede 6.1**, or a refused gift becomes a charge in court.
- (d) `sg/probe/s1_grant.py`: an immunity declined three seasons opens no recall; a declined `farm`-like duty grant
  still does.
- (e) The narrow rule (asks nothing) is a plain fault. Whether a grant **with** duties may also be turned down freely
  is a director question: is a lord's grant an order, or an offer? Since every decree written today is a grant, "offer"
  would leave only errands and warrants that can be disobeyed until ORDERS adds real order kinds.

#### 6.1 (and the court half of 1.4) Nobody can take a refused order to court  (no card; SENTENCE owns the code)
- (a) The refusal claim's subject is the **paper**, so `person_q.attributed_deeds` (`person_q.py:620-642`) never files
  it under the refuser; `held_cites` (:1406), `holds_dispute` (:347) and `accusables_held` (`world_q.py:9575`) all read
  through it, so `open_case` never forms (`charge_offence`'s own note, `person_q.py:1356`; row `offences.yaml:16`).
  `suspicions` (`person_q.py:3185-3240`) already pairs paper to refuser: a paper with exactly one addressee.
- (b) Make that pairing the one owner and let the deed filing use it: a `compliance.withheld` claim on a paper whose
  content the holder has and whose addressee is one person is filed as that person's deed. One function in
  `queries/person_q.py`, read by `suspicions` and `attributed_deeds`. No new claim, no new event.
- (c) 1.3 (else declined gifts are charged and resented). Land inside SENTENCE, which owns `charge_offence` and whose
  card says "only wrongs are charged".
- (d) Hand world: A orders B, B refuses before A: A is offered `open_case` on B; a bystander who never saw the paper is
  not. Then one season x 3 worlds: `case.opened` with `defying_order` > 0. **Side effect to read in the same run:**
  refusers will now also be resented and regarded less for it (the alignment cells for `compliance.withheld` finally
  attach to a person).
- (e) Plain fault (the offence list already names it).

#### 4.3 army whose commander dies — no card (ARMIES does not name it); probe corrects the verdict's wording
- Probe (sg/trace_probe/army2.py, main export): a killed commander's army goes to `w.estates`. Great-seat commanders: nobody
  may take the paper while the seat is empty, and `loop/effects_governance.py` ~233-236 carries it with the seat claim (read,
  not run). Church (commander is not a great seat): kin (p_npc_021) may inherit the army as private property.
- Cause of what is left: (i) until a claim lands, no commander; computed take-up exists (`loop/effects_information.py:143-160`
  `_army_taken_up`) but no computed `create_record` names kind "army", and `_army_mintable` (:180) checks first;
  `queries/world_q.py:4339-4348 army_of` counts held armies only. (ii) an appointed commander's army follows kin, not the post.
- ARMIES has landed on main (fdc78b3f0) without this, so there is no open owner; change in its files: `_eff_confer` hands the army paper on with the muster seat (same owner as the succeed carry); add the
  occasion for a muster-seat holder with no army to take it up (`rosters.yaml: occasion_answers`, answered_by create_record).
- Before: nothing. Run: army2.py, then appoint a successor and read `army_of`.
- Plain fault, no ruling. Raising a NEW army in play: ARMIES card silent; NOT TRACED. Marches already under way: WAR-057. M.

#### 5.3 food in a hall or granary does not feed the town — no card
- Cause: `queries/world_q.py` `_larder_parts` (~2600-2625): the ladder is the eater's home ancestry up to the town, plus
  neighbour towns and stores above. A rung UNDER the town that is not on his ancestry (granary `works_granary_feldmark`,
  `venues.yaml` ~222-241; any hall) is never read. `modules/settlements/larder.py larder_draw` only walks what it is handed.
- Change: in `_larder_parts`, add to the town's ladder the stores of rungs under it where nobody lives. Private households' food
  stays private. One function, no new data.
- Before: nothing. Run: sg/probe/s5_f2_granary.py (5000 in the hall, town starves today; must feed; control unchanged).
- Plain fault, no ruling (a holder can already requisition it). S. Moves hashes.

#### 5.2 smithy ordered from a distance is begun, never finished, unknown in its town — no card (BUILDING does not name it)
- Cause (probe sg/trace_probe/smithy.py): `build` is `uncontested_material`, so `site.built` has no row in
  `rosters.yaml: event_reach` (~5466-5480). Only those standing where the BUILDER stands witness it (`queries/world_q.py:1903
  event_place`; here b_s_009_market, the site is at set_s_025). `fabric_known` (:9303) then stamps nobody `Unfinished`.
- Change: one data row, `event_reach: site.built: realm`. Probed (patched in process): 96 hold the claim and the town's cohort is
  offered `work` (main: 0). `settlement` reach is NOT enough: the one person there failed the notice draw, and only realm news
  is still delivered to those who miss it (`loop/witness.py` ~815-827).
- Before: nothing. Run: smithy.py with the row; then one season, the smithy's condition above 0 (whether they CHOOSE work: NOT RUN).
- Plain fault, no ruling. S. Moves hashes (more claims held).

#### 6.2 a man a bench ELECTS is then thought less of — no card (latent)
- Cause: `loop/effects_information.py` `_eff_determine` (~1062-1070) makes the opened edge earn `matter.determined` for every
  disposal, the seat `hold` included; `epistemic.py:79-99` widens a `hold` to (holder, seat), so the claim is about the elected man;
  `rosters.yaml:5358-5372 counterparty_kinds` + `queries/person_q.py:298-314 sentenced_deeds` count it as a sentence.
- Change: in `_eff_determine`, for `SEAT_DISPOSAL` the edge earns `tenure.opened` (what `confer` earns) and `matter.determined`
  rides the case file or petition record; add `tenure.opened` to the `determine` row's `emits`. NOT RUN.
- Before: nothing; must precede any card that lets a bench choose in play. Run: sg/probe/s6_force.py T2 (0.0 must stay 0.0).
- Plain fault. S.

#### 1.8 "read it my own way" offered to people who agree — section 6, A4 (not repeated).

#### 3.4 paper piles up — no card (ORDERS lapses orders only)
- Cause: `loop/effects_information.py:1919-1947 _eff_destroy_record` is the only remover; hole register H-259.
- Change: the lapse ORDERS builds, driven by a data list of which other record kinds are spent and by which event. No new pass.
- Before: ORDERS. Run: sg/probe/s3_papers.py. Cost to the player or to run time NOT MEASURED; do not build before it is. M.

#### 4.1 no war ever ends — PLANNED (WAR AND PEACE): PARTLY
- Card part (4)/(5) prompts peace when the aim is met (and part (6) on an heir), and binds both sides. A war whose aim is never
  met gets no occasion, and computed leaders chose a peace in 0 of 126 drafts when it was merely on offer (`peace_offered`,
  `queries/world_q.py:6851-6870`, prompts `release` only once someone else offered). Why it scores low: NOT TRACED.
- Missing part: in the same card, one more `rosters.yaml: occasion_answers` row and stamp for a stalled war.
- Run: card's three worlds, count peaces in wars whose aim was not met. S.
- RULING: yes. (a) A war ends only when won, on a succession, or when a leader thinks of it unprompted. (b) A war that goes
  nowhere also presses both leaders to talk, so wars can tire out.

#### 1.5 unpaid one-off or yearly dues never held against anyone — no card (lease rent: STRAWS)
- Cause: `queries/person_q.py:3225 kept`: a `once` clause scores +1 or 0, never -1; a periodic one counts only finished periods,
  and `charter` (`instruments.yaml:151-164`, `term: null`, `lapse: reverts`) stops being `in_force` before a year (4) ends.
- Change: in `kept`, a `once` clause unpaid after one season scores -1 (one-off fees). That does not reach a yearly rent: its
  `every: year` row must be shortened to fit the grant's life (data, `instruments.yaml`). NOT RUN.
- Before: nothing. Run: sg/probe/s1_chain.py part D. Plain fault (the number of seasons is an assumption, to label). S.

#### 1.6 how well a decree was drawn has no effect — no card (ORDERS rewords the line only)
- Cause: `force` is written at `loop/effects_information.py:388-400` and read for covenants only (`queries/world_q.py:8791`); the
  comply draw's modifiers (`seam/wrappers/sigma.py:1566-1590`, `_clarity_of`, `_deference_of`) do not read it.
- Change: one modifier beside `_clarity_of` reading the writ's `force`, on the covenant's 3/2/1 table; or delete the sentence
  `telling.yaml` "carries little weight". Precedent (covenants) says read it. After ORDERS. Run: sg/probe/s1_force.py. S.

#### 1.7 hand-overs refused — no card (REFUSALS landed)
- One season on main, seed 1: 1 refusal, reason `keeps` = not your store (sg/trace_probe/refusals.py). Cause:
  `decision/options.py:2137-2141` offers `from` = where he STANDS; `queries/world_q.py:7553 keeps_store` refuses a store he only
  stands in. Change: offer no `from` unless it is where he lives, a rung he holds, or the seat's. One clause.
- Before: nothing. Run: refusals.py over more seasons (not run). Plain fault. S. Reason of the branch's 600: NOT TRACED.

#### 1.9 oaths not renewed by paying — PLANNED (SWITCHES, `upkeep` row "deleted / no coin"): covers. Paying then renews nothing,
and people already swear again (196). No further work.

#### 2.8 followers never quit; 5.5 capital over capacity — left out of v19 by name (FOOD-024 for 5.5). NOT TRACED.

#### 3.5 two foreign posts never refilled — no card
- Cause: `offices.yaml:891-930` Katepano and Kommerkiarios `conferral: null` ("canon names no way"). Change: a conferral or
  succession row, which also needs someone to appoint (none on stage). Content gap, S/M; no ruling unless the empire should matter.

#### 3.6 abolishing a post — section 6, A10 (no card). Seats filling after death: JOINING.
#### 3.7 nobody starts a lethal fight — NOT TRACED (branch: 5 tries refused; main seed 1, one season: 0 tries, 0 refusals).

#### 6.7 summons almost never handed over — no card; superseded in part
- COURT (landed) made "the list is the summons" and rules only where word reached the accused. The paper path
  (`loop/effects_information.py:730-747 _citation`, served only by `give`) then adds only `citation.lapsed`.
- Choice by precedent: delete the paper path, or prompt `give` for it. Deletion is smaller; NOT TRACED what else reads `cite:`
  (`_eff_give`, WITNESS, `telling.yaml`, judging cells in `rosters.yaml`). M. No ruling.

#### 6.8 matters lapse unheard — no card (COURT landed; counts already include it)
- Lapse is `loop/matter.py:1041-1060`. WHY a listed matter is not heard (no judge in reach, no second person, no word): NOT TRACED.

#### 6.9 a banned officer keeps office and judges — deliberate (`queries/world_q.py:3161`). No change; tell the director.

### Planned findings: does the card cover it?
- 1.1 ORDERS (BND-001, order kinds): covers orders; written decrees stay grant forms.
- 1.4 post half ORDERS ("silence ... can cost a post"): covers. Court half = 6.1.
- 2.2 JOINING: covers. 2.3 PLEA: covers. 2.4 MOTION: covers (elections left out by name). 2.5 RISING: covers.
- 2.6 RISING (BND-027, WLD-016): covers what a riot does; who may riot from old memory stays, by written rule.
- 2.7 WAR AND PEACE (BND-026, `head`): covers; land it no later than JOINING.
- 3.1 / 4.6 / 6.3 WAR AND PEACE + PLEA: PARTLY. Prisoners leave only if a peace happens (see 4.1) or a judge is asked; a captor
  who does not judge has no way to free. Missing: the holder of the custody seat may `pardon` an unsentenced captive (no
  `arrangement` on the `detain`; `state/gate.py` closing basis + `loop/effects_governance.py:482 _eff_pardon`). Sentenced
  prisoners stay the bench's. S. Taken as plain (nobody sentenced them); COURT's comment keeps sentences with the bench.
- 3.3 = 5.4 ARREST + OFFERS (WAR-120; OFFERS has partly landed): covered on paper. Today `decision/options.py:337` bars a
  prisoner from `BED_VERBS` only, not `JOURNEY_VERBS` (read, not run): one clause if wanted before ARREST. S.
- 3.6 JOINING: covers the cast. 4.7 MOTION: covers. 4.8 WAR AND PEACE (WAR-106): covers. 4.10 STRAWS: covers.
- 5.1 RISING (building damage from riots deleted): covers.
- 6.4 SENTENCE: PARTLY. 29 of 40 rulings came from complaints, which name no `arrangements.yaml` row, so
  `_verdict_kind` (`loop/effects_information.py:1095-1098`) gives service. The card speaks of charged wrongs only. Missing: say
  there what a ruled complaint does (what was asked, or nothing), not service. Same function, inside SENTENCE. S/M.
- 6.5, 6.6 ARREST (CRT-018): covers. 6.10 MOTION (CRT-005, CRT-020): covers by petition and motion; still no court.

---

## 6. Detail: gaps found by the earlier maps


Sources: `proposals/2026-12-28-{people-and-power-map,era-to-event-map,ideal-story-framework}.md`
(branch `claude/charming-knuth-sm1y25`). Code paths are under `engine/season/` on origin/main unless named.
Line numbers are approximate (`~`) and are from that commit. Nothing in the repo was edited.
"Probe" = a seeded run or hand-built world on an export of origin/main; one seed, so it shows that
something happens, not how often. "In flight" = on an unmerged `origin/claude/v19-*` branch.
The people map was written before #976 (OFFICIALS), so its command claims about the King and Confessor are stale.

### A. Faults and gaps with no card (or only part of one)

#### A1. The Grand Master commands no Riskbreaker
- (a) `offices.yaml` `off_grand_master` (~l.820) has `obligees: []`; `queries/world_q.py::commands` (~5414)
  finds no route. Probe: commands nobody.
- (b) OFFICIALS (built) swore the King's and Confessor's people only (`offices.yaml` ~223, ~617). No card found.
- (c) One data row: `off_grand_master.obligees: ["NPC-005","NPC-080"]`.
- (d) Nothing. (e) Run on a copy: `commands` then lists both Riskbreaker seats under the Grand Master. No season run;
  seeded hash pins should be expected to move (not checked).
- (f) No ruling; design intent `.designs/systems/factions/reference/faction_politics_v30.md:428` (reference only).
  A sworn man goes to war with the seat he is sworn to, as for the other oaths.
- Same family: Confessor over Senior Inquisitor is in flight (MOTION adds `revocation:`). `off_archbishops_rep` has
  no superior: intent NOT TRACED. Guilds are a separate faction from the Duchess: not a fault.

#### A2. A case against a fellow officer, unasked, is not blocked
- (a) `decision/options.py` ~730 declines only rows where `subject_is_opponent` and `regard_sign == -1`;
  `open_case` has `regard_sign -1` but no prize, so it is not one. Probe: determine/challenge/arrest/revoke/speak
  declined, `open_case` not.
- (b) ED-IN-0335 (ruled) and ED-SC-0105 (coordinator decision: "calling a court on a fellow officer unasked" stays
  forbidden). No card found.
- (c) One data row: `rosters.yaml: opposed_without_prize: [challenge, open_case]` (its `counterparty` is `subject`,
  so the loader admits it). It also scores a grudge toward opening a case, not away. Probe: row reads as declined.
- (d) Nothing. (e) Hand world: officer holding a case-opening seat, question naming a fellow officer with no
  grievance: no `open_case` in the opening set; a judge's `determine` on a filed case still forms. Season not run.
- (f) Fault against a ruling; no new ruling.

#### A3. No higher bar for attacking your faction's head
- (a) `decision/options.py::betrayal_band` (~1113), one number `betrayal_band=2.0` (`data/fixtures.py:2311`) for any
  bound officer.
- (b) ED-IN-0335 (2): "still its head". No card found (OWN DEED does not change the band: its branch diff shows no
  hit for it).
- (c) In the duty block: a second fixture (head bar) used where the referent is the holder of the faction's head seat
  as the actor's ledger names it (`person_q.officers_named`; `rosters.yaml: factions.head_seat` ~2923).
- (d) A2. (e) Hand world: grievance between the two bars: a councillor is offered, the head is not.
- (f) The ruling gives the direction; the number is an assumption to sweep, not a director question.
- The other acts the map lists as still offered (plot, watch, forge, declare, defy, accept, lie): whether each is an
  "attack" is a content judgment; NOT TRACED further.

#### A4. "Read it my own way" is offered to people who agree with the terms
- (a) Probe (2 seasons): 179 `construal.impossible`. `queries/world_q.py::construal` (~373) is the one reader of
  whether a person reads terms otherwise (own ledger). `hole_register.yaml` ~8001: formation cannot see it.
- (b) `valoria_workplan_v19_part6.md` CRT-075 leaves it in the pull-request list. ORDERS owns orders; it is a
  natural rider there, not a new card.
- (c) Stamp in `world_q.questions_for` the writs this person reads otherwise (call `construal`); `decision/options.py`
  declines `construe` on any other. (d) None (or land with ORDERS).
- (e) One season: `construal.impossible` falls to about 0; a hand world with a contrary belief still forms it.
- (f) Fault; no ruling.

#### A5. Onlookers learn who broke or made a bond, never with whom
- (a) `loop/effects_governance.py::_closing` names the closed edges; `telling.yaml:124`
  `commitment.ended: "{who} stopped standing by {whom}"`. Map's count: 956 onlooker beliefs, none names the other
  party. The exact claim-deposit line in `loop/witness.py`/`epistemic.py`: NOT TRACED.
- (b) People map 5.4 "ruled ... not built". No card found. WORDS is built and did not close it.
- (c) The deposit for `commitment.*`/`tenure.*` kinds carries the edge's object as well as its subject; one change at
  the deposit, plus the telling line.
- (d) None. (e) Hand world: A releases B before C; C holds a claim naming B. (f) Fault against a ruling.

#### A6. Nothing records a belief about another's arms, wounds or skill, or a town's troops and walls
- (a) Readers exist: `queries/person_q.py` ~1582-1660 (`believed_capability/kit/body/strength/walls`; comments say
  "NOTHING DEPOSITS ONE TODAY"), `decision/choose.py` ~443 (fit), `seam/wrappers/combat.py` ~305-325: a foe once
  seen is fought with their TRUE kit and wounds (the map's truth-read row 5).
- (b) No card found that deposits them. TOWN WALLS is built; whether it deposits `walls:` is NOT TRACED beyond the comment.
- (c) Deposit at the existing gate in `loop/witness.py` when a person sees a fight, watches (`surveil`, via
  `finding_terms`) or examines. Claim names already exist in `person_q`. Then drop `believed_picture`'s truth fallback.
- (d) None. (e) Hand world: A watches B, B swaps weapon, A still plans for the old one.
- (f) No ruling for arms and wounds. Judging SKILL by watching is content; do kit/wounds/walls first.

#### A7. A list of the twelve latest beliefs is built and nothing reads it
- (a) `decision/questions.py:48` puts `view_ids(...)` on the View; the only readers found are a copy in
  `decision/sheet.py:267` and `harness/probes.py`.
- (b) SEASON TIDY owns dead code by its part 7 rows; no row for this found.
- (c) Either delete `View.claim_ids`/`view_ids`/`view_k` or give it a reader on the player's seat (PAGE's surface).
- (d) Check what PAGE shows first. (e) Deletion: fingerprints of three worlds unchanged. (f) No ruling.

#### A8. Two other places a decision reads the truth
- Unheld lands offered to a seat-holder: `world_q.places_occupied` (~8114) stamps with World fact. No card. Change:
  stamp from the holder's ledger. S, low value.
- Which faction-mates a wrong turns me against: code site NOT TRACED.
- Whether a cited paper is genuine: FORGERY built; NOT TRACED further.
- Camp credit for a teller: PUBLIC WORD changes what is read (see B).

#### A9. Elections never happen
- (a) `state/gate.py` ~757 (`elected: {CONFERRAL, DETERMINATION}`), `may_elect` ~1301; nothing dockets a vacant
  elected seat (`loop/effects_information.py` ~919, "a hand-built route").
- (b) Left out by plan: CRT-029/097/116, "Elected posts being elected". PLEA's asks include electing a mayor (in flight;
  whether that reaches `may_elect` NOT TRACED).
- (f) Director: pull it back in or leave appointment filling elected seats. M-L. No owner.

#### A10. Design absences, not faults (need a director word to add)
- Unpaid dues bring no penalty; walking out of an oath is no offence; no court tries a broken oath: part 9 item 8,
  left out. LAWS adds arms against one's own lord; PENALTIES adds fines; STRAWS adds a broken-grant prompt.
  Would touch `loop/matter.py` (`duty.lapsed`, ~1023), `world_q.breaches` (~8974) and LAWS' offence rows. Ruling needed.
- Office has no tenets or goals of its own (ED-IN-0335 (1) says it should): no card found; needs content per office
  before code (`data/goals.py`, NOT TRACED). Size L.
- Idle office costs nothing; nothing comes up unasked: DEPUTIES covers handing over and officials' lines; a report
  act has no card (NOT TRACED).
- No seizing an office by force, no abolishing one; other seats dismissable by nobody (ruled null, 11 Oct): no card.

### B. Covered by a planned card: do not design a second one

| gap | today | owner |
|---|---|---|
| Common people barely act | probe 1 season: 218 of 263 crowd choices empty; `decision/options.py` ~295 limits crowds to `rosters.yaml: cohort_moves` (~3990) | PLEA (in flight), RISING, STRAWS, SIDES (in flight) |
| Courts barely sit | 2 matters determined in 2 seasons; no arrest, no confession | COURT built; SENTENCE (in flight), ARREST |
| Heads cannot command | King and Confessor fixed by #976; see A1 | OFFICIALS built; ORDERS; MOTION (in flight) for Church dismissal |
| Offered service never accepted | 2 seasons: retain.refused 26, accepted 0; 19 refused because the person was not present, so never asked | OFFERS built (target-absence still refuses); FREE WORDS (in flight) |
| Nobody joins a faction | 2 seasons: 17 new faction commits, all renewals | JOINING (in flight; also gives a newcomer no band, which closes the "new member becomes head" case for newcomers; `world_q.head` ~8647 itself is unchanged) |
| Orders fail or are dodged; silence | 147 failed to 73 obeyed (map) | ORDERS |
| Nobody reasons who did a deed; lies never about who | no `conclusion.reached` in 2 seasons | INQUIRY, LIES |
| Most tellings fail | map 2.3 | TELLING |
| Conscience off; pay-sworn-men prompt off | `upkeep_lead=None` (`data/fixtures.py:2250`) | SWITCHES: scruple on; upkeep DELETED ("no coin"). Oath renewal after that: NOT TRACED |
| Commanders' chooser off; no choice mid-battle | `npc_decider_roles` | RESERVES, SWITCHES |
| Standing tax and dues | only written terms and seizures | LEVY built; PARISH (tithe) |
| Days cost for offering/swearing; "have it out" | each still spends a meeting | FREE WORDS (in flight), HAVE IT OUT |
| Exile then death | not built | SENTENCE, PENALTIES |
| Wants barely move a choice | framework 9 | WANTS (in flight) |
| Caste / Altonian order stances; courts' own rules of proof | caste is data only; rules follow the throne | HELD for the director (ALTONIAN ORDER, part 10) |
| Which acts bear on a tenet | faith only, not built | TOLD BY TENET |
| A name given by charge or finding | not built | LAWS, NAMED (heresy/faith only) |
| Teller credited by public side | private belief (`world_q.commensurate` ~13103; `loop/witness.py` ~388) | PUBLIC WORD |
| News travels further for faith | no | PARISH only (priest); envoys and partisans have no card |

Interception never happens (86 checks, 0): left out by plan (KNOW-018). Act-level detail: NOT TRACED.

### C. Era and naming gaps with no card (era map 10, framework 3 and 9)

| gap | smallest route on existing owners | first | needs |
|---|---|---|---|
| Era measure (distance between institutions' stances, plus public acts) | a fold read in `queries/world_q`, no stored clock (ED-IN-0343/0346); institutions need a stance first | TWO STANDS (built), PUBLIC WORD, ERA TURNS | director: what counts; L |
| Era name from what it was about | `world_q::_eras` + `telling.yaml: era_names` (NOT read in detail) | ERA TURNS | none; S |
| Prompt to answer a name (accept, refuse, carry) | one `rosters.yaml: occasion_answers` row + its stamp in `questions_for`; uses acts that exist or are adopted | LAWS, NAMED | director (framework 11.2); S |
| Rival name for a deed | second offence label on the same deed; two names must count as one (`charge_offence` path NOT TRACED) | NAMED | director (11.3); M |
| A name the hearer does not believe counts for less | where regard reads a charge: NOT TRACED | NAMED | none; S-M |
| Public card told in the teller's words | telling content only | TOLD BY TENET, CHRONICLE | director (11.1); S |
| Regime of truth readable as a thing | nothing reads one after ERA TURNS; add only if a reader needs it | ERA TURNS | none; not a fault |
| Trouble prompting someone who has not heard | held in reserve by the plan | TROUBLES | director (11.4) |
| "Turn may never be seen" in 6-7 season runs | not a code gap: hand-built test | ERA TURNS | none |
