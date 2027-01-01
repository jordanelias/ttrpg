"""Workplan v19, card ARREST: a warrant goes to someone who can arrest, a prisoner is held, and confesses only to what they did.
Hand-built worlds (`probes.tiny_world`), the real formation path and the real owners."""

from __future__ import annotations

from dataclasses import replace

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
    w.persons[JUDGE].ledger.append(Claim("kw", JUDGE, "wr0", "content:dispensation", {"terms": WANTED, "to": [OFFICER], "warrant": True, "by": JUDGE}, w.tick, "firsthand", 100, "own"))
    with mock.patch.object(world_q, "_docketed_in_ledger", lambda _w, _p: [(Claim("kd", JUDGE, WANTED, "case.opened", True, 0, "firsthand", 100, "own"), (WANTED,))]):
        assert not [c for c in _offers(w, JUDGE) if c.verb == "warrant"], "a second officer was sent after somebody the first is still out for"
        assert world_q.accused_before(w, w.persons[JUDGE]) == (WANTED,), "CONTROL: they stand accused before the Duke all the same"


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
    assert before - {"tell", "lie", "forgive", "construe", "tend"}, "control: a free man forms other acts"
    w.add_tenure(Tenure("t_det", JUDGE, CAPTAIN, "detain", since=0))
    held = {c.verb for c in _offers(w, JUDGE)}
    assert held <= {"tell", "lie", "forgive", "construe", "tend"}, held


def test_a_confession_is_of_the_prisoners_own_doing_never_of_what_they_heard():
    w = _world()
    charge = {"subject": WANTED, "predicate": "person.died", "value": True}
    w.records["case"] = Record("case", "S", "case", subject_matter={"terms": WANTED, "charge": charge, "arrangement": None, "accuser": JUDGE}, stages=[])
    w.persons[WANTED].ledger.append(Claim("told", WANTED, WANTED, "person.died", True, 0, "told_by", 100, "own", chain=(OTHER,)))
    assert not EI._founded_confession(w, WANTED, "case"), "a confession of a deed only heard of"
    w.persons[WANTED].ledger.append(Claim("did", WANTED, WANTED, "person.died", True, 0, "firsthand", 100, "own", doer=WANTED))
    assert EI._founded_confession(w, WANTED, "case")


def test_a_warrant_takes_its_officer_to_where_the_issuer_last_knew_the_person_to_be():
    """The warrant names the issuer's last known place, never the true one, and is offered to its officer to obey while they are not there. It is still theirs to obey from that town."""
    w = _world()
    w.persons[JUDGE].ledger.append(Claim("seen", JUDGE, WANTED, "stands_at", "S", 0, "firsthand", 100, "own"))
    _edge(w, WANTED, "Hh")
    assert EI.last_known(w, JUDGE, WANTED) == "S"
    w.rungs["S2"] = Rung("S2", "settlement")
    w.add_tenure(Tenure("t_s2", "S2", "D", "contain", since=0))
    w.records["wr"] = Record("wr", "S", "dispensation", subject_matter={"terms": WANTED, "to": [OFFICER], "at": "S2", "force": "Success", "warrant": True})
    w.persons[OFFICER].ledger.append(Claim("c", OFFICER, "wr", "content:dispensation", (("terms", WANTED), ("to", (OFFICER,)), ("at", "S2"), ("warrant", True)), 0, "firsthand", 100, "own"))
    assert "wr" in world_q.writs_addressed(w, w.persons[OFFICER])
    _edge(w, OFFICER, "S2")
    assert "wr" in world_q.writs_addressed(w, w.persons[OFFICER])


