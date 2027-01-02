"""v12 B24a.01 (CR-58) -- SOME ACTS ARE ADMITTED ONLY ON A COUNCIL'S COUNT, AND A REFUSAL SAYS WHY.

`give` of a rung `hold` (a cession of land) and `requisition` carry the conjunct `licence` -- the actor holds a live `resolution` naming the
act's object, or has heard of one addressed to him (`data/requires.py`'s `consent` stem, `queries/world_q.py::consented`, CR-36's `confirming_resolutions`) -- where the object is a rung of
a kind `rosters.yaml: consent_acts` lists. A refusal on it is `<verb>.unlicensed`; the claim it leaves with
the owner offers him a `motion` for Parliament's leave (v19 PARLIAMENT, `world_q.leave_open`).

THE WORLD is `test_u7_remit.py`'s (`probes.tiny_world`): the Duke `p_high` holds `off_duke` (rung `D`, granting `convene`), lives in the settlement
`S` and holds it; `p_other` is moved to stand with him as the receiver. No computed act mints a `resolution` naming a rung (`petition_seat` reads an
Office), so the licensing resolution is hand-planted with a creating `determine` act through another seat -- the shape `confirming_resolutions` reads.

FALSIFIERS (each seen red with its mechanism removed -- the discriminator emptied -- then green): the cession is refused `give.unlicensed`; the
refusal's claim offers a motion; a held resolution licenses it. CONTROLS: a hearth (an unlisted kind) and a handed Record need no count and never
convene for one; the discriminator emptied gates nothing.
"""

from __future__ import annotations

from ..harness import probes as P
from ..queries import world_q
from ..state.carriers import Act, Claim, Event, Record, Tenure, View
from ..decision import opening_set
from .test_cr56_matter_stamped import _witnessed
from .test_u7_remit import DUKE, JUDGE, OUTSIDER, _determine, _fold, _kinds, _open, _requisition, _world
from .test_in45_carry import _carry
from ._gov_fixtures import commit, seat
from ..loop.driver import SeasonDriver
from ..seam.wrappers import sigma
from ..seam import Resolution
from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
import pytest
from ._seat_at_success import give_at_success  # noqa: F401  (the fixture; its reason is in its module)

pytestmark = pytest.mark.usefixtures("give_at_success")   # B28.02: the hand-over's fold is the question here, not its draw (`_seat_at_success.py`)

RECEIVER = "p_other"
COUNCIL_SEAT = "off_dicastery"          # a seat other than the owner's (`confirming_resolutions`' two-seat clause); it need not sit
HOLD = "hold_S"


def _estate(obj="S"):
    """The Duke holds `obj` and `p_other` stands beside him in `S`: a cession's receiver must be present (`give`'s `with` conjunct)."""
    w, d = _world()
    for t in w.tenures:
        if t.kind == "contain" and t.subject == RECEIVER and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_close", RECEIVER, "S", "contain", since=0))
    w.add_tenure(Tenure(HOLD, DUKE, obj, "hold", since=0))
    return w, d


def _give(w, d, obj="S", key="g"):
    return _fold(w, d, Act(id=key, actor=DUKE, verb="give", payload={"subject": obj, "to": RECEIVER}))


def _count(w, obj="S", holder=DUKE, via=COUNCIL_SEAT, n=""):
    """A council's resolution naming `obj`, held by `holder`, its creating act a `determine` through `via` (what `confirming_resolutions`
    reads off the log: a hand-planted Record no Event names licenses nothing); `n` tells a second one apart."""
    rid = f"res_{obj}{n}"
    act = Act(id=f"a_count{n}", actor=OUTSIDER, verb="determine", via=via, payload={"subject": obj})
    w.acts.append(act)
    w.records[rid] = Record(rid, "R", "resolution", subject_matter={"terms": obj, "to": [RECEIVER]})
    w.log.append(Event(f"ev_count{n}", "record.created", [P.about(w, rid)], [act.id], w.tick))
    w.add_tenure(Tenure(f"t_{rid}", holder, rid, "hold", since=0))
    return rid


