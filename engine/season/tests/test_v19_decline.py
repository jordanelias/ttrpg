"""v19 DECLINE (D5: *"they accept, refuse or take it away to think about"*): a paper read by post is refused by letter."""
from __future__ import annotations

import pytest

from ..data.days import WROTE
from ..data.rosters import FORM_KEY
from ..queries.person_q import asks_back, content_value, offer_weighed, promise_cost, regard, terms_worth
from ..data.instruments import ALSO_KEY, INSTRUMENTS, PROMISES, UNLESS_KEY, forborne
from ..state.ids import draw_factory
from ..loop import resolve as resolve_step
from ..data.rosters import PURSUIT_AXES
from ..data.verbs import align_kind
from ..epistemic import EVENT_REACH, STRIFE_REACH
from ..data.matrix import WriteClass
from ..loop.driver import mint_token
from ..decision.choose import _sample_order, occasion_of, pack_scenes, stance_term
from ..queries.world_q import questions_for
from ..queries.world_q import _land_of, covenant_in_force, declines_offer, is_offer, might_promise, reach_query, terms_in_hand
from ..seam.contest import Resolution
from ..state.carriers import Act, Candidate, Claim, Proposition, Record
from ..boot.realm import build_realm
from ..loop.driver import SeasonDriver
from ..data.matrix import Step
from .test_in12_covenant import DUKE, OTHER, _accepts, _commits_formed, _draw, _move, _utter, _world, give_at_success  # noqa: F401
from .test_in10_record_operands import _formed

pytestmark = pytest.mark.usefixtures("give_at_success")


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
    assert [e.kind for e in out] == ["commitment.made"] and [e.degree for e in out] == [None], "a yes to an offer was left to a draw"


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
        return terms_worth(p, {FORM_KEY: "farm"}, None, DUKE, w.fixtures)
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


