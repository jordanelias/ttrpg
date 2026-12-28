"""HELD PAPERS (workplan v19 part 9): whoever holds a starting paper knows what it says, and can cite it."""
from __future__ import annotations

import dataclasses

from ..boot.realm import build_realm
from ..data import claims_seed
from ..decision import assemble
from ..decision.options import opening_set
from ..queries import world_q
from ..queries.person_q import content_value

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


def test_the_holders_speech_on_what_a_paper_concerns_cites_the_paper():
    """A speech is made at a sitting, so the question is hand-built: the matter the duchy's title concerns, put to its holder."""
    w = build_realm(0)
    rid, holder = "rec:seed:title_varfell", w.persons["p_npc_052"]
    matter = w.records[rid].subject_matter["terms"]
    q = dataclasses.replace(world_q.questions_for(w, holder)[0], referents=(matter,), classes=((matter, "Matter"),), occasions=((rid, "citable"),))
    speeches = [c for c in opening_set(holder, assemble(holder, q, 12), q, w.fixtures) if c.verb == "speak"]
    assert any(rid in (dict(c.operands).get("cites") or ()) for c in speeches), speeches
