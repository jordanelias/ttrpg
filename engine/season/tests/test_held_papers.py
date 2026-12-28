"""HELD PAPERS (workplan v19 part 9): whoever holds a starting paper knows what it says, and can cite it."""
from __future__ import annotations

import dataclasses

from ..boot.realm import build_realm
from ..data import claims_seed
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import probes as P
from ..queries import world_q
from ..queries.person_q import content_value
from ..state.carriers import Claim, Question, Record, Tenure
from ._gov_fixtures import see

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


def test_a_paper_on_the_matter_in_hand_can_be_given_and_told_of_to_one_who_is_there():
    w = P.tiny_world()
    paper = Record("rec:p", "p_low", "dispensation", subject_matter={"terms": "Hh", "to": [], "at": None, "force": None})
    w.records[paper.id] = paper
    w.add_tenure(Tenure("t_p_hold", "p_low", paper.id, "hold", 0))
    holder = w.persons["p_low"]
    holder.ledger.append(Claim("c_p", "p_low", paper.id, TERMS, content_value(paper.subject_matter), 0, "firsthand", 90, "own"))
    see(w, "p_low", "p_mid", w.tick)
    w.discard_caches()
    q = Question("q_x", "claim_landed", ("Hh",), "c_x")
    offered = {(c.verb, dict(c.operands).get("to")) for c in opening_set(holder, assemble(holder, q, 12), q, w.fixtures) if c.subject == paper.id}
    assert {("give", "p_mid"), ("tell", "p_mid")} <= offered, offered
    other = Question("q_y", "claim_landed", ("p_high",), "c_y")
    assert not [c for c in opening_set(holder, assemble(holder, other, 12), other, w.fixtures) if c.subject == paper.id and c.verb in ("give", "tell")]


def test_a_paper_is_not_offered_to_the_one_it_names():
    w = P.tiny_world()
    paper = Record("rec:p", "p_low", "dispensation", subject_matter={"terms": "p_mid", "to": [], "at": None, "force": None})
    w.records[paper.id] = paper
    w.add_tenure(Tenure("t_p_hold", "p_low", paper.id, "hold", 0))
    holder = w.persons["p_low"]
    holder.ledger.append(Claim("c_p", "p_low", paper.id, TERMS, content_value(paper.subject_matter), 0, "firsthand", 90, "own"))
    see(w, "p_low", "p_mid", w.tick)
    see(w, "p_low", "p_high", w.tick)
    w.discard_caches()
    q = Question("q_z", "claim_landed", ("p_mid",), "c_z")
    to = {dict(c.operands).get("to") for c in opening_set(holder, assemble(holder, q, 12), q, w.fixtures) if c.subject == paper.id and c.verb in ("give", "tell")}
    assert "p_high" in to and "p_mid" not in to, to
