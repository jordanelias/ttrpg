"""H-206 -- A DEATH WRITTEN AT MATTER HAS A PLACE, SO IT IS WITNESSED.

THE DEFECT, MEASURED ON `build_realm(0)` BEFORE THE FIX (one seat-holder forced to a MATTER death,
one season, `fan_out_mode: all_five`): `person.died` found NO observer and 0 claims in any ledger named
the dead holder. `World.remove_person` takes him out of `w.persons` and closes every edge naming him in
the write that kills him; WITNESS runs after; an Event no act caused anchors on the removed person
(`state/attribution.py` tier 2), and `place_of` of a person is his LIVE `contain` edge -- gone. A death
at RESOLVE anchors on the killer, who is alive, so only the MATTER-written one was lost.

THE FIX under test is `world_q.event_place`: an Event about a person the world no longer holds is placed
where `remove_person` took him out, if that was the Event's own tick.

  * FALSIFIER -- a MATTER-written `person.died` for a seat-holder (`tiny_world`'s `p_high`, who holds
    `off_duke`) deposits claims naming him on every person standing where he stood, and on nobody
    elsewhere; each count is asserted to be at least one in the direction it must be (so a loop that
    found nobody cannot pass for "none out of reach").
  * CONTROL -- the same death written at RESOLVE by a killer (the real fold, the real `fight`) deposits
    EXACTLY what it deposited before the fix: the ledgers equal those of the same run with
    `event_place` put back to `place_of(w, anchor_of(w, e))`.
  * NARROW -- the dead man is still nowhere for `place_of` (a claim ABOUT him read by `reach` is not
    moved), and an Event of any other tick has no place for him.
  * H-129 -- a killer's later MATTER death chains to his own death, not his victim's.
"""
from __future__ import annotations

import functools

import pytest

from ..data.matrix import Step, WriteClass
from ..harness import probes as P
from ..loop import census
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.attribution import anchor_of
from ..state.carriers import Act, Event, Person, Rung, Tenure
from ..state.ids import ROOT

import pytest

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

HOLDER, OFFICE = "p_high", "off_duke"
_OLD_PLACE = lambda w, e, homes=None: world_q.place_of(w, anchor_of(w, e))       # `event_place` before H-206
NEAR, FAR = ("p_near",), ("p_low", "p_mid", "p_other", "p_king")     # S is where p_high stands


def _world():
    """`tiny_world` (p_high holds `off_duke` and stands at `S`), plus `p_near`, who also stands at `S`;
    the rest stand at `Hh` or `R`."""
    w = P.tiny_world()
    for rung in ("Hh", "S"):   # B18.04: a roster exists, so a person with no stocked weapon fights unarmed; the readings were made with the arming sword
        w.rungs[rung].stores = {"arms_sword": 1}
    w.persons["p_near"] = Person("p_near", "a neighbour")
    w.rungs["p_near"] = Rung("p_near", "person")
    w.add_tenure(Tenure("t_near_in", "p_near", "S", "contain", 0))
    w.add_tenure(Tenure("t_near_home", "p_near", "S", world_q.RESIDE_KIND, 0))
    assert world_q.home_of(w)[HOLDER] == "S" == world_q.home_of(w)["p_near"]
    return w


def _names_him(w, pid):
    """Claims in `pid`'s ledger about the dead holder or his office. (His closed `hold` is not a
    subject a claim can name: the edge left the store with its owner, and the Event does not list it.)"""
    return [c for c in w.persons[pid].ledger if c.subject in {HOLDER, OFFICE}]


def _die_at_matter(w):
    w.step = Step.MATTER
    w.write("exists", mint_token(w, WriteClass.MATTER), lambda: w.remove_person(HOLDER),
            record_kind="Person", fieldname="exists", driver="Event",
            emits="person.died", subject=HOLDER, causes=[ROOT])
    (ev,) = w._emitted_by_write
    return ev


