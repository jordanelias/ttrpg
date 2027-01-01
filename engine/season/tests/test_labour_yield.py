"""v19 FIELDS (ED-SE-0106, decision B1 and B5) -- WHAT A TERRITORY'S FOOD COMES FROM, read off the real MATTER barrier of the built realm.

The yearly harvest comes in at autumn; a town with fewer heads than it was made with brings in less in proportion (the one state, short of hands); a storm takes
a fifth of what a harbour has; a town grows only when what it draws on holds a year's food; and the townspeople can mend. Each carries its control.
"""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data import rosters, tensions
from ..data.matrix import Step, WriteClass
from ..data.requires import Observation
from ..loop import matter as M
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Act, Claim, Tenure
from ..state.ids import ROOT

AUTUMN = rosters.SEASONS_OF_YEAR.index("autumn")


@pytest.fixture(scope="module")
def built():
    return build_realm(0, tensions=False)


def _fresh():
    return build_realm(0, tensions=False)


def _town_with_a_field(w):
    """`(rung, cohort id)` of the first settlement holding a grain Site and exactly one crowd."""
    founded, ratios = dict(w.fixtures.get("hands_at_founding")), dict(world_q.labour_ratios(w))      # a town with none of its men under arms
    for site in sorted(w.sites.values(), key=lambda s: s.id):
        crowds = [p for p in world_q.presence(w, site.rung) if w.persons[p].is_cohort]
        if site.kind in ("field", "harbour") and len(crowds) == 1 and w.persons[crowds[0]].weight == founded.get(site.rung) and ratios[site.rung] == 1 and w.persons[crowds[0]].weight % 2 == 0:
            return site.rung, crowds[0]
    raise AssertionError("fixture: no settlement with one crowd and a grain Site")


def _barrier(w, tick: int, stocked: int = 10 ** 6) -> None:
    w.tick = tick
    for r in w.rungs.values():
        r.stores = {**(r.stores or {}), "grain": stocked, "salt": 10 ** 6} if stocked else dict(r.stores or {})
    with tensions.deck_replaced(()):
        SeasonDriver(w).matter(mint_token(w, WriteClass.MATTER), [])


def _harvest(w, rung: str) -> int:
    return dict(getattr(w.rungs[rung], "yield", None) or {}).get("grain", 0)


def test_the_years_grain_comes_in_at_autumn_and_at_no_other_season():
    w = _fresh()
    rung, _ = _town_with_a_field(w)
    got = []
    for tick in range(4):
        object.__setattr__(w.rungs[rung], "yield", {})
        _barrier(w, tick)
        got.append(_harvest(w, rung))
    assert got[AUTUMN] > 0 and sum(got) == got[AUTUMN], got


def test_a_town_that_lost_half_its_people_is_short_of_hands_and_brings_in_half():
    whole, halved = _fresh(), _fresh()
    rung, crowd = _town_with_a_field(halved)
    halved.fixtures = halved.fixtures.sweep("hands_at_founding", tuple((r, 4 if r == rung else n) for r, n in halved.fixtures.get("hands_at_founding")))
    halved.persons[crowd].weight = 2          # a crowd made four and left two
    ratios = dict(world_q.labour_ratios(halved))
    whole.persons[crowd].weight = 4
    whole.fixtures = halved.fixtures
    assert dict(world_q.labour_ratios(whole))[rung] == 1 and ratios[rung] == pytest.approx(0.5)
    _barrier(whole, AUTUMN), _barrier(halved, AUTUMN)
    assert 0 < _harvest(halved, rung) <= _harvest(whole, rung) // 2 + 1
    said = {e.changes[0].subject: e.changes[0].spec for e in halved.log if e.kind == "yield.taken"}
    assert said[rung][-1] == "short of hands", said[rung]
    unfounded = _fresh()          # control: with no founding named, the same halved town works in full
    unfounded.fixtures = unfounded.fixtures.sweep("hands_at_founding", ())
    unfounded.persons[crowd].weight = 2
    assert dict(world_q.labour_ratios(unfounded)).get(rung, 1) == 1      # a world that names no founding is short nowhere


def test_hands_are_counted_in_heads_and_not_in_health_and_a_visitor_is_no_hand():
    """A hungry town brings in as much as a fed one of its size (the spiral broken); a named person standing there does not make up a lost head."""
    w = _fresh()
    rung, crowd = _town_with_a_field(w)
    w.persons[crowd].body //= 2
    assert dict(world_q.labour_ratios(w))[rung] == 1
    lord = next(p for p in sorted(w.persons.values(), key=lambda p: p.id) if not p.is_cohort)
    before = world_q.labour(w, rung)
    w.add_tenure(Tenure(f"t_visit_{lord.id}", lord.id, rung, "contain", w.tick))
    w.discard_caches()
    assert world_q.labour(w, rung) == before


