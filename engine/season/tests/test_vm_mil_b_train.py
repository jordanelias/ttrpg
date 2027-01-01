"""B22.13 -- `train` IS A LESSON THAT MAY OR MAY NOT TAKE (`14_VERBS_MILITARY_B` Edits 1-4, §4: one function per reading).

`train` contests the prize `a task`: the teacher's pool is rolled on the skill the act carries (`payload["kind"]`, `rosters.yaml: vocation_sourced`), and the band writes: the two upper bands raise
the pupil one rank (`capability.raised`), Partial emits `training.practised` (a good result `world_q.practice` credits the LEARNER in the skill carried), Failure emits `training.fruitless`.
(ii) to (iv) read hand-built worlds (`P.tiny_world`: `p_low` and `p_other` stand together in `Hh`).
"""

from __future__ import annotations

from ..harness import probes as P
from ..harness.scenarios import step
from ..loop.driver import SeasonDriver
from ..seam.wrappers.pool import faculty
from ..state.carriers import Act

SEEDS = (0, 1, 2)
KIND = "argue"
BANDS = ("Overwhelming", "Success", "Partial", "Failure")
UPPER = ("Overwhelming", "Success")


def _lesson(n: int, teacher_rank: int = 1, pupil: str = "p_other", kind: str = KIND, held=None):
    """ONE LESSON through the fold on a fresh hand-built world, the draw ARMED: act id `n` varies the roll key and `w.tick = n % 7` the season. The teacher `p_low` holds `{kind: teacher_rank}` (none
    at 0); `held` is what the pupil holds. Returns `(w, the Event, the pupil's capability afterwards)`."""
    w = P.tiny_world()
    w.tick = n % 7
    if teacher_rank:
        w.persons["p_low"].capability = {kind: teacher_rank}
    if held is not None:
        w.persons[pupil].capability = dict(held)
    d = SeasonDriver(w)
    (e,) = step(w, d, Act(id=f"tr_{n}", actor="p_low", verb="train", payload={"subject": pupil, "kind": kind}))
    return w, e, dict(w.persons[pupil].capability or {})


def test_a_lesson_has_four_bands():
    """(ii) 200 lessons through the fold: all four bands occur. The two upper bands raise the pupil's `argue` to 1 (`capability.raised`); Partial leaves it and emits `training.practised`;
    Failure leaves it and emits `training.fruitless`. And the pupil's pool after his first rank is not below `pool_default`. GAME-STATE, lane in_season.
    FALSIFIER: `_eff_train` ignoring `res.degree` -> Partial and Failure raise too (two bands only)."""
    seen: dict = {}
    for n in range(200):
        w, e, cap = _lesson(n)
        seen.setdefault(e.degree, []).append((e.kind, cap.get(KIND), faculty(w, w.persons["p_other"], "examine")))
    assert set(seen) == set(BANDS), {b: len(v) for b, v in seen.items()}
    pool_default = DEFAULT_POOL
    for band in UPPER:
        assert {(k, c) for k, c, _p in seen[band]} == {("capability.raised", 1)}, (band, seen[band][:3])
        assert all(p >= pool_default for _k, _c, p in seen[band]), band
    assert {(k, c) for k, c, _p in seen["Partial"]} == {("training.practised", None)}, seen["Partial"][:3]
    assert {(k, c) for k, c, _p in seen["Failure"]} == {("training.fruitless", None)}, seen["Failure"][:3]


def test_a_better_teacher_raises_more_often():
    """(iii) A teacher at rank 5 against one at 1, n = 200 each, the same act ids (the same-run control): the share of lessons that land in the two upper bands is larger for the rank-5 teacher,
    by more than the sampling error of the difference (3 standard errors). GAME-STATE, lane in_season. FALSIFIER: the pool read at `faculty(w, actor, 'train')` (the verb's own, no skill) -> no difference."""
    n = 200
    share = {}
    for rank in (1, 5):
        up = sum(1 for i in range(n) if _lesson(i, teacher_rank=rank)[1].degree in UPPER)
        share[rank] = up / n
    se = (share[1] * (1 - share[1]) / n + share[5] * (1 - share[5]) / n) ** 0.5
    assert share[5] - share[1] > 3 * se, (share, se)


