"""ED-IN-0635: giving up an aim of one's own is no news of the realm, a word given in the open is, and one deed is heard of once.

Falsifiers: somebody never told of the aim, or told of it and far away, hears it was given up; a house left reaches nobody but those there; one letting go is held as two claims.
"""
import pytest

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..epistemic import _ch_reach, aims_given_up, announced
from ..harness.act_render import Words
from ..harness.chronicle import load_telling
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q, world_q
from ..seam.contest import Resolution
from ..state.carriers import Act, Claim, Event, Receipt, Record, Tenure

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
    """Somebody with a live want of their own and five neighbours in their town standing elsewhere in it, and one person in another."""
    town = lambda p: next((r for r in world_q.ancestry(w, world_q.place_of(w, p)) if w.rungs[r].kind == "settlement"), None)
    people = [p for p in sorted(w.persons) if not w.persons[p].is_cohort]
    for who in people:
        aim = next((t.object for t in w.persons[who].tenures if t.kind == "commit" and t.live and t.object.startswith("prop_")), None)
        near = [p for p in people if p != who and town(p) == town(who) and world_q.place_of(w, p) != world_q.place_of(w, who)]
        if aim and len(near) >= 5:
            return who, aim, near, next(p for p in people if town(p) not in (None, town(who)))
    raise AssertionError("fixture: nobody with a want has five neighbours")


def test_an_aim_given_up_is_heard_of_only_by_those_near_who_were_told_of_it():
    """Told of it in person, won over to it by argument (which leaves its point, a wish about whom it concerns); not one told by somebody else, one who heard somebody ELSE utter it, one never told, or one far away."""
    w = build_realm(0)
    who, aim, (told, argued, by_other, heard_other, untold, *_), far = _wanter(w)
    prop = w.propositions[aim]
    hear = lambda p, subject, predicate, chain=(): w.persons[p].ledger.append(Claim(f"c_{p}_{predicate}", p, subject, predicate, 1, w.tick, "told_by" if chain else "firsthand", 75, "own", chain=chain))
    for p in (told, far):
        hear(p, aim, "exists:Proposition", (who,))
    hear(argued, prop.subject, f"ought:{prop.predicate}", (who,))
    hear(by_other, aim, "exists:Proposition", (far,))
    hear(heard_other, aim, "proposition.uttered")                 # nobody here made it: the utterance was not theirs
    d, ends = _let_go(w, who, aim)
    for e in ends:
        assert aims_given_up(w, e) and not announced(w, e), e.kind
        assert [p for p in (told, argued, by_other, heard_other, untold, far) if _ch_reach(w, e, p)] == [told, argued], e.kind
    before = {c.id for p in w.persons.values() for c in p.ledger}
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), ends)
    there = {p for p in w.persons if world_q.place_of(w, p) == world_q.place_of(w, who)}
    got = {p.id: {c.predicate for c in p.ledger if c.id not in before and c.predicate in ENDINGS} for p in w.persons.values()}
    heard = {p: k for p, k in got.items() if k}
    assert {who, told, argued} <= set(heard) <= there | {told, argued} and all(k == {"commitment.ended"} for k in heard.values()), heard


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


def test_a_courts_business_is_its_towns_news_and_a_sitting_of_parliament_the_realms():
    """ED-IN-0637. CONTROL: the same calling of a court with a motion on it, which makes it Parliament's, reaches the far town."""
    w = build_realm(0)
    who, _aim, near, far = _wanter(w)
    w.acts.append(Act(id="a_call", actor=who, verb="convene", payload={"subject": world_q.place_of(w, who)}))
    w.dates["d_court"] = {"venue": world_q.place_of(w, who), "called": ()}

    def heard(kind, subject):
        e = Event(f"e_{kind}", kind, [Receipt(subject, "set", "Act", "exists")], ["a_call"], w.tick)
        return [_ch_reach(w, e, p) for p in (near[0], far)], announced(w, e)
    for kind, subject in (("date.scheduled", "d_court"), ("matter.dismissed", near[1]), ("office.unrecognised", "off_nobody_took")):
        assert heard(kind, subject) == ([True, False], False), kind
    w.dates["d_court"].update(motion="plot", leave=None, seat="off_guard_captain")          # a plot's, on a lesser post
    assert heard("date.scheduled", "d_court") == ([True, False], False)
    w.dates["d_court"].update(motion="prop_leave", leave="give")
    assert heard("date.scheduled", "d_court") == ([True, True], True)


