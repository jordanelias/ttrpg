"""B11F1's need occasions: what a short cohort is told, asked of the real MATTER barrier, the real WITNESS deposit and the real chooser's formation.

This file holds B11F1.10's, B11F1.11's and B11F1.08's tests (a cohort's need, told and acted on).

B11F1.10 (v14 D-20 (3), c_famine BS-5, CHOOSER-034): the season's stock report reaches the cohorts of the sibling settlements in the same
territory, through the seat-purview deposit, so a short cohort holds a `stores:<kind>` claim about a stocked neighbour and `migrate` forms
toward it. The world is `scarce.governed` (a granary town, a hungry town, one territory; a far territory beside it) with three dwellings at
the granary, a fed cohort living at the granary and a cohort in a settlement of the far territory.
"""

from __future__ import annotations

from ..boot.realm import place_person
from ..data.fixtures import X1_FIXTURES
from ..decision.choose import occasion_of
from ..decision.options import _derive_operand, opening_set
from ..harness import scarce as S
from ..queries import world_q
from ..state.carriers import Claim, Question, Rung, Site, Tenure, View
from .test_demand_delivery import _season

FED, FAR, FAR_TOWN = "p_fed", "p_far", "set_far"


# S-R04.c6.03: `governed` takes the fixtures it is handed; the shortfall these tests read is the one the old walk leaves (`larder_walk` `first`), so the arm is swept here
X1_FIRST = X1_FIXTURES.sweep("larder_walk", "first")


def _world():
    """`governed` at the x1 arm, three dwellings at the granary, a fed cohort at the granary and a cohort at a stocked town of the far territory."""
    w = S.governed(fixtures=X1_FIRST, steward_holds=False)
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
    assert S.GRANARY not in _migrations(w, S.POPULACE), "the sibling's stock reaches them for the next meal: nobody leaves (ED-SE-0131)"
    for r in w.rungs.values():          # and once everything that reaches them is eaten, they may
        r.stores = {}
    w.discard_caches()
    assert S.GRANARY in _migrations(w, S.POPULACE), "migrate forms toward the sibling they were told is stocked"
    # CONTROL: a cohort in another territory holds none, and is offered nothing to settle in
    assert _told(w, FAR, S.GRANARY) == [] and S.GRANARY not in _migrations(w, FAR)
    # THE INVERSION (CHOOSER-034): a fed cohort is not told the short town, so migrate into the famine is not offered to him
    assert _told(w, FED, S.HUNGRY) == [] and S.HUNGRY not in _migrations(w, FED)


def _held_died(w, pid, victim):
    return [c for c in w.persons[pid].ledger if c.subject == victim and c.predicate == "person.died"]


def test_a_cohort_death_is_held_by_its_settlements_governors():
    """B11F1.11 (v14 D-20 (4), c_famine BS-7): a cohort that dies of hunger at a settlement is known to the persons whose seat's purview contains it, through the seat channel."""
    w = _world()
    w.fixtures = w.fixtures.sweep("famine_loss", 0)      # ED-SE-0098: the arm at which a crowd dies whole at body 0; the news of the death is the subject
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


# ======================================================================================
# a town's hunger prompts nobody to feed it (ED-SE-0097; it was B11F1.08's `needy` occasion, retired)
# ======================================================================================

def _candidates(w, pid, verb):
    """`(candidate, question)` for every `verb` candidate the real formation offers `pid`, over his own questions."""
    p = w.persons[pid]
    return [(c, q) for q in world_q.questions_for(w, p) for c in opening_set(p, View(p.id, [], 99, q), q, w.fixtures) if c.verb == verb]


def test_a_lord_may_send_relief_and_nothing_prompts_him_to():
    """ED-SE-0097: the governor whose ledger holds the town's shortfall claim can still form a `transfer` to it, carrying the claim's kind and amount, and no occasion adds worth to it; the far
    reeve, who holds no such claim, forms none."""
    w = S.governed(fixtures=X1_FIRST, steward_holds=False)
    _season(w)
    claims = {c.value for c in w.persons[S.REEVE].ledger if c.subject == S.HUNGRY and str(c.predicate) == "shortfall:grain"}
    assert claims, "the premise: the governor holds the short town's grain shortfall claim"
    found = [(c, occasion_of(w.persons[S.REEVE], c, q, w.fixtures)) for c, q in _candidates(w, S.REEVE, "transfer") if c.subject == S.HUNGRY]
    assert found and all(o is None for _c, o in found), found
    assert found[0][0].operands["amount"] in claims and found[0][0].operands["kind"] == "grain"
    assert [c for c, q in _candidates(w, S.FAR_REEVE, "transfer") if c.subject == S.HUNGRY] == []


def test_the_fed_are_not_offered_migration_into_the_famine():
    """WT-5's mirror (CHOOSER-034): no one is given an occasion to move or migrate INTO the short town -- not the fed cohort, not the short cohort (told only of the stocked sibling), not the governor who
    holds the town's shortfall claim."""
    w = _world()
    _season(w)
    seen = 0
    for pid in (FED, S.POPULACE, S.REEVE):
        for verb in ("migrate", "move"):
            for c, q in _candidates(w, pid, verb):
                seen += 1
                assert occasion_of(w.persons[pid], c, q, w.fixtures) is None, (pid, verb, c.subject)
    assert seen >= 4, "the loop asserted nothing"


def test_the_shortfall_operand_reads_the_candidates_own_referent():
    """D-9 (b): two short rungs, the head question about one, the candidate about the other: `kind` and `amount` read the OTHER rung's claim."""
    w = S.build()
    p = w.persons[S.STEWARD]
    p.ledger.append(Claim("c_a", p.id, S.HUNGRY, "shortfall:grain", 9, 0, "told_by", 100, "own"))
    p.ledger.append(Claim("c_b", p.id, S.GRANARY, "shortfall:salt", 4, 0, "told_by", 100, "own"))
    q = Question("q:claim:c_a", "claim_landed", (S.HUNGRY, S.GRANARY), "c_a")        # the head question is about the HUNGRY claim
    fx = w.fixtures
    assert (_derive_operand(p, "kind", q, S.HUNGRY, fx), _derive_operand(p, "amount", q, S.HUNGRY, fx)) == ("grain", 9)      # CONTROL: its own referent's claim, as before
    assert (_derive_operand(p, "kind", q, S.GRANARY, fx), _derive_operand(p, "amount", q, S.GRANARY, fx)) == ("salt", 4)
    # a stores claim the question is about names no kind for a DIFFERENT place: the fixture answers there, the claim's kind at its own
    p.ledger.append(Claim("c_s", p.id, S.HUNGRY, "stores:wool", 3, 0, "told_by", 100, "own"))
    qs = Question("q:claim:c_s", "claim_landed", (S.HUNGRY, "set_elsewhere"), "c_s")
    assert _derive_operand(p, "kind", qs, S.HUNGRY, fx) == "wool"
    assert _derive_operand(p, "kind", qs, "set_elsewhere", fx) == fx.get("default_store_kind")