@pytest.fixture
def anothers_land(monkeypatch):
    """v19 LEVY: a lord levies his own land without leave, and `_estate` has the Duke hold `S` (so that he can cede it). A test of the COUNT on a levy asks for this: `S` is read as not his to levy
    freely. The free levy's own test is below and does not use it."""
    monkeypatch.setattr(world_q, "_levy_standing", lambda *a: (False, False))


def test_a_cession_without_a_held_resolution_is_unlicensed():
    """EXIT: the Duke's `give` of the settlement he holds, with no resolution naming it in his hand, is `give.unlicensed` and nothing moves. ONE CHANGE
    AWAY, the same cession with the council's resolution in his hand is `rung.ceded` and the receiver holds it."""
    w, d = _estate()
    snap = w._tenure_snapshot()
    assert _kinds(_give(w, d)) == ["give.unlicensed"]
    assert world_q.hold_force(w, "S").subject == DUKE and not w._tenure_changes(snap)
    w, d = _estate()
    _count(w)
    assert _kinds(_give(w, d)) == ["rung.ceded"]
    assert world_q.hold_force(w, "S").subject == RECEIVER
    w, d = _estate()
    _count(w, holder=RECEIVER)                       # the count is in another's hand: not the actor's licence
    assert _kinds(_give(w, d)) == ["give.unlicensed"]


def test_a_requisition_of_a_listed_rung_is_unlicensed_until_the_count_is_held(monkeypatch):
    """`requisition`'s `licence` conjunct, asked after `stores`: the Duke's requisition of the settlement's grain is `requisition.unlicensed` and the
    larder keeps it; with the count in his hand it is `requisition.taken`. A requisition of more than the larder holds is still `requisition.refused`
    (the clauses stay apart)."""
    w, d = _world()
    held = w.rungs["S"].stores["grain"]
    assert _kinds(_fold(w, d, _requisition("rq"))) == ["requisition.unlicensed"] and w.rungs["S"].stores["grain"] == held
    assert _kinds(_fold(w, d, _requisition("rq_big", amount=999))) == ["requisition.refused"]
    _count(w)
    from engine.season.loop import resolve as _resolve_mod      # B12c.13: `requisition` is a drawn row, a Partial takes half: plant the Success so the whole ask is what is read
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    assert _kinds(_fold(w, d, _requisition("rq_ok"))) == ["requisition.taken"] and w.rungs["S"].stores["grain"] == held - 5
    # v19 LEVY: no count on land the seat's lord holds; land another holds, a sworn vassal's too, still needs one. An OFFICER (a seat on ground its holder does not hold) levies only what
    # the ground's holder holds himself, and no count licenses him for another's.
    def levy(holder_of_s, sworn=False, officer=False, count=False, foreign=False):
        w, d = _world()
        actor, via = DUKE, "off_duke"
        if holder_of_s is not None:
            w.add_tenure(Tenure(HOLD, holder_of_s, "S", "hold", since=0))
        if sworn:
            w.add_tenure(Tenure("t_sworn", holder_of_s, "off_duke", "oblige", since=0))
        if officer:                                   # the Duke holds the ground `D`; the steward sits on it and does not
            actor, via = RECEIVER, "off_steward"
            w.add_tenure(Tenure("t_duke_d", DUKE, "D", "hold", since=0))
            from ..state.gate import seat_faction
            commit(w, DUKE, seat_faction(w, "off_duke"))
            seat(w, via, "Steward", "D", ["issue"], actor, faction="Varfell" if foreign else w.offices["off_duke"].faction, body=None if foreign else w.offices["off_duke"].body)
        if count:
            _count(w, holder=actor)
        if officer and holder_of_s == "p_mid":
            assert world_q.consented(w, actor, "S", None, "requisition")      # nothing he could petition for: no count licenses him
        w.persons[actor].ledger.append(Claim("c_no", actor, "S", "requisition.unlicensed", True, w.tick, "firsthand", 100, "own", doer=actor))      # as one refused before remembers it: not tried again while they could not (ED-FA-0144)
        w.discard_caches()
        barred = world_q.no_leave(w, w.persons[actor])
        kinds = _kinds(_fold(w, d, Act(id="rq", actor=actor, verb="requisition", via=via, payload={"subject": "S", "kind": "grain", "amount": 5})))
        assert barred == ((("S", "requisition"),) if kinds == ["requisition.unlicensed"] else ())
        if officer and holder_of_s == "p_mid":        # a household's store needs no count, and is still not an officer's to take from another's town
            assert not world_q.consented(w, actor, "Hh", via, "requisition")
        return kinds

    assert levy(DUKE) == ["requisition.taken"]
    assert levy("p_mid", sworn=True) == ["requisition.unlicensed"]      # a vassal's land is his own: the oath is no leave
    assert levy("p_mid", sworn=True, count=True) == ["requisition.taken"]
    assert levy("p_mid") == ["requisition.unlicensed"]
    assert levy("p_mid", count=True) == ["requisition.taken"]
    assert levy(DUKE, officer=True) == ["requisition.taken"]
    assert levy("p_mid", officer=True) == ["requisition.unlicensed"]
    assert levy("p_mid", officer=True, count=True) == ["requisition.unlicensed"]
    assert levy("p_mid", sworn=True, officer=True) == ["requisition.unlicensed"]      # an officer's limit holds on a vassal's land too
    assert levy(DUKE, officer=True, foreign=True) == ["requisition.unlicensed"]      # an officer of another faction serves no lord here
    assert levy(RECEIVER, officer=True) == ["requisition.taken"]                      # an officer who holds the land himself


