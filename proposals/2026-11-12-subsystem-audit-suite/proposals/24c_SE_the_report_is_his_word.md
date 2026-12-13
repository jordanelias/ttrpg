# 24c · SE — the report is his word: shaded, withheld, each lap

## Status: PROPOSED

Item: B12c.35 (`workplans/valoria_master_workplan_v12_part28_cont.md`), DESIGN-FIRST. Source: A-116 (J-02 option A's lie and
hidden grain); E-14 (ship the machinery with the design-dependent term absent). Read on the tree at `fed52a4` (B12c.34).
This file is reference (CLAUDE.md §0.05): it decides nothing at runtime, authors no value, and binds a build only once it is
merged (ED-1094). Every number below is a reading of the tree, quoted with where it came from; none is a target.

## 0. What the tree does at `fed52a4`

The control this design keeps is B12c.34's report. What it is, read at the code:

- **MATTER makes the report, true when made.** `loop/matter.py::_stock_report` attaches
  `Observation(rung, "stores:<default_store_kind>", units after)` to the rung's last actorless `stores` write of the barrier.
  At `Fixtures stock_report = "season"` (shipped by B12c.34, `data/fixtures.py:676`; arms `rosters.yaml: stock_reports`:
  `crossing`, `season`, `off`) every such write carries it. The value is the World's: nobody chooses it.
