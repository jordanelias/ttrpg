"""ONE READING OF NEARNESS (ED-IN-0654): whose business a thing is, and by what tie, as the person holds it (`person_q.bears`, `ties_to`). On the opening world's own people."""
import copy

import pytest

from ..boot.realm import build_realm
from ..data.rosters import NEARNESS, OWN_WORTH
from ..epistemic import Seen
from ..harness.probes import tiny_world
from ..queries import person_q, world_q
from ..queries.person_q import HELD_BY_PREDICATE, bears, own_by, ties_to
from ..state.carriers import Claim, Person, Tenure


@pytest.fixture(scope="module")
def w():
    return build_realm(1)


def _with(p, *claims, stance=None, tenures=()):
    q = copy.copy(p)
    q.ledger = [*p.ledger, *claims]
    q.tenures = [*p.tenures, *tenures]
    if stance is not None:
        q.stance = stance
    return q


def _kin_pair(w):
    """Somebody, and a close relation of theirs who is nothing else to them but kin."""
    return next((p, t.object) for p in w.persons.values() for t in p.tenures if t.kind == "kin" and t.live and not p.is_cohort)


def _held(p, thing, holder):
    return Claim("c_held_test", p.id, thing, HELD_BY_PREDICATE, holder, 9, "told_by", 100, "own", 1)


def test_what_a_brother_holds_is_half_as_near_as_the_brother_and_the_path_says_so(w):
    p, kin = _kin_pair(w)
    assert bears(p, kin) == (5.0, (("kin", kin),))
    assert bears(p, "s_a_mill") == (0.0, ())
    assert bears(_with(p, _held(p, "s_a_mill", kin)), "s_a_mill") == (2.5, (("kin", kin), ("holds", "s_a_mill")))


def test_it_is_what_they_believe_and_not_what_is_so(w):
    """A false belief gives a false tie; and a true holding they have not heard of gives none."""
    p, kin = _kin_pair(w)
    w.persons[kin].tenures.append(edge := Tenure("t_mill", kin, "s_true_mill", "hold", 0))
    try:
        assert bears(p, "s_true_mill") == (0.0, ())
    finally:
        w.persons[kin].tenures.remove(edge)
    assert bears(_with(p, _held(p, "s_a_mill", kin)), "s_a_mill")[0] and all(t.object != "s_a_mill" for t in w.persons[kin].tenures)


def test_it_stops_at_the_second_step(w):
    """The kin of somebody who holds something of one's brother's is nothing to one."""
    p, kin = _kin_pair(w)
    far = next(x.id for x in w.persons.values() if not x.is_cohort and bears(p, x.id) == (0.0, ()))
    q = _with(p, _held(p, "s_a_mill", kin), Claim("c_far", p.id, "s_a_mill", "kin:sibling", far, 0, "told_by", 100, "own"))
    assert bears(q, "s_a_mill")[0] == 2.5 and bears(q, far) == (0.0, ())


def test_hatred_is_near_and_not_dear(w):
    p = next(p for p in w.persons.values() if not p.is_cohort)
    foe = next(x.id for x in w.persons.values() if not x.is_cohort and not ties_to(p, x.id))
    q = _with(p, stance=[*p.stance, (foe, -1, 4)])
    assert bears(q, foe) == (4.0, (("hated", foe),)) and own_by(q, foe) == ("", 0.0)


def test_a_post_and_a_lord_are_near_and_add_no_liking(w):
    sworn = next(p for p in w.persons.values() if not p.is_cohort and any(t.sworn and t.live for t in p.tenures))
    seat = next(t.object for t in sworn.tenures if t.sworn and t.live)
    lord = world_q.hold_force(w, seat).subject
    assert ties_to(sworn, lord)["lord"] == NEARNESS["lord"] and "lord" not in OWN_WORTH and own_by(sworn, lord)[0] != "lord"
    holder = w.persons[lord]
    assert ties_to(holder, seat)["post"] == NEARNESS["post"] and own_by(holder, seat)[0] in ("", "charge")


def test_a_tie_is_read_as_it_stood_and_the_dead_are_still_kin(w):
    p, kin = _kin_pair(w)
    gone = copy.copy(next(t for t in p.tenures if t.kind == "kin" and t.object == kin))
    gone.until = 3
    q = copy.copy(p)
    q.tenures = [t for t in p.tenures if not (t.kind == "kin" and t.object == kin)] + [gone]
    q.ledger = [c for c in p.ledger if c.subject != kin]
    assert "kin" in ties_to(q, kin, then=2) and "kin" not in ties_to(q, kin, then=5) and "kin" in ties_to(q, kin, gone=True) and "kin" not in ties_to(q, kin)


def test_a_friend_s_killer_is_named_however_late_the_news_comes():
    """The death ends the tie in the season it happens; a letter about it may be a season on the road. CONTROL: of somebody who was nothing to them, nobody is named."""
    stratum = sorted(person_q._KIND_STRATA["person.died"])[0]
    for friend in (True, False):
        p = Person("p_a", "p_a", tenures=[Tenure("t_f", "p_a", "p_dead", "tie", 0, until=3)] if friend else [])
        p.ledger = [Claim("c_d", p.id, "p_dead", "person.died", True, 4, "firsthand", 100, "own"), Claim("c_s", p.id, "p_dead", "seen", Seen(stratum=stratum, who="p_slayer"), 4, "firsthand", 100, "own")]
        w = tiny_world()
        w.tick = 4
        w.persons.update({x.id: x for x in (p, Person("p_slayer", "p_slayer"))})
        assert world_q.bereaved_by(w, p) == (("p_slayer",) if friend else ())
