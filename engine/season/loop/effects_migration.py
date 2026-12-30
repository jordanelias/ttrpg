"""`season.loop.effects_migration` -- travel and settlement: move, migrate.

Holds the presence/residence pair:
`move` re-homes `contain` alone; `migrate` re-homes `contain` AND `reside` on its two upper bands, `contain`
alone below them (he lodges), and `reside` alone for a man already standing in the destination.
v17 M.D1: A JOURNEY TAKES THE DAYS OF ITS ROAD. `_set_out` closes the traveller's live `contain` edge and writes `Person.under_way`; while it stands he is in no
place. `arrival` and `turning_back` are how it ends, and `loop/calendar.py::arrivals` asks both. `_relocate` re-homes at once: an arrival, a journey inside one
settlement, and `loop/effects_combat.py::_eff_march`, once per claimant it moves (an army has come up its road by then, `loop/encounter.py`). See `effects_shared.py`
for `effect_for`, `_operand` and the shared §10-ladder refusal `_decline_ascent`.
"""

from __future__ import annotations

from typing import Optional

from ..data.days import FIRST_DAY, day_after
from ..data.requires import Observation
from ..data.rosters import require_member, roster
from ..queries.world_q import AT_STEM, ancestry, arrival_entry, arrival_only, bears_arms, faction_holding, holder_faction_of, LIVED_IN_STEM, RESIDE_KIND, SETTLING_KINDS, has_room, home_of, held_in_place, ordered_to, place_of, residence_of, road_cards, road_days, route, enemy_on_road
from ..queries.world_q import governing_hold, hold_force, issuing_seat                     # B28.03: the seat he may sit in and the seat the writ was issued through
from ..queries.person_q import COMPLIANCE_DEFERRED
from ..state.carriers import OBEYED_WRIT, Tenure, Term, Underway, effort_of, is_clock_stage, put_off, subject_of
from ..state.gate import NO_CHANGE, Change, Subject, declined
from ..state.ids import H
from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from ..trace_log import TRACE

from ..data.verbs import VERB_TABLE, WRITE_OPTIONAL
from ..decision.budget import body_band_penalty
from .effects_shared import _decline_ascent, _new_oblige_term, _operand, _share, effect_for


# THE BANDS A JOURNEY IS WRITTEN BY, from the ladder's one owner (`dice_engine.DEGREE_LABEL`), never spelt here (`test_no_effect_names_a_band`).
_PARTIAL, _FAILURE = DEGREE_LABEL[Degree.PARTIAL], DEGREE_LABEL[Degree.FAILURE]
# The kinds a journey emits, off the rows (`verb_table.yaml`): on the day he leaves, on the day he is in the new place, and on the day he lives there.
SET_OUT, MOVED = VERB_TABLE["move"].emits_at(_FAILURE)
SETTLED = VERB_TABLE["migrate"].emits_at(DEGREE_LABEL[Degree.SUCCESS])[-1]
TURNED_BACK = "travel.turned_back"
#: B12a.16 (`H-525`): the arms of `Fixtures.arrival_report`, `rosters.yaml: arrival_reports`.
ARRIVAL_REPORTS = roster("arrival_reports")


def at_observed(mover: str, dest: str) -> tuple:
    """B22.07: the Observation an arrival's Event carries beside what it already carries -- `(mover, "at", dest)`."""
    return (Observation(mover, AT_STEM, dest),)


