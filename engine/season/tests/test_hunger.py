"""REM-50 -- `world_q.hunger(w, S)`: a settlement's hunger as a derived Query, and its line in `census`.

WHAT IS ASKED: it reads and writes nothing and `census` reports it, on `harness/scarce.build` (h); and on the
built realm every populated settlement starves before the first yield (i).

`hunger` has no caller in the loop (REM-51 is cut): only `census` reads it.
"""

from __future__ import annotations

from dataclasses import replace

import pytest

from ..harness import populated as POP
from ..boot.realm import build_realm, place_person
from ..data.fixtures import DEFAULT_FIXTURES, X1_FIXTURES
from ..data.matrix import WriteClass
from ..data.requires import SHORTFALL_PREDICATE
from ..gaps import Unspecified, expect_refusal
from ..harness import scarce as S
from ..loop.driver import SeasonDriver, mint_token
from ..loop.matter import _hardship_crossings
from ..queries import world_q
from ..queries import world_q as W
from ..queries.inputs import Eater, LarderInput, SubsistInput
from ..state.attribution import anchor_of
from ..state.carriers import Act, Rung, Site, Tenure
from ..state.world import World, decode, encode
from engine.substrate import composition


@pytest.fixture(autouse=True)
def _no_spoilage(monkeypatch):
    """This file isolates a mechanic that expects the stock it set: grain does not spoil here (`rosters.yaml: store_spoil`'s control, rate 0; B12c premise check shipped grain at 5)."""
    from engine.season.data import rosters
    monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], "grain", 0)


def test_h_it_reads_and_writes_nothing_and_the_census_reports_it():
    w = S.build()
    h0, stores0, log0 = w.content_hash(), {r: dict(x.stores or {}) for r, x in w.rungs.items()}, len(w.log)
    for rid in (S.HUNGRY, S.GRANARY):
        world_q.hunger(w, rid)
    assert w.content_hash() == h0 and len(w.log) == log0
    assert {r: dict(x.stores or {}) for r, x in w.rungs.items()} == stores0
    assert POP.census(w)["hunger_by_settlement"] == {"empty": 1, "starving": 1}      # the granary holds a steward and no cohort: nobody there to be fed (B12b.37)
    assert w.content_hash() == h0


def test_settlement_with_no_cohort_reads_empty():
    """B12b.37: a settlement no cohort resides under reads `empty`; one a cohort resides under at D == 0 (no `subsistence_weight`, so nothing is
    wanted) still reads `fed`, the control that only the cohort's absence moves the band."""
    w = S.build()
    assert world_q.hunger(w, S.GRANARY)[0] == "empty" and world_q.hunger(w, S.HUNGRY)[0] == "starving"
    bare = S.build(fixtures=DEFAULT_FIXTURES.sweep("subsistence_weight", {}))
    assert sum(world_q.demanded(bare, S.HUNGRY).values()) == 0 and any(p.is_cohort for p in bare.persons.values())
    assert world_q.hunger(bare, S.HUNGRY) == ("fed", 0, 0) and world_q.hunger(bare, S.GRANARY)[0] == "empty"


UNIFORM = DEFAULT_FIXTURES.sweep("endowment_mode", "uniform")
X1 = X1_FIXTURES    # B12b.44: the planted worlds below are sized at the x1 arm (grain 2, salt 1)


def test_i_on_the_built_realm_every_populated_settlement_starves_before_the_first_yield():
    """KEPT AS WRITTEN UNDER `uniform` (B12a.54): one Site of every kind at every settlement, so every larder is empty at build and the whole
    realm starves at once. The arm is pinned here because the shipped realm is `ground` since the flip; the uniform realm is its control."""
    realm = build_realm(0, fixtures=UNIFORM)
    draw = world_q.subsistence_draw(realm)
    hist = POP.census(realm)["hunger_by_settlement"]
    settlements = [r for r in sorted(realm.rungs) if realm.rungs[r].kind == world_q.HUNGER_KIND]
    assert list(hist) == sorted(hist) and sum(hist.values()) == len(settlements) >= 30, hist
    checked = 0
    for rid in settlements:
        if sum(world_q.demanded(realm, rid, draw).values()) > 0:
            assert world_q.hunger(realm, rid, draw)[0] == "starving", rid
            checked += 1
    assert checked >= 30, "the loop asserted nothing: no settlement carried a cohort"
    assert hist.get("starving", 0) == checked


def test_a_saved_world_holds_the_last_barriers_shortfall_that_the_next_barrier_reads():
    """B12b.40's `short_before` is the LAST barrier's `World._subsistence_shortfall`, so a snapshot must carry it: under `uniform` the whole realm
    starves in season 1, and `decode(encode(w))` holds that same record (it was empty before the frame). The control is the record itself:
    non-empty, so an empty decode could not pass."""
    realm = build_realm(0, fixtures=UNIFORM)
    POP.run(1, 0, w=realm)
    held = {pid: dict(kinds) for pid, kinds in realm._subsistence_shortfall.items()}
    assert held and all(held.values()), "no cohort was short: the round trip observed nothing"
    # B34.21: `decode` returns `Decoded(world, scenario)`, a refusal as a value. The fixtures are the world's OWN (`UNIFORM` plus the drawn tension's rows, B47.08).
    back = decode(encode(realm), realm.fixtures)
    assert isinstance(getattr(back, "world", None), World), repr(back)
    assert back.world._subsistence_shortfall == held