def _asked(w, pid, verb):
    """The subjects `pid` is offered `verb` on, through the real `opening_set` over every question he answers."""
    p = w.persons[pid]
    out = set()
    for q in world_q.questions_for(w, p):
        out |= {c.subject for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == verb}
    return out


def test_a_lord_refused_for_want_of_leave_is_offered_the_question_to_parliament_and_no_petition(anothers_land):
    """game-state (v19 PARLIAMENT). The Duke's refused levy, witnessed, offers him a `motion` on the town, and neither a court nor a petition; before the refusal nothing, and once leave is held nothing.
    CONTROL: a hearth's cession (an unlisted kind) is no refusal and is asked of nobody. The Duke has a voice there: he has named who votes for the town he holds."""
    w, d = _estate()
    w.records["rec_voter"] = Record("rec_voter", "S", "dispensation", subject_matter={"terms": "S", "to": ["p_mid"], "at": None, "force": None, "names_vote": True})
    w.add_tenure(Tenure("t_voter", DUKE, "rec_voter", "hold", since=0))
    assert "S" not in _asked(w, DUKE, "motion")
    _witnessed(w, d, _fold(w, d, _requisition("rq")))
    assert _asked(w, DUKE, "motion") == {"S"} and "S" not in _asked(w, DUKE, "petition") and world_q.matters_awaiting(w, w.persons[DUKE]) == ()
    _count(w)
    assert "S" not in _asked(w, DUKE, "motion")
    w, d = _estate("Hh")
    _witnessed(w, d, _give(w, d, "Hh"))
    assert "Hh" not in _asked(w, DUKE, "motion")


def test_an_act_needing_no_count_never_convenes_for_it():
    """CONTROL: a hearth (a kind `consent_acts` does not list) is ceded on the owner's say, no `unlicensed` claim is left and no tier is stamped; a
    handed Record needs no count either."""
    w, d = _estate(obj="Hh")
    out = _give(w, d, "Hh")
    assert "give.unlicensed" not in _kinds(out), _kinds(out)
    _witnessed(w, d, out)
    assert not any(c.predicate in world_q.UNLICENSED_KINDS for c in w.persons[DUKE].ledger)
    assert world_q.matters_awaiting(w, w.persons[DUKE]) == ()
    w, d = _estate(obj="rec_x")
    w.records["rec_x"] = Record("rec_x", "S", "petition", subject_matter={"terms": "off_duke", "to": None, "from": "S"})
    assert "give.unlicensed" not in _kinds(_give(w, d, "rec_x"))


