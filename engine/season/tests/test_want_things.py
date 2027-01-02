"""ED-IN-0656: a want is for a thing (`data/goals.py::Want`, `queries/want_q.py`), asked for, granted, lost and pulled toward.

Falsifiers: somebody wants a thing and nothing they do is any nearer to it; a thing asked for cannot be given; a want once had goes on being wanted; three wants pull at once; whoever wants a thing argues for everything else under the sun.
"""
from __future__ import annotations

import dataclasses

import pytest

from ..boot.realm import build_realm
from ..data import goals
from ..decision import choose as CH
from ..gaps import Unspecified
from ..loop.driver import SeasonDriver
from ..queries import stake_q as S
from ..queries import world_q
from ..queries import want_q as W
from ..queries.person_q import containing_rung_of, own_by, regard_parts
from ..state.carriers import Act, Candidate, Claim, Proposition, Tenure
from ._gov_fixtures import see
from .test_v19_plea import _answers, _run

CARRIER, DUKE, OTHER = "p_npc_114", "p_npc_052", "p_npc_110"


def _wants(w, pid, *rows):
    return _wants_named(w, pid, "try", *rows)


def _wants_named(w, pid, name, *rows):
    """Give `pid` these wants in place of their own."""
    for t in list(w.persons[pid].tenures):
        if goals.want(t.object, w.fixtures) is not None:
            object.__setattr__(t, "until", 0) if dataclasses.is_dataclass(t) else setattr(t, "until", 0)
    kept = [x for x in w.fixtures.get("own_wants") if x.holder != pid]
    for n, row in enumerate(rows, 1):
        want = goals.a_want({"text": f"want {n}", **row}, n, pid, lambda x: x)
        want = dataclasses.replace(want, prop=f"prop_{name}_{n}")
        w.propositions[want.prop] = Proposition(want.prop, "OUGHT", want.about, want.text, True, 0)
        w.add_tenure(Tenure(f"t_{want.prop}", pid, want.prop, "commit", 0))
        kept.append(want)
    w.fixtures = w.fixtures.sweep("own_wants", tuple(kept))
    return w.persons[pid]


LAND = {"how": "get", "thing": "charter", "place": "set_s_035", "from": DUKE, "against": [OTHER]}


def test_land_asked_for_in_writing_can_be_granted_and_is_then_no_longer_wanted():
    w = build_realm(1)
    d, fx = SeasonDriver(w), w.fixtures
    p = _wants(w, CARRIER, LAND)
    fx = w.fixtures
    (want, giver), = W.to_ask(p, fx)
    here = containing_rung_of(p)
    assert giver == DUKE and _run(w, d, Act(id="ask", actor=CARRIER, verb="petition", payload={"subject": want.place, "to": giver, "from": here, "paper": want.thing})) == ["petition.filed"]
    assert not W.to_ask(p, fx), "asked again at once"
    grant = _answers(w, DUKE, "rec:ask")["issue"]
    assert (grant.subject, grant.operands["to"], grant.operands["form"]) == ("set_s_035", CARRIER, "charter")
    said = _run(w, d, Act(id="yes", actor=DUKE, verb="issue", via=grant.operands["via"], payload={k: v for k, v in grant.operands.items() if k not in ("via", "pleader")}))
    assert said == ["dispensation.issued", "plea.granted"] and W.state(p, want) == "met" and not W.live(p, fx)


def test_an_act_pulls_by_how_near_it_brings_the_thing():
    w = build_realm(1)
    p = _wants(w, CARRIER, LAND)
    way, = W.live(p, w.fixtures)
    near = lambda verb, subject, to=None, toward=None: W.nearer(p, way, verb, subject, to, toward)
    assert near("petition", "set_s_035", DUKE, "set_s_035") == 0.5 > near("tie", DUKE, None, DUKE) == 0.25 > 0
    assert near("conspire", OTHER, "p_npc_115", OTHER) == 0.5 and near("argue", "fac_varfell", DUKE, "fac_varfell") == 0.0 == near("tie", "p_npc_001", None, "p_npc_001")
    fx, memo = w.fixtures, CH.deliberation_memo(p, w.fixtures)
    assert CH.want_term(p, Candidate("tie", DUKE, {}), fx, memo, None) > 0 == CH.want_term(p, Candidate("tie", "p_npc_001", {}), fx, memo, None)


