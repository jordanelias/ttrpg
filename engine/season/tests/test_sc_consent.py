"""v12 B24a.01 (CR-58) -- SOME ACTS ARE ADMITTED ONLY ON A COUNCIL'S COUNT, AND A REFUSAL SAYS WHY.

`give` of a rung `hold` (a cession of land) and `requisition` carry the conjunct `licence` -- the actor holds a live `resolution` naming the
act's object, or has heard of one addressed to him (`data/requires.py`'s `consent` stem, `queries/world_q.py::consented`, CR-36's `confirming_resolutions`) -- where the object is a rung of
a kind `rosters.yaml: consent_acts` lists. A refusal on it is `<verb>.unlicensed`; the claim it leaves with the owner stamps the tier of a council he
may convene (`world_q.matters_awaiting`, CR-56's route), so `convene` forms on it.

THE WORLD is `test_u7_remit.py`'s (`probes.tiny_world`): the Duke `p_high` holds `off_duke` (rung `D`, granting `convene`), lives in the settlement
`S` and holds it; `p_other` is moved to stand with him as the receiver. No computed act mints a `resolution` naming a rung (`petition_seat` reads an
Office), so the licensing resolution is hand-planted with a creating `determine` act through another seat -- the shape `confirming_resolutions` reads.

FALSIFIERS (each seen red with its mechanism removed -- the discriminator emptied -- then green): the cession is refused `give.unlicensed`; the
refusal's claim stamps `D`; a held resolution licenses it. CONTROLS: a hearth (an unlisted kind) and a handed Record need no count and never
convene for one; the discriminator emptied gates nothing.
"""

from __future__ import annotations

from ..harness import probes as P
from ..queries import world_q
from ..boot.realm import place_person, seed_seat_news
from ..state.carriers import Act, Claim, Event, Office, Record, Tenure, View
from ..decision import opening_set
from .test_cr56_matter_stamped import _witnessed
from .test_u7_remit import _waits, DUKE, JUDGE, OUTSIDER, _determine, _fold, _kinds, _open, _requisition, _world
from .test_in45_carry import _carry
from ._gov_fixtures import commit, give_by_hand, seat
from ..data.matrix import WriteClass
from ..loop.driver import SeasonDriver, mint_token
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


def _convenes(w, pid=DUKE):
    """The venues `pid` is offered a `convene` on, through the real `opening_set`."""
    p = w.persons[pid]
    q = world_q.questions_for(w, p)[0]
    view = View(p.id, [], w.fixtures.get("view_k"), q)
    return {c.subject for c in opening_set(p, view, q, w.fixtures) if c.verb == "convene"}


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
        kinds = _kinds(_fold(w, d, Act(id="rq", actor=actor, verb="requisition", via=via, payload={"subject": "S", "kind": "grain", "amount": 5})))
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


def test_an_unlicensed_refusal_stamps_the_councils_tier_as_a_convene_referent():
    """EXIT: the refusal's claim reaches the owner's ledger (WITNESS) and `matters_awaiting` stamps the lowest rung of his own convening seats
    containing the object, `D`, so `convene` forms on it. CONTROL before the refusal: nothing stamped and no convene candidate on `D`. And once the
    count is held the claim stamps nothing."""
    w, d = _estate()
    assert world_q.matters_awaiting(w, w.persons[DUKE]) == () and "D" not in _convenes(w)
    _witnessed(w, d, _give(w, d))
    assert any(c.predicate == "give.unlicensed" and c.subject == "S" for c in w.persons[DUKE].ledger)
    assert world_q.matters_awaiting(w, w.persons[DUKE]) == ()          # v19 COURT: a council is called only where something waits
    _waits(w)
    assert world_q.matters_awaiting(w, w.persons[DUKE]) == ("D",)
    assert "D" in _convenes(w)
    _count(w)
    assert world_q.matters_awaiting(w, w.persons[DUKE]) == ()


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
# B50.02 (B50.01 (5)) -- a council's count on a rung-naming petition reaches the owner who would act
# ======================================================================================
OWNER, PETITION = "p_mid", "pet_S"      # the owner of the settlement the Duke's bench counts for: not the judge (a man's own bench is no room for his own cause)


