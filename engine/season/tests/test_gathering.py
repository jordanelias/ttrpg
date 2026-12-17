"""v14 B51.11 (J-4; R-15, R-16; ED-IN-0408, `holonic` §22.4 clause 4): THE GATHERING. Lane: the season loop (`world_q.aggrieved_share` and the `gathering` term of
`questions_for` on a hand-built town, and one season of it).

Of the persons standing under one seat's purview, those whose OWN ledger holds its holder past `Fixtures gathering_join` are counted by weight; when they weigh at least
`gathering_band` of all under the seat and number at least `gathering_floor`, each counted person, and nobody else, carries the occasion `gathering`: the holder as a matter
to petition (`Complaint`) and the place to rise at (`Restive`, `riot_place`'s owner). Each test below goes red on one abuse of the exception the clause grants.
"""
from __future__ import annotations

import pytest

from dataclasses import replace

from ..boot.realm import place_person, seed_seat_news
from ..data.fixtures import DEFAULT_FIXTURES

#: B51.11's drafted arm: the gathering SHIPS OFF (`gathering_band` None) since the merged-tree reading of its line was 0 (plan 1.2 pt 4, P8; H-1155), so the tests read the arm on.
GATHERING_ON = DEFAULT_FIXTURES.sweep("gathering_band", 1 / 3)       # the shipped arm (R-16)
GATHERING_OFF = DEFAULT_FIXTURES.sweep("gathering_band", None)  # the control and the revert
from ..decision import assemble
from ..decision.choose import occasion_of
from ..decision.options import opening_set
from ..loop.driver import SeasonDriver
from ..queries import person_q, world_q
from ..state.carriers import Claim, Office, Rung, Tenure
from ..state.world import World

_WRONGS = ("record.forged", "exchange.made", "transfer.made")     # `test_aggrieved.py`'s three deed kinds (each scores against `doctrine`)
REALM, TOWN, SEAT, LORD_SEAT, MAYOR, LORD = "r_realm", "r_town", "off_town_mayor", "off_realm_lord", "p_mayor", "p_lord"


def _town(n: int, wronged: int, fx=GATHERING_ON, weights: dict | None = None, acts: tuple = ("issue",)) -> World:
    """`n` persons standing in the town, the first `wronged` of them holding the three wrongs by the mayor at the full confidence at tick 0; the mayor's seat is the town's
    (granting `acts`) and he and the lord (whose seat is the realm's, so a petition has a lord to go to) stand in the realm, outside the town's purview. Each man is told who holds the seats."""
    w = World(world_seed=1, fixtures=fx)
    w.rungs[REALM], w.rungs[TOWN] = Rung(REALM, "realm"), Rung(TOWN, "settlement")
    w.add_tenure(Tenure("t_town_in", TOWN, REALM, "contain", 0))
    w.offices[SEAT] = Office(SEAT, "Mayor of the Town", TOWN, list(acts), faction="Valorsmark")
    w.offices[LORD_SEAT] = Office(LORD_SEAT, "Lord of the Realm", REALM, ["issue"], faction="Valorsmark")
    for pid, seat in ((MAYOR, SEAT), (LORD, LORD_SEAT)):
        place_person(w, pid, pid, REALM)
        w.add_tenure(Tenure(f"t_{pid}_seat", pid, seat, "hold", 0))
    for i in range(n):
        p = place_person(w, f"p_{i:02d}", f"townsman {i}", TOWN, weight=(weights or {}).get(i, 1))
        p.pursuits = {"doctrine": 5}
        if i < wronged:
            for k, kind in enumerate(_WRONGS):
                p.ledger.append(Claim(f"c_{i}_{k}", p.id, MAYOR, kind, True, 0, "firsthand", fx.get("confidence_default"), "own", 0))
    seed_seat_news(w)
    return w


def _gathered(w: World) -> dict:
    """`{person id: the ids his questions carry under the name `gathering`}`, for every person carrying any."""
    out = {}
    for pid, p in w.persons.items():
        ids = {i for q in world_q.questions_for(w, p) for i, n in q.occasions if n == "gathering"}
        if ids:
            out[pid] = ids
    return out


