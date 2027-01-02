"""v19 MOTION: a plot ends when its target leaves the post, and is laid only against a post somebody may take away (A-35 for the Church's officers)."""
from __future__ import annotations

from dataclasses import replace
from types import SimpleNamespace

import pytest

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import WriteClass
from engine.season.loop import resolve
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.loop.effects_information import _commit_edge, _mint_utterance
from engine.season.decision.choose import _stance_arm
from engine.season.queries import world_q as Q
from engine.season.queries.person_q import ledger_names
from engine.season.state import gate
from engine.season.epistemic import Seen
from engine.season.state.carriers import Act, Claim, Proposition, Tenure, Term

from ._gov_fixtures import see as _saw
from .test_cp_t02_06_continuations import _kill
from .test_in53_vacancy_need import _formed
from .test_cp_t09_conspire import MAN, OTHER, PLOTTER, TARGET, TARGET_SEAT, _bring, _laid
from ._no_old_quarrels import no_old_quarrels  # noqa: F401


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
BRINGER, BACKER, HOLDER, SEAT, SUPERIOR, VIA = "p_npc_081", "p_npc_071", "p_npc_073", "off_lord_terr_T4", "p_npc_052", "off_duke_varfell"
THIRD = "p_npc_083"
SWORN = ("p_npc_004", "p_npc_008", "p_npc_009")


def _plot(sworn: int = 0, third: bool = False):
    """A realm with a plot of two against the Lord of T4, or of three (`THIRD`), all standing with him, `sworn` men of his there too."""
    w = build_realm(0)
    for who in (BRINGER, BACKER, *([THIRD] if third else []), *SWORN[:sworn]):
        _bring(w, who, HOLDER)
    pid = Q.plot_id(BRINGER, SEAT, HOLDER)
    prop, hold = _mint_utterance(w, BRINGER, pid, "OUGHT", HOLDER, f"plot:{SEAT}", None)
    w.propositions[pid] = prop
    for t in (hold, _commit_edge(w, BRINGER, pid, "a_plot"), _commit_edge(w, BACKER, pid, "a_plot"), *([_commit_edge(w, THIRD, pid, "a_plot")] if third else [])):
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
    counts = lambda: sum(e.kind in ("motion.carried", "motion.failed", "throne.censured", "heir.named") for e in w.log)
    before = counts()
    for _ in range(4):
        d.season(lambda me, v, s, b: [], None)
        if counts() > before:
            return
    raise AssertionError("the named day never came")


def _motions(w):
    return [d for d in w.dates.values() if d.get("motion") and d["id"] != "d_before"]      # less the one `_failed_once` plants


def _ripe(w):
    return any("Ripe" in str(q.classes) for q in Q.questions_for(w, w.persons[BACKER]))


def test_a_ripe_plot_is_offered_and_one_member_names_a_day():
    assert not _ripe(_plot()[0]), "control: two plotters are too few to carry any count"
    w, pid = _plot(third=True)
    assert _ripe(w)
    q = Q.questions_for(w, w.persons[BACKER])
    assert any(c.verb == "motion" and c.subject == HOLDER for x in q for c in _formed(w, BACKER, x))
    assert not _ripe(_plot(sworn=3, third=True)[0]), "control: three sworn men are not outnumbered by three"
    _, out = _bring_motion(w)
    (date,) = _motions(w)
    assert [e.kind for e in out] == ["date.scheduled"] and date["motion"] == pid and set(date["called"]) == {BRINGER, BACKER, THIRD}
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
    w, pid = _plot(third=True)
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
    assert drawn == ["a_control"] and [e.kind for e in out] == ["tenure.closed", "tenure.revoked"] and Q.motion_record(w, SEAT, HOLDER) is None


def test_a_motion_too_few_came_to_does_not_carry():
    """game-state (v19 PARLIAMENT, `rosters.yaml: motion_quorum`). Two for and nobody against carry nothing; the three of the test above do."""
    w, _ = _plot()
    d, _ = _bring_motion(w)
    _to_the_count(d, w)
    (date,) = _motions(w)
    assert date["votes"] == {BRINGER: "for", BACKER: "for"} and [e.kind for e in w.log if e.kind.startswith("motion.")] == ["motion.failed"]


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