def _witness(w, evs):
    SeasonDriver(w).witness(mint_token(w, WriteClass.INTERIOR), evs)


def test_h206_a_matter_death_is_witnessed_by_those_who_stood_there_and_nobody_else():
    w = _world()
    assert any(t.kind == "hold" and t.subject == HOLDER and t.object == OFFICE and t.live
               for t in w.tenures), "fixture: p_high does not hold off_duke"
    assert w.fixtures.get("fan_out_mode") == "all_five", "the shipped fan-out arm moved"
    ev = _die_at_matter(w)
    assert HOLDER not in w.persons and not any(t.live and OFFICE == t.object for t in w.tenures), (
        "fixture: the seat did not fall vacant")
    assert anchor_of(w, ev) == HOLDER and world_q.place_of(w, HOLDER) is None
    assert world_q.event_place(w, ev) == "S"

    _witness(w, [ev])

    near = {p: _names_him(w, p) for p in NEAR}
    far = {p: _names_him(w, p) for p in FAR}
    assert sum(len(v) for v in near.values()) >= 1, "no one standing at S holds a claim naming him"
    assert len(far) >= 1 and all(p in w.persons for p in far), "fixture: nobody stands elsewhere"
    assert sum(len(v) for v in far.values()) == 0, (
        f"a claim naming the dead holder reached persons elsewhere: {far}")


def test_h206_the_dead_man_is_still_nowhere_for_place_of_and_an_event_of_another_tick_has_no_place():
    w = _world()
    ev = _die_at_matter(w)
    assert world_q.place_of(w, HOLDER) is None, "`place_of` was widened; `reach` reads it about the dead"
    w.tick += 1
    assert world_q.event_place(w, ev) == "S", "the Event's own tick is the key, not the world's"
    later = Event(id="later", kind="body.changed", changes=ev.changes, causes=[ROOT],
                  emitted_at=ev.emitted_at + 1)
    assert world_q.event_place(w, later) is None, "an Event of another tick was placed"
    # THE GUARD `who not in self.persons`: the same id walks back in, and his old departure at that
    # tick is no longer an answer. (A person who never left, `p_near`, has no row to test it with.)
    assert w.departed_from(HOLDER, ev.emitted_at) == "S", "fixture: no departure recorded for the dead holder"
    census._individuate(w, HOLDER, "R")
    assert HOLDER in w.persons
    assert w.departed_from(HOLDER, ev.emitted_at) is None, (
        "a person back in the world was still reported as departed")


def test_h206_an_act_caused_event_of_the_dead_actor_in_the_dying_tick_is_not_placed():
    """THE NARROWING, from a measured move: without the actorless clause, the refusals of a victim's
    own acts later in the killing tick (anchored on him as ACTOR, tier 1) were placed and witnessed."""
    w = _world()
    _die_at_matter(w)
    act = Act(id="h206_ghost", actor=HOLDER, verb="speak", payload={})
    w.acts.append(act)
    ghost = Event(id="ghost_ev", kind="act.ineligible", changes=[], causes=[act.id],
                  emitted_at=w.tick)
    assert anchor_of(w, ghost) == HOLDER and w.departed_from(HOLDER, w.tick) == "S"
    assert world_q.event_place(w, ghost) is None, "an act-caused Event was placed at the death"


def _fight(i):
    """The real fold, the real `fight`: p_near fights p_high under `wound_harm_model = total` (a
    wound kills) as act `h206_<i>`. Returns the world and the Events if that act killed him and the killer lived, else None."""
    w = _world()
    w.step = Step.RESOLVE
    w.fixtures = w.fixtures.sweep("wound_harm_model", "total")
    d = SeasonDriver(w)
    md = w.fixtures.get("contest_max_depth")
    evs = d.resolve(mint_token(w, WriteClass.ACTS),
                    [Act(id=f"h206_{i}", actor="p_near", verb="fight", payload={"subject": HOLDER})], md)
    # v10 REM-31: `the body` defers to ENCOUNTER, so RESOLVE declares the fight and ENCOUNTER fights it; the
    # round's Events are both lists, in that order, as `SeasonDriver.season` assembles them.
    evs = evs + d.encounter(mint_token(w, WriteClass.ACTS), evs, md)
    if HOLDER in w.persons or "p_near" not in w.persons:   # he died AND the killer lived: a fight can fell both (the mortal draw), and the tests below need the killer alive
        return None
    for ev in evs:                      # `resolve` returns the Events; the caller logs them (as a barrier does)
        w.log.append(ev)
    return w, evs


