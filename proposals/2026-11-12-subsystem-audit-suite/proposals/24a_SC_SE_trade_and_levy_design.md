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
- Rung (2), a ruling with no code: statements (1), (3) for the tax, and the price half of (2).
- Rung (3), edit a single owner in place: the mint route (1) gates on (`world_q.petition_seat`).
- Rung (4), reuse what exists: tax and toll both use B33.30's `edict` carrier, and the tax collects
  through `requisition`.
- New: one `edict_kinds` member (`toll`) and one per-mille term at the one place the exchange computes its
  return (B12c.16's).
- No new verb row, module, roster or second reader. Rough size: about 10 lines beyond B33.30 and B12c.16
  (an estimate, not measured).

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
| T3 | `world_q.consented(w, actor, obj)` is true for an object that is not a rung of a listed kind. Otherwise it is true only when `confirming_resolutions(w, actor, None, obj)` finds a held `resolution` with `terms == obj`, made by a `determine` through any seat. A `via` of `None` waives the two-seat clause, and the addressee is not read | `[TREE]` `queries/world_q.py` |
| T4 | An owner holding a `<verb>.unlicensed` claim has his council's tier stamped as a `convene` referent | `[TREE]` `world_q.matters_awaiting` |
| T5 | `_eff_determine`'s Record disposal mints `resolution {terms: petitioned_seat(.., RECORD_DISPOSAL), to: party}`, held by the determining actor. `determine`'s subject must be a Person (conjunct `party`). The rows that dispose `Record` are `parliamentary_debate` and `council_of_state` | `[TREE]` `loop/effects_information.py:717-730`; `verb_table.yaml`; `arrangements.yaml:353,379` |
| T6 | `world_q.petition_seat` returns a petition's terms **only where they name an Office**. `_eff_open_case` (`:483`) refuses to docket a `hold`/`Record`-disposing row whose petition names no Office. **So no route mints a `resolution` naming a rung.** B24a.01's commit body says the same | `[TREE]` |
| T7 | `exchange`: eligibility `own`, no `referent_class`, no price. `_eff_exchange` makes two `_shift`s, and both amounts come from the act | `[TREE]` |
| T8 | `requisition`: eligibility `remit:issue`, `referent_class: Rung`, `difficulty: plain`, refusals keyed per clause including `draw: requisition.failed`. `_eff_requisition` takes `_scaled(amount, res)` into the rung of `Act.via`'s seat. **The draw is already in the tree**; B12c.13 adds the `Larder` class, `stakes`, `regard` and `requisition.resisted` | `[TREE]`; `[PLAN B12c.13]` |
| T9 | None of `tax`, `toll`, `edict`, `levy_due`, `price_of`, `markets_known`, `Market`, `craft` or an `offer` Record kind appears in `engine/` or `modules/` | `[TREE]` grep |
| T10 | A Person carries no stores. `move` writes `Person.travel_leg` and Tenures, never `Rung.stores` | `[TREE]` `state/carriers.py`, `verb_table.yaml` |
| T11 | The `market` of `venues.yaml` is a building, i.e. a `hearth` rung, a kind `consent_acts` does not list | `[TREE]` `venues.yaml` "BUILDINGS — the `hearth` rung" |
| T12 | H-163 limit 3(a) (a governor holds a stock claim of the rung he would take from) is open: *"Limit 3(a) is unlifted"* | `[TREE]` `hole_register.yaml` H-163 |
| P14 | `exchange` takes `referent_class: Market`, where `markets_known(w, p)` gives the rungs his own ledger puts positive stores on (**a Market is a class of rungs**). It also takes `distinct: [from, to]` and `exchange_terms` | `[PLAN B12c.14]` |
| P16 | `price_of(w, rung, kind)`, **stored nowhere**. The return is `a2 = a1 × price_of(r2, k1) // price_of(r2, k2)`, scaled by `exchange_terms`. `a2 = 0` refuses | `[PLAN B12c.16]` |
| P17 | Consent to trade is the counterparty's `offer` Record. HELD: no computed producer | `[PLAN B12c.17]` |
| P25 | `craft` ships in `withheld_verbs` | `[PLAN B12c.25]` |
| P30 | H-163 limit 3(a)'s owner: the stock report every season, and a requisition aimed at the believed stock | `[PLAN B12c.30, .32, .33, .34]` |
| B33 | CP-T08-07's six parts: the verb `tax` (eligibility `remit:issue`, subject a rung in the seat's purview, `amount` per-mille); the Record kind `edict {kind, at, amount, until}`; `edict_kinds: {tax: {phase_in}}`; one slot per place; collection as the holder's own `requisition`, formed by the `levy_due` question source; `unrest_compliance` at 1000. HELD until B12c.34 | `[PLAN B33.30]` `workplans/valoria_master_workplan_v12_part38_cont.md:178-181` |

