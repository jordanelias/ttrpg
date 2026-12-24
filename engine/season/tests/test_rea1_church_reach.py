"""REA-1 (I05a, workplan v17): a Church bench reaches an accused only where the land he stands on admits it (`rosters.yaml: church_reach`).

`build_realm(0)`: the three Church judging seats have the whole realm as their scope, so before this card one could judge a man anywhere."""
from dataclasses import replace

import pytest

from ..boot.realm import build_realm
from ..data.rosters import faction_prop_id
from ..queries import world_q
from ..state import gate as G
from ..state.containment import home_of
from ..loop.driver import SeasonDriver
from ..state.carriers import Act, Office, Tenure
from ._gov_fixtures import church_land
from .test_sc01_fired_slot import VENUE, _sitting
from .test_u7_remit import DUKE, PARTY, _fold, _kinds, _knows, _open, _world

SEAT = "off_cardinal_justice"
BARRED = ("Hafenmark", "Valorsmark")          # barred; and by leave, which no record can carry yet
ADMITTED = ("Church of Solmund", "Varfell")


@pytest.fixture(scope="module")
def realm():
    w = build_realm(0)
    judge = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == SEAT)
    return w, judge


def _on_land_of(w, judge, faction):
    """A person, not the judge, standing on land `faction` holds (`None`: land nobody holds)."""
    want = None if faction is None else faction_prop_id(faction)
    homes = home_of(w)
    return next(p for p in sorted(w.persons) if p != judge and homes.get(p) is not None and world_q.holder_faction_of(w, homes.get(p)) == want)


@pytest.mark.parametrize("faction", ADMITTED)
def test_the_church_bench_reaches_admitted_land(realm, faction):
    w, judge = realm
    accused = _on_land_of(w, judge, faction)
    place = world_q.place_of(w, accused)
    assert G.may_determine(w, judge, SEAT, accused)
    assert judge in world_q.judging_set(w, place, accused)
    assert G.scope_reaches(w, w.offices[SEAT], place, accused)


@pytest.mark.parametrize("faction", BARRED)
def test_the_church_bench_does_not_reach_barred_land(realm, faction):
    w, judge = realm
    accused = _on_land_of(w, judge, faction)
    place = world_q.place_of(w, accused)
    assert not G.may_determine(w, judge, SEAT, accused)
    assert judge not in world_q.judging_set(w, place, accused)
    assert not G.scope_reaches(w, w.offices[SEAT], place, accused)


@pytest.mark.parametrize("faction,event", [("Hafenmark", "case.unauthorized"), ("Church of Solmund", "case.opened")])
def test_a_church_case_is_docketed_only_on_admitted_land(faction, event):
    w = build_realm(0)
    judge = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == SEAT)
    accused = _on_land_of(w, judge, faction)
    _knows(w, judge, accused)
    d = SeasonDriver(w)
    assert _kinds(_fold(w, d, Act(id="oc", actor=judge, verb="open_case", payload={"subject": accused}, via=SEAT))) == [event]
    assert bool(world_q.docketed(w, accused)) is (event == "case.opened")


def test_the_crown_bench_is_not_narrowed(realm):
    w, judge = realm
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
    for faction in BARRED:
        assert G.may_determine(w, king, "off_king", _on_land_of(w, judge, faction))


def test_land_nobody_holds_is_not_reached():
    """`tiny_world` holds no faction's land, so a Church seat whose scope is the realm reaches nobody there; a room with nobody accused is unchanged."""
    w, _ = _world()
    seat = Office("off_dicastery", "Dicastery", "S", ["determine"], faction="Church of Solmund", scope_rung="R")
    w.offices[seat.id] = seat
    w.add_tenure(Tenure("t_cleric", "p_other", seat.id, "hold", since=0))
    assert not G.may_determine(w, "p_other", seat.id, PARTY)
    assert "p_other" not in world_q.judging_set(w, world_q.place_of(w, PARTY), PARTY)
    assert "p_other" in world_q.judging_set(w, world_q.place_of(w, PARTY))
    assert G.purview_reaches(w, seat, world_q.place_of(w, PARTY))      # orders and appointments read purview, which asks no land


@pytest.mark.parametrize("admitted", [True, False])
def test_a_fired_sitting_summons_the_church_judge_only_about_men_he_reaches(admitted):
    w, d = _world()
    w.offices["off_dicastery"] = Office("off_dicastery", "Dicastery", "S", ["determine"], faction="Church of Solmund", scope_rung="R")
    w.add_tenure(Tenure("t_cleric", "p_other", "off_dicastery", "hold", since=0))
    if admitted:
        church_land(w, "R")
    did = _sitting(w, d)
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    heard, = [c for c in w.persons[DUKE].ledger if c.predicate == "date.fired" and c.subject == VENUE]
    w.persons["p_other"].ledger.append(replace(heard, id="c_heard", holder="p_other"))
    got = [(g[0], g[2]) for g in world_q.sittings_before(w, w.persons["p_other"])]
    assert got == ([(did, (PARTY,))] if admitted else []), got


def test_every_listed_faction_is_a_faction():
    from ..data.rosters import roster
    assert roster("church_reach") <= roster("factions")
    assert sorted(roster("church_reach")) == sorted(ADMITTED)


def test_an_unscoped_church_seat_opens_no_case_on_barred_land():
    """A seat with no `scope_rung` sits over nothing and `open_case` reads its purview, which still asks the accused's land."""
    w, _ = _world()
    seat = Office("off_dicastery", "Dicastery", "S", ["determine"], faction="Church of Solmund")
    w.offices[seat.id] = seat
    assert seat.scope_rung is None
    place = world_q.place_of(w, PARTY)
    assert G.purview_reaches(w, seat, place) and not G.scope_reaches(w, seat, place, PARTY)
    church_land(w, "R")
    assert G.scope_reaches(w, seat, place, PARTY)
