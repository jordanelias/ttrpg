"""THE ONE SHARED SETUP FOR THE MARCH TESTS WRITTEN BEFORE THE WALLS (workplan v19 TOWN WALLS). Those files observe what a march does (the road, the ration, the fold of a field, what a winner may take),
never who holds a town's walls or who may march. `before_the_walls` sets four rules aside for them: a host of people of name alone may march, the defence of a field is whoever of the
holder's house is mustered there (no town's people, no guard), no cohort stands beside an army that is there, and no visit is judged tolerated before the field. The licence of occupation still counts a town's people. The rules
themselves are read by `test_town_walls.py`, which never uses this.

    from ._before_walls import before_the_walls  # noqa: F401
    pytestmark = pytest.mark.usefixtures("before_the_walls")
"""
from __future__ import annotations

import pytest

from ..loop import sides
from ..queries import world_q
from ..seam.wrappers import mass_battle


@pytest.fixture
def before_the_walls(monkeypatch):
    for module in (sides, world_q):
        monkeypatch.setattr(module, "may_march", lambda w, faction, host: bool(host))
    monkeypatch.setattr(mass_battle, "_defence", lambda w, claimants, via, rung, subject: world_q.mustered(w, rung, subject) if subject is not None else [])
    order_of_battle = mass_battle._order_of_battle
    monkeypatch.setattr(mass_battle, "_order_of_battle", lambda w, faction, side, actor=None, via=None, beside=(): order_of_battle(w, faction, side, actor, via))
    monkeypatch.setattr(mass_battle, "_tolerated", lambda w, act, rung, subject: False)