def _petitions(w, pid):
    """The subjects `pid` is offered a `petition` on, through the real `opening_set` over every question he answers."""
    p = w.persons[pid]
    out = set()
    for q in world_q.questions_for(w, p):
        view = View(p.id, [], w.fixtures.get("view_k"), q)
        out |= {c.subject for c in opening_set(p, view, q, w.fixtures) if c.verb == "petition"}
    return out


def _moved(w, pid, rung):
    next(t for t in w.persons[pid].tenures if t.kind == "contain" and t.live).object = rung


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


def test_a_refused_owner_petitions_for_the_count(anothers_land):
    """(5.1) (a): the Duke's `requisition.unlicensed` of the settlement, witnessed, makes `opening_set` form a `petition` whose subject is the settlement; before the
    refusal none forms there, and once the count is held none does. CONTROL: a cession of a hearth (an unlisted kind) is no refusal, and no petition forms on it."""
    def lorded(obj="S"):
        w, d = _estate(obj)
        place_person(w, "p_crown", "the holder of off_crown", "R")        # the Duke has a lord to petition: the King's seat at the realm, which his ledger names (`seed_seat_news`)
        w.offices["off_crown"] = Office("off_crown", "off_crown", "R", ["issue"], faction="Valorsmark")
        w.add_tenure(Tenure("t_crown_seat", "p_crown", "off_crown", "hold", 0))
        seed_seat_news(w)
        return w, d
    w, d = lorded()
    assert "S" not in _petitions(w, DUKE)
    _witnessed(w, d, _fold(w, d, _requisition("rq")))
    assert "S" in _petitions(w, DUKE)
    named = {n for q in world_q.questions_for(w, w.persons[DUKE]) for i, n in q.occasions if i == "S"}
    assert "uncounted" in named, named           # v18 COUNCIL/1: the refusal itself is his reason to petition (`rosters.yaml: occasion_answers`), with no shortfall held
    _count(w)
    assert "S" not in _petitions(w, DUKE)
    w, d = lorded("Hh")
    _witnessed(w, d, _give(w, d, "Hh"))
    assert "Hh" not in _petitions(w, DUKE)


def test_a_count_petition_is_carried_to_the_polity_bench_and_docks_its_maker(monkeypatch):
    """(5.1) (b), (5.3): the owner's petition naming the settlement is docketed under `parliamentary_debate` (`determining_arrangement`), the matter the petitioner, the room the
    Duke's bench `D`; handed to the Duke and carried by him it docks the same man, the maker and not the carrier. CONTROLS: a petition naming a person still docks that person
    under `arbitration` (B28.04's row), and the Duke's own petition naming the settlement is `carry.refused` (his bench is no room for his own cause), nothing docketed."""
    w, d = _owner_files()
    assert world_q.petition_venue(w, OWNER, PETITION) == ("D", "parliamentary_debate")
    assert sigma._room_carried_to(w, "carry", OWNER, PETITION) == ("D", "parliamentary_debate")      # the room the draw weighs is the one the effect docks at
    assert _kinds(_carried(w, d, monkeypatch=monkeypatch)) == ["petition.carried"]
    item, = world_q.docketed(w, OWNER)
    assert item["arrangement"] == "parliamentary_debate" and item["petition"] == PETITION and world_q.docketed(w, "S") == [], item
    w, d = _owner_files()
    give_by_hand(w, PETITION, DUKE)
    assert _kinds(_carried(w, d, "c_lord", DUKE, monkeypatch)) == ["petition.carried"]
    assert world_q.docketed(w, OWNER) and world_q.docketed(w, DUKE) == []
    w, d = _world()
    out = _fold(w, d, Act(id="file_d", actor=DUKE, verb="petition", payload={"record": "pet_D", "subject": "S", "to": OWNER, "from": "S"}))
    assert _kinds(out) == ["petition.filed"]
    assert _kinds(_fold(w, d, _carry("c_own", actor=DUKE, subject="pet_D"))) == ["carry.refused"] and not w.docket
    w, d = _world()
    out = _fold(w, d, Act(id="file_p", actor=OWNER, verb="petition", payload={"record": "pet_P", "subject": "p_low", "to": DUKE, "from": "S"}))
    assert _kinds(out) == ["petition.filed"] and world_q.carried_row(w, "pet_P") == world_q.FALLBACK_ROW
    assert _kinds(_fold(w, d, _carry("c_acc", actor=OWNER, subject="pet_P"))) == ["petition.carried"]
    assert world_q.docketed(w, "p_low")[0]["arrangement"] == world_q.FALLBACK_ROW
    w, d = _world()                                          # v17 COURTS/1: `OUTSIDER` stands outside the duchy, so no bench up the Duke's chain can hear an accusation of him
    out = _fold(w, d, Act(id="file_o", actor=OWNER, verb="petition", payload={"record": "pet_O", "subject": OUTSIDER, "to": DUKE, "from": "S"}))
    assert _kinds(out) == ["petition.filed"]
    assert _kinds(_fold(w, d, _carry("c_far", actor=OWNER, subject="pet_O"))) == ["carry.refused"] and not w.docket


