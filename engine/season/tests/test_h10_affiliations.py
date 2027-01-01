"""IN-08 H10 (`workplans/valoria_master_workplan_v9_part5.md`) -- the affiliation roster, the
`incompatible` half-matrix and `Person.conviction`.

The refusals and the load, each an executed test (the derived `confliction(p)` Query and its two tests were deleted at v16 R02.ch: no engine caller):
  * a planted `incompatible` with an unrostered pair (and a self-pair, a pair keyed twice, a table
    with no `true`) -> the loader refuses;
  * `(Person, conviction)` is written only where its `write_matrix.yaml` row admits it: WITNESS's
    token is refused under S9.3 and MATTER's under S3-L4, while the row's RESOLVE cell admits;
  * the world builder fills the field on every cast person, through the one validator.
"""
from __future__ import annotations

import importlib.util
import itertools
import os

import pytest

from engine.season.data import affiliations as A
from engine.season.data import cast
from engine.season.data.matrix import Step, WriteClass
from engine.season.data.rosters import AFFILIATIONS
from engine.season.gaps import Forbidden, Unspecified
from engine.season.harness import probes as P
from engine.season.loop.driver import mint_token
from engine.substrate.descriptors import AFFILIATION_CEILING, AFFILIATION_FLOOR

_FULL = AFFILIATION_CEILING


def _pairs(value):
    """Every rostered unordered pair whose shipped cell reads `value` (True, False or None)."""
    from engine.season.data.rosters import table
    cells = table("incompatible")
    return [(a, b) for a, row in cells.items() for b, v in row.items() if v is value]


def _complete(held: dict) -> dict:
    """`held`, plus each concern it leaves unmet at 0 on that concern's first member: a planted row
    must pass `cast.conviction_of`'s concern refusal (v9 IN-64), and a 0 -- a considered rejection,
    IN-63 -- strains nothing, so the planted pair alone is what loads."""
    from engine.substrate.descriptors import AFFILIATION_CONCERNS
    out = dict(held)
    for members in AFFILIATION_CONCERNS.values():
        if not any(m in out for m in members):
            out[members[0]] = 0
    return out


def _check_h10_loader_refuses_an_unrostered_pair():
    good = next(iter(sorted(AFFILIATIONS)))
    with pytest.raises(Forbidden):
        A._load_incompatible({good: {"altonian_theocracy": True}})
    with pytest.raises(Forbidden):
        A._load_incompatible({"altonian_theocracy": {good: True}})


def _check_h10_loader_refuses_a_self_pair_a_double_key_and_an_inert_table():
    a, b = sorted(AFFILIATIONS)[:2]
    with pytest.raises(Forbidden):
        A._load_incompatible({a: {a: True}})
    with pytest.raises(Forbidden):
        A._load_incompatible({a: {b: True}, b: {a: True}})
    with pytest.raises(Forbidden):
        A._load_incompatible({a: {b: False}})
    with pytest.raises(Forbidden):
        A._load_incompatible({a: {b: 1}})
    assert A._load_incompatible({a: {b: True}}) == frozenset({frozenset((a, b))})


def test_h10_shipped_half_matrix_is_whole_and_loads():
    """Every unordered rostered pair is keyed once (none left unconsidered), and at least one
    strains -- so the falsifier below has a pair to plant."""
    keyed = {frozenset(p) for v in (True, False, None) for p in _pairs(v)}
    every = {frozenset(p) for p in itertools.combinations(sorted(AFFILIATIONS), 2)}
    assert keyed == every, sorted(map(sorted, every ^ keyed))
    assert A.INCOMPATIBLE == {frozenset(p) for p in _pairs(True)} and A.INCOMPATIBLE


def _check_h10_intensity_and_name_are_refused_off_the_roster_and_scale():
    a = sorted(AFFILIATIONS)[0]
    for bad in (_FULL + 1, AFFILIATION_FLOOR - 1, 2.5, True, "5"):
        with pytest.raises(Unspecified):
            cast.conviction_of({"affiliations": {a: bad}})
    with pytest.raises(Unspecified):
        cast.conviction_of({"affiliations": {"threadwork": 3}})
    assert cast.conviction_of({"affiliations": _complete({a: 0})})[a] == 0   # IN-63: a zero is held
    assert cast.conviction_of({}) == {}


