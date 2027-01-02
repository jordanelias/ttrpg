"""ED-IN-0659, ED-IN-0660: A CAUSE WITH NO HEAD'S SEAT IS KNOWN ONLY BY ITS PEOPLE, and a pledge that may stand beside another leaves somebody their house's. The Restoration is one.

Falsifiers: a town's lord who belongs in secret leaves the town held by nobody; somebody is turned toward a member they never heard of; somebody walks up to a hidden body, or is brought in with nothing at stake; word of a joining
tells nobody of the body joined; a member of another circle is known on the first day; an outsider heads it; who belongs is told as a trifle."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.rosters import CHANNEL_CLAIM_SOURCE, COMPATIBLE_WITH, FACTION_BY_PROP, HEAD_SEAT, known_by_its_people
from ..decision import choose
from ..decision.choose import between_oaths, leaving_steps
from ..decision.options import Candidate, _admitters
from ..queries import world_q
from ..harness.act_render import Words
from ..harness.chronicle import telling
from ..loop.witness import OPEN_LEADERS
from ..queries.person_q import JOINED_KIND, brought_by, cited_said, heard_in, heard_to_belong, hidden_houses_of, regard, stake_in, telling_costs
from ..state.carriers import Claim, Tenure

CAUSE, NAME = "fac_restoration_movement", "Restoration Movement"
VOSSEN, VEDEL, HANN, ASKELAND, ELDER, QUEEN, KING = "p_npc_003", "p_npc_088", "p_npc_041", "p_npc_087", "p_npc_109", "p_npc_032", "p_npc_020"


@pytest.fixture()
def realm():
    return build_realm(0)


def _plain(w):
    """Somebody of name with no post, who has heard of nobody that they belong to the cause, and does not belong themself."""
    return next(p for p in (w.persons[i] for i in sorted(w.persons)) if not p.is_cohort and not w.seat_holds(p.id) and CAUSE not in world_q.own_factions(w, p)
                and not any(c.touched == CAUSE for c in p.ledger))


def _hears(p, who):
    p.ledger.append(Claim(f"c_heard_{p.id}_{who}", p.id, who, JOINED_KIND, 1, -1, CHANNEL_CLAIM_SOURCE["reach"], 0.9, "own", touched=CAUSE))


def test_a_lord_who_belongs_beside_their_house_keeps_the_town_for_it(monkeypatch):
    w = build_realm(0)
    town, lord = next((r, t.subject) for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and (t := world_q.governing_hold(w, r)) is not None
                      and FACTION_BY_PROP.get(world_q.faction_holding(w, t.subject)) not in (None, NAME) and not world_q.headed_houses(w, t.subject))
    house = world_q.holder_faction_of(w, town)
    w.persons[lord].tenures.append(Tenure("t_secret", lord, CAUSE, "commit", since=0))
    assert set(world_q.own_factions(w, w.persons[lord])) == {house, CAUSE}
    with monkeypatch.context() as m:
        m.delitem(COMPATIBLE_WITH, NAME)
        assert world_q.holder_faction_of(w, town) is None, "control: of two pledges that may not stand together, none is theirs"
    assert (world_q.holder_faction_of(w, town), world_q.sworn_faction(w, lord)) == (house, house)


def test_it_is_judged_by_those_one_has_heard_belong_and_heard_of_by_word_of_them(realm):
    p = _plain(realm)
    assert world_q.faction_regarded(realm, p, CAUSE) == () and CAUSE not in world_q.propositions_heard(realm, p)
    _hears(p, VEDEL)
    assert world_q.faction_regarded(realm, p, CAUSE) == (VEDEL,), "judged by somebody they never heard belongs"
    assert CAUSE in world_q.propositions_heard(realm, p)


def _told_by(p, who):
    p.ledger.append(Claim(f"c_told_{p.id}_{who}", p.id, who, JOINED_KIND, 1, 0, "told_by", 0.9, (p.id, who), touched=CAUSE, chain=(who,)))


def test_one_is_brought_in_by_a_member_who_has_told_them_so_whatever_their_post(realm):
    """Emil Nordholt's mother is buried by the old rite: he has a stake planted here as a faith. Everybody has heard of Hann, and nobody walks up to him for it."""
    fx = realm.fixtures
    clerk = realm.persons["p_npc_093"]
    seated = next(h for h in sorted(realm.persons) if h != clerk.id and realm.seat_holds(h))
    clerk.conviction = {**clerk.conviction, "einhir_restoration": 5}
    _hears(clerk, HANN)
    assert _admitters(clerk, CAUSE, fx) == (), "walked up to somebody they had only heard of"
    _told_by(clerk, seated)
    assert _admitters(clerk, CAUSE, fx) == (seated,)
    clerk.ledger[-1].visibility = (seated, VEDEL)
    assert brought_by(clerk.ledger, CAUSE) == (), "taken for somebody told, who only overheard it confided to another"
    clerk.ledger[-1].visibility = (clerk.id, seated)
    clerk.conviction = {**clerk.conviction, "einhir_restoration": 1}
    clerk.stance = [*clerk.stance, (seated, 5, 5), (KING, 5, 5)]
    assert _admitters(clerk, CAUSE, fx) == (), "joined for a friend's asking, with nothing at stake"