def test_the_bench_mints_the_count_for_the_petitioner_and_it_licenses_nothing_through_the_seat_that_made_it(monkeypatch):
    """(5.2), (5.3), (5.4): the Duke's `determine` of the carried matter mints `{terms: settlement, to: [the owner]}` into HIS hand (ED-IN-0292 (1)), made through `off_duke`; the
    owner holds it once handed over, and then `consented`. The count in the Duke's own hand licenses his `requisition` through no seat, and through `off_duke` it does not
    (`requisition.unlicensed`: one body names, another confirms); CONTROL: the same count made through `off_dicastery` is `requisition.taken`. An `open_case` naming the
    settlement is declined under `election` (a row that reads an Office alone) and docked under `parliamentary_debate`."""
    w, d = _owner_files(**JUDGE)
    assert _kinds(_carried(w, d, monkeypatch=monkeypatch)) == ["petition.carried"]
    assert _kinds(_fold(w, d, _determine("dt", subject=OWNER))) == ["matter.determined"]
    made = [r for r in w.records.values() if r.kind == "resolution"]
    assert [r.subject_matter for r in made] == [{"terms": "S", "to": [OWNER]}], made
    rid = made[0].id
    assert world_q.hold_force(w, rid).subject == DUKE and world_q.issuing_seat(w, rid) == "off_duke"
    assert not world_q.consented(w, OWNER, "S")                   # addressed to him, and he has not heard of it
    assert not world_q.consented(w, DUKE, "S")                    # v18 COUNCIL/2: in the hand of the man who sat it, and no licence to him through any seat
    mark = len(w.persons[OWNER].ledger)
    w.persons[OWNER].ledger.append(Claim("c_heard_res", OWNER, rid, "matter.determined", 1, w.tick, "told_by", 100, DUKE))
    assert world_q.consented(w, OWNER, "S") and world_q.hold_force(w, rid).subject == DUKE      # heard of: licensed, and no paper moved
    del w.persons[OWNER].ledger[mark:]
    assert not world_q.consented(w, OWNER, "S")
    give_by_hand(w, rid, OWNER)
    assert world_q.consented(w, OWNER, "S")
    w, d = _world()
    _count(w, via="off_duke")
    assert world_q.consented(w, DUKE, "S") and not world_q.consented(w, DUKE, "S", "off_duke")
    assert _kinds(_fold(w, d, _requisition("rq_self"))) == ["requisition.unlicensed"]
    w, d = _world()
    _count(w)
    assert world_q.consented(w, DUKE, "S", "off_duke")