@pytest.mark.parametrize("covered", [False, True])
def test_whoever_is_in_the_room_sees_a_warrant_written_and_not_whom_it_names(covered):
    """ED-IN-0639: the person wanted, standing by, holds that the King wrote a paper, and nothing that is called a warrant or names them. CONTROLS: the officer it is addressed to knows it for a warrant; an order
    the King gives in the same room is proclaimed, and everybody there has its words. `covered`: the King writes
    it under a worn cover, and whoever saw his hand still holds that it was he."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king = world_q.hold_force(w, "off_king").subject
    here = world_q.place_of(w, king)
    officer = next(p for p in sorted(w.persons) if p != king and not w.persons[p].is_cohort and world_q.commands(w, king, "off_king", p) and any("dispatch" in t.granted_acts for t in w.seat_holds(p)))
    wanted, other = [p for p in sorted(w.persons) if p not in (king, officer) and not w.persons[p].is_cohort][:2]
    for p in (wanted, officer, other):
        for t in w.persons[p].tenures:
            if t.kind == "contain" and t.live:
                t.until = w.tick
        w.add_tenure(Tenure(f"t_in_{p}", p, here, "contain", w.tick))
    w.persons[king].ledger.append(Claim("c_order", king, "goal_crown_peninsular_sovereignty", "exists:Proposition", 1, w.tick, "firsthand", 100, "own"))      # what the order is about
    w.discard_caches()
    if covered:
        w.records["rec:cover"] = Record("rec:cover", here, "cover", subject_matter={"terms": king, "as": None}, stages=[("worn", w.tick + 4)])
        w.add_tenure(Tenure("t_cover", king, "rec:cover", "hold", w.tick))
        w.discard_caches()
    held = {}
    near = (wanted, other)
    for verb, subject in (("warrant", wanted), ("issue", "goal_crown_peninsular_sovereignty")):
        before = {c.id for p in w.persons.values() for c in p.ledger}
        regard = {p: person_q.regard(w.persons[p], king, w.fixtures) for p in near}
        w.step, w.frozen = Step.RESOLVE, False
        act = w.acts.append(Act(id=f"a_{verb}", actor=king, verb=verb, via="off_king", payload={"subject": subject, "to": officer}))
        out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
        rid = f"rec:{act.id}"
        assert rid in w.records, [(e.kind, e.observed) for e in out]
        w.log.extend(out)
        d.act_of.update({e.id: act for e in out})          # as `resolve` records it
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        if verb == "warrant":
            sights = [c.value for p in near for c in w.persons[p].ledger if c.id not in before and c.predicate == "seen"]
            assert sights and all(s.stratum is None for s in sights), "a sight of it calls it a binding paper"
            assert {p: person_q.regard(w.persons[p], king, w.fixtures) for p in near} == regard, "nobody thinks otherwise of him for a paper they have not read"
        held[verb] = {p: {(c.predicate, c.subject) for c in w.persons[p].ledger if c.id not in before and c.predicate != "seen"} for p in (wanted, officer, other)}, rid
    got, paper = held["warrant"]
    wrote = {("paper.written", paper), ("paper.written", king)}
    assert got[wanted] <= wrote and got[other] <= wrote, got
    assert wrote in (got[wanted], got[other]), "nobody in the room saw the paper and its writer: the test observes nothing"
    say = Words(w, load_telling(), {}).claim
    assert [say(x, "paper.written", True) for x in (paper, king)] == ["someone wrote a paper", f"{say.__self__.name(king)} wrote a paper"]
    assert ("warrant.issued", paper) in got[officer] and ("content:dispensation", paper) in got[officer], got[officer]
    got, paper = held["issue"]
    assert any(("content:dispensation", paper) in got[p] for p in (wanted, other)), got
