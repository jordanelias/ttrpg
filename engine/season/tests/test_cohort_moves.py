"""v16 B38.83 (`U5d_SE` edit 2; A-56; `04` §A.1 T-l): A COHORT FORMS ONLY THE HEAVY MOVES, BEHIND `Fixtures cohort_moves_on`. Lane: the season loop
(`decision/options.py::opening_set` on the hungry town `harness/scarce.py::governed` builds: its populace is ONE COHORT, a `Person` at `weight > 1`, and its
steward and reeves are named persons at weight 1).

With the switch on, a person for whom `Person.is_cohort` holds forms only the verbs of `rosters.yaml: cohort_moves` (`data.rosters.COHORT_MOVES`); a named person
forms what he did; off, everybody forms what they did (the control and the revert).
"""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import Step
from ..data.rosters import COHORT_MOVES
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import scarce as S
from ..queries import person_q, world_q
from ..state.carriers import Claim, Tenure
from .test_aggrieved import LORD, _grieved_town

_ON, _OFF = DEFAULT_FIXTURES.sweep("cohort_moves_on", True), DEFAULT_FIXTURES.sweep("cohort_moves_on", False)


def _town(fx):
    """B51.04's grieved town (the populace is aggrieved at its reeve, so `petition` forms on him), under `fx`."""
    w = _grieved_town(1.0)
    w.fixtures = fx.sweep("aggrieved_threshold", 1.0)
    return w


def _cands(w, pid) -> list:
    """Every Candidate `pid` forms, over every question `questions_for` hands him."""
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures)]


def _formed(w, pid) -> set:
    return {c.verb for c in _cands(w, pid)}


def test_a_cohort_forms_only_the_roster():
    """The arm's flip, read on the hand-built cohort: off, the populace forms a verb outside the roster (the control: the roster restriction is not an empty
    opening set); on, everything it forms is a member of `COHORT_MOVES`, and what it forms is not empty."""
    off, on = _town(_OFF), _town(_ON)
    assert off.persons[S.POPULACE].is_cohort and on.persons[S.POPULACE].is_cohort, "fixture: the populace is no cohort"
    before, after = _formed(off, S.POPULACE), _formed(on, S.POPULACE)
    assert before - set(COHORT_MOVES), "control failed -- the cohort forms nothing outside the roster at the control"
    assert "petition" in before & after and after <= set(COHORT_MOVES), sorted(after - set(COHORT_MOVES))
    assert after <= before, "the switch added a verb"


def test_a_named_person_is_unrestricted():
    """The same person at weight 1 (the populace made a named person; the steward, reeve and lord form nothing in this town since the slate repair, so they cannot
    observe it): with the switch on he forms exactly what he forms with it off, and that includes verbs outside the roster."""
    formed = {}
    for name, fx in (("off", _OFF), ("on", _ON)):
        w = _town(fx)
        w.persons[S.POPULACE].weight = 1
        assert not w.persons[S.POPULACE].is_cohort
        formed[name] = _formed(w, S.POPULACE)
    assert formed["on"] == formed["off"]
    assert formed["on"] - set(COHORT_MOVES), "control failed -- the named person forms nothing outside the roster"


# ---- Jordan 2026-12-24 (verb design change 21 (c)): the common people migrate only when hungry, homeless or in danger ------------------------------------------------

_COHORT, _DEST = "cohort_set_s_016", "set_s_002"


def _placed(person=None):
    """`build_realm(0)`'s cohort of `set_s_016`, who has heard of another settlement (so `migrate` has somewhere to form on) and holds no sign of any need."""
    w = build_realm(0)
    p = w.persons[person or _COHORT]
    _hears(w, p, _DEST, "stores:grain", 40)
    return w, p


def _bare(w):
    """No grain in any store: the barns of the town, and of every town it draws on, are empty."""
    for r in w.rungs.values():
        if r.stores:
            r.stores = {**r.stores, "grain": 0}
    w.discard_caches()


def _hears(w, p, subject, predicate, value):
    p.ledger.append(Claim(f"c_{subject}_{predicate}", p.id, subject, predicate, value, 0, "firsthand", w.fixtures.get("confidence_default"), "own", 0))


