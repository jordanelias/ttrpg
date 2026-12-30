"""B12a.51 (`07_SE_ground_and_granaries` §4 (a), (b), (c) site loop; CP-T08-02): PLACES ARE ENDOWED BY TERRITORY.

`rosters.yaml: site_endowment` says which producing Sites a settlement is given at the world's making, keyed on the geography's territory
(and, past it, on the settlement); `data/fixtures.py::endowment_for` is the one reader and `boot/realm.py::build_realm`'s site loop the one
minter. The fixture `endowment_mode` ships `uniform` (today's placement, `harbour` and `seam` everywhere, THE CONTROL); `ground` is the arm.

THE FALSIFIERS, each able to see what it excludes: a territory's row not reaching the mint (T5 without its fields, T17 with a field); the
`uniform` arm's ids moving (the digest of the realm's whole Site id set, read before the item); a table that lets a territory with a
settlement go unplaced, a kind no roster carries, or an empty list load; an endowment that does not reach `produce` (under `ground` the
settlements still share one hunger band, which is the failure the source plants).
"""

from __future__ import annotations

import hashlib

import pytest

from ..boot import realm as boot_realm
from ..boot.realm import _slug, build_realm
from ..data import fixtures as FX
from ..data.fixtures import DEFAULT_FIXTURES, SUBSISTENCE_X1, endowment_for
from ..data.geography import area_of, geography, town_of
from ..data.rosters import roster
from ..gaps import Forbidden, Ungraded, expect_refusal
from ..harness import populated as POP
from ..harness import probes as P
from ..boot.chooser import chooser
from ..data.rosters import JOURNEY_VERBS
from ..harness.populated import run
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..loop.driver import SeasonDriver
from ..queries import world_q

GROUND = DEFAULT_FIXTURES.sweep("endowment_mode", "ground")          # the shipped arm since B12a.54
UNIFORM = DEFAULT_FIXTURES.sweep("endowment_mode", "uniform").sweep("training_mode", "uniform")        # the control: pinned where a test asserts the uniform arm's placement (no training Site either)
PRODUCING = ("harbour", "field")          # FIXTURE EDIT, NAMED (v19 MATERIALS): the `seam` kind is gone

# `uniform`'s whole Site id set (every kind, dwellings and garrisons too) as the realm built it BEFORE this item: 322 ids, their md5.
# `reading @198a6c76f`, `build_realm(0)`; the id set is seed-free (the cast moves, the map does not).
UNIFORM_SITE_COUNT, UNIFORM_SITE_DIGEST = 363, "6dfb12f8176313b09ed02799b8074ca3"


@pytest.fixture(autouse=True)
def _no_spoilage(monkeypatch):
    """This file isolates a mechanic that expects the stock it set: grain does not spoil here (`rosters.yaml: store_spoil`'s control, rate 0; B12c premise check shipped grain at 5)."""
    from engine.season.data import rosters
    monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], "grain", 0)


def _peopled() -> dict:
    """The geography's settlements that are given Sites: every row but an `unpeopled` ruin (MAP-1, `test_map1_southernmost.py`)."""
    return {sid: row for sid, row in geography()["settlements"].items() if not row.get("unpeopled")}


def _area(row: dict) -> str:
    """The old area a settlement row stands in: what `site_endowment` is keyed on."""
    return area_of(f"terr_{row['territory']}")


def _settlements(territory: str) -> list[str]:
    return [sid for sid, row in geography()["settlements"].items() if _area(row) == territory]


def _producing_at(w, sid: str) -> list:
    return sorted((s for s in w.sites.values() if s.rung == f"set_{_slug(sid)}" and s.kind in PRODUCING), key=lambda s: s.id)


def _towns() -> list:
    return [sid for sid in _peopled() if town_of(sid) == sid]


def test_ground_t5_holds_a_field_and_no_seam():
    w = build_realm(0, fixtures=GROUND)
    checked = 0
    for sid in _settlements("T5"):
        sites = _producing_at(w, sid)
        assert [s.kind for s in sites] == ["field", "field"], (sid, [s.id for s in sites])
        assert [s.id for s in sites] == [f"s_{_slug(sid)}_field", f"s_{_slug(sid)}_field_2"]
        checked += 1
    assert checked >= 3, "the loop asserted nothing: T5 holds no settlement"


