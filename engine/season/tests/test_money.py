"""v19 MONEY (`loop/money.py`): what a town earns and who gets it, and what an army does when its house cannot pay."""
from __future__ import annotations

from types import SimpleNamespace

from ..boot.realm import build_realm
from ..harness import populated
from ..loop import money as M
from ..loop.driver import mint_token
from ..queries import world_q
from ..state.attribution import anchor_of
from ..state.world import Step, WriteClass


def _world():
    """The realm with a coin a unit eaten, so the sums below read off the units."""
    w = build_realm(0)
    w.fixtures = w.fixtures.sweep("coin_per_mille_eaten", 1000)
    w.step = Step.MATTER
    return w


def _coin(w, rung):
    return (w.rungs[rung].stores or {}).get(M.COIN, 0)


def _sub(*eaters):
    """The draw's rows for `(home, units, source)`."""
    rows = tuple(SimpleNamespace(home=home, cells=(("grain", units, units, source, ((source, units),)),)) for home, units, source in eaters)
    return SimpleNamespace(draw=SimpleNamespace(rows=rows))


def test_a_town_earns_what_its_people_eat_the_house_takes_half_and_walked_food_is_paid_for():
    w = _world()
    towns = sorted(r for r, g in w.rungs.items() if g.kind == world_q.HUNGER_KIND and world_q.holder_faction_of(w, r) == "fac_varfell")
    buyer, seller = towns[0], towns[1]
    lord = M.house_rung(w, world_q.holder_faction_of(w, buyer))
    w.rungs[buyer].stores = {**(w.rungs[buyer].stores or {}), M.COIN: 1000}
    before = {r: _coin(w, r) for r in (buyer, seller, lord)}
    w.fixtures = w.fixtures.sweep("keep_per_hundred", 0).sweep("tithe_per_mille", 0)
    M.money(w, mint_token(w, WriteClass.MATTER), _sub((buyer, 100, seller)), {})
    assert _coin(w, lord) - before[lord] == 50
    assert _coin(w, seller) - before[seller] == 100 and _coin(w, buyer) - before[buyer] == 50 - 100      # earns 100, pays half to the lord, then a coin a unit walked


def test_the_church_takes_a_tenth_in_proportion_to_the_townspeople_of_its_creed():
    w = _world()
    town = next(r for r, g in sorted(w.rungs.items()) if g.kind == world_q.HUNGER_KIND and world_q.holder_faction_of(w, r) == "fac_varfell"
                and world_q.creed_shares(w, r).get("solmund_orthodoxy"))
    chapter = M.house_rung(w, "fac_church_of_solmund")
    before = _coin(w, chapter)
    w.fixtures = w.fixtures.sweep("keep_per_hundred", 0)
    M.money(w, mint_token(w, WriteClass.MATTER), _sub((town, 1000, town)), {})
    assert _coin(w, chapter) - before == int(1000 * world_q.creed_shares(w, town)["solmund_orthodoxy"] * 100) // 1000 > 0


def test_men_a_house_cannot_pay_are_named_and_the_second_season_their_units_go_home():
    w = _world()
    army = next(rid for rid, r in sorted(w.records.items()) if r.kind == "army" and world_q.army_read(w, r)[0]["faction"] == "fac_varfell")
    purse = M.house_rung(w, "fac_varfell")
    w.rungs[purse].stores = {**(w.rungs[purse].stores or {}), M.COIN: 0}
    men = lambda: sum(n for _u, n in M.units_of(world_q.army_read(w, w.records[army])[0]))
    at_start = men()
    w.tick = 1
    first = M.money(w, mint_token(w, WriteClass.MATTER), _sub(), {})
    assert {o.value for ev in first for o in ev.observed if o.subject == army} == {1} and men() == at_start
    w.tick = 2
    w.rungs[purse].stores[M.COIN] = 0
    second = M.money(w, mint_token(w, WriteClass.MATTER), _sub(), {})
    assert men() == 0
    commander = world_q.hold_force(w, army).subject
    news = next(ev for ev in second if ev.observed[0].subject == army)
    assert anchor_of(w, news) == commander and any(o.predicate == f"muster_room:{commander}" or o.predicate.endswith(f":{commander}") for o in news.observed)
    taken = world_q.army_read(w, w.records[army])[0]
    w.records[army].subject_matter = taken      # as an army act writes it
    assert world_q.army_read(w, w.records[army])[0] == taken


def test_the_crown_pays_the_sworn_order_and_a_house_with_towns_pays_its_own():
    w = _world()
    pays = {world_q.army_read(w, r)[0]["faction"]: M.payer_of(w, world_q.hold_force(w, rid).subject, world_q.army_read(w, r)[0]["faction"], M.ruling_houses(w))
            for rid, r in w.records.items() if r.kind == "army"}
    assert pays["fac_löwenritter"] == "fac_valorsmark"
    assert pays["fac_varfell"] == "fac_varfell" and pays["fac_hafenmark"] == "fac_hafenmark"


def test_over_one_real_season_coin_after_is_coin_before_plus_what_was_earned_less_the_keep_paid(monkeypatch):
    """Tithe, share and the price of walked food only move coin: what enters the realm is what towns earned, and what leaves it is what armies were paid."""
    w = build_realm(0)
    total = lambda: sum(_coin(w, r) for r in w.rungs)
    earned, paid, before = [], [], total()
    real_earnings, real_keep = M.earnings, M._keep

    def earnings(w, sub):
        out = real_earnings(w, sub)
        earned.append(sum(out[0].values()))
        return out

    def keep(w, rec, read, owed, given, k):
        paid.append(given)
        return real_keep(w, rec, read, owed, given, k)

    monkeypatch.setattr(M, "earnings", earnings)
    monkeypatch.setattr(M, "_keep", keep)
    monkeypatch.setattr(M, "kept_share", lambda *_: 100)      # every town kept well enough to lose no dues (what a poor lord loses: `test_skills.py`)
    populated.run(1, 0, w=w)
    assert len(earned) == 1 and earned[0] > 0 and sum(paid) > 0
    assert total() == before + earned[0] - sum(paid)
