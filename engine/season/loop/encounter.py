"""`loop/encounter.py` -- ENCOUNTER, the SEVENTH season-loop step (M4, `ED-IN-0279` clause (a),
`04 §A.2:134` as amended 2026-09-28). Sits between RESOLVE and WITNESS, sharing barrier 3.

Fights the contests RESOLVE deferred. A verb whose prize row declares `step: ENCOUNTER` is
admitted and DECLARED at RESOLVE -- `loop/resolve.py::_contest` folds it at the row's own
`declares:` band (`Declared`, `field_degree_bands`), writing nothing, because nothing has been
fought yet. This step selects the acts that declaration produced and calls `_contest` again --
now that `w.step` is ENCOUNTER, the SAME deferral check inside `_contest` takes the other branch:
dispatch to the seam, fold at the degree the subsystem's own result decides.

⚠ HOLDS NO STATE BETWEEN STEPS, but for a march's (v17 M.D7): its army is on its road for days (`Person.under_way`, `_march_off`) and is fought the day it comes up (`_fight_for_it`),
selected then by that and not by an Event of the day. LAYER 1 (`04` §A.2 gives this step RESOLVE's `Event[]`): an exceedance named here (CONVENTION), as is the write of each soldier's own
legs under his own name on the day he leaves: the seat's authority over him (`may_muster`) is asked before it, by `_not_yet_under`, since the gate's `muster` basis admits a
re-homing and no departure. For every other contest: the declaration is an Event in the lap's own list (this step's
one input, alongside what `self.act_of` already maps it to); the act is already in `w.acts`
(RESOLVE appended it before folding). No new carrier, no field, no Tenure kind, no clock -- the
seven ratified Tenure kinds are closed and none of them needed touching to build this.

⚠ AND IT LENDS THE FOLD THIS STEP'S EVENTS (`World._in_hand`, emptied as it leaves), which are not yet logged, so a read asked here sees what was done today (CONVENTION; `04` §A.2 names no such field).

⚠ SELECTS BY THE DECLARATION EVENT, NEVER BY RE-RUNNING `_admits`. A contest refused at RESOLVE
(ineligible, or its `requires` unmet) has no declaration Event, so it is invisible here BY
CONSTRUCTION -- `_contest`'s own docstring: ENCOUNTER's admission is the ONE RESOLVE already
gave, never re-checked against a world the whole lap has since moved. This is load-bearing, not
incidental: `state/log.py::EventLog.append` does not refuse a duplicate Event id, so re-running
admission and re-emitting a refusal here on a contest RESOLVE already refused would risk a SILENT
DOUBLE EMISSION rather than a raise -- the declaration filter is what prevents it ever being
asked, not a second admission gate that would have to agree with the first.

⚠ MINTS NO NEW TOKEN CLASS. `Step.ENCOUNTER` shares RESOLVE's `WriteClass.ACTS` (`data/matrix.py`)
-- two steps sharing a class has precedent twice over already (DELIBERATE/RESOLVE,
CENSUS/MATTER); the STEP, not the class, is what the write matrix's `steps:` column gates on, so
`(Person, body)`/`(Person, stance)` needed their own `ENC` cell regardless (`write_matrix.yaml`).
"""

from __future__ import annotations

from dataclasses import replace
from typing import Any, Optional

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree, degree_from_net

from .effects_combat import _not_yet_under
from .effects_migration import _relocate, _set_out, late_by
from .effects_shared import set_under_way
from .resolve import _act_events, _canonical_order, _contests_of, _refuse_party_gap, _sequence_refusal
from .sides import sides_of
from ..data.days import FIRST_DAY, NO_END, day_after, day_from
from ..data.matrix import Step
from ..data.rosters import DECLARED, SEEN_COMING_KEY, STOPPED_KEY, SURRENDER_KEY, UNTOUCHED
from ..data.verbs import ACCESS_CLAUSE, ACCESS_CONTEXTS, GUARD_VERB, VERB_TABLE
from ..queries.world_q import enclosing_territory, guard_post, guard_weight, guards_at, march_origin, marching, place_of, army_days, army_roads, sits_before
from ..seam import Resolution
from ..seam.wrappers.combat import context_of
from ..seam.wrappers.sigma import access_margin
from ..state.carriers import Act, subject_of
from ..state.gate import Change, Subject, Token
from ..state.ids import H, draw_factory
from ..trace_log import TRACE

