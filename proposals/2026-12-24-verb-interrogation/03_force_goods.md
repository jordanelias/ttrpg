# Force, land and goods: 29 verbs interrogated for time, action cost and wiring

## Status: PROPOSED. Reference only; merging ratifies nothing. Verb-by-verb pass: army, war, duels, work, people and goods. `00_head.md` overrides it where they differ (its §7).

Read-only pass over `/home/user/ttrpg` (game code as `main`). Nothing in the repository was changed. Paths are under
`engine/season/` unless they start with `modules/` or `architecture/`. "#772" is `in/vd_07_force_land_goods.md` and
`in/vd_02_changes.md`. "The days model" is `in/time_part9.md` §2 (ruled R23 as the one to design around; nothing built).

## What is true of every verb here today (checked once, cited in the entries)

- **There is one price and it is not in days.** `state/carriers.py:743` `Scene.cost` is the single owner: a scene costs
  1 (`PLAIN_COST`), or `extended_scene_cost` when it fills more than one slot, plus a journey's leg points beyond the
  first. No verb row carries a time class, a day count, or a "who else spends days" cell. Every entry below therefore
  says "cost today: one scene of five" unless stated otherwise, and the **Time** line is the design to write, not a
  fact in code.
- **The free-order list is empty.** `rosters.yaml:1887` `management_orders: orders: []`; `Scene.cost` returns 0 only
  for a scene whose every act is in that list (`state/carriers.py:750-752`). So no army order is free today.

- **No act has an executor other than its actor.** `Act.actor` rolls, is relocated and is written on. The one order
  carrier in the code is `dispatch` → `comply` (`loop/effects_governance.py:47`, `loop/effects_migration.py:131`), and
  it carries a destination only. So "an order: the person it reaches spends their own days" is not expressible for any
  verb here today.
- **What makes anyone choose a verb** is `decision/choose.py:551` `score_terms` over candidates
  `decision/options.py:110` `opening_set` forms from the classes `queries/world_q.py:8521` `questions_for` stamps, plus
  a prompt row in `rosters.yaml:5678` `occasion_answers` where one exists. Of the 29, nine have a prompt row (`restore`
  5681, `transfer` 5688 and 5707, `accept` 5696, `found`/`build`/`work` 5698, `requisition` 5700, `march` 5733,
  `seize_place` 5736); the other twenty are chosen only on liking, pursuit and fit.

## One season run for this pass (seed 0, 100 people, the repository's own instrument)

`python -m engine.season.harness.aperture 1 0`; its control line read `content_hash EQUAL`, 259 acts in the season.
Output kept at `/tmp/claude-0/s/243666122169/scratchpad/verbs/aperture_s1_seed0.txt`. One seed, one season: it shows
that something happens or does not, never how often. "formed" = people offered the verb at least once; "tried" = acts.

| verb | formed by | tried | done | refused | note |
|---|---|---|---|---|---|
| recruit | 2 | 0 in play | | | 37 at world build: 17 raised, 20 `levy.shirked` |
| assign_troops | 2 | 0 in play | | | 37 at world build: 4 done, 12 refused, 21 `assign.balked` |
| form_unit | 2 | 0 in play | | | 4 at world build: 3 done |
| disband_unit, discharge_troops, order_unit | 2 each | 0 | | | |
| march | 4 | 10 | 10 | 0 | 5 unopposed, 3 won, 2 lost |
| seize_place | 14 | 1 | 1 | 0 | |
| surrender | 12 | 0 | | | |
| raze | 10 | 0 | | | |
| marshal, accept, riot, sabotage, craft | 0 | 0 | | | never offered |
| fight | 1 | 1 | 0 | 1 | refused at the `write` or `sequence` clause |
| challenge | 11 | 0 | | | |
| work | 2 | 2 | 0 | 1 | 1 refused at `write` (not at the floor), 1 lost roll |
| build | 3 | 3 | 2 | 1 | |
| found | 2 | 2 | 2 | 0 | |
| tend | 5 | 2 | 0 | 0 | both `tend.failed` |
| restore | 8 | 0 | | | |
| train | 44 | 7 | 2 | 5 | 5 refused: pupil not there |
| move | 42 | 1 | 1 | 0 | |
| migrate | 87 | 136 | 51 | 85 | 48 no room, 37 not admitted; 35 `travel.turned_back` |
| give | 6 | 2 | 0 | 2 | both a lost roll reported as `give.refused` |
| transfer | 9 | 0 | | | |
| exchange | 27 | 0 | | | |
| requisition | 9 | 14 | 0 | 14 | all `requisition.unlicensed` |

The 78 army acts in the act store belong to no act of the season's driver (the instrument prints them `no-act`): they
are the world builder's, folded through the dice (`harness/army_presets.py:66-90`, `_fold` at `:39`).

---

## The army

All six share one row shape: `referent_class: Record.army`, typed cell "an army record the actor holds", effect
`loop/effects_army.py::_apply` (`:62`) calling the army module by composition row (`world_q.ARMY`), one write
`Record.subject_matter`, a task draw on `command` at `routine`. They are offered through
`queries/world_q.py:6065` `records_held_for_holding_rows`, and `rosters.yaml:3966` `army_asks` drops the verb the
commander's own paper says has nothing to do. None has a prompt row.

