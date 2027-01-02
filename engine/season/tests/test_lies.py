"""LIES (workplan v19 part 4): what one has seen outweighs what one is told; a lie serves its teller; somebody who knows better can call it before everybody there, and it is remembered.

`T` lives in `Hh` and knows what it holds; `KNOWS` looked in the store as well; `HEARS` did not. All three stand in `Hh` (`test_cr27_lie.py`'s world)."""
from __future__ import annotations

import pytest

from .. import decision
from ..epistemic import Seen
from ..data.matrix import WriteClass
from ..harness import chronicle, probes as P
from ..harness.act_render import Words
from ..loop import resolve
from ..loop.driver import mint_token
from ..queries import person_q as PQ, world_q
from ..seam.wrappers import sigma
from ..state.carriers import Act, Claim, Event, Said, View
from .test_cr27_lie import CELL, HOLDER as KNOWS, KNOWNOT as HEARS, T, _cands, _season, _world

ALIVE = PQ.KNOWN_PERSON_CLAIM["predicate"]
KING = "p_king"


def _claim(p, subject, predicate, value, day, when=0, chain=(), as_of=None, **kw):
    c = Claim(f"c{len(p.ledger)}", p.id, subject, predicate, value, when, "told_by" if chain else "firsthand", 100, "own", day, chain=chain, as_of=as_of, **kw)
    p.ledger.append(c)
    return c


def _saw(p, who, day, when=0):
    return _claim(p, "R", PQ.SEEN_PREDICATE, Seen(who=who), day, when)


# ---- 1. what somebody has seen for themselves ---------------------------------------------------

def test_seeing_somebody_alive_ends_the_belief_that_they_are_dead():
    w = P.tiny_world()
    p, fx = w.persons[HEARS], w.fixtures
    _claim(p, KING, ALIVE, 0, 20, chain=(T,), as_of=(0, 20))
    assert KING in PQ.believed_gone(p, fx) and PQ.LedgerReader(p.ledger).read(KING, ALIVE) == 0, "told, and nothing to set against it: believed"
    _saw(p, KING, 30)
    assert KING not in PQ.believed_gone(p, fx) and not PQ.heard_dead(p, KING, (0, 0), fx)
    assert PQ.LedgerReader(p.ledger).read(KING, ALIVE) is not False and PQ.LedgerReader(p.ledger).read(KING, ALIVE) != 0


@pytest.mark.parametrize("word_is_of, believed", [((0, 10), False), ((0, 30), False), ((0, 31), True)])
def test_word_of_a_death_is_believed_only_if_it_is_of_a_later_time_than_he_was_seen(word_is_of, believed):
    """Told on day 50, having seen him on day 30: when the word is OF decides it, not when it was said."""
    w = P.tiny_world()
    p = w.persons[HEARS]
    _saw(p, KING, 30)
    _claim(p, KING, ALIVE, 0, 50, chain=(T,), as_of=word_is_of)
    assert (KING in PQ.believed_gone(p, w.fixtures)) is believed


def test_a_told_figure_does_not_beat_a_look_as_late_as_it():
    w = P.tiny_world()
    p = w.persons[KNOWS]
    _claim(p, *CELL, 8, 10)
    _claim(p, *CELL, 4, 50, chain=(T,), as_of=(0, 9))
    assert PQ.LedgerReader(p.ledger).read(*CELL) == 8
    _claim(p, *CELL, 2, 60, chain=(T,), as_of=(0, 55))
    assert PQ.LedgerReader(p.ledger).read(*CELL) == 2, "word of a later time stands (read unweighed; how far it is credited is `teller_weight`'s)"


def test_what_his_eyes_have_disproved_is_neither_acted_on_nor_passed_on():
    w = P.tiny_world()
    p, fx = w.persons[HEARS], w.fixtures
    _claim(p, KING, ALIVE, 0, 20, chain=(T,), as_of=(0, 20))
    assert PQ.said_of(p.ledger, KING, fx, p).value == 0
    _saw(p, KING, 30)
    assert PQ.said_of(p.ledger, KING, fx, p) is None, "he tells nobody that a man he has seen is dead"
    _claim(p, *CELL, 20, 30)
    _claim(p, *CELL, 4, 50, chain=(T,), as_of=(0, 10))
    assert PQ.stores_said(p, "Hh", fx) == {"grain": 20}
    _claim(p, *CELL, 6, 60, chain=(T,), as_of=(0, 55))
    assert PQ.stores_said(p, "Hh", fx) == {"grain": 6}
    _claim(p, KNOWS, PQ.LIE_CALLED, True, 61, touched=T)
    assert PQ.stores_said(p, "Hh", fx) == {"grain": 20}, "nor is a known liar's word acted on"


