# Force, land and goods: 29 verbs

## Status: PROPOSED. Input to the next plan; nothing here is built.

"Change N" means `02_changes.md`. Paths are under `engine/season/` unless they start with `modules/`. The layout is that of `05_court_custody_seats.md`.

## The chains, and where each breaks

| chain | first broken link | mended by |
|---|---|---|
| raise men → form → assign → order → march | armies start half-made, and units have no upper size | change 19 |
| march → siege → `surrender`, or `seize_place` → hold or `raze` | one person with no troops can march; no siege can begin | `march` below; change 20 |
| insult → `challenge` → `accept` → `fight` | a lost roll means no challenge exists, and one spoken to someone's face never counts as delivered | `challenge` below |
| plan → `build` → `work` → use → wear → `restore` | a new building starts at zero, and `work` refuses anything that low | `work` below; change 16 |
| stores → `requisition`, `transfer`, `exchange` | nobody asks whose stores they are | `transfer` below |

## The army

The six orders belong to one army record held by a commander (ED-IN-0306, ruled). They were offered 105 times each and never chosen. All six need change 16 (order 6),
on trial, and change 19. **Hold the row's worth until the days-based season is built:** orders to people under you are free there, and
you ruled that orders such as "assign this" and "raise army" cost no scene (A-104), so these six may stop competing with meetings at all. If the
row is still needed and many of its tries are refused, narrow the prompt to what the commander's own paper shows is needed.

Two edits belong to the army module and serve several orders at once. `modules/mass_battle/armyrecord.py::_organise` splits a kind of
troops into as many units as `modules/mass_battle/config.py::MAX_TROOPS_PER_UNIT` requires, the rule
`modules/mass_battle/massbattle.py::_cut` already applies to unorganized sides. M. And `modules/mass_battle/troop_types/presets.py::plan` raises an army to its peace
strength, not its full strength, which gives a war something to recruit. M. The loop asks the module and does no army arithmetic itself.

#### recruit
- **For:** raising men into the commander's army.
- **Today:** an impossible order (zero, a huge number, an unknown kind) reads "the men shirked" half the time.
- **Own work:** none beyond the group above. Men under arms still count as labour at home; that waits for the settlement economy.
- **Wrong if:** a faction at war for a season recruits nobody.

#### form_unit
- **For:** organizing men into a new unit.
- **Today:** works. **Own work:** none beyond the group.
- **Wrong if:** 25,000 waiting men end, after repeated success, in fewer than three units.

#### assign_troops
- **For:** putting waiting men into a unit.
- **Today:** pours everyone into the weakest unit with no ceiling, and the battle module then refuses to fight with it. Two of ten starting worlds
  have such a unit.
- **Own work:** none beyond the group. **Wrong if:** any unit passes the module's ceiling.

#### disband_unit
- **For:** ending a unit and returning its men.
- **Today:** works. **Own work:** none beyond the group.
- **Wrong if:** a commander with a ruined unit is never offered it.

#### discharge_troops
- **For:** sending soldiers home.
- **Today:** a named number goes home in full on a half success. **Own work:** change 5.
- **Wrong if:** a named 100 at a half success reduces the army by 100.

#### order_unit
- **For:** giving a unit its battle orders.
- **Today:** all 24 tries the game formed failed. On a half success only role and posture apply, so a change of standing order leaves nothing to do and is refused.
- **Own work:** `loop/effects_army.py::_apply` keeps the first ordered field that differs. S.
- **Wrong if:** a half success that would change only the standing order is refused.

## War

#### march
- **For:** leading a force to a place and fighting for it if it is defended.
- **Today:** one officer with no men can take a town. With an army fielded, the commander's other people do not count, so a weak army can make things worse: over
  eight starting worlds, opposed marches won 33 of 72 with an army and 62 of 72 without.
- **Own work:** `loop/sides.py::sides_of` returns nobody when the only claimant is the marcher and no unit is fit; the existing refusal
  answers. `queries/world_q.py::fields_in_reach` narrows the offer the same way. M. Plus changes 19 and 20.
- **Not raised:** no war-cause test (ED-IN-0317).
- **Wrong if:** a lone officer's march sets out, or an army still lowers the odds.

