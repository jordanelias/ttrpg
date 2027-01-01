"""v19 DIVIDED TOWNS: `world_q.creed_divide` on the built realm -- how a town splits between the faith's two creeds, read off its townspeople."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..queries import world_q


def test_a_town_divides_only_where_its_townspeople_stand_on_both_sides():
    w = build_realm(0)
    figures = {t: world_q.creed_divide(w, t) for t, x in w.rungs.items() if x.kind == world_q.HUNGER_KIND}
    # v19 PROVINCES: the ten divided entries of the map stand in five towns. Three split evenly (a guard crowd dilutes none); at S-026 the crowd of its place S-027, all of one creed, makes it two to one, and Halvardshelm is two to one by its people (ED-SE-0119).
    assert {t: f for t, f in figures.items() if f != 0.0} == {"set_s_009": 2.0, "set_s_028": pytest.approx(16 / 9), "set_s_031": 2.0, "set_s_033": 2.0, "set_s_026": pytest.approx(16 / 9)}
    town = "set_s_009"
    assert figures[town] == 2.0                                                                                    # divided before the creeds are moved, so each 0 below is the move's
    crowds = [p for p in w.persons.values() if p.is_cohort and p.heritage is not None and world_q.settlement_at(w, world_q.residence_of(w)[p.id]) == town]
    for p in crowds:
        p.conviction = {"solmund_orthodoxy": 4}                                                                    # all of one faith, the other creed not stored: not a stand against
    assert world_q.creed_divide(w, town) == 0.0
    for p in crowds:
        p.conviction = {"solmund_orthodoxy": 4, "einhir_restoration": 4}                                           # all of both: they agree, so no split
    assert world_q.creed_divide(w, town) == 0.0
    other = crowds[0]
    for p in crowds:
        p.conviction = {"solmund_orthodoxy": 4}
    other.conviction, other.weight = {"einhir_restoration": 4}, 3 * sum(p.weight for p in crowds[1:])              # weight counts, not heads: three to one
    assert world_q.creed_shares(w, town)["einhir_restoration"] == 0.75 and world_q.creed_divide(w, town) == 1.5
    named = next(p for p in w.persons.values() if not p.is_cohort and world_q.settlement_at(w, world_q.residence_of(w).get(p.id)) == town)
    named.conviction = {"einhir_restoration": 5}
    assert world_q.creed_divide(w, town) == 1.5                                                                    # a named person's private creed is not counted
