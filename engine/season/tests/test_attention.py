"""WHAT PEOPLE TURN TO FIRST (ED-IN-0654): how near a matter is, times how much hangs on it (`world_q.attention_key`, `matter_bears`, `bears_on`). Small hand-made people, and the opening realm for the map."""
import dataclasses

from ..boot.realm import build_realm
from ..data.requires import SHORTFALL_PREDICATE
from ..data.verbs import DOCKETING_KINDS
from ..epistemic import Seen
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
    down = [at(r)[0] for r in reversed(world_q.ancestry(w, far)[:world_q.ancestry(w, far).index(world_q.REALM_RUNG) + 1])]
    assert at(home)[0] == 3.0 and down == sorted(down, reverse=True) and down[:2] == [2.0, 1.0] and at(far)[0] == 0.5
    lives = next(x for x in w.persons.values() if world_q.home_town(w, x.id) == "set_s_001" and not x.is_cohort and not any(t.kind == "hold" for t in x.tenures))
    at = world_q.near_ground(w, lives)
    up = [at(r)[0] for r in dict.fromkeys(("set_s_001", *world_q.ancestry(w, "set_s_001")))]
    assert up == sorted(up, reverse=True) and up[0] == 3.0 and up[1] == 1.5 and up[-1] == 0.5


def test_a_ruler_s_own_province_is_no_further_than_another_of_theirs_and_an_office_rules_no_ground_it_only_sits_in():
    w = build_realm(1)
    for p in w.persons.values():
        at = world_q.near_ground(w, p)
        charge = {t.places[0] for t in p.tenures if t.kind == "hold" and t.live and t.places}
        for r in charge:
            under = [x for x, g in w.rungs.items() if world_q.parent_of(w, x) == r and g.kind != "person" and x not in charge]
            assert at(r)[0] >= 2.0 and all(at(x)[0] >= 1.0 for x in under), (p.id, r)
    sits = [(p, w.offices[t.object].rung) for p in w.persons.values() for t in p.tenures if t.kind == "hold" and t.live and t.object in w.offices and not t.places and not any(x.places for x in p.tenures if x.kind == "hold")]
    assert sits and not [p.id for p, r in sits if world_q.near_ground(w, p)(r)[1][:1] and world_q.near_ground(w, p)(r)[1][0][0] == "charge"]


def test_whoever_lives_in_one_s_town_is_a_step_from_it_and_where_they_are_just_now_is_not_read():
    """AX-2: somebody walking into town unseen brings no news nearer. CONTROL: the same two people by where they live."""
    w = build_realm(1)
    lives = next(x for x in w.persons.values() if world_q.home_town(w, x.id) == "set_s_001" and not x.is_cohort)
    at, strangers = world_q.near_ground(w, lives), [x.id for x in w.persons.values() if x.id != lives.id and not x.is_cohort and not person_q.bears(lives, x.id)[0]]
    house = {x: next((t.object for t in w.persons[x].tenures if t.kind == "reside" and t.live), None) for x in strangers}
    near = {x: world_q.bears_on(w, lives, x, {}, at)[0] for x in strangers}
    here = {x for x in strangers if house[x] and "set_s_001" in (house[x], *world_q.ancestry(w, house[x]))}
    assert here and {near[x] for x in here} == {1.5} and all(near[x] < 1.5 for x in strangers if x not in here)
    away = next(x for x in strangers if x not in here)
    home = world_q.place_of(w, lives.id)
    for t in w.tenures:
        if t.kind == "contain" and t.subject == away and t.live:
            t.object = home
    assert world_q.place_of(w, away) == home, "the control: they are here now"
    assert world_q.bears_on(w, lives, away, {}, at)[0] == near[away]


def _killing(holder, slayer, dead, lap=0):
    """What a witness of a killing holds: the death filed under the dead and under whoever did it (`claim_subject_rule: both`), and the sighting that says which."""
    stratum = next(iter(sorted(person_q._KIND_STRATA[DEATH])))
    deed = [dataclasses.replace(_claim(f"c_{x}", holder, x, DEATH, True), lap=lap) for x in (slayer, dead)]
    return deed + [dataclasses.replace(_claim("c_saw", holder, dead, "seen", Seen(stratum=stratum, who=slayer)), lap=lap)]