# -- part 3: the King is called to account ------------------------------------------------------------------------------------------------------------------------------
CROWN = "off_king"


def test_a_named_day_that_cannot_be_counted_tells_the_plot_so():
    w, _ = _plot()
    d, _ = _bring_motion(w)
    for t in w.seat_holds(HOLDER):
        if t.object == SEAT:
            t.until = w.tick
    w.discard_caches()
    for _ in range(3):
        if any(e.kind == "motion.lapsed" for e in w.log):
            break
        d.season(lambda me, v, s, b: [], None)
    assert not any(e.kind in ("motion.carried", "motion.failed") for e in w.log)
    for who in (BRINGER, BACKER):
        assert any(c.predicate == "motion.lapsed" for c in w.persons[who].ledger), who


def _reign():
    """A realm, its King, its Confessor and two members of Parliament; the first of them has seen the King wound him."""
    w = build_realm(0)
    holder = lambda seat: next(p for p in sorted(w.persons) if any(t.object == seat for t in w.seat_holds(p)))
    king, confessor = holder(CROWN), holder("off_confessor")
    members = [p for p in Q.members_of(w) if p not in (king, confessor)]
    return w, king, confessor, members


def _wronged(w, who, by, ago=1):
    """`who` saw `by` wound him, `ago` seasons since."""
    _saw(w, who, by, w.tick)
    w.persons[who].ledger.append(Claim(f"c_blow_{who}", who, who, "body.changed", True, w.tick - ago, "firsthand", 100, "own", 0))
    w.persons[who].ledger.append(Claim(f"c_hand_{who}", who, who, "seen", Seen(stratum="contested_physical", who=by), w.tick - ago, "firsthand", 100, "own", 0))


def _head(w, king):
    """A head of a house with a voice in Parliament, not the King: whose motion can empty the throne (ED-FA-0185)."""
    return next(x for x in sorted(w.persons) if x != king and Q.heads_any(w, x) and Q.has_voice(w, x))


def _failed_once(w, king):
    """A motion against this king was counted two seasons since, and failed (`world_q.throne_held_over`)."""
    w.dates["d_before"] = {"id": "d_before", "holder": None, "caller": "p_gone", "motion": CROWN, "seat": CROWN, "leave": None, "against": king, "behind": "p_gone", "named_by": "a_gone", "convening_attached": True,
                           "venue": next(r for r, g in w.rungs.items() if g.kind == "realm"), "due_at": w.tick - 2, "due_day": 1, "called": (), "votes": {}, "cast": {}, "failed": w.tick - 2}


def _offered(w, who, king):
    return any(c.verb == "motion" and c.subject == king for q in Q.questions_for(w, w.persons[who]) for c in _formed(w, who, q))


def _move(w, mover, king, name="m1"):
    return _fold(w, Act(name, mover, "motion", payload={"subject": king}, day=1, form="wrote", sent_to=king))


def _strip(w, confessor, name):
    return _fold(w, Act(name, confessor, "revoke", payload={"subject": CROWN}, via="off_confessor"))


def test_a_wronged_member_of_parliament_moves_against_the_king_with_no_plot():
    w, king, _confessor, members = _reign()
    who = members[0]
    assert not _offered(w, who, king), "control: no wrong, no motion"
    assert [e.kind for e in _move(w, who, king, "m0")[1]] == ["motion.refused"]
    _wronged(w, who, king)
    assert Q.plot_joined(w, w.persons[who]) is None and _offered(w, who, king)
    assert [e.kind for e in _move(w, who, king)[1]] == ["date.scheduled"]
    (date,) = _motions(w)
    assert date["against"] == king and date["seat"] == CROWN and king in date["called"] and set(date["called"]) >= set(Q.members_of(w))
    _wronged(w, members[1], king)
    assert [e.kind for e in _move(w, members[1], king, "m2")[1]] == ["motion.refused"], "a second motion while one is named"
    _wronged(w, _head(w, king), king)
    assert [e.kind for e in _move(w, _head(w, king), king, "m3")[1]] == ["date.scheduled"], "one that can empty nothing bars none a head of a house is behind"