def test_nobody_talks_to_somebody_they_believe_dead():
    w = _world()
    to = lambda: {c.operands["to"] for c in _cands(w) if c.verb == "tell"}
    assert KNOWS in to()
    _claim(w.persons[T], KNOWS, ALIVE, 0, 5)
    assert KNOWS not in to() and HEARS in to()


# ---- 2. a lie serves its teller -----------------------------------------------------------------

def _lies(w, subject):
    return [c for c in _cands(w, subject=subject) if c.verb == "lie"]


def test_a_lie_that_gains_nothing_is_not_offered():
    w = _world()
    got = _lies(w, "Hh")
    assert got and {c.operands["gain"] for c in got} == {PQ.DELAYS}, "his own store, to one who could ask for it"
    w.persons[T].ledger[:] = [c for c in w.persons[T].ledger if not c.id.startswith("c_seat_")]
    assert not _lies(w, "Hh"), "to somebody who can ask nothing of him it gains him nothing"


PAPER = "rec:x"


def _forger(monkeypatch, raised=True):
    """T forged a paper, has moved since, thinks ill of the king, who is elsewhere, and has both the others about him, who have since spoken to him of it."""
    w = _world()
    t = w.persons[T]
    _claim(t, T, "record.forged", True, 12, doer=T)
    _claim(t, PAPER, "record.forged", True, 12, doer=T)
    _claim(t, KING, ALIVE, 1, 3)
    monkeypatch.setattr(PQ, "regard", lambda p, x, fx=None: -2.0 if x == KING else 0.0)
    monkeypatch.setattr("engine.season.decision.options.regard", PQ.regard)
    assert not _lies(w, KING), "done here, with those he would tell about the place: no use"
    _claim(t, T, sorted(PQ.MOVE_KINDS)[0], True, 15)
    _saw(t, HEARS, 16)
    _saw(t, KNOWS, 16)
    for who in (HEARS, KNOWS) if raised else ():
        _says(w, who, T, FORGED, who)
    return w, t


def _says(w, who, to, said, tag, day=20, verb="tell"):
    """`who` says `said` to `to`, through the real WITNESS."""
    act = Act(f"a_{tag}", who, verb, payload={"subject": said.subject, "to": to, "said": said}, day=day)
    w.acts.append(act)
    d = P.SeasonDriver(w)
    e = Event(f"ev_{tag}", "news.told", [], [act.id], w.tick, "Success", (), day=day)
    d.act_of[e.id] = act
    w.log.append(e)
    d.witness(mint_token(w, WriteClass.INTERIOR), [e])


FORGED = Said(PAPER, "record.forged", True, 100, as_of=(0, 12))


def test_his_own_deed_is_lied_about_only_to_whoever_raised_it_and_once(monkeypatch):
    w, t = _forger(monkeypatch, raised=False)
    assert not _lies(w, KING), "nobody has said a word of it: a lie would make it known"
    _says(w, KNOWS, T, Said(PAPER, "exists:Record", 1, 100, as_of=(0, 12)), "other")
    _says(w, HEARS, T, FORGED, "raised")
    got = _lies(w, KING)
    assert {(c.operands["to"], c.operands["gain"]) for c in got} == {(HEARS, PQ.HIDES)}, "nor to KNOWS, who spoke of the paper that same day, and not of its being forged"
    _says(w, KNOWS, T, FORGED, "too", day=21)
    _says(w, T, HEARS, got[0].operands["said"], "lie", day=22, verb="lie")
    assert {c.operands["to"] for c in _lies(w, KING)} == {KNOWS}, "each is answered once, and one answer is not another's"
    (told,) = [c for c in t.ledger if c.doer == T and c.predicate == "news.told"]
    words = Words(w, chronicle.telling(), {})
    assert told.touched == HEARS and words.claim(told.subject, told.predicate, True, "", HEARS) == words.claim(told.subject, told.predicate, True), "the King, whom he blamed, brought nobody any news"


def test_who_says_to_his_face_that_he_did_it_is_not_told_that_another_did(monkeypatch):
    w, t = _forger(monkeypatch, raised=False)
    _says(w, HEARS, T, FORGED, "raised")
    _says(w, HEARS, T, Said(T, "record.forged", True, 100, as_of=(0, 12)), "named", day=21)
    assert [c for c in t.ledger if c.subject == T and c.predicate == "record.forged" and c.chain == (HEARS,)], "he keeps that he was told so, though he knew it"
    assert not [c for c in _lies(w, KING) if c.operands["gain"] == PQ.HIDES]