# ======================================================================================
# v19 PARLIAMENT: leave is asked of Parliament (`tests/test_parliament_members.py`), and a petition about land goes to no court
# ======================================================================================
OWNER, PETITION = "p_mid", "pet_S"      # the owner of the settlement the Duke's bench counts for: not the judge (a man's own bench is no room for his own cause)


def _owner_files(**fx):
    """The Duke's world with `OWNER` holding the settlement and having filed a petition naming it, through the real `petition` fold; the carrying draw pinned at Success."""
    w, d = _world(**fx)
    w.add_tenure(Tenure("hold_S_owner", OWNER, "S", "hold", since=0))
    out = _fold(w, d, Act(id="file", actor=OWNER, verb="petition", payload={"record": PETITION, "subject": "S", "to": DUKE, "from": "S"}))
    assert _kinds(out) == ["petition.filed"], _kinds(out)
    return w, d


def _carried(w, d, key="c1", actor=OWNER, monkeypatch=None):
    monkeypatch.setattr(SeasonDriver, "_grade", lambda self, w, token, a, route: self._fold(w, token, a, Resolution(DEGREE_LABEL[Degree.SUCCESS], {})))
    return _fold(w, d, _carry(key, actor=actor, subject=PETITION))


def test_a_petition_about_land_that_needs_leave_is_carried_to_no_court(monkeypatch):
    """game-state (v19 PARLIAMENT). The owner's petition naming the settlement is put before no bench, by `carry` or by `open_case`, and nothing is docketed. CONTROLS: one naming a person docks that person under
    `arbitration`, and one naming a person no bench up the Duke's chain reaches is refused (v17 COURTS/1)."""
    w, d = _owner_files()
    assert world_q.petition_venue(w, OWNER, PETITION) is None and sigma._room_carried_to(w, "carry", OWNER, PETITION) is None
    assert _kinds(_carried(w, d, monkeypatch=monkeypatch)) == ["carry.refused"] and not w.docket
    assert _kinds(_fold(w, d, Act(id="oc", actor=DUKE, verb="open_case", via="off_duke", payload={"subject": OWNER, "arrangement": "parliamentary_debate", "petition": PETITION}))) == ["case.refused"]
    w, d = _world()
    out = _fold(w, d, Act(id="file_p", actor=OWNER, verb="petition", payload={"record": "pet_P", "subject": "p_low", "to": DUKE, "from": "S"}))
    assert _kinds(out) == ["petition.filed"]
    assert _kinds(_fold(w, d, _carry("c_acc", actor=OWNER, subject="pet_P"))) == ["petition.carried"]
    assert world_q.docketed(w, "p_low")[0]["arrangement"] == world_q.FALLBACK_ROW
    w, d = _world()                                          # `OUTSIDER` stands outside the duchy
    out = _fold(w, d, Act(id="file_o", actor=OWNER, verb="petition", payload={"record": "pet_O", "subject": OUTSIDER, "to": DUKE, "from": "S"}))
    assert _kinds(out) == ["petition.filed"]
    assert _kinds(_fold(w, d, _carry("c_far", actor=OWNER, subject="pet_O"))) == ["carry.refused"] and not w.docket


def test_a_levy_is_taken_on_a_resolution_its_lord_has_only_heard_of(monkeypatch):
    """v18 COUNCIL/2, the last link folded: a council's resolution addressed to the Duke lies in another man's hand. Not heard of, his levy is `requisition.unlicensed`; heard of, it is taken, and the
    paper has not moved."""
    from engine.season.loop import resolve as _resolve_mod
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    w, d = _world()
    rid = _count(w, holder=RECEIVER)
    w.records[rid].subject_matter["to"] = [DUKE]
    assert _kinds(_fold(w, d, _requisition("rq"))) == ["requisition.unlicensed"]
    w.persons[DUKE].ledger.append(Claim("c_heard_res", DUKE, rid, "matter.determined", 1, w.tick, "told_by", 100, OUTSIDER))
    assert _kinds(_fold(w, d, _requisition("rq2"))) == ["requisition.taken"]
    assert world_q.hold_force(w, rid).subject == RECEIVER
    w, d = _world()                               # one body names, another confirms: a leave made through the seat he now levies through is none, held or heard of
    rid = _count(w, holder=RECEIVER, via="off_duke")
    w.records[rid].subject_matter["to"] = [DUKE]
    w.persons[DUKE].ledger.append(Claim("c_heard_own", DUKE, rid, "matter.determined", 1, w.tick, "told_by", 100, OUTSIDER))
    assert world_q.consented(w, DUKE, "S") and not world_q.consented(w, DUKE, "S", "off_duke")


