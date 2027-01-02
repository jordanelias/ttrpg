"""`loop/resolve.py` -- RESOLVE -- barrier 3, the only writing step for acts, and THE FOLD (`04` T-k's one resolver: the fold lives here, once). `04 §A.2`: owns every ACTS row, through the gate, and the ordered fold; token ACTS.

⚠ **THE BODY IS THE DRIVER'S OWN, BOUND BACK ONTO THE CLASS -- NOT A DELEGATING STUB.**
`loop/driver.py` ends with `SeasonDriver.resolve = resolve`, so `SeasonDriver.resolve` IS this
function and `inspect.getsource(SeasonDriver.resolve)` returns THIS SOURCE, which the tests that
read a step's body rely on (ED-IN-0203 step 9).

⚠ **THE TOKEN IS HANDED IN BY THE DRIVER (G2).** `SeasonDriver.season` mints an ACTS `Token`
through `loop/driver.py::mint_token` and passes it as `token`, once per day. `resolve` threads
it to `_fold` and `_fold` to `_apply_write`, each taking it as the argument after `w`; every gate
write below presents it. This module constructs none and calls no minter --
`tests/test_g2_token.py` fails if it does.
"""

from __future__ import annotations

from copy import deepcopy
import random
from dataclasses import fields, is_dataclass, replace
from engine.dice_engine.dice_engine import DEGREE_LABEL, MARGIN_SCALE, Degree, degree_from_net
from engine.dice_engine.sigma_leverage import opposed_ob, pool_of
from engine.substrate import composition
from ..gaps import InstrumentDefect
from ..data.arrangements import ARRANGEMENTS, counted
from ..data.fixtures import SITE_YIELD
from ..data.rosters import (WRITTEN_TELLINGS, BED_VERBS, CUSTODY_REFUSED_BY_ROW, CUSTODY_VERBS, DETAIN_KIND, WHERE_REFUSED, SICKBED_VERBS, CONVICTION_MOVED, CRISIS_ARMS, DECLARED, UNOPPOSED, WON, SCRUPLE_OVERRIDDEN, PERSON_DEMANDED, APPROACH_DEFERRED, APPROACH_LAPSED, APPROACH_REFUSED, BIRTH_REFUSED, FOR_BIRTH_KEY, FOLD_INELIGIBLE, FOLD_REFUSED, armed_route_off, graded_route, roster,
                            ENDING_BEAT, ENDING_BENCH, ENDING_CARD, ENDING_EXCHANGE, ENDING_HEAD, ENDING_SITTING, ENDING_VERDICT, MARGIN_ENDING, STANCE_BANDS, STANCE_DECIDED,
                            SCAR_HOLDS, SCAR_SEASON_CAPS, SCAR_VINDICATIONS, RESTRAINT_KINDS, OCCASION_ANSWERS, STANDING_OCCASION_OPENED_BY, STRATA, UNROUTED_BAND, collection_class,
                            require_member, require_use_site, task_share)

from types import SimpleNamespace
from typing import Any, Optional
from ..data.days import LATER, LETTERS, MET, NO, ROAD, SMALL, YES
from ..data.rosters import ERRAND_SEP, seat_opens, FORM_KEY, GAVE_AWAY_KEY, HINT_KEY, MISFIT, UNEASY, PRESS, QUESTIONING_KEY, pressed
from ..data.instruments import PEACE_FORMS
from ..data.matrix import Step, matrix_row
from ..data.requires import CLAUSE_STEM, HEARING_KEY, PRECEDENCE_STEM, UNKNOWN, AllOf, Observation, ScalarThreshold, Verdict, binding_from_act, evaluate
from ..data.verbs import (CHOSEN_ANSWERS, COUNTERPARTY_CLAUSE, DRAW_CLAUSE, ELIGIBILITY_CLAUSE, EVENT_KINDS, FILING_VERBS, FORM_TASK, SEQUENCE_CLAUSE,
                          PETITION_CARRIED, VERB_TABLE, WRITE_CLAUSE, WRITE_OPTIONAL, VerbRow, LIE_VERBS, counterparty_of, _OPENERS_FROM_EFFECTS, leans_as, social_roll_verbs, NOTHING_TO_GIVE)
from ..gaps import Forbidden, Refusal, Unspecified, refusal_of
from ..state.carriers import in_custody, interior_of
from ..decision.questions import assemble
from ..decision.choose import REFUSED as WILL_NOT_SAY, UNKNOWN as KNOWS_NOTHING, _payload_of as payload_of, occasion_of, what_they_answer, on_second_thoughts, answer_request, FollowUp, named_in, patience_for, presses
from ..data.verbs import ASKED_KIND, ASKED_NO, KIND_VERB, TOPIC_OPERAND, refusal_key
from ..loop.effects import EFFECTS
from ..loop.predicates import REQUIRES_PREDICATES, office_named_by
from ..loop.sides import _contests_of, seat_named_by, sides_of    # `_contests_of` lives in sides.py (B10-08 close)
from .. import manifest
from ..data.days import NO_END, WORK, day_after
from ..epistemic import WATCH_CHANNEL, observers_for
from .effects_shared import set_under_way
from ..data import affiliations as _aff     # read at call time (`_aff.ENGAGEMENT`, `_aff.INCOMPATIBLE`): a rebound table is what is read
from ..data.affiliations import engagement
from .effects_combat import GROWN_KINDS, MARK_ROLE, _stopped, raised_capability, rose_lately
from ..seam.wrappers.pool import faculty, pool_pair
from ..seam.wrappers.edge import site_net_sigma
from ..seam.wrappers.sigma import arranged_by, precedence_net, reads_as_lying, noticed, topic_of
from ..queries.inputs import Beat, Outcome, Sitting, exchanges, written
from ..data.instruments import PROMISES, UNLESS_KEY
from ..data.verbs import CONDEMNED_KIND, CONDEMNS_KEY, CLEARED_KIND, CLEARS_KEY
from ..queries.person_q import (known_persons, WARNED_AGAINST, WARNING_GIVEN, warns, LIE_CALLED, LIED_OF, CAPABILITY_CLAIM, believes_otherwise, COMPLIANCE_DEFERRED, COMPLIANCE_WITHHELD, TERMS_DECLINED, HOLD_OPEN_KINDS, stands_for, broken_by, confided_outside, gives_away, unease, misfits, addressed_to, conviction_after_crisis, denial_sent, LIE_AGAINST_KEY,
                                 elements_violated_by, pursuit_lean, skill_shown_observed, upheld_by, _pursuits_upheld_by)
from engine.substrate.descriptors import AFFILIATION_CEILING
from ..queries import world_q
from ..queries.world_q import calls_on, CITES_CLAUSE, PASSED_PLEA, PETITION_FILED, PETITION_RECORD_KIND, PLEA_GRANTED, PLEA_PREDICATE, PLEA_WHY, REFUSED_PLEA, WorldReader, ceiling, demanded_person, docketing_event_of, filings, hands_own_terms, held_in_place, in_the_same_town, lapse_reads, missing_from, occasioned_by, on_road, other_party, place_of, something_new, speech_band, warrants_for, issuer_of, accepts_offer, declines_offer, grant_failed, pleas_held, plea_town, road_enemies, pleas_answered, questions_open, besiegers, ROSE_PREDICATE, TOWN_REFUSED, grievance_unmet, _may_yet_grant, spoken_to, AT_STEM, settlement_at, whereabouts_told
from ..state.containment import ground_of, home_of
from ..seam import ContestError, ContestRefused, Resolution, contest, degree_of, find_trail, grade, sit
from ..seam.ladder import is_margin_result
from ..state.carriers import Act, Event, StateChange, Underway, bedridden, effort_of, operand_of, put_off, subject_of
from ..state.gate import Change, NoOpReceipt, NotYours, Subject, Token, _seat_grants, in_holdings
from ..state.containment import edges_of, edges_to
from ..state.ids import SeatId, draw_factory, H
from ..state.world import World
from ..trace_log import TRACE



# -- RESOLVE -- barrier 3 -- the ONLY writing step for acts (S27) -------

RIVAL_PRECEDENCE_ARMS = roster("rival_precedence_arms")        # `rosters.yaml`: the arms of `Fixtures.rival_precedence` (H-30)
#: The most re-draws one tie gets (`_precedence_order`): a tie nobody's pool can break (two rival acts sharing one id, so one stream; a roll with no `dice`
#: row) would otherwise draw forever. [ASSUMPTION; low; Jordan to correct; revert: re-draw without a bound] A fixed bound far past any real tie (each
#: re-draw of two honest streams ties again with probability near zero); on reaching it the tied scenes keep the content-hash order, as the zero-pool case does.
# [JUSTIFIED: engine/season/hole_register.yaml H-30 -- site: Fixtures rival_precedence; a loop bound, not a game value: a tie that survives this many independent re-draws is one no pool can break]
PRECEDENCE_REDRAW_CAP = 32

def _canonical_order(w: "World", acts: list) -> list:
    """B08.03 (`04` §C.4): SCENES are ordered, then flattened. A scene is the acts sharing an `Act.scene`; one
    holding several is keyed by `(stratum_of(its FIRST interaction), H(seed, tick, that interaction's actor,
    "order:scene:<scene id>"))` -- FIVE STRATA, then a CONTENT-DERIVED hash key within each, read off the scene as a whole -- and its
    interactions stay CONTIGUOUS and in the order they arrive (the chooser's: `pack_scenes` composes it, DELIBERATE
    returns it, RESOLVE's fold keeps it; ENCOUNTER's subset arrives in RESOLVE's fold order). An act with no scene
    (`a.scene is None`, a bare Act: every existing probe) is its own one-act scene, and so is a scene holding ONE act:
    each is keyed `(stratum_of(a), H(seed, tick, actor, "order:<verb>:<act id>"))` as before, so one interaction per
    scene reproduces today's order.
    v17 M.C: THE DAY COMES FIRST (`Act.day`), before the stratum: what was done on day 3 is folded before what was done on day 15, whatever each is.
    M.D1: and on one day whoever sets out on a road goes last: what he wrote that morning he wrote from home, and whoever met him that day found him there (a fight, fought
    after the day's other business, does not: he is gone).
    B08.05 (`Fixtures rival_precedence: draw`, shipped at B08.05 and reverted by B47.04 to `hash`): AFTER that sort, scenes whose acts want one exclusive thing
    (`rival_key`: a seat, a Record, the stores of a larder beyond its stock), by two or more persons, are re-ordered among the
    positions they already hold by a keyed draw per scene, the highest net first (`_precedence_order`); `hash` stops at the sort.
    Extracted from `resolve()`'s own sort (M4, `ED-IN-0279` clause (a)) so `loop/encounter.py` can fold a
    SUBSET of a lap's acts in the SAME canonical order, rather than re-deriving the rule or
    skipping it (§8: it lives once). No `self`: the ordering reads no driver state, but it is no longer a pure function of the world's seed/tick and the
    acts: under `draw` it reads the world -- persons, tenures, rungs, pools and fixtures (`rival_key`, `_precedence_draw`)."""
    return _canonical_order_with_precedence(w, acts)[0]


def _canonical_order_with_precedence(w: "World", acts: list) -> tuple:
    """`(the canonical order, {act id: precedence net})` -- `_canonical_order`'s body, and the draw's reason trail for the one caller that
    writes Events (`resolve`). B08.05 (`RIVAL`): AFTER the stratum sort, each rivalry group of scenes (`_rival_groups`) is re-ordered among the
    positions its scenes already hold, by the keyed draw each scene's first rival act makes (`_precedence_draw`), highest net first; every scene
    outside a group keeps its position. `Fixtures rival_precedence: hash` is today's order (no group is read, nothing is drawn).
    The map holds, for every act of a re-ordered scene, the net of the draw that placed its scene (a scene of one interaction: its own)."""
    scenes: dict = {}                       # insertion-ordered: a scene's acts in arrival (chooser) order
    for i, a in enumerate(acts):
        scenes.setdefault(("scene", a.scene) if a.scene is not None else ("act", i), []).append(a)

    def key(members: list) -> tuple:
        first = members[0]
        # A scene of ONE interaction is keyed as that act is (`interactions_per_scene = 1` is today's world, hash-equal:
        # `test_one_interaction_per_scene_hash_equals_today`); a scene of several is keyed by its id. [ASSUMPTION; medium; Jordan to correct;
        # revert: key every scene by `order:scene:<id>` (the plan's literal key; it moves the one-interaction-per-scene realm hash, which the control
        # forces to stay)] the key depends on how many members ARRIVE, and ENCOUNTER's subset may hold fewer than the scene's.
        label = (f"order:scene:{first.scene}" if len(members) > 1 and first.scene is not None
                 else f"order:{first.verb}:{first.id}")
        return (first.day, first.form == ROAD, stratum_of(first), H(w.world_seed, w.tick, first.actor, label))

    ordered = sorted(scenes.values(), key=key)
    nets: dict = {}
    arm = w.fixtures.get("rival_precedence")
    require_member(arm, RIVAL_PRECEDENCE_ARMS, f"rival_precedence {arm!r} is not in the roster", "H-30",
                   law="`notice_on`'s precedent: an unrecognised arm silently reading `hash` would make a sweep of the arm report the control twice")
    if arm == "draw":
        ordered, nets = _precedence_order(w, ordered)
    return [a for members in ordered for a in members], nets


# -- THE PRECEDENCE DRAW (B08.05, `RIVAL`; rulings A-5, A-9, A-30; D-36: rank never breaks a tie, for these keys) -----------------------------

def _stores_debit(row: "VerbRow"):
    """The `stores` clause of a row's typed cell that DEBITS a rung -- `ScalarThreshold(of=<operand naming the rung>, scalar='stores',
    key=<operand naming the kind>, threshold=<operand naming the amount>)` -- the first one, or `None`. Read off the row (`requisition`'s
    `of: subject`, `transfer`'s `of: from`); names no verb."""
    todo = [row.requires_typed.requirement] if row.requires_typed is not None else []
    while todo:
        c = todo.pop(0)
        if isinstance(c, AllOf):
            todo.extend(c.clauses)
        elif isinstance(c, ScalarThreshold) and c.scalar == "stores":
            return c
    return None


def _demand(a: "Act", clause) -> int:
    """The `amount` an act asks of the rung `clause` names: its payload's, `0` where it carries none or not a whole number."""
    got = a.payload.get(clause.threshold) if isinstance(a.payload, dict) else None
    return got if isinstance(got, int) and not isinstance(got, bool) else 0


def rival_key(w: "World", a: "Act") -> "tuple | None":
    """B08.05 (`RIVAL` 1): THE RIVALRY KEY OF AN ACT, DERIVED AND OWNED HERE, or `None` -- the thing two persons' acts would each take that only one
    can have. Read off the verb row and the act's operands; names no verb.

      * `("hold", subject)` for a row that opens a `hold` (`data/verbs.py::_OPENERS_FROM_EFFECTS`, which writes `Tenure.since`) without bringing
        its subject into being (no `.exists` write: `create_record`, `found`, `issue` mint a new thing, so two of them contest nothing), where the
        subject is a seat (`w.offices`) or a Record (`w.records`) that exists: a seat claimed, a Record seized;
      * `("stores", rung, kind)` for a row whose typed cell reads `stores` of a rung (`_stores_debit`) and writes `Rung.stores`, when the actor does
        not hold that rung (what he holds is his to spend, and nobody else's act competes for it). Whether the DEMAND exceeds the stock is the
        group's (`_rival_groups`: a larder two acts can both empty is no scarcity).

    `None` for an act whose verb the social roll does not deal (`social_roll_verbs`: `seize` opens a hold and names no `difficulty:`, so the
    precedence roll has nothing to compose and `precedence_net` raises `Unspecified`; the pool rule below is NOT sufficient, `seize` has a governing
    attribute), and for one the pool rule refuses (`faculty` raises `Forbidden` for a brute verb, `Unspecified` for one naming no attribute):
    a rival with no roll or no pool has no odds to draw, so the order stays the content-hash order. Asked last, only of an act the shape already admits.
    [ASSUMPTION; medium; Jordan to correct; revert: draw such a rivalry on a difficulty the row would have to declare, or on the pool alone] a rivalry
    over a thing the social roll does not deal is not drawn."""
    row = VERB_TABLE.get(a.verb)
    if (row is None or a.actor not in w.persons or not ("Rung.stores" in row.writes or "Tenure.since" in row.writes)
            or a.verb not in social_roll_verbs()):
        return None
    key = None
    if "Rung.stores" in row.writes:
        clause = _stores_debit(row)
        rung, kind = operand_of(a, clause.of) if clause else "", operand_of(a, clause.key) if clause else ""
        if rung in w.rungs and kind and not in_holdings(w, a.actor, rung):
            key = ("stores", rung, kind)
    elif ("Tenure.since" in row.writes and a.verb in _OPENERS_FROM_EFFECTS.get("hold", ())
            and not any(f.endswith(".exists") for f in row.writes)):
        subject = office_named_by(a)         # as the fold reads the seat it claims: the payload's `office` wins, else the act's subject
        if isinstance(subject, str) and subject and (subject in w.offices or subject in w.records):   # a list-valued subject is the fold's to refuse, not a key
            key = ("hold", subject)
    if key is None:
        return None
    try:
        faculty(w, w.persons[a.actor], a.verb)
    except (Forbidden, Unspecified):
        return None
    return key


def _rival_groups(w: "World", scenes: list) -> list:
    """The rivalry groups among `scenes` (already in canonical order): `[(keys, [scene index, ...])]`, the indices ascending. A scene joins the
    groups of the keys its interactions carry (`rival_key`); scenes sharing a key are one group, and groups sharing a scene are one (a scene
    holding two keys links them). A `stores` key is a group only where the summed demand of its acts exceeds the rung's stock of the kind
    (`_demand`); a group is a rivalry only with two or more DIFFERENT actors among its scenes (one person's two acts compete with nobody).
    The one reader, so a count of the groups formed (gate 1) and the draw read the same ones."""
    by_key: dict = {}
    asked: dict = {}      # a `stores` key -> the summed demand of its acts, read once per act as it is keyed
    for i, members in enumerate(scenes):
        for a in members:
            k = rival_key(w, a)
            if k is not None:
                by_key.setdefault(k, {}).setdefault(i, []).append(a)
                if k[0] == "stores":
                    asked[k] = asked.get(k, 0) + _demand(a, _stores_debit(VERB_TABLE[a.verb]))
    parent: dict = {}

    def find(i: int) -> int:
        while parent.setdefault(i, i) != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    live: list = []
    for k, held in by_key.items():
        if k[0] == "stores":
            if asked[k] <= (w.rungs[k[1]].stores or {}).get(k[2], 0):
                continue
        idx = sorted(held)
        live.append((k, idx))
        root = find(idx[0])
        for i in held:
            parent[find(i)] = root
    groups: dict = {}
    for k, idx in live:
        root = find(idx[0])
        groups.setdefault(root, ([], set()))
        groups[root][0].append(k)
        groups[root][1].update(idx)
    return [(keys, sorted(idx)) for keys, idx in groups.values()
            if len({scenes[i][0].actor for i in idx}) >= 2]


def _precedence_draw(w: "World", a: "Act", n: int = 0) -> float:
    """One precedence draw of act `a`, rolled by the module entry on the actor's own pool (`seam/wrappers/sigma.py::precedence_net`: the one
    sampler, A-5, the one pool rule, D-U1-08) on the key `H(seed, tick, actor, "precedence:" + a.id)` through the one `Draw` owner (A-30); the
    n-th RE-draw (n >= 1, after a tie) is keyed `"precedence:" + a.id + ":" + str(n)`."""
    label = "precedence:" + a.id + (f":{n}" if n else "")
    return precedence_net(w, a, draw_factory(w.world_seed, lambda: w.tick)(a.actor, label))


def _precedence_order(w: "World", scenes: list) -> tuple:
    """`(scenes, {act id: net})`: each rivalry group re-ordered among the positions its scenes hold, the highest net first, no scene outside a group
    moved. A scene is drawn by its FIRST act that carries one of the group's keys (a scene of one interaction: that act); a tied net is exact (the
    sampler's floats), and the tied scenes re-draw under the n-th re-draw key until the tie breaks -- except where the pool is nothing, which
    draws a nothing every time: those stay in the order they hold (the content-hash order), as a tie nobody's skill can break."""
    out, nets = list(scenes), {}
    for keys, idx in _rival_groups(w, scenes):
        held = set(keys)
        draws = {i: next(a for a in scenes[i] if rival_key(w, a) in held) for i in idx}
        drawn = {i: _precedence_draw(w, draws[i]) for i in idx}
        n = 0
        while True:
            tied = [i for i in idx if sum(drawn[j] == drawn[i] for j in idx) > 1
                    and faculty(w, w.persons[draws[i].actor], draws[i].verb) > 0]
            if not tied:
                break
            if n >= PRECEDENCE_REDRAW_CAP:
                TRACE.decision("rival precedence: a tie no draw breaks", "A-5/A-9",
                               chose=f"after {n} re-draws, keep the content-hash order for {[(draws[i].actor, draws[i].id) for i in tied]}",
                               alternatives=["re-draw until the tie breaks (forever, for rivals sharing one stream)"])
                break
            n += 1
            drawn.update({i: _precedence_draw(w, draws[i], n) for i in tied})
        placed = sorted(idx, key=lambda i: -drawn[i])         # stable: an unbroken tie keeps the content-hash order
        for slot, i in zip(idx, placed):
            out[slot] = scenes[i]
        for i in idx:
            nets.update({a.id: drawn[i] for a in scenes[i]})
        TRACE.decision("rival precedence", "A-5/A-9",
                       chose=f"over {sorted(keys)}, a draw per scene, highest net first: {[(draws[i].actor, draws[i].id, drawn[i]) for i in placed]}",
                       alternatives=["the content-hash order (`rival_precedence: hash`)", "the senior office first (D-36: rank never breaks a tie)"])
    return out, nets




def _taken_this_season(self, w: "World", t) -> bool:
    """v19 ARREST: is `t` a live custody opened this season? By the Event that names it, and, where this day's Events are not logged yet, by its not having stood when this RESOLVE pass opened."""
    if t.kind != DETAIN_KIND or not t.live:
        return False
    took = w.first_event_naming(t.id)
    if took is not None:
        return took.emitted_at == w.tick
    return t.since == w.tick and t.id not in getattr(self, "_held_at_open", (t.id,))


def _survives(self, w: "World", a: Act) -> list:
    """S27.1: a predecessor act can remove the actor. `[]` if `a.actor` is still in `w.persons`
    and on no road -- the caller folds normally. Otherwise an `act.ineligible` Event (already registered in
    `self.act_of`) that the caller should emit INSTEAD of folding.

    Shared with `loop/encounter.py`: a predecessor's act can remove a person just as easily inside
    RESOLVE as inside an earlier act of the SAME lap's ENCOUNTER pass, and the reading is the
    fold's own rather than borrowed.

    ⚠ SC-02 `23`: THE TAG ASSERTION IS HERE, BECAUSE THIS IS THE ONE CHECK BOTH FOLD ENTRIES SHARE
    (`resolve` and `encounter` call it before anything else reads the actor). `04:222`, the Python
    column: *"STRUCTURAL under a checker; MECHANICAL at runtime"*, and `04:120` (AX-1), *"only a
    person acts; a seat enters through `Act.via`"*. It RAISES `InstrumentDefect` and does not emit
    `act.ineligible`: a seat that is not in `w.persons` would otherwise be indistinguishable from a
    person a predecessor removed, so the typed refusal is the only way to tell 'a seat tried to act' from
    'nobody is there'. The grade is RUNTIME -- CI runs no type-checker."""
    if isinstance(a.actor, SeatId):
        raise InstrumentDefect(
            f"act {a.id!r} ({a.verb}) names a SeatId as its actor: {str(a.actor)!r}. 04 §B.1 / AX-1 -- "
            "only a person acts; a seat enters through `Act.via`, and `Act.actor` is a PersonId.")
    p = w.persons.get(a.actor)
    # WOUNDS: what was chosen before the hurt or the capture is not done after it -- no march, fight or duel by either side of the duel.
    unfit = a.verb in BED_VERBS and any(held_in_place(w, pid) for pid in (a.actor, a.payload.get("to") if a.verb == "accept" and isinstance(a.payload, dict) else None))
    abed = p is not None and a.verb in SICKBED_VERBS and bedridden(p, w.fixtures.get("band_floors")["body"])
    # v19 ARREST: nor is what was chosen before an arrest: a person taken this season does only what custody leaves them (`CUSTODY_VERBS`, what a prisoner is offered).
    held = p is not None and a.verb not in CUSTODY_VERBS | CUSTODY_REFUSED_BY_ROW and any(_taken_this_season(self, w, t) for t in p.tenures)
    if p is not None and not unfit and not abed and not held and not on_road(p, a):        # v17 M.D1: whoever is on a road does nothing there, whatever he had meant to do that day, but fight for what he marched on when he comes up to it (M.D7)
        return []
    TRACE.decision(f"{a.actor} does not survive to act", "S27.1",
                   chose="emit `act.ineligible`; a predecessor removed the actor",
                   alternatives=["fold it anyway (the seam then sees a dead claimant)",
                                 "drop it silently (its act id never resolves)"])
    gone = _act_events(self, w, a, (FOLD_INELIGIBLE,))
    for _e in gone:
        self.act_of[_e.id] = a
    return gone