def test_i_under_ground_no_cohort_is_short_at_season_0():
    """B12a.55 (`07_SE_ground_and_granaries` §5, "no cohort short at season 0"), on the SHIPPED realm (`ground`, `granary_seasons` 4), seed 0: the
    draw the build's stores give leaves no populated settlement unmet, so no cohort under any is short. Control: the same realm with every store emptied is short everywhere (ED-SE-0098: at
    `granary_seasons` 0 the farm towns' surplus feeds the rest, so that arm is short nowhere)."""
    def short(realm):
        draw = world_q.subsistence_draw(realm)
        rids = [r for r in sorted(realm.rungs) if realm.rungs[r].kind == world_q.HUNGER_KIND
                and sum(world_q.demanded(realm, r, draw).values()) > 0]
        return [r for r in rids if world_q.hunger(realm, r, draw)[2] > 0], len(rids)
    gone, populated = short(build_realm(0))
    assert populated >= 30, "the loop asserted nothing: no settlement carried a cohort"
    assert gone == [], gone
    assert short(build_realm(0, fixtures=DEFAULT_FIXTURES.sweep("granary_seasons", 0)))[0] == []
    bare = build_realm(0)
    for r in bare.rungs.values():
        r.stores = {}
    assert len(short(bare)[0]) == populated, "the control is not short: the assertion cannot see the failure"


def test_a_severity_of_two_doubles_the_fall_and_zero_spares_it():
    """B12a.60 (`16_PESSIMIST_GAME_the_world_draws` edit 4): `settlements.subsist`, on a hand-built input with one eater short 3 units
    (wants 5 `grain`, the home holds 2), multiplies the fall by the eater's severity: none given is 1, 2 doubles it, 0 spares it."""
    def fall(severity):
        larder = LarderInput((("grain", 5),), (Eater("p1", "h", 1, True),), (("h", ("h",)),), (("h", (("grain", 2),)),))
        out = composition.require("settlements.subsist")(SubsistInput(larder, (("h", ("h",)),), 4, (("p1", 100),), severity))
        assert out.short_by_person == (("p1", (("grain", 3),)),), "the eater is not short 3: the arm cannot observe the multiplier"
        return {f.pid: f.body_after for f in out.falls}
    assert fall(()) == {"p1": 100 - 4 * 3}
    assert fall((("p1", 1),)) == {"p1": 100 - 4 * 3}
    assert fall((("p1", 2),)) == {"p1": 100 - 4 * 3 * 2}
    assert fall((("p1", 0),)) == {}


# B12a.61 (`16_PESSIMIST_GAME_the_world_draws` edit 3): THE HOST DRAWS THE SEVERITY PER HUNGRY EATER. The world is planted, not read off the realm
# (B12a.55's `granary_seasons` 4 leaves no cohort short at season 0): COHORTS settlements, each holding one cohort at weight 2 (want 6: grain 4,
# salt 2) and an empty larder, so every cohort is short its whole want (depth share 1, obstacle `hunger_depth_obstacle`). THE PLANT'S DEPTH
# [ASSUMPTION; basis: body_step 10 x 6 units short = 60 a season at the control; Failure's multiple 2 makes 120, Partial's 1 makes 60, Success's 0.5
# makes 30, Overwhelming's 0]: bodies at 100, so a Failure (120) kills in season 1, the control's fixed 60 kills every cohort together in season 2, and
# the drawn arm's first deaths fall in season 1 for some cohorts and in season 2 or never for others.
COHORTS, PLANTED_BODY, BASE_FALL = 36, 100, 10 * 6


def _planted(fixtures, seed: int = 0) -> World:
    w = World(world_seed=seed, fixtures=fixtures)
    w.rungs["R"], w.rungs["T"] = Rung("R", "realm"), Rung("T", "territory")
    w.add_tenure(Tenure("t_T", "T", "R", "contain", since=0))
    for i in range(COHORTS):
        sid = f"set{i:02d}"
        w.rungs[sid] = Rung(sid, "settlement")
        w.add_tenure(Tenure(f"t_{sid}", sid, "T", "contain", since=0))
        place_person(w, f"c{i:02d}", f"cohort {i}", sid, weight=2, body=PLANTED_BODY)
    w.manifest = {"contest": "seam.contest_resolver", "order": "core.canonical_order"}
    return w


def _seasons(w: World, seasons: int) -> dict:
    """Run MATTER `seasons` times; `{pid: (season it was first gone, or None; body at the end)}` over the cohorts planted (a dead cohort's body reads 0)."""
    pids = sorted(p for p, x in w.persons.items() if x.is_cohort)
    d, first = SeasonDriver(w), {}
    for season in range(1, seasons + 1):
        w.tick += 1
        d.matter(mint_token(w, WriteClass.MATTER), [])
        for pid in pids:
            if pid not in w.persons:
                first.setdefault(pid, season)
    return {pid: (first.get(pid), w.persons[pid].body if pid in w.persons else 0) for pid in pids}


def _arm(draw: bool, **rows):
    f = X1.sweep("hunger_severity_draw", draw).sweep("hunger_loss", "per_cohort")     # B98.31: these plants read the fall as `body_step x units short`, the control arm
    for name, value in rows.items():
        f = f.sweep(name, value)
    return f


def test_hunger_draw_on_bodies_diverge_and_first_deaths_differ():
    """A planted shortfall on every cohort, two seasons (eight in the source; A-114): with `hunger_severity_draw` on the cohorts' bodies are not all
    equal at the end and the season of first death differs between at least two cohorts. The control (the same plant at `False`) is the synchronized
    death the draw exists to break, one body and one first-death season for every cohort, so the assertions can see it."""
    off = _seasons(_planted(_arm(False)), 2)
    assert set(off.values()) == {(2, 0)}, "the control is not the synchronized death: the plant cannot see the draw"
    on = _seasons(_planted(_arm(True)), 2)
    checked = len(on)
    assert checked >= 30, "the loop asserted nothing: too few cohorts read"
    assert len({body for _, body in on.values()}) > 1, "every cohort ended at one body: the draw is a threshold"
    assert len({first for first, _ in on.values()}) >= 2, f"one first-death season for every cohort: {set(on.values())}"
    assert any(first == 1 for first, _ in on.values()), "no cohort died in season 1: the plant is too shallow to see a Failure"


