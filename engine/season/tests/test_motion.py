"""v19 MOTION: a plot ends when its target leaves the post, and is laid only against a post somebody may take away (A-35 for the Church's officers)."""
from __future__ import annotations

from dataclasses import replace

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.loop.effects_information import _commit_edge, _mint_utterance
from engine.season.queries import world_q as Q
from engine.season.queries.person_q import ledger_names
from engine.season.state import gate
from engine.season.state.carriers import Act, Tenure

from ._gov_fixtures import see as _saw
from .test_in53_vacancy_need import _formed
from .test_cp_t09_conspire import MAN, OTHER, PLOTTER, TARGET, TARGET_SEAT, _bring, _laid


def test_a_plot_ends_when_its_target_leaves_the_post():
    w = _laid()
    plot = Q.plot_held(w, w.persons[PLOTTER])
    assert plot is not None and Q.plot_held(w, w.persons[OTHER]) is None and plot.id in Q.ambitions(w, w.persons[PLOTTER])
    for t in w.seat_holds(TARGET):
        if t.object == TARGET_SEAT:
            t.until = w.tick
    w.discard_caches()
    assert Q.plot_held(w, w.persons[PLOTTER]) is None and plot.id not in Q.ambitions(w, w.persons[PLOTTER])


def test_no_plot_is_offered_against_a_post_nobody_can_take_away():
    w = build_realm(0)
    confessor = next(p for p in w.persons if any(t.object == "off_confessor" for t in w.seat_holds(p)))
    assert w.offices["off_confessor"].revocation is None
    assert Q.target_seat(w, confessor) is None and Q.target_seat(w, TARGET) == TARGET_SEAT


def test_the_confessor_may_strip_a_cardinal_so_a_plot_may_name_one():
    w = build_realm(0)
    confessor = next(p for p in w.persons if any(t.object == "off_confessor" for t in w.seat_holds(p)))
    cardinal = next(p for p in w.persons if any(t.object == "off_cardinal_justice" for t in w.seat_holds(p)))
    assert Q.target_seat(w, cardinal) is not None
    assert gate.may_revoke(w, confessor, "off_confessor", w.offices["off_cardinal_justice"])


def test_a_man_already_in_the_plot_is_not_asked_again():
    w = _laid()
    plotter = w.persons[PLOTTER]
    for who in (MAN, OTHER, TARGET):
        _saw(w, PLOTTER, who, w.tick)
    questions = Q.questions_for(w, plotter)
    assert questions[0].backers == tuple(sorted((PLOTTER, OTHER))) and MAN not in questions[0].backers
    asked = [c.operands.get("to") for q in questions for c in _formed(w, PLOTTER, q) if c.verb == "conspire"]
    assert asked and OTHER not in asked
    unfiltered = [c.operands.get("to") for q in questions for c in _formed(w, PLOTTER, replace(q, backers=())) if c.verb == "conspire"]
    assert OTHER in unfiltered, "control failed -- he would not have been asked anyway"


# -- part 2: the motion ------------------------------------------------------------------------------------------------------------------------------------------------
BRINGER, BACKER, HOLDER, SEAT, SUPERIOR, VIA = "p_npc_002", "p_npc_005", "p_npc_073", "off_lord_terr_T4", "p_npc_052", "off_duke_varfell"
SWORN = ("p_npc_004", "p_npc_008", "p_npc_009")


def _plot(sworn: int = 0):
    """A realm with a plot of two against the Lord of T4, both standing with him, `sworn` men of his there too."""
    w = build_realm(0)
    for who in (BRINGER, BACKER, *SWORN[:sworn]):
        _bring(w, who, HOLDER)
    pid = Q.plot_id(BRINGER, SEAT, HOLDER)
    prop, hold = _mint_utterance(w, BRINGER, pid, "OUGHT", HOLDER, f"plot:{SEAT}", None)
    w.propositions[pid] = prop
    for t in (hold, _commit_edge(w, BRINGER, pid, "a_plot"), _commit_edge(w, BACKER, pid, "a_plot")):
        w.add_tenure(t)
    for who in SWORN[:sworn]:
        w.add_tenure(Tenure(f"t_sworn_{who}", who, SEAT, "oblige", since=w.tick))
    w.discard_caches()
    return w, pid


