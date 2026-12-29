"""v19 DECLINE (D5: *"they accept, refuse or take it away to think about"*): a paper read by post is refused by letter."""
from __future__ import annotations

import pytest

from ..data.days import WROTE
from ..data.rosters import FORM_KEY
from ..queries.person_q import terms_worth
from ..state.ids import draw_factory
from ..loop import resolve as resolve_step
from ..data.rosters import PURSUIT_AXES
from ..data.verbs import align_kind
from ..epistemic import EVENT_REACH, STRIFE_REACH
from ..data.matrix import WriteClass
from ..loop.driver import mint_token
from ..decision.choose import _sample_order, pack_scenes, stance_term
from ..queries.world_q import questions_for
from ..queries.world_q import covenant_in_force, declines_offer, is_offer, reach_query, terms_in_hand
from ..seam.contest import Resolution
from ..state.carriers import Act, Record
from ..data.matrix import Step
from .test_in12_covenant import DUKE, OTHER, _accepts, _commits_formed, _draw, _move, _utter, _world, covenant_at_success, give_at_success  # noqa: F401
from .test_in10_record_operands import _formed

pytestmark = pytest.mark.usefixtures("give_at_success", "covenant_at_success")


def _no_die(monkeypatch):
    """Any draw by the fold is a failure: an offer's answer takes none."""
    def rolled(*a, **k):
        raise AssertionError("a die was rolled for an offer's answer")
    monkeypatch.setattr(resolve_step, "draw_factory", rolled)


def _noes(w, pid=OTHER):
    from ..queries.world_q import questions_for
    return [c for q in questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.verb == "evade / defy" and c.subject == "rec:cv_c"]


def test_a_paper_read_by_post_is_refused_by_letter_and_closed_for_both(monkeypatch):
    """game-state. Offered beside his word; one written piece; the maker learns it; it asks no one again and binds nobody, a later word on the terms included, however full a ledger.
    A paper in his hand is refused the same way."""
    w, d = _world()
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    assert _noes(w), "a paper in his hand is refused as a posted one is"

    w, d = _world()
    _move(w, OTHER, "R")
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    assert _noes(w) and _commits_formed(w, pid), "both answers are open to him"
    r = reach_query(w, w.persons[OTHER], {})("evade / defy", {"subject": "rec:cv_c"})
    assert (r.form, r.days, r.other) == (WROTE, 0, DUKE)
    w.records["rec:cv_c"].stages = [(-1, "due", "cv_c")]      # its stages run out: the offer stands, and so may the no
    act = Act(id="no", actor=OTHER, verb="evade / defy", payload={"subject": "rec:cv_c"}, form=WROTE)
    w.step, w.frozen = Step.RESOLVE, False
    _no_die(monkeypatch)
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))     # through the contest: a no to an offer is not drawn
    w.log.extend(out)
    d.act_of.update((e.id, act) for e in out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert [e.kind for e in out][0] == "terms.declined"
    assert _accepts(w, d, pid) == ["commitment.refused"], "one season, one answer: no yes to what was just turned down"
    assert any(c.predicate == "terms.declined" and c.subject == "rec:cv_c" for c in w.persons[DUKE].ledger), "the maker was not told"
    # it is no defiance: those there and the maker know of it and no one else, and it is judged by nobody
    assert "terms.declined" not in {**EVENT_REACH, **STRIFE_REACH} and not any(align_kind("terms.declined", ax) for ax in PURSUIT_AXES)
    w.tick += 1
    w.fixtures = w.fixtures.sweep("ledger_cap", 4)      # most of what each holds goes; the no to a standing paper is not what goes
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert any(c.predicate == "terms.declined" and c.subject == "rec:cv_c" for c in w.persons[OTHER].ledger), "he forgot he refused"
    assert terms_in_hand(w, w.persons[OTHER]) == () and _noes(w) == []
    assert _accepts(w, d, pid) == ["commitment.made"]
    assert covenant_in_force(w, "rec:cv_c") == 0.0, "a refused paper bound"


def test_the_same_offer_leans_to_yes_from_a_friend_and_to_no_from_someone_wronged_by_and_neither_is_drawn(monkeypatch):
    """game-state (v19 REGARD). The question carries the offer's maker beside its paper and its terms; liking them raises the yes and lowers the no, and the yes takes no draw. CONTROL: the same
    paper, the same reader, only what they think of its maker changed."""
    scored = {}
    for feel in (1, -1):
        w, d = _world()
        _move(w, OTHER, "R")
        pid = _utter(w, d)
        assert _draw(w, d, pid) == ["covenant.offered"]
        p = w.persons[OTHER]
        p.stance = [(DUKE, feel, 5)]
        q = next(q for q in questions_for(w, p) if q.issuers)
        assert dict(q.issuers)[pid] == dict(q.issuers)["rec:cv_c"] and dict(q.issuers)[pid][:2] == (DUKE, "rec:cv_c")
        picks = {c.verb: c for c in _formed(w, OTHER, q) if (c.verb, c.subject) in {("commit", pid), ("evade / defy", "rec:cv_c")}}
        scored[feel] = {v: stance_term(p, c, w.fixtures) for v, c in picks.items()}
        mint = lambda *a: ":".join(a)
        for order in (("commit", "evade / defy"), ("evade / defy", "commit")):      # both take now that neither is drawn, so one stretch packs one
            done = [a.verb for sc in pack_scenes(p, [picks[v] for v in order], 5, w.fixtures, mint) for a in sc.acts]
            assert done == [order[0]], (order, done)
    assert scored[1]["commit"] > 0 > scored[-1]["commit"] and scored[1]["evade / defy"] < 0 < scored[-1]["evade / defy"], scored
    _no_die(monkeypatch)
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="yes", actor=OTHER, verb="commit", payload={"subject": pid}, form=WROTE)], contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in out] == ["commitment.made"] and [e.degree for e in out] == ["Success"], "a yes to an offer was left to a draw"


