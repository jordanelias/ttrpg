"""FIELDWORK, HINTS (ED-FI-0061): what whoever asked may notice of an answer, by Attunement (the person is uneasy) and by Reason (the account does not fit). Something is amiss, never what; on the town of
`test_fieldwork_secrets.py`."""
from __future__ import annotations

import pytest

from ..data.rosters import HINT_KEY, MISFIT, UNEASY
from ..loop.driver import mint_token
from ..data.matrix import Step, WriteClass
from ..queries.person_q import misfits, said_of, unease
from ..seam.wrappers.sigma import noticed
from ..state.carriers import Act, Claim, Tenure
from engine.substrate.descriptors import ATTRIBUTE_NAMES
from .test_fieldwork_secrets import ASKER, FRIEND, NEWER, STRANGER, TOLD_BY, WRONG, _knowing

pytestmark = pytest.mark.notice_off


def _uneasy(of, false=False, told=True, deceit=0, ledger=None):
    w, _d, p = _knowing(of)
    p.capability = {**(p.capability or {}), "deceit": deceit}
    if ledger is not None:
        p.ledger[:] = ledger
    said = said_of(p.ledger, of, w.fixtures, p) if told else None
    return unease(p, ASKER, of, said, false, w.fixtures)


def test_who_is_uneasy_and_who_is_not():
    """Whoever keeps or gives up something dear, whoever lies and is no hand at it, and whoever tells of a hurt of their own though it is the truth. CONTROL: a trifle told truly, or a stranger's wrong, leaves nobody uneasy, and
    a master of deceit with nothing at stake lies easily."""
    assert _uneasy(FRIEND, told=False) > 0 and _uneasy(TOLD_BY, told=False) == 1.0
    assert _uneasy(STRANGER) == _uneasy(STRANGER, told=False) == 0
    assert _uneasy(STRANGER, false=True) == 1.0 > _uneasy(STRANGER, false=True, deceit=3) > _uneasy(STRANGER, false=True, deceit=7) == 0
    hurt = [Claim("c_hurt", TOLD_BY, STRANGER, "tenure.revoked", True, 0, "firsthand", 90, "own", touched=TOLD_BY)]
    assert _uneasy(STRANGER, ledger=hurt) > 0, "an honest answer about a harm done to them"


def test_an_honest_answer_is_uneasy_before_somebody_feared():
    """A trifle, told truly: before one they think ill of, whether that one asks or only stands by. CONTROL: before nobody of the kind."""
    w, _d, p = _knowing(STRANGER)
    said = said_of(p.ledger, STRANGER, w.fixtures, p)
    uneasy = lambda hearer, there=(): unease(p, hearer, STRANGER, said, False, w.fixtures, there=there)
    assert uneasy(ASKER) == uneasy(ASKER, ("p_mid",)) == 0
    p.stance.append(("p_mid", -1, 3))
    assert uneasy("p_mid") == uneasy(ASKER, ("p_mid",)) > 0 == uneasy(ASKER)


def test_an_honest_answer_about_the_mighty_is_uneasy():
    """A trifle about whoever holds the highest seat, told truly by one with no office. CONTROL: the same of a stranger with none; and the mighty one's asking about a trifle makes nobody uneasy."""
    from ..data.rosters import SEAT_ROW_BY_ID, seat_rank
    seat = max(SEAT_ROW_BY_ID, key=seat_rank)
    w, _d, p = _knowing(STRANGER)
    said = said_of(p.ledger, STRANGER, w.fixtures, p)
    uneasy = lambda hearer, on: unease(p, hearer, on, said, False, w.fixtures)
    assert uneasy(ASKER, STRANGER) == 0
    p.ledger.append(Claim("c_king", TOLD_BY, seat, "held_by", "p_king", 0, "told_by", 90, "own"))
    assert 0 < uneasy(ASKER, "p_king") <= 0.5 and uneasy("p_king", STRANGER) == 0


def test_what_does_not_fit():
    """It passes over a wrong the hearer knows of, or says otherwise than they were told. CONTROL: it does not where it says the same, and the hearer is never told of what they do not hold."""
    w, _d, p = _knowing(FRIEND)
    wrong = said_of(p.ledger, FRIEND, w.fixtures, p)
    asker = w.persons[ASKER]
    assert not misfits(asker, FRIEND, TOLD_BY, None)
    asker.ledger.append(Claim("c_heard", ASKER, FRIEND, WRONG, True, 0, "told_by", 90, "own", chain=("p_mid",)))
    assert misfits(asker, FRIEND, TOLD_BY, None) and not misfits(asker, FRIEND, TOLD_BY, wrong)
    store = Claim("c_store", TOLD_BY, "Hh", "stores:grain", 8, 0, "firsthand", 90, "own")
    said = said_of([store], "Hh", w.fixtures)
    asker.ledger.append(Claim("c_other", ASKER, "Hh", "stores:grain", 3, 0, "told_by", 90, "own", chain=("p_mid",)))
    assert misfits(asker, "Hh", TOLD_BY, said)
    asker.ledger[-1] = Claim("c_same", ASKER, "Hh", "stores:grain", 8, 0, "told_by", 90, "own", chain=("p_mid",))
    assert not misfits(asker, "Hh", TOLD_BY, said)
    asker.ledger[-1] = Claim("c_before", ASKER, "Hh", "stores:grain", 3, 0, "told_by", 90, "own", 2, chain=("p_mid",))
    later = said_of([Claim("c_late", TOLD_BY, "Hh", "stores:grain", 8, 0, "firsthand", 90, "own", 50)], "Hh", w.fixtures)
    assert not misfits(asker, "Hh", TOLD_BY, later), "what they remember is older, and it may have changed"


