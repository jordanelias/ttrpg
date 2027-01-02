"""`boot.chooser` -- the game's composition of its chooser (`04` §A.2's `boot/` row).

`make_chooser` over a world's fixtures, the act-id mint, and the per-candidate draw. It imports
nothing from `harness/`; `harness/probes.py` imports it for the instruments that play a season on
the shipped policy. It also holds the seat's hook on that chooser (`dispatching_chooser`, `seat_space`,
`take_reversed`), which `harness/play_surface.py` re-exports and `harness/corpus_run.py` and
`harness/storybar.py` import from here: they may not import `play_surface`, which reaches the runner's
cycle (`scenarios`, `aperture`).
"""

from __future__ import annotations

from typing import Any, Callable, Mapping, Optional, Sequence

from ..decision import answer_request, make_chooser, refused_for_birth
from ..decision.sheet import development_space
from ..loop.driver import resolvable_verbs
from ..state.ids import H, draw_factory

# `(p, v, s, ask_budget) -> list[Act | Scene]` — DELIBERATE's call, the delegate's shape.
Chooser = Callable[..., list]
# `(p, v, s, ask_budget, auto) -> list[Act | Scene]` — the same four arguments, plus the delegate.
Callback = Callable[..., list]


def chooser(w, only=None, verbs=None, draw_seed=None, watch=None):
    """§F2's default policy, built the way the barrier builds it -- the composition of
    `make_chooser` over a world (act-id mint, `verbs`, the per-candidate draw) that every instrument
    which plays a season on the shipped policy calls: `populated`, `soak` and `storybar` through
    here. `interactions` alone still composes it by hand, because its `run` reads `mint` again below
    the composition (`mint(p.id, ...)`, to match the chooser's acts to its table), so it needs the
    part and not only the chooser. `watch` is `make_chooser`'s observer hook (B09.13), passed through
    untouched: `None` is the chooser as it was. `only`
    narrows to one person so a probe can watch a single decision; `verbs` narrows the option set to
    the ones under test; `draw_seed`, when given, replaces `w.world_seed` as the seed of the
    CHOOSER'S `draw_factory` and of nothing else (the act-id mint keeps `w.world_seed`) -- the
    `--draw-seeds` arm's seam (`storybar.draw_seed_arm`).

    ⚠ IT DOES NOT TAKE A ROSTER, and it cannot: `opening_set` computes from the verb table now.
    A probe that wants a verb in the set must put the verb in `verb_table.yaml`."""
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    draw = draw_factory(w.world_seed if draw_seed is None else draw_seed, lambda: w.tick)
    inner = make_chooser(w.fixtures, mint, verbs=verbs, draw=draw, watch=watch)
    def choose(p, v, s, ask_budget):
        return inner(p, v, s, ask_budget) if (only is None or p.id == only) else []
    choose.answer = lambda p, v, act: answer_request(p, v, act, w.fixtures, draw)
    choose.for_birth = lambda p, act: refused_for_birth(p, act, w.fixtures, draw)
    return choose


def dispatching_chooser(auto: Chooser, overrides: Mapping[str, Callback]) -> Chooser:
    """A `choose(p, v, s, ask_budget)` for `SeasonDriver.season`: person ids in `overrides` go to
    their callback as `callback(p, v, s, ask_budget, auto)`; every other person goes to `auto`.

    `overrides` is read at each call, not copied, so a client may add or remove a person between
    seasons. With an empty mapping the returned chooser is `auto` behind one dictionary lookup."""
    def choose(p: Any, v: Any, s: Any, ask_budget: Callable[[], int]) -> list:
        cb = overrides.get(p.id)
        if cb is None:
            return auto(p, v, s, ask_budget)
        return cb(p, v, s, ask_budget, auto)

    def answer(p: Any, v: Any, act: Any) -> str:
        """v17 M.D3: the second entry: what `p` says to whoever comes to them to do `act` (`data/days.py`: `YES`, `NO`, `LATER`). The callback's own `answer(p, v, act)` where it has one; `None` from it leaves it to the computed one."""
        own = getattr(overrides.get(p.id), "answer", None)
        return (None if own is None else own(p, v, act)) or auto.answer(p, v, act)
    def reply(p: Any, asked: Any, options: tuple) -> Any:
        """FIELDWORK: what a played `p` says to the question `asked` puts to them, one of `options`; `None`, as for anyone else, leaves it to the computed choice."""
        own = getattr(overrides.get(p.id), "reply", None)
        return None if own is None else own(p, asked, options)
    choose.reply = reply
    choose.for_birth = lambda p, act: getattr(overrides.get(p.id), "answer", None) is None and hasattr(auto, "for_birth") and auto.for_birth(p, act)      # ED-FA-0176: why somebody played said no is theirs
    choose.follow = lambda pid: getattr(overrides.get(pid), "follow", None)          # FIELDWORK: what a played person asks next, on what they were just told (`loop/resolve.py::_follow_ups`); nobody else is asked
    if hasattr(auto, "answer"):         # a hand-built `auto` may have none: DELIBERATE then asks the computed one
        choose.answer = answer
    return choose


def seat_space(w: Any, pick: Callable[[Any], Sequence[int]], verbs: Optional[frozenset] = None) -> Callable:
    """`development_space` over `w` with `boot/chooser.py::chooser`'s own mint and draw, so a seat on `take_ranked` decides as the automated chooser
    does (same scenes, same hash). The one place a seat's space is built (`play_surface.surface_trace`, `storybar.seat_impact`, `corpus_run`)."""
    mint = lambda who, verb, subj: H(w.world_seed, w.tick, who, f"act:{verb}:{subj}")
    return development_space(w.fixtures, mint, pick, verbs=resolvable_verbs() if verbs is None else verbs,
                             draw=draw_factory(w.world_seed, lambda: w.tick))


def take_reversed(sheet: Any) -> list:
    """The second pick policy: the shipped ranking taken from its last row first. A whole policy, not a perturbation of one row, so the seat's season is
    another player's season; it reads the sheet only (no entity, no outcome is named) [ASSUMPTION; medium; revert: any other pick over the sheet]."""
    return list(reversed(range(len(sheet.candidates))))
