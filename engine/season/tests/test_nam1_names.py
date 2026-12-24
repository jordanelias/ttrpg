"""NAM-1 (W02): a person individuated in play takes the heritage of the crowd living where they are minted, and a name of
that heritage drawn on (world seed, person id). `loop/census.py::_individuate`; the lists are
`references/names_by_heritage.yaml`."""
from __future__ import annotations

import pytest

from engine.substrate.descriptors import HERITAGES

from ..boot.realm import build_realm
from ..data import files
from ..data.rosters import load_yaml
from ..gaps import Unspecified
from ..loop import census
from ..state.containment import parent_of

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
    under = next(r for r, rung in w.rungs.items() if rung.kind == "community" and parent_of(w, r) == NORTHERN)
    assert _mint(under, w=w).heritage == "northern_einhir"


def test_two_runs_of_one_seed_give_one_name_and_the_draw_reads_seed_and_id():
    assert _mint(NORTHERN).name == _mint(NORTHERN).name
    names = {(seed, pid): _mint(NORTHERN, seed=seed, pid=pid).name
             for seed in (0, 1) for pid in ("p_a", "p_b", "p_c")}
    assert len(set(names.values())) > 1
    assert any(names[0, p] != names[1, p] for p in ("p_a", "p_b", "p_c"))
    assert len({names[0, p] for p in ("p_a", "p_b", "p_c")}) > 1, "the draw ignores the person id"


def test_a_longer_family_list_does_not_move_the_given_name(monkeypatch):
    before = _mint(NORTHERN)
    lists = {h: {k: list(v) for k, v in row.items()} for h, row in census.name_lists().items()}
    lists["northern_einhir"]["family"].append("Added")
    monkeypatch.setattr(census, "name_lists", lambda: lists)
    assert _mint(NORTHERN).name.split(" ", 1)[0] == before.name.split(" ", 1)[0]


def test_a_guard_says_nothing_of_where_he_stands():
    w = build_realm(0)
    assert w.persons["cohort_guard_off_king"].weight > w.persons["cohort_set_s_001"].weight
    assert _mint("set_s_001", w=w).heritage == "central_einhir"


def test_a_territory_asks_everything_under_it():
    assert _mint("terr_T6").heritage == "southern_einhir"


def test_the_walk_climbs_to_the_territory_and_no_higher():
    w = build_realm(0)
    w.persons["cohort_set_s_004"].heritage = None
    assert _mint(NORTHERN, w=w).heritage == "northern_einhir", "a town with no crowd of its own asks its territory"
    nobody = _mint("terr_T15", pid="p_nobody", w=w)
    assert nobody.heritage is None and nobody.name == "p_nobody"


def test_a_names_file_short_of_a_heritage_is_refused(monkeypatch, tmp_path):
    text = census.NAMES_YAML.read_text(encoding="utf-8")
    short = tmp_path / "names.yaml"
    short.write_text(text[:text.index("\nschoenlander:")], encoding="utf-8")
    monkeypatch.setattr(census, "NAMES_YAML", short)
    with pytest.raises(Unspecified):
        census.name_lists.__wrapped__()


def test_the_lists_cover_the_five_heritages_and_name_none_of_the_cast():
    lists = census.name_lists()
    assert set(lists) == set(HERITAGES)
    roster = load_yaml((files.PACKAGE_DIR / "npcs.yaml").read_text(encoding="utf-8"))["npcs"]
    taken = {word for r in roster for word in r["name"].split()}
    assert len(taken) > 46
    for heritage, row in lists.items():
        assert len(row["given"]) >= 30 and len(row["family"]) >= 20, heritage
        assert not taken & set(row["given"] + row["family"]), heritage