def test_two_wants_pull_at_once_and_a_third_waits():
    w = build_realm(1)
    p = _wants(w, CARRIER, LAND, {"how": "done", "done": {"kind": "case.opened", "to": OTHER}}, {"how": "get", "thing": "charter", "place": "b_s_031_wharf", "from": DUKE})
    assert [(x.want.text, x.share) for x in W.live(p, w.fixtures)] == [("want 1", 1.0), ("want 2", 0.5)]


@pytest.mark.parametrize("row", [{"how": "get"}, {"how": "want", "thing": "off_king"}, {"how": "get", "thing": "charter"}, {"how": "done", "thing": "off_king"}, {"how": "done", "done": {"kind": "no.such"}}])
def test_a_want_that_does_not_say_what_or_how_is_refused(row):
    with pytest.raises(Unspecified):
        goals.a_want({"text": "x", **row}, 1, "p_npc_001", lambda x: x)


def test_one_piece_of_land_goes_to_one_of_two_who_ask_and_costs_a_lord_only_what_goes_to_outsiders(monkeypatch):
    w = build_realm(1)
    d = SeasonDriver(w)
    for n, pid in enumerate((CARRIER, OTHER)):
        p = _wants_named(w, pid, n, LAND if pid == CARRIER else {**LAND, "against": [CARRIER]})
        assert _run(w, d, Act(id=f"ask{n}", actor=pid, verb="petition", payload={"subject": "set_s_035", "to": DUKE, "from": containing_rung_of(p), "paper": "charter"})) == ["petition.filed"]
    grant = _answers(w, DUKE, "rec:ask0")["issue"]
    lord, fx = w.persons[DUKE], w.fixtures
    worth = lambda c: CH.score_terms(lord, c, fx, CH.deliberation_memo(lord, fx))[1]
    unpriced = dataclasses.replace(grant, operands={k: v for k, v in grant.operands.items() if k != "ask"})
    for standing, steps, said in ((CH.STRANGER_STANDING, 0.75, "a right is signed away to an outsider as if it were nothing"), (0.0, 0.0, "what goes to one of the lord's own counts as lost")):
        monkeypatch.setattr(CH, "house_standing", lambda *a, _s=standing, **k: _s)
        assert abs(worth(unpriced) - worth(grant) - CH._in_steps(steps, fx)) < 1e-6, said
    monkeypatch.undo()
    _run(w, d, Act(id="yes", actor=DUKE, verb="issue", via=grant.operands["via"], payload={k: v for k, v in grant.operands.items() if k not in ("via", "pleader")}))
    assert "issue" not in _answers(w, DUKE, "rec:ask1"), "the same land was there to be given twice"


def test_a_lord_may_give_a_paper_to_somebody_who_is_not_theirs_to_command():
    w = build_realm(1)
    d, stranger = SeasonDriver(w), "p_npc_003"      # the Restoration's leader, who holds a post of her own, asks the Duke for a school
    p = w.persons[stranger]
    ask = {"subject": "b_s_026_workshop", "to": DUKE, "from": containing_rung_of(p), "paper": "charter"}
    assert _run(w, d, Act(id="ask", actor=stranger, verb="petition", payload=ask)) == ["petition.filed"]
    grant = _answers(w, DUKE, "rec:ask")["issue"]
    act = Act(id="yes", actor=DUKE, verb="issue", via=grant.operands["via"], payload={k: v for k, v in grant.operands.items() if k not in ("via", "pleader")})
    unasked = Act(id="no", actor=DUKE, verb="issue", via=act.via, payload={k: v for k, v in act.payload.items() if k not in ("plea", "ask")})
    assert "dispensation.issued" not in _run(w, d, unasked), "the control: unasked, she is not the Duke's to send a paper to"
    assert "dispensation.issued" in _run(w, d, act)


