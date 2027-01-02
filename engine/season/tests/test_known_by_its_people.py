"""ED-IN-0659: A CAUSE WITH NO HEAD'S SEAT IS KNOWN ONLY BY ITS PEOPLE, and a pledge that may stand beside another leaves somebody their house's.

Falsifiers: a town's lord who belongs in secret leaves the town held by nobody; somebody is turned toward a member they never heard of; a member with a post cannot be asked; word of a joining
tells nobody of the body joined. The Restoration is planted without its seat: no body ships so yet."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.rosters import CHANNEL_CLAIM_SOURCE, COMPATIBLE_WITH, FACTION_BY_PROP, HEAD_SEAT, known_by_its_people
from ..decision.options import _admitters
from ..queries import world_q
from ..queries.person_q import JOINED_KIND
from ..state.carriers import Claim, Tenure

CAUSE, NAME = "fac_restoration_movement", "Restoration Movement"
VOSSEN, VEDEL, HANN = "p_npc_003", "p_npc_088", "p_npc_041"


@pytest.fixture()
def seatless(monkeypatch):
    monkeypatch.delitem(HEAD_SEAT, NAME)
    assert known_by_its_people(NAME) and not known_by_its_people("Church of Solmund")


@pytest.fixture(scope="module")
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
    assert world_q.holder_faction_of(w, town) is None, "control: of two pledges that may not stand together, none is theirs"
    monkeypatch.setitem(COMPATIBLE_WITH, NAME, [FACTION_BY_PROP[house]])
    assert (world_q.holder_faction_of(w, town), world_q.sworn_faction(w, lord)) == (house, house)


def test_it_is_judged_by_those_one_has_heard_belong_and_heard_of_by_word_of_them(realm, seatless):
    p = _plain(realm)
    assert world_q.faction_regarded(realm, p, CAUSE) == () and CAUSE not in world_q.propositions_heard(realm, p)
    _hears(p, VEDEL)
    assert world_q.faction_regarded(realm, p, CAUSE) == (VEDEL,), "judged by somebody they never heard belongs"
    assert CAUSE in world_q.propositions_heard(realm, p)


def test_a_member_known_for_a_post_can_still_be_asked(realm, seatless):
    p = next(x for x in (realm.persons[i] for i in sorted(realm.persons)) if not x.is_cohort and CAUSE not in world_q.own_factions(realm, x)
             and any(c.touched == CAUSE and c.subject == HANN for c in x.ledger))
    seated = next(h for h in sorted(realm.persons) if h != p.id and realm.seat_holds(h) and any(c.subject == realm.seat_holds(h)[0].object and c.value == h for c in p.ledger)
                  and not any(c.touched == CAUSE and c.subject == h for c in p.ledger))
    p.ledger.append(Claim(f"c_known_{seated}", p.id, seated, "exists:Person", True, -1, CHANNEL_CLAIM_SOURCE["reach"], 0.9, "own"))
    assert seated not in _admitters(p, CAUSE)
    _hears(p, seated)
    assert seated in _admitters(p, CAUSE)