def _eligible(self, w: "World", a: Act, row: "VerbRow") -> bool:
    """§E4: eligibility admits `own`, `remit:<act>`, `hold:<object>`, `presence:<rung>` -- and
    NEVER `capability`, which the table loader already refuses. The kinds are a DISJUNCTION:
    `transfer` is eligible by `remit:issue` OR `own` OR `hold:<store>`."""
    for alt in row.eligibility:
        kind, _, raw = alt.partition(":")
        kind, raw = kind.strip(), raw.strip()
        placeholder = raw.startswith("<") and raw.endswith(">")
        arg = raw.strip("<>")
        if kind == "own":
            return True                       # every person may attempt their own acts
        if kind == "remit":
            # ⚠ ADMITS ON THE TENURE'S SNAPSHOT, NOT THE LIVE OFFICE (position `13e`).
            # `t.granted_acts` is the grant the holder actually has, the same fact
            # `decision/options.py` reads (`epistemic.py`'s `_ch_post_remit` docstring names the
            # gap a second reading would open); an office hand-mutated after seating does not
            # reach it, and an `establish` re-stamp does (`13f`).
            #
            # ⚠ G3: THE SEAT EXERCISED, NOT ANY SEAT HELD. `04:332` -- *"purview is asked of
            # the seat exercised, not the actor"* -- and `04:120`, *"a seat enters through
            # `Act.via`"*: a remit is a SEAT's, so a remit act is eligible only through the one
            # seat it names, which the actor must occupy (`seat_hold`, the gate's own test). An
            # act naming no seat (`via=None`) is the actor acting as themselves and has no remit
            # at all. `decision/choose.py` sets `via` person-side from the same grant, so a
            # COMPUTED act is admitted exactly as before; a hand-built one names its seat.
            # B21 close (B21.11, A-23): asked through `state/gate.py::_seat_grants`, the gate's one reading of "sits in `via`, the
            # grant carries the act, and is not in custody", so a detained holder exercises no remit here either -- `seat_hold`
            # alone admitted a hand-built `issue` / `confer` / `revoke` through a detained man's seat. A computed act of his
            # already carries `via=None` (`decision/options.py::seat_of`), so this refuses nothing computed play forms.
            if _seat_grants(w, a.actor, a.via, arg) and seat_opens(a.via, arg, a.verb):
                return True
        elif kind == "hold":
            # ⚠ THE ARGUMENT IS COMPARED, as it is person-side: admitting anyone holding ANY
            # object is an over-admission, and `G4` makes that a defect of equal weight to an
            # over-refusal. A `<...>` argument is a KIND, not an id, so it cannot be matched
            # and this declines rather than guessing which store the act meant (`H-75`).
            mine = [t for t in edges_of(w, "hold", a.actor) if t.until is None]
            if not raw:
                if mine:
                    return True
            elif not placeholder:
                if any(t.object == arg for t in mine):
                    return True
            else:
                TRACE.note(f"`hold:<{arg}>` names an object KIND, not an id (H-75); "
                           f"{row.verb!r} declines rather than admitting on any held object")
        elif kind == "presence":
            # ⚠ NOT `return True`. What declines the branch is `H-75`: the argument is a
            # PLACEHOLDER naming a kind of rung, not an id, so there is nothing to look up -- and
            # admitting on an unevaluable predicate is a SILENT FILL off the register (G1) at the
            # opposite polarity to §42.2, which sends zero evidence to the verdict AGAINST. It
            # refuses, and says which hole.
            #
            # It does NOT raise, because eligibility is a DISJUNCTION: `work` is `own |
            # presence:<site>` and `own` already admits, so raising here would refuse acts the
            # design permits. This branch declines and the loop tries the next alternative.
            TRACE.note(f"`presence:` eligibility is unevaluable (H-75, its argument names a kind of rung, "
                       f"not an id); declining this alternative for {a.verb}", "H-75")
            continue
    return False

def _occasion_ids(self, w: "World", a: Act) -> list:
    """The antecedent Event ids for an act, via the Scene that carried it.

    ⚠ **AN ACT WITH NO SCENE HAS NO OCCASION, AND THAT IS NOT A DEFECT.** `as_scenes` still
    admits a bare `Act` as a one-interaction scene (the pre-`W17` accounting), and a
    hand-authored act in a test or a probe never went through DELIBERATE at all. Those
    genuinely have no question behind them, so they get nothing added and keep `[a.id]` —
    which is the honest answer, not a fallback.

    ⚠ **AND IT NEVER RETURNS THE ACT'S OWN EVENT.** The ids here are antecedents already in
    the log when the act folds; an Event cannot cause itself, and `causes[]` must name ids
    that exist."""
    if a.id in self._why:                         # v17 M.D8: long work cites what occasioned it when it began
        return list(self._why[a.id])
    sc = w.acts.scene_of(a.id) or w.acts.scene(a.scene)       # B09.16: the Scene is kept beside its acts, not on the driver; long work asks before its act is stored (v17 M.D8)
    if sc is None:
        return []
    occ = getattr(sc, "occasion", None)
    # v17 S2: AN ACT THAT ANSWERS A STAMPED OCCASION IS PROMPTED BY WHAT OPENED THAT THING, not by the question it rode on. `occasion_of`
    # is the one matcher (the act's subject, or the slot its `occasion_answers` row names). An id the question is itself ABOUT keeps the
    # question's Event below; a thing with no opening Event in the log (a standing want) is prompted by nothing.
    person = w.persons.get(a.actor)
    if occ is not None and person is not None and w.fixtures.get("standing_occasion_cause"):     # off: the question's Event, as before
        answered = occasion_of(person, SimpleNamespace(verb=a.verb, subject=subject_of(a),
                                                       operands=a.payload if isinstance(a.payload, dict) else {}), occ, w.fixtures)
        if answered is not None and answered[0] not in occ.asked_about():
            return _opening_of(w, a, occ, answered[0], answered[1])
    # Batch B-I close (F1): AN ACT ON A CLASSED REFERENT ANSWERS THE STANDING OCCASION, NOT THE
    # QUESTION IT RODE ON. A vacancy, a seat told of or a writ held is stamped onto whatever
    # question the person answers (`queries/world_q.py::questions_for`, IN-53 D1), so that
    # question's own occasion -- a `claim_landed` question's originating Event -- is unrelated to
    # an act formed on the classed referent. Such an act gets `[ROOT]`, as a Q4 `need` does (plan
    # IN-53 step 3); one whose subject is ALSO a plain referent keeps the question's occasion.
    #
    # B09.12 (H-457): THE STANDING OCCASION HAS AN OPENING EVENT, AND THAT EVENT IS THE ACT'S REASON. The question's occasion
    # is still unrelated, but the vacancy, writ, wound or detention the act answers was opened by an Event the log holds: the
    # latest of the kinds `rosters.yaml: standing_occasion_opened_by` lists for the referent's class that was WRITTEN about it
    # (`World.last_emission_of`, the chaining primitive MATTER's clocks use). ONE id at most, so `causes[]` does not fan; none
    # where the log holds none (a seat vacant since the build). `standing_occasion_cause` False is the control: `[]`.
    # v12 B25.03: "a plain referent" is read as WHAT THE QUESTION IS ABOUT (`Question.asked_about`), so a `Matter` the docket or
    # sitting question carries in place of a plain referent keeps that question's occasion (the firing, the docketing). REVERT: `referents`.
    subj = subject_of(a)
    if (subj and subj not in (occ.asked_about() if occ is not None else ())
            and any(r == subj for r, _ in getattr(occ, "classes", ()))):
        return _opening_of(w, a, occ, subj)
    return [c for c in occasioned_by(w, occ) if c != a.id]


def _opening_of(w: "World", a: Act, occ, thing: str, name: Optional[str] = None) -> list:
    """THE EVENT THAT OPENED THE STANDING OCCASION ON `thing` -- at most one id, so `causes[]` does not fan (B09.12). The class asked is the one the act's verb
    forms on (`referent_class`, a `Record.<kind>` row's bare `Record` too) where the question carries `thing` as that: a man may be carried as several things, and a quarrel is
    not opened by a wound. Where it does not (a verb of no class, a thing answered through another slot), the first class it is carried as. The latest Event
    of a kind `rosters.yaml: standing_occasion_opened_by` lists for the class answers; `[]` where the log holds none, or `standing_occasion_cause` is off.
    What a SEAT was opened by is its vacancy, so only an act that fills one (`person_q.HOLD_OPEN_KINDS`) is prompted by it: an oath to a sitting lord is not caused by his predecessor's fall.
    v19 WORDS (WLD-021): THREE OCCASIONS ARE OPENED BY SOMETHING OTHER THAN THE MAN THEY ARE ON, so the occasion's NAME (`name`, else the one on `thing` this verb answers) decides:
    a `warrant` by the writing of the warrant that names him, a `carried` by the motion that carried against his holding, an `errand` to mend by the last wear or damage to a producing Site of the place it is for (the other orders' errands cite nothing). Neither falls back to the man's own last change."""
    if not w.fixtures.get("standing_occasion_cause"):
        return []
    # HEAR/2: A RULING ON A MAN HIS QUESTION WAS NOT ABOUT IS PROMPTED BY WHAT PUT THE CHOSEN PAPER BEFORE HIS ROOM: the docketing names the paper and not the man, so no roster row on `Party` could find it.
    if (paper := a.payload.get(HEARING_KEY) if isinstance(a.payload, dict) else None) is not None:
        docked = docketing_event_of(w, paper)
        return [docked] if docked is not None else []
    name = name or next((n for i, n in occ.occasions if i == thing and a.verb in OCCASION_ANSWERS.get(n, {}).get("answered_by", ())), None)
    if name == "recall" and (thing, "carried") in occ.occasions:
        name = "carried"                                    # both are answered by the one act, and it is the motion that lets it be done
    if name in ("warrant", "errand", "carried"):
        if name == "warrant":
            about, kinds = warrants_for(w, a.actor, thing, a.verb), STANDING_OCCASION_OPENED_BY["Record"]
        elif name == "carried":                             # the motion stands against the holding of the seat the act names
            about = tuple(world_q.MOTION_RECORD + t.id for t in edges_to(w, "hold", thing))
            kinds = STANDING_OCCASION_OPENED_BY["Record.resolution"]
        else:                                               # an order to mend names the place (`decision/options.py::_errand_order`): its worn Sites opened the errand
            d = a.payload if isinstance(a.payload, dict) else {}
            about = tuple(s.id for s in w.sites.values() if s.rung == d.get("dest") and SITE_YIELD.get(s.kind)) if d.get("deed") == "mend" else ()
            kinds = STANDING_OCCASION_OPENED_BY["Worn"]
        eids = [e for e in (_last_written_about(w, kinds, x) for x in about) if e is not None]
        return [max(eids, key=w.log.positions.get)] if eids else []
    if name in ("parted_well", "parted_ill"):                                # FIELDWORK: what each does about it is prompted by the meeting itself
        return [e for e in (world_q.had_it_out_with(w, a.actor).get(thing),) if e is not None]
    if name == "canvass":                                   # ED-FA-0144: word said for a vote is prompted by the question's being brought
        return [e for did, _d, between in questions_open(w) if thing in between and a.actor in between and (e := w.last_emission_of("date.scheduled", did, written=True)) is not None][:1]
    carried = [c for r, c in occ.classes if r == thing]
    row = VERB_TABLE.get(a.verb)
    forms = (row.referent_class, collection_class(row.referent_class)) if row is not None and row.referent_class else ()
    fills = row is not None and any(k in HOLD_OPEN_KINDS for ks in (row.emits, *row.emits_by_degree.values()) for k in ks)
    for cls in dict.fromkeys([c for c in carried if c in forms] or carried[:1]):
        if cls == "Office" and not fills:
            continue
        eid = _last_written_about(w, STANDING_OCCASION_OPENED_BY.get(cls, ()), thing)
        if eid is not None:
            return [eid]
    return []


def _last_written_about(w: "World", kinds, thing: str) -> Optional[str]:
    """THE LATEST EVENT OF ANY OF `kinds` THAT WROTE `thing`, OR THE HOLDING OF IT, OR ITS CUSTODY: a dismissal closes the `hold` on a seat and an arrest opens a restraint on a man, and each names
    the edge's own id. A seat's prisoners are no part of its vacancy, so a restraint counts for the man under it alone. `None` where the log holds none."""
    edges = [t.id for t in (*edges_to(w, "hold", thing), *(t for kind in RESTRAINT_KINDS for t in edges_of(w, kind, thing)))]
    ids = {w.last_emission_of(kind, s, written=True) for kind in kinds for s in (thing, *edges)} - {None}
    return max(ids, key=w.log.positions.get, default=None)


def _clause_read(a: Act, clause: str) -> Observation:
    """B25.27: THE READ A REFUSAL NAMES ITS CLAUSE BY, `(the act's subject, "clause:<name>", False)` -- the subject is the operand the act names (the actor for an act naming
    none), the predicate is derived from the clause as a typed conjunct's is from its form, and the value is False (the clause refused). The one spelling, read by
    `_names_clause` (the fold's refusals) and `_refuse_party_gap` (the seam's)."""
    return Observation(subject_of(a) or a.actor, f"{CLAUSE_STEM}:{clause}", False)


def _names_clause(verdict: Verdict, a: Act, clause: str) -> Verdict:
    """B25.27: A REFUSAL NO READ OF ITS OWN DECIDED CARRIES ITS CLAUSE AS ITS LAST READ -- THE ONE WRITER of that read for `_admits`. A typed conjunct that reads (`exists:DocketItem`,
    `bench:<seat>`, `claim.held`, `untied:<actor>`) already leaves the read that decided it on `Event.observed`; a clause that reads nothing (eligibility, a predicate's named clause, the
    counterparty, a cite) left the reads of the clauses that PASSED -- every conjunct True, or none -- so a bench, a docket and a counterparty refusal read alike. LAST, because the
    readers of `Event.observed` take the last read as the one that decided the act (`loop/witness.py`'s `with` absence, `aperture`). WORLD-ONLY (`CLAUSE_STEM`): WITNESS deposits no claim
    of it, so the world moves by the Event's hash and by nothing a person holds. What is admitted and what is refused is untouched; only what the Event says."""
    return replace(verdict, observed=tuple(verdict.observed) + (_clause_read(a, clause),))


def _admits(self, w: "World", a: Act, row: "VerbRow") -> tuple:
    """§E2's FIRST TWO STEPS, FOR BOTH PATHS: eligibility, then `requires` against the world the
    predecessors left. Returns `(ok, refusal_kinds, verdict)`.

    ⚠⚠ THIS FUNCTION EXISTS BECAUSE `resolve()` ROUTES A CONTESTED ACT TO THE SEAM BEFORE `_fold`
    IS ENTERED, and §E2's order is *eligibility -> `requires` -> resolve*. Without it a contested
    act is carried into personal combat without its precondition ever being read: `opening_set`
    binds `subject` from the question's referent, usually a Record or a Rung, so the seam answers
    `PARTY-GAP` (*claimant not a person*) though the row's own precondition says the subject is a
    living person.

    ⚠ AN ORDERING, NOT A NEW RULE: the eligibility test and the `requires` evaluation below are
    `_fold`'s, moved up so the two paths share ONE owner (§8). A `_fold`-local copy of them inside
    the contest branch would be the second resolver §27.2 forbids, arriving as a guard.

    ⚠ A REFUSED CONTESTED ACT EMITS AND IS WITNESSED. It does not raise and it is not dropped:
    `emits_on_refusal` is what a reader sees, the act still cost its days, and the distinction
    between a LOSS (the contest ran and went against you) and a REFUSAL (it never ran) is the
    one the row's degree bands were built to keep."""
    # ⚠ PLAN POSITION `19`: EVERY REFUSAL BELOW IS `row.refusal_for(<clause>)` -- `04 §C.4`'s own
    # spelling, `emit(row.refusal_for(ELIGIBILITY))` / `emit(row.refusal_for(failed_conjunct))`.
    # On a FLAT row it is `row.emits_on_refusal`; on a KEYED row (`data/verbs.py`, invariant 4's
    # per-conjunct half) it is the failing clause's own kind, so a refusal says WHICH clause
    # refused.
    if not self._eligible(w, a, row):
        TRACE.decision(f"{a.actor} is not eligible for {a.verb}", "E4",
                       chose="emit the refusal", alternatives=["raise", "silently drop"])
        return (False, _demand_earned(w, a, row.refusal_for(ELIGIBILITY_CLAUSE), False)
                or (FOLD_INELIGIBLE,), _names_clause(Verdict(UNKNOWN, ()), a, ELIGIBILITY_CLAUSE))
    verdict = Verdict(UNKNOWN, ())
    if row.has_precondition:
        if row.requires_typed is not None:
            # ⚠ THE TYPED CELL, AND `is True` RATHER THAN A TRUTH TEST. `evaluate` returns
            # three values, and UNKNOWN -- an operand the act does not carry, or a question
            # the world cannot answer -- must REFUSE. §42.2's polarity: zero evidence goes to
            # the verdict AGAINST the thing measured, so an unevaluable precondition is a
            # refusal and never a silent admission (the untyped branch below has the same polarity).
            #
            # ⚠ `W-B`: THE VERDICT'S `observed` RIDES ON THE EVENT, AND THE REFUSAL'S READS
            # ARE THE INFORMATIVE ONES. `belief_contradicts` evaluates the same cell against
            # `LedgerReader`, so a claim carrying `(subject, predicate, value)` is read by the
            # same code that produced the Observation; `SeasonDriver.witness` deposits it, gated on
            # `observation_deposit_mode`.
            #
            # ⚠ ATTACHED TO SUCCESS AND REFUSAL ALIKE. A refusal's reads are WHY it refused --
            # `stores:grain -> 0` on an emptied hearth -- and it is the only read whose value
            # can make `belief_contradicts` fire, because `0 >= 1` is the one thing in this
            # grammar that evaluates False. Attaching only to the success would build the
            # channel and leave out the traffic.
            #
            # B27.01 (PRES §4.5): an act that BRINGS SOMETHING NEW to a matter a dismissal or lapse bars is read with the `fresh` conjunct waived (`something_new`: a typed cell cannot ask about the
            # act's own payload, `04` §F.24a, so the waiver is the reader's, and the rest of the cell is asked as it was).
            # v12 B26.07: `admitting_cell` -- the row's cell, less its `own_ledger` conjuncts for an `admits_unsaid` row's act carrying no `said`.
            verdict = evaluate(row.admitting_cell(a.payload), WorldReader(w, a.actor, something_new(w, a), a.via, a.verb, a.payload.get("plea") if isinstance(a.payload, dict) else None, a.at, _writes_to(w, a)), binding_from_act(a))
            ok = verdict.value is True
        else:
            pred = REQUIRES_PREDICATES.get(a.verb)
            if pred is None:
                raise Unspecified(
                    f"{a.verb!r} has a precondition the fold cannot evaluate: "
                    f"{row.requires!r}",
                    "E2",
                    needs="a typed `requires_typed:` cell, a predicate in "
                          "REQUIRES_PREDICATES, or a `requires:` the table states "
                          "structurally rather than in prose",
                    law="§E2 -- `requires` is checked IN THE FOLD. Stated as prose it is the "
                        "same defect `resolve` had, one column along: a rule the code cannot "
                        "read")
            # B09.19: a predicate that declares `clauses=` answers `(ok, clause)` and a bare-bool one `ok`. The clause rides
            # `Verdict.failed`, no `observed` reads with it (WITNESS deposits nothing new from the read itself), so a KEYED
            # predicate row emits the kind of the clause that refused and a flat row is unchanged.
            answer = pred(w, a)
            if isinstance(answer, tuple):
                ok, failed = bool(answer[0]), answer[1]
                declared = getattr(pred, "clauses", None)    # None: a wrapper or stand-in that declared nothing
                if declared is not None and failed is not None and failed not in declared:
                    raise InstrumentDefect(
                        f"{a.verb!r}'s predicate refused at {failed!r}, which it does not declare "
                        f"({list(declared)}); a name a refusal carries is one `requires_predicate(clauses=)` owns")
                verdict = Verdict(UNKNOWN, (), failed)
            else:
                ok = bool(answer)
        if not ok:
            TRACE.decision(f"{a.verb} by {a.actor}: precondition unmet", "E2/S27.1",
                           chose="emit the refusal -- scarcity falls out of the fold",
                           alternatives=["raise (no Event, no witness, no arc)"])
            # `verdict.failed` is the conjunct that decided it (`data/requires.py::evaluate`) or the clause a
            # naming predicate refused at; an unnamed cell and a bare-bool predicate carry `None`, which only a flat row reaches.
            kinds = _demand_earned(w, a, row.refusal_for(verdict.failed), True) or (FOLD_REFUSED,)
            # B25.27: a named clause that left NO read of its own -- a predicate's (it carries none) or an unbound typed operand's (UNKNOWN reads nothing) -- is named on the Event;
            # a typed conjunct that read keeps its own read as the last one (`_names_clause`). An UNKNOWN verdict's deciding conjunct leaves no read the loop deposits (an UNKNOWN read is skipped at deposit, `witness.py`), whatever the earlier
            # conjuncts read, so it is named even when `observed` holds their True reads (a `tie` naming nobody: `individual` read True, `to` unbound).
            if verdict.failed is not None and (not verdict.observed or verdict.value is UNKNOWN):
                verdict = _names_clause(verdict, a, verdict.failed)
            # A SEAT THAT DOES NOT REACH A PERSON LEARNS WHERE THEY ARE: the read is the actor's to keep, and the deciding one stays last.
            if verdict.observed and str(verdict.observed[-1].predicate).startswith("scope:") and (who := subject_of(a)) in w.persons and (at := ground_of(w, who)) is not None:
                verdict = replace(verdict, observed=(*verdict.observed[:-1], Observation(who, WHERE_REFUSED, at), verdict.observed[-1]))
            # v19 ARREST: an officer serving a warrant who does not find the person learns what somebody there knows of where they went.
            if a.verb == "arrest" and isinstance(a.payload, dict) and a.payload.get("serving") and (who := subject_of(a)) in w.persons and (town := settlement_at(w, ground_of(w, a.actor))) is not None \
                    and verdict.observed and (told := whereabouts_told(w, a.actor, who, town)) is not None:
                verdict = replace(verdict, observed=(Observation(who, AT_STEM, told), *verdict.observed))      # first, so the deciding read stays last
            if a.verb == "arrest" and isinstance(a.payload, dict) and a.payload.get("serving") and (who := subject_of(a)) in w.persons:       # and who holds them, where somebody does
                holder = next((t.object for t in w.tenures if t.kind == DETAIN_KIND and t.subject == who and t.live), None)
                if holder is not None:
                    verdict = replace(verdict, observed=(Observation(who, DETAIN_KIND, holder), *verdict.observed))
            return (False, kinds, verdict)
    # ⚠ PLAN POSITION `14` (U7-own): THE SECOND PARTY, ASKED HERE AND NOWHERE ELSE. `ED-IN-0210`
    # ruling 1 -- *a real interaction has a COUNTERPARTY*; a row naming its `counterparty:` operand
    # is refused when the act names nobody there, or names the actor (the `Tenure(X, X)` fiat). The
    # operand is read through `binding_from_act`, the one reader of an act's payload. ASKED AFTER
    # `requires`, so every refusal a row already keys to a conjunct keeps its attribution, and only
    # an act that passed its whole precondition reaches this. `opening_set` declines the same case
    # person-side, so no computed act is ever refused here; it replaces the per-effect copy
    # `_eff_petition` carried (a petition addressed to its petitioner).
    # IN-53 D2 (H-207): the self half is waived for a row declaring `counterparty_may_be_self`
    # (`confer`: a self-conferral writes `Tenure(actor, office)`, not a self-loop); one owner of the
    # test, `VerbRow.self_counterparty_refused`, which `opening_set` asks too.
    if row.counterparty:
        other = binding_from_act(a).get(row.counterparty)
        if row.self_counterparty_refused(other, a.actor):
            TRACE.decision(f"{a.verb} by {a.actor}: no second party on `{row.counterparty}`",
                           "ED-IN-0210", chose="emit the refusal",
                           alternatives=["admit a self-relation (a fiat)"])
            return (False, _demand_earned(w, a, row.refusal_for(COUNTERPARTY_CLAUSE), False)
                    or (FOLD_REFUSED,), _names_clause(verdict, a, COUNTERPARTY_CLAUSE))
    # B24.25 (EVID_B edit 4, FI_05_B E-1): A CITING SPEECH IS REFUSED BEFORE THE DRAW -- a cite he does not hold, of a kind the matter's row does not admit, one that contradicts what already
    # stands for his own side, or an answer naming no filed stage of the other side. An ELIGIBILITY refusal in the order of the others: it emits the row's refusal kind and decides no outcome, and
    # `filings` (`queries/world_q.py`) is its one reader, which `_eff_speak` then writes from, so what is admitted here is what is filed. A verb the roster does not list files nothing and asks nothing.
    if a.verb in FILING_VERBS and filings(w, a).refused is not None:
        TRACE.decision(f"{a.verb} by {a.actor}: a cite or an answer is refused", "B24.25",
                       chose="emit the refusal before the draw", alternatives=["draw, and file nothing", "admit an item the actor does not hold"])
        return (False, _demand_earned(w, a, row.refusal_for(CITES_CLAUSE), False) or (FOLD_REFUSED,), _names_clause(verdict, a, CITES_CLAUSE))
    return (True, (), verdict)


# `G6` (`H-197`): declared on `tell`'s told bands; kept only when `_confidence_broken` says so.
CONFIDENCE_BROKEN = "confidence.broken"
#: FIELDWORK: declared beside it; kept only where a question was answered with whose wrong it was (`_wrong_told`).
WRONG_TOLD = "wrong.told"
# B27.29 (H-672, B24.44 step 3): declared on `speak`'s Failure band beside `matter.turned`; kept only when `_impeachment_failed` says so.
IMPEACHMENT_FAILED = "impeachment.failed"
# S-R04.c3.03 (H-954 (1)): `utter`'s `proposition.believed` says the room took the word; with nobody in the room there is none to take it. Declared on the Overwhelming and Success bands, kept only by `_heard`.
PROPOSITION_BELIEVED = "proposition.believed"

# B10.24: declared on every row a person's `lines` may name (`boot/realm.py::_authored_lines` refuses a row that does not); kept only when `_scruple_overridden` says so. The kind is `data/rosters.py::SCRUPLE_OVERRIDDEN`.

# B09.11: the kind `(Person, scar)` declares (`write_matrix.yaml`), emitted by `_scar_witnesses` beside its write.
SCAR_TAKEN = "scar.taken"
# B10.07: the same row's kind for a count that falls by vindication (`Fixtures scar_vindication`, `H-468`) [ASSUMPTION: the kind's name].
SCAR_HEALED = "scar.healed"
HEALED = "healed"      # the tally's marker for a vindication taken this season: `(HEALED, pid, None)`, a shape no `(pid, e)` or `(pid,)` pair has

# v9 SE-01 (`24g`) / `H-51`: `PERSON_DEMANDED` (`data/rosters.py`) is declared on `dispatch`'s refusal; kept
# only when `_demand_earned` says so, and the loader's flat-row rule exempts exactly that kind.


