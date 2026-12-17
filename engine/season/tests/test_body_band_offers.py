"""v16 B51.10 (R-12, R-27): AT THE LOWEST BODY BAND A PERSON IS NOT OFFERED A CONTEST HE WOULD START, behind `Fixtures body_band_offers`. Lane: the season loop
(`decision/options.py::opening_set` on the hungry town `harness/scarce.py::governed` builds, its populace made a named person who forms `interview`, `train` and `utter`,
the rows contested against their subject).

With the switch on, a person whose own `body` is strictly under `band_floors.body.withdrawal_only` forms no row `VerbRow.contested_against_subject` holds for; every other row he
formed, he still forms, and above the floor he forms what he forms with the switch off (the control and the revert).
"""
from __future__ import annotations

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.verbs import VERB_TABLE
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import scarce as S
from ..queries import world_q
from .test_cohort_moves import _town

_ON, _OFF = DEFAULT_FIXTURES.sweep("body_band_offers", True), DEFAULT_FIXTURES.sweep("body_band_offers", False)
_BODIES = (1000, 800, 500, 101, 100, 50, 1)     # the seven levels: the three upper floors' neighbourhood, one above the lowest floor, at it (still offered: a body at the floor is in the band), and two under it


def _offered(w, body) -> set:
    """`(verb, subject)` of every candidate the populace forms over every question `questions_for` hands him, his body set to `body`."""
    p = w.persons[S.POPULACE]
    p.weight, p.body = 1, body
    return {(c.verb, c.subject) for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures)}


def test_the_lowest_body_band_offers_no_contest_he_would_start():
    floor = DEFAULT_FIXTURES.get("band_floors")["body"]["withdrawal_only"]
    on, off = _town(_ON), _town(_OFF)
    checked = 0
    for body in _BODIES:
        before, after = _offered(off, body), _offered(on, body)
        contests = {pair for pair in before if VERB_TABLE[pair[0]].contested_against_subject()}
        assert contests and before - contests, f"control failed -- at body {body} he forms no contest, or nothing besides one"
        assert after == (before - contests if body < floor else before), (body, sorted(after ^ before))
        checked += 1
    assert checked >= 7
