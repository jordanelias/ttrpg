"""v19 PLEA: a town says why it is hungry and what it asks; its lord grants, refuses or is silent; the town hears which."""
from __future__ import annotations

from dataclasses import replace

import pytest

from ..boot.realm import build_realm
from ..data.content import asks
from ..data.matrix import Step, WriteClass
from ..data.verbs import NO_DEFIANCE, PURSUIT_PROJECTION
from ..data.requires import Observation
from ..decision import choose as C
from ..decision.choose import TERM_NAMES, Ranked, deliberation_memo, owed_first, score_terms, settle_answers
from ..decision.options import opening_set
from ..harness.play_surface import asked_of
from ..loop import effects_information as E
from ..loop import resolve as R
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as W
from ..state.carriers import Act, Candidate, Claim, Event, Question, Scene, Tenure, View
from ..queries.person_q import listed_wrong, pursuit_lean
from ..state.ids import ROOT
from ..data.days import WROTE
from .test_fa_decree_binds import _issue
from ._seat_at_success import writ_at_success  # noqa: F401
from .test_in12_covenant import DUKE, OTHER, _draw, _move, _utter, _world, give_at_success  # noqa: F401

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

    waiting = lambda i: ("petition_held", f"pet{i}") in asked_of(W.questions_for(w, w.persons[lords[i]]), w.records)     # WAITING: what the seated lord is shown
    assert all(waiting(i) for i in range(3))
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

    _run(w, d, Act(id="late", actor=lords[1], verb="issue", via=g.operands["via"], payload={**grant["issue"].operands, "subject": "pet1", "plea": "pet1", "to": PLEADERS[1], "at": w.records["pet1"].subject_matter["terms"]}))
    got = W.pleas_answered(w)
    assert got == {"pet0": {"spare_year"}, "pet1": {W.REFUSED_PLEA}}, got
    assert _heard(w, PLEADERS[0], "pet0") == ["spare_year"] and _heard(w, PLEADERS[1], "pet1") == [W.REFUSED_PLEA] and _heard(w, PLEADERS[2], "pet2") == []
    for i, answered in ((0, True), (1, True), (2, False)):
        assert (f"pet{i}" not in W.pleas_held(w, w.persons[lords[i]])) is answered
        assert (W.petition_ignored_by(w, f"pet{i}") is None) is answered
    assert not _answers(w, lords[0], "pet0") and not _answers(w, lords[1], "pet1"), "an answered plea waits on nobody"
    assert [waiting(i) for i in range(3)] == [False, False, True]
    w.fixtures = w.fixtures.sweep("ledger_cap", 5)      # a full memory: the petition still waiting stays in it
    _run(w, d, Act(id="more", actor=lords[2], verb="petition", payload={"record": "another", "subject": PLEADERS[2], "to": lords[2], "from": PLEADERS[2]}))
    holds = lambda i: any(c.subject == f"pet{i}" and c.predicate == "content:petition" for c in w.persons[lords[i]].ledger)
    assert holds(2), "a waiting petition was forgotten"


def test_each_cause_of_hunger_has_its_own_ask_and_a_crowd_goes_to_a_seat_that_can_grant_one(monkeypatch):
    """game-state. The paper asks what its cause calls for, only what its reader's seats can grant; a man complained of has no cause of hunger."""
    w = build_realm(0)
    pid = PLEADERS[0]
    p = w.persons[pid]
    here, lord = W.containing_rung_of(p), W.governors_named(w, p)[0]
    w._subsistence_shortfall[pid] = {"grain"}
    want = {W.CUT_OFF: ("open_road",), W.HARBOUR_BROKEN: ("mend",), W.SHORT_OF_HANDS: ("send_home", "spare_year"),
            W.HARVEST_FAILED: ("spare_year",), W.TOO_MANY_MOUTHS: ("spare_year",), W.SHIP_MISSING: ("spare_year",)}
    assert set(want) == W.HUNGER_CAUSES == {c for a in asks() for c in a.causes}
    for cause, wanted in want.items():
        monkeypatch.setattr(W, "hunger_cause", lambda *a, _c=cause, **k: _c)
        assert W.petition_asks(w, here, lord, p) == (cause, wanted), cause
        assert W.petition_asks(w, here, pid, p) == (cause, ()), "a reader with no seat is asked for nothing"
    assert W.petition_asks(w, lord, lord, p)[0] is None, "a man complained of is no hunger"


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


