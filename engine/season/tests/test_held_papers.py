"""HELD PAPERS (workplan v19 part 9): whoever holds a paper knows what it says, and nobody learns it any other way."""
from __future__ import annotations

import dataclasses

from ..boot.realm import build_realm
from ..data import claims_seed
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import probes as P
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..queries.person_q import content_value
from ..state.carriers import Act, Record, Tenure
from .test_playable_inquiry import _look

TERMS = "content:dispensation"


def _read(w, pid, rid):
    return [c for c in w.persons[pid].ledger if (c.subject, c.predicate) == (rid, TERMS)]


def test_each_seeded_paper_is_known_to_its_holder_and_to_nobody_else():
    w = build_realm(0)
    checked = 0
    for claim in (c for c in claims_seed.claims() if c.record is not None and c.holders):
        rid = f"rec:seed:{claim.id}"
        holder = f"p_{claim.holders[0].lower().replace('-', '_')}"
        (held,) = _read(w, holder, rid)
        assert held.value == content_value(w.records[rid].subject_matter), rid
        assert [p for p in w.persons if _read(w, p, rid)] == [holder], rid
        checked += 1
    assert checked >= 6


def test_a_paper_handed_over_teaches_the_one_it_is_handed_to_and_not_that_it_was_forged():
    w = P.tiny_world()
    paper = Record("rec:p", "p_low", "dispensation", subject_matter={"terms": "Hh", "to": [], "at": None, "force": None}, forgery_quality=2)
    w.records[paper.id] = paper
    w.add_tenure(Tenure("t_p_hold", "p_low", paper.id, "hold", 0))
    _look(w, SeasonDriver(w), Act(id="g", actor="p_low", verb="give", payload={"subject": paper.id, "to": "p_mid"}), "Success")
    (learnt,) = _read(w, "p_mid", paper.id)
    assert learnt.value == content_value(paper.subject_matter)
    assert not any("forg" in str((c.predicate, c.value)) for c in w.persons["p_mid"].ledger)


def test_a_held_paper_is_filed_by_its_holder_in_a_speech_on_what_it_concerns():
    """A speech is made at a sitting, so the question is hand-built: the matter the duchy's title concerns, put to its holder."""
    w = build_realm(0)
    rid, holder = "rec:seed:title_varfell", w.persons["p_npc_052"]
    matter = w.records[rid].subject_matter["terms"]
    q = dataclasses.replace(world_q.questions_for(w, holder)[0], referents=(matter,), classes=((matter, "Matter"),), occasions=((rid, "citable"),))
    speeches = [c for c in opening_set(holder, assemble(holder, q, 12), q, w.fixtures) if c.verb == "speak"]
    assert any(rid in (dict(c.operands).get("cites") or ()) for c in speeches), speeches
