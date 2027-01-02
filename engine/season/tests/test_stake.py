"""ED-IN-0656: what brings a grave act to mind (`queries/stake_q.py`, `decision/choose.py::thought_of`).

Falsifiers: somebody plots, forges or dismisses out of dislike alone; a lost post brings a killing to mind; a principle costs nothing, or can never be broken; anybody at all may begin a plot against a ruler; two people in one plight weigh it
alike whoever they are.
"""
from __future__ import annotations

from ..boot.realm import build_realm
from ..decision import choose as CH
from ..data import goals
from ..data.rosters import HARM_GRADES
from ..data.verbs import VERB_TABLE
from ..queries import stake_q as S
from ..queries import want_q as W
from ..queries.person_q import orders_refused
from ..queries import world_q
from ..state.carriers import Act, Candidate, Claim, View
from ..state.ids import draw_factory
from ._gov_fixtures import see

KING, DUCHESS, DUKE = "p_npc_020", "p_npc_050", "p_npc_052"


def _wronged(p, by, kind, whom, when=0):
    p.ledger.append(Claim(f"c_{by}_{kind}_{whom}_{len(p.ledger)}", p.id, by, kind, True, when, "firsthand", 100, "own", doer=by, touched=whom))


def _refused_order(lord, who, n, order=None):
    lord.ledger.append(Claim(f"c_order_{n}", lord.id, f"rec:order{n}", "content:dispensation", (*((("order", order),) if order else ()), ("terms", "set_s_014"), ("to", (who,)), ("by", lord.id)), 0, "firsthand", 100, "own", doer=lord.id))
    lord.ledger.append(Claim(f"c_no_{n}", lord.id, f"rec:order{n}", "compliance.withheld", True, 0, "firsthand", 100, "own", doer=who))


def _plain(w, pid):
    """Somebody of the cast with no nature to speak of, no principle and no memory."""
    p = w.persons[pid]
    p.ledger, p.stance, p.pursuits, p.manner_offset, p.lines = [], [], {}, {}, frozenset()
    return p


def _free(w, n=0):
    return [x for x in sorted(w.persons) if x.startswith("p_npc_") and not w.seat_holds(x) and not any(t.kind == "kin" for t in w.persons[x].tenures)][n]


def _mind(p, verb, victim, fx):
    return S.comes_to_mind(p, verb, victim, fx, S.stake(p, victim, fx))


def test_a_lost_post_may_bring_a_plot_to_mind_and_never_a_killing():
    w = build_realm(0)
    p, foe = _plain(w, _free(w)), _free(w, 1)
    p.pursuits = {"family": 1.0}
    p.stance = [(foe, -5, 5)]
    assert not any(_mind(p, v, foe, w.fixtures) for v in ("conspire", "forge", "fight")), "dislike alone brought a grave act to mind"
    turn = S.nature(p, w.fixtures)["wrong"]
    _wronged(p, foe, "tenure.revoked", p.id)
    held = S.stake(p, foe, w.fixtures)
    assert (held.kind, round(held.worth, 6)) == ("wrong", round(10.0 * turn, 6))
    assert _mind(p, "conspire", foe, w.fixtures) is (turn >= 1.0) and not _mind(p, "fight", foe, w.fixtures)
    _wronged(p, foe, "person.captured", p.id)
    assert _mind(p, "fight", foe, w.fixtures), "the wrongs one person did were not added up"


def test_a_principle_asks_for_more_at_stake_and_can_still_be_broken():
    w = build_realm(0)
    p, foe = _plain(w, _free(w)), _free(w, 1)
    _wronged(p, foe, "tenure.revoked", p.id)
    assert _mind(p, "conspire", foe, w.fixtures)
    p.lines = frozenset({"conspire"})
    assert not _mind(p, "conspire", foe, w.fixtures), "the principle weighed nothing"
    _wronged(p, foe, "person.captured", p.id)
    assert _mind(p, "conspire", foe, w.fixtures), "no wrong however great can break it"


def test_who_somebody_is_turns_what_they_have_at_stake():
    w = build_realm(0)
    p, foe = _plain(w, _free(w)), _free(w, 1)
    _wronged(p, foe, "tenure.revoked", p.id)
    got = []
    for axis in (-1.0, 0.0, 1.0):
        p.manner_offset = {"rigid_flexible": axis}
        got.append(S.stake(p, foe, w.fixtures).worth)
    assert got == [15.0, 10.0, 5.0], "one who bends holds a wrong as hard as one who does not"