def test_a_king_has_a_season_to_mend_a_wrong():
    """ED-FA-0119. A wrong of this season moves nobody against the throne; the same wrong a season old does. Nobody else has that grace: control, `test_parliament_members.py`'s posts of the realm."""
    w, king, _confessor, members = _reign()
    _wronged(w, members[0], king, ago=0)
    assert not _offered(w, members[0], king)
    assert [e.kind for e in _move(w, members[0], king)[1]] == ["motion.refused"]
    w.tick += 1
    w.discard_caches()
    assert _offered(w, members[0], king)


def test_a_wrong_forgiven_lends_no_age_to_a_new_one():
    """ED-FA-0119. Wounded, wholly forgiving it, and wounded again this season: the King has his season for the new wrong, and not one day longer."""
    w, king, _confessor, members = _reign()
    who = members[0]
    w.tick = 6
    _wronged(w, who, king, ago=3)
    w.discard_caches()
    assert _offered(w, who, king), "control: the old wrong, unforgiven"
    w.persons[who].stance = [*(w.persons[who].stance or []), (king, 0.0, 0.0, 4, 0.0, 0)]      # the mark a whole forgiveness leaves (`person_q.forgiven_since`)
    w.discard_caches()
    assert not _offered(w, who, king), "forgiven"
    w.persons[who].ledger += [replace(c, id=f"{c.id}_again", when=6) for c in w.persons[who].ledger if c.id in (f"c_blow_{who}", f"c_hand_{who}")]
    w.discard_caches()
    assert not _offered(w, who, king), "a wrong of this season"
    w.tick = 7
    w.discard_caches()
    assert _offered(w, who, king)


@pytest.mark.parametrize("before, war, ending", [(False, False, "throne.censured"), (True, False, "motion.carried"), (False, True, "motion.carried")])
def test_the_first_count_against_a_king_unseats_nobody_while_the_houses_are_at_peace(monkeypatch, before, war, ending):
    """ED-FA-0129, 0130. Every member is for it. With no earlier motion failed he keeps the throne, which everyone hears as that, he knows who voted against him and holds it against them, and a second may unseat him; with one failed already, or once two houses are at war, it carries."""
    w, king, _confessor, members = _reign()
    if before:
        _failed_once(w, king)
    if war:
        monkeypatch.setattr(Q, "war_between", lambda w, a, b: SimpleNamespace(id="a war") if {a, b} == {"fac_valorsmark", "fac_hafenmark"} else None)
    for who in members:
        _wronged(w, who, king)
    _wronged(w, _head(w, king), king)
    d, _ = _move(w, _head(w, king), king)
    (did,) = [k for k, x in w.dates.items() if x.get("against") == king and x.get("failed") is None]
    _to_the_count(d, w)
    date = w.dates[did]
    assert "for" in date["votes"].values() and "against" not in date["votes"].values()
    assert [e.kind for e in w.log if e.kind in ("motion.carried", "motion.failed", "throne.censured")] == [ending]
    if ending != "throne.censured":
        return
    assert date["failed"] is not None and any(t.object == CROWN for t in w.seat_holds(king))
    d.season(lambda me, v, s, b: [], None)
    told = w.persons[king].ledger
    for who in (x for x, side in date["votes"].items() if side == "for"):
        assert any(r[0] == who and r[1] < 0 for r in w.persons[king].stance) and any(c.predicate == "vote.for" and c.subject == who for c in told), who
    assert any(c.predicate == "throne.censured" for c in told)
    w.dates["d_next"] = {**date, "id": "d_next", "votes": None, "failed": None}
    assert not Q.throne_held_over(w, "d_next")


