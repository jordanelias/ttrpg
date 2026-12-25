# Valoria workplan v18, part 2: the cards

## Status: PROPOSED (2026-12-25), with the head (`workplans/valoria_workplan_v18.md`). Not adopted.

One card is one session's item: one branch, one pull request. Read the head's §3 and your track's row of §4 first.

**Reading a card.** *Build* is what changes. *May write* is the whole write set beyond your test file and
re-derived exports. *Waits on* is what must be on your base first. *Wrong if* is the sentence a READ session will
run in the built realm. *Played* is the command for your `played:` line (`aperture N` means
`PYTHONHASHSEED=0 python -m engine.season.harness.aperture N --seeds 0 1 2`). *Suites* are short for
`tools/tests_for_diff.py --suite`: `fa in` is `fa_season,in_season`; `mb` adds `mass_battle`, `sc` adds
`social_contest`. Sizes: **S** one function or a few rows · **M** two to four functions · **L** a day.

**Paths** are under `engine/season/` unless they begin with another top-level folder. **Line numbers** are of
`claude/days-spine` at `9df45413` as four locating sessions reported them, and will have moved: find by name.
`(same)` means the locator found the function or row identical on `main` `5bb1a1fe`; `(differs)` means it did not.

**Measured** figures are from `31` (runs on `main` `b13c5e1b`, seeds 0 to 2) unless marked *reported*.

---

## Wave 1: start now, on `main`

### DAYS/1 · one base

**Build.** Bring `main` into `claude/days-spine`, resolve, and merge the branch into `main`. The branch lacks 174
commits of `main`; `git merge-tree` of the two exits 1. What must survive from `main`, each with the test that shows
it: the peace forms and the accepting branch of `_eff_commit` (`test_peace.py`); the accord (`test_accord.py`);
`deck/weather.yaml`, `deck/grievance.yaml` and `loop/matter.py::draw_cards` (`test_drw1*`, `test_drw2_effects.py`);
`rosters.yaml: wronged_named_kinds` and its reader in `person_q.py::charge_offence` (`test_crt1_offences.py`); a
hunger that ends when a town empties, in `_hardship_crossings` (`test_hunger.py`). What must survive from the branch:
`world_q.py::marches_into` with its `by=` argument; `occupying_faction` requiring the seat's own faction;
`siege_pressed_by` standing across seasons; `loop/post.py`; `loop/encounter.py` (`test_war_by_day.py`).
Where both sides edited one function, keep both behaviours and name the function in the pull request.
**May write.** The merge only. No new behaviour, no re-recorded result.
**Waits on.** Pull requests 769 and 775 on `main` (the coordinator's order).
**Wrong if** two seasons do not finish at seeds 0, 1 and 2 on the merged tree; or any test named above fails there
and passed on its own side.
**Played.** `aperture 2`, beside the branch's last reading. **Suites** `in fa sc se wr mb`, file by file as pull
request 813 did. **Model** Opus. **Size** L.

### INST/1 · the corpus instrument survives one bad case, and says where it is

**Build.** `harness/corpus_run.py::run_case` calls `build_case` outside its `try`, so one case whose opening act the
game refuses (today ARC-47: `carry.refused`) ends the whole run after an hour with no result. Move that call inside
the `try` that already files a `Forbidden` as a design gap for the one case. `build_case` and `fold_prehistory`
still raise: `test_case_on_the_realm.py::test_prehistory_goes_through_the_fold_and_a_refusal_fails_the_build` states
that and is not touched. In `main`'s loop over cases, print one flushed line as each case finishes (its id, lane,
seconds, and "built" or the refusal). Do not repair ARC-47 here (JUSTICE/1).
**May write.** `run_case`, `main` in `harness/corpus_run.py` (same). **Waits on.** Nothing.
**Wrong if** `python -m engine.season.harness.corpus_run --seasons 2` ends without its `check R3` lines; or a case
that built on base is now filed as a gap; or ARC-47 is reported as passing.
**Played.** That command, once, at the close (about an hour); the per-case lines are the evidence it is alive.
**Suites** `in`. **Hash** EQUAL (harness only). **Model** Sonnet. **Size** S.

### FOOD/1 · the realm makes the salt it eats

**Rests on** A2. **Measured:** in a quiet world (seed 1) the realm makes about 400 salt a season and eats 550;
grain is level.
**Build.** `rosters.yaml: site_yield.cells.harbour.salt` is 30. Raise it so that the built realm, undisturbed, makes
at least what it eats with a small margin; draft 45, mark it `[ASSUMPTION; Jordan to correct]`, and show the stock
of salt over four seasons at seed 1 before and after.
**May write.** That cell; tests `test_labour_yield.py`, `test_season_weather_per_territory.py`.
**Waits on.** Nothing.
**Wrong if** the realm's stock of salt still falls season on season at seed 1 with full delivery.
**Tests that change.** `test_season_weather_per_territory.py` holds the old yield as `CONTROL_YIELD` (salt 30): it
takes the new value, read from the roster where it can be. Name any other test that holds 30.
**Played.** `aperture 4`, and the salt stock by season at seed 1 (the probe in `31` §6 prints it).
**Suites** `se in`. **Model** Sonnet. **Size** S.

