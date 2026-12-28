"""v19 PLEA: a town says why it is hungry and what it asks; its lord grants, refuses or is silent; the town hears which."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.content import asks
from ..data.matrix import Step, WriteClass
from ..decision.options import opening_set
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as W
from ..state.carriers import Act, View

PLEADERS = ("cohort_guard_off_duke_varfell", "cohort_guard_off_duchess_hafenmark", "cohort_guard_off_king")


def _run(w, d, act):
    """RESOLVE then WITNESS, the two steps an act crosses before anybody hears of it."""
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    d.act_of.update((e.id, act) for e in out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return [e.kind for e in out]


def _plead(w, d, pid, rid):
    p = w.persons[pid]
    here, lord = W.containing_rung_of(p), W.governors_named(w, p)[0]
    w._subsistence_shortfall[pid] = {"grain"}
    assert _run(w, d, Act(id=f"file_{rid}", actor=pid, verb="petition", payload={"record": rid, "subject": here, "to": lord, "from": here})) == ["petition.filed"]
    return lord


def _answers(w, lord, rid):
    """What the lord's own questions offer about one petition, by verb."""
    p = w.persons[lord]
    out = {}
    for q in W.questions_for(w, p):
        for c in opening_set(p, View(lord, [], w.fixtures.get("view_k"), q), q, w.fixtures):
            if (c.operands or {}).get("plea") == rid:
                out[c.verb] = c
    return out


def _heard(w, pid, rid):
    return [c.value for c in w.persons[pid].ledger if c.subject == rid and c.predicate == W.PLEA_PREDICATE]


def test_a_hungry_town_says_why_and_asks_and_its_lord_grants_refuses_or_is_silent():
    """game-state. Three towns of world 0. The papers carry the cause and the ask; a grant names the paper and ends the matter; a written no does too, undrawn; silence leaves it
    standing and read as ignored; each town is told what its lord said. CONTROL: the act that grants, done without naming the paper, grants nothing."""
    w = build_realm(0)
    d = SeasonDriver(w)
    lords = [_plead(w, d, pid, f"pet{i}") for i, pid in enumerate(PLEADERS)]
    for i in range(3):
        said = w.records[f"pet{i}"].subject_matter
        assert said["cause"] in W.HUNGER_CAUSES and said["asks"] == ["spare_year"], said
        assert f"pet{i}" in W.pleas_held(w, w.persons[lords[i]])

    grant = _answers(w, lords[0], "pet0")
    assert {"issue", "evade / defy"} <= set(grant), grant
    g = grant["issue"]
    plain = {k: v for k, v in g.operands.items() if k not in ("plea", "ask", "via")}
    _run(w, d, Act(id="plain", actor=lords[0], verb="issue", via=g.operands["via"], payload=plain))
    assert not W.pleas_answered(w), "an issue that does not name the paper is no answer to it"
    assert "plea.granted" in _run(w, d, Act(id="grant", actor=lords[0], verb="issue", via=g.operands["via"], payload=dict(g.operands)))

    no = _answers(w, lords[1], "pet1")["evade / defy"]
    kinds = _run(w, d, Act(id="no", actor=lords[1], verb="evade / defy", payload=dict(no.operands)))
    assert kinds == ["terms.declined"], kinds

    got = W.pleas_answered(w)
    assert got == {"pet0": {"spare_year"}, "pet1": {W.REFUSED_PLEA}}, got
    assert _heard(w, PLEADERS[0], "pet0") == ["spare_year"] and _heard(w, PLEADERS[1], "pet1") == [W.REFUSED_PLEA] and _heard(w, PLEADERS[2], "pet2") == []
    for i, answered in ((0, True), (1, True), (2, False)):
        assert (f"pet{i}" not in W.pleas_held(w, w.persons[lords[i]])) is answered
        assert (W.petition_ignored_by(w, f"pet{i}") is None) is answered
    assert not _answers(w, lords[0], "pet0") and not _answers(w, lords[1], "pet1"), "an answered plea waits on nobody"


def test_each_cause_of_hunger_has_its_own_ask_and_a_crowd_goes_to_a_seat_that_can_grant_one(monkeypatch):
    """game-state. The paper asks what its cause calls for, only what its reader's seats can grant; a man complained of is judged, not granted bread."""
    w = build_realm(0)
    pid = PLEADERS[0]
    p = w.persons[pid]
    here, lord = W.containing_rung_of(p), W.governors_named(w, p)[0]
    w._subsistence_shortfall[pid] = {"grain"}
    want = {W.CUT_OFF: ("open_road",), W.HARBOUR_BROKEN: ("mend",), W.SHORT_OF_HANDS: ("send_home", "spare_year"),
            W.HARVEST_FAILED: ("spare_year",), W.TOO_MANY_MOUTHS: ("spare_year",)}
    assert set(want) == W.HUNGER_CAUSES == {c for a in asks() for c in a.causes}
    for cause, wanted in want.items():
        monkeypatch.setattr(W, "hunger_cause", lambda *a, _c=cause, **k: _c)
        assert W.petition_asks(w, here, lord, p) == (cause, wanted), cause
        assert W.petition_asks(w, here, pid, p) == (cause, ()), "a reader with no seat is asked for nothing"
    assert W.petition_asks(w, lord, lord, p)[0] is None and "judge" in W.petition_asks(w, lord, lord, p)[1]


def test_a_broken_harbour_is_told_from_too_many_mouths():
    """game-state. The town short of fish because its quay is wrecked says so; the same town with a sound quay does not."""
    w = build_realm(0)
    for g in w.rungs.values():
        g.stores = {}
    cause = lambda t: W.hunger_cause(w, t, W.subsistence_draw(w))
    towns = ("set_s_001", "set_s_018")
    assert [cause(t) for t in towns] == [W.TOO_MANY_MOUTHS] * 2
    for s in w.sites.values():
        if s.kind == "harbour":
            s.condition = 0
    assert [cause(t) for t in towns] == [W.HARBOUR_BROKEN] * 2
