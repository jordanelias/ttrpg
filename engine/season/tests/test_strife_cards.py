"""The strife cards told as news (`loop/strife_cards.py`): when a trouble is told and when its end is, to whom, in what words, and who keeps it in mind. None plays a season."""
from __future__ import annotations

from dataclasses import replace

from ..data.days import stretch_days
from ..data.matrix import Step, WriteClass
from ..data.requires import Observation
from ..data.states import TROUBLE_KINDS
from ..harness.act_render import Words
from ..harness.chronicle import telling
from ..epistemic import observers_for, told_of
from ..loop.driver import SeasonDriver, mint_token
from ..loop.matter import _die, _write_body
from ..loop.strife_cards import tell_strife
from ..queries import trouble_q as Q
from ..queries import world_q as W
from ..queries.person_q import held_longer
from ..state.carriers import Claim, Tenure
from ..state.world import decode, encode
from .test_drawing_together import HAFENMARK, KINSMAN, STRANGER, UNTOLD, VARFELL, two_strifes


def _told(w, d) -> list:
    return [(e.observed[0].subject, e.observed[0].predicate, e.observed[0].value) for e in tell_strife(d, mint_token(w, WriteClass.CALENDAR))]


def _two_seasons_on():
    w = two_strifes()
    d = SeasonDriver(w)
    early = _told(w, d)
    w.tick += TROUBLE_KINDS["plea_unanswered"].line["stood"]
    w.discard_caches()
    return w, d, early


def test_a_trouble_is_told_when_it_passes_its_line_and_once_and_again_when_it_is_over(monkeypatch):
    """game-state. Two pleas lie two seasons: each is told then, once, naming who has not answered; when one is no longer standing, that one is told as over, once; and it is told afresh if it stands again."""
    w, d, early = _two_seasons_on()
    pleas = [t for t in Q.every_trouble(w) if t.kind == "plea_unanswered"]
    assert len(pleas) == 2 and not [x for x in early if "plea" in x[1]], "the control: before its line nothing is told of a plea"
    told = [x for x in _told(w, d) if "plea" in x[1]]
    assert sorted((p, pred) for p, pred, _ in told) == sorted((t.place, Q.card_predicate(t)) for t in pleas) and {v.state for *_x, v in told} == {Q.STANDS}
    assert _told(w, d) == [], "told twice"
    again = decode(encode(w), w.fixtures).world
    assert _told(again, SeasonDriver(again)) == [], "a world saved and opened again had forgotten what was told"
    gone, real = next(t for t in pleas if t.sides == (VARFELL,)), Q.every_trouble
    monkeypatch.setattr(Q, "every_trouble", lambda w, now=None: [t for t in real(w, now) if t != gone])
    assert [(p, pred, v.state) for p, pred, v in _told(w, d)] == [(gone.place, Q.card_predicate(gone), Q.OVER)] and _told(w, d) == []
    monkeypatch.setattr(Q, "every_trouble", real)
    assert [(p, v.state) for p, _pred, v in _told(w, d)] == [(gone.place, Q.STANDS)]


def test_what_opens_and_closes_at_once_is_told_once_in_its_season_and_never_as_over(monkeypatch):
    """game-state. A moment whose opening is laid to another Event later in the season is not told again; one of the next season is."""
    w = two_strifes()
    d = SeasonDriver(w)
    first, second = (t.opened for t in Q.every_trouble(w) if t.kind == "plea_unanswered")
    at = [first]
    monkeypatch.setattr(Q, "every_trouble", lambda w, now=None: [Q.Trouble("lean_harvest", "terr_T1", (), at[0], at[1], at[0], at[1], False)])
    at.append(w.tick)
    assert [(p, v.state) for p, _, v in _told(w, d)] == [("terr_T1", Q.MOMENT)]
    at[0] = second
    assert _told(w, d) == []
    w.tick += 1
    assert _told(w, d) == [], "last season's is no news now"
    at[1] = w.tick
    assert [v.state for *_x, v in _told(w, d)] == [Q.MOMENT]


