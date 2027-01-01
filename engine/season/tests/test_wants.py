"""v19 WANTS: each person's own want is about somebody or somewhere they know, weighs for or against, opens their season, can be met or lost
and gives way to their second; an aim that came with an office ends with it, and a seat taken from them is felt toward whoever has it.
Lane: season_loop (builds the realm and reads what a person wants and is asked)."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data import goals
from ..decision import choose
from ..harness import scenarios
from ..queries import world_q
from ..queries.person_q import known_persons, ledger_names
from ..state.carriers import Claim, Question, Tenure


def _wants(w, pid):
    return [a for a in world_q.ambitions(w, w.persons[pid]) if goals.want(a, w.fixtures) is not None]


def _first_of_two(w):
    """A want with a second behind it, about a person."""
    wants = {x.prop: x for x in w.fixtures.get("own_wants")}
    return next(x for x in wants.values() if x.about in w.persons and f"{x.prop}_2" in wants and x.met is None)


def _hears(p, subject, predicate, value=True, when=0):
    p.ledger.append(Claim(f"c_t_{p.id}_{subject}_{predicate}", p.id, subject, predicate, value, when, "told_by", 100, "own", 0))


def test_every_want_is_about_one_they_know_and_nothing_is_won_at_the_start():
    w = build_realm(0)
    checked = 0
    for x in w.fixtures.get("own_wants"):
        p = w.persons[x.holder]
        assert x.about in set(known_persons(p.ledger, p.id)) | set(ledger_names(p.ledger)) | set(world_q.ancestry(w, p.id)) or any(
            c.subject == x.about or c.value == x.about for c in p.ledger), (p.name, x.about)
        checked += 1
    assert checked >= 46 and all(len(_wants(w, p)) <= 1 for p in w.persons), "a person opens with more than one want of their own"
    assert not [p for p in w.persons if scenarios.met_ambitions(w, p)], "something is won before the first turn"


def test_a_want_lost_or_given_up_makes_way_for_the_second():
    w = build_realm(0)
    x = _first_of_two(w)
    p = w.persons[x.holder]
    assert _wants(w, p.id) == [x.prop]
    lost = build_realm(0)
    _hears(lost.persons[p.id], x.about, "exists:Person", False)
    assert f"{x.prop}_2" in _wants(lost, p.id) and world_q.aim_state(lost, lost.persons[p.id], lost.propositions[x.prop]) != "open"
    won = build_realm(0)
    s = next(r for r in won.fixtures.get("own_wants") if r.met is not None and r.about in won.persons)
    seeker = won.persons[s.holder]
    _hears(seeker, s.met, "held_by", s.about, when=won.tick + 1)
    assert world_q.want_state(seeker, s, won.fixtures) == "open", "another's taking the seat is not their winning it"
    _hears(seeker, s.met, "held_by", s.holder, when=won.tick + 2)
    assert world_q.want_state(seeker, s, won.fixtures) == "met"
    next(t for t in p.tenures if t.kind == "commit" and t.object == x.prop).until = w.tick      # released
    w.discard_caches()
    assert _wants(w, p.id) == [f"{x.prop}_2"]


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
        opened += first[0].about == _wants(w, pid)[0]
        assert first[0].about == _wants(w, pid)[0] or first[0].mandatory, (p.name, first[0].id)      # only a question they may not pass over goes first
        later += bool(after) and after[0].about == _wants(w, pid)[0]
    assert held >= 40 and opened >= held // 2 and later < opened, (held, opened, later)
    x = _first_of_two(w)
    other = w.persons["p_npc_002"]                                # their own want let go, another's taken up
    next(t for t in other.tenures if t.kind == "commit" and goals.want(t.object, w.fixtures)).until = w.tick
    w.add_tenure(Tenure("t_taken_up", other.id, x.prop, "commit", w.tick))
    w.discard_caches()
    assert x.holder != other.id and world_q.questions_for(w, other)[0].about != x.prop, "a want taken up from another opened the season like their own"


def test_a_want_for_and_a_want_against_weigh_one_act_opposite_ways():
    w = build_realm(0)
    x = next(r for r in w.fixtures.get("own_wants") if r.sign < 0 and r.about in w.persons)
    p = w.persons[x.holder]
    q = Question(f"q:need:{x.prop}", "need", (x.about,), x.prop)
    act = choose.Candidate("tie", x.about, {})
    against = choose.want_term(p, act, w.fixtures, {}, None, q)
    flipped = tuple(goals.Want(r.prop, r.holder, r.about, -r.sign, r.text, r.after, r.met) if r is x else r for r in w.fixtures.get("own_wants"))
    for_ = choose.want_term(p, act, w.fixtures.sweep("own_wants", flipped), {}, None, q)
    assert against < 0 < for_ and against == -for_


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
