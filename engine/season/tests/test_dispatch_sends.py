"""`IS-B3-FA-05` (V12 B21.57; CP-T09-08, CP-T09-07 (b)'s gate clause; closes `14_VERBS_BINDING_D` D4) -- A `dispatch` THAT SENDS:
the sender's act deposits the order, and the man's own `comply` is what moves him (A-24).

Every test drives the hand-built `tiny_world` (the Duke on `off_duke`, who grants `dispatch`; `p_mid`, an unseated clerk living at
S inside his land, whom his seat commands) through the real fold (`SeasonDriver.resolve`) and the real WITNESS. No test reads a
realm count: since B21.55 no `dispatch` forms in realm play (no ledger holds a `duty.taken` claim), so the realm cannot show one.
"""

from __future__ import annotations

from ..data.matrix import WriteClass
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q, world_q
from ..state.carriers import Act, Claim, Tenure
from ..state.gate import may_muster
from ..harness.scenarios import roads_end
from ._dispatch_realm import mend_order
from .test_in10_record_operands import _resolve

import pytest

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

DUKE, SEAT = "p_high", "off_duke"          # seated at D, standing at S; grants `dispatch`
MAN, FROM, TO = "p_mid", "S", "D"          # an unseated clerk in the Duke's land, sent one rung up
STRANGER = "p_king"                        # stands at R, outside the Duke's land, holds no seat of his own


def _world():
    """`tiny_world` at a MATTER barrier, the clerk standing at S where the Duke does (he witnesses what the Duke does)."""
    w = P.tiny_world()
    for t in w.persons[MAN].tenures:
        if t.live and t.kind in ("contain", "reside"):
            t.object = FROM
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


def _errands(w, p):
    """`(man, place)` for each errand `p` has (`_errand_rows`, less the seat)."""
    return tuple(row[:2] for row in world_q._errand_rows(w, p)[0])


def _witnessed(w, d, out):
    d.witness(mint_token(w, WriteClass.INTERIOR), out)


def _dispatch(w, d, key="d1", to=MAN, **payload):
    if "deed" not in payload:          # an order is of a kind: the place it names is one the Duke knows to be damaged
        payload = mend_order(w, DUKE, to, payload["dest"])
    out = _resolve(w, d, Act(id=key, actor=DUKE, verb="dispatch", via=SEAT, payload={"subject": to, **payload}))
    _witnessed(w, d, out)
    return out


def _answer(w, d, verb, rid, key="ans", who=MAN):
    from ._commit_helpers import answers_at
    with answers_at():                     # B28.03: the answer is drawn; this file reads its plumbing, so it folds at Success
        out = _resolve(w, d, Act(id=key, actor=who, verb=verb, payload={"subject": rid}))
    _witnessed(w, d, out)
    return out


def _place(w, pid):
    return world_q.place_of(w, pid)


def _kinds(out):
    return [e.kind for e in out]


def test_a_complied_dispatch_sends_the_man_by_the_road():
    """The sender's act moves nobody: it deposits the order (a `dispensation` addressed to the man, `at` the place) and the man
    learns it. His `comply` is the act that sends him, and he arrives when the road is done (v17 M.D1).
    CONTROL: the same act before the answer; a second `comply` on the order is refused (ED-FA-0059: an order is answered once), and a
    `comply` on a second order to the place he is now at moves nothing."""
    w, d = _world()
    sent = _dispatch(w, d, dest=TO)
    assert _kinds(sent) == ["order.given"], _kinds(sent)
    rec = w.records["rec:d1"]
    assert rec.kind == "dispensation" and world_q.order_destination(w, rec.id) == TO
    assert _place(w, MAN) == FROM and w.persons[MAN].under_way is None, "CONTROL: the sender's act moved nobody"
    assert any(c.subject == rec.id and c.predicate.startswith("content:") for c in w.persons[MAN].ledger), \
        "the man learned the order's terms (proclaimed)"
    assert rec.id in world_q.writs_addressed(w, w.persons[MAN]), "the order is his to answer"
    done = _answer(w, d, "comply", rec.id)
    assert _kinds(done) == ["compliance.given", "travel.ordered"], _kinds(done)
    assert _place(w, MAN) is None and w.persons[MAN].under_way.to == TO, "his own comply set him on the road"
    assert _kinds(roads_end(w, d)) == ["travel.moved"] and _place(w, MAN) == TO, "and he arrives"
    assert _kinds(_answer(w, d, "comply", rec.id, key="ans2")) == ["compliance.impossible"], "answered once"
    home = [t for t in w.persons[MAN].tenures if t.live and t.kind in ("contain", "reside")]
    for t in home:
        t.object = FROM          # no order sends a man to where he stands: he is back at S when the second is given, and at the place when he answers it
    w.discard_caches()
    assert _kinds(_dispatch(w, d, key="d2", dest=TO)) == ["order.given"]
    for t in home:
        t.object = TO
    w.discard_caches()
    again = _answer(w, d, "comply", "rec:d2", key="ans3")
    assert _kinds(again) == ["compliance.given"] and w.persons[MAN].under_way is None, "already there: answered, nothing to go to"