def test_hunger_draw_off_is_the_base_hash():
    """The control: at `False` (the control arm; the shipped arm is True since B12a.62) no `hunger_severity` draw is taken, every cohort falls by exactly `body_step x units short` and so all
    bodies are equal, and the world's hash is the one the same season gives with the projection's severity stripped (`()`, what the base `subsist`
    reads); the drawn arm's hash differs from it, so the equality can fail."""
    drawn, real = [], world_q.draw_factory

    def spy(seed, tick_of):
        keyed = real(seed, tick_of)

        def draw(subject_id, purpose):
            drawn.append(purpose)
            return keyed(subject_id, purpose)
        return draw

    def hash_after(fixtures, strip: bool = False) -> str:
        w, real_input = _planted(fixtures), world_q.subsist_input
        if strip:
            world_q.subsist_input = lambda x: replace(real_input(x), severity=())
        try:
            _seasons(w, 1)
        finally:
            world_q.subsist_input = real_input
        return w.content_hash()

    world_q.draw_factory = spy
    try:
        w = _planted(_arm(False))
        ended = _seasons(w, 1)
    finally:
        world_q.draw_factory = real
    assert "hunger_severity" not in drawn, "the control took a hunger draw"
    assert len(ended) >= 30 and {body for _, body in ended.values()} == {PLANTED_BODY - BASE_FALL}, ended
    base = hash_after(_arm(False), strip=True)
    assert w.content_hash() == base
    assert hash_after(_arm(True)) != base, "the drawn arm moved nothing: the control cannot fail"


@pytest.mark.parametrize("row, bad", [("hunger_band_steps", {"Overwhelming": 0.0, "Success": 0.5, "Partial": 1.0}),
                                     ("hunger_band_steps", {"Overwhelming": 0.0, "Success": 0.5, "Partial": 1.0, "Failure": 2.0, "Fatal": 3.0}),
                                     ("hunger_body_pool", None), ("hunger_depth_obstacle", None)])
def test_the_arm_refuses_a_row_that_is_not_the_ladders(row, bad):
    """The arm on a `hunger_band_steps` whose keys are not exactly the ladder's four bands, or on a body or depth row left unset, refuses naming the row
    (`Unspecified`) and writes no body; the control (`False`) reads none of them and the season runs."""
    w = _planted(_arm(True, **{row: bad}))
    with expect_refusal(), pytest.raises(Unspecified, match=row):
        _seasons(w, 1)
    assert all(p.body == PLANTED_BODY for p in w.persons.values()), "the refused arm wrote a body"
    assert len(_seasons(_planted(_arm(False, **{row: bad})), 1)) == COHORTS


# B12b.14 (`09_WR_provided_arcs` edit 2, `H-211`): A FED BODY MENDS, BEHIND `body_mend`. One cohort at weight 2 (want 6: grain 4, salt 2) in one settlement.
def _mend_world(mend: bool, body: int = 495, stores=(("grain", 1000), ("salt", 1000)), ceiling: int | None = None, site_condition: int | None = None) -> World:
    w = World(world_seed=0, fixtures=X1.sweep("body_mend", mend))
    w.rungs["R"], w.rungs["T"], w.rungs["S"] = Rung("R", "realm"), Rung("T", "territory"), Rung("S", "settlement")
    w.add_tenure(Tenure("t_T", "T", "R", "contain", since=0))
    w.add_tenure(Tenure("t_S", "S", "T", "contain", since=0))
    w.rungs["S"].stores = dict(stores)
    place_person(w, "c", "cohort", "S", weight=2, body=body)
    if ceiling is not None:
        w.persons["c"].body_ceiling = ceiling
    if site_condition is not None:
        w.sites["s_harbour"] = Site("s_harbour", "S", "harbour", condition=site_condition)
    w.manifest = {"contest": "seam.contest_resolver", "order": "core.canonical_order"}
    return w


def _matter(w: World, seasons: int = 1) -> list:
    """Run MATTER `seasons` times; per season, the `condition.band_crossed` Events it emitted, as `[(anchor, id), ...]`."""
    d, per = SeasonDriver(w), []
    for _ in range(seasons):
        w.tick += 1
        n = len(w.log)
        d.matter(mint_token(w, WriteClass.MATTER), [])
        per.append([(anchor_of(w, e), e.id) for e in w.log[n:] if e.kind == "condition.band_crossed"])
    return per


def test_fed_cohort_mends_and_crosses_upward():
    """Fed in full (ration 1) from 495, below the `limited` floor (500): at `body_mend` True the body steps up by `body_step` (10) to 505, the upward
    crossing is emitted and anchored on the cohort. It never passes its ceiling (ceiling 500: it stops at 500, which still reaches the floor). A ration of
    one half or less writes no rise (a larder that gives 3 of the 6 units wanted)."""
    w = _mend_world(True)
    (crossed,) = _matter(w)
    assert w.persons["c"].body == 505 and [a for a, _ in crossed] == ["c"], (w.persons["c"].body, crossed)
    capped = _mend_world(True, ceiling=500)
    (crossed,) = _matter(capped)
    assert capped.persons["c"].body == 500 and [a for a, _ in crossed] == ["c"]
    held = _mend_world(True, stores=(("grain", 3),))     # wants grain 4 and salt 2, holds grain 3: takes 3 of 6, a ration of exactly one half
    _matter(held)
    assert held.persons["c"].body <= 495, "a half ration mended a body"


def test_body_mend_off_no_rise():
    """The control, the same plant at `body_mend` False (the shipped arm): the body stays 495 and no crossing is emitted; the fed body below the
    floor is what the True arm moves (`test_fed_cohort_mends_and_crosses_upward`), so the plant is not one that mends nothing."""
    w = _mend_world(False)
    assert _matter(w) == [[]] and w.persons["c"].body == 495