def _answers(w, d, act):
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    d.act_of.update((e.id, act) for e in out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def _thinks_of_the_duke(w, much):
    """Set what the one offered the paper feels for its maker, so that the offer as it stands comes to `much`."""
    p = w.persons[OTHER]
    p.stance = []
    offer = dict(questions_for(w, p)[0].issuers)["rec:cv_c"]
    p.stance = [(DUKE, much - offer_weighed(p, DUKE, offer_terms(w), offer, w.fixtures), 1)]


def _hears(w, who, kind, doer, touched, subject=None):
    w.persons[who].ledger.append(Claim(f"c_{kind}_{doer}_{touched}", who, subject or doer, kind, True, w.tick, "firsthand", 100, "own", 0, touched=touched))
    w.discard_caches()


def offer_terms(w):
    return w.records["rec:cv_c"].subject_matter["terms"]


def test_a_no_that_one_more_promise_would_turn_to_a_yes_says_which_and_is_answered_once():
    """ED-FA-0144, A YES ON A CONDITION. An offer a little short of worth taking is refused "unless you also promise ..."; its maker hears that and may send it again with the promise, which is then worth taking and asks for
    nothing more; kept or broken, the promise counts as the paper's own do. CONTROL: one already worth taking, and one a single promise would not save, are answered with a bare yes or no."""
    w, d = _world()      # the one asked lives where the maker rules, so there is something the maker could do to them
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    _thinks_of_the_duke(w, -0.5)
    assert {c.operands.get(UNLESS_KEY) for c in _noes(w)} == {None}, "control: nothing heard, nothing asked for"
    _hears(w, OTHER, "case.opened", "p_judge", OTHER)
    asked = {}
    for much in (0.5, -0.5, -4.0):
        _thinks_of_the_duke(w, much)
        asked[much] = {c.operands.get(UNLESS_KEY) for c in _noes(w)}
    assert asked[0.5] == asked[-4.0] == {None}, asked
    _thinks_of_the_duke(w, -0.5)
    (no,) = {c.operands[UNLESS_KEY]: c for c in _noes(w)}.values()
    wanted = no.operands[UNLESS_KEY]
    assert (("rec:cv_c", wanted) in might_promise(w, w.persons[OTHER], ["rec:cv_c"])) and wanted in PROMISES

    def sends_again():
        return [c for q in questions_for(w, w.persons[DUKE]) for c in _formed(w, DUKE, q) if c.verb == "covenant" and c.operands.get(ALSO_KEY)]
    assert sends_again() == []
    out = _answers(w, d, Act(id="no", actor=OTHER, verb="evade / defy", payload=dict(no.operands), form=WROTE))
    assert out[0].kind == "terms.declined"
    assert [c.value for c in w.persons[DUKE].ledger if c.predicate == UNLESS_KEY] == [wanted], "the maker was not told what would do"
    (again,) = {c.operands[ALSO_KEY]: c for c in sends_again()}.values()
    assert (again.subject, again.operands["to"], again.operands["form"], again.operands[ALSO_KEY]) == (pid, OTHER, "farm", wanted)
    q = next(q for q in questions_for(w, w.persons[DUKE]) if ("rec:cv_c", "asked_back") in q.occasions)
    assert occasion_of(w.persons[DUKE], again, q, w.fixtures)[1] == "asked_back"

    out = _answers(w, d, Act(id="cv_d", actor=DUKE, verb="covenant", via=again.operands["via"], payload={k: x for k, x in again.operands.items() if k != "via"}, form=WROTE))
    assert out[0].kind == "covenant.offered" and w.records["rec:cv_d"].subject_matter[ALSO_KEY] == wanted
    assert sends_again() == [], "it is sent again once"
    assert terms_in_hand(w, w.persons[OTHER]) == tuple(sorted((pid, "rec:cv_d")))
    p = w.persons[OTHER]
    offer = dict(questions_for(w, p)[0].issuers)["rec:cv_d"]
    assert offer_weighed(p, DUKE, pid, offer, w.fixtures) >= 0
    for much in (-0.5, 0.5):      # however it is weighed, nothing more is asked
        p.stance = [(DUKE, much - 3, 1)]
        assert asks_back(p, offer, PROMISES, w.fixtures) is None
    content = {**w.records["rec:cv_d"].subject_matter}
    assert {c.kind for c in forborne(INSTRUMENTS["farm"], content)} == {c.kind for c in INSTRUMENTS["farm"].forbears} | {wanted}
    assert _answers(w, d, Act(id="yes", actor=OTHER, verb="commit", payload={"subject": pid}, form=WROTE))[0].kind == "commitment.made", "the same season as the no, which was to the paper before it"
    assert covenant_in_force(w, "rec:cv_d") and not covenant_in_force(w, "rec:cv_c")
    del w.records["rec:cv_d"]
    w.discard_caches()
    assert sends_again() == [], "burnt, and not sent a third time"


def test_nobody_is_promised_safety_for_what_they_have_not_got():
    """ED-FA-0144. In the realm the Duke may ask the King not to march on them, though the King's own seat does not reach the Duke's land; the same paper offers somebody with neither land nor post nothing about either."""
    w = build_realm(0)
    king, duke = "p_npc_020", "p_npc_052"
    poor = next(p.id for p in w.persons.values() if not p.is_cohort and not w.seat_holds(p.id) and not _land_of(w, p.id))
    d = SeasonDriver(w)
    could = {}
    w.propositions["prop_x"] = Proposition("prop_x", "OUGHT", king, "crowned", king, 0)
    for i, to in enumerate((duke, poor)):
        _answers(w, d, Act(id=f"cv{i}", actor=king, verb="covenant", via="off_king", payload={"subject": "prop_x", "to": to, "form": "farm"}, form=WROTE))
        could[to] = {kind for _rid, kind in might_promise(w, w.persons[to], [f"rec:cv{i}"])}
    assert "march.declared" in could[duke], could
    assert not could[poor] - {"case.opened", "transfer.made"}, could      # safety for their person, and bread


def test_each_asks_for_what_they_have_reason_to_want_now():
    """ED-FA-0144. The same offer, a little short of worth taking, to the same person in the realm, with one piece of news between them: accused, hungry at home, dismissed from a post, marched on, claiming a seat. CONTROL:
    the news befalling a stranger at a stranger's hand asks for nothing."""
    w = build_realm(0)
    duke = w.persons["p_npc_052"]
    home = next(t.object for t in duke.tenures if t.kind == "reside" and t.live)
    offer = ("p_npc_020", "rec:x", "")
    duke.ledger.append(Claim("c_paper", duke.id, "rec:x", "content:dispensation", content_value({"form": "farm", "terms": "prop_x", "to": [duke.id]}), w.tick, "told_by", 100, "own"))
    duke.stance = []
    duke.stance = [("p_npc_020", -0.5 - offer_weighed(duke, "p_npc_020", "prop_x", offer, w.fixtures), 1)]
    before, asked = list(duke.ledger), {}
    for what, kind, subject, touched in (("nothing", "case.opened", "p_judge", "p_stranger"), ("accused", "case.opened", "p_judge", duke.id), ("hungry", "hunger.began", home, None),
                                         ("dismissed", "tenure.revoked", "p_judge", duke.id), ("marched on", "army.arrived", "p_marcher", home), ("claiming", "succession.claimed", duke.id, duke.id)):
        duke.ledger = [*before, Claim("c_news", duke.id, subject, kind, True, w.tick, "firsthand", 100, "own", 0, touched=touched)]
        asked[what] = asks_back(duke, offer, PROMISES, w.fixtures)
    assert asked == {"nothing": None, "accused": "case.opened", "hungry": "transfer.made", "dismissed": "tenure.closed", "marched on": "march.declared", "claiming": "tenure.opened"}


def test_one_more_promise_costs_whoever_makes_it():
    """ED-FA-0144. Sending the paper again with a promise in it is worth less to its maker than sending it bare."""
    w = build_realm(0)
    king, duke = w.persons["p_npc_020"], "p_npc_052"
    bare = Candidate("covenant", "prop_x", {"subject": "prop_x", "to": duke, "form": "farm"})
    worth = {kind: stance_term(king, Candidate("covenant", "prop_x", {**bare.operands, ALSO_KEY: kind}), w.fixtures) for kind in PROMISES}
    assert all(x < stance_term(king, bare, w.fixtures) for x in worth.values()), worth
    assert promise_cost(king, "case.opened", duke, w.fixtures) > 0


def test_a_lease_is_offered_on_no_house_and_no_plot_so_taking_one_joins_nobody_to_either():
    """ED-FA-0144. A yes to a paper is a pledge to what it rests on: the Confessor's lease on the Church took the Duchess out of her own house. At the first day the King and the Confessor still have leases to offer, none of them on a house;
    and none is to be drawn on a plot. CONTROL: on an aim of theirs, one is."""
    from ..data.rosters import FACTION_BY_PROP
    from ..decision.options import FORM_REASONS, _Offer
    w = build_realm(0)
    for who in ("p_npc_020", "p_npc_021"):
        on = {c.subject for q in questions_for(w, w.persons[who]) for c in _formed(w, who, q) if c.verb == "covenant" and (c.operands or {}).get(FORM_KEY) == "farm"}
        assert on and on.isdisjoint(FACTION_BY_PROP), (who, on)
    king = _Offer(w.persons["p_npc_020"], frozenset())
    assert [FORM_REASONS["leases"](king, s, "p_npc_050") for s in ("goal_crown_resist_altonia", "plot:p_npc_033:off_king:p_npc_020", "fac_valorsmark")] == [True, False, False]
