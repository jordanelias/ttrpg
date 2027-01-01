"""v19 PARLIAMENT (`ED-IN-0612`): who votes, for which towns, how each decides, and what a carried count does.

GAME-STATE, lane `faction_politics`. The realm is `build_realm(0)`; no chooser runs, so every day passes with nothing on it but what the calendar brings (`_season`)."""
from __future__ import annotations

from collections import Counter
from dataclasses import replace

import pytest

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..loop import resolve as R
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as Q
from ..state import gate
from ..state.carriers import Act, Tenure, View
from ..decision import assemble, opening_set
from ..decision.choose import occasion_of
from .test_cp_t02_06_continuations import _kill
from .test_motion import _failed_once, _fold, _saw, _wronged

KING, DUCHESS, DUKE = "p_npc_020", "p_npc_050", "p_npc_052"
REICHARD, HOLDAR, HELJASON = "p_npc_037", "p_npc_073", "p_npc_071"
MARSHAL, MARSHAL_SEAT, TREASURY = "p_npc_036", "off_royal_marshal", "off_lord_treasurer"
CAPITAL, HOLDARS_TOWN = "set_s_001", "set_s_026"


def _end(w, who, obj):
    for t in w.persons[who].tenures:
        if t.object == obj and t.live:
            t.until = w.tick
    w.discard_caches()


def _held(w, *who):
    for x in who:
        w.add_tenure(Tenure(f"t_held_{x}", x, "off_king", "detain", since=w.tick))
    w.discard_caches()


def _likes(w, who, whom, much):
    w.persons[who].stance = [r for r in w.persons[who].stance or [] if r[0] != whom] + [(whom, much, 1)]


def _to_the_sitting(w, d, did):
    for _ in range(6):
        d.season(lambda me, v, s, b: [], None)
        if "votes" in w.dates[did] or any(e.kind == "motion.lapsed" for e in w.log):
            return
    raise AssertionError("the sitting day never came")


def _moves(w, mover, on):
    d, out = _fold(w, Act("m1", mover, "motion", payload={"subject": on}, day=1, form="wrote", sent_to=on if on in w.persons else None))
    assert [e.kind for e in out] == ["date.scheduled"], [e.kind for e in out]
    return d, next(k for k, q in w.dates.items() if q.get("motion"))


def _everyone_heard(w, did, but=()):
    """The letters are the post's (`test_motion.py` sends them): here the called hold the word already."""
    from ..state.carriers import Claim
    for x in w.dates[did]["called"]:
        if x not in but:
            w.persons[x].ledger.append(Claim(f"c_called_{x}", x, did, "date.scheduled", 1, w.tick, "told_by", 100, "own"))


# -- who votes ----------------------------------------------------------------------------------------------------------------------------------------------------------
def test_each_town_of_the_duchies_has_one_vote_and_nobody_else_sits():
    w = build_realm(0)
    votes = Q.town_votes(w)
    assert Counter(head for head, _v, _n in votes.values()) == {KING: 8, DUCHESS: 6, DUKE: 4}
    assert all(voter is not None and voter != head for head, voter, _n in votes.values())
    held = Q.votes_held(w)
    assert held == {REICHARD: 4, "p_npc_072": 4, "p_npc_074": 3, **{x: 1 for x in ("p_npc_033", MARSHAL, "p_npc_009", "p_npc_083", HELJASON, "p_npc_081", HOLDAR)}}
    assert Q.members_of(w) == tuple(sorted(held)) and max(held.values()) * 3 <= sum(held.values())
    seated = {t.object: t.subject for x in w.persons for t in w.seat_holds(x)}
    for post in ("off_king", "off_widow_regent", "off_heir", "off_confessor", "off_cardinal_justice", "off_parliamentary_clerk", "off_guard_captain", "off_guild_leader"):
        assert seated[post] not in held, post