def test_downward_site_crossings_unchanged_by_the_upward_predicate():
    """MW-11's own control: the per-season count of crossings anchored on a SITE (a harbour at 810 wears across `bulk_shipping`'s 800) is the same with
    `body_mend` True and False, and nonzero (the control reads a crossing); the cohort's own upward crossing is what `True` adds."""
    def sites(per):
        return [sum(1 for a, _ in season if a != "c") for season in per]
    off, on = _matter(_mend_world(False, site_condition=810), 3), _matter(_mend_world(True, site_condition=810), 3)
    assert sum(sites(off)) >= 1, "the control reads no site crossing: the assertion cannot see a moved count"
    assert sites(on) == sites(off)


def test_field_provisioning_refused_on_empty_treasuries():
    """B12b.24 (`16_PESSIMIST_SE_B` R4, H-241's sweep arm 'True on empty treasuries'): the driver refuses `field_provisioning` True when no treasury the field
    reads (a seat rung, a held rung) holds one `subsistence_weight` ration. At `granary_seasons` 0 `build_realm(0)` stocks none, so construction refuses naming H-241;
    at the shipped 4 it constructs; at the class default `field_provisioning` False (`DEFAULT_FIXTURES`) nothing is read, so even the empty realm constructs."""
    on = DEFAULT_FIXTURES.sweep("field_provisioning", True)
    with expect_refusal(), pytest.raises(Unspecified, match="H-241"):
        SeasonDriver(build_realm(0, fixtures=on.sweep("granary_seasons", 0)))
    SeasonDriver(build_realm(0, fixtures=on))
    SeasonDriver(build_realm(0, fixtures=DEFAULT_FIXTURES.sweep("granary_seasons", 0)))


# B12b.39 (`16_PESSIMIST_SE_A` edit 1, F-PES-SE-01): A SHORT RUNG IS SHARED IN PROPORTION TO WANT. N cohorts of weight 2 (want 6: grain 4, salt 2) in one settlement.
def _shared_world(stores: dict, cohorts: int = 2, seed: int = 0) -> World:
    w = World(world_seed=seed, fixtures=_arm(False, body_mend=False))          # severity off: the fall is `body_step x units short`, not a drawn multiple; R04.c2d B37p.05: `body_mend` False, so the fall is read alone
    w.rungs["R"], w.rungs["T"], w.rungs["S"] = Rung("R", "realm"), Rung("T", "territory"), Rung("S", "settlement")
    w.add_tenure(Tenure("t_T", "T", "R", "contain", since=0))
    w.add_tenure(Tenure("t_S", "S", "T", "contain", since=0))
    w.rungs["S"].stores = dict(stores)
    for i in range(cohorts):
        place_person(w, f"c{i}", f"cohort {i}", "S", weight=2, body=PLANTED_BODY)
    w.manifest = {"contest": "seam.contest_resolver", "order": "core.canonical_order"}
    return w


def test_short_rung_is_shared_in_proportion_to_want():
    """Row 1: two cohorts of weight 2 on one rung holding grain 4, salt 2 each take grain 2, salt 1 and each falls 30 (`body_step` 10 x 3 short);
    `shortfalls` names the rung with the gap (grain 4, salt 2). The control, the rung holding grain 8, salt 4, feeds both and reports nothing."""
    w = _shared_world({"grain": 4, "salt": 2})
    out = composition.require("settlements.subsist")(world_q.subsist_input(w))
    assert {row.pid: {k: take for k, _, take, _, _ in row.cells} for row in out.draw.rows} == {"c0": {"grain": 2, "salt": 1}, "c1": {"grain": 2, "salt": 1}}
    assert out.shortfalls == (("S", (("grain", 4), ("salt", 2))),)
    _matter(w)
    assert [w.persons[p].body for p in ("c0", "c1")] == [PLANTED_BODY - 30] * 2, "the two cohorts did not fall alike: the rung was not shared"
    fed = _shared_world({"grain": 8, "salt": 4})
    assert composition.require("settlements.subsist")(world_q.subsist_input(fed)).shortfalls == (), "the control reports a gap: the plant cannot see the share"
    _matter(fed)
    assert [fed.persons[p].body for p in ("c0", "c1")] == [PLANTED_BODY] * 2


def test_odd_unit_varies_over_season_keys():
    """Row 2: three cohorts on a rung holding 4 grain (want 4 each): the takes sum to 4 and, over 200 season keys, the cohort that receives the odd unit
    varies (the falsifier for 'drawn': one cohort receiving it at 200 of 200)."""
    w, got, checked = _shared_world({"grain": 4}, cohorts=3), {}, 0
    for tick in range(200):
        w.tick = tick
        rows = composition.require("settlements.larder_draw")(world_q.larder_input(w)).rows
        takes = {row.pid: {k: t for k, _, t, _, _ in row.cells}["grain"] for row in rows}
        assert sum(takes.values()) == 4 and sorted(takes.values()) == [1, 1, 2], takes
        luck = max(takes, key=takes.get)
        got[luck] = got.get(luck, 0) + 1
        checked += 1
    assert checked == 200
    assert len(got) >= 2 and max(got.values()) < 200, f"one cohort received the odd unit at every key: {got}"


# B12b.40 (`16_PESSIMIST_SE_A` edit 2, D-69): A FIRST DEARTH IS REPORTED ONCE, at the season the crossing is made, never again while the dearth lasts.
def _reported(w: World, seasons: int) -> list:
    """Run MATTER `seasons` times; per season, `[(carrier event kind, rung, predicate, value), ...]` for every `shortfall:` Observation it logged."""
    d, per = SeasonDriver(w), []
    for _ in range(seasons):
        w.tick += 1
        n = len(w.log)
        d.matter(mint_token(w, WriteClass.MATTER), [])
        per.append([(e.kind, o.subject, o.predicate, o.value) for e in w.log[n:] for o in e.observed if str(o.predicate).startswith("shortfall:")])
    return per