def test_a_refused_crowd_may_rise_as_an_ignored_one_may():
    """game-state. A crowd asks before it riots: a plea refused has been asked, as a silent one has; a plea granted has not been refused."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    lord = _plead(w, d, pid, "pet")
    here = W.containing_rung_of(w.persons[pid])
    w.log.append(_hunger_began(w, W.settlement_at(w, here)))
    assert _run(w, d, Act(id="no", actor=lord, verb="evade / defy", payload={"subject": "pet", "plea": "pet"})) == ["terms.declined"]
    w.tick += 2
    assert W.has_asked_and_not_risen(w, w.persons[pid], here)


def _hunger_began(w, town):
    return Event(id="ev_hunger", kind=W.HUNGER_BEGAN, changes=[], causes=[ROOT], emitted_at=0, observed=(Observation(town, "hunger", "starving"),))


def test_one_petition_is_not_both_granted_and_refused():
    """game-state. A lord who draws a grant and a no for one paper does the first and not the second; two grants of different asks are one side. CONTROL: two papers, two answers."""
    grant = lambda rid, ask: Candidate("issue", rid, {"plea": rid, "ask": ask})
    no = lambda rid: Candidate("evade / defy", rid, {"subject": rid, "plea": rid})
    kept = settle_answers([grant("a", "spare_year"), no("a"), grant("a", "mend"), no("b"), grant("b", "spare_year")])
    assert [(c.verb, c.subject) for c in kept] == [("issue", "a"), ("issue", "a"), ("evade / defy", "b")], kept


def test_a_lord_is_asked_to_judge_only_where_the_lord_can():
    """game-state. A case is opened on a wrong. Where neither the asker nor the lord holds one, the lord is not asked to judge, and can still say no. """
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    p = w.persons[pid]
    here, lord = W.containing_rung_of(p), W.governors_named(w, p)[0]
    accused = next(x for x in sorted(w.persons) if x not in (lord, pid) and not w.persons[x].is_cohort and not w.seat_holds(x) and W.granting_seat(w, lord, "open_case", pid, x))
    assert _run(w, d, Act(id="f", actor=pid, verb="petition", payload={"record": "pet", "subject": accused, "to": lord, "from": here})) == ["petition.filed"]
    assert "asks" not in w.records["pet"].subject_matter
    assert set(_answers(w, lord, "pet")) == {"evade / defy"}
    no = _answers(w, lord, "pet")["evade / defy"]
    _run(w, d, Act(id="no", actor=lord, verb="evade / defy", payload=dict(no.operands)))
    w.tick += 1
    d.matter(mint_token(w, WriteClass.MATTER), [])
    assert "pet" not in W.docketed_petitions(w), "the lord said no and the season put it before the bench anyway"


def test_a_plea_to_judge_carries_the_wrong_and_the_lord_may_open_the_case_on_it():
    """game-state. The asker holds a wrong against a named person; the paper carries it; the lord, who held none, holds it as something told and may open the case (`ED-SC-0105`); the case
    grants the plea. CONTROL: an asker who holds no wrong carries none, and the lord is not asked."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    p = w.persons[pid]
    here, lord = W.containing_rung_of(p), W.governors_named(w, p)[0]
    accused = next(x for x in sorted(w.persons) if x not in (lord, pid) and not w.persons[x].is_cohort and not w.seat_holds(x) and W.granting_seat(w, lord, "open_case", pid, x))
    assert listed_wrong(w.persons[lord].ledger, accused) is None
    p.ledger.append(Claim("c_wrong", pid, accused, "record.forged", True, 0, "firsthand", 100, "own"))
    assert _run(w, d, Act(id="f", actor=pid, verb="petition", payload={"record": "pet", "subject": accused, "to": lord, "from": here})) == ["petition.filed"]
    assert w.records["pet"].subject_matter["asks"] == ["judge"]
    told = [c for c in w.persons[lord].ledger if c.subject == accused and c.predicate == "record.forged"]
    assert told and told[0].source == "told_by" and told[0].chain == (pid,), told
    case = _answers(w, lord, "pet")["open_case"]
    kinds = _run(w, d, Act(id="case", actor=lord, verb="open_case", via=case.operands.get("via"), payload={k: v for k, v in case.operands.items() if k != "via"}))
    assert "plea.granted" in kinds, kinds
    assert W.pleas_answered(w)["pet"] == {"judge"}
    assert "pet" in W.docketed_petitions(w), "the case named no paper, so the season would docket the plea a second time"