def _fold(w, act):
    d = SeasonDriver(w)
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return d, out


def _bring_motion(w, actor=BRINGER, name="a_motion"):
    return _fold(w, Act(name, actor, "motion", payload={"subject": HOLDER}, day=1, form="wrote", sent_to=HOLDER))


def _to_the_count(d, w):
    for _ in range(3):
        d.season(lambda me, v, s, b: [], None)
        if any(e.kind in ("motion.carried", "motion.failed") for e in w.log):
            return
    raise AssertionError("the named day never came")


def _motions(w):
    return [d for d in w.dates.values() if d.get("motion")]


def _ripe(w):
    return any("Ripe" in str(q.classes) for q in Q.questions_for(w, w.persons[BACKER]))


def test_a_ripe_plot_is_offered_and_one_member_names_a_day():
    w, pid = _plot()
    assert _ripe(w)
    q = Q.questions_for(w, w.persons[BACKER])
    assert any(c.verb == "motion" and c.subject == HOLDER for x in q for c in _formed(w, BACKER, x))
    assert not _ripe(_plot(sworn=2)[0]), "control: two sworn men are not outnumbered by two"
    _, out = _bring_motion(w)
    (date,) = _motions(w)
    assert [e.kind for e in out] == ["date.scheduled"] and date["motion"] == pid and set(date["called"]) == {BRINGER, BACKER}
    assert (date["due_at"], date["due_day"]) > (w.tick, 1) and date["holder"] is None
    assert not _ripe(w)
    assert [e.kind for e in _bring_motion(w, BACKER, "a_again")[1]] == ["motion.refused"]


def test_a_motion_carried_on_its_day_lets_the_superior_strip_the_post_with_no_draw(monkeypatch):
    drawn = []
    real = SeasonDriver._contest
    monkeypatch.setattr(SeasonDriver, "_contest", lambda self, *a, **k: drawn.append(a[2].id) or real(self, *a, **k))
    revoke = lambda name: Act(name, SUPERIOR, "revoke", payload={"subject": SEAT}, via=VIA)
    control, _ = _plot()
    _fold(control, revoke("a_control"))
    assert drawn == ["a_control"], "control failed -- with no motion the revoke is drawn"
    w, pid = _plot()
    d, _ = _bring_motion(w)
    _to_the_count(d, w)
    assert [e.kind for e in w.log if e.kind.startswith("motion.")] == ["motion.carried"]
    assert not Q.plot_members(w, pid) and Q.plot_held(w, w.persons[BRINGER]) is None
    for _ in range(3):
        heard = Q.motions_to_act_on(w, w.persons[SUPERIOR], ledger_names(w.persons[SUPERIOR].ledger))
        if heard:
            break
        d.season(lambda me, v, s, b: [], None)
    assert heard == (HOLDER, SEAT), "the news never reached the man who may strip him"
    assert any(c.verb == "revoke" and c.subject == SEAT for q in Q.questions_for(w, w.persons[SUPERIOR]) for c in _formed(w, SUPERIOR, q))
    _, out = _fold(w, revoke("a_strip"))
    assert drawn == ["a_control"] and [e.kind for e in out] == ["tenure.closed"] and Q.motion_record(w, SEAT, HOLDER) is None


def test_a_motion_outnumbered_by_the_sworn_fails_and_the_holder_knows_them():
    w, pid = _plot(sworn=3)
    d, _ = _bring_motion(w)
    _to_the_count(d, w)
    assert [e.kind for e in w.log if e.kind.startswith("motion.")] == ["motion.failed"]
    against = {r for r, v, _ in w.persons[HOLDER].stance if v < 0}
    assert {BRINGER, BACKER} <= against and not set(SWORN) & against
    assert not Q.plot_members(w, pid) and Q.plot_joined(w, w.persons[BACKER]) is None and not _ripe(w)
    assert Q.motion_record(w, SEAT, HOLDER) not in w.records and not Q.motion_carried(w, SEAT)
    outsiders = (p for p in w.persons.values() if p.id not in (BRINGER, BACKER, *SWORN))
    assert any(c.subject == BACKER and c.predicate == "motion.failed" for p in outsiders for c in p.ledger), "his name did not get out"