def test_a_lie_is_not_told_to_nor_before_somebody_taken_to_have_seen_the_truth(monkeypatch):
    w, t = _forger(monkeypatch)
    assert {c.operands["to"] for c in _lies(w, KING)} == {KNOWS, HEARS}
    _saw(t, KNOWS, 12)      # KNOWS was there the day it was done
    assert not _lies(w, KING), "nor to HEARS, with KNOWS standing by"


def test_an_enemy_far_off_who_holds_an_office_may_be_said_to_be_dead_and_a_friend_may_not(monkeypatch):
    for feeling, offered in ((-3.0, True), (3.0, False)):
        w = _world()
        t = w.persons[T]
        opened = PQ.TENURE_OPENED
        for x in (KING, "off_guildmaster"):
            _claim(t, x, opened, True, 7)
        _claim(t, KING, ALIVE, 1, 8)
        monkeypatch.setattr(PQ, "regard", lambda p, x, fx=None, f=feeling: f if x == KING else 0.0)
        monkeypatch.setattr("engine.season.decision.options.regard", PQ.regard)
        monkeypatch.setattr(PQ, "named_station", lambda ledger, x: 4 if x == KING else 0)
        monkeypatch.setattr(PQ, "faction_named", lambda ledger, x, held=None: "Crown" if x in (KING, HEARS) else None)
        got = _lies(w, KING)
        assert {c.operands["to"] for c in got} == ({HEARS} if offered else set()), (feeling, got)      # only to one of his own people, who stands below him
        if offered:
            said = got[0].operands["said"]
            assert (said.value, said.as_of, got[0].operands["gain"], got[0].operands["against"]) == (0, (0, 8), PQ.HARMS, KING), got[0].operands
            _saw(t, KING, 9)
            assert not _lies(w, KING), "he is about the place: it would be found out at once"
        monkeypatch.undo()


def test_his_own_wrong_is_put_on_somebody_he_thinks_ill_of(monkeypatch):
    w, t = _forger(monkeypatch)
    got = _lies(w, KING)
    assert got and {(c.operands["said"].predicate, c.operands["said"].subject, c.operands["gain"]) for c in got} == {("record.forged", KING, PQ.HIDES)}, got
    said = got[0].operands["said"]
    king, sawit, hears = w.persons[KING], w.persons[KNOWS], w.persons[HEARS]
    _claim(sawit, T, "record.forged", True, 12)
    _claim(sawit, "Hh", PQ.SEEN_PREDICATE, Seen(who=T), 12)
    assert PQ.shown_false(king, said), "the one blamed knows he did not"
    assert PQ.shown_false(sawit, said), "one who saw who did it knows too"
    assert not PQ.shown_false(hears, said), "and nobody else does"


# ---- 3. caught, before others, and remembered ---------------------------------------------------

def test_a_bystander_who_knows_better_calls_the_lie_before_everybody_there_and_it_is_remembered(monkeypatch):
    for reads_it in (True, False):
        w = _world()
        monkeypatch.setattr(resolve, "reads_as_lying", lambda w, x, a, lying, r=reads_it: r)
        _season(monkeypatch, w, "lie", HEARS)
        called = [e for e in w.log if e.kind == PQ.LIE_CALLED]
        assert bool(called) is reads_it
        hears, fx = w.persons[HEARS], w.fixtures
        assert PQ.distrusts(hears, T, fx) is reads_it, "the one lied to heard it called, and gives the liar no credit"
        weighed = PQ.LedgerReader([c for c in hears.ledger if c.chain], PQ.teller_weight(hears, fx, w.tick)).read(*CELL)
        assert (weighed == 4) is not reads_it, weighed
        if reads_it:
            assert [o.value for o in called[0].observed if o.predicate == PQ.LIE_CALLED_BY] == [KNOWS]
        monkeypatch.undo()


def test_nobody_calls_a_lie_nobody_there_knows_to_be_one_nor_a_true_telling(monkeypatch):
    w = _world()
    w.persons[KNOWS].ledger[:] = [c for c in w.persons[KNOWS].ledger if (c.subject, c.predicate) != CELL]
    monkeypatch.setattr(resolve, "reads_as_lying", lambda *a: True)
    _season(monkeypatch, w, "lie", HEARS)
    assert not [e for e in w.log if e.kind == PQ.LIE_CALLED]
    w = _world()
    _season(monkeypatch, w, "tell", HEARS)
    assert not [e for e in w.log if e.kind == PQ.LIE_CALLED]