def test_a_plea_of_hunger_falls_when_its_town_is_fed():
    """game-state. A town fed again is owed nothing on its old plea: it waits on nobody and offers no answer. CONTROL: a season later, while the petitioner still goes short or the town reads hungry, it waits."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    lord = _plead(w, d, pid, "pet")
    town = W.settlement_at(w, W.containing_rung_of(w.persons[pid]))
    w.tick += 1
    assert "pet" in W.pleas_held(w, w.persons[lord]), "still short"
    del w._subsistence_shortfall[pid]
    w.log.append(_hunger_began(w, town))
    assert "pet" in W.pleas_held(w, w.persons[lord]), "the town still reads hungry"
    w.log.append(Event(id="ev_fed", kind=W.HUNGER_ENDED, changes=[], causes=["ev_hunger"], emitted_at=w.tick, observed=(Observation(town, "hunger", "fed"),)))
    assert "pet" not in W.pleas_held(w, w.persons[lord]) and not _answers(w, lord, "pet")
    w.fixtures = w.fixtures.sweep("ledger_cap", 5)      # and a fed town's petition is let go from a full memory
    _run(w, d, Act(id="more", actor=pid, verb="petition", payload={"record": "another", "subject": pid, "to": lord, "from": pid}))
    assert not any(c.subject == "pet" and c.predicate == "content:petition" for c in w.persons[lord].ledger)


def test_a_town_pleads_past_a_lord_it_has_heard_is_captive():
    """game-state. A lord heard of in a taking and held is passed over for the lord above; released, pleaded to again. CONTROL: the news alone does not do it, since it names the taker too."""
    w = build_realm(0)
    p = w.persons[PLEADERS[0]]
    named = W.governors_named(w, p)
    lord = named[0]
    assert len(named) > 1, "this town has no lord above to turn to"
    p.ledger.append(Claim("c_taken", p.id, lord, "arrest.made", True, 1, "told_by", 100, "own", chain=("p_npc_020",)))
    assert W.governors_named(w, p)[0] == lord, "the lord may as well have made the arrest"
    cell = Tenure("t_cell", lord, "off_duke_varfell", "detain", since=1)
    w.add_tenure(cell)
    assert W.governors_named(w, p)[0] != lord
    w.persons[lord].tenures.remove(cell)
    w.discard_caches()
    assert W.governors_named(w, p)[0] == lord


def test_one_offer_of_peace_answers_every_plea_for_that_road(monkeypatch):
    """game-state. Two towns ask one lord to open the road; one offer to whoever cuts it is counted a grant for both. Each town hears. CONTROL: an offer to someone who cuts no road grants nothing."""
    for enemy, want in (("p_foe", {"pet0", "pet1"}), ("p_other_man", set())):
        w = build_realm(0)
        d = SeasonDriver(w)
        monkeypatch.setattr(W, "hunger_cause", lambda *a, **k: W.CUT_OFF)
        lord = _plead(w, d, PLEADERS[0], "pet0")
        p = w.persons[PLEADERS[0]]
        here = W.containing_rung_of(p)
        w._subsistence_shortfall["cohort_guard_off_duke_varfell"] = {"grain"}
        assert _run(w, d, Act(id="second", actor=PLEADERS[0], verb="petition", payload={"record": "pet1", "subject": here, "to": lord, "from": here})) == ["petition.filed"]
        assert {r for r in W.pleas_held(w, w.persons[lord])} == {"pet0", "pet1"}
        monkeypatch.setattr(R, "road_enemies", lambda w_, town: (("p_foe", "s"),))
        act = Act(id="peace", actor=lord, verb="covenant", payload={"subject": "s", "to": enemy, "form": "peace_letter", "plea": "pet0", "ask": "open_road"})
        w.acts.append(act)
        out = R._answers_a_plea(d, w, act, [], [object()], None, False, None)
        assert {o.subject for e in out for o in e.observed} == want, (enemy, out)
        if want:
            granted = next(e for e in out if e.kind == W.PLEA_GRANTED)
            assert W.offers_answered(w, act, granted) == {W.issuer_of(w, "pet0"), W.issuer_of(w, "pet1")} - {None, lord}


def test_a_grant_that_leaves_the_cause_standing_does_not_close_the_matter(monkeypatch):
    """game-state. A season after a grant, a town still hungry may ask again and its lord sees the plea once more. CONTROL: within the season the grant holds it closed."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    lord = _plead(w, d, pid, "pet")
    g = _answers(w, lord, "pet")["issue"]
    assert "plea.granted" in _run(w, d, Act(id="grant", actor=lord, verb="issue", via=g.operands["via"], payload=dict(g.operands)))
    w.log.append(_hunger_began(w, W.settlement_at(w, W.containing_rung_of(w.persons[pid]))))
    monkeypatch.setattr(W, "hunger_cause", lambda *a, **k: w.records["pet"].subject_matter["cause"])      # the draw still reads the town short of the same thing
    w.tick += 1
    assert not W.grant_failed(w, "pet") and "pet" not in W.pleas_held(w, w.persons[lord])
    w.tick += 1
    assert W.grant_failed(w, "pet") and "pet" in W.pleas_held(w, w.persons[lord])
    assert "evade / defy" in _answers(w, lord, "pet")
    assert "plea.granted" in _run(w, d, Act(id="again", actor=lord, verb="issue", via=g.operands["via"], payload=dict(g.operands)))
    assert not W.grant_failed(w, "pet") and "pet" not in W.pleas_held(w, w.persons[lord]), "a second grant closes it again"


