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

### FOOD/1 · the realm makes the salt it eats; a drought leaves the sea alone

**Rests on** A2, A11. **Measured:** in a quiet world (seed 1) the realm makes about 400 salt a season and eats 550;
grain is level.
**Build.** (1) `rosters.yaml: site_yield.cells.harbour.salt` is 30. Raise it so that the built realm, undisturbed,
makes at least what it eats with a small margin; draft 45, mark it `[ASSUMPTION; Jordan to correct]`, and show the
stock of salt over four seasons at seed 1 before and after. (2) `queries/world_q.py::produce_input` applies the
season's weather factor to every site yielding a grown kind, and a harbour yields `grain`, so a drought cuts the
catch. Apply the factor only to a site whose kind is a field. If that needs a list, it is a roster key of FOOD's,
not a literal in code.
**May write.** That cell; `produce_input` (same); test `test_labour_yield.py`. **Waits on.** Nothing.
**Wrong if** the realm's stock of salt still falls season on season at seed 1 with full delivery; or a droughted
territory's harbour lands less grain than an undroughted one.
**Played.** `aperture 4`, and the salt stock by season at seed 1 (the probe in `31` §6 prints it).
**Suites** `se in`. **Model** Sonnet. **Size** S.

### WAR/1 · only the head of a faction declares war

**Rests on** A3 (`10_decisions.md` V6). **Measured:** a person acting through `off_military_jarl`, which is no
faction's head seat, declared on the Church in season 1; five wars opened in that season at seed 0.
**Build.** One new predicate in `state/gate.py` beside `may_wage`: a person may declare for a faction when they hold
that faction's head seat (`rosters.yaml: factions`, `head_seat`; `world_q.head` is the reader) and some seat of the
faction may wage. A faction with no head seat keeps today's rule (any member who may wage), as the creed reader
already treats a headless faction. Ask it in `loop/effects_information.py::_eff_declare` and in
`queries/world_q.py::war_targets`, `grievance_creeds` and `claim_creeds`, so that nobody is offered a declaration
the fold would refuse.
**May write.** The new predicate; those four functions (same on both branches); the `declare` row's refusal clause if
one is needed; test `test_cp_t09_declare.py`. **Waits on.** Nothing.
**Wrong if** a jarl, a captain or any holder of a lesser seat declares in four seasons at seeds 0 to 2; or the holder
of a head seat whose faction can wage is refused; or a faction with no head seat can never go to war.
**Tests that change.** Any assertion in `test_cp_t09_declare.py` or `test_faction_q.py` that a non-head declares is
rewritten to the new rule and named in the pull request.
**Played.** `aperture 4`: `war.declared` by seed, and who declared. **Suites** `fa in`. **Model** Sonnet. **Size** M.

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
**Model** Opus. **Size** M. **PINS/2** is the same card after wave 3 and CHOICE/1.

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
`occasion_answers` answers that term. Add the row (answered by `revoke`), at its place in S9's order (what office or
law asks).
**May write.** `rosters.yaml: occasion_answers`; `questions_for` only if the stamp is found wanting.
**Waits on.** DAYS/1. Where the seat is one that needs concurrence, `revoke` will still be refused
(`revoke.no_resolution`) until COUNCIL/2; say how many of the refusals are that.
**Wrong if** after three seasons of orders ignored, `revoke` is not among the giver's first three candidates; or a
lord dismisses someone who obeyed.
**Played.** `aperture 4`, `revoke`; and `python -m engine.season.harness.governance_spine play 0 8 --world realm`,
the `responded` count. **Suites** `fa in`. **Model** Sonnet. **Size** S.

### JUSTICE/1 · a petition finds a room