@pytest.mark.parametrize("behind, ending", [(None, "throne.censured"), ("head", "motion.carried"), ("lesser", "throne.censured")])
def test_only_a_head_or_one_who_moves_for_a_head_can_empty_the_throne(behind, ending):
    """ED-FA-0185. Every member is for it and one motion behind a head has failed already, so nothing else holds it over. A member with a wrong of their own calls the King to account: it is counted, he is censured and keeps the throne. Drawn into a plot by a duke, the same member moves for the duke: it empties it, and the
    record says for whom. CONTROL: a plot laid by somebody who heads nothing."""
    from ..harness import chronicle as CH
    w, king, _confessor, members = _reign()
    _failed_once(w, king)
    head, (mover, lesser) = _head(w, king), members[:2]
    for who in members:
        _wronged(w, who, king)
    makers = {"head": (lesser, head), "lesser": (lesser,)}.get(behind, ())      # drawn into a lesser man's plot first, and then into the head's
    for maker in makers:
        seat = Q.target_seat(w, king)
        pid = Q.plot_id(maker, seat, king)
        w.propositions[pid] = Proposition(pid, "OUGHT", king, f"plot:{seat}", None, w.tick)
        w.add_tenure(Tenure(f"t_{maker}", maker, pid, "hold", w.tick))
        for who in (maker, mover):
            w.add_tenure(Tenure(f"t_in_{maker}_{who}", who, pid, "commit", w.tick))
        w.discard_caches()
    d, out = _move(w, mover, king)
    (did,) = [k for k, x in w.dates.items() if x.get("against") == king and x.get("failed") is None]
    assert w.dates[did]["behind"] == (head if behind == "head" else None)
    words = CH.Words(w, CH.telling(), {p: x.name for p, x in w.persons.items()})
    said = words.act(next(a for a in w.acts if a.id == "m1"), "date.scheduled")
    assert said == words.claim(mover, "date.scheduled", True, touched=king), "what is heard of it is what was done"
    assert (f"for {words.name(head)}" in said) == (behind == "head") and ("be unseated" in said) == (behind == "head"), said
    _to_the_count(d, w)
    assert [e.kind for e in w.log if e.kind in ("motion.carried", "motion.failed", "throne.censured")] == [ending]


def test_one_wronged_voter_loses_to_the_kings_side_and_every_free_lord_wronged_carries():
    """game-state (v19 PARLIAMENT). Against the throne whoever the King wronged and holds no oath to him is for; nobody else is moved but by regard, and the votes are counted by the town."""
    for everyone, ending in ((False, "motion.failed"), (True, "motion.carried")):
        w, king, _confessor, members = _reign()
        free = [p for p in members if p not in Q.sworn_men(w, CROWN)]
        _failed_once(w, king)
        for who in free if everyone else free[:1]:
            _wronged(w, who, king)
        for who in members:
            w.persons[who].stance = [(king, 2, 1)]
        _wronged(w, _head(w, king), king)
        d, _ = _move(w, _head(w, king), king)
        _to_the_count(d, w)
        date = _motions(w)[0]
        assert [e.kind for e in w.log if e.kind.startswith("motion.")] == [ending], date["votes"]
        assert {x for x, side in date["votes"].items() if side == "for"} == set(free if everyone else free[:1]) and date["cast"] == {x: n for x, n in Q.votes_held(w).items() if x in date["votes"]}