def _demand_earned(w: "World", a: Act, kinds: tuple, at_precondition: bool) -> tuple:
    """P3 -- `person.demanded` IS EARNED BY THE ACT, NOT BY THE ROW: `CONFIDENCE_BROKEN`'s shape,
    applied to a refusal. A row that declares the kind (`dispatch`, `verb_table.yaml`'s
    `refusal_note:`) emits it only from its PRECONDITION refusal and only when the act's subject is
    an id the world does not hold (`world_q.demanded_person`, the one owner). An ineligible act
    demands nobody: it was refused before it asked anything of the world. Every other kind passes
    untouched, so a row that does not declare it moves by no byte.

    ⚠ THE FORCED CHOICE, AS AT `G6`: a keyed `emits_on_refusal:` would say WHICH clause refused, but
    keying needs a typed precondition (`data/verbs.py`, invariant 4's per-conjunct half), and typing
    `dispatch` would also hand its cell to the person side (`belief_contradicts`, `operands_for`), a
    formation change this position neither needs nor measured. And even keyed, `existence` of a
    `Person` cannot tell *names nothing* (a demand) from *names a building* -- one conjunct, two
    meanings."""
    if PERSON_DEMANDED not in kinds:
        return kinds
    keep = at_precondition and demanded_person(w, a) is not None
    if keep and a.verb == "confer":      # v19 JOINING: somebody of the place is SENT FOR, which is no refusal: nobody is told the appointer chose badly, and none remembers a no
        return (PERSON_DEMANDED,)
    return tuple(k for k in kinds if k != PERSON_DEMANDED or keep)


def _margin_ending(resolution: "Resolution | None") -> tuple:
    """SC-P1 (B05.18): `Event.ending` of a margin provider's act -- `((key, value), ...)` in `rosters.yaml: margin_endings`' order, read off the
    result the provider RETURNED (`seam/wrappers/sigma.py::resolve`), nothing recomputed here. `()` where the result is not a margin
    provider's: the same test `seam/ladder.py::degree_of` makes (a scene's `wound_state` and a field's `FIELD_FLAGS` come first; a
    `net`/`ob` pair is the margin), and where the result lacks a source the tuple names (a result a test planted, no dice dealt).
    `margin` is the result's real margin (today's key `settled_margin`: `net - ob`, quantised once at the ladder)."""
    r = resolution.result if resolution is not None else None
    if not is_margin_result(r):
        return ()
    src = tuple("settled_margin" if k == "margin" else k for k in MARGIN_ENDING)
    return tuple(zip(MARGIN_ENDING, (r[k] for k in src))) if all(k in r for k in src) else ()


_BEAT_CELLS = written(Beat)   # the beat's cells a written sitting carries, in the record's order (`queries/inputs.py::UNWRITTEN` owns which are not)


def _milli(x: float) -> int:
    """A real as whole milli-units (B05.01's unit, `MARGIN_SCALE`): the encoding a written record holds, so two writes of one value are one byte string."""
    return int(round(x * MARGIN_SCALE))


def _plain(v: Any) -> Any:
    """A record's value as plain tuples, strings, whole numbers and `None`: reals in milli-units, a dataclass (a `Point`, a `Cond`) as the tuple of its
    fields in declared order. A `bool` stays one (`bool` is an `int`: it is tested first)."""
    if isinstance(v, bool) or v is None or isinstance(v, (int, str)):
        return v
    if isinstance(v, float):
        return _milli(v)
    if is_dataclass(v) and not isinstance(v, type):
        return tuple(_plain(getattr(v, f.name)) for f in fields(v))
    return tuple(_plain(x) for x in v)


def _stance_of(mood: float) -> str:
    """THE ROOM'S STANCE IN ITS FIVE BANDS (V2 p2 §C.1, p4 §L 20): the clamped mood, -1..1, in five equal fifths named by `rosters.yaml: stance_bands`
    from the lowest. The number itself is never written."""
    n = len(STANCE_BANDS)
    return STANCE_BANDS[min(n - 1, int((mood + 1.0) / 2.0 * n))]


def _proceeding_ending(resolution: "Resolution | None") -> tuple:
    """B24p.20: `Event.ending` OF AN ACT RESOLVED THROUGH THE PROCEEDING -- THE SITTING WRITTEN, from the outcome the entry returned and the result
    `seam/wrappers/sigma.py::_resolve_proceeding` held, nothing recomputed; `()` where the result holds no proceeding (every other act). The shape is
    `rosters.yaml: proceeding_endings`: the head `("proceeding", arrangement, form, ended, ended_by)`; a `("beat", ...)` per beat, `terms` (the true values)
    never written and `mood` written as its STANCE, named only at the beat that turns it (the first, and each whose band differs from the one before) and as
    `decided` on the beat a yield settled the act on (the act's band read no verdict); the whole `Sitting`, so a resume needs no replay; a
    `("verdict", id, band)` per verdict, graded on the one ladder by `degree_of`; B24.14: after the card, an `("exchange", kind, item)` per item a beat
    entered or struck (`queries/inputs.py::exchanges`; none where none, so such an ending is unchanged). Every real is milli-rounded. `Sitting.tracks` is asserted equal to each
    track as the sitting began (`result["starts"]`) plus the beats' moves on him (`04` G.1.5: a stored aggregate decides nothing, a reader rebuilds it)."""
    r = resolution.result if resolution is not None else None
    out = r.get("proceeding") if isinstance(r, dict) else None
    if not isinstance(out, Outcome):
        return ()
    run = dict(r["starts"])
    for b in out.beats:
        for who, d in b.moved:
            run[who] += d
    for who, track in out.state.tracks:
        if abs(track - run[who]) > 1 / MARGIN_SCALE:      # [canonical: one milli-unit, the ladder's own unit of account (MARGIN_SCALE)]
            raise InstrumentDefect(f"the written sitting's track of {who!r} is {track!r}; his start and the beats' moves on him sum to {run[who]!r} (04 G.1.5)")
    decided = out.ended == "yielded" and not r["read"]
    beats, before = [], None
    for i, b in enumerate(out.beats):
        band = STANCE_DECIDED if decided and i == len(out.beats) - 1 else _stance_of(b.mood)
        shown = band if band != before else None          # the stance is named where it turns, never at a beat that leaves it as it was
        beats.append((ENDING_BEAT, *(shown if name == "mood" else _plain(getattr(b, name)) for name in _BEAT_CELLS)))
        before = band
    verdicts = tuple((ENDING_VERDICT, who, degree_of(dict(net=m.net, ob=m.ob, settled_margin=m.net - m.ob))) for who, m in out.verdicts)
    card = r["card"]       # B24p.22: the card's public cells (who decided, who tilted the forum and how far) and a played judge's departures, which the witnesses read
    held = (ENDING_CARD, tuple(card.decided_by), card.arranged_by, _milli(card.tilt), card.tilted_against, _plain(out.ruled))
    listed = tuple((ENDING_EXCHANGE, kind, iid) for kind, iid in exchanges(out.beats))     # B24.14: the items the beats entered and struck, none where none were
    bench = ((ENDING_BENCH, tuple(r["bench"])),) if r.get("bench") else ()     # B24.29: the public lean of the seats who decide, none where none holds a commit (the shipped cast)
    return ((ENDING_HEAD, r["arrangement"], r["form"], out.ended, out.ended_by), *beats, (ENDING_SITTING, *(_plain(getattr(out.state, name)) for name in written(Sitting))), *verdicts, held, *listed, *bench)


def _refusal_degree(row: "VerbRow", degree):
    """B07.10: the band a REFUSAL Event carries. A task row (`draw_kinds` set) is drawn before its write is known, so a
    refusal after the draw is a precondition failed, not an outcome: `None`, as `_admits`'s and `_refuse_party_gap`'s refusals
    carry none. A contested row keeps its band, unless no band could have carried it (`refuse`'s `impossible`). The `draw` clause's `<verb>.failed` keeps its band (an outcome)."""
    return None if row.draw_kinds or row.verb in CHOSEN_ANSWERS else degree      # ED-IN-0614: a chosen answer is handed its band before it is checked


#: The lost end of the ladder a rolled act lands on. A fight's bands, a march's and the deferral token are not on it.
_FAILURE = DEGREE_LABEL[Degree.FAILURE]


def _no_band_carries(w: "World", a: Act, row: "VerbRow", resolution: "Resolution | None") -> "Change | None":
    """REFUSE/1 (v17, `12_verbs.md` W1): ON A LOST ROLL, WHAT WOULD THE EFFECT HAVE DONE ON A BETTER ONE? Its decline (`NO_CHANGE` or `declined`: a `Change`
    naming no subject; Success's, for its reason) where it declines at every band that writes, or `None` where some band would have written, or where the
    question does not arise. An act that no roll could have carried is refused, never reported as lost: the fold already refuses it on a won roll, and this asks
    the same judge. Every band is asked, not Success alone: a lesser band may write what Success could not.

    A ROLL IS LOST where its band writes nothing and says what Failure says: the row's `draw` clause (a drawn task), or Failure's own kinds (`seize`'s Partial
    too). A band that writes (`petition_carried`'s lost draw among them) has its effect run by the fold, and it declines for itself."""
    degree = resolution.degree if resolution is not None else None
    if degree not in DEGREE_LABEL.values():
        return None
    if row.draw_kinds:
        if task_share(degree) != 0 or a.verb in PETITION_CARRIED:
            return None
    elif row.writes_at(degree) or row.emits_at(degree) != row.emits_at(_FAILURE):
        return None
    return _no_band_writes(w, a, row, resolution)


def _no_band_writes(w: "World", a: Act, row: "VerbRow", resolution: "Resolution | None") -> "Change | None":
    """The judge `_no_band_carries` asks: the effect's decline where it declines at every band that writes, or `None`. A verb `write_optional` names is not asked: its
    decline is no refusal. Nor is an act dealt by a sitting (`VerbRow.dealt_by_sitting`): the room sat, so its loss is a loss, and a refusal would tell the
    questioner that a prisoner he failed to move had nothing to confess.

    COMPUTED, NEVER PERFORMED: an effect returns its write and does not make it, and `effect_body_observed` refuses one whose body does.

    ⚠ THE BOUND: only the effect's own decline is seen. A write the GATE would have refused (`NotYours`, or a subject that would not have moved) is known
    only by making it, so such an act still reads as lost."""
    if resolution is None or resolution.degree not in DEGREE_LABEL.values() or not row.writes or a.verb in WRITE_OPTIONAL or row.dealt_by_sitting():
        return None
    declined = None
    for band in (DEGREE_LABEL[d] for d in (Degree.SUCCESS, Degree.PARTIAL, Degree.OVERWHELMING)):
        pairs = row.writes_at(band)
        if not pairs:
            continue
        kind, _, fld = pairs[0].partition(".")
        change = w.effect_body_observed(lambda: EFFECTS[a.verb](w, a, replace(resolution, degree=band)), a.actor, a.via, kind, fld)
        if change.subjects:
            return None
        declined = declined or change
    return declined


def _fold(self, w: "World", token: Token, a: Act,
          resolution: "Resolution | None" = None, *, formed: Optional[str] = None) -> list[Event]:
    """ONE act through the table: the SAME code for every act and every caller.

    ⚠ `resolution` IS WHAT THE SEAM RETURNED. It is
    `None` for every uncontested act, which is every act the corpus produces, and on that
    path nothing below changes: `writes_at(None)` and `emits_at(None)` on a verb with no
    degree map return the same flat tuples the fold has always applied. A CONTESTED act
    arrives here only from `resolve()`'s seam branch, carrying the band the subsystem's own
    result decided (`degree_of`).

    `formed` (B37.14, `04` PART D row 52, `L1-A96`): AN ENGINE-FORMED ACT, WHOSE ADMISSION ITS CAUSE SUPPLIED -- the guard's
    `capture` an access draw's Failure forms (`loop/encounter.py`, the one caller passing it), as RESOLVE's declaration supplies
    ENCOUNTER's. `_admits` is not asked (`HAP_C` "What the tree forces" 1: a guard holds no seat granting `dispatch` and may be a
    cohort); its writes still go through the gate, which admits them by their own basis (`detention`) or refuses them. Its value is
    THE ID OF THE ACT WHOSE OUTCOME FORMED IT (the failed attack), cited on every Event this fold emits right after the formed act's
    own id (row 52: *"its `causes[]` name the failed act"*); `None`, every chosen act, cites nothing more."""
    # OBSERVATION ONLY, AND DEDUPED BY ID: `w.acts`'s own `append` is deliberately idempotent on a
    # repeated id, because RESOLVE's own Declared fold and ENCOUNTER's real fold both call `_fold`
    # for the SAME deferred act, and `self.resolved` is a plain list with no such guard. A march
    # act (or any verb folding at two steps) would otherwise be recorded twice, inflating
    # `len(self.resolved)`, which `out["acts"]` reports.
    # ⚠ `self._resolved_ids` IS THE O(1) COMPANION, NOT A SECOND LIST SCAN: `resolved` is
    # cumulative and NEVER RESET across a campaign's seasons, so `any(r.id == a.id for r in
    # self.resolved)` would cost O(current length) on EVERY act's fold -- `ActStore._by_id`'s own
    # reason for existing.
    if a.id not in self._resolved_ids:
        self._resolved_ids.add(a.id)
        self.resolved.append(a)
    # G1a. AND THE STORE, which is NOT observation -- every Event this fold emits names `a.id`
    # in `causes[]`, and `state/log.py` refuses a cause that resolves to nothing. `resolve()`
    # already recorded it before its own refusal branches; this is idempotent on that same
    # object (see `ActStore.append`) and exists for the callers that enter `_fold` directly,
    # which is most of the `W-B` suite. Putting it at the entry point rather than trusting the
    # one caller is the difference between an invariant and a convention.
    w.acts.append(a)
    row = VERB_TABLE.get(a.verb)
    if row is None:
        # WHOSE GAP IS IT? `VERB_TABLE` is the owner, taken to carry every verb the design names
        # [ASSUMPTION; medium; Jordan to correct; revert: restore the prose read (`names_a_verb`,
        # `SOURCE_353_TEXT`, `_S353_CACHE`) and the two-way wording from the parent of the commit
        # trailed `Item: CR-45`, drop `test_cr45_*` and H-64's CR-45 sentence, re-record the golden],
        # so a verb on no row is the caller's invention (register row H-64). No prose is read to
        # decide it, and nothing here reports a verb the design names that the table omits.
        raise Unspecified(
            f"verb {a.verb!r} is on no row of the verb table", "S27/E2",
            needs=(f"NOTHING FROM THE DESIGN -- #353 does not name {a.verb!r} as a verb. "
                   "This is the CALLER'S invention and the gap is the caller's"),
            law="§E2 -- the resolver's body IS the table. A verb the table does not carry has "
                "no semantics, and inventing them at the call site is the second resolver "
                "§27.2 forbids. ⚠ CHARGED TO THE INSTRUMENT, NOT THE DESIGN (register row H-64)")

    # `W-B`. THE READS THIS ACT'S PRECONDITION MADE, ON EVERY EVENT THE ACT EMITS.
    # ⚠ DECLARED BEFORE `ev` AND REBOUND BY THE `requires` BLOCK BELOW, DELIBERATELY. `ev`
    # closes over the NAME, so it reads whatever `verdict` is bound to AT CALL TIME -- which
    # is `UNKNOWN, ()` for the ineligibility return above (eligibility reads tenures, not the
    # requirement, so it observed nothing) and the evaluated Verdict for every return after
    # it. The alternative -- passing `observed` as a parameter to all four `ev(...)` call
    # sites -- puts the same fact in four places, which is `§8` one seam over.
    verdict = Verdict(UNKNOWN, ())
    # `W-E`. `Event.degree` IS ASSIGNED HERE, on the one path every act-emission takes (§8),
    # rather than at the four `ev(...)` call sites. `None` on every uncontested act, which is
    # honest: no contest graded it.
    _degree = resolution.degree if resolution is not None else None
    # B10.66 (`U5a` edit 6 (b)): WHAT THE ACT'S OWN BAND SHOWED OF ITS ACTOR rides every Event `ev` builds, beside the precondition's reads -- read off the roll's own
    # record (`fed_by`, `sigma.resolve`), no second draw. Only a contested act carries a record; `()` for every other.
    _fed = resolution.result.get("fed_by", ()) if resolution is not None and isinstance(resolution.result, dict) else ()
    _shown = skill_shown_observed(w.persons[a.actor], _fed, _degree) if _fed and a.actor in w.persons else ()

    # B11.71 (`08_FI_03` §2): WHAT THE ACT LOOKED AT BESIDE ITS PRECONDITION -- the row's `observes:`, read by the fold's `WorldReader` once the act is admitted
    # (a refusal looked at nothing: `refuse` carries the gating reads alone) and rebound below like `verdict`. It rides every Event `ev` builds, after the gating
    # reads, at EVERY band: which of these a band deposits is `finding_terms`'s, decided at WITNESS, and a failed look still carries them (they are the world's
    # facts, not a deposit). `()` for every row that declares none, so those Events are byte-identical.
    looked: tuple = ()
    # B24p.20: A SITTING THAT WAS HELD IS WRITTEN ON EVERY EVENT THE ACT EMITS, a refusal after it too (A-81: no end of a proceeding leaves the stage bare);
    # `()` for every act no proceeding resolved.
    _sitting = _proceeding_ending(resolution)

    def ev(kinds, changes=None):
        return _act_events(self, w, a, kinds, changes, _degree, tuple(verdict.observed) + looked + _shown, _sitting, formed_by=formed)

    def refuse(kinds, why=(), impossible=False):
        # B07.10: a refusal is a precondition failed, never an outcome (04 §C.4), so a task act's refusal carries no band. Nor does an `impossible` contested act's, one no band could have
        # carried (REFUSE/1): with a band the driver would read a lost contest and let him try the same impossible act again every lap (`loop/driver.py`, S-R03.01).
        # S-R04.c6.01: `why` -- the reads a declined effect gave as its reason (`Change.why`) -- rides the Event after the reads that admitted it.
        return _act_events(self, w, a, kinds, None, None if impossible else _refusal_degree(row, _degree), tuple(verdict.observed) + tuple(why), _sitting, formed_by=formed)

    # §E2's first two steps, THROUGH THE ONE OWNER (`_admits`): `resolve()`'s contest branch never
    # enters this function, so written out here they would be skipped there.
    # ⚠ `verdict` IS REBOUND, and `ev` reads it at CALL time by closing over the NAME -- so a
    # refusal carries the reads that produced it and an ineligibility carries none, which is
    # honest (eligibility reads tenures, not the requirement).
    _ok, _refusal_kinds, verdict = (True, (), verdict) if formed else self._admits(w, a, row)
    if not _ok:
        return refuse(_refusal_kinds)
    if a.at is None and a.form not in LETTERS:
        a.at = calls_on(w, a.verb, a.actor, other_party(w, a.verb, a.payload))
    if row.observes:
        looked = WorldReader(w, a.actor).looks(row, binding_from_act(a))
    # REFUSE/1: AN ACT NO ROLL COULD HAVE CARRIED IS REFUSED ON A LOST ONE TOO, with the write clause's kinds and the effect's reason, as on a won one below.
    _declined = _no_band_carries(w, a, row, resolution)
    if _declined is not None:
        return refuse(_demand_earned(w, a, row.refusal_for(WRITE_CLAUSE), False) or (FOLD_REFUSED,), _declined.why, impossible=True)
    # B07.05 (18-A "The resolution, decided" 4, A-81): A LOST DRAW WRITES NOTHING AND EMITS THE ROW'S `draw` CLAUSE. A drawn
    # `task` row at a band whose share is zero (`task_share`, `rosters.yaml: task_fraction`; no band named here) folds to its
    # keyed `emits_on_refusal` clause `draw` (`<verb>.failed`), stamped with the band, before any effect runs: the act was
    # admitted and went against the actor, which is neither a refusal nor a no-op write. A row with no `draw` clause, and an
    # act with no degree (the arm `off`, a bookkeeping row), never reaches it.
    # B28.04 (A-81, S1-D §1): EXCEPT A VERB `rosters.yaml: petition_carried` NAMES. Its lost draw is entered on the paper (`_eff_carry` writes a `declined` stage at the band whose share is nothing), so the
    # effect runs below and the Event is still the draw clause's (`carry.failed`); where the effect declines (no room) the write clause's refusal stands, as at any band.
    _lost = _degree is not None and bool(row.draw_kinds) and task_share(_degree) == 0
    if _lost and a.verb not in PETITION_CARRIED:
        return ev(row.refusal_for(DRAW_CLAUSE))

    # Each `writes:` through the gate. The gate is the only writer; the fold never assigns.
    changed: list = []
    # Which of `emits:` the effect actually earned. Empty means "all of them", which is the
    # contract every effect returning a plain list keeps.
    earned: set = set()
    # CP-T03-00: each receipt beside the kinds its subject earned (`()` = every kind, the plain-list
    # contract), so each kind's Event carries only its earners' changes (below).
    earners: dict = {}
    # CP-T03-02: what the effect hands the act's success Events beside its receipts -- each moved
    # subject's `observed` (by receipt identity) and the fight's `ending` (`_apply_write`).
    carried: dict = {}
    # SC-P1 (B05.18): a margin provider's contest leaves the roll that decided it on EVERY Event the act's loop below stamps,
    # the Failure band's included (`changed` empty there); a scene's own `ending` replaces it in `_apply_write` (a fight's and a march's results are scenes, not margins), and a journey's entry
    # reading (F2, `move`) is APPENDED to the margin: the two share the keys `levels` and `terms`, so `harness/chronicle.py::_rolled` (which wants the key set
    # to equal `MARGIN_ENDING`) skips that act's roll line, and a `dict(event.ending)` read sees the entry's `levels`/`terms`; `entry` is the unique key. `()` for every act no margin graded.
    # B28.13: an act has one of the two or neither (the `_tagged` readers find the sitting's tuples by tag).
    _roll = _margin_ending(resolution) + _sitting
    if _roll:
        carried["ending"] = _roll
    # ⚠ `writes_at(degree)`, NOT `row.writes` (#358 rev.2 §C.4 / invariant 12). An UNCONTESTED verb
    # has no `writes_by_degree`, so this returns the flat tuple. The degree arrives on `resolution`
    # from `resolve()`'s seam branch, minted by `degree_of` from what the SUBSYSTEM returned. A
    # column no resolver consults is not a weak mechanism, it is one that does not exist (ID-13).
    #
    # ⚠ `writes_at(None)` on a contested verb RAISES (`Unspecified`, `H-115`) rather than falling
    # back to the union, so a caller that folds a contested act WITHOUT a resolution fails loudly
    # here instead of silently writing the full kill.
    # `test_h115_the_degree_branches_raise_unspecified_not_systemexit` is that path, executed.
    _pairs = row.writes_at(_degree) if row.writes else ()
    if _pairs:
        eff = EFFECTS.get(a.verb)
        if eff is None:
            raise Unspecified(
                f"{a.verb!r} writes {list(row.writes)} and Part E does not say WHAT VALUE",
                "E2/E3",
                needs="an entry in EFFECTS, or a `writes:` column that carries the value",
                law="§E3's `writes:` names the CELL and never the VALUE. A fold that writes "
                    "the cell without the value changes nothing, so a precondition on a "
                    "quantity the act never spends cannot bind twice -- and §27.1's scarcity "
                    "stops happening. Register row H-63")
        # ⚠ THE EFFECT RUNS ONCE PER ACT, NOT ONCE PER PAIR: `move` declares three, and running it
        # per pair would close and reopen the actor's containment three times and mint three
        # Tenures with the SAME id. Every pair is still GATED (class, Partition
        # and driver are checked for each), and the state change happens exactly once.
        # The alternative considered and rejected: gate all pairs dry, then apply. That
        # separates the check from the write, which is precisely what §30.2 forbids -- "the
        # gate APPLIES the write".
        def write_pairs():
            for n, pair in enumerate(_pairs):
                kind, _, fld = pair.partition(".")
                # The effect runs ONCE, on the first pair: a verb writing three cells is ONE
                # operation, and running it per pair minted three Tenures for one `move`.
                made = self._apply_write(w, token, a, kind, fld, eff if n == 0 else None,
                                         earned=earned, resolution=resolution, earners=earners,
                                         carried=carried)
                changed.extend(c for c in made if c not in changed)
        # GO-10 (B41.03): THE GATE'S TWO REFUSALS COME BACK AS A `Refusal` VALUE (`gaps.py::refusal_of`), and the branches below emit
        # from its `code` the Events the two `except` clauses emitted; any other raise out of the write is a defect and propagates.
        written = refusal_of(write_pairs, (NoOpReceipt, "wrote nothing"), (NotYours, "not yours"))
        # ⚠ AN EFFECT THAT TOUCHED NOTHING DID NOT DO THE THING, AND MUST NOT EMIT THE
        # SUCCESS. `kill / wound`'s effect returns early when its payload names no subject --
        # which is every computed act, since §F1's Candidate carries no operands (`H-80`) -- and
        # emitting `person.died` anyway would publish a fabricated death into every ledger.
        #
        # ⚠⚠ G4: THIS IS THE GATE'S JUDGMENT, CAUGHT HERE -- "CONVERTED AT THE FOLD BOUNDARY
        # INTO THE ROW'S REFUSAL KIND". The gate reads every subject the effect names before and
        # after the write and raises `NoOpReceipt` when none moved; an effect that declines
        # (`NO_CHANGE`) names none. A check on whether the effect REPORTED an id would be defeated
        # by an effect that reports its site and changes nothing (`work`, F9). The refusal's cause
        # is `[a.id]` PLUS the act's occasion ids, appended by `_act_events` like every Event an
        # act emits. The WRITE is refused too: the trace records it as refused (`F9`). A refused
        # first pair leaves the later pairs unchecked: a refused write authorizes nothing after it.
        if isinstance(written, Refusal) and written.code == "wrote nothing":
            # B21.57 (A-24): A VERB THAT `rosters.yaml: write_optional` NAMES IS ALSO ANSWERED WITHOUT A WRITE (`comply` on a writ
            # naming no place), so its decline is the answer given with nothing to perform: it earns exactly the kinds the roster
            # lists, never the write's, and nothing was changed. Every other row's decline is the refusal below.
            if a.verb in WRITE_OPTIONAL:
                TRACE.decision(f"{a.verb} had nothing to write", "E3",
                               chose="emit the kinds `write_optional` lists, a write declined being no refusal for this verb",
                               alternatives=["emit the refusal (a `comply` on any writ naming no place would be impossible)"])
                earned.update((COMPLIANCE_DEFERRED,) if put_off(a.payload) else WRITE_OPTIONAL[a.verb])
            else:
                TRACE.decision(f"{a.verb} wrote nothing", "E3",
                               chose="emit the refusal, not the success",
                               alternatives=["emit `emits:` anyway (publishes an event for a "
                                             "state change that did not happen)"])
                return refuse(_demand_earned(w, a, row.refusal_for(WRITE_CLAUSE), False) or (FOLD_REFUSED,), carried.get("why", ()),
                              impossible=not row.draw_kinds and _no_band_writes(w, a, row, resolution) is not None)
        # ⚠ H-143 (B03.76): THE GATE'S REFUSAL EMITS TOO, `04 §C`'s row *"a refusal emits, never
        # raises"* (MECHANICAL). `NotYours` is F3's judgment that the write is not the actor's; a
        # precondition that admitted what the gate then refuses would end the season here, where
        # `NoOpReceipt` -- the same `Forbidden`, graded the same -- already becomes the row's refusal.
        # The Tenure store was put back before the raise (`World._restore_tenures`); an entity the
        # same `apply()` wrote KEEPS the write (H-130's class, pinned by `test_g3_not_yours.py`,
        # where the Office write stands beside `establish.refused`), so the refusal does NOT always
        # stand beside an unchanged world. A DIRECT `World.write` outside the fold still raises: the gate is the
        # backstop, and only the fold converts it. A refused first pair leaves the later pairs
        # unchecked, as above.
        elif isinstance(written, Refusal) and written.code == "not yours":
            TRACE.decision(f"{a.verb}: the gate refused the write", "C.4",
                           chose="emit the refusal, not raise",
                           alternatives=["raise NotYours (ends the season)"])
            return refuse(_demand_earned(w, a, row.refusal_for(WRITE_CLAUSE), False) or (FOLD_REFUSED,))
    # The act's proposed changes ride on the success Events -- §27.3's accumulator sums
    # them across the fold and clamps ONCE, which is order-independent as a fact.
    # ⚠ `[a.id]`, NOT `[ROOT]`. §19.4: "an Event with NO ANTECEDENT declares `causes: [ROOT]`" --
    # a campaign seed, a clock's first emission. AN EVENT EMITTED BY AN ACT HAS AN ANTECEDENT: the
    # act. `[ROOT]` here would make every Event antecedent-free so NO ARC WALKS ANYWHERE, and
    # #353 §19.4 says the design rests its narrative layer, audit trail and arc model on this edge.
    # `[ROOT]` is `[]` wearing a marker.
    #
    # THE RULE IS ALREADY IN THIS FILE, ONE SEAM OVER. `resolve`'s contest branch passes
    # `causes=[a.id]` and its comment records why the "the id must already be in the log"
    # reading is wrong: `w.log` holds Events, an Act is never appended to it, so that
    # predicate is PERMANENTLY FALSE and reading it strictly produces `[ROOT]` forever.
    # §39.2 line 2 says `causes[]` NAMES THE ACTS.
    # ⚠ ONLY THE KINDS THE EFFECT EARNED. An effect that returns a plain list earns all of
    # them, unchanged; one returning a mapping earns exactly the keys it filled. `confer`
    # declares `tenure.opened` AND `tenure.closed`, and conferring onto an unheld office
    # closes nothing -- publishing the second is a state change that did not happen.
    # ⚠ `emits_at(degree)`, NOT `row.emits` (`H-113`): a contested verb would otherwise report the
    # FLAT UNION of every band -- `kill / wound` emitting `person.died` whether the target died,
    # was wounded, or walked away untouched. That is `ID-9`'s class (a success report for
    # something that did not happen) inside the epistemic layer, where every witness then mints a
    # claim from it. The `earned` intersection still runs, against the band's own kinds.
    # B07.05: an act whose ARMED route was not taken (`armed_by:` set, its fixture `off`) was never drawn, and reads its
    # band-keyed `emits:` at `UNROUTED_BAND` -- the band an undrawn act reads, as `forge_quality_at` does -- with
    # `Event.degree` still `None` (`reconstruct` emits `finding.made` as before B07, so the arm-off control holds and the
    # revert is the one fixture value). Any other band-keyed row folded with no degree still raises (`H-115`).
    _undrawn = _degree is None and row.emits_by_degree and armed_route_off(a.verb, w.fixtures)
    _declared = row.emits_at(UNROUTED_BAND if _undrawn else _degree)
    # B10.24: `scruple.overridden` is the ACT's, not an effect's earning: it leaves the `earned` intersection and is emitted below, graded by no band.
    _gives_way = SCRUPLE_OVERRIDDEN in _declared and _scruple_overridden(w, a)
    _declared = tuple(k for k in _declared if k != SCRUPLE_OVERRIDDEN)
    # B27.29: `impeachment.failed` is the ACT's, as `scruple.overridden` is: no write earns it (the case file's receipt earns the band's own kind), so it leaves the `earned` intersection and is kept below only where
    # `_impeachment_failed` says the answering speech set out to impeach.
    _impeached = IMPEACHMENT_FAILED in _declared and _impeachment_failed(w, a)
    _declared = tuple(k for k in _declared if k != IMPEACHMENT_FAILED)
    kinds = tuple(k for k in _declared if k in earned) if earned else _declared
    # v19 DECLINE: one row, two answers -- an order withheld, or an offer of terms turned down
    kinds = tuple(k for k in kinds if k != (COMPLIANCE_WITHHELD if declines_offer(w, a) else TERMS_DECLINED))
    # v9 IN-18 `G6` (`H-197`): `confidence.broken` IS EARNED BY THE ACT, NOT BY THE BAND -- declared on
    # `tell`'s told bands, emitted only when the act breaks a circle (`_confidence_broken`).
    # Outcome-specific earning in the generic fold is the FORCED choice: the data-driven alternative is a
    # conditional-emission column, and `04 §A.3` says of one more column "A seventh column has no such
    # argument available"; `tell` writes nothing, so no effect runs to earn the kind through `earned`.
    # The fold's own kinds are the declared column `rosters.yaml: fold_kinds` (`act.ineligible`, `act.refused`).
    if WRONG_TOLD in kinds and a.actor in w.persons and a.payload.get("said") is not None and (given := gives_away(w.persons[a.actor], a.payload.get("to"), a.payload["said"])):
        a.payload[GAVE_AWAY_KEY] = given
    kinds = tuple(k for k in kinds if k != CONFIDENCE_BROKEN or _confidence_broken(w, a, row))
    kinds = tuple(k for k in kinds if k != WRONG_TOLD or _wrong_told(w, a))
    _caller = _lie_called_by(w, a) if LIE_CALLED in kinds else None
    kinds = tuple(k for k in kinds if k != LIE_CALLED or _caller is not None)
    _against = (warns(w.persons[a.actor], a.payload.get("said"), a.payload.get("to")) or (None, None))[1] if WARNING_GIVEN in kinds else None      # ED-IN-0634: a warning against nobody known crosses nobody
    if CONFIDENCE_BROKEN in kinds and (a.payload.get(GAVE_AWAY_KEY) or {}).get("confidence") == _against:      # told them in confidence by whoever it is against: the breach of it is the wrong
        _against = None
    kinds = tuple(k for k in kinds if k != WARNING_GIVEN or _against is not None)
    kinds = tuple(k for k in kinds if k != WRONG_TOLD or _against is None or a.payload[GAVE_AWAY_KEY]["wrong"] != _against)      # one deed, held once: to warn of their plot is to tell of it
    kinds = (*kinds, IMPEACHMENT_FAILED) if _impeached else kinds
    kinds = tuple(k for k in kinds if k != PROPOSITION_BELIEVED or _heard(w, a))
    kinds = tuple(k for k in kinds if k != CONDEMNED_KIND or (a.payload or {}).get(CONDEMNS_KEY) is not None)      # ED-FA-0144: only a judgment on a deed is one
    kinds = tuple(k for k in kinds if k != CLEARED_KIND or (a.payload or {}).get(CLEARS_KEY) is not None)
    if _lost:                                  # B28.04: a lost draw that wrote is reported as a lost draw, whatever the flat `emits:` earned
        kinds = row.refusal_for(DRAW_CLAUSE)
    # Causes: the act and its occasion, both stamped by `_act_events` (IN-50).
    # ⚠ CP-T03-00 (`-08` AM-C-01), FOLD-WIDE: EACH KIND'S EVENT CARRIES ONLY THE CHANGES OF THE SUBJECTS
    # THAT EARNED IT -- a receipt whose subject named kinds rides only those kinds' Events; one whose
    # subject named none (`earns=None`, every kind) rides all of them, as do the act's own `changes`.
    # Every Event of one fold carrying EVERY receipt would make WITNESS's `both`/`per_change` deposit
    # mint each kind about every changed subject: a felled actor beside a wounded subject would have
    # put `(subject, person.died, True)` -- about a living man -- in every ledger, and IN-58's pairing
    # would have named the actor his killer (the ID-9 class). `world.py`'s MATTER emission already
    # carries per kind (CP-T02-01's `extra` loop); this is the same rule on the act's path. Where no
    # subject names a kind every Event carries every receipt.
    # CP-T03-02: AND EACH KIND'S EVENT CARRIES, AFTER THE PRECONDITION'S READS, THE `observed` OF THE RECEIPTS
    # RIDING IT (`Subject.observed`: a wounded party's `(pid, "body", v)` on `body.changed`), and every success
    # Event carries the fight's `ending` -- `()` and `()` on every act that is not `fight`/`accept` at Felled/Wounded
    # or `capture` at a band where an edge is opened (its Untouched band included), so those Events are
    # byte-identical to before. [ASSUMPTION; medium; Jordan to correct; revert: the field and
    # the Observation]
    _obs_of = carried.get("observed", {})
    _ending = carried.get("ending", ())
    _causes = carried.get("causes", ())            # B27.34: an effect's own occasioning Events
    out = []
    for k in kinds:
        riding = [r for r in changed if not earners.get(id(r)) or k in earners[id(r)]]
        extra = tuple(o for r in riding for o in _obs_of.get(id(r), ()))
        if k == LIE_CALLED:
            word = a.payload["said"]
            extra = (*extra, Observation(a.actor, LIED_OF, ERRAND_SEP.join((_caller, word.predicate, getattr(word.pairing, "who", None) or word.subject, counterparty_of(a.verb, a.payload)))))
        elif k == WARNING_GIVEN:
            extra = (*extra, Observation(a.actor, WARNED_AGAINST, _against))
        for e in ev((k,), list(a.changes) + riding):
            if extra or _ending:
                e = replace(e, observed=tuple(e.observed) + extra, ending=_ending)
            if _causes:
                e = replace(e, causes=list(dict.fromkeys([*e.causes, *_causes])))
            if k == CONDEMNED_KIND:          # ED-FA-0144: a judgment says which deed it is on
                e = replace(e, observed=(*e.observed, Observation(subject_of(a), CONDEMNS_KEY, a.payload[CONDEMNS_KEY])))
            if k == CLEARED_KIND:            # and its taking back, which, and who first told a story that was not so
                liar = a.payload.get(LIE_AGAINST_KEY)
                whose, kind = a.payload[CLEARS_KEY].split(ERRAND_SEP)[:2]
                e = replace(e, observed=(*e.observed, Observation(subject_of(a), CLEARS_KEY, a.payload[CLEARS_KEY]), *((Observation(a.actor, LIE_CALLED, liar), Observation(liar, LIED_OF, ERRAND_SEP.join((a.actor, kind, whose, a.actor)))) if liar else ())))
            out.append(e)
    # IN-08 H3: THE SCAR, AFTER THE ACT'S EVENTS ARE FORMED, BY THE OUTCOME. `changed` is the
    # gate's own receipts for this act's writes, so it is empty on every path that is not a deed:
    # each refusal above returned early, and a band that declares no writes (`tell`'s `Failure`,
    # `fight`'s `Untouched`, `march`'s `Declared`) moved nothing. The scar is earned by an outcome
    # that MOVED, as a success kind is (G4's `earned`), and never by a band's name. A STAGED write
    # (`work`, `restore`) counts as moved at fold time; if the accumulator's clamp later replaces
    # the success Event (`_refuse_after_the_fact`), the scar already written stands -- a candidate
    # reading, rare in computed play, not a Jordan question.
    if changed:
        _scar_witnesses(w, token, a, out, self._scar_tally)
    if not _lost:
        _learns_by_doing(w, token, a, _degree)
    if _gives_way:
        out.extend(_act_events(self, w, a, (SCRUPLE_OVERRIDDEN,), None, None, verdict.observed, formed_by=formed))
    return _refuses_the_lord(self, w, a, _answers_a_plea(self, w, a, out, changed, _degree, _lost, formed), _degree, formed)


