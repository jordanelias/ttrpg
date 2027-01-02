"""Workplan v19, COURT MENDS: what a run of the courts showed. Hand-built worlds, the real owners."""

from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.arrangements import ARRANGEMENTS
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..seam.wrappers import sigma
from ..state.carriers import Act, Claim, Record
from ..state.gate import may_determine
from .test_u7_remit import _fold, _judge_no_ruler, _kinds, _knows, DUKE, JUDGE, PARTY, _move, _world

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
    w.offices["off_duke"].post = "Duke"
    assert not world_q._room_allows(w, DUKE, PARTY)
    monkeypatch.setattr(world_q, "bench_present", lambda w_, judges, matter: [DUKE])
    assert not world_q._room_allows(w, DUKE, PARTY), "a duke does not rule their own case though nobody else can (ED-SC-0110)"
    _judge_no_ruler(w)                                       # anybody else who judges
    monkeypatch.setattr(world_q, "bench_present", lambda w_, judges, matter: list(judges))
    another_there = world_q._room_allows(w, DUKE, PARTY)
    monkeypatch.setattr(world_q, "bench_present", lambda w_, judges, matter: [DUKE])
    assert another_there is False and world_q._room_allows(w, DUKE, PARTY) is True


def test_nobody_is_spoken_to_at_a_court_from_another_town():
    from .test_sentence import _another_town
    w, _ = _charged(BRINGER)
    row = ARRANGEMENTS["legal_trial"]
    say = lambda: sigma.proceeding_input(w, [DUKE, PARTY], verb="speak", subject=PARTY, topic=PARTY, effort=1, row=row, form="full")
    say()                                                   # CONTROL: both stand in the court's town
    _move(w, PARTY, _another_town(w))
    w.docket[0][world_q.DOCKET_VENUE] = "S"
    with pytest.raises(ValueError, match=r"refused\[absent\]"):
        say()


RULERS = {"p_npc_020": ("off_lord_terr_T1", "off_justice_crown"), "p_npc_050": ("off_lord_terr_T8", "off_legal_advisor_hm"), "p_npc_052": ("off_lord_terr_T12", "off_justice_varfell")}      # the least of their posts: all of them sit over its court


@pytest.mark.parametrize("ruler", RULERS)
def test_a_ruler_does_not_judge_the_case_they_brought_and_the_justice_they_named_does(ruler):
    """ED-SC-0110 (Jordan). Through no post of theirs; they are offered no ruling on it and are not counted on its bench. CONTROL: the same case brought by somebody else is theirs to judge, through
    every one of those posts, and so is one they opened on another's petition. And the justice has no power over the ruler who named them, though over others there.
    With the justice's post emptied, and everybody else who may sit there gone, it waits, and nobody is held on it; and the empty post comes before the ruler."""
    w = build_realm(0)
    d = SeasonDriver(w)
    seat, justice_seat = RULERS[ruler]
    justice = world_q.hold_force(w, justice_seat).subject
    here = world_q.place_of(w, ruler)
    _move(w, justice, here)
    accused = next(p for p in sorted(w.persons) if p not in RULERS and p != justice and not w.persons[p].is_cohort and world_q.settlement_at(w, world_q.place_of(w, p)) == world_q.settlement_at(w, here)
                   and not world_q.bench_seats(w, w.persons[p]))
    _knows(w, ruler, accused)
    assert _kinds(_fold(w, d, Act(id="oc", actor=ruler, verb="open_case", via=seat, payload={"subject": accused}))) == ["case.opened"]
    court = world_q.court_of(w, accused)
    w.dates["d1"] = {"id": "d1", "venue": court, "holder": seat, "due_at": 0, "due_day": 1, "fired": True, "caller": ruler, "called": (ruler, justice, accused), "list": (accused,)}      # and it sits today
    world_q.docketed(w, accused)[0]["date"] = "d1"
    for who in (ruler, justice, accused):
        w.persons[who].ledger.append(Claim(f"c_word_{who}", who, "d1", "date.scheduled", True, 0, "told_by", 100, "own"))
    w.discard_caches()
    called = lambda who: ([m for _d, _c, ms in world_q.sittings_before(w, w.persons[who]) for m in ms], list(world_q.parties_before(w, w.persons[who], [])))
    asked = lambda who: {s for _m, s, _p in world_q.hearings_before(w, w.persons[who], (accused,))}
    bench = lambda: set(world_q.judging_set(w, court, accused))
    posts = {t.object for t in w.seat_holds(ruler) if "determine" in t.granted_acts}
    assert len(posts) > 1 and not asked(ruler) and ruler not in bench() and not world_q._room_allows(w, ruler, accused)
    assert called(ruler) == ([], []) and accused in called(justice)[0]
    assert justice in bench() and justice_seat in asked(justice)
    for n, post in enumerate(sorted(posts)):
        assert _kinds(_fold(w, d, Act(id=f"own{n}", actor=ruler, verb="determine", via=post, payload={"subject": accused}))) == ["determine.refused"], post
    file = w.records[world_q.case_file_for(w, accused)]
    w.discard_caches()
    file.subject_matter["accuser"] = "p_npc_005"                       # CONTROL
    w.discard_caches()
    assert asked(ruler) == posts and ruler in bench() and called(ruler) == ([accused], [accused])
    file.subject_matter["accuser"] = ruler
    writer = next(p for p in sorted(w.persons) if p not in (*RULERS, justice, accused) and not w.persons[p].is_cohort)
    assert _kinds(_fold(w, d, Act(id="pet", actor=writer, verb="petition", payload={"subject": accused, "to": ruler, "from": world_q.place_of(w, writer)}))) == ["petition.filed"]
    for paper, theirs in (("rec:pet", False), (None, True)):
        world_q.docketed(w, accused)[0][world_q.DOCKET_PETITION] = paper
        w.discard_caches()
        assert world_q.own_case(w, ruler, accused) is theirs and (ruler in bench()) is not theirs, paper
    assert not may_determine(w, justice, justice_seat, ruler) and may_determine(w, justice, justice_seat, accused)
    for who in bench():                                               # the post emptied, and nobody else to sit
        for t in w.persons[who].tenures:
            if t.kind == "hold" and t.live and "determine" in t.granted_acts:
                t.until = w.tick
    w.discard_caches()
    assert not bench() and not asked(ruler) and not world_q._room_allows(w, ruler, accused)
    assert world_q.bringer_of(w, accused) == ruler and not world_q.restrained(w, accused, "detain")
    w.persons[ruler].ledger.append(Claim("c_empty", ruler, justice_seat, "tenure.closed", True, w.tick, "firsthand", 100, "own", 5))
    assert justice_seat in world_q.vacancies(w, w.persons[ruler])


def test_the_justice_rules_on_the_case_the_king_brought():
    """ED-SC-0110, through the fold: the accused and the justice stand in one town, and the justice's ruling is a ruling."""
    w = build_realm(0)
    d = SeasonDriver(w)
    justice = world_q.hold_force(w, "off_justice_crown").subject
    accused = next(p for p in sorted(w.persons) if p not in RULERS and p != justice and not w.persons[p].is_cohort and world_q.place_of(w, p) == world_q.place_of(w, justice))
    _knows(w, "p_npc_020", accused)
    _fold(w, d, Act(id="oc", actor="p_npc_020", verb="open_case", via="off_king", payload={"subject": accused}))
    out = _fold(w, d, Act(id="rules", actor=justice, verb="determine", via="off_justice_crown", payload={"subject": accused}))
    assert set(_kinds(out)) & {"matter.determined", "matter.dismissed", "matter.undetermined"}, _kinds(out)
