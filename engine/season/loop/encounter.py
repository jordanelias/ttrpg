"""`loop/encounter.py` -- ENCOUNTER, the SEVENTH season-loop step (M4, `ED-IN-0279` clause (a),
`04 §A.2:134` as amended 2026-09-28). Sits between RESOLVE and WITNESS, sharing barrier 3.

Fights the contests RESOLVE deferred. A verb whose prize row declares `step: ENCOUNTER` is
admitted and DECLARED at RESOLVE -- `loop/resolve.py::_contest` folds it at the row's own
`declares:` band (`Declared`, `field_degree_bands`), writing nothing, because nothing has been
fought yet. This step selects the acts that declaration produced and calls `_contest` again --
now that `w.step` is ENCOUNTER, the SAME deferral check inside `_contest` takes the other branch:
dispatch to the seam, fold at the degree the subsystem's own result decides.

⚠ HOLDS NO STATE BETWEEN STEPS. The declaration is an Event in the lap's own list (this step's
one input, alongside what `self.act_of` already maps it to); the act is already in `w.acts`
(RESOLVE appended it before folding). No new carrier, no field, no Tenure kind, no clock -- the
seven ratified Tenure kinds are closed and none of them needed touching to build this.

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

from typing import Any, Optional

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree, degree_from_net

from .resolve import _act_events, _canonical_order, _contests_of, _sequence_refusal
from ..data.matrix import Step
from ..data.rosters import DECLARED, SEEN_COMING_KEY, STOPPED_KEY, SURRENDER_KEY, UNTOUCHED
from ..data.verbs import ACCESS_CLAUSE, ACCESS_CONTEXTS, GUARD_VERB, VERB_TABLE
from ..queries.world_q import guard_post, guard_weight, guards_at, place_of
from ..seam import Resolution
from ..seam.wrappers.combat import context_of
from ..seam.wrappers.sigma import access_margin
from ..state.carriers import Act
from ..state.gate import Token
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
    # NAME -- never an earlier lap's declaration, which would already have been fought.
    declared: dict = {}
    for e in events:
        if e.degree == DECLARED:
            a = self.act_of.get(e.id)
            if a is not None:
                declared[a.id] = a
    if not declared:
        TRACE.step("ENCOUNTER", "leave")
        return []
    out: list = []
    for a in _canonical_order(w, list(declared.values())):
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
        produced = self._contest(w, token, a, contests, contest_max_depth, host)
        for e in produced:
            self.act_of[e.id] = a
        out.extend(produced)
    TRACE.step("ENCOUNTER", "leave")
    return out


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
    place = place_of(w, (a.payload or {}).get(row.opponent_operand()) if isinstance(a.payload, dict) else None)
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