@effect_for("move")
def _eff_move(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§D4 / #353 §15.1: travel is a TENURE ALTER, owned by the traveller as the Tenure's subject.
    The old edge closes on the day he sets out and a new one opens on the day he arrives (`_set_out`, `arrival`); the destination rides on the payload where the act
    names one. ⚠ This is `H-63`: Part E's `writes:` names the three cells and never the values, so
    what a `move` DOES is stated here rather than in the table — one implementation owned by the
    resolver, which is the distinction §27.2 draws against a caller-supplied lambda.

    G4 -- WHAT IT NAMES: THE TRAVELLER, WHOLE -- and only the traveller, which is what it always
    reported. That is not an omission of the legs: a `contain` leg is owned by its subject and
    stored on the Person (S15.1), so the Person's digest -- the string the content hash folds for
    them -- carries the legs AND `under_way`, and a move moves it. Naming the two legs as well
    would put two receipts on every `travel.moved` that has always carried one, which moves a hash
    for a reason that is not a no-op. A traveller who is not a Person (a hand-built act; RESOLVE
    never folds one, `act.ineligible` stops it first) names an absent subject that stays absent,
    so the move is refused and the legs it opened are put back."""
    dest = _operand(a, "to")
    # ⚠ NO DESTINATION IS A REFUSAL, NEVER A SILENT SUCCESS (§42.2's polarity), and the guard is
    # `_operand`'s, the one owner: a `move` that fell through on a missing destination would close
    # every live leg and publish `travel.moved` for a move that did not happen.
    if held_in_place(w, a.actor):
        return _decline_custody(a, dest)
    # ⚠ A DESTINATION THE LADDER WILL NOT SEAT THE MOVER IN IS A BLOCKED TRAVEL, NOT A CRASH, and
    # this branch is `W-C`'s doing: once `move` carries a real `to`, a person can name any rung
    # their containment path reaches, and `contain.path` asks for a SHARED ANCESTOR -- which a
    # sibling has. So `move p_low -> p_mid` passed the precondition, `add_tenure` raised
    # `Forbidden` on the §10 ladder, and the season died. Declining here returns nothing changed,
    # so the fold emits `move`'s own `emits_on_refusal`. The rule itself is not re-implemented:
    # `World.contain_ascends` is the one owner and `add_tenure` still RAISES on it, because a
    # caller writing the edge directly is a bug where a person attempting the journey is not.
    if _arrival_only(w, dest):
        return _decline_ascent(f"a {a.verb}'s destination is reached only by a march's arrival -> {a.actor} into {dest!r}")
    if not w.contain_ascends(a.actor, dest):
        # ⚠ THE INSTANCE DETAIL SITS AFTER ` -> `, WHICH IS `report.py`'s CLUSTER KEY
        # (`d.what.split(" -> ")[0]`). Putting the actor and the destination in the prefix would
        # mint one register entry per pair and leave the label reading mid-sentence.
        return _decline_ascent(
            f"a move's destination is not up the §10 ladder -> {a.actor} into {dest!r}")
    # B12a.15 (`H-140`; ruling A-81 consequence 1): A MOVE TO WHERE THE MOVER STANDS IS NO JOURNEY. It would close his leg,
    # open an identical one, a digest move F9 reads as `travel.moved`. `_eff_migrate`'s decline of a
    # migration that changes no residence is the same shape; the formation side is B12b's, so this is the backstop.
    if home_of(w).get(a.actor) == dest:
        TRACE.decision(f"a move to where the mover already stands -> {a.actor} into {dest!r}", "H-140",
                       chose="change nothing, so the fold emits the row's refusal",
                       alternatives=["re-open the same leg under a new id (a digest move published as travel)"])
        return NO_CHANGE
    # ⚠ PLAN POSITION `19c`: WHAT A `move` LEAVES BEHIND IS THE MOVER'S `reside` EDGE -- it is not
    # touched here, so a traveller still lives where he lived (`_eff_migrate`'s docstring).
    return _journey(w, a, a.actor, dest, res) or NO_CHANGE


def _journey(w: "World", a: "Act", who: str, dest: str, res: "Resolution | None", settles: bool = False) -> Optional[Change]:
    """v17 M.D1: THE CHANGE THAT BEGINS A JOURNEY to `dest`, or, inside one settlement, that makes it there and then; `None` where the road is blocked: he does not start (X19).

    THE THROW IS THE ACT'S ONE DRAW, taken once whatever the length. v19 COURT: A LOST ONE COSTS NOTHING ON AN OPEN ROAD TO A MAN IN HEALTH -- he arrives on the day reckoned; one badly hurt, or crossing
    an enemy's land (`_delay_reason`), arrives a leg late and is told why. Nobody is sent home (V3, X19). Effort takes a day more per slot of it, as `decision/budget.py::days_taken` counts it
    [ASSUMPTION; Jordan to correct]."""
    days = road_days(w, place_of(w, who), dest)
    if days is None:
        TRACE.decision(f"a journey with no road open to it -> {who} into {dest!r}", "X19", chose="change nothing, so the fold emits the row's refusal",
                       alternatives=["set him out and turn him back (it would cost him days)"])
        return None
    if days == 0:
        return Change((Subject.entity("persons", who, earns=SETTLED if settles else MOVED, observed=arrived(w, who, dest)),),
                      lambda: _come_to(w, a.id, who, dest, settles), ending=_entry_of(w, a, place_of(w, who), dest))
    days += effort_of(a)
    why = _delay_reason(w, who, dest) if res is not None and res.degree == _FAILURE else None
    if why is not None:
        days += w.fixtures.get("days_per_leg_traveller")
    told = () if why is None else (Observation(who, LATE_STEM, why),)
    return Change((Subject.entity("persons", who, earns=SET_OUT, observed=told),), lambda: _set_out(w, a, who, dest, days, settles))


# D7: a lost throw delays only a rider under the health line that limits meetings (`body_band_penalty`), or on a road a letter of theirs could be taken on. They are told which.
LATE_STEM, WOUNDED_REASON, ENEMY_REASON = "journey.late", "wounded", "enemy land"


def _delay_reason(w: "World", who: str, dest: str) -> Optional[str]:
    """Why a lost throw would delay `who` on the road to `dest` (D7): they are under the line of health that already limits their meetings (`body_band_penalty`), or the road is one a letter of theirs could be
    taken on (`enemy_on_road`); `None` on an open road in good health."""
    if body_band_penalty(w.persons[who], w.fixtures) > 0:
        return WOUNDED_REASON
    found = route(w, place_of(w, who), dest)
    return ENEMY_REASON if found and enemy_on_road(w, who, found[0], (who,)) is not None else None


def late_by(w: "World", who: str, a: Optional[str], b: str, tick: int) -> tuple:
    """v19 ROADS: what `who` is told on arriving of the cards of season `tick` that made their road from `a` to `b` long: one read naming every reason (WITNESS keeps one a day), or none."""
    why = " and ".join(args["why"] for _cid, args in road_cards(w, a, b, tick=tick))
    return (Observation(who, LATE_STEM, why),) if why else ()


def _entry_of(w: "World", a: "Act", origin: Optional[str], dest: str) -> tuple:
    """F2 (A-68, A-70; B23.05's draw belongs to the ARRIVAL, not the verb): AN ARMED MAN'S `move` ONTO LAND ANOTHER FACTION HOLDS takes the entry draw
    `march`'s unopposed entry takes (`world_q.arrival_entry`, the one body, keyed on the act) on the day he arrives, and its `travel.moved` carries the reading (`Event.ending`):
    `aggression` occupies, `trespass` does not (`world_q.occupies`, `entry_reading`). He arrives either way. Asked only of a mover who goes armed
    (`bears_arms`) and did not set out from beneath `dest` (a march's `_not_yet_under`: a man in the town's own house enters nothing); the entrant is the
    faction he is committed to (`faction_holding`), none for an uncommitted man. `()` carries no reading."""
    if a.verb != "move" or holder_faction_of(w, dest) is None:                  # the cheap exits first: no holder, no entry; a man already beneath `dest` enters nothing; only then who goes armed (a tenure scan)
        return ()
    if dest in ancestry(w, origin) or not bears_arms(w, a.actor):
        return ()
    return arrival_entry(w, a.id, a.actor, dest, faction_holding(w, a.actor))


def _set_out(w: "World", a: "Act", who: str, dest: str, days: int, settles: bool = False, mustered: Optional[str] = None) -> None:
    """v17 M.D1: THE DAY HE LEAVES. His live `contain` edges close and `Person.under_way` holds the rest: he stands nowhere until `arrival` or `turning_back` ends it."""
    origin, begun = place_of(w, who), (w.tick, a.day or FIRST_DAY)
    by = tuple(r for r in route(w, mustered or origin, dest)[0][1:] if r in w.rungs)       # a town razed before he set out is a ruin on the road, and stops nobody
    _leave(w, who)
    w.persons[who].under_way = Underway(a, None, origin, begun, day_after(w.fixtures, begun, days), to=dest, by=by, settles=settles, mustered=mustered)


def _leave(w: "World", who: str) -> None:
    for t in w.tenures:
        if t.subject == who and t.kind == "contain" and t.until is None:
            t.until = w.tick


def _come_to(w: "World", act_id: str, who: str, dest: str, settles: bool) -> None:
    """He stands in `dest` from now, and lives there where he `settles`: his live `reside` edges close and a new one opens."""
    _relocate(w, act_id, dest, who)
    if settles:
        _settle(w, act_id, who, dest)


def _settle(w: "World", act_id: str, who: str, dest: str) -> None:
    for t in w.tenures:
        if t.subject == who and t.kind == RESIDE_KIND and t.live:
            t.until = w.tick
    w.add_tenure(Tenure(H(w.world_seed, w.tick, who, f"reside:{act_id}"), who, dest, "reside", since=w.tick))


def arrived(w: "World", who: str, dest: str) -> tuple:
    """What the Event of an arrival shows: that he is there, and, at `arrival_report` `on`, WHAT ARRIVING TEACHES HIM ABOUT THE PLACE (B12a.16, `H-327`; [ASSUMPTION; medium; Jordan to
    correct; revert: `arrival_report = off`]): its stores of `default_store_kind`, in the `requires` vocabulary (`stores:<kind>`), and `held_by`, whoever holds it
    (`world_q.governing_hold`; `None` where nothing at or above it is held, which WITNESS deposits nowhere). It rides the arrival's Event, so WITNESS gives it to that Event's
    witnesses, the traveller among them: no new kind, no new channel."""
    mode = w.fixtures.get("arrival_report")
    require_member(mode, ARRIVAL_REPORTS, f"arrival report {mode!r} is not in the roster", "H-525",
                   law="`stock_report`'s precedent: an unknown arm silently reading `off` would make a sweep of the arm report the control twice")
    there = at_observed(who, dest)
    if mode == "off" or dest not in w.rungs:
        return there
    kind, hold = w.fixtures.get("default_store_kind"), governing_hold(w, dest)
    return there + (Observation(dest, f"stores:{kind}", (w.rungs[dest].stores or {}).get(kind, 0)),
                    Observation(dest, "held_by", hold.subject if hold is not None else None))


def arrival(w: "World", who: str) -> Change:
    """v17 M.D1: THE DAY HE ARRIVES. Room is asked again where he goes to live: a place filled up since lodges him and does not house him, as a Partial `migrate` is lodged."""
    u = w.persons[who].under_way
    settles = u.settles and has_room(w, who, u.to, residence_of(w))

    def perform() -> None:
        w.persons[who].under_way = None
        _come_to(w, u.act.id, who, u.to, settles)
    return Change((Subject.entity("persons", who, earns=SETTLED if settles else MOVED, observed=arrived(w, who, u.to) + late_by(w, who, u.origin, u.to, u.begun[0])),), perform,
                  ending=_entry_of(w, u.act, u.origin, u.to))


def turning_back(w: "World", who: str, met: bool) -> Optional[Change]:
    """v17 M.D1 (X19): AN OBSTACLE ON THE WAY, or `None` while the road is open. There are two: a razing (a settlement of his route, or the place itself, is gone); and, for an army,
    an enemy's coming the other way that it meets today and gives way to (`met`; `world_q.gives_way`). He stands where he set out from again, and nowhere where that is gone too (`world_q.uprooted` finds him then)."""
    u = w.persons[who].under_way
    if u.to in w.rungs and all(r in w.rungs for r in u.by) and not met:
        return None

    def perform() -> None:
        w.persons[who].under_way = None
        if u.origin in w.rungs:
            _relocate(w, u.act.id, u.origin, who)
    seen = at_observed(who, u.origin) if u.origin in w.rungs else ()
    return Change((Subject.entity("persons", who, earns=TURNED_BACK, observed=seen),), perform)


# B28.03: THE KINDS A WON `comply` EARNS, off the row and its roster, never spelt here: the answer (`rosters.yaml: write_optional`'s `comply` line, the kind a decline is also
# answered by) for the obedience edge, and the journey's own kind beside it only for the traveller (B21.57), so an obedience that sends him nowhere emits no `travel.ordered`.
_ANSWERED = WRITE_OPTIONAL["comply"]
_ORDERED = tuple(k for k in VERB_TABLE["comply"].emits if k not in _ANSWERED and k != COMPLIANCE_DEFERRED)


@effect_for("comply")
def _eff_comply(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B21.57 (`IS-B3-FA-05`, CP-T09-08; ruling A-24): THE MAN'S GOING IS HIS OWN ANSWER. A `comply` on an ORDER whose content
    names a destination -- a `dispensation` whose `at` key is a Rung (`_eff_dispatch` mints it, `order_destination` reads it) --
    is the act that sends him, as `move` sends a traveller (`_set_out`): the order charges him the days of its road, and a day more for each slot of effort (v17 M.D1); a road that is blocked leaves him complying and staying. The sender's `dispatch` moved nobody.

    ⚠ A `comply` ON ANYTHING ELSE WRITES NOTHING, AND THAT IS LAWFUL: a writ that names no place (every `issue`, a dest-less
    order) is answered by the emission alone, as it was before this effect existed (`writes_note`: what compliance performs is
    the separate act the writ names). It declines (`NO_CHANGE`), and `rosters.yaml: write_optional` is what lets the fold read
    that decline as an answer given with nothing to perform, rather than as the refusal every other row's decline is. A
    destination he cannot go to declines the same way (`move`'s own refusals, asked of the same legs): in custody, a rung only
    an arriving army is placed at, one the §10 ladder will not seat him in, or the place he is already at. Declining there
    leaves him complying and staying, which is what a man who cannot go does; the refusal of a place outside the seat's
    purview is `_req_dispatch`'s, at the sender's act. G4: NAMES THE TRAVELLER, WHOLE, `_eff_move`'s one subject.

    B28.03 (S1-B §2): OBEYING IS DRAWN, AND A WON ANSWER IS AN OBEDIENCE OWED. The row is a `graded_tasks` task, so a lost draw folds to `compliance.failed`
    before this body (`loop/resolve.py::_fold`) and writes nothing: the writ still stands over him. At the three taking bands an `oblige` OPENS from him to the seat that issued it
    (`world_q.issuing_seat`), carrying `OBEYED_WRIT` (`Tenure.obeyed`: an obedience, not an oath, so `state/gate.py::sworn_seats` gives the seat none of his
    ground) and the band as `Tenure.degree`, for the writ's own term -- to its last clock stage's due tick, half of it at Partial (`_writ_term`). No edge opens
    for a seatless writ, a seat he holds himself, or a seat he already owes a live `oblige` (an oath or an obedience: one obedience at a time, and a sworn man owes the seat already). `"oblige"` is
    a literal here, so the opener walk (`data/verbs.py::_derive_openers_from_effects`) reads `comply` among its openers, and `stakes_ob["oblige"]` prices
    his draw (`sigma.py::_stakes_kind`). HIS `hold` ON THE WRIT IS NOT CLOSED (S1-B §2 closes it): the writ stays in his hand as the paper of the order, the tree's one owner of
    "already answered" is `world_q.writs_addressed`'s netting of an answered writ, and MATTER ripens a writ's stages only while someone holds it (`loop/matter.py`, "its winder is
    gone"), so a closed hold would stop the writ's own clock. [ASSUMPTION; medium; Jordan to correct; revert: this paragraph's writes, and the row back to `brute: own`.]"""
    if put_off(a.payload):
        return NO_CHANGE                # v17 M.D5: word sent back that it waits; the fold says so (`compliance.deferred`)
    writ = subject_of(a)
    rec = w.records.get(writ) if isinstance(writ, str) else None
    subjects: tuple = ()
    seat = issuing_seat(w, writ) if rec is not None else None
    sits = hold_force(w, seat) if seat is not None else None
    owed = (sits is not None and sits.subject == a.actor) or any(
        t.kind == "oblige" and t.subject == a.actor and t.object == seat and t.live for t in w.tenures)
    nt = None
    if seat is not None and not owed:
        nt = Tenure(H(w.world_seed, w.tick, a.actor, f"oblige:{seat}:{a.id}"), a.actor, seat, "oblige",
                    since=w.tick, degree=getattr(res, "degree", None), term=_writ_term(w, a, rec, res), payload={OBEYED_WRIT: writ})
        subjects += (Subject.edge(nt, _ANSWERED),)
    # Only an ADDRESSEE is sent by the order: the fold's `comply` cell asks a claim of the terms in the actor's own ledger, which every
    # witness of a proclaimed `dispatch` holds (B21.18), so the addressee test is asked here, `person_q.addressed_to`'s, the one owner.
    dest = ordered_to(w, a.actor, writ)
    days = None if dest is None else road_days(w, place_of(w, a.actor), dest)
    if days is not None:
        subjects += (Subject.entity("persons", a.actor, earns=(*_ANSWERED, *_ORDERED), observed=() if days else arrived(w, a.actor, dest)),)
    if not subjects:
        return NO_CHANGE

    def perform() -> None:
        if nt is not None:
            w.add_tenure(nt)               # the obedience he owes the issuing seat
        if days:
            _set_out(w, a, a.actor, dest, days + effort_of(a))
        elif days == 0:
            _relocate(w, a.id, dest, a.actor)
    return Change(subjects, perform)


def _writ_term(w: "World", a: "Act", rec, res: "Resolution | None") -> Optional[Term]:
    """B28.03 (S1-B §2): THE TERM AN OBEDIENCE IS OWED FOR -- to the writ's last clock stage's due tick (`is_clock_stage`: the stages `issue` winds and MATTER
    ripens), or HALF the ticks to it, never under one, at Partial (`effects_governance._provisional`'s reading of the band: `task_share` below 1). A writ with
    no clock stage still due owes the `oblige` term every opener mints (`_new_oblige_term`, `oblige_term`), halved at Partial. [ASSUMPTION: the writ's due
    ticks are its `stages` entries -- basis: S1-B §2's `evade` stage `(due, "answer:<pid>")` on `Record.stages`; revert: `_new_oblige_term` alone.]"""
    partial = _share(res) < 1
    dues = [st[0] for st in (getattr(rec, "stages", None) or ()) if is_clock_stage(st) and st[0] > w.tick]
    if not dues:
        return _new_oblige_term(w, a, partial)
    n = max(dues) - w.tick
    return Term(w.tick + (max(1, n // 2) if partial else n), a.id)


def _arrival_only(w: "World", dest) -> bool:
    """ED-IN-0306 phase 5: is `dest` a rung only an arriving army is placed at (`rosters.yaml: arrival_only_kinds`)?"""
    return arrival_only(w, dest)


def _decline_custody(a: "Act", dest: str) -> Change:
    """v9 SC-03a (#453 §10.4 step 3, K-53): A PERSON HOLDING A LIVE `detain` DOES NOT TRAVEL OR
    SETTLE -- the custody edge's first reader, shared by `move` and `migrate` because the journey is
    one (`_relocate`). Asked FIRST, before the ladder: a prisoner's road is closed whether or not it
    exists. Declines (`NO_CHANGE`), so the fold emits the row's own refusal: `move`'s FLAT
    `emits_on_refusal`, `travel.blocked` (a prisoner's journey IS blocked, the fact a witness learns;
    `move`'s refusal is its one `write` kind), and `migrate`'s `write`-clause refusal, `migrate.refused` (the only one of
    the two whose refusal is keyed per clause). ⚠ A person's OTHER acts are not refused by custody here: which
    acts a prisoner may still take (speak, petition, commit) is unruled, and #453 names only these
    readers. ⚠ AN [ASSUMPTION], STATED: the custody holds wherever the detaining seat is
    (`world_q.restrained` reads any live `detain`), so no destination is open to him."""
    TRACE.decision(f"a {a.verb} by a person in custody -> {a.actor} into {dest!r}", "SC-03a",
                   chose="change nothing, so the fold emits the row's refusal",
                   alternatives=["let him go (a prisoner walks out of custody)",
                                 "refuse only a destination outside the detaining seat's purview"])
    return NO_CHANGE


def _relocate(w: "World", act_id: str, dest: str, who: str) -> None:
    """HE STANDS IN `dest` FROM NOW: his live `contain` edges close and a new one opens. Called
    inside an effect's `perform` (or `arrivals`'s), so the gate observes every edge it writes. One body for `move`, `migrate`, an obeyed order and a `march`: a second copy of
    *what an arrival writes* would let the verbs disagree about it (§8).

    v9 IN-13 (#453 §9.6, the arrival): a won or unopposed `march` relocates EVERY claimant of its army through this body (`_eff_march`), so
    the edge's id keys on the MOVER (`H(seed, tick, who, "leg:<act>")`), never the actor: two claimants moved by one act get two edges.
    Whose edges a seat may re-home is the gate's `muster` basis, not this function's. B22.07: the rung he now stands in is `dest`, which the callers' Events say (`at_observed`)."""
    _leave(w, who)
    w.add_tenure(Tenure(H(w.world_seed, w.tick, who, f"leg:{act_id}"), who, dest, "contain", since=w.tick))


@effect_for("migrate")
def _eff_migrate(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """`RULINGS.yaml` RR-2 -- *"must be able to build hearths and accept people who move
    settlements"*; *"migration is a verb persons take"*. The migrant makes the journey (`_relocate`,
    `move`'s own body) AND settles at its end: his live `reside` edge closes and a new one opens to the
    destination, in one write.

    ⚠⚠ THE PRESENCE/RESIDENCE SPLIT, DECIDED HERE (plan position `19c`; `CLAUDE.md` §0 step 5 -- part
    1 `§5` routes it to architecture, not to Jordan). The split keeps `contain` as PRESENCE and adds `reside` as
    RESIDENCE, and `move` is defined by what it leaves behind: the `reside` edge.
      * WHY `contain` STAYS PRESENCE. It is ratified: `04_CODE_ARCHITECTURE.md` §B, *"LOCATION: ... its
        contain edge is where they are"*, and `ARCHITECTURE_V2.md` §D4, *"A person's location IS their
        contain Tenure"*. Every presence consumer reads it -- WITNESS's co-location, `share`, the larder
        ladder, `place_of` -- and `move` has executed as a re-homing across the corpus since `W-C`.
        Making `contain` the residence instead reverses two ratified
        sentences and re-reads every one of those consumers.
      * WHY A TENURE AND NOT A CLAIM. The plan offered *"a WITNESS-side deposit rule or a Tenure kind"*.
        The throttle decides it: RR-2's capacity bounds POPULATION, the fold must count the people who
        LIVE under a rung, and the fold reads the world, never a ledger (AX-2, bar the actor's own). A
        residence held only in ledgers cannot be counted; a population counted by presence would make
        the throttle bypassable by one `move`, which reaches the same `contain` edge unthrottled.
      * WHY A TENURE AND NOT A `Person` FIELD. A person's relation to a place is an edge (`04` §B names
        LOCATION by its edge; `ID-2`, one home per fact), owned by its subject and judged by the gate's
        F3 like every other; `Person.marks`, which once listed *residence*, was deleted for having no
        reader or writer (`ED-IN-0261`). NOT a flag on `contain` either: `Tenure.payload` is the remit
        grant's (`H-71`), and the home edge ENDS when its owner travels, so residence would be read off
        an ended edge.
      * WHY EVERY BUILDER MINTS ONE, rather than residence defaulting to presence for a person with no
        `reside`. With the default, every writer of `contain` would be a silent writer of residence
        (`CLAUDE.md` §0.1 pt 1), and the next effect that re-homes a person would re-home his house.
        So `world_q.residence_of` reads one edge kind and nothing else.
    `move`, `migrate` and MATTER then state the whole of the split: a `move` re-homes `contain` and
    leaves `reside`; a `migrate` re-homes both (by band, `_eff_migrate`'s body below); neither is a return.

    G3 -- EVERY EDGE IS THE ACTOR'S OWN (`T-m`): the `contain` legs and the `reside` edges are the
    migrant's, as subject, so the gate admits all four writes with no seat and NO NEW BASIS -- checked
    against `tenure_write_basis`'s bases rather than assumed: the closures are the owner's discretion,
    and an opening whose subject is the actor is `T-m`'s own case (it excludes a SEAT-hold, a term rewrite and, since SC-03a, a `detain`/`ban` -- none of them a `contain` or `reside`).

    G4 -- WHAT IT NAMES: THE MIGRANT, WHOLE, `move`'s reason: both edges are stored on the Person, so
    his digest carries them and his journey (`under_way`), and one receipt says a migration happened.

    DECLINES (`NO_CHANGE` -> the `write` clause's `migrate.refused`):
      * a destination the §10 ladder will not seat him in (`move`'s decline, the same owner);
      * a destination he ALREADY LIVES IN -- a migration that changes no residence is none, and
        re-opening the same residence under a new id would be a digest move F9 publishes as a
        migration (`H-140`'s shape, answered for this verb rather than left open);
      * A DESTINATION AT CAPACITY -- RR-2's throttle, and `capacity`'s first caller (plan `24d-ii`,
        which lands here). A NEWCOMER is refused where `population(dest) + his weight` would pass
        `capacity(dest)`; the refusal is the destination's, read at the destination only, as the
        plan instructs (*"throttled by `capacity` at the destination"*). A migrant who ALREADY lives
        under `dest` (settling from his hearth into its settlement) is no newcomer to it: he is in
        its population before and after, so the move grows nothing and nothing throttles it.
        ⚠ v10 REM-29: THE TEST IS `world_q.has_room` (one owner), and since REM-29 the row's `room`
        conjunct asks it at admission (the third conjunct, after `path` and `audience`), so the fold refuses a full rung there and the read rides
        the refusal for the migrant to learn; the fold asks it on the same world the effect then reads,
        so this decline answers only a caller that runs the effect without `_admits`.
        REJECTED: checking every ancestor too -- a newcomer to a hearth is a newcomer to its
        settlement, but a settlement's room is its hearths' room summed, and refusing a hearth
        with space because the town above is crowded would make the throttle a second, coarser
        census the ruling did not ask for; and throttling a `move` -- presence fills no house.
    A SETTLER MAKES THE JOURNEY A TRAVELLER MAKES, through `move`'s one body (`_journey`), at the same days: two verbs pricing one journey two ways would be the S defect
    (*calculations consistent in methodology*). He settles on the day he arrives, where the throw won whole; a man already standing in `dest` (lodged there before) settles that day."""
    dest = _operand(a, "to")
    if held_in_place(w, a.actor):
        return _decline_custody(a, dest)
    if _arrival_only(w, dest):
        return _decline_ascent(f"a {a.verb}'s destination is reached only by a march's arrival -> {a.actor} into {dest!r}")
    if not w.contain_ascends(a.actor, dest):
        return _decline_ascent(
            f"a migration's destination is not up the §10 ladder -> {a.actor} into {dest!r}")
    # S-R04.c6.01: A RUNG OF A KIND NOBODY SETTLES IN (`world_q.SETTLING_KINDS`, the roster `migrate`'s `Settlement` class forms on) IS REFUSED, and says so: the row's `room` reads a province's or the
    # realm's summed dwellings, so a hand-built act into the realm used to settle him there. Asked before `home`, which a computed act never reaches (the class is the stamper's).
    rung = w.rungs.get(dest)
    if rung is not None and rung.kind not in SETTLING_KINDS:
        return declined(Observation(dest, LIVED_IN_STEM, False))
    residence = residence_of(w)
    home = residence.get(a.actor)
    if home == dest:
        TRACE.decision(f"a migration to where the migrant already lives -> {a.actor} into {dest!r}",
                       "19c", chose="change nothing, so the fold emits the refusal",
                       alternatives=["re-open the same residence under a new id (a digest move "
                                     "published as a migration)", "treat it as a move"])
        return NO_CHANGE
    if a.actor not in w.persons:
        # Not a person: `act.ineligible` stops it before the fold, so only a hand-built act lands
        # here, and it has no weight to house -- `move`'s reading of the same case.
        return NO_CHANGE
    if not has_room(w, a.actor, dest, residence):
        TRACE.decision(f"a migration into a rung at capacity -> {a.actor} into {dest!r}",
                       "RR-2/24d-ii", chose="change nothing, so the fold emits the refusal",
                       alternatives=["admit him anyway (capacity bounds nothing)",
                                     "refuse at every ancestor as well (a second, coarser census)"])
        return NO_CHANGE
    # B22.08 (14-VM-A Edit 5): ONE DRAW, WRITTEN BY BAND. At Partial he makes the journey and is LODGED there, his `reside` edge untouched: he may settle from where he stands later. A lost
    # throw is late as `move`'s is, and lodges too: it cannot buy more than half a win does. [ASSUMPTION; medium; Jordan to correct]
    settles = res is None or res.degree not in (_PARTIAL, _FAILURE)
    if home_of(w).get(a.actor) != dest:
        return _journey(w, a, a.actor, dest, res, settles) or NO_CHANGE
    # `H-140`: A MAN ALREADY STANDING IN `dest` MAKES NO JOURNEY; he only settles, and a throw that would lodge him where he stands is `move`'s no-journey.
    if not settles:
        return NO_CHANGE
    return Change((Subject.entity("persons", a.actor, earns=SETTLED, observed=at_observed(a.actor, dest)),), lambda: _settle(w, a.id, a.actor, dest))
