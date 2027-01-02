"""BREAD (ED-SE-0131): a game opens with a spring's food, half of last year's grain is gone when the new harvest is in, births ask for a year's food with the harvest in, and a card's lean years are numbered."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data import tensions
from ..data.geography import territory_rung_id
from ..loop.driver import SeasonDriver
from ..queries import world_q as Q

FELDMARK = territory_rung_id("T5")
HARVEST = 2                          # autumn, the third season of a year


def _grain(w):
    return {r: (x.stores or {}).get("grain", 0) for r, x in w.rungs.items() if (x.stores or {}).get("grain", 0)}


def _play(w, seasons):
    d = SeasonDriver(w)
    for _ in range(seasons):
        d.season(lambda *a, **k: [], question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        w.discard_caches()


def test_a_game_opens_with_three_fifths_of_what_it_did_and_all_its_salt():
    w = build_realm(0)
    eaten = 4 * sum(Q.demanded(w, r).get("grain", 0) for r, x in w.rungs.items() if x.kind == Q.HUNGER_KIND)
    assert 0.9 <= sum(_grain(w).values()) / eaten <= 1.1, "about a year's food"
    made = sum(201 for s in w.sites.values() if s.kind in ("field", "harbour"))
    towns = sum(n for r, n in _grain(w).items() if w.rungs[r].kind == Q.HUNGER_KIND)
    assert towns == pytest.approx(0.6 * made, rel=0.05)
    full = build_realm(0, fixtures=w.fixtures.sweep("opening_grain", 1.0))
    salt = [sum((x.stores or {}).get("salt", 0) for x in y.rungs.values()) for y in (w, full)]
    assert salt[0] == salt[1] > 0


def test_half_of_the_old_grain_goes_as_the_new_comes_in_and_at_no_other_season():
    """game-state. Two worlds the same but for the loss: no store differs until autumn; then a store nobody fills has half, and a town that reaps has its harvest and half of what it had left."""
    worlds = {}
    for share in (0.0, 0.5):
        w = build_realm(0)
        w.fixtures = w.fixtures.sweep("old_grain_lost", share)
        _play(w, HARVEST)
        worlds[share] = w
    assert _grain(worlds[0.0]) == _grain(worlds[0.5]), "grain was lost before the harvest"
    rich = next(r for r, x in sorted(worlds[0.5].rungs.items()) if x.kind == Q.HUNGER_KIND and Q.enclosing_territory(worlds[0.5], r) == FELDMARK)
    for w in worlds.values():
        w.rungs[rich].stores = {**w.rungs[rich].stores, "grain": 2000}      # far more than is eaten of it
        _play(w, 1)
    kept, lost = (_grain(worlds[s]) for s in (0.0, 0.5))
    above = [r for r in kept if worlds[0.0].rungs[r].kind in ("duchy", "territory") and kept[r] > 20]
    assert len(above) >= 3 and all(abs(lost[r] - kept[r] / 2) <= 2 for r in above), [(r, kept[r], lost.get(r)) for r in above]
    yields = {r: dict(getattr(x, "yield") or {}).get("grain", 0) for r, x in worlds[0.5].rungs.items()}
    reaped = [r for r in kept if yields.get(r)]
    assert len(reaped) >= 10 and all(0.9 * yields[r] - 2 <= lost[r] <= kept[r] for r in reaped), "a harvest just brought in was lost with the old"
    gone = kept[rich] - lost[rich]
    assert rich in reaped and 600 <= gone <= 1000, (gone, "a town that reaps loses half of its old grain too, and no more")


def test_a_year_of_food_is_asked_with_the_harvest_in_and_a_poor_harvest_gives_no_births():
    """game-state. In autumn, with the harvest in, crowds grow; the same world with the harvest all but failed everywhere has none born."""
    born = {}
    for name, scale in (("harvest", ()), ("none", tuple((territory_rung_id(a), 0.1) for a in Q.geo_data.geography()["areas"]))):
        w = build_realm(0)
        w.fixtures = w.fixtures.sweep("territory_yield_scale", scale).sweep("growth_rate", 0.5)
        people = lambda: sum(p.weight for p in w.persons.values() if p.is_cohort)
        _play(w, HARVEST)
        before = people()
        _play(w, 1)
        born[name] = people() - before
    assert born["harvest"] > 0 >= born["none"], born


def test_feldmark_brings_in_two_fifths_for_two_harvests_and_then_its_own_again():
    """game-state. The shipped card, read at each autumn; and the failed harvest is known for one whatever the weather was."""
    (card,) = [c for c in tensions.cards() if c.id == "tension_feldmark_famine"]
    assert dict(card.scales) == {FELDMARK: (0.4, 2)}
    w, plain = build_realm(0), build_realm(0)
    w.fixtures = w.fixtures.sweep("territory_yield_scale", card.scales)
    share = [Q.season_factor_of(w, FELDMARK, t) / Q.season_factor_of(plain, FELDMARK, t) for t in (2, 6, 10, 14)]
    assert share == pytest.approx([0.4, 0.4, 1.0, 1.0])
    town = next(r for r, x in w.rungs.items() if x.kind == Q.HUNGER_KIND and Q.enclosing_territory(w, r) == FELDMARK)
    fair = next(t for t in (2, 6) if Q.season_band_of(plain, Q.enclosing_province(plain, town), t) != "bad")
    assert Q.poor_harvest(w, town, fair) and not Q.poor_harvest(plain, town, fair) and not Q.poor_harvest(w, town, 10 if Q.season_band_of(plain, Q.enclosing_province(plain, town), 10) != "bad" else 14)


def test_nobody_leaves_for_hunger_once_their_town_has_bread_again():
    """game-state. Two crowds missed the last meal: the one whose town has nothing for the next may leave, and the one whose town's barns were filled since does not."""
    w = build_realm(0)
    crowd = next(p for _i, p in sorted(w.persons.items()) if p.is_cohort and Q.enclosing_territory(w, Q.containing_rung_of(p)) == FELDMARK)
    w._subsistence_shortfall = {crowd.id: {"grain": 5}}
    w.discard_caches()
    assert Q.short_here(w, crowd) is not None and not Q.uprooted(w, crowd)
    for r in w.rungs.values():
        if r.stores:
            r.stores = {**r.stores, "grain": 0}
    w.discard_caches()
    assert Q.uprooted(w, crowd)
