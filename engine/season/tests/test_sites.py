"""SITES (v19): a building begun is town news, and a town eats from its common stores."""
from engine.season.boot.realm import build_realm
from engine.season.data.matrix import WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q as Q
from engine.season.state.carriers import Act
from engine.season.tests.test_works_founding import plant_band


def test_a_building_ordered_from_outside_the_town_is_known_to_its_residents(monkeypatch):
    plant_band(monkeypatch)
    w = build_realm(0)
    d = SeasonDriver(w)
    rec = w.records["works_smithy_schmiedhof"]
    master = next(t.subject for t in w.tenures if t.kind == "hold" and t.object == rec.id and t.live)
    sid = "smithy:" + rec.id
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act("b1", master, "build", payload={"subject": rec.id})],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    town = Q.settlement_at(w, w.sites[sid].rung)
    assert Q.settlement_at(w, Q.place_of(w, master)) != town  # the order came from outside
    residents = [p for p in w.persons if Q.home_settlement(w, p) == town]
    assert residents
    assert all((sid, "Unfinished") in Q.fabric_known(w, w.persons[p]) for p in residents)


def _bare_town():
    """The realm with every store emptied; a town with cohorts, one of its homes, and a hall of it that nobody lives at."""
    w = build_realm(0)
    homes = Q.home_of(w)
    lived = {x for h in homes.values() for x in Q.ancestry(w, h)}
    hungry = {Q.settlement_at(w, homes[p]) for p in homes if w.persons[p].is_cohort}
    town, hall = next((t, r) for r, x in sorted(w.rungs.items()) if x.kind != "person" and r not in lived
                      and (t := Q.settlement_at(w, r)) in hungry and t != r)
    home = next(h for p, h in sorted(homes.items()) if Q.settlement_at(w, h) == town and h != town)
    for rung in w.rungs.values():
        rung.stores = {}
    assert Q.hunger(w, town)[0] != "fed"
    return w, town, hall, home


def test_food_in_a_town_hall_feeds_the_town():
    w, town, hall, _ = _bare_town()
    w.rungs[hall].stores = {"grain": 5000, "salt": 5000}
    assert Q.hunger(w, town)[0] == "fed"


def test_a_household_keeps_its_own_food():
    w, town, _, home = _bare_town()
    w.rungs[home].stores = {"grain": 5000, "salt": 5000}
    assert Q.hunger(w, town)[0] != "fed"