def test_a_villages_own_crowd_works_its_fields_and_what_they_bring_in_is_its_towns(monkeypatch):
    """v19 PROVINCES: a place keeps its ground and its hands (lose half its crowd and ITS harvest falls, not its town's), and what it brings in goes to the town's store, never its own."""
    whole, halved = _fresh(), _fresh()
    village, town = next((s.rung, world_q.settlement_at(whole, s.rung)) for s in sorted(whole.sites.values(), key=lambda s: s.id)
                         if s.kind == "field" and world_q.settlement_at(whole, s.rung) != s.rung)
    crowd = next(p for p in world_q.presence(halved, village) if halved.persons[p].is_cohort)
    for w in (whole, halved):          # each made with a crowd of four; one has since lost two
        w.fixtures = w.fixtures.sweep("hands_at_founding", tuple((r, 4 if r == village else n) for r, n in w.fixtures.get("hands_at_founding")))
    whole.persons[crowd].weight, halved.persons[crowd].weight = 4, 2
    as_built, ratios = dict(world_q.labour_ratios(whole)), dict(world_q.labour_ratios(halved))
    assert ratios[village] < 0.51 and as_built[village] > 0.9 and ratios.get(town) == as_built.get(town), (as_built.get(village), ratios[village])
    stored = []
    for w in (whole, halved):
        before = (w.rungs[town].stores or {}).get("grain", 0)
        _barrier(w, AUTUMN, stocked=0)
        assert _harvest(w, village) > 0 and not (w.rungs[village].stores or {}).get("grain")
        stored.append((w.rungs[town].stores or {}).get("grain", 0) - before)
    assert stored[1] < stored[0], stored
    # its town's dearth is told to it, and reads to it as a sign about where it stands
    other = next(p for p in world_q.presence(whole, town) if whole.persons[p].is_cohort)
    short = Observation(town, "shortfall:grain", 10)
    assert crowd in world_q.cohorts_told_of(whole, short) and other not in world_q.cohorts_told_of(whole, short)   # CONTROL: the town's own crowd stands there
    who, seen = whole.persons[crowd], []
    monkeypatch.setattr(world_q, "governors_named", lambda _w, _p: seen.append(_p.id) or ("lord",))
    assert world_q.unrest_governors(whole, who) == ()                        # CONTROL: they have heard of no dearth
    who.ledger.append(Claim("c_short", crowd, town, "shortfall:grain", 10, whole.tick, "inferred", 100, None))
    assert world_q.unrest_governors(whole, who) == ("lord",)


def test_the_built_realm_makes_the_salt_it_eats():
    """The built realm at seed 1, one barrier with no card: the salt stock is no lower after it (v18 FOOD/1, A2; kept from the table of hands' file)."""
    w = build_realm(1)
    held = lambda: sum((r.stores or {}).get("salt", 0) for r in w.rungs.values())
    before = held()
    w.tick += 1
    with tensions.deck_replaced(()):
        SeasonDriver(w).matter(mint_token(w, WriteClass.MATTER), [])
    assert not any("salt" in kinds for kinds in w._subsistence_shortfall.values()), "a short draw would leave the stock up by hunger"
    assert before and held() >= before, (before, held())


def test_a_storm_takes_a_fifth_of_a_harbour_and_a_second_takes_a_fifth_of_what_is_left():
    w = _fresh()
    site = next(s for s in sorted(w.sites.values(), key=lambda s: s.id) if s.kind == "harbour")
    place = world_q.settlement_at(w, site.rung)
    card = next(c for c in tensions.deck() if c.id == "card_storm_on_the_quay")
    kind, args = card.effects[0]
    seen = []
    SeasonDriver(w)
    w.step = Step.MATTER
    for _ in range(2):
        M.CARD_EFFECTS[kind](w, mint_token(w, WriteClass.MATTER), place, args, ROOT)
        seen.append(site.condition)
    assert seen == [800, 640]


def test_nothing_built_wears_on_the_clock(built):
    assert {built.fixtures.wear(s.kind) for s in built.sites.values() if s.kind in ("field", "harbour")} == {0}


@pytest.mark.parametrize("held, grows", [(10 ** 6, True), (None, False)])
def test_a_town_grows_only_on_a_years_food(held, grows):
    w = _fresh()
    w.fixtures = w.fixtures.sweep("growth_rate", 1.0)
    before = sum(p.weight for p in w.persons.values() if p.is_cohort)
    if held is None:                     # fed this season, and not a year ahead: each town holds what one season asks and no rung above it holds any
        draw = world_q.subsistence_draw(w)
        for r in w.rungs.values():
            r.stores = {"grain": world_q.demanded(w, r.id, draw).get("grain", 0) if r.kind == "settlement" else 0, "salt": 10 ** 6}
        _barrier(w, AUTUMN, stocked=0)
    else:
        _barrier(w, AUTUMN, stocked=held)
    assert (sum(p.weight for p in w.persons.values() if p.is_cohort) > before) is grows