def test_a_card_reaches_the_realm_and_makes_the_trouble_known_to_who_had_not_heard():
    """game-state. One who never heard of the plea holds its card once word has gone round, and by it the trouble; told it is over, they no longer take it to stand."""
    w, d, _ = _two_seasons_on()
    plea = next(t for t in Q.every_trouble(w) if t.kind == "plea_unanswered" and t.sides == (HAFENMARK,))
    far = w.persons[UNTOLD]
    assert not Q.troubles_known(w, far, [plea])
    events = tell_strife(d, mint_token(w, WriteClass.CALENDAR))
    e = next(e for e in events if e.observed[0].predicate == Q.card_predicate(plea))
    here = {p.id for p in w.persons.values() if W.settlement_at(w, W.containing_rung_of(p)) == plea.place}
    d.keep_day(d.day)
    for e_ in events:
        e_.day = stretch_days(w.fixtures, 0)[1]      # the stretch's last day, so no rider is home before word goes round
    d.witness(mint_token(w, WriteClass.INTERIOR), events)
    has = {p.id for p in w.persons.values() if any(c.predicate == Q.card_predicate(plea) and c.subject == plea.place for c in p.ledger)}
    assert here & has and [x for x in w.under_way if x.event == e.id], "those on the spot hear at once, and riders set out for the rest"
    assert not any(c.predicate == Q.STRIFE_TOLD for p in w.persons.values() for c in p.ledger), "the card itself is the news, and no second claim says there was one"
    said = e.observed[0]
    far.ledger.append(Claim("c_card", UNTOLD, said.subject, said.predicate, said.value, w.tick, "told_by", 90, "own"))
    assert [t for t, _ in Q.troubles_known(w, far, [plea])] == [plea]
    ended = plea._replace(closed=w.log[-1].id, closed_season=w.tick)
    assert Q.troubles_known(w, far, [ended])[0][0].closed is None, "they have not heard it is over"
    far.ledger.append(Claim("c_over", UNTOLD, said.subject, said.predicate, said.value._replace(state=Q.OVER, at=(w.tick, 90)), w.tick, "told_by", 90, "own"))
    assert Q.troubles_known(w, far, [ended])[0][0].closed is not None
    by_time = plea._replace(closed=plea.opened, closed_season=w.tick)
    assert Q.troubles_known(w, w.persons[STRANGER], [by_time])[0][0].closed is None, "time alone ended it, and having heard it begin is not having heard it end"


def test_who_holds_the_place_or_is_a_side_keeps_the_card_until_it_is_over():
    """game-state. Of three who hold the same old card, the lord it names and whoever holds the town keep it when memory is short; a stranger does not, and none does once told it is over."""
    w, _d, _ = _two_seasons_on()
    plea = next(t for t in Q.every_trouble(w) if t.kind == "plea_unanswered" and t.sides == (HAFENMARK,))
    keeper = W.governing_hold(w, plea.place).subject
    for who, kind, kept in ((HAFENMARK, Q.card_predicate(plea), True), (keeper, "strife:hunger:", True), (UNTOLD, "strife:hunger:", False), (UNTOLD, Q.card_predicate(plea), False)):
        p, old = w.persons[who], Claim(f"c_{who}", who, plea.place, kind, Q.StrifeTold(Q.STANDS, 0, None, None, (0, 1)), 0, "told_by", 90, "own")
        p.ledger.append(old)
        assert (held_longer(p, Q.cards_kept(w, p), w.tick)(old) == 2) is kept, who
        p.ledger.append(Claim(f"c_{who}_over", who, plea.place, kind, Q.StrifeTold(Q.OVER, 0, None, None, (1, 1)), 1, "told_by", 90, "own"))
        assert not Q.cards_kept(w, p)
        p.ledger.append(replace(old, id=f"c_{who}_late", when=2))
        assert not Q.cards_kept(w, p), "old word that it stands, heard after word that it was over, was taken for the later"


