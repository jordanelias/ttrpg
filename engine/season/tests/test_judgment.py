"""ED-FA-0144, A JUDGMENT ON A DEED: the head of the Church declares before the people that one deed was wrong, and whose it was (lane: the season loop's faction politics)."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..data.verbs import AGAIN_KEY, CLEARED_KIND, CLEARS_KEY, CONDEMNED_KIND, CONDEMNS_KEY, DENIES_KEY, NOT_SO
from ..decision.choose import house_term, occasion_of
from ..epistemic import Seen
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q, world_q as Q
from ..seam.contest import Resolution
from ..state.carriers import Act, Candidate, Claim, Event, Tenure
from .test_in10_record_operands import _formed
from .test_in12_covenant import _move

KING, DUCHESS, DUKE, CONFESSOR = "p_npc_020", "p_npc_050", "p_npc_052", "p_npc_021"


def _heard(w, who, doer, kind, to, n=0, done=True):
    """`who` hears that `doer` did `kind` to `to`, which (`done`) was done just now and is on the log."""
    if done:
        w.acts.append(Act(f"a_{doer}_{kind}_{n}", doer, "requisition", payload={"subject": to}, day=1))
        w.log.append(Event(f"ev_{doer}_{kind}_{n}", kind, [], [f"a_{doer}_{kind}_{n}"], w.tick, day=1))
    w.persons[who].ledger.append(c := Claim(f"c_{who}_{doer}_{kind}_{n}", who, doer, kind, True, w.tick, "told_by", 100, "own", touched=to))
    w.discard_caches()
    return c


def _judgments(w, who):
    return [(q, c) for q in Q.questions_for(w, w.persons[who]) for c in _formed(w, who, q) if c.verb == "utter" and (c.operands or {}).get(CONDEMNS_KEY)]


def _declares(w, cand, n=0):
    return _acts(w, CONFESSOR, cand, n)


def _acts(w, who, cand, n, **how):
    d = SeasonDriver(w)
    if cand.verb in ("tell", "lie"):          # whether they will hear him out is a draw of its own
        d._contest = lambda w, token, a, *_a, **_k: d._fold(w, token, a, Resolution("Success", {}))
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act := Act(f"a_judge{n}" if who == CONFESSOR else f"a_{who}{n}", who, cand.verb, payload=dict(cand.operands), **{"day": 1, "form": "met", **how})], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    d.act_of.update((e.id, act) for e in out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    w.discard_caches()
    return [e.kind for e in out]


def test_the_church_judges_one_deed_and_whose_it_was_and_the_realm_hears():
    """The King levies on a town of the Duchess's. The Confessor, who has heard, may judge that deed; everybody else who has heard it may not. Judged, it is not judged again; people who knew nothing of it hear what he did; he
    himself is told, and his house's people take it as a blow to his place. CONTROL: with no such news there is nothing to judge, and news that he dismissed an officer, or that she left her house, is nothing to judge either."""
    w = build_realm(0)
    town = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == "fac_hafenmark")
    _heard(w, CONFESSOR, KING, "tenure.revoked", DUKE)
    _heard(w, CONFESSOR, DUCHESS, "commitment.ended", "fac_hafenmark")
    assert _judgments(w, CONFESSOR) == [], "control, and nobody is judged for dismissing an officer or for leaving a house"
    for who in (CONFESSOR, DUCHESS):
        _heard(w, who, KING, "requisition.taken", town, done=who == CONFESSOR)
    assert _judgments(w, DUCHESS) == []
    (q, cand), = _judgments(w, CONFESSOR)
    assert cand.subject == KING and cand.operands["said"].predicate == "requisition.taken" and AGAIN_KEY not in cand.operands
    assert occasion_of(w.persons[CONFESSOR], cand, q, w.fixtures)[1] == "deed_to_judge"
    before = {x: person_q.regard(w.persons[x], CONFESSOR, w.fixtures) for x in (KING, DUKE)}
    strangers = [x for x in w.persons if x not in (KING, CONFESSOR, DUCHESS) and not w.persons[x].is_cohort]
    assert CONDEMNED_KIND in _declares(w, cand)
    told = [x for x in strangers if any(c.predicate == "requisition.taken" and c.subject == KING for c in w.persons[x].ledger)]
    assert len(told) > len(strangers) / 2, (len(told), len(strangers))
    assert any(c.predicate == CONDEMNED_KIND and c.touched == KING for c in w.persons[KING].ledger)
    assert person_q.regard(w.persons[KING], CONFESSOR, w.fixtures) < before[KING]
    assert _judgments(w, CONFESSOR) == [], "once for one deed"
    w.tick += 1
    _heard(w, CONFESSOR, KING, "requisition.taken", town, 9, done=False)
    assert _judgments(w, CONFESSOR) == [], "though he hears of it again, from somebody else, a season on"
    _heard(w, CONFESSOR, DUKE, "requisition.taken", town, 10, done=False)
    (_q, lie), = _judgments(w, CONFESSOR)
    _declares(w, lie, 1)
    w.tick += 1
    _heard(w, CONFESSOR, DUKE, "requisition.taken", town, 11, done=False)
    assert _judgments(w, CONFESSOR) == [], "and a lie told him of the Duke is believed and judged, and once only"


