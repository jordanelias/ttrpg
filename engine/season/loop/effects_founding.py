"""`season.loop.effects_founding` -- minting works: found, build; and their closer, raze.

Holds the pair that grows the
world rather than only wearing it down (`ARCH` F.20): `found` mints a Rung of whatever kind a works
plans, `build` mints a Site at condition 0. `_works_named` (what a works names, plans and is placed
at) is this pair's own reading of their operand and stays local -- nothing outside `found`/`build` calls it; so does `_cost` (v9
IN-28, `H-166`: what a founding costs the works' rung, `rosters.yaml: works_cost`; `build` pays no counted goods, v19 MATERIALS). See `effects_shared.py`
for `effect_for`, `_operand` and the shared §10-ladder refusal `_decline_ascent`. v9 IN-12 step 11
adds `raze`, the closer of `H-166` limit 3: the one verb that ends a Rung (`w.rungs` shrinks).
"""

from __future__ import annotations

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree

from ..data.requires import Observation
from ..data.rosters import RUNG_KINDS, SITE_KINDS, WORKS_NEEDS
from ..queries.person_q import stands_for
from ..data.rosters import SHRINE_KIND, old_faith
from ..queries.world_q import _holds_town_or_land, settlement_at, townspeople, LACKS_STEM, PRICED_STEM, beyond_border, made_id, may_ruin, without_material, works_target   # B12c.19: `made_id` is `queries/world_q.py`'s, the one owner of the made thing's id (`works_unmade` reads it too)
from ..state.carriers import Rung, Site, Tenure
from ..state.gate import NO_CHANGE, Change, Subject
from ..state.ids import H
from ..state.world import rung_kind_ascends
from ..trace_log import TRACE

from .effects_economy import _fall
from .effects_shared import _debit, _decline_ascent, _exercised_office, _operand, _shift, effect_for, short_of, whole_amount

# B12c.21: the two bands `_cost` names -- the lost draw (nothing made, its share lost) and the one an unmet overrun is priced as.
_FAILURE, _PARTIAL = DEGREE_LABEL[Degree.FAILURE], DEGREE_LABEL[Degree.PARTIAL]
_SUCCESS, _OVERWHELMING = DEGREE_LABEL[Degree.SUCCESS], DEGREE_LABEL[Degree.OVERWHELMING]


def _works_named(w: "World", a: "Act") -> tuple:
    """`(works, plan, rung)` -- the works the act names (its `subject`), what it plans, and the RUNG
    it plans it at -- or `(None, None, None)` if the subject is no works, or its `at` names no rung.
    `found`'s and `build`'s one reading of their operand: each then asks whether the plan is a kind
    IT makes. The precondition has already asked that the works exists and that the actor holds it
    (`verb_table.yaml`'s typed cells); this reads what the works SAYS, which no cell can.

    ⚠ THE MADE THING'S ID IS DERIVED FROM THE WORKS, NOT FROM THE TARGET (`world_q.made_id`), so ONE works
    makes ONE thing: a second `found`/`build` from the same works finds its id taken and declines.
    r2's `f"{at}:{plan}"` is not taken -- it would collide across two successive works for one
    target (a second dwelling at one hearth, after the first works ended) and refuse the second as
    already made."""
    rec = w.records.get(_operand(a, "subject"))
    plan, at = works_target(rec.kind, rec.subject_matter) if rec is not None else (None, None)
    if plan is None or at not in w.rungs:
        return (None, None, None)
    return (rec, plan, w.rungs[at])