def test_a_killing_is_as_near_as_the_one_killed_and_not_as_the_one_who_did_it():
    """The record of a death is filed under both, with nothing on the record itself to say which. A brother who kills a stranger is no death in the family; a stranger who kills a brother is."""
    for slayer, dead in (("p_bro", "p_stranger"), ("p_stranger", "p_bro")):
        p, w = _somebody("p_bro")
        p.ledger += _killing(p.id, slayer, dead)
        seen = person_q._seen_index(p.ledger)
        of = {c.subject: person_q.hurt_in(c, seen) for c in p.ledger if c.predicate == DEATH}
        assert of == {slayer: None, dead: dead}
        order = _order(w, p)
        assert (order.index("c_p_bro") < order.index("o_x")) == (dead == "p_bro"), (slayer, order)


def test_one_s_own_dead_are_on_one_s_mind_with_whoever_killed_them_and_a_stranger_s_are_not():
    """A death leaves the dead nowhere, and a question about somebody known to be dead is not otherwise asked (H-209)."""
    p, w = _somebody("p_bro")
    p.ledger += _killing(p.id, "p_stranger", "p_bro")
    for x in ("p_bro", "p_other"):
        p.ledger.append(_claim(f"c_gone_{x}", p.id, x, "exists:Person", 0))
    p.ledger.append(_claim("c_other_died", p.id, "p_other", DEATH, True))
    kin = next(t for t in p.tenures if t.object == "p_bro")
    kin.until = 0
    for x in ("p_bro", "p_other"):
        del w.persons[x]
    qs = {q.about: q for q in world_q.questions_for(w, p)}
    assert "c_p_bro" in qs and "c_other_died" not in qs
    assert next(iter(qs)) == "c_p_bro" and "p_stranger" in qs["c_p_bro"].referents


def test_a_friend_s_killer_is_named_however_late_the_news_comes():
    """The death ends the tie in the season it happens; a letter about it may be a season on the road."""
    p, w = _somebody()
    p.tenures.append(Tenure("t_f", p.id, "p_other", "tie", 0, until=3))
    w.tick = 4
    p.ledger += [dataclasses.replace(c, when=4) for c in _killing(p.id, "p_stranger", "p_other")]
    assert world_q.bereaved_by(w, p) == ("p_stranger",)


def test_a_stake_lifts_news_over_other_news_and_never_over_a_grave_loss():
    p, w = _somebody("p_bro")
    p.ledger += [_done("c_0", p.id, WOUND, "p_bro"), _claim("c_1", p.id, "Y", "speech.made", True), _claim("c_2", p.id, "Z", "speech.made", True)]
    qs = [world_q.Question(f"q:claim:{c.id}", "claim_landed", (c.subject,), c.id) for c in p.ledger]
    order = lambda *stakes: [q.about for q in sorted(qs, key=world_q.attention_key(w, p, stakes=stakes))]
    assert order() == ["c_0", "c_1", "c_2"] and order("Z") == ["c_0", "c_2", "c_1"]


def test_a_matter_before_one_s_own_bench_comes_before_a_grave_loss_and_one_before_another_s_does_not(monkeypatch):
    kind = sorted(DOCKETING_KINDS)[0]
    for theirs in (True, False):
        p, w = _somebody("p_bro")
        p.ledger += [_done("c_0", p.id, WOUND, "p_bro"), _claim("c_case", p.id, "p_other", kind, True)]
        monkeypatch.setattr(world_q, "docketed_by", lambda _w, c: ("p_other",) if c.id == "c_case" else ())
        monkeypatch.setattr(world_q, "bench_seats", lambda _w, _p: ("off_bench",))
        monkeypatch.setattr(world_q, "sits_over", lambda _w, _seat, _place, _matter: theirs)
        order = _order(w, p)
        assert (order.index("c_case") < order.index("c_0")) == theirs, (theirs, order)


def test_the_same_news_bears_differently_on_two_people():
    a, w = _somebody("p_bro")
    b = w.persons["p_other"]
    c = _done("c_1", a.id, WOUND, "p_bro")
    for p in (a, b):
        p.ledger.append(c)
    q = next(q for q in world_q.questions_for(w, a) if q.about == "c_1")
    assert world_q.attention_key(w, a)(q)[1] == -5.0 and world_q.attention_key(w, b)(q)[1] == 0.0