def test_ground_t17_holds_no_producing_site():
    # FIXTURE EDIT, NAMED (v19 MATERIALS): the mining territory's row is `[]` where it was two seams; what is observed is still that the row reaches the mint.
    w = build_realm(0, fixtures=GROUND)
    checked = 0
    for sid in _settlements("T17"):
        kinds = [s.kind for s in _producing_at(w, sid)]
        assert kinds == [], (sid, kinds)
        checked += 1
    assert checked >= 3, "the loop asserted nothing: T17 holds no settlement"


def test_a_territory_with_a_settlement_and_no_row_refuses_at_load():
    kinds = set(roster("site_kinds"))
    settled = {sid: _area(row) for sid, row in geography()["settlements"].items() if not row.get("unpeopled")}
    provinces = set(geography()["areas"])
    ground = dict(FX.SITE_ENDOWMENT["ground"])
    FX._check_site_endowment(FX.SITE_ENDOWMENT["uniform"], ground, {}, kinds, settled, provinces)      # the shipped table loads
    refused = 0
    # FIXTURE EDIT, NAMED (v19 MATERIALS): an empty list is now a lawful row (a mining town), so the two "empty list" plants are a row that is no list at all.
    for name, (uniform, rows, over, exc) in {
        "no row for a territory holding a settlement": (["harbour"], {t: k for t, k in ground.items() if t != "T5"}, {}, Ungraded),
        "a kind outside site_kinds": (["harbour"], {**ground, "T5": ["orchard"]}, {}, Forbidden),
        "a row that is no list": (["harbour"], {**ground, "T5": "field"}, {}, Ungraded),
        "a uniform row that is no list": ("harbour", ground, {}, Ungraded),
        "a territory the map does not carry": (["harbour"], {**ground, "T99": ["field"]}, {}, Forbidden),
        "a settlement the map does not carry": (["harbour"], ground, {"S-999": ["field"]}, Forbidden),
    }.items():
        with expect_refusal(), pytest.raises(exc):
            FX._check_site_endowment(uniform, rows, over, kinds, settled, provinces)
        refused += 1
    assert refused == 6


def test_uniform_mints_todays_site_ids(tmp_path, monkeypatch):
    """Built without the torn ground's one Site (`wound`), as the digest was. The stored digest is of the world the type rows alone build. The shipped world is exactly that id set, plus each `venues/` fragment building's own
    Sites (its dwelling, and its `site:` if it has one), less the dwelling of a building a fragment `drop`s."""
    shipped = build_realm(0, wound=False, fixtures=UNIFORM)
    blocks = boot_realm.venues().get("settlements") or {}
    added = {f"s_{_slug(sid)}_{b['slug']}_{kind}" for sid, block in blocks.items() for b in block.get("buildings") or []
             for kind in ["dwelling", *([b["site"]["kind"]] if "site" in b else [])]}
    dropped = {f"s_{_slug(sid)}_{slug}_dwelling" for sid, block in blocks.items() for slug in block.get("drop") or []}
    # v19 HOLY PLACES: a town whose shrine a fragment writes is given no other, so without the fragments it gets one the shipped world has not
    dropped |= {f"s_set_{_slug(sid)}_shrine" for sid, block in blocks.items() for b in block.get("buildings") or [] if (b.get("site") or {}).get("kind") == "shrine"}
    assert any(i.endswith("_shrine") for i in dropped)
    monkeypatch.setattr(boot_realm, "VENUES_DIR", tmp_path)
    w = build_realm(0, wound=False, fixtures=UNIFORM)
    ids = sorted(w.sites)
    assert added and not added & set(ids) and dropped <= set(ids)
    assert set(shipped.sites) == (set(ids) - dropped) | added
    # FIXTURE EDIT, NAMED (v19 MATERIALS): the stored digest is unchanged; the one `seam` each peopled settlement no longer gets is added back before it is taken, so it shows nothing else moved.
    assert not [i for i in ids if i.endswith("_seam")]
    # and v19 HOLY PLACES: the shrines a town's crowd brings are taken out of it, for the same reason
    before = sorted([*(i for i in ids if w.sites[i].kind != "shrine"), *(f"s_{_slug(sid)}_seam" for sid in _peopled())])
    assert (len(before), hashlib.md5("\n".join(before).encode()).hexdigest()) == (UNIFORM_SITE_COUNT, UNIFORM_SITE_DIGEST)
    checked = 0
    for sid in _peopled():
        assert [s.id for s in _producing_at(w, sid)] == [f"s_{_slug(sid)}_harbour"]
        checked += 1
    assert checked >= 37


