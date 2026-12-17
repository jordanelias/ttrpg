# 24a · SC/SE · Trade and levy: a market, a toll, a price, a tax (CR-67's design step)

## Status: PROPOSED. This is the design step of CR-67 (workplan v12 B24a.02). ED-1094's merge default approves it unless it is held back. It is reference under CLAUDE.md §0.05: it resolves nothing at runtime, schedules nothing and authors no value.

Lane: SC/SE. Read on the tree at `b858482c7` (B24a.01 landed; Batch B12c **not** landed). Source: CR-67's
v11 entry (`workplans/valoria_master_workplan_v11_part4.md:634-646` at `895dc0731^`): *"no tax or levy verb
exists beyond `requisition` … so a matter about a market, a toll or a tax has no disposal and no party.
Design whether the matter is a motion about the holder of the market or the rung, what the owner's act is,
and whether it needs CR-58's consent conjunct."* ASKS ATTACHED: *"which taxes exist is content, Jordan's,
P11"*. That content is not authored here.

Neighbours, not replaced: `U5d_SE_owed_edits.md` §2 and §7 (the kinds a trade is formed on),
`14_VERBS_MATERIAL_B_stores.md` §3 (class `Market`) and §4 (`requisition`),
`proposals/2026-10-23-subsystem-completion/2026-10-23-subsystem-completion-08-settlements-governance-economy_part2.md`
CP-T08-07 (the `tax` edict, B33.30, HELD), and B40.06 (*The Farm of the Southern Tolls*: the farm takes its
levy with `requisition`).

LEAST CODE (V13-1), for what this design would commit a builder to:
- Rung (1), cut: the per-exchange toll is not designed ((2), (4)).
- Rung (2), a ruling with no code: statements (1) to (4) as verdicts.
- Rung (3), edit single owners in place: the mint route that (1) gates on. Its three links are named in (1).
- Rung (4), reuse what exists: the tax collects through `requisition`, on B33.30's planned `edict`
  carrier; a toll, where one exists, also collects through `requisition`.
- No new verb row, module, roster or second reader.

LAYER (V13-2): binds nothing as written. A build would bind Layer 2 (`engine/season/`) only. It adds no
seam, no import, nothing on the Key substrate and no `.designs` read.

## 0. Premises: what each statement rests on

`[TREE]` means read in code at `b858482c7`. `[PLAN B12c.NN]` means plan text in
`workplans/valoria_master_workplan_v12_part28.md` / `_part28_cont.md`, and carries
`[ASSUMPTION: B12c.NN not landed at this base]`.

| # | premise | ground |
|---|---|---|
| T1 | `rosters.yaml: consent_acts` is ONE list of rung kinds, `rung_kinds: [settlement, territory, province, duchy, realm]`. It is not keyed by verb: the list says which OBJECTS, and a row's cell says which ACTS | `[TREE]` |
| T2 | `give` and `requisition` carry the conjunct `licence` (a `relation` of `subject`, stem `consent`). The refusals are `give.unlicensed` and `requisition.unlicensed`. No other row carries it | `[TREE]` `verb_table.yaml` |
| T3 | `world_q.consented(w, actor, obj)` is true for an object that is not a rung of a listed kind. Otherwise it calls `confirming_resolutions(w, actor, None, obj)` (`world_q.py:5032`), which is true when the actor's **own** held `resolution`s (`held_resolutions`, `:5016`) include one with `terms == obj`, made by a `determine` through any seat. `confirming_resolutions` reads the addressee only when a `conferee` is passed (`:5018`). B24a.01 passes `conferee=None` and `via=None` (`:5011-5013`, `:5032`), so for consent neither the addressee nor the two-seat clause is read | `[TREE]` `queries/world_q.py` |
| T4 | An owner holding a `<verb>.unlicensed` claim has his council's tier stamped as a `convene` referent | `[TREE]` `world_q.matters_awaiting` |
| T5 | `_eff_determine`'s Record disposal mints `resolution {terms: petitioned_seat(.., RECORD_DISPOSAL), to: party}`, **held by the determining actor**. ED-IN-0292 (1) bars minting its hold to anyone else; delivery is a `give` (`loop/effects_information.py:717-730`). `determine`'s subject must be a Person (conjunct `party`). The rows that dispose `Record` are `parliamentary_debate` and `council_of_state` (`arrangements.yaml:353,379`) | `[TREE]` |
| T6 | `world_q.petition_seat` returns a petition's terms **only where they name an Office**. `_eff_open_case` (`:483`) refuses to docket a `hold`/`Record`-disposing row whose petition names no Office. **So no route mints a `resolution` naming a rung.** B24a.01's commit body says the same | `[TREE]` |
| T7 | `exchange`: eligibility `own`, no `referent_class`, no price. `_eff_exchange` makes two `_shift`s, and both amounts come from the act | `[TREE]` |
| T8 | `requisition`: eligibility `["remit:issue", "presence:<rung>"]` (`verb_table.yaml:1247`), `referent_class: Rung`, `difficulty: plain`, refusals keyed per clause including `draw: requisition.failed`. `_eff_requisition` takes `_scaled(amount, res)` into the rung of `Act.via`'s seat. **The draw is already in the tree**; B12c.13 adds the `Larder` class, `stakes`, `regard` and `requisition.resisted` | `[TREE]`; `[PLAN B12c.13]` |
| T9 | None of `tax`, `toll`, `edict`, `levy_due`, `price_of`, `markets_known`, `Market`, `craft` or an `offer` Record kind appears in `engine/` or `modules/` | `[TREE]` grep |
| T10 | A Person carries no stores. `move` writes `Person.travel_leg` and Tenures, never `Rung.stores` | `[TREE]` `state/carriers.py`, `verb_table.yaml` |
| T11 | The `market` of `venues.yaml` is a building, i.e. a `hearth` rung, a kind `consent_acts` does not list | `[TREE]` `venues.yaml` "BUILDINGS — the `hearth` rung" |
| T12 | H-163 limit 3(a) (a governor holds a stock claim of the rung he would take from) is open: *"Limit 3(a) is unlifted"* | `[TREE]` `hole_register.yaml` H-163 |
| T13 | A `resolution` carries exactly `terms` and the addressee, and no expiry. The import refuses any other key set (`data/rosters.py:768-769`) | `[TREE]` |
| T14 | MATTER writes stores every season (`loop/matter.py:596` onward; the stock report on those writes, `:74-89`) | `[TREE]` |
| T15 | `harness/aperture.py` counts Events per kind only (`kind_census`, `:274-290`; the `EMITTED KINDS` block, `:44`). It does not say which rung an Event names or what the actor held | `[TREE]` |
| P14 | `exchange` takes `referent_class: Market`, where `markets_known(w, p)` gives the rungs his own ledger puts positive stores on (**a Market is a class of rungs**). It also takes `distinct: [from, to]` and `exchange_terms` | `[PLAN B12c.14]` |
| P16 | `price_of(w, rung, kind)`, **stored nowhere**. The return is `a2 = a1 × price_of(r2, k1) // price_of(r2, k2)`, scaled by `exchange_terms` | `[PLAN B12c.16]` |
| P17 | Consent to trade is the counterparty's `offer` Record, kind `{at, until}` (`part28.md:448`). HELD: no computed producer | `[PLAN B12c.17]` |
| P25 | `craft` ships in `withheld_verbs` | `[PLAN B12c.25]` |
| P30 | H-163 limit 3(a)'s owner: the stock report every season, and a requisition aimed at the believed stock | `[PLAN B12c.30, .32, .33, .34]` |
| B33 | CP-T08-07's parts (the home entry, `economy_part2.md:29-34`, cited below by that short name for the settlements-governance-economy file named above): the verb `tax` (eligibility `remit:issue`, subject a rung in the seat's purview, `amount` per-mille); the Record kind `edict {kind, at, amount, until}` with `edict_kinds: {tax: {phase_in}}`; one slot per place; collection as the holder's own `requisition`, formed by the `levy_due` question source; compliance `unrest_compliance` at 1000; and the withdrawals (the MATTER reader, `tax.collected`/`tax.withheld`, the `defy` branch). B33.30 is HELD on B12c.34 (`workplans/valoria_master_workplan_v12_part38_cont.md:178`), under the AM-E-18 override (`:180`) | `[PLAN B33.30]` |

