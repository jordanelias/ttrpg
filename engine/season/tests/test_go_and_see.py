"""ORDERS THAT MOVE PEOPLE: a lord who holds a complaint sends one of his own to ask about it, and has word back. game-state. Lane: season_loop."""
from __future__ import annotations

from dataclasses import replace

from ..boot.realm import build_realm
from ..data.days import REPLY, WROTE, stretch_days
from ..data.matrix import WriteClass
from ..decision import opening_set
from ..decision.budget import Allowance
from ..decision.choose import occasion_of, pack_scenes
from ..loop import resolve
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q, world_q
from ..state.carriers import Act, Candidate, Claim, View
from .test_order_faults import _stand
from .test_orders_to_drill import KING, _do
from .test_v19_plea import _run

import pytest

pytestmark = pytest.mark.notice_off
LORD, SEAT = "p_npc_050", "off_duchess_hafenmark"


def _complaint():
    """Somebody of the Duchess's own town complains to her of a man in another town of hers."""
    w = build_realm(0)
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    lord = w.persons[LORD]
    mine = world_q.settlement_at(w, world_q.place_of(w, LORD))
    home = lambda x: world_q.settlement_at(w, world_q.lives_in(w.persons[x]))
    free = [x for x in sorted(w.persons) if x != LORD and not w.persons[x].is_cohort and home(x)]
    accused = next(x for x in free if home(x) != mine and world_q.purview_reaches(w, w.offices[SEAT], home(x)) and not world_q.could_order(w, x, LORD))
    asker = next(x for x in free if home(x) == mine and x not in world_q.men_to_order(w, lord, SEAT))
    assert _do(w, d, Act(id="file", actor=asker, verb="petition", payload={"record": "pet", "subject": accused, "to": LORD, "from": mine})) == ["petition.filed"]
    return w, d, accused, asker, world_q.last_known(w, LORD, accused)


def _offered(w, pid, verb):
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, View(pid, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == verb]


def _words(w, man, accused):
    return [c for c in _offered(w, man, "tell") if c.subject == accused and c.operands.get("to") == LORD]


def _sent():
    w, d, accused, asker, town = _complaint()
    lord = w.persons[LORD]
    (row,) = world_q.sees_due(w, lord)
    man = row[0]
    assert row == (man, town, accused, SEAT) and man not in (accused, asker) and not w.persons[man].is_cohort
    order = next(c.operands for c in _offered(w, LORD, "dispatch") if c.subject == man)
    assert (order["deed"], order["dest"], order["about"]) == ("see", town, accused), "and she can choose to send him"
    nearer = min((days, m) for days, m, _s in world_q._who_may_see(w, lord)[accused][1] if m != man)[1]
    with pytest.MonkeyPatch.context() as m:
        m.setattr(world_q, "sees_due", lambda *_a: ((nearer, town, accused, SEAT),))
        assert world_q.order_stands(w, Act(id="o0", actor=LORD, verb="dispatch", via=SEAT, payload={"subject": man, "dest": town, "deed": "see", "about": accused})), "another has come nearer: he may still go"
    assert _do(w, d, Act(id="o1", actor=LORD, verb="dispatch", via=SEAT, payload={"subject": man, "dest": town, "deed": "see", "about": accused})) == ["order.given"]
    return w, d, accused, man, town


def _read(w, pid):
    said = w.records["rec:o1"].subject_matter
    w.persons[pid].ledger.append(Claim("c_text", pid, "rec:o1", "content:dispensation", person_q.content_value(said), w.tick, "firsthand", 100, "own"))


