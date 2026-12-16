"""R08.in/1 (S-R08.02, S-R08.03, B51.17) -- WHAT A PERSON IS OFFERED, as occasion rows (`rosters.yaml: occasion_answers`).

Two behaviours the slate repair rests on, each read off the game and not off the roster:
  * `oblige` forms only on a seat of a faction he belongs to (the occasion `faction_seat`, `world_q.faction_seats`), not on every seat his ledger names (H-493);
  * a ruler told of a stocked larder in his purview carries the `larder` occasion, and his `requisition` on it answers it (B51.17).
"""
from __future__ import annotations

from ..decision import assemble as _assemble
from ..decision import options as _options
from ..decision.choose import occasion_of
from ..harness import scarce as S
from ..queries import world_q
from .test_larder_reach import _reeve_world, _tell


def _formed(w, p, verb):
    return {c.subject for q in world_q.questions_for(w, p) for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures) if c.verb == verb}


def test_oblige_forms_only_on_a_seat_of_a_faction_he_is_in():
    from ..boot.realm import build_realm
    w = build_realm(0, None)
    checked = narrowed = 0
    for p in w.persons.values():
        told = set(world_q.seats_named(w, p, world_q.ledger_names(p.ledger)))
        own = set(world_q.faction_seats(w, p, tuple(sorted(told))))
        formed = _formed(w, p, "oblige")
        assert formed <= own, f"{p.id}: oblige formed on {sorted(formed - own)}, seats of no faction of his"
        checked += bool(formed)
        narrowed += bool(told - own)
    assert checked >= 10, f"only {checked} persons formed an oblige: the narrowing left the verb dead, or the observer reads nothing"
    assert narrowed >= 40, "the control: most persons were told of seats outside their faction, so the narrowing is what removed them"


def test_a_ruler_told_of_a_stocked_larder_carries_the_larder_occasion_on_requisition():
    w = _reeve_world()
    p = w.persons[S.REEVE]
    _tell(w, S.GRANARY, 60)
    checked = 0
    for q in world_q.questions_for(w, p, since=(w.tick, 0)):
        if (S.GRANARY, "larder") not in q.occasions:
            continue
        for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures):
            if c.verb == "requisition" and c.subject == S.GRANARY:
                hit = occasion_of(p, c, q, w.fixtures)
                assert hit is not None and hit[1] == "larder"
                checked += 1
    assert checked >= 1, "no requisition on the told larder carried the `larder` occasion"
    unknown = _reeve_world()
    assert not any((S.GRANARY, "larder") in q.occasions for q in world_q.questions_for(unknown, unknown.persons[S.REEVE], since=(unknown.tick, 0))), "control: a larder he was not told of carries no occasion"
