"""`loop/matter.py` -- MATTER -- barrier 2. `04 §A.2`: owns the motions of `01_AXIOMS.md` AX-5 and the maturation of declared terms; emits per matrix row; token MATTER. (A Record's act-declared stages, and -- since plan position `17b` -- a Tenure's declared `term`.)

⚠ **THE BODY IS THE DRIVER'S OWN, BOUND BACK ONTO THE CLASS -- NOT A DELEGATING STUB.**
`loop/driver.py` ends with `SeasonDriver.matter = matter`, so `SeasonDriver.matter` IS this
function and `inspect.getsource(SeasonDriver.matter)` returns THIS SOURCE, which the tests that
read a step's body rely on (ED-IN-0203 step 9).

⚠ **THE TOKEN IS HANDED IN BY THE DRIVER (G2).** `SeasonDriver.season` mints a MATTER `Token`
through `loop/driver.py::mint_token` and passes it as `token`; every gate write below presents
it. This module constructs none and calls no minter -- `tests/test_g2_token.py` fails if it does.

⚠ **AND THIS BARRIER OWNS `World._rehome()`** (`ED-IN-0206`'s finding, G2). It runs here, once a
season, and nowhere else. See the call below and `_rehome`'s own docstring for why here and not
licensed in DELIBERATE.
"""

from __future__ import annotations

import math
from fractions import Fraction

from collections import defaultdict
from typing import NamedTuple, Optional
from engine.dice_engine.dice_engine import Degree, degree_from_net
from engine.dice_engine.sigma_leverage import roll_net_continuous
from .. import manifest
from ..data import tensions as tensions_data
from ..data import geography as geo_data
from ..data.matrix import Step
from ..data.requires import NEED_PREDICATE, SHORTFALL_PREDICATE, Observation
from ..data.rosters import (DEARTH_BEGAN, DEARTH_ENDED, DETAIN_KIND, GROWN_KINDS, HUNGER_BEGAN, HUNGER_ENDED, SEASONS_OF_YEAR, STANDING_CROSSED, require_member, roster,
                            roster_map)
from ..decision import agreement, standing_of
from ..decision.budget import bands_below
from ..data.verbs import LARDER_REMIT_ACTS
from ..gaps import Unspecified
from ..queries import world_q
from ..queries.person_q import LedgerReader
from ..state.containment import ancestry, descendants, edges_all, edges_to, file_edges
from ..seam.wrappers.combat import party_end
from .effects_combat import body_observed
from ..state.carriers import Event, Record, Tenure, is_clock_stage, subject_of
from ..state.gate import PERSON_DIED, held_ruler, keeps_for, TENURE_CLOSED, Change, Token, death_subjects, seat_faction
from ..state.ids import H, ROOT, draw_factory
from .keeping import keeping, news as keeping_news, share as kept_share
from .money import PER_MILLE, money
from ..trace_log import TRACE
from engine.substrate import composition


#: v9 IN-07 E2: the module entries MATTER calls, `(role, entry kind)` -- the host's half of *"two owners
#: say which module is called"*, as `queries/world_q.py::QUERY_ENTRIES` is for the `query` entries. The
#: driver hands both to `manifest/registrar.py::require_entries` at construction, which refuses a role
#: here that `MODULE_ENTRIES` does not hold, or holds under another kind: the refusal a deleted or
#: stripped `step_call` row no role roster names would otherwise never meet in a fresh process.
#: v9 IN-07 E3 adds the yield and credit, `settlements.produce`, called after `SUBSIST` (#353 §25).
#: S-R01.motion.04: the kind MATTER's close of a matured term emits on an edge that is no seat (declared in `write_matrix.yaml`, (Tenure, until)).
TERM_LAPSED = "duty.lapsed"
#: The two kinds a matured term's close can carry (a seat's `hold` keeps `tenure.closed`, any other edge closes as `duty.lapsed`): the one owner for the instruments that read a close as a term's end.
TERM_CLOSE_KINDS = (TENURE_CLOSED, TERM_LAPSED)
SUBSIST = "settlements.subsist"
PRODUCE = "settlements.produce"
#: R04.c2d B37.04 (`HAP_A` edit 4): the spell of illness' graded roll, `bodies.spell`, a `step_call` MATTER's bodies pass calls for each person the strike draw hit.
SPELL = "bodies.spell"
STEP_CALLS = ((SUBSIST, "step_call"), (PRODUCE, "step_call"), (SPELL, "step_call"))


def _step_call(role: str):
    """The module entry `role` from `MODULE_ENTRIES`, which the registrar filled at driver construction
    (MATTER only runs inside a driver) -- the lookup `seam/wrappers/_entry.py` makes for `fieldwork.find`,
    the other `step_call`. Absent, MATTER refuses naming the role rather than skipping the step."""
    held = manifest.MODULE_ENTRIES.get(role)
    if held is None:
        raise Unspecified(
            f"MATTER calls module entry {role!r}, which MODULE_ENTRIES does not hold",
            "04 PART E step 10",
            needs="a SeasonDriver constructed in this process (the registrar fills the table), and the "
                  "composition row in references/module_contracts.yaml `composition_roles:`")
    return held.fn


#: v10 CR-23: the arms of `Fixtures.stock_report` (`H-243`), `rosters.yaml: stock_reports`.
STOCK_REPORTS = roster("stock_reports")


def _stock_report(w: "World", rid: str, update: dict, mode: str, stocked_before: dict, kept: dict, spoiled: bool = False, worse: Fraction = Fraction(1)) -> tuple:
    """THE STOCK REPORT ON A RUNG'S LAST MATTER WRITE (v10 CR-23, M17 taken (a), [ASSUMPTION; medium;
    Jordan to correct; revert: `stock_report = off`]): `(Observation(rid, "stores:<kind>", units),)` or
    `()`. `kind` is the fixtures' `default_store_kind` and `units` what the write leaves (the rung's stores
    with `update` laid over them: the write is applied after this is read); the predicate is
    `stores:<kind>`, the `requires` vocabulary (`f"{scalar}:{key}"`, `data/requires.py::Observation`), so
    the read a governor holds is the one `LedgerReader` and `decision/options.py::store_kind_of` read.
    `crossing`: only when `world_q.requisitionable` at the barrier's entry (`stocked_before`) differs from
    after this write; `season`: every such write; `off`: never. The report carries the rung's NAME and, since
    B12c.32/.34 at `larder_stock_read: believed`, its LEVEL (what the requisition offer reads from the seat's own ledger); at the `world` arm `world_q.larders_in_purview` reads the
    stock from the World."""
    if mode == "off":
        return ()
    stores_after = {**(w.rungs[rid].stores or {}), **update}
    if mode == "crossing" and world_q.requisitionable(w, rid, stores_after) == stocked_before.get(rid):
        return ()
    # v19 TRADE: every kind people live on is reported (grain and salt), each with its need, and the default store's kind among them.
    out: tuple = ()
    kinds = sorted({w.fixtures.get("default_store_kind"), *w.fixtures.get("subsistence_weight")})
    # v19 SUPPLY/TRADE: a store that spoils reports again, last; every need rides that report alone, after the towns under it are written
    last = spoiled or not any(_spoilage().get(k, 0) and stores_after.get(k, 0) for k in kinds)
    for kind in kinds:
        units = stores_after.get(kind, 0)
        # B12c.03 + B12c.34 (terminal critique F1): the spoilage write at the barrier's end attaches its own report, and WITNESS keeps ONE `stores:<kind>` Observation per (rung, kind) per call, which
        # one by hash order; so a report on a write BEFORE the spoilage reads the level AFTER it (`spoiled` False projects it, the spoilage write's own report is already net and passes True), and
        # either report that is kept is the level the rung ends the season with.
        rate = 0 if spoiled else _spoils(w, kept, rid, kind)
        if rate and units:
            units -= _lost(units, rate, worse)
        out += (Observation(rid, f"stores:{kind}", units),)
        if last:
            out += (Observation(rid, f"{NEED_PREDICATE}:{kind}", _need(w, rid, kind)),)
    return out


def _old_grain_goes(w: "World", larder_after: dict) -> tuple:
    """BREAD (ED-SE-0131): AS THE NEW HARVEST COMES IN, `Fixtures.old_grain_lost` OF WHAT IS LEFT OF THE OLD IS GONE, in every store, after this season's meal and the armies' ration: fed to beasts, brewed, sold away,
    spoiled, or never kept because keeping it costs. Nobody does it and no keeper's care changes it. `larder_after` is lowered in place, so the store's own write this season carries it, and returned as the yield is
    credited on; `()` in any other season and at 0, the control. The season's ordinary spoiling (`_spoils`) stands beside it."""
    share = w.fixtures.get("old_grain_lost")
    if not share or world_q.harvest_tick(w) != w.tick:
        return ()
    for rid, rung in w.rungs.items():
        held = {**(rung.stores or {}), **larder_after.get(rid, {})}
        left = {k: held[k] - math.ceil(held[k] * share) for k in world_q.GROWN_KINDS & held.keys() if held[k]}
        if left:
            larder_after[rid] = {**larder_after.get(rid, {}), **left}
    return tuple((rid, tuple(kinds.items())) for rid, kinds in sorted(larder_after.items()))


def _lost(units: int, rate: int, worse: Fraction) -> int:
    """What a stock of `units` loses to spoiling in a season, at `rate` per mille and `worse` times that (`_keeps_worse`), rounded up and never more than there is."""
    return min(units, math.ceil(units * rate * worse / PER_MILLE))


def _need(w: "World", rid: str, kind: str, after: Optional[dict] = None, draw: Optional[dict] = None) -> int:
    """v19 SUPPLY: what one season asks of `rid`'s store of `kind`. A town's is its residents' subsistence (`demanded`). A store above towns is asked for what the towns under it cannot
    cover from their own (they eat from above) and for the ration of the armies abroad that eat from it (`away`). `after` is a draw not yet written, `{rung: {kind: units}}`, laid over the stores."""
    if w.rungs[rid].kind in world_q.SETTLING_KINDS:      # a hearth, a community and a town are asked for what their own people eat
        return world_q.demanded(w, rid, draw).get(kind, 0)
    common = world_q.common_stores(w, world_q.home_of(w))
    stock = lambda r: (after or {}).get(r, {}).get(kind, (w.rungs[r].stores or {}).get(kind, 0))
    # THE NEAREST STORE THAT CAN ANSWER ANSWERS FIRST (ruled by the coordinator, v19): a hunger passes up past a store between only for what that store does not hold and cannot levy. A free holder of a seat there
    # that may levy takes from a town under it only what he has the right to take (`world_q.consented`) and no siege wall bars; what one rung's answer uses is no longer there for a rung above.
    seats: dict = {}
    for t in edges_all(w, "hold"):
        if t.live and t.object in w.offices and t.subject in w.persons and not world_q.held_in_place(w, t.subject) and not LARDER_REMIT_ACTS.isdisjoint(t.granted_acts):
            seats.setdefault(w.offices[t.object].rung, []).append((t.subject, t.object))
    left, spare, between = defaultdict(int), defaultdict(int), {}
    for t in descendants(w, rid):
        if t not in w.rungs or w.rungs[t].kind != "settlement":
            continue
        chain = ancestry(w, t)
        chain = chain[1:chain.index(rid) + 1]
        gap = world_q.demanded(w, t, draw).get(kind, 0) - sum(stock(r) for r in (t, *common.get(t, ())))
        left[chain[0]] += max(0, gap)
        for i, r in enumerate(chain[:-1]):
            between[r] = len(chain) - i, chain[i + 1]
            if gap < 0 and any(world_q.consented(w, who, t, via, "requisition") and not world_q.walls_between(w, t, r) for who, via in seats.get(r, ())):
                spare[r] -= gap
    for r, (_depth, parent) in sorted(between.items(), key=lambda kv: (-kv[1][0], kv[0])):
        held = stock(r) if r in w.rungs else 0
        covered = min(left[r], held + spare[r])
        left[parent] += left[r] - covered
        above = parent
        while above in between:
            spare[above] = max(0, spare[above] - max(0, covered - held))
            above = between[above][1]
    need = left[rid]
    units = sum(u for u, treasury in world_q.away(w).values() if treasury == rid)
    if units:
        need += units * world_q.field_ration(w).get(kind, 0)
    return need


def _keeps_worse(w: "World", draw: dict) -> dict:
    """ED-SE-0122: `{rung: how many times what it ordinarily loses to spoiling a store there loses this season}`, for the rungs of each town short of a kind `rosters.yaml: store_spoil` `want_of` names (salt: twice),
    in proportion to how short of it its people went under `draw`: half short, one and a half times. A rung not named loses what it ordinarily does."""
    out: dict = {}
    for kind, times in roster_map("store_spoil", "want_of").items():
        for town in (r for r, g in w.rungs.items() if g.kind == world_q.HUNGER_KIND):
            want = world_q.demanded(w, town, draw).get(kind, 0)
            if want and (gap := want - world_q.delivered(w, town, draw).get(kind, 0)) > 0:
                out.update(dict.fromkeys(world_q._subtree(w, town), 1 + (times - 1) * Fraction(gap, want)))
    return out


def _spoilage() -> dict:
    """`{matter kind: per-mille lost per season}` for the kinds whose `rosters.yaml: store_spoil` rate is nonzero; `{}` when every rate is 0 (the
    shipped control). A kind that is not a `matter_kinds` member, or a rate that is not an integer from 0 to 1000, is refused rather than read as 0."""
    rates = roster_map("store_spoil", "rates")
    for kind, rate in rates.items():
        require_member(kind, roster("matter_kinds"), f"store_spoil names {kind!r}, which is not a matter kind", "H-553",
                       law="`rosters.yaml: store_spoil` -- a rate for an unregistered kind would spoil nothing and read as set")
        if isinstance(rate, bool) or not isinstance(rate, int) or not 0 <= rate <= PER_MILLE:
            raise Unspecified(f"store_spoil rate for {kind!r} is {rate!r}, not an integer per-mille from 0 to 1000", "rosters.yaml: store_spoil",
                              needs="an integer 0..1000 (per-mille of the stock lost per season)")
    return {kind: rate for kind, rate in sorted(rates.items()) if rate}


