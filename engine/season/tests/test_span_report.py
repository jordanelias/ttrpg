"""`harness/spans.py`, the span report: it reads a played world and changes nothing in it."""

from __future__ import annotations

from ..boot.realm import build_realm
from ..harness import spans as SPANS
from ..harness import storybar as SB
from ..queries import world_q
import pytest
from ._seat_at_success import war_at_will  # noqa: F401
from ._before_walls import before_the_walls  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

SEED, SEASONS, CAP = 4, 2, 20   # ED-SE-0098: a trouble must stand for the report to name one, and a fed realm has no hunger to be it. AIMS (v19): seed 4; at seed 0 the trouble was made by acts nobody wanted, and seeds 1 to 3 have none
HUNGRY = 3, 3, 10               # and here, its stores cut to a twentieth, towns starve: a trouble between no one, named by its place


@pytest.mark.usefixtures("before_the_walls", "war_at_will")        # its subject is the report; its world needs troubles to report, and no war is reached in two seasons by its own road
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
    strands = r.of("strife")
    rows = world_q.troubles(w)                                                  # the report adds one strife span per trouble to the strands'
    assert len(flows.strands) >= 1 and len(strands) == len(flows.strands) + len(rows)
    assert sorted(sorted(s.acts) for s in strands) == sorted([sorted({act_of[m.event].id for m in s.moves if m.event in act_of}) for s in flows.strands]
                                                             + [sorted({act_of[e].id for e in (t.opened, t.closed) if e in act_of}) for t in rows])
    assert rows and not any(s.name.endswith(": ") for s in strands)
    seed, seasons, cap = HUNGRY
    lean = build_realm(seed, cap)
    for rung in lean.rungs.values():       # the realm opens holding a year's food (v19 FIELDS), so no town starves in these seasons uncut
        rung.stores = {k: n // 20 for k, n in (rung.stores or {}).items()}
    starving = SB.drive(seed, seasons, "off", world=lean)[0]
    alone = [t for t in world_q.troubles(starving) if not t.sides]
    names = [s.name for s in SPANS.report(starving).of("strife")]
    assert alone and len(names) >= len(alone) and not any(n.endswith(": ") for n in names)      # a trouble between no one is named by its place
    assert r.of("arc") and all(s.people and s.length(r.last) >= 1 for s in r.of("arc"))
    acted = SPANS._Acts(w).tick
    assert all(acted[a] >= s.opened for s in r.of("arc") if s.place is None for a in s.acts)

    # one person's side holds only what they heard: fewer acts, their own strands, no other person's aim
    assert 0 < len(theirs.acts) < len(r.acts) and set(theirs.acts) <= set(r.acts)
    assert len(theirs.of("strife")) == len(world_q.flows_known(w, w.persons[pid]))
    assert all(s.people == {pid} for s in theirs.of("arc") if s.place is None)
    assert all(s.acts <= set(theirs.acts) for s in theirs.spans)
    # a doer is named only where that person's own claims of THAT act name them: who the claim is about, what it says, or whom a sighting saw
    held, named = {c.id: c for c in w.persons[pid].ledger}, {}
    for cid, a in SPANS.CH._deposited_from(w.log, act_of, held):
        named.setdefault(a.id, set()).update(x for x in (held[cid].subject, held[cid].value, getattr(held[cid].value, "who", None)) if isinstance(x, str))
    actor = {a.id: a.actor for a in act_of.values()}
    assert {d for d, _said in theirs.heard_as.values()} > {None}
    assert all(doer == (actor[a] if actor[a] == pid or actor[a] in named[a] else None) for a, (doer, _said) in theirs.heard_as.items())