def test_a_written_answer_owed_is_packed_before_a_paper_nobody_asked_for():
    """game-state. A lord with one written piece left answers the plea and not the unasked writ, though the writ is scored higher. CONTROL: with no plea on the question the order stands."""
    letters = [Candidate("covenant", "s", {"to": to, "plea": "pet", "ask": "open_road"}) for to in ("p_foe", "p_other_foe")]
    assert len(settle_answers(Ranked(letters))) == 1, "one offer of peace a plea"
    road = [Candidate("covenant", "s", {"to": "p_foe", "plea": "pet", "ask": "open_road"}), Candidate("evade / defy", "pet2", {"plea": "pet2"}), Candidate("covenant", "s", {"to": "p_foe", "plea": "pet2", "ask": "open_road"})]
    assert [c.operands["plea"] for c in settle_answers(Ranked(road))] == ["pet"], "the offer that grants the second plea leaves it neither refused nor offered again"
    w = build_realm(0)
    p = w.persons["p_npc_052"]
    unasked = Candidate("issue", "a_creed", {"to": "p_npc_036"})
    owed = Candidate("issue", "pet", {"to": "c", "plea": "pet", "ask": "spare_year"})
    ranked = Ranked([unasked, owed])
    ranked.leans = lambda c: True
    q = Question("q", "need", ("pet",), "pet", occasions=(("pet", "petition_held"),))
    assert [c.subject for c in owed_first(p, ranked, 5, w.fixtures, q)] == ["pet", "a_creed"]
    assert [c.subject for c in owed_first(p, ranked, 5, w.fixtures, replace(q, occasions=()))] == ["a_creed", "pet"]


