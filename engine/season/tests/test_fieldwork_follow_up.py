"""FIELDWORK: THE SAME DAY'S FOLLOW-UP. A played person asks again on what they have just been told (`loop/resolve.py::_follow_ups`), on the town of `test_fieldwork_calls_on.py`."""
from __future__ import annotations

import pytest

from ..data.matrix import WriteClass
from ..data.rosters import SEEN_PREDICATE
from ..decision.choose import FollowUp, patience_for
from ..epistemic import Seen
from ..harness import probes as P
from ..loop.driver import mint_token
from ..queries import world_q
from ..state.carriers import Act, Claim, Question, Scene, Tenure
from .test_fieldwork_calls_on import _town

ASKER, TOLD_BY, SOURCE = "p_high", "p_low", "p_a"


def _knows(w, pid, cid, subject, value, chain=()):
    w.persons[pid].ledger.append(Claim(cid, pid, subject, "stores:grain", value, 0, "told_by" if chain else "firsthand", 90, "own", chain=chain))


def _eager():
    """A hand that goes on asking TOLD_BY as long as it can."""
    seen = []

    def hand(p, asked, heard, options):
        seen.append((asked.payload["subject"], heard, options))
        return next((o for o in options if o.who == TOLD_BY), None)
    hand.seen = seen
    return hand


def _sitting(hand, visit=True, knows=(), held=False, patience=None, says="tell", matters=(), beside=(), thinks_ill=0, host=None, before=(), on_world=None, noes=None, asked=None, heard={}):
    """ASKER, in S, asks TOLD_BY, in its hearth, about the hearth's store, which they had from SOURCE, who is elsewhere in the town; `hand` is ASKER's. Everybody answers with the truth where they can."""
    w, d = _town()
    w.persons[TOLD_BY].ledger.clear()
    _knows(w, TOLD_BY, "c_told", "Hh", 8, chain=(SOURCE,))
    for pid, subject, value in knows:
        _knows(w, pid, f"c_{pid}_{subject}", subject, value)
    a = Act("a_ask", ASKER, "interview", payload={"subject": TOLD_BY, "on": "Hh"}, day=1, form="met", scene="sc")
    w.acts.append(a)
    sc = Scene("sc", ASKER, [a, *beside], day=1, visit=visit)
    sc.noes.update(noes or {})
    sc.asked = asked
    if noes is None:                # the fold adds the scenes it is given
        w.acts.add_scene(sc)
    if thinks_ill:
        w.persons[TOLD_BY].stance.append((ASKER, -1, thinks_ill))
    d._host = host
    d._realised.setdefault(ASKER, set()).update(before)
    if on_world is not None:
        on_world(w)
    if held:
        w.add_tenure(Tenure("t_held", ASKER, "off_duke", "detain", since=0))
    if patience is not None:
        w.fixtures = w.fixtures.sweep("talk_patience", patience)
    for m in matters:
        _knows(w, TOLD_BY, f"c_m_{m}", m, 5)
    d._heard.update(heard)
    d.day, d._minds = 1, {ASKER: [Question(f"q_{m}", "claim_landed", (m,), None) for m in matters]}
    d._reply = None if says is None else lambda p, asked, options: next((o for o in options if getattr(o, "verb", o) == says), "refused")
    d._follow = (lambda pid: hand if pid == ASKER else None) if hand is not None else None
    out = d.resolve(mint_token(w, WriteClass.ACTS), [a, *beside], contest_max_depth=w.fixtures.get("contest_max_depth"), scenes={"sc": sc} if noes is not None else None)
    return w, d, out


def _script(*picks):
    """A hand that takes each of `picks` in turn and then leaves; what it was shown each time is kept on it."""
    left, seen = list(picks), []

    def hand(p, asked, heard, options):
        seen.append((asked.payload["subject"], heard, options))
        return left.pop(0) if left else None
    hand.seen = seen
    return hand


