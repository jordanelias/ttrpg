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