@functools.lru_cache(maxsize=None)
def _killing_act_index(model_ids=range(40)):
    """The first act id that kills p_high, or None -- searched once per process, not once per test."""
    from ..seam.wrappers import combat as C
    if C.engine() is None:
        pytest.fail(f"personal_combat engine unavailable: {C.load_error()}")
    return next((i for i in model_ids if _fight(i) is not None), None)


def _fight_until_he_dies():
    """A fresh world and the Events of the first act id that kills him, or None if no id did."""
    i = _killing_act_index()
    return None if i is None else _fight(i)


def _ledgers(w):
    return {pid: sorted((c.subject, c.predicate, c.source, str(c.value)) for c in p.ledger)
            for pid, p in w.persons.items()}


def test_h206_control_a_death_at_resolve_by_a_killer_deposits_what_it_deposited_before(monkeypatch):
    got = _fight_until_he_dies()
    assert got is not None, "no act id in range killed p_high; the control would be vacuous"
    w, evs = got
    died = [e for e in evs if e.kind == "person.died"]
    assert died and anchor_of(w, died[0]) == "p_near", "fixture: the death is not anchored on the killer"
    w.step = Step.WITNESS
    _witness(w, evs)
    after = _ledgers(w)
    deposited = sum(len(v) for v in after.values())
    assert deposited >= 1, "the RESOLVE death deposited nothing; the equality below would be empty"

    monkeypatch.setattr(world_q, "event_place", _OLD_PLACE)
    w2, evs2 = _fight_until_he_dies()
    w2.step = Step.WITNESS
    _witness(w2, evs2)
    assert _ledgers(w2) == after, "the fix moved what a RESOLVE-written death deposits"


def test_h129_a_killer_who_later_dies_at_matter_chains_to_his_own_death_not_his_victims():
    """`last_emission_of("person.died", pid)` reads `anchor_of`, and a RESOLVE `person.died` anchors on
    the KILLER, so the killer's own later death at MATTER cited his victim's death as its cause. The
    death WRITTEN about him is the one to chain to, and he has none: `[ROOT]`."""
    got = _fight_until_he_dies()
    assert got is not None, "no act id in range killed p_high; the chain would be vacuous"
    w, evs = got
    victim_death = [e for e in evs if e.kind == "person.died"]
    assert victim_death and anchor_of(w, victim_death[0]) == "p_near", (
        "fixture: the victim's death is not anchored on the killer")
    w.step = Step.MATTER
    # R04.c2d B37.04: a spell kills only on a failing roll of a body under the top floor, and the death cites the body write that carries it
    w.fixtures = w.fixtures.sweep("illness_rate", 1.0).sweep("mortal_wound_ob", {**w.fixtures.get("mortal_wound_ob"), "spell": 99.0})
    w.persons["p_near"].body = 100
    out = SeasonDriver(w).matter(mint_token(w, WriteClass.MATTER), [])
    mine = [e for e in out if e.kind == "person.died" and any(c.subject == "p_near" for c in e.changes)]
    assert len(mine) == 1 and "p_near" not in w.persons, "the killer did not die of illness at MATTER"
    assert victim_death[0].id not in mine[0].causes and [e.kind for e in out if e.id in mine[0].causes] == ["body.changed"], (
        f"the killer's death cites {mine[0].causes}; his victim's death is {victim_death[0].id}")