- **WITNESS deposits it to every seat over the rung.** `loop/witness.py:776-786` (v9 IN-22's purview limb) gives each read of an
  actorless Event to every person `world_q.governors_of(w, subject)` lists (`queries/world_q.py:1540`: every live `hold` on an
  Office whose purview reaches the rung, through `state/gate.py::purview_reaches`), under `SEAT_CHANNEL = "post_remit"`
  (`loop/witness.py:78`), whose claim source is `inferred`. The claim has an EMPTY chain. The limb skips any Event with an actor
  (`if not e.observed or actor_of(w, e) is not None`, `:779`), so no act can ride it today.
- **The lord aims at what he holds.** `Fixtures larder_stock_read = "believed"` (`data/fixtures.py:2041`, shipped by B12c.34)
  makes `world_q._larders_reached` judge a larder on the asker's own newest `stores:` claim (through `LedgerReader`) for a seat
  whose `larder_reach` is `report` (`world_q.larder_reach_of`, default `report`; no shipped seat row authors `residence`). The
  fold still judges the World's stock.
- **A lie reaches a lord only through another's `tell` (CR-27).** The `lie` row (`verb_table.yaml:702-754`) is `tell`'s row with
  `lie_said_of`'s false value (`queries/person_q.py:2260`): an amount on a `QUANTITY_STEMS` stem moves one step of
  `told_drift_band` up or down, and the liar's own choice picks one (B11.54). `stores` is a `CELL_STEMS` and a `QUANTITY_STEMS`
  member, so a `stores:` claim can be lied about (read at `fed52a4`). `shortfall:` is not a cell and is never lied about.
  `tell` and `lie` both require the hearer `with` the teller (`world_q` `with` stem, `:7107`: the same place), and `lie`
  proceeds as an `argue` in the room it is told in.
- **How a told false stock ranks in `LedgerReader` (`queries/person_q.py:1782`).** Under a `weigh` the comparator ranks by
  `(support, when, present confidence)`; support is the noisy-OR over distinct origins asserting the same value.
  `teller_weight` (`:3214`) weighs a claim with an empty chain at its present-confidence share (`weigh_confidence` shipped
  `True`), and a told claim at `clamp01(told_weight^hops x relation x record x stake)` times that share. Shipped:
  `told_weight` 0.5, `rank_gain` 0.5, `regard_gain` 0.5, `record_gain` 0.5, `claim_decay` 5 a season of
  `confidence_default` 100 (read from `DEFAULT_FIXTURES` at `fed52a4`). So a one-hop lie about a rung's stores is
  OUTRANKED by the season's `inferred` report from MATTER unless `relation x record` reaches 2 (the one-hop bound
  `teller_weight`'s own docstring states), in which case the two tie on support and the newer wins. At the control, then, a
  lie told to a lord about a larder over which he sits changes his believed level only in that corner, and only until the
  next MATTER report. A town cannot hide grain from him: MATTER tells him the truth every season.
- **Who holds what (B12c.34's own reading, `git show fed52a4`).** At `stock_report = season` none of the 17 issuing
  seat-holders in a seed-0 two-season run holds a `shortfall:<kind>` claim on any rung, only `stores:` claims: the shortfall
  observation rides a drained rung's write and reaches only that rung's governors. Claims by source `inferred` rose
  538/482/439 to 1169/1151/1028 at seeds 0-2 (the deposit's cost). Re-read for this design at `fed52a4`
  (`build_realm(s)`, `populated.run(2, s)`, `PYTHONHASHSEED=0`, seeds 0-2). The holders of a live Office hold were 33/33/33,
  and 30/31/30 of them held a `stores:` claim: 651/675/615 such claims, of which 0 were told (no chain) and 0
  `shortfall:` claims. Seed 2's content hash, `cbdb0aae0a1598eef0e6a6e5299497d2`, equals B12c.34's quoted reading, so
  the tree read is B12c.34's. In seeded play no lord's stock belief has come from anyone's word.
- **Nobody takes the offer up.** Same commit, `aperture 2 s`, seeds 0-2: `requisition` formed/offered 13/11/12, attempted
  0/0/0, so `requisition.taken` from a computed act is 0/0/0 in two seasons (seed 0 at four seasons shows no requisition
  event either). The chooser does not rank the offer high enough to take it. Re-read in the same runs as above: no Event
  of any `requisition.*` kind in `w.log` at seeds 0-2 after two seasons.
- **The scene budget.** `decision/budget.py::budget`: `scene_budget` (5) plus `budget_office_bonus` (1) per live hold, less
  the body and travel penalties, floor 1. `state/carriers.py::Scene.cost`: `PLAIN_COST` 1, `extended_scene_cost` (2) for a
  scene filling more than one slot, plus journey legs; 0 for a scene whose every act is a management order. DELIBERATE
  releases at most `scenes_per_lap` (1) scenes a lap (`loop/deliberate.py:240`: `released < per_lap`, a count of scenes,
  not of cost), over `scene_budget` laps (5). So one act taken in a lap is that lap's whole release, priced or free.
- **Management orders.** `rosters.yaml: management_orders` ships `orders: []`, noted `[BLOCKED: CONTENT -- CL-MGMT's list,
  A-104]`; read as `data/rosters.py::MANAGEMENT_ORDERS` by `Scene.cost` and `decision/choose.py::pack_scenes`
  (`IS-B3-GO-07`, B34.10, `engine/season/tests/test_management_orders.py`). With the list empty every scene is priced.
- **The seats over the settlements (seed 0, `build_realm(0)`, read at `fed52a4`).** 38 settlement rungs; 1 (`set_alt_1`)
  has an Office at its own rung (`off_katepano`, `off_kommerkiarios`, both held). For the other 37, the nearest rung at or
  above that carries a held Office is a duchy for 26, a territory for 10, and none for 1. Every one of the 34 Offices is
  held at boot. `governors_of` lists 0 to 14 persons per settlement.

## 1. The five statements

Each statement is what the build must make true. Each falsifier names the observation that would show the build wrong.

### (1) Who reports: the keeper of the settlement, the holder of its seat

The reporter of a rung `R` is a holder of a live `hold` on an Office sitting at the nearest rung of `ancestry(R)` (at or
above `R`) at which an Office sits: the settlement's own seat where it has one, else the nearest seat above it. This is
`world_q.treasury_above`'s walk with `R` itself included (`07_SE_ground_and_granaries.md` W3-3 already reads the granary of a
seatless settlement as the nearest seat-bearing rung above it). One reader, composed on `ancestry` and the Office table, and
no second walk. A rung with several Offices at its keeping rung has several keepers, and each reports for himself.

The report is an act (AX-1: only a person acts; the seat enters through `Act.via`). The keeper forms it from HIS OWN ledger's
`stores:<default_store_kind>` claim on `R` (AX-2: person-side, no World). He holds that claim because MATTER's report
reaches him (statement 5's arm).

- *Ladder.* The instruction names the holder of the settlement's seat. 37 of 38 seed-0 settlements have no seat of their own,
  and authoring one is content. Step 5 (architecture): the treatment arm must differ from the control only in that the
  report is a person's word. Leaving a seatless settlement unreported would also take every lord's knowledge of 37
  settlements away, and that is a second change. Where content later seats a settlement, the rule reduces to the literal
  one.
- *Falsifier.* A report Event whose actor is not a keeper of its subject rung by the walk above. Or, on a hand-built world
  (a seated settlement under a seated territory, the arm on), a keeper who holds a `stores:` claim on the settlement and is
  offered no report Candidate in a lap.

### (2) To whom: the other seats over the rung, and as his word

The report reaches every person `governors_of(R)` lists except the reporter. That is the relation B12c.34's MATTER report
already uses (UNDECIDED (8)(b) of `_part28.md` read "the seat above" as every seat whose purview reaches the rung; step 4,
precedent; the other reading, the nearest seat only, needs a relay act and is not taken). The route is IN-22's purview limb on
`SEAT_CHANNEL`. J-02 option A's own recommendation is "one more deposit on a channel the engine already has". The build
widens that limb, its one owner in `loop/witness.py`, to admit these governors to the Event of a report row. Today it skips
every Event with an actor. What they receive is the told deposit (the told branch, `_told_items`), not the `inferred` read: a
claim whose chain is `(reporter,)`, graded when read by `teller_weight` like any hearsay.

The report goes at a distance. `tell`'s `with` conjunct (the same place) is NOT the report's hearer clause; the hearer
clause is the seat relation above.

- *Falsifier.* A report's told claim lands in the ledger of a person outside `governors_of(R)`, or lands with an empty chain
  (it would then weigh as firsthand and rank as MATTER's read does). Or a governor other than the reporter lacks it after a
  report whose band transmits.

### (3) Whether it is a management order: not as the tree stands

A report act rides a scene priced by `Scene.cost`, because `rosters.yaml: management_orders` is empty and its membership is
CL-MGMT's content (`[BLOCKED: CONTENT]`, A-104). This design does not add the report to that list. A-104's examples are
commands given down ("assign this", "fire this person", "raise army"), and a report commands nothing. Whether it should be
listed anyway is Jordan's question 1 (§3).

Either way it takes a lap's release. At `scenes_per_lap` 1 a report taken in a lap is that lap's only released scene,
priced or free (`loop/deliberate.py:240`), so a keeper who reported in all 5 laps would do nothing else that season.
"Formed each lap" means the Candidate is offered each lap. How often he TAKES it is his chooser's ranking, never a rule here
(L1: the engine does not decide what he leaves undone).

- *Falsifier.* With `management_orders` empty, a scene carrying only report acts prices 0. Or a report row is added to
  `orders` by this design's build. Or, at `scenes_per_lap` 1, one person has a report and a second scene released in one lap.

### (4) What he may say: his claim, a shaded value, or nothing, and he chooses

- **His claim.** The `stores:` value his own ledger reads for `R` (`said_of`, the true row).
- **A shaded value.** `lie_said_of`'s values for that claim: one step of `told_drift_band` up or down, both formed and his
  choice picking one (B11.54). That is the one owner of a false amount. The design names `told_drift_band` as the shading
  size and does not set it, and it adds no second shading setting (NERS S: one ladder for one quantity). A shaded report
  is a separate row beside the true one, as `lie` sits beside `tell`, and is listed in `rosters.yaml: lie_verbs`, so it is
  formed only while `Fixtures lie_offered` is on (`lie_offered` off is the honest-report control inside the treatment arm).
- **Nothing.** Withholding is not reporting: no third row. A lord kept uninformed holds a stale claim or none, and at
  `larder_stock_read` `believed` a larder he holds no claim on is offered nothing.

What decides among the three is the keeper's own chooser over the formed Candidates. No draw picks whether he lies: a draw
there would be the engine choosing for him.

**The draw that decides whether it lands** is the row's own task draw, copied from `tell`'s row as `lie` copies it. Its
obstacle is `tell`'s row's `difficulty` at control, and a different obstacle is a setting at calibration, not authored here.
At Failure it emits `news.untold` and transmits nothing (the told branch reads only `news.told`). There is no contest at
arrival: `lie`'s `proceeds: conversation … argue` is a contest in the room, and a report has no room.

**The draw that decides whether a shaded value stands** is not the report's. It is the finder's. Under A-109 a concealment is
found by an inquiry drawn under the one opposed rule where a person conceals (`IS-B3-SE-06` (3);
`29_DICE_one_opposed_rule_form_and_tuning.md`). The event half is built: `engine/season/tests/test_finding_what_is_hidden.py`
shows a cover standing against the finder's `reconstruct` roll. The fold catches it without a draw: a requisition aimed at
a believed stock is judged on the World's, and J-02 option A's "a stale report can send men to an empty store" is exactly
that. `queries/person_q.py::record` pairs a firsthand claim against what the reporter said (H-183), and the reporter's later
reports then weigh less. The grain-search half (B12c.10) is HELD, so the opposed draw against hidden grain has no row yet, and
its obstacle is a setting at control.

- *Falsifier.* A report's said value is neither the keeper's own `read` of the claim nor one of `lie_said_of`'s values. Or a
  report forms for a keeper who holds no `stores:` claim on the rung. Or the choice between true, shaded and none is made by
  a draw. Or a shaded report forms with `lie_offered` off.

### (5) The hash arm: B12c.34's report is the control

One setting carries the treatment: a fourth member of `rosters.yaml: stock_reports`, read by `Fixtures stock_report`. Its name
is the build's to give, and this file calls it the keeper arm. At the keeper arm:
- MATTER's `_stock_report` read is deposited to the keepers of the rung (statement 1) only, not to every `governors_of`
  seat;
- the report rows form;
- the seats above learn the rung's stock only by a keeper's report, or by their own sight, travel (`arrival_report`) or a
  `tell`.

Without the narrowing, the lie is nearly inert: §0's ranking puts MATTER's true `inferred` read above a one-hop told value in
every lord's ledger, and the lord could never be kept uninformed. A-116's "can be lied to or kept uninformed" therefore needs
the narrowing (step 3).

- **Control.** `stock_report = "season"` (shipped), the report rows forming no Candidate: the tree at `fed52a4` exactly. The
  build lands HASH EQUAL at the control. B12c.34's readings are seed 0, one season `ba8cf8474bc55124db6978f486448844`, and
  seed 2, two seasons `cbdb0aae0a1598eef0e6a6e5299497d2` (both quoted from `git show fed52a4`). Within the treatment,
  `lie_offered` off is the honest-report control.
- *Falsifier.* At the control arm any content hash differs from `fed52a4`'s. Or, at the keeper arm, a seat-holder who is not a
  keeper of a settlement rung holds a `stores:` claim on it with an empty chain that no sight, arrival or own witnessing
  deposited.

## 2. What this design is not

- **Not the chooser.** That no computed `requisition` is taken (§0) is the chooser's ranking, owned by `decision/` (the
  CHAR/CORE lane), not by this design. A lie-capable report still changes observable state before that is fixed: the
  lord's ledger, and the OFFER (`larders_in_purview` at `believed`: which larders are formed and offered, read in
  `aperture`'s requisition formed/offered counts). What it cannot change until the chooser takes the offer is the outcome:
  a requisition sent to a store that cannot meet it. The same holds for the report rows. Whether keepers take them is the
  chooser's ranking, and if they never do, the keeper arm leaves lords uninformed. That is observable as offers falling to
  0, and it is a chooser finding, not this design's.
- **Not a relay.** A lord who receives a report does not pass it up as a report. His own `tell` and `lie` may pass it on at
  `with`, as they pass on any claim.
- **No value.** The shading size is `told_drift_band`'s. The arrival draw's obstacle is `tell`'s row's at control. The finding
  draw's obstacle is the HELD B12c.10's. No number is set here.

## 3. For Jordan (what the ladder leaves)

1. **Is the report a management order (CL-MGMT's list)?** (a) Listed: a report costs no scene budget (it still takes the lap's
   one release at `scenes_per_lap` 1). Keepers can report routinely, and a lord is misinformed mainly because a keeper
   chose to shade. (b) Not listed (the tree as it stands): a report costs a scene point of a budget near 6, against
   everything else the keeper might do. Lords' knowledge goes stale by the keepers' priorities, and neglect keeps a lord
   uninformed as often as a lie does.

## 4. What the tree could not ground

- The grain-search half (B12c.10, `IS-B3-SE-06`) is HELD, so the opposed draw that finds hidden grain has no row. Statement 4
  names it and does not build on it.
- `teller_weight`'s docstring says `rank` "reads 0 (`H-181`) so it adds nothing yet", while `rank` (`person_q.py:3131`,
  CR-32/B21c.01) now computes ±1 from the ladders. Which holds for a keeper telling a duke in the built realm was not measured.
- What occasions a report Candidate (the question it answers in `questions_for`) is the build's to choose on the existing
  occasion forms. This design names only its referent (the kept rung on which he holds a `stores:` claim).