# B37.14 (`HAP_C` edit 4, A-96): the band that loses the access draw (the verb formed for the guard is `data/verbs.py::GUARD_VERB`).
_FAILURE = DEGREE_LABEL[Degree.FAILURE]
_PARTIAL = DEGREE_LABEL[Degree.PARTIAL]    # the band that reaches him seen coming: the fight is fought without the opener's edge


def encounter(self, token: Token, events: list,
              contest_max_depth: Optional[int], host: Optional[Any] = None) -> list:
    """M4's seventh step. `events` is the SAME lap's own -- the driver passes what RESOLVE
    just produced, before it is appended to `w.log` (`loop/driver.py::season`), so this step's
    own events join the same fan-out WITNESS sees for the lap.

    `host` (v10 REM-31, IN-46): THE ONE STEP THE DRIVER MAY SUSPEND AT. Every fight is deferred here
    (`the body`'s `step: ENCOUNTER`, `rosters.yaml`), in both modes, and the host is handed to each
    deferred act's `_contest` call, where the provider's party test decides the mode. A PLAYABLE scene
    runs where its act falls in `_canonical_order`, below -- the host never reorders -- and holds this
    step's frame (`declared`, `out`, the position in the order) and the token, minted once by the
    driver, on the stack beneath it until its decider returns."""
    w = self.w
    w.step = Step.ENCOUNTER
    TRACE.step("ENCOUNTER", "enter")
    w.discard_caches()
    # THE SELECTION. `self.act_of` is cumulative across the whole season (never reset,
    # `loop/resolve.py`'s own note on why), so this reads only the ACTS THIS ROUND'S EVENTS
    # NAME -- never an earlier lap's declaration: that has been fought, or its army is on its road.
    declared: dict = {}
    for e in events:
        if e.degree == DECLARED:
            a = self.act_of.get(e.id)
            if a is not None:
                declared[a.id] = a
    # v17 M.D7: AND THE MARCHES WHOSE ARMY COMES UP TODAY, declared on the day it set out.
    come_up = {on.id: on for p in w.persons.values() if (on := marching(p)) is not None and p.under_way.until <= (w.tick, self.day)}
    if not declared and not come_up:
        TRACE.step("ENCOUNTER", "leave")
        return []
    out: list = []
    w._in_hand = (events, out)
    for a in _canonical_order(w, [*come_up.values(), *declared.values()]):
        if a.id in come_up:
            out.extend(_fight_for_it(self, w, token, a, contest_max_depth, host))
            continue
        # B08.02: a step hung on a deferred prize was deferred with it; its `after` is read here, against the band the
        # fight just produced (`_sequence_refusal`, the one reader, with RESOLVE's Events and this step's own).
        gone = self._survives(w, a) or _sequence_refusal(self, w, a, events, out)
        if gone:
            out.extend(gone)
            continue
        row = VERB_TABLE.get(a.verb)
        stopped = _access(self, w, token, a, row)
        if stopped:
            out.extend(stopped)
            continue
        contests = _contests_of(a, row)
        left = _march_off(self, w, token, a, contests)
        if left is not None:
            out.extend(left)
            continue
        sat = w.persons[a.actor].under_way if a.verb == "march" and sits_before(w, a.actor, subject_of(a)) else None
        produced = self._contest(w, token, a, contests, contest_max_depth, host)
        if host is not None and host.ended is not None:
            host.ended(a, produced)
        for e in produced:
            self.act_of[e.id] = a
        out.extend(produced)
        if sat is not None and a.actor in w.persons and w.persons[a.actor].under_way is sat and any(e.kind != row.emits_on_refusal[0] for e in produced):
            set_under_way(w, token, w.persons[a.actor], None)           # the storm was fought, and the siege with it is over; a storm refused leaves him sitting
    w._in_hand = ()
    TRACE.step("ENCOUNTER", "leave")
    return out