def test_only_somebody_of_standing_with_something_to_gain_begins_a_plot_against_a_ruler():
    w = build_realm(0)
    duke, fx = w.persons[DUKE], w.fixtures
    held = S.stake(duke, KING, fx)
    assert held.kind == "aim" and S.may_head(duke, KING, held) and S.comes_to_mind(duke, "conspire", KING, fx, held), held
    p = _plain(w, _free(w))
    p.ledger.append(Claim("c_king", p.id, "off_king", "held_by", KING, 0, "told_by", 100, "own"))
    _wronged(p, KING, "tenure.revoked", p.id)
    held = S.stake(p, KING, fx)
    assert S.comes_to_mind(p, "conspire", KING, fx, held) and not S.may_head(p, KING, held), "somebody of no standing may begin one"
    begin = Candidate("conspire", KING, {"to": DUKE})
    assert not CH.thought_of(p, begin, fx) and CH.thought_of(p, begin, fx, None, {CH._ANSWERING: True}), "one so wronged would not join a plot begun by another"


def test_an_officer_is_dismissed_for_cause_and_not_for_dislike():
    w = build_realm(0)
    duchess, fx, post = w.persons[DUCHESS], w.fixtures, "off_military_commander_hm"
    holder = CH.thought_to_hold(duchess, post)
    duchess.stance = [*(r for r in duchess.stance if r[0] != holder), (holder, -5, 5)]
    duchess.ledger = [c for c in duchess.ledger if holder not in (c.doer, c.subject) or c.subject == post]
    assert not CH.thought_of(duchess, Candidate("revoke", post, {}), fx), "dismissed for being disliked"
    duchess.ledger.append(Claim("c_other", duchess.id, holder, "dispensation.ignored", True, 0, "firsthand", 100, "own", doer=holder))
    assert not CH.thought_of(duchess, Candidate("revoke", post, {}), fx), "dismissed for an order of their own badly drawn"
    for n in range(3):
        _refused_order(duchess, holder, n)
    assert CH.thought_of(duchess, Candidate("revoke", post, {}), fx), "orders refused time after time were no ground"


def test_a_lie_about_an_equal_is_an_everyday_thing_and_one_about_a_king_is_not():
    w = build_realm(0)
    crowned = [c for c in w.persons[_free(w)].ledger if c.subject in ("off_king", KING)]
    p, peer = _plain(w, _free(w)), _free(w, 1)
    p.ledger = crowned      # how the world has told them who is king
    assert S.gravity(p, "lie", peer) <= S.EVERYDAY < S.gravity(p, "lie", KING)
    assert _mind(p, "lie", peer, w.fixtures) and not _mind(p, "lie", KING, w.fixtures)


def test_what_is_at_stake_pulls_and_a_lie_for_its_own_sake_gains_nothing():
    w = build_realm(0)
    p, peer, to = _plain(w, _free(w)), _free(w, 1), _free(w, 2)
    fx = w.fixtures

    def drawn(**ops):
        c = Candidate("lie", "p_npc_001", {"to": to, CH.LIE_AGAINST_KEY: peer, **ops})
        return CH.score_total(CH.score_terms(p, c, fx, CH.deliberation_memo(p, fx)))
    assert drawn(gain="harms") == drawn(), "to lie was worth something in itself"
    assert drawn(gain="hides") > drawn(), "to keep one's own deed hidden pulled nothing"
    angry = []
    for axis in (-1.0, 1.0):
        p.manner_offset = {"rigid_flexible": axis}
        before = drawn()
        _wronged(p, peer, "tenure.revoked", p.id)
        angry.append(drawn() - before)
        p.ledger.pop()
    assert angry[0] > angry[1] > 0, "a wrong pulled as hard on one who bends as on one who does not"


def test_a_gift_is_weighed_by_whom_it_goes_to():
    w = build_realm(0)
    duke, fx = w.persons[DUKE], w.fixtures
    friend, foe = _free(w), _free(w, 1)
    duke.stance = [(friend, 5, 5), (foe, -5, 5)]
    worth = lambda what, to: CH.score_total(CH.score_terms(duke, Candidate("give", what, {"to": to}), fx, CH.deliberation_memo(duke, fx)))
    assert worth("rec:x", friend) > worth("rec:x", foe), "what the giver feels for whoever it goes to was not weighed"


def test_a_plot_is_opened_to_a_friend_or_to_somebody_wronged_by_the_same_hand_and_to_no_stranger():
    w = build_realm(0)
    duke, fx = w.persons[DUKE], w.fixtures
    friend, stranger, wronged = _free(w), _free(w, 1), _free(w, 2)
    duke.stance = [(friend, 2, 1)]
    duke.ledger = [c for c in duke.ledger if stranger not in (c.doer, c.subject, c.touched) and wronged not in (c.doer, c.subject, c.touched)]
    _wronged(duke, KING, "tenure.revoked", wronged)
    asks = lambda to: CH.thought_of(duke, Candidate("conspire", KING, {"to": to}), fx)
    assert asks(friend) and asks(wronged) and not asks(stranger) and not asks(KING)



