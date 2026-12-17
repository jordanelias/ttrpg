"""`season.loop.effects_migration` -- travel and settlement: move, migrate.

Holds the presence/residence pair:
`move` re-homes `contain` alone; `migrate` re-homes `contain` AND `reside` in one write on its two upper bands, `contain`
alone on a Partial (he lodges), and `reside` alone for a man already standing in the destination. `_relocate`,
the journey the two share (the traveller's live `contain` legs close, a new one opens, and `dest` is
appended to `Person.travel_leg`), stays in this file; `move` and `migrate` call it, and since v9 IN-13
so does `loop/effects_combat.py::_eff_march`, once per claimant it moves. See `effects_shared.py`
for `effect_for`, `_operand` and the shared §10-ladder refusal `_decline_ascent`.
"""

from __future__ import annotations

from typing import Optional

from ..data.fixtures import ROUTE_PRICING_ON
from ..data.requires import Observation
from ..data.rosters import JOURNEY_VERBS
from ..queries.person_q import addressed_to
from ..queries.world_q import AT_STEM, DETAIN_KIND, ancestry, arrival_entry, arrival_only, bears_arms, faction_holding, holder_faction_of, LIVED_IN_STEM, RESIDE_KIND, SETTLING_KINDS, has_room, home_of, leg_points, order_destination, place_of, residence_of, restrained
from ..queries.world_q import hold_force, issuing_seat                     # B28.03: the seat he may sit in and the seat the writ was issued through
from ..state.carriers import OBEYED_WRIT, Tenure, Term, is_clock_stage, subject_of
from ..state.gate import NO_CHANGE, Change, Subject, declined
from ..state.ids import H
from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from ..trace_log import TRACE

from ..data.verbs import VERB_TABLE, WRITE_OPTIONAL
from .effects_shared import _decline_ascent, _new_oblige_term, _operand, _share, effect_for


# B22.08 (14-VM-A Edits 1, 5): THE BANDS A JOURNEY IS WRITTEN BY, from the ladder's one owner (`dice_engine.DEGREE_LABEL`), never spelt here (`test_no_effect_names_a_band`).
_OVERWHELMING, _PARTIAL, _FAILURE = DEGREE_LABEL[Degree.OVERWHELMING], DEGREE_LABEL[Degree.PARTIAL], DEGREE_LABEL[Degree.FAILURE]
# The times `dest` is appended to `Person.travel_leg` at a band (`_relocate`'s `legs`): Overwhelming costs the journey nothing next season, Partial arrives spent. `None` (no band: a
# bare call that runs the effect without the fold) and Success are the one leg the journey always laid.
_LEGS_AT = {_OVERWHELMING: 0, _PARTIAL: 2}


def at_observed(mover: str, dest: str) -> tuple:
    """B22.07: the Observation a journey's Event carries beside what it already carries -- `(mover, "at", dest)`."""
    return (Observation(mover, AT_STEM, dest),)