**Rests on** A12. **Measured:** 19 petitions filed in four seasons at each of seeds 0 and 1, none carried;
`corpus_run` stops on ARC-47, where `world_q.petition_venue` returns `None` because every bench above the King may
not judge the King himself.
**Build.** (1) `petition_venue`: where the matter is about the holder of the seat the walk has reached, that bench
is skipped and the walk goes on up; where it runs out at the realm's highest seat, the venue is the one Parliament's
room (the arrangement that disposes a Record, `arrangements.yaml: parliamentary_debate`). (2)
`loop/matter.py::dock_petitions` finds its room by `petition_venue`, so there is one reading of "which room".
(3) Take READ/A's second finding first: if petitions are not carried for a reason other than the venue, that reason
is this card's too, or `STOPPED` if it is another track's function.
**May write.** `petition_venue`, `carried_matter`, `dock_petitions`, `_eff_carry` (all same on both branches); test
`test_in45_carry.py`. **Waits on.** DAYS/1; READ/A item 2.
**Wrong if** ARC-47 still builds no docket item (`test_staged_goals.py` stays red); or a petition against a lesser
lord goes to Parliament and not to the bench of the lord over him; or a bench hears a petition against its own
holder.
**Tests that change.** None is known to state the old rule; `test_staged_goals.py` is expected to turn green and is
not edited.
**Played.** `aperture 4`: petitions filed, carried, docketed. **Suites** `sc in`. **Model** Opus. **Size** M.

### COUNCIL/1 · a sitting that falls due decides what is before it

**Measured (reported, 813):** courts come due 3, 8 and 2 times in two seasons on the ninety-day branch and no matter
is determined or dismissed (`hole_register.yaml` H-1601).
**Build.** `determine` forms only on a `Party`, which `world_q.parties_before` yields for a dated docket item with a
person matter, a heard claim and a judge who sits over it. `world_q.docket_question` stamps the class `Matter`, which
`determine`'s row does not declare. Find, by one season with a hand-docketed matter and a judge present, which link
yields nothing, and repair that link so that there is one path: every item on a docket whose sitting has fallen due,
before a judge who sits over it and stands there, gives that judge a `determine` candidate. A matter no judge
attends is adjourned to the next lawful day, once, and then dismissed with an Event.
**May write.** `sittings_before`, `parties_before`, `docket_question`, `courts_of`, `_eff_determine`; test
`test_courts.py`. **Waits on.** DAYS/1 (three of these differ between the branches).
**Wrong if** a court falls due with a matter on its docket and a judge present and nothing is determined; or a
matter with no judge sits on the docket for ever with no Event.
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

### WAR/2 · armies whose roads cross meet

**Rests on** A5. **Reported (813, 880):** two armies marching on each other's towns pass, and each takes the other's
empty town; `test_in36_foreign`'s full-season witness is left red to show it.
**Build.** On the ninety-day branch a marching army stands nowhere (`world_q.marching`) and `loop/encounter.py::
_march_off` meets nobody. Two armies of sides at war whose roads share a rung on the same day fight there
(`_fight_for_it`, as a march onto held ground does today), before either arrives. The beaten army's march ends; it is
back where it set out, as a drawn or lost field already leaves it.
**May write.** `_march_off`, `_fight_for_it`, `world_q.marching`; test `test_war_by_day.py`. **Waits on.** DAYS/1.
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
save code for the new field; tests `test_vm_news*` covering NEWS/5. **Waits on.** DAYS/1.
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

### OFFER/1 · three offers that should not be made

**Build.** (1) Bring pull request 873 onto the merged tree (a man found absent is named in no `with` operand).
(2) `open_case` is not offered on a matter already on a docket. (3) `restore` is not offered on fabric the actor has
since seen whole. Each is a filter in `_opening_set`; none is a new rule in the fold.
**May write.** `decision/options.py::_opening_set`; test `test_vm_s1_a_formation.py`. **Waits on.** DAYS/1.
**Wrong if** any of the three offers is made in two seasons at seeds 0 to 2; or an offer that was taken on base is
now withheld.
**Played.** `aperture 2`: refused `open_case` and `restore`. **Suites** `in`. **Model** Sonnet. **Size** M.

### INST/2 · the chronicle tells the wars and the famine