def _answers_a_plea(self, w: "World", a: Act, out: list, changed: list, degree, lost: bool, formed) -> list:
    """v19 PLEA: AN ANSWER TO A PETITION IS OBSERVED ON ITS OWN EVENT, `(petition, "plea", ask id or "refused")`, the one reading of what a lord answered (`world_q.pleas_answered`). A written no is the
    refusing answer's own `terms.declined`; a grant is the named act (`payload`'s `plea` and `ask`) by the man addressed, unless it was tried and lost and wrote nothing, and is a `plea.granted` beside it."""
    d = a.payload if isinstance(a.payload, dict) else {}
    if d.get(UNLESS_KEY) in PROMISES and declines_offer(w, a):      # ED-FA-0144: a no that says what would make it a yes is told to whoever made the offer
        out = [replace(e, observed=tuple(e.observed) + (Observation(d.get("subject"), UNLESS_KEY, d[UNLESS_KEY]),)) if e.kind == TERMS_DECLINED else e for e in out]
    rid = d.get("plea")
    rec = w.records.get(rid) if isinstance(rid, str) else None
    if rec is None or rec.kind != PETITION_RECORD_KIND or not addressed_to(rec.subject_matter, a.actor):
        return out
    if declines_offer(w, a):
        if pleas_answered(w).get(rid) and not grant_failed(w, rid):      # something of it is already granted: a later no takes nothing back
            return out
        said = (Observation(rid, PLEA_PREDICATE, REFUSED_PLEA),) + ((Observation(rid, PLEA_WHY, NOTHING_TO_GIVE),) if d.get(NOTHING_TO_GIVE) else ())
        return [replace(e, observed=tuple(e.observed) + said) if e.kind == TERMS_DECLINED else e for e in out]
    if a.verb == "petition":      # v19 PLEA: sent up to somebody above: an answer observed on the new paper's own filing
        return [replace(e, observed=tuple(e.observed) + (Observation(rid, PLEA_PREDICATE, PASSED_PLEA),)) if e.kind == PETITION_FILED else e for e in out]
    ask, peace = d.get("ask"), a.verb == "covenant"

    def opens(r: str) -> bool:      # a peace grants only when it goes to whoever cuts that town's road
        town = plea_town(w, r)
        return town is not None and (d.get("to"), d.get("subject")) in road_enemies(w, town)

    if ask is None or REFUSED_PLEA in pleas_answered(w).get(rid, ()) and not _may_yet_grant(w, rid) or lost or (a.verb == "march" and degree not in (WON, UNOPPOSED)) or (not changed and degree == _FAILURE) or (peace and not opens(rid)):     # a march grants when the field is taken: not declared, drawn, invested or lost
        return out
    also = [o for o in pleas_held(w, w.persons[a.actor]) if o != rid and ask in (w.records[o].subject_matter.get("asks") or ()) and opens(o)] if peace and d.get(FORM_KEY) in PEACE_FORMS else []      # ONE OFFER OF PEACE ANSWERS EVERY PLEA THAT ASKS FOR THAT ROAD (29 December)
    seen = tuple(Observation(r, PLEA_PREDICATE, d["ask"]) for r in (rid, *also))
    return out + _act_events(self, w, a, (PLEA_GRANTED,), [], degree, seen, formed_by=formed)      # no changes: the news is of the paper, not of whatever the granting act moved


def _refuses_the_lord(self, w: "World", a: Act, out: list, degree, formed) -> list:
    """v19 RISING: A TOWN'S OWN REFUSAL (`evade / defy` naming its petition under `rise`) is a `town.refused` beside it, observing the town -- what `world_q.risen` reads."""
    d = a.payload if isinstance(a.payload, dict) else {}
    town = grievance_unmet(w, a.actor, d.get("rise")) if isinstance(d.get("rise"), str) else None
    if town is None:
        return out
    return out + _act_events(self, w, a, (TOWN_REFUSED,), [], degree, (Observation(town, ROSE_PREDICATE, d["rise"]),), formed_by=formed)


def _heard(w: "World", a: Act) -> bool:
    """S-R04.c3.03 (H-954 (1): 25 of 53 realm utterances, seeds 0-1, two seasons, had nobody co-located) -- WAS THE WORD SAID BEFORE ANYONE? True where another person stands where the speaker does
    (`world_q.place_of`), the room that could take it. `proposition.believed` is kept only then; the Proposition is minted either way (`proposition.uttered` stays), but a room of nobody believed nothing and
    the told deposit it triggers (`rosters.yaml: told_on_kinds`) has no one to land on. [ASSUMPTION; medium; Jordan to correct; revert: return True]"""
    homes = home_of(w)                                   # one reading of the tenures, not one per person
    here = place_of(w, a.actor, homes)
    return here is not None and any(p != a.actor and place_of(w, p, homes) == here for p in w.persons)


def _impeachment_failed(w: "World", a: Act) -> bool:
    """B27.29 (H-672; B24.44 step 3): IS THIS ACT AN ANSWER THAT SET OUT TO IMPEACH? True where it answers a filed stage (`filings`' `answers`, admitted before the draw) by a cite that is a held finding the answered
    Record is forged (`person_q.impeaches`: the mark `filings` reads `impeached`). The kind is declared on `speak`'s Failure band only, so it is emitted where the answering speech FELL; a plain speech, or an
    answer that impeaches nothing, emits none. Read off the one reader the host and the effect read, so what was admitted is what is judged."""
    f = filings(w, a)
    return f.refused is None and any(impeached for _idx, impeached in f.answers)


def _scruple_overridden(w: "World", a: Act) -> bool:
    """B10.24: DID THE ACTOR CROSS A LINE OF THEIR OWN (`Person.lines`)? True where the Scene the act was released in (`w.acts.scene_of`)
    keeps, in its `forgone`, the act's own `(verb, subject)` at a positive margin -- a candidate one of their lines
    marked (`choose.strike_scruples`) that they did all the same. `Scene.forgone` is the chooser's record, read here and nowhere else; an
    act with no Scene (a hand-built one) or a Scene that struck nothing is False. The Event is `confidence.broken`'s shape, EARNED BY
    THE ACT, NOT BY THE BAND, and for the same forced choice: the verb row declares the kind and the fold keeps it only on this."""
    sc = w.acts.scene_of(a.id)
    if sc is None:
        return False
    subject = subject_of(a)
    return any(v == a.verb and s == subject and m > 0.0 for v, s, m in sc.forgone)


def _writes_to(w: "World", a: Act) -> Optional[str]:
    """LETTERS: whom the written telling `a` is sent to, or `None`: what is said, and a prisoner's, who speaks to whoever comes and sends no letter."""
    if a.form not in LETTERS or a.verb not in WRITTEN_TELLINGS or a.actor in w.persons and in_custody(w.persons[a.actor].tenures):
        return None
    return a.sent_to


def _lie_called_by(w: "World", a: Act) -> Optional[str]:
    """LIES: WHO CALLS THE TELLER A LIAR, BEFORE EVERYBODY THERE, or `None`. Whoever it is said to, then each other person where it is said, in turn: one who firmly believes otherwise
    (`person_q.believes_otherwise`, each of their own ledger) and who takes the teller for a liar and not for mistaken (`sigma.reads_as_lying`), which they may do wrongly: an honest teller is
    sometimes called one, so an accusation is never proof."""
    pay = a.payload if isinstance(a.payload, dict) else {}
    said, hearer = pay.get("said"), counterparty_of(a.verb, pay)
    if said is None or hearer not in w.persons or a.form in LETTERS:      # a letter is read where its writer is not: nobody calls it out to them
        return None
    if str(said.predicate).startswith(CAPABILITY_CLAIM) and said.subject != a.actor:      # how good somebody else is at a thing is an opinion: one may think otherwise, and nobody lies by it
        return None
    hand, lying = getattr(said.pairing, "who", None), a.verb in LIE_VERBS
    there = dict.fromkeys((hearer, *sorted(world_q.presence(w, a.at or world_q.place_of(w, hearer)))))      # where it is said: a visit's place, else where the hearer is
    return next((x for x in there if x != a.actor and believes_otherwise(w.persons[x], said, hand, w.fixtures, w.tick) and reads_as_lying(w, x, a, lying)), None)


def _wrong_told(w: "World", a: Act) -> bool:
    """FIELDWORK: DID THIS ACT ANSWER A QUESTION BY SAYING WHOSE WRONG SOMETHING WAS, somebody else's than the teller's? Gossip nobody asked for is not held against anyone here [ASSUMPTION; Jordan to correct]; a confidence
    passed on is, asked or unasked (`_confidence_broken`)."""
    asked = w.acts.get(a.prompt) if a.prompt is not None else None
    return asked is not None and asked.verb == KIND_VERB[ASKED_KIND] and asked.actor == a.payload.get("to") and a.payload.get(GAVE_AWAY_KEY, {}).get("wrong") not in (None, a.actor)


def _confidence_broken(w: "World", a: Act, row: "VerbRow") -> bool:
    """`G6`: DOES THIS ACT TELL A CONFIDED CLAIM TO SOMEBODY OUTSIDE ITS CIRCLE?

    The act carries what it says (`payload["said"]`, fixed at CHOOSE by `said_of`) and its row names
    who it is said to (`counterparty:`, read on the payload). The circle is on the actor's own copy of
    the said claim, `Claim.visibility` -- a tuple when the claim reached the actor through a telling
    made in confidence (`loop/witness.py::_circle_of`), `"own"` otherwise. The copy is the claim in
    the actor's ledger with the said `(subject, predicate, value, chain)`, the four fields `said_of`
    copies out of it. True when such a copy holds a circle the addressee is not in.

    ⚠ THE ACTOR'S OWN LEDGER AND NO OTHER. `04 §B.2:250` says: *"The carve-out is exact and it is not
    a widening: the fold may ask the ACTOR'S OWN ledger, through the `PersonInterior` snapshot the act
    carries, and no other."* `04 §B.9:423` types the act `Act := ( id, actor, via?, verb, refs,
    payload, terms?, scene )`, which has no slot for a snapshot, and `Act` here has none either: a
    `PersonInterior` now exists (`state/carriers.py`) but `loop/deliberate.py` builds it for `decision/`
    at CHOOSE and no act carries it to RESOLVE, so the spec is still AMBIGUOUS between the two sections. PICKED: the live read of the
    ACTOR'S OWN ledger, `w.persons[a.actor].ledger`, the precedent `queries/world_q.py`'s `claim.held`
    stem sets for `tell`'s `holds` conjunct (`WorldReader` has no stem for this match), handed bare to
    `queries/person_q.py::confided_outside`, the match's one owner beside `said_of`. REASON: carrying
    the circle on `Said` from CHOOSE would change which copy is found when it is evicted between
    CHOOSE and RESOLVE, which is a behaviour change, so it is not done here. GRADE: CONVENTION -- a
    one-token swap to another person compiles and no scan sees it, so the graded property *"the ledger
    is never read by ANOTHER person"* is not STRUCTURAL by signature (`04 §0` F9). ⚠ READ AT RESOLVE,
    NOT CARRIED FROM CHOOSE: a copy evicted between the two is not found, and the retelling breaks
    nothing [ASSUMPTION; `Said` carries no circle]. ⚠ A retelling INSIDE the circle (back to the confider, or to the other party) breaks
    nothing; the original teller holds their own copy `own` and can never break their own confidence;
    a self-disclosure (§10 decision 3) is an ordinary telling. At the shipped `telling_privacy` 0 no
    claim holds a circle, so this is False for every act."""
    pay = a.payload if isinstance(a.payload, dict) else None
    said = pay.get("said") if pay is not None else None
    hearer = binding_from_act(a).get(row.counterparty)
    p = w.persons.get(a.actor)
    if said is None or hearer is None or p is None:
        return False
    return confided_outside(p.ledger, said, hearer) is not None


def _most_violated(p, verb: str, broken: tuple, violated: tuple) -> str:
    """THE ONE ELEMENT A PERSON HOLDS MOST VIOLATED BY AN ACT OF `verb`, from `broken` (his `broken_by` answer): the largest
    weight x |lean|, ties by name (`scar_season_cap: person`). A pursuit weighs its held weight times `pursuit_lean`; an affiliation
    its intensity as a share of the scale's ceiling (so it sits on the pursuit weight's own [0, 1] range) times `|engagement|`.
    [ASSUMPTION; medium; Jordan to correct: the sources give "largest weight x |lean|" and not the affiliation's weight.]"""
    pursuits = violated[0]

    def size(e: str) -> float:
        if e in pursuits:
            return float(p.pursuits[e]) * abs(pursuit_lean(verb, e))
        return (float(p.conviction[e]) / AFFILIATION_CEILING) * abs(engagement(verb, e))
    return min(broken, key=lambda e: (-size(e), e))


def _most_upheld(p, verb: str, healable: tuple) -> str:
    """THE ONE PURSUIT AN ACT OF `verb` HONOURS MOST AMONG `healable`: the largest weight x `pursuit_lean`, ties by name (`_most_violated`'s
    rule on the other side), so a vindication takes its one count from the pursuit he lives for most that the act serves."""
    return min(healable, key=lambda e: (-(float(p.pursuits[e]) * pursuit_lean(verb, e)), e))


def _learns_by_doing(w: "World", token: Token, a: Act, degree) -> None:
    """A RANK COMES OF THE WORK (ED-FA-0158): an act that was practice in a skill for somebody (`world_q.practised`) raises their rank in it by one, where the good results `practice` credits them in that
    skill (the closed year's) and this one are as many as the rank being reached (`Fixtures rise_by_use` for each), or, where lessons would serve, as the first rank
    past them (to learn alone is slow), and nothing has raised them within the year (`rose_lately`).
    Whoever was argued with and gave no ground gets better at answering where they know something of it, and never their first step: not to be moved is no lesson in it (ED-FA-0180).
    Written by the act, through the gate, and told to nobody, as a scar is."""
    each = w.fixtures.get("rise_by_use")
    for who, key in world_q.practised(a, degree) if each else ():
        p = w.persons.get(who)
        if p is None or p.is_cohort:
            continue
        reached = ((p.capability or {}).get(key) or 0) + 1
        if reached == 1 and who != a.actor:
            continue
        if len(world_q.practice_index(w).get((p.id, key), ())) + 1 < max(reached, w.fixtures.get("lesson_ceiling") + 1) * each or rose_lately(w, p.id):
            continue
        raised = raised_capability(p, key)
        if raised is None:
            continue

        def perform(p=p, raised=raised) -> None:
            p.capability = raised
        got = w.write("capability", token, None, record_kind="Person", fieldname="capability", driver="Act", actor=a.actor, via=a.via,
                      change=Change((Subject.entity("persons", p.id, fields=("capability",), earns=GROWN_KINDS),), perform))
        kind, = GROWN_KINDS
        ev = Event(id=H(w.world_seed, w.tick, p.id, f"{kind}:use:{a.id}"), kind=kind, changes=[r for _s, r in got], causes=[a.id], emitted_at=w.tick)
        w.log.append(ev)
        TRACE.event(ev.id, ev.kind, ev.causes)