def test_h10_witness_and_matter_cannot_write_conviction_and_resolve_can():
    """`(Person, conviction)` is reachable only through its row's RESOLVE cell. WITNESS's token is
    refused under S9.3 (WITNESS NEVER TOUCHES A BELIEF) and MATTER's under S3-L4 -- each by its own
    law, not the generic unmarked-cell fallback -- and the row admits an ACTS write at RESOLVE."""
    w = P.tiny_world()
    pid = next(iter(w.persons))
    for step, cls, law in ((Step.WITNESS, WriteClass.INTERIOR, "S9.3"),
                           (Step.MATTER, WriteClass.MATTER, "S3-L4")):
        w.step = step
        with pytest.raises(Forbidden) as exc:
            w.write("conviction", mint_token(w, cls), lambda: None,
                    record_kind="Person", fieldname="conviction", driver="Act")
        assert exc.value.where == law, (step, exc.value.where)
    w.step = Step.RESOLVE
    a = sorted(AFFILIATIONS)[0]
    w.write("conviction", mint_token(w, WriteClass.ACTS),
            lambda: w.persons[pid].conviction.update({a: 1}),
            record_kind="Person", fieldname="conviction", driver="Act")
    assert w.persons[pid].conviction == {a: 1}


def test_h10_world_builder_fills_conviction_from_the_authored_row(monkeypatch):
    """The field is FILLED, not merely declared. Every registry row carries `affiliations:` since v9
    IN-64 (ED-IN-0293, authored at `4e942bac`), so a non-empty fill alone would not tell this test's
    planted vector from the authored one. So the row source is planted: every cast row's
    affiliations are REPLACED by one strained pair at full intensity (each other concern met at 0,
    which strains nothing), and every person the builder seeded from a row must carry exactly that
    vector."""
    from engine.season.boot.realm import build_realm
    a, b = _pairs(True)[0]
    planted = _complete({a: _FULL, b: _FULL})
    real_row = cast.row

    def _row(cid):
        r = real_row(cid)
        return None if r is None else {**r, "affiliations": dict(planted)}

    monkeypatch.setattr(cast, "row", _row)
    w = build_realm(0)
    # a COHORT is not a cast row: its conviction is `cohorts.yaml`'s authored one (CR-107, B11F1.04), read by another owner, so the
    # planted cast row must not reach it, and the cast rows' fill is read over the persons that are not cohorts
    raised = [pid for pid in w.persons if pid.startswith("p_of_")]      # nor is one raised to a post before the game began (ED-SE-0119): they hold what the people they come from hold
    filled = [pid for pid, p in w.persons.items() if p.conviction and not p.is_cohort and pid not in raised]
    assert filled, "the builder filled no person's conviction from the planted rows"
    for pid in filled:
        assert w.persons[pid].conviction == planted, pid
    cohorts = [p for p in w.persons.values() if p.is_cohort and p.conviction]
    assert cohorts and all(p.conviction != planted for p in cohorts), "a cohort's conviction is its own authored row, not a cast row"


def _check_h10_exporter_refuses_an_unbounded_or_open_scale():
    path = os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools", "export_descriptors.py")
    spec = importlib.util.spec_from_file_location("_export_descriptors_h10", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    names = ["a", "b"]
    # v9 IN-64: the block also requires `concerns`; every arm carries a lawful one, so each refusal
    # below is the scale's or the count's, not a missing `concerns`.
    concerns = {"x": ["a"]}
    assert mod._affiliation_roster({"affiliation_roster": {"names": names, "scale": "0-5",
                                                           "concerns": concerns}})[
        "scale"] == {"floor": 0, "ceiling": 5}
    for scale in (None, "0-5+", "5-0", "0-1.5"):
        with pytest.raises(SystemExit):
            mod._affiliation_roster({"affiliation_roster": {"names": names, "scale": scale,
                                                            "concerns": concerns}})
    with pytest.raises(SystemExit):
        mod._affiliation_roster({"affiliation_roster": {"names": names, "count": 3, "scale": "0-5",
                                                        "concerns": concerns}})


def test_h10_the_loaders_refuse_every_planted_affiliation_defect():
    """The affiliation loaders and exporter refuse every bad pair, name, intensity and scale."""
    cases = []
    cases.append(("h10_loader_refuses_an_unrostered_pair", lambda m, sub: _check_h10_loader_refuses_an_unrostered_pair()))
    cases.append(("h10_loader_refuses_a_self_pair_a_double_key_and_an_inert_table", lambda m, sub: _check_h10_loader_refuses_a_self_pair_a_double_key_and_an_inert_table()))
    cases.append(("h10_intensity_and_name_are_refused_off_the_roster_and_scale", lambda m, sub: _check_h10_intensity_and_name_are_refused_off_the_roster_and_scale()))
    cases.append(("h10_exporter_refuses_an_unbounded_or_open_scale", lambda m, sub: _check_h10_exporter_refuses_an_unbounded_or_open_scale()))
    failures = []
    for n, (label, case) in enumerate(cases):
        try:
            sub = None
            case(None, sub)
        except (Exception, SystemExit, pytest.fail.Exception) as e:
            failures.append(f"{label}: {type(e).__name__}: {e}")
    assert not failures, failures
