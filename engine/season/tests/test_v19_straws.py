"""v19 STRAWS, part 1: SPOKEN OF, part 2: BROKEN GRANT, part 3: LAST STRAW, and part 4: THE FRIEND AND SABOTAGE. The person talked about hears it, and is prompted to answer the teller only where the telling counts against that teller.

Observed: a real `tell` in a room; the person talked about is stamped with the teller and offered an answer and a meeting; praise stamps nothing; the man
who was told, and is not the subject, is not stamped.

Broken grant: a town whose plea was granted sees its lord levy it, or hears that he destroyed the paper, and may refuse at once; a kept grant, an unheard breach and another's destroying leave it nothing."""
from __future__ import annotations

from dataclasses import replace

import pytest

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..data.rosters import ACCOUNT_SAID_KEY, OCCASION_ANSWERS
from ..decision.choose import occasion_of
from ..data.verbs import EMITTED_KINDS
from ..decision.options import View, opening_set
from ..harness import chronicle as C
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q as P
from ..queries import world_q as W
from ..epistemic import Seen
from ..state.carriers import Act, Claim, Said, Tenure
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


def _straw_world(plea: bool, arrest: bool, lie: bool = False):
    """World 0: the town's crowd asks its lord and two seasons pass unanswered (`plea`); a neighbour's arrest is then heard of, seen or only told (`arrest`, `lie`)."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    lord = _plead(w, d, pid, "pet0") if plea else W.governors_named(w, w.persons[pid])[0]
    w.tick += 2
    w.discard_caches()
    town = W.settlement_at(w, W.containing_rung_of(w.persons[pid]))
    taken = sorted(x for x, q in w.persons.items() if x not in (pid, lord) and W.settlement_at(w, W.containing_rung_of(q)) == town)[0]
    if arrest:
        w.persons[pid].ledger.append(Claim("straw1", pid, taken, "arrest.made", True, w.tick, "told_by" if lie else "firsthand", 100, "own", 1, chain=(taken,) if lie else ()))
        w.discard_caches()
    return w, pid, lord


def _strawed(w, pid):
    return {i for q in W.questions_for(w, w.persons[pid]) for i, n in q.occasions if n == "last_straw"}


def _straw_weighed(w, pid):
    p = w.persons[pid]
    k = w.fixtures.get("view_k")
    return {(c.verb, hit[0]) for q in W.questions_for(w, p) for c in opening_set(p, View(pid, [], k, q), q, w.fixtures) if (hit := occasion_of(p, c, q, w.fixtures)) and hit[1] == "last_straw"}


@pytest.mark.parametrize("plea, arrest, lie, told", [(True, False, False, False), (False, True, False, False), (True, True, False, True), (True, True, True, True)],
                         ids=["old_only", "arrest_only", "both", "both_lied"])
def test_only_an_old_matter_and_a_fresh_event_together_prompt(plea, arrest, lie, told):
    w, pid, lord = _straw_world(plea, arrest, lie)
    assert (lord in _strawed(w, pid)) is told
    weighed = _straw_weighed(w, pid)
    matter = w.records["pet0"].subject_matter["terms"] if plea else None
    assert (("petition", matter) in weighed) is told and (told or not weighed), "asks again about what the plea was for"
    if told:
        straws = {s for q in W.questions_for(w, w.persons[pid]) for s in q.straws}
        assert (lord, "straw1", "pet0") in straws, "the last thing and what it was piled on"


def test_the_straw_and_the_grievance_pay_once():
    """A lord whose old deed has already passed the grievance bar: the arrest is paid as the straw and the aggrieved name is not also on them."""
    w, pid, lord = _straw_world(False, True)
    p = w.persons[pid]
    for kind in sorted(k for k in EMITTED_KINDS if k not in P.PAIRED_KINDS):
        p.ledger.append(Claim(f"old:{kind}", pid, lord, kind, True, w.tick - 3, "firsthand", 100, "own", 1))
        w.discard_caches()
        if lord in W.aggrieved_at(w, p):
            break
        if P.grievance_against(p, lord, w.fixtures, w.tick).deeds == 0.0:
            p.ledger.pop()
    assert lord in W.aggrieved_at(w, p), "an old wrong past the bar"
    names = {n for q in W.questions_for(w, p) for i, n in q.occasions if i == lord}
    assert "last_straw" in names and "aggrieved" not in names
    assert "last_straw" in {n for q in W.questions_for(w, p) for _i, n in q.occasions}


def test_the_chronicle_tells_the_last_thing_and_what_it_was_piled_on():
    w, pid, lord = _straw_world(True, True)
    q = next(q for q in W.questions_for(w, w.persons[pid]) if q.straws)
    lines = C.straw_lines(C.Words(w, C.telling(), {}), w, w.persons[pid], q, "occasion:last_straw".split("+"), (lord,))
    assert len(lines) == 2 and lines[0].startswith("after hearing that ") and lines[1].startswith("on top of "), lines
    assert C.straw_lines(C.Words(w, C.telling(), {}), w, w.persons[pid], q, ["stance"], (lord,)) == []


def _cast():
    """World 0: a bench holder who may pardon, and two named people with him in the room (the friend and the man)."""
    w = build_realm(0)
    for sid in sorted(w.offices):
        held = W.hold_force(w, sid)
        if held is None or held.subject not in w.persons or "determine" not in held.granted_acts:
            continue
        here = W.containing_rung_of(w.persons[held.subject])
        others = sorted(x for x, p in w.persons.items() if x != held.subject and not p.is_cohort and W.containing_rung_of(p) == here)
        if len(others) >= 2:
            return w, held.subject, sid, others[0], others[1]
    raise AssertionError("no bench holder with two people beside him")


def _cared(tie: bool = True, regard: bool = True, news: str = "arrest.made"):
    """`friend` holds (by `tie`, `regard`) a man of whom he has heard `news`; the man is held on the holder's bench when the news is the arrest."""
    w, lord, seat, friend, man = _cast()
    p = w.persons[friend]
    p.ledger[:] = [c for c in p.ledger if c.subject != man]
    p.stance[:] = [r for r in p.stance if r[0] != man]
    if tie:
        w.add_tenure(Tenure("t_tie", friend, man, "tie", since=w.tick))
    p.stance.append((man, 3 if regard else -3, 3))      # against the liking a person has by their own scales (`own_worth`), "no regard" has to be said
    p.ledger.append(Claim("c_seat", friend, seat, P.HELD_BY_PREDICATE, lord, w.tick, "firsthand", 100, "own", 1))
    if news == "arrest.made":
        w.add_tenure(Tenure("t_held", man, seat, "detain", since=w.tick))
        p.ledger.append(Claim("c_news", friend, man, news, True, w.tick, "told_by", 100, "own", 1, chain=(man,)))
    w.discard_caches()
    return w, lord, seat, friend, man


