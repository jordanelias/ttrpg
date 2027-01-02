"""WHAT PEOPLE TURN TO FIRST (ED-IN-0654): how near a matter is, times how much hangs on it (`world_q.attention_key`, `matter_bears`, `bears_on`). Small hand-made people, and the opening realm for the map."""
import dataclasses

from ..boot.realm import build_realm
from ..data.requires import SHORTFALL_PREDICATE
from ..queries import person_q, world_q
from ..state.carriers import Person, Tenure
from .test_in57_attention_tiers import PURSUITS, _ambitious, _claim, _deed_kinds, _world_with

WOUND, DEATH, INSULT = "body.changed", "person.died", "bond.refused"


def _done(cid, holder, kind, to, by=None, value=True):
    return dataclasses.replace(_claim(cid, holder, to, kind, value), touched=to, doer=by)


def _order(w, p):
    return [q.about for q in world_q.questions_for(w, p)]


def _somebody(*kin):
    """A person with an aim about X, `kin` for family, and somebody living in their town whom they know."""
    p, w = _ambitious()
    for x in kin:
        w.persons[x] = Person(x, x)
        p.tenures.append(Tenure(f"t_{x}", p.id, x, "kin", 0, payload="sibling"))
    for x in ("p_stranger", "p_other"):
        w.persons[x] = Person(x, x)
    return p, w


def test_a_grave_loss_comes_before_one_s_own_want_and_the_want_before_a_slight():
    p, w = _somebody("p_bro")
    p.ledger += [_done("c_0", p.id, INSULT, p.id), _done("c_1", p.id, WOUND, "p_bro")]
    assert _order(w, p) == ["c_1", "o_x", "c_0"]


def test_a_harm_is_as_near_as_whoever_it_was_done_to_and_not_whoever_did_it():
    """A brother wounded, and a stranger wounded by the brother: the second is no such matter. CONTROL: with the two hurt alike near, the newest first."""
    p, w = _somebody("p_bro")
    hurt, did = _done("c_hurt", p.id, WOUND, "p_bro"), _done("c_did", p.id, WOUND, "p_stranger", by="p_bro")
    p.ledger += [did, hurt]
    assert _order(w, p).index("c_hurt") < _order(w, p).index("o_x") < _order(w, p).index("c_did")
    p.tenures.append(Tenure("t_s", p.id, "p_stranger", "kin", 0, payload="sibling"))
    p.ledger[-2] = dataclasses.replace(did, lap=4)
    assert _order(w, p)[:2] == ["c_did", "c_hurt"]


def test_a_death_before_a_wound_before_a_slight_to_the_same_person():
    p, w = _somebody("p_bro")
    p.ledger += [_done("c_0", p.id, INSULT, "p_bro"), _done("c_1", p.id, WOUND, "p_bro"), _done("c_2", p.id, "arrest.made", "p_bro")]
    assert [a for a in _order(w, p) if a != "o_x"] == ["c_2", "c_1", "c_0"]


def test_the_echo_of_one_s_own_act_comes_last_unless_it_is_about_what_one_holds():
    p, w = _somebody()
    p.tenures += [Tenure("t_x", p.id, "X", "hold", 0), Tenure("t_y", p.id, "Y", "hold", 0)]
    for doer in (p.id, None, "p_other"):
        p.ledger[:] = [dataclasses.replace(_claim("c_me", p.id, p.id, "release.refused", True), doer=doer), dataclasses.replace(_claim("c_y", p.id, "Y", "release.refused", True), doer=doer),
                       _claim("c_zz", p.id, "Y", "speech.made", True)]
        order = _order(w, p)
        assert (order[-1] == "c_me") is (doer == p.id), (doer, order)       # CONTROL: another's act, or nobody's known, is news
        assert order.index("c_y") < order.index("c_zz"), (doer, order)


def test_what_one_holds_dear_makes_a_stranger_s_affair_one_s_own_but_no_nearer_than_a_friend():
    p, w = _somebody()
    _, big = _deed_kinds(PURSUITS)
    claim = _claim("c_d", p.id, "p_stranger", big, True)
    near = {}
    for name, pursuits in (("cares", dict(PURSUITS)), ("cares more", {k: 50 * v for k, v in PURSUITS.items()}), ("does not", {})):
        p.pursuits, p.ledger[:] = pursuits, [claim]
        q = next(q for q in world_q.questions_for(w, p) if q.about == "c_d")
        near[name] = -world_q.attention_key(w, p)(q)[1] / world_q.NEWS_SIZE
    assert near["does not"] == 0.0 < near["cares"] <= near["cares more"] <= 2.0 + 1e-9, near


def test_a_want_of_food_in_one_s_charge_is_graver_than_news_of_it():
    p, w = _somebody()
    p.tenures.append(Tenure("t_y", p.id, "Y", "hold", 0))
    p.ledger += [_claim("c_0", p.id, "Y", "stores.changed", 3), _claim("c_1", p.id, "Y", f"{SHORTFALL_PREDICATE}:grain", 8)]
    assert _order(w, p) == ["c_1", "o_x", "c_0"]


def test_places_fade_by_the_ladder_up_from_home_and_down_from_a_post():
    """A king is not equally concerned with every town of the realm; what he holds himself is nearer than what lies under it; and a realm's business reaches everybody in it, a little."""
    w = build_realm(1)
    king = w.persons[world_q.hold_force(w, "off_king").subject]
    at = world_q.near_ground(w, king)
    home = world_q.home_town(w, king.id)
    held = {t.object for t in king.tenures if t.kind == "hold"}
    far = next(r for r, x in sorted(w.rungs.items()) if x.kind == "settlement" and world_q.REALM_RUNG in world_q.ancestry(w, r) and not held & set(world_q.ancestry(w, r))
               and not {w.offices[o].rung for o in held if o in w.offices and o != "off_king"} & set(world_q.ancestry(w, r)))
    assert at(home)[0] == 3.0 and at(far)[0] < at(world_q.parent_of(w, far))[0] < at(world_q.REALM_RUNG)[0] == 2.0
    somebody = next(p for p in w.persons.values() if not p.is_cohort and not w.seat_holds(p.id) and not any(t.kind == "hold" and t.object in w.rungs for t in p.tenures) and world_q.home_town(w, p.id))
    at = world_q.near_ground(w, somebody)
    town = world_q.home_town(w, somebody.id)
    up = [at(r)[0] for r in dict.fromkeys((town, *world_q.ancestry(w, town)))]
    assert up == sorted(up, reverse=True) and up[0] == 3.0 and up[1] == 1.5 and up[-1] == 0.5
    lives = next(x for x in w.persons.values() if world_q.home_town(w, x.id) == "set_s_001" and not x.is_cohort and not w.seat_holds(x.id))
    here = [x.id for x in w.persons.values() if x.id != lives.id and not x.is_cohort and world_q.settlement_at(w, world_q.place_of(w, x.id)) == "set_s_001" and not person_q.bears(lives, x.id)[0]]
    at = world_q.near_ground(w, lives)
    assert here and {world_q.bears_on(w, lives, x, frozenset(), at)[0] for x in here} == {1.5}, "one who only lives in my town is a step from it"


def test_the_same_news_bears_differently_on_two_people():
    a, w = _somebody("p_bro")
    b = w.persons["p_other"]
    c = _done("c_1", a.id, WOUND, "p_bro")
    for p in (a, b):
        p.ledger.append(c)
    q = next(q for q in world_q.questions_for(w, a) if q.about == "c_1")
    assert world_q.attention_key(w, a)(q)[1] == -5.0 and world_q.attention_key(w, b)(q)[1] == 0.0