def test_exact_multiple_granary_reports_once():
    """Row 3: two cohorts (want grain 8, salt 4 between them) and a territory rung above their settlement holding exactly one season's stock. Season 1 feeds
    them in full and empties it to zero keys; season 2 is the first they go unfed, and the dearth is reported ONCE, at the granary rung (the one that ever held the
    kind: not the settlement, the ladder's first), on a cohort's `body.changed` (no larder write there: it was empty); season 3, the same dearth, reports nothing.
    Control: a cohort fed every season (three seasons' stock) reports nothing."""
    w = _shared_world({})
    w.rungs["T"].stores = {"grain": 8, "salt": 4}
    got = _reported(w, 3)
    assert got[0] == [], "the season the stock met every mouth reported a dearth"
    assert got[1] == [("body.changed", "T", "shortfall:grain", 8), ("body.changed", "T", "shortfall:salt", 4)], got[1]
    assert got[2] == [], f"the dearth was reported again while it lasted: {got[2]}"
    assert sum(len(season) for season in got) == 2
    fed = _shared_world({})
    fed.rungs["T"].stores = {"grain": 24, "salt": 12}
    assert _reported(fed, 3) == [[], [], []], "a cohort fed every season reported a dearth: the plant cannot see the crossing"


def test_never_stocked_ladder_reports_once_at_its_first_rung():
    """D-69: a ladder that never held a key for the kind (every rung empty) reports once, at its FIRST rung (the settlement), the gap of both cohorts, in the
    first season, then nothing. With `body_step` 0 no body is written, so the crossing has no write to ride and is unreported (the control arm's note)."""
    w = _shared_world({})
    got = _reported(w, 3)
    assert got[0] == [("body.changed", "S", "shortfall:grain", 8), ("body.changed", "S", "shortfall:salt", 4)], got[0]
    assert got[1] == [] and got[2] == [], f"a dearth with no source was reported again: {got[1:]}"
    still = _shared_world({})
    still.fixtures = still.fixtures.sweep("body_step", 0)
    assert _reported(still, 2) == [[], []]


# B12b.41 (`16_PESSIMIST_SE_A` edit 3, R3): HUNGER IS A CAUSE. A hunger fall cites the last `stores.changed` at the rung its cohort was short at; the death cites the fall.
def test_hunger_death_cites_the_fall_and_the_store():
    """Row 4: two cohorts (want grain 8, salt 4 between them) and a territory rung holding exactly one season's stock. Season 1 feeds them and writes the
    debit (`stores.changed` at T); seasons 2 and 3 are the dearth (the body falls 60 a season from 100, so each dies in season 3). Every death Event's
    `causes[0]` is a `body.changed` whose `causes[0]` is a `stores.changed` at the granary rung T (not ROOT, not an earlier death); the first fall's too."""
    w = _shared_world({})
    w.rungs["T"].stores = {"grain": 8, "salt": 4}
    _seasons(w, 3)
    by_id = {e.id: e for e in w.log}
    deaths = [e for e in w.log if e.kind == "person.died"]
    assert sorted(anchor_of(w, e) for e in deaths) == ["c0", "c1"], "both cohorts should have starved by season 3: the plant cannot see the death"
    for death in deaths:
        fall = by_id[death.causes[0]]
        assert fall.kind == "body.changed" and anchor_of(w, fall) == anchor_of(w, death), "the death does not cite its own person's fall"
        store = by_id[fall.causes[0]]
        assert store.kind == "stores.changed" and anchor_of(w, store) == "T", f"the fall cites {store.kind} at {anchor_of(w, store)}, not the granary"
    first = [e for e in w.log if e.kind == "body.changed" and anchor_of(w, e) == "c0"][0]
    assert by_id[first.causes[0]].kind == "stores.changed"


# B12b.42 (`16_PESSIMIST_SE_A` edit 4, R4): `tend` DECLINES A COHORT THE LARDER CANNOT FEED. The conjunct reads the draw's own cells for the cohort.
def _tend(w: World, subject: str):
    """A weight-1 tender at the settlement folds one `tend` on `subject` (the task draw off: a lost draw is `tend.failed`, a different thing from the refusal
    under test): `(the Event kinds it emitted, the subject's body after)`."""
    w.fixtures = w.fixtures.sweep("task_draw_arm", "off").sweep("tend_share", 1.0)      # R04.c2d B37p.04: the whole headroom is the control; the refusal is what is asked
    act = Act(id=f"tend_{subject}", actor="tender", verb="tend", payload={"subject": subject})
    out = SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
    return [e.kind for e in out], w.persons[subject].body


def test_tend_refused_on_an_unfed_cohort():
    """Row 5: a cohort short in the draw (the settlement holds half what two cohorts want) is refused at the `fed` clause and its body stays; the same cohort
    the larder feeds in full is tended to the scale (the control: the fed arm unchanged); a weight-1 person is no eater, his gap is none, and he is tended."""
    scale = DEFAULT_FIXTURES.get("condition_scale")
    short = _shared_world({"grain": 4, "salt": 2})
    place_person(short, "tender", "tender", "S", body=PLANTED_BODY)
    assert _tend(short, "c0") == (["tend.refused"], PLANTED_BODY), "an unfed cohort was tended"
    fed = _shared_world({"grain": 8, "salt": 4})
    place_person(fed, "tender", "tender", "S", body=PLANTED_BODY)
    assert _tend(fed, "c0") == (["body.tended"], scale), "the fed control was not tended: the plant cannot see the refusal"
    assert _tend(short, "tender") == (["body.tended"], scale), "a weight-1 person was refused for a hunger he does not have"