def test_the_giver_learns_that_a_man_sent_to_a_place_arrived():
    """ORDERS: obeyed is judged by the deed. The man's arrival reaches the one who sent him, as his answer does; before, the giver held only the word "I obey"."""
    w, d = _world()
    _dispatch(w, d, dest=TO)
    _answer(w, d, "comply", "rec:d1")
    def arrived_word():
        return [c for c in w.persons[DUKE].ledger if c.subject == MAN and c.predicate == "travel.moved"]
    assert not arrived_word(), "he has not arrived yet"
    assert w.records["rec:d1"].subject_matter["order"] == "mend"      # the order's kind is on the paper
    d.witness(mint_token(w, WriteClass.INTERIOR), roads_end(w, d))
    assert _place(w, MAN) == TO and arrived_word(), [(c.subject, c.predicate) for c in w.persons[DUKE].ledger]


def test_a_defied_dispatch_moves_nobody_and_is_read_by_the_issuer():
    """`evade / defy` is the other answer: the man stays, and the issuer's own ledger holds the withheld answer, which
    `person_q.suspicions` (the recall occasion's reading) counts. CONTROL: before the defiance the issuer's suspicion is zero."""
    w, d = _world()
    _dispatch(w, d, dest=TO)
    rec = w.records["rec:d1"]
    assert person_q.suspicions(w.persons[DUKE]).get(MAN, 0) == 0, "CONTROL"
    out = _answer(w, d, "evade / defy", rec.id)
    assert _kinds(out) == ["compliance.withheld"], _kinds(out)
    assert _place(w, MAN) == FROM and w.persons[MAN].under_way is None, "nobody moved"
    assert person_q.suspicions(w.persons[DUKE]).get(MAN, 0) == 1, "the issuer reads it"


def test_a_dispatch_to_a_man_outside_the_command_is_refused():
    """A-22: the seat orders only whom it commands. The King stands at R and holds no seat the Duke's may revoke, so it is
    refused (`dispatch.refused`) and deposits no order; sworn to the Duke's seat he is commanded and it is admitted. A destination
    outside the seat's purview (the realm above the Duke's duchy) is refused the same way. CONTROL: the admitted pair."""
    w, d = _world()
    refused = _dispatch(w, d, key="d_far", to=STRANGER, dest=TO)
    assert _kinds(refused) == ["dispatch.refused"] and "rec:d_far" not in w.records, _kinds(refused)
    bare = _resolve(w, d, Act(id="d_bare", actor=DUKE, verb="dispatch", via=SEAT, payload={"subject": MAN, "dest": TO}))
    assert _kinds(bare) == ["dispatch.refused"] and "rec:d_bare" not in w.records, "an order of no kind is not given"
    outside = _dispatch(w, d, key="d_up", dest="R")
    assert _kinds(outside) == ["dispatch.refused"] and "rec:d_up" not in w.records, "R is above the Duke's purview"
    w.add_tenure(Tenure("t_oath_king", STRANGER, SEAT, "oblige", 0))
    sent = _dispatch(w, d, key="d_sworn", to=STRANGER, dest=TO)
    assert _kinds(sent) == ["order.given"] and "rec:d_sworn" in w.records, "CONTROL: sworn, he is commanded"




def test_the_muster_basis_admits_a_sworn_man_who_is_no_member_of_the_seats_faction():
    """CP-T09-07 (b): `may_muster` admits a moved man holding a live `oblige` to `via`, as well as one committed to its faction.
    The Duke's seat grants the muster act (`dispatch`). CONTROL: the same man before he swears, and a man sworn to another seat."""
    w, _ = _world()
    assert not may_muster(w, DUKE, SEAT, MAN), "CONTROL: no oath, no commitment to the faction"
    w.add_tenure(Tenure("t_oath_other", MAN, "off_dicastery", "oblige", 0))
    assert not may_muster(w, DUKE, SEAT, MAN), "CONTROL: an oath to another seat is no tie to this one"
    w.add_tenure(Tenure("t_oath_mid", MAN, SEAT, "oblige", 0))
    assert may_muster(w, DUKE, SEAT, MAN), "sworn to the seat: mustered, though no member of its faction"


