"""ORDERS THAT MOVE PEOPLE: who may be ordered, by whom, and the order to drill. game-state. Lane: season_loop."""
from __future__ import annotations

import dataclasses

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..decision import opening_set
from ..loop import effects_shared, predicates
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q, world_q
from ..state.carriers import Act, Claim, View
from ..state.gate import is_sworn_to
from ._dispatch_realm import undrawn
from .test_in10_record_operands import _resolve
from .test_order_faults import _reached
from .test_vm_mil_d_order_of_battle import DUKE, _army, _ready_to_drill, _rec, _step

import pytest

pytestmark = pytest.mark.notice_off
KING, KING_SEAT, TOWN = "p_npc_020", "off_king", "set_s_026"


def _do(w, d, act):
    """`act`, folded and witnessed; the kinds it emitted."""
    with undrawn(w):
        out = _resolve(w, d, act)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return [e.kind for e in out]


def _told(monkeypatch):
    """The King, whose duke commands raw men; the King fears nobody. The duke's men and the duke are in `TOWN`."""
    w, rid, _base = _ready_to_drill(monkeypatch)
    monkeypatch.setattr(world_q, "unfriendly_near", lambda *_a: False)
    w.persons[KING].ledger[:] = [c for c in w.persons[KING].ledger if c.predicate not in ("hold", *person_q.DUTY_OATHS)]      # his memory has filled: who sits where is gone
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, rid, d


