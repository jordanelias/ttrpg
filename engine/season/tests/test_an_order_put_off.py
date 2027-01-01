"""v17 M.D5 (DAYS-ANSWER): WHO IS GIVEN AN ORDER OBEYS IT, REFUSES IT, OR PUTS IT OFF, on their own days. Put off, it stays in their hands, its giver hears that it waits, and left until it runs out it
counts once, as silence does. The world and the helpers are `test_fa_decree_binds.py`'s: the Duke, through his seat, orders one clerk."""

from __future__ import annotations

import pytest

from ..data.days import OWN, ROAD, WORK, Reach
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import WriteClass
from ..data.verbs import ALIGNMENT, WRIT_ANSWERS, align_kind
from ..decision.budget import Allowance
from ..decision.choose import Ranked, make_ranker, pack_scenes, put_off_first
from ..decision.questions import assemble
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..queries.person_q import COMPLIANCE_DEFERRED, WRIT_ANSWERED_KINDS
from ..state.carriers import PUT_OFF, Act, Candidate, Claim, Person, Tenure
from ..state.ids import draw_factory
from ._commit_helpers import answers_at
from ._seat_at_success import writ_at_success  # noqa: F401  (fixtures)
from .test_fa_decree_binds import COMPLY, DEFY, DUKE, OTHER, _issue, _mature_all, _withheld_claims, _world
from .test_in12_covenant import SEAT
from .test_in10_record_operands import _resolve
from .test_in53_vacancy_need import _formed

pytestmark = [pytest.mark.usefixtures("writ_at_success"), pytest.mark.notice_off]
ME = "p_me"


def _reach(verb, payload, via):
    if payload.get(PUT_OFF):
        return Reach(OWN, 0, None, True)
    if verb == COMPLY and payload["subject"].startswith("far"):
        return Reach(ROAD, 7, None)
    if verb == "build":
        return Reach(WORK, 30, None)
    return Reach(OWN, 1, None, verb in (COMPLY, DEFY))


def _pack(cands, person=None, **kw):
    allow = Allowance(5, **{"wrote": 5, "day": 1, "last": 18, "end": 90, "reach": _reach, **kw})
    got = pack_scenes(person or Person(ME), cands if isinstance(cands, Ranked) else list(cands), allow, DEFAULT_FIXTURES, lambda *a: ":".join(a))
    return [(a.verb, a.subject if hasattr(a, "subject") else a.payload["subject"], bool(a.payload.get(PUT_OFF)), sc.days) for sc in got for a in sc.acts]


def _orders(n, stem="o"):
    return [Candidate(COMPLY, f"{stem}{k}") for k in range(n)]


@pytest.mark.parametrize("end", [90, 4])
def test_no_more_are_obeyed_than_there_are_days_and_the_rest_are_put_off(end):
    """In any stretch, and in the season's last."""
    got = _pack(_orders(10), last=4, end=end)
    assert got == [(COMPLY, f"o{k}", False, 1) for k in range(4)] + [(COMPLY, f"o{k}", True, 0) for k in range(4, 10)]


def test_one_already_put_off_is_not_put_off_again_and_a_refusal_with_no_day_sends_no_word():
    p = Person(ME, ledger=[Claim("c", ME, "o1", COMPLIANCE_DEFERRED, True, 0, "firsthand", 100, "own", 3, doer=ME)])
    assert _pack(_orders(3), p, day=5, last=4) == [(COMPLY, "o0", True, 0), (COMPLY, "o2", True, 0)]
    assert _pack([Candidate(DEFY, "o0")], day=5, last=4) == []


