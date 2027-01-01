"""ED-IN-0635: giving up an aim of one's own is no news of the realm, a word given in the open is, and one deed is heard of once.

Falsifiers: somebody never told of the aim, or told of it and far away, hears it was given up; a house left reaches nobody but those there; one letting go is held as two claims.
"""
from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..epistemic import _ch_reach, aims_given_up, announced
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Act, Claim

ENDINGS = ("commitment.ended", "tenure.closed")


def _let_go(w, who, what):
    """`who`'s `release` of `what` through the real fold, its Events logged."""
    w.step, w.frozen = Step.RESOLVE, False
    d = SeasonDriver(w)
    act = Act(id=f"go_{who}", actor=who, verb="release", payload={"subject": what})
    w.acts.append(act)
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    assert set(ENDINGS) <= {e.kind for e in out}, [e.kind for e in out]
    return d, [e for e in out if e.kind in ENDINGS]


def _wanter(w):
    """Somebody with a live want of their own and two neighbours in their town, and one person in another."""
    town = lambda p: next((r for r in world_q.ancestry(w, world_q.place_of(w, p)) if w.rungs[r].kind == "settlement"), None)
    people = [p for p in sorted(w.persons) if not w.persons[p].is_cohort]
    for who in people:
        aim = next((t.object for t in w.persons[who].tenures if t.kind == "commit" and t.live and t.object.startswith("prop_")), None)
        near = [p for p in people if p != who and town(p) == town(who) and world_q.place_of(w, p) != world_q.place_of(w, who)]
        if aim and len(near) >= 2:
            return who, aim, near[0], near[1], next(p for p in people if town(p) not in (None, town(who)))
    raise AssertionError("fixture: nobody with a want has two neighbours")


def test_an_aim_given_up_is_heard_of_only_by_those_near_who_were_told_of_it():
    w = build_realm(0)
    who, aim, told, untold, far = _wanter(w)
    for n, p in enumerate((told, far)):
        w.persons[p].ledger.append(Claim(f"c_aim{n}", p, aim, "exists:Proposition", 1, w.tick, "told_by", 75, "own", chain=(who,)))
    w.persons[untold].ledger.append(Claim("c_aim_other", untold, aim, "exists:Proposition", 1, w.tick, "told_by", 75, "own", chain=(far,)))     # from somebody else
    _d, ends = _let_go(w, who, aim)
    for e in ends:
        assert aims_given_up(w, e) and not announced(w, e), e.kind
        assert [_ch_reach(w, e, p) for p in (told, untold, far)] == [True, False, False], e.kind


def test_a_house_left_is_news_of_the_realm_and_is_heard_of_once():
    w = build_realm(0)
    who, house = next((t.subject, t.object) for t in w.tenures if t.kind == "commit" and t.live and t.object in world_q.faction_props(w)
                      and not w.persons[t.subject].is_cohort and not w.seat_holds(t.subject))
    d, ends = _let_go(w, who, house)
    assert all(announced(w, e) for e in ends)
    there = [p for p in sorted(w.persons) if p != who and not w.persons[p].is_cohort and all(_ch_reach(w, e, p) for e in ends)]
    assert len(there) >= 30, "the news of a house left does not go round the realm"
    before = {p: {c.id for c in w.persons[p].ledger} for p in there}
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), ends)
    got = {p: {c.predicate for c in w.persons[p].ledger if c.id not in before[p] and c.predicate in ENDINGS} for p in there}
    heard = {p: k for p, k in got.items() if k}
    assert heard and all(k == {"commitment.ended"} for k in heard.values()), heard
