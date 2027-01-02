"""v19 SENTENCE: WHAT A VERDICT DOES FITS THE CHARGE, AND ONLY A WRONG IS CHARGED. The charge a case file names decides what a verdict opens (`offences.yaml`'s `civil`/`church` sentence, one reading:
`queries/world_q.py::sentenced_row`); the gravest wrong a man holds is the one charged; a wound traded in an accepted challenge is no wrong; a sentence of service comes with an
order to the man it binds and does not stop him swearing; a sentence of custody on a man the judge is not with makes him wanted and not held. Hand-built acts through the real fold, on U7-remit's world.
"""
from __future__ import annotations

from dataclasses import replace

from ..data.arrangements import ARRANGEMENTS
from ..data.matrix import WriteClass
from ..decision.options import opening_set
from ..data.rosters import is_warrant
from ..epistemic import Seen
from ..harness.probes import apparatus_receipt
from ..loop import resolve
from ..loop.driver import mint_token
from ..loop.effects_information import _court_for
from ..queries import world_q
from ..data.requires import VIA
from ..queries.person_q import held_cites, sentenced_deeds
from ..seam.wrappers import sigma
from ..state.carriers import Act, Claim, Event, Office, Question, Rung, Said, Tenure, Underway, View
from .test_u7_remit import _judge_no_ruler, DUKE, JUDGE, OPENS, PARTY, _act, _determine, _move, _fold, _kinds, _open, _world, _wronged

VICTIM = "p_other"
SEEN_HAND = dict(stratum="contested_physical", who=PARTY)


def _holds(w, holder, subject, kind, when=0):
    w.persons[holder].ledger.append(Claim(f"c_{kind}_{subject}_{when}", holder, subject, kind, True, when, "firsthand", 100, "own"))


def _saw_kill(w, holder, when=0):
    """`holder` saw `PARTY` kill `VICTIM`."""
    _holds(w, holder, VICTIM, "person.died", when)
    w.persons[holder].ledger.append(Claim(f"c_seen_{when}", holder, VICTIM, "seen", Seen(**SEEN_HAND), when, "firsthand", 100, "own"))


def _another_town(w):
    """A second town of the Duke's duchy, so that a person can be on their ground and not with them."""
    w.rungs["S2"] = Rung("S2", "settlement")
    w.add_tenure(Tenure("t_s2", "S2", "D", "contain", since=0))
    return "S2"


def _decide(row, said, *, present=True):
    """`PARTY` is charged `said` under `row` and the Duke rules; `present`: they stand with him. Returns the world and the live edges `PARTY` owns by kind."""
    w, d = _world(**JUDGE)
    _wronged(w, DUKE, PARTY)
    _move(w, PARTY, world_q.place_of(w, DUKE))
    opened = _fold(w, d, _open("oc", arrangement=row, said=said))
    assert _kinds(opened) == ["case.opened"], _kinds(opened)
    d.witness(mint_token(w, WriteClass.INTERIOR), opened)
    if not present:
        for item in world_q.docketed(w, PARTY):
            item[world_q.DOCKET_VENUE] = "D"   # filed at the Duke's court, as a case opened in play is (`_court_for`)
        _move(w, PARTY, _another_town(w))      # gone to another town of the duchy: still within the court, not with the judge
    out = _fold(w, d, _determine("dt"))
    ruled, = [e for e in out if e.kind == "matter.determined"]
    assert ruled.degree in OPENS, ruled.degree
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return w, d, {t.kind for t in w.tenures if t.subject == PARTY and t.live and t.kind in ("oblige", "detain", "ban")}


def _claims_of_ruling(w, who):
    return {c.subject for c in w.persons[who].ledger if c.predicate == "matter.determined"}


def _orders(w):
    return [(rid, r) for rid, r in w.records.items() if r.kind == "dispensation"]