def test_a_councils_leave_covers_one_levy_and_cedes_no_land(anothers_land, monkeypatch):
    """v18 COUNCIL/2: leave the Duke was given after a refused levy lets him levy once and is then spent, so he lacks it again and may ask again; a levy the town resists spends nothing; and it never
    lets him give the town away, which a leave asked for a cession does."""
    from engine.season.loop import resolve as _resolve_mod
    w, d = _estate()
    assert _kinds(_fold(w, d, _requisition("rq0"))) == ["requisition.unlicensed"]
    rid = _count(w)
    w.records[rid].subject_matter["to"] = [DUKE]
    assert _kinds(_give(w, d)) == ["give.unlicensed"] and world_q.hold_force(w, "S").subject == DUKE
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Failure")
    assert _kinds(_fold(w, d, _requisition("rq1"))) == ["requisition.resisted"]
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    assert _kinds(_fold(w, d, _requisition("rq2"))) == ["requisition.taken"]
    assert "S" not in world_q.rungs_lacking(w, w.persons[DUKE])
    _witnessed(w, d, _fold(w, d, _requisition("rq3")))
    assert w.log[-1].kind != "requisition.taken" and "S" in world_q.rungs_lacking(w, w.persons[DUKE])      # spent: he lacks it again, so he may ask again
    w, d = _estate()
    assert _kinds(_give(w, d)) == ["give.unlicensed"]
    w.records[_count(w)].subject_matter["to"] = [DUKE]
    assert _kinds(_fold(w, d, _requisition("rq4"))) == ["requisition.unlicensed"]
    w.records[_count(w, n="_levy")].subject_matter["to"] = [DUKE]
    assert _kinds(_fold(w, d, _requisition("rq5"))) == ["requisition.taken"]      # a second leave, for the levy; it spends no leave to cede
    assert _kinds(_give(w, d, key="g2")) == ["rung.ceded"]


def test_a_leave_is_for_the_act_petitioned_for_whatever_else_was_refused_meanwhile(anothers_land, monkeypatch):
    """v18 COUNCIL/2: the Duke is refused a levy, petitions for it, and before the council answers is refused a cession of the same town: the leave is still for the levy, and cedes nothing."""
    from engine.season.loop import resolve as _resolve_mod
    w, d = _estate()
    assert _kinds(_fold(w, d, _requisition("rq0"))) == ["requisition.unlicensed"]
    assert _kinds(_fold(w, d, Act(id="ask", actor=DUKE, verb="petition", payload={"record": "pet_D", "subject": "S", "to": RECEIVER, "from": "S"}))) == ["petition.filed"]
    w.log.append(Event("ev_dock", "matter.docketed", [P.about(w, "pet_D")], [w.first_event_naming("pet_D").id], w.tick))      # his request is before the council
    assert _kinds(_give(w, d)) == ["give.unlicensed"]
    w.records[_count(w)].subject_matter["to"] = [DUKE]
    assert _kinds(_give(w, d, key="g2")) == ["give.unlicensed"]
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    assert _kinds(_fold(w, d, _requisition("rq1"))) == ["requisition.taken"]


CHARGE = "pet_C"