## (1) Is the matter a motion about the holder of the market, or about the rung?

**Verdict: the rung.** A trade-and-levy motion is about the rung (the minted `resolution`'s `terms`). The
holder is the motion's **party**: the docketed Person `determine` needs (T5) and the resolution's addressee.
That party is the person who would act: for a tax or a toll, the seat-holder who would collect; for a grant,
the holder who would cede. So "the holder of the market or the rung" is not a choice between two things:
the code gives each a role.

- **Why (ladder step 4, precedent in the tree):**
  - The licence is the rung's. `consented` matches `terms == obj`, where `obj` is the act's subject rung
    (T3), and CR-36's licence for `confer` names the seat, not the nominee.
  - "A market" is a rung in both senses the tree knows: the `market` building is a `hearth` rung (T11),
    and B12c.14's `Market` is a class of rungs (P14, `[ASSUMPTION: B12c.14 not landed at this base]`).
  - A motion about a person would follow him from place to place. The count would then license whatever
    he holds next, which the landed reader refuses.
- **What follows from the landed reader:**
  - The licence stays with whoever holds the Record. A change of holder does not move it.
  - The count covers exactly one rung, not the rungs under it (the RUN below).
  - The count does not expire (T13). While the Record is held, one count licenses every later requisition
    or cession of that rung.
- **What it needs before it can execute: three missing links, not one.**
  1. **The petition's terms.**
     - `petition_seat` reads only an Office (T6). It takes no disposal argument.
     - Besides `petitioned_seat`, it is also called by `_eff_open_case:483` before docketing.
     - Admitting a rung of a `consent_acts` kind for a `disposes: Record` row is therefore an edit at both
       call sites, not only one.
  2. **The arrangement and petition of a computed case.**
     - A computed `open_case`, and a computed filing by `carry`, write the arrangement and the petition as
       `None` (`loop/effects_information.py:460-465`, `:526`, `:570`).
     - So a computed docket item names no row, and `_eff_determine` takes `UNDECLARED_DISPOSAL`
       (`:705-708`), never the Record disposal.
     - Until some source derives which arrangement a computed case is heard under, no computed
       determination mints any `resolution`.
  3. **Delivery to the actor.**
     - The minted resolution is held by the determining actor (T5).
     - `consented` reads only the acting owner's own holds (T3).
     - So the count licenses nothing until the judge `give`s the Record to the man who would act. This
       pass found no computed source of such a `give` (the coordinator's reading; not re-derived here).
  - No B24a item owns these links. B24a.01's body names the route NOT DONE ("only applies once a
    determine can open a resolution; nothing does").
- **FALSIFIER.**
  - (a) A `resolution` whose `terms` names the holder, or a rung above the act's object, licenses his act on
    the object.
    - RUN once at `b858482c7` on `test_sc_consent.py`'s world (throwaway script, not kept):
      - count naming the Duke (the holder), then a requisition of `S`: `requisition.unlicensed`;
      - count naming the duchy `D`, then a requisition of `S`: `requisition.unlicensed`;
      - count naming `S`, then a requisition of `S`: `requisition.taken`.
    - The verdict holds on the tree.
  - (b) Once the three links are built, a `determine` under `parliamentary_debate` mints a licensing
    `resolution` from a petition whose terms name neither an Office nor a listed rung. That would refute
    the route's scope.

## (2) What is the owner's act?

**Verdict: `requisition`, which exists (T8), plus B33.30's planned `tax` edict mint for a tax. No new verb
row.**

| noun | the owner's act | ground |
|---|---|---|
| **a market** | **None.** Trade is the trader's own `exchange` from his own rung (`own`, T7) to a Market rung (P14). The market rung's side is priced by the place (P16). The consent a trade may need is the **counterparty's** `offer` (P17, HELD), a different object from CR-58's council count | `[TREE]` T7; `[PLAN B12c.14, .16, .17]` |
| **a price** | **None.** B12c.16's price is read off stock and need each time, and is stored nowhere (P16). Whether any body may set, cap or fix a price is content: Jordan's, P11, like "which taxes exist". This design authors no such act | `[PLAN B12c.16]`; P11 |
| **a toll** | **Revenue collected through `requisition` on the market's rung**, by a seat-holder whose seat's purview reaches it. B40.06's *Farm of the Southern Tolls* is the plan's one named toll, and its levy is a `requisition` (`workplans/valoria_master_workplan_v12_part43.md:315`). No toll kind and no toll verb | `[TREE]` T8; `[PLAN B40.06]` |
| **a tax** | The seat-holder whose seat's purview reaches the rung **mints a `tax` edict** (B33.30), and **collects it each season by his own `requisition`** (B33.30's `levy_due`). The draw is in the tree; B12c.13 adds `stakes`, `regard` and `requisition.resisted` | `[TREE]` T8; `[PLAN B33.30, B12c.13]` |

- **Not designed: a toll as a per-exchange skim.** A skim taken from each trade at a market needs its own
  verb row:
  - Its eligibility (`own` with `held_by`, the holder's own place) cannot join B33.30's `tax` row
    (`remit:issue` with `purview`), because the typed grammar has no disjunction (`verb_table.yaml:870`).
  - It needs a mint route and emits that this design cannot yet name.
  - It would move stores on an act that is not its holder's, which fails (2)'s falsifier (a) and
    CP-T08-07's P05, "each collection costs an act".
  - **The candidate carrier**, if one is ever built, is B12c.17's `offer {at, until}` (P17). That carrier
    is already a standing term set at a place by its holder. Weighing it is not done here.
- **Not designed: a toll on passage.** A traveller carries no matter (T10), so a road toll has nothing to
  charge.
- **`craft` (P25, withheld)** makes goods a market would trade. It is not a market act: no market reads it
  and it reads no market.
- **One word, two consents.** CR-58's stem is spelled `consent` in `data/requires.py` (T2). B12c.17's
  counterparty conjunct, when it fires, must not reuse that spelling (CLAUDE.md §4, ED-IN-0179).
- **FALSIFIER.**
  - (a) **Two arms after B33.30, on `harness/scarce.governed`, same seed, same seasons.** Arm 1: the holder
    holds a `tax` edict and takes no act. Arm 2: no edict.
    - The levied rung's stores must be equal between the arms at every season.
    - MATTER writes stores in both arms every season (T14), so "unchanged at MATTER" observes nothing. The
      comparison between arms is the observation.
    - A difference refutes "no revenue without the holder's act".
  - (b) A build that collects a tax or a toll with any verb other than `requisition` refutes the verdict.
    That verb would be a second owner of "take a rung's stores into a seat's treasury".

## (3) Does it need CR-58's consent conjunct?

**Verdict, read against the landed shape (T1-T3: one list of rung kinds, a verb-blind stem, `give` and
`requisition` licensed, the two-seat clause waived):**

- **A tax: YES, at no new row.** Its collection is `requisition`, whose cell already carries `licence` (T2).
  - A tax on a rung of a listed kind (settlement and up) is collected only by a seat-holder who holds a
    `resolution` naming that rung.
  - The mint (`tax`) carries no `licence`. Ladder step 5: gate once, where stores move. A second gate on
    the mint would refuse an edict whose every collection is refused anyway, and that collection refusal
    already gives the ruler his reason to convene (T4).
- **A toll: as the rung's kind decides, at no new row.** It is a `requisition`, so the same conjunct applies.
  - A market that is a `hearth` building (T11) is unlisted, and needs no count.
  - A market that is a settlement rung (P14) is listed, and needs one.
- **A market, a price, `exchange`: NO.**
  - `exchange` moves the trader's own stores to a counterparty who consents through B12c.17's `offer`, not
    through a council.
  - A `licence` on it would put every trade at a settlement behind a council's count.
- **Properties of the landed shape this design inherits and does not reopen:**
  - (i) **The count is verb-blind.** One `resolution` naming `S` licenses both a cession of `S` and a
    requisition of `S`: `rung.ceded` in `test_a_cession_without_a_held_resolution_is_unlicensed`, and
    `requisition.taken` in the RUN of (1), from the same `_count` shape.
  - (ii) **The licence is whoever holds the Record.** The addressee is not read (T3).
  - (iii) **The count has no expiry** (T13). It licenses every later requisition or cession of the rung
    while held, so a council that licensed one levy has licensed all of them, and a cession too.
  - All three are B24a.01's recorded assumption, with its own revert.
- **The consequence for computed requisitions** is set out under "For the orchestrator" below.
- **FALSIFIER.**
  - (a) A `requisition` on a listed rung executes with no `resolution` naming it in the collector's hand.
    RUN at `b858482c7` ((1)): `requisition.unlicensed`, so the verdict holds.
  - (b) **True by construction, so not a test of the verdict:** a requisition on an unlisted rung refused
    `*.unlicensed`. `consented` returns true off listed kinds (T3).
    - The falsifier that is not by construction: a toll at a hearth market reads `requisition.unlicensed`
      on the real fold.
    - RUN once at `b858482c7`, throwaway: hearth `Hh` stocked with grain 10, no count held, six act keys:
      four `requisition.taken`, two `requisition.failed` (the draw), never `unlicensed`. The verdict holds.
  - (c) For the consequence below: the aperture cannot observe it (T15), since it counts kinds and not the
    rung kind or the actor's holds. The instrument that can is a one-off script over `w.log` after
    `populated.run` (H-163's own method), not kept. It takes each `requisition.taken` Event whose subject
    rung's kind is in `CONSENT_RUNG_KINDS`, and checks whether its act's actor held a `resolution` naming
    that rung at the act's tick. Any such Event without one refutes the consequence.

## (4) What would a toll and a tax read and write, and which waits on CP-T08-07's MISSING gate?

**A tax** (B33.30's parts as planned, `[PLAN B33.30]`; HELD):
- **mint (`tax`)**
  - Reads: the exercised seat's purview over `at` (the `Basis` `purview` conjunct `requisition` already
    asks), and the slot (no live `tax` edict at `at` held by another).
  - Writes: `Record.exists`, an `edict {kind: tax, at, amount, until}` held by the actor.
  - Emits `tax.levied` or `tax.refused`.
- **collection**
  - `levy_due` reads the holder's own held edict and his newest `stores:<kind>` claim of `at`, and forms a
    `requisition` with:
    - `subject` the edict's `at`;
    - `via` the seat the edict's creating act went through;
    - `amount` = `edict.amount × ramp ÷ 1000 ×` the believed stock.
  - Writes `Rung.stores` ×2 through `_eff_requisition` (T8). The act is subject to `licence` (T2) and the
    band share, with `unrest_compliance` at 1000.
- **WAITS on CP-T08-07's MISSING gate: YES, by the plan's own gating.**
  - B33.30 is HELD until B12c.34 merges with its gate met (`part38_cont.md:178`).
  - The AM-E-18 override (`:180`) gates CP-T08-07 on H-163 limit 3(a), "a governor holds a stock claim of
    the rung he taxes", and says it does not build before that.
  - That limit is open at this base (T12), and its owner is B12c.30-.34 (P30,
    `[ASSUMPTION: B12c.30, .32, .33, .34 not landed at this base]`).
  - The home item's own sizing is not the gate. It names IN-49's fixture requisition amount as the fallback
    where no stock claim is held (`economy_part2.md:32`), so `levy_due` could form a collection without one.
- On a listed rung, the tax **also** waits on (1)'s three links ((3) and the orchestrator section).

**A toll** (a `requisition` on the market's rung, (2)):
- Reads and writes exactly what `requisition` does (T8): purview, stores, `licence`, the draw, and
  `Rung.stores` ×2 into the seat's treasury.
- It has no edict, kind or rate of its own.
- **WAITS on CP-T08-07's MISSING gate: not as CP-T08-07.** A toll needs no `tax` edict. But a computed
  requisition is offered only on a larder `larders_in_purview` returns, and that query is H-163 limit 3(a)
  itself. So in computed play a toll waits on the same limit 3(a), owned by B12c.30-.34. A hand-built act
  executes today.

**Not authored here (content, Jordan's, P11):** which taxes and which tolls exist; every rate and every
`phase_in`; whether any body may set a price.

- **FALSIFIER.**
  - (a) A tax collection moves stores at any rung other than `at` and the seat's treasury. That would refute
    "collection is `requisition`".
  - (b) **The tax's wait.** B33.30 builds and fires a collection in a built realm while B12c.34's gate is
    unmet. That refutes "waits on the HELD trigger".
    - What this falsifier excludes is the plan's order, not a code impossibility: the fallback
      (`economy_part2.md:32`) would let `levy_due` size a collection with no stock claim.
    - So a collection formed on the fallback amount, with the holder holding no `stores:` claim of `at`,
      is the reading that shows the override was bypassed.
  - (c) **True by construction, so not a test:** a toll needing a `tax` edict. The toll has none, (2).
    - The falsifier that is not: after B12c.34, a computed `requisition` on a market rung executes in a
      built realm while every `larders_in_purview` call returns `()`. That would refute "the toll waits on
      3(a)". It is read with B12c.34's own wrapped-query test shape.

## For the orchestrator: a sequencing risk, not a ruling

`consent_acts` lists `settlement` (T1), and no computed route mints a resolution naming a rung ((1)'s
three links). So every computed `requisition` on a settlement will be refused `requisition.unlicensed` as
soon as one is attempted.

- **Today none is attempted.** B24a.01's body reads candidates 11, 11, 6 at seeds 0-2 and 0 attempts.
- **B12c.34 is what makes them attempted.** S15 merges B12c before B24a, and B24a rebases on it. After
  that, the same refusal hits:
  - B12c.34's `requisition.taken` reading;
  - B12c.28's valley `relieve` policy;
  - B40.06 gate 1 ("at least one levy lands in each of three bands");
  - B33.30's tax collection.
- **This is derived from code, not run:** B12c.34 is not on this base. (3)(c) names the instrument that
  can observe it.
- **The two options already on the table:**
  - build (1)'s three links before B12c.34's reading is taken; or
  - ship `consent_acts` as `rung_kinds: []`, B24a.01's own revert, until they exist.

## Which statement is gated on which B12c item

| statement | rests on the tree | gated on (plan text, not landed at this base) |
|---|---|---|
| (1) the rung | T3, T5, T6, T13 (the verdict); T11 | B12c.14 only for "a Market is a class of rungs"; its execution is gated on the three links (no B12c item; unowned) |
| (2) market, price | T7 | B12c.14 (`Market`), B12c.16 (price stored nowhere), B12c.17 (counterparty consent, HELD) |
| (2) toll, tax | T8 | B12c.13 (the draw's columns); B33.30 (`tax`, `levy_due`); B40.06 (the named toll) |
| (3) tax YES, toll by rung kind, exchange NO | T1-T4, T6, T11 | none for the verdict; the orchestrator section reads B12c.34 (and B12c.28, B40.06) |
| (4) tax waits on 3(a) | T12 | B33.30's trigger, B12c.34; B12c.30, .32, .33 (3(a)'s owner) |
| (4) toll waits on 3(a) in computed play | T8, T12 | B12c.30 to .34 |

## (5) The mint route

Workplan v12 B50.01 (DESIGN-FIRST). Read on the tree at `c6d816b2e` (B28.02, B28.04, B28.08, B28.09 and
B27.x landed). This section designs statement (1)'s three links. It is reference under CLAUDE.md §0.05, and
B50.02 is its code. Every reading below came from a throwaway `PYTHONHASHSEED=0` script, run once and not
kept. The hand-built world is `test_sc_consent.py`'s (`test_u7_remit._world`: the Duke `p_high` holds
`off_duke`, rung `D`, granting `confer`, `convene`, `determine`, `dispatch` and `issue`, and stands in the
settlement `S`). The built realm is `boot.realm.build_realm(0)`, read before any season runs.

### Premises read at `c6d816b2e`

| # | premise | evidence |
|---|---|---|
| M1 | `petition_venue` returns `(venue, FALLBACK_ROW)` and nothing else (`world_q.py:780-792`). `FALLBACK_ROW` is `determine`'s last `proceeds` entry (`:753`), `arbitration`, which `disposes: oblige`. **No room's row disposes `Record`.** | built realm: over the 17 `issue`-granting seats (16 holders), for the first settlement in each seat's purview, `petition_venue(w, holder, <settlement>)` returns `arbitration` 15 times and `None` 2 times (`off_katepano`, `off_kommerkiarios`). `parliamentary_debate` and `council_of_state` both read `admits_petition: True` (`close: bench`) |
| M2 | After `requisition.unlicensed`, the refused owner's question forms **no `petition`, `carry` or `open_case`**. `petition` forms only on `Complaint` (`complaints_held`, `:7196`: a shortfall where he stands, a covert deed's doer; plus `aggrieved` and the gathering), and the `unlicensed` claim stamps no `Complaint` | hand-built world: the Duke's `requisition` of `S` returns `['requisition.unlicensed']`, and his ledger then holds `('requisition.unlicensed', 'S')`. The new `(verb, subject)` pairs in `opening_set` after the refusal are `convene` on `D` and `S`, `move` on `D` and `S`, `requisition` on `S`, and the shared-`Rung`-class verbs on `S` (`conceal`, `create_record`, `forge`, `knot`, `reconstruct`, `surveil`, `survey`, `utter`). `petition`/`carry`/`open_case` pairs: none. `matters_awaiting` = `('D',)` |
| M3 | `_eff_carry` dockets the petition's `terms` as the matter (`petition_matter`, `effects_information.py:649`). For a petition naming a rung, the matter is the rung. `determine`'s `party` conjunct needs a Person, and so does `may_determine`'s conjunct 2 (`gate.py:1052`, `party not in w.persons`). `undated_matters` and `slot_for` place persons only | `petition_matter(w, pet_S)` = `'S'`. `may_determine(w, p_high, off_duke, 'S', 'parliamentary_debate')` = `False`. Built realm: no bench seat admits any listed settlement as a party (0 of 17 tried) |
| M4 | With the petitioner as the party, a polity bench admits every owner who has a room, **except the realm's head** | built realm: for 13 of the 14 holders who get a room, some bench `may_determine` them under `parliamentary_debate`. For `p_npc_020` (holder of `off_king` and `off_duke_valorsmark`) no bench does: the polity benches that reach where he stands are his own two, and conjunct 2 refuses a judge determining his own cause. Hand-built world: `may_determine(.., party=p_high)` = `False`, and `party=p_mid` = `True` |
| M5 | A judge holds what his own determination mints (ED-IN-0292 (1), `effects_information.py:836-847`). Six built-realm seats grant both `determine` and `issue`: `off_cardinal_justice`, `off_confessor`, `off_duchess_hafenmark`, `off_duke_valorsmark`, `off_duke_varfell` and `off_king` | hand-built world: a `resolution {terms: S}` whose creating act is the Duke's `determine` through `off_duke`, held by him. `issuing_seat` = `off_duke`. `confirming_resolutions(w, Duke, None, 'S')` = `('res_self',)`, and his `requisition` of `S` through `off_duke` returns `['requisition.taken']`. `confirming_resolutions(w, Duke, 'off_duke', 'S')` = `()`. CONTROL: the count made through `off_dicastery`, read with `via='off_duke'`, = `('res_S',)` |
| M6 | `issuer_of(w, rid)` (`world_q.py:350`) is the one owner of *the person who made a Record* (the creating act's actor) | read |
| M7 | `data/arrangements.py::determining_arrangement()` (`:512`) is the one owner of *the polity's deliberating row*: `PREFERRED_ARRANGEMENT = "parliamentary_debate"`. It is read by the breakdown clock and the vassal occasion. CR-36's precedent: `off_parliamentary_clerk` is "named by a body (a determination under `parliamentary_debate` mints the `resolution`)" (`offices.yaml:347`) | `determining_arrangement()` = `parliamentary_debate` |
| M8 | The `consent` stem's branch is `queries/world_q.py::WorldReader.read` (`:8642`), not `data/requires.py`. `WorldReader` holds `(w, actor, waived)` and no `via` (`:8431`). It is built for the fold at `loop/resolve.py:485` as `WorldReader(w, a.actor, something_new(w, a))`, which is how `_waived` already threads one act-derived fact in | read |

### (5.1) Which computed act dockets a rung-naming petition, and which room hears it (UNDECIDED (1))

**Verdict: (A)'s shape, the refused owner's own `petition`, carried. The text as written fails on this
base, and it changes in three places.**

- **Where (A) fails.** Its conjunct admits a rung-naming petition "only by a room whose row disposes
  `Record`". No room's row does (M1), so the conjunct would refuse every such petition (`carry.refused`), and
  the route would stay dead. (A) also assumed a producer that does not form (M2).
- **(a) The producer.** `complaints_held` (`world_q.py:7196`) is the one owner of *what a person may
  petition about*. It gains a third kind: the rungs his own ledger says he was refused for want of a count
  and still lacks.
  - That set is computed today inside `matters_awaiting` (`:6670-6672`, the `lacking` list).
  - It is factored out into one reader, which both `matters_awaiting` and `complaints_held` call. No rule is
    written twice.
  - `unfiled_matters` then keeps the existing rule: a rung he has filed, and his lord still holds unanswered,
    is not raised again.
  - The `governor` term in `questions_for` (`:8295`) already fires beside any complaint, so `petition`
    forms on the rung and is addressed to his nearest lord (`petition_addressee`).
  - `carry` already forms on a held petition (`referent_class: Record.petition`).
  - Ladder step 4: the precedent is B25.05, where a shortfall complaint is the occasion for a petition.
- **(b) The row.** `petition_venue` takes the petition. For a petition whose `terms` is a rung of a listed
  kind, the row is `determining_arrangement()` (M7). It is admitted only where that row's `disposes` is
  `RECORD_DISPOSAL` and its `admits_petition` is true. Both are data reads, and neither names a verb or a rung
  kind, so there is no scripting drift.
  - If either read fails, there is no room (`carry.refused`).
  - Every other petition keeps `FALLBACK_ROW`, exactly as B28.04 shipped it.
  - Ladder step 4: M7's two precedents choose `parliamentary_debate` over `council_of_state`.
    `[ASSUMPTION; medium; Jordan to correct; revert: council_of_state, the closed floor]`.
  - B28.04's named revert, a `venue: arrangement` map, is not taken. It is a new key, and no venue
    distinguishes the two rows.
- **(c) The bench test of the walk, for that row only.** A rung is a room for a rung-naming petition only if
  some bench seat sits there whose holder `may_determine`s the **party** (5.3) under that row
  (`state/gate.py::may_determine`, the one owner).
  - This one call carries the authority conjunct (the row is `polity`) and conjunct 2: a man's own bench is
    no room for his own cause.
  - Without it the walk names a room that refuses every determination. M4's head, and any duke standing in
    his own duchy, would dock at a bench where only he sits. The dead item would then block any other matter
    naming him until it lapses (`docketed`'s decline).
  - The order of evaluation has no cycle: the petition's `terms` gives the row, the row gives the party
    (5.3), and then the walk runs with that party.
  - B28.04's walk is otherwise unchanged: the carrier's place first, then up, skipping a venue that already
    determined the matter.
- **The path, and how far it is read.** Every step names a shipped object.
  - The refusal's claim reaches his ledger through WITNESS. Then `complaints_held` (edited) and `petition`
    (exists). B28.02 may hand the petition to the lord. Then `carry` (exists), `petition_venue` (edited) and
    the docket item naming `parliamentary_debate` and the party.
  - The sitting follows from `carried_slot`, or from `matters_awaiting`'s docket stamp and `convene`. Then
    `determine` and the Record site (exists, (5.2)), the judge's `give` (B28.02), and `consented`.
  - Read in code up to the docket item. That a bench's `determine` then forms and draws at that sitting is
    **asserted, not run here**. It is B50.03's eight-season reading (refused, convened, counted, taken).
- **(B) is rejected.** The convening writes nothing a determination can read.
  - A matter written onto the slot has no petition, so `petitioned_seat` has no `terms` to name the rung. The
    rung would need a second key on the Date: a second owner of the count's object.
  - The convener's own seat is the bench of his own sitting, and conjunct 2 refuses him as party.
  - Ladder step 5: (A) composes on owners that already exist. (B) adds a key nothing else reads.
- **FALSIFIER.**
  - (a) After B50.02, on the hand-built world, the Duke's `requisition.unlicensed` on `S`, witnessed, makes
    `opening_set` form a `petition` whose `subject` is `S`.
    - CONTROL: a refused act on the hearth `Hh` (an unlisted kind) leaves no `unlicensed` claim, and no
      petition forms on `Hh`.
  - (b) A `carry` of a petition naming `S` writes an item naming `parliamentary_debate`. A petition naming a
    person or `Hh` writes `arbitration`, as today.
  - (c) The walk never names a venue where the party could only judge himself. On the built realm,
    `p_npc_020`'s carry of a petition naming one of his settlements is `carry.refused` (M4), and no item is
    docketed at `duchy_valorsmark`.
  - Any of the three failing refutes (5.1).

### (5.2) `petition_seat`'s widening, link (a)

**Verdict: as the plan reads it.**

- `petition_seat(w, petition, disposes=SEAT_DISPOSAL)` returns the `terms` where they name an Office, as
  today.
- For `disposes == RECORD_DISPOSAL` **only**, it also returns a `terms` that is a rung of a kind
  `CONSENT_RUNG_KINDS` lists.
- *"A rung that needs a count"* is factored out of `consented` (`:5681`) into one predicate, which both
  readers call.
- The call sites:
  1. `petitioned_seat` passes its own `disposes`. Its four default callers (`judging_set`,
     `declared_votes_by_member`, the `bench` stem, the seat-filling arm of `_eff_determine`) still read an
     Office alone.
  2. `_eff_open_case`'s `PETITIONED_DISPOSALS` decline (`effects_information.py:521`) passes
     `ARRANGEMENTS[arrangement]["disposes"]`.
  3. B27.11's `disposes_to: petition` site (`:827`, an `oblige` row) keeps the default.
  4. `petition_venue` (5.1 (b)) asks it at `RECORD_DISPOSAL`, not for an Office (a carried nomination is not
     this item's).
- **FALSIFIER.**
  - (a) A hand-built `open_case` under `election` (`disposes: hold`) with a petition naming `S` is declined
    (`NO_CHANGE`), and `petitioned_seat(w, party)` is `None`. A `hold`-disposing row still reads an Office
    alone.
  - (b) Statement (1)'s FALSIFIER (b): under `parliamentary_debate`, a petition naming `Hh` or a person is
    declined at `_eff_open_case`, and no `resolution` is minted.
  - (c) CONTROL: under `parliamentary_debate`, a petition naming `S` is docketed, and a Success-band
    `determine` mints `{terms: S, to: [party]}` into the judge's hand.

### (5.3) The party, and who receives the count, link (c) (UNDECIDED (3))

**[ENTRY]** `may_determine`'s *"the party's home"* does not admit a rung (M3). **So the docketed party is the
petitioner. The rung rides the petition's `terms`, as an Office does for a nomination.**

- **The edit is the carried matter, not `_eff_determine`.**
  - Where the room's row `disposes` a `PETITIONED_DISPOSALS` kind (a data read), the matter is
    `issuer_of(w, petition)` (M6), the petition's maker.
  - Otherwise the matter is `petition_matter`, as today: an accusation still dockets the accused.
  - One reader answers it. `_eff_carry`, `petition_venue` and the draw's room term ask that reader, so the
    room the draw weighs is the room the effect docks at. The draw's room term is
    `seam/wrappers/sigma.py::_room_carried_to`, `:1593-1594`, the second caller of `petition_venue` today.
  - The maker is used, not the carrier, because a petitioner may `give` his petition to its addressee
    (B28.02's occasion), and a lord who carries it is not the man the count serves.
  - The walk's bench test (5.1 (c)) is asked of that party.
- **(A) holds, with no edit at the Record site.**
  - With the party equal to the petitioner, the existing write `{terms: petitioned_seat(.., RECORD_DISPOSAL),
    addressee: party}` (`:843-846`) already addresses the petitioner (A-38; B27.11's `disposes_to: petition`
    is the precedent).
  - The mint stays in the judge's hand (ED-IN-0292 (1)).
  - B28.02's `delivery_sourced` occasion forms the judge's `give` of it to the addressee.
- **(B) is rejected.** "The owner presides and determines himself" is refused by `may_determine` conjunct 2
  (M4: `party == actor` reads `False`). Reaching it would mean editing the gate. Ladder steps 3 and 5.
- **Limits named, not designed** (each is an existing owner's rule, read here):
  - `docketed` declines a second item for one person. A petitioner whose person is already a matter (accused,
    or awaiting another count) cannot carry until it clears.
  - `_determined_at` is keyed on the matter. After one count at a venue, his next rung-naming petition goes
    up a rung.
  - `give`'s `with` conjunct needs the petitioner where the judge is.
- **FALSIFIER.**
  - (a) A minted count whose addressee is not the petition's maker refutes the verdict. So does one held,
    after `_eff_determine`, by anyone but the determiner.
  - (b) A `carry` by a holder who did not make the petition docks the carrier.
  - (c) CONTROL: an accusation (terms a person) carried after B50.02 still docks the accused under
    `arbitration`.

### (5.4) The two-seat clause (UNDECIDED (2))

**[ENTRY]** **Yes: on this base, an owner can mint the count through the seat he requisitions by** (M5).

- A judge whose bench seat also grants `issue` (six such seats on the built realm, the King's duchy seat
  among them) holds the count his own determination mints.
- With `via` `None`, that count licenses his `requisition` through that same seat. The probe shows
  `requisition.taken`.
- **So (B) lands in B50.02:**
  - `consented(w, actor, obj, via=None)` passes `via` to `confirming_resolutions`.
  - `WorldReader` takes the act's `via` at its construction in `loop/resolve.py:485`, beside
    `something_new` (M8's precedent).
  - The `consent` branch (`world_q.py:8642`) passes `self._via`.
  - `matters_awaiting` keeps `via=None`, because the occasion has no act. A judge-owner who holds only his own
    count is refused and is not re-stamped until he gives it away. Named, not designed.
- **Cost on the intended route: none.**
  - The petitioner is never his own judge (conjunct 2), and a seat has one holder. So at the mint the
    counting seat is never one he holds.
  - (B) refuses him only if he later comes to hold that seat.
  - A cession (`give`, `own`-eligible) carries no `via`, and its clause stays waived, as today.
- **What (B) does not close.** The judge's licence through **another** seat he holds: `p_npc_020` counts
  through `off_duke_valorsmark` and requisitions through `off_king`.
  - That is statement (3)'s property (ii), *the licence is whoever holds the Record*. This design inherits
    it and does not reopen it (ladder step 3).
  - Its revert, `consented` reading the addressee (`conferee=actor`), is Jordan's to take.
- **FALSIFIER.**
  - (a) After B50.02, M5's probe gives `requisition.unlicensed` (a count through `off_duke`, a requisition
    through `off_duke`).
    - CONTROL: the count through `off_dicastery` still gives `requisition.taken`.
  - (b) Statement (3)'s FALSIFIER (a) still holds: no count licenses a requisition by a man who holds none.

### (5.5) What this design does not do

- It adds no expiry of a count (T13), and `consented` reads no addressee. Statement (3)'s properties (i) to
  (iii) stand.
- It adds no new verb row, roster, module, Record kind, fixture or Date key (V13-1).
- It does not touch `_eff_convene`, `may_determine`, `_mint_document` or `_eff_determine`'s Record site.
- It authors no value (P11).
- **A content consequence, not a design choice** (B50.03 will read it): the realm's head is unlicensable on
  the built realm.
  - No polity bench but his own reaches where he stands (M4), so he can never be a party to a count. Every
    requisition he makes on a listed rung stays `requisition.unlicensed`.
  - Exempting him by name is scripting drift. The fix is content: which seats grant `determine`
    (`offices.yaml`), or `consent_acts`' list (Jordan's, P11).
- **UNDECIDED (4) stays (B): no gate into the consumers.**
  - On this tree, `consented`, `petition_seat`, `petitioned_seat`, `petition_venue` and `complaints_held`
    are called only from `queries/world_q.py`, `loop/effects_information.py` and
    `seam/wrappers/sigma.py`, and every one of those callers is listed below.
  - B12c.34, B12c.28, B33.30 and B40.06 read the licence's outcome, and none of them reads these symbols.
  - The order risk under "For the orchestrator" stands as written there.
- **FALSIFIER:** `git diff --stat` of B50.02 names a new module, a roster, a verb row, a Record kind or a
  Date key.

### For B50.02's builder: the edits, by owner

| owner | edit | moves |
|---|---|---|
| `queries/world_q.py` | factor *a rung that needs a count* out of `consented`; factor the `lacking` set out of `matters_awaiting` | refactor |
| `queries/world_q.py::petition_seat` | gains `disposes` (default `SEAT_DISPOSAL`); at `RECORD_DISPOSAL` also a rung that needs a count | (5.2) |
| `queries/world_q.py::petitioned_seat` | passes its `disposes` to `petition_seat` | (5.2) |
| `queries/world_q.py::complaints_held` | adds the `lacking` rungs | (5.1) (a) |
| `queries/world_q.py` | one reader of the carried matter: `issuer_of` where the row disposes a `PETITIONED_DISPOSALS` kind, else `petition_matter` | (5.3) |
| `queries/world_q.py::petition_venue` | takes the petition in place of the matter, and reads the party through the reader above; for a rung-naming petition the row is `determining_arrangement()`, admitted where it disposes `Record` and admits petitions, and the walk's bench test is `may_determine` of the party under that row | (5.1) (b), (c) |
| `queries/world_q.py::consented`, `WorldReader.__init__`, `WorldReader.read`'s `consent` branch | `via` threaded through to `confirming_resolutions` | (5.4) |
| `loop/resolve.py:485` | passes `a.via` to `WorldReader` | (5.4) |
| `loop/effects_information.py::_eff_open_case` (`:521`) | passes the row's `disposes` to `petition_seat` | (5.2) |
| `loop/effects_information.py::_eff_carry` | the matter comes from the one reader above; passes the petition to `petition_venue` | (5.3) |
| `seam/wrappers/sigma.py::_room_carried_to` (`:1593-1594`) | passes the petition to `petition_venue`, so the draw's room is the effect's | (5.3) |
| `engine/season/tests/test_sc_consent.py` | the falsifiers (5.1) to (5.4) (game-state, SC lane). A hand-planted petition needs a logged creating Event, as `_count` plants one: without it `issuer_of` reads `None` and the carry is declined | |

Departures from the plan's B50.02 text:
- `_eff_determine`'s Record site is **not** edited (5.3).
- `complaints_held`, `_eff_carry`, `seam/wrappers/sigma.py::_room_carried_to` and `loop/resolve.py`
  **are** edited (5.1, 5.3, 5.4).
- The stem's branch lives in `queries/world_q.py`, not `data/requires.py` (M8).
