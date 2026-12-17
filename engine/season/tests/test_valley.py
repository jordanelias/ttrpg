"""B12c.28 / B12c.29 -- THE VALLEY (`harness/valley.py`, `valley.yaml`): the loader's refusals, the scenario's three readings and its row of
`scenarios.SCENARIOS`, each run at two seasons (the source says twelve; A-114). Game-state tests, lane `se`: they observe the world the loader
builds, the hash the run ends on and the ending the one loop returns.

`test_hoard_and_relieve_end_differently_or_the_finding_is_reported` does not fail on one hash: a player's choice changing nothing
is the FINDING, reported (a `UserWarning` naming the seeds), and the test asserts that it compared all three seeds.
"""
from __future__ import annotations

import warnings

import pytest
import yaml

from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.decision.sheet import take_ranked
from engine.season.gaps import Unspecified
from engine.season.harness import scenarios as SC, valley as V
from engine.season.loop.effects import EFFECTS
from engine.season.state.carriers import Act

SEEDS = (0, 1, 2)
SEASONS = 2


@pytest.fixture(autouse=True)
def _held_after_two(monkeypatch):
    """`HELD_SEASONS` planted at 2 so a `held` ending is reachable inside the run these tests can afford."""
    monkeypatch.setattr(V, "HELD_SEASONS", 2)


def _text(mutate=None) -> str:
    doc = yaml.safe_load(V.VALLEY_YAML.read_text(encoding="utf-8"))
    if mutate is not None:
        mutate(doc)
    return yaml.safe_dump(doc, sort_keys=False)


def test_auto_twice_gives_one_hash():
    a, b = V.run(SEASONS, 0), V.run(SEASONS, 0)
    assert a["series"] and len(a["series"]) == len(b["series"]) == SEASONS   # it ran, so the equality is over a played world
    assert a["hash"] == b["hash"]
    assert V.run(SEASONS, 1)["hash"] != a["hash"]                            # the control's control: the seed reaches the hash


def test_valley_yaml_refuses_a_site_kind_the_roster_lacks():
    with pytest.raises(Unspecified, match="quay"):
        V.rows(_text(lambda d: d["settlements"][1].update(sites=["quay"])))
    with pytest.raises(Unspecified, match="quay"):
        V.build(0, DEFAULT_FIXTURES, text=_text(lambda d: d["settlements"][1].update(sites=["quay"])))
    assert V.rows(_text())["settlements"][1]["sites"] == ["harbour"]         # control: the shipped kinds load


def test_valley_yaml_admits_the_story_keys_and_refuses_an_unknown_one():
    def story(d):
        d["persons"][1]["age_years"] = 40
        d["seats"][0]["conferral"] = "inheritance"
        d["seats"][0]["sworn_to"] = "off_bench"
        d["seats"].append({"id": "off_bench", "rung": "terr_valley", "remit": ["issue"], "holders": ["p_reeve", "p_miller"],
                           "lives": "set_field"})
    loaded = V.rows(_text(story))                                            # all four admitted by the loader
    assert loaded["persons"][1]["age_years"] == 40 and loaded["seats"][0]["sworn_to"] == "off_bench"
    assert loaded["seats"][1]["holders"] == ["p_reeve", "p_miller"] and loaded["seats"][0]["conferral"] == "inheritance"
    with pytest.raises(Unspecified, match="B37"):                            # `age_years` is admitted and refused at build, naming the writer
        V.build(0, DEFAULT_FIXTURES, text=_text(story))

    def seats_only(d):                                                       # the same keys minus `age_years`: they build, and write what they say
        story(d)
        del d["persons"][1]["age_years"]
    w = V.build(0, DEFAULT_FIXTURES, text=_text(seats_only))
    assert w.offices["off_steward"].conferral == "inheritance"
    assert {t.subject for t in w.tenures if t.kind == "hold" and t.object == "off_bench"} == {"p_reeve", "p_miller"}
    assert any(t.kind == "oblige" and t.subject == "p_steward" and t.object == "off_bench" for t in w.tenures)
    with pytest.raises(Unspecified, match="allegiance"):
        V.rows(_text(lambda d: d["seats"][0].update(allegiance="x")))
    with pytest.raises(Unspecified, match="mayor"):
        V.rows(_text(lambda d: d.update(mayor={"id": "x"})))
    w = V.build(0, DEFAULT_FIXTURES)                                         # control: the file without the keys loads unchanged
    assert w.offices["off_steward"].conferral is None
    assert sum(1 for t in w.tenures if t.kind == "oblige" and t.object == "off_steward") == 2


