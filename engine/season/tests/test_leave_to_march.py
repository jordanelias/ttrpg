"""ED-SE-0125, 0127, LEAVE TO MARCH: an army that would cross another ruler's land asks that ruler by letter, and its commander weighs what crossing without leave would cost. By hand, on world 0: the King at war with the
Duchess, whose nearest town he reaches through the Duke's Grauwald, and Halvardshelm through the Duke's capital as well."""
from __future__ import annotations

from dataclasses import replace

from ..boot.realm import build_realm
from ..data.instruments import ALSO_KEY, ANSWERS_KEY, PASSAGE_FORM, UNLESS_KEY, tie_of
from ..decision.choose import occasion_of
from ..decision.options import opening_set
from ..harness import probes as P
from ..loop.driver import SeasonDriver
from ..queries import world_q as W
from ..queries.person_q import asks_back, offer_weighed
from ..state.carriers import Act, Tenure, View
from .test_v19_plea import _run

KING, DUCHESS, DUKE = "p_npc_020", "p_npc_050", "p_npc_052"
CROWN, HAFENMARK, VARFELL = "fac_valorsmark", "fac_hafenmark", "fac_varfell"
NEAR, FAR, WITH_LEAVE = "set_s_016", "set_s_028", tie_of(PASSAGE_FORM, CROWN, VARFELL)      # Rendstad, by way of Grauwald; Halvardshelm, by way of Sigurdshelm too


def _war(w, d, who=KING, seat="off_king", on=HAFENMARK, key="war"):
    with P.war_at_will():
        assert "war.declared" in _run(w, d, Act(id=key, actor=who, verb="declare", via=seat, payload={"subject": on}))


def _offered(w, who) -> list:
    """`[(question, candidate)]` of everything `who`'s own questions offer them."""
    p = w.persons[who]
    return [(q, c) for q in W.questions_for(w, p) for c in opening_set(p, View(who, [], w.fixtures.get("view_k"), q), q, w.fixtures)]


def _crossed(w, town) -> dict:
    return W.lands_crossed(w, CROWN, W.march_origin(w, KING), town)


def _asks(w, who) -> list:
    return [(q, c) for q, c in _offered(w, who) if c.verb == "covenant" and (c.operands or {}).get("form") == PASSAGE_FORM]


def _letter(w, d, key="ask"):
    """The King's letter to the Duke, as his own question offers it; the paper's id."""
    ((_q, c),) = _asks(w, KING)
    assert "covenant.offered" in _run(w, d, Act(id=key, actor=KING, verb="covenant", via=c.operands["via"], payload=dict(c.operands)))
    return next(r for r, x in w.records.items() if isinstance(x.subject_matter, dict) and x.subject_matter.get("form") == PASSAGE_FORM and W.issuer_of(w, r) == KING)


def _worth(w, town) -> float:
    """What a march on `town` is worth to the King as the choice reads it, by the occasion `field`."""
    return next(occasion_of(w.persons[KING], c, q, w.fixtures)[2] for q, c in _offered(w, KING) if c.verb == "march" and c.subject == town)


def _yes(w, d, paper):
    """The post has brought the letter, and the Duke gives his word to it."""
    w.add_tenure(Tenure(f"t_{paper}", DUKE, paper, "hold", w.tick))
    w.discard_caches()
    yes = next(c for _q, c in _offered(w, DUKE) if c.verb == "commit" and c.subject == WITH_LEAVE)      # he is offered it, and it is no act made up here
    assert not any(c.verb == "commit" and c.subject == WITH_LEAVE for _q, c in _offered(w, DUCHESS)), "it is nobody else's to give"
    assert "commitment.made" in _run(w, d, Act(id="yes", actor=DUKE, verb="commit", payload=dict(yes.operands)))


def test_a_king_at_war_asks_the_ruler_whose_land_he_would_cross_and_nobody_else_does():
    w = build_realm(0)
    d = SeasonDriver(w)
    assert not _asks(w, KING), "the control: at peace there is no march to ask leave for"
    _war(w, d)
    ((q, c),) = _asks(w, KING)
    assert c.operands["to"] == DUKE and c.subject == CROWN
    assert occasion_of(w.persons[KING], c, q, w.fixtures)[1] == "leave"
    assert _crossed(w, NEAR) == {VARFELL: False} and _crossed(w, FAR) == {VARFELL: True}
    captain = w.persons["p_npc_036"]
    fields = W.fields_in_reach(w, captain)
    assert W.reasons_to_march(w, captain, NEAR) < 1 and not W.leave_to_ask(w, captain, fields), "the King's captain would cross too, and it is not his to ask"
    paper = _letter(w, d)
    assert w.records[paper].subject_matter["terms"] == WITH_LEAVE and not _asks(w, KING), "asked once"
    w.tick += W.INSTRUMENTS[PASSAGE_FORM].term
    assert _asks(w, KING), "once such a leave would have run out it may be asked again"