def _march_off(self, w, token: Token, a: Act, contests: list) -> Optional[list]:
    """v17 M.D7: THE ARMY OF A DECLARED `march` SETS OUT, ten days a leg (`Fixtures days_per_leg_army`), its mustering among them. `[]`: it is on the road, and is fought the day it comes up.
    `None`: it is fought today, being there already (inside one settlement, or sitting before its walls: `world_q.sits_before`), or being nobody, whom the seam refuses; so is every contest that is no march. A blocked road is the
    row's refusal, and nobody has moved.

    IT IS TREATED AS ANY TRAVELLER [ASSUMPTION; Jordan to correct]: it stands in no place and meets nobody but an enemy's army on the same road (`world_q.gives_way`), and whatever is sent to one of it waits for the day the march ends. Each
    leaves by a write of his own legs (`T-m`), as `effects_migration._set_out` writes any traveller's."""
    target = subject_of(a)
    if a.verb != "march" or target not in w.rungs or sits_before(w, a.actor, target):
        return None
    who = sides_of(w, a, target, contests[0])[0]
    if not who:
        return None
    goes = _not_yet_under(w, dict.fromkeys((a.actor, *who)), target, a.actor, a.via)        # whoever orders a march goes with it, sworn to its faction or not
    if a.actor not in goes:
        return None
    origin_town = march_origin(w, a.actor)
    days = army_days(w, origin_town, target)
    if days is None:
        return _refuse_party_gap(self, w, a, "party_gap")
    if not days:
        return None
    for pid in goes:
        p = w.persons[pid]
        if p.under_way is not None:                                # what he was at is dropped: he is taken from it, and a watch sees nothing after today
            set_under_way(w, token, p, replace(p.under_way, until=min(p.under_way.until, (w.tick, self.day))))
            set_under_way(w, token, p, None)
        w.write("under_way", token, None, record_kind="Person", fieldname="under_way", driver="Act", actor=pid,
                change=Change((Subject.entity("persons", pid),), lambda pid=pid: _set_out(w, a, pid, target, days, mustered=origin_town)))
    return []


def _fight_for_it(self, w, token: Token, a: Act, contest_max_depth: Optional[int], host: Optional[Any]) -> list:
    """v17 M.D7: THE DAY AN ARMY COMES UP. Its march is fought by whoever set out with it and is alive (`loop/sides.py::sides_of`), unless he who ordered it is dead, and nobody exercises it; and `_eff_march` writes what it always wrote: the winners
    stand in the place, and everyone else stands again where he set out from, as a traveller turned back does, or, where that is razed, in the first town of his road that stands or the land about the place. The field takes the days of the row from the army.
    An invested place is besieged from today: the fold puts its commander in the middle of it until it is lifted (`queries/world_q.py::at_work`)."""
    army = [p for p in w.persons.values() if (on := marching(p)) is not None and on.id == a.id]
    begun, target = army[0].under_way.begun, subject_of(a)
    origin = next((p for p in army if p.id == a.actor), army[0]).under_way.origin
    road_from = army[0].under_way.mustered or origin      # v19 ROADS: the road it took starts where it mustered, not at the seat its commander stood at
    _days, x, y = min(army_roads(w, road_from, target, tick=begun[0]), default=(0, road_from, target))
    late = tuple(o for p in army for o in late_by(w, p.id, x, y, begun[0]))       # v19 ROADS: what made the road long, told to each of them with the news of this day
    for p in army:
        u = p.under_way
        station = next((r for r in (u.origin, *u.by[:-1], enclosing_territory(w, target), target) if r in w.rungs), None)
        if station is None:                     # nothing of his road is left: he stands nowhere, and `world_q.uprooted` finds him
            set_under_way(w, token, p, None)
            continue
        w.write("under_way", token, None, record_kind="Person", fieldname="under_way", driver="Act", actor=p.id,
                change=Change((Subject.entity("persons", p.id),), lambda p=p, station=station: _relocate(w, f"{a.id}:station", station, p.id)))
    row = VERB_TABLE[a.verb]
    produced = self._survives(w, a)
    if not produced:                            # asked again before a blow is struck: his seat may have been lost to him since the day he set out
        ok, kinds, verdict = self._admits(w, a, row)
        produced = self._contest(w, token, a, _contests_of(a, row), contest_max_depth, host) if ok else _act_events(self, w, a, kinds, observed=verdict.observed if verdict else ())
    if late and produced and (produced[0].observed or produced[0].kind != "act.ineligible"):       # put first, since a refusal's last read is the one that decided it, and a refusal with none shows none
        produced[0] = replace(produced[0], observed=late + tuple(produced[0].observed))
    for e in produced:
        self.act_of[e.id] = a
    days = row.days
    for p in army:
        if p.id not in w.persons or p.under_way is None:
            continue
        self._busy.setdefault(p.id, set()).update(range(max(FIRST_DAY, day_from(w.fixtures, w.tick, begun)), self.day + days))
        if p.id == a.actor and p.under_way.until == NO_END:
            continue                      # he sat down before the walls in the fold (`effects_combat.py::_siege`): he is in the middle of the siege
        set_under_way(w, token, p, None)
    return produced


