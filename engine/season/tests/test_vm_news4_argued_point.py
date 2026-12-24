"""v17 NEWS/4: a won argument leaves the hearer the position argued, as something the arguer told him; a held or lost one leaves nothing."""

from __future__ import annotations

from types import SimpleNamespace

from ..loop.witness import TOLD_KINDS, _told_items
from ..state.carriers import Proposition


def _world(mood, value):
    return SimpleNamespace(propositions={"m": Proposition("m", mood, "Hh", "condition:granary", value, 0)}, records={})


def _passed(kind, mood="HOLDS", value=8):
    act = SimpleNamespace(verb="argue", payload={"subject": "m", "to": "p_mid"})
    event = SimpleNamespace(kind=kind, degree="Success", id="e1")
    return [(s.subject, s.predicate, s.value) for s in _told_items(_world(mood, value), event, act, 1)]


def test_a_won_argument_passes_on_the_position_argued():
    assert "argument.won" in TOLD_KINDS
    assert _passed("argument.won") == [("Hh", "condition:granary", 8)]
    assert _passed("argument.won", value=2) != _passed("argument.won", value=8), "two positions, two claims"


def test_a_wish_argued_stays_a_wish():
    assert _passed("argument.won", mood="OUGHT") == [("Hh", "ought:condition:granary", 8)]


def test_a_held_a_lost_and_an_unmoving_argument_pass_nothing():
    for kind in ("argument.held", "argument.lost", "argument.moot"):
        assert _passed(kind) == [], kind