## (1) Is the matter a motion about the holder of the market, or about the rung?

**Verdict: the rung.** A trade-and-levy motion is about the rung (the minted `resolution`'s `terms`). The
holder is the motion's **party**: the docketed Person `determine` needs (T5) and the resolution's addressee.
That party is the person who would act:
- for a tax, the seat-holder who would collect;
- for a toll, the holder of the market rung;
- for a grant, the holder who would cede.

So "the holder of the market or the rung" is not a choice between two things: the code gives each a role.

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
- **What it needs before it can execute:** a route that mints a `resolution` naming a rung. None exists:
  `petition_seat` reads only an Office, and `open_case` refuses the rest (T6).
  - The edit is one, at its single owner: `world_q.petition_seat` (and `petitioned_seat`'s `RECORD_DISPOSAL`
    call) should admit, for a `disposes: Record` row only, terms naming a rung of a `consent_acts` kind.
  - The other callers keep their Office-only reading. A rung-term resolution never matches a seat, so
    `confer`'s `nomination` and `vacancies` cannot misread it.
  - No B24a item owns this edit. B24a.01's body names it NOT DONE ("only applies once a determine can open
    a resolution; nothing does").
- **FALSIFIER.**
  - (a) A `resolution` whose `terms` names the holder, or a rung above the act's object, licenses his act on
    the object.
    - RUN once at `b858482c7` on `test_sc_consent.py`'s world (throwaway script, not kept):
      - count naming the Duke (the holder), then a requisition of `S`: `requisition.unlicensed`;
      - count naming the duchy `D`, then a requisition of `S`: `requisition.unlicensed`;
      - count naming `S`, then a requisition of `S`: `requisition.taken`.
    - The verdict holds on the tree.
  - (b) Once the mint route is built, a `determine` under `parliamentary_debate` mints a licensing
    `resolution` from a petition whose terms name neither an Office nor a listed rung. That would refute
    the route's scope.

## (2) What is the owner's act?

**Verdict: two acts, both already owned. No new verb row.**
- The **edict mint**: B33.30's row, which this design uses for both tax and toll.
- **`requisition`**, which exists (T8).

Taking each noun in the title:

| noun | the owner's act | ground |
|---|---|---|
| **a market** | **None.** Trade is the trader's own `exchange` from his own rung (`own`, T7) to a Market rung (P14). The market rung's side is priced by the place (P16). The consent a trade may need is the **counterparty's** `offer` (P17, HELD), a different object from CR-58's council count | `[TREE]` T7; `[PLAN B12c.14, .16, .17]` |
| **a price** | **None.** B12c.16 stores no price: `price_of` is read off stock and need each time (P16). A motion to fix or cap a price has nothing to write, so it is not designed: a price assize needs a stored price, which B12c.16's "stored nowhere" rules out. The holder's levers on what a trade at his place returns are the toll (below) and his stock | `[PLAN B12c.16]` |
| **a toll** | The holder of the market rung **mints an `edict` of kind `toll` at that rung**. B33.30's carrier gains one `edict_kinds` member. The toll has no collection act: the exchange's own return reads it ((4)) | this design, on `[PLAN B33.30]` |
| **a tax** | The seat-holder whose seat's purview reaches the rung **mints a `tax` edict** (B33.30), and **collects it each season by his own `requisition`** (B33.30's `levy_due`). Precedent: B40.06's revenue farm collects by `requisition`, with no levy verb. The draw is in the tree; B12c.13 adds `stakes`, `regard` and `requisition.resisted` | `[TREE]` T8; `[PLAN B33.30, B12c.13]` |

- **`craft` (P25, withheld)** makes goods a market would trade. It is not a market act: no market reads it
  and it reads no market. Nothing here depends on it.
- **The reader of the new row data, named as the plan's falsifier asks:**
  - The `toll` member is read at exactly one site: the exchange's return (B12c.16's `price_of` caller in
    `_eff_exchange`).
  - The B33.30 row then takes an edict `kind` from `edict_kinds` instead of only `tax`. That is an edit to
    B33.30's row, named here, not a new row. Its name stays B33.30's to choose.
- **One word, two consents.** CR-58's stem is spelled `consent` in `data/requires.py` (T2). B12c.17's
  counterparty conjunct, when it fires, must not reuse that spelling (CLAUDE.md §4, ED-IN-0179). Otherwise
  "consent" names two conjuncts that read different carriers.