#### surrender
- **For:** yielding a besieged place on terms. You ruled on 24 December that the losing side in a war may surrender (PR #773); how was not ruled.
- **Today:** cannot succeed: no march lays a siege.
- **Own work:** a siege wears the walls by a share each time, not all at once (`loop/effects_combat.py::_siege`), and an answer may come in the next season
  (`queries/world_q.py::siege_pressed_by`). M. Plus change 20, whose own written condition must be met first: `restore` has mended a garrison in play.
  Peace ends a war; surrender ends one siege.
- **Not checked:** that the besieged holder hears in time.
- **Wrong if:** a besieged and outmatched holder is not offered it.

#### seize_place
- **For:** taking control of a place my force stands in.
- **Today:** three named people outvote a cohort of thousands.
- **Own work:** none beyond change 20. Winning a field does not by itself move the title (A-66).
- **Wrong if:** three people still outvote a cohort.

#### raze
- **For:** destroying a town my army stands in; the taker may do it (A-73).
- **Today:** the town's people are left nowhere, learn nothing, and cannot leave. Razing a town one does not hold reads "resisted".
- **Own work:** none beyond changes 4 and 21. Moving the homeless in the same act would need a Layer-1 amendment, and is not needed. No prompt row:
  standing in a town is no reason to burn it. It was offered 426 times and is rightly rare.
- **Wrong if:** a survivor holds no claim of what was done, or is refused every road.

#### marshal
- **For:** as built, setting when a line falls back. The word suggests gathering a force; show "battle orders" on screen.
- **Today:** never formed. The attacker's order is looked up under the place marched *from* and offered on the place marched *on*, and it is dropped whenever
  either side has an army.
- **Own work:** `seam/wrappers/mass_battle.py::field_input` reads the order for the target, and
  `modules/mass_battle/massbattle.py::_oob_unit` uses it for units with no order of their own. M. Plus changes 16 (order 10) and 20.
- **Wrong if:** the same battle with the order set high and then absent ends the same way.

## Duels

Fighting is exceptional by ruling (ED-IN-0337, ED-IN-0340); nothing here makes it common.

#### fight
- **For:** two people coming to blows.
- **Today:** works; one in 4,246 acts. **Own work:** none.
- **Wrong if:** fights become common in peaceful towns.

#### challenge
- **For:** calling someone out; they accept, or refuse at a cost.
- **Today:** 33 of 40 tries by hand issue nothing, so the dice refuse, not the other person. A challenge spoken to someone's face never counts as delivered, so
  refusing costs nothing.
- **Own work:** M. A challenge spoken face to face stands; the roll decides how it lands, and on a failure the room laughs and refusing is free. Having heard it
  in person counts as being served (`queries/world_q.py::served_at`). A second while one is open is refused. An insult is a ground (ruled).
- **Wrong if:** a challenge made in person and left unanswered is never counted as declined.

#### accept
- **For:** taking up a challenge.
- **Today:** a challenge already fought or lapsed can be accepted again (10 of 10 by hand).
- **Own work:** one reading of "still open", used by the prompt (`queries/world_q.py::challenges_heard`) and the row's typed cell. M.
- **Wrong if:** a fought challenge is fought twice.

## Unrest

#### riot
- **For:** an angry crowd turning violent.
- **Today:** works; most tries are lost. A half success damages nothing, which is a recorded choice. **Own work:** none.
- **Wrong if:** fed people with no grievance are offered it.

#### sabotage
- **For:** secretly damaging a building, perhaps being caught.
- **Today:** never offered: almost nobody has heard who holds the place they stand in.
- **Own work:** none beyond change 4. No row: disliking the holder already pays. It waits for people to learn who holds their town (ED-IN-0334 says people know
  others by their standing); no design for that is offered here.
- **Wrong if:** someone who knows and resents the holder is still not offered it.

## Building and work

#### work
- **For:** labour that advances a building.
- **Today:** can be done from anywhere, and is refused on a new building because its condition is zero.
- **Own work:** in the row, replace the minimum-condition check with the `present_at` check that `restore` uses. S, data only.
- **Wrong if:** someone standing at a new harbour cannot work on it, or someone two provinces away can.

#### craft
- **For:** turning materials into goods.
- **Today:** switched off. Switched on, it asks everyone to make grain, which has no recipe.
- **Own work:** L, last, and only when a workshop exists; the first planned one is a smithy not yet built. Offer it on a workshop where the person stands, make what
  that workshop makes, and remove the switch in the same commit, because nothing may ship switched off.
- **Wrong if:** a person at a stocked smithy is not offered it.

#### tend
- **For:** caring for the hurt.
- **Today:** 84 of 86 refusals are because the patient is unfed, which is intended.
- **Own work:** in `loop/effects_combat.py::_eff_tend`, round the last point of healing up. S. People who know the store is empty do not try
  (`04_choice.md` §5). S.
- **Wrong if:** a fed patient one point short of whole cannot be tended.

#### restore
- **For:** repairing a damaged building.
- **Today:** its only prompt is damage heard of that very lap, so it is never chosen. Repair is free, a recorded choice.
- **Own work:** none beyond change 16 (order 1). **Shown to work** in trial.
- **Wrong if:** worn buildings are known and none is mended over four seasons.

#### build
- **For:** spending materials and labour to raise a structure.
- **Today:** works. One planned dwelling is to be paid for from a harbour town with no timber.
- **Own work:** move that plan's paying place in `venues.yaml`. S. It reaches new worlds only. The rest is `work`.
- **Wrong if:** built and then worked on, a building never becomes usable.

#### found
- **For:** setting up a new home or settlement.
- **Today:** works for a hearth, the only size with a price. The new hearth is empty, which gives migrants somewhere to go.
- **Own work:** none. **Wrong if:** nobody is ever offered a new hearth as a home.

## People

#### train
- **For:** practising or teaching.
- **Today:** 82 of 126 refused, mostly for an absent pupil. A teacher without the skill teaches as well as a master.
- **Own work:** the roll reads the teacher's rank in the skill taught (`seam/wrappers/sigma.py::contest_input`). M. An unskilled teacher may still try. Plus change 1.
- **Wrong if:** absent pupils still lead the refusals.

#### move
- **For:** going somewhere and being there.
- **Today:** a trip next door fails about 64% of the time and the traveller turns back; distance and winter weigh nothing.
- **Own work:** a call taken (`00_head.md`): a bad roll costs an extra leg, and only something in the way turns a traveller
  back (`loop/effects_migration.py::_eff_move`). M. Lands with the days-based season, which makes distance cost days. Plus change 16 (order 9), not for anyone
  under an unanswered order.
- **Wrong if:** any of 200 clear one-step trips turns back.

#### migrate
- **For:** leaving one home for good and settling in another.
- **Today:** a quarter of all acts, mostly groups moving with no stated need; 627 of 1,102 refused at a full or closed town.
- **Own work:** none beyond changes 9 and 21. Common people may still petition, work, tend, comply or refuse, and riot (A-56).
- **Wrong if:** fed and housed people migrate, or starving ones do not.

## Goods

#### give
- **For:** handing over something of one's own: a paper or land. Goods are `transfer`.
- **Today:** works. **Own work:** none beyond change 4. It is how an envoy delivers a peace.
- **Wrong if:** a paper given successfully stays with the giver.

#### transfer
- **For:** sending goods from a store of mine to another.
- **Today:** anyone can empty any store from anywhere: 27 of 40 strangers emptied a hearth by hand.
- **Own work:** one typed relation asked of the giving store: you hold it, live there, or govern it through your seat. M. The existing `purview` basis
  alone would refuse a householder their own hearth. Theft is out of scope, so there is no other way in.
- **Wrong if:** a stranger with no seat empties a hearth.

#### exchange
- **For:** a swap both sides agree to.
- **Today:** the other side is never asked, and often never hears. Never succeeds in play.
- **Own work:** L, after `transfer`, whose relation it shares. The holder of the other store (`queries/world_q.py::governing_hold`) is the person to win
  over, by the roll and the fairness of the price; an unheld store refuses. Offer only goods they have heard that store holds.
- **Wrong if:** two stores neither of which is the actor's still swap (14 of 40 today).

#### requisition
- **For:** an authority taking goods under its power for official use.
- **Today:** 160 of 186 refused for want of a council's vote. A half success on the usual amount, one, takes nothing.
- **Own work:** the amount is the taking store's known shortfall, as `transfer` works out its own. S. Plus changes 5 and 8. The council's
  licence stays (ED-WR-0025). **Consequence:** levies nearly vanish until councils meet and grant them.
- **Wrong if:** a licensed half success takes nothing, or a levy is still tried without the vote.

## Not verified

- Untrained people fail routine acts about 60% of the time. That colours tending, mending and travel. The scale was set for contests (H-424) and moves every verb,
  so no number is proposed.
- The army and siege changes are read from the code. The march and store figures come from PR #770 and were not repeated.
- Whether a garrison was among the mended buildings, which the siege condition needs, was not checked.