def test_the_common_people_migrate_only_in_need():
    """Fed, housed and unthreatened, a cohort that knows of another settlement forms no `migrate`. CONTROL: the settlement is a referent of their question (so the
    refusal to form is the need's and not an empty destination); the needs below form it from the same world."""
    w, p = _placed()
    assert p.is_cohort
    qs = world_q.questions_for(w, p)
    assert any(_DEST in q.referents_for("Settlement") for q in qs), "fixture: no destination"
    assert not world_q.uprooted(w, p)
    assert "migrate" not in _formed(w, p.id)
    # v19 OWN HUNGER: a crowd that went short may complain, weighs it, and may leave; a fed one that remembers a shortage of its town may not
    w, p = _placed()
    here = person_q.containing_rung_of(p)

    def may():
        return world_q.complaints_held(w, p), world_q.riot_place(w, p), world_q.uprooted(w, p)

    assert may() == ((), None, False)
    _hears(w, p, here, "shortfall:grain", 3)                                          # remembered, and it has eaten
    assert may() == ((), None, False)
    p.ledger.pop()
    w._subsistence_shortfall[p.id] = {"grain": 3}                                     # went short, and no report about its own town
    assert may() == ((here,), None, False), "nobody leaves a town that has bread for the next meal (ED-SE-0131)"
    _bare(w)
    assert may() == ((here,), None, True)                                              # (the riot waits on the plea)
    q = world_q.questions_for(w, p)[0]
    named = [n for i, n in q.occasions if i == here]
    assert "own_hunger" in named, "the plea is weighed: the crowd needs no claim about a store"
    petition = next(c for c in _cands(w, p.id) if c.verb == "petition" and c.subject == here)
    from ..decision.choose import occasion_of
    assert occasion_of(p, petition, q, w.fixtures, {})[1] == "own_hunger"
    _hears(w, p, here, "shortfall:grain", 3)                                          # with a claim too, one occasion answers, not two
    assert occasion_of(p, petition, world_q.questions_for(w, p)[0], w.fixtures, {})[1] in ("complaint", "own_hunger")
    p.ledger.pop()
    named_person = w.persons[p.id]
    named_person.weight, weight = 1, named_person.weight                              # a named person still reads the claim, not the crowd's map
    assert world_q.complaints_held(w, named_person) == ()
    _hears(w, p, here, "shortfall:grain", 3)
    assert world_q.complaints_held(w, named_person) == (here,)
    named_person.weight = weight
    p.ledger.pop()                                              # it can ask and leave; `test_riot.py` owns when it may rise


@pytest.mark.parametrize("need", ["hungry", "homeless", "in_danger"])
def test_each_of_the_three_needs_offers_migrate(need):
    w, p = _placed()
    here = person_q.containing_rung_of(p)
    if need == "hungry":
        w._subsistence_shortfall[p.id] = {"grain": 3}
        _bare(w)
    elif need == "homeless":
        for t in p.tenures:
            if t.kind == "reside":
                t.until = w.tick
    else:
        _hears(w, p, here, "march.declared", True)
    assert world_q.uprooted(w, p)
    assert "migrate" in _formed(w, p.id)


def test_a_cohort_lodged_off_its_own_ground_may_still_settle():
    """A Partial `migrate` moves where a cohort stands and leaves where it lives; it is not stuck there."""
    w, p = _placed()
    for t in p.tenures:
        if t.kind == "contain":
            t.until = w.tick
    w.add_tenure(Tenure("t_lodged", p.id, "set_s_001", "contain", w.tick))
    assert world_q.uprooted(w, p) and "migrate" in _formed(w, p.id)
    w._subsistence_shortfall[p.id] = {"grain": 3}                                   # lodged this season: it does not complain of the place it reached
    assert world_q.short_here(w, p) is None and world_q.uprooted(w, p)


def test_a_named_person_migrates_with_no_need():
    w, p = _placed()
    p.weight = 1
    assert "migrate" in _formed(w, p.id)


def test_a_cohort_the_larder_above_its_town_failed_may_move_for_as_long_as_it_goes_short():
    """MATTER's own shortfall, no claim planted: the territory's larder feeds the town and runs dry, so the dearth is reported about the territory and the cohort holds no claim about where it stands. It is
    hungry all the same, that season and the next, which nothing reports again; fed again, it stays. CONTROL: the same world with a full larder offers no `migrate`."""
    from ..data.matrix import WriteClass
    from ..loop.driver import SeasonDriver, mint_token
    w, p = _placed()
    here = world_q.place_of(w, p.id)
    above = world_q.ancestry(w, here)[1]
    d = SeasonDriver(w)

    def season(stock):
        for r in w.rungs.values():
            r.stores = {}
        w.rungs[above].stores = {k: n * stock or 1 for k, n in world_q.demanded(w, "r_valoria").items()}      # the realm's need: what one town leaves reaches the rest (ED-SE-0098)
        for s in w.sites.values():
            s.condition = 0                                                          # nothing is grown, so the larder is the whole of it
        w.tick += 1
        events = d.matter(mint_token(w, WriteClass.MATTER), [])
        w.step = Step.WITNESS
        d.witness(mint_token(w, WriteClass.INTERIOR), events)
        return "migrate" in _formed(w, p.id)

    assert not season(10) and p.id not in w._subsistence_shortfall, "control failed -- a fed cohort was offered the road"
    for n in range(2):
        assert season(0), n
        assert not any(c.subject == here for c in p.ledger if str(c.predicate).startswith("shortfall:")) and world_q.short_here(w, p) == here, "fixture: the dearth was reported about the town itself"
    edges = [t for t in p.tenures if t.live and t.kind in ("contain", "reside")]
    for t in edges:                                                                  # it settles elsewhere: its need is answered, and it is not offered the road again that season
        t.until = w.tick
        w.add_tenure(Tenure(f"{t.id}_new", p.id, "set_s_001", t.kind, w.tick))
    assert p.id in w._subsistence_shortfall and not world_q.uprooted(w, p)
    for t in edges:
        w.persons[p.id].tenures.remove(next(x for x in p.tenures if x.id == f"{t.id}_new"))
        t.until = None
    assert not season(10)