def test_crossing_costs_a_march_its_worth_more_through_a_capital_and_leave_gives_it_back():
    w = build_realm(0)
    d = SeasonDriver(w)
    _war(w, d)
    free = next(t for t in W.fields_in_reach(w, w.persons[KING]) if W.holder_faction_of(w, t) == HAFENMARK and not _crossed(w, t))
    whole = _worth(w, free)
    assert whole > _worth(w, NEAR) > 0 > _worth(w, FAR), "a small wrong takes some of it; a grave one outweighs it"
    _yes(w, d, _letter(w, d))
    assert W.passage_granted(w, CROWN, VARFELL, VARFELL)
    assert _worth(w, NEAR) == _worth(w, FAR) == whole, "the Duke's word has come back to him"
    assert W.reasons_to_march(w, w.persons["p_npc_036"], FAR) == 1, "and his captain marches under his leave"
    king = w.persons[KING]
    told, king.ledger[:] = list(king.ledger), [c for c in king.ledger if c.predicate != "commitment.made"]
    w.discard_caches()
    assert _worth(w, FAR) < 0, "CONTROL: a leave he has not heard of is none to go by"
    king.ledger[:] = told
    w.tick += W.INSTRUMENTS[PASSAGE_FORM].term
    w.discard_caches()
    assert not W.passage_granted(w, CROWN, VARFELL, VARFELL) and _worth(w, FAR) < 0, "it has run out"


def test_leave_to_march_is_none_to_an_enemy_and_an_enemy_is_not_asked():
    """A leave given in peace does not open a ruler's towns to the one he is now at war with: a march on them meets a defender."""
    w = build_realm(0)
    d = SeasonDriver(w)
    _war(w, d)
    _yes(w, d, _letter(w, d))
    assert W.field_defender(w, "off_king", "set_s_026") is None, "by leave"
    assert W.field_defender(w, "off_duke_varfell", "set_s_014") == CROWN, "the Duke's leave to the King opens nothing of the King's"
    _war(w, d, on=VARFELL, key="war2")
    assert W.field_defender(w, "off_king", "set_s_026") == VARFELL
    assert _crossed(w, NEAR) == {}


def test_a_friend_gives_leave_an_enemy_refuses_it_and_one_who_is_cool_sells_it():
    """The Duke weighs the King's letter by what he thinks of him; cool, and having heard the King has gone to war, he would say yes if the King also swore not to march on him, and that letter may be sent."""
    w = build_realm(0)
    d = SeasonDriver(w)
    _war(w, d)
    paper, duke = _letter(w, d), w.persons[DUKE]
    w.add_tenure(Tenure(f"t_{paper}", DUKE, paper, "hold", w.tick))
    duke.ledger.append(replace(next(c for c in w.persons[KING].ledger if c.subject == paper and c.predicate.startswith("content:")), id="c_read", holder=DUKE))
    assert any(c.predicate == "war.declared" for c in duke.ledger), "premise: he has heard of the war"

    def thinks(steps) -> tuple:
        duke.stance[:] = [(KING, steps, 1), *(x for x in duke.stance if x[0] != KING)]
        w.discard_caches()
        offer = next(maker for q in W.questions_for(w, duke) for i, maker in q.issuers if i == paper and isinstance(maker, tuple))[:3]
        return offer_weighed(duke, KING, WITH_LEAVE, offer, w.fixtures) >= 0, asks_back(duke, offer, dict.fromkeys(k for _r, k in W.might_promise(w, duke, [paper])), w.fixtures)
    assert thinks(1) == (True, None)
    assert thinks(-3) == (False, None), "no promise would do"
    assert thinks(-1) == (False, "march.declared")

    # he says so, the King hears it and sends the letter again with that promise, and now it is taken
    no = next(c for _q, c in _offered(w, DUKE) if c.verb == "evade / defy" and c.subject == paper and (c.operands or {}).get(UNLESS_KEY) == "march.declared")
    assert "terms.declined" in _run(w, d, Act(id="no", actor=DUKE, verb=no.verb, payload=dict(no.operands)))
    again = next(c for _q, c in _offered(w, KING) if c.verb == "covenant" and (c.operands or {}).get(ALSO_KEY) == "march.declared")
    assert "covenant.offered" in _run(w, d, Act(id="again", actor=KING, verb="covenant", via=again.operands["via"], payload=dict(again.operands)))
    second = next(r for r, x in w.records.items() if isinstance(x.subject_matter, dict) and x.subject_matter.get(ALSO_KEY) == "march.declared")
    assert not W.passage_granted(w, CROWN, VARFELL, VARFELL)
    w.tick += 1      # nobody says yes in the season he has said no
    w.discard_caches()
    _yes(w, d, second)
    assert W.passage_granted(w, CROWN, VARFELL, VARFELL) and w.records[second].subject_matter["terms"] == WITH_LEAVE


def test_wanting_leave_is_a_reason_for_that_letter_and_no_other_and_nobody_asks_themself():
    w = build_realm(0)
    d = SeasonDriver(w)
    _war(w, d)
    ((q, c),) = _asks(w, KING)
    other = replace(c, operands={k: v for k, v in c.operands.items() if k != ANSWERS_KEY} | {"form": "homage"})
    assert occasion_of(w.persons[KING], c, q, w.fixtures)[1] == "leave" and occasion_of(w.persons[KING], other, q, w.fixtures) is None
    duke = next(t for t in w.persons[DUKE].tenures if t.kind == "hold" and t.object == "off_duke_varfell")
    duke.until = w.tick
    w.add_tenure(Tenure("t_both", KING, "off_duke_varfell", "hold", w.tick))
    w.discard_caches()
    assert W.head(w, VARFELL) == KING and VARFELL not in _crossed(w, NEAR)