def test_the_like_done_again_by_one_who_had_been_told_is_judged_as_that():
    """CONTROLS: two such deeds done before he was told of either; another sort of deed."""
    w = build_realm(0)
    _heard(w, CONFESSOR, KING, "requisition.taken", DUKE, 7)
    _heard(w, CONFESSOR, KING, "requisition.taken", DUCHESS)
    _declares(w, _judgments(w, CONFESSOR)[0][1])
    w.tick += 1
    (left,) = _judgments(w, CONFESSOR)
    assert AGAIN_KEY not in left[1].operands, "done before he was told"
    _declares(w, left[1], 1)
    _heard(w, CONFESSOR, KING, "commitment.ended", DUCHESS, 1)
    assert [c.operands.get(AGAIN_KEY) for _q, c in _judgments(w, CONFESSOR)] == [None]
    _heard(w, CONFESSOR, KING, "requisition.taken", DUCHESS, 2)
    assert [(c.operands["said"].predicate, c.operands.get(AGAIN_KEY)) for _q, c in _judgments(w, CONFESSOR)] == [("requisition.taken", True)], "and it comes before the other"


def test_a_duchess_using_the_church_turns_on_it_when_it_judges_her():
    """ED-FA-0144, favour follows use (`person_q.last_use`): the Confessor's judgment on a deed of the Duchess's is a harm he did her."""
    w = build_realm(0)
    duchess = w.persons[DUCHESS]
    assert person_q.last_use(duchess, CONFESSOR) >= 0
    _heard(w, CONFESSOR, DUCHESS, "requisition.taken", DUKE)
    _declares(w, _judgments(w, CONFESSOR)[0][1])
    assert person_q.last_use(duchess, CONFESSOR) == -1
    duchess.tenures.append(Tenure("t_sworn", DUCHESS, "fac_church_of_solmund", "commit", w.tick))
    next(t for t in duchess.tenures if t.kind == "commit" and t.object == "fac_hafenmark").until = w.tick
    w.tick += 1
    _heard(w, CONFESSOR, DUCHESS, "requisition.taken", DUKE, 1)
    assert [c.subject for _q, c in _judgments(w, CONFESSOR)] == [DUCHESS], "sworn to the Church, she heads another house and is not spared"


def test_a_judgment_on_a_killing_says_whose_hand_it_was():
    """The claim of a killing is about the one killed: those who hear the Confessor learn who did it as well, and nothing says the King is dead."""
    w = build_realm(0)
    dead = "p_npc_088"
    confessor = w.persons[CONFESSOR]
    for c in (Claim("c_dead", CONFESSOR, dead, "person.died", True, w.tick, "firsthand", 100, "own", 0), Claim("c_hand", CONFESSOR, dead, "seen", Seen(stratum="contested_physical", who=KING), w.tick, "firsthand", 100, "own", 0)):
        confessor.ledger.append(c)
    w.discard_caches()
    (_q, cand), = _judgments(w, CONFESSOR)
    assert cand.subject == KING and cand.operands["said"].subject == dead and cand.operands["said"].pairing.who == KING
    _declares(w, cand)
    far = w.persons[DUKE]
    assert (KING, "person.died", dead) in {(by, kind, to) for by, kind, to, _c in person_q.harms_known(far)}
    assert not any(x.subject == KING and x.predicate == "person.died" for x in w.propositions.values())


