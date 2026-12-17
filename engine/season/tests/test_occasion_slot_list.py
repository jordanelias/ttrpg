"""v14 B51.15 (commit 1): AN OCCASION ROW'S `slot:` IS ONE KEY OR SEVERAL. Lane: the season loop (`decision.choose.occasion_of` and `data.rosters._load_occasion_answers`, on a hand-built town).

The gathering and the holder's defiance, the two rows that first used a list slot, were deleted at S-R01's close (their realm lines read 0); the loader and the matcher keep the list form and this test is its observer.
"""
from __future__ import annotations

from ..boot.realm import place_person, seed_seat_news
from ..data.fixtures import DEFAULT_FIXTURES
from ..decision.choose import occasion_of
from ..state.carriers import Office, Rung, Tenure
from ..state.world import World

REALM, TOWN, SEAT, LORD_SEAT, MAYOR, LORD = "r_realm", "r_town", "off_town_mayor", "off_realm_lord", "p_mayor", "p_lord"


def _town(n: int) -> World:
    """`n` persons standing in the town; the mayor's seat is the town's and he and the lord (whose seat is the realm's) stand in the realm, outside the town's purview."""
    w = World(world_seed=1, fixtures=DEFAULT_FIXTURES)
    w.rungs[REALM], w.rungs[TOWN] = Rung(REALM, "realm"), Rung(TOWN, "settlement")
    w.add_tenure(Tenure("t_town_in", TOWN, REALM, "contain", 0))
    w.offices[SEAT] = Office(SEAT, "Mayor of the Town", TOWN, ["issue"], faction="Valorsmark")
    w.offices[LORD_SEAT] = Office(LORD_SEAT, "Lord of the Realm", REALM, ["issue"], faction="Valorsmark")
    for pid, seat in ((MAYOR, SEAT), (LORD, LORD_SEAT)):
        place_person(w, pid, pid, REALM)
        w.add_tenure(Tenure(f"t_{pid}_seat", pid, seat, "hold", 0))
    for i in range(n):
        place_person(w, f"p_{i:02d}", f"townsman {i}", TOWN)
    seed_seat_news(w)
    return w


def test_a_list_slot_matches_any_key(monkeypatch):
    """v14 B51.15 commit 1: a row loaded with `slot: [subject, to]` matches a `give` whose `to` is the occasion's id and a `capture` whose `subject` is; a one-key row
    (`slot: to`) matches the `give` and not the `capture`, as before; neither matches a candidate on another id."""
    from ..data.rosters import OCCASION_ANSWERS, _load_occasion_answers
    from ..state.carriers import Candidate, Question
    planted = _load_occasion_answers({"planted_any": {"answered_by": ["give", "capture"], "slot": ["subject", "to"]},
                                      "planted_one": {"answered_by": ["give", "capture"], "slot": "to"}})
    for name, row in planted.items():
        monkeypatch.setitem(OCCASION_ANSWERS, name, row)
    w = _town(1)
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
