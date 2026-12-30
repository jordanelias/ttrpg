"""v19 STRAWS, part 1: SPOKEN OF. The person talked about hears it, and is prompted to answer the teller only where the telling counts against that teller.

Observed: a real `tell` in a room; the person talked about is stamped with the teller and offered an answer and a meeting; praise stamps nothing; the man
who was told, and is not the subject, is not stamped."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.verbs import EMITTED_KINDS
from ..decision.options import View, opening_set
from ..loop.driver import SeasonDriver
from ..queries import person_q as P
from ..queries import world_q as W
from ..state.carriers import Act, Claim, Said
from .test_v19_plea import _run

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
