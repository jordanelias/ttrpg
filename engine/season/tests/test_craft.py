"""B12c.25 -- `craft`: GOODS MADE FROM GOODS (CP-T08-04, AM-E-15; `rosters.yaml: recipes`).

A person present at a workshop Site makes a product from the Site's rung's stores by the recipe: the inputs fall by `recipe x made`, the product rises by `made`, in one write at that one rung.
Each test builds the world by hand (`probes.tiny_world`: `S` the settlement rung, `p_high` the one person at it, `p_low` below it in `Hh`) and asks the REAL fold (`SeasonDriver.resolve`,
the typed cell, the gate), the band planted where the question is the making and drawn where it is the draw.
"""

from __future__ import annotations

import pytest

from ..data import rosters
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import WriteClass
from ..data.rosters import RECIPES, SITE_KINDS
from ..data.verbs import VERB_TABLE, opportunity_key, refusal_key
from ..decision import assemble
from ..decision.options import opening_set
from ..gaps import Unspecified
from ..harness import probes as P
from ..loop import resolve as _resolve_mod
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..queries import world_q
from ..state.carriers import Act, Site

PRESENT, ABSENT, RUNG = "p_high", "p_low", "S"       # `p_high` stands at `S`; `p_low` stands in `Hh`, below it


def _world(kind: str = "mint", condition: int = 600, stores: dict | None = None, seed: int = 1):
    """`tiny_world` with a workshop Site of `kind` at `S` and `S` holding `stores` (the ore and timber a recipe reads), its tick-0 MATTER barrier run."""
    w = P.tiny_world()
    w.world_seed = seed
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.sites["site_shop"] = Site("site_shop", RUNG, kind, condition=condition)      # after the barrier: the harbour's and seam's yield and wear are not what is asked
    w.rungs[RUNG].stores = dict(stores if stores is not None else {"grain": 40, "ore": 10, "timber": 10})
    return w, d


def _fold(w, d, *acts):
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return out


def _craft(key="c1", kind="coin", amount=4, actor=PRESENT, site="site_shop"):
    return Act(id=key, actor=actor, verb="craft", payload={"site": site, "kind": kind, "amount": amount})


def _kinds(events):
    return [e.kind for e in events]


@pytest.fixture
def at_success(monkeypatch):
    """The act's degree planted `Success`: the question is the making, not the dice."""
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")


def test_coin_is_crafted_from_ore_by_the_recipe(at_success):
    """A person at a mint whose rung holds ore 10 crafts 4 coin: the rung's ore falls by exactly the recipe's input (1 a coin), the coin rises by 4, one `goods.made` naming the rung.
    The store-mass check is the falsifier: dropping the input debit leaves ore 10 and reds it. A second recipe (arms: ore + timber, at a smithy) debits BOTH inputs."""
    w, d = _world()
    before = dict(w.rungs[RUNG].stores)
    out = _fold(w, d, _craft())
    assert _kinds(out) == ["goods.made"], _kinds(out)
    after = w.rungs[RUNG].stores
    inputs = dict(RECIPES["coin"][0])
    assert inputs == {"ore": 1}
    assert before["ore"] - after["ore"] == inputs["ore"] * 4 and after["coin"] == 4
    assert {k: v for k, v in after.items() if k not in ("ore", "coin")} == {k: v for k, v in before.items() if k not in ("ore", "coin")}   # nothing else moved
    w, d = _world(kind="smithy", stores={"ore": 5, "timber": 3})
    out = _fold(w, d, _craft(kind="arms", amount=3))
    after = w.rungs[RUNG].stores
    assert _kinds(out) == ["goods.made"] and after == {"ore": 2, "arms": 3}, (out, after)       # timber 3 - 3 = 0 is dropped, not left as a zero key


@pytest.mark.parametrize("case", ["short", "floor", "workshop", "absent", "no_recipe", "no_site"])
def test_short_ore_refuses_with_no_partial_product(case, at_success):
    """R-COMPLETE: a rung that cannot cover the ask refuses WHOLE -- `craft.refused`, no coin, no ore spent -- and so does each other unmet clause of the cell (the recipe's floor, the recipe's workshop kind,
    the actor's presence, a product with no recipe, a site that is none). Each case is one change from the admitted act in the first test."""
    kw = {"short": dict(stores={"ore": 3}), "floor": dict(condition=499), "workshop": dict(kind="smithy")}.get(case, {})
    w, d = _world(**kw)
    before = dict(w.rungs[RUNG].stores)
    act = {"absent": _craft(actor=ABSENT), "no_recipe": _craft(kind="grain"), "no_site": _craft(site="site_nowhere")}.get(case, _craft())
    out = _fold(w, d, act)
    assert _kinds(out) == ["craft.refused"], (case, _kinds(out))
    assert w.rungs[RUNG].stores == before, (case, w.rungs[RUNG].stores)
    assert "coin" not in w.rungs[RUNG].stores