def test_what_was_put_off_is_answered_before_anything_new_the_longest_put_off_first():
    """Whether or not he leans to it, and with whichever answer he ranks the higher. CONTROLS: one answered since; a player's own order, left as they named it; the road to a court, which still comes first."""
    put = lambda n, rid, kind, lap: Claim(n, ME, rid, kind, True, 0, "firsthand", 100, "own", lap, doer=ME)
    p = Person(ME, ledger=[put("a", "late", COMPLIANCE_DEFERRED, 5), put("b", "early", COMPLIANCE_DEFERRED, 3), put("c", "done", COMPLIANCE_DEFERRED, 1), put("d", "done", "compliance.given", 2)])
    allow = lambda **kw: Allowance(5, wrote=5, day=1, last=18, end=90, reach=_reach, **kw)
    named = [Candidate(v, s) for v, s in (("move", "court"), ("survey", "s_1"), (COMPLY, "done"), (COMPLY, "late"), (DEFY, "early"), (COMPLY, "early"))]
    ranked = Ranked(named)
    assert [c.subject for c in put_off_first(p, ranked, allow(), DEFAULT_FIXTURES)] == [c.subject for c in named], "CONTROL: a player's"
    ranked.leans = lambda c: False
    out = put_off_first(p, ranked, allow(), DEFAULT_FIXTURES)
    assert [(c.verb, c.subject) for c in out][:3] == [(DEFY, "early"), (COMPLY, "late"), ("move", "court")] and len(out) == len(named)
    assert [out.leans(c) for c in out[:3]] == [True, True, False]
    assert put_off_first(p, ranked, allow(court="court"), DEFAULT_FIXTURES)[0].verb == "move"
    far = Ranked([Candidate("dispatch", "them"), Candidate("survey", "s_1"), Candidate("build", "s_0"), Candidate(COMPLY, "far0")])
    far.leans = lambda c: True
    p.ledger.append(put("e", "far0", COMPLIANCE_DEFERRED, 6))
    reach = lambda verb, payload, via: Reach(OWN, 0, None, True) if verb in ("dispatch", "survey") else _reach(verb, payload, via)
    assert _pack(put_off_first(p, far, Allowance(5, wrote=5, day=1, last=18, end=90, reach=reach), DEFAULT_FIXTURES), p, reach=reach) == [
        ("dispatch", "them", False, 0), ("survey", "s_1", False, 0), (COMPLY, "far0", False, 7)], "what they send goes before they ride"


def test_two_orders_to_two_places_one_is_obeyed_and_word_of_the_other_goes_before_they_leave():
    assert _pack(_orders(2, "far")) == [(COMPLY, "far1", True, 0), (COMPLY, "far0", False, 7)]


def test_sending_word_is_not_the_first_thing_somebody_does():
    """What they would do first they do without leaning to it, and an order that only waits does not take that place."""
    ranked = Ranked([Candidate("build", "s_0"), Candidate(COMPLY, "far0"), Candidate("survey", "s_1")])
    ranked.leans = lambda c: False
    reach = lambda verb, payload, via: Reach(OWN, 0, None, True) if payload.get(PUT_OFF) or verb == "survey" else Reach(OWN, 1, None)
    assert _pack(ranked, day=5, last=4, reach=reach) == [(COMPLY, "far0", True, 0), ("survey", "s_1", False, 0)]


def test_long_work_puts_off_only_what_sends_them_elsewhere():
    got = _pack([Candidate("build", "s_0"), Candidate(COMPLY, "far0"), Candidate(COMPLY, "o0")])
    assert sorted(got) == sorted([("build", "s_0", False, 30), (COMPLY, "o0", False, 1), (COMPLY, "far0", True, 0)])


def _deferred(w, d, rec, key="fa_later"):
    out = _resolve(w, d, Act(id=key, actor=OTHER, verb=COMPLY, payload={"subject": rec.id, PUT_OFF: True}))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def test_an_order_put_off_changes_nothing_stays_theirs_and_its_giver_hears():
    w, d = _world()
    rec = _issue(w, d)
    before = [(t.id, t.until) for t in w.tenures]
    out = _deferred(w, d, rec)
    assert [(e.kind, e.degree, e.changes) for e in out] == [(COMPLIANCE_DEFERRED, None, [])]
    assert [(t.id, t.until) for t in w.tenures] == before
    assert rec.id in world_q.writs_addressed(w, w.persons[OTHER]), "it is still theirs to answer"
    assert any(c.subject == rec.id and c.predicate == COMPLIANCE_DEFERRED for c in w.persons[DUKE].ledger)
    assert COMPLIANCE_DEFERRED not in WRIT_ANSWERED_KINDS and COMPLY in WRIT_ANSWERS
    with answers_at():
        out = _resolve(w, d, Act(id="fa_then", actor=OTHER, verb=COMPLY, payload={"subject": rec.id}))
    assert "compliance.given" in [e.kind for e in out] and COMPLIANCE_DEFERRED not in [e.kind for e in out]


def test_word_that_an_order_waits_is_judged_as_nothing():
    assert any(align_kind("compliance.given", ax) for ax in ALIGNMENT), "the control: obeying is judged"
    assert not any(align_kind(COMPLIANCE_DEFERRED, ax) for ax in ALIGNMENT)


