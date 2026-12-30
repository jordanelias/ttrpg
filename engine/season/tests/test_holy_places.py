"""v19 HOLY PLACES with PARISH: the church put to use and the old faith's shrines. Every test reads the built realm and drives the real fold.

What it observes: the shrines and the empty priest posts at the build; the head raising a LOCAL to one; a priest's sermon moving one crowd of a two-crowd town one step, never
past a shrine that stands open and never a town of one crowd; a town's crowd tended only by the Church's man; a shrine shut and pulled down by whoever holds the ground, with the
old faith's people there holding it against them.
"""

from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..data.rosters import church_creed, church_faction, old_faith
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as q
from ..state.carriers import Act

_HEAD = "off_confessor"


def _world():
    w = build_realm(0)
    d = SeasonDriver(w)
    return w, d


def _fold(w, d, *acts):
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return out


def _holder(w, office):
    return next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == office)


def _move(w, who, rung):
    for t in w.tenures:
        if t.kind == "contain" and t.live and t.subject == who:
            t.object = rung
    w.discard_caches()


def _towns(w, crowds):
    return [t for t in sorted(w.rungs) if w.rungs[t].kind == "settlement" and q.church_in(w, t) and len(q.townspeople(w, t)) >= crowds]


def test_the_build_stands_shrines_where_the_old_faith_stands_and_leaves_the_priest_posts_empty():
    w = build_realm(0)
    shrines = [s for s in w.sites.values() if s.kind == "shrine"]
    assert len(shrines) >= 3
    old = old_faith()
    assert all(any(old in q.stands_for(p, "stands") for p in q.townspeople(w, s.rung)) for s in shrines)
    lands = {r for s in w.sites.values() if s.kind == "worship" for r in q.ancestry(w, s.rung) if w.rungs[r].kind == "territory"}
    posts = [o for o in w.offices if o.startswith("off_priest_")]
    assert len(posts) == len(lands) >= 10
    assert not any(t.kind == "hold" and t.live and t.object in posts for t in w.tenures), "none appears unraised"


def test_the_head_raises_only_a_local_to_a_priest_post():
    w, d = _world()
    head = _holder(w, _HEAD)
    posts = sorted(o for o in w.offices if o.startswith("off_priest_"))
    assert set(q.vacancies(w, w.persons[head])) >= set(posts)
    homes = q.residence_of(w)
    post, local = next((p, x) for p in posts for x in sorted(w.persons) if not w.persons[x].is_cohort and x != head
                       and x in homes and w.offices[p].rung in q.ancestry(w, homes[x]))
    stranger = next(x for x in sorted(w.persons) if not w.persons[x].is_cohort and x in homes and w.offices[post].rung not in q.ancestry(w, homes[x]))
    out = _fold(w, d, Act("c0", head, "confer", payload={"subject": post, "to": stranger}, via=_HEAD))
    assert [e.kind for e in out] == ["confer.bad_conferee"]
    _fold(w, d, Act("c1", head, "confer", payload={"subject": post, "to": local}, via=_HEAD))
    assert _holder(w, post) == local


def _sermons(w, d, priest, crowd, n, key):
    """`n` sermons at one crowd, each in a season of its own; the won ones."""
    won = 0
    for i in range(n):
        w.tick += 1
        out = _fold(w, d, Act(f"{key}{i}", priest, "argue", payload={"subject": church_faction(), "to": crowd}))
        won += any(e.kind == "argument.won" for e in out)
    return won


def test_a_sermon_moves_one_crowd_one_step_never_a_whole_town():
    w, d = _world()
    town = next(t for t in _towns(w, 2) if q.shrine_open(w, t))
    priest = _holder(w, "off_cardinal_fortitude")
    _move(w, priest, town)
    old, faith = old_faith(), church_creed()
    crowd = next(p for p in q.townspeople(w, town) if old in q.stands_for(p, "stands"))
    other = [p for p in q.townspeople(w, town) if p is not crowd]
    crowd.conviction = {**crowd.conviction, faith: 1, old: 4}
    others = [dict(p.conviction) for p in other]
    first = None
    for i in range(30):
        w.tick += 1
        before = dict(crowd.conviction)
        _fold(w, d, Act(f"s{i}", priest, "argue", payload={"subject": church_faction(), "to": crowd.id}))
        step = {a: crowd.conviction[a] - before.get(a, 0) for a in crowd.conviction if crowd.conviction[a] != before.get(a, 0)}
        assert step in ({}, {faith: 1}), step        # the shrine stands open: the old faith is not worn down
        first = first or step
    assert first == {faith: 1}
    second = other[0]                                # one crowd of a town a season: after this season's sermon moved one, none moves the other
    second.conviction = {**second.conviction, faith: 1}
    crowd.conviction = {**crowd.conviction, faith: 1}
    w.tick += 1
    for i in range(30):
        _fold(w, d, Act(f"u{i}", priest, "argue", payload={"subject": church_faction(), "to": crowd.id}))
        if crowd.conviction[faith] == 2:
            break
    for i in range(30):
        _fold(w, d, Act(f"v{i}", priest, "argue", payload={"subject": church_faction(), "to": second.id}))
    assert crowd.conviction[faith] == 2 and second.conviction[faith] == 1
    second.conviction = others[0]
    crowd.conviction = {**crowd.conviction, faith: 2}
    assert crowd.conviction[old] == 4
    assert [dict(p.conviction) for p in other] == others
    for s in w.sites.values():                       # the shrine pulled down, the next won sermons wear the old faith down, one point each
        if s.kind == "shrine" and s.rung == town:
            s.condition = 0
    for i in range(30):
        w.tick += 1
        before = dict(crowd.conviction)
        _fold(w, d, Act(f"t{i}", priest, "argue", payload={"subject": church_faction(), "to": crowd.id}))
        assert sum(abs(crowd.conviction[a] - before[a]) for a in before) in (0, 1)
    assert crowd.conviction[old] < 4


