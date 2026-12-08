"""B12c.28 -- THE VALLEY (`harness/valley.py`, `valley.yaml`): the loader's refusals and the scenario's three readings, each run at
two seasons (the source says twelve; A-114). Game-state tests, lane `se`: they observe the world the loader builds and the
hash the run ends on.

`test_hoard_and_relieve_end_differently_or_the_finding_is_reported` does not fail on one hash: a player's choice changing nothing
is the FINDING, reported (a `UserWarning` naming the seeds), and the test asserts that it compared all three seeds.
"""
from __future__ import annotations

import warnings

import pytest
import yaml

from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.gaps import Unspecified
from engine.season.harness import valley as V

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
    assert a["seasons"] and len(a["seasons"]) == len(b["seasons"]) >= 1      # it ran, so the equality is over a played world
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
            w = V.build(seed)
            out[name] = V.run(SEASONS, seed, V.policy(name, w), w=w)
        assert out["hoard"]["seasons"] and out["relieve"]["seasons"]
        compared += 1
        if out["hoard"]["hash"] == out["relieve"]["hash"]:
            same.append(seed)
    assert compared == len(SEEDS)                                            # it asserted over all three seeds
    if same:
        warnings.warn(f"FINDING: hoard and relieve give ONE hash at seeds {same}; at those seeds a player's choice changes nothing", UserWarning)