def _access(self, w, token: Token, a: Act, row) -> list:
    """B37.14 (`HAP_C` "Getting to him is a draw", edits 4 and 8.3; A-16, A-30, A-96): THE ACCESS DRAW, BEFORE A DECLARED ATTACK IS FOUGHT.
    Taken where the act's context of violence (`combat.context_of`) is one of `data/verbs.py::ACCESS_CONTEXTS` and the target's place
    (`place_of` the row's opponent) has a guard other than the attacker (`guard_weight(besides=)` above 0; a man sworn to a seat present there
    does not guard against himself): one roll, `sigma.py::access_margin`, keyed
    `H(seed, tick, actor, "access:" + act id)`. `[]` -- the scene is fought as before -- where no draw is taken or the draw is not a Failure
    (Overwhelming, Success: he reaches the target; Partial: he reaches him seen coming, fought as `fight` with the act's payload marked
    `SEEN_COMING_KEY`, so `combat_input` gives the opener no edge -- the target fights at no disadvantage [LIMIT: the notice draw taken as
    certain for those present is not built; at `notice_arm` `off`, shipped, every co-present witness deposits already]).

    A FAILURE: he is stopped, seen and caught. His act ends with the row's `access` clause (`fight.stopped`, stamped with the band, no scene
    and no wound; WITNESS deposits it as any Event), and in the same turn the engine forms the guard's `GUARD_VERB` on him without consulting
    the guard's chooser: actor the first of `guards_at` (the attacker left off), `via` the seat he guards there (`guard_post`), subject the attacker, its id derived
    from the attacker's act id [ASSUMPTION; medium; Jordan to correct; revert: any unique derivation]. It draws nothing. It is folded at the
    row's effect through `_fold(formed=<the failed act's id>)`, which every Event it emits cites after its own (row 52) -- its admission is the Failure, not `_admits` (a guard holds no seat granting `dispatch` and
    may be a cohort) -- at `Untouched` (no wound), with the Failure as his yield: the synthetic result carries `SURRENDER_KEY` and `STOPPED_KEY`, both
    naming him, which `_eff_capture`'s licences and the gate's `detention` basis read (`_stopped`, through `_apply_write`). Where its
    licences refuse it (already in custody; a seat whose holder could not close the custody) the refused Event is the record and the
    Failure still ends with `fight.stopped`; no fallback act is invented. Nothing here names a person or a place."""
    if context_of(a) not in ACCESS_CONTEXTS:
        return []
    place = place_of(w, a.payload.get(row.opponent_operand()) if isinstance(a.payload, dict) else None)
    if place is None or guard_weight(w, place, besides=a.actor) <= 0:
        return []
    margin = access_margin(w, a.actor, place, draw_factory(w.world_seed, lambda: w.tick)(a.actor, f"access:{a.id}"))
    band = DEGREE_LABEL[degree_from_net(margin.net, margin.ob)]
    if band == _PARTIAL:        # a new dict on the stored act (the store holds this object), never a write into the declared payload
        a.payload = {**a.payload, SEEN_COMING_KEY: True}
    if band != _FAILURE:
        return []
    TRACE.decision(f"{a.actor}'s access draw at {place} is a Failure", "B37.14/A-96",
                   chose=f"end the act with `{ACCESS_CLAUSE}` and form the guard's `{GUARD_VERB}` on him",
                   alternatives=["fight the scene anyway", "leave the guard to his own chooser (option B)"])
    out = _act_events(self, w, a, row.refusal_for(ACCESS_CLAUSE), degree=band)
    for e in out:
        self.act_of[e.id] = a
    guard = guards_at(w, place, besides=a.actor)[0]
    formed = Act(H(w.world_seed, w.tick, guard, f"act:{GUARD_VERB}:{a.id}"), guard, GUARD_VERB,
                 payload={"subject": a.actor}, via=guard_post(w, place, guard, besides=a.actor))
    caught = self._fold(w, token, formed, Resolution(UNTOUCHED, {SURRENDER_KEY: {"by": a.actor}, STOPPED_KEY: a.actor}), formed=a.id)
    for e in caught:
        self.act_of[e.id] = formed
    return out + caught