def _leaned(w, pid, q, c):
    """The three terms that read a verb's leanings: `pursuit`, `aim`, `duty`."""
    p = w.persons[pid]
    t = dict(zip(TERM_NAMES, score_terms(p, c, w.fixtures, deliberation_memo(p, w.fixtures), None, q)))
    return t["pursuit"], t["aim"], t["duty"]


def test_a_lords_no_to_a_town_is_no_defiance():
    """game-state. The town asks from beneath: the written no carries none of the leanings of disobeying. CONTROL: the same no unmarked does carry them."""
    w = build_realm(0)
    d = SeasonDriver(w)
    checked = 0
    for i, pid in enumerate(PLEADERS):
        lord = _plead(w, d, pid, f"pet{i}")
        no = _answers(w, lord, f"pet{i}")["evade / defy"]
        q = next(q for q in W.questions_for(w, w.persons[lord]))
        assert _leaned(w, lord, q, no) == (0.0, 0.0, 0.0), _leaned(w, lord, q, no)
        unmarked = Candidate(no.verb, no.subject, {k: v for k, v in no.operands.items() if k != NO_DEFIANCE})
        checked += _leaned(w, lord, q, unmarked)[0] != 0.0
    assert checked, "no lord here holds a pursuit that leans on defiance: the test sees nothing"


@pytest.mark.usefixtures("writ_at_success")
def test_a_no_to_one_who_stands_over_is_still_defiance():
    """game-state. A writ from the Duke's seat to a person beneath it: the no carries the leanings it carried before."""
    w, d = _world()
    rec = _issue(w, d)
    w.persons[OTHER].pursuits = {next(e for e in sorted(PURSUIT_PROJECTION) if pursuit_lean("evade / defy", e)): 1.0}
    checked = 0
    for q in W.questions_for(w, w.persons[OTHER]):
        for c in opening_set(w.persons[OTHER], View(OTHER, [], w.fixtures.get("view_k"), q), q, w.fixtures):
            if c.verb == "evade / defy" and c.subject == rec.id:
                assert NO_DEFIANCE not in c.operands, c.operands
                assert _leaned(w, OTHER, q, c)[0] != 0.0
                checked += 1
    assert checked


def test_an_answer_to_a_plea_is_weighed_by_the_asker_and_by_what_it_promises(monkeypatch):
    """game-state. One plea, by how the asker is liked: the grant gains what the no loses. A year free of levies costs the lord what they promise besides (ED-FA-0144): they give it to somebody they are fond of and
    sooner not to one they care little for. CONTROL: the same answer promising nothing costs nothing."""
    w = build_realm(0)
    pid = PLEADERS[0]
    p = w.persons[_plead(w, SeasonDriver(w), pid, "pet0")]
    got = _answers(w, p.id, "pet0")
    worth = lambda liked, c: C._stance_arm(p, c, w.fixtures, {pid: liked})
    spare, no = got["issue"], got["evade / defy"]
    free = replace(spare, operands={**spare.operands, "form": None})
    for liked in (4.0, 1.0, -1.0):
        assert worth(liked, free) == -worth(liked, no) == liked
        assert worth(liked, spare) - liked == pytest.approx(worth(0.0, spare))
    assert worth(1.0, spare) < 0.0 < worth(4.0, spare)


