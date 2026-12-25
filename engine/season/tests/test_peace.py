"""v17 BONDS/4 (change 17), the form and its acceptance: a peace is a covenant whose terms are the war, and accepting it releases the war (lane: the season loop's governance acts).

The route a letter takes (the card's steps 2 and 3) waits on L5's delivery and is not here.
"""
from __future__ import annotations

import pytest

from ..data.matrix import Step, WriteClass
from ..data.verbs import VERB_TABLE
from ..decision import options
from ..harness.populated import build_realm
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as Q
from ..seam.contest import Resolution
from ..state import gate
from ..state.carriers import Act, Proposition
from .test_cp_t09_declare import OWN, _declarer
from .test_in10_record_operands import _formed, _hold_document
from .test_in12_covenant import DUKE, OTHER, _covenant, _live, _utter, _world

pytestmark = pytest.mark.notice_off

WAR = "prop_war"
ENEMY = "fac_varfell"   # a faction with a seat that may wage (`gate.may_wage`)


def _fold(w, d, act):
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    return [e.kind for e in out]


def _commit(pid, prop, key):
    return Act(id=key, actor=pid, verb="commit", payload={"subject": prop})


def _peace_in_hand(w, pid, war, rid="rec_peace"):
    _hold_document(w, w.persons[pid], "dispensation", {"terms": war, "to": [pid], "at": None, "force": None, "form": "peace"}, rec_id=rid)


def _war(w, d):
    w.propositions[WAR] = Proposition(WAR, "WAR", "fac_a", "war", "fac_b", 0)
    for n, pid in enumerate((DUKE, OTHER)):
        assert _fold(w, d, _commit(pid, WAR, f"c_{n}")) == ["commitment.made"], "control failed -- the commit did not open"


def test_accepting_a_peace_releases_the_accepters_commit_and_opens_none():
    w, d = _world()
    _war(w, d)
    assert _fold(w, d, _commit(OTHER, WAR, "c_again")) == ["commitment.refused"], "control failed -- a second word was taken"
    _peace_in_hand(w, OTHER, WAR)
    assert _fold(w, d, _commit(OTHER, WAR, "c_peace")) == ["peace.accepted"]
    assert _live(w, OTHER, WAR) == []
    assert _live(w, DUKE, WAR) == ["commit"], "the accepter's act closed another man's word"


def test_a_peace_paper_never_joins_its_reader_to_the_war():
    w, d = _world()
    w.propositions[WAR] = Proposition(WAR, "WAR", "fac_a", "war", "fac_b", 0)
    _peace_in_hand(w, OTHER, WAR)
    assert _fold(w, d, _commit(OTHER, WAR, "c_peace")) == ["commitment.refused"]
    assert _live(w, OTHER, WAR) == []


def test_a_peace_is_drawn_up_on_a_war_and_on_nothing_else():
    w, d = _world()
    pid = _utter(w, d)
    act = _covenant(pid, key="cv_bad")
    act.payload["form"] = "peace"
    assert _fold(w, d, act) == ["covenant.refused"], "a peace was drawn up on terms that are no war"
    _war(w, d)
    act = _covenant(WAR, key="cv_peace")
    act.payload["form"] = "peace"
    assert _fold(w, d, act) == ["covenant.offered"]
    assert w.records["rec:cv_peace"].subject_matter["form"] == "peace"
    assert _live(w, DUKE, WAR) == ["commit"], "drafting terms on a war moved the maker's own commit"


def test_a_war_ends_when_both_heads_have_accepted_and_released():
    w = build_realm(0)
    d = SeasonDriver(w)
    head = _declarer(w)
    seat = next(t.object for t in w.persons[head].tenures if t.kind == "hold" and t.live and t.object in w.offices
                and gate.MUSTER_ACT in t.granted_acts and gate.seat_faction(w, t.object) == OWN)
    assert _fold(w, d, Act("a_decl", head, "declare", payload={"subject": ENEMY}, via=seat)) == ["war.declared"]
    war = next(p.id for p in w.propositions.values() if p.mood == Q.WAR_MOOD)
    other = next(p for p in sorted(Q.members(w, ENEMY)) if gate.may_wage(w, p, ENEMY))
    assert _fold(w, d, _commit(other, war, "c_other")) == ["commitment.made"]
    assert Q.at_war(w, OWN, ENEMY)
    _peace_in_hand(w, other, war)
    assert _fold(w, d, _commit(other, war, "c_peace")) == ["peace.accepted"]
    assert Q.at_war(w, OWN, ENEMY), "control failed -- the maker's own commit was gone before he released it"
    assert "commitment.ended" in _fold(w, d, Act("a_rel", head, "release", payload={"subject": war}))
    assert not Q.at_war(w, OWN, ENEMY)


