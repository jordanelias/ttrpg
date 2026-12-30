"""ORDERS: the faults a read-only review and a played season found. game-state. Lane: season_loop."""
from __future__ import annotations

from types import SimpleNamespace

from ..data.content import asks
from ..data.matrix import Step, WriteClass
from ..data.rosters import BESIEGED_KINDS, RECORD_CONTENT
from ..decision import options
from ..harness import chronicle
from ..harness.act_render import Words
from ..harness.scenarios import roads_end
from ..loop.driver import mint_token
from ..loop.resolve import _opening_of
from ..queries import person_q, world_q
from ..state.carriers import Act, Claim, Event, Site, Tenure
from ..seam.contest import Resolution
from ..harness import probes as P
from .test_besieging import CROWN_TOWN, DUCHESS, DUCHESS_SEAT, HAFENMARK, CROWN, KING, KING_SEAT, _besiege, _world as war
from .test_dispatch_sends import DUKE, MAN, SEAT, STRANGER, TO, _answer, _dispatch, _resolve, _witnessed, _world

import pytest

pytestmark = pytest.mark.notice_off
MARSHAL = "p_npc_070"      # holds the Lowenritter's army; the King commands him


def _reached(w, pid, rid):
    """The order's text is in `pid`'s ledger, as when the post has brought it."""
    w.persons[pid].ledger.append(Claim(f"c_text:{rid}", pid, rid, f"{RECORD_CONTENT['predicate']}:dispensation", "text", w.tick, "firsthand", 100, "own"))


def _besieged():
    w, d = war()
    w.rungs[w.offices[DUCHESS_SEAT].rung].stores["grain"] = 100000          # the besiegers are fed
    assert "siege.pressed" in _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    return w, d


def _stand(w, pid, town):
    for t in w.persons[pid].tenures:
        if t.live and t.kind in ("contain", "reside"):
            t.object = town
    w.discard_caches()


def test_an_order_to_mend_is_caused_by_the_wear_and_never_by_the_stores():
    w, _ = _world()
    w.sites["works_d"] = Site("works_d", "Hh", "harbour", condition=40)
    for eid, kind, subject in (("e_worn", "site.damaged", "works_d"), ("e_short", "stores.changed", "Hh")):      # the shortfall is the later of the two
        w.log.append(Event(eid, kind, [P.apparatus_receipt(w, subject, "set", "Event", "exists")], ["ROOT"], w.tick))
    occ = SimpleNamespace(classes=(), occasions=())
    cause = lambda deed: _opening_of(w, Act(id="o", actor=DUKE, verb="dispatch", payload={"subject": MAN, "dest": "Hh", "deed": deed}), occ, MAN, "errand")
    assert cause("mend") == ["e_worn"]
    assert cause("hold") == cause("attend") == []


def test_muster_is_offered_only_for_an_army_that_can_raise(monkeypatch):
    w, _ = _besieged()
    king = w.persons[KING]
    offered = lambda: MARSHAL in {m for m, _ in world_q.musters_due(w, king)}
    assert offered(), "CONTROL"
    with monkeypatch.context() as m:
        m.setattr(world_q, "army_state", lambda *a, **k: {"muster_room": False})          # the army is at its target
        assert not offered()
    for t in w.persons[MARSHAL].tenures:                                                  # no seat of his grants `recruit`
        if t.kind == "hold" and t.object in w.offices:
            t.payload = {**t.payload, "remit_acts": ()}
    w.discard_caches()
    assert not offered()


def test_no_order_is_offered_to_a_man_whose_side_is_against_the_seat():
    w, _ = _besieged()
    king = w.persons[KING]
    assert DUCHESS not in {m for m, _ in world_q.musters_due(w, king)}, "she is besieging his town"
    _stand(w, MARSHAL, CROWN_TOWN)
    held = lambda: MARSHAL in {r[0] for r in world_q.holds_due(w, king)}
    called = lambda: MARSHAL in {m for m, _ in world_q.musters_due(w, king)}
    assert held() and called(), "CONTROL"
    w.add_tenure(Tenure("t_turned", MARSHAL, HAFENMARK, "commit", 0))          # his side is now the besieger's
    w.discard_caches()
    assert not held() and not called()