def _before_the_duke(monkeypatch):
    """A petition accusing the owner is before a fired sitting of the Duke's court."""
    w, d = _world(**JUDGE)
    assert _kinds(_fold(w, d, Act(id="file_c", actor="p_low", verb="petition", payload={"record": CHARGE, "subject": OWNER, "to": DUKE, "from": "S"}))) == ["petition.filed"]
    assert _kinds(_fold(w, d, _carry("c1", actor="p_low", subject=CHARGE))) == ["petition.carried"]
    w.dates["dt"] = {"id": "dt", "venue": "D", "holder": "off_duke", "due_at": w.tick, "fired": True}
    world_q.docketed(w, OWNER)[0]["date"] = "dt"
    return w, d


def test_a_judge_is_offered_the_ruling_whatever_is_first_on_his_mind(monkeypatch):
    """HEAR/2: the question the Duke answers is about something else altogether; the charge before him is still his to determine, on its own paper.
    CONTROL: with the charge off the docket nothing is offered."""
    import dataclasses
    w, _ = _before_the_duke(monkeypatch)
    duke = w.persons[DUKE]
    duke.ledger.append(Claim("c_other", DUKE, "S", "shortfall:grain", 3, w.tick, "firsthand", 100, "own"))

    def offered():
        q = dataclasses.replace(world_q.questions_for(w, duke)[0], about="c_other")
        return [(c.subject, c.operands.get("hearing")) for c in opening_set(duke, View(DUKE, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "determine"]
    assert offered() == [(OWNER, CHARGE)]
    from engine.season.decision.questions import aggregate_questions
    for rule in ("all", "one_per_source"):
        assert aggregate_questions(world_q.questions_for(w, duke), rule).hearings == ((OWNER, "off_duke", CHARGE),), rule
    world_q.docketed(w, OWNER)[0]["matter"] = None
    assert offered() == []


def test_a_ruling_lands_on_the_matter_the_judge_chose(monkeypatch):
    """HEAR/2: the Duke chose to rule on the petition accusing the owner, and before the sitting another case took its place on the docket: the ruling is refused, the man is bound to nothing, and the charge waits. CONTROL: the
    same ruling chosen on the charge is taken. The refusal closes his ruling on that paper alone, so the charge is still his to rule on in the same season."""
    from engine.season.data.verbs import refusal_key
    from engine.season.loop import resolve as _resolve_mod
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    w, d = _before_the_duke(monkeypatch)
    world_q.docketed(w, OWNER)[0]["matter"] = None
    assert _kinds(_fold(w, d, _open("oc1", subject=OWNER))) == ["case.opened"]
    case = world_q.case_file_for(w, OWNER)
    snap = w._tenure_snapshot()
    assert _kinds(_fold(w, d, _determine("dt_old", subject=OWNER, hearing=CHARGE)))[-1] == "determine.refused"
    assert not w._tenure_changes(snap) and world_q.docketed(w, OWNER)
    assert "matter.determined" in _kinds(_fold(w, d, _determine("dt_new", subject=OWNER, hearing=case)))
    old, new = (refusal_key("determine", OWNER, {"subject": OWNER, "hearing": paper}, "off_duke") for paper in (CHARGE, case))
    assert old != new


def test_a_ruling_is_prompted_by_what_put_its_paper_before_the_room(monkeypatch):
    """HEAR/2: the Duke was answering a question about something else; his ruling on the owner cites the Event that docketed the petition. CONTROL: a ruling that names no paper cites nothing of it."""
    import dataclasses
    from types import SimpleNamespace
    from engine.season.loop.resolve import _occasion_ids
    w, _ = _before_the_duke(monkeypatch)
    docketed, = (e.id for e in w.log if e.kind == "petition.carried")
    stamped = world_q.questions_for(w, w.persons[DUKE])[0]
    q = dataclasses.replace(stamped, source="claim_landed", about="c_other", referents=("S",), classes=tuple(rc for rc in stamped.classes if rc[1] != "Matter"))
    monkeypatch.setattr(type(w.acts), "scene_of", lambda self, i: SimpleNamespace(occasion=q))
    assert _occasion_ids(SimpleNamespace(_why={}), w, _determine("p1", subject=OWNER, hearing=CHARGE)) == [docketed]
    assert docketed not in _occasion_ids(SimpleNamespace(_why={}), w, _determine("p2", subject=OWNER))