def _scar_witnesses(w: "World", token: Token, a: Act, events: list, tally: set) -> None:
    """IN-08 H3 -- `(Person, scar)` as `{pursuit: count}`: ONE COUNT PER OBSERVER PER VIOLATED
    PURSUIT, written AT RESOLVE BY THE ACT (`ED-IN-0261`'s scar model).

    ⚠ WHY HERE AND NOT AT WITNESS. L4 constrains WHO writes a `social: true` row -- only an act --
    and S9.3 forbids WITNESS to touch a belief (`state/world.py`'s `MATRIX_REFUSAL_LAW` refuses
    `(Person, scar)` at WITNESS). So the ACT writes it, here, through the gate, with the driver's
    ACTS token. WHO saw it is not private to WITNESS: `epistemic.observers_for` is the one owner of
    perception and is called here exactly as WITNESS calls it (`fan_out_mode`, everyone alive), so
    the scar follows the same channels the deposit does.

    ⚠ DECLARED DIVERGENCE (`ED-IN-0261`): RESOLVE's call can differ from WITNESS's on `co_located`,
    since a later act can move someone. The presence cache is a barrier cache, so it is DISCARDED
    before the call wherever a tie has been added, removed or edited since (`World.discard_caches`) -- the
    scar reflects who stood there when THIS act happened, not when the first act of the lap was folded.

    ⚠ THE VIOLATION PREDICATE IS A CANDIDATE READING, NOT A RULING: `person_q.elements_violated_by`
    (a sign test of the pursuit's projection against the verb's alignment, asked once per act and
    intersected with each person's holdings by `person_q.broken_by`). WHETHER THE ACTOR
    COUNTS is `scar_excludes_actor`, a swept `Fixtures` arm. B09.11: the write is recorded by one
    `scar.taken` Event, appended to the log and kept out of the list `resolve` returns (see the
    call below), so the receipts are in an Event and WITNESS deposits nothing about them; putting
    them on the act's own Event would deposit claims about every scarred observer. Its readers are
    listed once, on the field (`state/carriers.py`, `Person.scar`).

    IN-08 H11 -- THE SAME MECHANISM OVER THE AFFILIATION TABLE (J-5's C4). An element is a pursuit
    OR a held religious affiliation: the affiliation half of `person_q.elements_violated_by` (the
    verb's cell for that affiliation in `rosters.yaml: tables.affiliation_engagement` is negative)
    is asked beside the pursuit half, and the two answers are one list of elements written by this one write --
    same observers, same actor arm, same `changed` gate, same token. The two rosters cannot share a
    name (`data/affiliations.py::_load_engagement` refuses it), so a count is never merged across
    them. Its reader is the crisis at threshold 3 (H13, `_conviction_crisis` below, called after
    this write); H9's reader counts held pursuits only.

    B10.06 -- THE SEASON CAP (`Fixtures.scar_season_cap`, `H-465`; `None` the control, uncapped). `tally` is the driver's per-tick
    scratch (`SeasonDriver._scar_tally`, cleared where `w.draw` is, at the start of each `season()`): the (observer, element) pairs
    (`element`) or observers (`person`) already counted this season. Before the write, every pair in it is dropped, and at `person`
    each observer keeps the one element he holds most violated (`_most_violated`). It is a local of the driver's step, not world
    state; the count written is still `(Person, scar)`.

    B10.07 -- THE STOCK'S TWO ENDS (`02_CHAR_scar_is_a_wound`). Four fixtures, each at its control a no-op: `scar_hold` (`H-466`, `any`) and
    `scar_primary_mass` (`H-469`) say whose elements count (`primary`: his primary pursuits and the affiliations he stands for), `scar_lean_floor`
    (`H-467`, `0.0`) how far an act must lean against a pursuit to violate it, and `scar_vindication` (`H-468`, `off`): under `on`, an observer
    holding a count on a primary pursuit the act honours (lean above `+floor`) loses ONE of it, from the pursuit the act serves most (`_most_upheld`),
    never below 0 (a key at 0 is dropped), at most once per person per season (the tally's `(HEALED, pid, None)`, spent only by a count that fell)
    and BEFORE the act's own violations, in a write of its own that earns `scar.healed`. A pursuit is never both honoured and violated by one act.
    The vindication reads pursuits only: the affiliation table has a sign and no lean."""
    if not events:
        return
    # Which elements this verb violates is a property of the verb alone, asked once per act; whose
    # holdings it breaks is person-side and known before anyone is asked whether they saw it. When
    # it is nobody (a verb with no celled axis and no affiliation cell, or no one holding an element
    # it leans against) the presence index is not rebuilt for nothing.
    hold, mass = w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass")
    floor, vindicating = w.fixtures.get("scar_lean_floor"), w.fixtures.get("scar_vindication")
    require_member(vindicating, SCAR_VINDICATIONS, f"scar vindication {vindicating!r} is not in the roster", "H-468",
                   law="§G -- declare it, default it, sweep it; an unknown arm silently reading off would make the sweep report the control twice")
    require_member(hold, SCAR_HOLDS, f"scar hold {hold!r} is not in the roster", "H-466",
                   law="§G -- declare it, default it, sweep it; an unknown arm silently reading `any` would make the sweep report the control twice")
    leaning = leans_as(a.verb, a.payload)
    violated = elements_violated_by(leaning, floor)
    upheld = _pursuits_upheld_by(leaning, floor) if vindicating == "on" else frozenset()
    if not any(violated) and not upheld:
        return
    everyone = list(w.persons)
    reading = w.fixtures.get("held_reading")
    broken_of = {pid: broken_by(w.persons[pid], violated, hold, mass, reading) for pid in everyone}
    # A person can be vindicated only on a primary pursuit the act honours that he already holds a count on.
    healable_of = {pid: tuple(e for e in upheld_by(w.persons[pid], upheld, hold, mass) if w.persons[pid].scar.get(e, 0) > 0)
                   for pid in everyone if any(n > 0 for n in w.persons[pid].scar.values())} if upheld else {}
    if not any(broken_of.values()) and not any(healable_of.values()):
        return
    mode = w.fixtures.get("fan_out_mode")
    exclude_actor = bool(w.fixtures.get("scar_excludes_actor"))
    w.discard_caches(unless_ties_stand=True)
    # Only a person with something broken (or something to heal) can be scarred, so only they are asked whether they saw
    # it: `observers_for` judges each person alone and answers in the order it is given, so the
    # filtered list yields the same persons, in `everyone`'s order, as WITNESS's call would.
    candidates = [pid for pid in everyone
                  if (broken_of[pid] or healable_of.get(pid)) and not (exclude_actor and pid == a.actor)]
    # A WATCH TAKEN TODAY DOES NOT SCAR HERE (R04.c7): `_ch_surveil`'s `_watches` reads `w.log`, which gets this day's events only after the day is folded (`loop/driver.py`), so a watch is read here from its second day to its last.
    seen = {pid for e in events for pid, _ch in observers_for(w, e, mode, candidates)}
    hits = [(pid, broken_of[pid]) for pid in candidates if pid in seen and broken_of[pid]]
    healed = {pid: _most_upheld(w.persons[pid], a.verb, healable_of[pid]) for pid in candidates
              if pid in seen and healable_of.get(pid) and (HEALED, pid, None) not in tally}
    if not hits and not healed:
        return
    cap = w.fixtures.get("scar_season_cap")
    spent: set = set()
    if cap is not None:
        require_member(cap, SCAR_SEASON_CAPS, f"scar season cap {cap!r} is not in the roster", "H-465",
                       law="§G -- declare it, default it, sweep it; an unknown arm silently reading uncapped "
                           "would make the sweep report the control twice")
        kept = []
        for pid, broken in hits:
            if cap == "person":
                if (pid,) in tally:
                    continue
                broken = (_most_violated(w.persons[pid], a.verb, broken, violated),)
                spent.add((pid,))
            else:
                broken = tuple(e for e in broken if (pid, e) not in tally)
                if not broken:
                    continue
                spent.update((pid, e) for e in broken)
            kept.append((pid, broken))
        hits = kept
        if not hits and not healed:
            return

    if healed:
        def mend() -> None:
            for pid, e in healed.items():
                counts = dict(w.persons[pid].scar)
                if counts[e] > 1:
                    counts[e] -= 1
                else:
                    del counts[e]                    # never below 0, and a spent count leaves no key behind
                w.persons[pid].scar = counts

        mended = w.write("scar", token, None, record_kind="Person", fieldname="scar", driver="Act",
                         actor=a.actor, via=a.via,
                         change=Change(tuple(Subject.entity("persons", pid, fields=("scar",), earns=SCAR_HEALED) for pid in healed), mend))
        tally.update((HEALED, pid, None) for pid in healed)
        mev = Event(id=H(w.world_seed, w.tick, a.actor, f"{SCAR_HEALED}:{a.id}"), kind=SCAR_HEALED,
                    changes=[r for _s, r in mended], causes=[a.id], emitted_at=w.tick)
        w.log.append(mev)
        TRACE.event(mev.id, mev.kind, mev.causes)
    if not hits:
        return

    def perform() -> None:
        for pid, broken in hits:
            p = w.persons[pid]
            counts = dict(p.scar)
            for e in broken:
                counts[e] = counts.get(e, 0) + 1
            # SORTED ON WRITE: the dict's iteration order is what a reader sees; the content hash
            # does not read it (GO-07 folds a mapping sorted by its encoded keys).
            p.scar = {k: counts[k] for k in sorted(counts)}

    got = w.write("scar", token, None, record_kind="Person", fieldname="scar", driver="Act",
                  actor=a.actor, via=a.via,
                  change=Change(tuple(Subject.entity("persons", pid, fields=("scar",), earns=SCAR_TAKEN)
                                      for pid, _b in hits), perform))
    tally |= spent
    # B09.11: THE SCAR IS RECORDED, ONE `scar.taken` EVENT PER WRITE, CARRYING EXACTLY THE RECEIPTS THE
    # GATE MINTED (one per scarred person, who is named by no other field: `Event` has no actor, target
    # or subject). It is appended to the LOG HERE and is NOT in the list `resolve` returns, so WITNESS
    # (which reads that list, as `claim.deposited` relies on) fans it to nobody: the deposit count per
    # season is the observer (`test_g4_no_op_receipt.py::test_scar_taken_event_deposits_no_claim`).
    # BUILT HERE, NOT BY `World.write`'s `emits=`: that path puts ONE fresh receipt on the write's own
    # kind's Event and the per-subject receipts only on a kind OTHER than `emits` (`extra`), so a write
    # whose every subject earns the row's one declared kind would leave its per-person receipts in no
    # Event -- which is the defect this closes. The kind is the row's declared one (`write_matrix.yaml`).
    # THE ID IS MINTED AS THE FOLD MINTS ITS OWN (`H(seed, tick, actor, "{kind}:{act}")`): one such Event
    # per act, so no draw ordinal is needed, and `actor_of` (which reads `causes`) agrees with the actor
    # the id was minted from (`test_g1b_attribution.py` re-derives it).
    ev = Event(id=H(w.world_seed, w.tick, a.actor, f"{SCAR_TAKEN}:{a.id}"), kind=SCAR_TAKEN,
               changes=[r for _s, r in got], causes=[a.id], emitted_at=w.tick)
    w.log.append(ev)
    TRACE.event(ev.id, ev.kind, ev.causes)
    _conviction_crisis(w, token, a, dict(hits), events)


def _conviction_crisis(w: "World", token: Token, a: Act, broken_of: dict, events: list) -> None:
    """IN-08 `12e` H13 -- THE CRISIS AT SCAR THRESHOLD 3 (G-Q6), the first writer of `(Person,
    conviction)`. Called only by `_scar_witnesses`, after its write, with the persons that write
    just counted: a crisis is reached only by a scar count moving, and a scar count moves only by an
    act's outcome that moved state (`_fold`'s `changed` gate). So the conviction write inherits every
    bound the scar has -- never from a refused act or a band that wrote nothing (`tell`'s `Failure`),
    and at RESOLVE (or ENCOUNTER, where `march` folds) with the driver's ACTS token; WITNESS's token
    is refused at the row (S9.3, `state/world.py`'s `MATRIX_REFUSAL_LAW`).

    WHAT THE CRISIS DOES is `queries/person_q.py::conviction_after_crisis`; this function only asks it of each scarred person
    and writes the answers, once, through the gate. A person whose vector it leaves as it was is not
    named, so the gate's no-op refusal (F9) cannot fire on a crisis that changed nothing.

    `broken_of` maps each scarred person, in the scar write's order, to the elements this act just
    scarred them on, and the crisis is asked only among those (`conviction_after_crisis(p,
    among=...)`): a person already at the threshold on one affiliation and scarred on a pursuit
    alone has no affiliation count that moved, so no crisis.

    B10.15 -- THE TWO ARMS OF `Fixtures.crisis_arm` (`H-472`; `rosters.yaml: crisis_arms`).
      * `rule` (SHIPPED, the control): TODAY'S FUNCTION. `band=None`, nothing drawn, one write of `conviction`, NOTHING EMITTED (on the scar's precedent: an Event
        here, in the list WITNESS reads, would deposit claims about every observer).
      * `drawn` (B98's flip; `_drawn_crisis`): each person in crisis rolls ONE draw keyed `H(seed, tick, person, "crisis:" + act.id)` (A-30), is graded on the one
        ladder, and has that band's row of `tables.crisis_bands` applied by the reader. The write is ONE `w.write` of `conviction` that also resets the count on the
        creed in crisis (the reader's `scar_delta`), and it is TOLD: one `conviction.moved` Event per person in crisis, not per scarred observer, appended to
        `events` (the list `resolve` returns) so WITNESS's ordinary co-located fan carries it to the person and those in the room. At `drawn` with
        `crisis_obstacle` None this raises, naming the fixture."""
    arm = w.fixtures.get("crisis_arm")
    require_member(arm, CRISIS_ARMS, f"crisis arm {arm!r} is not in the roster", "H-472",
                   law="§G -- declare it, default it, sweep it; an unknown arm silently reading `rule` would make the sweep report the control twice")
    if arm == CRISIS_DRAWN:
        _drawn_crisis(w, token, a, broken_of, events)
        return
    moved = []
    for pid, broken in broken_of.items():
        p = w.persons[pid]
        if not p.conviction:         # no affiliation held, so none can be in crisis
            continue
        after, _scar_delta = conviction_after_crisis(p, among=frozenset(broken), reading=w.fixtures.get("held_reading"))   # B10.14: `band=None`, so `_scar_delta` is `{}` and unread
        if after != p.conviction:
            moved.append((pid, after))
    if not moved:
        return

    def perform() -> None:
        for pid, after in moved:
            w.persons[pid].conviction = after

    w.write("conviction", token, None, record_kind="Person", fieldname="conviction",
            driver="Act", actor=a.actor, via=a.via,
            change=Change(tuple(Subject.entity("persons", pid, fields=("conviction",))
                                for pid, _a in moved), perform))


# B10.15: THE DRAWN CRISIS. The arm the body branches on, the kind it tells, and the one composition role that rolls (`effects_combat.MARK_ROLE`: `(pool, net_sigma, rng, ob)
# -> (degree, net)`, the module owning `roll_net + net_boost`; the host rolls nothing, as `test_season_shape.py`'s producer scan holds).
CRISIS_DRAWN = "drawn"                    # [canonical: engine/season/rosters.yaml §crisis_arms]
_CRISIS_ROLL = MARK_ROLE                  # [canonical: references/module_contracts.yaml §composition_roles combat.resolve]
_CRISIS_SITE = require_use_site("crisis")  # the `capability_use_sites` site whose `edge` row `_crisis_net_sigma` reads


def _crisis_net_sigma(w: "World", p: Any) -> float:
    """THE READER OF `capability_use_sites: crisis` (B10.15, A-7): the net sigma the person in crisis rolls with -- `seam/wrappers/edge.py::site_net_sigma` at the crisis site
    (his Spirit, `per: mid`; the one reader the notice site's map uses for its own)."""
    return site_net_sigma(w, p, _CRISIS_SITE)


def _crisis_obstacle(w: "World", p: Any, x: str) -> float:
    """The obstacle `p`'s creed `x` is held against (B10.15, A-25): the size of the level `Fixtures.crisis_obstacle` names (`difficulty_ob`) plus ONE HOSTILE TERM
    per co-held creed `x` is incompatible with, `opposed_ob(that creed's intensity, opposition_rate)` -- the social roll's own opposition term, the creed held
    against him standing where a person opposite would. [ASSUMPTION; medium; Jordan to correct: the hostile term's size is the opposition rate on the
    opposing creed's intensity (the source names the term and no size); revert: the base alone.]"""
    fx = w.fixtures
    rate = fx.get("opposition_rate")
    stood = stands_for(p, fx.get("held_reading"))
    hostile = sum(opposed_ob(v, rate) for y, v in sorted(p.conviction.items()) if y != x and y in stood and frozenset((x, y)) in _aff.INCOMPATIBLE)
    return fx.get("difficulty_ob")[fx.get("crisis_obstacle")] + hostile


def _crisis_band(w: "World", pid: str, a: Act, x: str) -> str:
    """The band (a label of the one ladder) of `pid`'s one crisis roll over the creed `x` (B10.15; A-5 to A-7, A-30). The pool is the one pool rule on the held
    intensity as the score (`pool_of(intensity, 0, pool_add, pool_floor)`, the social roll's pair); his Spirit enters as levels (`_crisis_net_sigma`); the obstacle is
    `_crisis_obstacle`. The stream is the person's own, keyed `(world_seed, tick, person, "crisis:" + act.id)`: never `World.new_draw`, never the chooser's, and the
    act id in the purpose gives two crises of one person in one tick two keys. Reads `World`, writes nothing."""
    p, fx = w.persons[pid], w.fixtures
    add, floor = pool_pair(fx)
    pool = pool_of(p.conviction[x], 0, add, floor)
    ob = _crisis_obstacle(w, p, x)
    rng = draw_factory(w.world_seed, lambda: w.tick)(pid, f"crisis:{a.id}")
    return DEGREE_LABEL[degree_from_net(composition.require(_CRISIS_ROLL)(pool, _crisis_net_sigma(w, p), rng, ob)[1], ob)]


def _creed_in_crisis(p: Any, among: frozenset, shared: bool, reading: str) -> Optional[str]:
    """The creed `conviction_after_crisis` takes as the one in crisis for `p`, or `None` where none is -- ASKED OF THE READER, never re-derived here (its selector, the
    highest-held or, `shared`, the lowest, lives once). The Overwhelming band resets the count on that creed, so the one key of the `scar_delta` it returns names it."""
    _after, reset = conviction_after_crisis(p, among=among, band=DEGREE_LABEL[Degree.OVERWHELMING], shared=shared, reading=reading)
    return next(iter(reset), None)


def _drawn_crisis(w: "World", token: Token, a: Act, broken_of: dict, events: list) -> None:
    """`_conviction_crisis` at `crisis_arm: drawn` (B10.15; `16_PESSIMIST_CHAR_A` "The resolution, decided" 2 and 4). Each scarred person in crisis rolls once (`_crisis_band`),
    the reader applies his band's row (`conviction_after_crisis(p, among, band, shared)`), and ONE `w.write` of `conviction` moves every such person's vector and resets the
    count on the creed in crisis (the reader's `scar_delta`: its subjects name both fields, as the gate reads them). Then one `conviction.moved` Event per receipt the gate
    minted: `degree` the band, `causes` the act that scarred him, `changes` his receipt (an Event has no subject field, so the receipt is how it names him). It is appended to
    `events` so WITNESS fans it to the room. `shared`: the act's verb is a cell of `affiliation_engagement`'s shared column, which scars every co-held creed alike. A crisis
    needs `crisis_obstacle`, which ships None until B98 sets it: a drawn crisis without it raises, before anything is rolled or written."""
    obstacle = w.fixtures.get("crisis_obstacle")
    if obstacle is None:
        raise ValueError("`Fixtures crisis_arm` is 'drawn' and `Fixtures crisis_obstacle` is None: the obstacle of a crisis of faith has no shipped literal, "
                         "set by B98-dials (D-22); sweep it to a level of `rosters.yaml: difficulty_levels`, or set `crisis_arm` to 'rule'")
    shared = a.verb in (_aff.ENGAGEMENT.get(_aff.SHARED_COLUMN) or {})
    reading = w.fixtures.get("held_reading")
    told = []                                   # (pid, band, vector after, scar_delta)
    for pid, broken in broken_of.items():
        p = w.persons[pid]
        if not p.conviction:                    # no affiliation held, so none can be in crisis
            continue
        among = frozenset(broken)
        x = _creed_in_crisis(p, among, shared, reading)
        if x is None:
            continue
        band = _crisis_band(w, pid, a, x)
        after, delta = conviction_after_crisis(p, among=among, band=band, shared=shared, reading=reading)
        told.append((pid, band, after, delta))
    if not told:
        return

    def perform() -> None:
        for pid, _band, after, delta in told:
            p = w.persons[pid]
            p.conviction = after
            if delta:
                counts = dict(p.scar)
                for e, d in delta.items():
                    counts[e] = counts.get(e, 0) + d
                p.scar = {k: counts[k] for k in sorted(counts) if counts[k] > 0}     # a spent count leaves no key behind, as a mended one does

    got = w.write("conviction", token, None, record_kind="Person", fieldname="conviction",
                  driver="Act", actor=a.actor, via=a.via,
                  change=Change(tuple(Subject.entity("persons", pid, fields=("conviction", "scar")) for pid, _b, _a, _d in told), perform))
    band_of = {pid: band for pid, band, _a, _d in told}
    for subject, receipt in got:
        events.append(Event(id=H(w.world_seed, w.tick, subject.id, f"{CONVICTION_MOVED}:{a.id}"), kind=CONVICTION_MOVED,
                            changes=[receipt], causes=[a.id], emitted_at=w.tick, degree=band_of[subject.id]))


def _seam_clause(refused) -> Optional[str]:
    """B25.27: THE NAME OF A SEAM REFUSAL, for `_refuse_party_gap`'s `clause:<name>` read: the key a proceeding the builder refused carries (`refused[abridged_self]`,
    `sigma.py::_refuse`'s own, the one owner of those names), else the refusal's status (`party_gap`, `refused` for S27.4, `scale_gap`), and `depth_cap` for a contest that
    reached its depth cap (`ContestError`). `None` where the caller names none (a hand-built call), which reads nothing."""
    if refused is None or isinstance(refused, str):
        return refused
    if isinstance(refused, ContestError):
        return "depth_cap"
    why = str(getattr(refused, "why", None) or "")
    if why.startswith("refused[") and "]" in why:
        return why[len("refused["):why.index("]")]
    return str(getattr(refused, "status", "refused")).lower().replace("-", "_")


def _refuse_party_gap(self, w: "World", a: Act, refused=None) -> list:
    """A contested or graded act refused AFTER admission (a party the seam cannot derive, a roll the
    provider refused, or a contest that reached its depth cap): the row's `emits_on_refusal`, `_contest`'s and `_grade`'s one body.

    ⚠ `or (FOLD_REFUSED,)` (`rosters.yaml: fold_kinds`), MATCHING EVERY SIBLING FALLBACK (`_admits`,
    `_fold`, `_refuse_after_the_fact`): a verb with an empty `emits_on_refusal:` (or a hand-built
    Act naming no real verb row at all) would otherwise produce ZERO Events here, a silent drop.

    ⚠ v9 IN-12 step 5 (#453 K-02, the party-gap fold edit): THE PARTY GAP IS THE COUNTERPARTY CLAUSE
    FAILING, so a row that KEYS `COUNTERPARTY_CLAUSE` emits `row.refusal_for(COUNTERPARTY_CLAUSE)` here
    and not its union -- which is what lets a contested keyed row carry two kinds (`arrest`), and the
    loader's contested-row rule narrows to rows that key no counterparty (`data/verbs.py`). Every row
    keying it before this edit (`determine`, `tell`; `issue` keys it too but is not contested, so it never reaches this body) keys ONE kind, equal to its union, so none moves.
    S27.4's refusal (a pool under 1D, `ContestRefused` `REFUSED`) reaches this body too and takes the
    counterparty kind [ASSUMPTION; medium; Jordan to correct; revert: the union, always]."""
    row = VERB_TABLE.get(a.verb)
    if row is None:
        declared = ()
    elif COUNTERPARTY_CLAUSE in row.refusals_by_clause:
        declared = row.refusal_for(COUNTERPARTY_CLAUSE)
    elif row.party_gap_at_write:
        # B07.01 (UNDECIDED (11) (i)): a `task` row has nobody opposite, so no counterparty clause; its refused roll is an
        # act that did not take, its `write` key's kinds (the loader accepts its two refusal kinds on that ground).
        # B21.81: a contested row that names no `counterparty:` (`establish`, `revoke`) is the same case: `VerbRow.party_gap_at_write`,
        # the loader's rule and this branch's one owner.
        declared = row.refusal_for(WRITE_CLAUSE)
    else:
        declared = row.emits_on_refusal
    kinds = _demand_earned(w, a, declared, False) or (FOLD_REFUSED,)
    # B25.27: the seam's refusal names itself (`refused`: the `ContestRefused` or `ContestError` the seam returned), as `_admits`'s refusals do: the clause read, last and world-only.
    clause = _seam_clause(refused)
    produced = _act_events(self, w, a, kinds, observed=(_clause_read(a, clause),) if clause else ())  # `_act_events` owns the id scheme (§8)
    for _e in produced:
        self.act_of[_e.id] = a
    return produced


def _deferred_prize(w: "World", contests: list) -> Optional[dict]:
    """M4's deferral test, ONE OWNER (`04` §C.4: *"if prize.get("step") and prize["step"] != w.step.value"*): the prize's
    manifest row when the act's prize declares a `step:` other than the one running now -- the act is folded at the row's
    `declares:` band, writing nothing, and fought when that step arrives -- else `None` (no prize, or its step is now).
    Read by `_contest` (the fork) and `_sequence_refusal` (B08.02: a deferred prize defers what hangs on it)."""
    prize = manifest.resolve("contest", contests[0]) if contests else None
    if prize is not None and prize.get("step") and prize["step"] != w.step.value:
        return prize
    return None


