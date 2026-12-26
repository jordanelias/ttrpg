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
from ..data.rosters import OCCASION_ANSWERS
from ..decision.choose import occasion_of
from ..decision.options import _derive_operand, opening_set
from ..harness import probes as P
from ..harness import scarce as S
from ..loop.driver import SeasonDriver, resolvable_verbs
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


# ======================================================================================
# B11F1.08 -- a need is an occasion for relief (v14 D-20 (1), D-9 (b))
# ======================================================================================

_NEED_ROWS = ("needy",)      # the need-gated row B11F1.08 appends (no `place` row: valuing a move TO a short place is the inversion; `larder` is B51.17's, `needs: none`)


def _candidates(w, pid, verb):
    """`(candidate, question)` for every `verb` candidate the real formation offers `pid`, over his own questions."""
    p = w.persons[pid]
    return [(c, q) for q in world_q.questions_for(w, p) for c in opening_set(p, View(p.id, [], 99, q), q, w.fixtures) if c.verb == verb]


def _relief(steps, rows=True, monkeypatch=None, written=None):
    """One governed season (the real chooser) at `occasion_steps` `steps`; `(hash, [(actor, to, amount) of each transfer.made])`. `rows=False` removes the need rows first (the parent's roster)."""
    if not rows:
        for name in _NEED_ROWS:
            monkeypatch.delitem(OCCASION_ANSWERS, name)
    # `task_draw_arm` off: what is read is whether he sends it, not whether his throw lands (in the ninety-day season the act is of another day, and its draw another draw)
    w = S.governed(fixtures=X1_FIRST.sweep("occasion_steps", steps).sweep("task_draw_arm", "off")
                   .sweep("written_budget", X1_FIRST.get("written_budget") if written is None else written), steward_holds=False)
    d = SeasonDriver(w)
    d.season(P.chooser(w, verbs=resolvable_verbs()), None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    made = [(a.actor, (a.payload or {}).get("to"), (a.payload or {}).get("amount")) for a in d.resolved
            if a.verb == "transfer" and any(e.kind == "transfer.made" and e.causes and e.causes[0] == a.id for e in w.log)]
    return w.content_hash(), made


def test_a_short_towns_governor_sends_relief_carrying_the_claims_amount(monkeypatch):
    """WT-5: the governor whose ledger holds the town's shortfall claim has the town's need as an occasion for `transfer`, carrying the claim's amount; the far reeve, who holds none, has none."""
    w = S.governed(fixtures=X1_FIRST, steward_holds=False)
    _season(w)
    claims = {c.value for c in w.persons[S.REEVE].ledger if c.subject == S.HUNGRY and str(c.predicate) == "shortfall:grain"}
    assert claims, "the premise: the governor holds the short town's grain shortfall claim"
    found = [(c, occasion_of(w.persons[S.REEVE], c, q, w.fixtures)) for c, q in _candidates(w, S.REEVE, "transfer") if c.subject == S.HUNGRY]
    assert found and found[0][1] is not None and found[0][1][:2] == (S.HUNGRY, "needy"), "the short town's need is no occasion for the governor's transfer"
    assert found[0][0].operands["amount"] in claims and found[0][0].operands["kind"] == "grain"
    # CONTROL: the far reeve holds no claim about the town, so no transfer to it forms, let alone an occasion for one
    assert [c for c, q in _candidates(w, S.FAR_REEVE, "transfer") if c.subject == S.HUNGRY] == []
    # THE SWEEP: at every worth the transfer is made, by the governor alone, to the town, carrying the claim's amount
    hashes = {}
    for steps in (0.0, 4.5, 8.0):
        hashes[steps], made = _relief(steps)
        assert made and all(m[0] == S.REEVE and m[1] == S.HUNGRY and m[2] in claims for m in made), (steps, made)
    # CONTROL: at `occasion_steps` 0 the term returns 0.0 first, so the world is the one the parent's roster (no need rows) played
    assert _relief(0.0, rows=False, monkeypatch=monkeypatch)[0] == hashes[0.0]
    # and at a worth above 0 the row is what moves the world: the same season without the row reads another hash (the row is not inert)
    # (v17 M.C: read with ONE written piece a season. With five he writes to everyone he might, and the row only says whom first.)
    monkeypatch.undo()
    moved, sent = _relief(4.5, written=1)
    assert sent, "with one thing to write, the need is what he writes about"
    assert _relief(4.5, rows=False, monkeypatch=monkeypatch, written=1)[0] != moved, "the needy row moved nothing at the shipped worth"


def test_the_fed_are_not_offered_migration_into_the_famine():
    """WT-5's mirror (CHOOSER-034): no one is given an occasion to move or migrate INTO the short town -- not the fed cohort, not the short cohort (told only of the stocked sibling), not the governor who
    holds the town's shortfall claim -- while that same governor's `transfer` to the town IS occasioned."""
    w = _world()
    _season(w)
    seen = 0
    for pid in (FED, S.POPULACE, S.REEVE):
        for verb in ("migrate", "move"):
            for c, q in _candidates(w, pid, verb):
                seen += 1
                assert occasion_of(w.persons[pid], c, q, w.fixtures) is None, (pid, verb, c.subject)
    assert seen >= 4, "the loop asserted nothing"
    # CONTROL: the need the governor holds IS an occasion, for relief
    held = [occasion_of(w.persons[S.REEVE], c, q, w.fixtures) for c, q in _candidates(w, S.REEVE, "transfer") if c.subject == S.HUNGRY]
    assert held and held[0] is not None and held[0][:2] == (S.HUNGRY, "needy")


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
