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


def test_a_judge_who_brought_the_charge_does_not_judge_it_where_another_lawful_judge_can(monkeypatch):
    w, _ = _charged(DUKE)
    reader = __import__("engine.season.queries.world_q", fromlist=["WorldReader"]).WorldReader
    monkeypatch.setattr(world_q, "judging_set", lambda *a, **k: [DUKE])
    alone = reader(w, DUKE, False, "off_duke", "determine").read(PARTY, "bench:off_duke")
    monkeypatch.setattr(world_q, "judging_set", lambda *a, **k: [DUKE, BRINGER])
    assert alone is True and reader(w, DUKE, False, "off_duke", "determine").read(PARTY, "bench:off_duke") is False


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