def test_every_card_says_its_trouble_in_words():
    """game-state. Each kind with words of its own makes a whole sentence, with sides and without, and no code is left in it."""
    w = two_strifes()
    words, checked = Words(w, telling(), {}), 0
    for kind, row in TROUBLE_KINDS.items():
        if row.says is None:
            continue
        for sides in ((), (HAFENMARK,), ("fac_hafenmark", VARFELL)):
            text = words.strife(VARFELL if row.private else "set_s_001", f"strife:{kind}:{'+'.join(sides)}", Q.StrifeTold(Q.STANDS, 1, VARFELL, 3, (1, 1)))
            assert "_" not in text and "{" not in text and "something" not in text and "|" not in text, text
            assert sides or "someone" not in text or "answer" in text, text
            checked += 1
    assert checked >= 72
    assert [k for k, row in TROUBLE_KINDS.items() if row.private] == ["failing_holder"]


def test_a_holder_failing_in_health_is_told_to_their_kin_and_sworn_alone():
    """game-state. A lord's health falls below half: word goes by name to their kin and those sworn to a seat of theirs, and to nobody for standing in the place or living in the realm. Mended, the same are told;
    a post gained is no news of it, and every post lost, or a death, is not told as a mending."""
    w = two_strifes()
    d = SeasonDriver(w)
    sworn = W._sworn_retainers(w, w.persons[HAFENMARK])
    near = {KINSMAN, *W._kin_of(w, w.persons[HAFENMARK]), *sworn} - {HAFENMARK}
    assert sworn and KINSMAN in near
    _told(w, d)

    def hurt_to(body):
        _write_body(w, mint_token(w, WriteClass.MATTER), HAFENMARK, w.persons[HAFENMARK], body, observed=(Observation(HAFENMARK, "body", body),))
        w.discard_caches()
        return [e for e in tell_strife(d, mint_token(w, WriteClass.CALENDAR)) if e.observed[0].subject == HAFENMARK]
    w.step = Step.MATTER
    (told,) = hurt_to(400)
    assert told.kind == Q.STRIFE_CONFIDED and told.observed[0].value.state == Q.STANDS
    people = sorted(w.persons)
    assert observers_for(w, told, w.fixtures.get("fan_out_mode"), people) == [] and told_of(w, told) == {p for p in near if not w.persons[p].is_cohort}
    d.witness(mint_token(w, WriteClass.INTERIOR), [told])
    hold = {p for p in people if any(c.subject == HAFENMARK and c.predicate == told.observed[0].predicate for c in w.persons[p].ledger)} | {x.to for x in w.under_way if x.event == told.id}
    assert hold == set(told_of(w, told))
    w.step = Step.MATTER
    (over,) = hurt_to(900)
    assert over.observed[0].value.state == Q.OVER and told_of(w, over) == told_of(w, told)
    w.step = Step.MATTER
    hurt_to(300)
    seats = [h.object for h in w.seat_holds(HAFENMARK)]
    spare = next(o for o in w.offices if W.hold_force(w, o) is None)
    w.add_tenure(Tenure("t_second", HAFENMARK, spare, "hold", since=w.tick))
    w.discard_caches()
    assert not [x for x in _told(w, d) if x[0] == HAFENMARK], "a post gained is no news of their health"
    held = [t for t in w.tenures if t.kind == "hold" and t.subject == HAFENMARK and t.object in (*seats, spare)]
    for t in held:
        t.until = w.tick
    w.discard_caches()
    assert not w.seat_holds(HAFENMARK) and not [x for x in _told(w, d) if x[0] == HAFENMARK], "every post lost while still ill was told as a mending"
    for t in held:
        t.until = None
    w.discard_caches()
    w.step = Step.MATTER
    _die(w, mint_token(w, WriteClass.MATTER), HAFENMARK)
    assert not [x for x in _told(w, d) if x[0] == HAFENMARK]