def test_a_combatant_holding_a_peace_is_offered_the_answer_and_no_other_paper_reopens_a_word():
    """The chooser drops `commit` on a thing already held (`rosters.yaml: held_edge_declines`). A peace paper addressed to him is the one exception."""
    w = build_realm(0)
    d = SeasonDriver(w)
    head = _declarer(w)
    seat = next(t.object for t in w.persons[head].tenures if t.kind == "hold" and t.live and t.object in w.offices
                and gate.MUSTER_ACT in t.granted_acts and gate.seat_faction(w, t.object) == OWN)
    assert _fold(w, d, Act("a_decl", head, "declare", payload={"subject": ENEMY}, via=seat)) == ["war.declared"]
    war = next(p.id for p in w.propositions.values() if p.mood == Q.WAR_MOOD)
    other = next(p for p in sorted(Q.members(w, ENEMY)) if gate.may_wage(w, p, ENEMY))
    assert _fold(w, d, _commit(other, war, "c_other")) == ["commitment.made"]

    def offered():
        return any(c.verb == "commit" and c.subject == war
                   for q in Q.questions_for(w, w.persons[other]) for c in _formed(w, other, q))

    _hold_document(w, w.persons[other], "dispensation", {"terms": war, "to": [other], "at": None, "force": None}, rec_id="rec_writ")
    assert not offered(), "a paper that is no peace reopened a word he already holds"
    _peace_in_hand(w, other, war)
    assert offered(), "the man waging the war is never offered the peace in his hand"


def _declared_and_heard(monkeypatch):
    w = build_realm(0)
    d = SeasonDriver(w)
    head = _declarer(w)
    seat = next(t.object for t in w.persons[head].tenures if t.kind == "hold" and t.live and t.object in w.offices
                and gate.MUSTER_ACT in t.granted_acts and gate.seat_faction(w, t.object) == OWN)
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act("a_decl", head, "declare", payload={"subject": ENEMY}, via=seat), Resolution("Success", {}))
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return w, d, head, seat, next(p.id for p in w.propositions.values() if p.mood == Q.WAR_MOOD)


def test_a_peace_is_offered_only_on_a_war_the_maker_has_heard_declared(monkeypatch):
    w, d, head, seat, war = _declared_and_heard(monkeypatch)
    me = w.persons[head]
    row = VERB_TABLE["covenant"]
    peace = {"peace", "peace_letter"}
    forms = lambda subject: {b.get("form") for b in options._form_fan(me, row, [{"subject": subject, "to": "x"}], seat)}
    for t in me.tenures:
        if t.object == seat:
            t.payload = {**(t.payload or {}), "remit_acts": tuple(dict.fromkeys((*t.granted_acts, "issue")))}
    assert forms(war) >= peace, "a war he heard declared is offered no peace"
    assert forms(ENEMY) and not forms(ENEMY) & peace, "a peace was offered on terms that are no war"


@pytest.mark.parametrize("form, reaches", [("peace_letter", True), ("peace", False), ("homage", False)])
def test_only_a_peace_sent_by_letter_reaches_a_distant_enemy(monkeypatch, form, reaches):
    w, d, head, seat, war = _declared_and_heard(monkeypatch)
    w.fixtures = w.fixtures.sweep("intercept_chance", 0.0)   # NOTICE/4: the road, not the form, is what a draw decides
    here = Q.place_of(w, head)
    far = next(p for p in sorted(Q.members(w, ENEMY)) if Q.place_of(w, p) != here)
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act("a_cov", head, "covenant", via=seat, payload={"subject": war, "to": far, "form": form}),
                  Resolution("Success", {}))
    w.log.extend(out)
    expect = ["covenant.offered"] if form != "homage" else [e.kind for e in out]
    assert [e.kind for e in out] == expect
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    got = any(c.subject == "rec:a_cov" and c.predicate == "content:dispensation" for c in w.persons[far].ledger)
    assert got is reaches, (form, got)


def test_a_peace_sent_by_letter_is_offered_and_accepted_by_the_far_combatant(monkeypatch):
    """A letter gives its addressee the text and never the paper. CONTROL: the envoy's form, heard of and not held, is no answer."""
    for form, answers in (("peace_letter", True), ("peace", False)):
        w, d, head, seat, war = _declared_and_heard(monkeypatch)
        w.fixtures = w.fixtures.sweep("intercept_chance", 0.0)   # NOTICE/4: the road, not the form, is what a draw decides
        here = Q.place_of(w, head)
        far = next(p for p in sorted(Q.members(w, ENEMY)) if Q.place_of(w, p) != here)
        assert _fold(w, d, _commit(far, war, "c_far")) == ["commitment.made"]
        w.step, w.frozen = Step.RESOLVE, False
        out = d._fold(w, mint_token(w, WriteClass.ACTS), Act("a_cov", head, "covenant", via=seat, payload={"subject": war, "to": far, "form": form}),
                      Resolution("Success", {}))
        w.log.extend(out)
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        if form == "peace":      # he hears what it says and holds nothing
            _hold_document(w, w.persons[far], "dispensation", w.records["rec:a_cov"].subject_matter, rec_id="rec:a_cov", held=False)
        assert not any(t.kind == "hold" and t.object == "rec:a_cov" and t.subject == far for t in w.tenures), "control failed -- he holds the paper"
        def offered():
            return any(c.verb == "commit" and c.subject == war for q in Q.questions_for(w, w.persons[far]) for c in _formed(w, far, q))

        assert offered() is answers, form
        assert _fold(w, d, _commit(far, war, "c_peace")) == (["peace.accepted"] if answers else ["commitment.refused"]), form
        assert bool(_live(w, far, war)) is not answers, form
        if answers:
            d.witness(mint_token(w, WriteClass.INTERIOR), w.log[-1:])
            assert not offered(), "a peace already accepted is offered again"
