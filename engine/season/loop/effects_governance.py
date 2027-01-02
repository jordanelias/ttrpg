"""`season.loop.effects_governance` -- office/seat lifecycle: confer, establish, release, revoke,
pardon, convene, oblige, retain, requisition.

Holds every effect that opens or
closes a `hold`/`oblige` Tenure on an Office or Seat, schedules a sitting, or moves a requisition into a
seat's own treasury -- the governance slice of the verb table. `_closing` (`release`/`revoke`'s one
shared write) stays local here rather than in `effects_shared.py`: nothing outside this file's own
pair of openers calls it. See `effects_shared.py` for `effect_for`, `_operand` and the other
cross-file helpers this file's effects call (`_exercised_office`, `_new_oblige_term`, `_shift`).
"""

from __future__ import annotations

import math
from dataclasses import replace
from typing import Optional

from ..data.rosters import SUCCESSIONS, BINDS_BASES, FACTION_BY_PROP, RELEASABLE_KINDS, RESTRAINT_KINDS, RIG_KEY, RIG_LEVELS, SEAT_ROW_BY_ID, AMOUNT_SHARE_KEY, MOTION_QUORUM
from ..data.days import FIRST_DAY, day_after, season_days
from ..data.requires import Observation
from ..data.verbs import VERB_TABLE
from ..gaps import InstrumentDefect
from ..loop.predicates import KEEPS_KEY, TERM_KEY, office_founded_by, office_named_by
from ..queries import world_q
from .effects_shared import short_of, signed
from ..queries.inputs import VOIDED_STAGE
from ..queries.world_q import RESOLUTION_KIND, RESOLUTION_SEAT_KEY, BAN_KIND, DETAIN_KIND, DOCKET_ARRANGER, confirming_resolutions, restrained, unvoided_refusals, seat_faction, shut_to
from ..queries.world_q import hold_force, inherited_from      # B37p.03: the estate claim's one predicate (`_req_succeed` asks it first)
from ..state.carriers import Tenure, Term, in_custody, subject_of
from ..state.gate import (held_ruler, titles_held, CONCURRED_BASES, CONFIRMED_BASES, COUNTED_BASIS, NO_CHANGE, TENURE_CLOSED, Change, Subject, carried_seats, claim_titles, claimable_seats, last_dead_holder, may_claim, post_army, regency_ends,
                          has_revocation_disposal, may_appeal, passes_a_seat, revocation_disposal)
from ..state.ids import H

from .effects_information import _mint_document, _seat_rung, house_left
from .matter import _need
from ..data.rosters import chosen_by, given_by, is_stand_in
from ..queries.world_q import faction_props
from .effects_shared import (_decline_amount, _exercised_office, _new_oblige_term, _operand, _provisional_term, _scaled,
                             _share, _shift, effect_for, whole_amount)


def _provisional(res: "Resolution | None") -> bool:
    """B21.14 (BIND_C commit C3, "the bands"): IS THE SEAT TURNED OVER PROVISIONALLY? True where the act's band lands only part of
    its effect -- read through the one band table (`data/rosters.py::task_share`, so no band is named here): the middle band,
    Partial. An undrawn act (no degree) and the two full bands are not; Failure writes nothing (the rows' `writes:` are empty there),
    so the effect never runs at it."""
    return _share(res) < 1

# --- THE GOVERNANCE SLICE'S EFFECTS. `dispatch` DOES NOT MOVE A PERSON, IT TELLS ONE, and whether he goes is his own act
# (`L1` in one row, A-24): B21.57's `_eff_dispatch` below deposits the order as a document the man may answer, and his `comply`
# (`effects_migration.py::_eff_comply`) is what relocates him.

# v19 ROADS: what a caller is told whose named day their own reckoning of the roads allows and the court's does not.
TOO_SOON = "the day was set too soon for the journey, as the court reckons it"