def test_tend_heals_the_last_point():
    """GOODS/2: a person one point short of whole is tended whole at the shipped `tend_share` (a share of one point is not rounded away)."""
    scale = DEFAULT_FIXTURES.get("condition_scale")
    w = _shared_world({"grain": 8, "salt": 4})
    place_person(w, "tender", "tender", "S", body=scale)
    place_person(w, "hurt", "hurt", "S", body=scale - 1)
    w.fixtures = w.fixtures.sweep("task_draw_arm", "off")
    assert w.fixtures.get("tend_share") < 1.0, "the control: at a whole share there is no last point to round"
    act = Act(id="tend_hurt", actor="tender", verb="tend", payload={"subject": "hurt"})
    out = SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert ([e.kind for e in out], w.persons["hurt"].body) == (["body.tended"], scale)


# B12b.44 (CR-22, H-11): HUNGER BINDS. The per-head weights ship at x5, chosen by the reading rule on `H-11` under its reading (a): a settlement
# counts as below `fed` only where the per-head term makes it so, i.e. it reads `fed` once the term is dropped (want = `Person.weight`, every
# kind's weight 1). The dropped-term reading is taken on the same world at the same stores (the fixture swept for the read only; `hunger` and
# `subsistence_draw` write nothing): settlements that hold no eaten store of their own (they eat from the treasury above, REM-50's limit 1) read
# below `fed` under any weight, and this is what keeps them out of the count.
def _below_fed(w) -> set:
    """The settlements REM-50 reads below `fed` (not `fed`, not `empty`), from the next draw, as `census`' `hunger_by_settlement` counts them."""
    draw = world_q.subsistence_draw(w)
    return {r for r in sorted(w.rungs) if w.rungs[r].kind == world_q.HUNGER_KIND
            and world_q.hunger(w, r, draw)[0] not in (world_q.HUNGER_FED, world_q.HUNGER_EMPTY)}


def _below_fed_by_the_per_head_term(w) -> set:
    shipped, fixtures = _below_fed(w), w.fixtures
    w.fixtures = fixtures.sweep("subsistence_weight", {k: 1 for k in fixtures.get("subsistence_weight")})
    try:
        dropped = _below_fed(w)
    finally:
        w.fixtures = fixtures
    return shipped - dropped


