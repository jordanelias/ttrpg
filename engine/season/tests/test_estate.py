"""B37p.03 -- an estate passes by its heir's claim (CP-T10-07, AM-F-02).

`World.remove_person` records what a dead man held of a `rosters.yaml: estate_object_kinds` class (`World.estates`); `world_q.heir_of` names
the first living kinsman by `estate_heir_order`, read off the heir's own `kin` edge that closed at the death; `world_q.estates_named` offers him
the objects once he holds the death's claim; `succeed` on an estate object opens his `hold` for exactly that heir. Game state: `tiny_world`, a
real MATTER death, real folds (the claim's band pinned to Success, `seat_at_success`: the question is the fold, not the draw).
"""
from __future__ import annotations

import copy

import pytest

from ..data.matrix import Step, WriteClass
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..loop.matter import _die
from ..queries import world_q
from ..state.carriers import Act, Claim, Record, Tenure
from ._seat_at_success import seat_at_success  # noqa: F401  (the fixture; its reason is in its module)

DEAD, SPOUSE, CHILD, STRANGER = "p_high", "p_mid", "p_low", "p_other"     # the child's id sorts first, so an order-blind heir_of picks him
DEED, LAND = "r_deed", "S"


def _world():
    """`tiny_world`; the duke also holds a Record and the settlement's land, far from his family at the hearth; his wife and his son each own a
    `kin` edge naming him (what he is to them: `spouse`, `parent`). Then he dies at MATTER."""
    w = P.tiny_world()
    w.records[DEED] = Record(DEED, "S", "petition", subject_matter={"terms": DEED, "to": None, "from": "S"})
    for n, (sub, obj, kind, payload) in enumerate(((DEAD, DEED, "hold", None), (DEAD, LAND, "hold", None),
                                                   (SPOUSE, DEAD, "kin", "spouse"), (CHILD, DEAD, "kin", "parent"))):
        w.add_tenure(Tenure(f"t_estate_{n}", sub, obj, kind, since=0, payload=payload))
    w.step = Step.MATTER
    w._emitted_by_write = []
    _die(w, mint_token(w, WriteClass.MATTER), DEAD)
    assert DEAD not in w.persons
    return w


def _heard(w, who):
    w.persons[who].ledger.append(Claim(f"c_died_{who}", who, DEAD, "person.died", True, w.tick, "told_by", 1.0, "own", chain=(STRANGER,)))


def _claim(w, who, obj, n):
    w.step = Step.RESOLVE
    w.frozen = False
    out = SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [Act(id=f"est_{n}", actor=who, verb="succeed", payload={"subject": obj})],
                                  contest_max_depth=w.fixtures.get("contest_max_depth"))
    return [e.kind for e in out]


def _holder(w, obj):
    t = world_q.hold_force(w, obj)
    return t.subject if t else None


@pytest.mark.usefixtures("seat_at_success")
def test_an_estate_passes_to_the_spouse_by_her_claim_and_to_nobody_else():
    w = _world()
    assert w.estates == {DEAD: {"tick": w.tick, "objects": (LAND, "off_duke", DEED), "bound": (), "quarrel": None, "ties": w.estates[DEAD]["ties"]}}      # everything held is recorded (sorted), the seat too (v19: lands go with it)
    assert _holder(w, DEED) is None and _holder(w, LAND) is None                          # unclaimed is read: nobody holds them
    assert world_q.heir_of(w, DEAD, DEED) == SPOUSE == world_q.heir_of(w, DEAD, LAND)     # the spouse before the child
    assert world_q.heir_of(w, DEAD, "off_duke") == SPOUSE                                  # v19: family comes first for the seat too
    died = [e for e in w.log if e.kind == "person.died"]
    assert died and not any(c.subject in (DEED, LAND) for e in died for c in e.changes)   # the death's Event names no estate object
    assert world_q.estates_named(w, w.persons[SPOUSE]) == ()                              # far away: not offered before she hears
    _heard(w, SPOUSE)
    _heard(w, STRANGER)                                                                    # a man who knows of the death, but is no kin
    _heard(w, CHILD)
    assert world_q.estates_named(w, w.persons[SPOUSE]) == (LAND, DEED)
    assert world_q.estates_named(w, w.persons[STRANGER]) == () == world_q.estates_named(w, w.persons[CHILD])
    assert not any(c.subject in (DEED, LAND) for p in w.persons.values() for c in p.ledger)   # nobody holds a claim naming the Record
    qs = world_q.questions_for(w, w.persons[SPOUSE])
    assert any((DEED, "estate") in q.occasions and (DEED, "Record") in q.classes for q in qs), qs   # her question carries the Record as `estate`
    assert not any(DEED in dict(q.occasions) for q in world_q.questions_for(w, w.persons[STRANGER]))
    assert _claim(w, STRANGER, DEED, 1) == ["succession.refused"]                          # a non-kin's claim
    assert _claim(w, CHILD, DEED, 2) == ["succession.refused"]                             # the child, while the spouse lives
    assert _holder(w, DEED) is None
    kinds = _claim(w, SPOUSE, DEED, 3)
    assert "succession.claimed" in kinds and "succession.refused" not in kinds, kinds
    assert _holder(w, DEED) == SPOUSE and _holder(w, LAND) is None                         # the act opens what it names
    assert _claim(w, SPOUSE, DEED, 4) == ["succession.refused"]                            # held now: claimable no more
    assert world_q.estates_named(w, w.persons[SPOUSE]) == (LAND,)


def test_a_released_kin_edge_forfeits_and_the_next_heir_takes():
    w = P.tiny_world()
    w.records[DEED] = Record(DEED, "S", "petition", subject_matter={"terms": DEED, "to": None, "from": "S"})
    w.add_tenure(Tenure("t_e0", DEAD, DEED, "hold", since=0))
    w.add_tenure(Tenure("t_e1", SPOUSE, DEAD, "kin", since=0, payload="spouse", until=0))   # she divorced him before he died
    w.add_tenure(Tenure("t_e2", CHILD, DEAD, "kin", since=0, payload="parent"))
    w.tick = 1
    w.step = Step.MATTER
    w._emitted_by_write = []
    _die(w, mint_token(w, WriteClass.MATTER), DEAD)
    assert world_q.heir_of(w, DEAD, DEED) == CHILD


def test_the_estate_enters_the_hash_and_is_never_cleared():
    w = _world()
    bare = copy.deepcopy(w)
    bare.estates.clear()
    assert w.content_hash() != bare.content_hash()
    entry = dict(w.estates[DEAD])
    P._run(w, n=3, contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert w.tick >= 3 and w.estates[DEAD] == entry


def test_no_estate_kinds_writes_no_estate(monkeypatch):
    from ..state import world as W
    monkeypatch.setattr(W, "ESTATE_OBJECT_KINDS", frozenset())
    w = _world()
    assert not any(e["objects"] for e in w.estates.values()) and world_q.heir_of(w, DEAD, DEED) is None      # whose they were is still recorded