def test_a_row_that_mints_a_record_docks_a_count_petition_and_a_row_that_fills_a_seat_does_not():
    """(5.2): `open_case` naming the owner with a petition naming the settlement is docked under `parliamentary_debate` (`disposes: Record`, which reads a rung that needs a
    count) and declined under `election` (`disposes: hold`, an Office alone, as before); under `parliamentary_debate` a petition naming a hearth is declined. The one reader:
    `petition_seat` asked at `Record` names the settlement and by default names none."""
    def opened(arrangement, subject="S"):
        w, d = _owner_files()
        pet = PETITION
        if subject != "S":
            _fold(w, d, Act(id="f2", actor=OWNER, verb="petition", payload={"record": "pet_X", "subject": subject, "to": DUKE, "from": "S"}))
            pet = "pet_X"
        return _kinds(_fold(w, d, Act(id="oc", actor=DUKE, verb="open_case", via="off_duke", payload={"subject": OWNER, "arrangement": arrangement, "petition": pet}))), w
    assert opened("parliamentary_debate")[0] == ["case.opened"]
    assert opened("election")[0] == ["case.refused"] and opened("parliamentary_debate", "Hh")[0] == ["case.refused"]
    w = opened("parliamentary_debate")[1]
    assert world_q.petition_seat(w, PETITION) is None and world_q.petition_seat(w, PETITION, "Record") == "S"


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


def test_only_the_council_over_the_land_hears_a_count_and_no_other_courts_sitting_takes_it(monkeypatch):
    """v18 COUNCIL/2: the owner's request belongs to the Duke's room `D`. A sitting at the house he stands in does not take it; one at `D` does, and the Duke, who called it, is offered the man before
    him though he heard neither the firing nor the docketing. With the Duke detained there is no council: it waits, and falls to no nearer court."""
    def sat(venue, holder="off_duke"):
        w, d = _owner_files(**JUDGE)
        monkeypatch.setattr(SeasonDriver, "_grade", lambda self, w, token, a, route: self._fold(w, token, a, Resolution(DEGREE_LABEL[Degree.SUCCESS], {})))
        assert _kinds(_fold(w, d, _carry("c1", actor=OWNER, subject=PETITION))) == ["petition.carried"]
        w.dates["dt"] = {"id": "dt", "venue": venue, "holder": holder, "due_at": w.tick, "fired": True}
        w.docket.append({"date": "dt", "matter": None})
        return w
    w = sat("Hh")
    assert world_q.waits_at(w, OWNER) == "D" and world_q.slot_for(w, OWNER) is None
    w.offices["off_house"] = Office("off_house", "off_house", "Hh", ["determine"], faction="Valorsmark")
    w.offices["off_house"].scope_rung = "Hh"
    assert not world_q.hears_count(w, "off_house", OWNER) and world_q.hears_count(w, "off_duke", OWNER)
    assert (world_q.venue_backlog(w, "Hh"), world_q.venue_backlog(w, "D")) == (0, 1)      # nor does it crowd the docket of a court that cannot hear it
    w = sat("D")
    slot = world_q.slot_for(w, OWNER)
    assert slot is not None and slot["date"] == "dt"
    item, = world_q.docketed(w, OWNER)
    item["date"] = "dt"
    duke = w.persons[DUKE]
    duke.ledger[:] = [c for c in duke.ledger if c.predicate not in world_q.DOCKETING_KINDS]
    assert OWNER in world_q.parties_before(w, duke)
    _moved(w, DUKE, "R")                          # v17 M.D6: from outside the room he judges nobody
    assert world_q.parties_before(w, duke) == ()
    item["date"] = None                           # and a man whose count waits at `D` is called there, not to a court held where he himself stands
    assert world_q.court_of(w, OWNER) == "D" and OWNER in world_q.called_to(w, "D") and OWNER not in world_q.called_to(w, "Hh")
    w = sat("D")                                  # his own bench at the house he petitions about is no council for him, nor is any room it sits over
    w.offices["off_own"] = Office("off_own", "off_own", "D", ["determine"], faction="Valorsmark")
    w.offices["off_own"].scope_rung = "D"
    w.add_tenure(Tenure("t_own", OWNER, "off_own", "hold", since=0))
    assert world_q.waits_at(w, OWNER) is None
    w = sat("Hh")
    w.add_tenure(Tenure("t_held", DUKE, "off_crown", "detain", since=0))
    assert world_q.waits_at(w, OWNER) is None and world_q.slot_for(w, OWNER) is None