def test_an_act_chosen_before_an_arrest_does_not_happen():
    """The one who chose to speak at court and was then held does not; a prisoner may still speak to whoever comes."""
    from ..loop.driver import SeasonDriver
    from ..state.carriers import Act, Event
    w = _world()
    d = SeasonDriver(w)
    w.add_tenure(Tenure("t_det", OFFICER, CAPTAIN, "detain", since=0))
    w.log.append(Event("e_taken", "arrest.made", [P.apparatus_receipt(w, "t_det", "Tenure", "Act", "since")], ["ROOT"], w.tick))
    assert d._survives(w, Act(id="m", actor=OFFICER, verb="speak", payload={"subject": WANTED}))
    w = _world()
    d = SeasonDriver(w)
    d._held_at_open = frozenset()           # taken in this pass, before the day's Events are logged
    w.add_tenure(Tenure("t_now", OTHER, CAPTAIN, "detain", since=w.tick))
    assert d._survives(w, Act(id="n", actor=OTHER, verb="speak", payload={"subject": WANTED}))
    assert not d._survives(w, Act(id="t", actor=OFFICER, verb="tell", payload={"subject": WANTED}))


def _edge(w, who, where):
    edge, = [t for t in w.tenures if t.kind == "contain" and t.subject == who and t.live]
    edge.object = where
    w.discard_caches()


def test_an_officer_who_obeys_goes_and_makes_the_arrest():
    """A warrant drawn up before the ruling, through a season: its officer complies and arrests in the same order, and the issuer hears; a person gone is refused as not there; an officer
    who evades arrests nobody. The prisoner is then questioned and confesses to what they did."""
    from . import test_sentence as T
    from ..loop.driver import SeasonDriver
    from ..state.carriers import Act

    def run(answer, there):
        w, d = T._world(**T.JUDGE)
        T._wronged(w, T.DUKE, T.PARTY)
        officer = "p_low"
        w.offices[CAPTAIN] = Office(CAPTAIN, "Captain", "S", ["dispatch"], faction="Valorsmark")
        w.add_tenure(Tenure("t_c", officer, CAPTAIN, "hold", since=0))
        w.add_tenure(Tenure("t_o", officer, "off_duke", "oblige", since=0))
        w.persons[T.PARTY].ledger.append(Claim("did", T.PARTY, T.PARTY, "record.forged", True, 0, "firsthand", 100, "own", doer=T.PARTY))
        home = world_q.place_of(w, T.DUKE)
        T._move(w, T.PARTY, home)
        opened = T._fold(w, d, T._open("oc", arrangement="legal_trial", said=T.Said(T.PARTY, "record.forged", True, 100, ())))
        d.witness(T.mint_token(w, T.WriteClass.INTERIOR), opened)
        for item in world_q.docketed(w, T.PARTY):
            item[world_q.DOCKET_VENUE] = "D"
        T._move(w, T.PARTY, T._another_town(w))
        drawn = T._fold(w, d, Act("wa", T.DUKE, "warrant", via="off_duke", payload={"subject": T.PARTY, "to": officer}))
        d.witness(T.mint_token(w, T.WriteClass.INTERIOR), drawn)
        if there:           # in the town, in a house of it, not where the officer's road ends
            w.rungs["house"] = Rung("house", "hearth")
            w.add_tenure(Tenure("t_house", "house", home, "contain", since=0))
            T._move(w, T.PARTY, "house")
            T._move(w, T.DUKE, "house")      # who questions must be with the prisoner
        writ, = [r for r, x in w.records.items() if x.subject_matter.get("warrant")]
        w.tick += 1

        def choose(p, v, s, ask):
            if p.id == officer and writ in world_q.writs_addressed(w, p):
                return [Act(f"c{dr.lap}", officer, answer, payload={"subject": writ})]
            if p.id == T.DUKE and any(t.kind == "detain" and t.subject == T.PARTY and t.live for t in w.tenures) and not any(e.kind.startswith("confession") for e in w.log):
                return [Act(f"q{dr.lap}", T.DUKE, "interrogate", via="off_duke", payload={"subject": T.PARTY})]
            return []

        dr = SeasonDriver(w)
        dr.season(choose, None, contest_max_depth=1)
        return [e.kind for e in w.log], {c.predicate for c in w.persons[T.DUKE].ledger}

    kinds, heard = run("comply", True)
    assert "arrest.made" in kinds and "confession.made" in kinds and "arrest.made" in heard, kinds
    kinds, heard = run("comply", False)
    assert "arrest.refused" in kinds and "arrest.made" not in kinds and "arrest.refused" in heard, kinds
    kinds, heard = run("evade / defy", True)
    assert not [k for k in kinds if k.startswith("arrest.")] and "compliance.withheld" in heard, kinds