def test_a_town_of_one_crowd_and_a_layman_move_no_faith():
    w, d = _world()
    priest = _holder(w, "off_cardinal_fortitude")
    town = next(t for t in _towns(w, 1) if len(q.townspeople(w, t)) == 1)
    _move(w, priest, town)
    crowd = q.townspeople(w, town)[0]
    crowd.conviction = {**crowd.conviction, church_creed(): 1}
    assert _sermons(w, d, priest, crowd.id, 30, "o") > 0
    assert crowd.conviction[church_creed()] == 1
    town2 = _towns(w, 2)[0]
    layman = next(x for x in sorted(w.persons) if not w.persons[x].is_cohort and not q.serves_church(w, x))
    _move(w, layman, town2)
    crowd2 = q.townspeople(w, town2)[0]
    crowd2.conviction = {**crowd2.conviction, church_creed(): 1}
    _sermons(w, d, layman, crowd2.id, 30, "l")
    assert crowd2.conviction[church_creed()] == 1


def test_only_the_church_tends_a_towns_crowd():
    w, d = _world()
    town = _towns(w, 1)[0]
    priest = _holder(w, "off_cardinal_fortitude")
    _move(w, priest, town)
    crowd = q.townspeople(w, town)[0]
    layman = next(x for x in sorted(w.persons) if not w.persons[x].is_cohort and not q.serves_church(w, x))
    _move(w, layman, q.place_of(w, crowd.id))
    crowd.body = 100
    outs = [_fold(w, d, Act(f"n{i}", layman, "tend", payload={"subject": crowd.id})) for i in range(6)]
    assert crowd.body == 100 and not any(e.kind == "body.tended" for o in outs for e in o)
    for i in range(12):
        _fold(w, d, Act(f"p{i}", priest, "tend", payload={"subject": crowd.id}))
    assert crowd.body > 100


def test_the_holder_of_the_ground_shuts_and_pulls_down_a_shrine_and_answers_for_it():
    w, d = _world()
    shrine = next(s for s in w.sites.values() if s.kind == "shrine")
    town = shrine.rung
    holder = next(x for x in sorted(w.persons) if q.holds_ground(w, x, town))
    other = next(x for x in sorted(w.persons) if not w.persons[x].is_cohort and not q.holds_ground(w, x, town))
    faithful = [p for p in q.townspeople(w, town) if old_faith() in q.stands_for(p, "stands")]
    assert faithful and not any(s[0] == holder for p in faithful for s in p.stance)
    out = _fold(w, d, Act("h0", other, "pull_down", payload={"subject": shrine.id}))
    assert shrine.id in w.sites and [e.kind for e in out] == ["shrine.refused"]
    out = _fold(w, d, Act("h1", holder, "shut", payload={"subject": shrine.id}))
    assert "shrine.shut" in [e.kind for e in out]
    assert not q.shrine_open(w, town) and w.sites[shrine.id].condition > 0
    assert all(any(s[0] == holder and s[1] < 0 for s in p.stance) for p in faithful)
    out = _fold(w, d, Act("h2", holder, "pull_down", payload={"subject": shrine.id}))
    assert shrine.id not in w.sites and "shrine.pulled_down" in [e.kind for e in out]


def test_a_shrine_is_offered_only_to_a_holder_whose_creed_stands_against_it():
    w = build_realm(0)
    shrine = next(s for s in w.sites.values() if s.kind == "shrine")
    holder = next(w.persons[x] for x in sorted(w.persons) if q.holds_ground(w, x, shrine.rung))
    holder.conviction = {**holder.conviction, old_faith(): 0}
    assert shrine.id in q.shrines_held(w, holder)
    holder.conviction = {**holder.conviction, old_faith(): 5}
    assert q.shrines_held(w, holder) == ()