def test_from_the_same_maker_a_dear_ask_is_refused_more_often_than_a_cheap_one():
    """game-state (v19 ASKED). Homage asks one relief and promises three forbearances; a farm lease asks rent every season and promises one. Same maker, same reader, same draws of their
    choice: the lease is refused first more often. CONTROL: the two differ in nothing but the form on the paper."""
    firsts, worth = {}, {}
    for form in ("homage", "farm"):
        w, d = _world()
        _move(w, OTHER, "R")
        pid = _utter(w, d)
        assert _draw(w, d, pid, form=form) == ["covenant.offered"]
        p = w.persons[OTHER]
        q = next(q for q in questions_for(w, p) if q.issuers)
        picks = [c for c in _formed(w, OTHER, q) if (c.verb, c.subject) in {("commit", pid), ("evade / defy", "rec:cv_c")}]
        worth[form] = {c.verb: stance_term(p, c, w.fixtures) for c in picks}
        refused = 0
        for seed in range(200):
            order = _sample_order(picks, lambda c: stance_term(p, c, w.fixtures), p, w.fixtures, draw_factory(seed, lambda: 0))
            refused += order[0].verb == "evade / defy"
        firsts[form] = refused
    assert worth["farm"]["commit"] < worth["homage"]["commit"] and worth["farm"]["evade / defy"] > worth["homage"]["evade / defy"], worth
    assert firsts["farm"] > firsts["homage"], (firsts, worth)
    p.manner_offset = {}
    def lease(pursuit):     # the same lease, weighed by what each lives for: rent is a transfer, which wealth leans toward
        p.pursuits = {pursuit: 1.0}
        return terms_worth(p, {FORM_KEY: "farm"}, None)
    assert lease("wealth") > lease("honour")

    w, d = _world()     # the same maker asks again on the same terms: the newer paper replaces the older, which can be neither accepted nor refused
    _move(w, OTHER, "R")
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"] and _draw(w, d, pid, form="homage", key="cv_d") == ["covenant.offered"]
    assert terms_in_hand(w, w.persons[OTHER]) == tuple(sorted((pid, "rec:cv_d")))


def test_a_no_to_a_grant_that_asks_nothing_defies_nobody():
    """game-state. An immunity asks nothing of the one it is made to, so turning it down is no defiance; a march grant asks its garrison kept and a bare decree is an order. CONTROL: the two differ in the paper's form."""
    w, _ = _world()
    for form, offer in (("immunity", True), ("march", False), (None, False)):
        w.records["rec:g"] = Record("rec:g", "R", "dispensation", subject_matter={"terms": OTHER, "to": [OTHER], "at": None, "force": None, **({FORM_KEY: form} if form else {})})
        no = Act(id="no", actor=OTHER, verb="evade / defy", payload={"subject": "rec:g"})
        assert declines_offer(w, no) is offer, form
        assert is_offer(w, "rec:g") is offer, form
