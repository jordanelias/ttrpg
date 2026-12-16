"""B22.13 -- `train` IS A LESSON THAT MAY OR MAY NOT TAKE (`14_VERBS_MILITARY_B` Edits 1-4, §4: one function per reading).

`train` contests the prize `a task`: the teacher's pool is rolled on the skill the act carries (`payload["kind"]`, `rosters.yaml: vocation_sourced`), and the band writes: the two upper bands raise
the pupil one rank (`capability.raised`), Partial emits `training.practised` (a good result `world_q.practice` credits the LEARNER in the skill carried), Failure emits `training.fruitless`.
(i) reads the realm over two seasons s = 0, 1, 2; (ii) to (iv) read hand-built worlds (`P.tiny_world`: `p_low` and `p_other` stand together in `Hh`).
"""

from __future__ import annotations

import functools

from ..boot.realm import build_realm
from ..harness import probes as P
from ..harness.aperture import _exists_zero_on
from ..harness.scenarios import step
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..seam.wrappers.pool import faculty
from ..state.carriers import Act

SEEDS = (0, 1, 2)
KIND = "argue"
BANDS = ("Overwhelming", "Success", "Partial", "Failure")
UPPER = ("Overwhelming", "Success")


@functools.lru_cache(maxsize=None)
def _realm(seed: int) -> tuple:
    """`(capability.raised Events, train refusals on `exists:Person`, train refusals)` over two seasons of the realm at `seed`."""
    w = build_realm(seed)
    d = SeasonDriver(w)
    chooser = P.chooser(w, verbs=resolvable_verbs())
    for _ in range(2):
        d.season(chooser, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    raised = [e for e in w.log if e.kind == "capability.raised"]
    refused = [e for e in w.log if e.kind == "train.refused"]
    on_existence = [e for e in refused if (a := d.act_of.get(e.id)) is not None and _exists_zero_on(e, (a.payload or {}).get("subject")) == "Person"]
    return len(raised), len(on_existence), len(refused)


def test_capability_raised_is_emitted_and_no_train_refused_on_existence():
    """(i) Over `aperture 2 s`, s = 0, 1, 2: `capability.raised` is emitted at one seed at least, and `train` is refused on `exists:Person` at none (the class `Person` forms it only on a person).
    GAME-STATE, lane in_season."""
    got = [_realm(s) for s in SEEDS]
    assert sum(r for r, _x, _f in got) > 0, f"capability.raised never emitted: {got}"
    assert [x for _r, x, _f in got] == [0, 0, 0], f"train refused on exists:Person (raised, on_existence, refused) per seed: {got}"


def _lesson(n: int, teacher_rank: int = 0, pupil: str = "p_other", kind: str = KIND, held=None):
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
        seen.setdefault(e.degree, []).append((e.kind, cap.get(KIND), faculty(w, w.persons["p_other"], KIND_VERB)))
    assert set(seen) == set(BANDS), {b: len(v) for b, v in seen.items()}
    pool_default = DEFAULT_POOL
    for band in UPPER:
        assert {(k, c) for k, c, _p in seen[band]} == {("capability.raised", 1)}, (band, seen[band][:3])
        assert all(p >= pool_default for _k, _c, p in seen[band]), band
    assert {(k, c) for k, c, _p in seen["Partial"]} == {("training.practised", None)}, seen["Partial"][:3]
    assert {(k, c) for k, c, _p in seen["Failure"]} == {("training.fruitless", None)}, seen["Failure"][:3]


def test_a_better_teacher_raises_more_often():
    """(iii) A teacher at rank 5 against one at none, n = 200 each, the same act ids (the same-run control): the share of lessons that land in the two upper bands is larger for the rank-5 teacher,
    by more than the sampling error of the difference (3 standard errors). GAME-STATE, lane in_season. FALSIFIER: the pool read at `faculty(w, actor, 'train')` (the verb's own, no skill) -> no difference."""
    n = 200
    share = {}
    for rank in (0, 5):
        up = sum(1 for i in range(n) if _lesson(i, teacher_rank=rank)[1].degree in UPPER)
        share[rank] = up / n
    se = (share[0] * (1 - share[0]) / n + share[5] * (1 - share[5]) / n) ** 0.5
    assert share[5] - share[0] > 3 * se, (share, se)


def test_a_new_rank_widens_the_next_pool():
    """(iv) A learner who gained a rank in `argue` from a lesson rolls a pool one larger in his next `argue` (`pool.faculty`: a first rank adds a die); and a lesson that only PRACTISED (Partial) leaves
    him readier -- the Event `training.practised` is a good result `practice` counts, in the skill carried, for the learner, once its season has closed. GAME-STATE, lane in_season.
    FALSIFIER: `training.practised` left out of `practice`'s kinds -> the Partial learner's pool after the season closes equals his pool before."""
    seen_up = seen_partial = 0
    for n in range(200):
        w = P.tiny_world()
        w.tick = n % 7
        w.fixtures = w.fixtures.sweep("practice_step", 1)   # one good result per die (shipped 2), so ONE practised lesson is read in the pool
        pupil = w.persons["p_other"]
        before = faculty(w, pupil, KIND_VERB)
        d = SeasonDriver(w)
        (e,) = step(w, d, Act(id=f"tr_{n}", actor="p_low", verb="train", payload={"subject": "p_other", "kind": KIND}))
        if e.degree in UPPER:
            seen_up += 1
            assert faculty(w, pupil, KIND_VERB) == before + 1, (n, before, faculty(w, pupil, KIND_VERB))
        elif e.degree == "Partial":
            seen_partial += 1
            w.tick += 1                                   # the lesson's season has closed: `practice` reads the closed past
            assert faculty(w, pupil, KIND_VERB) > before, (n, before, faculty(w, pupil, KIND_VERB))
    assert seen_up and seen_partial, (seen_up, seen_partial)


# `argue` is the skill; `argue` the verb proceeds and is never pooled (`pool.governing_score`), so the pool a pupil would roll in his next argument is read through `construe`, the verb whose `capability` is `argue` and which is pooled.
KIND_VERB = "construe"
DEFAULT_POOL = int(P.tiny_world().fixtures.get("pool_default"))