def test_on_the_first_day_each_circle_knows_itself_and_the_rest_know_hann(realm):
    knows = lambda of: {x for x, p in realm.persons.items() if not p.is_cohort and x != of and of in heard_to_belong(p.ledger, CAUSE)}
    assert known_by_its_people(NAME) and not known_by_its_people("Church of Solmund")
    assert {m: knows(m) for m in (VOSSEN, VEDEL, ASKELAND, ELDER)} == {VOSSEN: {HANN, VEDEL, QUEEN}, VEDEL: {VOSSEN, ASKELAND, ELDER}, ASKELAND: {VEDEL}, ELDER: {VEDEL}}
    assert {KING, "p_npc_021", "p_npc_038"} <= knows(HANN)
    assert OPEN_LEADERS == {HANN} and all(c.visibility == "own" for p in realm.persons.values() for c in p.ledger if c.touched == CAUSE and c.subject == HANN)
    assert not any(c.subject == CAUSE for p in realm.persons.values() for c in p.ledger if CAUSE not in world_q.own_factions(realm, p)), "told the creed of a house that hides"
    assert world_q.head(realm, CAUSE) is None and NAME not in HEAD_SEAT and not any(o.faction == NAME for o in realm.offices.values()), "there is a post for an outsider to fill"


def test_word_of_their_lord_s_house_does_not_undo_word_that_they_belong_in_secret(realm):
    """CONTROL: to have joined a house it may not stand beside does."""
    p = _plain(realm)
    _hears(p, VEDEL)
    later = lambda house: p.ledger.append(Claim(f"c_later_{house}", p.id, VEDEL, JOINED_KIND, 1, 0, CHANNEL_CLAIM_SOURCE["reach"], 0.9, "own", touched=house))
    later("fac_varfell")
    assert heard_in(p.ledger, VEDEL, CAUSE) and hidden_houses_of(p.ledger, VEDEL) == {CAUSE}
    later(next(x for x in sorted(FACTION_BY_PROP) if FACTION_BY_PROP[x] not in (*COMPATIBLE_WITH[NAME], NAME)))
    assert not heard_in(p.ledger, VEDEL, CAUSE)


def test_who_belongs_is_no_trifle_to_tell(realm):
    """Vedel, asked by the Inquisitor: to name Vossen breaks a confidence. CONTROL: to name Hann, whom everybody has heard of, costs nothing."""
    p = realm.persons[VEDEL]
    said = lambda who: cited_said(next(c for c in p.ledger if c.subject == who and c.touched == CAUSE))
    assert telling_costs(p, "p_npc_004", said(VOSSEN)) >= 2.0 > telling_costs(p, "p_npc_004", said(HANN))


def test_to_belong_beside_a_house_breaks_its_oath_and_gives_up_no_post(realm, monkeypatch):
    fx = realm.fixtures
    torberg = realm.persons["p_npc_082"]        # the Duke's military jarl, who holds to the old faith and thinks no ill of the Duke
    assert stake_in(torberg, CAUSE, ["fac_varfell"], fx) and regard(torberg, "p_npc_052", fx) >= 0
    steps = leaving_steps(torberg, Candidate("commit", CAUSE, {"to": ELDER}), fx, {})
    assert steps["sworn_lord"] < 0 < steps["faith"] and steps["post"] == 0, steps
    # and the account of their choices says so: as they join, and after; CONTROL: not before, nor of a deed against somebody of neither
    duke, stranger = "p_npc_052", _plain(realm).id
    torn = lambda verb, subject, **ops: between_oaths(torberg, Candidate(verb, subject, ops), fx)
    _hears(torberg, VEDEL)
    assert torn("commit", CAUSE, to=VEDEL) and not torn("arrest", VEDEL) and not torn("conspire", duke)
    torberg.tenures.append(Tenure("t_beside", torberg.id, CAUSE, "commit", since=0))
    named = cited_said(torberg.ledger[-1])
    assert torn("arrest", VEDEL) and torn("conspire", duke) and torn("tell", VEDEL, to=duke, said=named)
    assert not torn("arrest", stranger) and not torn("tell", VEDEL, to=VEDEL, said=named) and not torn("train", duke)
    monkeypatch.setattr(choose, "order_read", lambda _ledger, order: {"touches": (VEDEL,) if order == "rec:hers" else (stranger,)})
    assert all(torn(v, "rec:hers") and not torn(v, "rec:another") for v in choose.ANSWER_VERBS)
    assert Words(realm, telling(), {}).account(["stance:faith", "oath"]) == "because it was what they believed, though it went against another oath of theirs"
    plain = leaving_steps(torberg, Candidate("commit", "fac_hafenmark", {"to": "p_npc_050"}), fx, {})
    assert plain["post"] < 0, "control: to join another house is to leave his own"