def test_the_townspeople_may_mend():
    assert "restore" in rosters.COHORT_MOVES


def test_a_lord_who_heard_his_harbour_was_damaged_knows_where_to_order_it_mended():
    w = _fresh()
    site = next(s for s in sorted(w.sites.values(), key=lambda s: s.id) if s.kind == "harbour")
    lord = next(p for p in sorted(w.persons.values(), key=lambda p: p.id) if not p.is_cohort)
    assert site.rung not in world_q.worn_known(w, lord)
    lord.ledger.append(Claim(id="c_worn", holder=lord.id, subject=site.id, predicate="condition.worn", value=True, when=1, source="firsthand", confidence=1000, visibility="own"))
    assert site.rung in world_q.worn_known(w, lord)


def test_a_lord_who_heard_his_harbour_was_left_at_nothing_orders_nobody_to_mend_it():
    """It is past mending (`_eff_restore`). CONTROLS: with the torn ground's pull off it is not, and a harbour left with little is not."""
    for condition, pull, known in ((0, None, False), (0, 0, True), (1, None, True)):
        w = _fresh()
        if pull is not None:
            w.fixtures = w.fixtures.sweep("lattice_coupling", pull)
        site = next(s for s in sorted(w.sites.values(), key=lambda s: s.id) if s.kind == "harbour")
        lord = next(p for p in sorted(w.persons.values(), key=lambda p: p.id) if not p.is_cohort)
        lord.ledger.append(Claim(id="c_worn", holder=lord.id, subject=site.id, predicate="condition.worn", value=condition, when=1, source="firsthand", confidence=1000, visibility="own"))
        assert (site.rung in world_q.worn_known(w, lord)) is known, (condition, pull)


def test_a_holder_hears_that_a_storm_wore_his_harbour_and_no_one_else_does():
    """A holder hears of the state of what he holds: the storm's fifth reaches the holder of the harbour's land wherever he stands. CONTROL: `site_news_step` 0, he is not told."""
    for step, told in ((200, True), (0, False)):
        w = _fresh()
        w.fixtures = w.fixtures.sweep("site_news_step", step)
        site = next(s for s in sorted(w.sites.values(), key=lambda s: s.id) if s.kind == "harbour"
                    and world_q.governing_hold(w, s.rung).subject not in world_q.presence(w, s.rung))      # an absent holder: presence tells him nothing
        holder = world_q.governing_hold(w, site.rung).subject
        card = next(c for c in tensions.deck() if c.id == "card_storm_on_the_quay")
        d = SeasonDriver(w)
        w.step = Step.MATTER
        M.CARD_EFFECTS[card.effects[0][0]](w, mint_token(w, WriteClass.MATTER), world_q.settlement_at(w, site.rung), card.effects[0][1], ROOT)
        events = list(w._emitted_by_write)
        w._emitted_by_write.clear()
        d.witness(mint_token(w, WriteClass.INTERIOR), events)
        assert (site.rung in world_q.worn_known(w, w.persons[holder])) is told
        hearers = {pid for pid, p in w.persons.items() if any(c.subject == site.id and c.predicate == "condition.worn" for c in p.ledger)}
        there = set(world_q.presence(w, site.rung))
        assert hearers - there == ({holder} if told else set()), hearers - there


def test_a_holder_who_heard_his_harbour_was_worn_hears_that_it_was_mended():
    """The holder is away: the storm tells him it fell, and another's mending, witnessed, tells him it rose, so he no longer knows the place worn."""
    w = _fresh()
    site = next(s for s in sorted(w.sites.values(), key=lambda s: s.id) if s.kind == "harbour"
                and world_q.governing_hold(w, s.rung).subject not in world_q.presence(w, s.rung))
    holder = world_q.governing_hold(w, site.rung).subject
    card = next(c for c in tensions.deck() if c.id == "card_storm_on_the_quay")
    d = SeasonDriver(w)
    w.step = Step.MATTER
    M.CARD_EFFECTS[card.effects[0][0]](w, mint_token(w, WriteClass.MATTER), world_q.settlement_at(w, site.rung), card.effects[0][1], ROOT)
    events = list(w._emitted_by_write)
    w._emitted_by_write.clear()
    d.witness(mint_token(w, WriteClass.INTERIOR), events)
    assert site.rung in world_q.worn_known(w, w.persons[holder])
    mender = next(p for p in world_q.presence(w, site.rung) if p != holder)
    w.tick += 1
    mended = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="a_mend", actor=mender, verb="restore", payload={"site": site.id})], w.fixtures.get("contest_max_depth"))
    w.log.extend(mended)
    assert "site.restored" in [e.kind for e in mended]
    assert holder not in world_q.presence(w, site.rung)
    d.witness(mint_token(w, WriteClass.INTERIOR), mended)
    assert site.rung not in world_q.worn_known(w, w.persons[holder])