def _friended(w, who):
    return {i for q in W.questions_for(w, w.persons[who]) for i, n in q.occasions if n == "friend"}


@pytest.mark.parametrize("tie, regard, told", [(True, True, True), (False, True, False), (True, False, False)], ids=["friend", "stranger", "tied_but_no_regard"])
def test_only_a_friend_of_the_arrested_is_prompted(tie, regard, told):
    w, _lord, _seat, friend, man = _cared(tie, regard)
    assert (P.regard(w.persons[friend], man, w.fixtures) > 0) is regard
    assert (man in _friended(w, friend)) is told
    w.tick += 2
    w.discard_caches()
    assert man not in _friended(w, friend), "word two seasons old prompts nobody"


def test_a_friends_plea_for_pardon_reaches_the_holder_and_the_pardon_answers_it():
    w, lord, seat, friend, man = _cared()
    d = SeasonDriver(w)
    asks = [c for c in _offered(w, friend) if c.verb == "petition" and c.subject == man]
    assert asks and {c.operands.get("to") for c in asks} == {lord}, "to whoever holds the prisoner"
    assert _run(w, d, Act(id="ask", actor=friend, verb="petition", payload={**asks[0].operands, "record": "pet_f"})) == ["petition.filed"]
    assert w.records["pet_f"].subject_matter["asks"] == ["pardon"]
    given = _answers(w, lord, "pet_f")["pardon"]
    kinds = _run(w, d, Act(id="pardon", actor=lord, verb="pardon", via=seat, payload=dict(given.operands)))
    assert given.operands["via"] == seat and "detention.ended" in kinds and "plea.granted" in kinds, kinds
    assert not any(t.kind == "detain" and t.live for t in w.persons[man].tenures)