def test_shipped_arm_reads_below_fed_after_season_one():
    """The exit at two seasons (A-114), seeds 0-2, the shipped realm: after season 2, on a quarter of its stock, at least one settlement reads below `fed` that the dropped
    per-head term reads `fed` (reading (a)); and, the season-0 floor rule, no cohort's body crosses a `band_floors.body` floor in season 1. At x1
    the count is 0 at every seed (B12b.44's reading: the below-`fed` set is the same with the term dropped), so the assertion can fail."""
    floors = DEFAULT_FIXTURES.get("band_floors")["body"].values()
    checked = 0
    for seed in (0, 1, 2):
        w = build_realm(seed)
        before = {pid: p.body for pid, p in w.persons.items() if p.is_cohort}
        POP.run(1, seed, w=w)
        crossed = [pid for pid, b in before.items()
                   if pid not in w.persons or any(b >= f > w.persons[pid].body for f in floors)]
        assert crossed == [], f"seed {seed}: a cohort's body crossed a floor (or it died) in season 1 at the shipped arm: {crossed}"
        POP.run(1, seed, w=w)
        for r in w.rungs.values():             # ED-SE-0098: a town is short only where the realm is, so the realm is left a quarter of its stock
            r.stores = {k: n // 4 for k, n in (r.stores or {}).items()}
        assert _below_fed_by_the_per_head_term(w), f"seed {seed}: no settlement reads below `fed` by the per-head term after season 2"
        checked += 1
    assert checked == 3


# B22.36 (`H-241`): THE SHIPPED REALM FIELDS WHAT ITS LEVY MUSTERS -- `build_realm` reads `REALM_FIXTURES`, `field_provisioning` False, when it is handed no fixtures and no cap
# (the B12b.47 flip is reverted); the supply arm is read by sweeping it ON over the same realm. The field is the adapter's, called as `test_levy_feed.py` calls it, on the BARE realm.
# B30.05: two persons against six on the bare realm now route to the SQUAD entry, which reads no `troops_a`/`troops_b`; `_shipped_field` forces the headcount entry so these two tests read
# the levy arm's bound on it, as the module's own rule. What the shipped route does with the ration is `test_levy_feed.py`'s squad-route test.
def _shipped_field(stores: dict, fixtures=None):
    """The bare `build_realm(0)` (no fixtures handed in), the march seat's treasury PLANTED at `stores`, one field's troops as the adapter hands them."""
    from types import SimpleNamespace
    from engine.season.seam.wrappers import mass_battle as MB
    from . import test_levy_feed as LF
    w = build_realm(0, fixtures=fixtures)
    SeasonDriver(w)                                   # registers the module entries the adapter calls (and runs the B12b.24 refusal)
    w.rungs[LF.TREASURY_A].stores = dict(stores)
    seen: list = []
    real = composition.require("mass_battle.resolve_field")

    def fn(inp, rng, **kw):
        seen.append((tuple(sum(s) for s in inp.weights), kw))
        return real(inp, rng, **kw)
    mp = pytest.MonkeyPatch()
    try:
        mp.setattr(MB, "entry_for", lambda prize, module: (SimpleNamespace(fn=fn), None))
        mp.setattr(MB, "squad_field", lambda w, inp: False)      # B30.05, as test_levy_feed.py's `_recording`
        LF._provider_field(w, LF._march_act())
    finally:
        mp.undo()
    return w, seen[-1]


SUPPLY_ON = DEFAULT_FIXTURES.sweep("field_provisioning", True)    # the arm B22.36 reverted in the shipped realm, swept ON over the same build


def test_grain_only_treasury_fields_troops():
    """U5d_SE §4's gate, B22.36: the SHIPPED realm fields the whole weight whatever its seat treasury holds (the levy decides the field's size), and with the supply
    arm swept ON a treasury holding one whole grain ration and no salt fields one of the attacker's two (`field_ration_kinds` `("grain",)`: a grain-only treasury is not a bound of 0)."""
    w0 = build_realm(0)
    assert w0.fixtures.get("field_provisioning") is False and tuple(w0.fixtures.get("field_ration_kinds")) == ("grain",)
    ration = world_q.field_ration(build_realm(0, fixtures=SUPPLY_ON))
    assert set(ration) == {"grain"} and ration["grain"] > 0, ration
    _, (weights, kw) = _shipped_field({"grain": ration["grain"]})
    assert kw["troops_a"] == weights[0] == 2, "the shipped realm did not field the whole weight"
    _, (oweights, okw) = _shipped_field({"grain": ration["grain"]}, fixtures=SUPPLY_ON)
    assert oweights[0] == 2 and okw["troops_a"] == 1, (oweights, okw)


def test_empty_treasury_side_fields_fewer_than_a_full_one():
    """IN-52's falsifier, B22.36: in the shipped realm an empty treasury fields the whole weight as a full one does (the levy decides); with the supply arm swept ON the
    attacker's empty treasury fields 0 (the crash floor lifts it) where a full one fields its whole weight -- the bound is what differs."""
    _, (weights, empty_kw) = _shipped_field({})
    assert empty_kw["troops_a"] == weights[0] == 2, "the shipped realm fielded fewer than the whole weight on an empty treasury"
    _, (_, on_empty) = _shipped_field({}, fixtures=SUPPLY_ON)
    _, (oweights, on_full) = _shipped_field({"grain": 10_000}, fixtures=SUPPLY_ON)
    assert on_empty["troops_a"] == 0 and on_full["troops_a"] == oweights[0] == 2, (on_empty, on_full)


def _starved_town():
    """The short town after one season on the real chooser (`scarce.governed`: the cohort at `set_hungry`, the reeve whose seat reaches it, the far reeve whose seat does not),
    each man told who holds the seats (`seed_seat_news`) -- so the cohort's own ledger holds a shortfall claim about its town and names its reeve."""
    from ..boot.chooser import chooser
    from ..boot.realm import seed_seat_news
    from ..loop.driver import resolvable_verbs
    w = S.governed(0, DEFAULT_FIXTURES.sweep("hunger_loss", "per_head").sweep("larder_walk", "first"))      # S-R04.c6.03: this town is short at the old walk
    w.persons[S.POPULACE].weight = 2
    seed_seat_news(w)
    SeasonDriver(w).season(chooser(w, verbs=resolvable_verbs() - {"petition"}), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return w


def _person_stamped(w, pid) -> set:
    """The ids the first question `pid` is asked carries as plain `Person`-classed referents."""
    qs = world_q.questions_for(w, w.persons[pid])
    return {i for i, c in (qs[0].classes if qs else ()) if c == "Person"}


def test_a_starving_towns_resident_is_asked_about_its_governor():
    """B21s.03 (v14 D-33): a resident who holds a sign of unrest about his own town (`person_q.stability` below 0: here the larder's shortfall claim) is asked about the
    holder his own ledger names over it -- the reeve, as a `Person` on his head question -- and not about the far reeve, whose seat does not reach it. Controls: a
    resident of a town with no such sign (the same cohort with its shortfall claims struck from his ledger) is asked about nobody."""
    from ..queries.person_q import stability
    w = _starved_town()
    p = w.persons[S.POPULACE]
    assert stability(p, S.HUNGRY, w.fixtures.get("estimate_window_seasons")) < 0, "control failed -- the cohort holds no sign of unrest about its town"
    stamped = _person_stamped(w, S.POPULACE)
    assert S.REEVE in stamped and S.FAR_REEVE not in stamped, stamped
    p.ledger[:] = [c for c in p.ledger if str(c.predicate).partition(":")[0] != SHORTFALL_PREDICATE]
    assert stability(p, S.HUNGRY, w.fixtures.get("estimate_window_seasons")) == 0 and S.REEVE not in _person_stamped(w, S.POPULACE), "a resident with no sign of unrest was asked about his governor"


# v17 HARDSHIP/1 (S3e): HUNGER AND DEARTH HAVE A START AND AN END. `loop/matter.py::_hardship_crossings` writes one Event where a settlement starts starving and
# one where it next reads `fed`, and the same pair for the realm; it records and does nothing else.
def _four_towns() -> World:
    w = World(world_seed=0, fixtures=X1)
    w.rungs["R"], w.rungs["T"] = Rung("R", "realm"), Rung("T", "territory")
    w.add_tenure(Tenure("t_T", "T", "R", "contain", since=0))
    for sid in ("s0", "s1", "s2", "s3"):
        w.rungs[sid] = Rung(sid, "settlement")
        w.add_tenure(Tenure(f"t_{sid}", sid, "T", "contain", since=0))
        place_person(w, f"c_{sid}", f"cohort {sid}", sid, weight=2, body=PLANTED_BODY)
    w.manifest = {"contest": "seam.contest_resolver", "order": "core.canonical_order"}
    _feed(w, "s0", "s1", "s2", "s3", seasons=10)
    return w


def _feed(w: World, *towns: str, seasons: int) -> None:
    """Set each town's stores to `seasons` of its own need: 0 starves it, 1 leaves it `lean` (no mouth unfed, under two seasons), 10 is `fed`."""
    for sid in towns:
        need = world_q.demanded(w, sid)
        w.rungs[sid].stores = {kind: units * seasons for kind, units in need.items()}


def _hardship(w: World) -> list:
    """`(kind, place)` of every hunger and dearth Event, in log order."""
    return [(e.kind, e.observed[0].subject) for e in w.log if e.kind.startswith(("hunger.", "dearth."))]


def _season_of_hardship(w: World) -> None:
    w.tick += 1
    _hardship_crossings(w)


def test_stores_hovering_at_the_line_write_one_start_and_a_fed_town_writes_one_end():
    w = _four_towns()
    _season_of_hardship(w)
    assert _hardship(w) == [], "a fed realm recorded a hardship"
    for seasons_held in (0, 1, 0, 1):
        _feed(w, "s0", seasons=seasons_held)
        _season_of_hardship(w)
    turns = [("hunger.began", "s0"), ("hunger.ended", "s0")]
    assert (world_q.hunger(w, "s0")[0], _hardship(w)) == ("fed", turns * 2), "a town is fed or it is not (ED-SE-0097): one season's food is enough for one season"
    home = next(t for t in w.persons["c_s0"].tenures if t.kind == "contain" and t.live)
    _feed(w, "s0", seasons=0)
    _season_of_hardship(w)
    home.object = "s1"
    _season_of_hardship(w)
    assert _hardship(w) == turns * 2 + turns[:1], "an empty larder nobody was home to draw on was logged as a town fed"
    home.object = "s0"
    _feed(w, "s0", seasons=10)
    _season_of_hardship(w)
    _season_of_hardship(w)
    assert _hardship(w) == turns * 3
    began, ended = [e for e in w.log if e.kind.startswith("hunger.")][-2:]
    assert ended.causes == [began.id] and ended.emitted_at > began.emitted_at


def test_dearth_opens_at_half_the_peopled_towns_and_closes_under_a_quarter():
    w = _four_towns()
    _feed(w, "s0", seasons=0)
    _season_of_hardship(w)
    assert ("dearth.began", "R") not in _hardship(w), "a quarter of the towns opened a dearth"
    _feed(w, "s1", seasons=0)
    _season_of_hardship(w)
    assert _hardship(w)[-1] == ("dearth.began", "R")
    assert W.flows_in(w).eras[-1].conditions == ("dearth",), "the era reads dearth, and reads no settlement's hunger"
    _feed(w, "s0", seasons=10)
    _season_of_hardship(w)
    assert ("dearth.ended", "R") not in _hardship(w), "exactly a quarter still hungry is not under a quarter"
    _feed(w, "s1", seasons=10)
    _season_of_hardship(w)
    assert _hardship(w)[-2:] == [("hunger.ended", "s1"), ("dearth.ended", "R")]
    assert [k for k, _ in _hardship(w)].count("dearth.began") == 1
    abroad = _four_towns()
    for sid in ("far0", "far1", "far2"):                                 # settlements under no realm: hungry, and no part of the realm's share
        abroad.rungs[sid] = Rung(sid, "settlement")
        place_person(abroad, f"c_{sid}", f"cohort {sid}", sid, weight=2, body=PLANTED_BODY)
    _season_of_hardship(abroad)
    assert [k for k, _ in _hardship(abroad)] == ["hunger.began"] * 3, "settlements outside the realm made a dearth of it"
    empty = _four_towns()
    _feed(empty, "s0", "s1", seasons=0)
    _season_of_hardship(empty)
    for pid in sorted(empty.persons):
        del empty.persons[pid]
    empty.tick += 1
    _hardship_crossings(empty)
    assert _hardship(empty)[-1] == ("dearth.ended", "R"), "a realm with nobody left kept its dearth"
    w.tick += 1
    assert [t.kind for t in W.troubles(w) if t.closed is None] == []      # v17 S4: the era keeps what stood inside it; nothing stands now


def test_matter_records_the_hardship_and_it_harms_and_prompts_no_one():
    """Through the barrier: the Event is logged, is not among what MATTER returns to be witnessed, and carries no change."""
    w = _four_towns()
    _feed(w, "s0", "s1", seasons=0)
    w.tick += 1
    emitted = SeasonDriver(w).matter(mint_token(w, WriteClass.MATTER), [])
    logged = [e for e in w.log if e.kind.startswith(("hunger.", "dearth."))]
    assert [e.kind for e in logged] == ["hunger.began", "hunger.began", "dearth.began"]
    assert all(e.changes == [] for e in logged) and not {e.id for e in logged} & {e.id for e in emitted}


def test_troubles_reads_each_towns_hunger_as_its_own_matter_and_the_dearth_as_major():
    """v17 S3c's reading over the hardship rows: one matter per town and one for the realm, each closed by its own Event."""
    w = _four_towns()
    _feed(w, "s0", "s1", seasons=0)
    _season_of_hardship(w)
    _feed(w, "s0", seasons=10)
    _season_of_hardship(w)
    got = [(t.kind, t.place, t.closed is None, t.major) for t in W.troubles(w)]
    assert got == [("hunger", "s0", False, False), ("hunger", "s1", True, False), ("dearth", "R", True, True)], got


@pytest.mark.parametrize("how", ["emptied", "razed"])
def test_a_starving_town_with_nobody_left_ends_its_hunger(how):
    """A town that is emptied or razed while starving has nobody left to be hungry: its hunger ends once, citing its start, and no matter of it
    stands. CONTROL: its neighbour, still starving and peopled, keeps its own."""
    w = _four_towns()
    _feed(w, "s0", "s1", seasons=0)
    _season_of_hardship(w)
    began = {e.observed[0].subject: e.id for e in w.log if e.kind == "hunger.began"}
    del w.persons["c_s0"]
    if how == "razed":
        del w.rungs["s0"]
    _season_of_hardship(w)
    _season_of_hardship(w)
    ended, = [e for e in w.log if e.kind == "hunger.ended"]
    assert (ended.observed[0].subject, ended.causes) == ("s0", [began["s0"]])
    assert [t.place for t in W.troubles(w) if t.kind == "hunger" and t.closed is None] == ["s1"]