def test_a_lord_orders_a_commander_to_drill_and_learns_that_it_was_done(monkeypatch):
    """The order is formed for raw men with nobody feared, by a giver who no longer remembers the seat; it gives the one told a reason to drill; the drill done answers it and reaches the giver.
    CONTROLS: no order beside one that stands."""
    w, rid, d = _told(monkeypatch)
    king, duke = w.persons[KING], w.persons[DUKE]
    assert DUKE not in person_q.commanded_read(king, KING_SEAT) and (DUKE, TOWN, KING_SEAT) in world_q.drills_due(w, king)
    formed = [c for q in world_q.questions_for(w, king) for c in opening_set(king, View(KING, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "dispatch" and c.subject == DUKE]
    assert {(c.operands["deed"], c.operands["dest"]) for c in formed} == {("drill", TOWN)}, "and he can choose to give it"
    assert world_q.armies_to_drill(w, duke) == (), "CONTROL: of his own accord he drills nobody"
    assert _do(w, d, Act(id="o1", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": DUKE, "dest": TOWN, "deed": "drill"})) == ["order.given"]
    order = w.records["rec:o1"]
    assert DUKE not in {m for m, *_ in world_q.drills_due(w, king)}, "told once"
    king.ledger.append(Claim("c_yes", KING, order.id, "compliance.given", True, w.tick, "firsthand", 100, "own", doer=DUKE))
    assert DUKE not in {m for m, *_ in world_q.drills_due(w, king)}, "nor again when he has said yes and not yet done it"
    _reached(w, DUKE, order.id)      # the post brings it
    assert world_q.armies_to_drill(w, duke) == (rid,) and not world_q.deed_seen(w, DUKE, order)
    heard = len(king.ledger)
    assert _do(w, d, Act(id="u1", actor=DUKE, verb="order_unit", payload={"subject": rid})) == ["army.drilled"]
    assert _rec(w, rid)["units"][0].get("drill", 0) == 0 and world_q.deed_seen(w, DUKE, order)
    assert any(c.predicate == "army.drilled" for c in king.ledger[heard:]), "the giver learns of the deed"
    assert order.id not in world_q.writs_addressed(w, duke), "what is done is not still to be answered"
    assert _do(w, d, Act(id="n1", actor=DUKE, verb="evade / defy", payload={"subject": order.id})) != ["compliance.withheld"], "nor refused"


def test_who_is_not_told_to_drill(monkeypatch):
    """Each alone stops the order: nobody is raw and nobody feared (and fear alone brings it back), the commander has left the army's house, is held, or his home has risen against the King's."""
    w, rid, _d = _told(monkeypatch)
    king = w.persons[KING]
    due = lambda: DUKE in {m for m, *_ in world_q.drills_due(w, king)}
    assert due(), "CONTROL"
    base = _rec(w, rid)
    w.records[rid].subject_matter = {**base, "units": [{k: v for k, v in u.items() if k != "drill"} for u in base["units"]]}
    assert not due(), "as raised, and nobody feared"
    with monkeypatch.context() as m:
        m.setattr(world_q, "unfriendly_near", lambda *_a: True)
        assert due()
    w.records[rid].subject_matter = base
    for name, answer in (("faction_holding", lambda *_a: None), ("held_in_place", lambda *_a: True), ("commands", lambda *_a, **_k: False)):
        with monkeypatch.context() as m:
            m.setattr(world_q, name, answer)
            assert not due(), name


def test_one_who_refused_to_drill_is_given_no_reason_by_the_order(monkeypatch):
    w, rid, d = _told(monkeypatch)
    _do(w, d, Act(id="o1", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": DUKE, "dest": TOWN, "deed": "drill"}))
    _reached(w, DUKE, "rec:o1")
    assert world_q.armies_to_drill(w, w.persons[DUKE]) == (rid,), "CONTROL"
    assert _do(w, d, Act(id="n1", actor=DUKE, verb="evade / defy", payload={"subject": "rec:o1"})) == ["compliance.withheld"]
    assert world_q.armies_to_drill(w, w.persons[DUKE]) == ()


def test_a_towns_lord_orders_who_lives_there_and_the_crown_does_not():
    """`ED-IN-0622`, `ED-IN-0627` (1). In the shipped realm every lord of a town whose seat may write may also order, and somebody with no post who lives on a lord's land is his to order once he knows of them, and not the King's."""
    w = build_realm(0)
    lords = {o.id: h.subject for o in w.offices.values() if world_q.lord_seat(w, o) and "issue" in o.remit_acts and (h := world_q.hold_force(w, o.id))}
    assert lords and all(s in world_q._dispatch_seats(w, w.persons[p]) for s, p in lords.items())
    lord, seat, man = next((p, s, x) for s, p in sorted(lords.items()) for x in sorted(w.persons)
                           if not w.persons[x].is_cohort and not w.seat_holds(x) and world_q.commands(w, p, s, x) and not is_sworn_to(w, x, s))
    for pid, via, his in ((lord, seat, True), (KING, KING_SEAT, False)):
        assert world_q.commands(w, pid, via, man), "CONTROL: either seat's ground reaches him"
        assert pid != lord or man not in world_q.men_to_order(w, w.persons[pid], via), "CONTROL: a stranger"
        w.persons[pid].ledger.append(Claim(f"c_met_{pid}", pid, man, "met", True, 0, "told_by", 100, "own", chain=(man,)))
        assert (man in world_q.men_to_order(w, w.persons[pid], via)) is his


def test_the_empire_is_feared_where_its_passes_open(monkeypatch):
    """A power beyond the border is beside the lands its passes open on, so what it does gives cause to fear it there; it has no ruler in play to dislike. CONTROL: the same lord when it has done nothing."""
    w = build_realm(0)
    duchess = w.persons["p_npc_050"]
    monkeypatch.setattr(world_q, "regard", lambda *_a: 0.0)
    for harms, feared in (((), False), (((0, 1, "c"),), True)):
        monkeypatch.setattr(world_q, "harms_between", lambda _w, _p, _own, target: harms if target == "fac_altonia" else ())
        assert world_q.unfriendly_near(w, duchess, "fac_hafenmark") is feared


def test_an_order_says_who_gave_it_and_whom_it_touches(monkeypatch):
    """The paper names its giver beside the seat, and the towns a muster takes men from; the one told reads both in the text that reaches them. An order that harms nobody says so, which is not the same as not saying."""
    w, _rid, d = _told(monkeypatch)
    monkeypatch.undo()
    monkeypatch.setattr(world_q, "levy_cohorts", lambda *_a: (("cohort_set_s_026", 1, {}), ("cohort_set_s_031", 1, {})))
    monkeypatch.setattr(predicates, "order_stands", lambda *_a: True)      # no war is on, which is all a muster is for
    assert _do(w, d, Act(id="o1", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": DUKE, "deed": "muster"})) == ["order.given"]
    assert _do(w, d, Act(id="o2", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": DUKE, "dest": TOWN, "deed": "drill"})) == ["order.given"]
    paper = lambda rid: w.records[rid].subject_matter
    assert paper("rec:o1")["by"] == paper("rec:o2")["by"] == KING
    monkeypatch.setattr(effects_shared, "live_cover", lambda *_a: "rec:cover")
    _do(w, d, Act(id="o3", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": DUKE, "deed": "muster"}))
    assert "by" not in paper("rec:o3"), "one who hides who he is does not sign"
    assert paper("rec:o1")["touches"] == [TOWN, "set_s_031"] and paper("rec:o2")["touches"] == []


def test_a_muster_is_known_in_each_town_it_drew_men_from():
    """One act raises men from several towns: each town's people learn it, with how many came, who raised them and that it was done to their town. CONTROL: the crowd of a town no man came from learns nothing."""
    w, rid = _army()
    with undrawn(w):
        out = _step(w, rid, "recruit")
    news = next(e for e in out if e.kind == "men.levied")
    towns = {c.subject for c in news.changes}
    counted = {o.subject: o.value for o in news.observed if o.predicate == "levied"}
    drawn = sum(n for _c, _t, n in _rec(w, rid)["trained"]) + sum(n for u in _rec(w, rid)["units"] for _c, n in u["assigned"])
    assert len(towns) > 1 and set(counted) == towns and sum(counted.values()) == drawn > 0
    d = SeasonDriver(w)
    d.act_of.update({e.id: w.acts.get(e.causes[0]) for e in out})
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    crowds = {p.id: world_q.settlement_at(w, world_q.lives_in(p)) for p in w.persons.values() if p.is_cohort}
    learned = {pid: {(c.subject, c.touched) for c in w.persons[pid].ledger if c.predicate == "men.levied"} for pid in crowds}
    assert all({(t, t), (DUKE, t)} <= learned[pid] for pid, t in crowds.items() if t in towns)
    assert all(any((c.subject, c.predicate, c.value) == (t, "levied", counted[t]) for c in w.persons[pid].ledger) for pid, t in crowds.items() if t in towns), "and how many"
    assert not any(learned[pid] for pid, t in crowds.items() if t not in towns)
    # it is a harm to the town, and once: the same muster heard of again costs no more
    asked = person_q.HARM_GRADES["men.levied"] * person_q.OWN_WORTH["home"]
    cost = lambda p: sum(person_q._harms(p, DUKE))
    assert asked > 0
    for pid, t in crowds.items():
        p = w.persons[pid]
        assert cost(p) == pytest.approx(-asked if t in towns else 0), pid
        p.ledger += [dataclasses.replace(c, id=f"{c.id}_again", when=c.when + 1) for c in p.ledger if c.predicate == "men.levied"]
        assert cost(p) == pytest.approx(-asked if t in towns else 0), pid


def test_men_raised_with_an_enemy_on_the_land_are_taken_from_nobody(monkeypatch):
    """A town whose own side raises its men while an enemy host stands on its land is told of no levy, and so holds nothing against whoever raised them. CONTROL: its neighbours, with no enemy near, are."""
    def levied(stands):
        w, rid = _army()
        monkeypatch.setattr(world_q, "enemy_stands", stands)
        with undrawn(w):
            return w, {c.subject for e in _step(w, rid, "recruit") if e.kind == "men.levied" for c in e.changes}
    w, every = levied(lambda *_a: False)
    land = world_q.enclosing_territory(w, sorted(every)[0])
    held = {t for t in every if world_q.enclosing_territory(w, t) == land}
    _w, rest = levied(lambda _w, r: r == land)
    assert held and every - held and rest == every - held