### WAR/1 · only the head of a faction declares war

**Rests on** A3 (`10_decisions.md` V6). **Measured:** a person acting through `off_military_jarl`, which is no
faction's head seat, declared on the Church in season 1; five wars opened in that season at seed 0.
**Build.** (1) One new predicate in `state/gate.py` beside `may_wage`: a person may declare for a faction when they
hold its head seat and some seat of the faction may wage. Read the head as `may_admit` already does (`HEAD_SEAT` and
`seat_hold`): `state/` may not import a query. A faction with no head seat keeps today's rule (any member who may
wage). (2) Ask it in `loop/effects_information.py::_eff_declare` and in `queries/world_q.py::war_targets`,
`grievance_creeds` and `claim_creeds`, so nobody is offered a declaration the fold would refuse. (3) A head must be
able to do it: the `declare` row's eligibility is `remit:dispatch`, and the Church's head seat (`off_confessor`)
grants no `dispatch`, so today he is refused before the effect runs; the row admits a declarer under the new
predicate. (4) His war must be a war: `world_q.at_war` counts only a commit by someone who personally may wage;
it counts the declarer's commit under the new predicate too. Check the other readers of `may_wage` (two were
found: one in `world_q.py` among the trouble readers, one in `loop/predicates.py`) and say for each whether it
changes.
**May write.** The new predicate; `_eff_declare`; `war_targets`, `grievance_creeds`, `claim_creeds`, `at_war` (all
found identical on both branches); the `declare` row; test `test_cp_t09_declare.py`. **Waits on.** Nothing.
**Wrong if** a jarl, a captain, a marshal or any holder of a lesser seat declares in four seasons at seeds 0 to 2;
or the Confessor, whose faction has a seat that can wage, is refused; or a war a head declares does not read as a
war; or a faction with no head seat can never go to war.
**Tests that change.** `test_b23_land.py` (the Royal Marshal declares and the test expects `war.declared`) and
`test_faction_q.py` (the guard captain declares): each is rewritten to the new rule, with a head declaring, and
named in the pull request. Name any other.
**Played.** `aperture 4`: `war.declared` by seed, and who declared. **Suites** `fa in`. **Model** Opus. **Size** M.

### READ/A · five things nobody has traced

Changes no file. For each, write what you expect first. One `REPORT` line each, with the command.

1. **Why nobody attempts `transfer`.** On `main`, seed 0, four seasons: for each seated person, each season, count
   the places `world_q.places_in_need` gives them, whether `decision/options.py::_derive_operand` yields a `from`,
   whether a `transfer` candidate forms, and where it ranks. Which of the three stops it?
2. **Why no petition is carried.** Of the petitions filed in four seasons at seeds 0 and 1: does a `carry` candidate
   form for anyone; is it attempted; is `world_q.petition_venue` `None`?
3. **What refuses `open_case` on the ninety-day branch.** Seed 0, two seasons on `claude/days-spine`: the 69 attempts
   by refusing clause, and the deed each charged.
4. **Why the population grows while it starves.** Seed 1, season 4: which cohorts gained weight in
   `loop/matter.py::matter`, and what their own settlement's hunger read that season.
5. **Whether peace is ever offered.** `main`, seed 0, four seasons: every `covenant` formed, attempted and made, by
   form; any `commit` to a peace; any `release` of a war.

**Waits on.** Nothing. **Model** Sonnet. **Size** M.

### ARCH/1 · the architecture text agrees with its amended rows

**Build.** Pull request 775 amends five rows and lists older sentences that now disagree with them. Bring each into
line with the amended row, changing no rule: `architecture/holonic_ARCHITECTURE.md` near lines 901 ("the bound is the
summed cost"), 1025 ("the season is spent"), 1464 to 1474 (no reaction inside a season), 2024 to 2042 (about five
scenes; five acts petitioning); `architecture/meta/04_CODE_ARCHITECTURE.md` near 178 ("this tick's log") and 689
("one scalar, an int"). The locator did not find a stale sentence at `07_DYNAMICS.md` 72 to 73; check, and leave it
if it is not one. Text only; cite the amended row beside each change.
**May write.** Those passages. **Waits on.** Pull request 775 on `main`.
**Wrong if** any sentence in `architecture/` still states a once-a-season budget, a season with no reaction inside
it, or a budget that is one integer. **Checks.** `tools/validate_ed_citations.py --path` on each file;
`python -m engine.season.harness.register --verify-citations` identical before and after.
**Hash** n/a. **Model** Sonnet. **Size** S.

---

## After the merge

### PINS/1 · stored results, once

