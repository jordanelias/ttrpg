"""WHAT PEOPLE ARE GOOD AT (ED-FA-0158): a lesson needs a better teacher, a rank comes of the work, people know and misjudge one another's skill, and a judge who knows the law makes more of the proof.
Each is played on a world or a sitting built by hand, beside the arm that turns it off."""
from __future__ import annotations

from dataclasses import replace

from engine.substrate.descriptors import CAPABILITIES

from ..data.verbs import VERB_CAPABILITY, VERB_TABLE
from ..loop.effects_combat import _eff_train
from ..loop.resolve import _learns_by_doing
from ..loop.witness import _skill_shown
from ..queries import world_q
from ..queries.person_q import CAPABILITY_CLAIM, believed_capability
from ..state.carriers import Act
from ..state.gate import NO_CHANGE
from .test_sc_proceeding_host import _world
from .test_sc_proceeding_module import P, _bench


def _lesson(teacher, pupil, *, to="p_mid", **fx):
    w = _world(**fx)
    w.persons["p_low"].capability, w.persons["p_mid"].capability = {"law": teacher}, {"law": pupil}
    return _eff_train(w, Act("a1", "p_low", "train", payload={"subject": to, "kind": "law"})) is not NO_CHANGE


def test_a_lesson_needs_somebody_better_and_goes_no_further_than_lessons_go():
    assert _lesson(3, 1) and _lesson(3, 2)
    assert not _lesson(2, 2) and not _lesson(0, 1)          # no better than the pupil
    assert not _lesson(5, 3)                                # past what can be taught
    assert not _lesson(5, 1, to="p_low")                    # nobody teaches themselves
    assert _lesson(5, 3, lesson_ceiling=7)                  # the control: any rank can be taught


def _worked(monkeypatch, credits, rank, degree="Success", *, lately=False, **fx):
    """The rank in law after one act in it at `degree`, with `credits` good results in the closed year."""
    from ..data.matrix import Step
    from ..loop import resolve as R
    from ..loop.driver import mint_token
    from ..state.gate import WriteClass
    w = _world(**fx)
    w.step = Step.RESOLVE
    p = w.persons["p_low"]
    p.capability = {"law": rank}
    monkeypatch.setattr(world_q, "practice_index", lambda _w: {("p_low", "law"): set(range(credits))})
    monkeypatch.setattr(R, "rose_lately", lambda _w, _p: lately)
    act = Act("a1", "p_low", "determine", payload={})
    w.acts.append(act)
    _learns_by_doing(w, mint_token(w, WriteClass.ACTS), act, degree)
    return p.capability["law"], [e.kind for e in w.log]


def test_a_rank_comes_of_good_work_and_once_a_year(monkeypatch):
    assert _worked(monkeypatch, 7, 3) == (4, ["capability.raised"])       # seven and this one: two for each rank of the fourth
    assert _worked(monkeypatch, 6, 3) == (3, [])
    assert _worked(monkeypatch, 6, 0) == (0, []) and _worked(monkeypatch, 7, 0) == (1, ["capability.raised"])      # alone, a first rank is as slow
    assert _worked(monkeypatch, 3, 3, rise_by_use=1) == (4, ["capability.raised"])
    assert _worked(monkeypatch, 7, 3, "Partial") == (3, [])
    assert _worked(monkeypatch, 20, 3, lately=True) == (3, [])
    assert _worked(monkeypatch, 20, 7) == (7, [])
    assert _worked(monkeypatch, 20, 3, rise_by_use=0) == (3, [])           # the control


def test_work_done_very_well_or_badly_shows_the_skill_it_draws_on():
    w = _world()
    act = Act("a1", "p_low", "issue", payload={})
    assert _skill_shown(w, act, "Overwhelming") == ("management", 1) and _skill_shown(w, act, "Failure") == ("management", -1)
    assert _skill_shown(w, act, "Success") is None and _skill_shown(w, Act("a2", "p_low", "move", payload={}), "Failure") is None
    assert _skill_shown(w, Act("a3", "p_low", "train", payload={"kind": "law"}), "Failure") == ("law", -1)
    assert _skill_shown(_world(skill_seen=None), act, "Failure") is None  # the control


def test_the_world_opens_with_people_knowing_and_misjudging_one_another():
    from ..boot.realm import build_realm
    w = build_realm(0)
    said = [(believed_capability(p, c.subject, c.predicate[len(CAPABILITY_CLAIM):]), w.persons[c.subject].capability[c.predicate[len(CAPABILITY_CLAIM):]], c)
            for p in w.persons.values() for c in p.ledger if c.predicate.startswith(CAPABILITY_CLAIM)]
    off = [b - true for b, true, _ in said]
    assert len(said) > 500 and {-1, 0, 1} == set(off) and .6 < off.count(0) / len(off) < .95
    king, torvi, strand = (w.persons[f"p_npc_{n}"] for n in ("020", "071", "009"))
    assert believed_capability(king, torvi.id, "law") == 5                # known across the realm
    assert believed_capability(torvi, king.id, "argue") is None           # of another house, and not known for it
    assert believed_capability(king, strand.id, "management") == 5
    assert not [c for _, _, c in said if CAPABILITIES[c.predicate[len(CAPABILITY_CLAIM):]].secret]      # nobody is known for a liar


def _carried(law, board):
    """The chance a judge of that rank in law finds for the one the papers favour, off the close itself."""
    inp = _bench()
    inp = replace(inp, room=tuple(replace(p, law=law) if p.decides else p for p in inp.room))
    return P.card_odds(replace(inp, exhibits=board))


def test_a_judge_who_knows_the_law_makes_more_of_the_proof_and_nothing_of_none(monkeypatch):
    import importlib
    M = importlib.import_module("modules.social_contest.proceeding")      # by name: `engine/` names no module by import
    monkeypatch.setattr(M, "standing_levels", lambda items, side: (2, 0))
    none, some, much = (_carried(n, ()) for n in (0.0, 3.0, 5.0))
    assert none < some < much and abs(some - _carried(None, ())) < 1e-9
    monkeypatch.setattr(M, "standing_levels", lambda items, side: (0, 0))
    assert _carried(0.0, ()) == _carried(5.0, ())


def test_every_skill_is_drawn_on_somewhere():
    assert set(CAPABILITIES) == set(VERB_CAPABILITY.values()), set(CAPABILITIES) - set(VERB_CAPABILITY.values())
    rolled = {row.capability for row in VERB_TABLE.values() if row.governing}
    assert {"management", "law", "deceit", "argue", "command"} <= rolled
