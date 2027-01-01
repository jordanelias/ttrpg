"""v17 NEWS/1: four small corrections (W5). (1) a lossy copy of a condition never passes `condition_scale`; (2) an account does not report an army roll taken up; (3) the person interviewed is not handed
the asker's own claim; (4) a brilliant forgery is harder to find than a good one."""

from __future__ import annotations

import pytest

from types import SimpleNamespace

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import TOLD_ON_KINDS, forge_quality_at
from ..data.verbs import SAID_KEY
from ..harness import probes as P
from ..loop.effects_information import _eff_create_record
from ..loop.witness import _told_value
from ..queries.person_q import lie_said_of
from ..seam.contest import Resolution
from ..state.carriers import Act, Claim, Said

CEIL = DEFAULT_FIXTURES.get("condition_scale")


def _said():
    return Said("Hh", "condition:granary", 900, 1.0, ())


def _case_a_half_good_look_at_condition_900_never_reports_above_the_scale():
    w = P.tiny_world()
    seen = []
    for i in range(100):
        e = SimpleNamespace(degree="Partial", id=f"e{i}", kind="news.told")
        seen.append(_told_value(w, "p_low", e, _said()))
    assert len(seen) == 100 and max(seen) <= CEIL, max(seen)
    assert any(v != 900 for v in seen), "nothing drifted: the bound is untested"
    w.persons["p_low"].ledger.append(Claim("c_old", "p_low", "Hh", "condition:granary", 200, 0, "firsthand", 1, "own"))
    e = SimpleNamespace(degree="Partial", id="e_again", kind="finding.made")
    assert _told_value(w, "p_low", e, _said()) == 900 and _told_value(w, "p_low", e, _said(), look=True) > 400, "told, he who looked before hears what is said and not his own old figure (LIES); a half-good look shows him what is there, not what he saw last time"
    w.persons["p_low"].ledger[-1] = Claim("c_same", "p_low", "Hh", "condition:granary", 900, 0, "firsthand", 1, "own")
    assert _told_value(w, "p_low", e, _said(), look=True) == 900, "a half-good look unsettled a figure he knew and that had not changed"
    lies = {held: [s.value for s in lie_said_of([Claim("c", "p_low", "Hh", "condition:granary", held, 0, "firsthand", 1, "own")], "Hh", DEFAULT_FIXTURES)] for held in (500, 900, CEIL)}
    assert max(map(max, lies.values())) <= CEIL and CEIL not in lies[CEIL] and len(lies[500]) == 2, lies


def _case_a_half_good_account_of_condition_900_never_reports_above_the_scale():
    w = P.tiny_world()
    res = Resolution("Partial", {})
    values = []
    for i in range(100):
        a = Act(id=f"acc{i}", actor="p_low", verb="create_record", payload={"subject": "Hh", SAID_KEY: _said()})
        change = _eff_create_record(w, a, res)
        change.apply()
        values.append(w.records[f"rec:{a.id}"].subject_matter["said"]["value"])
    assert max(values) <= CEIL and any(v != 900 for v in values), (max(values), set(values))


def test_a_half_good_reading_never_reports_above_the_scale():
    """A half-good look or account of a condition of 900 never reports above the scale."""
    failures = []
    try:
        _case_a_half_good_look_at_condition_900_never_reports_above_the_scale()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_half_good_look_at_condition_900_never_reports_above_the_scale", str(e)))
    try:
        _case_a_half_good_account_of_condition_900_never_reports_above_the_scale()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_half_good_account_of_condition_900_never_reports_above_the_scale", str(e)))
    assert not failures, failures


def test_an_account_earns_record_created_and_no_army_roll():
    w = P.tiny_world()
    a = Act(id="acc", actor="p_low", verb="create_record", payload={"subject": "Hh", SAID_KEY: _said()})
    change = _eff_create_record(w, a, Resolution("Success", {}))
    assert {s.earns for s in change.subjects if s.earns} == {"record.created"}, change.subjects


def test_the_person_interviewed_is_not_handed_the_askers_claim():
    assert "interview.disclosed" not in TOLD_ON_KINDS and "proposition.believed" in TOLD_ON_KINDS


def test_an_overwhelming_forgery_is_harder_to_find_than_a_sound_one():
    assert forge_quality_at("Overwhelming") > forge_quality_at("Success") > forge_quality_at("Partial")