def test_a_refused_request_for_a_count_is_no_charge_against_the_man_who_asked():
    """v18 COUNCIL/2: a dismissed request bars that request, never an accusation of its maker."""
    w, _ = _owner_files()
    from ..queries.inputs import DISMISSED_STAGE
    w.records[PETITION].stages = [(w.tick, DISMISSED_STAGE, "a_x", OWNER)]
    assert world_q.reopening_barred(w, PETITION) and not world_q.reopening_barred(w, OWNER)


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


def test_a_man_whose_council_has_answered_may_ask_again():
    """v18 COUNCIL/2: a request filed to the Duke waits on him until the council is done with it; granted, it waits on nobody (the Duke holds no unanswered petition and is read to have ignored none), so
    the owner, his leave gone, may petition for the same town again."""
    w, d = _world(**JUDGE)
    w.add_tenure(Tenure("hold_S_owner", OWNER, "S", "hold", since=0))
    seed_seat_news(w)
    _witnessed(w, d, _fold(w, d, Act(id="cede", actor=OWNER, verb="give", payload={"subject": "S", "to": RECEIVER})))
    assert world_q.complaints_held(w, w.persons[OWNER]) == ("S",)
    _witnessed(w, d, _fold(w, d, Act(id="file", actor=OWNER, verb="petition", payload={"record": PETITION, "subject": "S", "to": DUKE, "from": "S"})))
    w.tick += 1
    d.matter(mint_token(w, WriteClass.MATTER), [])
    assert world_q.docketed(w, OWNER) and world_q.complaints_held(w, w.persons[OWNER]) == ()
    assert world_q.petitions_held(w, w.persons[DUKE]) == ("S",) and world_q.petition_ignored_by(w, PETITION) == DUKE
    out = _fold(w, d, _determine("dt", subject=OWNER))
    assert _kinds(out) == ["matter.determined"]
    _witnessed(w, d, out)
    assert world_q.complaints_held(w, w.persons[OWNER]) == ()            # he holds the leave
    del w.records[next(r.id for r in w.records.values() if r.kind == "resolution")]
    assert world_q.petitions_held(w, w.persons[DUKE]) == () and world_q.petition_ignored_by(w, PETITION) is None
    assert world_q.complaints_held(w, w.persons[OWNER]) == ("S",)


def test_the_man_who_asks_for_a_count_moves_it_and_the_lord_who_determines_judges_it(monkeypatch):
    """v18 COUNCIL/2: at the sitting on his own request the asker is on its `for` side and the determining Duke alone decides. CONTROL: a man accused is `against` the charge, as before."""
    w, d = _owner_files(**JUDGE)
    assert _kinds(_carried(w, d, monkeypatch=monkeypatch)) == ["petition.carried"]
    row = world_q.docketed_row(w, OWNER)
    inp, _ = sigma.proceeding_input(w, [DUKE, OWNER], verb="determine", subject=OWNER, topic=OWNER, effort=1, row=row, form="full")
    seats = {p.id: (p.side, p.decides) for p in inp.room}
    assert seats[OWNER] == ("for", False) and seats[DUKE] == (None, True), seats
    assert world_q.side_of(OWNER, OWNER, world_q.asks_count(w, OWNER)) == "for"

    def heard_by(speaker):                        # who decides a speech on the matter
        spoken, form, _, _ = world_q.proceeding_row(w, Act(id="sp", actor=speaker, verb="speak", payload={"subject": OWNER}))
        inp, _ = sigma.proceeding_input(w, [speaker, OWNER] if speaker != OWNER else [OWNER], verb="speak", subject=OWNER, topic=OWNER, effort=1, row=spoken, form=form)
        return [p.id for p in inp.room if p.decides]
    give_by_hand(w, PETITION, RECEIVER)           # who keeps the paper accuses nobody
    assert heard_by(OWNER) == heard_by(RECEIVER) == [DUKE] and heard_by(DUKE) == [OWNER]      # the judge hears it, never the man who asks; the one judge there is speaks to him
    w.docket[:] = [{**i, world_q.DOCKET_PETITION: None} for i in w.docket]
    inp, _ = sigma.proceeding_input(w, [DUKE, OWNER], verb="determine", subject=OWNER, topic=OWNER, effort=1, row=row, form="full")
    assert {p.id: p.side for p in inp.room}[OWNER] == "against" and heard_by("p_low") == [OWNER]