def _previous_interaction(w: "World", a: Act) -> Optional[Act]:
    """The interaction before `a` in the Scene it was released in (`ActStore.scene_of`, the chooser's order), or `None`:
    `a` leads its Scene, or carries none."""
    sc = w.acts.scene_of(a.id)
    if sc is None:
        return None
    at = next((i for i, x in enumerate(sc.acts) if x is a), None)
    if at is None:
        at = next((i for i, x in enumerate(sc.acts) if x.id == a.id), None)
    return sc.acts[at - 1] if at else None


def _sequence_refusal(self, w: "World", a: Act, *in_hand: list) -> list:
    """B08.02 (`16_PESSIMIST_CORE_a_scene_runs_in_its_own_order.md` edit 3; ruling A-9: *a scene's steps apply in the
    chooser's order and a step may hang on the band of the one before*): THE ONE READER OF `Act.after`, called by both fold
    entries after `_survives` -- `resolve` with the lap's Events so far, `loop/encounter.py` with RESOLVE's and its own.
    `[]`: fold `a` as before. Otherwise the Events of its refusal at `SEQUENCE_CLAUSE`, which the caller emits INSTEAD.

    THE BAND READ is the degree of the latest Event in hand that `self.act_of` maps to the scene's previous interaction AND carries
    one (a `scruple.overridden` Event, appended last, carries none) -- `None` where none does (an uncontested act, a refusal), which
    no `after` names, so a step hung on it is skipped. [ASSUMPTION; medium; Jordan to correct; revert: fold the hanging act when the
    previous interaction reached no band] a previous interaction that reached no band does not condition the one hung on it as
    having succeeded: the step is skipped (`data/rosters.py::UNROUTED_BAND` reads a degree-less executed act as Success for the
    ROUTING of a refusal, a different question).
    The refusal carries no `changes` (A-62: the budget is a Query) and no band; it is in the log and costs its slot, and the
    scene is not still (A-81): the previous interaction's Event is its write.

    A DEFERRED PRIZE DEFERS WHAT HANGS ON IT (`04` §C.4: a prize whose `step:` is later is folded at its declared band,
    writing nothing, and fought when the SAME fold runs again from ENCOUNTER). Before that step the previous interaction
    has reached only `Declared`, a band nobody fought, so `a` is not read against it: it takes its own path, which declares
    it in turn, and ENCOUNTER (which selects by the declaration) reads `after` here against the band the fight produced. No
    second path is built, so an interaction whose own row cannot be declared at that step cannot be deferred: `Unspecified`.

    ⚠ THE PREVIOUS INTERACTION MUST HAVE FOLDED FIRST (B08.03's scene key makes a scene fold contiguously, in the chooser's
    order); one not yet folded at this step is an instrument defect, never a guess at its band."""
    if a.after is None:
        return []
    prev = _previous_interaction(w, a)
    if prev is None:
        raise InstrumentDefect(
            f"act {a.id!r} ({a.verb}) carries after={a.after!r} and no interaction comes before it in its scene "
            f"({a.scene!r}): there is no band to read (B08.02)")
    if prev.id not in w.acts:
        raise InstrumentDefect(
            f"act {a.id!r} ({a.verb}) hangs on {prev.id!r} ({prev.verb}), which has not folded at {w.step.value}: a "
            "scene folds in the chooser's order (A-9; B08.03's scene key), so its band cannot be read yet")
    # The NEWEST list of Events that holds any of `prev`'s decides, so ENCOUNTER reads the band its own fight just produced -- and a
    # refusal it emitted this step (no degree: `None`, the step is skipped) -- never RESOLVE's earlier `Declared` for the same act.
    band = None
    for events in reversed(in_hand):
        mine = [e for e in events if getattr(self.act_of.get(e.id), "id", None) == prev.id]
        if mine:
            band = next((e.degree for e in reversed(mine) if e.degree is not None), None)
            break
    if band == DECLARED:
        held = _deferred_prize(w, _contests_of(prev, VERB_TABLE.get(prev.verb)))
        if held is None:
            raise InstrumentDefect(
                f"act {a.id!r} ({a.verb}) hangs on {prev.id!r} ({prev.verb}), declared and not yet fought at "
                f"{w.step.value}: a scene folds in the chooser's order (A-9; B08.03's scene key)")
        own = _deferred_prize(w, _contests_of(a, VERB_TABLE.get(a.verb)))
        if own is None or own.get("step") != held.get("step"):
            raise Unspecified(
                f"act {a.id!r} ({a.verb}) hangs on {prev.id!r} ({prev.verb}), whose prize is fought at "
                f"{held.get('step')}, and its own row is not declared there", "B08.02",
                needs="the chooser not to hang this row on a deferred prize, or ENCOUNTER to select an interaction "
                      "deferred with one",
                law="04 §C.4: a deferred prize is fought when the SAME fold runs again from ENCOUNTER, which selects "
                    "by the declaration; a step folded now would hang on a band nobody fought")
        TRACE.decision(f"{a.id} hangs on {prev.id}, whose prize is deferred", "B08.02",
                       chose=f"defer it with it; read `after` at {held.get('step')}",
                       alternatives=["read it against `Declared` (a band nobody fought)"])
        return []
    if band in a.after:
        return []
    row = VERB_TABLE.get(a.verb)
    declared = () if row is None else row.refusal_for(SEQUENCE_CLAUSE)
    TRACE.decision(f"{a.id} skipped: {prev.id} reached {band!r}, outside {a.after!r}", "B08.02",
                   chose="emit the row's refusal at `sequence`",
                   alternatives=["fold it anyway (a step that hangs on nothing)"])
    skipped = _act_events(self, w, a, _demand_earned(w, a, declared, False) or (FOLD_REFUSED,))
    for _e in skipped:
        self.act_of[_e.id] = a
    return skipped


#: v19 AGREEMENTS: the band a maker's own terms pass at (`world_q.hands_own_terms`): a rule and no draw, as a yield's is (`sigma._YIELDS`).
_HANDED_BAND = DEGREE_LABEL[Degree.SUCCESS]


def _replies(self, w: "World", token: Token, a: Act, landed: Optional[float] = None) -> list:
    """FIELDWORK: THE ONE ASKED ANSWERS IN THE SAME SITTING (`decision/choose.py::what_they_answer`; a played person's own `reply`). What they say is an act of theirs like any telling or
    lie, formed by the asking (`Act.prompt`, the fold's `formed`), and it is done once chosen: it takes no draw and none of their five. `interview.declined` where they will not say,
    `interview.unknown` where they know nothing of it."""
    who, topic = a.payload["subject"], a.payload.get(TOPIC_OPERAND) or a.payload["subject"]
    me = interior_of(w.persons[who], w.tick, w.fixtures.claim_decay())
    hand = self._reply
    said = what_they_answer(me, a.actor, topic, w.fixtures, draw_factory(w.world_seed, lambda: w.tick), pick=None if hand is None else lambda options: hand(me, deepcopy(a), options), landed=landed)
    if said != WILL_NOT_SAY and a.actor in w.persons:        # ED-FI-0061: what whoever asked notices of it; a refusal is plain to see
        word, false = (None, False) if isinstance(said, str) else (said.operands["said"], VERB_TABLE[said.verb].false_word)
        listening = tuple(x for x in sorted(world_q.presence(w, place_of(w, who))) if x in w.persons and x not in (who, a.actor) and not w.persons[x].is_cohort)
        there = (UNEASY, "attunement", unease(me, a.actor, topic, word, false, w.fixtures, w.tick, listening)), (MISFIT, "reason", float(misfits(w.persons[a.actor], topic, who, word)))
        if got := tuple(hint for hint, attribute, much in there if noticed(w, a.actor, f"{hint}:{who}:{topic}", attribute, much)):
            a.payload[HINT_KEY] = got
    if isinstance(said, str):
        return _act_events(self, w, a, (ASKED_ANSWERS[said],))
    reply = Act(H(w.world_seed, w.tick, who, f"answers:{a.id}"), who, said.verb, payload=payload_of(said), day=a.day, form=SMALL, prompt=a.id, at=place_of(w, who))
    out = self._fold(w, token, reply, Resolution(_HANDED_BAND, {}), formed=a.id)
    self.act_of.update({e.id: reply for e in out})
    return out


def _offer_again(self, w: "World", token: Token, a: Act, terms: str, landed: float) -> list:
    """FIELDWORK (HAVE IT OUT): ONE WHO TURNED DOWN AN OFFER OF `a`'S ACTOR'S ANSWERS IT AGAIN IN THE SAME SITTING (`decision/choose.py::on_second_thoughts`; a played person's own `reply`): an act of theirs, formed
    by being pressed as any reply is, that gives their word on its `terms` or turns it down once more."""
    who, paper = a.payload["subject"], a.payload[TOPIC_OPERAND]
    me = interior_of(w.persons[who], w.tick, w.fixtures.claim_decay())
    hand = self._reply
    said = on_second_thoughts(me, world_q.offer_named(w, paper, a.actor, who), terms, w.fixtures, draw_factory(w.world_seed, lambda: w.tick),
                              pick=None if hand is None else lambda options: hand(me, deepcopy(a), options), landed=landed)
    reply = Act(H(w.world_seed, w.tick, who, f"answers:{a.id}"), who, said.verb, payload=payload_of(said), day=a.day, form=SMALL, prompt=a.id, at=place_of(w, who))
    out = self._fold(w, token, reply, Resolution(_HANDED_BAND, {}), formed=a.id)
    self.act_of.update({e.id: reply for e in out})
    return out


def _offers_at_hand(self, w: "World", pid: str) -> dict:
    """FIELDWORK (HAVE IT OUT): `{FollowUp: terms}` of each offer `pid` has heard was turned down by somebody about the town they are in whom they may call on, and has not had out this season."""
    about, had = world_q.about_town(w, pid), self._realised.get(pid, ())
    return {FollowUp(who, rid, True): terms for who, rid, terms in world_q.offers_turned_down(w, w.persons[pid]) if who in about and (PRESS, who, rid) not in had}


def _press(self, w: "World", token: Token, a: Act, lead: Act, sc: Any, terms: Optional[str] = None) -> list:
    """FIELDWORK (ED-FI-0060; HAVE IT OUT): `a` WAS REFUSED, OR ITS ANSWER GAVE A HINT, AND THE ONE WHO ASKED HAS IT OUT WITH THEM: the sitting `arrangements.yaml: pressing`, a played person making
    their own moves (`_host`). Nothing is decided by it: the one pressed chooses again what to answer, and how far it brought them round is one reason among theirs. `[]` where no such sitting can be
    held. Once in a visit, once in a season on one matter with one person, and whoever was pressed is asked nothing more that day (`_follow_ups`).
    `terms`: what it is about is an offer `a`'s actor made them on those terms, which they turned down: the terms are argued, and they answer it again (`_offer_again`)."""
    who, on = a.payload["subject"], a.payload.get(TOPIC_OPERAND) or a.payload["subject"]
    q = Act(H(w.world_seed, w.tick, a.actor, f"presses:{a.id}"), a.actor, a.verb, payload={"subject": who, TOPIC_OPERAND: on, QUESTIONING_KEY: PRESS}, day=a.day, form=SMALL, prompt=lead.id, scene=sc.id)
    held = sit(w, q, rng=draw_factory(w.world_seed, lambda: w.tick)(a.actor, f"sitting:{q.id}"), topic=terms or on, parties=(a.actor, who), proceeds=(ARRANGEMENTS["pressing"], "full", None, None),
               host=self._host) if self._admits(w, q, VERB_TABLE[q.verb])[0] else None        # they may have died, been taken or gone since they were asked
    if held is None:
        return []
    w.acts.append(q)
    sc.acts.append(q)
    self._realised.setdefault(a.actor, set()).add((PRESS, who, on))
    out = self._fold(w, token, q, Resolution(DEGREE_LABEL[Degree.PARTIAL], {k: held[k] for k in _SITTING_KEYS}), formed=lead.id)
    moved = (dict(held["proceeding"].state.tracks)[who] - dict(held["starts"])[who]) / w.fixtures.get("mood_scale")       # theirs alone, whoever stands by: how far it took them from where they stood
    landed = max(-1.0, min(1.0, moved))
    out += _replies(self, w, token, q, landed=landed) if terms is None else _offer_again(self, w, token, q, terms, landed)
    for e in out:
        self.act_of.setdefault(e.id, q)
    return out


def _have_out(self, w: "World", token: Token, call: FollowUp, terms: str, lead: Act, sc: Any) -> list:
    """FIELDWORK (HAVE IT OUT): the offer `call` is on, had out with whoever turned it down, as `_press` has it."""
    return _press(self, w, token, Act(f"{lead.id}:{call.who}:{call.on}", lead.actor, KIND_VERB[ASKED_KIND], payload={"subject": call.who, TOPIC_OPERAND: call.on}, day=lead.day, form=SMALL), lead, sc, terms)


def _follow_ups(self, w: "World", token: Token, a: Act, done: list, sc: Any = None, may_press: bool = False) -> list:
    """FIELDWORK, THE SAME DAY'S FOLLOW-UP: A PLAYED PERSON WHO HAS JUST BEEN ANSWERED MAY ASK AGAIN, until they stop or nobody has the patience. In an ordinary meeting, whoever they are with, on what
    the answers have named. Going round a town (`sc`, a visit), anybody about it, on that and on the matters of their own. `a` is the act it follows, `done` each question already put and what came
    of it, `[(act, its Events)]`. Each is an `interview` of its own, part of the meeting it follows: it takes no day and none of their five.
    `self._follow` gives the player's hand, `(person, the last question or None, heard, options) -> one of them or None`: `heard` is the `Said`, or the kind of Event that came instead, and never whether it was a lie.
    ONLY WHERE A PLAYER ASKS (the design, section 10): between two people nobody plays, one question and its answer is the whole of it."""
    hand = None if self._follow is None else self._follow(a.actor)
    if hand is None or a.actor not in w.persons or held_in_place(w, a.actor):
        return []
    fx, me = w.fixtures, lambda pid: interior_of(w.persons[pid], w.tick, w.fixtures.claim_decay())
    known = frozenset(known_persons(w.persons[a.actor].ledger, a.actor))
    own = world_q.matters(w, self._minds.get(a.actor, ()), known) if sc is not None else ()
    turned_away = set(sc.noes) if sc is not None else set()
    met, asked, worn, named, more = {}, set(), {}, {}, []
    last, heard = None, None
    refused: dict = {}          # `may_press`: the visit has not had its one press, an argument or this
    offers = _offers_at_hand(self, w, a.actor) if sc is not None and may_press else {}        # and what they offered somebody here who said no

    def note(q: Act, events: list) -> None:
        nonlocal last, heard
        who, on = q.payload["subject"], q.payload.get(TOPIC_OPERAND) or q.payload["subject"]
        said = next((x.payload.get("said") for e in events if e.degree is not None and (x := self.act_of.get(e.id)) is not None and x.prompt == q.id and x.actor == who), None)
        answered = [e.kind for e in events if (x := self.act_of.get(e.id)) is not None and x.prompt == q.id and x.actor == who]        # an offer answered again says so by the act itself, first among its Events
        last, heard = q, said if said is not None else (answered or [events[-1].kind])[0]
        asked.add((who, on))
        named.setdefault(on)
        named.update(dict.fromkeys(x for x in (() if said is None else named_in(said))
                                   if x != a.actor and (x in known or x in said.chain or w.class_of(x) is not None)))       # somebody who has died unheard of is asked about like anybody
        if (heard == ASKED_ANSWERS[WILL_NOT_SAY] or q.payload.get(HINT_KEY)) and not pressed(q.payload) and (PRESS, who, on) not in self._realised.get(a.actor, ()):
            refused[FollowUp(who, on, True, hints=q.payload.get(HINT_KEY, ()))] = q
        if events[0].kind == ASKED_KIND:
            met.setdefault(who)
            worn[who] = worn.get(who, 0) + (2 if heard == ASKED_ANSWERS[WILL_NOT_SAY] else 1)
        else:
            turned_away.add(who)         # not to be found; or had it out with, and wants them gone
    for q, events in done:
        note(q, events)
    while True:
        topics = dict.fromkeys((*reversed(named), *own))             # what was heard last, first
        options = tuple(FollowUp(x, t) for x in dict.fromkeys((*reversed(met), *(world_q.about_town(w, a.actor, reversed(named)) if sc is not None else ()))) if x not in turned_away and x in w.persons
                        and worn.get(x, 0) < patience_for(w.persons[x], a.actor, fx) for t in ((x, *(t for t in topics if t != x)) if sc is not None else topics) if (t != x or sc is not None) and (x, t) not in asked)
        if sc is not None:
            options += tuple(FollowUp(x, t, above=True) for x in world_q.about_town(w, a.actor, reversed(named), above=True) if x not in met and x not in turned_away for t in topics if t != x)
        if may_press:
            options += tuple(x for x in (*(x for x in reversed(refused) if x not in offers), *offers) if x.who not in turned_away)
        taken = hand(me(a.actor), deepcopy(last), heard, options) if options else None
        if taken is None:
            return more
        if taken not in options:
            raise Forbidden(f"{a.actor} asked {taken!r} next, which is none offered", "loop/resolve.py::_follow_ups", needs="one of `options`, or `None`", law="FIELDWORK")
        if taken.press:
            events = _have_out(self, w, token, taken, offers.pop(taken), a, sc) if taken in offers else _press(self, w, token, refused.pop(taken), a, sc)
            if events:
                may_press = False
                note(self.act_of[events[0].id], events)
                more += events
            continue
        seen, for_birth = _sees_them(self, w, a, taken) if taken.above else (True, False)
        if not seen:
            at_door = _next_question(w, a, taken.who, taken.on, sc)
            events = _act_events(self, w, at_door, (APPROACH_REFUSED,), formed_by=a.id)
            for e in events:
                self.act_of[e.id], self._asked[e.id] = at_door, taken.who
            if for_birth:
                events += _for_birth(self, w, at_door)
            note(at_door, events)
            more += events
            q, events = _at_the_door(self, w, token, at_door, taken.who, sc, {*turned_away, *(x for x, t in asked if t == taken.on),
                                                                                                      *(x for x, n in worn.items() if x in w.persons and n >= patience_for(w.persons[x], a.actor, fx))})
            if q is None:
                continue
        else:
            q = _next_question(w, a, taken.who, taken.on, sc)
            events = _put(self, w, token, q, a, seen_in=taken.above)
        note(q, events)
        more += events


def _next_question(w: "World", a: Act, who: str, on: str, sc: Any) -> Act:
    """FIELDWORK: ONE MORE QUESTION PUT THE SAME DAY, to `who` about `on`, part of the meeting `a` is: no day, and none of their five."""
    q = Act(H(w.world_seed, w.tick, a.actor, f"asks:{a.id}:{who}:{on}"), a.actor, KIND_VERB[ASKED_KIND], payload={"subject": who, TOPIC_OPERAND: on}, day=a.day, form=SMALL, prompt=a.id, scene=None if sc is None else sc.id)
    w.acts.append(q)
    if sc is not None:
        sc.acts.append(q)            # what they ask is what the visit's scene is spent on, whatever became of what it was begun for (`driver._give_back`)
    return q


def _put(self, w: "World", token: Token, q: Act, a: Act, seen_in: bool = False) -> list:
    """FIELDWORK: `q`, WHICH `a` LED TO, IS ASKED AND ANSWERED: its Events. `seen_in`: whoever it is put to has come to the door or has them in, and no guard stops them."""
    if seen_in:
        q.at = world_q.calls_on(w, q.verb, q.actor, q.payload["subject"], let_in=True)
    ok, kinds, _ = self._admits(w, q, VERB_TABLE[q.verb])
    events = self._fold(w, token, q, Resolution(_HANDED_BAND, {}), formed=a.id) if ok else _act_events(self, w, q, kinds, formed_by=a.id)
    events += _replies(self, w, token, q) if ok else []
    for e in events:
        self.act_of.setdefault(e.id, q)
    return events


def _sees_them(self, w: "World", a: Act, call: FollowUp) -> tuple:
    """FIELDWORK: WHETHER SOMEBODY ABOVE WHOEVER IS GOING ROUND THE TOWN (`a`) SEES THEM THERE AND THEN: they have room for another caller that day, and say yes, as to anyone who comes to them; and whether a no was for the caller's birth (ED-FA-0176)."""
    who, asking = call.who, Act(f"door:{a.id}:{call.who}", a.actor, KIND_VERB[ASKED_KIND], payload={"subject": call.who, TOPIC_OPERAND: call.on}, day=a.day, form=SMALL)
    answer = self._answer or (lambda p, v, x: answer_request(p, v, x, w.fixtures, draw_factory(w.world_seed, lambda: w.tick)))
    if self._heard.get((who, a.day), 0) >= world_q.callers_heard(w, who):
        return False, False
    me = interior_of(w.persons[who], w.tick, w.fixtures.claim_decay())
    if (said := answer(me, assemble(me, None, w.fixtures.get("view_k"), questions=tuple(world_q.questions_for(w, w.persons[who]))), asking)) != YES:
        return False, said == NO and self._for_birth is not None and self._for_birth(me, asking)
    self._heard[who, a.day] = self._heard.get((who, a.day), 0) + 1
    return True, False


def _at_the_door(self, w: "World", token: Token, a: Act, who: str, sc: Any, spent: Any = ()) -> tuple:
    """FIELDWORK: `who` WOULD NOT SEE WHOEVER ASKED (`a`, a question): ONE OF THEIRS HEARS IT INSTEAD (`world_q.answers_the_door`), if somebody is there who can still be asked (none of `spent`). `(their question, its Events)`, or
    `(None, [])`. Only where `who` stands above the one asking: an equal's no is an equal's no."""
    on = a.payload.get(TOPIC_OPERAND) or a.payload["subject"]
    other = world_q.answers_the_door(w, who, a.actor, spent) if a.actor in w.persons and who in world_q.officers_heard_of(w, w.persons[a.actor]) else None
    if other is None:
        return None, []
    q = _next_question(w, a, other, on, sc)
    return q, _put(self, w, token, q, a, seen_in=True)


ASKED_ANSWERS = {WILL_NOT_SAY: ASKED_NO, KNOWS_NOTHING: "interview.unknown"}