def test_a_new_rank_widens_the_next_pool():
    """(iv) A learner who gained a rank in `inquiry` from a lesson rolls a pool one larger in his next `examine` (`pool.faculty`: a first rank adds a die); and a lesson that only PRACTISED (Partial) leaves
    him readier -- the Event `training.practised` is a good result `practice` counts, in the skill carried, for the learner, once its season has closed. GAME-STATE, lane in_season.
    FALSIFIER: `training.practised` left out of `practice`'s kinds -> the Partial learner's pool after the season closes equals his pool before."""
    seen_up = seen_partial = 0
    for n in range(200):
        w = P.tiny_world()
        w.tick = n % 7
        w.fixtures = w.fixtures.sweep("practice_step", 1)   # one good result per die (shipped 2), so ONE practised lesson is read in the pool
        w.persons["p_low"].capability = {"inquiry": 1}       # a lesson is taught (ED-FA-0158)
        pupil = w.persons["p_other"]
        before = faculty(w, pupil, "examine")
        d = SeasonDriver(w)
        (e,) = step(w, d, Act(id=f"tr_{n}", actor="p_low", verb="train", payload={"subject": "p_other", "kind": "inquiry"}))
        if e.degree in UPPER:
            seen_up += 1
            assert faculty(w, pupil, "examine") == before + 1, (n, before, faculty(w, pupil, "examine"))
        elif e.degree == "Partial":
            seen_partial += 1
            w.tick += 1                                   # the lesson's season has closed: `practice` reads the closed past
            assert faculty(w, pupil, "examine") > before, (n, before, faculty(w, pupil, "examine"))
    assert seen_up and seen_partial, (seen_up, seen_partial)


def test_a_liked_pupil_draws_the_lesson_and_a_fellow_officer_is_no_opponent(monkeypatch):
    """B22.13 close (C1): the row's authored `regard_sign: 1` -- a teacher's liking for his pupil RAISES the lesson's score (with the loader's default `-1`, which the
    prize `a task` with no counterparty selects, it lowered it), and the duty decline, which asks `regard_sign == -1`, no longer declines a lesson for a fellow officer
    at the shipped `betrayal_band`. GAME-STATE, lane in_season. FALSIFIER: the cell deleted -> the liked score is below the neutral one and the officer's lesson is declined."""
    from dataclasses import replace
    from ..data.verbs import VERB_TABLE
    from ..decision import choose as CH
    from ..decision import options as O
    from ..state.carriers import Candidate
    from .test_cr88_duty_of_office import B, _formed, _fx, _officer_and_head, _war_q
    w = P.tiny_world()
    p, fx, c = w.persons["p_low"], w.fixtures, Candidate("train", "p_other")
    def total():
        return CH.score_total(CH.score_terms(p, c, fx, CH.deliberation_memo(p, fx)))
    p.stance = []
    neutral = total()
    p.stance = [("p_other", 1, 5)]
    assert total() > neutral, (total(), neutral)
    w2, a = _officer_and_head("Valorsmark")
    a.capability = {"argue": 1}                           # ED-FA-0168: an officer with something to teach
    assert _formed(a, _war_q(B), _fx(band=2.0), "train", B), "a lesson for a fellow officer was declined as an act against him"
    monkeypatch.setattr(CH, "VERB_TABLE", {**VERB_TABLE, "train": replace(VERB_TABLE["train"], regard_sign=-1)})
    monkeypatch.setattr(O, "VERB_TABLE", CH.VERB_TABLE)
    assert total() < neutral, "control failed -- at the default sign the liking does not lower the lesson"
    assert not _formed(a, _war_q(B), _fx(band=2.0), "train", B), "control failed -- at the default sign the decline does not reach a lesson"


def test_the_teacher_believes_the_odds_his_lesson_is_dealt():
    """B22.13 close (C2): the teacher's own believed odds for a lesson (`sigma.odds_of` mode (b), what the chooser prices it by) read the pool the dealt roll reads --
    the skill the act carries, nobody opposite -- so at ranks 0 and 5 they equal the dealt record's odds (mode (a)), and the rank moves them. GAME-STATE, lane in_season.
    FALSIFIER: mode (b) reading `faculty(w, believer, 'train')` and the pupil as opposition -> one believed figure at both ranks, off the dealt one."""
    from ..seam.wrappers.sigma import odds_of
    got = {}
    for teacher_rank in (0, 5):
        w = P.tiny_world()
        if teacher_rank:
            w.persons["p_low"].capability = {KIND: teacher_rank}
        a = Act(id="tr_odds", actor="p_low", verb="train", payload={"subject": "p_other", "kind": KIND})
        got[teacher_rank] = odds_of(w, a, believer=w.persons["p_low"])
        assert got[teacher_rank] == odds_of(w, a), (teacher_rank, got[teacher_rank], odds_of(w, a))
    assert got[0] != got[5], got


# `argue` is the skill; `argue` the verb proceeds and is never pooled (`pool.governing_score`), and v19 ROLLS left no pooled verb that names it, so a pooled rank is read on `inquiry` (`examine`).
DEFAULT_POOL = int(P.tiny_world().fixtures.get("pool_default"))