def test_the_reasons_of_a_choice_add_up_to_it():
    w = build_realm(0)
    fx, seen = w.fixtures, set()
    for pid, verb, subject, ops in ((DUKE, "conspire", KING, {"to": DUCHESS}), (DUCHESS, "revoke", "off_military_commander_hm", {}), (DUCHESS, "tell", DUKE, {"to": KING})):
        p, c = w.persons[pid], Candidate(verb, subject, ops)
        memo = CH.deliberation_memo(p, fx)
        terms = CH.score_terms(p, c, fx, memo)
        reasons = CH.why(p, c, terms, None, fx, memo)
        assert abs(sum(r.pull for r in reasons) - CH.score_total(terms)) < 1e-6, (verb, reasons)
        seen |= {r.source for r in reasons}
        assert all(goals.want(r.of, fx).holder == pid for r in reasons if r.source == "want"), "a want that is not said to be theirs"
        # what is left for the plain liking is what is felt for them less what they did and are, and nothing that the other reasons missed
        who = CH.stance_referent(p, c, fx, memo)
        plain = memo[who] - sum(S.turned_parts(p, who, fx, S.nature(p, fx)))
        liked = [r.pull for r in reasons if r.source == "liking" and r.of == who]
        assert len(liked) <= 1 and (not liked or abs(plain) < 1e-9 or liked[0] * plain * VERB_TABLE[verb].regard_sign > 0), (verb, liked, plain)
    assert {"want", "value", "duty"} <= seen, seen


def test_the_honest_way_is_tried_first():
    w = build_realm(0)
    p, foe, fx = _plain(w, _free(w)), _free(w, 1), w.fixtures
    _wronged(p, foe, "tenure.revoked", p.id)
    p.stance = [(_free(w, 2), 2, 1)]      # somebody to open it to
    plot = Candidate("conspire", foe, {"to": _free(w, 2)})
    assert _mind(p, "conspire", foe, fx) and not CH.thought_of(p, plot, fx), "a plot before anybody was asked to put it right"
    p.ledger.append(Claim("c_paper", p.id, "rec:mine", "content:petition", (("terms", foe), ("to", (KING,))), 1, "firsthand", 100, "own"))
    assert not CH.thought_of(p, plot, fx), "asked, and not yet answered"
    p.ledger.append(Claim("c_no", p.id, "rec:mine", "plea", "refused", 2, "told_by", 100, "own"))
    assert CH.thought_of(p, plot, fx), "refused, and still no plot came to mind"


def test_a_forgery_waits_until_everybody_who_could_grant_the_thing_has_refused():
    w = build_realm(1)
    p, holder, fx = w.persons["p_npc_037"], "p_npc_071", w.fixtures      # Annalie Reichard, whose treasury Torvi Heljason has
    p.ledger = [c for c in p.ledger if c.predicate not in HARM_GRADES and c.predicate != S.ASKED_IN_VAIN]      # the wrong put by, so the post she wants is all there is
    forge = Candidate("forge", "rec:x", {"to": holder})
    want = next(way.want for way in W.live(p, fx) if way.want.thing == "off_lord_treasurer")
    lords = W.givers(p, want)
    assert lords and not CH.thought_of(p, forge, fx), "forged before anybody was asked"
    for n, lord in enumerate(lords):
        assert not CH.thought_of(p, forge, fx), f"forged with {lord} still to be asked"
        p.ledger += [Claim(f"c_p{n}", p.id, f"rec:{n}", "content:petition", (("terms", want.thing), ("to", (lord,))), 1, "firsthand", 100, "own"), Claim(f"c_n{n}", p.id, f"rec:{n}", "plea", "refused", 2, "told_by", 100, "own")]
    assert CH.thought_of(p, forge, fx)