def _cost(w: "World", rec, plan: str, res: "Resolution | None"):
    """v9 IN-28 (`H-166` limit 1), DRAWN SINCE B12c.21 (`14_VERBS_MATERIAL_C` §3 (e)) -- `(the rung that pays, {matter kind:
    (consumed, carried)}, the band it was priced at)` for a founding of `plan`, or `(why, reads)` with the reason TRACEd when it cannot be
    paid. `found`'s one reading of the price (`build` pays no counted goods, v19 MATERIALS).

    THE PAYER IS THE WORKS' RUNG, `Record.rung` -- where the works is kept, and where a `transfer`
    delivers matter to it (r2 `04` §A.6.6, intent: *"the cost is paid by `transfer` into the works'
    rung"*). Not the actor's own hearth: whoever gathers matter at the works pays for it, which is
    what lets several hands stock one works. THE PRICE is `rosters.yaml: works_cost`, read through
    the fixture so `H-166`'s sweep reaches it.

    THE BAND PRICES THE OUTLAY (B12c.21): `Fixtures works_outlay["found"][band]` per-mille of each price cell is CONSUMED, rounded
    UP to whole units (`H-560`), and the rest is CARRIED into the founded rung at a winning band, so the payer puts down the whole
    price and the band decides how much arrives; at `Failure` nothing is made and nothing is carried. The payer's debit is consumed
    plus carried, per kind, at every band -- no matter is created. No band (`res` `None`: a hand-built call outside the fold)
    carries the whole price.

    DECLINES, each a refusal that emits (`found.refused`), never a free place:
      * the plan has NO PRICE (no `works_cost` row -- `body`, `person`, `settlement` and above:
        the roster's note says why each); a missing row is not a cost of zero;
      * the works' rung is no rung;
      * a price cell is not a whole number of units, at least one (`whole_amount`, H-306);
      * the table names no share for the band, or a share that is no whole per-mille, at least 0 (or
        above 1000 at a winning band: a carried part below zero) -- the control arm names no `Failure` row, so a lost draw is
        refused there, as it was before the draw;
      * the rung cannot meet the band's total of every kind -- r2 §A.6.6's MATTER-STALL, *"a scaffolding
        standing empty"*, refused at the act that would have raised it. EXCEPT A `Partial` IT CANNOT MEET, WHICH IS PRICED AS
        `Failure` (the source's own text): the works overran what its rung held, and the `Failure` share is lost; a rung that
        cannot meet that either declines.
    ⚠ NOT A TYPED CELL: the threshold is `works_cost[plan]` read off the works' CONTENT and the
    store is the works' RUNG, neither of which a `requires_forms` stem reaches from `subject`; so it
    is the effect's decline, as strict ascent is (`_eff_move`'s precedent)."""
    price = _price_of(w, plan)
    payer = w.rungs.get(rec.rung)
    band = None if res is None else res.degree
    why, owed, reads = None, None, ()
    if not price:
        why = f"nothing prices a {plan}, so nobody can pay for one"
    elif payer is None:
        why = f"the works' rung {rec.rung!r} is no rung, so nothing can pay its price"
    elif any(not whole_amount(n) for n in price.values()):
        # H-306/A-81: a price cell is an amount like any store move's; `_shift` and `_debit` would raise on it.
        why = (f"the {plan} costs {dict(sorted(price.items()))}: a price cell that is not a whole number of "
               f"units, at least one, is no price")
    else:
        held = payer.stores or {}
        owed = _outlay(w, band, price)
        if owed is not None and band == _PARTIAL and any(held.get(k, 0) < c + r for k, (c, r) in owed.items()):
            TRACE.decision(f"{rec.id} drew {band} and {payer.id!r} holds {dict(sorted(held.items()))}: short of the "
                           f"{plan}'s overrun {dict(sorted(owed.items()))}", "H-560",
                           chose=f"price it as {_FAILURE}: the {_FAILURE} share is lost and nothing is made",
                           alternatives=["decline it (a Partial that overran would cost nothing)",
                                         "make it and leave the store negative (matter from nowhere)"])
            band = _FAILURE
            owed = _outlay(w, band, price)
        if owed is None:
            why = "no share is set for this outcome of a founding"
        else:
            short = {k: c + r for k, (c, r) in sorted(owed.items()) if held.get(k, 0) < c + r}
            if short:
                why = "; ".join(f"needs {n} {k} at {payer.id}; it has {held.get(k, 0)}" for k, n in short.items())
                reads = tuple(Observation(payer.id, f"stores:{k}", held.get(k, 0)) for k in short)
    if why is not None:
        TRACE.decision(f"{rec.id} cannot pay: {why}", "H-166",
                       chose="change nothing, so the fold emits the refusal",
                       alternatives=["raise the place for free (H-166: paid for by nobody)",
                                     "raise it and leave the store negative (matter from nowhere)"])
        return why, reads
    return payer, owed, band


def _price_of(w: "World", plan: str):
    """`rosters.yaml: works_cost[plan]` through the fixture (`H-166`'s sweep reaches it): the plan's price, or `None`/`{}` where no row prices it. `_cost` and `_eff_found`'s refusal read it here."""
    return (w.fixtures.get("works_cost") or {}).get(plan)


