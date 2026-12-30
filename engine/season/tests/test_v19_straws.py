"""v19 STRAWS, part 1: SPOKEN OF, and part 2: BROKEN GRANT. The person talked about hears it, and is prompted to answer the teller only where the telling counts against that teller.

Observed: a real `tell` in a room; the person talked about is stamped with the teller and offered an answer and a meeting; praise stamps nothing; the man
who was told, and is not the subject, is not stamped.

Broken grant: a town whose plea was granted sees its lord levy it, or hears that he destroyed the paper, and may refuse at once; a kept grant, an unheard breach and another's destroying leave it nothing."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.rosters import OCCASION_ANSWERS
from ..decision.choose import occasion_of
from ..data.verbs import EMITTED_KINDS
from ..decision.options import View, opening_set
from ..loop.driver import SeasonDriver
from ..queries import person_q as P
from ..queries import world_q as W
from ..state.carriers import Act, Claim, Said
from .test_v19_plea import PLEADERS, _answers, _plead, _run
from .test_v19_rising import _answers_rise

NAMES = {"spoken_of", "spoken_answer"}


def _room(kind: str):
    """A builds a room of three: the teller, a hearer and the person talked about; the teller holds `kind` of that person and tells the hearer."""
    w = build_realm(0)
    d = SeasonDriver(w)
    rooms: dict = {}
    for x, p in w.persons.items():
        if not p.is_cohort:
            rooms.setdefault(W.containing_rung_of(p), []).append(x)
    teller, hearer, subject = sorted(max(rooms.values(), key=len))[:3]
    w.persons[teller].ledger.append(Claim("pl1", teller, subject, kind, True, w.tick, "firsthand", 100, "own", 1))
    w.discard_caches()
    act = Act(id="t1", actor=teller, verb="tell", payload={"subject": subject, "to": hearer, "said": Said(subject, kind, True, 100)})
    _run(w, d, act)
    w.tick += 1
    w.discard_caches()
    assert any(c.subject == subject and c.predicate == kind and c.chain[-1:] == (teller,) for c in w.persons[subject].ledger), "the talk reached the person"
    return w, teller, hearer, subject


def _stamps(w, who):
    return {(i, n) for q in W.questions_for(w, w.persons[who]) for i, n in q.occasions if n in NAMES}


def _offered(w, who):
    p = w.persons[who]
    k = w.fixtures.get("view_k")
    return [c for q in W.questions_for(w, p) for c in opening_set(p, View(who, [], k, q), q, w.fixtures)]


def _kind(sign: int):
    """A deed kind the person talked about leans against (`-1`) or toward (`1`), read off their own pursuits."""
    w = build_realm(0)
    rooms: dict = {}
    for x, p in w.persons.items():
        if not p.is_cohort:
            rooms.setdefault(W.containing_rung_of(p), []).append(x)
    axes = P.projected_axes(w.persons[sorted(max(rooms.values(), key=len))[2]])
    kinds = sorted(k for k in EMITTED_KINDS if k not in P.PAIRED_KINDS and k.endswith((".declared", ".made", ".forged")))
    found = [k for k in kinds if sign * P._lean(axes, k) > 0]
    assert found, kinds
    return found[0]


def test_a_telling_counted_against_prompts_the_person_told_of_with_two_answers():
    w, teller, hearer, subject = _room(_kind(-1))
    assert _stamps(w, subject) == {(teller, "spoken_of"), (teller, "spoken_answer")}
    offered = _offered(w, subject)
    assert any(c.verb == "tell" and (c.operands or {}).get("to") == teller for c in offered), "an answer to the teller"
    assert any(c.verb == "interview" and c.subject == teller for c in offered), "a meeting with the teller"
    assert not _stamps(w, hearer), "a man told of another is not talked about"


def test_praise_prompts_nobody():
    w, _teller, _hearer, subject = _room(_kind(1))
    assert not _stamps(w, subject)


def _granted(seen: bool = True):
    """World 0: the town asks, its lord grants a year with nothing taken (the real `issue` naming the plea), and a season passes with the town fed. `seen` False keeps the shipped notice draw."""
    w = build_realm(0)
    if seen:
        w.fixtures = w.fixtures.sweep("notice_arm", "off")
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    lord = _plead(w, d, pid, "pet0")
    g = _answers(w, lord, "pet0")["issue"]
    assert "plea.granted" in _run(w, d, Act(id="grant", actor=lord, verb="issue", via=g.operands["via"], payload=dict(g.operands)))
    paper = next(r for r, x in w.records.items() if x.kind == "dispensation" and x.subject_matter.get("terms") == "pet0")
    town = w.records[paper].subject_matter["at"]
    w.tick += 1
    w.rungs[town].stores = {**(w.rungs[town].stores or {}), "grain": 500}
    w.discard_caches()
    return w, d, pid, lord, g.operands["via"], town, paper


def _levy(w, d, lord, via, town):
    assert _run(w, d, Act(id="levy", actor=lord, verb="requisition", via=via, payload={"subject": town, "from": town, "kind": "grain", "amount": 5})) == ["requisition.taken"]
    w.discard_caches()


def _refusal(w, d, pid, town):
    mine = _answers_rise(w, pid)
    assert mine is not None, "offered its own refusal, asking nothing first"
    assert "town.refused" in _run(w, d, Act(id="rise", actor=pid, verb="evade / defy", payload=dict(mine.operands)))
    assert W.risen(w, town), "the grant made before this rising does not end it"
    assert W.petitions_unmet(w, w.persons[pid]) == (), "one rising for a broken grant"


def _weighed(w, pid, lord):
    p = w.persons[pid]
    k = w.fixtures.get("view_k")
    return {c.verb for q in W.questions_for(w, p) for c in opening_set(p, View(pid, [], k, q), q, w.fixtures)
            if (hit := occasion_of(p, c, q, w.fixtures)) and hit[:2] == (lord, "breach")}


def test_a_town_that_sees_its_grant_broken_may_refuse_without_asking_again():
    """CONTROLS: the grant kept; the levy taken and not heard of; and the answer to the lord without the `breach` row."""
    w, d, pid, lord, via, town, _paper = _granted()
    assert W.breaches(w, w.persons[pid]) == () and W.petitions_unmet(w, w.persons[pid]) == (), "a kept grant"
    _levy(w, d, lord, via, town)
    assert W.breaches(w, w.persons[pid]) == (lord,) and W.petitions_unmet(w, w.persons[pid]) == ("pet0",)
    assert _weighed(w, pid, lord) == {"petition"}
    with pytest.MonkeyPatch.context() as m:
        m.delitem(OCCASION_ANSWERS, "breach")
        assert not _weighed(w, pid, lord)
    _refusal(w, d, pid, town)


def test_a_levy_the_town_did_not_hear_of_moves_nobody():
    w, d, pid, lord, via, town, _paper = _granted(seen=False)
    _levy(w, d, lord, via, town)
    assert not any(c.predicate == "requisition.taken" for c in w.persons[pid].ledger)
    assert W.petitions_unmet(w, w.persons[pid]) == () and _answers_rise(w, pid) is None


def test_a_grant_its_lord_destroyed_reads_broken_to_a_town_that_heard():
    w, d, pid, lord, _via, town, paper = _granted()
    assert _run(w, d, Act(id="burn0", actor=lord, verb="destroy_record", payload={"subject": paper})) == ["record.destroyed"] and paper not in w.records
    w.discard_caches()
    heard = [c for c in w.persons[pid].ledger if c.predicate == "record.destroyed"]
    assert heard and W.breaches(w, w.persons[pid]) == (lord,) and W.petitions_unmet(w, w.persons[pid]) == ("pet0",)
    kept_back = list(w.persons[pid].ledger)
    w.persons[pid].ledger[:] = [c for c in kept_back if c.predicate != "record.destroyed"]
    w.discard_caches()
    assert W.petitions_unmet(w, w.persons[pid]) == (), "word of it never came"
    w.persons[pid].ledger[:] = [c for c in kept_back if not (c.predicate == "record.destroyed" and c.subject == lord)]
    w.discard_caches()
    assert W.petitions_unmet(w, w.persons[pid]) == (), "gone, but not heard to be the lord's doing"
    w.persons[pid].ledger[:] = kept_back
    w.discard_caches()
    _refusal(w, d, pid, town)