def _offered(w, pid, verb="dispatch"):
    from ..decision import opening_set
    from ..state.carriers import View
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, View(pid, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == verb]


def test_no_errand_sends_a_man_to_a_town_for_a_shortfall_or_a_siege():
    """ED-SE-0097: no order sends a man to a town for hunger or any shortfall, he has nothing to do there (a shortfall of grain and of salt at `Hh`, in the Duke's purview,
    heard by him, is no errand). Nor for a siege: a commander is told to muster, and with that order standing he is offered no journey. An errand that does send a man
    (a damaged harbour) is not ordered again while it stands, a paper handed over still stands, and a man already at the place is not sent."""
    short, _ = _world()
    duke = short.persons[DUKE]
    duke.ledger.append(Claim("c_oath_seen", DUKE, MAN, person_q.DUTY_TAKEN, True, 0, "firsthand", 100, "own"))
    duke.ledger.append(Claim("c_short", DUKE, "Hh", "shortfall:grain", 3, 0, "firsthand", 100, "own"))
    duke.ledger.append(Claim("c_salt", DUKE, "Hh", "shortfall:salt", 3, 0, "firsthand", 100, "own"))
    assert world_q.places_in_need(short, duke) == ("Hh",), "CONTROL: he has heard of the need"
    assert _errands(short, duke) == ()
    assert not [n for q in world_q.questions_for(short, duke) for _, n in q.occasions if n == "errand"]
    assert not [c for c in _offered(short, DUKE) if c.subject == MAN and c.operands.get("dest")]

    from .test_besieging import CROWN_TOWN, DUCHESS, DUCHESS_SEAT, KING, KING_SEAT, _besiege, _world as war
    MARSHAL = "p_npc_070"      # holds the Lowenritter's army; the King commands him
    w, d = war()
    w.rungs[w.offices[DUCHESS_SEAT].rung].stores["grain"] = 100000          # the besiegers are fed
    assert "siege.pressed" in _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    king = w.persons[KING]
    orders = lambda: [c.operands for c in _offered(w, KING) if c.subject == MARSHAL]
    assert orders() and all(o.get("deed") == "muster" and "dest" not in o for o in orders()), orders()
    assert (MARSHAL, CROWN_TOWN) not in _errands(w, king), "a siege is no errand to the town"
    _witnessed(w, d, _resolve(w, d, Act(id="mu1", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": MARSHAL, "deed": "muster"})))
    assert not orders(), "and no journey is offered once he is told to muster"

    from ..state.carriers import Site
    w, d = _world()
    w.sites["works_d"] = Site("works_d", "Hh", "harbour", condition=40)
    duke = w.persons[DUKE]
    duke.ledger.append(Claim("c_oath_seen", DUKE, MAN, person_q.DUTY_TAKEN, True, 0, "firsthand", 100, "own"))
    duke.ledger.append(Claim("c_worn", DUKE, "works_d", world_q.SITE_WORN_PREDICATE, 40, 0, "firsthand", 100, "own"))
    orders = lambda: [c.operands for c in _offered(w, DUKE) if c.subject == MAN]
    assert (MAN, "Hh") in _errands(w, duke)
    assert orders() and all(o.get("dest") == "Hh" and o.get("deed") == "mend" for o in orders()), orders()
    _dispatch(w, d, dest="Hh", deed="mend")
    assert (MAN, "Hh") not in _errands(w, duke), "the same pair is not ordered twice while the first stands"
    assert not orders(), "and no bare order to him either"
    for t in duke.tenures:          # handed over: the sender's hold on the paper closes, and the order still stands
        if t.kind == "hold" and t.object == "rec:d1":
            t.until = w.tick
    assert (MAN, "Hh") not in _errands(w, duke), "an order handed to the man still stands"
    for t in w.persons[MAN].tenures:
        if t.live and t.kind in ("contain", "reside"):
            t.object = "Hh"
    w.discard_caches()
    _answer(w, d, "comply", "rec:d1")
    assert (MAN, "Hh") not in _errands(w, duke), "and a man already there is not sent again"


def test_a_sworn_man_who_obeys_has_answered():
    """ED-FA-0059: a man already sworn to the seat opens no new obedience by complying, and the move changes only him. His answer is still
    recorded against the order: a second one is refused, and the issuer counts no silence when its last stage ripens."""
    w, d = _world()
    _dispatch(w, d, dest=TO)
    w.add_tenure(Tenure("t_sworn", MAN, SEAT, "oblige", since=0))
    rec = w.records["rec:d1"]
    assert _kinds(_answer(w, d, "comply", rec.id)) == ["compliance.given", "travel.ordered"]
    roads_end(w, d)                                           # nobody on a road answers anything (v17 M.D1)
    assert _kinds(_answer(w, d, "comply", rec.id, key="ans2")) == ["compliance.impossible"], "answered once"
    while w.tick <= max(st[0] for st in rec.stages):
        w.tick += 1
        _witnessed(w, d, d.matter(mint_token(w, WriteClass.MATTER), []))
    said = [c.predicate for c in w.persons[DUKE].ledger if c.subject == rec.id and c.predicate.startswith("compliance.")]
    assert "compliance.given" in said and "compliance.withheld" not in said, said


def test_a_town_under_siege_calls_his_commanders_to_muster():
    """ORDERS `muster`: the King, who has heard a town of his is besieged, is offered to tell the commander of a house's army to muster: no place, no march. The paper says `muster`; the raising is offered to him;
    when he raises men the King learns it."""
    from ..data.matrix import Step
    from ..decision import opening_set
    from ..seam.contest import Resolution
    from ..state.carriers import View
    from .test_besieging import CROWN_TOWN, DUCHESS, DUCHESS_SEAT, KING, KING_SEAT, _besiege, _world as war
    MARSHAL = "p_npc_070"      # holds the Lowenritter's army; the King commands him
    w, d = war()
    w.rungs[w.offices[DUCHESS_SEAT].rung].stores["grain"] = 100000          # the besiegers are fed
    assert "siege.pressed" in _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    def offered(pid, verb):
        p = w.persons[pid]
        return [c for q in world_q.questions_for(w, p) for c in opening_set(p, View(pid, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == verb]
    got = [c.operands for c in offered(KING, "dispatch") if c.subject == MARSHAL and c.operands.get("deed") == "muster"]
    assert got and not any("dest" in o for o in got), got
    _witnessed(w, d, _resolve(w, d, Act(id="mu1", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": MARSHAL, "deed": "muster"})))
    assert w.records["rec:mu1"].subject_matter["order"] == "muster" and w.records["rec:mu1"].subject_matter["at"] is None
    assert world_q.musters_due(w, w.persons[KING]) is not None and MARSHAL not in {m for m, _ in world_q.musters_due(w, w.persons[KING])}, "not told twice while the order stands"
    _answer(w, d, "comply", "rec:mu1", who=MARSHAL)
    raising = offered(MARSHAL, "recruit")
    assert raising, "the raising is offered to him"
    act = Act(id="mu2", actor=MARSHAL, verb="recruit", via=w.offices and next(t.object for t in w.persons[MARSHAL].tenures if t.kind == "hold" and t.live and t.object in w.offices), payload=dict(raising[0].operands))
    w.step, w.frozen = Step.RESOLVE, False          # the levy is drawn: planted at Success, this file reads its plumbing
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    d.act_of.update({e.id: act for e in out})       # as `resolve` notes it for WITNESS
    _witnessed(w, d, out)
    assert [e.kind for e in out] == ["army.recruited", "men.levied"], [e.kind for e in out]
    assert any(c.predicate == "army.recruited" for c in w.persons[KING].ledger), [(c.subject, c.predicate) for c in w.persons[KING].ledger][-6:]

def test_a_man_in_a_besieged_town_is_told_to_hold_it_and_a_season_on_is_seen_there():
    """ORDERS `hold`: a commanded man already in a town the King has heard is besieged is offered the order to stay; a season on, still there, the King learns it; a man gone by then tells him nothing."""
    from ..decision import opening_set
    from ..state.carriers import View
    from .test_besieging import CROWN_TOWN, DUCHESS, DUCHESS_SEAT, KING, KING_SEAT, _besiege, _world as war
    MARSHAL = "p_npc_070"
    w, d = war()
    w.rungs[w.offices[DUCHESS_SEAT].rung].stores["grain"] = 100000
    assert "siege.pressed" in _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    for t in w.persons[MARSHAL].tenures:
        if t.live and t.kind in ("contain", "reside"):
            t.object = CROWN_TOWN
    w.discard_caches()
    king = w.persons[KING]
    assert (MARSHAL, CROWN_TOWN) in [r[:2] for r in world_q.holds_due(w, king)]
    got = [c.operands for q in world_q.questions_for(w, king) for c in opening_set(king, View(KING, [], w.fixtures.get("view_k"), q), q, w.fixtures)
           if c.verb == "dispatch" and c.subject == MARSHAL and c.operands.get("deed") == "hold"]
    assert got and all(o["dest"] == CROWN_TOWN for o in got), got
    _witnessed(w, d, _resolve(w, d, Act(id="ho1", actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": MARSHAL, "dest": CROWN_TOWN, "deed": "hold"})))
    assert w.records["rec:ho1"].subject_matter["order"] == "hold"
    assert MARSHAL not in {r[0] for r in world_q.holds_due(w, w.persons[KING])}, "not told twice while the order stands"
    held = lambda: any(c.subject == "rec:ho1" and c.predicate == "order.held" for c in w.persons[KING].ledger)
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert not held(), "the season it was given"
    w.tick += 1
    d.lap = 0                     # a new season opens at its first stretch
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert held()


def test_a_sitting_he_has_heard_of_calls_for_his_man():
    """ORDERS `attend`: a court to come at a place in the seat's purview, that the Duke has heard of, is an errand for a man it has not called: the order names the venue and says `attend`."""
    from ..queries.world_q import SCHEDULED_KIND
    from ..decision import opening_set
    from ..state.carriers import View
    w, d = _world()
    lord = w.persons[DUKE]
    lord.ledger.append(Claim("c_oath_seen", DUKE, MAN, person_q.DUTY_TAKEN, True, 0, "firsthand", 100, "own"))
    w.dates["court1"] = {"venue": TO, "due_at": w.tick + 1, "called": ()}
    assert world_q._attend_rows(w, lord, world_q._dispatch_seats(w, lord)) == [], "CONTROL: a court he has not heard of"
    lord.ledger.append(Claim("c_court", DUKE, "court1", SCHEDULED_KIND, True, 0, "firsthand", 100, "own"))
    assert (MAN, TO) in {r[:2] for r in world_q._attend_rows(w, lord, world_q._dispatch_seats(w, lord))}
    q = world_q.questions_for(w, lord)[0]
    got = [c.operands for c in opening_set(lord, View(DUKE, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "dispatch" and c.subject == MAN]
    assert got and all(o.get("deed") == "attend" and o.get("dest") == TO for o in got), got
    w.dates["court1"]["called"] = (MAN,)
    assert world_q._attend_rows(w, lord, world_q._dispatch_seats(w, lord)) == [], "a man already called is not ordered"




def test_the_giver_learns_that_the_order_to_mend_was_carried_out():
    """ORDERS `mend`: the man ordered to the place mends the work there, and the Event that says so reaches who sent him."""
    from ..data.matrix import Step
    from ..seam.contest import Resolution
    from ..state.carriers import Site
    w, d = _world()
    w.sites["works_d"] = Site("works_d", "Hh", "harbour", condition=40)
    w.persons[DUKE].ledger.append(Claim("c_worn", DUKE, "works_d", world_q.SITE_WORN_PREDICATE, 40, 0, "firsthand", 100, "own"))      # the giver's news; the man has none
    _resolve(w, d, Act(id="m1", actor=DUKE, verb="dispatch", via=SEAT, payload={"subject": MAN, "dest": "Hh", "deed": "mend"}))
    assert w.records["rec:m1"].subject_matter["order"] == "mend"
    _witnessed(w, d, [e for e in w.log if e.kind == "order.given"])
    _answer(w, d, "comply", "rec:m1")
    d.witness(mint_token(w, WriteClass.INTERIOR), roads_end(w, d))
    assert [(c.source, c.chain) for c in w.persons[MAN].ledger if c.subject == "works_d" and c.predicate == world_q.SITE_WORN_PREDICATE] == [("told_by", (DUKE,))]
    offered = _offered(w, MAN, "restore")
    assert any(c.subject == "works_d" for c in offered), [(c.verb, c.subject) for c in offered]
    w.step, w.frozen = Step.RESOLVE, False          # the work is drawn: planted at Success, this file reads its plumbing
    act = Act(id="m2", actor=MAN, verb="restore", payload={"subject": "works_d", "site": "works_d"})
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    d.act_of.update({e.id: act for e in out})       # as `resolve` notes it for WITNESS
    _witnessed(w, d, out)
    assert [e.kind for e in out] == ["site.restored"], [e.kind for e in out]
    assert any(c.subject == "works_d" and c.predicate == "site.restored" for c in w.persons[DUKE].ledger), [(c.subject, c.predicate) for c in w.persons[DUKE].ledger]


def test_a_sitting_his_man_cannot_reach_before_it_ends_calls_for_nobody():
    """ORDERS `attend`: the errand stands only while the man, by his road from where he is, can be there before the sitting's last day is over: not offered for one too near, and refused when
    given on a day too late. CONTROL: the last day from which he can still arrive."""
    w, d = _world()
    lord = w.persons[DUKE]
    lord.ledger.append(Claim("c_oath_seen", DUKE, MAN, person_q.DUTY_TAKEN, True, 0, "firsthand", 100, "own"))
    lord.ledger.append(Claim("c_court", DUKE, "court1", world_q.SCHEDULED_KIND, True, 0, "firsthand", 100, "own"))
    road = world_q.road_to_sitting(w, FROM, TO)[0]
    fx, now = w.fixtures, world_q.opening(w)
    ridden = world_q.road_days(w, world_q.place_of(w, DUKE), FROM, "rider")     # the order is carried to him, and he takes it up at his next opening
    arrives = world_q.day_after(fx, world_q.next_opening(fx, world_q.day_after(fx, now, ridden)), road)
    assert arrives[0] == w.tick, "the hand-built road fits one season"
    in_time = arrives[1] - world_q.COURT_DAYS + 1      # the sitting's last day is `due_day + COURT_DAYS - 1`
    w.dates["court1"] = {"venue": TO, "due_at": w.tick, "due_day": in_time - 1, "called": ()}
    assert world_q._attend_rows(w, lord, world_q._dispatch_seats(w, lord)) == [], "he would arrive after it ended"
    w.dates["court1"]["due_day"] = in_time
    assert (MAN, TO) in {r[:2] for r in world_q._attend_rows(w, lord, world_q._dispatch_seats(w, lord))}, "CONTROL: he arrives on its last day"
    late = _resolve(w, d, Act(id="at_late", actor=DUKE, verb="dispatch", via=SEAT, day=world_q.next_opening(fx, now)[1] + 1, payload={"subject": MAN, "dest": TO, "deed": "attend"}))
    assert _kinds(late) == ["dispatch.refused"] and "rec:at_late" not in w.records, _kinds(late)
    sent = _resolve(w, d, Act(id="at_ok", actor=DUKE, verb="dispatch", via=SEAT, day=now[1], payload={"subject": MAN, "dest": TO, "deed": "attend"}))
    assert _kinds(sent) == ["order.given"], _kinds(sent)


def test_a_siege_lifted_before_the_order_is_given_refuses_it():
    """ORDERS `hold`: chosen while the town was besieged, given after the siege lifted: the fold asks the errand again and refuses it. CONTROL: the same order while the siege stands."""
    from .test_besieging import CROWN_TOWN, DUCHESS, DUCHESS_SEAT, KING, KING_SEAT, _besiege, _world as war
    MARSHAL = "p_npc_070"
    w, d = war()
    w.rungs[w.offices[DUCHESS_SEAT].rung].stores["grain"] = 100000          # the besiegers are fed
    assert "siege.pressed" in _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    for x in w.persons[MARSHAL].tenures:
        if x.live and x.kind in ("contain", "reside"):
            x.object = CROWN_TOWN
    w.discard_caches()
    assert (MARSHAL, CROWN_TOWN) in [r[:2] for r in world_q.holds_due(w, w.persons[KING])], "the errand he would choose"
    siege = w.persons[DUCHESS].under_way
    hold = lambda key: _resolve(w, d, Act(id=key, actor=KING, verb="dispatch", via=KING_SEAT, payload={"subject": MARSHAL, "dest": CROWN_TOWN, "deed": "hold"}))
    w.persons[DUCHESS].under_way = None
    w.discard_caches()
    assert _kinds(hold("late")) == ["dispatch.refused"] and "rec:late" not in w.records
    w.persons[DUCHESS].under_way = siege
    w.discard_caches()
    assert _kinds(hold("ok")) == ["order.given"], "CONTROL"
