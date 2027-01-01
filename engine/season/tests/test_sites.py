"""SITES (v19): a building begun is town news, a town eats from its common stores, and the cards that fall on a field, a house, a harbour and an envoy."""
from engine.season.boot.realm import build_realm
from engine.season.data import tensions
from engine.season.data.matrix import Step, WriteClass
from engine.season.data.requires import Observation
from engine.season.loop import matter
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q as Q
from engine.season.state.carriers import Act, Tenure
from engine.season.state.ids import ROOT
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
    residents = [p for p in w.persons if Q.home_settlement(w, p) == town and Q.place_of(w, p) == w.sites[sid].rung]   # a village of the town stands elsewhere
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
    guest = next(t for t in w.tenures if t.kind == "contain" and t.live and t.subject in w.persons and Q.settlement_at(w, t.object) != town)
    guest.until = 0
    w.add_tenure(Tenure("t_guest", guest.subject, hall, "contain", 0))
    assert Q.home_of(w)[guest.subject] == hall and Q.hunger(w, town)[0] == "fed"       # a guest in the hall does not make it his


def test_a_household_keeps_its_own_food():
    w, town, _, home = _bare_town()
    w.rungs[home].stores = {"grain": 5000, "salt": 5000}
    assert Q.hunger(w, town)[0] != "fed"


def _matter(w):
    w.step = Step.MATTER
    return mint_token(w, WriteClass.MATTER)


def _fall(w, card_id, place):
    """The card `card_id` is drawn at `place` this season, as `draw_cards` writes it."""
    w.write("card", _matter(w), lambda: None, record_kind="Rung", fieldname="card", driver="Event", emits="card.drawn", subject=place, causes=[ROOT],
            observed=(Observation(place, f"card:{card_id}", True),))