@effect_for("move")
def _eff_move(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§D4 / #353 §15.1: travel is a TENURE ALTER, owned by the traveller as the Tenure's subject.
    The old leg closes and a new one opens; the destination rides on the payload where the act
    names one. ⚠ This is `H-63`: Part E's `writes:` names the three cells and never the values, so
    what a `move` DOES is stated here rather than in the table — one implementation owned by the
    resolver, which is the distinction §27.2 draws against a caller-supplied lambda.

    G4 -- WHAT IT NAMES: THE TRAVELLER, WHOLE -- and only the traveller, which is what it always
    reported. That is not an omission of the legs: a `contain` leg is owned by its subject and
    stored on the Person (S15.1), so the Person's digest -- the string the content hash folds for
    them -- carries the legs AND `travel_leg`, and a move moves it. Naming the two legs as well
    would put two receipts on every `travel.moved` that has always carried one, which moves a hash
    for a reason that is not a no-op. A traveller who is not a Person (a hand-built act; RESOLVE
    never folds one, `act.ineligible` stops it first) names an absent subject that stays absent,
    so the move is refused and the legs it opened are put back."""
    dest = _operand(a, "to")
    # ⚠ NO DESTINATION IS A REFUSAL, NEVER A SILENT SUCCESS (§42.2's polarity), and the guard is
    # `_operand`'s, the one owner: a `move` that fell through on a missing destination would close
    # every live leg and publish `travel.moved` for a move that did not happen.
    if restrained(w, a.actor, DETAIN_KIND):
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
    # open an identical one and pad `travel_leg`, a digest move F9 reads as `travel.moved`. `_eff_migrate`'s decline of a
    # migration that changes no residence is the same shape; the formation side is B12b's, so this is the backstop.
    if home_of(w).get(a.actor) == dest:
        TRACE.decision(f"a move to where the mover already stands -> {a.actor} into {dest!r}", "H-140",
                       chose="change nothing, so the fold emits the row's refusal",
                       alternatives=["re-open the same leg under a new id (a digest move published as travel)"])
        return NO_CHANGE
    # ⚠ PLAN POSITION `19c`: WHAT A `move` LEAVES BEHIND IS THE MOVER'S `reside` EDGE -- it is not
    # touched here, so a traveller still lives where he lived (`_eff_migrate`'s docstring).
    # B22.08 (14-VM-A Edit 1): ONE DRAW, WRITTEN BY BAND -- the band decides what the one journey body writes. Failure turns him back
    # (one leg laid, nothing re-homed); every other band arrives, at the legs the band lays (`_LEGS_AT`).
    band = None if res is None else res.degree
    if band == _FAILURE:
        return _turned_back(w, a, dest)
    return Change((Subject.entity("persons", a.actor, observed=at_observed(a.actor, dest)),), lambda: _relocate(w, a, dest, legs=_LEGS_AT.get(band, 1)),
                  ending=_entry_of(w, a, dest))


def _entry_of(w: "World", a: "Act", dest: str) -> tuple:
    """F2 (A-68, A-70; B23.05's draw belongs to the ARRIVAL, not the verb): AN ARMED MAN'S JOURNEY ONTO LAND ANOTHER FACTION HOLDS takes the entry draw
    `march`'s unopposed entry takes (`world_q.arrival_entry`, the one body, keyed on the act) and its `travel.moved` carries the reading (`Change.ending`):
    `aggression` occupies, `trespass` does not (`world_q.occupies`, `entry_reading`). He arrives either way. Asked only of a mover who goes armed
    (`bears_arms`) and is not already beneath `dest` (a march's `_not_yet_under`: a man in the town's own house enters nothing); the entrant is the
    faction he is committed to (`faction_holding`), none for an uncommitted man. `()` carries no reading, so every Event of such a journey is what it was."""
    if holder_faction_of(w, dest) is None:                  # the cheap exits first: no holder, no entry; a man already beneath `dest` enters nothing; only then who goes armed (a tenure scan)
        return ()
    here = home_of(w).get(a.actor)
    if dest in ancestry(w, here) or not bears_arms(w, a.actor):
        return ()
    return arrival_entry(w, a.id, a.actor, dest, faction_holding(w, a.actor))


def _turned_back(w: "World", a: "Act", dest: str) -> Change:
    """B22.08 (A-81): A JOURNEY THAT FAILED THE DRAW lays one leg and moves nobody -- `travel_leg` is the one cell it writes (the road he walked, which `decision/budget.py` prices), and
    the Event is `travel.turned_back`, witnessed by those present. No `contain` edge closes or opens, so he stands where he did."""
    def perform() -> None:
        traveller = w.persons.get(a.actor)
        if traveller is not None:
            traveller.travel_leg = list(traveller.travel_leg) + [dest]
    return Change((Subject.entity("persons", a.actor, fields=("travel_leg",)),), perform)


# B28.03: THE KINDS A WON `comply` EARNS, off the row and its roster, never spelt here: the answer (`rosters.yaml: write_optional`'s `comply` line, the kind a decline is also
# answered by) for the obedience edge, and the journey's own kind beside it only for the traveller (B21.57), so an obedience that sends him nowhere emits no `travel.ordered`.
_ANSWERED = WRITE_OPTIONAL["comply"]
_ORDERED = tuple(k for k in VERB_TABLE["comply"].emits if k not in _ANSWERED)


@effect_for("comply")
def _eff_comply(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B21.57 (`IS-B3-FA-05`, CP-T09-08; ruling A-24): THE MAN'S GOING IS HIS OWN ANSWER. A `comply` on an ORDER whose content
    names a destination -- a `dispensation` whose `at` key is a Rung (`_eff_dispatch` mints it, `order_destination` reads it) --
    is the act that relocates him: `_relocate(w, a, dest, mover=a.actor)`, `move`'s one journey body, which closes his live
    `contain` legs, opens one to the destination and appends it to his `travel_leg` (the leg `budget`'s distance penalty
    reads), so the order charges him the journey. The sender's `dispatch` moved nobody.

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
    dest = order_destination(w, writ) if rec is not None and addressed_to(rec.subject_matter, a.actor) else None
    goes = not (dest is None or restrained(w, a.actor, DETAIN_KIND) or _arrival_only(w, dest) or dest == place_of(w, a.actor)
                or not w.contain_ascends(a.actor, dest))
    if goes:
        subjects += (Subject.entity("persons", a.actor, earns=(*_ANSWERED, *_ORDERED)),)
    if not subjects:
        return NO_CHANGE

    def perform() -> None:
        if nt is not None:
            w.add_tenure(nt)               # the obedience he owes the issuing seat
        if goes:
            _relocate(w, a, dest, mover=a.actor)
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


def _relocate(w: "World", a: "Act", dest: str, mover: "str | None" = None, legs: int = 1) -> None:
    """THE JOURNEY, `move`'s and `migrate`'s one body: the actor's live `contain` legs close, a new
    one opens to `dest`, and `dest` is appended to `Person.travel_leg` -- the movement in progress
    (`ARCHITECTURE_V2.md` §D4) that `loop/matter.py`'s travel pass ends at the next MATTER. Called
    inside an effect's `perform`, so the gate observes every edge it writes. One body because
    `migrate` is a journey too (a settler travels to his new home and pays the same distance penalty
    the season he goes), and a second copy of *what a journey writes* would let the two verbs
    disagree about it (§8). The leg's id is `move`'s.

    v9 IN-13 (#453 §9.6, the arrival): `mover` -- WHO makes the journey, the actor when omitted. A won
    or unopposed `march` relocates EVERY claimant of its army through this one body (`_eff_march`), so
    the leg id keys on the MOVER (`H(seed, tick, mover, "leg:<act>")`), never the actor: two claimants
    moved by one act get two legs, and a `move`/`migrate` (mover == actor) mints the id it always did.
    Whose edges a seat may re-home is the gate's `muster` basis, not this function's. B22.07: the rung he now stands in is `dest`, which the callers' Events say (`at_observed`).
    B22.08: `legs` -- how many times `dest` is appended to `travel_leg` (the journey's band: 0 Overwhelming, 1 Success, 2 Partial); `_eff_march` passes nothing and is unmoved."""
    who = a.actor if mover is None else mover
    # B12b.10 (`16_PESSIMIST_WR_A` edit 6; CP-T10-01): WHERE HE SET OUT FROM is read BEFORE his legs close (`place_of`, the one owner).
    origin = place_of(w, who)
    for t in w.tenures:
        if t.subject == who and t.kind == "contain" and t.until is None:
            t.until = w.tick
    w.add_tenure(Tenure(H(w.world_seed, w.tick, who, f"leg:{a.id}"),
                        who, dest, "contain", since=w.tick))
    # ⚠ THE DECLARED WRITE: `verb_table.yaml`'s `move` row names `(Person, travel_leg)` as its FIRST
    # write, and `decision/budget.py::budget`'s distance penalty reads `len(p.travel_leg)`. A declared write that
    # no effect performs is a lie the write matrix cannot catch, because the matrix gates writes
    # that HAPPEN.
    traveller = w.persons.get(who)
    if traveller is not None:
        traveller.travel_leg = list(traveller.travel_leg) + _legs(w, a, origin, dest) * legs


def _legs(w: "World", a: "Act", origin: "str | None", dest: str) -> list:
    """B12b.10 (`16_PESSIMIST_WR_A` edit 6; CP-T10-01): THE ENTRIES A JOURNEY APPENDS TO `Person.travel_leg`, ONE PER SCENE POINT OF ITS PRICE. `route_pricing` `off`
    (shipped): `[dest]`, today's one entry. `on`: `world_q.leg_points(origin, dest)` entries, each `dest` (the id is what the digest folds and the entry's
    length is all the budget reads: `len(travel_leg) * budget_leg_penalty`); a journey with no known start (`origin` None) or one `route` blocks reads the
    floor, one entry, as `geography.leg_price` does. ⚠ THE PRICE IS THE WORLD-SIDE `leg_points`, NOT `leg_price`: this body has the World, so a traveller who set
    out from a hearth is priced from the settlement he lives in (`ancestry`); `leg_price` is the floor 1 for him because `decision/` cannot walk it. Equal
    wherever both resolve a settlement rung (`test_leg_price_is_pure_and_equals_route_points`). ⚠ ONLY A `journey_verbs` ACT IS PRICED: a `march` relocates its army's claimants
    through this body too (`_eff_march`), but an army's march is not a person's journey and the chooser never prices it, so its movers read `[dest]` as at `off`."""
    if w.fixtures.get("route_pricing") != ROUTE_PRICING_ON or origin is None or a.verb not in JOURNEY_VERBS:
        return [dest]
    points = leg_points(w, origin, dest)
    return [dest] * (1 if points is None else points)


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
        Making `contain` the residence instead (and `travel_leg` the presence) reverses two ratified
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
    leaves `reside`; a `migrate` re-homes both (by band, `_eff_migrate`'s body below); neither is a return, and a leg ends at MATTER either way.

    G3 -- EVERY EDGE IS THE ACTOR'S OWN (`T-m`): the `contain` legs and the `reside` edges are the
    migrant's, as subject, so the gate admits all four writes with no seat and NO NEW BASIS -- checked
    against `tenure_write_basis`'s bases rather than assumed: the closures are the owner's discretion,
    and an opening whose subject is the actor is `T-m`'s own case (it excludes a SEAT-hold, a term rewrite and, since SC-03a, a `detain`/`ban` -- none of them a `contain` or `reside`).

    G4 -- WHAT IT NAMES: THE MIGRANT, WHOLE, `move`'s reason: both edges are stored on the Person, so
    his digest carries them and his `travel_leg`, and one receipt says a migration happened.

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
    A SETTLER MAKES THE JOURNEY A TRAVELLER MAKES, through `move`'s one body, and the distance penalty is the journey's,
    so two verbs pricing one journey two ways would be the S defect (*calculations consistent in methodology*). He settles
    with no leg laid only where no journey is made: an Overwhelming draw (`_LEGS_AT`), or a man already standing in `dest`
    (lodged there by an earlier Partial; B22.08 close, `H-140`'s backstop)."""
    dest = _operand(a, "to")
    if restrained(w, a.actor, DETAIN_KIND):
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
    # B22.08 (14-VM-A Edit 5): ONE DRAW, WRITTEN BY BAND. Failure turns him back, as `move`'s does. Partial LODGES him -- the journey is made (`_relocate`, two legs) and the `reside` edge is
    # untouched, which is a `move`; he may settle from where he stands next season. Overwhelming and Success settle him (`perform`), Overwhelming at no leg. [ASSUMPTION; medium; Jordan to correct]
    band = None if res is None else res.degree
    if band == _FAILURE:
        return _turned_back(w, a, dest)
    settled = [t for t in w.tenures if t.subject == a.actor and t.kind == RESIDE_KIND and t.live]
    legs = _LEGS_AT.get(band, 1)
    # B22.08 close (`H-140`, `_eff_move`'s backstop): A MAN ALREADY STANDING IN `dest` (lodged there by an earlier Partial) MAKES NO JOURNEY -- no leg closes and re-opens, no
    # `travel_leg` is laid; he only settles. A Partial that would lodge him where he stands is `move`'s no-journey, declined as `_eff_move` declines it.
    arrived = home_of(w).get(a.actor) == dest
    if arrived and band == _PARTIAL:
        return NO_CHANGE

    def perform() -> None:
        if not arrived:
            _relocate(w, a, dest, legs=legs)
        if band == _PARTIAL:
            return
        for t in settled:
            t.until = w.tick
        w.add_tenure(Tenure(H(w.world_seed, w.tick, a.actor, f"reside:{a.id}"),
                            a.actor, dest, "reside", since=w.tick))
    return Change((Subject.entity("persons", a.actor, observed=at_observed(a.actor, dest)),), perform)