def test_one_is_sent_asks_and_sends_word():
    w, d, accused, man, town = _sent()
    lord, sent, rec = w.persons[LORD], w.persons[man], w.records["rec:o1"]
    assert rec.subject_matter["about"] == accused and rec.subject_matter["touches"] == [], "being asked about is no harm"
    assert world_q.sees_due(w, lord) == (), "told once"
    _read(w, man)
    if world_q.settlement_at(w, world_q.place_of(w, man)) != town:
        sent.ledger.append(Claim("c_gossip", man, accused, "stance.moved", True, w.tick, "told_by", 60, "own", chain=(LORD,)))
        assert world_q.sent_to_see(w, sent)[0][-1] == (), "CONTROL: what he hears elsewhere, having asked nobody, is no word"
        sent.ledger.pop()
    _stand(w, man, town)
    _stand(w, accused, town)
    assert world_q.order_destination(w, "rec:o1") == town
    ((rid, x, giver, asked, found),) = world_q.sent_to_see(w, sent)
    assert (rid, x, giver, asked, found) == ("rec:o1", accused, LORD, False, ()), "there, with nothing yet to tell"
    assert not _words(w, man, accused), "CONTROL"
    sent.ledger.append(Claim("c_heard", man, accused, "duty.declined", True, w.tick, "told_by", 60, "own", chain=(accused,), lap=90))
    ((*_, found),) = world_q.sent_to_see(w, sent)
    assert found == ("c_heard",)
    words = _words(w, man, accused)
    form = lambda to: world_q.reach_query(w, sent, world_q.letters_sent(w))("tell", {**words[0].operands, "to": to}).form
    assert (form(LORD), form(KING)) == (REPLY, WROTE), "it answers an order, and is none of the five he may write"
    assert words and {c.operands["said"].predicate for c in words} == {"duty.declined"}, "he tells what he found there, not what he knew before"
    assert not world_q.deed_seen(w, man, rec)
    q = world_q.questions_for(w, sent)[0]
    hit = lambda c: occasion_of(sent, c, q, w.fixtures)
    assert hit(words[0])[1] == "report" and hit(replace(words[0], operands={**words[0].operands, "to": KING})) is None, "the chooser weighs it as the word he owes, and to nobody else"
    write = lambda key, to, **with_: _run(w, d, Act(id=key, actor=man, verb="tell", payload={**words[0].operands, "to": to, **with_}, form="wrote", sent_to=to))
    _run(w, d, Act(id="g1", actor=man, verb="tell", payload={**words[0].operands, "word": None}))
    assert not world_q.deed_seen(w, man, rec), "CONTROL: a telling that answers no order is no word of it"
    assert all("news.told" in write(f"w{n}", LORD) for n in range(8)), "an answer to who asked for it is not rolled for"
    assert world_q.deed_seen(w, man, rec) and world_q.sent_to_see(w, sent) == ()
    assert {c.chain for c in lord.ledger if c.subject == accused and c.predicate == "duty.declined"} == {(accused, man)}, "she has it from him, and knows from whom he had it"
    _read(w, LORD)      # her own paper, which she holds from the day she gave it
    word = next(c for c in lord.ledger if c.chain == (accused, man) and c.predicate == "duty.declined")
    lord.ledger.append(other := replace(word, id="c_else", chain=(accused, KING)))
    later = person_q.held_longer(lord, frozenset(), w.tick + 2)
    assert (later(word), later(other)) == (2, 0), "a full memory keeps the word she sent for, and not the same from anybody else"
    assert not resolve._lie_called_by(w, Act(id="l1", actor=man, verb="lie", payload=dict(words[0].operands), form="reply", sent_to=LORD)), "nobody calls out a letter where it is read"
    assert world_q.sees_due(w, lord) == (), "word has come: nobody else is sent over the same complaint"


def test_whoever_is_sent_asks_them_and_any_answer_is_word():
    """In the town they are prompted to ask, and whatever they are told, or that nothing was said, is theirs to send back. CONTROL: one nobody sent has no such prompt."""
    w, d, accused, man, town = _sent()
    _read(w, man)
    _stand(w, man, town)
    prompted = lambda pid: {n for q in world_q.questions_for(w, w.persons[pid]) for i, n in q.occasions if i == accused}
    assert "sent" in prompted(man)
    ask = next(c for c in _offered(w, man, "interview") if c.subject == accused)
    got = _run(w, d, Act(id="ask", actor=man, verb="interview", payload=dict(ask.operands), day=5))
    ((*_, asked, found),) = world_q.sent_to_see(w, w.persons[man])
    assert found and asked, got
    assert "sent" not in prompted(man) and _words(w, man, accused), "asked once, and now there is word to send"
    other = next(x for x in sorted(w.persons) if x not in (man, accused, LORD) and not w.persons[x].is_cohort)
    _stand(w, other, town)
    assert "sent" not in prompted(other)


def test_who_is_not_sent():
    """One who refused is not asked again and another may be; nobody is sent to ask after one who could order her, nor where she stands herself."""
    w, d, accused, man, town = _sent()
    _read(w, man)
    assert _do(w, d, Act(id="n1", actor=man, verb="evade / defy", payload={"subject": "rec:o1"})) == ["compliance.withheld"]
    assert world_q.sent_to_see(w, w.persons[man]) == ()
    lord = w.persons[LORD]
    lord.ledger.append(Claim("c_no", LORD, "rec:o1", "compliance.withheld", True, w.tick, "told_by", 100, "own", chain=(man,)))
    again = world_q.sees_due(w, lord)
    assert again and again[0][0] != man, "another"
    with pytest.MonkeyPatch.context() as m:
        m.setattr(world_q, "could_order", lambda _w, x, _p: x == accused)
        assert world_q.sees_due(w, lord) == ()
    _stand(w, LORD, town)
    assert world_q.sees_due(w, lord) == (), "she can ask for herself"


