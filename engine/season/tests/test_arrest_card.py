"""Workplan v19, card ARREST: a warrant goes to someone who can arrest, a prisoner is held, and confesses only to what they did.
Hand-built worlds (`probes.tiny_world`), the real formation path and the real owners."""

from __future__ import annotations

from ..data.fixtures import DEFAULT_FIXTURES
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import probes as P
from ..loop import effects_information as EI
from ..queries import world_q
from ..state.carriers import Claim, Office, Record, Rung, Tenure

JUDGE, KING, OFFICER, WANTED, OTHER = "p_high", "p_king", "p_other", "p_mid", "p_low"
CAPTAIN = "off_guard_captain"           # a rostered seat that grants `dispatch`


def _world():
    """The Duke judges and commands three sworn: the guard captain, the King, and a man with no seat."""
    w = P.tiny_world(DEFAULT_FIXTURES)
    w.offices[CAPTAIN] = Office(CAPTAIN, "Captain", "S", ["dispatch"], faction="Valorsmark")
    w.offices["off_king"] = Office("off_king", "King", "R", ["issue", "determine", "dispatch"], faction="Valorsmark")
    w.add_tenure(Tenure("t_captain", OFFICER, CAPTAIN, "hold", since=0))
    w.add_tenure(Tenure("t_king", KING, "off_king", "hold", since=0))
    led = w.persons[JUDGE].ledger
    for i, who in enumerate((KING, OFFICER, WANTED, OTHER)):
        led.append(Claim(f"k{i}", JUDGE, who, "exists:Person", 1, 0, "firsthand", 100, "own"))
    for who in (KING, OFFICER, OTHER):
        led.append(Claim(f"oath_{who}", JUDGE, who, "duty.taken", True, 0, "firsthand", 100, "own"))
    for seat, who in ((CAPTAIN, OFFICER), ("off_king", KING)):
        led.append(Claim(f"h_{seat}", JUDGE, seat, "hold", who, 0, "firsthand", 100, "own"))
    return w


def _offers(w, pid):
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures)]


def _docket(w, who):
    w.docket.append({"date": None, "matter": who, world_q.DOCKET_ARRANGEMENT: None, world_q.DOCKET_PETITION: None})


def test_a_warrant_is_offered_only_to_someone_who_can_arrest():
    from unittest import mock
    w = _world()
    _docket(w, WANTED)
    with mock.patch.object(world_q, "_docketed_in_ledger", lambda _w, _p: [(Claim("kd", JUDGE, WANTED, "case.opened", True, 0, "firsthand", 100, "own"), (WANTED,))]):
        warrants = [c for c in _offers(w, JUDGE) if c.verb == "warrant"]
    assert warrants, "the Duke was offered no warrant at all"
    assert {c.operands["to"] for c in warrants} == {OFFICER}, [(c.subject, c.operands["to"]) for c in warrants]


def test_nobody_is_wanted_who_is_the_sovereign_or_already_held():
    from unittest import mock
    w = _world()
    for who in (KING, WANTED):
        _docket(w, who)
    with mock.patch.object(world_q, "_docketed_in_ledger", lambda _w, _p: [(None, (KING, WANTED))]):
        assert world_q.accused_before(w, w.persons[JUDGE]) == (WANTED,)
        w.add_tenure(Tenure("t_det", WANTED, "off_duke", "detain", since=0))
        assert world_q.accused_before(w, w.persons[JUDGE]) == ()


def test_a_prisoner_is_offered_no_court_speech_no_own_business_and_no_road():
    w = _world()
    before = {c.verb for c in _offers(w, JUDGE)}
    assert before - {"tell", "lie", "forgive", "construe"}, "control: a free man forms other acts"
    w.add_tenure(Tenure("t_det", JUDGE, CAPTAIN, "detain", since=0))
    held = {c.verb for c in _offers(w, JUDGE)}
    assert held <= {"tell", "lie", "forgive", "construe"}, held


def test_a_confession_is_of_the_prisoners_own_doing_never_of_what_they_heard():
    w = _world()
    charge = {"subject": WANTED, "predicate": "person.died", "value": True}
    w.records["case"] = Record("case", "S", "case", subject_matter={"terms": WANTED, "charge": charge, "arrangement": None, "accuser": JUDGE}, stages=[])
    w.persons[WANTED].ledger.append(Claim("told", WANTED, WANTED, "person.died", True, 0, "told_by", 100, "own", chain=(OTHER,)))
    assert not EI._founded_confession(w, WANTED, "case"), "a confession of a deed only heard of"
    w.persons[WANTED].ledger.append(Claim("did", WANTED, WANTED, "person.died", True, 0, "firsthand", 100, "own", doer=WANTED))
    assert EI._founded_confession(w, WANTED, "case")


def test_a_warrant_takes_its_officer_to_where_the_issuer_last_knew_the_person_to_be():
    """The warrant names the issuer's last known place, never the true one, and is offered to its officer to obey while they are not there. CONTROL: once the officer stands in that town it asks no travel."""
    w = _world()
    w.persons[JUDGE].ledger.append(Claim("seen", JUDGE, WANTED, "stands_at", "S", 0, "firsthand", 100, "own"))
    _edge(w, WANTED, "Hh")
    assert EI._last_known(w, JUDGE, WANTED) == "S"
    w.rungs["S2"] = Rung("S2", "settlement")
    w.add_tenure(Tenure("t_s2", "S2", "D", "contain", since=0))
    w.records["wr"] = Record("wr", "S", "dispensation", subject_matter={"terms": WANTED, "to": [OFFICER], "at": "S2", "force": "Success", "warrant": True})
    w.persons[OFFICER].ledger.append(Claim("c", OFFICER, "wr", "content:dispensation", (("terms", WANTED), ("to", (OFFICER,)), ("at", "S2"), ("warrant", True)), 0, "firsthand", 100, "own"))
    assert "wr" in world_q.writs_addressed(w, w.persons[OFFICER])
    _edge(w, OFFICER, "S2")
    assert "wr" not in world_q.writs_addressed(w, w.persons[OFFICER])


def test_an_act_chosen_before_an_arrest_does_not_happen():
    """The one who chose to speak at court and was then held does not; a prisoner may still speak to whoever comes."""
    from ..loop.driver import SeasonDriver
    from ..state.carriers import Act, Event
    w = _world()
    d = SeasonDriver(w)
    w.add_tenure(Tenure("t_det", OFFICER, CAPTAIN, "detain", since=0))
    w.log.append(Event("e_taken", "arrest.made", [P.apparatus_receipt(w, "t_det", "Tenure", "Act", "since")], ["ROOT"], w.tick))
    assert d._survives(w, Act(id="m", actor=OFFICER, verb="speak", payload={"subject": WANTED}))
    assert not d._survives(w, Act(id="t", actor=OFFICER, verb="tell", payload={"subject": WANTED}))


def _edge(w, who, where):
    edge, = [t for t in w.tenures if t.kind == "contain" and t.subject == who and t.live]
    edge.object = where
    w.discard_caches()