def test_a_vote_goes_with_the_town():
    """A town handed to a deputy votes through them; its lord dead or gone, through whoever its holder has named, here nobody; taken by another house, it is that house's to name."""
    w = build_realm(0)
    _end(w, KING, "off_lord_terr_T1")
    w.add_tenure(Tenure("t_deputy", "p_npc_008", "off_lord_terr_T1", "hold", since=0))
    assert Q.town_votes(w)[CAPITAL] == (KING, "p_npc_008", False) and Q.votes_held(w)[REICHARD] == 3
    _end(w, HOLDAR, "off_lord_terr_T4")
    assert Q.town_votes(w)[HOLDARS_TOWN] == (DUKE, None, True) and HOLDAR not in Q.members_of(w) and Q.towns_unvoiced(w, DUKE) == [HOLDARS_TOWN]
    w = build_realm(0)
    _end(w, DUKE, "terr_T4")
    w.add_tenure(Tenure("t_taken", DUCHESS, "terr_T4", "hold", since=0))
    assert Q.town_votes(w)[HOLDARS_TOWN] == (DUCHESS, None, True) and HOLDAR not in Q.members_of(w)
    w = build_realm(0)
    _end(w, DUKE, "terr_T4")
    _end(w, HOLDAR, "off_lord_terr_T4")
    w.add_tenure(Tenure("t_squire", "p_npc_008", "terr_T4", "hold", since=0))
    assert Q.town_votes(w)[HOLDARS_TOWN] == ("p_npc_008", "p_npc_008", False), "one who holds a town and wears no crown votes in person"
    katepano, = [t.subject for x in w.persons for t in w.seat_holds(x) if t.object == "off_katepano"]
    assert katepano not in Q.members_of(w)
    _end(w, "p_npc_008", "terr_T4")
    w.add_tenure(Tenure("t_foreign", katepano, "terr_T4", "hold", since=0))
    w.discard_caches()
    assert Q.town_votes(w)[HOLDARS_TOWN][:2] == (katepano, None) and not Q.has_voice(w, katepano), "a foreign power's official never sits, whatever they hold"
    w = build_realm(0)
    _kill(w, DUKE)
    w.discard_caches()
    assert Q.town_votes(w)[HOLDARS_TOWN] == (None, HOLDAR, False) and Q.town_votes(w)["set_s_031"][1] is None, "a dead holder's lords vote on, and the paper dies with its drawer"