- **FALSIFIER.**
  - (a) A tax or toll moves stores without an act by its holder that season, for example at MATTER. That
    would break `04` F.18 ("a MATTER payment would be a fourth clock"). After B33.30, read it on
    `harness/scarce.governed`: an edict held and no act leaves every store unchanged at MATTER.
  - (b) A build that collects a tax with any verb other than `requisition` refutes the verdict. That verb
    would be a second owner of "take a rung's stores into a seat's treasury".
  - (c) A market holder with no edict changes the return of an exchange at his rung. The return must equal
    B12c.16's par reading exactly.

## (3) Does it need CR-58's consent conjunct?

**Verdict, read against the landed shape (T1-T3: one list of rung kinds, a verb-blind stem, `give` and
`requisition` licensed, the two-seat clause waived):**

- **A tax: YES, at no new row.** Its collection is `requisition`, whose cell already carries `licence` (T2).
  - A tax on a rung of a listed kind (settlement and up) is collected only by a seat-holder who holds a
    `resolution` naming that rung.
  - The mint (`tax`) carries no `licence`. Ladder step 5: gate once, where stores move. A second gate on
    the mint would refuse an edict whose every collection is refused anyway, and that collection refusal
    already gives the ruler his reason to convene (T4).
- **A toll: not by mechanism; content if wanted.**
  - Its only act is the edict mint, which writes `Record.exists` and moves no store.
  - Gating it would put `licence` on the mint's cell: zero code, since the stem is verb-blind.
  - But which acts need a count is content (Jordan's, P11, CR-58's ASKS ATTACHED), and B24a.01 authored
    only the rows the plan rules (a cession, a requisition). The toll mint ships ungated. Ladder step 4,
    precedent: B24a.01 authored no further row.
- **A market, a price, `exchange`: NO.**
  - `exchange` moves the trader's own stores to a counterparty who consents through B12c.17's `offer`, not
    through a council.
  - A `licence` on it would put every trade at a settlement behind a council's count.
- **Two properties of the landed shape this design inherits and does not reopen:**
  - (i) **The count is verb-blind.** One `resolution` naming `S` licenses both a cession of `S` and a
    requisition of `S`: `rung.ceded` in `test_a_cession_without_a_held_resolution_is_unlicensed`, and
    `requisition.taken` in the RUN of (1), from the same `_count` shape. A council that licenses a levy
    has licensed a cession too.
  - (ii) **The licence is whoever holds the Record.** The addressee is not read (T3).
  - Both are B24a.01's recorded assumption, with its own revert.
