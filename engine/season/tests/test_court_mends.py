"""Workplan v19, COURT MENDS: what a run of the courts showed. Hand-built worlds, the real owners."""

from __future__ import annotations

from ..data.arrangements import ARRANGEMENTS
from ..queries import world_q
from ..seam.wrappers import sigma
from ..state.carriers import Record
from .test_u7_remit import DUKE, JUDGE, PARTY, _move, _world

BRINGER = "p_low"


def _charged(accuser):
    """`PARTY` is charged by `accuser`, who stands with them, and the matter waits on the docket."""
    w, d = _world(**JUDGE)
    w.records["case"] = Record("case", "S", "case", subject_matter={"terms": PARTY, "charge": None, "arrangement": "legal_trial", "accuser": accuser}, stages=[])
    w.docket.append({"date": None, "matter": PARTY, world_q.DOCKET_ARRANGEMENT: "legal_trial", world_q.DOCKET_PETITION: None, world_q.DOCKET_CASE: "case"})
    _move(w, accuser, world_q.place_of(w, PARTY)) if accuser != DUKE else None
    return w, d


def test_a_judge_who_brought_the_charge_waits_for_another_judge_only_while_one_stands_there(monkeypatch):
    w, _ = _charged(DUKE)
    for name, stand_in in (("judging_set", lambda *a: [DUKE, BRINGER]), ("may_determine", lambda *a: True), ("sits_over", lambda *a: True),
                           ("bench_seats", lambda *a: [w.offices["off_duke"]])):
        monkeypatch.setattr(world_q, name, stand_in)
    monkeypatch.setattr(world_q, "bench_present", lambda w_, judges, matter: list(judges))
    another_there = world_q._room_allows(w, DUKE, PARTY)
    monkeypatch.setattr(world_q, "bench_present", lambda w_, judges, matter: [DUKE])
    assert another_there is False and world_q._room_allows(w, DUKE, PARTY) is True


def test_nobody_is_spoken_to_at_a_court_from_another_town():
    import pytest
    from .test_sentence import _another_town
    w, _ = _charged(BRINGER)
    row = ARRANGEMENTS["legal_trial"]
    say = lambda: sigma.proceeding_input(w, [DUKE, PARTY], verb="speak", subject=PARTY, topic=PARTY, effort=1, row=row, form="full")
    say()                                                   # CONTROL: both stand in the court's town
    _move(w, PARTY, _another_town(w))
    w.docket[0][world_q.DOCKET_VENUE] = "S"
    with pytest.raises(ValueError, match=r"refused\[absent\]"):
        say()