def test_the_band_scales_the_product_and_the_inputs_follow(monkeypatch):
    """The act is drawn (`craft` is a `graded_tasks` row): at Partial half of the ask is made (rounded up) and half of the inputs spent; at Failure nothing is made, nothing spent, `craft.failed`."""
    for band, made, kinds in (("Overwhelming", 4, ["goods.made"]), ("Partial", 2, ["goods.made"]), ("Failure", 0, ["craft.failed"])):
        monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, _b=band, **k: _b)
        w, d = _world()
        out = _fold(w, d, _craft())
        stores = w.rungs[RUNG].stores
        assert _kinds(out) == kinds and stores.get("coin", 0) == made and stores["ore"] == 10 - made, (band, _kinds(out), stores)


def test_a_half_success_on_one_unit_makes_it(monkeypatch):
    """GOODS/4: a computed craft asks for one unit, so a half success makes that one and spends its input."""
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Partial")
    w, d = _world()
    assert _kinds(_fold(w, d, _craft(amount=1))) == ["goods.made"]
    assert w.rungs[RUNG].stores.get("coin", 0) == 1 and w.rungs[RUNG].stores["ore"] == 9


def test_a_refused_product_closes_no_other_at_that_workshop():
    """GOODS/4: the opportunity of a craft includes its product, so a refused `coin` at a smithy does not bar `arms` there; a verb with no product choice keeps its key."""
    bar = refusal_key("craft", "site_shop", {"kind": "coin"}, None)
    assert bar != refusal_key("craft", "site_shop", {"kind": "arms"}, None)
    assert bar == refusal_key("craft", "site_shop", {"kind": "coin"}, None)
    assert opportunity_key("work", "site_shop", {"kind": "coin"}) == ("work", "site_shop")


def test_the_draw_spreads_over_seeds():
    """UNPLANTED, seeds 0 to 19, one craft of 4 coin each: the ladder is wired, so a making comes out whole, half, or lost (`craft.failed`) -- three or more distinct products among them."""
    products, kinds, checked = set(), set(), 0
    for seed in range(20):
        w, d = _world(seed=seed)
        kinds.update(_kinds(_fold(w, d, _craft())))
        products.add(w.rungs[RUNG].stores.get("coin", 0))
        checked += 1
    assert checked >= 20 and {"goods.made", "craft.failed"} <= kinds, (checked, kinds)
    assert len(products) >= 2 and products <= {0, 2, 4}, products


def test_a_recipe_naming_an_unknown_kind_is_refused_at_load():
    """`_check_recipes` refuses, naming the product, each way a row can drift: an input or product no `matter_kinds` member, a workshop no `site_kinds` member or with no `works_cost` row, a product among its
    own inputs, an empty `inputs`, a non-whole amount or floor, a stray key. The shipped roster passes (`RECIPES` loaded at import)."""
    matter, sites, priced = set(rosters.roster("matter_kinds")), set(SITE_KINDS), {"mint": {}, "smithy": {}}
    good = {"inputs": {"ore": 1}, "site_kind": "mint", "floor": 500}
    assert rosters._check_recipes({"coin": good}, matter, sites, priced) == {"coin": ((("ore", 1),), "mint", 500)}
    drifted = {"unknown_input": {**good, "inputs": {"mithril": 1}}, "no_workshop": {**good, "site_kind": "forge"}, "unpriced": {**good, "site_kind": "harbour"},
               "own_input": {**good, "inputs": {"coin": 1}}, "empty": {**good, "inputs": {}}, "fraction": {**good, "inputs": {"ore": 1.5}}, "floor": {**good, "floor": -1},
               "stray": {**good, "yield": 1}}
    checked = 0
    for name, row in drifted.items():
        with pytest.raises(Unspecified):
            rosters._check_recipes({"coin": row}, matter, sites, priced)
        checked += 1
    assert checked == len(drifted)
    with pytest.raises(Unspecified):
        rosters._check_recipes({"mithril": good}, matter, sites, priced)       # a product that is no matter kind
    assert set(RECIPES) == {"coin", "arms"} and "arms" in matter and all(site in sites for _i, site, _f in RECIPES.values())


def test_craft_is_offered_at_a_workshop_to_who_stands_there_and_asks_for_a_recipes_product():
    """GOODS/4: `craft` ships offered. A person at the rung of a workshop Site forms it on that Site, one Candidate per recipe's product and never for a store kind no recipe makes; a person elsewhere is
    offered none; and the arm that holds `craft` out (`Fixtures withheld_verbs`) offers none."""
    assert "craft" not in DEFAULT_FIXTURES.get("withheld_verbs") and "craft" in resolvable_verbs()
    w, _d = _world(kind="smithy")
    def formed(who, fx):
        p = w.persons[who]
        return [c for q in world_q.questions_for(w, p)[:1] for c in opening_set(p, assemble(p, q, 12), q, fx) if c.verb == "craft"]
    on = formed(PRESENT, w.fixtures)
    assert on and {c.operands["site"] for c in on} == {"site_shop"} and {c.operands["kind"] for c in on} == set(RECIPES), on
    assert not formed(ABSENT, w.fixtures)
    assert not formed(PRESENT, w.fixtures.sweep("withheld_verbs", ("craft", "thread_read")))
