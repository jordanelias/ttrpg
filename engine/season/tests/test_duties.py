"""ED-IN-0647 (`loop/duties.py`): what a post owed last season, done or left undone, by somebody in particular; and who comes to know of it. Read on the built realm with one thing changed by hand."""
from __future__ import annotations

from .. import epistemic
from ..boot.realm import build_realm
from ..data import rosters
from ..loop.duties import duty_news
from ..state.carriers import Act, Tenure
from .test_holy_places import _fold, _holder
from ..loop.driver import SeasonDriver


def _said(w, duty):
    return [(e.kind, e.observed[0].subject, e.observed[0].value, e) for e in duty_news(w) if e.observed[0].value.duty == duty]


def test_an_empty_post_is_neglected_by_whoever_gives_it_and_only_their_own_house_hears():
    w = build_realm(0)
    assert duty_news(w) == [], "nothing was owed before the first season"
    w.tick = 3
    head, king = _holder(w, "off_confessor"), _holder(w, "off_king")
    kind, who, duty, e = next(x for x in _said(w, "posts") if x[1] == head)      # the parishes stand empty from the first day
    assert (kind, duty.to) == ("duty.neglected", w.offices["off_confessor"].faction and epistemic.world_q.seat_faction(w, "off_confessor"))
    told = epistemic.told_of(w, e)
    assert {head, _holder(w, "off_cardinal_justice"), _holder(w, "off_archbishops_rep")} <= told and king not in told
    assert epistemic.observers_for(w, e, "co_located", list(w.persons)) == [], "nobody learns of it for standing near"


def test_a_plea_left_a_whole_season_is_neglected_once_and_known_to_whoever_asked():
    w = build_realm(0)
    d = SeasonDriver(w)
    king, asker = _holder(w, "off_king"), _holder(w, "off_lord_terr_T14")
    about = _holder(w, "off_lord_terr_T13")
    _fold(w, d, Act("plea", asker, "petition", payload={"subject": about, "to": king, "from": w.offices["off_lord_terr_T14"].rung}))
    filed = [e for _, e in w.log.of_kinds((epistemic.world_q.PETITION_FILED,))]
    assert filed, "the plea was made"
    at = filed[0].emitted_at
    seen = {}
    for w.tick in (at + 1, at + 2, at + 3):
        seen[w.tick - at] = [(k, duty.to, e) for k, who, duty, e in _said(w, "pleas") if who == king and duty.to == asker]
    assert [len(seen[n]) for n in (1, 2, 3)] == [0, 1, 0], "the season after it came is theirs to answer in, and it is counted once, though the King holds three posts that owe it"
    kind, _, e = seen[2][0]
    assert kind == "duty.neglected" and epistemic.told_of(w, e) == {king, asker}


def test_a_prisoner_unheard_for_a_season_is_owed_a_hearing_and_one_under_sentence_is_not(monkeypatch):
    w = build_realm(0)
    w.tick, held, judged = 5, _holder(w, "off_lord_terr_T14"), _holder(w, "off_lord_terr_T13")
    for t in (Tenure("held", held, "off_king", "detain", since=2), Tenure("judged", judged, "off_king", "detain", since=2, degree="Success")):
        w.add_tenure(t)
    w.discard_caches()
    assert [duty.to for _k, _w, duty, _e in _said(w, "prisoners")] == [held]
    monkeypatch.setitem(rosters._POST_RULE, "off_king", {"owes": ["pleas"]})
    assert _said(w, "prisoners") == [], "what a post owes is read off its row"


def test_a_priest_who_speaks_to_the_town_has_kept_the_duty_and_the_confessor_and_the_town_hear_of_it():
    w = build_realm(0)
    d = SeasonDriver(w)
    priest = _holder(w, "off_priest_terr_T11")      # Halvardshelm's, in the post from the first day
    crowd = epistemic.world_q.flock(w, priest)[0]
    for n in range(40):      # until one sermon moves them
        out = _fold(w, d, Act(f"s{n}", priest, "argue", payload={"subject": epistemic.world_q.church_faction(), "to": crowd}))
        if any(e.kind == "argument.won" for e in out):
            break
    w.tick += 1
    (kind, who, duty, e), = _said(w, "worship")
    told = epistemic.told_of(w, e)
    assert (kind, who, duty.to, duty.how) == ("duty.kept", priest, epistemic.world_q.home_settlement(w, priest), "")
    assert {_holder(w, "off_confessor"), priest} <= told and _holder(w, "off_king") not in told
    w.tick += 2
    assert [(k, x) for k, x, _d, _e in _said(w, "worship")] == [("duty.neglected", priest)], "a season with no sermon at all"


def test_soldiers_are_owed_drill_by_whoever_commands_them_and_pay_by_the_head_of_their_house():
    from ..data.requires import Observation
    from ..loop.money import world_q
    from ..state.carriers import Event
    w = build_realm(0)
    w.tick, duke, church = 3, _holder(w, "off_duke_varfell"), "army_fac_church_of_solmund_0"
    assert ("duty.neglected", duke) in [(k, x) for k, x, _d, _e in _said(w, "drill")], "an army with a unit to drill, and no drill all season"
    w.log.append(Event(id="drilled", kind="army.drilled", changes=[], causes=["ROOT"], emitted_at=2))      # nobody's drill: it is no credit to the Duke
    assert ("duty.neglected", duke) in [(k, x) for k, x, _d, _e in _said(w, "drill")]
    head, captain = _holder(w, "off_confessor"), world_q.hold_force(w, church).subject
    assert [(k, x, d.to) for k, x, d, _e in _said(w, "pay") if x == head] == [("duty.kept", head, captain)]
    w.log.append(Event(id="unpaid", kind=world_q.ARMY_UNPAID, changes=[], causes=["ROOT"], emitted_at=w.tick, observed=(Observation(church, f"{world_q.UNPAID_STEM}first", 1),)))
    (kind, who, duty, e), = [x for x in _said(w, "pay") if x[1] == head]
    assert kind == "duty.neglected" and epistemic.told_of(w, e) == {head, captain}