def test_hoard_and_relieve_end_differently_or_the_finding_is_reported():
    compared, same = 0, []
    for seed in SEEDS:
        out = {}
        for name in ("hoard", "relieve"):
            kept: list = []
            out[name] = V.run(SEASONS, seed, V.policy(name, lambda: kept[0]), on_build=kept.append)
        assert out["hoard"]["series"] and out["relieve"]["series"]
        compared += 1
        if out["hoard"]["hash"] == out["relieve"]["hash"]:
            same.append(seed)
    assert compared == len(SEEDS)                                            # it asserted over all three seeds
    if same:
        warnings.warn(f"FINDING: hoard and relieve give ONE hash at seeds {same}; at those seeds a player's choice changes nothing", UserWarning)


# --- B12c.29: the valley is a row of the scenario registry ------------------------------------------------------------------------

def test_valley_runs_through_the_one_loop():
    row = SC.SCENARIOS["valley"]
    assert row.build is V.build and row.ending is V.ending and row.verbs is None and row.role == "settlements.subsist"
    assert row.seat(row.build(0)) == V.STEWARD and row.kinds == V.KINDS
    a, b = V.run(SEASONS, 0), SC.run("valley", 0, SEASONS)
    assert a["hash"] == b["hash"] and a["seasons"] == b["seasons"] == SEASONS    # `valley.run` IS `scenarios.run`, its loop deleted
    assert a["seat_deliberations"] > 0 and all(s["sheet"] is not None for s in a["series"])
    assert all(s["acts"] for s in a["series"])                                    # each season's acts are read back from the log
    kept: list = []
    hoard = V.run(SEASONS, 0, V.policy("hoard", lambda: kept[0]), on_build=kept.append)
    assert hoard["hash"] != a["hash"]                                             # the pick handed to `run` reaches the one loop


def _release_in_season_one(built: list):
    """A planted pick: `take_ranked`, and in the steward's first deliberation of season 1 he RELEASES his seat (`release`, run through its own effect as the fold
    would: no candidate of his is formed on it, so a pick could not choose one)."""
    done: list = []

    def pick(sheet_):
        w = built[0]
        if w.tick == 1 and not done:
            EFFECTS["release"](w, Act(id="planted_release", actor=V.STEWARD, verb="release", payload={"subject": V.SEAT})).apply()
            done.append(w.tick)
        return take_ranked(sheet_)
    pick.done = done
    return pick


def test_each_valley_ending_kind_is_reached_by_a_planted_policy(monkeypatch):
    reached = {}
    held = V.run(SEASONS, 0)                                                       # `HELD_SEASONS` planted at 2 (the fixture): the control policy holds it
    assert V.sheet(held["world"])["ending"] == held["ending"]                      # the sheet reads the one function
    reached[held["ending"]] = held["kind"]
    built: list = []
    plant = _release_in_season_one(built)
    out = V.run(SEASONS, 0, plant, on_build=built.append)                          # the steward releases his seat: `unseated`, which `held` would otherwise have beaten
    assert plant.done == [1] and not V.held_seat(out["world"])
    assert V.sheet(out["world"])["ending"] == out["ending"] == "unseated"
    reached[out["ending"]] = out["kind"]
    monkeypatch.setattr(V, "HELD_SEASONS", 12)                                     # `emptied` is not two seasons off: the seam's cohort dies in the fifth (B98.31: the loss is per head, so a weight-2 cohort dies later: the third before)
    kept: list = []
    gone = V.run(5, 0, V.policy("hoard", lambda: kept[0]), on_build=kept.append)
    assert V.sheet(gone["world"])["ending"] == gone["ending"] == "emptied"
    reached[gone["ending"]] = gone["kind"]
    capped = V.run(1, 0)                                                           # none of the three in one season: the count draws it
    assert V.sheet(capped["world"])["ending"] is None
    reached[capped["ending"]] = capped["kind"]
    assert reached == {"held": "won", "unseated": "lost", "emptied": "lost", "time": "drawn"} == V.KINDS


def test_valley_unreached_roles_match_the_entry_counts():
    row = SC.SCENARIOS["valley"]
    zero = None
    for seed in SEEDS:
        entries = SC.run("valley", seed, SEASONS)["entries"]
        if entries is None:            # CI runs Python 3.11, which has no `sys.monitoring`: the per-role counts are 3.12's (`aperture.monitoring_blocked`), so nothing is observed there
            pytest.skip("per-role entry counts need Python 3.12's sys.monitoring")
        assert entries[row.role] >= SEASONS               # the row's own role is entered every season of it
        none = {r for r, n in entries.items() if n == 0}
        zero = none if zero is None else zero & none
    assert row.unreached == zero and zero                                         # declared from the counts at seeds 0, 1, 2, and not empty