**Build.** On `main` after DAYS/1 and wave 1: re-record each stored result, and for each show the change that moved
it (`git diff` since the stored value's commit, CLAUDE.md §7); where nothing it covers moved, leave it. The owners:
`tests/_realm_goldens.py` (BUILD, SHIPPED, CENSUS, ARM_OFF, ONE_INTERACTION_SEASON_1); `runs/results.json`;
`engine/engine_params/oracle_pins.json` through `tools/export_oracle_pins.py`; `test_endowment.py` (site count and
digest); `test_rival_precedence.py` (HASH_ARM_BASE); `test_claim_fade_as_read.py` (the entry count);
`test_governance_build.py` and `test_vm_phy_a_custody.py` (their pinned counts); `references/test_lane_caps.yaml`
(a warrant for each lane that grew, naming what the growth observes). Not the hand-built encoder vectors in
`test_go07_canonical_digest.py`, nor the combat and threadwork goldens: nothing here moves them.
Then list every test still failing on `main`, each with its cause in one line.
**May write.** Those files and constants only. **Waits on.** DAYS/1; wave 1 merged or returned.
**Wrong if** a result is re-recorded with no mover named; or the list of true reds is not produced.
**Model** Opus. **Size** M. **PINS/2** is the same card after wave 2 closes; **PINS/3** after wave 3 and CHOICE/1.

### READ/1 · the nine, read and written down

**Build.** On the tree PINS/1 leaves: run each row's own `argv` in `engine/season/requirements.yaml`, and write its
`reading:` block (tree, date, seed, seasons, line, control, does_not_show) and `holds:`, then each row's `status:`.
`31` §1 says what to expect. Change no `claim`, `expects` or `argv`.
**May write.** `requirements.yaml`, readings and statuses only. **Waits on.** PINS/1, INST/1.
**Wrong if** `python -m engine.season.harness.register --requirements` refuses a row; or a `holds: yes` rests on a
command that was not run on that tree.
**Model** Sonnet. **Size** M (machine time: `corpus_run` an hour, `aperture 4` half an hour on `main`'s old loop,
longer on days).

### PROMPTS/1 · a lord answers defiance

**Measured:** no dismissal in four seasons; in `governance_spine play`, 23 answers to orders and no response to any.
**Build.** `world_q.recalls` already finds, for a giver, the people who have defied or ignored his orders for
`recall_suspicion` seasons, and `questions_for` already stamps them under the `recall` term. No row of
`occasion_answers` answers that term. Add the row (answered by `revoke`). Its strength is the position of the
`recall` stamp in `questions_for`, which stays where it is unless the test shows it is never reached.
**May write.** `rosters.yaml: occasion_answers`; `questions_for` only if the stamp is found wanting; test
`test_authority_occasions.py`.
**Waits on.** DAYS/1. Where the seat is one that needs concurrence, `revoke` will still be refused
(`revoke.no_resolution`) until COUNCIL/2; say how many of the refusals are that.
**Wrong if** after three seasons of orders ignored, `revoke` is not among the giver's first three candidates; or a
lord dismisses someone who obeyed.
**Played.** `aperture 4`, `revoke`; and `python -m engine.season.harness.governance_spine play 0 8 --world realm`,
the `responded` count. **Suites** `fa in`. **Model** Sonnet. **Size** S.

### JUSTICE/1 · a petition finds a room

**Measured:** 19 petitions filed in four seasons at each of seeds 0 and 1, none carried.
**Build.** (1) Take READ/A's second finding first: it says at which step a filed petition stops. (2) There are two
readings of "which room": `world_q.petition_venue` (walk up from the addressee's seat to a bench that may judge the
matter, skipping a bench whose holder the matter is about, which is built) and `loop/matter.py::dock_petitions`
(only an addressee who himself holds a judging seat over the matter). Make `dock_petitions` find its room by
`petition_venue`, so a petition to a lord with no bench of his own reaches the bench above him. (3) Repair the step
READ/A names if it is one of this card's functions; otherwise `STOPPED`.
**Not here.** A petition about the holder of the realm's highest seat has no room and gets none (head §1, O6).
ARC-47 stays a recorded gap, and `test_staged_goals.py` stays as it is.
**May write.** `petition_venue`, `carried_matter`, `dock_petitions`, `_eff_carry` (found identical on both
branches); test `test_in45_carry.py`, `test_dock_petitions.py`. **Waits on.** DAYS/1; READ/A item 2.
**Wrong if** no petition is carried and docketed in four seasons in two of three seeds; or a petition against a
lesser lord is heard by that lord; or a bench hears a petition against its own holder.
**Played.** `aperture 4`: petitions filed, carried, docketed. **Suites** `sc in`. **Model** Opus. **Size** M.

### COUNCIL/1 · a sitting that falls due decides what is before it

**Measured (reported, 813):** courts come due 3, 8 and 2 times in two seasons on the ninety-day branch and no matter
is determined or dismissed (`hole_register.yaml` H-1601).
**Build.** `determine` forms only on a `Party`, which `world_q.parties_before` yields for a dated docket item with a
person matter, a heard claim and a judge who sits over it. `world_q.docket_question` stamps the class `Matter`, which
`determine`'s row does not declare. Find, by one season with a hand-docketed matter and a judge present, which link
yields nothing, and repair that link so that there is one path: every item on a docket whose sitting has fallen due,
before a judge who sits over it and stands there, gives that judge a `determine` candidate. (A matter nobody
attends already lapses with an Event after four seasons, in `loop/matter.py`; that is not this card's.)
**May write.** `sittings_before`, `parties_before`, `docket_question`, `courts_of`, `_eff_determine`; test
`test_courts.py`. **Waits on.** DAYS/1 (three of these differ between the branches).
**Wrong if** a court falls due with a matter on its docket and a judge present and nothing is determined.
**Played.** `aperture 4`: `determine` through a seat. **Suites** `sc in`. **Model** Opus. **Size** M.

### FOOD/2 · a starving people does not grow

**Rests on** A2. **Measured:** the population rose from 110 to 135 in the season 26 settlements starved (seed 1).
`famine_loss` is 0, so nothing thins; regrowth asks only that the cohort itself was not short.
**Build.** In `loop/matter.py::matter`: a cohort does not regrow in a season in which its own settlement reads
`starving` or `hungry` (`world_q.hunger`), nor for `regrow_seasons` after. Set `famine_loss` above zero so a cohort
short of food for consecutive seasons thins; draft the value, mark it, show it. Take READ/A's fourth finding first.
**May write.** The weight blocks of `matter`; fixture keys `famine_loss`, `regrow_seasons`; test
`test_in34_bodies_clock.py`. **Waits on.** DAYS/1; READ/A item 4.
**Wrong if** any cohort gains weight in a season its settlement starves; or a fed, quiet cohort under capacity never
regrows; or a realm with no war and no card loses population.
**Played.** `aperture 4`, and population by season (the probe in `31` §6). **Suites** `se in`. **Model** Sonnet.
**Size** M.

### FOOD/5 · a drought leaves the sea alone

**Rests on** A11. **Reported (881):** a drought cuts harbour grain, because harbours yield `grain`, the one
weather-scaled kind.
**Build.** The weather factor is handed on per rung by `world_q.produce_input` and multiplied in
`modules/settlements/produce.py::produce` for every grown kind, so a rung holding a field and a harbour scales
both. Carry on `ProduceInput` which sites are fields, apply the factor to a field's yield only, and have the line
in `loop/matter.py::matter` that names the drought among a yield's causes name it only for a yield the drought
changed. If "which sites are fields" needs a list, it is a roster key of FOOD's, not a literal in code.
**May write.** `produce`; `ProduceInput` (`queries/inputs.py`); `produce_input`; that one line of `matter`; tests
below. **Waits on.** DAYS/1 (the weather deck is on `main` only).
**Wrong if** a droughted territory's harbour lands less grain than an undroughted one; or a droughted field lands
the same; or a harbour's yield cites a drought among its causes.
**Tests that change.** `test_season_weather_per_territory.py` and `test_season_weather.py` build harbours only and
assert their grain is scaled; `test_drw2_effects.py` requires the drought among the causes of any grown yield in the
struck territory. Each is rewritten to the new rule (a field beside the harbour) and named in the pull request.
**Played.** `aperture 4` with a drought drawn: harbour and field grain in the struck territory.
**Suites** `se wr in`. **Model** Opus. **Size** M.

### WAR/2 · armies whose roads cross meet

**Rests on** A5. **Reported (813, 880):** two armies marching on each other's towns pass, and each takes the other's
empty town; `test_in36_foreign`'s full-season witness is left red to show it.
**Build.** On the ninety-day branch a marching army stands nowhere (`world_q.marching`) and meets nobody:
`loop/encounter.py::encounter` handles only marches declared today or arriving today, and the driver visits only
the days `loop/calendar.py::due_days` returns, so a crossing in mid-road is seen by neither. Make the day two
armies of sides at war share a rung a day that is visited, and have them fight there (`_fight_for_it`, as a march
onto held ground does today), before either arrives. The beaten army's march ends; it is
back where it set out, as a drawn or lost field already leaves it.
**May write.** `encounter`, `_march_off`, `_fight_for_it` in `loop/encounter.py`; `loop/calendar.py::due_days`;
`world_q.marching`; test `test_war_by_day.py`. **Waits on.** DAYS/1.
Exists only if the ninety-day season merges.
**Wrong if** two armies at war swap towns without a field; or two armies not at war fight on the road; or an army is
fought twice for one crossing.
**Tests that change.** None edited; `test_in36_foreign`'s witness is expected to turn green.
**Played.** `aperture 4`: fields fought, unopposed. **Suites** `mb fa in`. **Model** Opus. **Size** L.

### KNOW/1 · a claim says when it was seen

**Rests on** A8. **Reported (884):** an honest teller repeating an old figure is flagged as lying against this
season's sighting; a sighting from an earlier season never exposes a lie.
**Build.** `state/carriers.py::Claim` carries the day its content was observed, set when the claim is first made and
kept through every telling. `world_q.contradicted_tellers` compares a telling with the hearer's own sightings of the
same day or later than the telling's observation, whatever the season. The save format's version rises, and the
loader reads an older save with the observation set to the claim's `when`.
**May write.** `Claim`; `contradicted_tellers`; the told deposit in `loop/witness.py::witness`; the world's hash and
save code for the new field; test `test_cr27_lie.py` (where the lie met by a sighting is tested). **Waits on.** DAYS/1.
**Wrong if** a teller repeating last season's true figure is flagged; or a liar met by an earlier-season sighting of
the same day or later is not; or a save written before this card will not load.
**Tests that change.** Any test that builds a `Claim` by position gains the field; name each.
**Played.** `aperture 2`, tellers flagged. **Suites** `wr in`. **Model** Opus. **Size** L.

### PEOPLE/1 · the new buildings are lived in

**Reported (881), confirmed by a build at seed 0:** of 53 new buildings, 52 hold nobody.
**Build.** In `boot/realm.py::build_realm`'s placement block, a person with no authored `home:` goes to the first
building at their institution's seat that serves it; the new buildings all serve an institution and lose to an older
one. Prefer, among the buildings that serve the institution, one that is empty. Nobody with an authored `home:`
moves.
**May write.** That block; test `test_boot_module.py` or a new one. **Waits on.** DAYS/1.
**Wrong if** more than a handful of the new buildings are empty at seed 0; or anyone with an authored home is
elsewhere; or a site in a peopled building still has nobody able to work it.
**Played.** The census of inhabited buildings at build, seeds 0 to 2. **Suites** `in se`. **Model** Sonnet.
**Size** S. **PEOPLE/2** follows.

### OFFER/1 · two offers that should not be made

**Build.** (1) `open_case` is not offered on a matter already on a docket. (2) `restore` is not offered on fabric
the actor has since seen whole. Each is a filter in `_opening_set`; none is a new rule in the fold. Pull request 873
is not taken: it is recorded as staying out (`10_decisions.md`).
**May write.** `decision/options.py::_opening_set`; test `test_vm_s1_a_formation.py`. **Waits on.** DAYS/1.
**Wrong if** either offer is made in two seasons at seeds 0 to 2; or an offer that was taken on base is
now withheld.
**Played.** `aperture 2`: refused `open_case` and `restore`. **Suites** `in`. **Model** Sonnet. **Size** M.

### INST/2 · the chronicle tells the wars and the famine

**Measured:** the chronicle of four seasons at seed 0, with six wars and 26 settlements starving, is one line about a
release.
**Build.** `harness/chronicle.py::tell` returns one chain of acts and has no output by season; the printing is in
that file's `main`. Add a reader beside `tell` that gives, for each season, each trouble that opened or closed in it
(`world_q.troubles`), by kind, place and sides, and have `main` print it in words. A reader: it stores nothing.
**May write.** `harness/chronicle.py` (`main` and the new reader); `telling.yaml` for the words; test
`test_in37_chronicle.py`. **Waits on.** DAYS/1.
**Wrong if** `python -m engine.season.harness.chronicle --seed 0 --seasons 4` names no war and no hunger; or
`World.content_hash()` differs with and without the reader.
**Hash** EQUAL. **Suites** `wr in`. **Model** Sonnet. **Size** S.

---

## Wave 3: each waits on a card above

### COUNCIL/2 · Parliament sits, and its vote licenses

**Rests on** A4. **Measured:** 61 of 61 requisitions refused for want of a licence at seed 0; no council sits; in
the hand-built valley all 8 requisitions are refused the same way and the valley is lost.
**Build.** The chain is built end to end and has never run: a requisition refused as unlicensed leaves a claim;
`world_q.matters_awaiting` offers the lord the council that could license it; `convene` calls it; the sitting
determines; `_eff_determine` mints a `resolution`; `world_q.consented` reads it. (1) Take pull request 799's
`members_of` (who sits) onto the merged tree, with its test. (2) Run the chain in a hand-built world, then in the
realm, and repair the first link that yields nothing; repeat until a requisition is licensed in play. (3) The same
resolution satisfies `revoke`'s concurrence (`revoke.no_resolution`).
**May write.** `members_of` (new); `matters_awaiting`, `consented`, `confirming_resolutions`, `_eff_convene`,
`_eff_speak`; `rosters.yaml: consent_acts`; tests `test_sc_consent.py`, `test_parliament_members.py`.
**Waits on.** COUNCIL/1 (a sitting must be able to decide).
**Wrong if** over four seasons at seeds 0 to 2 no requisition is licensed in two of three; or a requisition is taken
with no resolution naming its place; or a council of one licenses its own caller.
**Played.** `aperture 4`: `convene`, `requisition` through a seat; `python -m engine.season.harness.valley`, its
ending. **Suites** `sc se in`. **Model** Opus. **Size** L.

### COUNCIL/3 · a sentence is the offence's own

**Rests on** `10_decisions.md` V1. **Reported (885):** the `civil` and `church` fields of `offences.yaml` are read by
nothing.
**Build.** `_eff_determine`, on a verdict against the accused, reads the sentence from the offence row by the
court's form (crown: custody; church: a ban on office and oaths), and removes the one remaining default that made
every sentence service to the judge's seat. An offence row with no sentence for the court's form is refused at load.
**May write.** `_eff_determine`; `offences.yaml`; `data/content.py::offences`; test `test_law1_offences.py`.
**Waits on.** COUNCIL/1, JUSTICE/2.
**Wrong if** ten verdicts under two forms give one sentence; or a prisoner in custody still acts through an office.
**Suites** `sc in`. **Model** Opus. **Size** M.

### JUSTICE/2 · a case is offered where the office reaches and the deed is an offence

**Measured:** on the ninety-day branch 69 cases attempted in two seasons, none opened: 48 because the office does not
reach the accused, the charges over deeds such as "a commitment ended". On `main` a case is offered to one or two
judges in four seasons and none takes it.
**Build.** The `Accusable` stamp, and only that stamp, names a man only where a seat of the actor's that may
determine reaches him (`state/gate.py::scope_reaches`) and the dispute holds a wrong `person_q.charge_offence` lists
(pull request 885, which DAYS/1 brings). `world_q.disputes_held`, which supplies the men one may challenge to a
duel, composes on `accusables_held` and must keep the unfiltered set: write the filter as a second reader beside
it, and hand PROMPTS the one stamp line in `questions_for` that changes. Take READ/A's third finding first. If on the merged tree a wronged person's petition, once
carried (JUSTICE/1), does not give the judge who holds it an `open_case` candidate, repair that link too.
**May write.** `accusables_held`; `charge_offence`; `_eff_open_case`; test `test_vm_s2_a_formation.py`.
**Waits on.** JUSTICE/1; DAYS/1.
**Wrong if** any computed `open_case` is refused as unauthorized in two seasons; or no case opens in four seasons in
two of three seeds; or a case opens on a deed no offence row lists; or fewer duels are offered than on base.
**Played.** `aperture 4`: `open_case` attempted, made, refused by clause; `challenge` offered. **Suites** `sc in`. **Model** Opus.
**Size** M.

### JUSTICE/3 · an order names its kind, or the list goes

**Reported (885):** `order_kinds.yaml` is loaded and read by nothing; no record carries an order kind.
**Build.** Either a `dispatch`'s paper carries the kind of order it gives, read from `order_kinds.yaml`, and the
reading of whether an order was obeyed asks that kind's own fact (`20_reconciled.md` F10, F11); or, if that cannot be
done without a new carrier field, delete the file, its loader and its test, and say so (CLAUDE.md §0.2). Decide by
reading `_eff_dispatch`, the Record it writes, and the reader of whether an order was answered (start at
`world_q.answered_writs`). If that reader is outside JUSTICE's row of the head's §4, take the delete branch.
**May write.** `order_kinds.yaml`; `data/content.py::parse_order_kinds`, `order_kinds`; `_eff_dispatch`; test
`test_law2_order_kinds.py`. **Waits on.** DAYS/1; PROMPTS/1 (so that an order's answer has a consequence).
**Wrong if** the file is still loaded and unread; or an order answered "I will" and not done reads as obeyed.
**Suites** `fa in`. **Model** Opus. **Size** M.

### FOOD/3 · the lord hears that his people starve

**Build.** Depends on READ/A's first finding. `world_q.places_in_need` reads only a `shortfall:<kind>` or a
`stores:<kind>` claim in the lord's own ledger, and the `needy` row takes the kind and the amount from that claim;
news that hunger has begun supplies neither. If seated people are given no place in need: the holder of each seat
over a settlement comes to hold the `shortfall:<kind>` claim about it when it goes short (one reach row for that
claim in `rosters.yaml: witness_channels`, which is FOOD's by this card; the rest of that key is KNOW's), so that
`places_in_need` gives him the place and `transfer` forms. If instead a place is
given and no source is found, the repair is in `_derive_operand`: hand it to OFFER. If the candidate forms and is
outscored, hand PROMPTS/2 the finding and write nothing.
**May write.** That reach row; `places_in_need`; test `test_demand_delivery.py`. **Waits on.** READ/A item 1.
**Wrong if** a lord with stocked larders and a starving settlement under him is never offered a transfer to it in
four seasons; or a lord learns of hunger in a place outside his purview by this route.
**Played.** `aperture 4`: `transfer` attempted and made; `hunger.ended`. **Suites** `se in`. **Model** Sonnet.
**Size** M.

### FOOD/4 · a licensed requisition is not nine in ten lost

**Measured:** with the licence switched off, 50 of 65 requisitions lost their roll.
**Build.** `data/fixtures.py: stakes_ob.requisition` (0.5 a third of the stock asked). Set it so a lord of neutral
standing, licensed, asking what his people are short, succeeds more often than not, and one asking the whole larder
of a place that hates him does not. Show the roll's odds at both ends before and after.
**May write.** That key. **Waits on.** COUNCIL/2.
**Wrong if** licensed requisitions for relief are lost more than half the time over four seasons at seeds 0 to 2.
**Suites** `se in`. **Model** Sonnet. **Size** S.

### WAR/3 · soldiers hold ground

**Rests on** A6. **Reported (880):** 3,950 men and their commander count as 1 against 2 residents.
**Build.** `world_q.occupying_faction`'s inner count adds the troops of each army Record standing in the place to the
weight of its side, in the unit `Person.weight` already uses.
**May write.** `occupying_faction`; tests `test_march.py`, `test_b23_04_seize_place.py`. **Waits on.** WAR/2.
**Wrong if** an army of thousands standing in a town is outweighed by a handful of residents; or a commander alone,
his army elsewhere, counts as an army.
**Suites** `fa mb`. **Model** Sonnet. **Size** S.

### WAR/4 · a beaten commander can be hurt

**Rests on** A16. **Reported (880):** casualties and grudges fall on the cohorts at home; the commander of a beaten
army is never hurt.
**Build.** In `loop/effects_combat.py::_eff_march`'s casualties, the commander of the side that lost takes one
wound draw through the body path `fight` already uses, at the field's worst band only. No new way to die is added:
what that path can do today is what it can do here.
**May write.** `_eff_march`, `_army_aftermath`; test `test_b23_08_09_18_won_fold.py`. **Waits on.** WAR/3 (same
session, in order).
**Wrong if** over twenty lost fields no commander's body changes; or a commander on the winning side is hurt by this
route.
**Suites** `mb fa in`. **Model** Opus. **Size** M.

### WAR/5 · a war can be ended

**Measured:** no war ended and no peace, accord or surrender was logged in four seasons at seed 0. **Located:** no
row of `occasion_answers` offers peace, release or surrender to anyone; peace forms only when a fitting referent
happens to be on a question.
**Build.** One producer, a query in `world_q.py` beside `at_war`: the wars a person might end, for the holder of a
head seat whose faction is at war and has lost a field this season, or whose war has stood two seasons, or who stands
under a realm dearth. Hand PROMPTS/3 the row (answered by `covenant` in the peace form, and `release`) and the stamp
line. Take READ/A's fifth finding first: if peace is offered and never accepted, the repair is the accepting branch
of `_eff_commit` instead.
**May write.** The new query; `_eff_covenant`, `_eff_commit`, `_eff_release`; test `test_peace.py`.
**Waits on.** WAR/1; DAYS/1; READ/A item 5.
**Wrong if** over six seasons at seeds 0 to 2 no war closes in two of three; or a war closes with neither side having
accepted terms or released; or a head with a winning war and full stores sues for peace as readily as a losing one.
**Played.** `aperture 4`, and `python -m engine.season.harness.chronicle --seed 0 --seasons 6` (INST/2).
**Suites** `fa in`. **Model** Opus. **Size** L.

### KNOW/2 · a report can be doubted

**Rests on** A9. **Reported (884):** a report from a teller regarded at −1 is believed when the hearer knows nothing
to the contrary.
**Build.** At the told deposit in `loop/witness.py::witness`, a hearer whose weight for the teller
(`person_q.teller_weight`) is below a floor, and who holds no claim that agrees, does not take the claim up; an Event
records that it was heard and not believed. The floor is a fixture of KNOW's, drafted and marked. The new event kind
gets its one row in `references/names_index.yaml`.
**May write.** The told deposit in `witness`; `teller_weight`; the new fixture key and event kind; tests
`test_told_by_channel.py`. **Waits on.** KNOW/1.
**Wrong if** a hated teller with no corroboration is believed as readily as a trusted one; or a trusted teller is
doubted; or a doubted report later corroborated can never be believed.
**Suites** `wr in`. **Model** Opus. **Size** M.

### KNOW/3 · public news rides

**Rests on** A7. **Reported (813):** 3,564 of 18,347 first hearings came faster than a rider could carry them.
**Build.** `epistemic.py::_ch_reach` only answers whether one person is reached by one event; the delay lives in
`loop/post.py::send`, which today passes straight through everything that is not a letter or an answer to a writ.
Have `send` hold realm-wide news of offices, oaths and war for each hearer until the day a rider from where it
happened would arrive (`world_q.road_days`, as it does for letters). People in the place it happened still learn
that day.
**May write.** `loop/post.py::send`; `_ch_reach`; `rosters.yaml: witness_channels` (the `event_reach` rows); test
`test_season_days.py`.
**Waits on.** DAYS/1; KNOW/2. Exists only if the ninety-day season merges.
**Wrong if** anyone outside the place hears of a seat taken away before a rider could reach them; or the person
written to hears later than a stranger.
**Suites** `wr in`. **Model** Opus. **Size** M.

### PROMPTS/2 to PROMPTS/5 · rows handed in

One session, in this order, each a row of `occasion_answers` and, where named, a stamp in `questions_for`. A new
occasion's name also goes in `OCCASION_TERMS`, or the loader refuses it. Which prompt a person answers is decided by
the position of its stamp in `questions_for` (the first match on the question wins), not by the order of rows in the
file: place each stamp by S9's order (something just done to me, my own aim, a trouble I am party to, what office or
law asks, the times). Test file: `test_authority_occasions.py`.

- **PROMPTS/2, relief.** After FOOD/3 or READ/A item 1. If `transfer` forms and is outscored, the `needy` row's
  place is the matter; say what it displaces.
- **PROMPTS/3, peace.** After WAR/5, which hands in the row and the stamp.
- **PROMPTS/4, dearth.** The `dearth` row (answered by `petition`), below `uprooted` (`20_reconciled.md` F2), and the
  caller of `world_q.failed_harvest_at`, which has none. After DAYS/1.
- **PROMPTS/5, withdrawal.** `world_q.withdrawals` is stamped and has no row: a beaten defender is prompted to
  `move` to his `withdrawal_rung`. After WAR/2.

**Wrong if**, for each: the act the row prompts is not attempted more often than on base in two of three seeds; or
the row displaces an act that had a reason (name what moved). **Suites** `in`. **Model** Sonnet. **Size** S each.

### PEOPLE/2 · an old grievance is asked about

**Reported (881); located:** the grievance's seed claim is dated below the floor `questions_for` reads, so its holder
is never asked its question.
**Build.** `boot/realm.py::seed_grievance` dates the claim at the floor, not below it.
**May write.** `seed_grievance`; test for the grievance deck. **Waits on.** PEOPLE/1.
**Wrong if** over four seasons at seeds 0 and 3 the holder's acts by verb are the same with and without the
grievance.
**Suites** `in wr`. **Model** Sonnet. **Size** S.

### DAYS/2 · why four acts in ten are refused

Changes no file. On the merged tree, `aperture 2`: the block of refusals by deciding clause, beside the same on
`main` before the merge. Which clauses carry the rise from three in ten to four or more? One `REPORT`.
**Model** Sonnet. **Size** S.

---

## Last

### CHOICE/1 · regard grades obedience

**Rests on** A10. **Reported (885, 874):** defiance in 40 of 40 at any dislike, 0 of 40 at any liking; the scale runs
to 25.
**Build.** With every card above merged, set `stance_gain`, `stance_scale` and `hostile_stance_gain` so that the
share obeying moves steadily across the range of regard seen in play (measure that range first), and
`test_regard_unit.py` passes as written. `choice_temperature` and `test_cr17_odds_weighting.py` are not touched (O4).
**May write.** Those three fixture keys. **Waits on.** Every card that changes what is offered.
**Wrong if** obedience at regard +1 and at +10 are the same; or requirement 6.d (leanings decide more than the roll,
and more than in a realm of average temperaments) stops holding at any seed.
**Played.** The forty-world reading of pull request 885 at seven levels of regard, before and after;
`decision_spread --decisions` at seeds 0 to 2 and its `--control`. **Suites** `in fa`. **Model** Opus. **Size** M.

### INST/3 · the player is shown choices, not rows

**Measured:** seated as the King, 1,275 options at the first decision of a season and 2,810 at each later one, most
of them one act repeated across six forms, a dozen people and two seats at identical scores.
**Build.** `decision/sheet.py::offer` groups candidates that differ only in form, counterpart or seat and score the
same, into one entry that opens to its members; `harness/play_surface.py::deliberation_lines` prints the groups.
What the computed chooser is handed does not change.
**May write.** `offer`, `deliberation_lines`; test `test_play_surface.py`. **Waits on.** OFFER/1, PROMPTS/5.
**Wrong if** the King's first decision at seed 0 lists more than a few dozen entries; or a candidate is unreachable
through its group; or `World.content_hash()` moves.
**Hash** EQUAL. **Suites** `in`. **Model** Opus. **Size** M.

### REQ/1 · three conditions that read the played realm

**Rests on** A14. Adds; removes and loosens nothing.
**Build.** In `engine/season/tests/test_realm_requirements.py` and `requirements.yaml`: (4) over four seasons at
seeds 0 to 2, in two of three: a case is determined, a council licenses a requisition, and a war closes. (5) every
built-out verb's Events are cited in the causes of some later act at least once across three seeds. (6) a planted
aim, against the same world without it, changes the holder's acts toward its object, as 7.d does for regard.
**May write.** That test file; `requirements.yaml`, three new conjuncts. **Waits on.** READ/1; COUNCIL/2,
JUSTICE/2 and WAR/5, whose effects the first condition reads.
**Wrong if** a new condition holds on a hand-built world and not in the realm; or an existing condition's text has
changed.
**Model** Opus. **Size** M.

### READ/2 · the five sentences and the nine

Changes no file but `requirements.yaml`'s readings. On the final tree: READ/1 again; and for each of the five
sentences in the head, four seasons at seeds 0 to 2, what you expected and what you saw, with the cause of each
event walked back to an act.
**Model** Sonnet. **Size** M.