def test_each_vote_is_a_named_deed_that_reaches_the_king_and_a_carried_motion_lets_the_confessor_strip_him(monkeypatch):
    drawn = []
    real = SeasonDriver._contest
    monkeypatch.setattr(SeasonDriver, "_contest", lambda self, *a, **k: drawn.append(a[2].id) or real(self, *a, **k))
    control, king, confessor, _ = _reign()
    assert [e.kind for e in _strip(control, confessor, "a_control")[1]] == ["revoke.no_resolution"] and drawn == []
    w, king, confessor, members = _reign()
    _failed_once(w, king)
    for who in members:
        _wronged(w, who, king)
    seats = {t.object for t in w.seat_holds(king)}
    _wronged(w, _head(w, king), king)
    d, _ = _move(w, _head(w, king), king)
    _to_the_count(d, w)
    voters = set(_motions(w)[0]["votes"])
    assert voters and voters <= set(members) and king not in voters
    assert [e.kind for e in w.log if e.kind.startswith("motion.")] == ["motion.carried"]
    for _ in range(3):
        if Q.motions_to_act_on(w, w.persons[confessor], ledger_names(w.persons[confessor].ledger)):
            break
        d.season(lambda me, v, s, b: [], None)
    for _ in range(2):      # letters ride
        d.season(lambda me, v, s, b: [], None)
    heard = {c.subject for c in w.persons[king].ledger if c.predicate in ("vote.for", "vote.against")}
    assert voters <= heard, f"how these voted never reached the man it was against: {voters - heard}"
    assert any(c.verb == "revoke" and c.subject == CROWN for q in Q.questions_for(w, w.persons[confessor]) for c in _formed(w, confessor, q))
    carrying = next(e.id for e in w.log if e.kind == "motion.carried")
    asked = next(q for q in Q.questions_for(w, w.persons[confessor]) if (CROWN, "carried") in q.occasions)
    strip = Act("a_why", confessor, "revoke", payload={"subject": CROWN}, via="off_confessor")
    for occasions in (asked.occasions, ((CROWN, "recall"), *asked.occasions)):      # a seat may be up for recall too
        monkeypatch.setattr(type(w.acts), "scene_of", lambda self, _id, q=replace(asked, occasions=occasions): SimpleNamespace(occasion=q))
        assert resolve._occasion_ids(SimpleNamespace(_why={}), w, strip) == [carrying], "what a carried motion licenses names the motion as its cause"
    monkeypatch.undo()
    monkeypatch.setattr(SeasonDriver, "_contest", lambda self, *a, **k: drawn.append(a[2].id) or real(self, *a, **k))
    assert [e.kind for e in _strip(w, confessor, "a_strip")[1]] == ["tenure.closed", "tenure.revoked"] and drawn == []
    assert {t.object for t in w.seat_holds(king)} == seats - {CROWN} and seats - {CROWN} and king in w.persons


def test_a_player_who_lives_where_the_sitting_is_can_stay_away():
    """game-state. A resident's vote is being there: one who has gone elsewhere by the day has none."""
    w, _ = _plot()
    d, _ = _bring_motion(w)
    (date,) = _motions(w)
    assert Q.motion_side(w, BACKER, date["id"]) == "for" and Q.motion_present(w, BACKER, date["id"]) is not None
    away = next(r for r in sorted(w.rungs) if r.startswith("set_") and Q.settlement_at(w, r) != Q.settlement_at(w, date["venue"]))
    for t in w.persons[BACKER].tenures:
        if t.kind == "contain" and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_away", BACKER, away, "contain", since=w.tick))
    w.discard_caches()
    _to_the_count(d, w)
    assert BACKER not in _motions(w)[0].get("votes", {}) and BRINGER in _motions(w)[0].get("votes", {})


@pytest.mark.usefixtures("no_old_quarrels")
def test_a_motion_parliament_does_not_carry_leaves_the_king_seated_and_bars_the_mover(monkeypatch):
    monkeypatch.setattr(resolve, "_debated", lambda self, w, a: None)      # v19 DEBATE: nobody speaks, so it is counted on what the voters brought (`test_parliament_members.py` has the debate)
    w, king, confessor, members = _reign()
    _failed_once(w, king)      # so it is the votes that decide
    mover, sworn = members[0], members[1:4]
    _wronged(w, mover, king)
    for who in sworn:
        w.add_tenure(Tenure(f"t_sworn_{who}", who, CROWN, "oblige", since=w.tick))
    d, _ = _move(w, mover, king)
    _to_the_count(d, w)
    assert [e.kind for e in w.log if e.kind.startswith("motion.")] == ["motion.failed"]
    assert {x for x, side in _motions(w)[0]["votes"].items() if side == "against"} >= set(sworn)
    assert any(t.object == CROWN for t in w.seat_holds(king)) and not Q.motion_carried(w, CROWN)
    assert [e.kind for e in _strip(w, confessor, "a_strip")[1]] == ["revoke.no_resolution"]
    assert any(r == mover and v < 0 for r, v, _ in w.persons[king].stance)
    assert not _offered(w, mover, king), "the same mover, that season or the next"