def test_a_war_is_asked_of_each_seats_house(monkeypatch):
    w, _ = war()
    king = w.persons[KING]
    other = next(o for o in sorted(w.offices) if world_q.seat_faction(w, o) not in (None, CROWN, HAFENMARK))
    w.add_tenure(Tenure("t_second", KING, other, "hold", 0, payload={"remit_acts": ("dispatch",), "seat_rung": w.offices[other].rung}))
    w.discard_caches()
    monkeypatch.setattr(world_q, "_war_waged", lambda _w, x: {x.subject, x.value} == {CROWN, HAFENMARK})
    monkeypatch.setattr(world_q, "commands", lambda *a, **k: True)          # either seat may order him: only the war tells them apart
    monkeypatch.setattr(world_q, "commanded_read", lambda p, s: frozenset({MARSHAL}))
    w.propositions["war_t"] = SimpleNamespace(id="war_t", mood=world_q.WAR_MOOD, subject=CROWN, value=HAFENMARK)
    assert world_q._muster_rows(w, king, [KING_SEAT]) == [], "a war he has heard nothing of calls no muster (ED-WR-0124)"
    king.ledger.append(Claim("c_war_t", KING, "war_t", "war.declared", True, 0, "firsthand", 100, "own"))
    assert world_q._muster_rows(w, king, [KING_SEAT]) == [(MARSHAL, KING_SEAT)]
    assert world_q._muster_rows(w, king, [KING_SEAT, other]) == [(MARSHAL, KING_SEAT)], "the war is the Crown seat's alone"
    del w.propositions["war_t"]


def _mend(w, d, key, mender, whole=False):
    """`mender`'s `restore` of `works_d` at Success, logged and witnessed as `resolve` notes it."""
    w.sites.setdefault("works_d", Site("works_d", "Hh", "harbour", condition=40))
    w.step, w.frozen = Step.RESOLVE, False
    act = Act(id=key, actor=mender, verb="restore", payload={"subject": "works_d", "site": "works_d"})
    w.acts.append(act)
    d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    if whole:
        w.sites["works_d"].condition = w.fixtures.get("condition_scale")
    e = Event(f"e_{key}", "site.restored", [P.apparatus_receipt(w, "works_d", "set", "Site", "condition")], [act.id], w.tick)
    w.log.append(e)
    d.act_of[e.id] = act
    _witnessed(w, d, [e])


def test_a_partial_mend_leaves_the_holder_knowing_the_site_is_worn():
    w, d = _world()
    w.sites["works_d"] = Site("works_d", "Hh", "harbour", condition=40)
    holder, mender = STRANGER, MAN          # a holder who gave no order to mend
    w.add_tenure(Tenure("t_hh", holder, "Hh", "hold", 0))
    w.persons[holder].ledger.append(Claim("c_worn", holder, "works_d", world_q.SITE_WORN_PREDICATE, 40, 0, "firsthand", 100, "own"))
    _stand(w, mender, "Hh")
    _stand(w, holder, "R")
    assert world_q.governing_hold(w, "Hh").subject == holder

    knows = lambda: "Hh" in world_q.worn_known(w, w.persons[holder])
    _mend(w, d, "part", mender)
    assert w.sites["works_d"].condition < w.fixtures.get("condition_scale") and knows()
    _mend(w, d, "full", mender, whole=True)
    assert not knows()


