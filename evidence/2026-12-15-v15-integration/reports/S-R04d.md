# S-R04d — reader 4 of 4, slice S-R04 (tracks c5 duel, c6 settlements), workplan v15

## Verdict
**Duel premise: holds to link A7 (the wound lasts) at FIRES on a fast fixture, then breaks at A8 (the wounded do not mend: named persons never mend even with `body_mend` on); in the shipped realm it breaks earlier, at A4 (no one accepts: `accept` formed 1, attempted 0). Settlement premise: holds to B4 (grain exists next door), then breaks at B5 (nobody sends it) at EXECUTES/FORMS/FIRES on fast fixtures, and "people thin" is off by default (a short cohort dies whole). v15's card reaches the A8 break (B37p.05), the A4 break partly (S-R04.c5.01, S-R08.03), the B5 break partly (B11F1.08-.11), and leaves the grid half of R-04.c5 with no owner.**
(Section O below was written BEFORE I opened the card, the evidence files, the HANDOFFs, the hole register or any code; only the Verdict and the sections after O were written later.)

## Frame
- Requirement R-04, Jordan's statement (from the prompt): "strategic and management actions must be possible, ie decisions at differing scales". My two scales: personal combat / grid-based map combat with units; settlement management / city building.
- Plan Outcome clauses (verbatim from the prompt): P-A "a challenged man fights and the wounded mend"; P-B "grain moves to a short town or people thin". Flee (c5.02/.03) checked for premise only, not counted.
- Scope: SLICE. Boundary: entry = a challenge is issued / a town's grain falls short; exit = the wounded are mended / grain has moved or people have thinned, visible in the engine's own Event log and state.
- Head: to be resolved after O (CURRENT.md read is names-only; I defer even that until O is done).

## O — the ordinary account, written blind (classes E1-E12 where they apply)

### Chain A — "a challenged man fights and the wounded mend"
| # | link (plain sentence) | depends on |
|---|---|---|
| A1 | A man exists with a body, standing and fighting kit (skill, weapon, armour) | — |
| A2 | Somebody with a reason challenges him (an act with an author, a time, a named target) | A1 |
| A3 | The challenge reaches him: he is told / is offered a decision | A2 |
| A4 | He chooses: accept, refuse or flee (the "fights" in the premise is the accept branch; the engine, not a GM, picks for NPCs) | A3 |
| A5 | If he accepts, a fight happens: both sides' own skill, weapon and armour decide it, by a draw, over one or more exchanges | A4, A1 |
| A6 | The fight ends with an outcome: a winner, a loser, wounds on one or both, perhaps a yield or a death | A5 |
| A7 | The wounds stay on the person after the fight (state, not just a log line) | A6 |
| A8 | Time passes and the wounded mend: wounds shrink season by season; rest, a healer or a settlement speeds it; the worst do not mend or kill | A7 |
| A9 | The world shows it: events say who challenged, who fought, who was hurt, who mended; reputation / standing moves | A2-A8 |
Independent branches: refuse/flee (A4 alt) is independent of A5-A8; mending (A8) depends only on a wound existing (A7), not on a duel having produced it (a wound from any source should mend: E11).

| link | E1 standing | E2 act | E3 scope | E4 effect | E5 refusal | E6 time | E7 reversal | E8 conservation | E9 bounds | E10 feedback | E11 neighbours | E12 sins |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A2 | a man of standing may challenge a man he can reach (same place); not a dead man, not himself, not a stranger in another realm | one event, author + time | one named target | challenged man is now "challenged" (state) | — | takes effect at once | challenge lapses if either dies / leaves | n/a | no challenge to self; one man cannot be challenged twice at once without rule | event in log with causes | challenge vs insult vs feud differ | a challenge that nobody ever issues (dead) |
| A4 | the challenged man only | one decision event | him alone | accept -> fight; refuse -> cost (shame/standing) | refusing has a visible cost; flee is a third thing | decided within the season | — | n/a | a man too wounded to fight may not be forced; a dead man refuses nothing | refusal logged with reason | accept/refuse act oppositely | "always accept" dominant; "refuse" free |
| A5 | both men physically present | a fight event with two named parties | exactly the two (plus seconds? [GENRE]) | stronger skill/kit wins more often; identical men come out near even; swapping sides flips the result | — | one season or a number of rounds | — | blood is not conserved; wounds on the loser > winner on average | zero skill, max skill both give sane odds | fight log with rounds / margin | duel vs brawl vs battle differ in number/lethality | the person's own kit never reaching the fight (the combat sin from the skill's own illustration, which I note only as the class, not as a claim here) |
| A7 | the wounded man | wounds recorded on him | him only | severity ordered: graze < wound < grievous | — | persist until healed | wound can end by healing or death | n/a | a man at max wounds is dead or helpless, not "negative" | visible in his state | wound from duel vs from battle vs from famine: same kind | a wound that does nothing (dead value): no penalty to his next fight or work |
| A8 | any wounded man | one event per mending step ("mends") | per man | severity falls, never rises by itself; rest/healer faster; ordered by care | — | seasons, not instants; a grievous wound takes longer than a graze | a mended man is whole; death ends it | n/a | zero wounds -> nothing to mend (no change); a mortal wound -> no mending | event shows "mended" with cause | mend vs treat vs die differ | wounded who never mend (stuck); wounded who mend instantly (free) |