def test_a_verdict_fits_the_charge():
    """A tribunal bars by itself. On a forgery, which the civil list sends to custody, it holds instead; CONTROL: on a charge that is no offence it bars as the row says. And the card the room is shown names
    the same kind the fold opens."""
    forged, confessed = Said(PARTY, "record.forged", True, 100, ()), Said(PARTY, "confession.made", True, 100, ())
    w, _, edges = _decide("tribunal", forged)
    assert edges == {"detain"}
    w2, _, control = _decide("tribunal", confessed)
    assert control == {"ban"}
    for row, said, stake in (("tribunal", forged, "detain"), ("tribunal", confessed, "ban")):
        w, d = _world(**JUDGE)
        _wronged(w, DUKE, PARTY)
        _fold(w, d, _open("oc", arrangement=row, said=said))
        _, card = sigma.proceeding_input(w, [DUKE, PARTY], verb="determine", subject=PARTY, topic=PARTY, effort=0, row=ARRANGEMENTS[row])
        assert card.stake == stake, (said.predicate, card.stake)


def test_custody_on_one_the_judge_is_not_with_is_a_warrant_and_not_a_prison():
    said = Said(PARTY, "record.forged", True, 100, ())
    w, _, edges = _decide("legal_trial", said, present=False)
    assert edges == set(), edges
    warrants = [r for _, r in _orders(w) if is_warrant("dispensation", r.subject_matter)]
    assert [r.subject_matter["terms"] for r in warrants] == [PARTY]
    assert not world_q.docketed(w, PARTY), "the matter is decided"
    assert _claims_of_ruling(w, DUKE) >= {PARTY}, "a witness holds that the man was ruled on"
    held, _, edges = _decide("legal_trial", said)                       # CONTROL: the same man, with the judge
    assert edges == {"detain"} and not [r for _, r in _orders(held) if is_warrant("dispensation", r.subject_matter)]


def test_a_sentence_of_service_orders_the_man_and_leaves_him_free_to_swear():
    said = Said(PARTY, "record.forged", True, 100, ())
    w, d, edges = _decide("arbitration", said, present=False)
    assert edges == {"oblige"}
    (rid, order), = [(i, r) for i, r in _orders(w) if r.subject_matter["terms"] == PARTY]      # the summons beside the case names the case
    assert order.subject_matter["to"] == [PARTY] and world_q.order_destination(w, rid) == "S"      # the judge's town: the person lives in another of the duchy
    assert rid in world_q.writs_addressed(w, w.persons[PARTY]), "they have the order to answer"
    sworn = _fold(w, d, _act("ob", "oblige", via=None, actor=PARTY, subject="off_duke"))
    assert len([t for t in w.tenures if t.kind == "oblige" and t.subject == PARTY and t.object == "off_duke" and t.live and t.sworn]) == 1, _kinds(sworn)
    answered = _fold(w, d, _act("cm", "comply", via=None, actor=PARTY, subject=rid))
    assert _kinds(answered)[0] in ("travel.ordered", "compliance.given"), _kinds(answered)


def test_the_gravest_wrong_held_is_the_one_charged():
    """The Duke holds a killing from an earlier season and a forgery newer than it: the case he is offered charges the killing. CONTROL: without the killing it charges the forgery."""
    for killed, kind in ((True, "person.died"), (False, "record.forged")):
        w, d = _world()
        _wronged(w, DUKE, PARTY)
        if killed:
            _saw_kill(w, DUKE)
        _holds(w, DUKE, PARTY, "record.forged", when=1)
        duke, fx = w.persons[DUKE], w.fixtures
        q = Question("q:charge", "need", (PARTY,), PARTY, classes=((PARTY, "Accusable"),))
        said = [c.operands["said"].predicate for c in opening_set(duke, View(duke.id, [], fx.get("view_k"), q), q, fx) if c.verb == "open_case"]
        assert said and set(said) == {kind}, (killed, said)