def test_put_off_and_never_done_counts_once_and_obeyed_in_time_not_at_all():
    for obeyed, n in ((False, 1), (True, 0)):
        w, d = _world()
        rec = _issue(w, d)
        _deferred(w, d, rec)
        assert not _withheld_claims(w, rec.id), "not while it is open"
        if obeyed:
            with answers_at():
                out = _resolve(w, d, Act(id="fa_then", actor=OTHER, verb=COMPLY, payload={"subject": rec.id}))
            d.witness(mint_token(w, WriteClass.INTERIOR), out)
        _mature_all(w, d, rec)
        assert len(_withheld_claims(w, rec.id)) == n, obeyed


def test_put_off_in_one_stretch_it_is_obeyed_in_the_next_and_the_giver_spends_nothing():
    w, _d = _world()
    w.add_tenure(Tenure("t_sworn", OTHER, SEAT, "oblige", since=0))        # an officer of the seat: whoever merely lives in its land is written to (X21)
    d = SeasonDriver(w)
    w.persons[DUKE].ledger.append(Claim("c_t", DUKE, "S", "stores:grain", 8, 0, "firsthand", 100, "own"))
    told = {}

    def choose(p, v, s, ask):
        told[p.id, d.lap] = (int(ask()), ask().wrote)
        if p.id == DUKE and d.lap == 0:
            return [Act("fa_is", DUKE, "issue", via="off_duke", payload={"subject": "S", "to": OTHER})]
        if p.id == OTHER and d.lap in (1, 2):
            return [Act(f"fa_c{d.lap}", OTHER, COMPLY, payload={"subject": "rec:fa_is", **({PUT_OFF: True} if d.lap == 1 else {})})]
        return []
    with answers_at():
        d.season(choose, None, contest_max_depth=1)
    kinds = [(e.kind, e.day) for e in w.log if e.kind.startswith("compliance.")]
    assert kinds == [(COMPLIANCE_DEFERRED, 19), ("compliance.given", 37)], kinds
    assert told[DUKE, 0] == told[DUKE, 4], "an order to someone under him is none of his five of either kind"
    assert not any(day < 37 for day in d._busy.get(OTHER, ())), "and word sent back takes no day"


def test_the_computed_chooser_sends_word_once_however_long_it_waits():
    """An officer with no free day in the first three stretches, asked through the packer each time."""
    w, _d = _world()
    d = SeasonDriver(w)
    w.persons[DUKE].ledger.append(Claim("c_t", DUKE, "S", "stores:grain", 8, 0, "firsthand", 100, "own"))

    def choose(p, v, s, ask):
        if p.id == DUKE and d.lap == 0:
            return [Act("fa_is", DUKE, "issue", via=SEAT, payload={"subject": "S", "to": OTHER})]
        if p.id == OTHER and d.lap in (1, 2, 3):
            allow = ask()
            allow.last = allow.day - 1 if d.lap < 3 else allow.last         # nothing is free until the fourth
            return pack_scenes(p, [Candidate(COMPLY, "rec:fa_is")], allow, w.fixtures, lambda *a: ":".join((*a, str(d.lap))))
        return []
    with answers_at():
        d.season(choose, None, contest_max_depth=1)
    assert [(e.kind, e.day) for e in w.log if e.kind.startswith("compliance.")] == [(COMPLIANCE_DEFERRED, 19), ("compliance.given", 55)]


def test_whoever_dislikes_the_giver_refuses_more_often():
    """One order, 40 keyed draws, through the computed chooser's own ranking (`make_ranker`): L5's regard, which this card adds nothing to."""
    refused = {}
    for valence in (4, 0, -4):
        w, d = _world()
        rec = _issue(w, d)
        p = w.persons[OTHER]
        p.ledger.append(Claim("c_named", OTHER, SEAT, "tenure.opened", True, 0, "firsthand", 100, "own"))
        p.ledger.append(Claim("c_named_h", OTHER, DUKE, "tenure.opened", True, 0, "firsthand", 100, "own"))
        p.stance = [(DUKE, valence, 1)]
        q = next(q for q in world_q.questions_for(w, p) if any(c.subject == rec.id and c.verb == COMPLY for c in _formed(w, OTHER, q)))
        view = assemble(p, q, w.fixtures.get("view_k"))
        firsts = []
        for seed in range(40):
            ranked = make_ranker(w.fixtures, frozenset((COMPLY, DEFY)), draw_factory(seed, lambda: 0))(p, view)
            firsts.append(next(c.verb for c in ranked if c.subject == rec.id))
        refused[valence] = firsts.count(DEFY)
    assert refused[4] < refused[0] < refused[-4], refused