def test_a_hated_teller_is_doubted_from_the_start(monkeypatch):
    w = P.tiny_world()
    p, fx = w.persons[HEARS], w.fixtures
    _claim(p, KING, ALIVE, 0, 20, chain=(T,), as_of=(0, 20))
    for feeling, believed in ((-0.5, True), (-1.0, False)):
        monkeypatch.setattr(PQ, "regard", lambda p, x, fx=None, f=feeling: f)
        assert (KING in PQ.believed_gone(p, fx)) is believed, feeling


def test_an_honest_repeat_of_old_news_is_no_lie():
    """The store held 8 last season and holds 3 now. He who says 8 of last season is right, and he who says 8 of now is not; word passed on is charged to whoever first said it."""
    for as_of, chain, charged in (((4, 10), (T,), []), ((5, 10), (T,), [(T,)]), ((5, 10), (KNOWS, T), [(KNOWS,)])):
        w = P.tiny_world()
        p, w.tick = w.persons[HEARS], 5
        _claim(p, *CELL, 8, 9, when=4)
        _claim(p, *CELL, 3, 12, when=5)
        _claim(p, *CELL, 8, 20, when=5, chain=chain, as_of=as_of)
        assert [tuple(q.referents) for q in world_q.contradicted_tellers(w, p, since=(5, 15))] == charged, as_of
        assert (PQ.record(p, T, w.fixtures, 5) < 1.0) is bool(charged)


def test_who_saw_it_was_so_makes_nothing_of_the_accusation(monkeypatch):
    w = _world()
    for c in [c for c in w.persons[KNOWS].ledger if (c.subject, c.predicate) == CELL]:
        w.persons[KNOWS].ledger.remove(c)
    _claim(w.persons[KNOWS], *CELL, 5, 1)
    _claim(w.persons[HEARS], *CELL, 8, 1)
    monkeypatch.setattr(resolve, "reads_as_lying", lambda w, x, a, lying: not lying)
    _season(monkeypatch, w, "tell", HEARS)
    assert [e for e in w.log if e.kind == PQ.LIE_CALLED], "control: T is called a liar"
    assert not PQ.distrusts(w.persons[HEARS], T, w.fixtures)


def test_a_teller_is_taken_for_a_liar_now_and_then_and_a_liar_oftener():
    w = _world()
    read = {lying: sum(sigma.reads_as_lying(w, KNOWS, Act(f"a{n}", T, "tell", payload={}), lying) for n in range(400)) for lying in (True, False)}
    assert 0 < read[False] < read[True] < 400, read


def test_news_of_his_own_deed_that_was_long_on_the_road_is_no_lie():
    w = _world()
    p = w.persons[KNOWS]
    _claim(p, KNOWS, "site.ravaged", True, 3)
    assert not PQ.shown_false(p, Said(KNOWS, "site.ravaged", True, 90, as_of=(0, 9)))
    assert PQ.shown_false(p, Said(KNOWS, "site.ravaged", True, 90, as_of=(0, 2))), "control: before he did it, it was not so"


def test_an_honest_teller_is_called_a_liar_by_one_who_believes_otherwise_and_is_believed_by_those_who_think_no_less_of_them(monkeypatch):
    """ED-FI-0061, the coordinator's ruling: an accusation says what the accuser believes. T truly says 8; KNOWS counted 5 that day and takes T for a liar."""
    w = _world()
    for c in [c for c in w.persons[KNOWS].ledger if (c.subject, c.predicate) == CELL]:
        w.persons[KNOWS].ledger.remove(c)
    _claim(w.persons[KNOWS], *CELL, 5, 1)
    before = PQ.regard(w.persons[T], KNOWS, w.fixtures)
    monkeypatch.setattr(resolve, "reads_as_lying", lambda w, x, a, lying: not lying)
    _season(monkeypatch, w, "tell", HEARS)
    assert [e.kind for e in w.log if e.kind == PQ.LIE_CALLED] == [PQ.LIE_CALLED]
    teller, hears, fx = w.persons[T], w.persons[HEARS], w.fixtures
    held = [c for c in teller.ledger if c.predicate == PQ.LIE_CALLED and c.subject != c.touched]
    assert [(c.subject, c.touched) for c in held] == [(KNOWS, T)], "the accuser's deed, done to T"
    assert PQ.regard(teller, KNOWS, fx) < before, "and T holds it against them"
    assert PQ.distrusts(hears, T, fx), "one who thinks no less of the accuser gives T no credit"
    hears.stance = [*hears.stance, (T, 2.0, 2.0)]
    assert not PQ.distrusts(hears, T, fx), "and one who thinks better of T takes T's part"