def test_a_lord_who_can_give_nothing_sends_the_plea_up_and_the_town_hears(monkeypatch):
    """game-state. No "no": the plea goes to the lord above, the town is told, the matter waits on that lord now, and their grant reaches the town. The answer takes none of the written five."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    low = W.governors_named(w, w.persons[pid])[0]
    monkeypatch.setattr(E, "petition_asks", lambda *a, **k: (W.TOO_MANY_MOUTHS, ()))
    assert _plead(w, d, pid, "pet") == low
    monkeypatch.undo()
    high = W.above_who_could(w, low, "pet")
    assert high and high != low, "nobody above could: the test sees nothing"
    got = _answers(w, low, "pet")
    assert set(got) == {"petition"}, got
    up = Act(id="up", actor=low, verb="petition", payload=dict(got["petition"].operands), form=WROTE)
    assert Scene("s", low, (up,)).wrote == 0, "an answer owed to a petition is counted apart"
    assert "petition.filed" in _run(w, d, up)
    assert W.pleas_answered(w)["pet"] == {W.PASSED_PLEA} and _heard(w, pid, "pet") == [W.PASSED_PLEA]
    assert "rec:up" in W.pleas_held(w, w.persons[high]) and "pet" not in W.pleas_held(w, w.persons[low])
    g = _answers(w, high, "rec:up")["issue"]
    _run(w, d, Act(id="given", actor=high, verb="issue", via=g.operands["via"], payload=dict(g.operands)))
    assert _heard(w, pid, "rec:up"), "the grant above reaches the town that first asked"
    other = PLEADERS[1]      # CONTROL: a lord with nothing to give and nobody above says no, and the town is told why
    lord = _plead(w, d, other, "pet2")
    with monkeypatch.context() as m:
        m.setattr(W, "above_who_could", lambda *a: "")
        m.setattr(W, "open_asks", lambda w_, p_, f=W.open_asks: tuple(r for r in f(w_, p_) if r[0] != "pet2" or not r[1]))      # nothing they could do
        bare = _answers(w, lord, "pet2")
    assert set(bare) == {"evade / defy"}, bare
    _run(w, d, Act(id="bare", actor=lord, verb="evade / defy", payload=dict(bare["evade / defy"].operands)))
    assert [c.value for c in w.persons[other].ledger if c.subject == "pet2" and c.predicate == W.PLEA_WHY] == ["nothing_to_give"]


@pytest.mark.parametrize("dead", [False, True])
def test_a_town_asks_again_of_the_successor_it_has_heard_of(dead):
    """game-state. A lord dead or out of the post: the asker who has heard asks the successor and is answered. CONTROL: one who has not heard does not ask again, of them or of anyone above."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    p = w.persons[pid]
    here = W.containing_rung_of(p)
    old = _plead(w, d, pid, "pet")
    new = next(x for x in sorted(w.persons) if x != pid and not w.persons[x].is_cohort and not w.seat_holds(x))
    held = list(w.seat_holds(old))
    for t in held:
        w.persons[old].tenures.remove(t)
        w.add_tenure(replace(t, subject=new, id=f"{t.id}_next"))
    if dead:
        del w.persons[old]
    other = next(s for s in W.seats_over(w, here) if s not in {t.object for t in held})      # a post the old lord once GAVE: the news of it names them too, and keeps them no lord
    for about, what, value in ((other, "tenure.opened", True), (new, "tenure.opened", True), (old, "tenure.opened", True), (other, "held_by", new)):
        p.ledger.append(Claim(f"c_gave_{about}_{what}", pid, about, what, value, 1, "told_by", 100, "own", lap=0))
    w.discard_caches()
    assert W.unfiled_matters(w, p, (here,)) == (), "nobody has told them: the old paper still stands"
    for t in held:
        p.ledger.append(Claim(f"c_shut_{t.object}", pid, t.object, "tenure.closed", True, 1, "told_by", 100, "own", lap=1))
        for who in (t.object, new):
            p.ledger.append(Claim(f"c_open_{t.object}_{who}", pid, who, "tenure.opened", True, 1, "told_by", 100, "own", lap=2))
    assert W.governors_named(w, p)[0] == new and W.unfiled_matters(w, p, (here,)) == (here,)
    w.tick += 1
    assert _plead(w, d, pid, "pet_again") == new
    no = _answers(w, new, "pet_again")["evade / defy"]
    _run(w, d, Act(id="no", actor=new, verb="evade / defy", payload=dict(no.operands)))
    assert _heard(w, pid, "pet_again") == [W.REFUSED_PLEA]