def test_a_lord_has_somebody_taken_for_a_crime_and_not_for_an_order_left_undone():
    w = build_realm(0)
    king, who, fx = w.persons[KING], "p_npc_083", w.fixtures
    king.ledger = [c for c in king.ledger if who not in (c.doer, c.subject, c.touched) or c.predicate == "held_by"]
    king.stance = [*(r for r in king.stance if r[0] != who), (who, -3, 1)]
    take = Candidate("warrant", who, {"to": "p_npc_070"})
    assert not CH.thought_of(king, take, fx), "jailed for being disliked"
    did = lambda kind, n, doer=who: Claim(f"c_did_{n}", king.id, doer, kind, True, 0, "firsthand", 100, "own", doer=doer, touched="rec:x")
    king.ledger.append(did("compliance.withheld", 0))
    assert not CH.thought_of(king, take, fx), "jailed for somebody else's order left undone"
    for n in (1, 2):
        _refused_order(king, who, n)
        assert orders_refused(king, who) == n and CH.thought_of(king, take, fx) is (n == 2), "a cell at the first refusal, or none at the second"
    king.ledger = [c for c in king.ledger if not c.subject.startswith("rec:order")]
    rival = Candidate("warrant", DUCHESS, {"to": "p_npc_070"})      # who wants his crown, and has done nothing
    king.ledger = [c for c in king.ledger if DUCHESS not in (c.doer, c.subject) or c.predicate == "held_by"]
    assert S.stake(king, DUCHESS, fx).worth >= 10 and not CH.thought_of(king, rival, fx), "jailed for what she wants"
    king.ledger.append(did("plot.laid", 3, DUCHESS))
    assert CH.thought_of(king, rival, fx), "a king with his crown at stake finds no crime in a plot"
    king.ledger.append(did("record.forged", 4))
    assert CH.thought_of(king, take, fx), "a forger is not taken"


def test_a_dukes_own_officer_is_told_of_his_plot_and_may_join_it_for_his_houses_sake():
    w = build_realm(0)
    duke, fx, jarl, hers = w.persons[DUKE], w.fixtures, "p_npc_082", "p_npc_072"      # his military jarl, and the Duchess's commander
    duke.stance = []
    assert S.trusts_with(duke, jarl, KING, fx) and not S.trusts_with(duke, hers, KING, fx)
    duke.stance = [(jarl, -2, 1)]
    assert not S.trusts_with(duke, jarl, KING, fx), "told to one he dislikes"
    held = S.Stake(5.0, "house", None)
    w.persons[jarl].lines = frozenset()
    assert S.comes_to_mind(w.persons[jarl], "conspire", KING, fx, held, joining=True) and not S.comes_to_mind(w.persons[jarl], "conspire", KING, fx, held)


def test_a_duke_opens_his_plot_to_his_captain_and_the_captain_says_yes_to_him_and_to_nobody_elses():
    w = build_realm(1)
    fx, captain = w.fixtures, "p_npc_082"
    duke, man = w.persons[DUKE], w.persons[captain]
    duke.stance = [(KING, -4, 5), (captain, 3, 5)]
    man.stance = [(DUKE, 4, 5), (KING, -2, 5), (DUCHESS, 4, 5)]
    see(w, DUKE, captain, w.tick)
    w.discard_caches()
    view = View(DUKE, [], w.fixtures.get("view_k"), next(q for q in world_q.questions_for(w, duke) if q.source == "need"), (), None)
    ranked = CH.make_ranker(fx, frozenset({"conspire"}), draw_factory(1, lambda: 0))(duke, view)
    assert [(c.verb, c.subject, c.operands["to"]) for c in ranked] == [("conspire", KING, captain)], "what he is himself offered"
    answer = lambda who: CH.answer_request(man, View(captain, [], 1, None), Act("a", who, "conspire", payload={"subject": KING, "to": captain}), fx, draw_factory(1, lambda: 0))
    assert answer(DUKE) == CH.YES and answer(DUCHESS) == CH.NO


def test_a_king_does_not_plot_against_a_duke_for_wanting_his_crown():
    w = build_realm(0)
    king, duke, fx = w.persons[KING], w.persons[DUKE], w.fixtures
    friend = _free(w)
    for p in (king, duke):
        p.stance = [(friend, 3, 5)]
        p.ledger = [c for c in p.ledger if c.predicate not in HARM_GRADES]
        p.lines = frozenset()
    assert S.stake(king, DUKE, fx).kind == "aim" and not CH.thought_of(king, Candidate("conspire", DUKE, {"to": friend}), fx), "he holds nothing of the King's"
    assert CH.thought_of(duke, Candidate("conspire", KING, {"to": friend}), fx), "and the King holds what he wants"


def test_an_officer_who_will_not_bring_men_may_be_taken_at_once_and_nobody_elses_officer():
    w = build_realm(0)
    king, fx = w.persons[KING], w.fixtures
    own, other = "p_npc_083", "p_npc_082"      # his governor at Ehrenfeld, and the Duke's captain
    for who in (own, other):
        king.ledger = [c for c in king.ledger if who not in (c.doer, c.subject, c.touched) or c.predicate in ("held_by", "tenure.opened")]
        assert orders_refused(king, who) == 0
        _refused_order(king, who, who, "muster")
    assert (orders_refused(king, own), orders_refused(king, other)) == (2, 0)
    take = lambda who: CH.thought_of(king, Candidate("warrant", who, {"to": "p_npc_070"}), fx)
    for n in range(3):
        _refused_order(king, other, n, "muster")
    assert take(own) and not take(other), "one of another house, who was only asked, is jailed for saying no"