def test_an_answer_names_whom_it_came_from_and_they_may_be_asked_the_same_day():
    """The one named is found in the town and asked; they answer there. CONTROL: outside a visit there is no walking to them; and a person nobody plays asks once."""
    hand = _script(FollowUp(SOURCE, "Hh"))
    w, d, out = _sitting(hand, knows=[(SOURCE, "Hh", 8)])
    who, heard, options = hand.seen[0]
    assert (who, heard.value, heard.chain) == (TOLD_BY, 8, (SOURCE,)) and FollowUp(SOURCE, "Hh") in options
    assert [(e.kind, d.act_of[e.id].actor) for e in out] == [("interview.asked", ASKER), ("news.told", TOLD_BY), ("interview.asked", ASKER), ("news.told", SOURCE)]
    still = _script()
    _sitting(still, visit=False, knows=[(SOURCE, "Hh", 8)])
    assert {o.who for o in still.seen[0][2]} == {TOLD_BY}, "no visit, and nobody else is walked to"


def test_only_what_was_said_opens_a_question_and_none_is_put_twice():
    hand = _script(FollowUp(TOLD_BY, SOURCE))
    _w, _d, out = _sitting(hand)
    assert set(hand.seen[0][2]) == {FollowUp(TOLD_BY, SOURCE), FollowUp(TOLD_BY, TOLD_BY), FollowUp(SOURCE, "Hh"), FollowUp(SOURCE, SOURCE)}
    assert hand.seen[1][1] == "interview.unknown" and FollowUp(TOLD_BY, SOURCE) not in hand.seen[1][2]
    with pytest.raises(Exception, match="none offered"):
        _sitting(_script(FollowUp("p_b", "Hh")))


def test_one_in_custody_goes_round_no_town():
    """Taken before the day came, they ask nobody anything. CONTROL: `test_an_answer_names...`, the same sitting at liberty."""
    hand = _script(FollowUp(SOURCE, "Hh"))
    _w, _d, out = _sitting(hand, held=True)
    assert hand.seen == [] and not [e for e in out if e.kind == "interview.asked"]


def test_they_tire_of_it_and_sooner_of_what_they_will_not_answer():
    """`talk_patience` questions in a day (here 3), one refused counting twice, more from somebody liked."""
    def asked_of_them(answers):
        """How many questions TOLD_BY took before they were asked no more; `answers` is what they say to each."""
        _w, _d, out = _sitting(_eager(), patience=3, says=answers, matters=("S", "D", "R", "Hh"))
        return sum(e.kind == "interview.asked" for e in out)
    assert asked_of_them("tell") == 3
    assert asked_of_them("refused") == 2
    w, _d, _out = _sitting(_script())
    p, fx = w.persons[TOLD_BY], w.fixtures
    p.stance.append((ASKER, 1, 25))
    assert patience_for(p, ASKER, fx) > fx.get("talk_patience")


def test_somebody_nobody_plays_asks_once():
    _w, _d, out = _sitting(None, knows=[(SOURCE, "Hh", 8)])
    assert [e.kind for e in out if e.kind.startswith("interview.")] == ["interview.asked"]


@pytest.mark.parametrize("gone", [False, True])
def test_a_player_goes_round_the_town_over_their_own_line(monkeypatch, gone):
    """`serve`: whom they could call on and on what comes with the page; going costs one scene, whatever is asked there; and what they are asked next names nobody outside the town."""
    from ..data.days import MET
    from ..harness import play_surface as PS
    from .test_play_surface import _piped
    w, _ = _town()
    for pid in (TOLD_BY, SOURCE, "p_king"):
        _knows(w, ASKER, f"c_of_{pid}", pid, 1)
        w.persons[ASKER].ledger.append(Claim(f"c_is_{pid}", ASKER, pid, "exists:Person", 1, 0, "firsthand", 90, "own"))
    _knows(w, ASKER, "c_hh", "Hh", 5)
    _knows(w, TOLD_BY, "c_hh2", "Hh", 8)
    went = []

    def reply(m):
        if "deliberation" in m:
            c = m["calls"]
            if went or not (c["who"] and c["on"]):
                return {"pick": [], "halt": True}
            went.append(c)
            return {"pick": [], "calls": {"who": c["who"][0], "on": c["on"][0]}, "halt": True}
        return {"ask": 0} if "follow_up" in m and sum("follow_up" in x for x in said_so_far(m)) < 4 else {"ask": None} if "follow_up" in m else {"say": None} if "asked" in m else {"answer": None} if "approach" in m else {"halt": True}
    seen = []

    def said_so_far(m):
        seen.append(m)
        return seen
    drivers = []
    season = PS.SeasonDriver.season

    def watched(d, *a, **k):
        drivers.append(d)
        if gone:            # whoever they set out to see has left town by the day
            d._admits_before = d._admits
            first = []
            d._admits = lambda w_, act, row: (False, ("interview.refused",), None) if act.verb == "interview" and (not first or act.id in first) and not first.append(act.id) else d._admits_before(w_, act, row)
        return season(d, *a, **k)
    monkeypatch.setattr(PS.SeasonDriver, "season", watched)
    said = _piped(monkeypatch, w, ASKER, reply)
    follow = [m["follow_up"] for m in said if "follow_up" in m]
    assert went and "p_king" not in went[0]["who"] and len(follow) >= 2
    assert not any(a["who"] in ("p_king", ASKER) for f in follow for a in f["asks"])
    (visit,) = [sc for sc in w.acts.scenes() if sc.actor == ASKER and sc.visit]
    assert visit.talk == 0 and len(drivers) == 1 and drivers[0]._spent.get((ASKER, MET), 0) == 1, "one scene, whoever they set out to see"