@pytest.mark.parametrize("told, chain", [("body.changed", ()), ("spoken", ("x",))], ids=["wronged", "spoken_against"])
def test_a_friend_of_one_wronged_or_spoken_against_is_prompted(told, chain):
    w, _lord, _seat, friend, man = _cared(news="none")
    assert man not in _friended(w, friend), "nothing heard yet"
    p = w.persons[friend]
    other = sorted(x for x in w.persons if x not in (friend, man))[0]
    if told == "body.changed":
        p.ledger.append(Claim("c_hurt", friend, man, told, True, w.tick, "firsthand", 100, "own", 1))
        p.ledger.append(Claim("c_saw", friend, man, P.SEEN_PREDICATE, Seen(who=other, stratum="contested_physical"), w.tick, "firsthand", 100, "own", 1))
    else:
        axes = P.projected_axes(p)
        kind = sorted(k for k in EMITTED_KINDS if k not in P.PAIRED_KINDS and P._lean(axes, k) < 0)[0]
        p.ledger.append(Claim("c_ill", friend, man, kind, True, w.tick, "told_by", 100, "own", 1, chain=(other,)))
    w.discard_caches()
    assert man in _friended(w, friend)


def _ground():
    """World 0: a named person standing where a Site stands, and a man his ledger says holds that ground."""
    w = build_realm(0)
    for sid, site in sorted(w.sites.items()):
        here = sorted(x for x, p in w.persons.items() if not p.is_cohort and W.place_of(w, x) == site.rung)
        if len(here) >= 2:
            who, holder = here[0], here[1]
            p = w.persons[who]
            p.stance[:] = [r for r in p.stance if r[0] != holder]
            p.ledger[:] = [c for c in p.ledger if not (c.predicate in (P.HELD_BY_PREDICATE, "tenure.opened") or c.subject == holder)]
            p.ledger.append(Claim("c_ground", who, site.rung, P.HELD_BY_PREDICATE, holder, w.tick, "firsthand", 100, "own", 1))
            w.discard_caches()
            return w, who, holder
    raise AssertionError("no site with two people")


@pytest.mark.parametrize("resents", [True, False])
def test_sabotage_is_offered_to_one_who_resents_the_believed_holder_alone(resents):
    w, who, holder = _ground()
    if resents:
        w.persons[who].stance.append((holder, -3, 3))
        w.discard_caches()
    assert any(c.verb == "sabotage" for c in _offered(w, who)) is resents


def test_a_sabotage_does_not_tell_the_settlement_who_did_it():
    w = build_realm(0)
    d = SeasonDriver(w)
    doer, sid = "p_npc_005", "s_s_001_court_dwelling"
    rung = w.sites[sid].rung
    before = {x: len(p.ledger) for x, p in w.persons.items()}
    assert "site.damaged" in _run(w, d, Act(id="s", actor=doer, verb="sabotage", payload={"subject": sid, "site": sid}))
    away = {x: p.ledger[before[x]:] for x, p in w.persons.items() if W.place_of(w, x) != rung and len(p.ledger) > before[x]}
    assert any(c.subject == sid and c.predicate == "site.damaged" for cs in away.values() for c in cs), "the town still hears the damage"
    assert not [(x, c.predicate) for x, cs in away.items() for c in cs if doer in (c.subject, c.doer, c.value) or doer in c.chain]


def test_a_lord_who_really_died_is_still_the_straws_lord():
    """The death is the straw: he is no longer among the persons, and the plea he left unanswered still counts."""
    w, pid, lord = _straw_world(True, False)
    matter = w.records["pet0"].subject_matter["terms"]
    del w.persons[lord]
    w.persons[pid].ledger.append(Claim("died1", pid, lord, P.PERSON_DIED, True, w.tick, "told_by", 100, "own", 1, chain=(pid,)))
    w.discard_caches()
    assert (lord, "died1", "pet0") in W.strawed(w, w.persons[pid], (w.tick, 0))
    assert matter in _strawed(w, pid), "what the plea was for is raised again"
    assert not any(i == lord for q in W.questions_for(w, w.persons[pid]) for i, _c in q.classes if _c in (W.COMPLAINT_CLASS, W.TARGET_CLASS)), "nobody petitions of or plots against the dead"
    w, pid, lord = _straw_world(False, False)      # and by an old wrong of his, with no plea
    p = w.persons[pid]
    seat = next(t.object for t in w.seat_holds(lord))
    wrong = sorted(k for k in EMITTED_KINDS if k not in P.PAIRED_KINDS and P._lean(P.projected_axes(p), k) < 0)[0]
    p.ledger.append(Claim("c_seat", pid, seat, P.HELD_BY_PREDICATE, lord, w.tick - 2, "firsthand", 100, "own", 1))
    p.ledger.append(Claim("old_wrong", pid, lord, wrong, True, w.tick - 2, "firsthand", 100, "own", 1))
    del w.persons[lord]
    p.ledger.append(Claim("died2", pid, lord, P.PERSON_DIED, True, w.tick, "told_by", 100, "own", 1, chain=(pid,)))
    w.discard_caches()
    assert any(x == lord and s == "died2" for x, s, _o in W.strawed(w, p, (w.tick, 0)))


