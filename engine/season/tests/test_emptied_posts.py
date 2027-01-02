"""ED-FA-0141: one who empties a post comes to fill it with somebody who will have it.

Falsifiers: a lord dismissed at somebody's plea is not known to be gone; the same person is asked again before anyone else; a post is put on somebody who said no;
emptying a post costs nothing though nobody is known for it; who comes forward has no home and no mind.
"""
from __future__ import annotations

from dataclasses import replace
from types import SimpleNamespace

import pytest

from ..boot.realm import build_realm, seed_promises
from ..data.days import MET, ORDER, WROTE
from ..decision import choose as CH
from ..loop.deliberate import _settle_approaches
from ..loop.census import _individuate
from ..loop.driver import SeasonDriver
from ..loop.predicates import _req_confer
from ..data.rosters import APPROACH_REFUSED, church_creed, HEAD_SEAT, HARM_GRADES, one_bench, REGENT_FOR, SERVES
from ..queries import person_q, world_q
from ..queries.person_q import POST_DECLINED_KINDS, PROMISED_POST, declined_post, held_longer, holders_named, oaths_kept, posts_promised, promise_state, stands_for, vacant_named
from ..state.gate import may_dismiss, may_fill
from ..state.carriers import Act, Candidate, Claim, Scene
from ..decision import assemble
from ..decision.options import opening_set
from .test_v19_decline import _answers
from .test_fa_office_capabilities import _OFFICE, _vacancy_world


def _hears(p, subject, kind, when, **more):
    p.ledger.append(Claim(f"c_{subject}_{kind}_{when}", p.id, subject, kind, True, when, "firsthand", 100, "own", **more))


def test_a_paper_about_a_post_does_not_say_the_post_is_filled():
    p = _vacancy_world().persons["p_king"]
    _hears(p, _OFFICE, "tenure.closed", 1)
    for when, kind in ((1, "plea.granted"), (2, "petition.filed"), (2, "order.given"), (2, "case.opened"), (3, "matter.dismissed")):
        _hears(p, _OFFICE, kind, when, doer="p_low")
        assert vacant_named(p.ledger, _OFFICE), kind
    assert not holders_named(p.ledger, _OFFICE), "whoever asked for a post is named as holding it"
    _hears(p, _OFFICE, "tenure.opened", 4)
    assert not vacant_named(p.ledger, _OFFICE), "control: an appointment fills it"


def _said_no(w, who, when=0):
    king = w.persons["p_king"]
    _hears(king, _OFFICE, APPROACH_REFUSED, when, doer=king.id, touched=who)


def test_whoever_turned_a_post_down_is_not_asked_again_that_year():
    w = _vacancy_world()
    p = w.persons["p_king"]
    _said_no(w, "p_mid")
    assert declined_post(p, _OFFICE) == {"p_mid"} and not declined_post(p, "off_duke")
    q = world_q.questions_for(w, p)[0]

    def asked():
        ranked = CH.make_ranker(w.fixtures.sweep("choice_temperature", 0.0), verbs=frozenset({"confer"}))(p, assemble(p, q, 12))
        return [a.payload["to"] for sc in CH.pack_scenes(p, ranked, 5, w.fixtures, lambda *k: ":".join(map(str, k)), q) for a in sc.acts if a.payload["subject"] == _OFFICE]
    assert asked() and asked() != ["p_mid"]
    p.ledger = [c for c in p.ledger if c.predicate != APPROACH_REFUSED]
    assert asked() == ["p_mid"], "control: the better liked is asked"


def test_a_post_offered_by_letter_may_be_turned_down():
    w = _vacancy_world()
    seat = next(t.object for t in w.persons["p_king"].tenures if t.kind == "hold" and t.live and "confer" in t.granted_acts)
    for stance, said in (([("p_king", -5, 5)], "no"), ([("p_king", 5, 5)], None)):
        w.persons["p_mid"].stance = stance
        a = Act(id=f"offer_{said}", actor="p_king", verb="confer", payload={"subject": _OFFICE, "to": "p_mid"}, via=seat)
        a.form = WROTE
        _settle_approaches(SimpleNamespace(w=w), {"s": Scene("s", "p_king", [a])}, {}, set(), {}, {}, 0, None)
        assert a.payload.get("answered") == said, (stance, a.payload)
        assert (_req_confer(w, a).clause == "declined") == (said == "no")