**Measured:** the chronicle of four seasons at seed 0, with six wars and 26 settlements starving, is one line about a
release.
**Build.** `harness/chronicle.py::tell` adds, for each season, each trouble that opened or closed in it
(`world_q.troubles`), by kind, place and sides, in words. A reader: it stores nothing.
**May write.** `tell`; `telling.yaml` for the words; test `test_span_report.py` or its own. **Waits on.** DAYS/1.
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
**Build.** `world_q.accusables_held` stamps a man only where a seat of the actor's that may determine reaches him
(`state/gate.py::scope_reaches`) and the dispute holds a wrong `person_q.charge_offence` lists (pull request 885,
which DAYS/1 brings). Take READ/A's third finding first. If on the merged tree a wronged person's petition, once
carried (JUSTICE/1), does not give the judge who holds it an `open_case` candidate, repair that link too.
**May write.** `accusables_held`; `charge_offence`; `_eff_open_case`; test `test_vm_s2_a_formation.py`.
**Waits on.** JUSTICE/1; DAYS/1.
**Wrong if** any computed `open_case` is refused as unauthorized in two seasons; or no case opens in four seasons in
two of three seeds; or a case opens on a deed no offence row lists.
**Played.** `aperture 4`: `open_case` attempted, made, refused by clause. **Suites** `sc in`. **Model** Opus.
**Size** M.

### JUSTICE/3 · an order names its kind, or the list goes

**Reported (885):** `order_kinds.yaml` is loaded and read by nothing; no record carries an order kind.
**Build.** Either a `dispatch`'s paper carries the kind of order it gives, read from `order_kinds.yaml`, and the
reading of whether an order was obeyed asks that kind's own fact (`20_reconciled.md` F10, F11); or, if that cannot be
done without a new carrier field, delete the file, its loader and its test, and say so (CLAUDE.md §0.2). Decide by
reading `_eff_dispatch` and the Record it writes; the first is preferred.
**May write.** `order_kinds.yaml`; `data/content.py::parse_order_kinds`, `order_kinds`; `_eff_dispatch`; test
`test_law2_order_kinds.py`. **Waits on.** DAYS/1; PROMPTS/1 (so that an order's answer has a consequence).
**Wrong if** the file is still loaded and unread; or an order answered "I will" and not done reads as obeyed.
**Suites** `fa in`. **Model** Opus. **Size** M.

### FOOD/3 · the lord hears that his people starve

**Build.** Depends on READ/A's first finding. If seated people are given no place in need: the holder of each seat
over a settlement learns of its `hunger.began` and of a `dearth.began` (one reach row each in
`rosters.yaml: witness_channels`, which are FOOD's by this card; the rest of that key is KNOW's), at a rider's pace
once KNOW/3 lands, so that `world_q.places_in_need` gives it to him and `transfer` forms. If instead a place is
given and no source is found, the repair is in `_derive_operand`: hand it to OFFER. If the candidate forms and is
outscored, hand PROMPTS/2 the finding and write nothing.
**May write.** Those two reach rows; `places_in_need`; test `test_demand_delivery.py`. **Waits on.** READ/A item 1.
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
**Build.** `epistemic.py::_ch_reach` deposits realm-wide news of offices, oaths and war the same day. Deposit it at
each hearer's place on the day a rider from where it happened would arrive (`world_q.road_days`, as `loop/post.py`
does for letters). People in the place it happened still learn that day.
**May write.** `_ch_reach`; `rosters.yaml: witness_channels` (the `event_reach` rows); test `test_season_days.py`.
**Waits on.** DAYS/1; KNOW/2. Exists only if the ninety-day season merges.
**Wrong if** anyone outside the place hears of a seat taken away before a rider could reach them; or the person
written to hears later than a stranger.
**Suites** `wr in`. **Model** Opus. **Size** M.

### PROMPTS/2 to PROMPTS/5 · rows handed in

One session, in this order, each a row of `occasion_answers` and, where named, a stamp in `questions_for`. Each row
goes in at its place in S9's order and changes no grade.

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
**May write.** That test file; `requirements.yaml`, three new conjuncts. **Waits on.** READ/1.
**Wrong if** a new condition holds on a hand-built world and not in the realm; or an existing condition's text has
changed.
**Model** Opus. **Size** M.

### READ/2 · the five sentences and the nine

Changes no file but `requirements.yaml`'s readings. On the final tree: READ/1 again; and for each of the five
sentences in the head, four seasons at seeds 0 to 2, what you expected and what you saw, with the cause of each
event walked back to an act.
**Model** Sonnet. **Size** M.
