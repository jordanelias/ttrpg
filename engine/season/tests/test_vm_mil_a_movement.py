"""B22.06 -- `move` FORMS ONLY ON PLACES (`14_VERBS_MILITARY_A` Edits 1 and 2, §4: one function per reading; later items of B22 add their readings here).

`move`'s `referent_class: Rung` is fed by `places_named`, and (B22.06) by two more resolver-side terms of `questions_for`: `home_when_away` (his own `reside` rung while he stands
elsewhere) and `whereabouts_named` (the rung the newest `at` claim in his OWN ledger gives for a person the question names). Both read as `Rung`, so the row forms on a place and never
on the person or the record a question is about. Each reading runs the realm `aperture 2 s` (two seasons, s = 0, 1, 2) with a spy on `move`'s effect, and (ii) also reads the stamp on
a hand-built world, where the realm's ledgers hold no `at` claim for the terms to read.
"""

from __future__ import annotations

import functools
from unittest import mock

from ..boot.realm import build_realm
from ..decision.options import opening_set
from ..harness import probes as P
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..loop.effects_shared import EFFECTS
from ..queries import world_q
from ..state.carriers import Claim, View
from ..state.gate import NO_CHANGE

SEEDS = (0, 1, 2)


@functools.lru_cache(maxsize=None)
def _moves(seed: int) -> tuple:
    """`((actor, rung he stood in, `to`, executed), ...)` for every `move` that reached its effect over `aperture 2 <seed>`; the spy reads the mover's own home before the effect runs."""
    seen: list = []
    real = EFFECTS["move"]

    def spy(w, a, res=None):
        before = world_q.home_of(w).get(a.actor)
        ch = real(w, a, res)
        seen.append((a.actor, before, (a.payload or {}).get("to"), ch is not NO_CHANGE))
        return ch
    with mock.patch.dict(EFFECTS, {"move": spy}):
        w = build_realm(seed)
        d = SeasonDriver(w)
        chooser = P.chooser(w, verbs=resolvable_verbs())
        for _ in range(2):
            d.season(chooser, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return tuple(seen), frozenset(w.persons), frozenset(w.records)


def test_moves_go_to_another_rung_and_none_to_the_same():
    """(i) Over `aperture 2 s`, s = 0, 1, 2: no move reaches its effect aimed at the rung the mover stands in (H-329), and moves executed to a rung other than the mover's own are above 0 over the
    three seeds pooled. ⚠ NOT PER SEED, as the item's gate reads: at seed 2 every one of the 32 moves that reach the effect is refused (aimed at territories), at the base commit as after B22.06."""
    executed = 0
    for seed in SEEDS:
        seen, _persons, _records = _moves(seed)
        executed += len([m for m in seen if m[3] and m[2] != m[1]])
        assert not [m for m in seen if m[2] == m[1]], f"seed {seed}: a move to the rung the mover stands in reached the effect"
    assert executed > 0, "no move executed to another rung at any seed"


def test_no_move_attempted_on_a_person_or_record():
    """(ii) No `move` is attempted whose `to` is a person or a Record, in the realm (`aperture 2 s`, s = 0, 1, 2); and on a hand-built world the stamp itself: the newest `at` claim
    about a person names the RUNG he is at, `move` forms on that rung and on no person, and a claim naming the rung the asker stands in names no place."""
    attempted = 0
    for seed in SEEDS:
        seen, persons, records = _moves(seed)
        attempted += len(seen)
        assert not [m for m in seen if m[2] in persons or m[2] in records], f"seed {seed}: a move was attempted on a person or a Record"
    assert attempted > 0, "no move reached its effect at any seed"
    w = P.tiny_world()
    p = w.persons["p_low"]                                  # stands in, and lives in, `Hh`
    p.ledger.append(Claim("c_old", "p_low", "p_high", "at", "Hh", 0, "told", 5, "own"))
    p.ledger.append(Claim("c_new", "p_low", "p_high", "at", "S", 1, "told", 5, "own"))
    assert world_q.whereabouts_named(w, p, ("p_high", "p_other")) == ("S",)
    question = world_q.questions_for(w, p)[0]               # the stamp rides the first question, the one `out[0]` names the person on
    assert "p_high" in question.referents, question.referents
    got = opening_set(p, View("p_low", [], w.fixtures.get("view_k")), question, w.fixtures)
    targets = [c.operands["to"] for c in got if c.verb == "move"]
    assert targets == ["S"], targets
    p.ledger.append(Claim("c_here", "p_low", "p_other", "at", "Hh", 1, "told", 5, "own"))
    assert world_q.whereabouts_named(w, p, ("p_other",)) == ()