# ---- SOMEBODY ABOVE THEM may be asked for, and may not see them (ED-IN-0630).
ABOVE, THEIRS = "p_a", "p_b"


def _court(stance, full=False, first=False, theirs=True, guarded=False, visit=True, hand=None, born=False, **more):
    """`born`: ABOVE keeps the caste and has seen ASKER for a southerner. ASKER believes ABOVE holds the highest seat; THEIRS, by ABOVE, is sworn to it. `first`: it is ABOVE the day's visit is begun with, and who says no. What ABOVE feels is `stance`."""
    from dataclasses import replace
    from ..data.days import NO
    from ..data.rosters import SEAT_ROW_BY_ID, seat_rank
    from ..state.carriers import Asked
    seat = max(SEAT_ROW_BY_ID, key=seat_rank)
    hand = hand or _script(*([] if first else [FollowUp(ABOVE, "Hh", above=True)]))

    def on_world(w):
        w.offices[seat] = replace(P.tiny_world().offices["off_duke"], id=seat)
        w.add_tenure(Tenure("t_king", ABOVE, seat, "hold", since=0))
        w.persons[ASKER].ledger.append(Claim("c_king", ASKER, seat, "held_by", ABOVE, 0, "firsthand", 90, "own"))
        w.persons[ASKER].ledger.append(Claim("c_theirs", ASKER, THEIRS, "exists:Person", 1, 0, "firsthand", 90, "own"))
        w.persons[ABOVE].stance.append((ASKER, 1 if stance > 0 else -1, abs(stance)))
        if born:
            w.persons[ABOVE].sides = {"caste": "keep"}
            w.persons[ABOVE].ledger.append(Claim("c_born", ABOVE, "Hh", SEEN_PREDICATE, Seen(stratum="speech", marks=("southern_einhir",), who=ASKER), 0, "firsthand", 100, "own"))
        if theirs:
            w.add_tenure(Tenure("t_sworn", THEIRS, seat, "oblige", since=0))
        if guarded:             # ABOVE keeps to the hearth, and a guard sworn to them with them: nobody else may enter it
            for t in w.tenures:
                if t.kind == "contain" and t.subject in (ABOVE, THEIRS):
                    t.until = 0
            for pid in (ABOVE, THEIRS):
                w.add_tenure(Tenure(f"t_in_{pid}", pid, "Hh", "contain", since=0))
            assert world_q.calls_on(w, "interview", ASKER, ABOVE) is None, "the door is shut to them"
        if full:
            w.fixtures = w.fixtures.sweep("callers_heard_at", {})
        if first:
            w.acts.get("a_ask").payload["subject"] = ABOVE
    no = Asked(ABOVE, NO, at="S")
    w, d, out = _sitting(hand, knows=[(ABOVE, "Hh", 8), (THEIRS, "Hh", 8)], on_world=on_world, visit=visit, noes=({ABOVE: no} if visit else {}) if first else None,
                         asked=no if first and not visit else None, heard={(ABOVE, 1): 1} if full else {}, **more)
    return hand, [(e.kind, d.act_of[e.id].actor, d.act_of[e.id].payload.get("subject")) for e in out], out


