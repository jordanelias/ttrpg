"""`harness/spans.py`, the span report: it reads a played world and changes nothing in it."""

from __future__ import annotations

from ..harness import spans as SPANS
from ..harness import storybar as SB
from ..queries import world_q

SEED, SEASONS, CAP = 0, 2, 10


def test_the_report_places_every_act_by_the_games_own_eras_and_strands_and_changes_nothing():
    w = SB.drive(SEED, SEASONS, "off", CAP)[0]
    before = (w.content_hash(), len(w.log))
    r = SPANS.report(w)
    pid = max(sorted(w.persons), key=lambda p: len(w.persons[p].ledger))
    theirs = SPANS.report(w, pid)
    assert (w.content_hash(), len(w.log)) == before

    assert len(r.acts) >= 50
    for aid in r.acts:
        where = r.falls_in(aid)
        assert len(where["era"]) == 1 and len(where["regime"]) == 1 and where["story"] == ()

    flows = world_q.flows_in(w)
    assert len(r.of("era")) == len(flows.eras)
    act_of = SPANS.CH._act_of(w)
    troubles = len(world_q.troubles(w))                 # the report's strife is the strands, then one span per standing or ended trouble
    strands = r.of("strife")[:len(r.of("strife")) - troubles]
    assert len(strands) == len(flows.strands) >= 1
    assert sorted(sorted(s.acts) for s in strands) == sorted(sorted({act_of[m.event].id for m in s.moves if m.event in act_of}) for s in flows.strands)
    assert r.of("arc") and all(s.people and s.length(r.last) >= 1 for s in r.of("arc"))
    acted = SPANS._Acts(w).tick
    assert all(acted[a] >= s.opened for s in r.of("arc") if s.place is None for a in s.acts)

    # one person's side holds only what they heard: fewer acts, their own strands, no other person's aim
    assert 0 < len(theirs.acts) < len(r.acts) and set(theirs.acts) <= set(r.acts)
    assert len(theirs.of("strife")) == len(world_q.flows_known(w, w.persons[pid]))
    assert all(s.people == {pid} for s in theirs.of("arc") if s.place is None)
    assert all(s.acts <= set(theirs.acts) for s in theirs.spans)
    assert all(doer is None or any(c.subject == doer for c in w.persons[pid].ledger) or doer == pid for doer, _said in theirs.heard_as.values())
