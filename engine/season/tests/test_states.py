"""The Chronicle's list of states and its dated readings (`states.yaml`, `queries/states_q.py`; `proposals/2027-01-01-chronicle.md` sections 2 and 6)."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data import states
from ..decision.options import standing_of
from ..gaps import Unspecified
from ..harness import populated
from ..loop import driver
from ..queries import states_q, world_q
from ..state.world import decode, encode


def _played(seasons=2):
    w = build_realm(0, 15)
    populated.run(seasons, 0, w=w)
    return w


def test_a_year_is_read_once_before_it_and_once_a_season_and_changes_nothing(monkeypatch):
    """The same world run twice reads the same, and the world with no reading kept is the same world."""
    w, again = _played(), _played()
    assert [r["season"] for r in w.readings] == [-1, 0, 1] and w.readings == again.readings
    first, last = w.readings[0], w.readings[-1]
    assert set(last["figures"]) == set(states.FIGURES)
    assert {o for o, held in first["figures"]["post"].items() if held} and all(w.persons[held[0]].name == held[1] for held in last["figures"]["post"].values() if held and held[0] in w.persons)
    monkeypatch.setattr(driver, "season_reading", lambda w: {"figures": {}})
    assert _played().content_hash() == w.content_hash()
    back = decode(encode(w), w.fixtures).world
    assert back.readings == w.readings and back.content_hash() == w.content_hash()


def test_what_is_kept_is_what_was_so_when_it_was_kept():
    w = _played(1)
    kept = w.readings[-1]
    somebody = next(p for _i, p in sorted(w.persons.items()) if not p.is_cohort)
    before = kept["figures"]["health"].get(somebody.id)
    somebody.body = 90
    assert kept["figures"]["health"].get(somebody.id) == before and states_q.season_reading(w)["figures"]["health"][somebody.id] == 90


def test_a_reading_says_what_the_game_tests():
    """Salt does not stand for grain, and somebody nobody has spoken of has no gap to read."""
    w = build_realm(0, 15)
    town = sorted(states_q.READERS["food_on_hand"](w))[0]
    for rid in world_q._subtree(w, town):
        if rid in w.rungs and w.rungs[rid].stores:
            w.rungs[rid].stores = {"salt": 10**6}
    w.discard_caches()
    assert states_q.READERS["food_on_hand"](w)[town] == 0 and world_q.hunger(w, town)[1] > states.state_line("food_on_hand", "failed_harvest")
    unheard = next(p for _i, p in sorted(w.persons.items()) if not p.is_cohort)
    unheard.ledger.clear()
    assert standing_of(unheard, w.fixtures, w.tick) == w.fixtures.get("condition_scale") and unheard.id not in states_q.READERS["standing"](w)


def test_a_figure_the_list_cannot_place_is_refused():
    with pytest.raises(Unspecified):
        states.read_figures("figures:\n  mood: {level: weather, measures: x, lines: {}, side: up, feeds: '', then: ''}\n")