def test_a_head_names_who_votes_by_one_paper_the_newest_counts_and_nothing_is_rolled(monkeypatch):
    """The named dead, or fallen from the head's trust, the head is asked for another and is offered `issue` on the town; the paper is never drawn for, and it counts while its drawer holds the land."""
    drawn = []
    real = SeasonDriver._contest
    monkeypatch.setattr(SeasonDriver, "_contest", lambda self, *a, **k: drawn.append(a[2].id) or real(self, *a, **k))
    w = build_realm(0)
    king = w.persons[KING]

    def offered():
        return {(c.subject, c.operands.get("to")) for q in Q.questions_for(w, king) for c in opening_set(king, View(KING, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "issue" and c.subject in w.rungs}
    assert Q.towns_unvoiced(w, KING) == [] and not offered(), "control: named and trusted, nothing is asked"
    _likes(w, KING, REICHARD, -9.0)
    assert Q.towns_unvoiced(w, KING) == [CAPITAL, "set_s_003", "set_s_006"] and {t for t, _to in offered()} == {CAPITAL, "set_s_003", "set_s_006"}
    assert Q.votes_held(w)[REICHARD] == 4, "until another is named the paper stands"
    _, out = _fold(w, Act("n1", KING, "issue", payload={"subject": CAPITAL, "to": MARSHAL, "names_vote": True}, via="off_king", day=1))
    assert [e.kind for e in out] == ["dispensation.issued"] and drawn == []
    assert Q.town_votes(w)[CAPITAL] == (KING, MARSHAL, True) and Q.towns_unvoiced(w, KING) == ["set_s_003", "set_s_006"]
    assert not any(r.startswith("rec:n1") for r in Q.writs_addressed(w, w.persons[MARSHAL])), "it orders nothing, so there is nothing to answer"
    seasons = SeasonDriver(w)
    for _ in range(4):
        seasons.season(lambda me, v, s, b: [], None)
    paper = next(r for r in w.records if r.startswith("rec:n1"))
    assert Q.order_ignored_by(w, paper) is None, "nor is silence about it a defiance, when its stages have run"
    _kill(w, MARSHAL)
    w.discard_caches()
    assert Q.town_votes(w)[CAPITAL][1] is None, "the newest paper counts, and it names the dead"
    _end(w, KING, "terr_T18")
    w.add_tenure(Tenure("t_taken", DUCHESS, "terr_T18", "hold", since=0))
    assert Q.town_votes(w)["set_s_003"] == (DUCHESS, None, True), "his paper is read only while he holds the land"


# -- how a voter decides ------------------------------------------------------------------------------------------------------------------------------------------------
def test_a_voter_answers_by_party_then_redress_then_regard_and_an_oath_only_weighs(monkeypatch):
    w = build_realm(0)
    _wronged(w, HOLDAR, KING)
    d, did = _moves(w, HOLDAR, KING)
    side = lambda x: Q.motion_side(w, x, did)
    assert side(HOLDAR) == "for" and side(KING) is None and side(DUCHESS) is None      # the mover; no king and no head votes
    free, sworn = "p_npc_081", REICHARD
    assert sworn in Q.sworn_men(w, "off_king") and free not in Q.sworn_men(w, "off_king")
    more = Q.regard(w.persons[free], KING, w.fixtures) - Q.regard(w.persons[free], HOLDAR, w.fixtures)      # caste and creed weigh a little from the start
    _likes(w, free, HOLDAR, more)
    assert side(free) is None, "neither is more to them than the other"
    _likes(w, free, HOLDAR, more + 1.0)
    assert side(free) == "for"
    _likes(w, free, HOLDAR, more - 1.0)
    assert side(free) == "against"
    _wronged(w, free, KING)
    assert side(free) == "for", "a wrong comes before regard"
    _likes(w, sworn, KING, 0.0)
    assert side(sworn) == "against", "the oath weighs"
    _likes(w, sworn, HOLDAR, 9.0)
    assert side(sworn) == "for", "and decides nothing"
    _likes(w, sworn, HOLDAR, 0.0), _likes(w, sworn, KING, 5.0)
    assert side(sworn) == "against"
    _wronged(w, sworn, KING)
    assert side(sworn) == "for", "sworn to the King and wronged by him: redress first, whatever they feel for him"
    other = HELJASON
    _likes(w, other, HOLDAR, 9.0), _wronged(w, other, HOLDAR)
    assert side(other) == "against", "one only the mover has wronged votes against what they ask"
    monkeypatch.setattr(Q, "wronged_or_unheard", lambda *_a: True)
    assert side(sworn) == side(other) == "for", "wronged by both, the holder's wrong comes first"


def test_only_one_with_a_voice_in_parliament_brings_a_motion():
    """A voting member may, and a head who has named a voter. CONTROLS: the same wrong done to one who neither votes nor names, and to a head who has named nobody, is offered nothing and refused."""
    clerk = "p_npc_008"
    for who, voiced in ((HOLDAR, True), (DUCHESS, True), (clerk, False), (DUCHESS, False)):
        w = build_realm(0)
        if who == DUCHESS and not voiced:
            for rid in [r for r in w.records if (Q.names_voter(w, r) or (None,))[0] == DUCHESS]:
                del w.records[rid]
        _wronged(w, who, KING)
        assert Q.has_voice(w, who) == voiced, who
        assert (KING in Q.motions_open(w, w.persons[who], (0, 1))) == voiced, who
        _, out = _fold(w, Act("m1", who, "motion", payload={"subject": KING}, day=1, form="wrote", sent_to=KING))
        assert [e.kind for e in out] == (["date.scheduled"] if voiced else ["motion.refused"]), who


# -- the sitting --------------------------------------------------------------------------------------------------------------------------------------------------------
def test_the_day_counts_a_question_without_its_mover_and_only_those_who_heard_and_are_free():
    w = build_realm(0)
    for x in (HOLDAR, HELJASON, "p_npc_074", "p_npc_081", "p_npc_082"):
        _wronged(w, x, KING)
    d, did = _moves(w, HOLDAR, KING)
    _failed_once(w, KING)      # the first count against a king carries nothing
    q = w.dates[did]
    assert (q["due_at"], q["due_day"]) == Q.next_sitting((0, 1)) and set(Q.members_of(w)) | {KING} == set(q["called"])
    _held(w, HOLDAR, "p_npc_083")
    assert Q.courts_of(w, w.persons[HELJASON]) == [], "nobody rides: an envoy answers"
    w.persons["p_npc_033"].ledger[:] = [c for c in w.persons["p_npc_033"].ledger if c.subject != did]
    _to_the_sitting(w, d, did)
    votes = w.dates[did]["votes"]
    assert votes and HOLDAR not in votes and "p_npc_083" not in votes and KING not in votes
    assert {HELJASON, "p_npc_074"} <= {x for x, s in votes.items() if s == "for"}
    counted = next(e for e in w.log if e.kind in ("motion.carried", "motion.failed", "throne.censured"))
    chair = next(a for a in (w.acts.get(c) for c in counted.causes) if a is not None).actor
    assert chair in Q.members_of(w) and chair not in (KING, HOLDAR), "the King is a party, so a member presides"
    ayes = sum(w.dates[did]["cast"][x] for x, s in votes.items() if s == "for")
    assert (counted.kind == "motion.carried") == (ayes * 2 > sum(w.dates[did]["cast"].values()))


def test_nobody_is_counted_who_has_not_heard():
    w = build_realm(0)
    _wronged(w, HOLDAR, KING)
    _, did = _moves(w, HOLDAR, KING)
    w.persons[HELJASON].ledger[:] = [c for c in w.persons[HELJASON].ledger if c.subject != did]
    assert not Q.motion_present(w, HELJASON, did) and Q.motion_present(w, HOLDAR, did)
    _everyone_heard(w, did)
    assert Q.motion_present(w, HELJASON, did)
    _held(w, HELJASON)
    assert not Q.motion_present(w, HELJASON, did)


def test_a_carried_count_empties_a_post_of_the_realm_and_nobody_else_can():
    w = build_realm(0)
    assert not any(gate.may_revoke(w, KING, s, w.offices[post]) for s in ("off_king", "off_duke_valorsmark") for post in (MARSHAL_SEAT, TREASURY, "off_lord_steward", "off_parliamentary_clerk"))
    for x in Q.members_of(w):
        if x != MARSHAL:
            _wronged(w, x, MARSHAL)
    d, did = _moves(w, HOLDAR, MARSHAL)
    assert w.dates[did]["seat"] == MARSHAL_SEAT
    _to_the_sitting(w, d, did)
    assert w.dates[did].get("carried") is not None, w.dates[did]
    assert Q.hold_force(w, MARSHAL_SEAT) is None and any(t.object == "off_lord_terr_T5" for t in w.seat_holds(MARSHAL)), "the post is empty and the town is still theirs"
    assert Q.restrained(w, MARSHAL, "ban", at=w.offices[MARSHAL_SEAT].rung), "and nobody hands it straight back"
    counted = next(e for e in w.log if e.kind == "motion.carried")
    assert next(a for a in (w.acts.get(c) for c in counted.causes) if a is not None).actor == KING, "the King presides where he is no party"


def test_a_tie_fails_and_leaves_the_post(monkeypatch):
    monkeypatch.setattr(R, "_debated", lambda self, w, a: None)      # nobody speaks, so the count is the tie the voters brought (a debate would bring the undecided over)
    w = build_realm(0)
    _wronged(w, HOLDAR, MARSHAL)
    d, did = _moves(w, HOLDAR, MARSHAL)
    lean = {"p_npc_081": 1.0, HELJASON: -1.0}
    for x in Q.members_of(w):
        if x not in (HOLDAR, MARSHAL):
            _likes(w, x, MARSHAL, 0.0), _likes(w, x, HOLDAR, 0.0)
            _likes(w, x, HOLDAR, Q.regard(w.persons[x], MARSHAL, w.fixtures) - Q.regard(w.persons[x], HOLDAR, w.fixtures) + lean.get(x, 0.0))
    for x in Q.members_of(w):
        assert Q.motion_side(w, x, did) == {HOLDAR: "for", MARSHAL: "against", "p_npc_081": "for", HELJASON: "against"}.get(x), x
    _to_the_sitting(w, d, did)
    assert w.dates[did]["votes"] == {HOLDAR: "for", MARSHAL: "against", "p_npc_081": "for", HELJASON: "against"} and w.dates[did].get("failed") is not None
    assert Q.hold_force(w, MARSHAL_SEAT).subject == MARSHAL


@pytest.mark.parametrize("liked", [True, False])
def test_leave_to_levy_anothers_land_is_parliaments_count_and_the_asker_never_writes_it(liked):
    """The King levies a town of the Duchess's: refused for want of leave; asked of Parliament; carried, the paper names him and is in the hand of the member who presided, and his levy is licensed, his cession not;
    failed, he lacks it as before."""
    w = build_realm(0)
    town, lacks = "set_s_016", lambda: not Q.consented(w, KING, "set_s_016", "off_king", "requisition")
    w.rungs[town].stores = {**w.rungs[town].stores, "grain": 10}
    d, out = _fold(w, Act("rq", KING, "requisition", payload={"subject": town, "kind": "grain", "amount": 1}, via="off_king", day=1))
    assert [e.kind for e in out] == ["requisition.unlicensed"]
    assert Q.leave_open(w, w.persons[KING], town, (0, 1)) == "requisition"
    d, did = _moves(w, KING, town)
    assert Q.leave_open(w, w.persons[KING], town, (0, 1)) is None, "one question at a time"
    assert Q.at_stake(w, w.dates[did]) == (DUCHESS, HELJASON) and Q.motion_side(w, HELJASON, did) == "against" and Q.motion_side(w, KING, did) is None
    for x in Q.members_of(w):
        _likes(w, x, KING, 9.0 if liked else -9.0)
    _to_the_sitting(w, d, did)
    assert ("carried" in w.dates[did]) == liked, w.dates[did]
    papers = [r for r in w.records.values() if r.kind == "resolution"]
    if not liked:
        assert papers == [] and lacks() and Q._lately_failed(w, w.persons[KING])
        return
    assert [r.subject_matter for r in papers] == [{"terms": town, "to": [KING]}] and Q.issuer_of(w, papers[0].id) in set(Q.members_of(w)) - {HELJASON}
    for _ in range(3):
        if not lacks():
            break
        d.season(lambda me, v, s, b: [], None)
    assert not lacks() and not Q.consented(w, KING, town, None, "give")


def test_a_head_who_names_nobody_loses_the_votes_and_is_told():
    w = build_realm(0)
    _wronged(w, HOLDAR, KING)
    d, did = _moves(w, HOLDAR, KING)
    for rid in [r for r in w.records if Q.names_voter(w, r) is not None and Q.names_voter(w, r)[0] == DUCHESS]:
        del w.records[rid]
    w.discard_caches()
    before = sum(Q.votes_held(w).values())
    _to_the_sitting(w, d, did)
    assert before == 15      # eighteen, less the three towns she holds herself
    assert any(c.predicate == "vote.uncast" for c in w.persons[DUCHESS].ledger)
    assert not any(c.predicate == "vote.uncast" for x in (KING, DUKE) for c in w.persons[x].ledger), "those who named somebody are told nothing"


# -- the debate (ED-IN-0625, ED-IN-0626) --------------------------------------------------------------------------------------------------------------------------------
def _debated_count(monkeypatch, *, held=(), before=lambda w: None, after=lambda w: None):
    """Holdar's motion against the King, argued and counted: `(the world, its Date, how each voter stood as the debate opened, how far each was moved)`."""
    w = build_realm(0)
    _wronged(w, HOLDAR, KING)
    before(w)
    d, did = _moves(w, HOLDAR, KING)
    _held(w, *held)
    after(w)
    stood, moved, real = {}, {}, R._debated

    def watched(self, w, a):
        res = real(self, w, a)
        if did == a.payload.get(Q.MOTION_KEY):
            stood.update((x, Q.motion_side(w, x, did)) for x in Q.members_of(w) if Q.motion_present(w, x, did))
            if res is not None:
                sat, began = res.result["proceeding"], dict(res.result["starts"])
                assert sat.verdicts == (), "nobody's verdict is drawn"
                moved.update((x, track - began[x]) for x, track in sat.state.tracks)
        return res
    monkeypatch.setattr(R, "_debated", watched)
    _to_the_sitting(w, d, did)
    monkeypatch.undo()
    return w, w.dates[did], stood, moved


def test_a_question_is_argued_first_and_what_is_said_brings_over_the_sworn_but_nobody_wronged(monkeypatch):
    """Reichard, sworn to the King, is set just short of the line the debate moves him over, and is brought over. CONTROL: the same debate with him wronged by the King moves his vote nowhere, though he hears it all."""
    lean = lambda by: lambda w: _likes(w, REICHARD, HOLDAR, by(w))
    level = lambda w: (_likes(w, REICHARD, HOLDAR, 0.0), Q.regard(w.persons[REICHARD], KING, w.fixtures) - Q.regard(w.persons[REICHARD], HOLDAR, w.fixtures) + w.fixtures.get("duty_weight"))[1]
    w, date, stood, moved = _debated_count(monkeypatch, before=lean(level))
    assert set(moved) == {HOLDAR, KING} | set(stood) and all(moved[x] for x in stood if x != HOLDAR), "both parties speak, and every voter who heard is reached"
    step = w.fixtures.get("track_step") * moved[REICHARD]
    w, date, stood, moved = _debated_count(monkeypatch, before=lean(lambda w: level(w) - step / 2))
    assert REICHARD in Q.sworn_men(w, "off_king") and {stood[REICHARD], date["votes"][REICHARD]} == {"for", "against"}, (stood, moved, date["votes"])
    assert (date["votes"][REICHARD] == "for") == (moved[REICHARD] > 0), "to the side that won him"
    assert date["votes"][HOLDAR] == stood[HOLDAR] == "for"
    counted = next(e for e in w.log if e.kind in ("motion.carried", "motion.failed", "throne.censured"))
    assert {(b.mover, b.side) for b in Q.ending_beats(counted)} == {(HOLDAR, "for"), (KING, "against")} and all(b.move != "rest" for b in Q.ending_beats(counted)), "the debate is written on the count"
    w, date, stood, moved = _debated_count(monkeypatch, before=lambda w: (lean(lambda w: -9.0)(w), _wronged(w, REICHARD, KING)))
    assert moved[REICHARD] and stood[REICHARD] == date["votes"][REICHARD] == "for"
    did = date["id"]
    assert {Q.motion_side(w, REICHARD, did, m) for m in (-99.0, 99.0)} == {"for"} == {Q.motion_side(w, HOLDAR, did, m) for m in (-99.0, 99.0)}


def test_one_side_alone_still_speaks_and_where_neither_can_the_count_is_as_it_was(monkeypatch):
    _w, _date, _stood, moved = _debated_count(monkeypatch, held=(HOLDAR,))
    assert KING in moved and HOLDAR not in moved and len(moved) > 5
    w, _date, _stood, moved = _debated_count(monkeypatch, after=lambda w: _kill(w, HOLDAR))
    counted = next(e for e in w.log if e.kind in ("motion.carried", "motion.failed", "throne.censured"))
    assert {(b.mover, b.side) for b in Q.ending_beats(counted)} == {(KING, "against")} and moved[REICHARD], "a dead mover: whoever is at stake still speaks, on their own side"
    w, date, stood, moved = _debated_count(monkeypatch, held=(HOLDAR, KING))
    assert moved == {} and date["votes"] == {x: s for x, s in stood.items() if s}
    assert all(e.ending == () for e in w.log if e.kind.startswith(("motion.", "vote.")))


def test_a_question_sends_whoever_it_touches_to_those_who_will_vote():
    """ED-FA-0144. The mover from the day it is brought, the holder once they have heard, each with word of the two people it is between; a bystander goes to nobody, nobody is gone to twice with the same word in a
    season, and after the count there is nobody left to see. What counts is word of those people to a member: to anybody else, or of anybody else, it is ordinary talk."""
    w = build_realm(0)
    assert Q.canvassing(w, w.persons[DUKE]) == ()
    _wronged(w, DUKE, KING)
    d, did = _moves(w, DUKE, KING)
    w.discard_caches()
    voters = set(Q.members_of(w)) - {DUKE, KING}
    seen = {x: set(ms) for x, ms in Q.canvassing(w, w.persons[DUKE])}
    assert seen == {DUKE: voters, KING: voters} and len(voters) > 3
    w.persons[KING].ledger[:] = [c for c in w.persons[KING].ledger if c.subject != did]
    assert Q.canvassing(w, w.persons[KING]) == (), "they have not heard of it"
    _everyone_heard(w, did)
    assert {x: set(ms) for x, ms in Q.canvassing(w, w.persons[KING])} == seen
    assert Q.canvassing(w, w.persons[DUCHESS]) == ()

    p = w.persons[DUKE]
    for x in (REICHARD, HOLDAR, DUCHESS):
        _saw(w, DUKE, x, w.tick)      # beside them: word of mouth goes to whoever is there
    w.discard_caches()
    q = Q.questions_for(w, p)[0]
    q = replace(q, occasions=tuple(o for o in q.occasions if o[1] == "canvass"))      # a private card about the same person is matched first, at the same worth
    tells = [c for c in opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "tell"]
    canvassed = {(c.subject, c.operands["to"]) for c in tells if (hit := occasion_of(p, c, q, w.fixtures)) and hit[1] == "canvass"}
    assert canvassed == {(x, to) for x in (DUKE, KING) for to in voters}, "to their face where they are here, and by letter to the rest (LETTERS)"
    assert (KING, DUCHESS) in {(c.subject, c.operands["to"]) for c in tells}, "the same word to one who has no vote is offered, and is not canvassing"

    said = next(c for c in tells if (c.subject, c.operands["to"]) == (KING, REICHARD))
    act = Act("told", DUKE, "tell", payload=dict(said.operands), day=1)
    assert R._opening_of(w, act, q, KING, "canvass") == [next(e.id for e in w.log if e.kind == "date.scheduled")]
    _fold(w, act)
    w.discard_caches()
    assert {x: voters - set(ms) for x, ms in Q.canvassing(w, p)} == {DUKE: set(), KING: {REICHARD}}, "told of the King already, and not yet of the Duke"
    w.dates[did]["votes"] = {}
    assert Q.canvassing(w, w.persons[DUKE]) == ()
