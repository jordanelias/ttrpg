"""WHILE THE HEAD OF A HOUSE IS HELD (after `ED-IN-0622`): whoever stands next in the house rules in their place, and gives it back when they are free. game-state. Lane: season_loop."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..state.carriers import Act, Claim, Tenure
from ..state.ids import ROOT
from ..state.gate import _seat_grants, held_ruler, may_keep
from ..data.matrix import Step
from . import test_sentence as T

DUCHESS, SEAT, KING = "p_npc_050", "off_duchess_hafenmark", "p_npc_020"


def _taken():
    w = build_realm(0)
    d = SeasonDriver(w)
    w.add_tenure(Tenure("t_held", DUCHESS, "off_king", "detain", since=w.tick))
    w.discard_caches()
    return w, d, next(p for p in w.persons if may_keep(w, p, SEAT))


def _claims(w, d, who, day=1):
    d.lap, d.day = 0, day
    return d.resolve(T.mint_token(w, T.WriteClass.ACTS), [Act(f"rule{who}{day}", who, "succeed", payload={"subject": SEAT}, day=day)], w.fixtures.get("contest_max_depth"), scenes=None)


def _matter(w, d):
    w.step = Step.MATTER
    d.matter(T.mint_token(w, T.WriteClass.MATTER), [])
    w.discard_caches()


def test_whoever_stands_next_rules_while_the_head_is_held_and_gives_it_back():
    w, d, nxt = _taken()
    p = w.persons[nxt]
    assert SEAT not in world_q.heirs_named(w, p), "they have not heard of it"
    p.ledger.append(Claim("c_taken", nxt, DUCHESS, "arrest.made", True, w.tick, "told_by", 90, "own"))
    assert SEAT in world_q.heirs_named(w, p)
    other = next(x for x in w.persons if x not in (nxt, DUCHESS, KING) and w.seat_holds(x))
    assert [e.kind for e in _claims(w, d, other)] == ["succession.refused"], "CONTROL: nobody else may"
    assert any("succession.claimed" in [e.kind for e in _claims(w, d, nxt, day)] for day in range(1, 9)), "the house's own room hears them, and may take more than one asking"
    act = w.offices[SEAT].remit_acts[0]
    w.discard_caches()
    assert world_q.hold_force(w, SEAT).subject == nxt and _seat_grants(w, nxt, SEAT, act) and not _seat_grants(w, DUCHESS, SEAT, act)
    assert any(t.object == SEAT and t.live for t in w.seat_holds(DUCHESS)), "the post stays hers"
    next(t for t in w.tenures if t.id == "t_held").until = w.tick
    w.discard_caches()
    assert held_ruler(w, SEAT) is None and world_q.hold_force(w, SEAT).subject == DUCHESS
    assert _seat_grants(w, DUCHESS, SEAT, act) and not _seat_grants(w, nxt, SEAT, act), "given back the moment they are free"


def test_the_rule_kept_lapses_once_the_head_is_free_or_dead_and_not_before():
    """The seat is empty after a captive's death, and whoever may claim it may; it is their own again after a release."""
    for freed in (True, False):
        w, d, nxt = _taken()
        assert any("succession.claimed" in [e.kind for e in _claims(w, d, nxt, day)] for day in range(1, 9))
        keeper = lambda: any(t.object == SEAT and t.live for t in w.persons[nxt].tenures)
        _matter(w, d)
        assert keeper(), "CONTROL: she is held still"
        if freed:
            next(t for t in w.tenures if t.id == "t_held").until = w.tick
        else:
            w.write("exists", T.mint_token(w, T.WriteClass.MATTER), lambda: w.remove_person(DUCHESS), record_kind="Person", fieldname="exists", driver="Event", emits="person.died", subject=DUCHESS, causes=[ROOT])
        w.discard_caches()
        _matter(w, d)
        assert not keeper() and (getattr(world_q.hold_force(w, SEAT), "subject", None) == (DUCHESS if freed else None))
