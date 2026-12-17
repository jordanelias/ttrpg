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
B27.x landed). Statement (1)'s three links, designed. Reference under CLAUDE.md §0.05: B50.02 is its code.

_(in progress)_
