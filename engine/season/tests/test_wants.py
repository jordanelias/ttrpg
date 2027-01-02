"""v19 WANTS, ED-IN-0656: what each person wants: whoever it turns on is known to them, it weighs for whoever can give it and against whoever stands in the way, it opens their season, and won or given up
it gives way to the next; an aim that came with an office ends with it, and a seat taken from them is felt toward whoever has it.
Lane: season_loop (builds the realm and reads what a person wants and is asked)."""
from __future__ import annotations

import dataclasses

from ..boot.realm import build_realm
from ..data import goals
from ..decision import choose
from ..harness import scenarios
from ..queries import want_q, world_q
from ..queries.person_q import known_persons
from ..state.carriers import Claim, Tenure


def _wants(w, pid):
    return [a for a in world_q.ambitions(w, w.persons[pid]) if goals.want(a, w.fixtures) is not None]


def _with_three(w):
    """Somebody with three wants the game could bring about: `(person, their Propositions' ids)`."""
    mine: dict = {}
    for x in w.fixtures.get("own_wants"):
        if x.thing or x.done:
            mine.setdefault(x.holder, []).append(x.prop)
    return next((w.persons[pid], props) for pid, props in sorted(mine.items()) if len(props) >= 3 and all(want_q.state(w.persons[pid], goals.want(a, w.fixtures)) == "open" for a in props))


def _hears(p, subject, predicate, value=True, when=0):
    p.ledger.append(Claim(f"c_t_{p.id}_{subject}_{predicate}", p.id, subject, predicate, value, when, "told_by", 100, "own", 0))


def test_whoever_stands_in_a_want_is_known_to_its_holder_and_nothing_is_won_at_the_start():
    w = build_realm(0)
    checked = 0
    for x in w.fixtures.get("own_wants"):
        p = w.persons[x.holder]
        named = {y for y in (x.about, x.whose, *x.gives, *x.against, *(x.done or ())) if y in w.persons} - {p.id}
        assert named <= set(known_persons(p.ledger, p.id)), (p.name, x.text, named - set(known_persons(p.ledger, p.id)))
        assert want_q.state(p, x) == "open", (p.name, x.text)
        checked += 1
    assert checked >= 150 and all(len(_wants(w, p)) <= 2 for p in w.persons), "a person opens with more than two wants of their own"
    assert not [p for p in w.persons if scenarios.met_ambitions(w, p)], "something is won before the first turn"


def test_a_want_won_or_given_up_makes_way_for_the_next():
    w = build_realm(0)
    p, (one, two, three) = _with_three(w)
    assert _wants(w, p.id) == [one, two]
    next(t for t in p.tenures if t.kind == "commit" and t.object == one).until = w.tick      # given up
    w.discard_caches()
    assert _wants(w, p.id) == [two, three]
    won = build_realm(0)
    duke = won.persons["p_npc_052"]
    crown = next(x for x in won.fixtures.get("own_wants") if x.holder == duke.id and x.thing == "off_king")
    duchess = "p_npc_050"
    _hears(duke, "off_king", "held_by", duchess, when=won.tick + 1)
    assert want_q.state(duke, crown) == "open", "another's taking the seat is not their winning it"
    won.add_tenure(Tenure("t_crowned", duke.id, "off_king", "hold", won.tick))
    won.discard_caches()
    assert want_q.state(duke, crown) == "met" and crown not in [way.want for way in want_q.live(duke, won.fixtures)]


def test_a_life_is_fulfilled_when_nothing_is_left_to_win_and_not_at_the_first_small_thing():
    w = build_realm(0)
    p, props = _with_three(w)
    first = goals.want(props[0], w.fixtures)
    others = [x for x in w.fixtures.get("own_wants") if x.holder == p.id and x.prop != first.prop]
    done = goals.a_want({"text": "a small thing", "how": "done", "done": {"kind": "site.built", "by": p.id}}, 1, p.id, lambda x: x)
    w.fixtures = w.fixtures.sweep("own_wants", tuple(x for x in w.fixtures.get("own_wants") if x.prop != first.prop) + (dataclasses.replace(done, prop=first.prop),))
    _hears(p, p.id, "site.built", when=w.tick)
    assert want_q.state(p, goals.want(first.prop, w.fixtures)) == "met" and scenarios.life_ending(w, p.id, 5) is None, "a life ended at the first thing won"
    for x in others:
        for t in p.tenures:
            if t.object == x.prop:
                t.until = w.tick
    w.discard_caches()
    assert scenarios.life_ending(w, p.id, 5) == "fulfilled"


def test_their_own_want_opens_the_season_and_not_every_turn_after():
    w = build_realm(0)
    opened = later = held = 0
    for pid in sorted(w.persons):
        p = w.persons[pid]
        if not _wants(w, pid):
            continue
        first = world_q.questions_for(w, p)
        after = world_q.questions_for(w, p, (w.tick, 1))
        held += 1
        opened += first[0].about in _wants(w, pid)
        assert first[0].about in _wants(w, pid) or first[0].mandatory, (p.name, first[0].id)      # only a question they may not pass over goes first
        later += bool(after) and after[0].about in _wants(w, pid)
    assert held >= 40 and opened >= held // 2 and later < opened, (held, opened, later)
    x = goals.want(_with_three(w)[1][0], w.fixtures)
    other = w.persons["p_npc_002"]                                # their own want let go, another's taken up
    for t in [t for t in other.tenures if t.kind == "commit" and goals.want(t.object, w.fixtures)]:
        t.until = w.tick
    w.add_tenure(Tenure("t_taken_up", other.id, x.prop, "commit", w.tick))
    w.discard_caches()
    assert x.holder != other.id and world_q.questions_for(w, other)[0].about != x.prop, "a want taken up from another opened the season like their own"


def test_whoever_stands_in_the_way_and_whoever_can_give_it_weigh_one_act_opposite_ways():
    w = build_realm(0)
    x = next(r for r in w.fixtures.get("own_wants") if r.how == "get" and r.gives and r.gives[0] in w.persons and r.against and r.against[0] in w.persons and any(way.want == r for way in want_q.live(w.persons[r.holder], w.fixtures)))
    p = w.persons[x.holder]
    alone = w.fixtures.sweep("own_wants", (x,))
    toward = lambda whom: choose.want_term(p, choose.Candidate("tie", whom, {}), alone, {}, None)
    assert toward(x.against[0]) < 0 < toward(x.gives[0])


def test_an_aim_of_an_office_ends_with_it_and_the_seat_is_felt_toward_who_took_it():
    w = build_realm(0)
    pid, aim, seat = next((pid, a, t) for pid in sorted(w.persons) for a in world_q.ambitions(w, w.persons[pid])
                          if (g := goals.goal(a, w.fixtures)) is not None and g.org_kind in ("seat", "body")
                          for t in w.persons[pid].tenures
                          if t.kind == "hold" and t.live and t.object in w.offices and g.org in (t.object, w.offices[t.object].body))
    p = w.persons[pid]
    other = next(o for o in sorted(w.persons) if o != pid and not w.persons[o].is_cohort and not w.seat_holds(o))
    for t in [t for t in p.tenures if t.kind == "hold" and t.live and t.object in w.offices]:
        t.until = w.tick
    w.add_tenure(Tenure("t_taken", other, seat.object, "hold", w.tick))
    w.discard_caches()
    assert aim not in world_q.ambitions(w, p)
    _hears(p, seat.object, "held_by", other)
    head = world_q.questions_for(w, p, (w.tick, 1))[0]
    assert (other, "supplanted") in head.occasions, head.occasions
