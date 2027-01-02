"""`harness/matters.py`: a count, a case and an appointment told with their names, and everything done over one post as one matter (ED-WR-0132)."""
from __future__ import annotations

from types import SimpleNamespace

from ..data import content
from ..harness import chronicle as CH
from ..harness import matters as M
from ..harness import whole_view as V
from ..harness.act_render import Words
from ..state.carriers import Act, Record, Said, Tenure
from .test_motion import BACKER, BRINGER, HOLDER, SEAT, SUPERIOR, THIRD, VIA, _bring_motion, _fold, _plot, _to_the_count
from .test_u7_remit import PARTY, _determine, _judge_no_ruler, _open, _world
from .test_u7_remit import _fold as _court


def _told(w):
    words = Words(w, CH.telling(), {})
    acts, item_of = V._acts(w, words)
    return words, acts, M.matters(words, item_of, {k: a["season"] for k, a in acts.items()})


def test_an_attempt_on_a_post_is_told_as_one_matter_with_who_moved_it_who_voted_and_how_it_ended():
    """game-state. A plot, its motion, the count and the loss of the post are one matter in that order; the count names its mover and every voter, whoever counted; nobody reading with one character's eyes is told."""
    w, _ = _plot(third=True)
    d, _ = _bring_motion(w)
    _to_the_count(d, w)
    _fold(w, Act("a_strip", SUPERIOR, "revoke", payload={"subject": SEAT}, via=VIA, day=1))
    words, acts, matters = _told(w)
    (one,) = [m for m in matters if m["kind"] == "post" and m["who"][0] == HOLDER]
    kinds = [acts[k]["text"] for k in one["steps"]]
    name = words.name
    assert f"{name(BRINGER)} moved that {name(HOLDER)} be unseated from {name(SEAT)}" == kinds[0]
    count = next(k for k in one["steps"] if "carried" in acts[k]["text"])
    assert acts[count]["text"] == f"The motion of {name(BRINGER)} on taking {name(SEAT)} from {name(HOLDER)} carried, 3 for and 0 against"
    told = dict(acts[count]["told"])
    assert [x for x, _, _ in told["mover"]] == [BRINGER] and {x for x, _, _ in told["for"]} == {BRINGER, BACKER, THIRD} and told["against"] == []
    assert kinds[-1] == f"{name(SUPERIOR)} stripped {name(HOLDER)} of {name(SEAT)}" and not one["open"]
    act = next(a for a in w.acts._acts if a.id == count)
    assert "for and" not in Words(w, CH.telling(), {}, w.persons[BACKER]).act(act, "motion.carried"), "a player's page was told how everybody voted"


def test_an_attempt_is_over_when_its_motion_fails_and_a_case_when_it_is_judged():
    """game-state. A count that fails ends the plot, and the matter with it; a case judged with nothing entered on its file holds its judgment and is not still open."""
    w, _ = _plot(sworn=3)
    d, _ = _bring_motion(w)
    assert next(m for m in _told(w)[2] if m["who"][0] == HOLDER)["open"]
    _to_the_count(d, w)
    _, acts, matters = _told(w)
    (one,) = [m for m in matters if m["who"][0] == HOLDER]
    assert "failed" in acts[one["steps"][-1]]["text"] and not one["open"]
    w, d = _world()
    _judge_no_ruler(w)
    _court(w, d, _open("oc", said=Said(PARTY, "record.forged", True, 100, ())))
    assert [m["open"] for m in _told(w)[2] if m["kind"] == "case"] == [True]
    _court(w, d, _determine("dt", hearing=next(r.id for r in w.records.values() if r.kind == "case")))      # as a judge in play names the file
    ends = [e.kind for e in w.log if e.kind in M.ENDED]
    (case,) = [m for m in _told(w)[2] if m["kind"] == "case"]
    assert ends and case["open"] == (ends == ["matter.undetermined"]) and "dt" in case["steps"]


def test_an_appointment_says_what_ties_it_brings_and_a_judgment_what_bound_the_judge():
    """game-state. Somebody given a post is told with their tie to whoever gave it, as it stood that season and not after; a judge sworn to the one accused is said to be."""
    w, _ = _plot()
    seat = next(o for o in sorted(w.offices) if o != SEAT and any(t.object == o and t.live for t in w.seat_holds(SUPERIOR)))
    w.add_tenure(Tenure("t_oath", BACKER, seat, "oblige", since=w.tick))
    w.add_tenure(Tenure("t_late", BACKER, THIRD, "tie", since=w.tick + 1))
    words = Words(w, CH.telling(), {})
    now, later = Act("a_now", BACKER, "speak"), Act("a_later", BACKER, "speak")
    words.events_of(now)                                                      # read, then two acts put in by hand: this season's, and the next one's
    words._opened.update({a.id: [SimpleNamespace(emitted_at=w.tick + n)] for n, a in enumerate((now, later))})
    assert ("sworn", SUPERIOR) in M.ties(words, BACKER, now) and ("friend", THIRD) not in M.ties(words, BACKER, now) and ("friend", THIRD) in M.ties(words, BACKER, later)
    w.records["rec:file"] = Record("rec:file", w.offices[SEAT].rung, "case", subject_matter={"terms": SUPERIOR, "charge": {"subject": SUPERIOR, "predicate": "record.forged", "value": True, "confidence": 90, "chain": (THIRD,),
                                   "pairing": None, "touched": None, "as_of": (0, 1)}, "arrangement": "legal_trial", "accuser": BRINGER, "offence": "forgery"})
    words = Words(w, CH.telling(), {})
    judged = Act("a_judge", BACKER, "determine", payload={"subject": SUPERIOR, "hearing": "rec:file"})
    assert M.sentence(words, judged, "matter.dismissed") == f"{words.name(BACKER)} threw out the case against {words.name(SUPERIOR)}, charged with forgery"
    told = dict(M.facts(words, judged, {"matter.dismissed"}))
    assert [x for x, _, _ in told["bound"]] == [SUPERIOR] and [x for x, _, _ in told["accuser"]] == [BRINGER] and [x for x, _, _ in told["word"]] == [THIRD]
    assert all(f"offence_{o.id}" in CH.telling().matters for o in content.offences()), "an offence with no words"