def _gone_world():
    """An officer who has obeyed a warrant and stands in its town; the person wanted is in another, and somebody beside the officer knows which."""
    w = _world()
    w.rungs["S2"] = Rung("S2", "settlement")
    w.add_tenure(Tenure("t_s2", "S2", "D", "contain", since=0))
    _edge(w, OFFICER, "S")
    _edge(w, OTHER, "S")
    _edge(w, WANTED, "S2")
    w.records["wr"] = Record("wr", "S", "dispensation", subject_matter={"terms": WANTED, "to": [OFFICER], "at": "S", "force": "Success", "warrant": True})
    w.persons[OFFICER].ledger.append(Claim("did", OFFICER, "wr", "compliance.given", True, w.tick, "firsthand", 100, "own", doer=OFFICER))
    w.persons[OTHER].ledger.append(Claim("saw", OTHER, WANTED, "at", "S2", w.tick, "firsthand", 100, "own"))
    return w


def test_an_officer_learns_where_the_person_went_only_from_somebody_who_knows_and_does_not_favour_them():
    w = _gone_world()
    w.persons[OTHER].tenures[:] = [t for t in w.persons[OTHER].tenures if t.kind != "tie"]      # a stranger to them
    assert world_q.whereabouts_told(w, OFFICER, WANTED, "S") == "S2"
    w.persons[OTHER].stance.append((WANTED, 1.0, 1))
    assert world_q.whereabouts_told(w, OFFICER, WANTED, "S") is None, "a friend told the officer where they went"
    w.persons[OTHER].stance.clear()
    w.persons[OTHER].tenures.append(Tenure("t_kin", OTHER, WANTED, "kin", since=0))
    assert world_q.whereabouts_told(w, OFFICER, WANTED, "S") is None, "kin told the officer where they went"


def test_an_officer_follows_the_person_to_where_they_hear_they_are_and_not_before():
    from ..loop.driver import SeasonDriver
    w = _gone_world()
    d = SeasonDriver(w)
    d.day = 0
    assert not d.pursue_warrants(1), "the officer set out with nothing but the warrant's own town to go on"
    w.persons[OFFICER].ledger.append(Claim("heard", OFFICER, WANTED, "at", "S2", w.tick, "told_by", 80, "own", chain=(OTHER,)))
    w.rungs["D2"] = Rung("D2", "duchy")
    w.add_tenure(Tenure("t_d2", "D2", "R", "contain", since=0))
    town = next(t for t in w.tenures if t.id == "t_s2")
    town.object = "D2"
    w.discard_caches()
    kinds = [e.kind for e in d.pursue_warrants(1)]
    assert not any(k.startswith("travel.") for k in kinds), ("a duke's officer followed them out of the duke's land", kinds)
    town.object = "D"        # `ED-SC-0107`: a duke's officers act in all the duke's land, wherever in it their own post stands
    w.discard_caches()
    kinds = [e.kind for e in d.pursue_warrants(1)]
    assert any(k.startswith("travel.") for k in kinds), kinds


def test_whoever_is_wanted_chooses_to_go_or_resist_and_only_resisting_is_contested():
    from ..loop.driver import SeasonDriver
    from ..decision.choose import answer_request
    from ..state.carriers import Act
    w = _gone_world()
    act = Act("x", OFFICER, "arrest", payload={"subject": WANTED, "serving": "wr", "issuer": JUDGE, "company": (0, 0)})
    me = w.persons[WANTED]
    view = assemble(me, None, w.fixtures.get("view_k"))
    me.stance.append((JUDGE, 5.0, 5))
    assert answer_request(me, view, act, w.fixtures) == "yes"
    me.stance[:] = [(JUDGE, -5.0, 5), (OFFICER, -5.0, 5)]
    assert answer_request(me, view, act, w.fixtures) == "no"
    d = SeasonDriver(w)
    d._answer = lambda p, v, a: "no"
    assert not d._goes_quietly(OFFICER, WANTED, {"subject": WANTED, "serving": "wr"})
    d._answer = lambda p, v, a: "yes"
    assert d._goes_quietly(OFFICER, WANTED, {"subject": WANTED, "serving": "wr"})