### Chain B — "grain moves to a short town or people thin"
| # | link (plain sentence) | depends on |
|---|---|---|
| B1 | A town has a store of grain and a number of people who eat | — |
| B2 | Each season the people eat: the store falls by what they need | B1 |
| B3 | A town is "short": its store cannot cover its need; "short" is a state anyone (the engine's decision layer) can read | B2 |
| B4 | Somewhere else grain exists in surplus (another town, a lord's granary, a merchant) | B1 (other town) |
| B5 | Someone decides to send grain to the short town (the decision is formed and offered, not only possible) | B3, B4 |
| B6 | The grain travels: takes time, may be lost, costs the sender | B5 |
| B7 | The grain arrives: the short town's store goes up by what the sender's goes down (less loss) | B6 |
| B8 | Alternatively, if no grain comes, people thin: the population falls in proportion to the shortfall (starvation, flight) | B3 (independent of B4-B7) |
| B9 | The world shows it: events for the shipment and for the thinning; what thinning costs the town (labour, tax, levy, unrest) | B7/B8 |
"or" means: the same shortfall is met by movement or by thinning; both on the same shortfall in the same season would be double counting; neither would be an unexplained survival of a short town.

| link | E1 standing | E2 act | E3 scope | E4 effect | E5 refusal | E6 time | E7 reversal | E8 conservation | E9 bounds | E10 feedback | E11 neighbours | E12 sins |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B3 | n/a (a state) | computed each season | per town | shortfall = need - store, >= 0, zero when fed | — | each season | clears when fed | n/a | store 0 and pop 0; need with 0 people = 0 | "short" visible in state | short vs starving vs famine are ordered | a "short" flag nothing reads (dead) |
| B5 | who may send: the holder of the surplus (lord / town steward / merchant), to a town in reach | an act with author and addressee | one short town per act (or named list) | grain amount asked <= surplus | the holder may refuse; refusing is visible and costs the town | decision in the season it is short | — | what leaves one store arrives at the other | cannot send what you do not have; cannot send more than the shortfall is useful | log line with amounts | gift vs sale vs levy vs relief differ | "always send" with no cost (free); never offered (INERT at FORMS) |
| B7 | the short town | event | one town | store up by arrival amount | — | later than sending (a season of travel?) [GENRE] | — | sender - amount = receiver + loss, loss >= 0 | store never negative | "arrived" event with causes | — | grain made from nothing |
| B8 | the short town's people | population change event | the town | pop falls with shortfall, ordered; zero shortfall -> zero change | — | per season | pop can regrow when fed | people leave (to where?) or die; the number is accounted | pop never below 0; at pop 0 nothing more thins | "people thin" event | thin by hunger vs by flight vs by war differ | thinning that never happens (hunger free); thinning that is instant total |

R-04 side (decisions at differing scales): at each of the two scales a *decision* must exist that the decision layer offers an actor: at the personal scale (accept/refuse/flee; within a duel, a choice among tactics or stance); at the settlement scale (send grain, allot rations, build). A scale where the actor has no decision, only automatic resolution, does not meet "decisions at differing scales".

### What a player would be surprised by (genre, Q1)
- A challenge nobody can refuse or that costs nothing to refuse; a duel the stronger man loses as often as the weaker; wounds that stay forever or vanish the next season; a town that goes short every season and nobody ever sends grain; a town that never thins however short; thinning and shipping both counting for the same shortfall; grain appearing at the short town that left no store behind.

### Words (Q3)
- "challenged" -> a state or act on a named man, by a named man; "fights" -> a fight event with two parties and an outcome; "wounded" -> a person with a recorded wound; "mend" -> wound falls over time; "grain moves" -> a store transfers (source down, target up); "short" -> need exceeds store; "thin" -> population falls.

(end of O — now opening the card, evidence, code)

## N — the notes' account (read after O; short)
- Plan Outcome clauses and the c5/c6 card lines 423-435, falsifiers 384-385; R-04.c5/.c6 rows in `engine/season/requirements.yaml:590-643`; `evidence/2026-12-14-state-of-the-union/premise_combat.md`, `premise_settlements.md`, `analysis_fable.md` (`accept` 302nd of 303, `choose.py:534-541`); HANDOFF_PC, HANDOFF_SE; FORK:81e389745 texts of B28.06/.07/.37/.38, B37.13, B37p.04/.05, B98.03/.04/.38/.50/.51/.28-.31, B11F1.08-.11.
- N says: the duel chain is reachable by hand and by a planted grievance; in the realm nobody takes `accept`; wounds never heal on their own (`body_mend` shipped off; named-person arm owed to B37p.05); a hungry cohort in a shipped realm dies whole; relief (`transfer`) is formed but never chosen; `famine_loss` and `regrow_seasons` ship 0.
- Where N and O differ: O expects a refusal to cost something visible (E5) and a duel to end the quarrel (E7). N holds both as unbuilt (B28.06 declined challenge; B28.07 spent; B28.37 mark). `starving` fires on one missing kind (premise_settlements link 5). I re-ran the items marked "ran" below; the rest I only read.

## Link table, chain A — "a challenged man fights and the wounded mend" (season scale)
Depths: E = EXECUTES (hand-built act or hand-built world), F = FORMS, X = FIRES. "fast" = hand-built `tiny_world` run with the shipped chooser; "realm" = `build_realm(0)`. n stated. Reproduce commands are in the Ran list.

| # | link | O predicted | C observed | verdict · cause | file:line | bears on |
|---|---|---|---|---|---|---|
| A1 | a man with skill, kit, body | exists; kits differ | persons exist; kits are all the default (H-350, read: `hole_register.yaml:6497`) | FOLLOWS (skill) / DEPARTS content (kit equal for all), read only | `queries/world_q.py::kit_of` | R (customization) |
| A2 | challenge issued by a man with a grievance | author, target, time, trace | fast: `challenge.issued` in 12 of 12 seeds (3 seasons); realm seed 0, 2 seasons: `challenge` formed 23, att 2, ex 2 (baseline, read) | FOLLOWS at X | `loop/effects_information.py::_eff_challenge` | S |
| A3 | challenge reaches him | he is offered a reply | `test_b11a_duel_reach.py` 12 passed (ran): addressee reads it, `accept` forms against the challenger, none without grievance (control N); realm: `accept` formed 1 for 2 challenges | FOLLOWS at E and F (fast); thin at realm F | `world_q.py::challenges_heard` | S |
| A4a | he accepts | accept/refuse as a real choice | fast, seatless man: `accept.declared` 10 of 12 seeds; seat-holder 8 of 12; same 8 of 12 with `duty_weight` 0 (ran) so the price changes nothing on a 3-person slate. Realm seed 0: `accept` formed 1, att 0 (baseline) | fast FOLLOWS at X; realm INERT-at-choice (n=1 seed, 2 seasons: NOT OBSERVED as nil); cause per N: slate size + price (`analysis_fable.md`:131, not re-run) | `decision/choose.py:534-541` | N, R |
| A4b | he may refuse, and refusing costs | visible cost | no refuse act; an unanswered challenge just lapses; nothing marks it (B28.06's `challenge.declined` unbuilt: no `challenge_answer_ticks` in `data/fixtures.py`) | ASSERTED (E5: free refusal = decoration) | `rosters.yaml` (none) | R, E |
| A4c | he may flee | a flee act | no `flee` verb (grep `engine/season`, tests and the hole register excluded: the only hit is `harness/strife_moves.yaml:94`, a strife move built from `move` and `migrate`); `withdraw` is a player-host option in the module (`modules/combat/fight.py:364`) | ASSERTED. Not counted (design-first, plan) | -- | R |
| A5 | the fight | skill, kit decide; mirror even | read only from premise_combat (skill 7v3 harm 876/303, mirror .15/.15); fast duels: 20 `accept.declared` over 12 seeds, each with an outcome | FOLLOWS at X (fast); skill/kit numbers not re-run | `loop/effects_combat.py::_eff_kill`, `seam/wrappers/combat.py` | R |
| A6 | outcome: yield, wound, death | graded | fast: `duel.yielded` 9 of 12 seeds, `body.changed` 10 of 12, `person.died` 0 of 12 | FOLLOWS at X | `effects_combat.py:476` | R |
| A7 | wounds last | stay on the man | 6 duel worlds, 4 MATTER passes each: bodies 775, 500, 525, 550, 575, 1/ceiling 799 unchanged (ran) | FOLLOWS at E | `state/carriers.py::Person.body_ceiling` | N |
| **A8** | **the wounded mend** | **a wound shrinks by season; care speeds it** | **same 6 worlds with `body_mend` True: every series flat, nobody mends (flag confirmed True in the world). A fed cohort does mend (`test_hunger.py` 2 passed). Realm seed 0, 2 seasons: `body_mend` on and off give the same hash `5232bba8edb3414a64b05494049e1a3b` and the same count (2 persons below ceiling, both named, both seasons)** | **INERT at X; DEPARTS: the flag mends cohorts only. BEHAVIOUR/COMPOSITION** | **`loop/matter.py:833` (loop over `sub.draw.rows`: cohorts that eat; a weight-1 person is exempt from the draw, `scarce.py` header)** | **N ("the wounded mend"), R (mechanics complete), S (time)** |
| A9 | the world shows it and the quarrel ends | wrong -> challenge -> accept -> duel -> closed | `accept.declared` and `duel.yielded` appear; but the same pair fights again: fast seed 4: 5 challenges, 4 accepts, 4 yielded duels in 3 seasons (two persons only). No `spent` stage in `effects_combat.py`; no `forgiven_since` anywhere in `engine/season` | DEPARTS: COMPOSITION (a duel does not close the dispute; E7, E12 loop) | `effects_combat.py::_eff_kill`; `world_q.py::challenges_heard` | E, R (narrative), N |
First break on the main chain in the shipped realm: A4a. First break once a duel is taken: A8. A9 is an independent branch (it breaks on the repeated fights, not on mending).

## Link table, chain B — "grain moves to a short town or people thin" (season scale)
| # | link | O predicted | C observed | verdict · cause | file:line | bears on |
|---|---|---|---|---|---|---|
| B1 | town with stores and people | exists | valley and realm hold them; realm hunger bands at season 1: fed 20, hungry 14, lean 3, empty 1 (ran) | FOLLOWS at X | `modules/settlements/`, `world_q.hunger` | S |
| B2 | the people eat, stock falls | each season | module and valley (read: premise_settlements; `test_hunger.py` ran) | FOLLOWS at E/X | `loop/matter.py` hunger pass | S |
| B3 | "short" is a state anyone can read | a short town is marked | realm: 14 settlements read `hungry` while `eaters_short` is 0 and no `body.changed` is emitted at 2 seasons (ran + baseline); valley: `set_field` reads `starving` with 177 grain and 0 salt (ran) | DEPARTS: WORD (band reads cover or one missing kind, not shortage) | `rosters.yaml:2686`, `world_q.py::hunger` | E (a label means what it says) |
| B4 | surplus elsewhere | exists | scarce world: granary 75 to 113 grain beside a cohort at 0 (ran); valley: field 103 to 177 grain beside an empty seam | FOLLOWS | `harness/scarce.py` | -- |
| **B5** | **someone sends grain** | **a holder with surplus offered and taking relief** | **scarce world, 17 seeds x 3 builds x question named / not named = 102 runs: `transfer.made` 0 in all 102; cohort died in 17 of 17 each. Valley, 3 steward policies: ends `emptied`, lost, at 3 seasons under `relieve`, `hoard` and `auto`; the only relieving candidates are 1-grain `requisition`s, each `requisition.unlicensed`; no `transfer` line printed. Realm: `transfer` formed 21, att 1, refused `clause:stores` (baseline)** | **INERT at F-to-choice, and a seat-holder's relief is refused at EXECUTES. COMPOSITION** | **`rosters.yaml:5214` (`occasion_answers` has no need row); `verb_table.yaml` `transfer`, `requisition`** | **N, R (impact), S** |
| B6 | grain travels, with a cost | takes time, may spoil | not observed (a transfer is an instant write); [GENRE] | not tested | `effects_economy.py` | -- |
| B7 | arrives, conserved | source down = target up | `test_demand_delivery.py` 40 passed (ran) but under patches: the draw forced to Success, spoilage 0, labour off, `stock_report` crossing, seed 9 "the first of 0 to 16 where the steward transfers" (`:411-437`, `:60-77`) | FOLLOWS at E only | `loop/effects_economy.py` transfer | S |
| **B8** | **or people thin** | **in proportion to the shortfall, never below 0** | **shipped `famine_loss` 0: the whole cohort dies at body 0: `person.died` in 17 of 17 seeds, no `weight.changed`. `famine_loss` 250 (governed world, 6 seasons): weight 10 -> 2, 5 `weight.changed`, 0 deaths, still 0 relief. Realm 2 seasons: nobody short, 0 deaths (baseline death census 0)** | **FOLLOWS at E with the switch on; INERT shipped (the switch is 0). Not observed at realm X** | **`loop/matter.py:807-826`; `data/fixtures.py:741`** | **N, R (emergent narrative), S** |
| B9 | the world shows it | events for both | `weight.changed`, `person.died` exist; aperture's death census bundles all MATTER deaths (hunger and natural) under `no act` (`aperture.py` text, read) | FOLLOWS in part; E10 weak | `harness/aperture.py` | E |
Independent branches: B5 to B7 (relief) and B8 (thinning) share only B3. "Or" holds: in the scarce runs a short cohort gets neither relief nor graded thinning by default (it dies whole); with `famine_loss` on it thins and gets no relief. Neither arm shows both on one shortfall.

## Reach table (B1): who owns each break
| first break / INERT / ASSERTED link | owning position in v15 | note |
|---|---|---|
| A8 named wounded never mend | **B37p.05** (named-person arm `recovery_step`, `body_mend` True) and B37p.04 (`tend_share`) | reaches. B37p.05 DEPENDS ON B12b.14, which is built (`matter.py:826-844`). |
| A4a realm: `accept` never taken | S-R04.c5.01 (price) and S-R08.03 (`challenge -> accept` row) | partly. Two positions claim one effect; c5.01 says "pay it" without saying what pays; at 3-person scale the price changes nothing (8 of 12 both arms). Cannot tell whether either moves a 303-candidate slate. |
| A4b refusal is free | B28.06 (declined challenge, `forgive` forms later) | reaches, but DEPENDS ON B28.02 and B28.05, both in c3 (see B4). |
| A9 duel does not end the quarrel | B28.07 (spent) and B28.37 (decided duel leaves the mark) | reaches, same c3 dependency (B28.37 needs `forgiven_since`, absent from the tree). |
| A4c flee ASSERTED | S-R04.c5.02, .03 | design first; not counted. |
| grid-of-named-persons half of R-04.c5 (iii) | **NO POSITION OWNS IT** | see B4 item 5. |
| B3 `starving` WORD | none found in c6 | `rosters.yaml:2686` stands. [GAP] no position names it. |
| B5 nobody sends grain | B11F1.08 (need rows), .09 (real recipient), .10 (stock report to siblings), .11 (deaths known) | reaches the formation side. Nothing in the card puts a short town into the realm in four seasons except B98.28/.29/.31, whose readings sit on a retired horizon (B4 item 2). |
| B5 seat-holder's relief `requisition.unlicensed` | licence route is B50.01-.03 (c3) | not c6; no c6 position makes a `transfer` through a seat the answer. B11F1.09's `from` operand does (`treasury_of`). |
| B8 thinning shipped 0 | B98.31 (`famine_loss` -> 250 or 500) | reaches only if its reading (HZ-B, 8 seasons) is re-horizoned. |
Idle work for this premise (subject on no broken link): c5: B98.03, .04, .38 (calibration of the duel engine), B37.18 (a reading), B37.13-.15 and B98.50, .51 (a man moving to kill, capture, the opener's edge: the `fight` route, not "a challenged man"), c5.04 (H-350 kits). c6: B11F1.01-.05 (Church buildings, cohort rows, Schoenland), B12c.10 and B28.14 (find the hidden, `exchange`), B22.06-.09 and S-R04.c6.01 (`move`/`migrate` journeys: flight is the one on-premise piece), B98.23, .25, .27, .35, .36, .43, .95 (wear, journeys, craft, upkeep, road). Most serve R-04.c6's "city building" words, not the Outcome clause.

## Falsifier check (B2)
| line | (i) does it print? | (ii) can it observe the failure; control real? | (iii) plan's "today" number |
|---|---|---|---|
| c5: `accept` then a duel ending in a wound or yield, 2 of 3 | yes: aperture prints `accept` att/ex and the event table lists `accept.declared`, `duel.yielded`, `body.changed` | yes for "a duel happened"; the chain accept -> duel is two counts, not one trace. Control (parent sha, `accept` att 0) is a real, non-identical arm | `accept` formed 1, att 0 at seed 0: confirmed (baseline file, read). Seeds 1, 2 not in the baseline when I read it |
| c5: `fight` executed above 0 | yes | weak: `fight` forms under war, crime, defence (and enmity once B37.13 lands), not on a challenge; it can pass with no challenged man fighting | `fight` formed 6, att 0: confirmed |
| c5: wounded persons fewer at season 2 than 1, `body_mend` on vs off | **no column called wounded; none printed** | **cannot observe the failure it excludes in two ways. (a) "wounded" is undefined: the realm's persons below ceiling after season 1 are weight-1 named persons with no wound event (ran: one at 998 of 1000, no events; the other run counted 2). Their mending to 1000 would pass the line with no duel. (b) Today the control is identical to the arm: same hash on and off.** | not a plan number; I measured 2 -> 2 on and off (ran, seed 0, 2 seasons) |
| c5: R-04.c5 (i) to (iii) | (i) yes; (ii) c4's; (iii) the decider test exists (`tests/valoria/test_army_battle.py`), **`test_squad_field.py` does not exist** (`find`, empty) | the conjunct's `expects` says "(iii) and the grid green": nothing can read green | -- |
| c6: `transfer.made` above 0 | yes (aperture) | **cannot observe "to a short town"**: any transfer counts, and the realm has no short eater (`eaters_short` 0). Control (parent refused `clause:stores`) is real | `transfer` att 1, refused `clause:stores` 1: confirmed |
| c6: hunger deaths above 0 with `famine_loss` on (control off, 0) | no hunger column: the death census lists all MATTER deaths under `no act` | **direction inverted on the fast fixture: off = whole cohort dies (17 of 17 seeds), on = thinning and 0 deaths in 6 seasons.** Control "off reads 0" is true in the realm only because nobody is short. R-04.c2d's falsifier (`person.died` above 0 from illness and age) would satisfy a bare death count on the same tree | realm 2 seasons: deaths 0 (baseline) |
| c6: `found`, `build`, `work` executed above 0, 2 of 3 (control `occasion_steps` 0) | yes (BUILT OUT block) | real arms; today both read 0 so the control equals the parent | `found`, `build`, `work` formed 1, att 0: confirmed |
| c6: `move` executed share above 2 of 82 | yes | observes its own number | 2 of 82 and 41 refused (`clause:write` 38, `audience` 3), 39 neither: confirmed; 3 of 3 `migrate` refused: confirmed |
| c6: R-04.c6 `valley` `argv` | yes; `test_valley.py` 7 passed (ran) | **holds today while the premise fails**: the valley ends `emptied`, lost, under all three policies; the conjunct reads "runs and green" and cannot see that grain never moves | -- |

## Batch table (B3): the 13 position rows, lines 423-435 (read the FORK texts; "ran" where marked)
| handle | plain premise | owner at call site? | gate/depends resolves? | moves c5/c6 line? | verdict |
|---|---|---|---|---|---|
| S-R04.c5.01 | a challenged office-holder's price for `accept` is paid | `choose.py:534-541` is the price, exists (read). "Pay it" has no stated payer | after S-R08: placed | maybe: only at big slates; overlaps S-R08.03's row | cannot-tell |
| B28.06, .07, .37, .38 | a challenge is drawn with stakes, spent by its fight, settles the dispute, names grounds | `_eff_challenge`, `_eff_kill`, `challenges_heard` exist; `challenge_answer_ticks`, `spent`, `forgiven_since`, `test_vm_s1_d_grievance.py` all absent | B28.06 and .37 DEPEND ON B28.02, B28.05 (c3), no serialising edge | A9, A4b yes; A4a no | holds, unreachable until c3 lands (no edge) |
| B37.13-.15, B98.50, .51 | enmity moves a man to kill; capture is a draw; opener's edge | `VIOLENCE_CONTEXT_READERS`, `holds_dispute` exist; `enmity_floor`, `surprise_level`, the probe file absent (new) | B98.51 STOPS IF B98.50 ships nothing | `fight` falsifier only, not "challenged" | holds as written, off-premise |
| B37p.04, .05 | `tend` heals a share; the wounded mend (`body_mend` on) | `_eff_tend` and the `matter()` body pass exist; `tend_share`, `recovery_step` absent | B12b.14 built (matter.py:826); B12b.01 `season_terms` exists | **A8, yes** (the named arm is the missing code) | holds |
| B98.03, .04, .38, B37.18 | calibrate `wound_step`, `body_mark_model`, `CARRY_CLOSE_K`; a reading | `wound_step` fixtures.py:508, `body_mark_model` :880 exist | B98.38 needs an exporter round-trip `tools/export_engine_params.py --check` (not in c5's write set) | none | off-premise (read only) |
| S-R04.c5.02, .03 | flee: design, then build | no `flee` anywhere; `withdraw` module-only | gated on the design merge | not counted | ASSERTED, as the plan says |
| S-R04.c5.04 | H-350 content drafted | `[ENTRY]`; H-350's own owner row names `queries/world_q.py::kit_of`, `rosters.yaml`, `harness/populated.py` (the last is not in c5's write set, plan line 136) | `[ENTRY]` | none on this premise | cannot-tell |
| B11F1.01-.05, .08-.11 | Church buildings, cohorts, heritage; relief occasion, real recipient, stock report to siblings, deaths known | `places_in_need`, `larders_in_purview`, `shortfall_sourced`, `_stock_report`, `stock_report="season"` exist; `occasion_answers` (rosters.yaml:5214) holds no `needs: shortfall` row | B11F1.08 STOPS IF "B48 `09d331a` is an ancestor of HEAD": that sha does not exist here (B4 item 1) | B5, B3 partly; .01-.05 none | .08-.11 holds as written; .08 stalls on a dead gate; .01-.05 off-premise |
| S-R04.c6.01 | read why `move` and `migrate` fail, edit the owner | `effects_migration.py` exists; the refusals are `clause:write` and `audience` (typed cells), not the effect | none | `move` share line | holds; the owner may be `data/requires.py` (in c6's write set) |
| S-R04.c6.02 | `found`, `build`, `work`, `restore` read above 0 after S-R08.03's rows | `effects_founding.py` exists; hand-built `build` 2 of 16 (read) | after S-R08.03 | found/build/work line | holds (a reading, then one edit) |
| B22.06-.09 | `move` forms on places; journey event; one draw; refusal on `with` teaches | `move` already carries `referent_class: Rung` (`verb_table.yaml:1545`, ran `VERB_TABLE["move"]`) so B22.06's class step is landed; `contests:` is empty so .08 is not | none | `move` share | departs in part: B22.06 partly built |
| B12c.10, B28.14 | find the hidden; negotiated exchange of stores | `[ENTRY]`; B28.14 design first | -- | none on this premise | off-premise |
| B98.23, .25, .27-.31, .33, .35, .36, .43, .95 | wear, arriving, journeys, tension, spell, winter and famine, hands and spoilage, craft, upkeep, church wear, road | `fixtures.py` fields exist (`famine_loss` :741, `regrow_seasons` :748, `labour_mode` :2112); .30 text says BLOCKED, instruction none (plan row overrides it by §1.2 pt 2: winter drafted and on); .95 BLOCKED carrier | .29 and .31 read on HZ-B (retired); .95 dated | .28, .29, .31, .33 make scarcity or thinning: yes, if readable; the rest none | .31, .29 unreachable as written; rest off-premise |

## Plan-internal defects (B4), each with its showing command
1. **A dead gate in B11F1.08.** Its text says STOPS IF "Batch B48 `@09d331a` is not an ancestor of HEAD -> the item waits". `git cat-file -t 09d331a` -> `fatal: Not a valid object name`; plan §1.4.4 (line 71) itself calls `09d331a` orphaned. B48's code is in the tree (`occasion_answers` loader), so the gate would stop an item whose precondition is met. The card does not restate the gate by handle.
2. **Readings on a retired horizon.** B98.29 and B98.31 read on "HZ-B's horizon log" (8 seasons). Plan line 181 retires HZ-A to HZ-C ("each close is the reading"); v15's close is 4 seasons. B98.31's own text says `quiet_since` cannot reach 4 inside two seasons; the c6 realm line has no 8-season arm. Showing: `grep -n "HZ-" workplans/valoria_workplan_v15.md` returns line 181 (the retirement) and line 549 (THE COUNT); no card line re-homes B98.29 or B98.31's reading.
3. **Merge position.** c6's write set lists `decision/choose.py` and `decision/options.py` (line 137; B11F1.08 edits `_from_shortfall_claim`), and §1.4.9 (line 91) says S-R08 merges first for any track touching them, yet the tracks table gives c6 merge "any" (line 376) while c5 reads "after S-R08" (line 375).
4. **Cross-track dependency with no edge.** B28.06 and B28.37 (c5) DEPEND ON B28.02 and B28.05 (c3) (`forgiven_since`, `served`: absent, `grep -rn forgiven_since engine/season` empty). §1.4.9's "Pairs that must serialise" (line 107) names no c3 -> c5 pair.
5. **R-04.c5's grid clause has no owner and no test.** `requirements.yaml:590-600` expects "(iii) and the grid green" and names `test_squad_field.py`; `find . -name 'test_squad_field*'` -> empty. §6 (line 592) defers B30's ten squad and nested-duel positions "re-enter if R-04.c5 (iii) needs grid combat"; the conjunct's own `expects` already needs it. Jordan's scale is "personal combat/grid-based map combat with units"; the plan's c5 builds the duel half only.
6. **One function, two tracks.** B37p.05 (c5) adds a rising arm in `matter()` beside the `body_mend` block (`loop/matter.py:833`); c2d's natural-death and illness items edit the bodies-clock block in the same method (`:870` on, `def matter` at :451), against §1.4.9's "two tracks never edit one function". [CONFIDENCE: medium; I did not open B37.10's hunk.]
7. **c5's falsifier and c6's `valley` conjunct cannot fail on the premise** (B2 rows above).
Counts: the §6 counts for B37 (12+2+4+2=20), B37p (1+2+2+1=6), B28 (9+4+1+1+22+2=39), B11F1 (9+1+2=12), B12c (1+1+1=3) add up.

## Play-back (STEP 6)
Two neighbours quarrel. One holds a grievance, so he challenges the other; the other hears it, accepts, and they fight. The loser yields, hurt, and the winner walks off. Three seasons on the loser is still hurt exactly as badly, because wounds only mend for crowds that eat, and the same two men are fighting again: in one run they duelled four times in three seasons. In the shipped realm none of this happens in two seasons: two challenges are made, one man is offered the chance to accept, and nobody takes it. Next door, a town dies of hunger with the neighbouring granary full: nobody sends grain, the seat-holder who tries to requisition one measure is told he has no licence, and with the shipped setting the whole town dies in one season rather than thinning. "Starving" is printed over a town that holds a hundred and seventy-seven measures of grain.

## Tags
- [ASSUMPTION: the premise sentences are the plan's Outcome clauses; "wounded" read as a person below his body ceiling, which is how the engine's own mend and `tend` read it.]
- [ASSUMPTION: the realm baseline had only seed 0 when I read it; the 2-of-3 lines are not checked at seeds 1, 2.]
- [GAP: the realm run counted 2 persons below ceiling after season 1; a second single-season run (default fixtures) listed 1 (998 of 1000, no events). I did not reconcile the two; neither is a duel wound and the verdict does not depend on it.]
- [GAP: I did not re-run the skill, weapon and armour numbers (read from premise_combat), nor the `accept` 302nd-of-303 rank (read from analysis_fable); at 3-person scale the price makes no difference.]
- [CONFIDENCE: high for A8 (12 runs, flag verified, realm hash equal on and off) and B5 (102 scarce runs, 3 valley policies). Medium for B4 item 6.]
- [NULL: no finding on A5 or A6 beyond FOLLOWS; no finding on B7 beyond the patched pass. B6 (transport cost) not tested.]
- Skill friction: none. I started three realm runs at once by mistake (the brief asked for one); I killed one (`famine_loss` 250) within seconds and kept the other two (body_mend on and off, 2 seasons, seed 0), plus one single-season identification run and one hunger-band run (killed after season 1).

## Ran / not ran
Ran (scripts in `/tmp/claude-0/s/289966943522/scratchpad/scratch/s04d/`): `mend.py` (6 duel worlds x body_mend off/on x 4 MATTER passes); `duel_fires.py` and `duel_seat.py` (12 seeds, planted grievance, shipped chooser, 3 seasons; seat and `duty_weight` arms); `realm.py` x2 (seed 0, 2 seasons, `body_mend` 1 and 0; outputs `baseline_S-R04d_mend1_famine0.txt`, `baseline_S-R04d_mend0_famine0.txt`); `who.py`; `bands.py` (season 1 only); `scarce_run.py`, `scarce_run2.py`, `scarce_run3.py`, `scarce_seeds.py`; `valley` x3 policies; pytest files `test_b11a_duel_reach.py` (12), `test_demand_delivery.py` (40), `test_valley.py` (7), two tests of `test_hunger.py` (mend on and off); a direct read of `VERB_TABLE["move"]`.
Read only: the realm baseline's aperture counts (seed 0), `premise_combat.md`, `premise_settlements.md`, `analysis_fable.md`, `requirements.yaml` rows, HANDOFF_PC and HANDOFF_SE, the FORK texts of every handle in the table, plan §1, §2, §6.
Not run: 4-season realm; seeds 1, 2; the skill, weapon and armour sweeps; a module-scale chain; `tend` formation in the realm; the grid or squad half (no code to run).

**Closing line: the duel premise holds to the lasting wound on a fast fixture and breaks at mending (and, in the shipped realm, at the first accept), and the settlement premise breaks where grain would be sent and thins only when a switch that ships off is turned on; v15's card partly reaches it (B37p.05 reaches the mending break; B11F1.08-.11 and S-R04.c5.01 reach the formation breaks only if their gates and readings are repaired; the grid half of R-04.c5 has no owner).**