def test_six_wronged_of_ten_are_asked_and_five_of_twenty_are_not():
    """The dose: ten under one seat, six wronged (share 0.6): the six and only the six carry the occasion, each with the mayor and the town, and `petition` forms on the
    mayor and `riot` on the town, both answering it; five wronged of twenty (0.25, under the band): none does. With the band `None` nobody does in either town."""
    checked = 0
    w = _town(10, 6)
    assert world_q.aggrieved_share(w, SEAT) == (0.6, tuple(f"p_{i:02d}" for i in range(6)))
    got = _gathered(w)
    assert got == {f"p_{i:02d}": {MAYOR, TOWN} for i in range(6)}, got
    for pid in got:
        p = w.persons[pid]
        q = world_q.questions_for(w, p)[0]
        formed = opening_set(p, assemble(p, q, 12), q, w.fixtures)
        rises = [c for c in formed if c.verb == "riot" and c.subject == TOWN]
        assert rises and occasion_of(p, rises[0], q, w.fixtures)[:2] == (TOWN, "gathering"), formed
        assert any(c.verb == "petition" and c.subject == MAYOR and (c.operands or {}).get("to") == LORD for c in formed), formed
        checked += 1
    assert not _gathered(_town(20, 5)) and world_q.aggrieved_share(_town(20, 5), SEAT)[0] == 0.25
    checked += 1
    off = GATHERING_OFF
    assert not _gathered(_town(10, 6, off)) and not _gathered(_town(20, 5, off))
    assert checked >= 2 + 1


def test_cloning_the_people_leaves_the_share_unchanged():
    """Weight in numerator and denominator alike: doubling every person under the seat leaves the share at 0.6; adding unaggrieved persons lowers it; one cohort of weight
    4 alone wronged under a seat of weight 8 reads 0.5 and opens nothing (`gathering_floor`: one ledger is no gathering)."""
    assert world_q.aggrieved_share(_town(10, 6), SEAT)[0] == world_q.aggrieved_share(_town(20, 12), SEAT)[0] == 0.6
    assert world_q.aggrieved_share(_town(15, 6), SEAT)[0] < 0.6
    heavy = _town(5, 1, weights={0: 4})
    share, counted = world_q.aggrieved_share(heavy, SEAT)
    assert (share, counted) == (0.5, ("p_00",)), (share, counted)
    assert share >= heavy.fixtures.get("gathering_band") and not _gathered(heavy)


def test_aggrieved_share_falls():
    """Fade on, no new deed: read at each later tick, the share never rises and returns to 0 (the deposit decays away); with fade off (a stored confidence, the reading
    that would make the share a ratchet) the Query refuses."""
    full = DEFAULT_FIXTURES.get("confidence_default") // DEFAULT_FIXTURES.claim_decay()
    on, off = _town(10, 6), _town(10, 6, GATHERING_ON.sweep("grievance_fades", False))
    faded = []
    for tick in range(full + 2):
        on.tick = tick
        faded.append(world_q.aggrieved_share(on, SEAT)[0])
    checked = 0
    for a, b in zip(faded, faded[1:]):
        assert b <= a, faded
        checked += 1
    assert checked >= 3 and faded[0] == 0.6 and faded[-1] == 0.0, faded
    with pytest.raises(ValueError):      # read at the deposit it would be the ratchet clause 3 refuses: the Query refuses it (holonic 22.4 clause 4: faded confidence only)
        world_q.aggrieved_share(off, SEAT)


def test_gathering_reaches_only_the_counted():
    """Past the band, the questions of every person not counted -- the mayor and the lord among them -- are equal object for object with the band set and `None`; a
    counted person's differ by the classed referents and the occasions only. The mayor never reads the share."""
    on, off = _town(10, 6), _town(10, 6, GATHERING_OFF)
    counted = set(world_q.aggrieved_share(on, SEAT)[1])
    assert len(counted) == 6, counted
    checked = 0
    for pid in on.persons:
        a, b = world_q.questions_for(on, on.persons[pid]), world_q.questions_for(off, off.persons[pid])
        if pid in counted:
            assert a != b, pid
            assert [replace(q, classes=(), occasions=()) for q in a] == [replace(q, classes=(), occasions=()) for q in b], pid
        else:
            assert a == b, pid
        checked += 1
    assert checked >= 12 and MAYOR not in counted and world_q._gathered_at(on, on.persons[MAYOR]) == ()


