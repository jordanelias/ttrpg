"""B51.12 (R-23 part 3): THE REACH ROW BEHIND `strife_reach` -- a strife opener is known in the settlement where it happened.

`rosters.yaml: witness_channels.event_reach.from_strife` gives the kinds of `strife_kinds.opens` the reach `settlement`, read by
`epistemic._reach_of` only while `Fixtures strife_reach` is on, and only for a kind `from_unrest` and the strata do not already carry (so
`person_q.stability`'s roster and every other kind's reach are untouched). Hand-built, one planted Event per kind, asked of the real
`reach` channel predicate (`CHANNEL_PREDICATES["reach"]`).

  1. With the switch on a refusal (`compliance.withheld`), a damaged site and an arrest (`arrest.made`, B51.21: no row of its own) are known to
     every resident of the settlement they happened in and to nobody in another settlement; with it off, to nobody.
  2. The switch moves only what the row adds: a kind `from_unrest` already carries (`field.won`) reaches the same persons either way.
"""
import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import STRIFE_KINDS
from .. import epistemic as EP
from ..epistemic import CHANNEL_PREDICATES
from ..harness import probes as P
from ..state.carriers import Event, Person, Rung, Tenure
from ..state.ids import ROOT


def _world(on):
    """`tiny_world` (R > D > S > Hh; `p_high` at S, `p_low`, `p_mid`, `p_other` at Hh) plus a second settlement `S2` under D with `p_far`."""
    w = P.tiny_world(DEFAULT_FIXTURES.sweep("strife_reach", on))
    w.rungs["S2"] = Rung("S2", "settlement")
    w.add_tenure(Tenure("t_s2_in", "S2", "D", "contain", since=0))
    w.persons["p_far"] = Person("p_far", "a farmer elsewhere")
    w.rungs["p_far"] = Rung("p_far", "person")
    w.add_tenure(Tenure("t_far_in", "p_far", "S2", "contain", since=0))
    return w


def _known(w, kind):
    e = Event(id="e_" + kind, kind=kind, changes=[P.about(w, "p_high")], causes=[ROOT], emitted_at=1)
    return {pid for pid in w.persons if CHANNEL_PREDICATES["reach"](w, e, pid)}


def test_a_strife_opener_is_known_in_its_town_with_the_switch_on():
    """The residents of S (and the hearth in it) hold a refusal, a damaged site and an arrest; a person in S2 and the King at the realm do not.
    Off, nobody does. `arrest.made` carries by `strife_kinds.opens` alone."""
    checked = 0
    for kind in ("compliance.withheld", "site.damaged", "arrest.made"):
        assert kind in STRIFE_KINDS["opens"] and kind not in EP.EVENT_REACH, kind    # not carried before the row: the control
        assert _known(_world(False), kind) == set(), kind
        on = _known(_world(True), kind)
        assert {"p_high", "p_low", "p_mid", "p_other"} <= on, (kind, on)
        assert not on & {"p_far", "p_king"}, (kind, on)
        checked += 1
    assert checked == 3


def test_the_switch_moves_only_the_kinds_the_row_adds():
    """`field.won` is a dominance kind `from_unrest` already carries at `settlement`: the same persons hear it with the switch on or off."""
    assert "field.won" in STRIFE_KINDS["opens"] and EP.EVENT_REACH.get("field.won") == "settlement"
    on, off = _known(_world(True), "field.won"), _known(_world(False), "field.won")
    assert on == off and {"p_high", "p_low"} <= on, (on, off)
    assert "field.won" not in EP.STRIFE_REACH and "compliance.withheld" in EP.STRIFE_REACH
