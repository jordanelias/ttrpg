# Force, land and goods (29 verbs)

## Status: PROPOSED. Merging this ratifies nothing; every item is held back. No game code changes.

Read with `01_shared_and_index.md`, which settles where the parts overlap, and `02_choice.md`, which owns every choice-side change.

Paths in "change" lines are under `engine/season/` unless they start with `modules/`. "Natural play" is the 3 seeds x 4 seasons of the verb premise check (PR #770, `engine/season/verb_premise_check*.md`).

**Small runs for this part** (rows patched in memory, scripts not committed; one run per cell, so they show that something happens, not how often):

- **R1, the armies as shipped.** At the world's making the game rolls dice on every order that raises an army. Of 12 armies (4 factions, seeds 0-2) only 6 exist, each holding 7,000 to 23,000 unassigned men; three of the six have nobody in any unit. With the dice off, all 12 exist and nobody is unassigned, but the levies stand in single units of 21,100, 38,000 and 43,300 men. The battle module refuses any unit over 10,000 (`preset2.py`).
- **R2, two occasion rows added as data** (army orders; mending a worn building), 2 seasons, seeds 0 and 1 (`occ.py`):

| acts attempted | seed 0 without / with | seed 1 without / with |
|---|---|---|
| recruit (nearly all at the world's making) | 37 / 39 | 19 / 20 |
| form a unit | 4 / 5 | 1 / 2 |
| assign | 37 / 39 | 19 / 20 |
| discharge | 0 / 0 | 0 / 2 |
| order a unit | 0 / 1 (refused) | 0 / 0 |
| restore | 0 / 6 (1 mended) | 0 / 14 (5 mended) |

So naming the occasion gets these verbs chosen with no new score code. It is clear for `restore`; most army tries here were at the world's making, and `order_unit` had one, refused. `02_choice.md` §2.1 reports a separate trial, so its figures differ.

---

## 1. Raising and ordering an army

The links: recruit -> pool -> form a unit -> assign -> order -> march reads the units. The links connect in code. What breaks them is the starting state (R1), a missing occasion, and no limit on unit size.

**One design for the six army verbs.** *Belongs to:* mass battle: "a NEW ARMY / ORDER-OF-BATTLE RECORD" (ED-IN-0306, ruled). **Fits**, all six. *Shared changes:*

- **(a) Occasion, S, data only.** `rosters.yaml: occasion_answers`, new row `record: {answered_by: [recruit, form_unit, assign_troops, disband_unit, discharge_troops, order_unit]}`. The term `record` is already stamped with the army paper a commander holds, and the six already form only when the army has that thing to do (`army_asks`). R2 is this row. **On trial** (`02_choice.md` §2.9): if refusals pass a third of tries, pin only what the commander's own paper shows is needed.
- **(b) Starting armies, S-M.** `harness/army_presets.py::install` folds its orders with the dice off, using `harness/flat_fold.py::flat_fold_fixtures`, as `harness/field_scene.py` already does. World-making is a premise, not an attempt.
- **(c) Peace strength, M.** `modules/mass_battle/troop_types/presets.py::plan` raises to the full cap, while the record it fills says "peace" (a quarter, `armyrecord.py: FOOTING_SHARE`). Multiply by that share. A war then gives commanders something to recruit.
- **(d) Unit size, M.** `modules/mass_battle/armyrecord.py::_organise` (and `presets.plan`) splits a kind's men into as many units as `config.MAX_TROOPS_PER_UNIT` requires. This is the rule `massbattle.py::_cut` already applies to unorganised sides. (b) must not ship without (d).

*Known for all six:* ED-IN-0306, ED-IN-0515 (rows kept; missing feed), H-943, H-1283 (starting armies).

#### recruit
- **Meant to:** raise men from a population into the commander's army.
- **Belongs to:** as above; **fits**.
- **Gap:** never chosen in 12 seasons. An impossible order (zero, a huge number, an unknown kind) reads "the men shirked" half the time. No town loses hands: the men are only counted as claimed against it.
- **Proposed behaviour:** the commander, through a seat that may dispatch, raises men up to what the towns and training places allow. A poor result brings some; a failure brings none. Impossible orders are refused at once.
- **Change:** change data (a), plus (b), (c); shared cause 1 for impossible orders.
- **Should be chosen by:** a commander whose army is under strength, chiefly at war. Not one at full peace strength.
- **Proved wrong by:** put a faction at war in a built realm for one season; no `army.recruited` after the world's making.
- **Known:** ED-IN-0306 (5) population and training sites bound recruits. Whether men under arms should stop labouring belongs to the deferred settlement economy.

#### form_unit
- **Meant to:** organise men into a new named unit.
- **Belongs to:** as above; **fits**.
- **Gap:** none in what it does. Never chosen.
- **Proposed behaviour:** as now. When one kind has more men than a unit can hold, the commander opens another.
- **Change:** change data (a); (d) in `_organise`'s `form` branch.
- **Should be chosen by:** a commander with trained men and no unit with room for them.
- **Proved wrong by:** an army with 25,000 unassigned levy ends with fewer than three levy units after repeated successes.
- **Known:** as above.

#### assign_troops
- **Meant to:** put waiting men into a unit.
- **Belongs to:** as above; **fits**.
- **Gap:** pours every waiting man into the weakest unit with no ceiling. The army then cannot fight a defended town: the battle is refused for size.
- **Proposed behaviour:** fill units up to the ceiling; the rest wait for another unit.
- **Change:** (a), (b), (d) in `_organise`'s `assign` branch.
- **Should be chosen by:** a commander with men waiting.
- **Proved wrong by:** any unit over 10,000 in the shipped realm, or a `march.refused` for size.
- **Known:** as above.

#### disband_unit
- **Meant to:** end a unit and return its men.
- **Belongs to:** as above; **fits**.
- **Gap:** none. No occasion arose in R2 (no unit was under strength).
- **Proposed behaviour:** **leave as is.**
- **Change:** (a) only.
- **Should be chosen by:** a commander with a unit too weak to stand.
- **Proved wrong by:** a unit of fewer than 80 men whose commander is never offered it.
- **Known:** as above.

#### discharge_troops
- **Meant to:** send soldiers home.
- **Belongs to:** as above; **fits**.
- **Gap:** when an order names a number, a partial success still sends all of them home; the unnamed form scales correctly.
- **Proposed behaviour:** a partial success sends home part, whoever gave the order.
- **Change:** (a); edit the owner, `loop/effects_army.py::_eff_discharge_troops`: scale the named count as `recruit` does. S.
- **Should be chosen by:** a commander over peace strength once a war ends.
- **Proved wrong by:** a named discharge of 100 at Partial leaves the pool 100 lower.
- **Known:** as above.

#### order_unit
- **Meant to:** give a unit its orders for battle.
- **Belongs to:** as above; **fits**.
- **Gap:** all 24 game-formed trials failed (16 refused, 8 lost), and R2's one was refused. The chooser's order names no orders and takes the doctrine's. At a partial success only the unit's role and posture are applied; if the doctrine only wanted a different standing order or post, nothing is left and it refuses.
- **Proposed behaviour:** a partial success carries out part of whatever was ordered. It is refused only when there is nothing to change.
- **Change:** (a); edit `loop/effects_army.py::_apply`'s Partial branch for `order`: keep the first field that differs, whichever it is. S-M.
- **Should be chosen by:** a commander whose units stand off their doctrine, or whose army is on peace footing in a war.
- **Proved wrong by:** a doctrine step that differs only in standing orders still gives `order_unit.refused` at Partial.
- **Known:** H-943 (most commanders' battle choices unreached). "War footing with no war" is accepted by hand; harmless, leave.

---

## 2. Marching, siege, taking and ending places

The links: march -> arrival or siege -> surrender, or seize -> hold, or raze. Breaks, in order: (1) one person with no troops can march and take a town; (2) no siege can start, so surrender can never succeed; (3) a razed town's people are left nowhere and hear nothing.

#### march
- **Meant to:** lead a force to a place and fight for it if defended.
- **Belongs to:** mass battle: "`resolve_field`, the one battle path the season reaches" (`massbattle.py:1`). **Fits if changed.**
- **Gap:** a seat-holder alone may march. When the commander fields an army, his other people present are not counted, so with the half-empty armies of R1 an army can make a march weaker. Siege is switched out of the roster.
- **Proposed behaviour:** a march needs a force: an organised unit, or people of the seat besides the marcher. Otherwise it is refused, visibly. Whether to storm or besiege is the commander's choice.
- **Change:** edit the owner, `loop/sides.py::sides_of`: return no claimants when the only one is the actor and their army has no fit unit; the existing empty-side refusal then answers `march.refused`. Narrow the offer the same way in `queries/world_q.py::fields_in_reach`. S-M. Army weakness: 1(b), (d). Siege: see surrender.
- **Should be chosen by:** a commander at war, or with unheld land in reach, who has men. Not a lone officer.
- **Proved wrong by:** a seat-holder with no army and nobody beside them gets `march.declared`.
- **Known:** H-1641, H-149; ED-IN-0317 (no war-cause gate: none proposed). Two march limits I leave alone: arrival within the act, and no supply cost when unopposed (ED-MB-0103, open).

#### surrender
- **Meant to:** yield a besieged place on terms and end the fighting there.
- **Belongs to:** mass battle/war; the prize list calls it "a holding". **Fits if changed.**
- **Gap:** needs a siege this season; sieges cannot start. It is offered on places under no threat. People and armies yield by other routes (a duel yields; a side concedes a field).
- **Proposed behaviour:** a commander may besiege; the walls wear by part each time, not all at once. The place's own faction hears, and whoever holds its seat may yield to the besieger. Outside a siege it is not offered.
- **Change:** four steps. (i) `rosters.yaml: march_postures` add `besiege`, after its own written condition is met: `restore` must have mended a garrison in natural play (seeds 0-2). R2 shows mending now happens, but I did not check that any was a garrison [UNVERIFIED]. (ii) `loop/effects_combat.py::_siege`: take a fixed share of the wall's condition, as `tend_share` does for a body; today one besieger flattens it. (iii) `verb_table.yaml: surrender.referent_class` from `Rung` to the existing `Front` (places the holder has heard are marched on), and an `occasion_answers` row `front: {answered_by: [surrender, marshal]}`. (iv) `queries/world_q.py::siege_pressed_by`: also read last season, so a siege in the last lap can be answered. L in all. That the besieged holder hears of the march in time is [UNVERIFIED].
- **Should be chosen by:** a holder besieged and outmatched. Not one with a relieving army.
- **Proved wrong by:** a hand-built siege of a held town, next lap: the holder is not offered `surrender`, or it is refused.
- **Known:** ED-FA-0058 (peace offers; the route belongs to the covenant family). Surrender stays the local act; peace ends the war.

#### seize_place
- **Meant to:** take control of a place my force stands in.
- **Belongs to:** war and factions: "a faction's act is a person's act `via` a seat" (`requirements.yaml:96-98`). **Fits if changed.**
- **Gap:** heads are counted, so a cohort of thousands counts the same as one person, and one unarmed person takes an undefended town. "Resisted" at a partial success is right; only the report's label called it done.
- **Proposed behaviour:** the side with more people under it, not more names, holds the town. A won field still settles it.
- **Change:** edit `queries/world_q.py::occupying_faction`: compare summed `Person.weight` in place of `len(...)` on both sides. S. The lone-taker case is mostly closed by `march` above.
- **Should be chosen by:** an officer whose force stands in another's town, or in unheld land.
- **Proved wrong by:** three named persons still outvote one cohort of weight 4.
- **Known:** H-1642; title does not move on a won field (R-6, A-66), kept; H-166.

#### raze
- **Meant to:** destroy a town my army stands in.
- **Belongs to:** settlements/war; the only stated line is "Settlements are where people live" (intent only). **Fits if changed.**
- **Gap:** the town's people end up in no place at all, and only the razer learns of it. Razing a town one does not occupy reads as "resisted".
- **Proposed behaviour:** survivors are put in the land around the town, homeless but somewhere, and know what was done and by whom. They then have a reason to migrate.
- **Change:** edit `loop/effects_founding.py::_eff_raze`: before closing the edges, re-open each resident's and prisoner's location at the parent place; give the event that parent as its place, so those standing there witness it. L (effect, event place, custody).
- **Should be chosen by:** rarely: a commander occupying the town of someone they hate or cannot hold. **Add no occasion row:** standing in a town is not a reason to burn it.
- **Proved wrong by:** after a razing any living person has no location, or no survivor holds a claim of it.
- **Known:** H-228, H-231; plan v16 lists H-228's re-housing as closed, but the code I read does not do it. The coordinator should reconcile this.

#### marshal
- **Meant to (ordinary word):** gather and ready a force. **What it does:** sets when a line should fall back.
- **Belongs to:** mass battle: tactics belong to the army record (ED-IN-0306). **Fits if changed.**
- **Gap:** never formed. The attacker's order is looked up under the place marched *from*, but offered on the place marched *on*. It is dropped whenever either side fields an army. A later report of the same march that names nobody erases the earlier one.
- **Proposed behaviour:** "set the battle orders for this front": the force that fights there falls back at the strength named, unless a unit has its own order.
- **Change:** keep the verb and its meaning; the player-facing description says "battle orders", not "gather". Edit `seam/wrappers/mass_battle.py::field_input` to read the attacker's order about the target too; `modules/mass_battle/massbattle.py::_oob_unit` to take `retreat_at` for units with none of their own; `queries/world_q.py::fronts_known` to keep the newest claim *that names a marcher*. Occasion: the `front` row above. L.
- **Should be chosen by:** an officer who has heard their land or their side's march is about to be fought over.
- **Proved wrong by:** same battle and draws, retreat order set high and then absent, both sides with armies: identical results.
- **Known:** H-361; the 92-verb design also makes it an order of battle (proposed). Kept as battle orders (`00_head.md`).

---

## 3. Duels

The links: grievance -> challenge -> heard -> accept -> fight, or decline. Breaks: a lost roll means no challenge exists, and one spoken to a person's face never counts as delivered, so refusing has no consequence.

#### fight
- **Meant to:** two people come to blows; one is hurt, yields or dies.
- **Belongs to:** personal combat: "the personal-combat engine" (`fight.py:3`). **Fits.**
- **Gap:** none in the fight. Most bystanders in the room do not learn of a killing: it is on the covert list, as a trail to investigate.
- **Proposed behaviour:** **leave as is.** One fight in 4,246 acts agrees with the rulings that fighting is exceptional.
- **Change:** none here. Who sees a killing belongs to the information family (`rosters.yaml: covert_kinds`).
- **Should be chosen by:** almost nobody outside war, crime or a duel.
- **Proved wrong by:** fights becoming common in peacetime towns.
- **Known:** ED-IN-0337, ED-IN-0340, ED-IN-0261, ED-IN-0288; H-1250. "Flee" is already planned (S-R04.c5.02, .03).

#### challenge
- **Meant to:** call someone out; they accept, or refuse at a cost.
- **Belongs to:** personal combat's way in, rolled as a standing. **Fits if changed.**
- **Gap:** 33 of 40 trials issue nothing, so dice, not the other person, refuse. Issued face to face, it is not "served": only handing over the paper counts, so it never reads as declined. A second live challenge to the same person is possible.
- **Proposed behaviour:** once spoken to someone's face the challenge stands. The roll decides how it lands: at failure the room laughs and the refusal costs nothing. Unanswered in the set time, it is a witnessed refusal.
- **Change:** `verb_table.yaml: challenge` Failure band: `writes: [Record.exists]`, emitting `challenge.issued` with `challenge.failed`; `loop/effects_information.py::_eff_challenge` to mint at that band, marked as laughed off so its lapse is not read as shame. `queries/world_q.py::served_at`: a firsthand `challenge.issued` claim serves. A repeat while one is open is refused there. M.
- **Should be chosen by:** someone wronged or insulted by a person beside them. Not over trifles.
- **Proved wrong by:** challenge in person, no answer, wait out the window: no `challenge.declined`.
- **Known:** 2026-12-16 ruling (insult is a ground); H-1250, H-1481. "He laughed it off" at failure is the builder's documented reading (B28.06), not a ruling I found.

#### accept
- **Meant to:** take up a challenge and fight it.
- **Belongs to:** personal combat. **Fits.** Other offers have their own verbs; it need not accept everything.
- **Gap:** a challenge already fought, or already lapsed, can be accepted again. The offer hides fought ones but not lapsed ones; the act itself checks neither.
- **Proposed behaviour:** only an open challenge can be accepted; otherwise it is refused, visibly.
- **Change:** edit `queries/world_q.py`: one "open challenge" reading (not `is_spent`, not declined), used by `challenges_heard` and by a new relation in `verb_table.yaml: accept.requires_typed`. M.
- **Should be chosen by:** the one challenged, by pride, grievance and odds.
- **Proved wrong by:** a second accept of a fought challenge fights again (10 of 10 today).
- **Known:** H-240, H-1324, H-1481.

---

## 4. Disorder

#### riot
- **Meant to:** an angry crowd turns violent in a place.
- **Belongs to:** strife: "Every kind of strife … must be able to occur in the season loop, none of it triggered" (ratified). **Fits.**
- **Gap:** none that is not a recorded choice. A half success damages nothing, though it counts as unrest; a hand-built act may name a foreign place (both written on the row, B38.84). 46 of 50 were lost, which is the untrained-roll cause below.
- **Proposed behaviour:** **leave as is.**
- **Change:** none. If a half success should damage something, that is a change to the row's recorded cells.
- **Should be chosen by:** hungry cohorts, and people whose petitions went unanswered.
- **Proved wrong by:** a fed person offered it.
- **Known:** H-1150 (walls), H-1157, H-1160, B38.84; not in the 92-verb design.

#### sabotage
- **Meant to:** secretly damage a facility; perhaps be caught.
- **Belongs to:** strife (as above). **Fits.**
- **Gap:** never offered: it needs a grudge against whoever holds the place one stands in, and almost nobody has heard who that is. Breaking an already ruined building reads as an ordinary failure (shared cause 1).
- **Proposed behaviour:** **leave as is.** Its feed is missing, not its act.
- **Change:** none here; upstream need 1.
- **Should be chosen by:** someone with a grudge against the holder, standing at the holder's works.
- **Proved wrong by:** a resident who knows and resents the holder is not offered it.
- **Known:** H-554; H-1158 (a told deed names its doer, so a covert act stops being covert; ruling open).

---

## 5. Labour and building

The links: works paper -> build or found (materials spent) -> an unfinished building -> work -> a usable building -> wear -> restore. Breaks: a new building starts at zero, and `work` refuses anything under a minimum, so most can never be finished; some works papers draw on a town with no timber; worn buildings had no occasion.

#### work
- **Meant to:** labour that advances something.
- **Belongs to:** settlements: "labour makes food, food short makes bodies and order fall" (proposed). **Fits if changed.**
- **Gap:** refused on a new harbour, seam or church (condition 0). Done from anywhere. Ordinary field labour is not this act: food comes from hands present in a place.
- **Proposed behaviour:** anyone standing at a building under construction may advance it. The patron who is elsewhere cannot; people there who have heard of the works can.
- **Change:** `verb_table.yaml: work.requires_typed`: replace the `floor` conjunct with `restore`'s `present_at` on `site`. The floor protects nothing here, because the effect only raises a building a works names. No occasion change yet: `work` already has an occasion worth more than the `fabric` row would give it, so it stays out of that row until run (`02_choice.md` §2.9). S, data only.
- **Should be chosen by:** people where the works stands. Not a king two provinces away.
- **Proved wrong by:** build a harbour, then have someone present work it: `work.unavailable`.
- **Known:** H-165, H-1348, ED-IN-0297. Ordinary labour as an act waits for the deferred settlement economy; the act name is narrower than the word until then.

#### craft
- **Meant to:** turn materials into goods.
- **Belongs to:** economy/craft: no premise stated anywhere for it as a subsystem; nearest is the settlements line above. **Fits if changed.**
- **Gap:** switched off (`withheld_verbs`), against "nothing ships off". Switched on, it asks everyone to make grain, which has no recipe: 52, 39 and 45 refusals, no goods (H-1355).
- **Proposed behaviour:** a person at a mint or smithy that has the inputs makes what that workshop makes. Goods go to the town's store, as all goods do.
- **Change:** *build*, small. Changing data fails: no class says "a workshop where I stand", and the kind comes from one fixture. (i) `queries/world_q.py::questions_for`: stamp the sites where they stand (`sites_here`) whose kind is a `RECIPES` workshop; `craft` takes that class. (ii) `decision/options.py`: `kind` from that workshop's recipe. (iii) an occasion row. (iv) delete `craft` from `data/fixtures.py: withheld_verbs`, in the same commit. L.
- **Should be chosen by:** people at a workshop with materials. In the shipped realm nobody, until the planned smithy at Schmiedhof is built (H-1671).
- **Proved wrong by:** a smithy with ore and timber and a person present: no `goods.made` offered.
- **Known:** H-156, H-561, H-1355, H-1671.

#### tend
- **Meant to:** care for the hurt so they mend.
- **Belongs to:** persons: "life/legacy … what a person chooses, at what cost" (proposed). **Fits.**
- **Gap:** works. 86 of 126 natural attempts are refused, 84 of them because the patient is unfed.
- **Proposed behaviour:** as now: hunger blocking recovery is intended. People who know the store is short do not try (`02_choice.md` §3). Any real wound in a fed person can be tended by at least one point.
- **Change:** edit `loop/effects_combat.py::_eff_tend`: round the headroom share up, not down (S; it touches at most 2 of the 86). The larger remedy is the choice-side decline.
- **Should be chosen by:** someone beside a wounded person they care for.
- **Proved wrong by:** a fed patient one point below whole: `tend.refused`.
- **Known:** H-304, H-1461; nobody in the realm has the healing skill.

#### restore
- **Meant to:** repair a damaged building.
- **Belongs to:** settlements (as `work`). **Fits.**
- **Gap:** never chosen: its only occasion is damage heard of that very lap. Repairs cost no materials.
- **Proposed behaviour:** as now, chosen by people who know a building beside them is worn.
- **Change:** `rosters.yaml: occasion_answers`, new row `fabric: {answered_by: [restore]}` (the term is already stamped). S, data only. **R2 ran it for restore: 6 and 14 attempts, 1 and 5 mended.**
- **Should be chosen by:** residents by the damage, and the holder's people after a siege.
- **Proved wrong by:** a four-season run with worn buildings known and no `site.restored`.
- **Known:** H-166 (repair is free: leave), H-1348; it unlocks `besiege`.

#### build
- **Meant to:** spend materials and labour to raise a structure.
- **Belongs to:** settlements. **Fits.**
- **Gap:** smaller than the card says. A partial success honestly reports `build.failed` (materials spent, nothing up); only the report called it done. Holding the works paper is the right to build, and ordering work from afar is ordinary. Real gaps: a works kept where there is no timber, and `work` unable to finish the result.
- **Proposed behaviour:** **leave the act as is.**
- **Change:** data: move the dwelling works' paying place to one that holds timber (`venues.yaml: planned_works`; it is S-001, a harbour). S. And `work` above.
- **Should be chosen by:** whoever holds an unbuilt works that can be paid for.
- **Proved wrong by:** build then work, by hand: the building never becomes usable.
- **Known:** H-1348, H-1671, H-1481.

#### found
- **Meant to:** set up a new home or settlement.
- **Belongs to:** settlements. **Fits**, for hearths.
- **Gap:** only a hearth has a price, so nothing larger can be founded. The new hearth is empty; the founder holds it but lives elsewhere.
- **Proposed behaviour:** **leave as is.** An empty hearth is a place to migrate to, which the migrate change gives a reason for.
- **Change:** none. A larger founding is one price row in `works_cost`; add it only when a works plans one.
- **Should be chosen by:** the holder of a hearth works.
- **Proved wrong by:** nobody who has heard of a new hearth is ever offered it as a home.
- **Known:** H-163, H-168, H-1672.

#### train
- **Meant to:** practise or teach, so a skill improves.
- **Belongs to:** characters: "character creation/development" (ruled scale). **Fits if changed.**
- **Gap:** 82 of 126 refused, because the pupil is not there (H-1341). A teacher without the skill teaches it as well as a master.
- **Proposed behaviour:** offered only with someone beside you, or yourself. A teacher who has the skill does better; one who lacks it may still try.
- **Change:** no new stamp: the rule that acts done face to face are offered only on people believed present covers it (`02_choice.md` §2.2). Separately, the roll reads the teacher's rank in the skill taught, not a fixed column (`seam/wrappers/sigma.py::contest_input`, through `vocation_sourced`). M.
- **Should be chosen by:** people with ambitions a skill would serve; masters with pupils.
- **Proved wrong by:** `train.refused` for an absent pupil still leads the count.
- **Known:** H-1341, H-346. "Skill never gates an act" (03 §A.2) rules out refusing an unskilled teacher.

---

## 6. Travel

#### move
- **Meant to:** go somewhere and be there.
- **Belongs to:** world/travel: "expedition play … what a person chooses, at what cost" (proposed). **Fits if changed.**
- **Gap:** a trip next door fails about 64% of the time and the traveller turns back (H-1343), though distance and winter weigh nothing.
- **Proposed behaviour:** an unopposed journey arrives. The roll decides how long it takes: a bad roll costs an extra leg. Being turned back needs something in the way.
- **Change:** `loop/effects_migration.py::_eff_move`: at Failure with no obstacle beyond the act's own difficulty, arrive with the most legs in `_LEGS_AT`; turn back otherwise. `verb_table.yaml: move` Failure band gains the two location writes. L (`migrate` shares the body). Occasion: `home_away: {answered_by: [move]}`, but not for someone under an unanswered order, and at a smaller worth than other occasions (`02_choice.md` §2.9; not run). Whether a trip may fail is a decision in `00_head.md`.
- **Should be chosen by:** someone with business elsewhere, or away from home.
- **Proved wrong by:** 200 one-hop trips with no obstacle: any turned back.
- **Known:** H-1343, H-1347; H-1346 (do not make every known place an occasion).

#### migrate
- **Meant to:** leave one home for good and settle in another.
- **Belongs to:** world/settlements: "must be able to build hearths and accept people who move settlements" (RR-2, quoted at `_eff_migrate`). **Fits if changed.**
- **Gap:** the most chosen act in the game (1,102 of 4,246), by cohorts drifting with no reason; 627 refused for a full or guarded town.
- **Proposed behaviour:** people migrate when something pushes them: hunger where they live, a razed home, no home at all. They go to a place they do not believe is hungry.
- **Change:** `queries/world_q.py`: one new term, `uprooted`: the places `settlements_named` gives, less those the person believes short, stamped only when `short_here` holds or they have no live home. Add its name to `OCCASION_TERMS`; `occasion_answers: uprooted: {answered_by: [migrate], narrows: true}`, so it forms only then. M.
- **Should be chosen by:** the hungry, the displaced. Not the fed and housed.
- **Proved wrong by:** in a fed town, any `migrate`; in a starving one, none.
- **Known:** H-168 (4), H-1360; H-1346's measured fault was going *to* hunger, which this excludes.
- **Watch:** the freed attention goes to other acts, so every count in the game will shift.

---

## 7. Goods

The links: stores -> requisition (up), transfer (down), exchange (across). Break: nobody is asked whose stores they are.

#### give
- **Meant to:** hand over something of one's own.
- **Belongs to:** social contest, "a standing". **Fits.**
- **Gap:** covers papers and land, not goods; goods are `transfer`. Giving an office reads as the receiver declining, though it was never possible (shared cause 1).
- **Proposed behaviour:** **leave as is.**
- **Change:** none.
- **Should be chosen by:** someone with a paper or place another needs or has earned.
- **Proved wrong by:** a held paper given at Success stays with the giver.
- **Known:** H-229, H-84.

#### transfer
- **Meant to:** send goods from a store of mine to another.
- **Belongs to:** settlements/economy (as `craft`: no premise of its own). **Fits if changed.**
- **Gap:** anyone can empty any store from anywhere; that is theft without a name, and theft is out of scope.
- **Proposed behaviour:** you may send only from a store you hold, live in, or govern through the seat used. Otherwise refused. Both ends hear.
- **Change:** a new named basis (hold, home, or the seat's purview) beside `purview_or_occupation` in `data/requires.py` and `queries/world_q.py::WorldReader`, asked of `from` in the `transfer` and `exchange` rows. L. *Editing data alone fails:* the existing `purview` basis would refuse a householder their own hearth.
- **Should be chosen by:** a governor whose town is short; a debtor paying dues.
- **Proved wrong by:** a stranger with no seat empties a hearth (27 of 40 today).
- **Known:** H-1359 (relief adds little while towns draw from above anyway), ED-SE-0066, H-160.

#### exchange
- **Meant to:** a swap both sides agree to.
- **Belongs to:** economy: no premise stated. **Fits if changed.**
- **Gap:** the other side is never asked and often never hears. Never succeeds in play (H-1249).
- **Proposed behaviour:** you offer from your own store; whoever holds the other store is the one you must win over, by the roll and the fairness of the price, and they hear of it either way.
- **Change:** `from` as `transfer`. The other side: `verb_table.yaml: exchange` gains a `counterparty` derived as the holder of `to` (`queries/world_q.py::governing_hold`); an unheld store refuses. Offer only a kind they have heard the market holds. L. Do this after `transfer`.
- **Should be chosen by:** a holder short of one good and long in another.
- **Proved wrong by:** a swap between two stores neither of which is the actor's still completes (14 of 40 today).
- **Known:** H-1249, H-1422. Why 45 of 48 natural trials were refused: not separated [UNVERIFIED].

#### requisition
- **Meant to:** an authority takes goods under its power for official use.
- **Belongs to:** governance: "a faction's act is a person's act `via` a seat"; "A decree that makes an act available is that licence" (J-1, quoted in ED-WR-0025). **Fits.**
- **Gap:** chosen 186 times, 160 refused for want of the council's licence. A partial success on the usual amount, 1, takes nothing.
- **Proposed behaviour:** the licence stays. An officer without one is not offered the taking and seeks it from the council. One with it takes a real amount.
- **Change:** edit `queries/world_q.py::larders_to_requisition`: drop larders where the officer's own hand holds no needed resolution (`consented`, which reads their own papers). **This lands only with the trap fix in `02_choice.md` §2.2:** today an officer learns that a council must vote by being refused. `loop/effects_governance.py::_eff_requisition`: `_scaled(..., ceil=True)`. Amount: the requisitioning store's known shortfall, as `transfer` already derives its amount. M.
- **Should be chosen by:** a licensed officer whose treasury is short.
- **Proved wrong by:** `requisition.unlicensed` in computed play; or a licensed Partial that takes 0.
- **Known:** ED-WR-0025 (1): licence stays; H-428, H-563, H-1251. **Consequence:** takings nearly vanish until councils grant licences (upstream need 2).

---

## Shared causes

1. **Impossible acts look like bad luck.** `loop/resolve.py`, the fold: on a lost roll it emits "failed" before the effect can say "that was never possible". Touches the six army verbs, raze, sabotage, craft, restore, exchange, requisition, give. Settled once for all parts in `01_shared_and_index.md` (S3).
2. **A stamped situation with no occasion row**, and
3. **offers made where the act must fail**: both are owned by `02_choice.md`.
4. **Untrained people fail routine acts about 60-64% of the time.** `data/fixtures.py: difficulty_ob` and `pool_default`. It colours tending, mending, army orders and travel. I propose no number: the scale was calibrated for contests (H-424), and changing it moves every verb.
5. **Heads counted, not people** in `occupying_faction`.

## Upstream needs

1. **Residents should know who holds the place they live in** (information family). Feeds sabotage, and grievance against holders.
2. **Councils must grant licences** (court and governance families). Feeds requisition.
3. **Wars must be declared and end** (faction and covenant families). Feeds recruit, war footing, discharge, surrender.
4. **Workshops must exist.** Feeds craft; the first waits on `build` at Schmiedhof.
5. **Custody stops only travel and marching** (H-293): a prisoner may still command an army. Belongs with the custody verbs; one rule for all, not one per verb.

## Not verified

Small runs only, one per cell (R1, R2 above). Every other change is a reading of the code; no test suite was run. Each bracketed [UNVERIFIED] above stands.