def test_a_plea_refused_then_granted_is_no_old_matter_and_a_refused_one_is_not_told_as_silence():
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    lord = _plead(w, d, pid, "pet0")
    offers = _answers(w, lord, "pet0")
    no, yes = offers["evade / defy"], offers["issue"]
    _run(w, d, Act(id="no", actor=lord, verb="evade / defy", payload=dict(no.operands)))
    w.tick += 1
    w.discard_caches()
    here = W.containing_rung_of(w.persons[pid])
    assert W._old_matters(w, w.persons[pid], here, (w.tick, 0)).get(lord) == "pet0"
    q = next(q for q in W.questions_for(w, w.persons[pid]))
    q = replace(q, straws=((lord, "straw1", "pet0"),))
    w.persons[pid].ledger.append(Claim("straw1", pid, pid, "arrest.made", True, w.tick, "firsthand", 100, "own", 1))
    w.discard_caches()
    lines = C.straw_lines(C.Words(w, C.telling(), {}), w, w.persons[pid], q, ["occasion:last_straw"], (lord,))
    assert lines[1] == "on top of a plea of theirs that was not granted", lines
    assert "town.refused" in _run(w, d, Act(id="rise", actor=pid, verb="evade / defy", payload=dict(_answers_rise(w, pid).operands)))
    assert "plea.granted" in _run(w, d, Act(id="grant", actor=lord, verb="issue", via=yes.operands["via"], payload=dict(yes.operands)))
    w.discard_caches()
    assert W._old_matters(w, w.persons[pid], here, (w.tick, 0)).get(lord) != "pet0", "granted after all"


def test_a_burnt_grant_is_broken_to_its_grantee_alone_and_only_while_its_term_ran():
    w, d, pid, lord, _via, _town, paper = _granted()
    _run(w, d, Act(id="burn0", actor=lord, verb="destroy_record", payload={"subject": paper}))
    w.discard_caches()
    assert W.breaches(w, w.persons[pid]) == (lord,)
    assert W.breaches(w, w.persons[lord]) == (), "the lord who burnt it does not read the town as the breaker"
    w.tick += 8
    w.discard_caches()
    assert W.breaches(w, w.persons[pid]) == (), "its term would have ended"


def test_an_arrest_in_the_town_touches_it_through_the_arrested_and_not_the_officer(monkeypatch):
    w, pid, lord = _straw_world(True, True)
    assert lord in _strawed(w, pid)
    officer = w.persons[pid].ledger[-1].subject
    monkeypatch.setattr(W, "_act_behind", lambda _w, c: Act(id="a", actor=officer, verb="arrest", payload={"subject": "x"}) if c.id == "straw1" else None)
    w.discard_caches()
    assert lord not in _strawed(w, pid), "the claim is the officer's own"


def test_a_friends_plea_asks_only_a_pardon_of_one_who_can_give_it_and_complains_of_nothing():
    w, lord, seat, friend, man = _cared()
    d = SeasonDriver(w)
    p = w.persons[friend]
    plea = next(c for c in _offered(w, friend) if c.verb == "petition" and c.subject == man)
    wrong = sorted(k for k in EMITTED_KINDS if k not in P.PAIRED_KINDS and k not in P.PERSON_SUBJECT_KINDS and P.listed_wrong([Claim("z", friend, man, k, True, w.tick, "firsthand", 100, "own", 1)], man))[0]
    p.ledger.append(Claim("c_wrong", friend, man, wrong, True, w.tick, "firsthand", 100, "own", 1))
    w.discard_caches()
    assert _run(w, d, Act(id="ask", actor=friend, verb="petition", payload={**plea.operands, "record": "pet_f"})) == ["petition.filed"]
    said = w.records["pet_f"].subject_matter
    assert said["asks"] == ["pardon"] and ACCOUNT_SAID_KEY not in said, said
    w.tick += 1
    w.discard_caches()
    assert W._pardon_to_ask(w, p, man) == (), "his plea stands with the holder, whoever the nearest lord is"
    cannot = next(x for x, q in sorted(w.persons.items()) if x not in (friend, man, lord) and man not in W.restrained_on_seats(w, q)
                  and W.granting_seat(w, x, "open_case", friend, man))      # one who could judge him
    assert W.petition_asks(w, man, cannot, p, carried=True) == (None, ()), "no judging or dismissing asked for a friend"
    p.ledger.append(Claim("c_seat2", friend, seat, P.HELD_BY_PREDICATE, cannot, w.tick, "firsthand", 100, "own", 2))
    p.ledger[:] = [c for c in p.ledger if c.subject != "pet_f" and c.id != "c_news"] + [Claim("c_news2", friend, man, "arrest.made", True, w.tick, "told_by", 100, "own", 1, chain=(man,))]
    w.discard_caches()
    assert W._pardon_to_ask(w, p, man) == (), "not offered to one who cannot free him"


