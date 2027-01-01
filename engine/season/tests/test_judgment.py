"""ED-FA-0144, A JUDGMENT ON A DEED: the head of the Church declares before the people that one deed was wrong, and whose it was (lane: the season loop's faction politics)."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..data.verbs import AGAIN_KEY, CONDEMNED_KIND, CONDEMNS_KEY
from ..decision.choose import occasion_of
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q, world_q as Q
from ..state.carriers import Act, Claim
from .test_in10_record_operands import _formed

KING, DUCHESS, DUKE, CONFESSOR = "p_npc_020", "p_npc_050", "p_npc_052", "p_npc_021"


def _heard(w, who, doer, kind, to, n=0):
    w.persons[who].ledger.append(c := Claim(f"c_{who}_{doer}_{kind}_{n}", who, doer, kind, True, w.tick, "told_by", 100, "own", touched=to))
    w.discard_caches()
    return c


def _judgments(w, who):
    return [(q, c) for q in Q.questions_for(w, w.persons[who]) for c in _formed(w, who, q) if c.verb == "utter" and (c.operands or {}).get(CONDEMNS_KEY)]


def _declares(w, cand, n=0):
    d = SeasonDriver(w)
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act := Act(f"a_judge{n}", CONFESSOR, "utter", payload=dict(cand.operands), day=1, form="met")], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    d.act_of.update((e.id, act) for e in out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    w.discard_caches()
    return [e.kind for e in out]


def test_the_church_judges_one_deed_and_whose_it_was_and_the_realm_hears():
    """The King levies on a town of the Duchess's. The Confessor, who has heard, may judge that deed; everybody else who has heard it may not. Judged, it is not judged again; people who knew nothing of it hear what he did; he
    himself is told, and his house's people take it as a blow to his place. CONTROL: with no such news there is nothing to judge."""
    w = build_realm(0)
    town = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == "fac_hafenmark")
    assert _judgments(w, CONFESSOR) == [], "control"
    for who in (CONFESSOR, DUCHESS):
        _heard(w, who, KING, "requisition.taken", town)
    assert _judgments(w, DUCHESS) == []
    (q, cand), = _judgments(w, CONFESSOR)
    assert cand.subject == KING and cand.operands["said"].predicate == "requisition.taken" and AGAIN_KEY not in cand.operands
    assert occasion_of(w.persons[CONFESSOR], cand, q, w.fixtures)[1] == "deed_to_judge"
    before = {x: person_q.regard(w.persons[x], CONFESSOR, w.fixtures) for x in (KING, DUKE)}
    strangers = [x for x in w.persons if x not in (KING, CONFESSOR, DUCHESS) and not w.persons[x].is_cohort]
    assert CONDEMNED_KIND in _declares(w, cand)
    told = [x for x in strangers if any(c.predicate == "requisition.taken" and c.subject == KING for c in w.persons[x].ledger)]
    assert len(told) > len(strangers) / 2, (len(told), len(strangers))
    assert any(c.predicate == CONDEMNED_KIND and c.touched == KING for c in w.persons[KING].ledger)
    assert person_q.regard(w.persons[KING], CONFESSOR, w.fixtures) < before[KING]
    assert _judgments(w, CONFESSOR) == [], "once for one deed"


def test_the_like_done_again_by_one_who_had_been_told_is_judged_as_that():
    w = build_realm(0)
    _heard(w, CONFESSOR, KING, "requisition.taken", DUCHESS)
    _declares(w, _judgments(w, CONFESSOR)[0][1])
    w.tick += 1
    _heard(w, CONFESSOR, KING, "bond.refused", DUCHESS, 1)      # CONTROL: another sort of deed is no repeat
    assert [c.operands.get(AGAIN_KEY) for _q, c in _judgments(w, CONFESSOR)] == [None]
    _heard(w, CONFESSOR, KING, "requisition.taken", DUCHESS, 2)
    assert [(c.operands["said"].predicate, c.operands.get(AGAIN_KEY)) for _q, c in _judgments(w, CONFESSOR)] == [("requisition.taken", True)], "and it comes before the other"


def test_a_duchess_using_the_church_turns_on_it_when_it_judges_her():
    """ED-FA-0144, favour follows use (`person_q.last_use`): the Confessor's judgment on a deed of the Duchess's is a harm he did her."""
    w = build_realm(0)
    duchess = w.persons[DUCHESS]
    assert person_q.last_use(duchess, CONFESSOR) >= 0
    _heard(w, CONFESSOR, DUCHESS, "requisition.taken", DUKE)
    _declares(w, _judgments(w, CONFESSOR)[0][1])
    assert person_q.last_use(duchess, CONFESSOR) == -1