def test_who_named_a_day_sets_out_on_no_road_that_cannot_bring_them_back():
    """game-state. Once the day is named, a journey that would end too late to be at it is not open to the mover; one that returns in time is. Before the naming, both are."""
    w, _ = _plot()
    p = w.persons[BRINGER]
    move = lambda to: Q.reach_query(w, p, {})("move", {"subject": to, "to": to})
    towns = [r for r in sorted(w.rungs) if r.startswith("set_") and move(r).leaves]
    assert towns and not any(move(r).shut for r in towns), "control: nothing named"
    d, _ = _bring_motion(w)
    shut = {r for r in towns if move(r).shut}
    assert shut and shut != set(towns), (len(towns), len(shut))


def test_a_motion_that_empties_a_post_tells_nobody_the_presiders_seat_is_empty(monkeypatch):
    """ED-FA-0144. The Lord Treasurer is voted out, and barred besides from the seat of whoever presides, so everybody heard that seat was empty: the throne, where the King presides, and nobody weighed what they felt for him. CONTROL: they hear that the Treasurer's post is."""
    from engine.season.queries.person_q import vacant_named
    w, king, _confessor, _members = _reign()
    post = "off_lord_treasurer"
    lord = next(p for p in sorted(w.persons) if any(t.object == post for t in w.seat_holds(p)))
    _wronged(w, king, lord)
    monkeypatch.setattr(Q, "motion_side", lambda w, x, did, moved=0.0: "for")
    d, _ = _fold(w, Act("m1", king, "motion", payload={"subject": lord}, via=CROWN, day=1, form="wrote", sent_to=lord))
    _to_the_count(d, w)
    assert post not in {t.object for t in w.seat_holds(lord)}, "setup"
    (seat,) = [t.object for t in w.tenures if t.kind == "ban" and t.subject == lord and t.live]
    assert any(vacant_named(p.ledger, post) for p in w.persons.values())
    assert [p.id for p in w.persons.values() if vacant_named(p.ledger, seat)] == []
TORBEN, ELSKE, QUEEN, LADY = "p_npc_031", "p_npc_030", "p_npc_032", "p_npc_050"
ANYBODY = {QUEEN, ELSKE, LADY, "p_npc_052"}


def _may_claim(w, seat=CROWN):
    """Whoever could claim `seat` were it empty, by the gate's own answer."""
    return {x for x in w.persons if gate.may_claim(w, x, w.offices[seat], {t.object for t in w.seat_holds(x)})}


def _name(w, who, seat=CROWN):
    """Parliament named `who` to follow in `seat` this season, by a count planted whole."""
    w.dates[f"d_{seat}_{who}"] = {"id": f"d_{seat}_{who}", "holder": None, "caller": "p_gone", "motion": seat, "seat": None, "leave": gate.NAMING, "against": seat, "heir": who, "behind": None, "named_by": "a_gone", "named_at": (w.tick, len(w.dates)), "convening_attached": True,
                                  "venue": None, "due_at": w.tick, "due_day": 1, "called": (), "votes": {}, "cast": {}, "carried": w.tick}