def test_somebody_above_is_asked_for_and_sees_them_or_one_of_theirs_hears_them():
    """They see who they have no cause to turn away; of whoever they will not see, one sworn to them hears the question; with nobody of theirs by, it is put to no one. They are not asked for twice that day."""
    hand, kinds, _ = _court(stance=25)
    assert FollowUp(ABOVE, "Hh", above=True) in hand.seen[0][2] and FollowUp(ABOVE, "Hh") not in hand.seen[0][2], "offered as one who may refuse"
    assert kinds[-2:] == [("interview.asked", ASKER, ABOVE), ("news.told", ABOVE, "Hh")]
    for stance, full in ((-25, False), (25, True)):
        hand, kinds, _ = _court(stance, full)
        assert kinds[-3:] == [("approach.refused", ASKER, ABOVE), ("interview.asked", ASKER, THEIRS), ("news.told", THEIRS, "Hh")]
        assert not any(o.who == ABOVE for o in hand.seen[-1][2])
    assert _court(-25, theirs=False)[1][-1] == ("approach.refused", ASKER, ABOVE)
    # ED-FA-0176: where it was for the caller's birth, the no says so
    assert _court(0, theirs=False, born=True)[1][-2:] == [("approach.refused", ASKER, ABOVE), ("birth.refused", ASKER, ABOVE)]
    assert _court(0, full=True, theirs=False, born=True)[1][-1] == ("approach.refused", ASKER, ABOVE), "a full day is nobody's birth"

def test_whoever_is_seen_is_let_in_and_so_is_whoever_the_door_answers():
    """With a guard where ABOVE is. CONTROL: `_court` holds the door shut to ASKER without leave."""
    assert _court(25, guarded=True)[1][-2:] == [("interview.asked", ASKER, ABOVE), ("news.told", ABOVE, "Hh")]
    assert _court(-25, guarded=True)[1][-2:] == [("interview.asked", ASKER, THEIRS), ("news.told", THEIRS, "Hh")]


def test_one_who_has_been_asked_enough_answers_no_door():
    """THEIRS is asked until they have had enough (`talk_patience`, here 1), then ABOVE is asked for and will not see them. CONTROL: asked for first, THEIRS answers."""
    worn = _script(FollowUp(THEIRS, THEIRS), FollowUp(ABOVE, "Hh", above=True))
    assert _court(-25, hand=worn, patience=1)[1][-1] == ("approach.refused", ASKER, ABOVE)
    assert _court(-25, patience=1)[1][-1] == ("news.told", THEIRS, "Hh")


@pytest.mark.parametrize("visit", [True, False])
def test_one_of_theirs_hears_whoever_set_out_to_see_them(visit):
    """The first call of a day, refused when it was settled. The question is heard once. In a visit the day goes on from what was answered; a meeting of its own (`visit` False, all that anybody not played has) ends there."""
    hand, kinds, _ = _court(-25, first=True, visit=visit)
    assert kinds == [("approach.refused", ASKER, ABOVE), ("interview.asked", ASKER, THEIRS), ("news.told", THEIRS, "Hh")]
    if visit:
        assert hand.seen[0][0] == THEIRS and hand.seen[0][1].value == 8


@pytest.mark.stretches(5)
@pytest.mark.parametrize("says", ["no", "yes", ""])
def test_whoever_is_played_says_whether_a_caller_is_seen(monkeypatch, capsys, says):
    """`--play`: who has come and for what, in words; what is no answer is asked again; every caller told no is turned away and none told yes; a blank leaves it to them, as with no player."""
    from ..harness import scenarios as SC
    built, run = [], SC.run
    monkeypatch.setattr(SC, "run", lambda *a, **k: built.append(run(*a, **k)) or built[0])
    replies = iter(["perhaps"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies, says) if "later, another day" in prompt else "")
    assert SC.main(["season", "--play", "--person", "p_bailiff"]) == 0
    said = capsys.readouterr().out
    callers = said.count("has come to see them, wishing to ")
    assert callers >= 1 and "'perhaps' is not an answer." in said
    turned_away = lambda w: [a.verb for e in w.log if e.kind == "approach.refused" and "p_bailiff" in (a := w.acts.get(e.causes[0])).payload.values()]
    w = built[0]["world"]
    assert len(turned_away(w)) == {"no": callers, "yes": 0}.get(says, len(turned_away(run("season", 0, 1, person="p_bailiff")["world"])))