def _harm(w, verb, kind, actor, subject, to=None):
    """The log of a harm done by an act of `verb`, at tick 0: the act and the Event it caused."""
    w.acts.append(Act(id=f"a_{verb}", actor=actor, verb=verb, payload={"to": to} if to else {}))
    w.log.append(Event(f"e_{verb}", kind, [apparatus_receipt(w, subject, "body", "Person", "body")], [f"a_{verb}"], w.tick))


def test_a_wound_of_an_accepted_challenge_is_no_wrong():
    """A wound of an accepted challenge opens no case; the same wound of a fight does, and so does a death in a challenge."""
    cases = (("body.changed", "accept", True), ("body.changed", "fight", False), ("person.died", "fight", False), ("person.died", "accept", False))
    for kind, verb, excused in cases:
        w, d = _world()
        _holds(w, DUKE, VICTIM, kind)
        w.persons[DUKE].ledger.append(Claim("c_seen", DUKE, VICTIM, "seen", Seen(**SEEN_HAND), 0, "firsthand", 100, "own"))
        _harm(w, verb, kind, PARTY, VICTIM, to=VICTIM if verb == "accept" else None)
        out = _kinds(_fold(w, d, _open("oc", said=Said(VICTIM, kind, True, 100, ()))))
        assert out == (["case.refused"] if excused else ["case.opened"]), (kind, verb, out)


def test_what_a_charge_bears_on_is_its_offences_tag():
    """A judge who holds `justice` dear has that in the room of a forgery (`offences.yaml`'s tag); CONTROL: on a charge that is no offence nothing bears."""
    for predicate, expect in (("record.forged", 1.0), ("confession.made", 0.0)):
        w, d = _world()
        _wronged(w, DUKE, PARTY)
        _fold(w, d, _open("oc", said=Said(PARTY, predicate, True, 100, ())))
        inp, _ = sigma.proceeding_input(w, [DUKE, PARTY], verb="determine", subject=PARTY, topic=PARTY, effort=0, row=ARRANGEMENTS["arbitration"])
        judge, = [p for p in inp.room if p.id == DUKE]
        assert [b for c, t, _, b in judge.holds if c == "want" and t == "justice"] == [expect], predicate


def test_a_church_court_is_not_named_for_a_wrong_the_church_gives_no_sentence_for():
    """Wounding has no Church sentence: a Church seat that would try it is told so and no court is named. CONTROL: on a forgery the reason, if any, is another."""
    w, _ = _world()
    w.offices["off_duke"].faction = "Church of Solmund"
    none = "The church has no sentence for this."
    assert _court_for(w, _open("oc", arrangement=None), PARTY, "wounding") == (None, None, none)
    assert _court_for(w, _open("oc", arrangement=None), PARTY, "forgery")[2] != none