def _outlay(w: "World", band, price: dict):
    """`{matter kind: (consumed, carried)}` of `price` at `band` (`_cost`'s arithmetic), or `None` where `works_outlay` prices
    no such band. `band` `None` is the arithmetic before the draw (the whole price carried). `consumed` is the per-mille share
    rounded UP; `carried` the rest of the cell where the band made something, else 0."""
    if band is None:
        return {k: (0, n) for k, n in price.items()}
    per_mille = ((w.fixtures.get("works_outlay") or {}).get("found") or {}).get(band)
    lost = band == _FAILURE
    if (not isinstance(per_mille, int) or isinstance(per_mille, bool) or per_mille < 0
            # [JUSTIFIED: engine/season/hole_register.yaml H-560 -- 1000 is the per-mille unit `works_outlay` is stated in (a unit, not a tuned value)]
            or (not lost and per_mille > 1000)):
        return None
    out = {}
    for k, n in price.items():
        # [JUSTIFIED: engine/season/hole_register.yaml H-560 -- 1000 is the per-mille unit `works_outlay` is stated in (a unit, not a tuned value)]
        consumed = -((-n * per_mille) // 1000)
        out[k] = (consumed, 0 if lost else n - consumed)
    return out


@effect_for("found")
def _eff_found(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """PLAN POSITION `24e` -- A WORKS IS FOUNDED: a Rung of the works' `plan` kind is minted and
    placed in the rung its `at` names by a `contain` edge through `World.add_tenure`, the one
    writer, which enforces strict ascent. `ARCH` F.20 -- *"the world only decays -- nothing is ever
    founded or built"* -- is this effect's reason to exist, and `(Rung, exists)` its first producer
    (`H-41`'s first cell).

    WHAT IT MAKES, each choice with the reading it rejects:
      * A RUNG OF WHATEVER KIND THE WORKS PLANS, not a `hearth` written here. The plan's `24e`
        speaks of *"minting a `hearth` Rung"*, which is its example: a kind in a body is a
        definition the roster owns (`test_jordan_no_definition_is_hardcoded_in_a_body` (retired)), and strict
        ascent -- not a literal -- is what decides which kinds may be founded under which. A hearth
        under a settlement, a community under a territory; never a duchy under a hearth.
      * ITS PARENT IS THE WORKS' `at`, the one rung id the works carries. The act carries only its
        `subject` (the works) -- a person-side act can name no second rung (`H-94`), and `at` is
        not and must not become a `requires_operands` member (r2 `02`: *"I do not coin a ninth
        operand"*); `15c`'s reader left `found` exactly this place to read it from.
      * NO SITES: a founded hearth has no dwelling until one is BUILT (`build`, plan `24e`: *"A
        founded hearth has no dwelling until one is BUILT"*).
      * PAID FOR (v9 IN-28, `H-166` limit 1): the plan's `works_cost` STAKE moves two-sided out of
        the works' rung INTO the new Rung (`_cost`, `_shift`), so the place starts with what was
        staked on it. A works whose rung cannot pay is refused. DRAWN SINCE B12c.21 (`contests: "a task"`): the band's
        `works_outlay` share of the stake is CONSUMED (`_debit`) and only the rest arrives, so a founding can eat its stake;
        at `Failure` (or a `Partial` the rung could not meet) nothing is minted, the `Failure` share is consumed, and the
        payer, named, earns `found.failed`. The works stays unmade, so it can be tried again.
      * HELD BY ITS FOUNDER (v9 IN-28, `H-166` limit 2): the actor's `hold` on the new Rung, opened
        in the same write. The founding IS the claim: CLAUDE.md §0's ladder step 4,
        the maker's-hold precedent `create_record` and `utter` both carry. The holder is the person
        who acted, never a seat: a seat whose rung contains `at` already reaches the new Rung through
        purview, and minting a seat's `hold` would be a grant (`conferral`) nobody conferred.
        [ASSUMPTION; medium; Jordan to correct; revert: delete `held`, and `H-166` limit 2 reopens].
      * NO CAPACITY REFUSAL (the plan's CORRECTION of 2026-09-25, verbatim in substance): `found`
        and `build` are how capacity GROWS, and refusing a `found` at a rung at capacity would
        deadlock -- a full rung could never add the housing that raises its own ceiling. `found`
        keeps only its own preconditions (well-formed operands, the maker's standing, strict
        ascent). The refusal for a full rung is `19c`'s `migrate`'s.

    DECLINES (`short_of` -> `found.refused`), each a clause the grammar cannot spell: the subject is
    no works or its `at` is no rung (`_works_named`); the plan is not a `rung_kinds` member (a works
    to build a Site is `build`'s); the works has already founded (`made_id`'s id is taken); and the
    plan does not strictly ascend into `at` -- declined HERE, on `_eff_move`'s precedent, because
    `add_tenure` RAISES on it and a person attempting a founding the ladder will not seat is a
    refusal, not a crash. The rule is not re-implemented: `rung_kind_ascends` is the one owner
    `World.contain_ascends` reads too.

    G3 -- THE EDGE IS NOBODY'S, AND ITS BASIS IS `founding` (`state/gate.py`, the NINTH): a `contain`
    whose subject is a Rung is in no person's store (S15.1), so `T-m` cannot admit it; the gate
    admits it because the SAME write brought its subject into existence and it is that subject's only
    parent -- the mirror of `cascade`. Without it the gate raises `NotYours` and puts the edge back.

    G4 -- WHAT IT NAMES: THE RUNG, whole, earning `rung.founded` -- it always moves (absent ->
    present). The `contain` edge rides on the Rung's receipt as `create_record`'s maker's `hold`
    rides on the Record's (r2 §A.7.1: *"the `contain` edge rides inside `(Rung, exists)`"*), F3
    still judges it, and a refused write puts it back. The row declares `Tenure.since` beside
    `Rung.exists` all the same (`establish`'s `Tenure.payload` precedent: the fold gates exactly the
    pairs a verb declares), so the edge's pair is checked for class, step and partition."""
    rec, plan, parent = _works_named(w, a)
    if rec is None or plan not in RUNG_KINDS:
        return short_of(a, "no works that plans a place at a rung that stands")
    if beyond_border(w, parent.id):
        return short_of(a, "nothing is founded beyond the border")
    rid = made_id(rec, plan)
    if rid in w.rungs:
        return short_of(a, "this works has already founded its place")
    if not rung_kind_ascends(plan, parent.kind):
        return _decline_ascent(
            f"a founding does not ascend the §10 ladder -> a {plan} under the "
            f"{parent.kind} {parent.id!r}")
    paid = _cost(w, rec, plan, res)
    if len(paid) == 2:
        # S-R04.c6.01: an UNPRICED plan says so on a read of its own; v19 REFUSALS: and every unpaid one says what was short.
        return short_of(a, paid[0], *paid[1], *(() if _price_of(w, plan) else (Observation(rec.id, PRICED_STEM, False),)))
    payer, owed, band = paid
    if band == _FAILURE:
        # B12c.21: A LOST FOUNDING (or a `Partial` its rung could not meet, `_cost`): nothing is minted, the `Failure` share of the stake
        # is consumed out of the payer, who is named and earns the band's kind.
        def lost() -> None:
            for kind, (consumed, _carried) in sorted(owed.items()):
                if consumed:
                    _debit(payer, kind, consumed)
        return Change((Subject.entity("rungs", payer.id, "found.failed"),), lost)
    rung = Rung(rid, plan)
    placed = Tenure(H(w.world_seed, w.tick, rid, f"contain:{parent.id}:{a.id}"), rid, parent.id,
                    "contain", since=w.tick)
    # THE FOUNDER'S `hold` (v9 IN-28, `H-166` limit 2): the maker's-hold shape `create_record` and
    # `utter` already open (`effects_information.py::_makers_hold`, S13: *"the maker holds what
    # they made until they part with it"*), with that helper's id scheme. ⚠ CONSTRUCTED HERE, NOT
    # CALLED: `data/verbs.py::_derive_openers_from_effects` reads a `hold` opener off a `Tenure(...)`
    # literal; since v9 B-M it also follows a helper imported from a sibling effects file, so a call
    # would now keep `found` in `hold`'s openers. The literal stays: it costs nothing.
    held = Tenure(H(w.world_seed, w.tick, a.actor, f"hold:{rid}"), a.actor, rid, "hold",
                  since=w.tick)

    def perform() -> None:
        w.rungs[rid] = rung
        w.add_tenure(placed)
        w.add_tenure(held)
        # B12c.21: the band's CONSUMED share leaves the payer one-sided; the CARRIED rest moves two-sided into the new Rung.
        for kind, (consumed, carried) in sorted(owed.items()):
            if consumed:
                _debit(payer, kind, consumed)
            if carried:
                _shift(payer, rung, kind, carried)
    # The PAYER is named so the gate reads its store either side (G4): a stake that did not leave it
    # is a write that did not happen. It earns the row's one kind, as both sides of a `transfer` do.
    return Change((Subject.entity("rungs", rid, "rung.founded"),
                   Subject.entity("rungs", payer.id, "rung.founded")), perform)


@effect_for("build")
def _eff_build(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """PLAN POSITION `24e` -- A WORKS IS BUILT: a Site of the works' `plan` kind (a `site_kinds`
    member) stands at the rung its `at` names, AT CONDITION 0. `(Site, exists)`'s first producer
    (`H-41`'s third cell) and the other half of `ARCH` F.20: *"nothing is ever founded OR BUILT"*.
    The plan's `24e`: *"A founded hearth has no dwelling until one is BUILT ... at runtime a
    dwelling exists because someone built it, which is what makes `found`/`build` the throttle"*.

    ⚠ AT CONDITION 0, AND THAT IS r2 `04` §A.7.1's DECISION, NOT A DEFAULT: *"a fabric that appeared
    at full condition would make `restore` pointless and would be a built thing nobody built.
    Condition 0 with a rising ceiling is 'raising the first courses'"*. So `build` stakes the
    fabric and `restore`/`work` raise it, as far as the SAME works' ripened terms allow -- the works
    names every `<plan>` at `<at>` (`queries/world_q.py::works_for`), so the Site it builds is the
    Site its `ceiling` bounds, with no second matching rule. A Site's yield scales with its
    condition (`loop/matter.py`), so a new producer produces nothing until it is raised.

    NO CAPACITY REFUSAL: building a dwelling at a full rung is how the rung's capacity grows (the
    plan's correction of 2026-09-25; `found`'s docstring). And NO EDGE: `Site.rung` is a field of the
    Site (S12), written in the same construction -- there is no Tenure to judge, so no gate basis is
    asked beyond the matrix row's own.

    WHAT IT NEEDS, NOT WHAT IT PAYS (v19 MATERIALS, ED-SE-0105): no counted goods are consumed. The plan's `works_needs` names wood and iron, and each must be had where the
    works stands, from its own territory or by an open road to one with lots (`world_q.without_material`). It is drawn (`contests: "a task"`): at `Failure` no Site stands and the
    maker earns `build.failed`.

    HELD THROUGH ITS RUNG, NOT BY A `hold` OF ITS OWN: a `hold` never reaches a Site
    (`rosters.yaml: hold_object_kinds` is `[Office, Rung, Record, Proposition]`; r2 §A.10.1, intent:
    *"`hold` must not reach a `Site`"*, the commons), so a built fabric belongs to whoever holds the
    rung it stands at (`queries/world_q.py::hold_force(w, site.rung)`) -- a dwelling built in a
    founded hearth is its founder's. Nothing is minted here for it.

    DECLINES (`short_of` -> `build.refused`): the subject is no works or its `at` is no rung
    (`_works_named`, `found`'s one reading); the plan is not a `site_kinds` member (a works to found
    a Rung is `found`'s); the works has already built (`made_id`'s id is taken); the plan needs wood or iron
    the place cannot get (`rosters.yaml: works_needs`, `world_q.without_material`). ⚠ `site_kinds` CARRIES `body`, WHICH ITS OWN NOTE SAYS
    *"IS NOT A SITE"*: a works planning a `body` is refused because `works_needs`
    names none -- the ROSTER refusing it, not a kind literal here (`H-166` limit 4, narrowed; the
    `body` row stays in `site_kinds` for `band_floors`).

    G4 -- WHAT IT NAMES: THE SITE, whole, earning `site.built`; it always moves (absent -> present)."""
    rec, plan, rung = _works_named(w, a)
    if rec is None or plan not in SITE_KINDS:
        return short_of(a, "no works that plans a building at a rung that stands")
    sid = made_id(rec, plan)
    if sid in w.sites:
        return short_of(a, "this works has already built")
    wants = WORKS_NEEDS.get(plan)
    if wants is None:
        return short_of(a, f"nothing says what a {plan} is built of")
    short = {m: why for m in wants if (why := without_material(w, rung.id, m)) is not None}
    if short:
        TRACE.decision(f"{rec.id} cannot build a {plan} at {rung.id!r}: {'; '.join(short.values())}", "v19 MATERIALS / ED-SE-0105",
                       chose="change nothing, so the fold emits the refusal", alternatives=["build it from nothing"])
        return short_of(a, "; ".join(short.values()), *(Observation(rung.id, f"{LACKS_STEM}:{m}", True) for m in short))      # which material, a read the actor keeps
    if res is not None and res.degree == _FAILURE:
        return NO_CHANGE
    site = Site(sid, rung.id, plan, condition=0)

    def perform() -> None:
        w.sites[sid] = site
    return Change((Subject.entity("sites", sid, "site.built"),), perform)


def _shrine_of(w: "World", a: "Act"):
    """v19 HOLY PLACES: the shrine the act names, on ground its actor holds (`world_q._holds_town_or_land`), else `None` with the reason on the refusal."""
    s = w.sites.get(_operand(a, "subject"))
    town = None if s is None else settlement_at(w, s.rung)
    return (s, town) if s is not None and s.kind == SHRINE_KIND and town is not None and _holds_town_or_land(w, a.actor, town) else (None, None)


def _faithful_hold_it(w: "World", a: "Act", town: str) -> list:
    """WHOEVER SHUTS OR PULLS DOWN A SHRINE ANSWERS FOR IT: each crowd of the old faith in that town holds it against him, at the weight a lost field's grudge carries."""
    old = old_faith()
    return [p for p in townspeople(w, town) if old in stands_for(p, "stands") and p.id != a.actor]


def _answered(w: "World", a: "Act", crowds: list) -> tuple:
    weight = w.fixtures.get("field_grudge_weight")

    def perform() -> None:
        for p in crowds:
            p.stance.append((a.actor, -1.0, weight))
    return tuple(Subject.entity("persons", p.id, fields=("stance",)) for p in crowds) if weight else (), perform if weight else (lambda: None)


@effect_for("shut")
def _eff_shut(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v19 HOLY PLACES: WHOEVER HOLDS THE GROUND SHUTS A SHRINE -- its condition falls to just under the `open` floor, so nobody gathers there until it is mended (`restore`). A shut
    shrine declines."""
    s, town = _shrine_of(w, a)
    floor = w.fixtures.get("band_floors")["shrine"]["open"]
    if s is None or s.condition < floor:
        return short_of(a, "no open shrine there on ground you hold")
    fall = floor - 1 - s.condition
    cell = Subject.staged("Site", s.id, "condition")
    stances, answer = _answered(w, a, _faithful_hold_it(w, a, town))

    def perform() -> None:
        w.stage(cell.ref[1], a.id, fall)
        answer()
    return Change((cell, *stances), perform)


@effect_for("pull_down")
def _eff_pull_down(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v19 HOLY PLACES: WHOEVER HOLDS THE GROUND PULLS A SHRINE DOWN -- the Site ends, as `raze` ends a town's."""
    s, town = _shrine_of(w, a)
    if s is None:
        return short_of(a, "no shrine there on ground you hold")
    stances, answer = _answered(w, a, _faithful_hold_it(w, a, town))

    def perform() -> None:
        del w.sites[s.id]
        answer()
    return Change((Subject.entity("sites", s.id), *stances), perform)


@effect_for("raze")
def _eff_raze(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B22.31 (`14_VERBS_PHYSICAL_B` B2, the grading): `raze` IS ONE DRAW OVER FOUR BANDS (`contests: "a task"`, `sabotage`'s shape; the pool is the commander's `command`, the obstacle `routine` plus the
    town's standing fabric as the OBS member `ruin`, `seam/wrappers/sigma.py::_occupied_row_writes(verb, "Rung.exists")`). THE LICENCE IS `world_q.may_ruin`, the one owner `towns_occupied` forms by: the seat's faction is mustered at a
    `raze_target_kinds` town and occupies it or took it (B22.30). BY BAND: Overwhelming and Success move `Fixtures raze_sack_share[band]` per mille of each store of the town to the exercised seat's rung (`_shift`,
    `requisition`'s two-sided shape), end every Site naming the town, then delete the Rung as before; Partial moves its share, and lowers each Site's `condition` by `_fall` (`sabotage`'s formula) and the town
    stands; Failure writes nothing (the fold earns `raze.resisted` for the band, no Change is made). A flat fold (`res` None) is a Success. A seat whose rung is no rung takes no sack and the stores go with the town.

    THE CASCADE IS LAYER 1's, AND IT IS ALL OF IT (`architecture/meta/04_CODE_ARCHITECTURE.md` §B.8's row *subject or object ceases to exist*: *"`destroy` sets `until` on every Tenure naming the id and
    nothing else"*): every live edge whose subject or object is the Rung -- its own `contain` in its parent, the `contain`/`reside` of what stands in it, any `hold` on it -- closes, and the gate admits each
    closure under `cascade` (`state/gate.py`: the Rung is in the write's `gone`), save the razer's own `contain` there, which closes under `T-m` first (`test_in12_raze.py`). `_eff_destroy_record`'s body, on the
    Rung store. ⚠ NOTHING IS RE-HOMED, AND THAT IS #453's OWN RECORDED GAP (*"persons contained in a razed Rung are left placeless by the cascade"*) and `H-228`'s: a quarter or hearth in the town becomes a
    root of its own, and a person or cohort standing in it is placeless.

    G4 -- WHAT IT NAMES: the Rung (`rung.razed`) and each Site it ends (`site.razed`) on a winning band, each Site it lowers (`site.ravaged`) at Partial, and the seat's rung where stores moved."""
    rid = _operand(a, "subject")
    # ED-IN-0306 phase 4: a territory is marched on and occupied now, and still not razed (`raze_target_kinds`, `may_ruin`'s own first test). B21b.06 (CP-T09-04 (a)): nobody holds the place -> declined,
    # whatever `occupying_faction`'s `unheld` default is (`may_ruin` reads the holder arm only for a held place).
    if not may_ruin(w, a.via, rid):
        return short_of(a, "no town there that this seat may raze")
    band = _SUCCESS if res is None else res.degree
    share = (w.fixtures.get("raze_sack_share") or {}).get(band)
    src = w.rungs[rid]
    office = _exercised_office(w, a)
    dst = w.rungs.get(office.rung) if office is not None and office.rung is not None else None
    sacks = [] if dst is None or dst is src or not isinstance(share, int) else [
        (k, n) for k, held in sorted((src.stores or {}).items()) if (n := held * share // 1000) > 0]    # [JUSTIFIED: engine/season/hole_register.yaml H-1281 -- 1000 is the per-mille unit `raze_sack_share` is stated in]
    sites = sorted((s for s in w.sites.values() if s.rung == rid), key=lambda s: s.id)
    ends = band in (_OVERWHELMING, _SUCCESS)
    falls = [] if band != _PARTIAL else [(s, n) for s in sites if (n := _fall(w, s, res, ceil=True)) > 0]

    def perform() -> None:
        for k, n in sacks:
            _shift(src, dst, k, n)
        if ends:
            for s in sites:
                del w.sites[s.id]
            del w.rungs[rid]
            for t in w.tenures:
                if t.live and (t.subject == rid or t.object == rid):
                    t.until = w.tick
        for s, n in falls:
            s.condition = max(0, s.condition - n)
    if ends:
        sides = (Subject.entity("rungs", dst.id, "rung.razed"),) if sacks else ()           # the seat's rung rides the razing's kind when it takes a sack
        return Change((Subject.entity("rungs", rid, "rung.razed"),) + tuple(Subject.entity("sites", s.id, "site.razed") for s in sites) + sides, perform)
    if not (sacks or falls):
        return short_of(a, "nothing there to sack or ravage")
    sides = (Subject.entity("rungs", rid, "site.ravaged"), Subject.entity("rungs", dst.id, "site.ravaged")) if sacks else ()    # the two sides of a sack, `requisition`'s shape
    return Change(tuple(Subject.entity("sites", s.id, earns="site.ravaged", fields=("condition",)) for s, _ in falls) + sides, perform)