def test_emptying_a_post_weighs_more_where_nobody_is_known_for_it():
    w = _vacancy_world()
    p = w.persons["p_king"]
    p.ledger = [c for c in p.ledger if c.subject not in (_OFFICE, "p_low")]      # they know its holder and nobody else
    _hears(p, _OFFICE, "held_by", 0)
    p.ledger[-1] = replace(p.ledger[-1], value="p_mid")

    def stance(fx):
        return CH.score_terms(p, Candidate("revoke", _OFFICE, {}), fx, CH.deliberation_memo(p, fx))[1]
    none = w.fixtures.sweep("gap_cost_steps", 0.0)
    assert stance(w.fixtures) < stance(none), "knowing of nobody cost nothing"
    p.pursuits = {"honour": 1.0}      # whose nature leans to such an act
    assert CH.align("revoke", "hierarchical_equal") and CH.score_terms(p, Candidate("revoke", _OFFICE, {}), w.fixtures, CH.deliberation_memo(p, w.fixtures))[0] <= 0.0, "emptied for its own sake"
    _hears(p, f"p_of_{_OFFICE}", "exists:Person", 0)
    step = stance(none) - stance(w.fixtures)
    assert step > 0, "taking a post from somebody cost nothing"
    _hears(p, _OFFICE, "tenure.opened", 0)
    p.ledger[-1] = replace(p.ledger[-1], doer=p.id)      # whom they named themselves this year
    assert stance(none) - stance(w.fixtures) == step + CH._steps(w.fixtures)


def test_whoever_comes_forward_is_a_whole_person():
    w = _vacancy_world()
    at = world_q.place_of(w, "p_mid")
    _individuate(w, f"p_of_{_OFFICE}", at, "p_king")
    new = w.persons[f"p_of_{_OFFICE}"]
    assert world_q.residence_of(w)[new.id] == at and new.pursuits and new.stance
    assert {c.subject: c.value for c in new.ledger if c.predicate == "held_by"} == {
        r: t.subject for r in world_q.ancestry(w, at) if (t := world_q.governing_hold(w, r)) is not None and t.subject in w.persons}
    skills = []
    for n in range(40):
        _individuate(w, f"p_of_{_OFFICE}#{n + 2}", at, "p_king")
        skills.append(w.persons[f"p_of_{_OFFICE}#{n + 2}"].capability)
    assert any(skills) and len({tuple(sorted(s)) for s in skills}) > 3, "everybody who comes forward has the same skills"
    _individuate(w, "p_acting_x#0", at)
    assert not w.persons["p_acting_x#0"].pursuits, "a stand-in keeps the post's work and no more"
    priest = build_realm(0).persons["p_of_off_priest_terr_T11"]      # most of that town keeps the old faith
    assert stands_for(priest, "stands") == (church_creed(),), "the Church's own priest was raised from those who do not hold its creed"
    assert len({c.id for c in priest.ledger}) == len(priest.ledger), "a priest raised before the game began was told the same thing twice"