def test_the_river_takes_a_fifth_of_one_field():
    w = build_realm(0)
    card = next(c for c in tensions.deck() if c.id == "card_river_low_fields")
    place = matter._places_for(w, card, {})[0]                  # spring, at the start
    before = {s.id: s.condition for s in w.sites.values()}
    matter._card_site_share(w, _matter(w), place, dict(card.effects[0][1]), ROOT)
    moved = [(before[s.id], s.condition, s.kind) for s in w.sites.values() if s.condition != before[s.id]]
    assert moved == [(b, b * 800 // 1000, "field") for b, _, _ in moved] and len(moved) == 1


def test_a_fever_travels_only_with_a_guest_from_a_sick_town():
    w = build_realm(0)
    guest, hearth = next((p, r) for p, r in sorted(matter._at_home(w).items()) if w.rungs[r].kind == "hearth" and Q.settlement_at(w, r))
    sick = next(t for t in sorted(w.rungs) if w.rungs[t].kind == "settlement" and t != Q.settlement_at(w, hearth))
    _fall(w, "card_camp_flux", sick)
    w.tick = 1
    holds = matter.PLACE_CONDITIONS["guest_from_a_sick_place"]
    assert not holds(w, hearth, {})                             # CONTROL: nobody travelled
    w.add_tenure(Tenure("t_guest", guest, sick, "contain", 0, until=0))
    assert holds(w, hearth, {})


def test_a_late_ship_halves_a_towns_harbours_for_one_season():
    w = build_realm(0)
    harbour = next(s for s in sorted(w.sites.values(), key=lambda s: s.id) if s.kind == "harbour" and s.condition > 0)
    _fall(w, "card_late_ship", harbour.rung)
    def read():
        return {sid: c for sid, kind, _, c in Q.produce_input(w, 1000, (), ()).sites if kind == "harbour"}
    assert read()[harbour.id] == harbour.condition // 2 and harbour.condition > 0
    town = Q.settlement_at(w, harbour.rung)   # the town's harbours, its village's among them
    assert sorted(sid for sid, c in read().items() if c != w.sites[sid].condition) == sorted(s.id for s in w.sites.values() if s.kind == "harbour" and s.condition > 0 and Q.settlement_at(w, s.rung) == town)
    w.tick = 1
    assert read()[harbour.id] == harbour.condition


def test_a_sealed_instruction_is_the_envoys_alone_to_know():
    w = build_realm(0)
    d = SeasonDriver(w)
    envoy = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_katepano")
    matter._card_paper_to(w, _matter(w), Q.place_of(w, envoy), {"seat": "off_katepano", "terms": ("off_heir",)}, ROOT)
    out = list(w._emitted_by_write)[-1:]
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    paper = f"rec:{ROOT}"
    assert Q.hold_force(w, paper).subject == envoy
    assert [p for p in w.persons if any(c.subject == paper for c in w.persons[p].ledger)] == [envoy]


def test_a_travellers_house_is_not_a_common_store():
    w, _, _, home = _bare_town()
    w.rungs[home].stores = {"grain": 10}
    for t in w.tenures:
        if t.kind == "contain" and t.live and t.object == home:
            t.until = 0                                          # everyone of the house is on the road
    assert home not in {r for rids in Q.common_stores(w, Q.home_of(w)).values() for r in rids}


def test_the_wrong_crop_grows_beside_torn_ground_and_not_beside_a_building_begun():
    w = build_realm(0)
    card = next(c for c in tensions.deck() if c.id == "card_crop_wrong")
    lands = lambda: {Q.enclosing_province(w, p) for p in matter._places_for(w, card, {})}
    before = lands()
    assert before == {"prov_P3", "prov_P7"}          # the provinces with a field that border the torn ground (Stillhelm's, Oastad's)
    for s in w.sites.values():
        if s.kind == "field":
            s.condition = 0                                      # a ruin that is not torn ground
    assert lands() <= before


def test_a_late_ship_is_blamed_only_for_what_it_would_have_landed():
    w = build_realm(0)
    harbour = next(s for s in sorted(w.sites.values(), key=lambda s: s.id) if s.kind == "harbour" and s.condition > 0)
    town = Q.settlement_at(w, harbour.rung)
    for rung in w.rungs.values():
        rung.stores = {}
    _fall(w, "card_late_ship", harbour.rung)
    home = next(h for h in sorted(Q.home_of(w).values()) if Q.settlement_at(w, h) == town)
    short = lambda kind: {"p": (home, {kind: (1, 0, None)})}                 # one unit short
    assert Q.season_factor_of(w, Q.enclosing_province(w, harbour.rung), w.tick) == 0     # spring: the harbour lands no grain
    assert Q.hunger_cause(w, town, short("grain")) != Q.SHIP_MISSING
    assert Q.hunger_cause(w, town, short("salt"), kinds=("salt",)) == Q.SHIP_MISSING          # salt comes in every season
    village = next(s for s in sorted(w.sites.values(), key=lambda s: s.id) if s.kind == "harbour" and s.condition > 0 and s.rung != town and Q.settlement_at(w, s.rung) == town)
    del w.sites[harbour.id]                                                  # the town's own harbour gone: its village's ship is still the town's
    assert village.rung != town and Q.hunger_cause(w, town, short("salt"), kinds=("salt",)) == Q.SHIP_MISSING


def test_grain_short_after_a_late_autumn_ship_is_still_the_ships_doing(monkeypatch):
    monkeypatch.setattr(Q, "season_band_of", lambda *a: next(b for b in Q.SEASON_BAND_FACTORS if b != "bad"))     # no failed harvest to take the blame first
    w = build_realm(0)
    harbour = next(s for s in sorted(w.sites.values(), key=lambda s: s.id) if s.kind == "harbour" and s.condition > 0)
    town = Q.settlement_at(w, harbour.rung)
    for rung in w.rungs.values():
        rung.stores = {}
    w.tick = 2                                                              # autumn, when grain lands
    _fall(w, "card_late_ship", harbour.rung)
    w.tick = 4                                                              # the next spring
    home = next(h for h in sorted(Q.home_of(w).values()) if Q.settlement_at(w, h) == town)
    assert Q.hunger_cause(w, town, {"p": (home, {"grain": (1, 0, None)})}) == Q.SHIP_MISSING
