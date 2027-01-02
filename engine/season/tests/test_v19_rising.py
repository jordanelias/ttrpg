"""v19 RISING: a town whose plea was refused may stop answering its lord, who then raises no soldiers, takes nothing and gives its people no orders there until they grant what it asked."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.requires import Observation
from ..state.gate import may_levy
from ..decision.options import opening_set
from ..loop.driver import SeasonDriver
from ..queries import world_q as W
from ..state.carriers import Act, Event, View
from ..state.ids import ROOT
from .test_v19_plea import PLEADERS, _answers, _plead, _run


def test_a_town_asks_is_refused_and_refuses_and_its_lord_is_shut_out_until_they_grant():
    """game-state. By hand on world 0. CONTROL: before the refusal the town's doors are open, and a granted town is open again."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = PLEADERS[0]
    lord = _plead(w, d, pid, "pet0")
    town = W.settlement_at(w, W.containing_rung_of(w.persons[pid]))
    faction = next(f for t in w.persons[lord].tenures if t.kind == "hold" and t.object in w.offices and (f := W.seat_faction(w, t.object)))
    assert W.petitions_unmet(w, w.persons[pid]) == () and not W.risen(w, town)

    no = _answers(w, lord, "pet0")["evade / defy"]
    _run(w, d, Act(id="no", actor=lord, verb="evade / defy", payload=dict(no.operands)))
    assert W.petitions_unmet(w, w.persons[pid]) == ("pet0",)
    mine = _answers_rise(w, pid)
    assert mine is not None, "the refused town is offered its own refusal"
    kinds = _run(w, d, Act(id="rise", actor=pid, verb="evade / defy", payload=dict(mine.operands)))
    assert "town.refused" in kinds, kinds
    assert W.risen(w, town) and W.petitions_unmet(w, w.persons[pid]) == (), "one rising for a grievance"
    assert [(t, a[:1]) for t, a, _ in W.shut_heard(w, w.persons[lord])] == [(town, tuple(w.records["pet0"].subject_matter["asks"][:1]))], "the lord sees the town and what it asked"
    assert W.shut_to(w, town, faction), "the lord's army lives there: soldiers at home hold nothing against their own people"
    held = [c for c in w.persons if w.persons[c].is_cohort and W.settlement_at(w, W.containing_rung_of(w.persons[c])) == town]
    seats = [t.object for t in w.persons[lord].tenures if t.kind == "hold" and t.object in w.offices]
    assert held and not any(may_levy(w, lord, s, c, faction) for s in seats for c in held), "no soldiers are raised there"
    assert not any(W.commands(w, lord, s, c) for s in seats for c in held), "nor its people given orders"

    assert W.march_reasons(w, w.persons[lord])[town] == "rising", "they are offered the march that would hold it, and it is no war"
    w.acts.append(Act(id="m", actor=lord, verb="march", payload={"subject": town}))
    w.log.append(Event(id="marched", kind="army.arrived", changes=[], causes=["m"], emitted_at=w.tick))
    assert not W.shut_to(w, town, faction), "an army marched there holds it"

    # fed now and no ending logged: over two seasons after it rose
    now = w.tick
    assert W._standing_hunger(w, town) is None and W.hunger(w, town)[0] == "fed"
    w.tick = now + 2
    assert not W.risen(w, town), "its cause has been gone two seasons"
    # the same town with nothing to eat: no ending is logged here either, and it goes on refusing
    larders = {r: dict(g.stores or {}) for r, g in w.rungs.items()}      # other towns' stores feed it too
    for r in larders:
        (w.rungs[r].stores or {}).clear()
    w.discard_caches()
    w.tick = now + 3
    assert W.risen(w, town), "still hungry after three seasons"
    for r, stores in larders.items():
        if stores:
            w.rungs[r].stores.update(stores)
    w.discard_caches()
    # fed for two seasons, then hungry again: that rising is over, and the new hunger does not revive it
    w.log.append(Event(id="fed", kind="hunger.ended", changes=[], causes=[ROOT], emitted_at=now, observed=(Observation(town, "hunger", "fed"),)))
    w.log.append(Event(id="again", kind="hunger.began", changes=[], causes=[ROOT], emitted_at=now + 4, observed=(Observation(town, "hunger", "starving"),)))
    w.tick = now + 4
    assert not W.risen(w, town), "a later hunger is not the old rising"
    w = build_realm(0)
    d = SeasonDriver(w)
    lord = _plead(w, d, pid, "pet0")
    _run(w, d, Act(id="no", actor=lord, verb="evade / defy", payload=dict(_answers(w, lord, "pet0")["evade / defy"].operands)))
    _run(w, d, Act(id="rise", actor=pid, verb="evade / defy", payload=dict(_answers_rise(w, pid).operands)))
    assert W.shut_to(w, town, faction) and not W.shut_to(w, town, next(f for f in (W.faction_holding(w, p) for p in w.persons) if f not in (None, faction))), "no other faction is shut out"

    # the lord takes the no back: the order that grants it is not blocked by the closed doors
    give = _answers(w, lord, "pet0")["issue"]
    assert not any(W.commands(w, lord, s, pid) for s in seats), "the order that answers them is the one exception"
    assert "plea.granted" in _run(w, d, Act(id="yes", actor=lord, verb="issue", via=give.operands["via"], payload=dict(give.operands)))
    assert not W.risen(w, town), "granting what it asked ends the rising"
    # and that old grant answers no later wrong
    w.log.append(Event(id="riot2", kind="town.refused", changes=[], causes=[ROOT], emitted_at=w.tick + 9, observed=(Observation(town, W.ROSE_PREDICATE, "pet0"),)))
    w.tick += 9
    assert W.risen(w, town)


def _answers_rise(w, pid):
    p = w.persons[pid]
    for q in W.questions_for(w, p):
        for c in opening_set(p, View(pid, [], w.fixtures.get("view_k"), q), q, w.fixtures):
            if (c.operands or {}).get("rise"):
                return c
    return None
