"""B38.14 (`20_NARRATIVE_D` edit 1): a faction may declare the affiliation poles its creed stands on
(`rosters.yaml: factions.creed.poles`); `world_q.engaged_poles` joins them to its goal pairs and
`person_q.opinion_terms`' affiliation term reads them. No shipped faction declares one, so every reading is the goal pairs'."""
from __future__ import annotations

import pytest

from ..data import rosters as R
from ..gaps import Unspecified
from ..queries import person_q as PQ
from ..queries import world_q
from . import test_in70_opinion_at_read as T

CHURCH_NAME, POLE = "Church of Solmund", T.POLE


def _planted(monkeypatch, poles):
    monkeypatch.setitem(R.FACTION_CREED, "poles", poles)


def test_no_creed_key_reproduces_base(monkeypatch):
    base = {n: world_q.engaged_poles(n) for n in R.FACTIONS}
    _planted(monkeypatch, {})
    assert {n: world_q.engaged_poles(n) for n in R.FACTIONS} == base
    monkeypatch.delitem(R.FACTION_CREED, "poles", raising=False)
    assert {n: world_q.engaged_poles(n) for n in R.FACTIONS} == base
    w = T._world({"h": {"pursuits": {"honour": 1.0}, "conviction": {POLE: PQ.AFFILIATION_CEILING}}})
    before = {n: world_q.opinion_of(w, w.persons["h"], R.faction_prop_id(n)) for n in R.FACTIONS}
    _planted(monkeypatch, {})
    assert before == {n: world_q.opinion_of(w, w.persons["h"], R.faction_prop_id(n)) for n in R.FACTIONS}
    assert len(base) >= 5


def test_creed_gives_the_conviction_term_a_nonzero_value(monkeypatch):
    _planted(monkeypatch, {"Schoenland": {POLE: 1}})
    assert world_q.engaged_poles("Schoenland") == ((POLE, 1),)
    w = T._world({"h": {"pursuits": {"honour": 1.0}, "conviction": {POLE: PQ.AFFILIATION_CEILING}}})
    _c, aff, _r = PQ.opinion_terms(w.persons["h"], {}, world_q.engaged_poles("Schoenland"), ())
    assert aff == 1.0
    # a pole already among the goal pairs is not added twice
    church_goals = world_q.engaged_poles(CHURCH_NAME)
    _planted(monkeypatch, {CHURCH_NAME: dict(church_goals)})
    assert world_q.engaged_poles(CHURCH_NAME) == church_goals


def test_moving_a_members_conviction_moves_his_creed_row(monkeypatch):
    """Gate 4, the second half: the creed is read by the faction's key alone; the first half (rename every faction) is not observed here.
    The pole is the data's, not a name in code."""
    _planted(monkeypatch, {"Schoenland": {POLE: -1}})
    w = T._world({"lo": {"pursuits": {"honour": 1.0}, "conviction": {POLE: 0}},
                  "hi": {"pursuits": {"honour": 1.0}, "conviction": {POLE: PQ.AFFILIATION_CEILING}}})
    eng = world_q.engaged_poles("Schoenland")
    assert PQ.opinion_terms(w.persons["lo"], {}, eng, ())[1] == 0.0
    assert PQ.opinion_terms(w.persons["hi"], {}, eng, ())[1] == -1.0


@pytest.mark.parametrize("bad", [{"Schoenland": {POLE: 2}}, {"Schoenland": {POLE: 0}}, {"Schoenland": {POLE: True}},
                                 {"Schoenland": {"not_an_affiliation": 1}}, {"Nowhere": {POLE: 1}}, {"Schoenland": [POLE]}])
def test_creed_value_outside_two_signs_is_refused_at_load(bad):
    with pytest.raises(Unspecified):
        R._check_creed({"mood": "OUGHT", "predicate": "p", "poles": bad})