def test_a_plea_the_judge_has_ruled_on_waits_on_him_no_longer():
    """A complaint about a man is put to the Duke, docketed for him and ruled on. It waits on him until the ruling and not after, and it is off the docket."""
    w, d = _world(**JUDGE)
    _wronged(w, DUKE, PARTY)
    sent = _fold(w, d, _act("pt", "petition", via=None, actor="p_low", subject=PARTY, to=DUKE, **{"from": "Hh"}))
    d.witness(mint_token(w, WriteClass.INTERIOR), sent)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    assert world_q.docketed(w, PARTY) and world_q.petitions_held(w, w.persons[DUKE]) == (PARTY,), _kinds(sent)
    out = _fold(w, d, _determine("dt"))
    assert "matter.determined" in _kinds(out) or "matter.dismissed" in _kinds(out), _kinds(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert not world_q.docketed(w, PARTY)
    assert world_q.petitions_held(w, w.persons[DUKE]) == ()


def test_a_refused_order_is_the_refusers_wrong():
    """The Duke holds a paper ordering `PARTY` and that it was refused: the case he is offered charges `PARTY` with defying it. CONTROL: holding the refusal without the paper he knows of no one who
    refused, and is offered nothing."""
    for has_paper, expect in ((True, {"compliance.withheld"}), (False, set())):
        w, d = _world()
        duke, fx = w.persons[DUKE], w.fixtures
        duke.pursuits = {"stability": 1.0}      # one who holds a refusal against whoever made it
        _holds(w, DUKE, "rec:order", "compliance.withheld")
        if has_paper:
            _holds(w, DUKE, "rec:order", "content:dispensation")
            duke.ledger[-1].value = (("terms", PARTY), ("to", (PARTY,)))
        assert [c.id for c in held_cites(duke.ledger, PARTY) if c.predicate == "compliance.withheld"] == ([duke.ledger[-2].id] if has_paper else [])
        q = Question("q:charge", "need", (PARTY,), PARTY, classes=((PARTY, "Accusable"),))
        said = [c.operands["said"].predicate for c in opening_set(duke, View(duke.id, [], fx.get("view_k"), q), q, fx) if c.verb == "open_case"]
        assert set(said) == expect, (has_paper, said)


def test_a_seat_a_bench_gives_is_no_sentence():
    """A determination that gives a seat is not held against the one given it. CONTROL: the same claim of a determination with no seat told beside it is a sentence."""
    for given, held in ((True, 0.0), (False, -1.0)):
        w, _ = _world()
        duke = w.persons[DUKE]
        _holds(w, DUKE, PARTY, "matter.determined")
        if given:
            _holds(w, DUKE, "off_dicastery", "held_by")
            duke.ledger[-1].value = PARTY
        assert sentenced_deeds(duke, PARTY) == held, given
    w, _ = _world()      # an arrest on a day a seat came to him is still held of him: no arrest gives a seat
    _holds(w, DUKE, PARTY, "arrest.made")
    _holds(w, DUKE, "off_dicastery", "held_by")
    w.persons[DUKE].ledger[-1].value = PARTY
    assert sentenced_deeds(w.persons[DUKE], PARTY) == -1.0


def test_the_accused_knows_a_sentence_for_a_harm_and_a_dismissal_for_a_help():
    """ED-FA-0144 (`person_q.last_use`), in the accused's own memory after WITNESS, with word of the case itself taken out: the judge who sentences has harmed them, one who throws the case out has helped. CONTROLS: a seat
    given by a bench is neither, and nobody else's judge is one of theirs."""
    from ..queries.person_q import last_use

    def last(w, who=PARTY):
        q = w.persons[who]
        q.ledger[:] = [c for c in q.ledger if c.predicate != "case.opened"]
        return last_use(q, DUKE)
    for present in (True, False):
        w, _, _ = _decide("tribunal", Said(PARTY, "record.forged", True, 100, ()), present=present)
        assert last(w) == -1, present
        assert last(w, "p_low") == 0
    for k in range(60):
        w, d = _world()
        _judge_no_ruler(w)
        _wronged(w, DUKE, PARTY)
        _move(w, PARTY, world_q.place_of(w, DUKE))
        opened = _fold(w, d, _open("oc", arrangement="tribunal", said=Said(PARTY, "record.forged", True, 100, ())))
        d.witness(mint_token(w, WriteClass.INTERIOR), opened)
        out = _fold(w, d, _determine(f"dt{k}"))
        if "matter.dismissed" in _kinds(out):
            break
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert "matter.dismissed" in _kinds(out) and last(w) == 1
    w, _ = _world()
    _judge_no_ruler(w)
    for kind, subject, value in (("matter.determined", PARTY, True), ("held_by", "off_dicastery", PARTY), ("seen", PARTY, Seen(stratum="binding_decision", who=DUKE))):
        w.persons[PARTY].ledger.append(Claim(f"c_given_{kind}", PARTY, subject, kind, value, 0, "firsthand", 100, "own"))
    assert last(w) == 0


def test_a_seat_is_offered_no_case_its_court_has_no_sentence_for():
    """A Church seat holding a false identity is offered no case on it: the list gives the church none. CONTROL: a forgery it does sentence is offered."""
    for kind, offered in (("cover.assumed", False), ("record.forged", True)):
        w, d = _world()
        w.offices["off_confessor"] = w.offices["off_duke"]       # a seat the roster knows as the Church's: formation reads the roster, not the world
        duke, fx = w.persons[DUKE], w.fixtures
        edge, = [t for t in duke.tenures if t.kind == "hold" and t.live]
        edge.object = "off_confessor"
        duke.pursuits = {"stability": 1.0}
        duke.pursuits["justice"] = 1.0       # a weighting of two, not a roster
        _holds(w, DUKE, PARTY, kind)
        q = Question("q:charge", "need", (PARTY,), PARTY, classes=((PARTY, "Accusable"),))
        said = [c.operands["said"].predicate for c in opening_set(duke, View(duke.id, [], fx.get("view_k"), q), q, fx) if c.verb == "open_case"]
        assert bool(said) is offered, (kind, said)


def test_of_two_seats_only_the_one_whose_court_sentences_it_is_offered_the_case():
    """One who holds a civil seat and a Church seat holds a false identity: the case is offered through the civil seat alone."""
    w, d = _world()
    w.offices["off_confessor"] = w.offices["off_duke"]
    duke, fx = w.persons[DUKE], w.fixtures
    edge, = [t for t in duke.tenures if t.kind == "hold" and t.live]
    duke.tenures.append(replace(edge, id=edge.id + ":church", object="off_confessor"))
    duke.pursuits = {"stability": 1.0}
    duke.pursuits["justice"] = 1.0
    _holds(w, DUKE, PARTY, "cover.assumed")
    q = Question("q:charge", "need", (PARTY,), PARTY, classes=((PARTY, "Accusable"),))
    seats = {c.operands.get(VIA) for c in opening_set(duke, View(duke.id, [], fx.get("view_k"), q), q, fx) if c.verb == "open_case"}
    assert seats == {"off_duke"}, seats


def test_a_case_is_offered_only_through_a_seat_that_can_hear_the_accused():
    """One holding two seats is offered the case through the one that can hear the man. CONTROL: with no reading of which can, through both."""
    for stamped, expect in ((True, {"off_second"}), (False, {"off_duke", "off_second"})):
        w, d = _world()
        duke, fx = w.persons[DUKE], w.fixtures
        _wronged(w, DUKE, PARTY)
        w.offices["off_second"] = Office("off_second", "Second Duke", "D", ["determine"], faction="Valorsmark")
        w.add_tenure(Tenure("t_second", DUKE, "off_second", "hold", since=0))
        occasions = ((world_q.ERRAND_SEP.join((PARTY, "off_second")), "case_at"),) if stamped else ()
        q = Question("q:charge", "need", (PARTY,), PARTY, classes=((PARTY, "Accusable"),), occasions=occasions)
        seats = {c.operands.get("via") for c in opening_set(duke, View(duke.id, [], fx.get("view_k"), q), q, fx) if c.verb == "open_case"}
        assert seats == expect, (stamped, seats)


def test_one_on_a_road_is_charged_where_they_set_out_from():
    """A filing is not defeated by leaving: a person on a road answers to the ground they set out from. One who has arrived outside the seat's ground is beyond it: refused, and the filer learns where they are."""
    for on_the_road, outcome in ((True, "case.opened"), (False, "case.unauthorized")):
        w, d = _world()
        w.rungs["D2"], w.rungs["S3"] = Rung("D2", "duchy"), Rung("S3", "settlement")
        w.add_tenure(Tenure("t_d2", "D2", "R", "contain", since=0))
        w.add_tenure(Tenure("t_s3", "S3", "D2", "contain", since=0))
        _wronged(w, DUKE, PARTY)
        _move(w, PARTY, "Hh")
        if on_the_road:
            edge, = [t for t in w.tenures if t.kind == "contain" and t.subject == PARTY and t.live]
            w.persons[PARTY].under_way = Underway(Act(id="ride", actor=PARTY, verb="move", payload={"subject": "S3"}), None, "Hh", (0, 1), (0, 30), to="S3", by=("S3",))
            edge.until = 0
            w.discard_caches()
        else:
            _move(w, PARTY, "S3")
        out = _fold(w, d, _open("oc"))
        assert _kinds(out) == [outcome], (on_the_road, _kinds(out))
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        told = [c.value for c in w.persons[DUKE].ledger if c.predicate == "stands_at" and c.subject == PARTY]
        assert told == ([] if on_the_road else ["S3"]), (on_the_road, told)


def test_an_upheld_complaint_orders_the_accused_to_the_complainants_town(monkeypatch):
    """A complaint between people, upheld, opens no service: the accused is ordered to the complainant's town, and staying away is withholding compliance until they have been there. CONTROL: the same complaint not upheld
    sends nobody."""
    for upheld in (True, False):
        if not upheld:
            monkeypatch.setattr(resolve, "degree_of", lambda *a, **k: "Failure")
        w, d = _world(**JUDGE)
        _wronged(w, DUKE, PARTY)
        sent = _fold(w, d, _act("pt", "petition", via=None, actor="p_low", subject=PARTY, to=DUKE, **{"from": "Hh"}))
        d.witness(mint_token(w, WriteClass.INTERIOR), sent)
        d.matter(mint_token(w, WriteClass.MATTER), [])
        for item in world_q.docketed(w, PARTY):
            item[world_q.DOCKET_VENUE] = "D"      # heard at the Duke's court
        _move(w, PARTY, _another_town(w))
        _move(w, "p_low", "S2")      # the complainant has ridden away from home: amends are still made where they live
        _fold(w, d, _determine("dt"))
        orders = [(rid, r) for rid, r in _orders(w) if r.subject_matter.get("amends")]
        assert not [t for t in w.tenures if t.kind == "oblige" and t.subject == PARTY and t.live]
        if not upheld:
            assert not orders
            continue
        (rid, order), = orders
        assert order.subject_matter["at"] == "S" and order.subject_matter["to"] == [PARTY]
        d.witness(mint_token(w, WriteClass.INTERIOR), list(w.log))      # the order reaches the one it is made to
        assert PARTY in _claims_of_ruling(w, DUKE), "whoever hears of the ruling hears whom it was on"
        for due in sorted(s[0] for s in order.stages):
            w.tick = due
            d.matter(mint_token(w, WriteClass.MATTER), [])      # its stages ripen
        assert world_q.order_ignored_by(w, rid) == (DUKE, PARTY), "they have not been there"
        edge, = [t for t in w.tenures if t.kind == "contain" and t.subject == PARTY and t.live]
        _move(w, PARTY, "Hh")
        assert world_q.order_ignored_by(w, rid) is None, "they are there"
        edge.since = w.tick
        assert world_q.order_ignored_by(w, rid) == (DUKE, PARTY), "they came after its time ran out"


def test_a_lord_of_two_seats_is_offered_the_ruling_only_through_the_one_that_may_hear_it():
    """One who holds two judging seats is offered a ruling through the seat the matter is listed for them under. CONTROL: with no reading of which may hear, through both."""
    for listed, expect in ((True, {"off_second"}), (False, {"off_duke", "off_second"})):
        w, d = _world()
        duke, fx = w.persons[DUKE], w.fixtures
        _holds(w, DUKE, PARTY, "exists:Person")
        w.offices["off_second"] = Office("off_second", "Second Duke", "D", ["determine"], faction="Valorsmark")
        w.add_tenure(Tenure("t_second", DUKE, "off_second", "hold", since=0))
        q = Question("q:rule", "need", (PARTY,), PARTY, classes=((PARTY, "Party"),), hearings=((PARTY, "off_second", None),) if listed else ())
        seats = {c.operands.get(VIA) for c in opening_set(duke, View(duke.id, [], fx.get("view_k"), q), q, fx) if c.verb == "determine"}
        assert seats == expect, (listed, seats)
