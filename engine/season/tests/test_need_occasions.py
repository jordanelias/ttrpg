"""B11F1's need occasions: what a short cohort is told, asked of the real MATTER barrier, the real WITNESS deposit and the real chooser's formation.

This file holds B11F1.10's test and is where B11F1.08's and B11F1.11's belong when they land (a cohort's need, told and acted on).

B11F1.10 (v14 D-20 (3), c_famine BS-5, CHOOSER-034): the season's stock report reaches the cohorts of the sibling settlements in the same
territory, through the seat-purview deposit, so a short cohort holds a `stores:<kind>` claim about a stocked neighbour and `migrate` forms
toward it. The world is `scarce.governed` (a granary town, a hungry town, one territory; a far territory beside it) with three dwellings at
the granary, a fed cohort living at the granary and a cohort in a settlement of the far territory.
"""

from __future__ import annotations

from ..boot.realm import place_person
from ..data.fixtures import X1_FIXTURES
from ..decision.options import opening_set
from ..harness import scarce as S
from ..queries import world_q
from ..state.carriers import Rung, Site, Tenure, View
from .test_demand_delivery import _season

FED, FAR, FAR_TOWN = "p_fed", "p_far", "set_far"


def _world():
    """`governed` at the x1 arm, three dwellings at the granary, a fed cohort at the granary and a cohort at a stocked town of the far territory."""
    w = S.governed(fixtures=X1_FIXTURES, steward_holds=False)
    for i in range(3):
        w.sites[f"s_dw_{i}"] = Site(f"s_dw_{i}", S.GRANARY, world_q.DWELLING_KIND, condition=w.fixtures.get("condition_scale"))
    place_person(w, FED, "the fed cohort", S.GRANARY, weight=2)
    w.rungs[FAR_TOWN] = Rung(FAR_TOWN, "settlement", stores=dict(S.GRANARY_STOCK))
    w.add_tenure(Tenure(f"t_in_{FAR_TOWN}", FAR_TOWN, S.FAR_TERRITORY, "contain", 0))
    place_person(w, FAR, "the far cohort", FAR_TOWN, weight=2)
    return w


def _told(w, pid, rung):
    return [c for c in w.persons[pid].ledger if c.subject == rung and str(c.predicate).startswith("stores:")]


def _migrations(w, pid) -> set:
    """The `to` of every `migrate` the real formation offers `pid` over his own questions."""
    p = w.persons[pid]
    return {c.operands.get("to") for q in world_q.questions_for(w, p)
            for c in opening_set(p, View(p.id, [], 99, q), q, w.fixtures) if c.verb == "migrate"}


def test_a_short_cohort_is_told_a_sibling_settlements_stock():
    w = _world()
    assert world_q.demanded(w, S.HUNGRY), "the hungry town has no mouths; nothing below is observed"
    _season(w)
    assert w.rungs[S.HUNGRY].stores.get("grain", 0) == 0 and w.rungs[S.GRANARY].stores.get("grain", 0) > 0, "the premise: one town drained, one stocked"
    assert _told(w, S.POPULACE, S.GRANARY), "the short cohort holds no claim about the stocked sibling"
    assert S.GRANARY in world_q.settlements_named(w, w.persons[S.POPULACE])
    assert S.GRANARY in _migrations(w, S.POPULACE), "migrate forms toward the stocked sibling"
    # CONTROL: a cohort in another territory holds none, and is offered nothing to settle in
    assert _told(w, FAR, S.GRANARY) == [] and S.GRANARY not in _migrations(w, FAR)
    # THE INVERSION (CHOOSER-034): a fed cohort is not told the short town, so migrate into the famine is not offered to him
    assert _told(w, FED, S.HUNGRY) == [] and S.HUNGRY not in _migrations(w, FED)


def _held_died(w, pid, victim):
    return [c for c in w.persons[pid].ledger if c.subject == victim and c.predicate == "person.died"]


def test_a_cohort_death_is_held_by_its_settlements_governors():
    """B11F1.11 (v14 D-20 (4), c_famine BS-7): a cohort that dies of hunger at a settlement is known to the persons whose seat's purview contains it, through the seat channel."""
    w = _world()
    pop = w.persons[S.POPULACE]
    w.rungs[S.HUNGRY].stores, w.rungs[S.MARCH].stores = {}, {}      # planted: a ladder with nothing to draw, and a body one fall from 0, so the season's hunger pass takes it through `_die`
    pop.body = 1
    assert world_q.governors_of(w, S.HUNGRY) == [S.REEVE] and world_q.governors_of(w, S.FAR_TERRITORY) == [S.FAR_REEVE]
    _season(w)
    died = [e for e in w.log if e.kind == "person.died" and any(c.subject == S.POPULACE for c in e.changes)]
    assert len(died) == 1 and S.POPULACE not in w.persons, "the premise: the hungry cohort died this season"
    assert _held_died(w, S.REEVE, S.POPULACE), "the governor of the dead cohort's settlement holds no `person.died` claim"
    # CONTROL: the governor of a town where nobody died holds none
    assert _held_died(w, S.FAR_REEVE, S.POPULACE) == []
