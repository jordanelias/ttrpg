"""v17 DRW-3 (E05a) -- HARM ON ARRIVAL: `loop/matter.py::_arrival_harm`. Nobody lives in the Southernmost in the built world, so the tests PLANT a move.
FALSIFIERS: someone who moves into snapped or oscillating ground is unhurt; someone placed there from the start worsens without moving; locked ground
harms; the harm falls twice for one arrival; a second leg inside the ground hides the arrival; the harm cites another journey than the one that
brought him; a man whose last place was razed seasons ago is spared; who stands with him holds him whole."""
from __future__ import annotations

from dataclasses import replace

from ..boot.realm import build_realm
from ..data import tensions
from ..data.matrix import Step
from ..loop.driver import SeasonDriver, mint_token
from ..seam.contest import Resolution
from ..state.carriers import Act, Rung, Site, Tenure
from ..state.world import WriteClass


def _world():
    w = build_realm(0, tensions=False)
    w.fixtures = w.fixtures.sweep("illness_rate", 0.0).sweep("age_step", 0.0)
    ground = {s.kind: s.rung for s in w.sites.values() if s.kind.endswith("_ground")}
    who = sorted(p for p, x in w.persons.items() if not x.is_cohort)[:3]
    return w, ground, who


def _move(w, pid, rung):
    """End the person's `contain` edge now and open one at `rung`, as a journey does."""
    for t in w.tenures:
        if t.kind == "contain" and t.live and t.subject == pid:
            t.until = w.tick
    w.add_tenure(Tenure(f"t_{pid}_to_{rung}_{w.tick}", pid, rung, "contain", w.tick))
    w.discard_caches()


def _barrier(w, d):
    w.tick += 1
    with tensions.deck_replaced(()):
        d.matter(mint_token(w, WriteClass.MATTER), [])


def test_an_arrival_in_broken_ground_costs_one_band_once_and_locked_ground_none():
    w, ground, (a, b, c) = _world()
    assert {"snapped_ground", "oscillating_ground", "locked_ground"} <= set(ground)
    w.sites["s_probe_territory"] = Site("s_probe_territory", "terr_T15", "oscillating_ground", 1000)      # what the `wound:` row becomes at SPR-1
    d = SeasonDriver(w)
    before = {p: w.persons[p].body for p in (a, b, c)}
    w.step = Step.RESOLVE
    ride = lambda verb: d._fold(w, mint_token(w, WriteClass.ACTS), Act(id=f"probe_{verb}", actor=a, verb=verb, payload={"to": ground["snapped_ground"]}), Resolution("Success", {}))
    came = ride("move")
    road = w.persons[a].under_way                          # v17 M.D1: a journey takes the days of its road
    w.persons[a].under_way, d.day = replace(road, until=(w.tick, 90)), 90
    came += d.arrivals(mint_token(w, WriteClass.ACTS))
    came += ride("migrate")
    assert [e.kind for e in came] == ["travel.set_out", "travel.moved", "residence.changed"]      # he goes, and settles where he then stands: one leg
    w.log.extend(came)
    w.rungs["h_probe"] = Rung("h_probe", "hearth")
    w.add_tenure(Tenure("t_h_probe", "h_probe", ground["oscillating_ground"], "contain", 0))
    _move(w, b, ground["oscillating_ground"])
    _move(w, b, "h_probe")                                 # a second leg, inside the ground he has just come into
    _move(w, c, ground["locked_ground"])
    _barrier(w, d)
    (hurt,) = [e for e in w.log if e.kind == "body.changed" and any(x.subject == a for x in e.changes)]
    assert hurt.causes == [came[1].id], "the harm cites his arrival, not his setting out"
    floors = sorted(w.fixtures.get("band_floors")["body"].values())
    for p in (a, b):
        assert w.persons[p].body == max(f for f in floors if f <= before[p]) - 1, p
        told = [o.value for e in w.log for o in e.observed or () if (o.subject, o.predicate) == (p, "body")]
        assert told and told[-1] == w.persons[p].body, "who stands with him learns he is hurt"
    assert w.persons[c].body == before[c], "locked ground does no harm, though the territory around it trembles"
    after = {p: w.persons[p].body for p in (a, b)}
    _barrier(w, d)
    assert all(w.persons[p].body == after[p] for p in (a, b)), "once per arrival; the season he arrived hurt was not whole"
    _barrier(w, d)
    assert all(w.persons[p].body > after[p] for p in (a, b)), "a whole season without a new hurt mends a step"


def test_one_placed_there_from_the_start_is_not_harmed():
    w, ground, (a, _, _) = _world()
    d = SeasonDriver(w)
    for t in w.tenures:                                    # the world is made with the man there: no edge he left
        if t.kind == "contain" and t.live and t.subject == a:
            t.object = ground["snapped_ground"]
    w.discard_caches()
    was = w.persons[a].body
    _barrier(w, d)
    assert w.persons[a].body == was


def test_a_man_whose_last_place_was_razed_long_since_is_harmed_as_anyone_is():
    w, ground, (a, _, _) = _world()
    d = SeasonDriver(w)
    for t in w.tenures:                                    # a razing closes his edge and opens none
        if t.kind == "contain" and t.live and t.subject == a:
            t.until = w.tick
    w.tick += 2
    was = w.persons[a].body
    _move(w, a, ground["snapped_ground"])
    _barrier(w, d)
    assert w.persons[a].body < was