def test_gathering_writes_nothing():
    """One season of the town past the band in which every person holds (chooses nothing) ends with the content hash of the switch-off arm, and the counted were asked
    (their views carried the occasion at the barrier): the crossing emits no Event and writes no state."""
    asked: set = set()

    def holding(p, v, s, ask):
        if any(n == "gathering" for q in v.questions for _, n in q.occasions):
            asked.add(p.id)
        return []
    hashes = []
    for fx in (GATHERING_ON, GATHERING_OFF):
        w = _town(10, 6, fx)
        SeasonDriver(w).season(holding, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        hashes.append(w.content_hash())
    assert asked == {f"p_{i:02d}" for i in range(6)}, asked
    assert hashes[0] == hashes[1]


def test_a_list_slot_matches_any_key(monkeypatch):
    """v14 B51.15 commit 1: a row loaded with `slot: [subject, to]` matches a `give` whose `to` is the occasion's id and a `capture` whose `subject` is; a one-key row
    (`slot: to`) matches the `give` and not the `capture`, as before; neither matches a candidate on another id."""
    from ..data.rosters import OCCASION_ANSWERS, _load_occasion_answers
    from ..state.carriers import Candidate, Question
    planted = _load_occasion_answers({"planted_any": {"answered_by": ["give", "capture"], "slot": ["subject", "to"]},
                                      "planted_one": {"answered_by": ["give", "capture"], "slot": "to"}})
    for name, row in planted.items():
        monkeypatch.setitem(OCCASION_ANSWERS, name, row)
    w = _town(1, 0)
    p, fx = w.persons[MAYOR], w.fixtures
    give, capture = Candidate("give", "r_store", {"to": "p_00"}), Candidate("capture", "p_00", {})
    stray = (Candidate("give", "r_store", {"to": "p_xx"}), Candidate("capture", "p_xx", {}))
    checked = 0
    for name, matches in (("planted_any", (give, capture)), ("planted_one", (give,))):
        q = Question("q", "need", ("p_00",), occasions=(("p_00", name),))
        for c in (give, capture) + stray:
            got = occasion_of(p, c, q, fx)
            assert (got is not None and got[:2] == ("p_00", name)) == (c in matches), (name, c, got)
            checked += 1
    assert checked >= 8


DEFIANCE_OFF = DEFAULT_FIXTURES.sweep("defiance_floor", None)      # B51.15's control and revert
_DEFIANCES = ("compliance.withheld", "riot.made", "compliance.withheld")      # `world_q.DEFIANCE_KINDS`, a refusal and a rising


def _defied(named: int, fx=DEFAULT_FIXTURES) -> World:
    """The town of four, nobody wronged, the mayor's seat granting `determine` (a bench: `open_case`, `pardon`); the mayor weighs `doctrine` as the townsmen do, his OWN ledger
    names the first `named` townsmen as the doers of a `_DEFIANCES` deed (told, at tick 0), and townsman 1 is held under a restraint on the mayor's seat (a custody)."""
    w = _town(4, 0, fx, acts=("issue", "determine"))
    mayor = w.persons[MAYOR]
    mayor.pursuits = {"doctrine": 5}
    for i in range(named):
        mayor.ledger.append(Claim(f"c_defied_{i}", MAYOR, f"p_{i:02d}", _DEFIANCES[i], True, 0, "told_by", fx.get("confidence_default"), "own"))
    w.add_tenure(Tenure("t_held_p_01", "p_01", SEAT, "detain", 0))
    return w


def test_a_holder_who_names_three_refusers_carries_defiance():
    """v14 B51.15: with the floor at `gathering_floor` (3), a holder whose own ledger names three refusers under his seat carries `defiance` on the three and the town
    they stand in, and forms a concession (`pardon` on the man held on his seat) and a force (`open_case` on a refuser) that answer it; one who names two does not, nor
    does the holder at `defiance_floor` None. The refusers' own questions are equal object for object with the switch on and off."""
    w = _defied(3)
    assert w.fixtures.get("gathering_floor") == 3 and w.fixtures.get("defiance_floor") is not None
    mayor = w.persons[MAYOR]
    assert world_q.defiance_known(w, mayor) == ("p_00", "p_01", "p_02", TOWN)
    answered = set()
    for q in world_q.questions_for(w, mayor):
        for c in opening_set(mayor, assemble(mayor, q, 12), q, w.fixtures):
            got = occasion_of(mayor, c, q, w.fixtures)
            if got is not None and got[1] == "defiance":
                answered.add((c.verb, c.subject))
    assert ("pardon", "p_01") in answered and any(v == "open_case" and s in ("p_00", "p_02") for v, s in answered), answered
    assert world_q.defiance_known(_defied(2), _defied(2).persons[MAYOR]) == ()
    off = _defied(3, DEFIANCE_OFF)
    assert world_q.defiance_known(off, off.persons[MAYOR]) == ()
    assert not any(n == "defiance" for q in world_q.questions_for(off, off.persons[MAYOR]) for _, n in q.occasions)
    checked = 0
    for pid in w.persons:
        if pid == MAYOR:
            continue
        assert world_q.questions_for(w, w.persons[pid]) == world_q.questions_for(off, off.persons[pid]), pid
        checked += 1
    assert checked >= 3