def test_a_man_who_refused_or_a_later_season_is_not_seen_to_have_held():
    for case in ("refused", "late", "unsent", "returned", "kept"):
        w, d = _besieged()
        _stand(w, MARSHAL, CROWN_TOWN)
        _witnessed(w, d, _resolve(w, d, Act(id="ho1", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": MARSHAL, "dest": CROWN_TOWN, "deed": "hold"})))
        if case == "refused":
            w.persons[MARSHAL].ledger.append(Claim("c_no", MARSHAL, "rec:ho1", person_q.COMPLIANCE_WITHHELD, True, w.tick, "firsthand", 100, "own", doer=MARSHAL))
        if case != "unsent":          # the order never reached him: standing there is not holding it
            _reached(w, MARSHAL, "rec:ho1")
        w.tick += 2 if case == "late" else 1
        d.lap = 0                     # a new season opens at its first stretch
        if case == "unsent":          # and nothing of it is in his ledger
            w.persons[MARSHAL].ledger[:] = [c for c in w.persons[MARSHAL].ledger if c.subject != "rec:ho1"]
        if case == "returned":        # gone when the season opened, back later in it: judged once, at the first stretch
            _stand(w, MARSHAL, w.offices[KING_SEAT].rung)
            d.witness(mint_token(w, WriteClass.INTERIOR), [])
            _stand(w, MARSHAL, CROWN_TOWN)
            d.lap = 1
        d.witness(mint_token(w, WriteClass.INTERIOR), [])
        got = [c for c in w.persons[KING].ledger if c.subject == "rec:ho1" and c.predicate == "order.held"]
        assert bool(got) == (case == "kept"), case
        if got:
            assert "held where he was sent" in Words(w, chronicle.telling(), {}).claim("rec:ho1", "order.held", True)


def test_a_man_who_obeys_is_not_told_to_hold_again_while_he_stays():
    w, d = _besieged()
    _stand(w, MARSHAL, CROWN_TOWN)
    king = w.persons[KING]
    due = lambda: MARSHAL in {r[0] for r in world_q.holds_due(w, king)}
    _witnessed(w, d, _resolve(w, d, Act(id="ho1", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": MARSHAL, "dest": CROWN_TOWN, "deed": "hold"})))
    _answer(w, d, "comply", "rec:ho1", who=MARSHAL)
    assert any(c.subject == "rec:ho1" and c.predicate == person_q.COMPLIANCE_GIVEN for c in king.ledger)
    assert not due()
    w.persons[DUCHESS].under_way = w.persons[DUCHESS].under_way.__class__(**{**w.persons[DUCHESS].under_way.__dict__, "begun": (w.tick + 1, 1)})      # a later siege
    w.discard_caches()
    assert not due(), "what he heard was of the siege before: it is no word of this one"
    w.tick += 1
    king.ledger.append(Claim("c_again", KING, CROWN_TOWN, sorted(BESIEGED_KINDS)[0], True, w.tick, "firsthand", 100, "own"))
    assert due(), "CONTROL: a new siege is a new order"


def test_each_kind_of_order_is_told_as_what_it_orders():
    w, _ = _world()
    words = Words(w, chronicle.telling(), {DUKE: "the Duke", MAN: "the Clerk"})
    say = lambda **p: words.act(Act(id="o", actor=DUKE, verb="dispatch", payload={"subject": MAN, **p}), "order.given")
    assert say(deed="hold", dest=TO).startswith("the Duke ordered the Clerk to hold ")
    assert say(deed="mend", dest=TO).endswith(" and mend it")
    assert say(deed="attend", dest=TO).startswith("the Duke ordered the Clerk to attend the sitting at ")
    assert say(deed="muster") == "the Duke ordered the Clerk to muster men"


def _planted_order(w, d):
    """The Duke's order `rec:d1` to the clerk to mend the worn harbour `works_d` at `Hh`."""
    w.sites["works_d"] = Site("works_d", "Hh", "harbour", condition=40)
    _dispatch(w, d, dest="Hh")


def _run_out(monkeypatch):
    """Every order's time has run out."""
    monkeypatch.setattr(world_q, "a_stage_unmatured", lambda _w, _rec: False)


def test_a_man_who_did_the_deed_without_a_word_obeyed(monkeypatch):
    w, d = _world()
    _planted_order(w, d)
    rec = w.records["rec:d1"]
    ignored = lambda: world_q.order_ignored_by(w, rec.id)
    with monkeypatch.context() as m:
        _run_out(m)
        _reached(w, MAN, rec.id)
        assert ignored() == (DUKE, MAN), "CONTROL: nothing done"
        _stand(w, MAN, "Hh")
        assert ignored() == (DUKE, MAN), "standing there mends nothing"
        for kind in ("hold", "attend"):
            rec.subject_matter["order"] = kind
            assert ignored() is None, kind
        rec.subject_matter["order"] = "mend"
    _mend(w, d, "m1", MAN)
    _run_out(monkeypatch)
    assert ignored() is None


def test_a_complied_muster_is_not_ordered_again_until_he_has_raised(monkeypatch):
    w, d = _besieged()
    king = w.persons[KING]
    called = lambda: MARSHAL in {m for m, _ in world_q.musters_due(w, king)}
    _witnessed(w, d, _resolve(w, d, Act(id="mu1", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": MARSHAL, "deed": "muster"})))
    rec = w.records["rec:mu1"]
    _reached(w, MARSHAL, rec.id)
    with monkeypatch.context() as m:
        _run_out(m)
        assert world_q.order_ignored_by(w, rec.id) == (KING, MARSHAL), "CONTROL: nothing raised"
    _answer(w, d, "comply", rec.id, who=MARSHAL)
    assert any(c.subject == rec.id and c.predicate == person_q.COMPLIANCE_GIVEN for c in king.ledger)
    assert not called(), "he has said he will"
    seat = next(t.object for t in w.persons[MARSHAL].tenures if t.kind == "hold" and t.live and t.object in w.offices)
    act = Act(id="mu2", actor=MARSHAL, verb="recruit", via=seat, payload={"subject": next(r for _m, _f, r in world_q._armies_held(w) if _m == MARSHAL)})
    w.acts.append(act)
    w.log.append(Event("e_raised", "army.recruited", [P.apparatus_receipt(w, "x", "set", "Event", "exists")], [act.id], w.tick))
    assert called(), "raised: he may be told again"
    w.records[rec.id].subject_matter["order"] = "muster"
    with monkeypatch.context() as m:
        _run_out(m)
        assert world_q.order_ignored_by(w, rec.id) is None


def test_the_giver_who_holds_the_town_still_knows_a_partly_mended_site_is_worn():
    w, d = _world()
    w.add_tenure(Tenure("t_hh", DUKE, "Hh", "hold", 0))
    _planted_order(w, d)
    _stand(w, MAN, "Hh")
    duke = w.persons[DUKE]
    told = lambda: any(c.subject == "works_d" and c.predicate == "site.restored" for c in duke.ledger)
    _mend(w, d, "part", MAN)
    assert w.sites["works_d"].condition < w.fixtures.get("condition_scale")
    assert told() and "Hh" in world_q.worn_known(w, duke)
    _mend(w, d, "full", MAN, whole=True)
    assert "Hh" not in world_q.worn_known(w, duke)


def test_a_refused_or_lapsed_order_reports_no_later_deed(monkeypatch):
    for case in ("refused", "lapsed", "stands"):
        w, d = _world()
        _planted_order(w, d)
        _stand(w, MAN, "Hh")
        if case == "refused":
            w.persons[MAN].ledger.append(Claim("c_no", MAN, "rec:d1", person_q.COMPLIANCE_WITHHELD, True, w.tick, "firsthand", 100, "own", doer=MAN))
        with monkeypatch.context() as m:
            if case == "lapsed":
                _run_out(m)
            _mend(w, d, "m1", MAN)
        assert any(c.predicate == "site.restored" for c in w.persons[DUKE].ledger) == (case == "stands"), case


def test_a_petition_granted_sends_no_man_whose_side_is_against_the_seat(monkeypatch):
    w, _ = _besieged()
    ask = next(a for a in asks() if "dispatch" in a.acts)
    monkeypatch.setattr(world_q, "open_asks", lambda _w, _p: (("rec:p", ask.id, CROWN_TOWN, "", KING_SEAT, "", "", ""),))
    stands = lambda: world_q.order_stands(w, Act(id="o", actor=KING, verb="dispatch", via=KING_SEAT,
                                                 payload={"subject": MARSHAL, "dest": CROWN_TOWN, "deed": ask.deed, "plea": "rec:p", "ask": ask.id}))
    assert stands(), "CONTROL"
    w.add_tenure(Tenure("t_turned", MARSHAL, HAFENMARK, "commit", 0))
    w.discard_caches()
    assert not stands()
    king = w.persons[KING]
    monkeypatch.setattr(options, "commanded_read", lambda _p, _s: frozenset({MARSHAL, MAN}))
    monkeypatch.setattr(options, "person_side_eligible", lambda _p, _row: True)
    sent = {c.subject for c in options._plea_answers(king, [("rec:p", ask.id, CROWN_TOWN, "", KING_SEAT, "", "", MARSHAL)], [], frozenset()) if c.verb == "dispatch"}
    assert sent == {MAN}