def test_two_refusals_of_one_day_are_told_apart():
    """Through the fold and WITNESS: two people turn down two posts on the same day, and each is remembered for the one they were offered."""
    w = build_realm(0)
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
    offers = [("off_knight_of_the_peace", "p_npc_050"), ("off_investigator", "p_npc_084")]
    sent = []

    def choose(p, v, s, ask):
        if p.id != king or sent:
            return []
        sent.extend(Act(id=f"offer{n}", actor=king, verb="confer", via="off_king", payload={"subject": seat, "to": who, "answered": said})
                    for n, ((seat, who), said) in enumerate(zip((*offers, ("off_riskbreaker_commander", "p_npc_084")), ("no", "no", "later"))))
        return list(sent)
    SeasonDriver(w).season(choose, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    p = w.persons[king]
    assert len({c.lap for c in p.ledger if c.predicate == "confer.declined"}) == 1, "fixture: one day"
    assert [declined_post(p, seat) for seat, _ in offers] == [{who} for _, who in offers]
    no = [c for c in p.ledger if c.predicate == "confer.declined" and c.doer == king and c.touched]
    assert no and {held_longer(p, frozenset(), no[0].when + 4)(c) for c in no} == {2} and {held_longer(p, frozenset(), no[0].when + 5)(c) for c in no} < {0, 1}, "a full memory forgets a refusal before its year is out, or keeps it after"
    assert any(c.predicate == "confer.put_off" for c in p.ledger) and not declined_post(p, "off_riskbreaker_commander"), "not yet is no refusal"


def test_somebody_sent_for_before_is_asked_before_anybody_new_is_sent_for(monkeypatch):
    w = _vacancy_world()
    p = w.persons["p_king"]
    p.ledger = [c for c in p.ledger if c.subject not in ("p_mid", "p_low")]
    p.stance = []
    fx = w.fixtures.sweep("choice_temperature", 0.0)

    def asked():
        q = world_q.questions_for(w, p)[0]
        full = CH.make_ranker(fx, verbs=frozenset({"confer"}))(p, assemble(p, q, 12))
        full[:] = [c for c in full if c.operands["to"] != p.id]      # taking it themselves is another matter
        return [a.payload["to"] for sc in CH.pack_scenes(p, full, 5, fx, lambda *k: ":".join(map(str, k)), q) for a in sc.acts if a.payload["subject"] == _OFFICE]
    assert asked() == [f"p_of_{_OFFICE}"], "control: nobody is at hand, so somebody is sent for"
    _individuate(w, "p_of_off_other", world_q.place_of(w, p.id), p.id)
    _hears(p, "p_of_off_other", "exists:Person", 0)
    assert asked() == ["p_of_off_other"]
    price = lambda who: world_q.reach_query(w, p, {})("confer", {"subject": _OFFICE, "to": who}, "off_king")[:2]
    assert price(f"p_of_{_OFFICE}") == (ORDER, 0) and price("p_of_off_other") == (MET, 1), "sending for somebody is a letter, and spends no meeting (ED-IN-0600)"
    p.stance = [("p_of_off_other", -3, 3)]
    assert asked() == [f"p_of_{_OFFICE}"], "one they dislike is passed over"
    # somebody in the room is asked first, unless they are of another house and not liked enough to make up for it
    _hears(p, "p_low", "exists:Person", 0)
    monkeypatch.setattr(CH, "present_persons", lambda claims, actor: ("p_low",))
    assert asked() == ["p_low"], "one of their own, in the room, was not asked first"
    monkeypatch.setattr(CH, "house_standing", lambda p, to, fx, memo=None: CH.STRANGER_STANDING)
    assert asked() == [f"p_of_{_OFFICE}"], "somebody of another house, in the room, kept anybody from being sent for"
    p.stance = [*p.stance, ("p_low", 5, 5)]
    assert asked() == ["p_low"], "somebody of another house whom they like well was not asked first"


def test_each_post_somebody_has_counts_against_naming_them_to_another():
    w = build_realm(0)
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
    p, free = w.persons[king], sorted(x for x in w.persons if x.startswith("p_npc_") and not w.seat_holds(x))[0]
    p.stance = []

    def fit(*had):
        kept, p.ledger = p.ledger, [c for c in p.ledger if c.value != free] + [Claim(f"c_{s}", p.id, s, "held_by", free, 1, "told_by", 75, "own") for s in had]
        got = CH.fit_term(p, Candidate("confer", "off_spymaster", {"subject": "off_spymaster", "to": free}), w.fixtures, CH.deliberation_memo(p, w.fixtures))
        p.ledger = kept
        return got
    lords = ("off_lord_terr_T2", "off_lord_terr_T3", "off_lord_terr_T5")
    none, one, two, three = (fit(*lords[:n]) for n in range(4))
    assert none > one and round(one - two, 6) == 2 * round(CH._steps(w.fixtures), 6) and round(two - three, 6) == 3 * round(CH._steps(w.fixtures), 6), (none, one, two, three)
    assert fit("off_duke_varfell") > one, "a seat held by right counted"


def test_nobody_is_named_to_a_second_seat_on_one_bench():
    w = build_realm(0)
    d = SeasonDriver(w)
    seats = {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices}
    head, sits = seats["off_confessor"], seats["off_cardinal_prudence"]
    assert one_bench("off_cardinal_prudence", "off_cardinal_justice") and not one_bench("off_lord_terr_T2", "off_lord_terr_T3")
    assert not [(a, b, x) for a, x in seats.items() for b, y in seats.items() if x == y and one_bench(a, b)], "somebody starts twice on one bench"
    for t in [t for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_cardinal_justice"]:
        t.until = w.tick
    other = next(x for x in sorted(w.persons) if x.startswith("p_npc_") and not w.seat_holds(x) and world_q.may_hold(w, x, w.offices["off_cardinal_justice"]))
    for to, ok in ((sits, False), (other, True)):
        answer = _req_confer(w, Act(f"a_{to}", head, "confer", payload={"subject": "off_cardinal_justice", "to": to}, via="off_confessor"))
        assert answer.ok is ok, (to, answer)


def test_a_petition_that_names_a_believed_wrong_is_not_dearer_for_being_about_somebody_they_named():
    """And nobody is dismissed by one who has not heard who they are."""
    w = _vacancy_world()
    p = w.persons["p_king"]
    p.ledger = [c for c in p.ledger if c.subject not in (_OFFICE, "p_low")]
    p.ledger.append(Claim("c_sits", p.id, _OFFICE, "held_by", "p_mid", 0, "told_by", 75, "own"))
    _hears(p, f"p_of_{_OFFICE}", "exists:Person", 0)
    none = w.fixtures.sweep("gap_cost_steps", 0.0)

    def cost(**more):
        def at(fx):
            return CH.score_terms(p, Candidate("revoke", _OFFICE, more), fx, CH.deliberation_memo(p, fx))[1]
        return at(none) - at(w.fixtures)
    assert cost(plea="rec:x") == cost() > 0
    _hears(p, "p_mid", "record.forged", 0)
    assert cost(plea="rec:x") == 0 < cost(), "a wrong they believe did not answer the cost of a petition"


def test_nobody_is_dismissed_by_one_who_has_not_heard_who_they_are():
    w = build_realm(0)
    duke = w.persons[next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_duke_valorsmark")]
    post = "off_lord_terr_T2"

    def offered():
        question = world_q.questions_for(w, duke)[0]
        return {c.subject for c in opening_set(duke, assemble(duke, question, 12), question, w.fixtures) if c.verb == "revoke"}
    assert post in offered()
    duke.ledger = [c for c in duke.ledger if c.subject != post]
    assert post not in offered()


def test_a_houses_posts_are_filled_and_emptied_by_that_house_while_somebody_heads_it():
    """ED-SC-0107: dukes keep their own officers. FALSIFIERS: the King names or dismisses a duke's officer or a cardinal, or cannot name one of the order that serves the Crown, or of a house with no head left."""
    w = build_realm(0)
    sits = {t.object: t for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices}
    seated = [(t.subject, o) for o, t in sits.items()]
    faction = lambda o: w.offices[o].faction
    headed = {h for h, s in HEAD_SEAT.items() if s in sits}
    outside = lambda rule: {(via, o) for who, via in seated for o in w.offices if faction(o) in headed and faction(via) != faction(o) and rule(w, who, via, w.offices[o])}
    filled = outside(may_fill)
    assert filled and {(faction(via), faction(o)) for via, o in filled} == set((b, a) for a, b in SERVES.items()), filled
    assert not outside(may_dismiss)
    given = [o for o, off in w.offices.items() if faction(o) in headed and off.conferral == "appointed" and o not in (*HEAD_SEAT.values(), *REGENT_FOR)]
    beyond = [o for o in given if not may_fill(w, sits[HEAD_SEAT[faction(o)]].subject, HEAD_SEAT[faction(o)], w.offices[o])]
    assert len(given) > 20 and not beyond, ("a house's own head cannot fill its post", beyond)
    king, duchess = sits["off_king"].subject, sits["off_duchess_hafenmark"]
    post = w.offices["off_military_commander_hm"]
    assert may_fill(w, duchess.subject, duchess.object, post) and not may_fill(w, king, "off_king", post)
    duchess.until = w.tick
    assert may_fill(w, king, "off_king", post), "nobody heads the house, and its post stays empty"


def test_a_dismissal_weighs_the_enemy_it_makes_and_the_officer_it_loses():
    """FALSIFIERS: an able officer is as cheap to dismiss as one good for nothing; a slight dislike outweighs the enemy made; the lord weighs whoever named the holder in place of the holder."""
    w = build_realm(0)
    duke = w.persons[next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_duke_valorsmark")]
    post, fx = "off_lord_terr_T2", w.fixtures
    holder = person_q.thought_to_hold(duke, post)
    other = next(x for x in sorted(w.persons) if x.startswith("p_npc_") and x < holder and x != duke.id)
    for who in (other, holder):      # news of the appointment: who made it, and who was named
        _hears(duke, who, "tenure.opened", 1)
    _hears(duke, post, "tenure.opened", 1)
    duke.ledger.append(Claim("c_now", duke.id, post, "held_by", holder, 1, "firsthand", 100, "own"))
    assert person_q.holders_named(duke.ledger, post)[0] == other, "fixture"
    act = Candidate("revoke", post, {})
    assert CH.stance_referent(duke, act, fx) == holder

    def worth(liked):
        duke.stance = [row for row in duke.stance if row[0] != holder] + [(holder, liked, 1)]
        return CH.score_terms(duke, act, fx, CH.deliberation_memo(duke, fx))[1]
    free = fx.sweep("gap_cost_steps", 0.0)
    cost = CH.score_terms(duke, act, free, CH.deliberation_memo(duke, free))[1] - CH.score_terms(duke, act, fx, CH.deliberation_memo(duke, fx))[1]
    able = CH.able_at(duke, holder, post)
    assert able > 0 and cost >= CH._steps(fx) * HARM_GRADES["tenure.revoked"] + able - 1e-9, (cost, able)
    assert worth(-1) < 0, "a slight dislike is enough to make an enemy and lose an officer"


def test_whoever_comes_forward_is_good_at_a_part_of_the_post_and_whoever_sent_for_them_knows_about_how_good():
    """ED-FA-0158's page: one or two of the skills the post asks for, mostly 1 to 3; the sender's own claim of each, now and then one off, and of a secret one nothing. CONTROL: at `None` they are drawn a life whatever the post."""
    from engine.substrate.descriptors import capability

    from ..data.rosters import post_skills
    from ..queries.person_q import believed_capability
    w = build_realm(0)
    king, at = w.persons["p_npc_020"], "set_s_001"
    for seat in ("off_lord_terr_T1", "off_spymaster", "off_royal_marshal"):
        main, also = post_skills(seat)
        got, off = [], 0
        for n in range(60):
            pid = f"p_of_{seat}#{n + 20}"
            _individuate(w, pid, at, king.id)
            skills = w.persons[pid].capability
            got.append(skills)
            assert 1 <= len(skills) <= 2 and set(skills) <= {main, *also}, (seat, skills)
            for skill, rank in skills.items():
                said = believed_capability(king, pid, skill)
                assert (said is None) == capability(skill).secret and (said is None or said >= 1 and abs(said - rank) <= 1)
                off += said is not None and said != rank
        ranks = [r for s in got for r in s.values()]
        assert sum(main in s for s in got) > 20 and {len(s) for s in got} == {1, 2} and set(ranks) == {1, 2, 3, 4} and 0 < ranks.count(4) < len(ranks) / 4
        assert 0 < off < len(ranks) * 2 / 3
    w.fixtures = w.fixtures.sweep("newcomer_skill", None)
    lives = []
    for n in range(40):
        _individuate(w, f"p_of_off_royal_marshal#{n + 200}", at, king.id)
        lives.append(w.persons[f"p_of_off_royal_marshal#{n + 200}"].capability)
    assert any(set(s) - {"command", "management"} for s in lives)


POST, CONFESSOR = "off_priest_terr_T1", "p_npc_021"


@pytest.mark.parametrize("then, state", [("nothing", "waits"), ("named", "kept"), ("another", "broken"), ("a_year", "broken"), ("a_year_without_the_see", "waits"), ("turned_down", "declined"), ("left_by_another", "waits")])
def test_a_post_promised_is_kept_or_broken_as_the_one_promised_hears_it(then, state):
    """ED-FA-0188. The Confessor has promised the capital's priesthood to somebody of its parish. Naming them keeps it; naming another breaks it, and so does leaving it empty a year, once he could have filled it. Broken, it is held against him, and is forgiven by the
    ordinary act, whole; the promise itself is never forgotten. To turn the post down ends it, and a post that somebody else held and has left is empty a year from then."""
    w = build_realm(0)
    d = SeasonDriver(w)
    owed, other = [x for x in sorted(w.persons) if not w.persons[x].is_cohort and not w.seat_holds(x) and world_q.may_hold(w, x, w.offices[POST])][:2]
    seed_promises(w, [(CONFESSOR, owed, POST)])
    w.discard_caches()
    p = w.persons[owed]
    (promise,) = posts_promised(p)      # Linder's own, which ships, is another's
    before, liked = promise_state(p, *promise), world_q.regard(p, CONFESSOR, w.fixtures)
    assert before[0] == "waits" and (CONFESSOR, f"{PROMISED_POST}:{POST}") in oaths_kept(p)
    if then in ("named", "another"):
        act = Act("a_name", CONFESSOR, "confer", payload={"subject": POST, "to": owed if then == "named" else other}, via="off_confessor", day=1)
        assert "tenure.opened" in [e.kind for e in _answers(w, d, act)]
        p.ledger.extend(replace(c, id=f"{c.id}_told", holder=owed) for c in w.persons[CONFESSOR].ledger if c.predicate == "tenure.opened" and c.when == w.tick and c.subject in (POST, CONFESSOR, other, owed) and c not in p.ledger)
    elif then == "turned_down":
        p.ledger.append(Claim("c_no", owed, POST, sorted(POST_DECLINED_KINDS)[0], True, 1, "firsthand", 100, "own", touched=owed))
        w.tick += 5
    elif then == "left_by_another":
        w.tick += 5
        p.ledger += [Claim(f"c_{n}", owed, POST, kind, True, when, "told_by", 100, "own") for n, (kind, when) in enumerate((("tenure.opened", 1), ("tenure.closed", 3)))]
        p.ledger.append(Claim("c_who", owed, other, "tenure.opened", True, 1, "told_by", 100, "own"))
    elif then.startswith("a_year"):
        w.tick += 4
        p.ledger.append(Claim("c_now", owed, owed, "present_at", 1, w.tick, "firsthand", 100, "own"))
        if then.endswith("see"):
            p.ledger.append(Claim("c_left", owed, "off_confessor", "tenure.closed", True, w.tick, "told_by", 100, "own"))
    w.discard_caches()
    assert promise_state(p, *promise)[0] == state
    assert (world_q.regard(p, CONFESSOR, w.fixtures) < liked) == (state == "broken")
    if state == "broken":
        assert [e.kind for e in _answers(w, d, Act("a_let_go", owed, "forgive", payload={"subject": CONFESSOR}, day=2))] != ["forgive.refused"]
        w.discard_caches()
        assert world_q.regard(p, CONFESSOR, w.fixtures) == liked


def test_a_promise_weighs_on_whoever_gave_it_until_it_is_kept():
    """ED-FA-0188. To name the one promised is worth more than it was, and to name another less, by what that one is worth to them and no less than a friend. CONTROL: another post of his weighs as before."""
    w = build_realm(0)
    he = w.persons[CONFESSOR]
    owed, other = [x for x in sorted(w.persons) if not w.persons[x].is_cohort and not w.seat_holds(x) and world_q.may_hold(w, x, w.offices[POST])][:2]
    worth = lambda who, post: CH.fit_term(he, Candidate("confer", post, {"to": who}), w.fixtures, {})
    was = {(x, s): worth(x, s) for x in (owed, other) for s in (POST, "off_priest_terr_T2")}
    seed_promises(w, [(CONFESSOR, owed, POST)])
    w.discard_caches()
    assert worth(owed, POST) > was[owed, POST] and worth(other, POST) < was[other, POST]
    assert all(worth(x, "off_priest_terr_T2") == was[x, "off_priest_terr_T2"] for x in (owed, other))