def test_the_head_of_a_house_weighs_the_loss_of_their_rule_most_among_their_own():
    """THE HEAD OF A HOUSE does not go for a small matter as anybody else would, and less among their own people; it is a weight, so one who would far sooner obey still goes. CONTROL: the same person ruling nothing goes."""
    from ..data.rosters import HEAD_SEAT
    from ..decision.choose import answer_request
    from ..state.carriers import Act
    w = _gone_world()
    me = w.persons[WANTED]

    def says(regard, company):
        me.stance[:] = [(JUDGE, regard, 1)]
        act = Act("x", OFFICER, "arrest", payload={"subject": WANTED, "serving": "wr", "issuer": JUDGE, "company": company})
        return answer_request(me, assemble(me, None, w.fixtures.get("view_k")), act, w.fixtures)

    steps = range(0, 41)
    least = {}
    for lab, company in (("nobody", (0, 0)), ("theirs", (0, 9))):
        assert says(1.0, company) == "yes", "control: whoever rules nothing goes"
    seat = next(iter(HEAD_SEAT.values()))
    me.tenures.append(Tenure("t_rule", WANTED, seat, "hold", since=0))
    for lab, company in (("nobody", (0, 0)), ("theirs", (0, 9))):
        least[lab] = next((n for n in steps if says(float(n), company) == "yes"), None)
    assert None not in least.values() and 1 < least["nobody"] < least["theirs"], least
    assert says(1.0, (9, 1)) == "yes", "outnumbered, and with no ill will to whoever issued it, they do not fight"


def test_a_telling_is_said_before_its_hearer_goes():
    """A telling set for after the day its hearer sets out is said on that day, and folds before the journey; only the day changes. CONTROL: with no free day it stays where it was."""
    from types import SimpleNamespace as NS
    from ..data.days import ROAD, SMALL
    from ..loop.deliberate import _say_before_they_go
    from ..loop.resolve import _canonical_order
    from ..state.carriers import Act
    w = _world()
    _edge(w, OTHER, "Hh")
    _edge(w, WANTED, "Hh")

    def scenes(days):
        tell = Act("t", OTHER, "tell", payload={"to": WANTED, "subject": JUDGE}, form=SMALL, day=9, scene="st")
        go = Act("g", WANTED, "comply", payload={"subject": "r"}, form=ROAD, day=3, scene="sg")
        return {"sg": NS(id="sg", actor=WANTED, day=3, days=1, asked=None, acts=[go]), "st": NS(id="st", actor=OTHER, day=9, days=days, asked=None, acts=[tell])}, tell, go

    s, tell, go = scenes(1)
    _say_before_they_go(NS(w=w, _busy={OTHER: {9}}), s, {"sg"})
    assert (tell.day, s["st"].day, tell.payload, go.day) == (3, 3, {"to": WANTED, "subject": JUDGE}, 3)
    assert [a.id for a in _canonical_order(w, [go, tell])] == ["t", "g"]
    s, tell, _ = scenes(1)
    _say_before_they_go(NS(w=w, _busy={OTHER: {3, 9}}), s, {"sg"})
    assert tell.day == 9, "a telling was moved onto a day already given"
    s, tell, _ = scenes(1)          # their own business of the leaving day changes places with it
    mine = Act("o", OTHER, "tend", payload={"subject": JUDGE}, form=SMALL, day=3, scene="so")
    s["so"] = NS(id="so", actor=OTHER, day=3, days=1, asked=None, acts=[mine])
    _say_before_they_go(NS(w=w, _busy={OTHER: {3, 9}}), s, {"sg"})
    assert (tell.day, mine.day, s["st"].day, s["so"].day) == (3, 9, 3, 9)
    s, tell, _ = scenes(1)          # CONTROL: a meeting somebody gave a day to keeps it
    s["so"] = NS(id="so", actor=OTHER, day=3, days=1, asked=True, acts=[Act("o", OTHER, "tend", payload={}, form=SMALL, day=3, scene="so")])
    _say_before_they_go(NS(w=w, _busy={OTHER: {3, 9}}), s, {"sg"})
    assert (tell.day, s["so"].day) == (9, 3)