@effect_for("dispatch")
def _eff_dispatch(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B21.57 (`IS-B3-FA-05`, CP-T09-08; rulings A-21, A-24): A DISPATCH IS AN ORDER DEPOSITED, NOT A MAN MOVED. It mints a
    `dispensation` -- `issue`'s one document, through `_mint_document`, the one mint -- drawn up at the seat's rung and held by
    the sender: `terms` the man ordered (the act's `subject`), `to` the same man as its ADDRESSEE, `at` the place he is sent to
    (the act's `dest`, `_req_dispatch`'s Rung inside the seat's purview; `None` for a muster, which names no place), `order` the
    act's `deed`, the order's kind, `about` whom one sent to see asks after (`_req_dispatch` refuses an order with none), `force` `None` (an order is not drawn: no contest sits on
    `dispatch`, `14_VERBS_BINDING_D` UNDECIDED (U2)). `rosters.yaml: proclaimed` lists `dispatch` beside `issue`, so WITNESS
    deposits its content to whoever learns it was given and the man answers it as he answers a decree: `comply` relocates him
    (`_eff_comply`), `evade / defy` withholds, and the recall occasion reads the second."""
    d = a.payload if isinstance(a.payload, dict) else {}
    man = subject_of(a)
    # mustering is done to the towns the commander would draw men from; the other deeds are done to nobody
    towns = sorted({t for c, *_ in world_q.levy_cohorts(w, man) if not world_q.barred_from_raising(w, world_q.faction_holding(w, man), c) and (t := world_q.settlement_at(w, world_q.lives_in(w.persons[c]))) is not None}) if d.get("deed") == "muster" else []
    return _mint_document(w, a, "dispensation", {"terms": man, "to": man, "at": d.get("dest"), "force": None, "order": d.get("deed"), **signed(w, a), "touches": towns, **({"about": d.get("about")} if d.get("deed") == "see" else {})}, _seat_rung(w, a))


def _declared_term(w: "World", a: "Act", off: "Office") -> "Optional[Term]":
    """THE TERM A `confer` DECLARES ON THE HOLD IT OPENS (IN-10 (b), #453 `:1382`/`:2071`; B21.01): the act's declared length
    where its payload names one (`predicates.TERM_KEY`), else the seat row's own `term:` (`offices.yaml`, through
    `SEAT_ROW_BY_ID`; a founded seat has no row and reads `None`), else `None` -- every computed act onto a row with no
    term, and every conferral before IN-10, so an untermed seat is what it was. A length `n` is `Term(w.tick + n, a.id)`,
    `_new_oblige_term`'s shape: matured at the MATTER barrier of tick `w.tick + n`, citing this act (AX-5), so a row's term is
    the default and the conferring act its author, not a second store. A declared length that is not a positive whole number
    is a CALLER defect, raised as `_operand` raises for a missing operand, never a guessed term (the row's own is refused at
    load, `data/rosters.py::_load_offices`; `_req_confer` refuses the act's before this runs, and this is its backstop)."""
    d = a.payload if isinstance(a.payload, dict) else {}
    n = d.get(TERM_KEY)
    if n is None:
        n = (SEAT_ROW_BY_ID.get(off.id) or {}).get(TERM_KEY)
    if n is None:
        return None
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise InstrumentDefect(
            f"a {a.verb!r} declares term {n!r}; a seat-hold's term is a positive whole number of "
            f"seasons (`Term.matures_at = tick + n`), and fabricating one would name a term nobody "
            f"declared")
    return Term(w.tick + n, a.id)


@effect_for("confer")
def _eff_confer(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """Seats an office: a new `hold` Tenure opens, and any prior holder's closes.

    ⚠ IT DOES NOT CALL `w.write`, AND IT DOES NOT MUTATE WHERE IT DECIDES: it returns a `Change` and
    the gate applies it (a nested `w.write` would be a write inside a write, which the fold
    refuses).

    G4 -- WHAT IT NAMES: THE EDGES, EACH WITH THE KIND IT EARNS. Every live `hold` on the office
    (`tenure.closed`) and the new one (`tenure.opened`), opened first. Each is an `edge` subject,
    judged by G3's diff: a closed hold's `until` moves, the new hold appears. So conferring onto an
    UNHELD office names no closure and earns no `tenure.closed`. It cannot be a no-op in practice
    -- the new hold always opens -- but if it were, it would refuse like any other.

    ⚠ G3 -- BOTH ITS WRITES ARE ON EDGES SOMEBODY ELSE OWNS, AND EACH IS DECLARED. The write gate's
    F3 clause (`state/gate.py::tenure_write_basis`) admits the conferee's new `hold` under the
    CONFERRAL basis -- `Act.via` names a seat the actor sits in whose purview reaches this seat,
    which declares a rostered conferral basis -- and the incumbent's closed `hold` under `T-o`, the
    seat's revocation basis exercised through the same `via` (or `T-m`, where the incumbent is the
    actor). Without them the gate raises `NotYours` and puts both edges back. `_req_confer` asks the
    same two predicates first, so the shipped fold refuses (and emits) before this ever runs."""
    # ⚠ THERE IS NO SILENT DEFAULT FOR `to`: seating the ACTOR whenever the act named nobody would
    # be the same class as `_eff_transfer`'s defaulted operands. A conferral onto nobody is a
    # malformed act, not a self-conferral. A computed `confer` names its office on `subject`
    # (`office_named_by`, formed on a vacant seat the question he answers carries) and its
    # conferee on `to` -- the row's `counterparty: to`, a person the conferrer knows or the
    # conferrer himself (D2, `counterparty_may_be_self`: an EXPLICIT self-conferral, named on
    # `to`, which this body seats like any other). `_operand` still raises for a hand-built act
    # naming none, but the fold's counterparty clause refuses that act first (`confer.refused`),
    # so the raise is only the backstop.
    obj, to = office_named_by(a), _operand(a, "to")
    if not obj or obj not in w.offices:
        return NO_CHANGE
    # v9 SC-03a (#453 §10.4 step 3, §8.1 Excommunication): A BANNED PERSON IS NOT SEATED. The
    # conferee holds a live `ban` (`world_q.restrained`, the restraint's one read), so the act
    # declines and the fold emits the row's refusal. An EFFECT decline and not `may_fill`: that
    # predicate decides the CONFERRER's authority through his seat, never the conferee's standing
    # (#453 K-53). B21.02: the ban bars only a seat within the banning seat's reach -- `restrained`
    # asked `at` `obj`'s rung [ASSUMPTION; medium; Jordan to correct; revert: drop the argument].
    if restrained(w, to, BAN_KIND, at=w.offices[obj].rung):
        return NO_CHANGE
    # v11 CR-36 (B21c.04) step 4, THE DECLINE: a `nominated` seat is conferred only on a resolution the actor holds naming it and `to`, made
    # through another seat -- `_req_confer`'s `nomination` clause asked again, so an act that skipped the precondition seats nobody.
    if w.offices[obj].conferral in CONFIRMED_BASES and not confirming_resolutions(w, a.actor, a.via, obj, to):
        return NO_CHANGE
    closed = [t for t in w.tenures if t.kind == "hold" and t.object == obj and t.live]
    # IN-10 (b) (#453 §7.2/§9.6 `:1382`, `:2071`): A SEAT-HOLD MAY CARRY A TERM -- regency, the
    # term-limited seat. The term is the OPENING ACT's declaration (T-n, *'the opening act declares
    # the terms'*), read off the act as `create_record` reads its act-declared `stages`; MATTER
    # matures it and closes the hold under `T-n`, so the seat falls vacant when the term comes.
    term = _declared_term(w, a, w.offices[obj])
    # B21.14 (BIND_C edit 5): A PARTIAL CONFERRAL SEATS HIM PROVISIONALLY -- the hold opens with `_provisional_term` unless the
    # act or the seat's row declares a shorter one (the earlier maturity wins). At the control (`provisional_term` None) the
    # provisional term is none, so a Partial seats him exactly as a Success does.
    if _provisional(res):
        provisional = _provisional_term(w, a)
        if provisional is not None and (term is None or provisional.matures_at < term.matures_at):
            term = provisional
    nt = Tenure(H(w.world_seed, w.tick, to, f"hold:{obj}"), to, obj, "hold", w.tick, term=term)
    closed += [t for t in w.seat_holds(to) if obj in (given_by(t.object) or ())]      # ED-FA-0183: whoever now gives a post lays it down: a priest made cardinal leaves the parish

    army = [Tenure(H(w.world_seed, w.tick, a.actor, f"hold:{o}"), to, o, "hold", w.tick, term=term) for o in post_army(w, w.offices[obj])]     # v19 small offices: the army goes with the post

    def perform() -> None:
        for t in closed:
            t.until = w.tick
        w.add_tenure(nt)
        for t in army:
            w.add_tenure(t)
    # ⚠ PER-KIND. Conferring onto an UNHELD office closes nothing, and a flat list would make the
    # fold publish `tenure.closed` anyway -- a state change that did not happen (the
    # fabricated-`person.died` class). Each subject carries the kind it earns, and a kind no moved
    # subject earned is not emitted (`loop/resolve.py::_fold`).
    #
    # ⚠ `nt.id`, NOT `[obj, to]`: reporting the office and the new holder would read legibly, but
    # `_apply_write` mints a Receipt against THIS write pair's field (`Tenure.until`,
    # `verb_table.yaml`'s first `writes:` entry for `confer`) for every id an effect reports, so
    # `[obj, to]` would mint `(off_dicastery, set, Act, until)` and `(p_mid, set, Act, until)` --
    # Receipts asserting that an OFFICE and a PERSON each had a `Tenure.until` write, which did not
    # happen to either. That is the ID-9 class of defect ("an Event reporting a state change that
    # did not happen") in the Receipt rather than the Event. The Receipt must name what was
    # ACTUALLY written; H-71's others-half is closed at the READER instead -- see
    # `epistemic.claim_subjects`'s Tenure-lifecycle expansion, which turns a `tenure.opened`/
    # `tenure.closed` Receipt naming a Tenure into claims about the two entities that Tenure
    # connects, on the same read `_ch_document_key` already does. One reader rule serves `confer`,
    # `revoke` and `release` alike, rather than three effects each inventing their own legible id.
    return Change(tuple(Subject.edge(t, "tenure.opened") for t in (nt, *army))
                  + tuple(Subject.edge(t, TENURE_CLOSED) for t in closed), perform)


@effect_for("succeed")
def _eff_succeed(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v10 IN-61 (RS-27): THE HEIR'S CLAIM, ONE ACT, ONE WRITE. Opens the claimant's `hold` on EVERY vacant
    seat whose `successions` titles include one he holds (`state/gate.py::claimable_seats` -- the King
    who dies holding two such seats leaves both to one claim), then, where the seats are taken outright, closes
    his `hold` on each such title that exists to pass a seat (B21.16: `passes_a_seat`; a duke keeps his duchy).

    THE GATE ADMITS EACH EDGE BY NAME: the title's closure is `T-m` (his own seat-`hold`, laid down -- a
    pure closure, which `T-m`'s seat carve-out keeps), and each opened seat-`hold` is the CLAIM basis,
    licensed by that closure in the same write (`refuse_unauthored`'s second pass) -- or, where it is termed,
    by the title still held. Split across two writes an outright taking would be refused (no title ended in
    its write) -- so it is one. `_req_succeed` asked the
    same `may_claim` first; an act that skipped it opens nothing the gate would refuse, because a seat
    `claimable_seats` returns is one the gate's conjuncts admit.

    ⚠ THE `Tenure(..., "hold")` IS A LITERAL, DELIBERATELY: `data/verbs.py::_derive_openers_from_effects`
    reads the kind off this construction, so `succeed` joins `hold`'s openers and `world_q.endings_reached`
    credits a seat taken by claim as it credits one conferred. The grant (`Tenure.granted_acts`) is
    stamped by `World.add_tenure`, as for every seat-`hold`. Limits: one title deep -- a title it
    closes passes to nobody; the first valid claim wins (a later one finds the seat held)."""
    seat = _operand(a, "subject")
    if isinstance(seat, str) and seat not in w.offices:
        # B37p.03 (CP-T10-07, AM-F-02): THE ESTATE ARM. A Record or a Rung a dead man left (`World.estates`) is taken by exactly its heir while nobody
        # holds it (`world_q.inherited_from`, asked by `_req_succeed` first): one write opens the heir's `hold` (`give`'s shape, with no giver to
        # release -- the dead man's edge left with him, so the gate admits the heir's opening of his own non-seat `hold` under `T-m`). Untermed at
        # every won band: `_provisional_term` is a seat's. Offices stay on the `successions` route below.
        if inherited_from(w, a.actor, seat) is None:
            return NO_CHANGE
        nt = Tenure(H(w.world_seed, w.tick, a.actor, f"hold:{seat}"), a.actor, seat, "hold", w.tick)
        return Change((Subject.edge(nt, "succession.claimed"),), lambda: w.add_tenure(nt))
    if not isinstance(seat, str):
        return NO_CHANGE
    # ED-FA-0182: A SEAT WHOSE HOLDER OTHERS CHOOSE. Said before the day (no `MOTION_KEY`), this puts the actor's name among those who stand, and opens nothing. On the day it is the one chosen who takes the seat: the voices are written on the Date, which is what
    # licenses the opening (`gate.may_claim`), and every post of that house they had is laid down in the same write.
    did = a.payload.get(world_q.MOTION_KEY)
    chosen = world_q.by_voices(w, a)
    if chosen and did is None:
        d = next((d for d in world_q.choosings(w) if d["choosing"] == seat), None)
        if d is None or a.actor in d["standing"]:
            return NO_CHANGE
        return Change((Subject.entity("dates", d["id"], earns="succession.stood"),), lambda: d.update(standing=(*d["standing"], a.actor)))
    if chosen and w.dates[did].get("chosen") != a.actor:
        return NO_CHANGE
    voices = w.dates[did]["voices"] if chosen else {}
    # B21.16 (HAPPENINGS-B edit 3): ANY LISTED TITLE MAY CLAIM, and the claim is by the ones he holds (a title is a seat,
    # `check_successions`). Taking outright, it lays down each of those that exists only to pass a seat (`passes_a_seat`) and keeps the rest: a duke
    # who takes the throne keeps his duchy, a consort whose seat still carries a grant keeps hers. Every such title is the licence
    # of the opened seats (`tenure_write_basis`'s claim arm counts a title not laid down as still held). A kin heir claims by no title.
    mine = w.seat_holds(a.actor)
    seats = (seat,) if chosen else claimable_seats(w, a.actor, titles_held(w, a.actor))
    # B21.02: the ban is asked per seat opened, as `_eff_confer` asks it (`_req_succeed` asks only the named seat's rung)
    seats = tuple(s for s in seats if not restrained(w, a.actor, BAN_KIND, at=w.offices[s].rung))
    if seat not in seats:
        return NO_CHANGE
    # B21.14 (BIND_C edit 7): A PARTIAL CLAIM TAKES EACH SEAT PROVISIONALLY -- opened with `_provisional_term`, under the claim basis.
    # v17 L6 (ED-FA-0080) (verb design, change 5): A PROVISIONAL CLAIM KEEPS THE TITLE, so when the term lapses the heir can claim again; only a seat
    # taken outright lays it down. At the control the term is none, and a Partial is a Success.
    term = _provisional_term(w, a) if _provisional(res) else None
    ends = regency_ends(w, a.actor)         # v19: a regent's claim runs to the child's majority and no further
    if ends is not None and (term is None or ends < term.matures_at):
        term = Term(ends, a.id)
    if held_ruler(w, seat) is not None:     # the rule of somebody who is held is kept for them, and by nobody's title: it ends when they are free (`loop/matter.py`)
        seats, term = (seat,), Term(w.tick, a.id)
    else:
        seats = tuple(s for s in seats if held_ruler(w, s) is None)
    titles = {t for s in seats for t in claim_titles(w, s)}
    held = [t for t in mine if t.object in titles and (chosen or passes_a_seat(w.offices[t.object]))] if term is None else []
    opened = [Tenure(H(w.world_seed, w.tick, a.actor, f"hold:{s}"), a.actor, s, "hold", w.tick, term=term)
              for s in seats]
    # B32.33 (v14 D-26; c_succ BS-6 (a)): A LANDED CLAIM LEAVES ITS BEATEN RIVALS A GRUDGE -- every OTHER living holder of a `successions` title of a
    # seat this claim opens gets one stance row `(winner, -1.0, field_grudge_weight)`, the lost field's grudge (`loop/effects_combat.py`'s fold, H-148):
    # one grudge weight for a contest lost. Written only here, where the claim lands (a Failure band writes nothing). Enmity passing with the seat
    # (c_succ BS-6 (b), H-195) is not built. [ASSUMPTION; medium; Jordan to correct; revert: drop `rivals`.]
    # v19 SUCCESSION (CRT-002): WHAT THE DEAD HOLDER HELD GOES WITH THE SEAT (lands, the title deed, the house's army), in the same write and for the same term.
    dead = {d for d in (last_dead_holder(w, s) for s in seats) if d is not None}
    opened += [Tenure(H(w.world_seed, w.tick, a.actor, f"hold:{s}"), a.actor, s, "hold", w.tick, term=term)      # v19 DEPUTIES: the dead duke's own lord seat
               for d in sorted(dead) for s in carried_seats(w, d, seats) if s not in seats and not restrained(w, a.actor, BAN_KIND, at=w.offices[s].rung)]
    opened += [Tenure(H(w.world_seed, w.tick, a.actor, f"hold:{o}"), a.actor, o, "hold", w.tick, term=term)
               for o in sorted({o for d in dead for o in w.estates[d]["objects"]}) if (o in w.rungs or o in w.records) and hold_force(w, o) is None]     # a burned paper is in neither
    rivals = sorted({t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in titles
                     and t.subject != a.actor and t.subject in w.persons
                     and (t.subject in w.dates[did]["standing"] if chosen else any(may_claim(w, t.subject, w.offices[s], {t.object}) for s in seats))})     # v19: only a person who could have claimed is beaten (not a warded child, not officers a kin heir shut out)
    grudge = (a.actor, -1.0, w.fixtures.get("field_grudge_weight"))
    again = any(t.kind == "hold" and t.subject == a.actor and t.object in SUCCESSIONS for t in w.tenures)          # they have won the throne or its duchy before

    def perform() -> None:
        if chosen:
            w.dates[did].update(closed=True, taken=w.tick)
        for t in held:
            t.until = w.tick
        for nt in opened:
            w.add_tenure(nt)
        for pid in rivals:
            if not again or grudge not in (w.persons[pid].stance or []):          # v19 (CRT-056): one grudge for one winner, however many claims; a dislike they began with may look the same, and is none (ED-FA-0144)
                w.persons[pid].stance = list(w.persons[pid].stance or []) + [grudge]
    # ⚠ THE RIVALS' STANCE ROWS ARE WRITTEN IN `perform` AND NAMED BY NO SUBJECT. A person named on a Change earns the Event's kind and WITNESS deposits
    # `(person, succession.claimed)` for him under `claim_subject_rule: both`, which `holders_named` reads as his opening the seat (measured: the four beaten
    # rivals were claim subjects of the claimed Event). The grudge is private state, as `_eff_give`'s is not (its stance subject is the patient of a paired kind).
    # `succession.claimed`, the row's own kind, never `confer`'s `tenure.opened` (the row's `emits_note`:
    # a second emitter would dissolve `KIND_VERB["tenure.opened"]` and re-weigh every such claim).
    return Change(tuple(Subject.edge(nt, "succession.claimed") for nt in opened)
                  + tuple(Subject.edge(t, TENURE_CLOSED) for t in held)
                  + tuple(Subject.entity("dates", did, earns=kind) for kind, side in (("voice.for", True), ("voice.against", False)) if any((v == a.actor) == side for v in voices.values())), perform)


@effect_for("establish")
def _eff_establish(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """Founds an office, or changes an existing office's remit -- and in the SAME act re-stamps the
    grant on every live `hold` on it.

    `_req_establish` has already refused everything that would make the constructor raise, so the
    `Office` built here is the one it admitted; if it is built from an act that skipped the
    precondition, the constructor's raise is the backstop and is left loud. `None` (an operand
    missing) is `NO_CHANGE`, and the fold emits `establish.refused`.

    A NEW id: the office is stored as the precondition admitted it (who serves a seat is
    `world_q.establishment_of`, a Query over live `oblige` Tenures, which no `establish` writes). An
    EXISTING id: `remit_acts` is rewritten in place and nothing else is touched (the precondition
    refused any other difference). It earns `remit.changed` only if the remit actually moved.

    G4 -- WHAT IT NAMES: THE OFFICE (whole, as the content hash sees it) earning `office.established`
    or `remit.changed`, then every live `hold` on it earning `tenure.payload_set`. THE GATE DECIDES
    WHETHER THE WRITE HAPPENED, NOT THIS EFFECT: an equal remit leaves the office's digest where it
    was (no `remit.changed`), a hold already carrying this grant is not in the tenure diff (no
    `tenure.payload_set`), and an establish that moves neither is `NoOpReceipt` ->
    `establish.refused`.

    ⚠ THE RE-STAMP, AND WHY IT IS HERE AND ROUTED THROUGH `_grant_remit`. The grant on a `hold` is
    a SNAPSHOT (`Tenure.granted_acts`): a hand-mutation of `w.offices[x].remit_acts` reaches no
    sitting holder. The act that changes a remit re-stamps them, so the grant still changes only
    by an act while sitting holders are reached -- and a `hold` opened on this id before the office
    existed, which `_grant_remit` traced and stamped nothing for, gets its grant now. `force=True`
    is `_grant_remit`'s own overwrite, so the payload key keeps ONE writer (`CLAUDE.md` §8).
    `tenure.payload_set` is earned only by a Tenure whose payload was actually written, so an
    establish with no sitting holder -- or one whose holders already carry this grant -- does not
    publish it.

    ⚠ G3 -- THE RE-STAMP WRITES A SITTING HOLDER'S EDGE, AND IT IS DECLARED. A `hold` is its
    holder's (S15.1), so re-writing its grant is a Tenure write by a non-owner -- a fourth live one
    beside `revoke`, `confer` and `kill / wound`, which G3's plan text did not list. The gate admits
    it under the CONFERRAL basis (the seat exercised may fill this office, so it may re-grant it);
    `_req_establish`'s clause 5 asks that first. ⚠ `T-m` NEVER ADMITS RE-GRANTING A SEAT-HOLD, not
    even the actor's own (`state/gate.py::tenure_write_basis`): a sole holder re-stamping his own
    seat is the exploit that rule closes."""
    # v11 CR-25: the SAME reader `_req_establish` asks (the overlay keys, else the derivation from `subject` and
    # `Act.via`), so the precondition never admits an office this effect does not write.
    off = office_founded_by(w, a)
    if off is None:
        return NO_CHANGE
    # B21.09 (VB-A edit 13): THE FOUNDING IS DRAWN, AND ITS BAND SAYS HOW MUCH OF THE REMIT TAKES. The office is still built once, by
    # `office_founded_by`; this narrows the copy it writes to the first `ceil(n x share)` acts of the derived remit in authored order,
    # the share read through the one band table (`data/rosters.py::task_share`, so no band is named here): Partial founds with the
    # first half (`(n + 1) // 2`), Success and Overwhelming with all of it, an undrawn act (no degree) with all of it, as before.
    # Failure writes nothing (`verb_table.yaml`: its `writes:` is empty), so the effect never runs at it. No branch on an entity.
    # B21 close: ONLY A FOUNDING IS NARROWED. On an office that already exists a narrower copy would cut the sitting holders' grant
    # through the re-stamp below, a revocation outside `revoke`, B21.69's one verb and one draw for every cut; there the band
    # decides only whether the re-grant lands (Failure writes nothing), never how much of it.
    cur = w.offices.get(off.id)
    share = _share(res)
    if cur is None and share < 1:
        off = replace(off, remit_acts=list(off.remit_acts)[: math.ceil(len(off.remit_acts) * share)])
    holds = [t for t in w.tenures if t.kind == "hold" and t.object == off.id and t.live]

    def perform() -> None:
        if cur is None:
            w.offices[off.id] = off
        else:
            cur.remit_acts = list(off.remit_acts)
        for t in holds:
            w._grant_remit(t, force=True)
    return Change(
        (Subject.entity("offices", off.id,
                        "office.established" if cur is None else "remit.changed"),)
        + tuple(Subject.edge(t, "tenure.payload_set") for t in holds), perform)


@effect_for("release")
def _eff_release(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """`04 §A.3` row 14's generic closer: the actor ends a live edge they own.

    THE MIRROR OF EVERY OPENER AT ONCE, which is the point -- `04 §A.3` row 14 replaces *four
    closing verbs missing* with one, so `oblige`, `commit`, `tie`, `knot`, `succeed` and `hold`
    all end here rather than growing an antonym apiece. `01_AXIOMS.md:1121-1136` refuses the
    per-verb framing by name: *"Asking which verb ends an `oblige` is the wrong question… one
    sentence rather than four verbs."*

    ⚠ **A PERSON CAN NOW RESIGN AN OFFICE, AND THAT WAS A `T-m` VIOLATION IN THE TABLE, NOT THE
    DESIGN.** `hold` was closable only by `revoke`, which is `remit:revoke` -- so a seat could be
    taken from someone and never laid down. `registers/handoffs/architecture_meta_HANDOFF_NEXT.md` §2a: *"The design
    says a person may resign; the verb table does not let them. Fix the table, and do not re-open
    the design."* `hold` is in the domain for exactly this reason.

    ⚠ NO `w.write` HERE, AND NOTHING TO RELEASE IS A REFUSAL, NOT A RAISE (§E2: *failure emits,
    never raises*): the `Change` names no edge, the gate finds nothing moved, and `NoOpReceipt` is
    what emits `release.refused` -- through the one channel every effect shares.

    G4 -- WHAT IT NAMES: each live releasable edge the actor owns on `subject`, as an `edge`
    subject; the whole of what it writes. A closure always moves `until` (live means `until is
    None`), so a release that finds an edge is never a no-op, and one that finds none always is.

    ⚠ G3: `T-m` BY CONSTRUCTION, CONFIRMED RATHER THAN ASSUMED. The scan below closes only edges
    whose `subject` is the actor, so every write it makes is the owner's own and the gate admits it
    with no seat (`via=None`). `test_g3_release_is_the_owners_discretion_and_the_owners_only`
    observes both halves: the release admitted, and a write by the same actor on another's edge
    refused.

    v9 IN-11 (#453 §10.4 step 2, R-3 (b)) -- A CLOSED `commit` EARNS `commitment.ended`. `release`
    is the second closer of a `commit` (its domain), so the vow-break stays witnessable here: WHOLE-ACT
    earning -- when any edge it closes is a `commit`, every edge earns `tenure.closed` and `commitment.ended`. A release that
    closes no `commit` names each edge earning `tenure.closed` only, exactly as before; one that
    closes a `commit` names every edge it closes earning both (`rung.ceded` is earned only by land actually handed back),
    because the fold unions only NAMED kinds
    (`loop/resolve.py::_apply_write`) -- a `commit` edge earning nothing beside a `hold` edge
    earning `tenure.closed` would publish `tenure.closed` alone and drop the vow-break, and an
    utterer who committed to his own Proposition holds both edges on it."""
    subj = _operand(a, "subject")
    edges = [t for t in w.tenures
             if (t.subject == a.actor and t.object == subj
                 and t.kind in RELEASABLE_KINDS and t.live)]
    # Whole-act earning keyed on a tenure-kind literal: the data-driven form is a conditional-emission
    # column, which `04 §A.3` allows no seventh of; the same forced choice as `_fold`'s `CONFIDENCE_BROKEN`.
    ended = (TENURE_CLOSED, "commitment.ended")
    earns = ended if any(t.kind == "commit" for t in edges) else TENURE_CLOSED
    # v19 JOINING (ED-FA-0122): a house given up takes back its posts and its land in the same act
    houses = faction_props(w)
    laid, handed = house_left(w, a, [t.object for t in edges if t.kind == "commit" and t.object in houses])
    if not laid:
        return _closing(w, edges, earns)

    def perform() -> None:
        for t in (*edges, *laid):
            t.until = w.tick
        for t in handed:
            w.add_tenure(t)
    return Change((*(Subject.edge(t, "rung.ceded") for t in handed), *(Subject.edge(t, ended) for t in edges), *(Subject.edge(t, TENURE_CLOSED) for t in laid)), perform)


@effect_for("revoke")
def _eff_revoke(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """Unseats an office: the live `hold` closes. The mirror of `confer`, which is why the two are
    the pair that proves the slice — one opens what the other closes, on the same row.

    G4 -- WHAT IT NAMES: every live `hold` on the office, as an `edge` subject -- exactly what it
    closes. An office nobody holds names nothing, and the gate's `NoOpReceipt` emits `revoke.refused`.

    ⚠ G3: A `T-o` WRITE, AND `via` MUST BE PRESENT. The `hold` it closes is the incumbent's, so the
    write gate admits it only as `04 §C.2`'s third clause -- `Act.via` names a seat the actor sits
    in, and the target seat's revocation basis (ruling (3), `rung_above_same_faction`) admits THAT
    seat -- or `T-m` if the incumbent is the actor. A revocation with no seat is refused at the gate
    and the hold put back; `_req_revoke` asks the same `may_revoke` first. ⚠ F3 IS ASKED BEFORE F9,
    so a seatless revocation is `NotYours` -- never excused as a no-op.

    v9 IN-31 (H-100): WHAT THE REVOCATION COSTS THE MAN REVOKED, BY THE SEAT'S PROVENANCE. The seat's
    conferral basis selects it through `state/gate.py::REVOCATION_DISPOSAL`, the one owner (Jordan,
    2026-10-21: `appointed` -> a permanent `ban`; `elected`, `annex`, `None` -> nothing). A seat whose
    basis has no disposal (only a hand-mutated office reaches one; `_req_revoke` refuses first)
    is `NO_CHANGE` -- unreadable provenance never defaults to a cost. Where it is a `ban`, each man
    whose `hold` closes gets `ban : him -> Act.via` (*"person -> the excluding seat"*,
    `rosters.yaml: tenure_kinds`), except: the actor himself (his own closure is `T-m`, and `T-m`
    never admits an owner opening his own restraint, so a self-ban would refuse the resignation with
    it), a man already banned (one restraint is enough; his hold still closes), and a man no longer
    in the world. The kind is spelled LITERALLY so `data/verbs.py::_derive_openers_from_effects` reads
    `revoke` as a `ban` opener (`_disposal`'s precedent); any other disposal kind has no site here and
    opens nothing. The ban carries no term. Only `_eff_pardon` closes one (every live restraint of the subject whose object is
    `Act.via`, by a holder the dismissing seat's bench admits), so otherwise it lasts until his death (the cascade). The closed holds earn the row's one kind, `tenure.closed`, and the ban
    rides no Event (ORDERS/1, at the write below), so an
    appointed and an elected revocation emit the same Event, and the ban is no event of its own
    (`determine`'s precedent: its disposal edge earns only `matter.determined`). The write gate admits
    the ban under `T-o`, licensed by the closure in the same write (`refuse_unauthored`'s `revoked`).

    B21.69: WITH A `keeps` OPERAND IT IS A PARTIAL REVOCATION (below): the holder keeps his seat and the acts of his grant `keeps` names."""
    obj = office_named_by(a)               # B21.13: `office`, else the computed act's `subject`
    off = w.offices.get(obj) if isinstance(obj, str) else None
    if off is not None and not has_revocation_disposal(off):
        return NO_CHANGE
    closed = [t for t in w.tenures if t.kind == "hold" and t.object == obj and t.live]
    # v11 CR-37 (B21c.05) step 4, THE DECLINE: a seat whose revocation basis needs a carried motion (`CONCURRED_BASES`) is stripped only by an
    # actor holding a resolution naming it and its current holder, made through another seat -- `_req_revoke`'s `concurrence` clause asked
    # again, so an act that skipped the precondition strips nobody. A guard on the basis's membership, never a branch on its value.
    if off is not None and off.revocation in CONCURRED_BASES and not world_q.motion_carried(w, obj) and not any(
            confirming_resolutions(w, a.actor, a.via, obj, t.subject) for t in closed):
        return NO_CHANGE
    # B21.69 (`IS-B3-FA-07`, A-105): A REDUCTION IS A REVOCATION, DRAWN AS ONE. Where the act declares `keeps` (the acts the holder keeps), the bands that
    # unseat re-stamp each holder's grant to the acts of it he already carried that `keeps` names, in his own order -- never an act he did not have --
    # through `World._grant_remit`, the one writer of the grant, and close nothing: he stays seated, with less. A holder whose grant loses nothing is
    # not touched, so a `keeps` that names the whole grant writes nothing (`NoOpReceipt`, `revoke.refused`). The re-stamp is a `T-o` write of
    # the gate (`tenure_write_basis`: a payload change that drops an act), asked of the same `may_revoke`; no disposal is charged, for no one is unseated.
    # A Failure never reaches this effect (the row writes nothing): `revocation.resisted`, as for a whole strip. Each narrowed hold earns the row's
    # one kind, `tenure.closed` [ASSUMPTION; medium; Jordan to correct -- basis: `tenure.payload_set` is `establish`'s alone (`KIND_VERB`), and a second
    # emitter would unprice every `establish` deed, as `tenure.opened` would for `confer`; revert: add `tenure.payload_set` to this row's `emits:`].
    d = a.payload if isinstance(a.payload, dict) else {}
    if KEEPS_KEY in d and off is not None:
        keep = set(d[KEEPS_KEY])
        cut = [(t, tuple(x for x in t.granted_acts if x in keep)) for t in closed]
        cut = [(t, grant) for t, grant in cut if len(grant) < len(t.granted_acts)]

        def narrow() -> None:
            for t, grant in cut:
                w._grant_remit(t, force=True, acts=grant)
        return Change(tuple(Subject.edge(t, TENURE_CLOSED) for t, _ in cut), narrow)
    bans: list = []
    # B21.14 (BIND_C edit 6): A PARTIAL REVOCATION UNSEATS HIM WITHOUT THE DISPOSAL (`bans = []`) -- an unseating short of a completed
    # revocation, so the ruled cost is not charged [ASSUMPTION; medium; Jordan to correct -- basis: R4 §2 (BYZ_E conflict) takes
    # BIND_C's Partial; revert: drop `not _provisional(res)` below]. At Overwhelming and Success (and an undrawn act) it is charged.
    if off is not None and a.via in w.offices and revocation_disposal(off) == BAN_KIND and not _provisional(res):
        for h in dict.fromkeys(t.subject for t in closed):
            if h != a.actor and h in w.persons and not restrained(w, h, BAN_KIND, at=w.offices[a.via].rung):
                bans.append(Tenure(H(w.world_seed, w.tick, h, f"ban:{a.via}:{a.id}"), h, a.via,
                                   "ban", w.tick))
    if not bans:
        return _closing(w, closed)

    def perform() -> None:
        for t in closed:
            t.until = w.tick
        for b in bans:
            w.add_tenure(b)
    # ORDERS/1 (W5): THE BAN RIDES NO EVENT. Its object is the DISMISSER'S seat, so on the `tenure.closed` Event it expanded to
    # `(dismisser's seat, tenure.closed)` and hearers read that seat as empty. Where one subject names its kinds all must (H-141):
    # each closed hold names the row's kind, the ban `_UNTOLD`, which no column emits, so `loop/resolve.py::_fold` puts it on no
    # Event. The write still moves it and the gate still licenses it. So its receipt sits in no Event:
    # a reader of `Event.changes` sees the dismissal and not the ban.
    return Change(tuple(Subject.edge(t, (TENURE_CLOSED, TENURE_REVOKED)) for t in closed) + tuple(Subject.edge(b, _UNTOLD) for b in bans), perform)


#: v19 OWN DEED: A DISMISSAL'S OWN KIND, beside `tenure.closed` (which every closer of an edge shares and carries no value). A revocation that closes a hold earns both; one that only narrows a grant does not.
TENURE_REVOKED = "tenure.revoked"
#: ORDERS/1: the `Subject.earns` of an edge a write moves and no Event reports. A name no `emits:` column holds; never emitted.
_UNTOLD = "unannounced"


# v9 IN-12 step 5: THE KIND EACH CLOSED RESTRAINT EARNS -- the `pardon` row's `emits:` in its declared
# order (`detain` then `ban`, `verb_table.yaml`), read off the table so no kind is spelt here (`seize`'s
# `_SEIZED_RECORD, _SEIZED_RUNG` precedent).
_DETENTION_ENDED, _BAN_ENDED = VERB_TABLE["pardon"].emits
_RESTRAINT_ENDED = {DETAIN_KIND: _DETENTION_ENDED, BAN_KIND: _BAN_ENDED}
if set(_RESTRAINT_ENDED) != set(RESTRAINT_KINDS):
    raise InstrumentDefect(
        f"`pardon` names a closer kind for {sorted(_RESTRAINT_ENDED)}, and the restraints are "
        f"{sorted(RESTRAINT_KINDS)}: a restraint with no ended-kind would close and publish nothing")


@effect_for("pardon")
def _eff_pardon(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 5 (#453 §9.1, the `pardon` row): EVERY LIVE RESTRAINT the subject owns ON THE
    EXERCISED SEAT ENDS -- a `detain` (custody: `arrest`'s, or a bench's disposal) and a `ban` (a bench's
    disposal, or IN-31's revocation cost) whose OBJECT is `Act.via`. It is `revoke`'s shape -- a seat
    closing another's edge under a basis -- and never `release`'s (the prisoner's own edge he may not
    end himself, `RELEASABLE_KINDS`), and never an `oblige` (D-5: no obligee-side closer of an
    obligation, #453 §8.3): a pardon lifts custody and a ban, never service, and writes no verdict.

    v17 L6 (ED-FA-0080): THE SEAT'S OWN DECISION, NEVER DRAWN (the row is `brute: seat`), so the man pardoned has
    no say in it. It is formed on a restrained person; nothing yet gives a reason for mercy.

    THE CLOSURE BASIS (the entry's): `state/gate.py`'s `determination` closes a `detain`/`ban` only
    through the seat that is the edge's object, by a holder `may_determine` admits -- the row's `bench`
    conjunct asks that same predicate first, so the fold refuses what the gate would raise on. So a
    custody `arrest` opened on the ISSUING seat is pardoned by that seat's bench, not the arresting one.
    B24a.03 (CR-59, A-39): AND THE APPEAL'S -- a restraint on ANOTHER seat that `gate.may_appeal` admits to this one (its arrangement row's `appeal_to`
    names this seat's faction) ends too, the gate's `appeal` basis; the grounds are not asked here (B27's).

    EACH EDGE EARNS ITS OWN KIND (`_RESTRAINT_ENDED`): `detention.ended` for a custody, `ban.ended` for
    an exclusion, so one act ending both publishes both and a custody alone never an ended ban.
    DECLINES (`NO_CHANGE` -> `pardon.refused`, the `write` clause): the subject holds no live restraint
    that the exercised seat opened (`determination`) or that `may_appeal` admits it to close (v12 B24a.03,
    `appeal_to`), or no seat is exercised.
    G4 -- WHAT IT NAMES: each closed edge, which always moves (live -> closed)."""
    party, seat = _operand(a, "subject"), a.via
    if seat is None:
        return NO_CHANGE
    edges = [t for t in w.tenures if t.subject == party and t.kind in RESTRAINT_KINDS and t.live
             and (t.object == seat or may_appeal(w, a.actor, seat, t))]

    def perform() -> None:
        for t in edges:
            t.until = w.tick
    return Change(tuple(Subject.edge(t, _RESTRAINT_ENDED[t.kind]) for t in edges), perform)


def _closing(w: "World", edges: list, earns: "str | None" = None) -> Change:
    """`release` and `revoke`'s one write: close these edges at this tick, each named as an `edge`
    subject earning `earns` -- `None`, every kind the row declares (`revoke`'s one,
    `tenure.closed`), unless the caller narrows it (`_eff_release`: `tenure.closed` alone when no
    `commit` closes). One body because it is one write; the two effects differ only in WHICH
    edges, which is the whole of each."""
    def perform() -> None:
        for t in edges:
            t.until = w.tick
    return Change(tuple(Subject.edge(t, earns) for t in edges), perform)


@effect_for("convene")
def _eff_convene(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """Schedules a sitting: a Date comes due, with a ConveningCondition attached — Part E's two
    writes, both done by this one effect because the fold calls it once for the row.

    ⚠ A DATE IS A DICT HERE, not a class: `w.dates` is read as `d.get("due_at")` / `d.get("fired")`
    at CALENDAR.

    ⚠ WHAT THE SITTING THEN DECIDES IS `H-32` AND IS NOT HERE. `convene` puts a date on the
    calendar and stops, which is `L5`: a clock may not produce an outcome. `W7` is the item that
    makes the sitting decide.

    v17 M.D6: IT SITS ON A DAY, `when` (a season) and `day`, of this season or a later one. An act that names neither, or a season alone, sits on the earliest lawful day of it on which the
    caller has the days of a sitting free (`world_q.earliest_sitting`, `COURT_DAYS`) [ASSUMPTION; Jordan to correct: he weighs nothing else]; one that names a day before that, or one too near a season's end for a whole sitting, is refused.
    `called`, on the Date, is the caller and whom he calls; each hears of it as of any letter (`loop/post.py`).

    G4 -- WHAT IT NAMES: THE DATE, whole. Its id is `H(seed, tick, actor, seat, venue, day)`, so two sittings of one seat and place are two Dates, and a SECOND
    identical convening by the same person at the same venue through the same seat for the same day, or for no day where he has a court of that seat to come there already, finds the date
    already due when it says and already attached -- it moves nothing, and is `convene.refused`. Nothing moves a court once called: a different day is a second one.

    ⚠ THE VENUE RIDES `subject` NOW, NOT `venue` (plan position `18`/PROC-A, 2026-09-29; C-11,
    `21_RECONCILIATION.md:379`: *"subject already binds the rung"*). `w.dates[...]["venue"]` is
    the DATE'S own field name, unrelated to and unchanged by the act's payload key, and
    `corpus_run.py`'s hand-built dates still set it directly.

    v9 SC-01 FIRED-SLOT STEP (#453 pass-1 step 4; H-163 limit 2): THE DATE IS BORN WITH A HOLDER,
    THE SEAT THE CONVENER EXERCISED (`Act.via`) -- the `holder` key holds that SEAT ID, not a person. CALENDAR forms a docket slot only for a date with a
    holder (`loop/calendar.py`: a vacant date fires and lapses), so a date born without one forms no slot for `open_case` to
    fill. [ASSUMPTION; medium; Jordan to correct -- Jordan names another holder rule] No #453 step
    says who holds a convened date; W26's proof (`architecture/PLAN.md` W26, intent only) names the
    holder as what separates a sitting from a lapse, and the convener's seat is the one seat the act
    already carries. A convening with no seat (`via` None: a hand-built act; a computed `convene` is
    `remit:`-eligible and always carries one) gives a vacant date that lapses. Set at
    construction beside `venue` (neither is a Part D row; `due_at` and `fired` are), so a second
    identical convening still moves nothing. REVERT: drop the `holder` key -- every convened date
    fires vacant again and no computed slot forms.

    B24p.24 (V2 p2 §H, "the convening seat"): THE CONVENER ARRANGES THE SITTING WHERE HE RIGGED IT. A `rig` operand above 0 (a `rig_levels` member) is
    written on the Date beside `holder`, with the convener as its `arranger`, and `_eff_open_case` gives it to the item it fills this Date's slot with
    where the opener rigged none. [ASSUMPTION; medium; Jordan to correct -- basis: V2 p2 §H "the convening seat", "the body's presiding seat"; the
    convener arranges where the opener did not.] A convening that rigs nothing writes neither key, so every Date is what it was. A level outside the
    roster is declined (`convene.refused`). REVERT: drop the two keys; every sitting is arranged by its opener alone.

    B27.12 (VERD edit 2, C-17 head 1) -- A SITTING THAT COULD NOT DECIDE IS MARKED BY THE NEXT CONVENING OF ITS VENUE. A `determine` refused at its `bench` or `quorum` conjunct writes nothing (a refusal emits,
    `04` §C.4), so the mark is this act's: for each such refusal `world_q.unvoided_refusals` names at `venue` (a matter still docketed at a Date of the venue, whose case file carries no stage for that refused
    act), a `(tick, "voided", cause, refused act)` stage is appended to the case file, earning `matter.voided`, and the matter stays docketed (nothing here touches the docket: a sitting hears it again, v19 COURT the
    court this act calls where it lists the matter). The Date's own receipt earns `date.scheduled` BY NAME, so the one act is two kinds, each earned by what moved for it. A venue with no such refusal writes nothing more, and the act is as it was."""
    d = (a.payload or {}) if isinstance(a.payload, dict) else {}
    venue = d.get("subject")
    rig = d.get(RIG_KEY, 0)
    if isinstance(rig, bool) or not isinstance(rig, (int, float)) or rig not in RIG_LEVELS:
        return NO_CHANGE
    now, named = (w.tick, a.day or FIRST_DAY), d.get("when")
    called, listed = world_q.called_to(w, venue), tuple(world_q.waiting_matters(w, venue))      # v19 COURT (D2): the list is drawn when the court is called, and is who it calls
    lawful = world_q.earliest_sitting(w, a.actor, venue, now, called)
    if d.get("day") is not None:
        due = day_after(w.fixtures, (int(named if named is not None else w.tick), FIRST_DAY), int(d["day"]) - FIRST_DAY)      # a day past the season's end is one of the next
        if due[1] + world_q.COURT_DAYS - 1 > season_days(w.fixtures):
            return NO_CHANGE
        if due < lawful:      # v19 ROADS: a day the caller's own reckoning allows was set too soon by the court's: say so
            return short_of(a, TOO_SOON) if due >= world_q.earliest_sitting(w, a.actor, venue, now, called, knower=a.actor) else NO_CHANGE
    else:
        if any(not x.get("fired") and named in (None, x["due_at"]) and (x.get("caller"), x["venue"], x["holder"]) == (a.actor, venue, a.via) for x in w.dates.values()):
            return NO_CHANGE
        due = world_q.first_court_day(w, a.actor, max(lawful, (int(named), FIRST_DAY)) if named is not None else lawful, venue)
        if named is not None and due[0] != int(named):
            own = world_q.first_court_day(w, a.actor, max(world_q.earliest_sitting(w, a.actor, venue, now, called, knower=a.actor), (int(named), FIRST_DAY)), venue)
            return short_of(a, TOO_SOON) if own[0] == int(named) else NO_CHANGE
    did = H(w.world_seed, w.tick, a.actor, f"convene:{a.via or '-'}:{venue or '-'}:{due[0]}.{due[1]}")
    scheduled, voided = VERB_TABLE[a.verb].emits
    unmarked = unvoided_refusals(w, venue)

    def perform() -> None:
        # roster-exempt: MECHANISM -- a Date's own field names (`id`, `venue`, `holder`, `caller`, `called`, `arranger`, `rig`), the shape of the
        # carrier this line constructs, the class `state/carriers.py::Rung._DECLARED` is exempted for.
        date = w.dates.setdefault(did, {"id": did, "venue": venue, "holder": a.via})
        date["due_at"], date["due_day"] = due
        date["named_by"], date["named_at"] = a.id, now
        date["caller"], date["called"], date["list"] = a.actor, tuple(dict.fromkeys([a.actor, *called])), listed
        date["convening_attached"] = True
        if rig > 0:
            date[DOCKET_ARRANGER], date[RIG_KEY] = a.actor, float(rig)
        for file, cause, refused in unmarked:
            w.records[file].stages = [*w.records[file].stages, (w.tick, VOIDED_STAGE, cause, refused)]
    return Change((Subject.entity("dates", did, earns=scheduled), *(Subject.entity("records", f, earns=voided, fields=("stages",)) for f in dict.fromkeys(f for f, _, _ in unmarked))), perform)


@effect_for("motion")
def _eff_motion(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v19 MOTION: A MOTION AGAINST A HOLDER, OR FOR LEAVE. Brought (no `MOTION_KEY`), it is a Date like `convene`'s, holder None (no docket). PARLIAMENT'S (`world_q.for_parliament`: the throne, a post of the
    realm, leave to levy or give away land, the act's subject then the land, or the seat whose next holder a ruler would have named) waits for the one sitting day of the year (`next_sitting`) at the realm; its members, whoever presides and
    whoever it touches are written to. Any other is named at the post's seat of land, on the earliest day those called can ride in (`earliest_sitting`): the plot's members and those sworn to the post.
    On that day (`loop/calendar.py::fall_due`) this act COUNTS, and nothing is rolled. A plot's is counted by its mover, and coming is the vote; a cohort is one. Parliament's is counted by whoever presides, whether or not
    its mover is there: one vote a town (`votes_held`), by those who have heard of it and are no prisoners (`motion_side`), once it has been argued (`loop/resolve.py::_debated`; `res` is that sitting): what was said
    may move a voter. More for than against carries, where at least `rosters.yaml: motion_quorum` people voted. One against a king that no head of a house is behind, and the first that has one, leaves him the throne whatever the votes (`world_q.throne_held_over`);
    where most were against him that is its own news, `throne.censured`, and not a motion lost.
    CARRIED: a post of the realm is empty; on any other post a `resolution` names the post and the holder; leave is a `resolution` in the hand of whoever presides, naming the land and whoever asked (`consented`).
    Whoever is named to follow a ruler (ED-FA-0186) is told as `heir.named`, and nothing else is written; not named, nobody is, and everybody knows who voted how.
    FAILED: a plot's names go out (`epistemic.py`), and the holder keeps a grudge against its members and whoever voted for. Either way every member's word to the mover's plot ends.
    [ASSUMPTION; Jordan to correct: a carried motion licenses that tenure alone.]"""
    subject = _operand(a, "subject")
    scheduled, carried, failed, for_, against, grant, deny, emptied, censured, named = VERB_TABLE[a.verb].emits
    did = a.payload.get(world_q.MOTION_KEY) if isinstance(a.payload, dict) else None
    now = (w.tick, a.day or FIRST_DAY)
    if did is None and chosen_by(subject):      # ED-FA-0178: an empty seat's electors are called for the season after this one, as soon as they can all ride in
        if (subject, a.actor) not in world_q.choosings_owed(w):
            return NO_CHANGE
        venue, called = w.offices[subject].rung, tuple(world_q.electors(w, subject))
        due = world_q.first_court_day(w, a.actor, world_q.earliest_sitting(w, a.actor, venue, (w.tick + 1, FIRST_DAY), called), venue)
        did = H(w.world_seed, w.tick, a.actor, f"choosing:{subject}:{due[0]}.{due[1]}")
        # roster-exempt: MECHANISM -- a Date's own field names, a motion's, and the seat to be filled and who stands for it.
        day = {"id": did, "holder": None, "caller": a.actor, "choosing": subject, "standing": (), "seat": subject, "against": subject, "named_by": a.id, "named_at": now, "convening_attached": True,
               "venue": venue, "due_at": due[0], "due_day": due[1], "called": called}
        return Change((Subject.entity("dates", did, earns=scheduled),), lambda: w.dates.__setitem__(did, day))
    if did is None:
        leave = world_q.leave_open(w, w.persons[a.actor], subject, now) if world_q.needs_count(w, subject) else None
        heir = world_q.heir_to_name(w, w.persons[a.actor], subject, now) if subject in w.offices else None
        leave = world_q.NAMING if heir is not None else leave
        opened = (None, None) if leave is not None else None if subject not in w.persons else world_q.motion_open(w, w.persons[a.actor], subject, now)
        if opened is None:
            return NO_CHANGE
        seat, plot = opened
        new = {"holder": None, "caller": a.actor, "motion": plot or seat or subject, "seat": seat, "leave": leave, "against": subject, "behind": None if leave is not None else world_q.head_behind(w, w.persons[a.actor], subject), "named_by": a.id, "named_at": now, "convening_attached": True}
        if heir is not None:
            new["heir"] = heir
        if world_q.for_parliament(w, new):
            venue, due = next(r for r, g in w.rungs.items() if g.kind == world_q.REALM_KIND), world_q.next_sitting(now)
            chair = [t.subject for off in w.offices.values() if off.revocation in CONCURRED_BASES and (t := hold_force(w, off.id)) is not None]
            called = tuple(dict.fromkeys([a.actor, *world_q.members_of(w), *chair, *([heir] if heir is not None else []), *world_q.at_stake(w, new)]))
        else:
            venue = w.offices[seat].rung
            called = tuple(dict.fromkeys([a.actor, *world_q.plot_members(w, plot), *world_q.sworn_men(w, seat)]))
            due = world_q.first_court_day(w, a.actor, world_q.earliest_sitting(w, a.actor, venue, now, called), venue)      # a day they have free, as a court they call
        did = H(w.world_seed, w.tick, a.actor, f"motion:{new['motion']}:{due[0]}.{due[1]}")

        def name_day() -> None:
            # roster-exempt: MECHANISM -- a Date's own field names, `_eff_convene`'s, and the motion's: its plot, seat or land, the seat, the act leave is asked for, whom or what it is about, and the head it is brought for; `heir`, whom it would name.
            w.dates[did] = {**new, "id": did, "venue": venue, "due_at": due[0], "due_day": due[1], "called": called}
        return Change((Subject.entity("dates", did, earns=scheduled),), name_day)

    if did not in w.dates:
        return NO_CHANGE
    d = w.dates[did]
    seat, holder, of, parliament = d["seat"], d["against"], d["motion"], world_q.for_parliament(w, d)
    cast = world_q.votes_held(w) if parliament else {x: 1 for x in d["called"]}      # what each one's side counts for
    moved = {}      # v19 DEBATE: how far what was said brought each hearer toward the asker, at the weight every sitting's close gives it
    if res is not None:
        moved = {x: w.fixtures.get("track_step") * (track - began) for (x, track), (_, began) in zip(res.result["proceeding"].state.tracks, res.result["starts"])}
    votes = {x: side for x in cast if x in w.persons and world_q.motion_present(w, x, did) and (side := world_q.motion_side(w, x, did, moved.get(x, 0.0)))}
    cast = {x: cast[x] for x in votes}
    passed = len(votes) >= MOTION_QUORUM and sum(n if votes[x] == "for" else -n for x, n in cast.items()) > 0
    if passed and world_q.throne_held_over(w, did):      # the count went against the King and he keeps the throne: told as that, and no ordinary loss
        passed, failed = False, censured
    members = world_q.plot_members(w, of) if of in w.propositions else []
    words = [t for x in members for t in w.persons[x].tenures if t.kind == "commit" and t.object == of and t.live]
    record = f"rec:{a.id}" if d.get("leave") else world_q.motion_record(w, seat, holder)
    empties = passed and seat is not None and w.offices[seat].revocation == COUNTED_BASIS
    freed = [t for t in w.seat_holds(holder) if t.object == seat] if empties else []
    mint = None
    if d["leave"] == world_q.NAMING:      # ED-FA-0186: the count is itself the naming (`state/gate.py::named_heir`): no paper licenses an act
        carried = named
    elif passed and not empties and record not in w.records:
        mint = _mint_document(w, replace(a, payload={"record": record}), RESOLUTION_KIND, {RESOLUTION_SEAT_KEY: seat or holder, "to": [d["caller"] if d.get("leave") else holder]}, d["venue"], earns=carried)
    bans = []
    if freed and a.via in w.offices and revocation_disposal(w.offices[seat]) == BAN_KIND and holder != a.actor and not restrained(w, holder, BAN_KIND, at=w.offices[a.via].rung):
        bans = [Tenure(H(w.world_seed, w.tick, holder, f"ban:{a.via}:{a.id}"), holder, a.via, "ban", w.tick)]      # as a dismissal does: nobody hands the post straight back
    grudged = [] if passed or holder not in w.persons else [(x, -1.0, w.fixtures.get("field_grudge_weight")) for x in dict.fromkeys([*members, *(x for x, side in votes.items() if side == "for")]) if x != holder]

    def close() -> None:
        w.dates[did] = {**d, "votes": votes, "cast": cast, ("carried" if passed else "failed"): w.tick}
        if mint is not None:
            mint.apply()
        for t in (*words, *freed):
            t.until = w.tick
        for ban in bans:
            w.add_tenure(ban)
        if grudged:
            held = list(w.persons[holder].stance or [])
            if new := [g for g in grudged if g not in held]:
                w.persons[holder].stance = held + new
    marked = () if mint is not None else (Subject.entity("dates", did, earns=carried if passed else failed),)
    said = ((grant, "for"), (deny, "against")) if d.get("leave") else ((for_, "for"), (against, "against"))
    marked += tuple(Subject.entity("dates", did, earns=kind) for kind, side in said if side in votes.values())      # each side's Event names everyone on it (`epistemic.claim_subjects`)
    if any(g not in (w.persons[holder].stance or ()) for g in grudged):      # the holder's new grudge is a write of this act, and receipted
        marked += (Subject.entity("persons", holder, earns=failed, fields=("stance",)),)
    return Change((*(mint.subjects if mint is not None else ()), *marked, *(Subject.edge(t, emptied) for t in freed), *(Subject.edge(t, _UNTOLD) for t in bans), *(Subject.edge(t, carried if passed else failed) for t in words)), close)


@effect_for("oblige")
def _eff_oblige(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§E3 `oblige`: the actor takes a duty to a seat -- a new `oblige` Tenure opens, subject the
    actor, object the seat the act names (`Act.subject`). Plan position `17a` (r2 item 9, `03` §A.9:
    *"`@effect_for("oblige")`: mint the Tenure the row already declares"*). `oblige` is a
    `tenure_kinds` member and this effect is its opener (`resolvable_verbs()`), per its
    `writes: ["Tenure.since"]`.

    ⚠ `_eff_commit`'s SHAPE, EXACTLY -- the barest opener: no seat EXERCISED (`oblige` is
    `own`-eligible, `via` is `None`), no closure, no per-kind branch. The edge names the actor as
    its own subject and is admitted under `T-m` (`state/gate.py::tenure_write_basis`). The id salts
    on the object AND the act, `f"oblige:{seat}:{a.id}"` (`_eff_give`'s pattern, and `_eff_commit`'s):
    an actor who releases their `oblige` to a seat and re-obliges to the SAME seat within the same
    tick would otherwise mint the identical id as the now-closed one. `oblige` has no such path
    reachable today (untyped, chooser-unreachable), but the salt is one token.

    ⚠ `_req_oblige` ASKS FIRST (`ED-IN-0211`: opening a Tenure to a bare string naming no entity,
    `einhir_texts`, is what this effect must never do) --
    the subject is a seat, its `binds` admits the joiner, the actor does not sit in it, and no live
    `oblige` from him to it -- so by the time this runs there is nothing left to decline, and the
    edge it opens always moves (absent -> present), never a no-op.

    WHAT THE EDGE IS FOR: `queries/world_q.py::establishment_of` reads it (the seat's members, `ARCH
    §B.7` call 2), and through that the obligee channel (`epistemic._ch_post_remit`) -- an obligee
    standing at the seat holds what the seat does `inferred`. `release` ends it (`04 §A.3` row 14).

    ⚠ NOT FACTORED WITH `_eff_commit` ABOVE -- see its docstring: the two are `Tenure(..., kind,
    ...)` calls whose `kind` differs, and `_derive_openers_from_effects` needs that string literal
    visible at THIS call site to derive the opener roster. Read there for what was tried.

    ⚠ PLAN POSITION `17b`: THE EDGE IS OPENED WITH A DECLARED TERM, AND THIS IS THE ACT THAT DECLARES
    IT. `T-n` (`01_AXIOMS.md:1240`): *"So the opening act declares the terms"*; the retirement plan's
    G2: *"`oblige` Tenures carry a term (T-n) the paying act renews; unpaid terms mature and shrink
    the office's establishment"*. `matures_at` is `w.tick + oblige_term` (the fixture is the
    declared stand-in for a term a computed act cannot yet carry -- `H-159`, `record_stage_term`'s
    shape), and `declared_by` is THIS act, so an unpaid lapse at MATTER cites the oblige that wound
    it. Only `oblige` is given one: `commit`, `tie` and the rest carry `term=None`, which `04 §B.8`
    makes lawful (`term?`) and which no MATTER branch matures. The fixture's control arm `None`
    opens the edge with no term. A service nobody pays for ENDS -- which
    is `F.18`'s *"no economic pressure on any office"* answered, and `release` is still the obligee's
    own way out before then."""
    seat = _operand(a, "subject")
    # B25.04 (S2B §4): SWEARING TO A SEAT IS DRAWN, so the edge is opened AT THE BAND (`degree=res.degree`) and a PARTIAL oath is a probation: half the term, `oblige_term` (`H-159`,
    # the one owner) read and halved, never a second constant, and never under one season (a `0` would lapse at the very next barrier, `_provisional_term`'s own floor). The two full
    # bands open the whole term; Failure writes nothing (the row's `writes:` are empty there), so this body never runs at it. An undrawn act (no `res`: a hand-built one) is as before.
    term = _new_oblige_term(w, a, _provisional(res))
    nt = Tenure(H(w.world_seed, w.tick, a.actor, f"oblige:{seat}:{a.id}"), a.actor, seat, "oblige",
                since=w.tick, degree=getattr(res, "degree", None), term=term)
    return Change((Subject.edge(nt),), lambda: w.add_tenure(nt))


@effect_for("retain")
def _eff_retain(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """B21b.16 (CP-T09-07 (a), AM-F-15; `FA §3.3` S3): THE OFFER OF SERVICE, WON -- the person the act names on `to` swears to the seat the act is
    exercised through: a new `oblige` Tenure opens, subject HIM, object `a.via`, with `_eff_oblige`'s declared term (`oblige_term`; the edge, its upkeep
    (`_renewals`) and its lapse at MATTER are built). The offer was a draw on the counterparty (`contests: "a standing"`, the obstacle the social
    roll's, `rival_tie` and `opinion_of_faction` and `regard` among its terms); this body runs only on a band that writes, so a lost offer opens
    nothing and the row emits `retain.declined`. `arrest`'s shape: Partial opens the edge as Success does.

    ⚠ THE EDGE'S OWNER IS THE COUNTERPARTY, NOT THE ACTOR -- the one `oblige` opener where they differ. The precedent is `determine`'s disposal
    (`_disposal`: an `oblige` the party it binds owns, C-1, RULED A), and the gate's own basis for it is `state/gate.py::RETENTION` (`may_retain`: the
    actor sits in `via`, its grant carries `confer`, the edge is an OATH and not a bench's imposed one). The literal `Tenure(..., "oblige")` below is what
    `data/verbs.py::_derive_openers_from_effects` reads, so `retain` joins `oblige` and `determine` in `_OPENERS_FROM_EFFECTS["oblige"]` (and so in
    `stakes_ob`'s reading of what an act opens: sized 0 at `oblige`). `_eff_oblige`'s three declines are `_req_oblige`'s (`seat`, `binds`, `own_seat`,
    `one_edge`, `banned`), asked here of the retained man because the row's typed cell cannot say `not`: a decline is `retain.refused`.

    ⚠ A GUARD IS A RETAINER ALREADY AND IS NOT REACHED: the row's typed cell asks `individual` of `to` (`Person.is_cohort`), so a guard cohort
    (`boot/realm.py::seat_guards`, a population at `weight > 1` sworn to its principal's seat as a post) is never retained from the seat it guards for;
    this body also declines one, for a hand-built act."""
    to = _operand(a, "to")
    seat = a.via
    off = w.offices.get(seat) if seat else None
    p = w.persons.get(to)
    if off is None or p is None or to == a.actor or off.binds not in BINDS_BASES or p.is_cohort or is_stand_in(to):
        return NO_CHANGE
    if any(t.object == seat and t.live and t.kind in ("hold", "oblige") for t in p.tenures):
        return NO_CHANGE                                # he holds the seat, or is already sworn to it: one edge per pair
    if restrained(w, to, BAN_KIND, at=off.rung):
        return NO_CHANGE                                # a banned man serves no seat within the ban's reach
    nt = Tenure(H(w.world_seed, w.tick, to, f"oblige:{seat}:{a.id}"), to, seat, "oblige",
                since=w.tick, term=_new_oblige_term(w, a))
    return Change((Subject.edge(nt),), lambda: w.add_tenure(nt))


@effect_for("requisition")
def _eff_requisition(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """PLAN POSITION `19` -- A REQUISITION MOVES A RUNG'S STORES INTO THE REQUISITIONING SEAT'S TREASURY. A requisition
    moves a Rung's stores, and the rung IS the subject; the retirement plan's
    G2 names where it goes, *"treasury = `Rung.stores` at the office's own rung"* -- the rung of the
    seat the act exercises (`Act.via`), the same treasury `_renewals` pays upkeep OUT of. So a requisition is
    `transfer`'s shape with both sides fixed by the act's seat and subject rather than by the actor's
    home: `_shift` moves `amount` of `kind` from the requisitioned rung to the seat's rung, conserved.

    ⚠ `writes: [Rung.stores, Rung.stores]`, ONE PER SIDE, AND THAT IS A CHANGE TO THE ROW. It declared
    ONE, as `transfer` once did, and the W3 audit's lesson is that a one-sided write annihilates
    matter. The second pair is check-only (class, step, partition), like `transfer`'s.

    WHAT THE ROW'S PRECONDITION HAS ALREADY ASKED, SO THIS DOES NOT: the seat's purview reaches the
    requisitioned rung (`Basis`, `purview` -- which also refuses a rungless seat, so a seat that gets here
    has a treasury), and the rung holds `stores(subject, kind) >= amount` (`transfer`'s own form-2
    cell). §27.1's scarcity is that second conjunct read against the world THIS fold has left: two
    requisitions on one larder, and the second finds it short and emits `requisition.refused`.

    DECLINES (`NO_CHANGE` -> the row's `write` clause, `requisition.refused`): a side that is no rung --
    the hand-built act that skipped the precondition, `_eff_transfer`'s branch -- an amount that is not a
    whole number of units, at least one (`whole_amount`, H-306: a requisition of `0`, of a fraction or of a
    negative, after the band's share), and, through G4 rather than a line here, a requisition of a seat's own
    rung into itself (both sides one store: nothing moves, `NoOpReceipt`).

    G4 -- WHAT IT NAMES: BOTH RUNGS, requisitioned first, each whole and each earning `requisition.taken`, as
    `_eff_transfer` names its two. NOT a Tenure write, so F3 asks nothing of it: the seat's authority
    over the rung is the precondition's `purview` conjunct, and the gate never observes stores
    (`may_renew`'s docstring states the same split)."""
    # THE TREASURY IS THE SEAT'S RUNG AND NOTHING ELSE -- deliberately NOT `_seat_rung`, whose
    # fallback (`payload.rung`, else the actor) is where a DOCUMENT may be drawn up; matter requisitioned
    # through no seat, or a rungless one, has no treasury to go to, and the actor's own person-rung
    # is not one.
    seat = _exercised_office(w, a)
    src = w.rungs.get(_operand(a, "subject"))
    dst = w.rungs.get(seat.rung) if seat is not None and seat.rung is not None else None
    kind, amount = _operand(a, "kind"), _operand(a, "amount")
    if src is None or dst is None:
        return NO_CHANGE
    if world_q.walls_between(w, src.id, dst.id):
        return short_of(a, "a siege's walls stand between the two stores")
    if shut_to(w, _operand(a, "subject"), seat_faction(w, a.via)):      # v19 RISING: nothing is taken from a risen town
        return short_of(a, "the town has risen and gives its lord nothing")
    # B07.02 (18-A edit 5): "the share of `amount` taken" is the band's (`_scaled`; no band, or a full one, takes it all). GOODS/2 (W5): rounded UP, so a half success on one measure takes the one.
    amount = _scaled(amount, res, ceil=True) if isinstance(amount, int) else amount
    # THE STORE'S OWN BOOK (ruled by the coordinator, v19): whoever levies into a store reads it first, and takes no more than it is still short of -- another officer of the same store may have levied since he heard.
    if isinstance(amount, int) and isinstance(a.payload, dict) and AMOUNT_SHARE_KEY in a.payload:      # a levy a person formed for a want carries the share he chose
        short = _need(w, dst.id, kind) - (dst.stores or {}).get(kind, 0)
        if short <= 0:
            return short_of(a, "the store holds all that is asked of it")
        amount = min(amount, short)
    if not whole_amount(amount):    # H-306: a requisition of 0 (a share of none, Failure's) is declined here
        return _decline_amount("requisition", amount)
    # WHAT THE TREASURY NOW HOLDS rides the taking to the officer who made it (an act's reads are its actor's), so he wants that much less [ASSUMPTION; Jordan to correct].
    held = Observation(dst.id, f"stores:{kind}", (dst.stores or {}).get(kind, 0) + amount)
    return Change((Subject.entity("rungs", src.id), Subject.entity("rungs", dst.id, observed=(held,))),
                  lambda: _shift(src, dst, kind, amount))