def test_a_settlement_override_comes_before_its_territory_row(monkeypatch):
    # FIXTURE EDIT, NAMED (v19 MATERIALS): the planted override is a school where it was a seam, and the uniform arm is a harbour alone.
    sid = _settlements("T5")[0]
    assert endowment_for(GROUND, sid, "T5") == ("field", "field")
    assert endowment_for(UNIFORM, sid, "T5") == ("harbour",)
    monkeypatch.setattr(FX, "SITE_ENDOWMENT", {**FX.SITE_ENDOWMENT, "settlement": {sid: ("school",)}})
    assert endowment_for(GROUND, sid, "T5") == ("school",)
    assert endowment_for(GROUND, _settlements("T5")[1], "T5") == ("field", "field")
    assert endowment_for(UNIFORM, sid, "T5") == ("harbour",)          # the control reads no override
    monkeypatch.setattr(FX, "SITE_ENDOWMENT", {**FX.SITE_ENDOWMENT, "settlement": {sid: ()}})
    assert endowment_for(GROUND, sid, "T5") == ()                     # an empty override is a row, not a missing one


def _bands(w) -> dict:
    """The populated settlements' bands: `empty` (no cohort resides there, B12b.37) is no hunger reading and is left out."""
    return {b: n for b, n in POP.census(w)["hunger_by_settlement"].items() if b != "empty"}