def test_the_kings_officer_takes_the_wanted_in_another_duchy_and_a_dukes_does_not(monkeypatch):
    """`ED-SC-0107`: the King's marshal, whose own post is over one town, holds the Duchess in hers on the King's warrant. CONTROLS: without a warrant; on a warrant from a court that could not free her; and the Duchess's
    own commander, who acts in all of her land and, even for the King, nowhere else."""
    from ..boot.realm import build_realm
    from ..state.carriers import Act
    from ..state.gate import may_warrant, warrant_reaches
    marshal, duchess, post = "p_npc_036", "p_npc_050", "off_royal_marshal"
    w = build_realm(0)
    assert may_warrant(w, marshal, post, duchess, "off_king")
    assert not may_warrant(w, marshal, post, duchess), "CONTROL: no warrant"
    theirs = next(t for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_military_commander_hm")
    assert may_warrant(w, theirs.subject, theirs.object, duchess, "off_duchess_hafenmark") and not may_warrant(w, theirs.subject, theirs.object, "p_npc_070", "off_king"), "CONTROL: a duchess's officer"
    steward = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_lord_steward")
    w.add_tenure(Tenure("t_oath", steward, "off_duchess_hafenmark", "oblige", since=0))
    assert warrant_reaches(w, theirs.object, "terr_T17") and not warrant_reaches(w, theirs.object, "terr_T1"), "all of her land, and not where a man sworn to her holds a post"
    w.records["wr"] = Record("wr", w.offices["off_king"].rung, "dispensation", subject_matter={"terms": duchess, "to": [marshal], "at": None, "force": "Success", "warrant": True})
    w.add_tenure(Tenure("t_wr", marshal, "wr", "hold", since=0))
    act = Act(id="a", actor=marshal, verb="arrest", payload={"subject": duchess}, via=post)
    for court, held in (("off_king", 1), ("off_duke_varfell", 0)):
        monkeypatch.setattr(world_q, "issuing_seat", lambda _w, _rid, court=court: court)
        assert len(EI._eff_arrest(w, act).subjects) == held, court


def test_an_officer_who_looked_and_found_nobody_waits_to_hear_before_riding_there_again():
    """With two people to find they rode to and fro between the two homes for season after season, and answered nothing else. CONTROLS: before they have looked; and once somebody tells them more."""
    from ..loop.driver import SeasonDriver

    def rides(*claims):
        w = _gone_world()
        w.persons[OFFICER].ledger += [Claim("heard", OFFICER, WANTED, "at", "S2", w.tick, "told_by", 80, "own", lap=1, chain=(OTHER,)), *(c(w) for c in claims)]
        d = SeasonDriver(w)
        d.day = 0
        return any(e.kind.startswith("travel.") for e in d.pursue_warrants(1))
    looked = lambda w: Claim("looked", OFFICER, WANTED, "arrest.refused", True, w.tick, "firsthand", 100, "own", lap=2, doer=OFFICER)
    assert rides(), "CONTROL: they have not looked there"
    assert not rides(looked)
    assert rides(lambda w: replace(looked(w), doer=OTHER)), "CONTROL: somebody else looked, where they have not"
    assert rides(looked, lambda w: Claim("kept", OFFICER, WANTED, "detain", "off_duke", w.tick, "firsthand", 100, "own", lap=2)), "CONTROL: it failed because somebody else held them"
    assert rides(looked, lambda w: Claim("more", OFFICER, WANTED, "at", "S2", w.tick, "told_by", 80, "own", lap=3, chain=(OTHER,))), "CONTROL: they have heard since"