def test_whoever_is_refused_goes_on_to_the_next_above_and_then_back_to_favour():
    w = build_realm(1)
    d, king = SeasonDriver(w), "p_npc_020"
    p = _wants(w, CARRIER, LAND)
    w.fixtures = w.fixtures.sweep("own_wants", tuple(dataclasses.replace(x, gives=(DUKE, "off_king")) if x.holder == CARRIER else x for x in w.fixtures.get("own_wants")))
    fx, here = w.fixtures, containing_rung_of(p)
    for n, lord in enumerate((DUKE, king)):
        (want, giver), = W.to_ask(p, fx)
        assert giver == lord and not S.no_honest_road(p, OTHER, fx)
        _run(w, d, Act(id=f"ask{n}", actor=CARRIER, verb="petition", payload={"subject": want.place, "to": lord, "from": here, "paper": want.thing}))
        no = _answers(w, lord, f"rec:ask{n}")["evade / defy"]
        _run(w, d, Act(id=f"no{n}", actor=lord, verb="evade / defy", payload={k: v for k, v in no.operands.items() if k != "pleader"}))
    way, = W.live(p, fx)
    assert W.refused_by(p, way.want) == {DUKE, king} and way.gives == DUKE and not W.to_ask(p, fx), "asked again in the season they were refused in"
    assert S.no_honest_road(p, OTHER, fx), "refused by everybody who could give it, and still an honest road was left"


def test_a_place_somebody_holds_the_right_to_is_theirs_and_harm_done_there_is_done_to_them():
    w = build_realm(1)
    p, lord, place, fx = w.persons[CARRIER], DUKE, "set_s_035", w.fixtures
    harm = Claim("c_taken", p.id, lord, "requisition.taken", True, 0, "firsthand", 100, "own", doer=lord, touched=place)
    p.ledger.append(harm)
    before = regard_parts(p, lord, fx).harmed
    assert own_by(p, place)[0] != "right"
    p.ledger.append(Claim("c_right", p.id, "rec:right", "content:dispensation", (("terms", place), ("to", (p.id,)), ("form", "charter")), 0, "firsthand", 100, "own"))
    assert own_by(p, place) == ("right", 3) and regard_parts(p, lord, fx).harmed < before, "the lord broke what the paper promised, and did them no wrong"


def test_whoever_could_grant_it_is_won_and_not_fought():
    w = build_realm(0)
    wife, his = w.persons["p_npc_081"], "p_npc_086"      # she would have her husband home, and it is his to do
    way = next(x for x in W.live(wife, w.fixtures) if x.want.done and x.want.done[1] == his)
    assert way.gives == his and his not in way.between
    assert W.nearer(wife, way, "tie", his, his, his) > 0 > W.nearer(wife, way, "fight", his, his, his)


def test_nobody_is_asked_to_give_a_post_somebody_sits_in():
    w = build_realm(0)
    clerk = w.persons["p_npc_115"]
    seat = next(x for x in sorted(w.offices) if world_q.may_fill(w, "p_npc_020", next((t.object for t in w.seat_holds("p_npc_020")), ""), w.offices[x]) and (h := world_q.hold_force(w, x)) is not None and h.subject != "p_npc_020" and not world_q.is_stand_in(h.subject))
    assert world_q.petition_asks(w, seat, "p_npc_020", clerk) == (None, ()), seat
    for t in w.tenures:
        if t.kind == "hold" and t.object == seat and t.live:
            t.until = 0
    w.discard_caches()
    assert world_q.petition_asks(w, seat, "p_npc_020", clerk) == (None, (W.NAME_ASK,)), "nor an empty one"


def test_a_brother_is_home_when_he_is_seen_there_and_not_when_he_is_heard_to_have_set_out():
    w = build_realm(0)
    p = w.persons[CARRIER]
    here = containing_rung_of(p)
    want = goals.a_want({"text": "have him home", "how": "done", "done": {"kind": "travel.moved", "by": OTHER}, "place": here}, 1, CARRIER, lambda x: x)
    p.ledger = [Claim("c_went", CARRIER, OTHER, "travel.moved", True, 1, "told_by", 90, "own", doer=OTHER)]
    assert W.state(p, want) == "open", "heard to have set out, and taken for come"
    see(w, CARRIER, OTHER, 1)
    assert W.state(p, want) == "met"