def test_a_seat_over_no_council_of_the_land_neither_grants_nor_dismisses(monkeypatch):
    """v18 COUNCIL/2, folded: a judge whose bench is the house the asker stands in determines his request for the town: refused, nothing minted, and the request still waits."""
    w, d = _owner_files(**JUDGE)
    assert _kinds(_carried(w, d, monkeypatch=monkeypatch)) == ["petition.carried"]
    w.offices["off_house"] = Office("off_house", "off_house", "Hh", ["determine"], faction="Valorsmark")
    w.offices["off_house"].scope_rung = "Hh"
    w.add_tenure(Tenure("t_house", RECEIVER, "off_house", "hold", since=0))
    out = _fold(w, d, Act(id="dt_h", actor=RECEIVER, verb="determine", via="off_house", payload={"subject": OWNER}))
    assert "determine.refused" in _kinds(out), _kinds(out)
    assert world_q.docketed(w, OWNER) and not any(r.kind == "resolution" for r in w.records.values())


def test_a_waiting_request_holds_up_no_charge_against_its_maker():
    """HEAR/2: a petition accusing a man whose own request for a count is waiting takes his place on the docket; his request leaves it and is answered, so he may ask again. CONTROL: a second request does
    not displace the first."""
    w, d = _owner_files()
    assert _kinds(_fold(w, d, _carry("c1", actor=OWNER, subject=PETITION))) == ["petition.carried"]
    for rid, about in (("pet_2", "S"), ("pet_acc", OWNER)):
        assert _kinds(_fold(w, d, Act(id=f"file_{rid}", actor="p_low", verb="petition", payload={"record": rid, "subject": about, "to": DUKE, "from": "S"}))) == ["petition.filed"]
    assert world_q.docket_holds(w, OWNER, "pet_2") and not world_q.docket_holds(w, OWNER, "pet_acc") and not world_q.docket_holds(w, OWNER)
    assert _kinds(_fold(w, d, _carry("c2", actor="p_low", subject="pet_acc"))) == ["petition.carried"]
    item, = world_q.docketed(w, OWNER)
    assert item[world_q.DOCKET_PETITION] == "pet_acc" and world_q._council_done(w, PETITION)
    assert world_q.docket_holds(w, OWNER)


def test_a_judge_opens_a_case_on_a_man_whose_request_is_waiting():
    """HEAR/2: the other route, `open_case`: refused as a second case on one docketed matter before; now the case is opened, holds the docket alone, and a second case is still refused."""
    w, d = _owner_files()
    assert _kinds(_fold(w, d, _carry("c1", actor=OWNER, subject=PETITION))) == ["petition.carried"]
    assert _kinds(_fold(w, d, _open("oc1", subject=OWNER))) == ["case.opened"]
    item, = world_q.docketed(w, OWNER)
    assert item[world_q.DOCKET_PETITION] is None and item[world_q.DOCKET_CASE] in w.records
    assert _kinds(_fold(w, d, _open("oc2", subject=OWNER))) == ["case.refused"]


def _before_the_duke(monkeypatch):
    """The owner's request is before a fired sitting of the Duke's council, and the Duke also holds a bench over the house the owner stands in (`off_house`), which can hear no request for the town."""
    w, d = _owner_files(**JUDGE)
    assert _kinds(_fold(w, d, _carry("c1", actor=OWNER, subject=PETITION))) == ["petition.carried"]
    w.dates["dt"] = {"id": "dt", "venue": "D", "holder": "off_duke", "due_at": w.tick, "fired": True}
    world_q.docketed(w, OWNER)[0]["date"] = "dt"
    w.offices["off_house"] = Office("off_house", "off_house", "Hh", ["determine"], faction="Valorsmark")
    w.offices["off_house"].scope_rung = "Hh"
    w.add_tenure(Tenure("t_house", DUKE, "off_house", "hold", since=0))
    return w, d


