"""FORGERY (workplan v19): a forgery is made for a use, costs a written piece, and is handed over in passing."""
from __future__ import annotations

from ..data.days import DRAFT, SMALL
from ..decision.choose import pack_scenes
from ..decision.budget import Allowance
from ..harness import probes as P
from ..queries import world_q
from ..state.carriers import Candidate


def _packed(wrote):
    w = P.tiny_world()
    p = w.persons["p_low"]
    forge = Candidate("forge", "rec:x", {"subject": "rec:x", "to": "p_mid", "show": "p_high"})
    reach = world_q.reach_query(w, p, {})
    allow = Allowance(5, wrote=wrote, day=1, last=18, end=90, reach=reach, done=lambda *a: False)
    scenes = pack_scenes(p, [forge], allow, w.fixtures, lambda pid, verb, key: f"a_{verb}")
    return [a for s in scenes for a in s.acts], scenes


def test_a_forgery_spends_a_written_piece_and_is_slipped_to_the_person_it_is_for_without_a_meeting():
    acts, scenes = _packed(1)
    assert [(a.verb, a.form) for a in acts] == [("forge", DRAFT), ("give", SMALL)], acts
    assert acts[1].payload["subject"] == f"rec:{acts[0].id}" and acts[1].payload["to"] == "p_high"
    assert [s.days for s in scenes] == [0]
    assert sum(s.wrote for s in scenes) == 1 and not any(a.form == "met" for a in acts)


def test_with_no_written_piece_left_nobody_forges():
    assert _packed(0)[0] == []