def test_to_speak_of_somebody_is_no_judgment_on_them():
    """Only a judgment weighs as a blow to the house of whoever it names. CONTROL: the same words as a judgment do."""
    w = build_realm(0)
    duchess = w.persons[DUCHESS]
    word = lambda **more: house_term(duchess, Candidate("utter", DUCHESS, {"subject": DUCHESS, **more}), w.fixtures, {}, None)
    assert word() == 0.0 > word(condemns="x|y|z|0")


def test_churchmen_hold_a_judged_wrong_against_whoever_did_it_until_it_is_put_right():
    """A Cardinal who would not have minded the King's levy on a town of the Duchess's thinks less of him once the Confessor has judged it, less again at a second, and no less once the King has sent that town goods.
    CONTROLS: the same news with no judgment; the Duke, who is no churchman; goods sent to another town."""
    w = build_realm(0)
    fx, (town, other) = w.fixtures, [r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == "fac_hafenmark"][:2]
    cardinal, duke = w.persons["p_npc_034"], w.persons[DUKE]
    blame = lambda p: person_q.regard_parts(p, KING, fx).harmed
    for p in (cardinal, duke):
        _heard(w, p.id, KING, "requisition.taken", town, 50)
    assert blame(cardinal) == 0.0, "control"
    dukes = blame(duke)
    seen = [0.0]
    for n in (0, 1):
        _heard(w, CONFESSOR, KING, "requisition.taken", town, n)
        _declares(w, _judgments(w, CONFESSOR)[0][1], n)
        w.tick += 1
        w.discard_caches()
        seen.append(blame(cardinal))
    assert seen[0] > seen[1] > seen[2] and blame(duke) == dukes
    now = list(cardinal.ledger)
    cardinal.ledger.append(Claim("c_gone", cardinal.id, CONFESSOR, "person.died", True, w.tick, "told_by", 100, "own", 20))
    w.discard_caches()
    assert blame(cardinal) == seen[2], "the one who judged is dead, and it was still judged"
    cardinal.ledger[:] = now
    cardinal.stance.append((KING, 0.0, 0.0, w.tick, 0.0, 99))
    assert blame(cardinal) == 0.0, "forgiven"
    cardinal.stance.pop()
    _heard(w, "p_npc_034", KING, "transfer.made", other, 60)
    assert blame(cardinal) == seen[2]
    _heard(w, "p_npc_034", KING, "transfer.made", town, 61)
    assert blame(cardinal) == 0.0


def test_a_wrong_put_right_is_not_judged_and_the_next_is_not_the_same_wrong_again():
    """CONTROL: the same, nothing put right (`test_the_like_done_again_by_one_who_had_been_told_is_judged_as_that`)."""
    w = build_realm(0)
    _heard(w, CONFESSOR, KING, "requisition.taken", DUCHESS)
    _declares(w, _judgments(w, CONFESSOR)[0][1])
    w.tick += 1
    _heard(w, CONFESSOR, KING, "transfer.made", DUCHESS, 1)
    _heard(w, CONFESSOR, KING, "requisition.taken", DUKE, 2)
    ((_q, cand),) = _judgments(w, CONFESSOR)
    assert AGAIN_KEY not in cand.operands
    w.tick += 1
    _heard(w, CONFESSOR, KING, "transfer.made", DUKE, 3)
    assert _judgments(w, CONFESSOR) == []


