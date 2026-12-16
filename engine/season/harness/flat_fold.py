"""The one place a test asks for the flat fold: `task_draw_arm: off`.

With the arm on (B07.05) a converted task verb draws a band, and a Failure or Partial lands nothing or a fraction. A test
whose question is the verb's FOLD (what it writes, what it refuses, that the write EXECUTES) and not the draw runs the world
with the arm off, so the answer does not depend on which band a seed rolls. A test whose question is the draw
(`test_task_draw.py`, the realm pins) must NOT use this: it states the arm itself. Name the helper at the site; the reason is here.
"""
from engine.season.data.fixtures import Fixtures

ARM = "task_draw_arm"


def flat_fold_fixtures(fixtures: Fixtures) -> Fixtures:
    """`fixtures` with the task draw off. Reads the fixture first, so a renamed or mistyped arm fails here instead of
    sweeping nothing, and asserts the result reads `off` (a sweep that no-ops would leave the tests asking the draw)."""
    fixtures.get(ARM)
    flat = fixtures.sweep(ARM, "off")
    assert flat.get(ARM) == "off", flat.get(ARM)
    return flat


def flat_fold(w):
    """The world `w`, its fixtures swept to the flat fold; returns `w` for `tiny_world`-style chaining."""
    w.fixtures = flat_fold_fixtures(w.fixtures)
    return w


def journeys_arrive(monkeypatch) -> None:
    """B22.08: `move` and `migrate` contest the prize `a task`, so their band is DRAWN whatever `task_draw_arm` reads. A test whose question is the journey's FOLD (what it writes, what it
    refuses, who witnesses it) and not the draw plants the band at `Success` for those two verbs alone (and, B22.13, for `train`, which contests `a task` too: the lesson takes) -- every other act in the world keeps its own draw. `monkeypatch` undoes it."""
    from ..data.rosters import JOURNEY_VERBS
    from ..data.verbs import VOCATION_SOURCED
    planted = frozenset(JOURNEY_VERBS) | frozenset(VOCATION_SOURCED)          # B22.13: and a lesson (`train`, a verb that carries a vocation) takes
    from ..loop import resolve as R
    real_contest, real_degree = R.contest, R.degree_of

    def contest(*args, **kw):
        r = real_contest(*args, **kw)
        if kw.get("verb") in planted and isinstance(r, dict):
            r = {**r, "_journey_arrives": True}
        return r

    def degree_of(r, *args, **kw):
        return "Success" if isinstance(r, dict) and r.get("_journey_arrives") else real_degree(r, *args, **kw)
    monkeypatch.setattr(R, "contest", contest)
    monkeypatch.setattr(R, "degree_of", degree_of)


class _Undoable:
    """The one method `journeys_arrive` asks of a monkeypatch (`setattr`), with the undo, for harness code that holds no pytest fixture."""

    def __init__(self):
        self.undo = []

    def setattr(self, target, name, value):
        self.undo.append((target, name, getattr(target, name)))
        setattr(target, name, value)

    def restore(self):
        for target, name, old in reversed(self.undo):
            setattr(target, name, old)


def journeys_arrive_here():
    """A context manager: `journeys_arrive` for the length of a `with`, for a scenario's premise (a journey it plays to set the world up, not to be drawn)."""
    from contextlib import contextmanager

    @contextmanager
    def _cm():
        patch = _Undoable()
        journeys_arrive(patch)
        try:
            yield
        finally:
            patch.restore()
    return _cm()