def _contest(self, w: "World", token: Token, a: Act, contests: list,
             contest_max_depth: Optional[int], host: Optional[Any] = None) -> list:
    """S39.2, and M4's deferral fork (`ED-IN-0279` clause (a)). Extracted from `resolve()`'s own
    seam branch so RESOLVE and `loop/encounter.py` share the ONE body (§8) -- both call this for
    the same act, at different steps, and the STEP is what decides which of the two things it
    does.

    ⚠ ASSUMES `_admits` HAS ALREADY PASSED FOR `a`, AND NEVER RE-CHECKS IT. `resolve()`'s loop
    checks eligibility and `requires` once, before calling this, exactly as it always did; a
    caller reaching this function has already been admitted. ENCOUNTER's own selection is by the
    DECLARATION EVENT (`loop/encounter.py`), never by re-running this repo's own admission check
    against a world the whole lap has since moved -- `_fold`, below, still runs its OWN
    internal `_admits` when it applies the writes, which is pre-existing behaviour on every
    contested verb today and not something this function adds or removes.

    TWO THINGS THIS DOES, chosen by comparing `w.step` to the prize's OWN manifest row:

    - THE PRIZE ROW DECLARES A `step:` THAT IS NOT THE ONE RUNNING NOW (M4): fold at the row's
      own `declares:` band, writing nothing -- the loop's own deferral token (`Declared`,
      `field_degree_bands`). The real fight happens later, when this SAME function is called
      again with `w.step` at the declared step.
    - OTHERWISE (every prize before M4, and a deferred prize once its step arrives): dispatch to
      the seam and fold at the degree the subsystem's own result decides, exactly as `resolve()`
      always did.

    `host` (v10 REM-31, IN-46): the PLAYABLE host, passed by ENCOUNTER (`loop/encounter.py`) and, for an act that opens a talk (`VerbRow.proceeds`), by RESOLVE:
    a played person speaks for themselves wherever they speak, and not in a court alone (workplan v19, THE SEAT IN WORDS). Handed through `contest()` to the
    provider untouched; it enters neither the generator's purpose below nor the fold."""
    prize = _deferred_prize(w, contests)
    if prize is not None:
        return self._fold(w, token, a, Resolution(prize["declares"], {}))
    if a.verb == "arrest" and isinstance(a.payload, dict):      # v19 ARREST: whoever is wanted is asked, however the arrest was chosen; only resisting is contested
        wanted = a.payload.get("subject")
        writ = next(iter(warrants_for(w, a.actor, wanted)), None) if wanted in w.persons else None
        if writ is not None and self._goes_quietly(a.actor, wanted, {**a.payload, "serving": a.payload.get("serving", writ), "issuer": issuer_of(w, writ)}):
            a.payload["quiet"] = True
            return self._fold(w, token, a, Resolution(_HANDED_BAND, {}))
    if KIND_VERB[ASKED_KIND] == a.verb:      # FIELDWORK, ED-IN-0615: a question is asked, and what the one asked does about it is their own choice, made there and then
        out = self._fold(w, token, a, Resolution(_HANDED_BAND, {}))
        if any(e.kind == ASKED_KIND for e in out):
            out += _replies(self, w, token, a)
            sc = w.acts.scene_of(a.id)
            if sc is None or not sc.visit:          # of a visit, once the day's business is done (`resolve`)
                out += _follow_ups(self, w, token, a, [(a, list(out))])
        return out
    if hands_own_terms(w, a):      # the paper passes; refusing it is the answer (their word, tearing it up, or silence), not the hand-over
        return self._fold(w, token, a, Resolution(_HANDED_BAND, {}))
    # LETTERS, GO AND SEE: and so is what is told by letter, since two who are apart have no talk, and the word a lord sent for, which is an answer. The reader weighs it by what they think of the teller
    if a.form in LETTERS and a.verb in WRITTEN_TELLINGS or world_q.word_for(w, a) is not None:
        return self._fold(w, token, a, Resolution(_HANDED_BAND, {}))
    if contest_max_depth is None:
        raise Forbidden(
            "a contest was reached with no caller-supplied max_depth", "S39.3",
            law="S39.3 -- the depth cap has NO DEFAULT; a default is a number somebody made up "
                "and it will be cited later as though it were measured")
    # THE TARGET, AND WHICH SHAPE OF SIDES THE PRIZE NEEDS (M4). `sides_of` is the one place
    # that decides, dispatched on the PRIZE's own manifest module -- NEVER on `a.verb`, and
    # NEVER on what `_target` happens to look like: `_target` is `payload[row.opponent_operand()]`
    # (below), and a candidate's `subject` binding to a Rung id is not unique to `march`
    # (`tell`'s TOPIC can name a place, though its `_target` is now the hearer `to`), so a
    # shape-based dispatch on `_target` is unsafe -- see `sides_of`'s own docstring for the corpus
    # case that found this.
    # ⚠ THE OPPONENT IS THE ROW'S `counterparty:` OPERAND WHEN IT NAMES ONE, ELSE `subject`
    # (telling workplan `T4`, `ED-IN-0282`): `tell` contests against its HEARER (`to`), not its
    # topic. `fight` and `march` name no counterparty and read `subject` exactly as before.
    _row = VERB_TABLE.get(a.verb)
    _target = ((a.payload or {}).get(_row.opponent_operand() if _row is not None else "subject")
               if isinstance(a.payload, dict) else None)
    _parties, _subject, _rung = sides_of(w, a, _target, contests[0])
    # ⚠ A PARTY-GAP IS A REFUSAL HERE, NOT A RAISE (M4). `seam/contest.py`'s S39.1 -- *"claimant[]
    # is PERSONS, ALWAYS"* -- refuses an EMPTY list exactly as it would a wrong-shaped one
    # (`if not claimants: raise Forbidden(...)`), which every verb before M4 never triggered:
    # `sides_of`'s non-`mass_battle` branch seeds `_parties` with `a.actor`, so only the
    # `mass_battle` branch (`march`'s army muster) can come out empty -- an actor with no seat, or an
    # origin that musters nobody -- and that is `march`'s own eligibility/effects question
    # (`ED-IN-0279` clause (a)), not an instrument defect. Refusing it the same way `_admits`'s
    # ineligibility already does, rather than letting `contest()`'s hard raise escape a caller
    # that does not expect one.
    if not _parties:
        return _refuse_party_gap(self, w, a, "party_gap")
    # ⚠⚠ `U1`: THE DRIVER CONSTRUCTS THE GENERATOR, AND `04 §C.12`'s REJECTION 4 IS LOAD-BEARING.
    # `purpose` stays `roll:<prize>:<act id>`, provider-specific by design.
    # ⚠ AN `effort` ACT IS ONE ACT, SO IT IS ONE ID AND ONE DRAW (CP-T01-05): the effort is read off the act
    # at the `contest()` call below and reaches the roll as named levels; it spends slots, never a second draw.
    _rng = draw_factory(w.world_seed, lambda: w.tick)(a.actor, f"roll:{contests[0]}:{a.id}")
    # ⚠ A WRAPPER'S PARTY-GAP REACHES HERE TOO, AND IT IS THE SAME SHAPE OF GAP AS EMPTY
    # `_parties`. `sides_of`'s `holder_faction_of` is `None` for any Rung with no HELD ancestor
    # (`H-149` permits an unheld settlement as a march target; `boot/realm.py`'s `Uncontrolled`
    # provinces), which a wrapper reports as `status="PARTY-GAP"`. ⚠ SINCE v9 IN-13
    # `subject = None` NO LONGER REACHES THIS BRANCH: `mass_battle.py` answers it `Unopposed` (no
    # opposing faction), and an empty army is refused above, at the `_parties` check. The branch
    # stays for the other wrappers' shapes of missing party (`combat.py`, `sigma.py`, and
    # `mass_battle.py`'s no-rung). Read off the seam's result, not pre-checked on `_subject`
    # before the call, because PARTY-GAP is the WRAPPER's own vocabulary for every shape of
    # missing party (empty claimants, wrong-typed claimant, no subject, no rung) and a pre-check
    # here would have to re-enumerate all of them to stay in sync.
    # B24p.19: THE MATTER A PROCEEDING IS ABOUT (INT C.1). Where the row's opponent operand is another than `subject` (`tell`, `lie`, `argue`: their
    # hearer, `to`), the matter is the act's `subject`; where the opponent IS the subject (`speak`: the docketed matter; `interrogate`: the man
    # questioned) the matter is that same operand, `_subject`. Read by the seam only for a row carrying `proceeds:` (`seam/contest.py`).
    _topic = topic_of(a, _subject)
    # B24p.24: AND WHO ARRANGED THE SITTING, AND HOW HARD (V2 p2 §H): the docketed item's two keys, read for an act that hears the docket.
    _arranger, _rig = arranged_by(w, a, _topic)
    r = contest(w, rung=_rung, prize=contests[0], claimants=_parties, depth=0,
                max_depth=contest_max_depth, causes=[a.id], verb=a.verb, subject=_subject,
                rng=_rng, effort=effort_of(a), host=host, via=a.via, act=a, topic=_topic, arranger=_arranger, rig=_rig,
                seat=seat_named_by(w, a, contests[0]))
    if isinstance(r, ContestRefused):
        # `04 §A.2`'s typed refusal (`seam/contest.py::REFUSAL_STATUSES`): `PARTY-GAP` (a missing
        # party) and `REFUSED` (`sigma.py`'s S27.4, `Ob > 2x Pool`). `speak` is contested, so a
        # speaker whose pool is under 1D reaches this whenever a matter is docketed (the ceiling caps
        # the obstacle at 2); S27.4's rule is that the attempt is refused and the season spent --
        # never that the season aborts -- so it takes the verb's
        # refusal kind, the shape `PARTY-GAP` takes. `ENGINE-UNAVAILABLE` (a wrapper's subsystem
        # failed to import/compose) is NOT a refusal: the seam still raises it, loud on purpose, since
        # folding it into a graceful `march.refused` would hide an infrastructure failure behind a
        # plausible-looking game Event.
        return _refuse_party_gap(self, w, a, r)
    if isinstance(r, ContestError):
        # A depth-capped contest is a refusal like the one above: the act happened and the contest did not, so it
        # takes the row's refusal kind and never leaves the fold with no Event (`U5a_CORE_owed_edits` §B row 4).
        TRACE.note(f"contest returned {r}", "S39.3")
        return _refuse_party_gap(self, w, a, r)
    if not isinstance(r, dict):
        return r
    produced = self._fold(w, token, a, Resolution(speech_band(w, a, degree_of(r, _target, w.fixtures)), r))      # v19 COURT: a party citing a true paper is not turned
    TRACE.decision(
        f"contest for {contests[0]!r} resolved", "S39/H-98",
        chose=f"read the degree off the scene and fold at it "
              f"({produced[0].degree if produced else '?'})",
        alternatives=["map winner -> person.died (S27.2: the second resolver)",
                      "record that it ran and write nothing (the pre-`W-E` behaviour: "
                      "a lost fight wrote exactly what a won one did)"])
    return produced


def _grade(self, w: "World", token: Token, a: Act, route: dict) -> list:
    """v9 FI-01 (`ED-FI-0009`, J-22 option (A)): AN INQUIRY, ROLLED AND FOLDED AT ITS DEGREE.

    `route` is the verb's `graded_tasks` row (`data/rosters.py::graded_route`); ASSUMES `_admits` HAS PASSED, as `_contest` does. The
    roll is `seam.grade`'s, the band `degree_of`'s (the one ladder), and the fold reports the band's
    `emits:` as for a contested act. A `ContestRefused` folds through `_refuse_party_gap`.

    ⚠ THE SUBJECT IS THE ACT'S `payload["subject"]`, WHICH A CHOOSER-FORMED ACT CARRIES AS THE QUESTION'S
    REFERENT (`research`: a Record, `surveil`: a Rung, a person-kind Rung shares its person's id). The
    provider reads opposition off a PERSON subject only (`sigma.py::_opposition_of`) and only where
    the verb's `capability:` column names a skill (`descriptors.CAPABILITIES`). The three inquiry verbs
    (`research`, `examine`, `surveil`) name `inquiry`, so a PERSON subject is opposed at his score on it and
    `opposed_ob(pool_default)` stands in only for a subject that is not a person (a Record, a Rung).
    ⚠ THE GENERATOR IS THE ACT'S OWN, `H(seed, tick, actor, "roll:<verb>:<act id>")` -- `_contest`'s
    shape with the verb where a prize would be (there is none), so adding a graded inquiry moves no
    other act's draw (`04 PART D row 35`)."""
    if declines_offer(w, a) or accepts_offer(w, a):      # v19 DECLINE, REGARD: an offer's yes or no needs no luck, so neither is drawn
        return self._fold(w, token, a, Resolution(_HANDED_BAND, {}))
    _subject = a.payload.get("subject") if isinstance(a.payload, dict) else None
    # B07.05 (18-A item 3, A-30): a `form: task` route draws on `H(seed, tick, actor, "task:" + a.id)`; an inquiry keeps
    # `roll:<verb>:<act id>` (the three carried inquiries' draws do not move). [ASSUMPTION: `reconstruct`, armed but
    # `form: inquiry`, takes the inquiry key -- basis: UNDECIDED (2) makes it an inquiry; 18-A's key names the task draw.]
    _purpose = f"task:{a.id}" if route.get("form") == FORM_TASK else f"roll:{a.verb}:{a.id}"
    _rng = draw_factory(w.world_seed, lambda: w.tick)(a.actor, _purpose)
    r = grade(w, [a.actor], [a.id], route, verb=a.verb, subject=_subject, rng=_rng,
              effort=effort_of(a), act=a)
    if isinstance(r, ContestRefused):
        return _refuse_party_gap(self, w, a, r)
    return self._fold(w, token, a, Resolution(degree_of(r, _subject, w.fixtures), r))


def _sitting(self, w: "World", a: Act) -> "Resolution | None":
    """B28.13 (`IS-B2-SC-05` steps 2, 3; A-81): THE SITTING AN ACT OF A ROW THAT PROCEEDS AND NAMES NO PRIZE OPENS (`covenant`; v19 ROLLS: the drawing up itself is not
    rolled, so every offer that is admitted sits). With `Fixtures sitting_exchanges` on, the maker and his counterparty sit under the row its `proceeds:` names
    (`seam/contest.py::sit`), on the act's own `sitting:<act id>` stream; the provider's sitting keys (`proceeding`, `card`, `arrangement`, `form`, `topic`,
    `read`, `starts`, `bench`) ride a resolution with no band, so `_proceeding_ending` writes the sitting on the act's Event. `None` for every other act, a
    promise put off, an act the rules turn away, the dial at 0, or a room the provider refused."""
    row = VERB_TABLE.get(a.verb)
    if row is None or not row.proceeds or put_off(a.payload) or not w.fixtures.get("sitting_exchanges") or not self._admits(w, a, row)[0]:
        return None
    # v17 M.D1: NOBODY SITS ACROSS A TABLE FROM SOMEONE IN ANOTHER TOWN OR ON A ROAD. The paper is drawn up where its maker is; the two negotiate only where they are together.
    if not in_the_same_town(w, a.actor, other_party(w, a.verb, a.payload)):
        return None
    held = sit(w, a, rng=draw_factory(w.world_seed, lambda: w.tick)(a.actor, f"sitting:{a.id}"),
               topic=topic_of(a, (a.payload or {}).get("subject") if isinstance(a.payload, dict) else None), effort=effort_of(a), host=self._host)
    return None if held is None else Resolution(None, {k: held[k] for k in _SITTING_KEYS})


def _debated(self, w: "World", a: Act) -> "Resolution | None":
    """v19 DEBATE (`ED-IN-0625`): PARLIAMENT'S QUESTION IS ARGUED BEFORE IT IS COUNTED -- the sitting an act that counts one (`motion`, `MOTION_KEY`) opens under `parliamentary_debate`, whoever asks for and
    whoever is at stake against (`world_q.debate_of`), or `None` where the count would be refused (`_admits`, asked before anyone speaks), neither can speak, or no such debate is lawful: it is then counted on what the voters brought. The count (`_eff_motion`) reads how far each
    hearer moved; no band is graded, and nothing is drawn at the close (`counted`). Any other act, a plot's count among them, is `None`."""
    did = a.payload.get(world_q.MOTION_KEY) if isinstance(a.payload, dict) else None
    if did not in w.dates or not world_q.for_parliament(w, w.dates[did]) or not self._admits(w, a, VERB_TABLE[a.verb])[0]:
        return None
    parties, speak, hear = world_q.debate_of(w, did)
    held = sit(w, a, rng=draw_factory(w.world_seed, lambda: w.tick)(a.actor, f"sitting:{a.id}"), topic=a.payload.get("subject"), parties=parties,
               proceeds=(counted(ARRANGEMENTS["parliamentary_debate"]), world_q.COUNTED_FORM, None, None), house=(speak, hear), host=self._host) if speak else None
    return None if held is None else Resolution(None, {k: held[k] for k in _SITTING_KEYS})


#: the keys of a sitting's result `_proceeding_ending` and the effects read (`sigma._resolve_proceeding`'s `held`), carried onto the act's resolution by `_sitting`.
_SITTING_KEYS = ("proceeding", "card", "arrangement", "form", "topic", "read", "starts", "bench")


def _apply_write(self, w: "World", token: Token, a: Act, kind: str, fld: str, eff=None,
                 earned: Optional[set] = None,
                 resolution: "Resolution | None" = None,
                 earners: Optional[dict] = None,
                 carried: Optional[dict] = None) -> list:
    """The fold's write. It carries no per-verb behaviour -- the effect of a write is the
    matrix row's business, and what a verb writes is the verb table's.

    ⚠ IT RETURNS THE `StateChange`s THE WRITE MADE, and that is what lets an Event say WHAT IT
    CHANGED: a computed act carries no `changes[]` of its own, and the fold knows what it wrote.
    `H-79`'s `per_change` rule and §F1's Q2 clause "a claim whose subject is something they hold"
    read it.

    G4: "what it wrote" is the GATE'S answer -- the receipts `World.write` minted for the
    subjects that moved, not the effect's report. An effect naming a subject that did
    not move gets no receipt for it; one naming nothing that moved raises `NoOpReceipt`, which
    `_fold` turns into the refusal.

    CR-06 (`H-137`): a Tenure the effect's OWN BODY changes, before it returns its `Change`, is
    refused as `NotYours` with the store put back, and so is an entity field it reassigned or an
    entity it added or removed (`effect_body_observed` states the bound: a value mutated in place
    escapes, so an effect still defers its mutation into `Change.apply`)."""
    # ⚠ G2: ASKED FOR ITS SIDE EFFECT ONLY. The class comes from the driver's token, so the row is
    # not otherwise read here -- but the call raises `Unspecified` for an absent row BEFORE
    # `World.write` is reached, and `World.write` would raise the same thing only after logging a
    # refused `TRACE.write` line (it keeps `runs/TRACE.txt` stable).
    matrix_row(kind, fld)
    earned = earned if earned is not None else set()
    # G2: THE DRIVER'S ACTS TOKEN, NOT `mrow.write_class(Step.RESOLVE)`: `World.write` computes
    # the same `STEP_CLASS[step]` from the same map, so S30.2's check could not fail for any fold
    # write. The token is a second source: a driver that handed RESOLVE a MATTER token is refused.
    # G3: WHO IS WRITING, AND THROUGH WHICH SEAT -- the gate's F3 clause asks both of every Tenure
    # the effect touches. `via` is `None` for an act exercising no seat, and then only the actor's
    # own edges (and a cascade the act itself caused) can be written.
    if eff is None:
        # A PAIR AFTER THE FIRST: gated for its class, step and partition, carrying NO change --
        # the effect already ran, once, on the first pair (`_fold` says why). A closure, so the
        # gate does not judge it for F9: it names nothing and mints nothing, and a check-only
        # write refused as a no-op would refuse every multi-cell verb on its second cell.
        w.write(fld, token, lambda: None,
                record_kind=kind, fieldname=fld, driver="Act", actor=a.actor, via=a.via)
        return []
    # ⚠ `W-E`: EVERY EFFECT TAKES THE RESOLUTION, AND UNIFORMLY (`H-114`): an effect that took no
    # degree could not honour the branch `writes_at` selected, and a fold at degree `Wounded`
    # would DELETE THE PERSON. One signature for all twelve rather than an inspect-the-callable dispatch: a fold
    # that passes different arguments to different effects has a second contract nobody declared.
    #
    # ⚠⚠ G4: THE EFFECT RUNS HERE, BEFORE THE WRITE, AND WRITES NOTHING -- IT RETURNS THE CHANGE.
    # `04 §C.2`'s signature is `gate.write(token, kind, field, id, change, ...)`: the change is an
    # ARGUMENT, computed by the caller and applied by the gate, so the gate can read a subject
    # before it moves. One consequence, stated: an effect's own refusal to be built (`_operand`'s
    # `InstrumentDefect`, `kill / wound`'s `Unspecified`) raises before the gate's class and
    # step checks rather than after them -- both are call-site defects and neither mutates.
    #
    # ⚠ CR-06 / `H-137`: THE EFFECT'S OWN BODY IS OBSERVED TOO, FOR TENURES AND ENTITY FIELDS.
    # `World.write` takes its snapshots only after this call returns, so a Tenure or an entity field
    # the body moved before handing back its `Change` was baked into them and judged by neither F3 nor
    # F9. `World.effect_body_observed` runs the effect inside its own snapshots and refuses what the
    # body moved (put back, then `not_yours`); its docstring states the bounds (a value mutated in
    # place escapes; anything moved is refused, lawful or not, since a body is not a write).
    change = w.effect_body_observed(lambda: eff(w, a, resolution), a.actor, a.via, kind, fld)
    if carried is not None and isinstance(change, Change) and change.why:      # S-R04.c6.01: a decline's reason, for `_fold`'s refusal (before the gate's own type check, which refuses a non-`Change`)
        carried["why"] = change.why
    # B37.12 (`HAP_C` edit 8, the hop): WHO THIS ENCOUNTER'S ACCESS DRAW STOPPED reaches the gate through the fold, the one
    # caller of `World.write` for an effect's `Change`; read off the resolution by `_stopped`, the reader `_eff_capture` asks.
    # Empty wherever the result carries no `stopped` key -- every resolution until the formed act's synthetic result.
    _stop = _stopped(resolution)
    got = w.write(fld, token, None, record_kind=kind, fieldname=fld, driver="Act",
                  actor=a.actor, via=a.via, change=change,
                  stopped=frozenset() if _stop is None else frozenset({_stop}),
                  taken=change.taken if isinstance(change, Change) else frozenset())
    # ⚠ AN EFFECT MAY EARN SOME OF ITS DECLARED KINDS AND NOT OTHERS. A subject that earns `None`
    # earns *all* of them (the original plain-list contract); a named kind earns only that one.
    # Otherwise the fold would emit EVERY kind in `emits:` the moment anything changed -- `confer`
    # onto an unheld office would publish `tenure.closed` with nothing closed. G4: a kind is
    # earned by a subject that MOVED, which the gate decides, not by one the effect listed.
    # CP-T02-01 / HR-1: a subject may name several kinds (`Subject.kinds`): a dead loser earns his
    # band's kind AND `person.died`, which one kind per subject could not say.
    # CP-T03-00: and, where the caller asks (`_fold`'s `earners`), WHICH kinds each receipt's subject
    # earned, keyed by the receipt's identity, so each kind's Event carries only its earners' changes.
    for s, _r in got:
        earned.update(s.kinds)
        if earners is not None:
            earners[id(_r)] = s.kinds
        # CP-T03-02: what a MOVED subject's write leaves it as (`Subject.observed`), keyed like `earners`.
        if carried is not None and s.observed:
            carried.setdefault("observed", {})[id(_r)] = s.observed
    # CP-T03-02: the fight's per-party ending (`Change.ending`), for the fold's success Events.
    # F2: a journey's entry reading (`world_q.arrival_entry`) rides AFTER the margin the draw left (`_margin_ending`, already in `carried`): a fight's or a
    # march's result is a scene's, not a margin's, so their ending still finds `carried` empty and lands as before; a `move`'s own task draw IS a margin result, so its Event carries both.
    if carried is not None and change.ending:
        carried["ending"] = carried.get("ending", ()) + change.ending
    if carried is not None and change.causes:      # B27.34: the Events the write was occasioned by, appended to the success Events' causes
        carried["causes"] = change.causes
    # G1a -> G4. THE GATE MINTED THESE, INSIDE THE WRITE, FOR THE SUBJECTS THAT MOVED AND NO OTHER:
    # a receipt minted here for every id the effect REPORTED is how a no-op receipt
    # (`before == after`) comes to be admitted by the log.
    return [r for _s, r in got]

def _hold_to(self, w: "World", token: Token, a: Act) -> None:
    """v17 M.D8: `a`, long work, begins today and holds its actor where he stands for the days of its row (`data/days.py::Reach`)."""
    p, now, here = w.persons[a.actor], (w.tick, self.day), place_of(w, a.actor)
    if here is not None and a.actor not in {b.id for b in besiegers(w)}:      # a watch kept from before the walls holds him no further: `under_way` is the siege
        set_under_way(w, token, p, Underway(a, here, here, now, day_after(w.fixtures, now, VERB_TABLE[a.verb].days - 1 + self._given.get(a.actor, 0)), tuple(self._occasion_ids(w, a))))


def _set_to_work(self, w: "World", token: Token, a: Act) -> "list | None":
    """v17 M.D8: LONG WORK IS FOLDED ONCE, ON ITS LAST DAY. `None`: fold it now -- it ends today, or the rules turn it away before it begins (the fold says so). `[]`: it begins today
    and nothing has come of it yet. Its conditions are asked today as well, so nobody begins what he could not pay for: the row's own (`_admits`), then the effect's, which
    names nothing where it would decline (it writes only when the gate performs it) and whose decline is the row's `write` refusal."""
    p = w.persons[a.actor]
    if p.under_way is not None and p.under_way.act.id == a.id:
        self._why[a.id] = p.under_way.why
        set_under_way(w, token, p, None)
        if not held_in_place(w, a.actor):
            return None
    row = VERB_TABLE[a.verb]
    if a.actor in {b.id for b in besiegers(w)}:      # a man before the walls begins no long work: he would lift his siege by it
        w.acts.append(a)
        refused = _act_events(self, w, a, row.refusal_for(WRITE_CLAUSE) or (FOLD_REFUSED,))
        for e in refused:
            self.act_of[e.id] = a
        return refused
    if not held_in_place(w, a.actor) and not self._admits(w, a, row)[0]:
        return None
    kind, _, fld = row.writes[0].partition(".") if row.writes else ("", "", "")
    would = w.effect_body_observed(lambda: EFFECTS[a.verb](w, a, None), a.actor, a.via, kind, fld) if row.writes and not held_in_place(w, a.actor) else None
    if place_of(w, a.actor) is None or held_in_place(w, a.actor) or (would is not None and not would.subjects):         # someone in no place has nowhere to work, and custody or a sick bed ends work (`world_q.at_work`)
        w.acts.append(a)
        refused = _act_events(self, w, a, row.refusal_for(WRITE_CLAUSE) or (FOLD_REFUSED,), observed=would.why if would is not None else ())
        for e in refused:
            self.act_of[e.id] = a
        return refused
    _hold_to(self, w, token, a)
    return []


