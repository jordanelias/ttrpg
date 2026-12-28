"""v19 DECLINE (D5: *"they accept, refuse or take it away to think about"*): a paper read by post is refused by letter."""
from __future__ import annotations

import pytest

from ..data.days import WROTE
from ..data.rosters import PURSUIT_AXES
from ..data.verbs import align_kind
from ..epistemic import EVENT_REACH, STRIFE_REACH
from ..data.matrix import WriteClass
from ..loop.driver import mint_token
from ..queries.world_q import covenant_in_force, reach_query, terms_in_hand
from ..seam.contest import Resolution
from ..state.carriers import Act
from ..data.matrix import Step
from .test_in12_covenant import DUKE, OTHER, _accepts, _commits_formed, _draw, _move, _utter, _world, covenant_at_success, give_at_success  # noqa: F401
from .test_in10_record_operands import _formed

pytestmark = pytest.mark.usefixtures("give_at_success", "covenant_at_success")


def _noes(w, pid=OTHER):
    from ..queries.world_q import questions_for
    return [c for q in questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.verb == "evade / defy" and c.subject == "rec:cv_c"]


def test_a_paper_read_by_post_is_refused_by_letter_and_closed_for_both():
    """game-state. Offered beside his word; one written piece; the maker learns it; it asks no one again and binds nobody, a later word on the terms included, however full a ledger.
    CONTROL: a paper in his hand is torn up, not refused by letter."""
    w, d = _world()
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    assert _noes(w) == [], "a paper in his hand is answered by his word or torn up"

    w, d = _world()
    _move(w, OTHER, "R")
    pid = _utter(w, d)
    assert _draw(w, d, pid) == ["covenant.offered"]
    assert _noes(w) and _commits_formed(w, pid), "both answers are open to him"
    r = reach_query(w, w.persons[OTHER], {})("evade / defy", {"subject": "rec:cv_c"})
    assert (r.form, r.days, r.other) == (WROTE, 0, DUKE)
    w.records["rec:cv_c"].stages = [(-1, "due", "cv_c")]      # its stages run out: the offer stands, and so may the no
    act = Act(id="no", actor=OTHER, verb="evade / defy", payload={"subject": "rec:cv_c"}, form=WROTE)
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))     # through the contest: a no to an offer is not drawn
    w.log.extend(out)
    d.act_of.update((e.id, act) for e in out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert [e.kind for e in out][0] == "terms.declined"
    assert _accepts(w, d, pid) == ["commitment.refused"], "one season, one answer: no yes to what was just turned down"
    assert any(c.predicate == "terms.declined" and c.subject == "rec:cv_c" for c in w.persons[DUKE].ledger), "the maker was not told"
    # it is no defiance: those there and the maker know of it and no one else, and it is judged by nobody
    assert "terms.declined" not in {**EVENT_REACH, **STRIFE_REACH} and not any(align_kind("terms.declined", ax) for ax in PURSUIT_AXES)
    w.tick += 1
    w.fixtures = w.fixtures.sweep("ledger_cap", 4)      # most of what each holds goes; the no to a standing paper is not what goes
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert any(c.predicate == "terms.declined" and c.subject == "rec:cv_c" for c in w.persons[OTHER].ledger), "he forgot he refused"
    assert terms_in_hand(w, w.persons[OTHER]) == () and _noes(w) == []
    assert _accepts(w, d, pid) == ["commitment.made"]
    assert covenant_in_force(w, "rec:cv_c") == 0.0, "a refused paper bound"
