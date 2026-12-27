"""v19 JOINING: a house is joined by asking somebody who may admit, where you both stand; the pledge to another house ends with it.

Falsifiers: nobody who may admit stands there and the joining lands; the person asked may not admit; a holder of another house's post joins; the old pledge stays.
"""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Act

GUILDS = "fac_guilds"


def _joiner_and_admitter(w, faction):
    house = lambda p: {t.object for t in w.persons[p].tenures if t.kind == "commit" and t.live and t.object.startswith("fac_")}
    free = [p for p in sorted(w.persons) if not w.persons[p].is_cohort and not w.seat_holds(p) and faction not in house(p)]
    admitters = [a for a in world_q.members(w, faction)]
    return next((p, a) for p in free for a in admitters if world_q.stand_together(w, p, a)) if any(
        world_q.stand_together(w, p, a) for p in free for a in admitters) else (free[0], admitters[0])


def _commit(w, who, faction, to, n):
    w.step, w.frozen = Step.RESOLVE, False
    d = SeasonDriver(w)
    payload = {"subject": faction} if to is None else {"subject": faction, "to": to}
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id=f"join{n}", actor=who, verb="commit", payload=payload)],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    return [e.kind for e in out]


def test_a_joining_is_asked_of_somebody_who_may_admit_and_ends_the_old_pledge():
    w = build_realm(0)
    who, admitter = _joiner_and_admitter(w, GUILDS)
    if not world_q.stand_together(w, who, admitter):
        here = next(t for t in w.persons[admitter].tenures if t.kind == "contain" and t.live).object
        w.step = Step.MATTER
        next(t for t in w.persons[who].tenures if t.kind == "contain" and t.live).until = w.tick
        from ..state.carriers import Tenure
        w.persons[who].tenures.append(Tenure("t_moved", who, here, "contain", w.tick))
        w.discard_caches()
    stranger = next(p for p in sorted(w.persons) if p not in world_q.members(w, GUILDS) and p != who)
    before = {t.object for t in w.persons[who].tenures if t.kind == "commit" and t.live and t.object.startswith("fac_")}
    assert "commitment.made" not in _commit(w, who, GUILDS, stranger, 1), "somebody who may not admit admitted them"
    for n in range(2, 14):                              # the pledge is drawn: a lost draw is no refusal and may be tried again
        kinds = _commit(w, who, GUILDS, admitter, n)
        if kinds != ["commitment.failed"]:
            break
    assert "commitment.made" in kinds, kinds
    mine = {t.object for t in w.persons[who].tenures if t.kind == "commit" and t.live and t.object.startswith("fac_")}
    assert mine == {GUILDS}, (before, mine)


def test_an_empty_seat_filled_with_someone_of_the_place_raises_them():
    """C4: the refusal of a `confer` on someone not yet there calls them into being, at the seat's place, a friend of whoever raised them; then the same `confer` seats them."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
    seat = next(o for o in sorted(w.offices) if o.startswith("off_") and w.offices[o].conferral == "appointed" and world_q.may_fill(w, king, "off_king", w.offices[o]))
    w.step = Step.MATTER
    for t in w.tenures:
        if t.kind == "hold" and t.object == seat and t.live:
            t.until = w.tick
    w.discard_caches()
    newcomer = f"p_of_{seat}"
    act = lambda n: Act(id=f"raise{n}", actor=king, verb="confer", via="off_king", payload={"subject": seat, "to": newcomer})
    fold = lambda a: (setattr(w, "step", Step.RESOLVE), setattr(w, "frozen", False),
                      d.resolve(mint_token(w, WriteClass.ACTS), [a], contest_max_depth=w.fixtures.get("contest_max_depth")))[-1]
    out = fold(act(0))
    assert "person.demanded" in [e.kind for e in out], [e.kind for e in out]
    w.log.extend(out)
    d.census(mint_token(w, WriteClass.MATTER))
    p = w.persons[newcomer]
    assert not p.is_cohort and p.stance[0][0] == king, p.stance
    for n in range(1, 12):
        kinds = [e.kind for e in fold(act(n))]
        if kinds != ["appointment.resisted"]:
            break
    assert "tenure.opened" in kinds, kinds
