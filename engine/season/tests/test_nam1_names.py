"""NAM-1 (W02): a person individuated in play takes the heritage of the crowd living where they are minted, and a name of
that heritage drawn on (world seed, person id). `loop/census.py::_individuate`; the lists are
`references/names_by_heritage.yaml`."""
from __future__ import annotations

from engine.substrate.descriptors import HERITAGES

from ..boot.realm import build_realm
from ..data import files
from ..data.rosters import load_yaml
from ..loop import census
from ..state.carriers import generated_attributes

# S-007 holds two crowds of weight 2, northern (`cohort_set_s_007`) and altonian (`..._altonian`): the tie goes to the
# first by id. S-004 holds northern only.
TIED, NORTHERN = "set_s_007", "set_s_004"


def _mint(at: str, seed: int = 0, pid: str = "p_nam1", w=None):
    w = w or build_realm(seed)
    assert pid not in w.persons
    census._individuate(w, pid, at)
    return w.persons[pid]


def _lists(heritage: str) -> dict:
    return census.name_lists()[heritage]


def test_a_minted_person_is_named_from_the_crowd_living_there():
    w = build_realm(0)
    p = _mint(TIED, w=w)
    assert p.id == "p_nam1", "the id is kept"
    assert p.heritage == w.persons["cohort_set_s_007"].heritage == "northern_einhir"
    given, family = p.name.split(" ", 1)
    assert given in _lists(p.heritage)["given"] and family in _lists(p.heritage)["family"]


def test_the_heavier_crowd_wins():
    w = build_realm(0)
    w.persons["cohort_set_s_007_altonian"].weight += 1
    p = _mint(TIED, w=w)
    assert p.heritage == "altonian"
    assert p.name.split(" ", 1)[0] in _lists("altonian")["given"]


def test_a_person_minted_under_a_settlement_takes_that_settlements_crowd():
    w = build_realm(0)
    under = next(r for r, rung in w.rungs.items() if rung.kind == "community" and census.parent_of(w, r) == NORTHERN)
    assert _mint(under, w=w).heritage == "northern_einhir"


def test_two_runs_of_one_seed_give_one_name_and_the_draw_reads_seed_and_id():
    assert _mint(NORTHERN).name == _mint(NORTHERN).name
    names = {(seed, pid): _mint(NORTHERN, seed=seed, pid=pid).name
             for seed in (0, 1) for pid in ("p_a", "p_b", "p_c")}
    assert len(set(names.values())) > 1
    assert any(names[0, p] != names[1, p] for p in ("p_a", "p_b", "p_c"))


def test_the_name_draw_is_its_own_stream(monkeypatch):
    before = _mint(NORTHERN)
    lists = {h: {k: list(v) for k, v in row.items()} for h, row in census.name_lists().items()}
    lists["northern_einhir"]["family"].append("Added")
    monkeypatch.setattr(census, "name_lists", lambda: lists)
    after = _mint(NORTHERN)
    assert after.name.split(" ", 1)[0] == before.name.split(" ", 1)[0], "a longer family list moved the given name"
    assert after.attributes == before.attributes == generated_attributes(
        0, "p_nam1", build_realm(0).fixtures.get("generated_attribute_range"))


def test_the_lists_cover_the_five_heritages_and_name_none_of_the_cast():
    lists = census.name_lists()
    assert set(lists) == set(HERITAGES)
    roster = load_yaml((files.PACKAGE_DIR / "npcs.yaml").read_text(encoding="utf-8"))["npcs"]
    taken = {word for r in roster for word in r["name"].split()}
    assert len(taken) > 46
    for heritage, row in lists.items():
        assert len(row["given"]) >= 30 and len(row["family"]) >= 20, heritage
        assert not taken & set(row["given"] + row["family"]), heritage
