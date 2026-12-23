# Verb premise check, part 4: material, place, records and movement

Part of `engine/season/verb_premise_check.md`; read that first.


Verbs: work, craft, tend, restore, build, found, create_record, destroy_record, move, migrate.

How it was run. Hand-built acts on `harness/probes.py::tiny_world` (a test fixture, not canon) give the EXECUTES depth. Band plants (`degree_of` patched) isolate the fold; band spreads are natural draws over 200-400 act ids. FORMS figures come from one season of `build_realm(0)` with `opening_set` wrapped (one seed, one season; not a FIRES measurement). The central run file `run/aperture_4x3.txt` was not there when this was finished. Probes: `material_common.py`, `material_exec*.py`, `material_forms.py`, `material_migr.py`, `material_realm2.py`, `material_realm3.py` in this directory. Code paths below are under `engine/season/`.

Shared facts. All ten verbs write through the gate from one effect each. A drawn verb with no skill column rolls the untrained pool. A Failure band writes nothing, except `found`/`build` (part of the stake) and `move`/`migrate` (a travel leg). The oracle blocks in `O_blind.md` for these ten read correctly on the ordinary words; none was replaced.

### work
**Premise:** A person labours at a place that needs labour, and the labour produces something.
**Verdict:** holds up to "labours", then breaks. EXECUTES and FORMS. `work` only raises the condition of a fabric named by a `works` paper; it does not work a field, harbour or seam, and it can be done from anywhere.
**Inputs:** eligibility `own | presence:<site>` (`verb_table.yaml:3532` row; presence declines as unevaluable, `loop/resolve.py:300`, so `own` admits). `site` is the referent, formed only on an `Unfinished` referent: sites a held works names (`queries/world_q.py:6214`) or a `site.built` heard of (`:7520`). One conjunct: `condition >= floor` (least floor of the site's kind). No presence conjunct. Draw: routine, endurance/strength, untrained, task route.
**Outputs:** `Site.condition` staged, then clamped once (`loop/effects_economy.py:28`); the rise is used only where `works_for` matches (`:109`). Events `site.worked` / `work.unavailable` / `work.failed`. `Site.condition` is read by yield, floors, `craft`, fortification; `site.worked` marks a fabric as risen (`rosters.yaml:5400`). No reader of the two failure kinds by name.
**Ran:** works over a harbour at 300: 1000 in one act (ceiling full, sole person present). Negatives: no site, bad id, condition 0 gave `work.unavailable`. No-act control: unchanged. Next MATTER step: grain stock 49 against 40 without the act. Natural draw: 193/300 Failure. Realm: 7 offers to 2 persons, all 7 on a dwelling already at 1000; dwellings do not wear, so none could move anything.
**Findings:**
1. INVERTED, BEHAVIOUR. A person who is not there does the work. `p_king` standing in the realm rung, and `p_low` in a hearth, each raised a settlement harbour 300 to 1000; `opening_set` also offers it to the absent `p_king` (`material_exec1b.py`, `material_exec9.py`). The row has no `present_at`; `restore` refuses the same absent actor. No row in `hole_register.yaml` found by grepping it for `present_at` with `work`.
2. DEPARTS, WORD. Ordinary labour does not exist. A person standing at the realm field `s_s_004_field` (condition 990) gets `work.unavailable`; so does a worker on a harbour with no works (`material_exec8.py`). Yield comes from hands present (`labour_ratios`, `queries/world_q.py:2026`), not from this act. Known in part: ED-IN-0297 (computed play declares no works; "work still advances only a works").
3. INERT, COMPOSITION. A newly built harbour, seam or worship site (condition 0) can never be raised in computed play: `work` forms and is refused at the floor (100, 50, 100); `restore` would succeed but forms only on a fall heard of, and MATTER emits no wear at condition 0 (`loop/matter.py:1227`) (`material_exec3b.py`).
4. INERT, COMPOSITION. A dwelling's condition has no effect: `capacity` counts dwellings at any condition (three at 0 and at 1000 both gave 3; `queries/world_q.py:2861`) and dwellings do not wear. Raising one changes nothing a person can use.

[CORRECTION: finding 1 needs an arranged world. As built, harbours stand at 990 and no shipped works names a site below 1000, so play cannot show it.]

### craft
**Premise:** A person with a trade turns materials into an object, which the maker or patron then has.
**Verdict:** does not hold in computed play; holds by hand up to "who gets it". EXECUTES; FORMS 0.
**Inputs:** eligibility as `work`. Operands `site` (referent), `kind` (the fixture `default_store_kind`, grain), `amount` (1). Conjuncts: site exists; actor present; `makeable:<kind> >= amount` (`queries/world_q.py:3044`: recipe's workshop, condition >= 500, rung holds inputs). Recipes: coin from ore at a mint, arms from ore and timber at a smithy. Draw: routine, agility/strength, untrained.
**Outputs:** the site rung's stores, inputs down and product up (`loop/effects_economy.py:260`). Events `goods.made` / `craft.refused` / `craft.failed`. No reader of `goods.made` by name found (grep of `.py` and `.yaml`).
**Ran:** coin, amount 4: ore 20 to 16, coin +4. Negatives: short ore, absent actor, low condition refused with no partial product. Partial made 2 and spent 2. Natural: 117/200 Failure. Realm: no mint or smithy site exists at boot; 0 offers.
**Findings:**
1. INERT, DELIBERATE. Shipped withheld (`data/fixtures.py:1476`, `withheld_verbs`), which CLAUDE.md section 0.2 ("nothing ships inert or turned off") rules out. The fixture comment cites H-156; H-561 covers the recipes.
2. INERT, BEHAVIOUR. Turning it on would not be enough. With the hold removed the only Candidate formed asks for `grain`, which has no recipe, and the fold refuses it (`material_exec4.py`, `material_exec4b.py`). Nothing binds `kind` to a recipe.
3. DEPARTS, BEHAVIOUR. No ownership of inputs: a passer-by turned ore into coin in a settlement another person holds; the coin stays in the place's stores and the maker holds nothing (`material_exec1.py`).

### tend
**Premise:** A person looks after someone hurt, and they recover.
**Verdict:** holds by hand (EXECUTES); FORMS on the self only in the realm season.
**Inputs:** `own`. `subject` is a `Wounded` referent (self below ceiling, or a co-located person the actor's own ledger puts below full body; `queries/world_q.py:7473`). Conjuncts: subject is a person; with the actor; the subject's ration taken >= asked. Draw: routine, focus/agility, skill `healing`, opposed Ob from the untrained pool.
**Outputs:** `Person.body` up by half the headroom (`tend_share` 0.5) times the band share (`loop/effects_combat.py:1232`, `:1261`). Events `body.tended` / `tend.refused` / `tend.failed`; the event carries the new body value, which updates the tender's claim. `body` is read by the scene budget and contests; no reader of `body.tended` by name.
**Ran:** body 200 to 600 at Success. Negatives: absent patient, whole body, unknown id, unfed cohort refused. No-act control unchanged. Untrained: 159/200 Failure; `healing` 6: 73/200. Realm: 16 offers, all self-tending; 10 persons below ceiling; 0 of 100 have `healing`.
**Findings:**
1. ASSERTED, COMPOSITION. The skill the row names is held by nobody in the authored realm, so every tend rolls untrained.
2. DEPARTS, DELIBERATE. A starving patient cannot be tended (B12b.42 `fed` conjunct).
3. DEPARTS, BEHAVIOUR. Repeated tending from 200 stops at 999 of 1000 and is then refused: half of one point floors to 0. The effect's docstring notes it and points to seasonal recovery.

### restore
**Premise:** A person repairs a damaged thing, at a cost in materials, or returns it to its rightful holder.
**Verdict:** holds up to "repairs", breaks at cost; the "return to holder" sense is not offered. EXECUTES and FORMS.
**Inputs:** eligibility as `work`, plus `present_at`. `site` formed only on a `Worn` referent (a fall heard of, at the actor's rung). Draw: routine plus a `ruin` term by how far the fabric has fallen, agility/strength, untrained.
**Outputs:** `Site.condition` toward the ceiling (`loop/effects_economy.py:220`). Events `site.restored` / `restore.refused` / `restore.failed`. Read by the march covenant's yearly duty (`instruments.yaml`) and `fabric_news`.
**Ran:** 300 to 1000, Partial 300 to 650. Negatives: absent, no site, already whole refused. The `ruin` term works when the act carries `subject` (as computed acts do): Failure 189, 231, 258 of 300 at condition 900, 500, 50. Realm: 12 offers to 8 persons, all on a worship site at 990.
**Findings:**
1. DEPARTS, BEHAVIOUR. It costs nothing: one act took a harbour from 10 to 1000 and no rung's stores changed (`material_exec1b.py`). `found` and `build` charge; `restore` does not. H-166's first clause records this; its `found`/`build` half has since been priced.
2. DEPARTS, BEHAVIOUR. A fabric at 0 is repaired like any other (`lattice_coupling` is 0, so the broken-site refusal is never reached).

### build
**Premise:** A person with materials and the right to the site puts up a structure, which then does something.
**Verdict:** holds up to "materials", breaks at right and presence. EXECUTES and FORMS.
**Inputs:** `own`. `subject` is an unmade works the actor holds whose plan is a site kind. Conjuncts: it is a works; actor holds it. Effect also needs a `works_cost` price and the works' rung able to pay. Draw: demanding, acuity/focus, untrained, prize "a task".
**Outputs:** a new Site at condition 0 and the payer's stores down by the band's share (`loop/effects_founding.py:260`, `:321`). Events `site.built` / `build.refused` / `build.failed`. `site.built` is read as "a works was begun".
**Ran:** dwelling built with timber; refused with none, for a non-holder, for a text record, and a second time. Failure spent 5 timber, no site. Natural: 242/300 Failure. Realm: 12 offers to 3 persons; 3 attempted, 2 lost, 1 refused; nothing built.
**Findings:**
1. DEPARTS, BEHAVIOUR. No right to the site or its stores is checked, nor presence: a hearth dweller built at the realm rung; a stranger built in a settlement another holds and spent its timber (`material_exec2.py`).
2. INERT, COMPOSITION. What is built starts at 0 and, for harbour, seam, worship, cannot be raised in computed play (`work` finding 3). A smithy can be raised only through a works with ripened terms, and then `craft` is withheld.
3. Computed play declares no works, so only the authored works are ever built. Known: ED-IN-0297.

### found
**Premise:** A person with means and right founds a lasting body or place.
**Verdict:** holds up to "a place exists and has a holder", breaks at right and at anyone living there. EXECUTES and FORMS.
**Inputs:** as `build`, plan is a rung kind (only those with a `works_cost` price; a settlement has none) that strictly ascends into the works' `at`. Governing acuity/charisma, demanding.
**Outputs:** a new Rung, its `contain` edge, the founder's `hold`, the stake moved in less the band's consumed share (`loop/effects_founding.py:152`). Events `rung.founded` / `found.refused` / `found.failed`. Read by the land-grant duty (`instruments.yaml`).
**Ran:** hearth under a settlement: founder holds it; stake 10 grain, 6 arrive at Success, 3 at Partial. Negatives: non-holder, duchy under a hearth, unpriced settlement refused. Failure band spread: 222/300. Realm: 7 offers to 2 persons; 2 attempted, both lost.
**Findings:**
1. DEPARTS, BEHAVIOUR. As `build`: the works' rung pays whoever holds that rung, and the founder need not be there.
2. DEPARTS, DELIBERATE. The founded house has no members: population 0, the founder does not move in.
3. DEPARTS, WORD. The authored works `works_granary_feldmark` plans a `hearth`: the "granary" founds a household rung.
4. "Order" or "house" as a body of people is not reachable by this verb (it mints a place). Plan kinds are rung kinds only.

### create_record
**Premise:** A person writes something down; later readers can learn it.
**Verdict:** holds (EXECUTES and FORMS), with one false event and no reader inside the season measured.
**Inputs:** `own`. Conjuncts: the writer holds a claim on the subject (waived for an act carrying nothing said); the writer is one person, not a cohort. Draw: plain, focus, skill `copying`.
**Outputs:** a Record (`account` when the act carries `said`, otherwise the declared kind) plus the writer's `hold` (`loop/effects_information.py:74`, `:150`). Events `record.created`, `record.taken_up`, `record.spoiled`, `create_record.refused`. A new holder learns the content as told by the writer (`loop/witness.py`); no one else does.
**Ran:** account written; no claim refused; cohort refused; Partial drifted 40 to 23; Failure wrote nothing (137/300). Written, then given: the receiver gained the claim with the writer on its chain. Realm: 159 offers to 45 persons; 24 attempted; 16 accounts, all still held only by their writer (0 `record.given`).
**Findings:**
1. INVERTED, BEHAVIOUR. Every account also emits `record.taken_up`, the event for a leader taking up an unheld army roll, and writer and subject-record claims of it are deposited. The account branch calls `_mint_document` with no `earns=` (`loop/effects_information.py:114`, against `:127`); the row's note says each act earns one of the two (`material_exec10.py`; realm season: 12 such events).
2. DEPARTS, COMPOSITION. What gets written is mostly trivia: 11 of 24 realm attempts record that a person exists.
3. DEPARTS [GENRE], BEHAVIOUR. Writing a note fails about 46 times in 100 for a writer without `copying` (4 of 100 realm persons have it).

### destroy_record
**Premise:** A person destroys a record so it cannot be consulted.
**Verdict:** holds. EXECUTES and FORMS.
**Inputs:** `own`. Formed only on a `Damning` paper (one the actor holds and has read that names him). Conjuncts: a Record; the actor holds it; one person. Draw: plain, agility/acuity, untrained.
**Outputs:** the Record deleted, its holds ended (`loop/effects_information.py:1802`). `record.destroyed` (Partial and up), `destroy.seen` (Partial, Failure), `destroy.refused`. `record.destroyed` is on the covert-deed roster, so an inquiry can find it; goals read it.
**Ran:** own paper destroyed; not held, unknown id, twice refused; control unchanged. Claims of its content survive. Failure left the paper and co-located persons learned of the attempt. Natural: 191/300 Failure. Realm: 5 offers to 2 persons, all on `account` papers; none attempted.
**Findings:**
1. DEPARTS, BEHAVIOUR. Burning one's own paper fails about 64 times in 100. Secrecy could be uncertain; the burning itself is opposed by nobody.
2. Only a held paper can be destroyed; another's record cannot be got at by this verb. DELIBERATE (the `held_by` conjunct).

### move
**Premise:** A person who is free and able travels to another place and is then there.
**Verdict:** holds up to "is there", breaks at travel cost and at ordinary success. EXECUTES and FORMS.
**Inputs:** `own`. `to` is the referent, formed on a `Haven` place. Conjuncts: a containment path (any shared ancestor, so effectively any rung); the actor may enter (unguarded, own seat, oath or writ; `queries/world_q.py:2686`). Effect declines custody, march-only kinds, a rung not above him, where he already is. Draw: routine, endurance, untrained.
**Outputs:** old `contain` edge closed and new opened at once, `travel_leg` up (`loop/effects_migration.py:45`, `:223`). `travel.moved` / `travel.turned_back` / `travel.blocked`. Location is read by presence, witnessing, larders; legs cut next season's scenes (`decision/budget.py:54`).
**Ran:** hearth to settlement moved. Negatives: same place, a person's rung, a site id, unknown id, detained refused; control unchanged. Failure: stays, one scene lost. Natural: 191/300 turned back. Realm: 1127 offers to individuals, 1 chosen (and turned back).
**Findings:**
1. DEPARTS, BEHAVIOUR. Walking from one's hearth into one's own settlement fails about 64 times in 100 (`material_exec6.py`).
2. DEPARTS, DELIBERATE. Arrival is immediate and distance is free of difference: `route_pricing` ships `off` (`data/fixtures.py:2169`), so every journey is one leg.
3. DEPARTS. A person at body 1 of 1000 travels as anyone does.
4. DEPARTS (E10), BEHAVIOUR. A detained person's refusal carries only `path True`, `audience True`; custody is not named on the event.

### migrate
**Premise:** A person or household moves its home; the old place loses them, the new one gains them.
**Verdict:** holds by hand (EXECUTES); in play breaks at "has a reason and settles". FORMS.
**Inputs:** `own`. `to` formed on a `Settlement`-class place heard of (settlement, community, hearth). Conjuncts: path; may enter; room (`capacity` = dwellings, `queries/world_q.py:2913`). Draw: routine, endurance, untrained, whoever the destination.
**Outputs:** `contain` and `reside` edges re-homed, `travel_leg` (`loop/effects_migration.py:270`). `residence.changed` (Overwhelming/Success), `travel.moved` (Partial: lodged, not settled), `travel.turned_back`, `travel.blocked`, `migrate.refused`. Residence is read by population, capacity, the census; `residence.changed` by the wardship covenant.
**Ran:** hearth to settlement and to an empty hearth worked; full hearth, already home, duchy, person rung, detained refused. Natural: 191/300 turned back. Realm season: 658 offers to individuals, 309 to cohorts; 136 attempts, 135 by cohorts (48 distinct), up to 5 each; 48 refused (room and others), 37 blocked at the door, 35 turned back, 9 lodged, 8 residence changes, 3 net changes of home (`material_forms.py`, `material_migr.py`).
**Findings:**
1. DEPARTS, COMPOSITION. Whole bodies of common people re-home repeatedly in one season, for no stated need: neither row nor formation asks hunger, danger or any push. `cohort_018` went 019, then 020, then back to 018. `migrate` is one of the few verbs a cohort may form (`rosters.yaml: cohort_moves`).
2. DEPARTS, BEHAVIOUR. 58 of the 136 attempts aimed at a hearth, among them a noble's court or hall (`b_s_031_court`, `b_s_018_hall`); the guard refuses some at the door.
3. DEPARTS. An office-holder moves home outside his duchy and keeps the office; a sworn man leaves and the oath stands. No consequence of either (`material_exec6.py`).
4. Finding 1's cause is recorded: H-168 limit (4), "no score reads a destination's room or a motive", and no design document gives a migration motive. Its count of the churn predates the cohort moves; its own cite marks the older "executes only from hand-built acts" premise as superseded in part.
