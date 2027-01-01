"""ED-FA-0141: one who empties a post comes to fill it with somebody who will have it.

Falsifiers: a lord dismissed at somebody's plea is not known to be gone; the same person is asked again before anyone else; a post is put on somebody who said no;
emptying a post costs nothing though nobody is known for it; who comes forward has no home and no mind.
"""
from __future__ import annotations

from dataclasses import replace
from types import SimpleNamespace

from ..boot.realm import build_realm
from ..data.days import MET, ORDER, WROTE
from ..decision import choose as CH
from ..loop.deliberate import _settle_approaches
from ..loop.census import _individuate
from ..loop.driver import SeasonDriver
from ..loop.predicates import _req_confer
from ..data.rosters import APPROACH_REFUSED, church_creed
from ..queries import world_q
from ..queries.person_q import declined_post, held_longer, holders_named, stands_for, vacant_named
from ..state.carriers import Act, Candidate, Claim, Scene
from ..decision import assemble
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
    assert stance(w.fixtures) == stance(none), "somebody is known for it, and it still cost"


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