def _told_a_lie(w, liar):
    """The Confessor hears from `liar` that the King levied on a town of the Duchess's, which he did not, as sure of it as he was of such a lie in play (43), and judges him for it. The town."""
    town = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == "fac_hafenmark")
    w.persons[CONFESSOR].ledger.append(Claim("c_lie", CONFESSOR, KING, "requisition.taken", True, w.tick, "told_by", 43, "own", 0, chain=(liar,), touched=town))
    w.discard_caches()
    assert CONDEMNED_KIND in _declares(w, _judgments(w, CONFESSOR)[0][1])
    return town


def _answers(w, who, key):
    return [(c, q) for q in Q.questions_for(w, w.persons[who]) for c in _formed(w, who, q) if (c.operands or {}).get(key)]


def _denied(w, who, cand, n, letter=False):
    """`who` says to the Confessor what `cand` says, in the room or by letter, through the fold and the witnessing: the kinds of what came of it."""
    if not letter:
        _move(w, who, Q.place_of(w, CONFESSOR))
    return _acts(w, who, cand, n, **({"form": "wrote", "sent_to": CONFESSOR} if letter else {}))


def test_an_innocent_king_tells_the_confessor_so_is_believed_and_the_lie_falls_on_whoever_told_it():
    """He did no such thing and can say so, once; the Confessor, who thinks better of him than of the one who told the tale, takes the judgment back before the people. Whoever hears that holds no wrong against the King and the lie
    against its teller; a churchman who did not hear it still holds the wrong. CONTROL: the Duke, who saw nothing, has nothing to say."""
    w = build_realm(0)
    fx, liar, heard, deaf = w.fixtures, "p_npc_088", w.persons["p_npc_034"], w.persons["p_npc_038"]
    w.persons[CONFESSOR].stance.append((KING, 1.0, 3.0))
    _told_a_lie(w, liar)
    assert _answers(w, DUKE, DENIES_KEY) == [] == _answers(w, CONFESSOR, CLEARS_KEY)
    told = {(c.verb, c.operands["to"]) for c, _q in _answers(w, KING, DENIES_KEY)}
    assert told == {("tell", CONFESSOR)}
    cand, q = _answers(w, KING, DENIES_KEY)[0]
    assert occasion_of(w.persons[KING], cand, q, fx)[1] == "judged_falsely"
    assert "news.told" in _denied(w, KING, cand, 0)
    assert _answers(w, KING, DENIES_KEY) == [], "said once"
    at, w.tick = w.tick, w.tick + 3
    w.discard_caches()
    assert _answers(w, KING, DENIES_KEY) == []
    w.tick += 1
    w.discard_caches()
    assert _answers(w, KING, DENIES_KEY), "and again when a year has gone"
    w.tick = at
    w.discard_caches()
    back, _q = _answers(w, CONFESSOR, CLEARS_KEY)[0]
    blame = lambda p: person_q.regard_parts(p, KING, fx).harmed
    assert blame(heard) < 0.0 and blame(deaf) < 0.0
    w.tick += 1
    kept, told = list(deaf.ledger), person_q.regard_parts(heard, KING, fx).told
    assert told != 0.0
    assert CLEARED_KIND in _declares(w, back, 1)
    deaf.ledger[:] = kept
    w.discard_caches()
    assert blame(heard) == 0.0 > blame(deaf) and person_q.regard_parts(heard, KING, fx).told == 0.0
    assert person_q.distrusts(heard, liar, fx) and not person_q.distrusts(deaf, liar, fx)
    assert _answers(w, CONFESSOR, CLEARS_KEY) == [] == _judgments(w, CONFESSOR), "once, and not judged again on the same story"


def test_an_innocent_king_whose_word_the_confessor_does_not_trust_is_not_cleared():
    """The same, but the Confessor thinks ill of the King. CONTROL: with the King trusted he takes it back (the test above)."""
    w = build_realm(0)
    w.persons[CONFESSOR].stance.append((KING, -3.0, 3.0))
    _told_a_lie(w, "p_npc_088")
    cand, _q = _answers(w, KING, DENIES_KEY)[0]
    assert "news.told" in _denied(w, KING, cand, 0)
    assert any(c.predicate == NOT_SO for c in w.persons[CONFESSOR].ledger)
    assert _answers(w, CONFESSOR, CLEARS_KEY) == []