# ---- to win something -----------------------------------------------------------------------------

def _before_the_king():
    """`HEARS` has no post; the King heads the Crown, and two of its people are known to them."""
    w = P.tiny_world()
    p = w.persons[HEARS]
    for day, (seat, who) in enumerate((("off_king", KING), ("off_lord_terr_T1", "p_high"), ("off_lord_treasurer", "p_mid"))):
        for x in (seat, who):
            _claim(p, x, "tenure.opened", True, day)
    return w, p


def _boasts(w, p, knows=lambda c: False):
    return [(s.predicate, s.value, s.touched) for s, gain, against in PQ.lies_worth_telling(p, p.id, KING, w.fixtures, knows, lambda x: 0.0) if gain == PQ.WINS and against is None]


def test_who_has_no_post_claims_the_skill_an_empty_one_asks_for_to_whoever_stands_over_it():
    w, p = _before_the_king()
    assert not _boasts(w, p), "control: no post stands empty"
    _claim(p, "off_lord_treasurer", "tenure.closed", True, 5)
    skill, best = PQ.CAPABILITY_CLAIM + "management", w.fixtures.get("lesson_ceiling") + 1
    assert _boasts(w, p) == [(skill, best, None)]
    king = w.persons[KING]
    said = Said(p.id, skill, best, 100, as_of=(0, 5))
    assert not PQ.believes_otherwise(king, said, None, w.fixtures, w.tick)
    _claim(king, p.id, skill, 1, 2)
    assert PQ.believes_otherwise(king, said, None, w.fixtures, w.tick), "who has seen their work knows better"
    p.capability = {"management": best}
    assert not _boasts(w, p), "nor is it a lie where they are as good as that"


def test_credit_is_claimed_for_another_s_help_to_the_hearer_s_house_and_not_before_who_knows():
    w, p = _before_the_king()
    for x in (TOWN, "p_high"):      # the town a lord of the Crown's holds
        _claim(p, x, "tenure.opened", True, 3)
    _claim(p, T, "transfer.made", True, 5, touched=TOWN)
    assert _boasts(w, p) == [("transfer.made", True, TOWN)]
    assert not _boasts(w, p, knows=lambda c: True)
    king = w.persons[KING]
    _claim(king, T, "transfer.made", True, 5, touched=TOWN)
    _claim(king, T, ALIVE, 1, 5)
    assert PQ.believes_otherwise(king, Said(p.id, "transfer.made", True, 100, touched=TOWN, as_of=(0, 5)), None, w.fixtures, w.tick), "who saw another do it knows better"
    for x in (TOWN, KING):
        _claim(p, x, "tenure.opened", True, 9)
    assert not _boasts(w, p), "nor to whoever holds the town that was helped"


def test_a_boast_is_offered_in_play_to_whoever_could_give_the_post():
    w, p = _before_the_king()
    _claim(p, KING, ALIVE, 1, 4)
    _saw(p, KING, 4)
    before = [c for c in _offers(w, p) if c.operands.get("gain") == PQ.WINS]
    _claim(p, "off_lord_treasurer", "tenure.closed", True, 5)
    after = [c for c in _offers(w, p) if c.operands.get("gain") == PQ.WINS]
    assert not before and {(c.subject, c.operands["to"], c.operands["said"].predicate) for c in after} == {(p.id, KING, PQ.CAPABILITY_CLAIM + "management")}


def test_people_may_differ_on_how_good_somebody_is_and_only_a_boast_of_ones_own_is_a_lie(monkeypatch):
    monkeypatch.setattr(resolve, "reads_as_lying", lambda *a: True)
    w = P.tiny_world()
    skill = PQ.CAPABILITY_CLAIM + "management"
    for about, called in ((T, KNOWS), ("p_high", None)):
        _claim(w.persons[KNOWS], about, skill, 1, 2)
        act = Act(f"a_{about}", T, "lie", payload={"subject": about, "to": KNOWS, "said": Said(about, skill, 4, 100, as_of=(0, 5))})
        assert resolve._lie_called_by(w, act) == called


def _offers(w, p):
    w.discard_caches()
    return [c for q in world_q.questions_for(w, p) for c in decision.opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "lie"]


TOWN = "S"
