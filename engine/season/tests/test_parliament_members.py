"""v17 PAR-1 (I01): WHO SITS IN THE ONE PARLIAMENT (`ED-IN-0353`), read off the seats by `world_q.members_of`.

The rule is `rosters.yaml: office_bodies.members`: the live holder of a seat whose own rung is at or above `seat_rung_at_least`. The
deed-of-service half of `ED-IN-0353`'s assumption is not built: nothing in the tree records a deed of service.
"""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.rosters import FOREIGN_FACTION_IDS, RUNG_KINDS, faction_prop_id
from ..queries import world_q
from ..gaps import Unspecified
from ._gov_fixtures import seat, vacate

BODY = "Court Parliament"
HIGH = frozenset(RUNG_KINDS[RUNG_KINDS.index("territory"):])


def _seats_held(w, pid):
    return [w.offices[t.object] for t in w.tenures
            if t.kind == "hold" and t.live and t.subject == pid and t.object in w.offices]


def test_the_realm_roll_is_the_live_holders_of_the_high_seats():
    """At world build the roll is not empty, names no person without a seat of territory rank or above, and leaves no holder of one out but a foreign power's official."""
    w = build_realm(0)
    roll = world_q.members_of(w, BODY)
    assert roll, "nobody sits"
    assert list(roll) == sorted(set(roll))
    for pid in roll:
        assert any(o.rung is not None and w.rungs[o.rung].kind in HIGH for o in _seats_held(w, pid)), pid
    out = [pid for pid in w.persons if _seats_held(w, pid) and pid not in roll]
    assert out, "every seat-holder sits, so neither bound is observed"
    for pid in out:
        assert all(o.rung is None or w.rungs[o.rung].kind not in HIGH or faction_prop_id(o.faction) in FOREIGN_FACTION_IDS
                   for o in _seats_held(w, pid)), pid
    foreign = {pid for pid in w.persons if any(faction_prop_id(o.faction) in FOREIGN_FACTION_IDS for o in _seats_held(w, pid) if o.faction)}
    assert foreign and not foreign & set(roll), "a foreign power's official sits in Valoria's Parliament"


def test_the_roll_follows_the_tenure():
    """Membership is derived, not stored: a seat taken up joins the roll, a seat vacated leaves it, a settlement seat never joins."""
    w = build_realm(0)
    before = world_q.members_of(w, BODY)
    seated = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices}
    outsider = next(p for p in sorted(w.persons) if p not in seated)
    territory = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "territory")
    settlement = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement")
    seat(w, "off_low", "Reeve", settlement, ["issue"], outsider, faction="Valorsmark")
    seat(w, "off_nowhere", "Envoy", None, ["issue"], outsider, faction="Valorsmark")   # a seat on no rung sits nowhere
    assert world_q.members_of(w, BODY) == before
    seat(w, "off_high", "Warden", territory, ["issue"], outsider, faction="Valorsmark")
    assert outsider in world_q.members_of(w, BODY)
    vacate(w, "off_high")
    assert world_q.members_of(w, BODY) == before


def test_a_body_with_no_membership_rule_is_refused():
    """An empty roll for an unnamed body would read as *nobody sits*; it refuses instead."""
    with pytest.raises(Unspecified):
        world_q.members_of(build_realm(0), "Ministries")