- **A consequence of the landed shape. Derived from code; not run, because its trigger B12c.34 is not on
  this base:**
  - `settlement` is listed, and no route mints a rung-naming resolution (T6). So every computed
    `requisition` on a settlement is refused `requisition.unlicensed` once one is attempted.
  - At this base none is attempted. B24a.01's body reads candidates 11, 11, 6 at seeds 0-2 and 0 attempts.
  - B12c.34 is the item that makes them attempted. B24a rebases on B12c (S15's merge order), so afterwards
    these all read the same refusal on settlement rungs:
    - B12c.34's `requisition.taken` reading;
    - B12c.28's `relieve` policy;
    - B40.06 gate 1 ("at least one levy lands in each of three bands");
    - B33.30's collection.
  - The tax of this design is therefore unlicensable in computed play until (1)'s mint route exists, or
    until `consent_acts` ships `[]` (B24a.01's own revert).
- **FALSIFIER.**
  - (a) A `requisition` on a listed rung executes with no `resolution` naming it in the collector's hand.
    RUN at `b858482c7` ((1)): `requisition.unlicensed`, so the verdict holds.
  - (b) A toll mint is refused `*.unlicensed` while `licence` sits only on `give` and `requisition`. That
    would refute "the toll is ungated".
  - (c) After B12c.34 and B24a's rebase: `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 s`,
    s = 0-2, shows `requisition.taken` above 0 on a settlement rung whose collector holds no resolution
    naming it. That would refute the consequence above.

## (4) What would a toll and a tax read and write, and which waits on CP-T08-07's MISSING gate?

**A tax** (B33.30's six parts as planned, `[PLAN B33.30]`; HELD):
- **mint (`tax`)**
  - Reads: the exercised seat's purview over `at` (the `Basis` `purview` conjunct `requisition` already
    asks), and the slot (no live `tax` edict at `at` held by another).
  - Writes: `Record.exists`, an `edict {kind: tax, at, amount, until}` held by the actor.
  - Emits `tax.levied` or `tax.refused`.
- **collection**
  - Reads: `levy_due` reads the holder's own held edict and his newest `stores:<kind>` claim of `at`, and
    forms a `requisition` with:
    - `subject` the edict's `at`;
    - `via` the seat the edict's creating act went through;
    - `amount` = `edict.amount × ramp ÷ 1000 ×` the believed stock.
  - Writes: `Rung.stores` ×2 through `_eff_requisition` (T8). The act is subject to `licence` (T2) and the
    band share, with `unrest_compliance` at 1000.
- **WAITS on CP-T08-07's MISSING gate: YES.** The amount reads a governor's stock claim of the rung he
  taxes, which is H-163 limit 3(a). That limit is open at this base (T12), and its owner is B12c.30-.34
  (P30, `[ASSUMPTION: B12c.30, .32, .33, .34 not landed at this base]`). Without the claim, `levy_due` has
  nothing to size.
- On a listed rung the tax **also** waits on (1)'s mint route ((3)'s consequence).

**A toll** (this design):
- **mint**
  - Uses the same edict-minting row, with `kind: toll`.
  - Reads: the actor holds `at` (`held_by`, `give`'s conjunct). A toll is the due of the holder's own
    place, not a governor's charge over a purview.
  - Writes: `Record.exists`, an `edict {kind: toll, at, amount}`, with `amount` per-mille.
  - One slot per place and kind, by B33.30 item 3's rule.
  - `toll` carries no `phase_in`: a due at a market applies from the next exchange. `[ASSUMPTION; medium;
    Jordan to correct; basis: B33.30's ramp exists to make a change of rate cost something, and a toll is
    changed by the same restart of the slot]`
- **reader**
  - Where an exchange's `to` carries a live `toll` edict whose holder holds `to`, the exchange's return
    (P16) becomes `a2' = a2 × (1000 - toll) // 1000`, and `a2' = 0` refuses as `a2 = 0` already does.
  - This is one term in the one return formula. It is not a second price and not a second rate beside
    `exchange_terms`.
- **writes**
  - **Nothing new.** It is the same two `Rung.stores` shifts. The market rung keeps the difference, and
    matter is conserved per kind.
  - Moving the proceeds to a treasury is the holder's own `transfer` or `requisition`: no revenue arrives
    without an act (F.18).
- **WAITS on CP-T08-07's MISSING gate: NO, not by its own reads.** A toll reads no governor's stock claim:
  the counterparty's own exchange pays it at the moment of the trade. It waits on:
  - an `exchange` that executes to a Market at a price (B12c.14, B12c.16,
    `[ASSUMPTION: B12c.14, .16 not landed at this base]`);
  - the `edict` carrier, which is B33.30's. B33.30 is HELD on B12c.34, so the toll meets 3(a) only through
    the batch that owns its carrier.
- **Not designed: a toll on passage.** A traveller carries no matter (T10), so a road toll has nothing to
  charge. Building one needs a carrier on the Person, and nothing here asks for it.
- **Control:** the edict row ships in `Fixtures withheld_verbs`, as B33.30's does, and no toll edict
  exists. The exchange's return is then B12c.16's exactly, and the hash is EQUAL.

**Not authored here (content, Jordan's, P11):**
- which taxes and which tolls exist;
- every rate and every `phase_in`;
- which seats or holders may toll;
- whether a toll mint needs a council's count ((3)).

- **FALSIFIER.**
  - (a) A toll changes the stores of any rung other than the exchange's `from` and `to`, or moves stores at
    MATTER. That would refute "writes nothing new".
  - (b) At a rung with no toll edict, or a toll of 0 per-mille, an exchange returns anything but B12c.16's
    reading. That would refute "one term".
  - (c) B33.30's `levy_due` forms a collection for a holder who holds no stock claim of `at`, apart from
    the fallback CP-T08-07's home item 4 names (IN-49's fixture requisition amount). That would refute "the tax waits on 3(a)".
  - (d) An exchange at a tolled market is refused for want of a governor's stock claim. That would refute
    "the toll does not wait".

## Which statement is gated on which B12c item

| statement | rests on the tree | gated on (plan text, not landed at this base) |
|---|---|---|
| (1) the rung | T3, T5, T6 (the verdict); T11 | B12c.14 only for "a Market is a class of rungs"; its execution is gated on the mint route (no B12c item; unowned) |
| (2) market, price | T7 | B12c.14 (`Market`), B12c.16 (price stored nowhere), B12c.17 (counterparty consent, HELD) |
| (2) toll, tax | T8 | B12c.13 (the draw's columns), B33.30's carrier and `levy_due` |
| (3) tax YES, toll content, exchange NO | T1-T4, T6 | none for the verdict; the consequence reads B12c.34 (and B12c.28, B40.06) |
| (4) tax waits on 3(a) | T12 | B12c.30, .32, .33, .34 (3(a)'s owner); B33.30 |
| (4) toll does not | T7, T10 | B12c.14, B12c.16; B33.30 (the carrier) |

