"""FORGERY (workplan v19): a forgery is made for a use, costs a written piece, and is handed over in passing."""
from __future__ import annotations

import dataclasses

from .. import decision
from ..data.days import DRAFT, SMALL
from ..decision import options
from ..decision.choose import pack_scenes
from ..decision.budget import Allowance
from ..harness import probes as P
from ..queries import world_q
from ..queries.person_q import content_value
from ..state.carriers import Candidate, Claim, View
from ._forgery_use import give_a_use
from .test_vm_mat_d_paper import _plant_paper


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


def test_a_forger_who_hands_the_copy_over_is_not_offered_the_same_lie_again():
    """Through a played season: the copy goes to another the day it is made, the maker still knows what they wrote, and the next offer on the same paper does not name the same person."""
    w = P.tiny_world()
    rid, content = _plant_paper(w, "dispensation", named="p_mid")
    give_a_use(w, "p_low", "p_high", "p_mid")
    p = w.persons["p_low"]
    p.ledger.append(Claim("c_paper", "p_low", rid, "content:dispensation", content_value(content), 0, "firsthand", 90, "own"))

    def offered():
        qs = world_q.questions_for(w, p)
        return {(c.operands["subject"], c.operands["to"]) for q in qs
                for c in decision.opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "forge"}
    assert (rid, "p_high") in offered(), "control: the lie is on offer before it is made"
    d = P.SeasonDriver(w)
    d.season(P.chooser(w, verbs=("forge",)), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    copies = [r for r in w.records if r != rid]
    assert copies and world_q.hold_force(w, copies[0]).subject != "p_low", "control: the copy was handed on"
    w.discard_caches()
    assert (rid, "p_high") not in offered()
    # and a copy that names its own maker is nothing they act on: neither its warrant nor its petition moves them once they know it for forged
    for kind, said, read in (("dispensation", (("terms", "p_mid"), ("to", ("p_low",)), ("warrant", True)), lambda: options.addressed_terms(p, "dispensation", w.tick)),
                             ("petition", (("terms", "p_mid"), ("to", ("p_low",))), lambda: world_q.petitions_held(w, p))):
        w.records[f"rec:{kind}"] = w.records[rid]
        p.ledger.append(Claim(f"c_{kind}", "p_low", f"rec:{kind}", f"content:{kind}", said, w.tick, "firsthand", 90, "own"))
        assert read() == ("p_mid",), (kind, "control: taken for genuine")
        p.ledger.append(Claim(f"f_{kind}", "p_low", f"rec:{kind}", "record.forged", True, w.tick, "firsthand", 90, "own", doer="p_low"))
        w.discard_caches()
        assert read() == (), kind
    w.records["rec:petition"] = dataclasses.replace(w.records[rid], id="rec:petition", kind="petition", subject_matter={"terms": "p_mid", "to": ("p_low",), "from": "p_mid"})
    assert world_q.petition_ignored_by(w, "rec:petition") is None, "they ignore no petition they know they wrote"