def _spoils(w: "World", kept: dict, rid: str, kind: str) -> int:
    """PER MILLE OF `rid`'s STOCK OF `kind` THAT SPOILS THIS SEASON: the kind's rate, by how well the place was kept (`loop/keeping.py`, ED-FA-0158)."""
    return min(PER_MILLE, _spoilage().get(kind, 0) * kept_share(w, kept, rid, "rot") // 100)


# -- MATTER -- barrier 2 -- THE WORLD FREEZES AT ITS END (S25) -----------
def _crossings(w: "World", subject_id: str, floors: dict, before, after,
               cause: "str | None", rising: bool = False) -> list:
    """S12.1 / L5: A BAND EDGE CROSSING IS AN EMISSION, NOT A WRITE. One rule, two carriers.

    ⚠⚠ ONE BODY FOR SITES AND PERSONS (ITEM 3b). `04
    §A.3.3` asks for exactly this — *"the crossing block factors into `_crossings(...)` called for
    sites AND for persons, both reading `band_floors`"* — and the reason is `CLAUDE.md` §8 rather
    than tidiness: a second copy of *what counts as crossing a floor* would let a site and a body
    disagree about it, and `band_floors` is one table with a key per kind.

    ⚠ NO NEW BAND TABLE, AND THAT IS `H-38`'s CLOSURE BEING SPENT. `band_floors["body"]` already
    exists and `decision.budget` already reads it; a `band_floors.person` would have been the
    second scheme `H-38` closed to avoid. The caller passes the row it wants.

    ⚠ IT EMITS AND WRITES NOTHING. L5: a threshold crossing *"MAY NEVER PRODUCE AN OUTCOME"*. The
    Event is witnessable and the consequence, if any, is somebody's later act.

    ⚠ THE ANTECEDENT IS THE WRITE THAT CROSSED THE FLOOR (`W4` / `H-12` — *"MATTER emits an Event
    per write SO CROSSINGS HAVE AN ANTECEDENT"*). Passing `None` roots it at the seed.

    ⚠ THE EVENT IS THE ONLY CARRIER (position `11a`). A second one, a `w.crossings` tuple, is what
    `01_ATTENTION_AND_REACH.md` §A.1.3 pt 3 names a violation of `AX-4`'s protected property in the
    thing it protects: *"two readers of one fact, and they disagree about what the fact is"*.
    `anchor_of(w, ev)` (tier 3, via `ev.causes[0]`) answers the crossing's subject, with one owner.

    ⚠ `rising` IS THE UPWARD PREDICATE (B12b.14, `H-211` cause 2: `before < floor <= after`), passed ONLY by the body pass's mend write
    (`body_mend`), so a mended body's recovery is audible. Every other caller leaves it `False` and the downward predicate is byte for byte what it was.
    A rising crossing's Event id carries `up:` so it cannot collide with a falling one of the same verb, subject and tick."""
    out: list = []
    for verb, floor in sorted(floors.items()):
        if (before < floor <= after) if rising else (before >= floor > after):
            # G1b: NO `subject=` -- the field is deleted. The crossing is ABOUT whatever the
            # write that crossed the floor was about, and `anchor_of` reads that through
            # `causes[0]` (tier 3). Both callers pass the gate emission they just made, so the
            # `[ROOT]` arm is unreachable today; were it reached, the crossing would anchor on
            # nothing and nobody would witness it -- which `test_g1b_attribution.py`'s planted
            # anchorless Event pins as the observable consequence.
            ev = Event(id=H(w.world_seed, w.tick, subject_id, f"crossing:{'up:' if rising else ''}{verb}"),
                       kind="condition.band_crossed", changes=[],
                       causes=[cause] if cause else [ROOT], emitted_at=w.tick)
            w.log.append(ev)
            out.append(ev)
            TRACE.event(ev.id, ev.kind, ev.causes)
            TRACE.decision(f"{subject_id} crossed the `{verb}` floor", "S12.1/S3-L5",
                           chose="EMIT a witnessable Event; write no social row; produce no outcome",
                           alternatives=["write the consequence directly (L5 forbids: a crossing MAY NEVER PRODUCE AN OUTCOME)",
                                         "silently drop the verb from the set (then nobody can witness it)"])
    return out


def _write_body(w: "World", token, pid: str, person, after: int, observed: tuple = (), short_at: Optional[str] = None, cause: Optional[str] = None):
    """MATTER'S ONE BODY WRITE but the road's (hunger's fall, a mend, a spell, a sickness card, broken ground): `Person.body` set to `after` through the gate, emitting `body.changed`
    chained to the Event that last WROTE `pid`'s body; returns that Event or `None`. `written=True` (H-129, REM-52): the anchor read chains a
    combat-caused write on the wrong person -- the fold's `body.changed` anchors on the combatant, not on `pid`. The Event that WROTE `pid`'s
    body is the one to chain to, as `_die`'s read is.
    B12b.41 (`16_PESSIMIST_SE_A` R3): A FALL BY HUNGER CITES THE STORE. `short_at` is the rung its cohort was short at (`SubsistOutcome.short_at`); where that
    rung has a `stores.changed` the fall's cause is the last one, else (and for a mend, which passes none) the prior body write as before. No reader in the
    loop branches on a cause, so nothing a person does moves; a chronicle can now read *died of hunger at X*. `cause` (v17 DRW-3): the Event a harm that
    is no hunger cites (`_lower_body`)."""
    prior_b = (cause or (w.last_emission_of("stores.changed", short_at) if short_at else None)
               or w.last_emission_of("body.changed", pid, written=True))
    _m = len(w._emitted_by_write)
    w.write("body", token,
            lambda: person.hurt(after, w.tick),
            record_kind="Person", fieldname="body", driver="Event",
            emits="body.changed", subject=pid,
            causes=[prior_b] if prior_b else [ROOT],
            observed=observed)
    return w._emitted_by_write[_m] if len(w._emitted_by_write) > _m else None


def _lattice_strain(w: "World", scale: int) -> dict:
    """v9 IN-35 FORCE-HAZARD -- THE CALAMITY RE-EXPRESSED AS A COUPLING RULE (#457 `:123-143`): `{site
    id: the extra wear this season}`, which the wear loop below adds to the Site's kind's rate. ONE
    RULE, NO SOURCE AND NO SCALAR: ONLY A BROKEN SITE PULLS (A-40; `16_PESSIMIST_WR_B` edit 1). A Site
    with a BROKEN Site (condition 0, a hole in the fabric) in its own territory or a bordering one
    (`world_q.area_rung`, `data/geography.py::adjacent_territories`) loses
    `lattice_coupling / condition_scale` of its condition, the whole of it being the gap down to 0.
    Strain flows from what is broken, so it has a source and a direction and stops when the source is
    mended; ordinary uneven wear propagates nothing, and a realm with nothing broken couples nothing.
    The front advances to the next ring when the ring pulled is itself worn to 0, one border a season
    at most. Nothing else moves the lattice.

    * READ FROM THE BARRIER'S OPENING CONDITIONS, ALL OF THEM, BEFORE ANY WEAR IS WRITTEN. The wear
      loop is a parallel map (S31.2: `_in_parallel_map`), so a Site may not read a neighbour's write
      of this same barrier; a front therefore advances one ring per season, never across the realm in
      one sorted pass. That is what makes *"reach territories in order of distance"* a property of
      the rule rather than of `w.sites`' order.
    * A `+` LOOP (`H-235`): a Site pulled to 0 is itself broken and pulls the next ring, and so on outward.
      BOUNDED BY MENDING -- persons' `restore` acts (`loop/effects_economy.py::_eff_restore`,
      ungraded, its `_rise` unchanged) raise a fabric toward its ceiling at RESOLVE, which the driver
      runs AFTER this season's MATTER and before the next one's. So holding a ring stops the front at
      that ring (a ring restored each RESOLVE opens every MATTER whole and passes no gap on); a mend
      at the source does not recall a ring MATTER has already pulled, which pulls the next ring
      itself (`test_in35_lattice_coupling.py`, both arms, in driver order). No new verb, role or module: the
      threadwork module stays unplugged (`proposals/2026-10-07-unplugged-systems-replug.md` §3.4,
      §6 items 3 and 5), and `systems/overview/sim/ms_track.py`'s stored 0-100 scalar and yearly
      rate have no place here -- a world track that moved by itself would be a fourth clock
      (`loop/census.py`: NO CLOCK GENERATES ANYTHING). This is matter wearing, the licensed clock.
    * NEVER BELOW 0: the share is at most the whole condition (`0 <= weight <= scale`, refused
      otherwise), so the coupling alone cannot overshoot, and `max(0, ...)` below still floors the write.
    * EVERY SITE, WHATEVER ITS KIND -- the lattice is the territories' fabric, not a kind, so nothing
      is special-cased; a Site with no territory above it couples to nothing and nothing to it.

    ⚠ THE CONTROL TAKES NOTHING: at weight 0 (the control) this returns `{}` before reading a Site or
    tracing a line, and the season is today's byte for byte. ⚠ WHAT IT DOES NOT BUILD: the SOURCE.
    No act yet strains the lattice AT ASKEHEIM (thread operations as a carrier, `H-85`, plan `33`) and
    the ground of Askeheim's ruins (T15) is built whole (SIT-1 (b)), so on `boot/realm.py::build_realm` a non-zero weight couples
    ordinary wear, `sabotage` (which lowers any present fabric it reaches) and repair, not a Calamity
    (`H-236`)."""
    weight = w.fixtures.get("lattice_coupling")
    if not weight:
        return {}
    if not 0 <= weight <= scale:            # `not ... <=`, so a NaN is refused too
        raise ValueError(f"lattice_coupling {weight} is not a share in [0, {scale}] (H-235)")
    out: dict = {}
    for sid, broken in world_q.broken_near(w)[0].items():
        gap = max(0, w.sites[sid].condition)          # the pull is toward a hole in the fabric
        if gap > 0 and (weight * gap) // scale:
            out[sid] = (weight * gap) // scale
    TRACE.decision(f"the lattice coupling pulls {len(out)} Site(s) toward a broken Site (condition 0) of their own or a bordering territory",
                   "v9 IN-35 / #457 FORCE-HAZARD; A-40",
                   chose="add the pull to the Site's kind's wear, read from the barrier's opening conditions",
                   alternatives=["a stored Mending Stability scalar decaying a year at a time (a fourth clock)",
                                 "read a neighbour's write of this barrier (a sorted pass, not a parallel map)"])
    return out


def _edges(w: "World", kind: str, floors_all: dict) -> tuple:
    """`(lowest, top)`: the lowest and the highest floor of the kind's `band_floors` cell. A kind whose cell is `{}` has no floor, so its one edge is
    the fixture `rupture_band` (B12a.64: a Site of such a kind is strained below it, and sound at or above it)."""
    cell = floors_all.get(kind) or {}
    edges = sorted(cell.values()) or [w.fixtures.get("rupture_band")]
    return edges[0], edges[-1]


def _rupture_rows(w: "World", floors_all: dict) -> dict:
    """B12a.64 (`16_PESSIMIST_WR_B` edit 2) `[ASSUMPTION; medium; Jordan to correct; revert: `lattice_coupling: 0`]`: `{site id: (pool, obstacle, opening
    condition)}` for each Site beside a broken Site (`world_q.broken_near`, the pull's own reading), read from the barrier's OPENING conditions like the pull is, before any
    wear is written. The POOL is the strain upon it, the count of broken Sites in its own and bordering territories, capped at `rupture_pool_cap`; the
    OBSTACLE is what holds it, `rupture_base` plus the Sites of its own territory standing in their top band (`_edges`; sound fabric beside it resists).
    `{}` at weight 0 before a Site or a row is read: the control takes no draw."""
    if not w.fixtures.get("lattice_coupling"):
        return {}
    cap, base = (w.fixtures.get(name) for name in ("rupture_pool_cap", "rupture_base"))
    near, where, by_terr = world_q.broken_near(w)
    sound = {t: sum(1 for n in ids if w.sites[n].condition >= _edges(w, w.sites[n].kind, floors_all)[1]) for t, ids in by_terr.items()}
    return {sid: (min(len(broken), cap), base + sound[where[sid]], w.sites[sid].condition) for sid, broken in near.items()}


def _ruptures(w: "World", token: Token, rows: dict, pull: dict, floors_all: dict) -> None:
    """THE BREAK IS DRAWN, after the wear write (B12a.64; `A-40`, `A-54`). Each Site of `rows` that now stands above 0 and below the lowest floor of its kind takes
    ONE keyed draw `(world_seed, tick, site id, "rupture")`, the pool rolled by the one roller against the row's obstacle, graded on the one ladder:
    Overwhelming and Success BREAK it (condition -> 0, emitting `site.ruptured`); Partial holds it (no write); Failure KNITS it (the fabric held: it recovers
    the pull it took this season, never above its opening condition, emitting `condition.worn`). Both writes are the `(Site, condition)` cell at MATTER, caused by the
    Site's wear Event (`W4`'s chain); L5 is kept: matter's licensed clock writing its own cell, no social row written, nobody made to act. A knit that recovers
    nothing (the Site took no pull) is not written (`H-135`)."""
    keyed = draw_factory(w.world_seed, lambda: w.tick)
    for sid in sorted(rows):
        s = w.sites[sid]
        pool, ob, opening = rows[sid]
        if not 0 < s.condition < _edges(w, s.kind, floors_all)[0]:
            continue
        degree = degree_from_net(roll_net_continuous(pool, rng=keyed(sid, "rupture")), ob)
        if degree is Degree.PARTIAL:
            continue
        broke = degree in (Degree.OVERWHELMING, Degree.SUCCESS)
        back = 0 if broke else min(pull.get(sid, 0), opening - s.condition)
        if not broke and back <= 0:
            continue
        prior_wear = w.last_emission_of("condition.worn", sid)
        w.write("condition", token,
                (lambda s=s: setattr(s, "condition", 0)) if broke else (lambda s=s, back=back: setattr(s, "condition", s.condition + back)),
                record_kind="Site", fieldname="condition", driver="Event",
                emits="site.ruptured" if broke else "condition.worn", subject=sid,
                causes=[prior_wear] if prior_wear else [ROOT])


class _HeldBefore(NamedTuple):
    """A person's ledger CUT AT A FLOOR, in the one shape `standing_of` reads (`p.id`, `p.ledger`) --
    so the gap over the past claims is `standing_of`'s own formula, never a second copy of it."""
    id: str
    ledger: list


def _standing_crossings(w: "World") -> list:
    """v9 SC-02 `22b` STEP 23 (`19_PLAN.md`): PRESSURE IS A PERSON-KEYED BAND CROSSING OF THE STANDING GAP.

    For each person: the gap (`decision/options.py::standing_of`, D-4: *pressure is the gap*) over the
    claims that had landed BEFORE last season's WITNESS (`world_q.landing_floor`, the boundary
    `questions_for` reads as *new*) against the gap over all of them. Where the two fall in different
    bands (`H-223`'s floors), one Event records the crossing, its causes THE DEPOSITS THAT COMPOSED
    THE GAP: the `claim.deposited` of every told claim about him that pairs (`agreement`, the owner of
    *pairs*) and of the claim of his own each was paired against (`LedgerReader.belief_among`, `_pair`'s
    mate). A claim with no deposit in the log (planted at build) contributes no cause.

    ⚠ IT EMITS AND WRITES NOTHING (L5, and the step's falsifier: *"a crossing produces a write rather
    than a question"*). No `changes`, no gate write; the consequence is the person's own later choice,
    through the question `world_q.questions_for` raises from this record, whose referents are the
    people whose claims made the gap. ⚠ AND IT IS NOT FANNED OUT AT WITNESS: it is returned to nobody.
    A standing is person-side (computed at sensing, stored nowhere); the person reads his own crossing
    from the record, and no channel would admit anyone else to it.

    ⚠ EITHER DIRECTION, UNLIKE `_crossings`. A site's band gates verbs and only a fall closes one; the
    step says *"if the band differs"*, and from `H-29`'s maximum-gap default a first pairing can only
    NARROW the gap, so a downward-only rule could never fire on the step's own artifact. Not composed
    on `_crossings` for that reason, and because these floors key no verb."""
    floors = tuple(w.fixtures.get("standing_band_floors"))
    decay = w.fixtures.claim_decay()
    out: list = []
    if not floors:
        return out                        # the control arm: one band, nothing can cross
    floor = world_q.landing_floor(w)
    for pid in sorted(w.persons):
        p = w.persons[pid]
        if not any(c.subject == pid for c in p.ledger):
            continue                      # `standing_of` reads only claims about himself: no gap to move
        past = [c for c in p.ledger if (c.when, c.lap) < floor]
        if len(past) == len(p.ledger):
            continue                      # nothing landed since: the same claims, the same gap
        before = standing_of(_HeldBefore(pid, past), w.fixtures, w.tick)
        after = standing_of(p, w.fixtures, w.tick)
        if bands_below(before, floors) == bands_below(after, floors):
            continue
        own = [c for c in p.ledger if c.subject == pid and c.source == "firsthand"]
        made: list = []
        for c in p.ledger:
            if c.subject == pid and c.source == "told_by" and agreement([c], own, w.tick, decay)[2]:
                mate = LedgerReader([o for o in own if o.predicate == c.predicate], tick=w.tick, decay=decay).belief_among()
                made.extend(x for x in (c, mate) if x not in made)
        causes = [d for d in (w.last_emission_of("claim.deposited", c.id) for c in made) if d]
        ev = Event(id=world_q.standing_crossing_id(w, pid), kind=STANDING_CROSSED, changes=[],
                   causes=causes or [ROOT], emitted_at=w.tick)
        w.log.append(ev)
        out.append(ev)
        TRACE.event(ev.id, ev.kind, ev.causes)
        TRACE.decision(f"{pid}'s standing gap crossed a band ({before} -> {after})", "19_PLAN step 23/S3-L5",
                       chose="RECORD the crossing; raise a question about the tellers; write nothing",
                       alternatives=["write a stress or a consequence (L5: a crossing MAY NEVER PRODUCE AN OUTCOME)"])
    return out


def _hardship_crossings(w: "World") -> None:
    """v17 HARDSHIP/1 (S3e): HUNGER AND DEARTH HAVE A START AND AN END, one Event at each and none between.

    A SETTLEMENT's hunger begins when `world_q.hunger` reads `starving` and ends when it next reads `fed` with its people there to eat, or when nobody is left there to be hungry
    (`empty`, or the settlement razed: `dearth`'s own "nobody left" rule, and S3d's side wiped out) `[ASSUMPTION; Jordan to correct]`. The REALM's dearth begins when the share of its peopled
    settlements with hunger begun reaches `Fixtures.dearth_opens_share` and ends when it falls below
    `dearth_closes_share` (`H-2309`, `H-2310`). What stands is read from the log: the last such Event about the place.

    ⚠ IT RECORDS AND DECIDES NOTHING, `_standing_crossings`' shape: no `changes`, no gate write, not returned to
    be witnessed. A town's start also carries why (`(rung, "hunger_cause", world_q.hunger_cause)`). `observed` names the place (`(rung, "hunger", band)` / `(realm, "dearth", towns hungry)`);
    a start cites the place's last `stores.changed` (a dearth, the hunger starts standing), an end cites its start."""
    standing: dict = {}
    for _, e in w.log.of_kinds((HUNGER_BEGAN, DEARTH_BEGAN, HUNGER_ENDED, DEARTH_ENDED)):
        if e.kind in (HUNGER_BEGAN, DEARTH_BEGAN):
            standing[e.observed[0].subject] = e.id
        else:
            standing.pop(e.observed[0].subject, None)

    def record(kind: str, place: str, predicate: str, value, causes: list, *also: Observation) -> str:
        ev = Event(id=H(w.world_seed, w.tick, place, f"crossing:{kind}"), kind=kind, changes=[], causes=causes or [ROOT],
                   emitted_at=w.tick, observed=(Observation(place, predicate, value), *also))
        w.log.append(ev)
        TRACE.event(ev.id, ev.kind, ev.causes)
        return ev.id

    draw, reach = world_q.subsistence_draw(w), world_q._beyond_towns(w)
    peopled: list = []
    for rid in sorted(w.rungs):
        if w.rungs[rid].kind != world_q.HUNGER_KIND:
            continue
        band = world_q.hunger(w, rid, draw)[0]
        if band != world_q.HUNGER_EMPTY:
            peopled.append(rid)
        if band == world_q.HUNGER_STARVING and rid not in standing:
            prior = w.last_emission_of("stores.changed", rid)
            standing[rid] = record(HUNGER_BEGAN, rid, "hunger", band, [prior] if prior else [],
                                   Observation(rid, world_q.HUNGER_CAUSE, world_q.hunger_cause(w, rid, draw, reach)))
        elif rid in standing and (band == world_q.HUNGER_EMPTY or band == world_q.HUNGER_FED and world_q.demanded(w, rid, draw)):      # `fed` is also read of a town whose people are all away
            record(HUNGER_ENDED, rid, "hunger", band, [standing.pop(rid)])
    (on, of_on), (off, of_off) = w.fixtures.get("dearth_opens_share"), w.fixtures.get("dearth_closes_share")
    for gone in sorted(r for r in standing if r not in w.rungs):        # razed while starving: no band is read of a place that is not there
        record(HUNGER_ENDED, gone, "hunger", world_q.HUNGER_EMPTY, [standing.pop(gone)])
    for realm in sorted(r for r, g in w.rungs.items() if g.kind == world_q.REALM_KIND):
        under = world_q._subtree(w, realm)
        towns = [rid for rid in peopled if rid in under]                 # the realm's own: a settlement outside it starves its own side
        hungry = [standing[rid] for rid in towns if rid in standing]
        if realm not in standing and towns and len(hungry) * of_on >= on * len(towns):
            record(DEARTH_BEGAN, realm, "dearth", len(hungry), hungry)
        elif realm in standing and (not towns or len(hungry) * of_off < off * len(towns)):      # nobody left: the shortage is over
            record(DEARTH_ENDED, realm, "dearth", len(hungry), [standing[realm]])


def _die(w: "World", token: Token, pid: str, cause: Optional[str] = None) -> None:
    """DEATH THROUGH THE ONE OWNER, written once for both MATTER callers (hunger, the bodies pass).
    `World.remove_person` is `_eff_kill`'s cascade, factored. Chained to the death WRITTEN about
    `pid` (`written=True`, H-129): a RESOLVE `person.died` anchors on the killer, so the anchor read
    would hand a killer who later dies here his victim's death as his cause.
    B12b.41: `cause` is the Event that brought the death where the caller has one (the hunger pass passes the fall that took the body to 0); the bodies clock's
    spell passes its own `body.changed` (R04.c2d B37.04); a caller that passes none chains to the prior death written about `pid`, else the seed."""
    prior_d = w.last_emission_of(PERSON_DIED, pid, written=True)
    # CP-T02-01: THE PER-SUBJECT FORM, `_eff_kill`'s. The write is handed a `Change` naming the person
    # and every seat his death empties (`death_subjects`), so the gate emits `person.died` as before
    # and one `tenure.closed` carrying each seat's receipt (`World.write`'s MATTER emission); the
    # closures and the pop stay in one `apply()`.
    w.write("exists", token, None,
            record_kind="Person", fieldname="exists", driver="Event",
            emits=PERSON_DIED, subject=pid,
            causes=[cause] if cause else ([prior_d] if prior_d else [ROOT]),
            change=Change(death_subjects(w, pid, ()), lambda pid=pid: w.remove_person(pid)))


def dock_petitions(w: "World", token: Token) -> None:
    """S-R04.c3.01 [ASSUMPTION; medium; Jordan to correct; revert: drop the call in `matter()`, this function, `rosters.yaml: matter_docketing_kinds` and its `event_reach` row]
    -- A HELD COMPLAINT IS DOCKETED FOR THE JUDGE IT WAS ADDRESSED TO. A `petition` Record is a complaint (`terms` the man it is about, `to` the persons it is addressed to); nothing
    puts one before a bench unless its holder `carry`s it, and nobody did. Each season, for each petition never docketed (a `DOCKETING_KINDS` Event whose `_docketing_ref` is the petition)
    whose matter is a person not on the docket now, a person it is addressed to who holds a live seat granting `determine` (`BENCH_BASIS`) that SITS OVER the matter's place
    (`state/gate.py::sits_over`, the write gate's own test), is not himself the matter and is not in custody (a detained holder's seats are suspended, `state/gate.py::_seat_grants`)
    has it docketed, one per seat per season: one gate write of the docket item `carry` writes (`_docket_item`, the petition named under `DOCKET_PETITION`), `matter.docketed` its Event,
    `causes[]` the Event that first named the petition Record, its making (AX-5), its anchor the petition. The complaint is the petition's, read from the Record (matter), never from a
    judge's ledger; the Event is served on the judge by name (`epistemic.py::_served`), so the judge's ledger holds it and `world_q.docket_question` asks him to speak and determine.
    Only the petition is remembered, so a second petition about a man docketed and since cleared is docketed in its turn, unless the matter is barred from reopening as `carry` and `open_case`
    bar it (`world_q.reopening_barred`, their `fresh` conjunct: dismissed or lapsed within `docket_lapse`): one admission rule for the three routes.
    v19 PARLIAMENT: a petition about a rung that needs Parliament's leave is docketed nowhere; the leave is asked by a `motion` and counted on the sitting day.
    ⚠ LAYER 1, GRADED CONVENTION (S-R04.c3.01; the lapse pass below is the same kind of read): `04` §A.2:173 gives `DocketItem` to CALENDAR and §A.2:174 gives MATTER "ttl/term" reads; this
    pass reads Records, the log, Tenures and Dates, each read MATTER already makes elsewhere in this file, and writes `(DocketItem, matter)`, a cell the write matrix gives MATTER."""
    from .effects_information import _dock
    from ..queries.person_q import addressees_of
    from ..state.carriers import in_custody
    from ..state.gate import BENCH_BASIS, sits_over
    # A petition is done when a docketing Event names it (`docketed_petitions`) -- else a matter `determine` cleared would be docketed again for a petition an `open_case` already put before the room.
    petitions = sorted(rid for rid in w.records if w.records[rid].kind == "petition")
    if not petitions:                                  # most seasons: no complaint, so no log scan
        return
    done = world_q.docketed_petitions(w)
    used: set = set()
    for rid in petitions:
        if rid in done or world_q.REFUSED_PLEA in world_q.pleas_answered(w).get(rid, ()):      # v19 PLEA: a lord's written no keeps it off their bench
            continue
        sm = w.records[rid].subject_matter or {}
        if "pardon" in (sm.get("asks") or ()):      # v19 STRAWS: a friend's plea for a man's release is no charge against him
            continue
        matter = world_q.carried_matter(w, rid)
        if not isinstance(matter, str) or matter not in w.persons or world_q.docketed(w, matter):
            continue
        if world_q.reopening_barred(w, rid):
            continue
        place = world_q.ground_of(w, matter)
        seat = next((t.object for to in addressees_of(sm) if to in w.persons and to != matter and not in_custody(w.persons[to].tenures)
                 for t in w.persons[to].tenures
                 if t.kind == "hold" and t.live and t.object in w.offices and t.object not in used
                 and BENCH_BASIS in t.granted_acts and sits_over(w, w.offices[t.object], place, matter)), None)
        if seat is None:
            continue
        used.add(seat)
        first = w.first_event_naming(rid)
        w.write("DocketItem", token, lambda matter=matter, rid=rid: _dock(w, matter, None, rid, lambda: None),
                record_kind="DocketItem", fieldname="matter", driver="Event",
                emits="matter.docketed", subject=rid, causes=[first.id if first is not None else ROOT])


def _standing_ration(w: "World", token: Token, larder_after: dict, short_seen: dict) -> bool:
    """B22.16 (`07_SE_campaign_supply_and_muster` (e); `standing_ration`): AN ARMY ABROAD EATS. Group `world_q.away` by the store of the seat each marched through; for each, `settlements.provision` feeds the
    group's weight units from what it may eat (`world_q.army_larder`: that store, then as the town it set out from is fed), net of what the towns have eaten this barrier (`larder_after`), and what it consumes is taken
    off those stores in that order, through the one `stores.changed` write of the debit loop below. Where it fed fewer than the group's units, the treasury's write carries a `shortfall:<kind>` Observation as a
    drained larder's does (`short_seen`). Returns whether any store was debited, so the yield is credited on the stores as this left them.

    PEACE ENDS A SIEGE (ruled by the coordinator, v19): a besieger who has heard that a peace ended the war between him and the town's holder lifts it and is home; the town keeps its holder and its stores. So does a commander still on the road to it. Until word comes he sits, or marches, on,
    and that is nobody's breach. [ASSUMPTION; Jordan to correct: he lifts it as soon as he has heard, so no besieger stays on past the news]

    A BESIEGER WHO CANNOT BE FED GOES HOME: where that fed fewer than its units, each siege whose march it fed is lifted, its commander no longer in the middle of it (he stands where he set out from
    already). [ASSUMPTION; Jordan to correct: any shortfall lifts it; the Event is `travel.turned_back`]"""
    if not w.fixtures.get("standing_ration"):
        return False
    units_at: dict = {}
    for _pid, (units, treasury) in sorted(world_q.away(w).items()):
        units_at[treasury] = units_at.get(treasury, 0) + units
    prov, debited, starved = composition.require(world_q.PROVISION), False, set()
    for treasury, units in sorted(units_at.items()):
        larder = world_q.army_larder(w, treasury, larder_after)
        inp = world_q.provision_input(w, units, larder)
        fed = prov(inp)
        if fed.troops < units:
            starved.add(treasury)
            gaps = tuple(Observation(treasury, f"{SHORTFALL_PREDICATE}:{k}", r * (units - fed.troops)) for k, r in inp.ration if r > 0)
            short_seen[treasury] = short_seen.get(treasury, ()) + gaps
            for k, _r in inp.ration:            # v19 SUPPLY: an unfed army is news even where the store is already empty, so the store is written (and reports) with nothing taken
                larder_after.setdefault(treasury, {}).setdefault(k, (w.rungs[treasury].stores or {}).get(k, 0))
        for k, n in fed.consumed:
            for rid, there in larder:
                if (take := min(n, there.get(k, 0))) > 0:
                    after = larder_after.setdefault(rid, {})
                    after[k], n, debited = after.get(k, (w.rungs[rid].stores or {}).get(k, 0)) - take, n - take, True
    sitting = world_q.besiegers(w)
    for p in (*sitting, *(q for _i, q in sorted(w.persons.items()) if world_q.marching(q) is not None)):
        act = p.under_way.act
        held_by = world_q.holder_faction_of(w, subject_of(act))
        if (p in sitting and world_q.seat_treasury(w, act.via) in starved) or world_q.peace_heard(w, p, seat_faction(w, act.via), held_by):
            w._ended.append((p.id, p.under_way))
            w.write("under_way", token, lambda p=p: setattr(p, "under_way", None), record_kind="Person", fieldname="under_way",
                    driver="Event", emits="travel.turned_back", subject=p.id, causes=[act.id])
    return debited


# -- E01 (DRW-1): THE SEASON'S DRAW -- the events no character causes (`01_AXIOMS.md` AX-5, the fourth motion) ----------------------
def _rungs_of(w: "World", kind: str) -> list:
    return sorted(rid for rid, r in w.rungs.items() if r.kind == kind)


def _holding_a_site(w: "World", site_kind: str, rung_kind: str, standing: bool = False) -> list:
    """The rungs of `rung_kind` that have a Site of `site_kind` at or beneath them; `standing`, only one not worn to nothing (a storm needs a harbour left)."""
    return sorted({r for s in w.sites.values() if s.kind == site_kind and (s.condition > 0 or not standing)
                   for r in ancestry(w, s.rung) if r in w.rungs and w.rungs[r].kind == rung_kind})


def _provinces_over(w: "World", lands: list) -> list:
    return sorted({world_q.enclosing_province(w, r) for r in lands})


def _of_the_realm(w: "World", rungs: list) -> list:
    """v19 DRAW: the rungs that stand in the realm. A foreign root and what it holds is no place for a card to fall: nobody of the realm would meet it. A world built with
    no realm rung at all (a hand-made one) has no foreign ground, and every rung stands."""
    if not any(r.kind == "realm" for r in w.rungs.values()):
        return rungs
    return [r for r in rungs if any(w.rungs[a].kind == "realm" for a in (r, *ancestry(w, r)) if a in w.rungs)]


#: `data/tensions.py::PLACE_SCALES`' kinds, each found in the world, foreign ground left out; `seat` is the holder's place and reads its card (`_places_for`).
_FOUND = {
    "territory": lambda w: _provinces_over(w, _rungs_of(w, "territory")),          # a card on the land falls on the whole province, or on a land no province lies over
    "farming_territory": lambda w: _provinces_over(w, _holding_a_site(w, "field", "territory")),
    "settlement": lambda w: _rungs_of(w, "settlement"),
    "harbour_town": lambda w: _holding_a_site(w, "harbour", "settlement", standing=True),
    "garrison": lambda w: [s for s in _rungs_of(w, "settlement") if _guard_cohorts(w, s)],   # men, not walls [ASSUMPTION; Jordan to correct]
    "household": lambda w: _rungs_of(w, "hearth"),
}
PLACE_FINDERS = {kind: (lambda w, found=found: _of_the_realm(w, found(w))) for kind, found in _FOUND.items()}


def _guard_cohorts(w: "World", rid: str) -> list:
    """The guard cohorts standing at or beneath `rid`: `world_q.guards_at`'s sworn weight, the cohorts among it. A garrison is these men."""
    return sorted({p for r in {rid, *descendants(w, rid)} if r in w.rungs for p in world_q.guards_at(w, r) if w.persons[p].is_cohort})


def _at_home(w: "World") -> dict:
    """`{person: the rung he lives in}` of those standing in it now: a `move` leaves the residence behind, and a sickness in a house finds who is there."""
    stands = world_q.home_of(w)
    return {p: home for p, home in world_q.residence_of(w).items() if stands.get(p) == home}


def _hungry_and_lived_in(w: "World", rid: str, seen: dict) -> bool:
    """A household with someone who lives there at home, in a settlement whose hunger band says a mouth is unfed."""
    if "homes" not in seen:
        seen["homes"] = _at_home(w)
    homes = seen["homes"]
    if not any(home == rid for home in homes.values()):
        return False
    town = world_q.settlement_at(w, rid)
    if town is None:
        return False
    if "draw" not in seen:
        seen["draw"] = world_q.subsistence_draw(w)
    return world_q.hunger(w, town, seen["draw"])[0] == world_q.HUNGER_STARVING


def _stores_above_two_seasons(w: "World", rid: str, seen: dict) -> bool:
    """Grain at and beneath a settlement above two seasons of its people's need; a place that needs none has no surplus to rot."""
    need = world_q.demanded(w, rid).get("grain", 0)
    held = sum((w.rungs[r].stores or {}).get("grain", 0) for r in {rid, *descendants(w, rid)} if r in w.rungs)
    return need > 0 and held > 2 * need


def _borders_broken_site(w: "World", rid: str, seen: dict) -> bool:
    """A territory next to one with TORN GROUND: a Site of a ground that does harm (`GROUND_HARMS`, the Southernmost's). A works not yet raised is not torn ground."""
    return world_q.borders_torn_ground(w, rid)


def _guest_from_sick(w: "World", rid: str, seen: dict) -> bool:
    """v19 SITES: somebody at home in `rid` stood, last season, in ANOTHER town where a sickness card had then fallen. The town and not the house; nobody travelling, nobody carries it."""
    if "carried" not in seen:
        then = w.tick - 1
        sick = {world_q.settlement_at(w, o.subject) for _, e in w.log.of_kinds(tensions_data.CARD_KINDS) if e.emitted_at == then
                for o in e.observed if (card := tensions_data.card_of(o.predicate)) is not None and card.family == "sickness"} - {None}
        homes = _at_home(w) if sick else {}
        seen["carried"] = {homes[t.subject] for t in w.tenures if t.kind == "contain" and t.subject in homes and t.since <= then and (t.live or t.until >= then)
                           and world_q.settlement_at(w, t.object) in sick - {world_q.settlement_at(w, homes[t.subject])}}
    return rid in seen["carried"]


def _coming_harvest(w: "World") -> int:
    """This season if it brings a harvest in, else the next that does."""
    return next((t for t in range(w.tick, w.tick + len(SEASONS_OF_YEAR)) if world_q.season_term(w, "yield", t) > 0), w.tick)


#: `data/tensions.py::CONDITIONS`, each read of the world. `None` is no condition.
PLACE_CONDITIONS = {
    None: lambda w, rid, seen: True,
    "not_poor_year": lambda w, rid, seen: world_q.season_spell(w, world_q.enclosing_province(w, rid), _coming_harvest(w)) <= 0,      # the harvest a drought would reach
    "stores_above_two_seasons": _stores_above_two_seasons,
    "hungry_and_lived_in": _hungry_and_lived_in,
    "borders_broken_site": _borders_broken_site,
    "seat_held_free": lambda w, rid, seen: True,     # `_places_for` offers a seat's place only where its holder is live and free
    "spring": lambda w, rid, seen: SEASONS_OF_YEAR[world_q.season_of_year(w)] == "spring",
    "guest_from_a_sick_place": _guest_from_sick,
    "winter": lambda w, rid, seen: SEASONS_OF_YEAR[world_q.season_of_year(w)] == "winter",
    "spring_or_autumn": lambda w, rid, seen: SEASONS_OF_YEAR[world_q.season_of_year(w)] in ("spring", "autumn"),
}
if set(PLACE_FINDERS) | {tensions_data.SEAT_KIND} != set(tensions_data.PLACE_SCALES) or set(PLACE_CONDITIONS) - {None} != set(tensions_data.CONDITIONS):
    raise Unspecified("the draw's place finders or conditions are not the card loader's", "loop/matter.py", needs="one list of each")


def _places_for(w: "World", card, seen: dict) -> list:
    """The rungs `card` may fall on this season, its condition held."""
    if card.place_kind == tensions_data.SEAT_KIND:
        places = [p for t in w.tenures if t.kind == "hold" and t.live and t.object == card.seat and t.subject in w.persons
                  and not world_q.restrained(w, t.subject, DETAIN_KIND)
                  and (p := world_q.place_of(w, t.subject)) in w.rungs]
    else:
        places = PLACE_FINDERS[card.place_kind](w)
    if any(kind == "garrison_loss" for kind, _ in card.effects):          # only where there are heads to lose (two is the floor)
        places = [p for p in places if any(w.persons[m].weight > 2 for m in _guard_cohorts(w, p))]
    for kind, args in card.effects:
        if kind == "site_share":                                          # only where there is a standing fabric of that kind to lose
            places = [p for p in places if any(s.condition > 0 for s in _sites_of(w, p, args["site"]))]
    return [p for p in places if PLACE_CONDITIONS[card.condition](w, p, seen)]


def _recently_fallen(w: "World", seasons: int, rest: int) -> tuple:
    """`({(card id, place)}, {card id})`: the cards drawn at a place fewer than `seasons` seasons ago, and the cards drawn anywhere fewer than `rest` seasons ago, read off
    the log (AX-5: nothing about a card is stored)."""
    pairs: set = set()
    resting: set = set()
    for e in reversed(w.log):
        ago = w.tick - e.emitted_at
        if ago >= max(seasons, rest):
            break
        if e.kind in tensions_data.CARD_KINDS:
            for o in e.observed:
                if (card := tensions_data.card_of(o.predicate)) is not None:
                    if ago < seasons:
                        pairs.add((card.id, o.subject))
                    if ago < rest:
                        resting.add(card.id)
    return pairs, resting


def _sites_of(w: "World", place: str, kind: str) -> list:
    here = {place, *descendants(w, place)}
    return sorted((s for s in w.sites.values() if s.kind == kind and s.rung in here), key=lambda s: s.id)


def _card_store_share(w: "World", token: Token, place: str, args: dict, cause: str) -> list:
    """A share of the fullest store of that kind at or beneath the place is lost; rounded up, so a stocked place always loses at least one."""
    kind = args["store"]
    held = [(-(w.rungs[r].stores or {}).get(kind, 0), r) for r in {place, *descendants(w, place)} if r in w.rungs]
    most, rid = min(held)
    lost = -(-(-most) * args["per_mille"] // PER_MILLE)
    if lost:
        rung = w.rungs[rid]
        left = {kind: -most - lost}
        # A store emptied has no later debit or spoilage write to report it, so this one does.
        seen = _stock_report(w, rid, left, w.fixtures.get("stock_report"), {}, {}, spoiled=True) if not left[kind] else ()
        w.write("stores", token, lambda: rung.stores.update(left), record_kind="Rung", fieldname="stores", driver="Event",
                emits="stores.changed", subject=rid, causes=[cause], observed=seen)
    return []


def _site_news(w: "World", site, before: int, after: int) -> tuple:
    """What a wear write reads for the site's holders (`world_q.worn_news` says who), on the road a drained larder's shortfall takes: `()` unless it passed a step."""
    return (Observation(site.id, world_q.SITE_WORN_PREDICATE, after),) if world_q.site_step_passed(w, site, before, after) else ()


def _card_site_share(w: "World", token: Token, place: str, args: dict, cause: str) -> list:
    """The first standing Site of that kind at or beneath the place loses that share of its condition, rounded up (v19 FIELDS, decision B1: a fifth)."""
    floors = w.fixtures.get("band_floors")[args["site"]]
    for s in _sites_of(w, place, args["site"]):
        if s.condition <= 0:
            continue
        before = s.condition
        after = before * (PER_MILLE - args["per_mille"]) // PER_MILLE
        mark = len(w._emitted_by_write)
        w.write("condition", token, lambda s=s, after=after: setattr(s, "condition", after), record_kind="Site", fieldname="condition",
                driver="Event", emits="condition.worn", subject=s.id, causes=[cause], observed=_site_news(w, s, before, after))
        worn = w._emitted_by_write[mark] if len(w._emitted_by_write) > mark else None
        return _crossings(w, s.id, floors, before, s.condition, worn.id if worn else None)
    return []


def _lower_body(w: "World", token: Token, pid: str, person, after: int, cause: str, floors: dict, observed: tuple = ()) -> list:
    """A HARM THAT ONLY LOWERS (a sickness card, broken ground): the body falls to `after`, never above what it was nor above his ceiling, through
    `_write_body`, chained to `cause`; returns the band crossings."""
    was = person.body
    fell = _write_body(w, token, pid, person, min(was, after, person.body_ceiling), observed, cause=cause)
    return _crossings(w, pid, floors, was, person.body, fell.id if fell else None)


#: E05a (v17 DRW-3): THE SOUTHERNMOST'S GROUNDS (SIT-1 (b)) AND WHETHER ARRIVING ON EACH DOES HARM. Locked ground does none.
GROUND_HARMS = world_q.GROUND_HARMS      # owned by `world_q`, whose priest reads it too (v19 PARISH)


def _arrival_harm(w: "World", token: Token) -> list:
    """WHOEVER'S STAY IN HARMFUL GROUND BEGAN THIS LAST SEASON IS LOWERED ONE BAND OF BODY, once per arrival, by the kind of ground and nobody
    exempt. A stay is his unbroken run of `contain` edges on one ground, the last of them live, and it began last season where the run's first edge opened
    then: a second leg inside the ground neither begins a stay nor hides one. The ground a rung
    stands on is the nearest one at or above it (locked ground inside a trembling territory stays locked); a person with
    no edge before the stay came from nowhere (placed there when the world was made, or minted there) and is not harmed, and one whose last place was razed
    long since came from somewhere and is. One band: to just under the highest body floor he stands at; a man already under every floor is not
    lowered, and harm never takes a body to nothing. The write cites the act's Event that opened the stay (its leg's id is `_relocate`'s) and carries the `(pid, "body", v)`
    Observation the mend's does, so who stands with him sees him hurt. He mends after a whole season without a new hurt, as anyone does. One who goes in and comes out within
    a season is not harmed. [ASSUMPTION; Jordan to correct]
    ⚠ LAYER 1, GRADED CONVENTION: `04` §A.2:174 gives MATTER Sites and bodies to read; this reads `contain` Tenures and the log too, as `dock_petitions` does."""
    harms = {s.rung: GROUND_HARMS[s.kind] for s in w.sites.values() if s.kind in GROUND_HARMS}
    if not any(harms.values()):
        return []
    then, legs = w.tick - 1, {}
    for t in w.tenures:
        if t.kind == "contain" and t.subject in w.persons:
            legs.setdefault(t.subject, []).append(t)                       # in the order he made them
    ground = lambda rung: next((r for r in ancestry(w, rung) if r in harms), None)
    floors, out = w.fixtures.get("band_floors").get("body", {}), []
    for pid, edges in sorted(legs.items()):
        if not edges[-1].live or edges[-1].since != then:                   # nobody who did not travel last season began a stay in it
            continue
        here = ground(edges[-1].object)
        if here is None or not harms[here]:
            continue
        first = len(edges) - 1
        while first and ground(edges[first - 1].object) == here:
            first -= 1
        if not first or edges[first].since != then:
            continue
        person = w.persons[pid]
        floor = max((f for f in floors.values() if f <= person.body), default=None)
        if floor is None or floor <= 1:
            continue
        leg = edges[first].id
        cause = next((e.id for e in w.log if e.emitted_at == then and any(H(w.world_seed, then, pid, f"leg:{act}") == leg for act in e.causes)
                      and any(o.subject == pid and o.predicate == world_q.AT_STEM for o in e.observed)), ROOT)        # v17 M.D1: the arrival, and not the setting out, which cites the same act
        out.extend(_lower_body(w, token, pid, person, floor - 1, cause, floors, body_observed(pid, floor - 1)))
    return out


def _card_body_step(w: "World", token: Token, place: str, args: dict, cause: str) -> list:
    """Those who live at the household and are at home, or the garrison's men, are lowered one spell step (`Fixtures spell_step`). A card does not kill: a body stops at 1.
    A named person hurt by one keeps the hurt through the season that follows. [ASSUMPTION; Jordan to correct]"""
    if w.rungs[place].kind == "hearth":
        sick = sorted(p for p, home in _at_home(w).items() if home == place)
    else:
        sick = _guard_cohorts(w, place)
    floors, step, out = w.fixtures.get("band_floors").get("body", {}), int(w.fixtures.get("spell_step")), []
    for pid in sick:
        person = w.persons.get(pid)
        if person is None or person.body <= 1:
            continue
        out.extend(_lower_body(w, token, pid, person, max(1, person.body - step), cause, floors))
    return out


def _card_garrison_loss(w: "World", token: Token, place: str, args: dict, cause: str) -> list:
    """Each guard cohort at the place loses a share of its heads, at least one, never below two: a cohort of one is a man and no garrison (`Person.is_cohort`)."""
    for pid in _guard_cohorts(w, place):
        person = w.persons[pid]
        after = max(2, person.weight - max(1, person.weight * args["per_mille"] // PER_MILLE))
        if after < person.weight:
            w.write("weight", token, lambda person=person, after=after: setattr(person, "weight", after), record_kind="Person", fieldname="weight",
                    driver="Event", emits="weight.changed", subject=pid, causes=[cause])
    return []


def _card_paper_to(w: "World", token: Token, place: str, args: dict, cause: str) -> list:
    """v19 SITES (DEC-4): A SEALED INSTRUCTION REACHES THE SEAT'S HOLDER. One `dispensation`, addressed to nobody in the realm, lying with the holder and held by him; its
    `terms` are one of the card's, drawn. WITNESS deposits what it says to him who came to hold it, as for any paper. No court can judge it and nobody else learns of it."""
    seat = args["seat"]
    holder = world_q.hold_force(w, seat).subject          # `_places_for` offered the seat's place only where it has one
    keyed = draw_factory(w.world_seed, lambda: w.tick)
    terms = max(args["terms"], key=lambda t: keyed(t, f"paper_terms:{seat}").random())
    rid = f"rec:{cause}"
    record = Record(rid, holder, "dispensation", subject_matter={"terms": terms, "to": [], "at": None, "force": None})

    def arrive() -> None:
        w.records[rid] = record
        w.add_tenure(Tenure(f"t_{rid}_hold", holder, rid, "hold", w.tick))
    # `actor` is he who takes it: the hold is his own edge (`04` §C.2, T-m), so no basis beyond the owner's is asked of the gate.
    # ⚠ LAYER 1 AMBIGUITY, NAMED AND PICKED: `01_AXIOMS` AX-5 has a drawn card change "only a physical or outside fact, never [...] a tenure". The one edge here is the envoy's
    # custody of a foreign power's own letter, read as an outside fact: no act is formed, and no seat or bond of the realm moves.
    w.write("record", token, arrive, record_kind="Record", fieldname="received", driver="Event", emits="record.created", subject=rid, causes=[cause], actor=holder)
    return []


#: `data/tensions.py::PLACE_EFFECTS` (`set_spell` and `landings_short` write nothing: `world_q.season_spell` and `world_q.landings_short` read the card's Event back), each through the gate.
CARD_EFFECTS = {"store_share": _card_store_share, "site_share": _card_site_share, "body_step": _card_body_step, "garrison_loss": _card_garrison_loss, "paper_to": _card_paper_to}
_READ_BACK = {"set_spell", "landings_short", "road_days"}
if set(CARD_EFFECTS) != set(tensions_data.PLACE_EFFECTS) - _READ_BACK:
    raise Unspecified("the draw's effects are not the card loader's", "loop/matter.py", needs="one list of effects")


def draw_cards(w: "World", token: Token) -> list:
    """E01 (DRW-1, DRW-2): one card a family a season, within `cards_per_territory`, `cards_per_realm`, `card_recurrence_seasons` and `card_rest_seasons`. v19 DRAW: THE CARD IS
    DRAWN FIRST, among those of its family that have somewhere to fall and are not resting, and then its place, so a card that fits one office falls about as often as one that
    fits fourteen harbours. Which family goes first, which card, and which place are keyed draws on (seed, tick, place, purpose) -- the tick is the year and the season --
    so one seed gives one draw. Each card that falls is one actorless Event of `data/tensions.py::CARD_KINDS` at its place, its id carried as the Observation
    `(place, "card:<id>", True)`: at `learns: addressee` the value is None, which no ledger takes (WITNESS), so who stands there learns that some card
    fell and not which. Its effects (`CARD_EFFECTS`) follow it, each its own write. Every write's Event reaches WITNESS through MATTER's emission buffer;
    what is returned is the band crossings, which the caller adds. [ASSUMPTION; Jordan to correct: there is no chance of nothing; within the limits, each family with a card that may fall does so each season.]"""
    deck = [c for c in tensions_data.deck() if c.family in tensions_data.DRAWN_FAMILIES]
    if not deck:
        return []
    crossings: list = []
    keyed = draw_factory(w.world_seed, lambda: w.tick)
    recent, resting = _recently_fallen(w, int(w.fixtures.get("card_recurrence_seasons")), int(w.fixtures.get("card_rest_seasons")))
    per_territory, per_realm = int(w.fixtures.get("cards_per_territory")), int(w.fixtures.get("cards_per_realm"))
    used: dict = {}
    seen: dict = {}
    fallen = 0
    families = sorted({c.family for c in deck}, key=lambda f: (keyed("realm", f"card_family:{f}").random(), f))
    for family in families:
        if fallen >= per_realm:
            break
        allowed: dict = {}                       # card id -> (card, the places it may fall this season)
        for card in sorted((c for c in deck if c.family == family and c.id not in resting), key=lambda c: c.id):
            places = [p for p in _places_for(w, card, seen)
                      if used.get(world_q.enclosing_province(w, p) or p, 0) < per_territory and (card.id, p) not in recent]
            if places:
                allowed[card.id] = card, places
        if not allowed:
            continue
        cid = max(sorted(allowed), key=lambda c: keyed(c, f"card:{family}").random())
        card, places = allowed[cid]
        place = max(sorted(places), key=lambda p: keyed(p, f"card_place:{cid}").random())
        ground = world_q.enclosing_province(w, place) or place
        used[ground] = used.get(ground, 0) + 1
        kind = (tensions_data.CARD_SPELL if card.spells else
                tensions_data.CARD_SPREAD if card.scale == "territory" and card.learns == "place" else tensions_data.CARD_DRAWN)
        prior = w.last_emission_of(kind, place)
        fallen += 1
        mark = len(w._emitted_by_write)
        w.write("card", token, lambda: None, record_kind="Rung", fieldname="card", driver="Event", emits=kind, subject=place,
                causes=[prior] if prior else [ROOT],
                observed=(Observation(place, f"{tensions_data.CARD_PREDICATE}:{card.id}", True if card.learns == "place" else None),))
        fell = w._emitted_by_write[mark].id
        for effect, args in card.effects:
            if effect not in _READ_BACK:
                crossings.extend(CARD_EFFECTS[effect](w, token, place, {**args, "seat": card.seat}, fell))
        seen.clear()                                     # a later family's condition reads the world this one left
    return crossings


def matter(self, token: Token, actorless: Optional[list[Event]] = None) -> list[Event]:
    w = self.w
    w.step = Step.MATTER
    TRACE.step("MATTER", "enter"); TRACE.barrier(2, "MATTER")
    w.discard_caches()
    # G2. THE TENURE STORE IS REHOMED HERE, AT THE LAST BARRIER BEFORE THE FREEZE, AND ONLY HERE.
    # `_rehome` routes a Tenure added before its subject Person existed onto that Person's own
    # list, so `person_side_eligible` and `questions_for` -- which read `p.tenures`
    # directly (`budget` reads none since B43.01) -- see it. DELIBERATE owns nothing and holds no token (`04 §A.2`), so it cannot
    # host it (`ED-IN-0206`). Here is sufficient because nothing between this line and any
    # DELIBERATE lap can create a Person -- no step does (every `Person(` construction in the
    # tree is in `harness/`; nothing in `loop/` or an effect constructs one). The world is NOT
    # frozen across a season's later laps: RESOLVE thaws it every lap (`w.frozen = False`,
    # `loop/resolve.py`), so the freeze protects nothing here and the no-Person-construction
    # fact does the whole of the work.
    w._rehome()
    emitted: list[Event] = []

    # S31.2: the EVENT CHANNEL and the DEATH CASCADE run SERIALLY, BEFORE the parallel
    # section, because both CROSS OWNERS (S31.1). S31.1 exception 3: an actorless event is
    # ONE Event spanning many rungs -- sharding it per rung BREAKS causes[], because ONE
    # CAUSE IS ONE ID.
    TRACE.decision("MATTER's cross-owner operations", "S31.1",
                   chose="serial: the actorless event channel; then parallel over Sites",
                   alternatives=["shard the event channel per rung (breaks causes[]: one cause is one id)"],
                   not_implemented=["the death cascade (S31.1 exception 2)",
                                    "bodies, larders, yield (S25's other rows)"])
    for e in (actorless or []):
        w.log.append(e); emitted.append(e)
        TRACE.event(e.id, e.kind, e.causes)

    # `requisitionable` is read at the barrier's entry, before the cards and the debit write any `Rung.stores`.
    stock_mode = w.fixtures.get("stock_report")
    kept = keeping(w)           # ED-FA-0158: how well each lord kept their town this season, asked once, before the first write
    require_member(stock_mode, STOCK_REPORTS, f"stock report {stock_mode!r} is not in the roster", "H-243",
                   law="§G -- declare it, default it, sweep it; an unknown arm silently reading `off` would "
                       "make the sweep report the control twice")
    stocked_before = ({rid: world_q.requisitionable(w, rid) for rid in w.rungs}
                      if stock_mode == "crossing" else {})

    # E01: THE SEASON'S CARDS, before anything a card may change is read (a drought is read by this season's yield).
    emitted.extend(draw_cards(w, token))

    # -- TERM MATURATION (#353 `:491-492`) ------------------------------
    # "MATTER matures terms; each maturation is A PERSON'S PAST ACT RIPENING, with `causes[]`
    # pointing at the act that wound the clock." This is the second link of `PLAN.md` §6.3's
    # chain and the only mechanism in the design by which one season's act reaches into a
    # later one WITHOUT anybody acting again.
    #
    # ⚠ AND IT STOPS IF THE MAKER IS GONE, which #353 gives as the reason the lawful version
    # beats the clock-driven one: "a half-made copy now correctly STOPS if the copyist is
    # jailed, which the MATTER-driven version gets wrong: A COPY THAT FINISHES ITSELF." The
    # check is on the winder still existing, not on a clock.
    for rid in sorted(w.records):
        rec = w.records[rid]
        # v11 CR-55: `<=`, NOT `==`, AND ONCE. A stage that missed its due tick (its winder was gone at
        # it) matured never under `==`; it matures at the first barrier its winder is back, and not
        # again. WHICH STAGES HAVE MATURED is read off the record's last `term.matured` Event, taken
        # BEFORE this pass emits any: every stage due by that Event's tick matured at it, since one pass
        # matures every stage due by its own tick. `Record.matured` is one bool for all stages and says
        # nothing of which; no per-stage count is stored.
        matured_by = None
        for n, st in enumerate(list(rec.stages)):
            if not is_clock_stage(st):     # B24.25: a filed/excluded/answered stage of a case file is no clock and ripens nothing
                continue
            due, label, wound_by = st[0], st[1], st[2]
            if due > w.tick:
                continue
            if matured_by is None:
                last_id = w.last_emission_of("term.matured", rid, written=True)
                matured_by = w.log[w.log.positions[last_id]].emitted_at if last_id else -1
            if due <= matured_by:
                continue
            holder = next((t.subject for t in edges_to(w, "hold", rid) if t.live), None)
            if holder is None or holder not in w.persons:
                TRACE.note(f"{rid} stage {label!r} did not mature: its winder is gone "
                           "(#353 :496 -- a half-made copy STOPS rather than finishing itself)")
                continue
            # `causes[]` names the EVENT that created the record where there is one, so the
            # chain WALKS; #353 says "the act that wound the clock" and the act's own
            # emission already names that act, so pointing at the emission preserves the
            # provenance and adds a link rather than restating one.
            prior = next((e.id for _, e in reversed(w.log.naming((rid,)))), wound_by)
            # ⚠⚠ **THROUGH THE GATE, RULED BY JORDAN 2026-09-10.** A hand-built `term.matured`
            # Event would report a change that did not happen (`ID-9`): nothing mutates
            # `rec.stages`, and `(Record, stages)` is `steps: [RES]`, `class: ACTS`, *"terms are
            # act-declared, never MATTER-advanced"* -- so a MATTER-step Event would claim a change
            # to the one field the matrix forbids MATTER to touch. The row to name is
            # `(Record, matured)`.
            # ⚠ THE GATE EMITS, AND THAT IS THIS FILE'S OWN PRECEDENT: `stores.changed` and
            # `condition.worn` route this way, `H-12` is `ruled` that *"MATTER emits an Event per
            # write so crossings have an antecedent"*, and `04 §C.2` has the gate apply the write
            # and emit. A hand-built Event beside a gate that emits is a second emitter.
            # ⚠ NO `emitted.append` AND NO `TRACE.event` HERE, AND BOTH OMISSIONS ARE LOAD-BEARING.
            # The gate traces (`world.py:461`) and buffers, and this function DRAINS the buffer at
            # its end (`emitted.extend(w._emitted_by_write)`), so appending here would put the
            # maturation in `emitted` TWICE, and WITNESS fans out whatever it is given.
            w.write("matured", token,
                    lambda rec=rec: setattr(rec, "matured", True),
                    record_kind="Record", fieldname="matured", driver="Event",
                    emits="term.matured", subject=rid, causes=[prior])

    # -- A TENURE'S DECLARED TERM MATURES (`T-n`, plan position `17b`) ---------------------
    # `04 §A.2` gives this barrier *"the maturation of declared terms"* and `04 F.3` names the
    # carrier and the writer: *"`Tenure.term`; MATTER matures it; the causation rule generalises to
    # two causes"*. So every LIVE edge whose `term.matures_at` has come is closed here, one gate write
    # each, with `causes = [term.declared_by]` -- `04 §B.8`: *"a `matures_at` MATTER matures with
    # `causes[] = term.declared_by`"*; AX-5: *"a matured term cites the act that wound it"*. That act
    # is the `oblige` that opened the edge, or the last `transfer` that paid its upkeep, so a lapse is
    # a story with an author, walkable back to the hand that last wound the clock.
    #
    # ⚠ THROUGH CALENDAR WAS REJECTED BY LAYER 1 BY NAME, AND IT WAS THE OBVIOUS SIBLING. `Date.due_at`
    # vs `w.tick` is structurally the same comparison, but `04 §B.8`'s synthesis call: *"Rejected:
    # routing term expiry through CALENDAR, which makes a term un-endable when nobody acts -- the
    # exact ratchet `T-n` exists to forbid."* A term is matter's clock (AX-5), not the calendar's.
    #
    # ⚠ THE OPPOSITE POLARITY FROM THE RECORD BRANCH ABOVE, AND DELIBERATELY. A half-made copy STOPS
    # when its copyist is gone, because PRODUCTION needs a maker. A term of service LAPSES whether or
    # not anyone is left to pay it, because a lapse needs nobody -- that is its whole point: an
    # interregnum that leaves nobody seated to pay dissolves the household, with nobody acting.
    #
    # ⚠ THE GATE, NOT THIS LOOP, DECIDES THAT IT IS LAWFUL. `matured_term` is S15.3's pre-check
    # generalised to its second cause (`World.write`); F3 then observes the write and admits it only
    # as `T-n` -- actorless, a pure closure, of an edge whose own term (read from BEFORE the write)
    # has `matures_at <= w.tick` (`state/gate.py::tenure_write_basis`). `<=` and not `==`: a term
    # that should have matured at a barrier this world skipped (a hand-driven fold, a builder that
    # starts mid-campaign) still lapses at the next one rather than living forever.
    # ⚠ ORDER: SORTED BY EDGE ID (subject, then object, breaking ties), so the emission order -- and
    # with it every emission id's draw ordinal -- is a property of the world, not of store order (R4).
    # Since IN-10 (a) a computed `oblige` forms and executes, and `_eff_oblige` opens it with the
    # term `w.tick + oblige_term` (`17a`), so this branch moves a realm run once such a term
    # matures; a `confer`'s seat-hold carries a term only when the act declares one
    # (`effects_governance._declared_term`, IN-10 (b)), which no computed act does.
    # S-R01.motion.04: A MATURED DUTY CLOSES AS `duty.lapsed`, NOT `tenure.closed`. A term of service running out is no
    # seat lost, and the strife flow read the one kind (`rosters.yaml: strife_kinds`, `joins`) as a seat taken from its
    # holder; `duty.lapsed` sits in `never`, beside `duty.taken` and `duty.probation`, the oath's other kinds. ⚠ A SEAT
    # IS THE EXCEPTION AND KEEPS `tenure.closed`: a provisional `hold` that matures IS a seat lost, and the vacancy
    # readers (`person_q`, `world_q.vacancies`) read it as the claim `(seat, tenure.closed, True)` -- the kind the edge's
    # own kind chooses (`hold` or not), no entity named. Every other closer (a death, `release`, `revoke`) keeps
    # `tenure.closed`. [ASSUMPTION; medium; Jordan to correct; revert: `emits="tenure.closed"` for every edge here,
    # `duty.lapsed` struck from `write_matrix.yaml`'s (Tenure, until) `emits:` and from `strife_kinds.lists.never`.]
    for t in sorted((t for t in w.tenures if t.live and t.term is not None
                     and t.term.matures_at <= w.tick and not (keeps_for(w, t) is not None and held_ruler(w, t.object) is not None and not world_q.held_in_place(w, t.subject))),      # a captive's rule is kept for them until they are free, or whoever keeps it is taken too
                    key=lambda t: (t.id, t.subject, t.object)):
        w.write("until", token,
                lambda t=t: setattr(t, "until", w.tick),
                record_kind="Tenure", fieldname="until", driver="Event",
                emits=TENURE_CLOSED if t.kind == "hold" else TERM_LAPSED, subject=t.id, causes=[t.term.declared_by],
                matured_term=t.id)

    # -- A DOCKET ITEM HELD TOO LONG LAPSES (v11 CR-55; `H-356`) ------------------------------------
    # A dead party (`remove_person` closes his edges and never touches `w.docket`), a venue that seats
    # no bench and a matter that is no person each hold an item no `determine` will clear, and
    # `docket_question` keeps naming it. One rule covers all three and asks why none: an item held
    # beyond `Fixtures docket_lapse` seasons is taken off the docket, slot and all, by one gate write,
    # `matter.lapsed`, `causes` the Event that put it there (`world_q.lapsing_items`, which reads the age
    # off the item's own beginning and stores none). ⚠ LAYER 1, GRADED CONVENTION (B10-13 Lens B): `04` §A.2:173
    # gives `DocketItem` to CALENDAR and §A.2:174 gives MATTER 'ttl/term'; the lapse is read as a ttl, and
    # MATTER is chosen over CALENDAR because it runs before DELIBERATE (`loop/driver.py`); moving it into
    # CALENDAR changes log order (not hash-neutral) and `matter.lapsed` is not in §A.2:173's emits. The log
    # and act-store read in `lapsing_items` is outside §A.2:174's may-read list. THIS BARRIER IS FIRST IN THE SEASON, BEFORE
    # DELIBERATE: a bench is never deliberating a matter in the lap that lapses it. SUBJECT: the
    # venue where there is a sitting (the room that hears of it), else the matter, else the petition.
    for item, docketed_by_ev in world_q.lapsing_items(w, w.fixtures.get("docket_lapse")):
        venue = world_q.slot_venue(w, item)
        subject = venue or item.get("matter") or item.get(world_q.DOCKET_PETITION) or item.get("date")
        w.write("DocketItem", token,
                lambda item=item: w.docket.__setitem__(slice(None), [d for d in w.docket if d is not item]),
                record_kind="DocketItem", fieldname="matter", driver="Event",
                emits="matter.lapsed", subject=subject,
                causes=[docketed_by_ev] if docketed_by_ev else [ROOT])

    # -- A HELD COMPLAINT IS PUT BEFORE THE BENCH IT WAS ADDRESSED TO (S-R04.c3.01); `rid in done` is what stops a petition being docketed twice, not this pass's place after the lapse
    dock_petitions(w, token)

    # -- CLAIM CONFIDENCE DECAY IS NOT WRITTEN HERE (B09.01; `W4` / `H-40`) ---------------------------
    # MATTER stops walking ledgers. A claim fades as it is READ: `state/ledgers.py::present_confidence` (the deposit,
    # less `Fixtures.claim_decay()` per season elapsed) is asked by every reader of a held claim's confidence, so
    # `Claim.confidence` holds the value it was deposited at, nothing writes it, and no `claim.decayed` Event marks
    # a claim's fall: "it reached zero" is a function of `present_confidence`, and a reader that wants the moment
    # calls it at two ticks (`(Claim, confidence)` in `write_matrix.yaml` names no step and no kind).

    # -- PRESSURE: A PERSON'S STANDING CROSSES A BAND (v9 SC-02 `22b` step 23) ----
    # Logged and kept out of `emitted` (nobody witnesses another's standing): see the docstring.
    _standing_crossings(w)

    # -- LARDERS, THEN YIELD (`W8`) -------------------------------------
    # #353 §25 fixes the ORDER and this code follows it rather than choosing one: *"Events
    # resolve FIRST, then bodies, larders, yield, travel, wear."* So a season's subsistence is
    # drawn against LAST season's stores and production replenishes afterwards, which is a
    # substantive difference — the reverse order would let a rung eat what it had not yet
    # produced, and no rung could ever run short. `test_w8_...order...` asserts it.
    #
    # v9 IN-21 / `H-26`: ONE draw per season per TERRITORY, keyed on the clock and the territory's rung id
    # (v10 CL-EVENTS (1), M16 (b)), owned by `world_q.season_factor_of`; `season_factors_by_rung` is its
    # per-rung reading, `((rung, factor), ...)` for every rung a Site stands on, which `ProduceInput.factor`
    # carries to `settlements.produce`. With `season_factor_draw` empty (the control arm; live since B12b.43) every rung
    # reads the bare `season_factor` and nothing is drawn.
    factor = world_q.season_factors_by_rung(w)
    scale_ = w.fixtures.get("condition_scale")

    # -- THE DRAW IS PER EATER, UP THE LARDER LADDER (item 3a) -------------------
    #
    # ⚠⚠ PER EATER, AT `nearest_store`, NOT PER RUNG AGAINST THAT RUNG'S OWN STORES. `H-11` says
    # *draw from the containing rung's stores, scaled by weight*; eaters sit at hearths and stores
    # sit at settlement rungs, so a per-rung draw would count zero eaters wherever there was
    # anything to eat, and the whole subsistence step would be inert on the world that ships.
    #
    # ⚠ `p.weight`, NOT `len(eaters)`. `Person.weight` is the cohort multiplier -- *"A COHORT IS A
    # PERSON AT weight > 1"* (`state/carriers.py`) -- so counting heads would make a cohort of two
    # hundred eat like one man.
    #
    # ⚠⚠ AND SINCE PLAN POSITION `24f` ONLY A COHORT EATS (`ED-IN-0255`: subsistence is *"a
    # territorial issue"*, carried by *"NPC synecdoches"*, and *"lords and guild members"* do not
    # worry about it). The exemption is the larder draw's (`settlements.larder_draw`), the one owner,
    # so nothing below changes: a `weight == 1` person is simply absent from the draw, so he debits
    # no larder, is never in `short_by_person`, and item 3b below never falls his body for dearth. The
    # eaters are `cohorts.yaml`'s authored rows, one per populated rung, seated at world-gen by
    # `boot/realm.py::build_realm`. `tests/test_territorial_subsistence.py` holds the
    # falsifier on the built realm: under a non-zero `body_step`, an office-holder under a
    # settlement in dearth keeps his body while that settlement's cohort draws and its body falls.
    #
    # ⚠ THE PRE-PASS EXISTS TO KEEP THE EMISSION ORDER, not because the arithmetic needs it. The
    # draw could be hoisted into its own pass over persons, and that would reorder every
    # `stores.changed` relative to its rung's `yield.taken` across the whole season — a golden
    # move for a reason that has nothing to do with this change. Accumulating per SOURCE rung and
    # applying it inside the existing per-rung loop leaves `test_w8_matter_draws_before_it_
    # produces_which_is_353s_stated_order` measuring what it was written to measure.
    #
    # ⚠ AND THE RUNNING VIEW IS WHAT MAKES SCARCITY BIND. The writes are deferred to the gate, so
    # without `left` every eater would be shown the FULL larder and two of them could spend the
    # same unit — `loop/effects.py`'s own header names that defect for `transfer`.
    # `band_floors["body"]` — the SAME table the site gate and `decision.budget` already read.
    # `H-38` closed with *"`Site.condition` is the model"*, and this spends that closure rather
    # than minting a `band_floors.person` second scheme.
    # B12b.40: `World._subsistence_shortfall` is NOT cleared here. It holds the LAST barrier's record until `subsist_input` has read it (`short_before`, the crossing test)
    # and is overwritten below with this pass's; nothing between reads it.
    floors_body = (w.fixtures.get("band_floors") or {}).get("body", {})
    growth = w.fixtures.get("growth_rate")
    if not (isinstance(growth, (int, float)) and 0 <= growth < float("inf")):     # `not ... <=`: a NaN or negative rate is refused, not read as 0
        raise ValueError(f"growth_rate {growth!r} is not a finite non-negative rate (H-49)")
    # ⚠ PLAN POSITION `19d`: THE ARITHMETIC ABOVE LIVES IN ONE OWNER, `settlements.larder_draw`, which
    # `settlements.subsist` runs (E2, below); this pass derives its writes from that outcome.
    # `demanded`/`delivered` need the same arithmetic, and a second copy would let MATTER feed a
    # person the Queries call hungry. Since v9 IN-07 E1 the arithmetic is the
    # `settlements.larder_draw` module entry's (`modules/settlements/larder.py`), and
    # `subsistence_draw` is its host projection, keeping the record's shape and order.
    # ⚠ v9 IN-07 E2: THE DERIVATION -- the per-source debit, who is short, which
    # larders drained, each drained rung's gap, whose body falls and the larder left -- is the
    # `settlements.subsist` step_call's (`modules/settlements/subsist.py`), called ONCE, here, on the
    # host's projection (`world_q.subsist_input`). Its outcome is ordered tuples in the order the old
    # loop built its dicts; the dicts below are rebuilt in that order, which reaches
    # `r.stores.update(...)`'s key order (not the content hash: GO-07 folds a mapping sorted by its
    # encoded keys). Every write stays here.
    # Window invariant: the debit and credit below are absolute values computed from this snapshot, so
    # nothing between here and the per-rung loop may write `Rung.stores` (a writer placed there is overwritten).
    # -- v10 CR-23: THE STOCK REPORT, READ AT THE BARRIER'S ENTRY (`H-243`) ---------------------------
    # A larder's stock reaches the seats over it at a CROSSING: MATTER's LAST actorless `stores` write to
    # a rung in this barrier -- the credit write where the rung yields, else the debit write -- carries
    # `_stock_report`'s Observation, and WITNESS deposits it to `world_q.governors_of` and to the write's other witnesses (IN-22's seat
    # route, unchanged). `requisitionable` was read at the barrier's entry, above the cards (which may
    # write `Rung.stores`) and the debit (the two writes below are the barrier's only ones before the wear step's spoilage write, B12c.03, which
    # is a rung's last when its rate is nonzero and reports from the stock it leaves). The
    # act-side writers are NOT crossings by this definition and report nothing: `loop/effects_shared.py`'s
    # debit and credit (every effect calling `_debit`/`_shift`: `transfer`, `requisition`, `found`, `build`
    # at RESOLVE, `march` at ENCOUNTER) run actor-borne, between barriers (a larder
    # an act drains or fills enters the next MATTER at its new level, so the act's own flip is never reported), and
    # `harness/scarce.py`'s planted treasury is a builder's write before any season.
    sub_in = world_q.subsist_input(w)
    sub = _step_call(SUBSIST)(sub_in)
    short_by_person = {pid: dict(kinds) for pid, kinds in sub.short_by_person}
    short_at = dict(sub.short_at)         # B12b.41: the rung each short cohort was short at, where its fall's cause is read
    larder_after = {rid: dict(kinds) for rid, kinds in sub.larder_after}
    # -- THE SHORTFALL RIDES ON THE DRAINED LARDER'S OWN WRITE (plan position `19d`) -------------
    #
    # A larder that runs dry while a mouth is still unfed is the one moment the gap between
    # `demanded` and `delivered` becomes a fact at a PLACE. This records it there as an
    # `Observation` on the `stores.changed` Event that the same write already emits:
    # `(rung, "shortfall:<kind>", demanded - delivered)`. WITNESS deposits it into whoever witnesses
    # that write: anyone standing at the rung (`co_located`) and anyone holding it
    # (`document_key`). `decision/options.py::_from_shortfall_claim` then reads `kind` and `amount`
    # off the claim, so a `transfer` formed from the question the claim raises carries both, and its
    # `to` is the drained rung itself (the question's referent).
    #
    # ⚠ NO NEW EVENT, NO NEW KIND, NO NEW WRITE, AND EACH IS REFUSED FOR A REASON. A shortfall is not
    # a state change (L3: an aggregate is never a field, so there is nothing to write), and a
    # hand-built `subsistence.short` Event would need an anchor that `anchor_of` can reach. `_crossings`
    # anchors on the write that crossed; a rung with no write has no receipt to name. The larder
    # write DOES exist at exactly this moment. A drained source was drawn (`take >= 1`: the larder walk
    # only returns a rung holding `> 0`), so the gate emits `stores.changed` there, and
    # `Event.observed` is the field for *what was read to reach this Event* (`W-B`). Only its
    # writer is new, here at MATTER.
    #
    # ⚠ L5 HOLDS: THE OBSERVATION DECIDES NOTHING. Nobody is starved into an act here. A witness holds
    # a claim, the claim may raise a `claim_landed` question, and any transfer is that person's own
    # choice (S36.1: *"every arrow is a person's act"*).
    #
    # ⚠ WHAT THIS DOES NOT REPORT, and it is registered, not hidden (`H-160`):
    #   * (CHANGED at B12b.40, D-69.) A LARDER THAT WAS NEVER STOCKED. An eater whose walk finds nothing (`source None`)
    #     drains no rung, so no larder write carries the gap; `settlements.subsist` now reports the crossing at the
    #     rung that ever held the kind, else the ladder's first (`SubsistInput.short_before`, `.once_held`), and it rides the
    #     first short cohort's `body.changed` (`unridden`, below). The emission is the CROSSING into dearth, not the
    #     state: once reported, the next short season is silent, like a band that is crossed once.
    #   * (LIFTED at v9 IN-22; `world_q.governors_of`, `witness.py::SEAT_CHANNEL`.) A GOVERNOR WHO
    #     NEITHER STANDS AT THE RUNG NOR HOLDS IT: WITNESS now deposits this record into every live seat whose purview contains it.
    # The value is the SUBTREE's gap (`demanded(w, S) - delivered(w, S)`), not only the part owed by
    # eaters whose walk ended at `S`. It counts people under `S` fed short by a larder below `S`,
    # and so NESTS: a hearth larder and its settlement's can both report one hungry household. That
    # is the Query's own meaning, and it is stated here rather than hidden.
    #
    # The gap is the module's (`SubsistOutcome.shortfalls`, `demanded - delivered` over the subtree
    # by the same `drawn_under`); the Observation and its predicate are host vocabulary.
    short_seen: dict = {      # drained rung -> (Observation, ...), sorted by kind
        src: tuple(Observation(src, f"{SHORTFALL_PREDICATE}:{k}", n) for k, n in gaps)
        for src, gaps in sub.shortfalls}
    # B12b.40 (D-69): A FIRST DEARTH IS REPORTED ONCE. `sub.shortfalls` now names a rung the dearth CROSSED at even where no source gave out (`subsist`); that rung has no
    # debit write this barrier if it was already empty (or never stocked), so its Observation rides the `body.changed` write of the first short cohort homed under it
    # (the falls loop below, `observed=`), or, where nobody falls, the store's own write. `unridden` is those, rung -> Observations. WITNESS routes it to the rung's governors by `Observation.subject` (`world_q.governors_of`), no edit there.
    # B22.16: the standing ration, after the larder's own draw and before the yield; `produced_on` is what the yield is credited on.
    keeps = _keeps_worse(w, world_q._draw_dict(sub.draw))      # read at this season's meal, before anybody falls or moves
    produced_on = tuple((rid, tuple(kinds.items())) for rid, kinds in sorted(larder_after.items())) if _standing_ration(w, token, larder_after, short_seen) else sub.larder_after
    produced_on = _old_grain_goes(w, larder_after) or produced_on
    # AN EMPTY STORE'S NEED IS KNOWN (ruled by the coordinator, v19): it rides the dearth report the ladder already makes, never a write of a store that did not change. EVERY season someone under it goes short, each store
    # at or above them that holds nothing of the kind and is asked for some is named with what is asked of it, so whoever governs it can levy for it: a town still hungry is heard again.
    kind, chain_of, home_of_row = w.fixtures.get("default_store_kind"), dict(sub_in.chains), {row.pid: row.home for row in sub.draw.rows}
    hungry = set(short_seen) | {home_of_row[pid] for pid in short_by_person if pid in home_of_row}
    draw = world_q._draw_dict(sub.draw) if hungry else None
    for rid in sorted({a for src in hungry for a in ancestry(w, src)}) if stock_mode != "off" else ():
        if rid in w.rungs and not (w.rungs[rid].stores or {}).get(kind) and (need := _need(w, rid, kind, larder_after, draw)) > 0:
            short_seen[rid] = short_seen.get(rid, ()) + (Observation(rid, f"{NEED_PREDICATE}:{kind}", need),)
    unridden = {rid: seen for rid, seen in short_seen.items() if not larder_after.get(rid)}
    if short_by_person:
        # ⚠ A SHORTFALL EMITS NOTHING AND DECIDES NOTHING, on L5's rule: a threshold crossing
        # *"MAY NEVER PRODUCE AN OUTCOME"*. Inventing starvation here would be the outcome L5
        # forbids, and it would be a social consequence written at MATTER, which is L4. It is
        # recorded so a run can be read. ⚠ IT IS NOW KEYED ON THE PERSON RATHER THAN THE RUNG,
        # which is the shape item 3b needs — the shortfall is what falls a BODY, and a body
        # belongs to a person. Since `24f` that person is always a cohort: the territorial
        # population's body, never a lord's.
        sample = dict(sorted(short_by_person.items())[:5])
        TRACE.note(
            f"{len(short_by_person)} eater(s) could not meet subsistence; "
            f"{'first 5 of them' if len(short_by_person) > 5 else 'all of them'}: {sample}"
            f" -- recorded, not acted on (L5: a crossing produces no outcome). The FULL set is "
            f"`World._subsistence_shortfall`, which `harness/populated.py` reads")
    # Reported by `census`, and read by the loop since B12b.40 (`world_q.subsist_input`'s `short_before`). It is
    # what makes the shortfall MEASURABLE rather than only traceable, and it is item 3b's input.
    w._subsistence_shortfall = short_by_person

    # -- THE SHORTFALL FALLS A BODY (item 3b) -----------------------------------
    #
    # ⚠⚠ `AX-5` NAMES THE WORLD'S SELF-MOTIONS, among them: matter wears, memory decays, a body falls. The write
    # matrix licenses `(Person, body)` at `[MAT, RES]` (`social: false`, emitting `body.changed` /
    # `person.died`), and this is the producer at MATTER, so an empty larder is a fact about
    # somebody and not a number in a trace.
    #
    # ⚠ IT IS STILL NOT AN OUTCOME, AND L5 IS WHY. A body falling and a band being crossed are
    # EMISSIONS. Nobody is starved into an act here; the crossing becomes a `Question` through
    # REACH and the consequence is somebody's own later choice. The one thing that follows
    # mechanically is death at zero, and that is `(Person, exists)`'s own licensed cell rather
    # than a social consequence written at MATTER.
    #
    # ⚠ THE READ/WRITE ASYMMETRY `CLAUDE.md` §0.1 pt 1 IS ABOUT, AND IT IS WHY THIS WRITES
    # `w.persons[pid]` RATHER THAN A LOCAL. `decision.budget` reads `p.body` TODAY, through the
    # `_TenureView`-backed person the world holds. A write landing on a copy — or on a `Person`
    # the rehome replaced — leaves every reader seeing the full body forever, with every test
    # still green. `LB-3b` asserts the crossing AND the budget drop for exactly that reason:
    # either half alone is satisfiable by a write nobody reads.
    # v9 IN-07 E2: the loss (`body_step x units short`), the `body_step = 0` control arm (no fall, no
    # write) and death at zero are the module's (`SubsistOutcome.falls`); the writes are these.
    for fall in sub.falls:
        pid = fall.pid
        person = w.persons.get(pid)
        if person is None:
            continue
        was = person.body
        # B12b.40: the crossings no larder write carried (`unridden`) ride the first fall of a cohort homed under the rung, sorted by rung, each once.
        under = [rid for rid in sorted(unridden) if rid in chain_of.get(home_of_row.get(pid), ())]
        carried = tuple(o for rid in under for o in unridden.pop(rid))
        fell = _write_body(w, token, pid, person, fall.body_after, carried, short_at.get(pid))
        emitted.extend(_crossings(w, pid, floors_body, was, person.body,
                                  fell.id if fell else None))
        # B12b.36 (`07_SE_population_census` (b), (c)): A STARVING COHORT THINS BEFORE IT DIES. `famine_loss` is the per-mille of its weight a cohort whose body stands
        # under the lowest body band's floor loses this season; 0 is THE CONTROL (no read of the floor, no write, death at body 0 as before). The cause is the
        # `body.changed` just written (`fell`), not a log search. `Person.weight` has THREE runtime writers, all at MATTER: this thinning, the regrowth below (B12b.38, `weight.changed`) and a card (`_card_garrison_loss`). ⚠ THE LAYER AMBIGUITY, NAMED AND PICKED (layer-conformance B4):
        # `04` §A.2 lists `weight` under `loop/census`; `holonic` §25 and §29 put deaths at MATTER and bar a clock at CENSUS. The cell is `[MAT, CEN]` (the write matrix),
        # the thinning is written here beside the death it defers, and CENSUS keeps individuation; `04` is not edited.
        loss = w.fixtures.get("famine_loss")
        floor = (w.fixtures.get("band_floors") or {}).get("body", {}).get("withdrawal_only")
        if loss and floor is not None and person.is_cohort and person.body < floor:
            # [JUSTIFIED: engine/season/hole_register.yaml H-49, whose `site:` names `famine_loss`, in thousandths]
            after = max(2 if fall.body_after > 0 else 1, person.weight - max(1, person.weight * loss // 1000))      # a crowd of two is not thinned to one person, whom no larder feeds and no birth adds to: it dies at body 0
            if after != person.weight:
                w.write("weight", token, lambda person=person, after=after: setattr(person, "weight", after),
                        record_kind="Person", fieldname="weight", driver="Event",
                        emits="weight.changed", subject=pid, causes=[fell.id] if fell else [ROOT])
        # (c): at body 0 a cohort dies only at weight 1 (S9: a cohort is a person at weight > 1, so one head left is the person); with `famine_loss` 0 the test is today's.
        if fall.body_after <= 0 and (person.weight <= 1 or not loss):
            # death through the one owner: see _die; B12b.41: it cites the fall that brought it
            _die(w, token, pid, cause=fell.id if fell else None)

    # ED-SE-0122: a want of salt fells nobody, so what no fall carried is carried by the store, written with nothing taken (`_standing_ration`'s way).
    for rid in unridden:
        larder_after[rid] = {kind: (w.rungs[rid].stores or {}).get(kind, 0)}

    # -- A FED BODY MENDS (B12b.14, `09_WR_provided_arcs` edit 2, `H-211`'s rising half) ----------
    # `body_mend` False is THE CONTROL: this block is skipped, no write, no crossing, the season is today's. True is the arm: a cohort whose
    # RATION of bread this season (units taken over units wanted, over its draw cells -- the outcome's own `draw.rows`, so the ration and the fall read one draw)
    # exceeds one half steps UP by `body_step x (2 x ration - 1)`, to its ceiling `max(body, body_ceiling)` and no further (the `tend` heal's ceiling,
    # `loop/effects_combat.py`). UNDECIDED (6) reading (a): the fall above stays B12a's DRAWN loss and is not replaced by a signed step, so at a ration
    # of one half or less nothing is written here. The rise is written AFTER the falls on the body as the falls left it (a cohort that fell this season
    # and died is gone and is skipped), and its crossing is the UPWARD one (`_crossings(..., rising=True)`), so a mend across a floor is audible.
    # The arithmetic is integer (`body_step x (2 x taken - wanted) // wanted`, a positive floor, as `subsist`'s own `int(...)` truncation).
    if w.fixtures.get("body_mend"):
        step = int(w.fixtures.get("body_step"))
        for row in sub.draw.rows:
            want, take = (sum(c[i] for c in row.cells if c[0] in GROWN_KINDS) for i in (1, 2))      # of bread: a want of salt slows nobody's mending, nor does salt mend (ED-SE-0122)
            person = w.persons.get(row.pid)
            if person is None or want <= 0 or 2 * take <= want:
                continue
            after = min(max(person.body, person.body_ceiling), person.body + step * (2 * take - want) // want)
            if after <= person.body:
                continue
            was = person.body
            mended = _write_body(w, token, row.pid, person, after)
            emitted.extend(_crossings(w, row.pid, floors_body, was, person.body,
                                      mended.id if mended else None, rising=True))
        # WOUNDS: A NAMED PERSON MENDS ONE STEP EACH WHOLE SEASON WITHOUT A NEW HURT (near death, badly hurt, hurt, sound: the floors of `band_floors["body"]`,
        # then his own `body_ceiling`, which a fight to the death may have lowered for life). He eats no larder (ED-IN-0255), so the ration step above never
        # reaches him. "Without a new hurt": nothing lowered him last season or in this barrier so far (`Person.hurt_at`, written by `Person.hurt`). The same
        # `body_mend` switch and upward predicate; the write carries the `(pid, "body", v)` Observation `_eff_kill` and `tend` write, so a witness's claim
        # of the wound is superseded by a claim of the mended body.
        for pid in sorted(w.persons):
            person = w.persons[pid]
            if person.is_cohort or person.body >= person.body_ceiling or (person.hurt_at is not None and person.hurt_at >= w.tick - 1):
                continue
            was = person.body
            after = min([person.body_ceiling, *(f for f in floors_body.values() if f > was)])
            mended = _write_body(w, token, pid, person, after, body_observed(pid, after))
            emitted.extend(_crossings(w, pid, floors_body, was, person.body, mended.id if mended else None, rising=True))

    # E05a: HARM ON ARRIVAL, after every mend of this barrier, so the band lost is still lost when he next chooses (before the mends it was made good at once).
    emitted.extend(_arrival_harm(w, token))

    # -- THE BODIES CLOCK: AGEING AND ILLNESS (v9 IN-34, FORCE-BODIES) ------------
    #
    # #457 D2 answered [medium; Jordan to correct]: ageing and illness are in scope, a HAZARD READER
    # only, rates swept. The hazard is `world_q.body_hazard` -- a Query over `Person.born` -- and
    # this pass is its one writer: ONE KEYED DRAW per living person (`draw_factory`, keyed on
    # (world_seed, tick, pid, purpose), so the same seed gives one death and no other stream moves).
    # Read AFTER the hunger pass, so a person who starved this barrier is already gone and cannot
    # die twice.
    # ⚠ THE CONTROL TAKES NO DRAW: with both rates at 0 (the control; they ship at 0.04 and 0.001 from B37.10) the pass is skipped at the `if` below, so
    # the season is today's. A NaN or negative rate is truthy, enters, and `body_hazard` refuses it.
    # ⚠ WHAT THE DEATH REACHES: an actorless `person.died` is placed where `remove_person` took him
    # out (`world_q.event_place`, H-206), so persons standing there hold claims naming the dead
    # holder. A `tenure.closed` naming each seat he held is emitted by `_die` itself (v10 CP-T02-01).
    # R04.c2d B37.04 (`HAP_A` edit 4): THE STRIKE IS THE PASS'S KEYED DRAW AGAINST `body_hazard`; WHAT THE STRIKE DOES IS A GRADED ROLL (`bodies.spell`, keyed
    # `(world_seed, tick, pid, "spell")`), not a death. "An illness is a lowered body": Overwhelming he shrugs it off; Success he ails (`body` falls `spell_step`);
    # Partial he is gravely ill (`2 x spell_step`); Failure with his body at or above the TOP floor brings him low (to one below the LOWEST floor); Failure with his body
    # already under the top floor kills him (`_die`). Every band but the last is recoverable (`tend`, `body_mend`). The strikes are read before any write of the pass.
    # THE KILLING FAILURE WRITES HIS BODY TO 0 FIRST, as hunger's fall does, so the death cites a `body.changed` that carries the spell's terms (`observed=`):
    # the card's table writes nothing there, but then the death would cite whatever body write last touched him (hunger's, a wound's) and read as that.
    # [ASSUMPTION: "the top floor" is the highest of `band_floors["body"]`, "the last floor" the lowest -- basis: the table's "body at or above the top floor" is the
    # ordinary man's; "falls to one below the last floor" is below `withdrawal_only`. Jordan to correct.]
    if float(w.fixtures.get("age_step")) or float(w.fixtures.get("illness_rate")):
        keyed = draw_factory(w.world_seed, lambda: w.tick)
        # the larder is walked ONCE for the barrier where a hunger factor will read it (the bodies pass writes no store, and an individual eats none)
        fed = world_q.subsistence_draw(w) if float(w.fixtures.get("illness_rate")) and w.fixtures.get("spell_want_factor") else None
        struck = tuple(pid for pid in sorted(w.persons)
                       if (hazard := world_q.body_hazard(w, pid, fed)) > 0 and keyed(pid, "body_hazard").random() < hazard)
        if struck and floors_body:
            degrees = dict(_step_call(SPELL)(world_q.spell_input(w, struck, lambda person: party_end(person, w.fixtures))).rows)
            top, last = max(floors_body.values()), min(floors_body.values())
            step = int(w.fixtures.get("spell_step"))
            for pid in struck:
                person, degree = w.persons[pid], degrees[pid]
                if degree == Degree.OVERWHELMING:
                    continue
                was = person.body
                # HALE: at the top floor, or at his own ceiling where a fight's mark has lowered it under the floor (`body_ceiling`): a marked man at his full is not "already weakened".
                kills = degree == Degree.FAILURE and was < min(top, person.body_ceiling) and not world_q.ruler_spared(w, pid, False)      # ED-FA-0129: a ruler largely immune is laid low and lives
                if degree == Degree.FAILURE:
                    after = 0 if kills else min(was, last - 1)
                else:
                    after = max(1, was - step * (2 if degree == Degree.PARTIAL else 1))     # only a failing roll kills: Success and Partial leave him at 1 at the least
                if after == was and not kills:
                    continue        # a body already at the least a roll leaves it (a mark's ceiling, or 1) is no change, and no write
                fell = _write_body(w, token, pid, person, after, world_q.spell_terms(w, pid, fed))
                emitted.extend(_crossings(w, pid, floors_body, was, person.body, fell.id if fell else None))
                if kills:
                    _die(w, token, pid, cause=fell.id if fell else None)

    # ⚠ v9 IN-07 E3: THE YIELD AND CREDIT ARITHMETIC -- per Site whose own
    # `rung` is this rung, per `SITE_YIELD` base, the condition- and `season_factor`-scaled `int(...)`,
    # zero entries dropped, then `stores + produced` read after this rung's debit -- is the
    # `settlements.produce` step_call's (`modules/settlements/produce.py`), called ONCE, here, AFTER
    # `settlements.subsist` (#353 §25: draw before produce), on the host's projection
    # (`world_q.produce_input`, the stores read BEFORE this loop's debit writes, with E2's
    # `larder_after` handed in so the module credits the debited larder, as this loop's order did).
    # Its rows are ordered tuples; the writes stay here.
    # The hands ratio, ONE per rung (`world_q.labour_ratios`: under 1 where a town is short of hands), read here and handed down unchanged. It is read AFTER
    # this season's body pass above, so a crowd that lost heads or died this MATTER does not work this MATTER's yield.
    hands = world_q.labour_ratios(w)
    short_of_hands = {rid for rid, ratio in hands if ratio < 1}
    prod = _step_call(PRODUCE)(world_q.produce_input(w, scale_, factor, produced_on, hands))
    yielded = {row.rung: (dict(row.produced), dict(row.credited)) for row in prod.rows}

    # v19 PROVINCES: A place's fields are worked by its own people and what they bring in is its town's store's, which the place's people draw from up the ladder (`world_q.land_of`).
    # `own` is the module's credit for a rung that keeps what it made, `sent` what each town is brought by its places: one write a larder, so the stock report on it states the level it ends with.
    own: dict = {}
    sent: dict = {}
    places = geo_data.place_rungs()
    for rid, (produced, credited) in sorted(yielded.items()):
        town = world_q.land_of(w, rid, places)
        if town == rid:
            own[rid] = credited
            continue
        for k, n in produced.items():
            sent.setdefault(town, {})[k] = sent.get(town, {}).get(k, 0) + n

    for rid in sorted(w.rungs):
        r = w.rungs[rid]
        # The debit is the module's (`SubsistOutcome.larder_after`: changed rungs only, each take
        # already capped at what was there); the write and its `observed=` are these.
        after = larder_after.get(rid)
        if after:
            prior = w.last_emission_of("stores.changed", rid)
            # `observed=`: the shortfall this draw left at `rid` if it ran dry here (`19d`,
            # above). Empty for every larder that met its mouths, which is every one the
            # shipped worlds draw. v10 CR-23: a rung that yields nothing makes this its LAST write,
            # so the stock report rides it, after the shortfall.
            seen = short_seen.get(rid, ())
            if rid not in own and rid not in sent:
                seen = seen + _stock_report(w, rid, after, stock_mode,
                                            stocked_before, kept, worse=keeps.get(rid, Fraction(1)))
            w.write("stores", token,
                    lambda r=r, after=after: r.stores.update(after),
                    record_kind="Rung", fieldname="stores", driver="Event",
                    emits="stores.changed", subject=rid,
                    causes=[prior] if prior else [ROOT],
                    observed=seen)
        # `yield` — #353 §25's *"only here"* row. The base is the SITE's, scaled by its
        # condition and then by `season_factor`, so a worn place produces less without a
        # second wear concept (`H-93`, and `rosters.yaml: site_yield` for why). The arithmetic is
        # `settlements.produce`'s (above); a rung with no nonzero yield has no row and no write.
        # ⚠ THE SITE'S OWN `rung`, NOT THE RUNG'S `sites` LIST: that list is a BACK-REFERENCE
        # NOTHING MAINTAINS (empty for every rung in the corpus), so reading it would make the whole
        # yield step INERT. `Site.rung` is the maintained side (S12), and reading the side that is
        # actually written is the difference between a step that runs and a step that merely
        # exists (§0.2). (`world_q.produce_input` hands the module `Site.rung`.)
        if rid in yielded:
            produced = yielded[rid][0]
            prior_y = w.last_emission_of("yield.taken", rid)
            ground = world_q.enclosing_province(w, rid)
            # A harvest a drought made poorer says so: the card is a cause of the grown yield (`world_q.drought_on`).
            dry = world_q.drought_on(w, ground, w.tick) if ground and world_q.GROWN_KINDS & produced.keys() else None
            w.write("yield", token,
                    lambda r=r, produced=produced: object.__setattr__(r, "yield", dict(produced)),
                    record_kind="Rung", fieldname="yield", driver="Event",
                    emits="yield.taken", subject=rid,
                    causes=[c for c in (prior_y, dry) if c] or [ROOT],
                    # B12b.25 (A-54, C3-R7): THE YIELD IS A FACT WITH A SIZE -- the produced map, sorted, and the band this territory's season draw
                    # landed in (`None` at the control: nothing is drawn). A receipt field a chronicle may print; no reader in the loop branches on it.
                    spec=(tuple(sorted(produced.items())), world_q.season_band_of(w, ground)) + (("short of hands",) if rid in short_of_hands else ()))
        if rid not in own and rid not in sent:
            continue
        credited = dict(own.get(rid, ()))
        for k, n in sent.get(rid, {}).items():
            credited[k] = credited.get(k, (r.stores or {}).get(k, 0)) + n       # `r.stores` already holds the debit above (the gate applies a write in the call)
        prior_s = w.last_emission_of("stores.changed", rid)
        # v10 CR-23: the credit is this rung's last write of the LARDER MOTION, so the stock report rides it (the spoilage write after it attaches a second, net of spoilage like this one).
        w.write("stores", token,
                lambda r=r, credited=credited: r.stores.update(credited),
                record_kind="Rung", fieldname="stores", driver="Event",
                emits="stores.changed", subject=rid,
                causes=[prior_s] if prior_s else [ROOT],
                observed=_stock_report(w, rid, credited, stock_mode,
                                       stocked_before, kept, worse=keeps.get(rid, Fraction(1))))

    # -- CROWDS GROW, HEAD BY HEAD (B12b.38 as card FEED/1 re-forms it; closes CR-08's rising half) ----------
    # `growth_rate` 0 is THE CONTROL: no draw, no write. Otherwise, in the harvest season, a cohort at full body (`condition_scale`), housed (`residence_of`), fed in full this season (not in
    # `short_by_person`, not among `sub.falls`), in whose town nobody went short (`short_towns`) and whose town draws on a year's food (`world_q.short_of_a_years_food`), draws each of its heads at
    # `growth_rate`, one keyed stream per cohort (`(world_seed, tick, pid, "growth")`), and gains what the draw gives up to the room in its home (`population` under
    # `capacity`, the bound `migrate`'s `has_room` reads). `Person.weight` is the one field written; the count of persons is not touched. The write is MATTER's, beside the
    # falling thinning above (`write_matrix.yaml`'s `(Person, weight)` is `[MAT, CEN]`); CENSUS writes no clock (`holonic` §29). The population is read afresh per cohort,
    # so two cohorts of one town cannot both take its last place; a village's crowd needs the room in its village and in its town.
    if growth and world_q.harvest_tick(w) == w.tick:      # once a year, in the harvest season, with the harvest in (ED-SE-0131): a year's food is what must last till the next
        homes = world_q.residence_of(w)      # a cohort that starved at this barrier is gone
        hungry_pids = {pid for pid in short_by_person if world_q.went_hungry(w, pid)}
        short_towns = {world_q.settlement_at(w, home_of_row[pid]) for pid in hungry_pids} - {None}
        short_towns |= world_q.short_of_a_years_food(w)
        fell_pids = {f.pid for f in sub.falls}
        keyed = draw_factory(w.world_seed, lambda: w.tick)
        chance = min(1.0, growth)
        for pid in sorted(w.persons):
            person = w.persons[pid]
            home = homes.get(pid)
            if not person.is_cohort or home is None or person.body < scale_:
                continue
            if pid in hungry_pids or pid in fell_pids:
                continue
            if world_q.settlement_at(w, home) in short_towns:
                continue
            if person.under_way is not None and person.under_way.place is None:       # v17 M.D1: one on a road drew on no larder, and was not fed
                continue
            room = min(world_q.capacity(w, r) - world_q.population(w, r, homes) for r in {home, world_q.land_of(w, home)})
            if room <= 0:
                continue
            stream = keyed(pid, "growth")
            born = min(room, sum(stream.random() < chance for _ in range(person.weight)))
            if not born:
                continue
            prior = w.last_emission_of("weight.changed", pid, written=True)
            w.write("weight", token, lambda person=person, born=born: setattr(person, "weight", person.weight + born),
                    record_kind="Person", fieldname="weight", driver="Event",
                    emits="weight.changed", subject=pid, causes=[prior] if prior else [ROOT])

    # S25: NO SOCIAL QUANTITY MOVES HERE. L4 at its sharpest.
    scale = w.fixtures.get("condition_scale")
    # v9 IN-35: the lattice coupling, read off every Site's opening condition BEFORE the parallel map
    # writes one (`_lattice_strain`). `{}` at weight 0.
    pull = _lattice_strain(w, scale)
    file_edges(w)
    w._in_parallel_map = True
    floors_all = w.fixtures.get("band_floors")
    # B12a.64: `{}` at weight 0 (no Site read, no row read, no draw taken); else the strained Sites and what bears on each, read BEFORE any wear is written.
    rupture = _rupture_rows(w, floors_all)
    for s in w.sites.values():
        before = s.condition
        # NO SILENT DEFAULT -- unregistered kind raises. Plus the coupling's pull: ONE wear write, so
        # one `condition.worn` and one crossing check per Site whatever moved it.
        wear = w.fixtures.wear(s.kind) + pull.get(s.id, 0)
        # `H-135`. A SITE WHOSE WEAR THIS SEASON IS 0 IS NOT WRITTEN: the closure branch of `World.write`
        # judges nothing, so a write that moved nothing would still trace as written and emit
        # `condition.worn` -- a fabricated success (`ID-9`). `before == s.condition` here, so no crossing
        # could fire either. (`dwelling` and `garrison` wear 0, `rosters.yaml`.) THE SAME HOLDS FOR A SITE
        # ALREADY AT CONDITION 0: `max(0, 0 - wear)` writes 0, moves nothing, and would still emit.
        if wear == 0 or s.condition == 0:
            continue
        # `W4`. WEAR IS A LICENSED CLOCK, AND A CLOCK CHAINS TO ITSELF. `[ROOT]` is for the
        # campaign seed and a licensed clock's GENUINE FIRST emission (#353 `:682-685`); every
        # later tick of the same clock names the tick before it, so the number of `[ROOT]`
        # causes stops growing after season 1 (asserted, `G3`).
        prior_wear = w.last_emission_of("condition.worn", s.id)
        _mark = len(w._emitted_by_write)
        w.write("condition", token,
                lambda s=s, wear=wear: setattr(s, "condition", max(0, s.condition - wear)),
                record_kind="Site", fieldname="condition", driver="Event",
                emits="condition.worn", subject=s.id,
                causes=[prior_wear] if prior_wear else [ROOT],
                observed=_site_news(w, s, before, max(0, before - wear)))
        # ⚠ THE TAIL SINCE THIS WRITE, NOT THE WHOLE BUFFER: clearing it before each site would throw
        # away every earlier emission of the barrier, and the barrier's emissions are what MATTER
        # must return so they can be witnessed. Marking the position keeps both.
        worn_ev = w._emitted_by_write[_mark] if len(w._emitted_by_write) > _mark else None
        # S12.1 / L5: A BAND EDGE CROSSING IS AN EMISSION, NOT A WRITE.
        #
        # A crossing fires only on a REAL band edge, and EMITS.
        emitted.extend(_crossings(w, s.id, floors_all.get(s.kind, {}), before, s.condition,
                                  worn_ev.id if worn_ev else None))
    # B12a.64: THE BREAK, AFTER THE WEAR WRITE. The draw reads the opening conditions `rupture` took and the Site's own wear-written condition, never a neighbour's write.
    _ruptures(w, token, rupture, pull, floors_all)
    w._in_parallel_map = False
    # B12c.03 (CP-T08-03, `H-553`): STORES SPOIL, the other thing matter wears. Each rung's stock of a kind with a nonzero `store_spoil` rate loses
    # `ceil(stock x rate / 1000)` (a nonzero stock of a spoiling kind always loses at least one, so no stock is immune and none stalls above 0), through the same `stores` write and the same `stores.changed` kind as the debit and the credit above; it is the barrier's
    # LAST write to the rung, so the stock report rides it (`_stock_report`, read after the larder motion's own writes). At all-zero rates
    # `_spoilage` is `{}`, nothing is written, and the season is as before B12c.03 (grain ships at 50 per-mille since B98.33; B12c's premise check shipped 5).
    spoil = _spoilage()
    if spoil:
        for rid in sorted(w.rungs):
            r = w.rungs[rid]
            lost = {kind: _lost((r.stores or {}).get(kind, 0), _spoils(w, kept, rid, kind), keeps.get(rid, Fraction(1))) for kind in spoil}
            left = {kind: r.stores[kind] - gone for kind, gone in sorted(lost.items()) if gone}
            if not left:
                continue
            prior_s = w.last_emission_of("stores.changed", rid)
            w.write("stores", token,
                    lambda r=r, left=left: r.stores.update(left),
                    record_kind="Rung", fieldname="stores", driver="Event",
                    emits="stores.changed", subject=rid,
                    causes=[prior_s] if prior_s else [ROOT],
                    observed=_stock_report(w, rid, left, stock_mode, stocked_before, kept, spoiled=True))
    # ⚠ THE EMISSIONS `write()` MADE ARE PART OF WHAT MATTER PRODUCED. `emitted` is built by hand
    # from explicit `append`s, and `write()` appends to `w.log` and to this buffer but not to the
    # list `season()` hands to WITNESS; left out, `condition.worn` would be
    # events that exist and that nobody could witness, in a design whose §61 fan-out is TOTAL.
    #
    # ⚠ AND `claim.deposited` IS DELIBERATELY NOT HERE. It is emitted during WITNESS, about a
    # person's own interior ledger. Fanning it would mean everyone learns what everyone else
    # remembers, AND it would close a loop — a deposit emits, the emission is witnessed, that
    # deposit emits — growing without bound. MATTER's barrier ends here; WITNESS's own
    # emissions are not MATTER's output.
    emitted.extend(w._emitted_by_write)
    w._emitted_by_write.clear()
    # -- THE SEASON'S COIN (v19 MONEY): earnings, the tithe and the house's share, food paid for, armies kept; off what the draw gave.
    unpaid = money(w, token, sub, kept)
    emitted.extend(w._emitted_by_write)
    w._emitted_by_write.clear()
    emitted.extend(unpaid)
    emitted.extend(keeping_news(w, kept))
    # -- HUNGER AND DEARTH BEGIN AND END (v17 HARDSHIP/1): read off the larders as this barrier leaves them; logged, not witnessed.
    _hardship_crossings(w)
    TRACE.step("MATTER", "leave")
    w.frozen = True     # S26.2 -- frozen from END OF MATTER to START OF RESOLVE
    return emitted