def test_a_friends_plea_for_pardon_is_no_charge_to_docket():
    w, lord, _seat, friend, man = _cared()
    d = SeasonDriver(w)
    plea = next(c for c in _offered(w, friend) if c.verb == "petition" and c.subject == man)
    assert _run(w, d, Act(id="ask", actor=friend, verb="petition", payload={**plea.operands, "record": "pet_f"})) == ["petition.filed"]
    assert w.records["pet_f"].subject_matter["asks"] == ["pardon"] and w.records["pet_f"].subject_matter["to"] == [lord]
    n = len(w.log)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    assert not [e for e in w.log[n:] if e.kind == "matter.docketed" and e.subject == "pet_f"] and not W.docket_holds(w, man, "pet_f"), "the friend's plea does not try the man"


def test_word_about_the_one_who_did_it_touches_no_town_and_recruiting_is_no_straw(monkeypatch):
    w, pid, lord = _straw_world(True, False)
    town = W.settlement_at(w, W.containing_rung_of(w.persons[pid]))
    duke = sorted(x for x, q in w.persons.items() if x not in (pid, lord) and W.settlement_at(w, W.containing_rung_of(q)) == town)[0]
    w.persons[pid].ledger.append(Claim("levy1", pid, duke, "requisition.taken", True, w.tick, "firsthand", 100, "own", 1))
    w.discard_caches()
    assert lord in _strawed(w, pid), "the control: word that befell someone of the town"
    monkeypatch.setattr(W, "_act_behind", lambda _w, c: Act(id="a", actor=duke, verb="requisition", payload={"subject": "elsewhere"}) if c.id == "levy1" else None)
    w.discard_caches()
    assert lord not in _strawed(w, pid), "the claim is about the one who levied another town"
    assert "army.recruited" not in W.STRAWS, "its claims name the army paper, never a person or place"


def test_a_released_friend_is_not_pleaded_for_again():
    w, _lord, _seat, friend, man = _cared()
    d = SeasonDriver(w)
    plea = next(c for c in _offered(w, friend) if c.verb == "petition" and c.subject == man)
    assert _run(w, d, Act(id="ask", actor=friend, verb="petition", payload={**plea.operands, "record": "pet_f"})) == ["petition.filed"]
    w.tick += 2
    town = W.settlement_at(w, W.containing_rung_of(w.persons[friend]))
    other = sorted(x for x, q in w.persons.items() if x not in (friend, man, _lord) and W.settlement_at(w, W.containing_rung_of(q)) == town)[0]
    w.persons[friend].ledger.append(Claim("straw1", friend, other, "arrest.made", True, w.tick, "firsthand", 100, "own", 1))
    w.discard_caches()
    assert ("petition", man) in _straw_weighed(w, friend), "still held: raised again"
    w.persons[man].tenures[:] = [t for t in w.persons[man].tenures if t.kind != "detain"]
    w.discard_caches()
    assert _lord in _strawed(w, friend) and ("petition", man) not in _straw_weighed(w, friend)


@pytest.mark.parametrize("dead", [False, True], ids=["living_lord", "dead_lord"])
def test_a_plea_of_hunger_is_not_raised_again_once_the_town_is_fed(dead):
    w, pid, lord = _straw_world(True, not dead)
    matter = w.records["pet0"].subject_matter["terms"]
    if dead:
        del w.persons[lord]
        w.persons[pid].ledger.append(Claim("died1", pid, lord, P.PERSON_DIED, True, w.tick, "told_by", 100, "own", 1, chain=(pid,)))
        w.discard_caches()
    def raised():
        return any(x == o == "pet0" for q in W.questions_for(w, w.persons[pid]) for x, _s, o in q.straws)
    assert raised(), "hungry still"
    if not dead:      # a written no: still the old matter against the lord, and the matter itself closed
        offers = _answers(w, lord, "pet0")
        _run(w, SeasonDriver(w), Act(id="no", actor=lord, verb="evade / defy", payload=dict(offers["evade / defy"].operands)))
    w._subsistence_shortfall.clear()
    w.discard_caches()
    assert W.plea_closed(w, "pet0")
    assert not raised(), "the matter is over"