def test_a_judge_is_offered_the_ruling_whatever_is_first_on_his_mind_and_only_through_the_seat_that_can_give_it(monkeypatch):
    """HEAR/2: the question the Duke answers is about something else altogether; the request before him is still his to determine, on its own paper, through the council's seat and not through his house bench.
    CONTROL: with the request off the docket nothing is offered."""
    import dataclasses
    w, _ = _before_the_duke(monkeypatch)
    duke = w.persons[DUKE]
    duke.ledger.append(Claim("c_other", DUKE, "S", "shortfall:grain", 3, w.tick, "firsthand", 100, "own"))

    def offered():
        q = dataclasses.replace(world_q.questions_for(w, duke)[0], about="c_other")
        return [(c.subject, c.operands.get("via"), c.operands.get("hearing")) for c in opening_set(duke, View(DUKE, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "determine"]
    assert offered() == [(OWNER, "off_duke", PETITION)]
    from engine.season.decision.questions import aggregate_questions
    for rule in ("all", "one_per_source"):
        assert aggregate_questions(world_q.questions_for(w, duke), rule).hearings == ((OWNER, "off_duke", PETITION),), rule
    world_q.docketed(w, OWNER)[0]["matter"] = None
    assert offered() == []


def test_a_ruling_lands_on_the_matter_the_judge_chose(monkeypatch):
    """HEAR/2: the Duke chose to rule on the owner's request, and before the sitting a charge took its place on the docket: the ruling is refused, the man is bound to nothing, and the charge waits. CONTROL: the
    same ruling chosen on the charge is taken. The refusal closes his ruling on that paper alone, so the charge is still his to rule on in the same season."""
    from engine.season.data.verbs import refusal_key
    from engine.season.loop import resolve as _resolve_mod
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    w, d = _before_the_duke(monkeypatch)
    assert _kinds(_fold(w, d, _open("oc1", subject=OWNER))) == ["case.opened"]
    case = world_q.case_file_for(w, OWNER)
    snap = w._tenure_snapshot()
    assert _kinds(_fold(w, d, _determine("dt_old", subject=OWNER, hearing=PETITION)))[-1] == "determine.refused"
    assert not w._tenure_changes(snap) and world_q.docketed(w, OWNER)
    assert "matter.determined" in _kinds(_fold(w, d, _determine("dt_new", subject=OWNER, hearing=case)))
    old, new = (refusal_key("determine", OWNER, {"subject": OWNER, "hearing": paper}, "off_duke") for paper in (PETITION, case))
    assert old != new


def test_a_ruling_is_prompted_by_what_put_its_paper_before_the_room(monkeypatch):
    """HEAR/2: the Duke was answering a question about something else; his ruling on the owner's request cites the Event that docketed the request. CONTROL: a ruling that names no paper cites nothing of it."""
    import dataclasses
    from types import SimpleNamespace
    from engine.season.loop.resolve import _occasion_ids
    w, _ = _before_the_duke(monkeypatch)
    docketed, = (e.id for e in w.log if e.kind == "petition.carried")
    stamped = world_q.questions_for(w, w.persons[DUKE])[0]
    q = dataclasses.replace(stamped, source="claim_landed", about="c_other", referents=("S",), classes=tuple(rc for rc in stamped.classes if rc[1] != "Matter"))
    monkeypatch.setattr(type(w.acts), "scene_of", lambda self, i: SimpleNamespace(occasion=q))
    assert _occasion_ids(SimpleNamespace(_why={}), w, _determine("p1", subject=OWNER, hearing=PETITION)) == [docketed]
    assert docketed not in _occasion_ids(SimpleNamespace(_why={}), w, _determine("p2", subject=OWNER))