def test_ground_reaches_produce_the_settlements_do_not_share_one_band():
    """THE SOURCE'S FALSIFIER: under `ground`, after the first yield, some settlements hold grain and some none (a territory of fields yields grain and a
    territory with no producing Site yields none); under `uniform` every one holds it. Read on the stock, not the hunger band: a town with none is fed by the fields (ED-SE-0098)."""
    x1 = ("subsistence_weight", SUBSISTENCE_X1)                         # B12b.44: the one-band uniform realm is sized at the x1 arm
    # nor is a year's weather (`season_spell_draw`'s control, B98.29: a regional spell lowers one
    # settlement's yield under either arm, which is a band the ground did not make)
    ground, uniform = (build_realm(0, fixtures=GROUND.sweep(*x1).sweep("season_laps", 1).sweep("season_spell_draw", ())),
                        build_realm(0, fixtures=UNIFORM.sweep(*x1).sweep("season_laps", 1).sweep("season_spell_draw", ())))
    # v17 M.C: nobody goes to another town here. In ninety days the hungry have time to go to a neighbour (at `set_s_028`, days 44 and 69), whose larder then feeds twice the mouths: a band the people
    # made and not the ground.
    for w in (ground, uniform):
        w.tick = 2          # the harvest season (v19 FIELDS)
        SeasonDriver(w).season(chooser(w, verbs=resolvable_verbs() - JOURNEY_VERBS), None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    g, u = _bands(ground), _bands(uniform)
    # B11F1.04: cohorts now migrate within the season, and a hungry arm empties a different number of settlements than a fed one, so the arms no longer hold the SAME number of
    # POPULATED settlements (36 against 35, measured). What stays comparable is the census's cover: each arm reads every settlement of the realm once, `empty` ones included.
    # v17 M.D: each against its OWN settlements: a raze that succeeds in one arm leaves it a settlement fewer than the other (`set_s_006`, day 3, under `ground`).
    covered = [(sum(POP.census(w)["hunger_by_settlement"].values()), sum(1 for r in w.rungs.values() if r.kind == "settlement")) for w in (ground, uniform)]
    # v19 PROVINCES: twenty peopled towns, three ruins and the Altonian town, where the map's thirty-seven peopled entries were each a settlement; the seventeen others are read in their town's band.
    assert len(_towns()) == 20 and all(read == standing >= 23 for read, standing in covered), covered
    assert sum(g.values()) >= 18 and sum(u.values()) >= 18, (g, u)
    grows = [{bool((w.rungs[rid].stores or {}).get("grain")) for rid in (f"set_{_slug(sid)}" for sid in _towns()) if rid in w.rungs} for w in (ground, uniform)]       # one razed since holds nothing
    assert grows == [{True, False}, {True}], grows


# --- B12a.52: THE TREASURY IS THE GRANARY (`07_SE_treasury_granary_B` §4 (a), (b)) ------------------------------------------------------
def _ground_with(granary_seasons: int):
    # `hunger_severity_draw` False: "every seam cohort fell" would otherwise hold only if no keyed severity draw of the 10 or more is Overwhelming (multiple 0,
    # no fall; about 8% each at the shipped rows), green by luck of the draw; `test_territorial_subsistence.py` pins it the same way.
    # B12b.44: the harbour towns' own Sites cover both kinds at the x1 arm (grain 2, salt 1), so the plant names it.
    return GROUND.sweep("granary_seasons", granary_seasons).sweep("hunger_severity_draw", False).sweep("subsistence_weight", SUBSISTENCE_X1)


def _cohorts_by_settlement(w) -> dict:
    """`{set_<slug>: [cohort pid, ...]}` -- every cohort housed at or beneath each settlement rung, by the one reader of homes."""
    homes, out = world_q.home_of(w), {}
    for sid in _peopled():
        srid = f"set_{_slug(sid)}"
        out[srid] = sorted(pid for pid, h in homes.items() if w.persons[pid].is_cohort and srid in world_q.ancestry(w, h))
    return out


def _season(w, d=None):
    d = d or SeasonDriver(w)
    d.season(P.NOCHOOSE, question=None)
    return d


def test_every_draw_source_above_a_settlement_is_a_seat_rung():
    """THE FLIP'S GATE (`07_SE_treasury_granary_B` §4 (c), B12a.55), on the SHIPPED realm (`ground`, `granary_seasons` 4; no fixture override), seeds
    0 to 2, two seasons, no acts: every draw cell whose `source` lies ABOVE its settlement names a rung at which an Office sits, and at each seed
    at least one such cell exists. The towns' own stock is emptied at the start: a lord's store feeds a town last (ED-SE-0098). (Red at `granary_seasons` 0.)"""
    checked = 0
    for seed in range(3):
        w = build_realm(seed)
        d, seats, here = None, {o.rung for o in w.offices.values() if o.rung is not None}, 0
        for r in w.rungs.values():
            if r.kind == world_q.HUNGER_KIND:
                r.stores = {}
        for _ in range(2):
            for home, cells in world_q.subsistence_draw(w).values():      # the draw the stores as they stand give = MATTER's next one (no act writes between)
                chain = world_q.ancestry(w, home)
                above = chain[next(i for i, r in enumerate(chain) if w.rungs[r].kind == world_q.HUNGER_KIND) + 1:]
                for _kind, (_want, _take, src) in cells.items():
                    if src in above:
                        assert src in seats, (seed, home, src, sorted(seats))
                        here += 1
            d = _season(w, d)
        assert here >= 1, f"seed {seed}: no draw reached above its settlement"
        checked += here
    assert checked >= 3, "the loop asserted nothing"


def test_the_farm_towns_feed_the_highlands_with_no_granary_at_all():
    """ED-SE-0097, ED-SE-0098 (it read `test_ground_granaries_feed_the_highlands_then_run_down`, which asserted that a town of seams starves once its duchy's store is empty, beside
    farm towns with grain to spare). Seed 0, no acts, weather draw off: at `granary_seasons` 0 no lord holds any grain, and no cohort falls in two seasons, the seam towns' among them.
    Control: the same realm with the farm towns' stores emptied falls from season 0."""
    # FIXTURE EDIT, NAMED (v19 MATERIALS): the towns that grow nothing were the towns of seams; they are now the towns given no Site.
    seam_towns = {f"set_{_slug(sid)}" for sid, row in _peopled().items()
                  if not endowment_for(GROUND, sid, _area(row))}
    assert len(seam_towns) >= 10
    w, control = build_realm(0, fixtures=_ground_with(0)), build_realm(0, fixtures=_ground_with(0))
    full = {pid: p.body for pid, p in w.persons.items() if p.is_cohort}
    assert not any((r.stores or {}).get("grain") for r in w.rungs.values() if r.kind != world_q.HUNGER_KIND)
    assert not any((w.rungs[t].stores or {}).get("grain") for t in seam_towns)
    d = None
    for _ in range(2):
        d = _season(w, d)
        assert not w._subsistence_shortfall, w._subsistence_shortfall       # every mouth's demand was met (the capital's guard falls to a camp flux in season 0, which is no hunger)
    assert not [e for e in w.log if e.kind == "hunger.began"]
    assert all(w.persons[pid].body == full[pid] for srid in seam_towns for pid in _cohorts_by_settlement(w)[srid])
    for r in control.rungs.values():
        r.stores = {}
    seam = {pid for srid in seam_towns for pid in _cohorts_by_settlement(control)[srid]}
    _season(control)
    assert control._subsistence_shortfall, "the control is not short: the assertion above cannot see the failure"
    assert len(seam) >= 10 and all(control.persons[pid].body < full[pid] for pid in seam)