def test_parliament_names_who_follows_the_king_and_nobody_else_may_claim():
    """ED-FA-0186, through the verb. The King asks for the one he thinks best of, and is not put off by loving him; with Parliament won over that one is named, which is the news of both of them and nobody's seat yet. The King dead, the boy's mother alone may claim, for him; she takes the throne and the
    Crown's duchy with it. CONTROL: with nobody named everybody with a title may."""
    w, king, _confessor, members = _reign()
    scored = [c for q in Q.questions_for(w, w.persons[king]) for c in _formed(w, king, q) if c.verb == "motion" and c.subject == CROWN]
    assert scored and _stance_arm(w.persons[king], scored[0], w.fixtures, None) >= 0
    for x in members:
        w.persons[x].stance = [(TORBEN, 5, 1)]
    d, out = _move(w, king, CROWN)
    assert [e.kind for e in out] == ["date.scheduled"] and not Q.motion_stands(w, w.persons[members[0]], TORBEN, Q.opening(w)), "it shields nobody"
    _to_the_count(d, w)
    assert gate.named_heir(w, CROWN) == TORBEN and any(c.predicate == "heir.named" and c.subject == king and c.touched == TORBEN for c in w.persons[members[0]].ledger)
    assert _may_claim(w) == set() and not _offered(w, king, CROWN), "the King lives, and has what he asked"
    _kill(w, king)
    w.discard_caches()
    assert _may_claim(w) == {QUEEN}
    control = _reign()[0]
    _kill(control, king)
    control.discard_caches()
    assert _may_claim(control) == ANYBODY
    _, out = _fold(w, Act("a_claim", QUEEN, "succeed", payload={"subject": CROWN}))
    taken = {t.object for t in w.seat_holds(QUEEN)}
    assert (CROWN in taken) == ("off_duke_valorsmark" in taken)


@pytest.mark.parametrize("then, claims", [("nothing", {ELSKE}), ("another_named", {QUEEN}), ("of_another_seat", ANYBODY), ("regent_dead", {TORBEN}), ("regent_unseated", ANYBODY - {QUEEN}), ("heir_dead", ANYBODY - {ELSKE})])
def test_a_naming_holds_for_its_own_seat_until_it_is_set_aside_or_somebody_takes_it(then, claims):
    """ED-FA-0186. The King died with somebody named; what may be claimed after what happened next."""
    w, king, _confessor, _members = _reign()
    if then == "of_another_seat":
        _name(w, ELSKE, Q.HEAD_SEAT["Hafenmark"])
    else:
        _name(w, ELSKE if then in ("nothing", "another_named", "heir_dead") else TORBEN)
    if then == "another_named":
        _name(w, TORBEN)
    _kill(w, king)
    if then.startswith("regent"):
        reign = Tenure("t_regent", QUEEN, CROWN, "hold", w.tick, term=Term(w.tick + 12, "a_claim"))
        w.add_tenure(reign)
        if then == "regent_dead":
            _kill(w, QUEEN)
        else:
            reign.until = w.tick
    if then == "heir_dead":
        _kill(w, ELSKE)
    w.discard_caches()
    assert _may_claim(w) == claims


def test_a_naming_refused_leaves_the_throne_to_whoever_claims_it():
    """ED-FA-0186. Parliament as it stands on the first day: the King's own men vote for, the towns of those passed over against, and it fails. Everybody may claim as before, nobody bears a grudge for a vote, and he asks again no sooner than a season on. CONTROLS: a duke whose seat is elected asks
    nothing, nor one who rules nothing by blood."""
    w, king, _confessor, members = _reign()
    now = Q.opening(w)
    assert Q.heir_to_name(w, w.persons[king], CROWN, now) == TORBEN and _offered(w, king, CROWN)
    assert Q.seats_by_blood(w, "p_npc_052") == () == Q.seats_by_blood(w, members[0])
    felt = {x: Q.regard(w.persons[TORBEN], x, w.fixtures) for x in members}
    d, _ = _move(w, king, CROWN)
    _to_the_count(d, w)
    (date,) = _motions(w)
    assert set(date["votes"].values()) == {"for", "against"} and date["failed"] is not None and gate.named_heir(w, CROWN) is None
    assert {x: Q.regard(w.persons[TORBEN], x, w.fixtures) for x in members} == felt
    assert {c.subject for c in w.persons[king].ledger if c.predicate in ("vote.grant", "vote.deny")} == set(date["votes"])
    assert not _offered(w, king, CROWN)
    _kill(w, king)
    w.discard_caches()
    assert _may_claim(w) == ANYBODY