def test_a_king_who_did_it_can_only_lie_and_one_who_saw_it_done_by_another_can_say_so():
    w = build_realm(0)
    town = _told_a_lie(w, "p_npc_088")
    w.persons[DUKE].ledger.append(Claim("c_saw", DUKE, "p_npc_088", "requisition.taken", True, w.tick, "firsthand", 100, "own", 0, touched=town))
    w.persons[KING].ledger.append(Claim("c_did", KING, KING, "requisition.taken", True, w.tick, "firsthand", 100, "own", 0, doer=KING, touched=town))
    w.discard_caches()
    assert {c.verb for c, _q in _answers(w, DUKE, DENIES_KEY)} == {"tell"}
    assert {c.verb for c, _q in _answers(w, KING, DENIES_KEY)} == {"lie"}
    from ..loop.witness import forget
    w.tick += 3          # neither he nor the Confessor forgets it while it stands, whatever else they forget; a bystander may
    token = mint_token(w, WriteClass.INTERIOR)
    assert person_q.judgments_kept(w.persons["p_npc_032"]) == frozenset()
    for who in (KING, CONFESSOR):
        for n in range(len(w.persons[who].ledger)):          # much else has happened since
            w.persons[who].ledger.append(Claim(f"c_since_{n}", who, "p_npc_032", "residence.changed", True, w.tick, "told_by", 50, "own", n))
        w.discard_caches()
        forget(w, token, w.persons[who], len(w.persons[who].ledger) // 2, ())
        assert any(c.predicate == CONDEMNS_KEY for c in w.persons[who].ledger), who
    w = build_realm(0)          # his lie, believed, clears him, and the honest man who told of it is called the liar
    w.persons[CONFESSOR].stance.append((KING, 1.0, 3.0))
    town = _told_a_lie(w, "p_npc_088")
    w.persons[KING].ledger.append(Claim("c_did", KING, KING, "requisition.taken", True, w.tick, "firsthand", 100, "own", 0, doer=KING, touched=town))
    w.persons[DUKE].ledger.append(Claim("c_half", DUKE, town, "requisition.taken", True, w.tick, "firsthand", 100, "own", 0, touched=town))
    w.discard_caches()
    assert _answers(w, DUKE, DENIES_KEY) == [], "he saw that the town was levied on, and not by whom"
    (cand, _q), = _answers(w, KING, DENIES_KEY)
    assert "news.told" in _denied(w, KING, cand, 0) and CLEARED_KIND in _declares(w, _answers(w, CONFESSOR, CLEARS_KEY)[0][0], 1)
    assert person_q.distrusts(w.persons["p_npc_034"], "p_npc_088", w.fixtures)


def test_a_denial_goes_by_letter_to_whoever_heads_the_church_now():
    """The King is in another town: his letter reaches the Confessor, who thinks well of him and believes it (a letter weighs less than a word face to face). CONTROL: the same words with no letter are not heard. The Confessor dead and another in his place, the King may write to them."""
    w = build_realm(0)
    w.persons[CONFESSOR].stance.append((KING, 3.0, 3.0))
    _told_a_lie(w, "p_npc_088")
    assert Q.place_of(w, KING) != Q.place_of(w, CONFESSOR)
    (cand, _q), = _answers(w, KING, DENIES_KEY)
    assert "news.told" not in _acts(w, KING, cand, 0)
    assert "news.told" in _denied(w, KING, cand, 1, letter=True)
    assert any(c.predicate == NOT_SO and c.chain == (KING,) for c in w.persons[CONFESSOR].ledger) and _answers(w, CONFESSOR, CLEARS_KEY)
    assert _answers(w, KING, DENIES_KEY) == []
    seat = next(t for t in w.persons[CONFESSOR].tenures if t.kind == "hold" and t.live and Q.heads_church(w, CONFESSOR) and t.object == "off_confessor")
    seat.until = w.tick
    w.add_tenure(Tenure("t_next", "p_npc_034", "off_confessor", "hold", w.tick))
    w.discard_caches()
    assert [c.operands["to"] for c, _q in _answers(w, KING, DENIES_KEY)] == ["p_npc_034"]