def test_the_better_reader_notices_more_and_nobody_notices_nothing():
    w, _d, _p = _knowing(FRIEND)
    asker = w.persons[ASKER]

    def share(score, there=1.0):
        asker.attributes = {**(asker.attributes or {}), ATTRIBUTE_NAMES["attunement"]: score}
        return sum(noticed(w, ASKER, f"k{n}", "attunement", there) for n in range(400)) / 400
    low, middle, high = share(1), share(4), share(7)
    assert 0 < low < 0.25 < 0.4 < middle < 0.6 < 0.75 < high < 1
    assert share(7, there=0.0) == 0 and share(7, there=0.4) < 0.5


def test_asking_again_gives_no_other_chance():
    """Ten questions to one person on one matter are noticed alike; of ten people asked, some are noticed and some not. Each is an act of its own, through the answer itself."""
    def hints(who, n):
        w, d, p = _knowing(who)
        d._reply = lambda p_, asked, options: "unknown"
        from ..loop.resolve import _replies
        got = []
        for k in range(n):
            a = Act(f"a_{k}", ASKER, "interview", payload={"subject": TOLD_BY, "on": who}, day=1, form="met")
            w.acts.append(a)
            _replies(d, w, mint_token(w, WriteClass.ACTS), a)
            got.append(a.payload.get(HINT_KEY, ()))
        return got
    assert len(set(hints(FRIEND, 10))) == 1
    w, _d, _p = _knowing(FRIEND)
    assert {noticed(w, ASKER, f"uneasy:{who}:Hh", "attunement", 1.0) for who in map(str, range(10))} == {True, False}


def _asked(monkeypatch, notices, says="unknown"):
    from ..loop import resolve as R
    monkeypatch.setattr(R, "noticed", lambda w, who, key, attribute, there: bool(there) and attribute in notices)
    w, d, p = _knowing(FRIEND)
    p.ledger.append(NEWER)
    d.day, d._reply = 1, lambda p_, asked, options: next(o for o in options if (o if isinstance(o, str) else o.operands["said"].predicate) == says)
    a = Act("a_ask", ASKER, "interview", payload={"subject": TOLD_BY, "on": FRIEND}, day=1, form="met")
    out = d.resolve(mint_token(w, WriteClass.ACTS), [a], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return w, a, [e.kind for e in out]


def test_a_hint_is_kept_by_whoever_noticed_and_by_nobody_else(monkeypatch):
    """It is theirs alone, says who and about what, and is passed on to nobody; the world's log is the same either way."""
    w, a, kinds = _asked(monkeypatch, {"attunement"})
    plain, b, same = _asked(monkeypatch, ())
    assert a.payload[HINT_KEY] == (UNEASY,) and HINT_KEY not in b.payload and kinds == same == ["interview.asked", "interview.unknown"]
    held = {pid: [(c.subject, c.predicate, c.value) for c in x.ledger if c.predicate in (UNEASY, MISFIT)] for pid, x in w.persons.items()}
    assert held.pop(ASKER) == [(FRIEND, UNEASY, TOLD_BY)] and not any(held.values())
    said = said_of(w.persons[ASKER].ledger, FRIEND, w.fixtures, w.persons[ASKER])
    assert said is None or said.predicate != UNEASY


def test_a_doubted_word_is_believed_less(monkeypatch):
    def sure(notices):
        w, _a, _k = _asked(monkeypatch, notices, says="tenure.opened")
        (c,) = [c for c in w.persons[ASKER].ledger if c.predicate == "tenure.opened" and c.chain == (TOLD_BY,)]
        return c.confidence, w.persons[ASKER].stance
    (doubted, liking), (plain, same) = sure({"attunement"}), sure(())
    assert 0 < doubted < plain and liking == same, "the account, and not their regard for whoever gave it"


def test_a_hint_may_be_pressed_on(monkeypatch):
    """Somebody who gave an answer, and was seen to be uneasy, may be had out with as one who refused may, and what is noticed then is kept as well. CONTROL: where nothing was noticed there is nothing to press."""
    from ..decision.choose import FollowUp
    from ..loop import resolve as R
    from .test_fieldwork_follow_up import _script, _sitting
    pressing = FollowUp(TOLD_BY, "Hh", press=True, hints=(UNEASY,))
    for notices, pressable in (((), False), ({"attunement"}, True)):
        monkeypatch.setattr(R, "noticed", lambda w, who, key, attribute, there: bool(there) and attribute in notices)
        hand = _script(*[pressing] * pressable)
        w, d, out = _sitting(hand, says="tell", thinks_ill=3)
        assert (pressing in hand.seen[0][2]) is pressable and any(o.press for o in hand.seen[0][2]) is pressable
    pressed = [e for e in out if e.kind == "interview.pressed"]
    assert pressed and d.act_of[pressed[0].id].payload[HINT_KEY] == (UNEASY,)
    w.log.extend(out)
    w.step = Step.WITNESS
    w.persons[ASKER].ledger.clear()
    d.witness(mint_token(w, WriteClass.INTERIOR), pressed)
    assert [(c.subject, c.value) for c in w.persons[ASKER].ledger if c.predicate == UNEASY] == [("Hh", TOLD_BY)]