def test_a_lord_who_sends_to_look_answers_after():
    """LOOK FIRST, ANSWER AFTER: of a plan holding both, the sending is done and the answer stands back, whichever was wanted more; an answer planned alone is given as ever. Once somebody is sent the answer waits until their word comes,
    or they refuse, or the season's last stretch, and another complaint of the lord's waits for nothing."""
    w, d, accused, asker, town = _complaint()
    lord = w.persons[LORD]
    q = next(q for q in world_q.questions_for(w, lord) if any(n == "plea_ask" for _i, n in q.occasions))
    no = Candidate("evade / defy", "pet", {"subject": "pet", "plea": "pet"})
    man, _town, _x, _seat = world_q.sees_due(w, lord)[0]
    look = Candidate("dispatch", man, {"subject": man, "dest": town, "deed": "see", "about": accused, "via": SEAT})
    allow = Allowance(5, wrote=5, day=1, last=18, end=90)
    plan = lambda *cands, allow=allow: [a.verb for sc in pack_scenes(lord, list(cands), allow, w.fixtures, lambda *a: ":".join(a), q) for a in sc.acts]
    assert plan(no) == ["evade / defy"] and plan(no, look) == plan(look, no) == ["dispatch"]
    other = Candidate("petition", accused, {"subject": accused, "to": KING, "from": town})
    assert plan(look, other, no) == ["dispatch", "petition"] and plan(other, no, look) == ["petition", "dispatch"], "what he wanted more keeps its place"
    assert plan(no, look, allow=Allowance(5, wrote=5, day=73, last=90, end=90))[0] == "evade / defy", "the last stretch is the answer's own"
    shut = lambda: world_q.reach_query(w, lord, {})("evade / defy", dict(no.operands)).shut
    assert not shut(), "CONTROL: nobody is sent"
    _run(w, d, Act(id="o1", actor=LORD, verb="dispatch", via=SEAT, payload=dict(look.operands), day=2))
    assert shut() and world_q.answers_waiting(w, lord) == {"pet"}
    for heard in (Claim("c_word", LORD, accused, "duty.declined", True, w.tick, "told_by", 60, "own", lap=9, chain=(accused, man)),
                  Claim("c_no", LORD, "rec:o1", "compliance.withheld", True, w.tick, "told_by", 100, "own", lap=9, chain=(man,))):
        lord.ledger.append(heard)
        assert not shut(), heard.predicate
        lord.ledger.pop()
    with pytest.MonkeyPatch.context() as m:
        m.setattr(world_q, "opening", lambda _w: (w.tick, stretch_days(w.fixtures, int(w.fixtures.get("season_laps")) - 1)[0]))
        assert not shut(), "the last stretch: the answer may be given, word or none"
    shipped, remembered = w.fixtures, list(lord.ledger)
    w.fixtures = w.fixtures.sweep("ledger_cap", 5)      # a full memory
    _run(w, d, Act(id="more", actor=asker, verb="petition", payload={"record": "another", "subject": asker, "to": LORD, "from": world_q.place_of(w, asker)}))
    assert "pet" in world_q.pleas_held(w, lord), "a complaint that waits is not forgotten"
    w.fixtures, lord.ledger[:] = shipped, remembered
    # the one sent refuses; a newer complaint of the same person, the season after, has somebody sent again; the older one has waited its season and does not wait for that
    w.tick += 1
    d.matter(mint_token(w, WriteClass.MATTER), [])
    _run(w, d, Act(id="file2", actor=asker, verb="petition", payload={"record": "pet2", "subject": accused, "to": LORD, "from": world_q.place_of(w, asker)}))
    assert world_q.sees_due(w, lord) == (), "while the first order stands nobody else is sent"
    lord.ledger.append(Claim("c_refused", LORD, "rec:o1", "compliance.withheld", True, w.tick, "told_by", 100, "own", chain=(man,)))
    (again, *_rest), = world_q.sees_due(w, lord)
    _run(w, d, Act(id="o2", actor=LORD, verb="dispatch", via=SEAT, payload={**look.operands, "subject": again}, day=2))
    assert "rec:o2" in w.records and world_q.answers_waiting(w, lord) == {"pet2"}
