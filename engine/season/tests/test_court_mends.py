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


def _seats(w):
    inp, _ = sigma.proceeding_input(w, [DUKE, PARTY], verb="determine", subject=PARTY, topic=PARTY, effort=1, row=ARRANGEMENTS["legal_trial"], form="full")
    return {p.id: (p.side, p.decides) for p in inp.room}


def test_the_one_who_brought_the_charge_accuses_and_the_judge_only_decides():
    w, _ = _charged(BRINGER)
    seats = _seats(w)
    assert seats[BRINGER][0] == "for" and seats[DUKE] == (None, True) and seats[PARTY][0] == "against", seats


def test_a_judge_who_brought_the_charge_does_not_judge_it_where_another_lawful_judge_can(monkeypatch):
    w, _ = _charged(DUKE)
    reader = __import__("engine.season.queries.world_q", fromlist=["WorldReader"]).WorldReader
    monkeypatch.setattr(world_q, "judging_set", lambda *a, **k: [DUKE])
    alone = reader(w, DUKE, False, "off_duke", "determine").read(PARTY, "bench:off_duke")
    monkeypatch.setattr(world_q, "judging_set", lambda *a, **k: [DUKE, BRINGER])
    assert alone is True and reader(w, DUKE, False, "off_duke", "determine").read(PARTY, "bench:off_duke") is False


def test_a_case_nobody_has_spoken_to_is_turned_away_before_anybody_sits():
    from ..data.requires import BROUGHT_KEY
    from .test_u7_remit import _determine, _fold
    w, d = _charged(BRINGER)
    out = _fold(w, d, _determine("dt", **{BROUGHT_KEY: True}))
    assert [e.kind for e in out] == ["determine.refused"] and not any(e.ending for e in out), [(e.kind, e.ending) for e in out]


def test_to_argue_is_to_open_with_an_argument():
    """A speaker who would rest is shown no rest on their opening turn; CONTROL: in any other sitting they may."""
    from dataclasses import replace
    from engine.season.queries.inputs import Choice
    proceeding = sigma._proceeding_module()
    w, _ = _charged(BRINGER)
    row = ARRANGEMENTS["conversation"]

    def first(opens):
        inp, _ = sigma.proceeding_input(w, [DUKE, PARTY], verb="argue", subject=PARTY, topic=PARTY, effort=1, row=row, form="full")
        assert inp.opens
        rest_first = lambda view, me: next((Choice(o.move, o.ground, o.item, o.relation) for o in view.options if o.move == "rest"),
                                           Choice(view.options[0].move, view.options[0].ground, view.options[0].item, view.options[0].relation))
        from ..state.ids import draw_factory
        out = proceeding.proceed(replace(inp, opens=opens), draw_factory(1, lambda: 0)(DUKE, "t"), decide=rest_first)
        return next(b.move for b in out.beats if b.mover == DUKE)

    assert first(False) == "rest" and first(True) != "rest"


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


def test_whoever_rules_is_always_in_the_room(monkeypatch):
    """Where the bench offers another judge first, or not the determiner at all, the determiner still sits and presides."""
    w, _ = _charged(BRINGER)
    monkeypatch.setattr(sigma, "_bench_of", lambda *a, **k: ["p_other"])
    seats = _seats(w)
    assert seats[DUKE] == (None, True), seats