def resolve(self, token: Token, acts: list[Act],
            contest_max_depth: Optional[int] = None, scenes: Optional[dict] = None) -> list[Event]:
    w = self.w
    w.step = Step.RESOLVE
    w.frozen = False
    TRACE.step("RESOLVE", "enter"); TRACE.barrier(3, "RESOLVE")
    w.discard_caches()

    # S27: FIVE STRATA, then S32 rest 3's CONTENT-DERIVED canonicalization WITHIN each.
    # This sorts ONE GLOBAL ARRAY, which is exactly why RESOLVE DOES NOT PARTITION (S31).
    # ⚠ THE STRATUM COMES FROM THE VERB TABLE. `VerbRow.stratum` is a
    # NAME (`social`, `movement`) validated against the roster at load, and `stratum_of` maps it to its index (`rosters.yaml` says of
    # that roster "ORDER IS SEMANTIC HERE... editing the order changes which acts see which
    # world"). A scene is keyed by its first interaction's stratum (B08.03). `_canonical_order` is shared with `loop/encounter.py`.
    ordered, precedence = _canonical_order_with_precedence(w, acts)
    _met: dict = {}             # `{scene id: is the meeting it asked for held today}`
    TRACE.decision(f"ordering {len(acts)} acts", "S27/S32",
                   chose="five strata, then a content-derived hash key over one global array",
                   alternatives=["completion order", "rank", "per-container sort (voids the fold)"])

    # B09.16: THE SCENES DELIBERATE RETURNED (`{scene id: Scene}`, release order) ARE KEPT BESIDE THEIR ACTS, HERE, BEFORE
    # ANY OF THEM IS APPENDED -- this step holds the ACTS token and the act store; DELIBERATE holds neither and stores
    # nothing. Added ahead of the sort's loop, in release order, so `ActStore.scenes()` is release order and every act
    # the loop below appends already answers `scene_of`. A bare-act caller (a test, a probe) passes none.
    for _sc in (scenes or {}).values():
        w.acts.add_scene(_sc)
    out: list[Event] = []
    # S27.3 SUM-THEN-CLAMP-ONCE accumulator. ⚠ G4: IT IS `World._staged` NOW, NOT A LOCAL HERE,
    # because an act's `work` WRITES to it through the gate (`_eff_work`'s docstring). Anything
    # staged before this pass came from a bare `_fold` outside any RESOLVE -- a test calling the
    # fold directly -- and belongs to no ordered fold, so it is discarded rather than applied.
    w.take_staged()
    self._held_at_open = frozenset(t.id for t in w.tenures if t.kind == DETAIN_KIND and t.live)
    for a in ordered:
        # v17 M.D8: LONG WORK BEGINS HERE AND IS FOLDED BELOW ON ITS LAST DAY. Before the store, which keeps an act as it was folded.
        if a.form == WORK and a.verb != WATCH_CHANNEL and a.actor in w.persons and (_begun := _set_to_work(self, w, token, a)) is not None:
            out.extend(_begun)
            continue
        # G1a. THE ACT ENTERS THE STORE BEFORE IT IS FOLDED, and the order is the whole point:
        # every branch below emits `causes=[a.id]` plus the occasion ids (`_act_events`), INCLUDING the two refusal branches, so an
        # act recorded only on success would leave every refusal chain unresolvable -- which is
        # the case the act store's own header names. Appended once per act, here, rather than at
        # each of the five emission sites: `CLAUDE.md` §8, and five sites is five chances to
        # forget the one that refuses.
        a = world_q.through_the_pass(w, a)        # ED-IN-0609: a march from beyond the border is stored as the march it is, on the pass it takes
        w.acts.append(a)
        # ⚠⚠ S27.1: *each act sees the world its predecessors left.* A PREDECESSOR CAN REMOVE THE
        # ACTOR: acts are minted for everyone at DELIBERATE, resolved in stratum order at RESOLVE,
        # and a man felled in the third act of the season is not there for the ninth, so he does
        # not act. `_survives` is shared with `loop/encounter.py`.
        _gone = self._survives(w, a)
        if _gone:
            out.extend(_gone)
            continue
        # v17 M.D3: whoever he went to did not give him this day. What was said was settled as DELIBERATE ended; here it is only carried out.
        _sc = (scenes or {}).get(a.scene)
        if _sc is not None and _sc.asked is not None and a.scene not in _met:       # asked once, as the meeting opens: one who said yes may have gone since
            _met[a.scene] = _sc.asked.said == YES and not (_sc.asked.at is not None and missing_from(w, a.actor, _sc.asked.who, _sc.asked.at))
            if not _met[a.scene]:
                out.extend(said := _put_off(self, w, token, a, _sc))        # told once, whatever else was to be done in it
                if said[0].kind == APPROACH_REFUSED and a.verb == KIND_VERB[ASKED_KIND]:
                    out.extend(_at_the_door(self, w, token, a, _sc.asked.who, _sc)[1])
        if not _met.get(a.scene, True):
            continue
        if _sc is not None and _sc.noes and (_who := world_q.other_party(w, a.verb, a.payload)) in _sc.noes:      # ED-FI-0059: one of those a visitor called on would not see them
            if (a.scene, _who) not in _met:        # told once, whatever else was wanted of them
                _met[a.scene, _who] = False
                out.extend(said := _put_off(self, w, token, a, replace(_sc, asked=_sc.noes[_who])))
                if said[0].kind == APPROACH_REFUSED and a.verb == KIND_VERB[ASKED_KIND]:
                    out.extend(_at_the_door(self, w, token, a, _who, _sc)[1])
            continue
        # FIELDWORK: whoever said they would see them has them let in, guards or no. In a visit those asked are the ones a meeting was wanted with (`deliberate._settle_approaches`).
        if _sc is not None and a.at is None and (_sc.visit and a.form == MET or _sc.asked is not None and world_q.other_party(w, a.verb, a.payload) == _sc.asked.who):
            a.at = world_q.calls_on(w, a.verb, a.actor, world_q.other_party(w, a.verb, a.payload), let_in=True)
        # FIELDWORK: each meant to have a matter out with the other, and they have: whoever comes second finds nothing left to argue, and has their meeting back (`driver.py`, what rests)
        if a.verb in VERB_TABLE and VERB_TABLE[a.verb].presses and refusal_key(a.verb, subject_of(a), a.payload, a.via) in self._refused.get(a.actor, ()):
            out.extend(_act_events(self, w, a, VERB_TABLE[a.verb].refusal_for(WRITE_CLAUSE)))
            continue
        # B08.02 (A-9): AN INTERACTION HUNG ON THE BAND OF THE ONE BEFORE (`Act.after`) is read against the Events in hand,
        # before its own admission -- skipped, it is refused at `sequence` and costs its slot. `loop/encounter.py` asks the same.
        _skipped = _sequence_refusal(self, w, a, out)
        if _skipped:
            out.extend(_skipped)
            continue
        # S39.2 line 1: loop -> subsystem, when an act contests something.
        #
        # ⚠ THE VERB'S COLUMN, NOT ONLY THE ACT'S FIELD. `ARCHITECTURE_V2.md:394` puts `contests:` on
        # the VERB ROW -- *"if set, routes to the seam at RESOLVE"* -- and `:434` sets it on
        # `kill / wound`; reading only `a.contests`, which no chooser sets, would send a kill down
        # the EFFECT path to write a death directly. Jordan, 2026-09-02: *"that…would trigger the
        # personal combat scene. you can't just kill or wound imo."*
        _row = VERB_TABLE.get(a.verb)
        _contests = _contests_of(a, _row)
        # v9 FI-01: an inquiry's `graded_tasks` route -- the second source of a degree, which the
        # loader refuses beside a `contests:` on the VERB ROW (one degree, one source); an act carrying its own
        # `contests` (`_contests_of`, hand-built acts only) takes the contest branch below and the route is unread.
        # B07.01 (18-A edit 6): `graded_route` -- a route carrying `armed_by: task_draw_arm` is taken only with the arm `on`;
        # `off` (the control) folds the act flat below, as before B07.
        _route = None if put_off(a.payload) else graded_route(a.verb, w.fixtures)      # v17 M.D5: there is nothing yet to do well or badly
        # v19 MOTION: A REVOCATION OF A POST A CARRIED MOTION STANDS AGAINST IS NOT DRAWN: it folds at Success.
        # ED-FA-0141 (`ED-IN-0615`): NOR IS AN APPOINTMENT TO A POST NOBODY ELSE HOLDS, within the appointer's own chain of seats: whom they name is their choice, whether it is taken is the other's, and
        # nobody stands against it. Unseating a holder, and giving out another house's post, are still opposed.
        # v19 PARLIAMENT (`ED-IN-0615`): NOR IS A HEAD'S PAPER NAMING WHO VOTES FOR A TOWN: whom they name is their own choice, and nobody stands against it.
        _carried = bool(_contests) and _row is not None and ("remit:revoke" in _row.eligibility and world_q.motion_carried(w, office_named_by(a))
                                                             or world_q.fills_an_empty_post(w, a)
                                                             or a.verb in world_q.WRIT_MINTING_VERBS and world_q.names_town(w, a.actor, a.payload))
        if _carried and self._admits(w, a, _row)[0]:      # one the rules turn away is refused below, with no band, as any other is
            _contests = []
        if _contests or _route:
            # ⚠⚠ §E2's ORDER: ELIGIBILITY AND `requires` BEFORE THE SEAM, NOT AFTER IT. `_fold`, which
            # owns that check, is the branch this one is the alternative to, so a contested act's
            # precondition would otherwise never be read. `_admits` is the single owner (§8).
            #
            # ⚠ A REFUSAL HERE IS AN EVENT, NOT A RAISE. The act happened and was witnessed; what
            # did not happen is the contest. The row's `emits_on_refusal` -- `fight.refused`,
            # `speech.unheard`, every contested row's own -- is the kind, and `[a.id]` plus the occasion ids (`_act_events`) keeps the chain
            # resolvable exactly as the two refusal branches in `_fold` do.
            _ok, _refusal_kinds, _verdict = self._admits(w, a, _row) if _row else (True, (), None)
            if not _ok:
                produced = _act_events(self, w, a, _refusal_kinds,
                                       observed=_verdict.observed if _verdict else ())
                for _e in produced:
                    self.act_of[_e.id] = a
                out.extend([*produced, *_for_birth(self, w, a, by_letter=True)])
                continue
            # S39.2 line 2 onward: dispatch to the seam, or defer to ENCOUNTER, and fold at the
            # degree either one decides. Extracted to `_contest` (M4, `ED-IN-0279` clause (a))
            # so RESOLVE and `loop/encounter.py` share the one body -- see that function's own
            # docstring for the deferral fork and why it does not re-check `_admits`, just
            # confirmed above. `_contest` always returns a list -- a depth-capped
            # `ContestError` is folded to the row's refusal inside it, once, so this loop and
            # `loop/encounter.py`'s own do not each carry a second copy of that check.
            produced = (self._contest(w, token, a, _contests, contest_max_depth, self._host if getattr(VERB_TABLE.get(a.verb), "proceeds", ()) else None) if _contests
                        else self._grade(w, token, a, _route))
        else:
            # S27.1: CONTENTION IS AN ORDERED FOLD. Each act sees the world its predecessors
            # left. SEQUENCE, NOT SIMULTANEITY -- and NO ACT NEEDS TO KNOW ANOTHER EXISTED.
            _chosen = a.verb in CHOSEN_ANSWERS and not put_off(a.payload)         # ED-IN-0614: chosen is done; handed, as an offer's yes or no is
            produced = self._fold(w, token, a, Resolution(_HANDED_BAND, {}) if _carried or _chosen else _debated(self, w, a) or _sitting(self, w, a))
            produced = [*produced, *_for_birth(self, w, a, by_letter=True)]
        if self._host is not None and self._host.ended is not None:
            self._host.ended(a, produced)
        # ⚠ `W-E`: THE TWO PATHS SHARE THE BOOKKEEPING BELOW (§8): duplicating those three loops
        # inside the contest branch would be a second copy of a rule that gets to disagree with
        # the first.
        # ⚠ WHICH ACT EMITTED WHICH EVENT, recorded once here rather than re-derived from the
        # id hash by every consumer. WITNESS needs it to answer *what is this deposit ABOUT*
        # for an Event that wrote nothing: an act that changes no state has an empty
        # `changes[]`, and the only thing that knows what it named is the act.
        # ⚠ **RESOLVER-SIDE AND CUMULATIVE ACROSS SEASONS — NOT season-local, and the
        # difference is load-bearing.** `resolved`, `act_of` and the Scene store (`w.acts`) are never reset by
        # `season()`, and `R3` REQUIRES that: a claim deposited at WITNESS in season *t* is
        # read at DELIBERATE in *t+1*, so the act that occasioned this one is a PREVIOUS
        # season's act and must still be reachable. A session that makes these three
        # season-local to tidy them blinds the propagation check silently — it would still
        # pass, on zero.
        for _e in produced:
            self.act_of.setdefault(_e.id, a)        # an answer given in the sitting is its speaker's (`_replies`)
            # v9 FI-02 + FI-03 (`SM-3`, `ED-FI-0002`): WHAT THIS EVENT UNCOVERS, through the `inquiry`
            # role, dispatched by the Event's KIND (`seam.find_trail`; `rosters.yaml: inquiry_modules`)
            # for every Event THIS LOOP SEES (the fold's and `_contest`/`_grade`'s outputs; not an admit
            # refusal, not an after-the-fact replacement, not ENCOUNTER's) -- not from `_grade`, so no branch here names a verb, a
            # band or a kind: an unclaimed kind finds nothing, and an ungraded `finding.made` carries no
            # degree and `finding_terms` keys nothing for it -- the data decides. At RESOLVE, after the
            # act's fold, so the find reads the log as EARLIER days left it (the log gains a day's
            # Events only after RESOLVE returns, `loop/driver.py`). WITNESS deposits it.
            # ⚠ Reachable by a `research` only through a plant -- see `epistemic.trail_of`.
            # ⚠ LAYER 1 (`04` §A.2): see `seam/wrappers/fieldwork.py` (`self.findings` is a driver-held store).
            _found = find_trail(w, a, _e)
            if _found:
                self.findings[_e.id] = _found
        # ⚠ G4: NO LOOP FEEDS §27.3's ACCUMULATOR OFF THE SUCCESS EVENTS: it could not tell the
        # accumulator WHICH acts a site's total came from, which judging that total's write needs.
        # `_eff_work` stages its own delta through the gate instead (`World.stage`).
        out.extend(produced)
        # v17 M.D8: A WATCH IS FOLDED ON ITS FIRST DAY (how well he watches decides what he sees) and then holds him; one the rules turned away holds nobody.
        if a.form == WORK and a.verb == WATCH_CHANNEL and any(_e.degree is not None for _e in produced):
            _hold_to(self, w, token, a)

    # FIELDWORK: AND A PLAYER GOING ROUND A TOWN GOES ON ASKING, once what they had set out to do there is done
    for sc in (w.acts.scene(sid) for sid in dict.fromkeys(a.scene for a in acts if a.scene is not None)):
        if sc is None or not sc.visit:
            continue
        done = [(q, got) for q in sc.acts if q.verb == KIND_VERB[ASKED_KIND] and (got := [e for e in out if (x := self.act_of.get(e.id)) is not None and (x.id == q.id or x.prompt == q.id and x.actor != q.actor)])]
        may_press = not any(e.degree is not None and (x := self.act_of.get(e.id)) is not None and x.scene == sc.id and VERB_TABLE[x.verb].presses for e in out)       # an argument it held
        if self._follow is not None and self._follow(sc.actor) is not None:
            out.extend(_follow_ups(self, w, token, sc.acts[0], done, sc, may_press))
        elif may_press and sc.actor in w.persons and not held_in_place(w, sc.actor) and sc.actor not in getattr(self._host, "persons", ()):        # a player presses by their own choice
            me = interior_of(w.persons[sc.actor], w.tick, w.fixtures.claim_decay())
            q = next((q for q, got in done if (got[-1].kind == ASKED_ANSWERS[WILL_NOT_SAY] or q.payload.get(HINT_KEY)) and (PRESS, q.payload["subject"], q.payload.get(TOPIC_OPERAND) or q.payload["subject"]) not in self._realised.get(sc.actor, ())
                      and presses(me, q.payload["subject"], q.payload.get(TOPIC_OPERAND) or q.payload["subject"], sc.occasion, w.fixtures)), None)
            call, terms = next(((call, terms) for call, terms in _offers_at_hand(self, w, sc.actor).items() if presses(me, call.who, call.on, None, w.fixtures, terms)), (None, None)) if q is None else (None, None)
            out.extend(_press(self, w, token, q, sc.acts[0], sc) if q is not None else _have_out(self, w, token, call, terms, sc.acts[0], sc) if call is not None else ())

    # B08.05 (`RIVAL` 3): THE REASON AN ACT FOLDED WHERE IT DID RIDES ITS EVENTS -- the net of the precedence draw that placed it, as a read
    # (`Observation(actor, "precedence", net)`; `PRECEDENCE_STEM` is world-only, so WITNESS deposits no claim of it). Set once here, after the fold,
    # on every Event whose act was in a group, so no emission site below names it (§8: one writer).
    if precedence:
        for _i, _e in enumerate(out):
            _by = self.act_of.get(_e.id)
            if _by is not None and _by.id in precedence:
                # FIRST, not last: the readers of `Event.observed` take the last read as the one that decided the act (`loop/witness.py`,
                # `harness/decision_spread.py`, `harness/aperture.py`), and the precedence draw decided only the act's place.
                out[_i] = replace(_e, observed=(Observation(_by.actor, PRECEDENCE_STEM, precedence[_by.id]),) + tuple(_e.observed))

    # S27.3 / S32 rest 4: SUM ALL DELTAS, CLAMP ONCE. Clamping may not depend on arrival
    # order. Integer addition is associative and commutative, so this is order-independent
    # AS A FACT, not as a claim (S32/S48).
    #
    # ⚠⚠ G4: AND THIS IS WHERE F9 IS JUDGED FOR THE CHANGE `work` DEFERRED. The write names the
    # SITE and the gate compares its condition either side, so a sum the clamp eats entirely -- a
    # site at `condition_scale` worked up, deltas that cancel -- moves nothing and raises
    # `NoOpReceipt`. Every act that staged on the site then gets its refusal in place of its
    # provisional success (`_refuse_after_the_fact`): the site did not change, so no act changed
    # it. A site that is gone by now names an absent subject that stays absent, and refuses the
    # same way.
    scale = w.fixtures.get("condition_scale")
    for (rk, sid, fname), contribs in w.take_staged():
        if (rk, fname) != ("Site", "condition"):
            raise InstrumentDefect(
                f"a delta was staged on ({rk}, {fname}) of {sid!r}, and S27.3's accumulator "
                f"applies `(Site, condition)` only -- nothing here would ever land it")
        deltas = [d for _aid, d in contribs]
        total = sum(deltas)
        site = w.sites.get(sid)
        # ⚠ PLAN POSITION `24e`: THE UPPER BOUND IS THE WORKS' CEILING, NOT ONLY THE SCALE -- r2 `04`
        # §A.6.3, RULED: *"the ceiling is one more term in that one `min`"*, and `ceiling` returns the
        # scale when no works names the site. ⚠ `max(condition, ceiling)`, NOT r2's bare `ceiling`: the ceiling bounds
        # the RISE and never takes away what stands (a works declared on a standing fabric has 0 terms
        # ripe, ceiling 0, and r2's form would drop the fabric to 0 on the next staged delta).
        # Computed from the world BEFORE the sum, not from the deltas, so the clamp stays
        # order-independent AS A FACT (S32/S48): one bound per site, whatever order the acts staged in.
        hi = scale if site is None else min(scale, max(site.condition, ceiling(w, site)))

        def clamp_once(site=site, total=total, hi=hi) -> None:
            if site is not None:
                site.condition = max(0, min(hi, site.condition + total))
        # GO-10 (B41.03): the gate's two refusals of the summed write come back as a `Refusal` value (`gaps.py::refusal_of`).
        summed = refusal_of(lambda: w.write("condition", token, None,
                                            record_kind="Site", fieldname="condition", driver="Act",
                                            change=Change((Subject.entity("sites", sid),), clamp_once)),
                            (NoOpReceipt, "wrote nothing"), (NotYours, "not yours"))
        if isinstance(summed, Refusal) and summed.code == "wrote nothing":
            TRACE.decision(f"the summed write to a site moved nothing -> {sid}.condition",
                           "S27.3/F9",
                           chose=f"refuse every act that staged on it ({len(contribs)})",
                           alternatives=["let each act's provisional success stand (a success "
                                         "Event for a write that did not happen: F9)"])
            _refuse_after_the_fact(self, w, out, [aid for aid, _d in contribs])
        elif isinstance(summed, Refusal) and summed.code == "not yours":
            # H-143 (B03.76): the gate's refusal of the summed write refuses the staged acts as a
            # no-op does -- `04 §C`'s "a refusal emits, never raises".
            TRACE.decision(f"the summed write to a site was refused by the gate -> {sid}.condition",
                           "C.4",
                           chose=f"refuse every act that staged on it ({len(contribs)})",
                           alternatives=["raise NotYours (ends the season)"])
            _refuse_after_the_fact(self, w, out, [aid for aid, _d in contribs])
        TRACE.decision(f"clamping {sid}.condition", "S27.3",
                       chose=f"sum {deltas} = {total}, then clamp ONCE",
                       alternatives=["clamp per delta (arrival-order dependent)"])
    TRACE.step("RESOLVE", "leave")
    return out


def _put_off(self, w: "World", token: Token, a: Act, sc) -> list:
    """v17 M.D3: THE MEETING `a` ASKED FOR IS NOT HELD TODAY. On a no, `approach.refused` and nothing else; on another day, `approach.deferred`, and the meeting is written down
    (`World.booked`) with all that was to be done in it, for `loop/calendar.py::fall_due` to take up: copies, since the asking's own act is marked as no meeting held. The act itself is not folded.
    The day is moved past a sitting either of them has called since it was agreed (`world_q.clear_of_sittings`).
    Where one of them has died or left before the day of asking, `approach.lapsed`, and it is no one's no."""
    missing = missing_from(w, a.actor, sc.asked.who, sc.asked.at)       # what was done on an earlier day may have parted them: then nobody was asked, and nothing was said
    if sc.asked.said == LATER and not missing:
        season, day = world_q.clear_of_sittings(w, a.actor, sc.asked.who, sc.asked.when, sc.asked.days)
        w.write("booked", token, lambda: w.booked.append({"act": a.id, "asker": a.actor, "asked": sc.asked.who, "season": season, "day": day,
                                                          "days": sc.asked.days, "at": sc.asked.at, "acts": [replace(x) for x in sc.asked.acts],
                                                          "occasion": sc.occasion, "forgone": sc.forgone}),
                record_kind="Booking", fieldname="day", driver="Act")
    kind = APPROACH_LAPSED if missing else APPROACH_DEFERRED if sc.asked.said == LATER else APPROACH_REFUSED
    events = _act_events(self, w, a, (kind,), observed=lapse_reads(missing))
    for e in events:
        self.act_of[e.id], self._asked[e.id] = a, sc.asked.who
    if kind == APPROACH_REFUSED and sc.asked.for_birth:
        events += _for_birth(self, w, a)
    return events


def _for_birth(self, w: "World", a: Act, by_letter: bool = False) -> list:
    """ED-FA-0176: THE NO THAT SAYS WHY. Beside the no, that it was for the asker's birth: a deed of whoever said it, done to whoever was refused, seen by those who were there.
    `by_letter`: only where a written asking was answered so (`loop/deliberate.py::_settle_approaches`)."""
    if by_letter and not (isinstance(a.payload, dict) and a.payload.get(FOR_BIRTH_KEY)):
        return []
    events = _act_events(self, w, a, (BIRTH_REFUSED,))
    for e in events:
        self.act_of[e.id] = a
    return events


def _act_events(self, w: "World", a: Act, kinds, changes=None, degree=None,
                observed=(), ending=(), *, formed_by: Optional[str] = None) -> list:
    """THE ONE SHAPE OF AN ACT'S EMISSION: one Event per kind, its id `H(seed, tick, actor,
    "<kind>:<act id>")`. `_fold`'s `ev` is this with the act's degree and verdict bound; the
    accumulator's after-the-fact refusal (G4) is this with the success Event's, so a `work`
    refused at the accumulator is byte-for-byte the Event it would have been refused as at its
    own write. Extracted rather than copied: two constructions of one id scheme is §8's defect.

    ⚠ **THE OCCASION IS APPENDED HERE, FOR EVERY EVENT THE ACT EMITS, REFUSAL OR SUCCESS** (IN-50).
    Every Event cites `[a.id]` and then `_occasion_ids`, the antecedent Events of the Scene that
    carried the act, de-duplicated and in that order. §39.2 line 2 says `causes[]` NAMES THE ACTS,
    which is necessary and not sufficient: an Event naming only the act that emitted it leaves the
    walk stopping dead at every decision, and `R3` could never fire from a real run (`N3`). A
    REFUSED act chosen from a scene another person's act-Event occasioned keeps the edge to that
    person. `self` is the driver, for `scenes`; an act with no scene has no occasion and cites
    its own id alone. `formed_by` (`_fold`'s `formed`, `04` PART D row 52): an engine-formed act cites, after its own id, the act
    whose outcome formed it (the failed attack); its first cause is still its own, so `attribution.actor_of` names the guard.

    ⚠ SC-02 `23`, LOADER INVARIANT 7 AT EXECUTION (`04 §B.13 #7`, `F.20b`): *"the log accepts no other
    kind"* -- the fold may mint only a kind the DERIVED roster (`data/verbs.py::EVENT_KINDS`, the
    union of every emission column and `rosters.yaml: fold_kinds`) holds. A kind outside it is a
    body literal come back, and
    it raises before the Event exists rather than reaching a log that would carry it. Scoped to the
    FOLD'S Events: a probe's hand-built Event is appended by the probe (`H-220`)."""
    if not EVENT_KINDS.issuperset(kinds):
        undeclared = sorted(k for k in kinds if k not in EVENT_KINDS)
        raise InstrumentDefect(
            f"act {a.id!r} ({a.verb}) would emit Event kind(s) {undeclared}, which no emission column "
            "declares. 04 §B.13 #7 / F.20b -- the Event-kind roster is derived from every emission "
            "column (verb rows' `emits`/`emits_on_refusal`, `write_matrix.yaml`, `rosters.yaml: "
            "fold_kinds`); a definition living as a literal in a body is what ID-12 refuses.")
    occasion = self._occasion_ids(w, a)
    cited = list(dict.fromkeys([a.id, *((formed_by,) if formed_by else ()), *occasion]))
    # v17 S2: WHAT PROMPTED THE ACT (`state/attribution.py::prompt_of`). A deferred act folds twice; the first fold that finds one wins.
    if a.prompt is None:
        a.prompt = formed_by or (occasion[0] if occasion else None)
    return [Event(H(w.world_seed, w.tick, a.actor, f"{k}:{a.id}"),
                  k, list(changes or []), list(cited), w.tick,
                  degree=degree, observed=observed, ending=ending)
            for k in kinds]


def _refuse_after_the_fact(self, w: "World", out: list, act_ids: list) -> None:
    """G4: REPLACE, IN PLACE, THE PROVISIONAL SUCCESS OF EVERY ACT WHOSE DEFERRED WRITE MOVED
    NOTHING, WITH THE ROW'S REFUSAL.

    `work`'s success is provisional by construction: `_fold` emits it when the act STAGES a
    non-zero delta, and only `resolve()`'s summed write says whether the site moved. When it did
    not, each staging act's Events -- contiguous in `out`, because `resolve` extends one act's
    at once -- are replaced where they stand by `emits_on_refusal`, carrying what a refusal at
    the act's own write would carry: `[a.id]` plus the act's occasion ids as cause (both through
    `_act_events`, IN-50), no changes, the same degree and the same precondition reads. `act_of`
    follows the replacement, so WITNESS attributes the refusal to the act and nothing keeps
    pointing at an Event that never entered the log."""
    for aid in dict.fromkeys(act_ids):
        at = [i for i, e in enumerate(out)
              if getattr(self.act_of.get(e.id), "id", None) == aid]
        if not at:
            continue
        if at != list(range(at[0], at[-1] + 1)):
            raise InstrumentDefect(
                f"act {aid!r}'s Events are not contiguous in RESOLVE's output ({at}); "
                f"`resolve` extends one act's Events at once, so something interleaved them")
        a = self.act_of[out[at[0]].id]
        row = VERB_TABLE.get(a.verb)
        first = out[at[0]]
        # `WRITE_CLAUSE` (plan position `19`): the accumulator's write moved nothing, which is F9's
        # refusal one step later -- the same clause a declining effect refuses at.
        refusal = _act_events(self, w,
                              a, _demand_earned(w, a, row.refusal_for(WRITE_CLAUSE), False) or (FOLD_REFUSED,),
                              degree=_refusal_degree(row, first.degree), observed=first.observed)
        for i in at:
            self.act_of.pop(out[i].id, None)
            # v9 FI-03: a find keyed on a replaced Event would outlive it (WITNESS pops by the ids it
            # is handed, and this one never enters the log), so it goes with the Event.
            self.findings.pop(out[i].id, None)
        out[at[0]:at[-1] + 1] = refusal
        for e in refusal:
            self.act_of[e.id] = a


# ---------------------------------------------------------------------------
# ⚠ `stratum_of` LIVES HERE FOR THE SAME REASON `sense` LIVES IN `deliberate.py`: RESOLVE is its
# only caller, and leaving it in `driver.py` would make this module import the driver that imports
# it back.
# ---------------------------------------------------------------------------

def stratum_of(a: "Act") -> int:
    """An Act's resolution stratum: its verb table row's, by index into the `strata` roster.

    The verb table is where §27 puts the answer; a verb with no row (or none in `STRATA`) is `social`, the
    last stratum."""
    row = VERB_TABLE.get(a.verb)
    if row is None or row.stratum not in STRATA:
        return STRATA.index("social")
    return STRATA.index(row.stratum)