### recruit
- **Means:** call up men from the common people into the army.
- **Time:** ORDER, fixed by the verb: Jordan named "raise army" as an order that costs no scene (A-104, quoted at
  `rosters.yaml:1889`). No days and no count for whoever gives it; rider's pace to where the cohort lives. The muster
  is LONG WORK for those called up (start 10 days) and the men become usable when it ends, which may be later the same
  season. The model does not say who the named person carrying it out is when the lord holds the army paper himself
  (today's shape); by 04 Part D row 52 every act must be a person's own choice, so the answer is the cohort's own
  `comply` or refusal (it is a Person, and A-56 gives it "comply or refuse").
- **Wiring today:** offered `world_q.py:6065` → no prompt row; scored on liking and fit only → requires a seat granting
  `dispatch` plus holding the paper → fold `loop/resolve.py:681`, draw, `effects_army.py:99` → writes the army paper →
  `army.recruited`, or `levy.shirked` on a lost roll → the commander alone reads it (`ARMY_STATE_STEMS` on the Event).
  Cost today: one scene of five. **Broken:** nobody chooses it in play; nobody levied learns or answers.
- **Faults:** (1) 0 tries in play, 2 people offered [run]. (2) World build loses the dice: 20 of 37 levies shirked
  [run]. (3) Every obstacle the row names for resentment or arrears "ships absent" (row `difficulty_note`), so regard
  for the lord does not touch the levy, against ED-FA-0059. (4) `boot/realm.py:2544` imports `harness/army_presets`;
  `engine/season/tests/test_boot_module.py` fails today [run], 04 Part D row 53.
- **Architecture:** the effect conforms (thin, module by role, 04 §A.2). The time fact has no owner. Fix lives in data:
  `rosters.yaml:1887 management_orders` (read by `state/carriers.py:750`), and `rosters.yaml: obstacle_terms` for (3).
- **Correction:** add the six army verbs to `management_orders` (a declared hash mover, per its own note). Test first:
  `tests/test_management_orders.py`, a commander with a spent budget still forms `recruit`. Separately, the builder
  applies the module's plan without a roll; test: no `levy.shirked` in a freshly built world's log.
- **Against #772:** corrects it. #772 says "hold the row's worth until the days-based season is built"; the price cell
  and its data home exist now and A-104 already rules the class. #772's "an impossible order reads 'the men shirked'
  half the time" is right (change 4). #772 does not say the builder rolls dice; change 19 moves the installer without
  removing the roll, so armies would still start half-made.
- **Confidence:** high on wiring; medium on who carries the order out.

### form_unit
- **Means:** make a new unit out of men already raised.
- **Time:** ORDER (A-104's "assign this" family), to the army's officers. No days or count for the commander; the
  officers' days are small (start 1). Travel only if the commander is away from the army, and the model does not say
  where an army *is*: the paper is held by a person and the men are counts on it.
- **Wiring today:** as `recruit`, eligibility `own`; effect `effects_army.py:133`; emits `army.formed` or
  `unit.unformed`. Cost today: one scene. **Broken:** never chosen in play.
- **Faults:** 0 tries in play [run]. The doctrine step forms one unit per troop kind however many men wait
  (`modules/mass_battle/armyrecord.py:617-627`), so it cannot respect the unit ceiling by itself.
- **Architecture:** conforms. The ceiling is the module's fact (`modules/mass_battle/config.py:209`); the fix belongs
  in `armyrecord._organise`, never in the loop.
- **Correction:** `management_orders` membership (shared). `_organise` forms as many units as the ceiling needs; test
  in `engine/season/tests/test_mass_battle_module.py`: 25,000 waiting men end in at least three units.
- **Against #772:** agrees on the module edit; corrects the time class as under `recruit`.
- **Confidence:** high.

### assign_troops
- **Means:** put waiting men into a unit.
- **Time:** ORDER, as `form_unit`.
- **Wiring today:** effect `effects_army.py:139`; `army.assigned` or `assign.balked`. One scene. Never chosen in play.
- **Faults:** the doctrine step pours every block into the weakest unit with no ceiling
  (`armyrecord.py:628-636`: `held[weakest] += n`), and the battle module refuses a unit past the ceiling
  (`modules/mass_battle/massbattle.py:149`, `SCALE-GAP`). At world build 12 of 37 were refused and 21 balked [run].
- **Architecture:** conforms; fix in the module.
- **Correction:** `_organise` caps each assignment at the ceiling's remaining room. Test: no unit past
  `MAX_TROOPS_PER_UNIT` on ten built worlds.
- **Against #772:** agrees. Adds the build-time figures.
- **Confidence:** high.

### disband_unit
- **Means:** break up a unit and return its men to the pool.
- **Time:** ORDER, as `form_unit`.
- **Wiring today:** effect `effects_army.py:147`; `army.disbanded` or `unit.balked`; a half success sends half the men
  home and says how many. One scene. 2 offered, 0 tried [run].
- **Faults:** none observed beyond never being chosen.
- **Architecture:** conforms. **Correction:** `management_orders` membership only.
- **Against #772:** agrees it works; corrects the time class.
- **Confidence:** medium (not run by hand).

### discharge_troops
- **Means:** send soldiers home.
- **Time:** ORDER through the seat. The men's road home is not modelled.
- **Wiring today:** needs a seat granting `dispatch`; effect `effects_army.py:154`; `army.discharged` or
  `discharge.balked`. One scene. 0 tried [run].
- **Faults:** a named count is passed unscaled (`effects_army.py:163-165`), where `recruit` scales it
  (`:119-120`). So a half success sends the full number home.
- **Architecture:** `task_fraction` is the one share table (`rosters.yaml:1901`); this effect skips it.
- **Correction:** one line, `_scaled` on `count`, in `_eff_discharge_troops`. Test: a named 100 at Partial lowers
  the army by 50.
- **Against #772:** agrees (change 5). Note it is a wrong amount, not a "false success": something is written.
- **Confidence:** high (read).

### order_unit
- **Means:** give a unit its battle role and standing instructions, or set the army's footing.
- **Time:** ORDER to the unit's officer. Footing, doctrine and standing instructions are also "a standing rule of
  something you run"; both classes are free, so the choice changes nothing.
- **Wiring today:** effect `effects_army.py:177`; `army.ordered` or `order.unheeded`. One scene. 0 tried [run].
- **Faults:** not reproduced here. #772's "all 24 tries failed" and its Partial reading were not re-run.
- **Architecture:** conforms. **Correction:** `management_orders` membership; #772's `_apply` edit stands unverified.
- **Against #772:** #772 places the Partial fix in `loop/effects_army.py::_apply`. What a Partial sets is the module's
  rule (the band reaches it as `args['band']`, `effects_army.py:71-72`), so the fix belongs in `armyrecord`, not the
  loop.
- **Confidence:** low on the fault, high on placement.

## War

### march
- **Means:** lead a force to a place and fight for it if it is defended.
- **Time:** FIGHT, counted once when started, led in person: the actor is relocated with the army
  (`verb_table.yaml` `writes_note`, `_relocate`). Road legs at 7 days each, a field battle 3; every person in the
  army and every defender spends the same days, the defenders without a count. A siege posture is LONG WORK (10 to
  30 days) and holds the commander. Force asks nobody. Class fixed while the commander goes himself; a lord sending a
  marshal would be an ORDER, which no code expresses. The model does not say whether a march nobody opposes counts;
  take "counted when started", since what is counted is the starting.
- **Wiring today:** offered on a `Field` (`world_q.py:6362`) → prompt row `field` (`rosters.yaml:5733`) → seat granting
  `dispatch`, target a place, at most one march a season into a territory (`march.cap`, `data/fixtures.py:2111`) →
  `loop/sides.py:66` musters, `seam/wrappers/mass_battle.py` fights at ENCOUNTER → `effects_combat.py:790` writes
  wounds, stance, arrival → `field.won/lost/unopposed/drawn`, `army.arrived`. One scene.
- **Faults:** (1) the one-march cap is a per-season test limit; in days it is a second clock on the same thing.
  (2) Only `storm` ships (`rosters.yaml:1469`), so no siege can begin. (3) 5 of 10 marches met nobody [run].
  #772's "a lone officer takes a town" and "an army lowers the odds" were not re-run.
- **Architecture:** conforms (prize row, module by role). The cap and the days must not both bind: one owner.
- **Correction:** when days land, delete `march_cap_per_territory` in the same commit (Layer 0: nothing kept beside
  its successor). #772's `sides_of` edit for an army of one: owner is right (`loop/sides.py`); test
  `tests/test_march.py`.
- **Against #772:** agrees on wiring; silent on time and on the cap.
- **Confidence:** medium.

### surrender
- **Means:** hand a besieged place to the besieger to end the siege.
- **Time:** ANSWER to force that came to you: no count. A treaty's 3 days from both sides, at the walls, so no road.
  Fixed by the verb. Ending the whole war is `peace`, not this (as built, CP-T04-07).
- **Wiring today:** offered on any place the seat's question carries (`referent_class: Rung`) → no prompt row →
  seat granting `dispatch`, purview reaches the place → `effects_information.py:1701` → closes and opens a `hold` →
  `place.surrendered`. **Broken at the source:** it needs a `siege.pressed` this season
  (`world_q.py:3726`) and nothing can emit one (posture roster is `[storm]`).
- **Faults:** 12 people were offered it and none could succeed [run + read]. "This season" is a tick test with no
  days reading.
- **Architecture:** conforms. The window is `siege_pressed_by`'s to own.
- **Correction:** add `besiege` to `march_postures` (its own note sets the condition: `restore` seen mending a
  garrison first); narrow the offer to a place the person has heard is besieged. Test: `tests/test_march.py`.
- **Against #772:** agrees. Adds that it is offered widely today, to people who can only be refused.
- **Confidence:** high.

### seize_place
- **Means:** take legal title to a place your side occupies.
- **Time:** OWN WORK on the spot (start 1 day), no count: it is neither a meeting nor a fight (the row is a task
  with nobody opposite). The row asks no presence, so today it can be done from anywhere through the seat; from afar
  it should be an ORDER to whoever commands there. Depends on mode; the code has only the first.
- **Wiring today:** offered on `Occupied` (`world_q.py:6577`) → prompt row `occupation` (`rosters.yaml:5736`) →
  seat granting `issue`, purview or occupation → `effects_information.py:1676` → `hold` moves, seats on the place
  fall vacant → `rung.seized` or `seize.resisted`. One scene. 14 offered, 1 tried, 1 done [run].
- **Faults:** occupation compares counts of people, not their weight (`world_q.py:3657` docstring: "strictly more
  persons mustered"); not re-run.
- **Architecture:** conforms; `occupying_faction` is the one owner.
- **Correction:** #772 change 20 in `occupying_faction`. None for time until an executor exists.
- **Against #772:** agrees.
- **Confidence:** medium.

### raze
- **Means:** sack and destroy a town your army holds.
- **Time:** LONG WORK for the commander and the army on the spot (start 10 days); no count. Not named in the ruled
  list of long work, so this is a recommendation (question 2). Today it is one instant act.
- **Wiring today:** offered on `Occupied` (`world_q.py:6567`) → no prompt row → seat granting `dispatch` →
  `effects_founding.py:330`, licence `world_q.py:6549` → stores move, Sites and the town end → `rung.razed`,
  `site.razed`, `site.ravaged` or `raze.resisted`. 10 offered, 0 tried [run].
- **Faults:** the residents are left with no place (row `writes_note`: "NOTHING IS RE-HOMED"); #772's "learn nothing
  and cannot leave" was not re-run.
- **Architecture:** conforms (04 §B.8 cascade). #772 is right that re-homing in the act would need an amendment.
- **Correction:** none of its own beyond #772 changes 4 and 21.
- **Against #772:** agrees; #772 is silent on time.
- **Confidence:** medium.

### marshal
- **Means:** as built, set how a line at a place fights and when it falls back.
- **Time:** STANDING RULE or ORDER, free either way: it writes a standing order paper and moves nobody. A natural
  member of `management_orders`.
- **Wiring today:** offered on a `Front` (`world_q.py:6372`: a place a heard `march.declared` names) → no prompt row →
  seat granting `dispatch`, purview → `effects_information.py:497` mints a `standing_order` → `order.marshaled` →
  read by `seam/wrappers/mass_battle.py:367`. **Broken:** the attacker's order is read about the place marched
  *from* (`origin_place`, `:349-350`) while the offer is on the place marched *on*.
- **Faults:** 0 people offered it [run], though 10 `march.declared` were emitted the same season.
- **Architecture:** conforms. The lookup's owner is `field_input`.
- **Correction:** #772's `field_input` edit; add to `management_orders`. Test: same battle, order set and absent,
  different end.
- **Against #772:** agrees on the fault. Corrects the remedy "prompt row, change 16 order 10": a free order does not
  compete for a scene, so the row is not needed.
- **Confidence:** high on the lookup (read); the module half ("dropped when either side has an army") not read.

## Duels

### fight
- **Means:** attack a person who is in front of you.
- **Time:** FIGHT, counted once for whoever starts it; 1 day from both; the one attacked spends the day without a
  count. Force asks nobody. Fixed by the verb. No road: the row needs the target in the same place (`with`), so
  getting there is a separate `move`.
- **Wiring today:** offered on a person where a violence context holds (`decision/options.py:1005`) → no prompt row →
  `own`, target alive, present, both individuals → deferred at RESOLVE, fought at ENCOUNTER by the combat module →
  `effects_combat.py:75-77` writes each party by his own band → `person.died`, `body.changed`, `duel.yielded`,
  `contest.undecided`; a guard can stop it (`fight.stopped`). One scene. 1 offered, 1 tried, refused [run].
- **Faults:** none observed.
- **Architecture:** conforms (04 §C.5; degree read from the scene's wounds).
- **Correction:** none needed.
- **Against #772:** agrees.
- **Confidence:** high.

### challenge
- **Means:** call someone out, face to face, to settle a wrong by a duel.
- **Time:** MEETING, counted once; 1 day from both. Fixed as built: the row needs the other person present. A written
  cartel would be WRITTEN, but nothing forms one, and none is proposed. The duel that follows should not count a
  second time for the challenger; the model does not say so, and I take it as one start.
- **Wiring today:** offered on a `Disputant` (`world_q.py:7768`) → no prompt row → present, a held grievance, both
  individuals → social contest against the challenged → `effects_information.py:450` mints a `challenge` paper **in
  the challenger's hand** → `challenge.issued` or `challenge.failed` → "declined" is read later by
  `world_q.py:5842`. **Broken:** `served_at` (`world_q.py:5832-5839`) counts only a hand-over (`TENDER_KINDS`,
  `:5820`, the kinds `give` emits), so a challenge heard in person is never served and never reads as declined.
- **Faults:** 11 people offered, 0 tried [run]. The answer window is one season
  (`data/fixtures.py:2227 challenge_answer_ticks=1`), a tick with no days reading.
- **Architecture:** conforms. `served_at` is the one owner of "served"; the fix belongs there.
- **Correction:** `served_at` also reads a firsthand claim of `challenge.issued` by the addressee. Test in the
  duel-chain test file: challenged in person, no answer, `challenge.declined` is deposited after the window.
- **Against #772:** agrees on the fault and the owner. #772's "33 of 40 issue nothing" was not re-run.
- **Confidence:** high on `served_at` (read).

### accept
- **Means:** take up a challenge made to you and fight it.
- **Time:** ANSWER (no count) and then a FIGHT of 1 day from both. Both must be in one place (`with`); the model
  does not say who travels when they have parted. As built: whoever accepts must be where the challenger is.
- **Wiring today:** offered on a challenge heard of (`world_q.py:5962`) → prompt row `challenge`
  (`rosters.yaml:5696`) → paper names both, challenger present → combat at ENCOUNTER → `effects_combat.py:76` →
  as `fight`, plus `Record.stages` (spent). 0 offered [run], because no challenge was issued.
- **Faults:** the offer drops a spent challenge (`world_q.py:5968`, `is_spent` `:5955`) but the row's typed cell
  does not ask it, so a hand-built act can fight one twice [read; #772's 10 of 10 not re-run]. The row note records
  a second gap: a duel ending `Untouched` spends nothing.
- **Architecture:** two readings of "still open" (the query and the cell) is the defect; one owner, `is_spent`.
- **Correction:** a typed conjunct on the row answered by `is_spent`; an `Untouched` duel marks the challenge spent.
  Test: accept a fought challenge by hand, expect `accept.refused`.
- **Against #772:** agrees.
- **Confidence:** medium.

## Unrest

### riot
- **Means:** a hungry crowd turns on the place it lives in.
- **Time:** FIGHT, counted once for the crowd that starts it; start 1 day. Force asks nobody. Fixed by the verb.
  It is offered only to people short of food where they stand, which matches ED-SE-0076's "hungry, homeless or in
  danger".
- **Wiring today:** offered on `Restive` (`world_q.py:7900`, over `short_here` `:7889`) → no prompt row → `own`,
  place exists → task draw, harder behind walls → `effects_economy.py:188` wears one Site, or lowers the rioters'
  own body on a failure → `riot.made` / `riot.put_down`. 0 offered [run]: nobody was short.
- **Faults:** none observed. Not exercised in this run.
- **Architecture:** conforms. **Correction:** none needed.
- **Against #772:** agrees.
- **Confidence:** medium (read only).

### sabotage
- **Means:** secretly damage a building where you stand, at the risk of being seen.
- **Time:** OWN WORK, 1 day at the site, no count (no one is met, no one is fought). Fixed by the verb.
- **Wiring today:** offered on `Resented` (`world_q.py:7547`): only where the person's own ledger names who holds
  the place and he resents them → no prompt row → site exists, actor present and an individual → task draw →
  `effects_economy.py:168` → `site.damaged`, `sabotage.seen`. 0 offered [run].
- **Faults:** the offer needs a heard holder; none was heard [run: 0 formed; cause read at `:7562-7567`].
- **Architecture:** conforms (reads only the person's claims). **Correction:** none of its own.
- **Against #772:** agrees, including "no prompt row".
- **Confidence:** high.

## Building and work

### work
- **Means:** labour that raises a building under construction.
- **Time:** LONG WORK (the ruled list names "a building job"): 10 to 30 days, holds the worker, progress by days.
  Fixed by the verb. Today one act is one stint of no length.
- **Wiring today:** offered on `Unfinished` (`world_q.py:6214`, `:8933`) → prompt row `works`
  (`rosters.yaml:5698`) → condition at or above the kind's floor (`world_q.py:9234`) → task draw →
  `effects_economy.py:27` stages a delta, clamped once per site → `site.worked`, `work.failed`,
  `work.unavailable`. One scene. 2 tried: 1 lost roll, 1 refused at `write` [run].
- **Faults:** (1) the row asks no presence: `presence:<site>` in its eligibility is never evaluated
  (`loop/resolve.py:354-356`, `decision/options.py:1196`). (2) A kind with floors refuses a Site at 0; a dwelling or
  garrison does not (`world_q.py:9239-9244`). (3) The one refusal seen was the write moving nothing, not the floor.
- **Architecture:** the cell is graded `ruled`. Adding `present_at` is `restore`'s precedent. Removing the floor
  changes a ruled cell; B12c.22 already did so for floorless kinds, as an assumption.
- **Correction:** add the `present_at` conjunct now. For the floor, first find why the observed act wrote nothing.
  Test: a worker two provinces away is refused; one at a new Site is not.
- **Against #772:** corrects it in part: "refused on a new building because its condition is zero" holds only for
  kinds with floors, and the refusal observed here had another cause.
- **Confidence:** medium.

### craft
- **Means:** turn materials into goods at a workshop.
- **Time:** OWN WORK in days per batch; the length belongs on the recipe (`rosters.yaml: recipes`). The model gives
  no start value for a batch.
- **Wiring today:** held out of formation by `data/fixtures.py:1476 withheld_verbs=("craft", "thread_read")`,
  read at `decision/options.py:182-189`. Effect `effects_economy.py:259`. 0 offered [run].
- **Faults:** it ships switched off, against CLAUDE.md §0.2 ("nothing ships inert or turned off").
- **Architecture:** conforms as code; fails the Layer 0 rule.
- **Correction:** as #772: offer it on a workshop where the person stands, and remove the switch in that commit.
- **Against #772:** agrees.
- **Confidence:** high that it is off; the "asks everyone to make grain" claim was not re-run.

### tend
- **Means:** nurse a hurt person back toward health.
- **Time:** in person beside the patient, 1 day from both. Whether it counts among the five is question 1; my
  recommendation is OWN WORK, no count.
- **Wiring today:** offered on `Wounded` (`world_q.py:7473`, `:8925`) → no prompt row → patient present and fed →
  task draw on `healing` → `effects_combat.py:1231` → `body.tended`, `tend.failed`, `tend.refused`. 2 tried, both
  lost the roll [run].
- **Faults:** the last point never heals at the shipped share: `headroom = int(... * tend_share)` floors a single
  point to 0 (`effects_combat.py:1261`, share 0.5 at `data/fixtures.py:820`), and the act is then refused.
- **Architecture:** conforms. **Correction:** round the headroom up, in `_eff_tend`. Test: a fed patient one point
  short is healed.
- **Against #772:** agrees.
- **Confidence:** high (read).

### restore
- **Means:** repair a worn building.
- **Time:** LONG WORK, as `work`.
- **Wiring today:** offered on `Worn` → prompt row `crossed` (`rosters.yaml:5681`) → site exists, actor present →
  task draw → `effects_economy.py:219` → `site.restored`, `restore.failed`. 8 offered, 0 tried [run].
- **Faults:** offered and outscored [run]. #772's trial of a second prompt row was not repeated.
- **Architecture:** conforms. **Correction:** #772 change 16 order 1.
- **Against #772:** agrees.
- **Confidence:** medium.

### build
- **Means:** commit materials and break ground for a structure.
- **Time:** OWN WORK, start 1 day, no count; the weeks of labour are `work`'s. The row asks no presence, so it
  can be done from wherever the plan's paper is.
- **Wiring today:** offered on a held works paper (`world_q.py:6183-6187`) → prompt row `works` → holds the paper →
  task draw → `effects_founding.py:259` mints a Site at condition 0 and pays stores → `site.built`,
  `build.failed`. 3 tried, 2 done, 1 refused at `write` [run].
- **Faults:** none observed. **Architecture:** conforms. **Correction:** none needed here.
- **Against #772:** agrees; the `venues.yaml` plan was not checked.
- **Confidence:** medium.

### found
- **Means:** set up a new hearth or settlement from a plan.
- **Time:** OWN WORK, start 1 day, no count. Same shape as `build`.
- **Wiring today:** as `build`; `effects_founding.py:151` mints a place and its `contain` edge → `rung.founded`,
  `found.failed`. 2 tried, 2 done [run].
- **Faults:** none observed. **Correction:** none needed. **Against #772:** agrees.
- **Confidence:** medium.

## People

### train
- **Means:** teach someone a skill, or practise your own.
- **Time:** in person, the same days from teacher and pupil; the pupil may say no. A whole skill point should be
  LONG WORK (start 10 days); alone it holds only you. Whether it counts among the five is question 1.
- **Wiring today:** offered on any `Person` (the widest class here: 44 people formed it) → no prompt row → pupil
  present, actor an individual → task draw → `effects_combat.py:1269` → `capability.raised`,
  `training.practised`, `training.fruitless`. 7 tried, 2 done, 5 refused for an absent pupil [run].
- **Faults:** the teacher's own skill is not read (docstring `effects_combat.py:1279-1280`: "The ACTOR's own capability is NOT
  read").
- **Architecture:** conforms. The roll's inputs are `seam/wrappers/sigma.py::contest_input`'s.
- **Correction:** #772's (teacher's rank enters the roll) and change 1.
- **Against #772:** agrees.
- **Confidence:** high.

### move
- **Means:** travel to a place and be there.
- **Time:** OWN WORK in road days, 7 a leg, no count; a journey carries over the season's end. Fixed by the verb.
  The existing owner of distance is `data/geography.py:116 leg_price`, switched off
  (`data/fixtures.py:2169 route_pricing="off"`).
- **Wiring today:** offered on `Haven` (`world_q.py:7662`) → no prompt row → a path, and admission → task draw →
  `effects_migration.py:44` → `travel.moved`, `travel.turned_back`, `travel.blocked`. 42 offered, 1 tried [run].
- **Faults:** a failed roll turns the traveller back; across `move` and `migrate` 35 of 52 rolled journeys did
  [run]. Distance costs nothing while `route_pricing` is off.
- **Architecture:** conforms. Days per leg must come from `leg_price`'s owner, not a second table.
- **Correction:** #772's call (a bad roll costs a leg) in `_eff_move`; days read from `geography`.
- **Against #772:** agrees; adds that the distance owner exists and ships off.
- **Confidence:** medium.

### migrate
- **Means:** leave home for good and settle elsewhere.
- **Time:** OWN WORK in road days, then settled; no count; carries over. For common people it is a heavy move
  (A-56) allowed only when hungry, homeless or in danger (ED-SE-0076).
- **Wiring today:** offered on `Settlement` (`world_q.py:7651`) → no prompt row → path, admission, room → task draw →
  `effects_migration.py:269` → `residence.changed`, `travel.moved`, `travel.turned_back`. 87 offered, 136 tried,
  51 done, 85 refused (48 no room, 37 not admitted) [run]: over half the season's 259 acts.
- **Faults:** the same people try again after a refusal within one season [run: 136 tries by at most 87 people].
- **Architecture:** conforms. **Correction:** #772 changes 9 and 21(c).
- **Against #772:** agrees. On this seed the share is higher than #772's "a quarter".
- **Confidence:** high.

## Goods

### give
- **Means:** hand a paper or a holding to someone in front of you.
- **Time:** MEETING, counted once for the giver; 1 day from both; the receiver's part is an ANSWER. Fixed by the
  verb (`with`).
- **Wiring today:** no class; offered on what the person holds → no prompt row → holds it, receiver present, a
  council's licence for land → social contest against the receiver → `effects_information.py:1444` → `hold`
  moves → `record.given`, `rung.ceded`, `record.protested`. 2 tried, both lost [run].
- **Faults:** a lost roll emits `give.refused`, the row's own refusal kind (row `emits: Failure`). In code that
  kind is no deed (`queries/person_q.py:1003-1007`; checked: every other lost-roll kind in this group is a deed).
  So the receiver's "no" cannot be held against anyone, and the days model says a "no" is remembered.
- **Architecture:** 04 §C.4 separates a refusal (a condition failed) from a loss; this row merges them.
- **Correction:** the Failure band emits a kind of its own (for example `give.declined`), data only. Test: the
  giver holds a deed claim of the declining.
- **Against #772:** #772 is silent on this; it says "works".
- **Confidence:** high.

### transfer
- **Means:** send goods from one store to another.
- **Time:** depends on mode. Through a seat (`remit:issue`) it is an ORDER and the carriers spend the road days;
  from your own hearth it is OWN WORK in road days. Either way the goods should arrive after those days. Today
  they arrive at once (`_shift`), and nothing can hold goods on the road.
- **Wiring today:** offered on `Needy` (`world_q.py:7572`) → prompt rows `needy`, `petition_held` → the giving
  store covers the amount and the receiver is a place → task draw → `effects_economy.py:301` → `transfer.made`.
  9 offered, 0 tried [run].
- **Faults:** nothing ties the giving store to the actor: the typed cell asks only the amount and that the
  receiver exists, and the effect reads `from` off the act (`:318-320`). [read; #772's 27 of 40 not re-run.]
- **Architecture:** a missing typed relation; the grammar's owner is `data/requires.py`.
- **Correction:** #772's one relation on `from`. Test: a stranger's transfer from another's hearth is refused.
- **Against #772:** agrees; #772 is silent on time and on goods on the road.
- **Confidence:** medium.

### exchange
- **Means:** a swap of goods that both sides agree to.
- **Time:** MEETING, counted once for whoever proposes; 1 day from both; the other side's part is an ANSWER.
  Regular trade that runs without a meeting each time has no verb (question 4).
- **Wiring today:** offered on `Market` (`world_q.py:7624`) → no prompt row → both stores cover their side → task
  draw, nobody opposite → `effects_economy.py:364` → `exchange.made`. 27 offered, 0 tried [run].
- **Faults:** the row has no `counterparty` and no `contests`, so the other side is never asked [read].
- **Architecture:** a two-party act resolved as a one-party task.
- **Correction:** #772's, after `transfer`.
- **Against #772:** agrees.
- **Confidence:** medium.

### requisition
- **Means:** an authority takes goods from a place under it for its treasury.
- **Time:** ORDER through the seat; free to give; the collectors spend the days and the goods arrive after them.
  Needs a council's vote first (ED-WR-0025). A regular tax would be a standing rule; no verb sets one (question 4).
- **Wiring today:** offered on `Larder` (`world_q.py:6734`) → prompt row `larder` (`rosters.yaml:5700`) → seat
  granting `issue`, purview, stores, licence → task draw → `effects_governance.py:665` → `requisition.taken`.
  14 tried, 14 refused `requisition.unlicensed` [run].
- **Faults:** offered without the vote [run]. A half success on one unit floors to nothing and is **refused**
  (`effects_governance.py:705-707`, `_decline_amount`).
- **Architecture:** conforms. **Correction:** #772 change 8 step 4, and `ceil=True` on `_scaled`.
- **Against #772:** corrects one line of change 5: it says the half success "takes nothing and reports a levy".
  The code refuses it; nothing is reported as taken. The remedy is unchanged.
- **Confidence:** high.

---

## (A) Faults shared by several verbs, each with its one owner

| fault | verbs | owner |
|---|---|---|
| No verb has a time class, day length or "who else spends days" | all 29 | one cell on the verb row (`verb_table.yaml`, loaded by `data/verbs.py`), priced by `state/carriers.py:743 Scene.cost` |
| The free-order list is empty | the six army verbs, `marshal` | `rosters.yaml:1887 management_orders` |
| A free order with a roll can be given again every pass until it lands | the same seven, once free | `loop/deliberate.py::_closed_by_refusal` (#772 change 9); land it with the list, not after |
| The world builder imports an instrument and rolls dice for its levies | the six army verbs, `march` | `boot/realm.py:2544`; 04 Part D row 53 |
| Unit ceiling not respected by the doctrine step | `form_unit`, `assign_troops` | `modules/mass_battle/armyrecord.py::_organise` |
| No siege can begin | `march`, `surrender`, `marshal` | `rosters.yaml:1469 march_postures` |
| `presence:` eligibility is never evaluated | `work`, `craft`, `restore`, `sabotage`, `requisition` | the typed cell's `present_at`; three of the five already carry it, `work` and `requisition` do not |
| A won roll whose share floors to nothing is refused | `requisition`, `transfer`, `tend` | `loop/effects_shared.py:57 _scaled(ceil=True)` |
| Season or pass used as the unit of a wait | `challenge` (answer window), `march` (cap), `surrender` (siege "this season"), `seize_place` ("a won field this lap") | each fixture or query named in its entry; convert together when days land |

## (B) What the time model cannot express for these verbs, and what the code would need

1. **A class per verb.** Precedent says a per-verb fact is a cell on the row: `capability` moved from a roster to
   the row at B04.04. So: one `time:` cell on the row, values from a closed roster. `management_orders` then
   becomes "the rows whose cell says order", derived, and the roster is deleted in that commit, so there are never
   two lists. Day lengths are fixtures beside `extended_scene_cost`. `Scene.cost` stays the one price owner and
   returns a count and a number of days.
2. **A class that depends on mode.** `transfer`, `seize_place`, `raze` and `march` differ by whether the actor goes
   or sends. The mode is not on the act today. The row's `eligibility` alternatives are the nearest existing
   discriminator, but `march` is exercised through a seat *and* led in person, so the alternative alone is not
   enough.
3. **Someone else carrying it out.** Needs `dispatch`'s paper to name the act to perform, and `comply` to perform
   it. Until then every order here is carried out by its giver, and "obey, delay or refuse" has nothing to act on.
4. **Being held for weeks.** No carrier says "busy until day N". 04 Part D row 17 forbids a new clock, so it must
   ripen under MATTER as a Record's `stages` already do. Needed by `work`, `restore`, `train`, `craft`, `raze` and
   a siege.
5. **Days spent by a body of people.** A cohort is one Person. A levy of a tenth of it, or a march, cannot charge
   "its" days without stopping the whole village. The model does not answer this (question 3).
6. **Where an army is.** The paper is held by a person and the men are counts on it, so "a rider's pace to the
   army" has no destination.
7. **Goods on the road.** `_shift` moves stores at once; nothing can hold them between places.

## (C) Questions only Jordan can answer

Each survived the five tests: no later ruling, live subject, no design document or precedent settles it, and the
code is equally simple either way.

1. **Do nursing someone and teaching someone count among the five things a person may start in a season?**
   If yes, a healer treats five patients in ninety days and a master teaches five lessons; care competes with
   politics. If no, only the days limit them. *Recommendation: no. They take days from both people and no count.*
2. **Is destroying a captured town done in a day, or is it weeks of work that keeps the army there?**
   In a day, nothing can stop it. Over weeks, relief can arrive and the town's people can flee first.
   *Recommendation: weeks, starting at ten days.*
3. **When common people are called up or marched, are they away from their fields for those days?**
   If yes, war costs the harvest and a long siege starves the besieger's own villages. If no, armies are free to
   keep. *Recommendation: yes as the aim, built after the days-based season, not with it.*
4. **Should regular taxes and regular trade be set once and then run every season?** Today the only way goods
   reach a treasury is a one-off taking that needs a council's vote each time (14 of 14 refused in the season
   run), and a swap is one meeting each time. Your ruling that changing a standing rule is free has nothing to
   apply to. *Recommendation: yes, as a new kind of standing rule; keep the one-off taking and the one-off swap for
   emergencies.*

## (D) What I did not verify

- One seed, one season. Nothing here is a rate. #770's and #772's own counts were not repeated.
- No act was built by hand. Not re-run: a lone officer taking a town; an army lowering the odds; the three-person
  outvote in `seize_place`; `order_unit`'s 24 failures; `challenge`'s 33 of 40; `accept`'s 10 of 10; `transfer`'s
  27 of 40; `exchange`'s 14 of 40; `craft` asking for grain; the razed town's residents.
- `modules/mass_battle/` was read only at `_organise`, the ceiling and `plan`'s head. "The standing order is
  dropped when either side has an army" and "`plan` raises to peace strength" were not read.
- Why the one observed `work` wrote nothing. Why `restore`, `transfer`, `exchange` and `challenge` were offered
  and not chosen (the scores were not opened).
- That adding the army verbs to `management_orders` loads cleanly: the loader's check was read
  (`data/verbs.py:812-850`), the change was not made.
- Rulings cited by id (A-104, A-56, ED-FA-0059, ED-SE-0076, ED-WR-0025) were taken from the brief, the fact
  sheet and the roster notes; the ledger rows were not opened.
- Line numbers are from this checkout.
