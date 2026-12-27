"""v9 IN-21 -- FORCE-WEATHER: a keyed seasonal draw on MATTER's yield term (`H-26`).

The draw is `world_q.season_factor_of`, read at the yield step in `loop/matter.py`; B12b.03 made it ONE keyed draw on the four-band ladder (pool
the place's endurance, obstacle the season's `hardship` plus the year's spell, the band choosing a factor of `rosters.yaml: season_band_factors`),
and a non-empty `season_factor_draw` (one entry per season of the year, `()` = off) is its switch. Each test asks the real MATTER barrier, never a
re-derivation of the arithmetic; the band factors and hardship are PLANTED here (the shipped factors are (1.25, 1.0, 0.8, 0.4) since B12b.43;
the degenerate control plants every band at 1.0).

THE FALSIFIERS, each with the failure it would show:
  * CONTROL: on the one-town world, the draw ON with every band factor planted at 1.0 (on but degenerate) reads the same as
    no table over two seasons -- a draw that perturbed the arithmetic when it multiplies by 1.0 would move it
    (the realm's own hashes are `_realm_goldens.py`'s);
  * DROUGHT: every band at 0.5 leaves the larder below the control arm's after the same barriers,
    and the control arm emits no `shortfall:` observation where the drought arm does;
  * KEYED: the same seed twice gives one hash; a different seed reads a different factor sequence; the season's hardship at a tick is the
    year's entry at `tick % len(year)` (the season of the year, read off the clock and stored nowhere).
"""

from __future__ import annotations

import hashlib

import pytest

from ..data.fixtures import SUBSISTENCE_X1
from ..data.matrix import Step, WriteClass
from ..data.requires import SHORTFALL_PREDICATE
from ..data.rosters import SEASONS_OF_YEAR
from ..gaps import Unspecified
from ..harness import populated as POP
from ..boot.realm import build_realm
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Person, Rung, Site, Tenure
from ..state.world import World

DEFAULT = POP.P.DEFAULT_FIXTURES


@pytest.fixture(autouse=True)
def _no_spoilage(monkeypatch):
    """This file sizes a world by exact stocks: grain does not spoil here (`rosters.yaml: store_spoil`'s control, rate 0; B12c premise check shipped grain at 5)."""
    from engine.season.data import rosters
    monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], "grain", 0)


def _digest(w) -> tuple:
    seq = [f"{e.kind}|{e.id}" for e in w.log]
    return len(seq), hashlib.sha256("\n".join(seq).encode()).hexdigest()

# H-26's switch, as tables: a year of four seasons each time. The entries are read by nothing; the draw's size is `season_band_factors`.
YEAR = 4
UNIT = ((1.0,),) * YEAR                        # the draw on: degenerate only with `ONE_BANDS` planted (its entries are read by nothing)
#: Planted weather factors: every kind of weather at 1.0 is the degenerate control; a drought is every kind at 0.5; the spread reads three values.
ONE_BANDS = {"good": 1.0, "ordinary": 1.0, "bad": 1.0}
DROUGHT_BANDS = {"good": 0.5, "ordinary": 0.5, "bad": 0.5}
SPREAD_BANDS = {"good": 2.0, "ordinary": 1.0, "bad": 0.5}
#: Planted hardship by season, so every band has support (pool 6 at the shipped `pool_add`, hardship 0 clears the obstacle in most draws).
HARDSHIP = (0, 2, 4, 6)


def _plant(monkeypatch, bands, hardship=None):
    """Plant the weather factors, a harvest in every season (these read the weather, not the year: v19 FIELDS brings the grain in at autumn) and,
    where given, the season's hardship (shipped 0)."""
    monkeypatch.setattr(world_q, "SEASON_BAND_FACTORS", bands)
    terms = {s: {**t, "yield": 1.0} for s, t in world_q.SEASON_TERMS.items()}
    if hardship is not None:
        terms = {s: {**t, "hardship": h} for (s, t), h in zip(terms.items(), hardship)}
    monkeypatch.setattr(world_q, "SEASON_TERMS", terms)


def _matter(w):
    """MATTER alone, through the real barrier and a real MATTER token (the `24f` tests' helper)."""
    d = SeasonDriver(w)
    w.step = Step.MATTER
    return d.matter(mint_token(w, WriteClass.MATTER), [])


# --- a world where the control feeds everyone and a drought does not -----------------------------
# Test data, not a claim about Valoria's economy: one harbour at full condition (40 grain, 30 salt a
# season at factor 1) under a cohort that eats 30 grain and 15 salt a season at the shipped
# `subsistence_weight`, opening with exactly one season's want. Control: surplus every season.
# Drought (x0.5): the yield falls to 20 grain, so the second draw runs the larder dry.
TOWN, COHORT = "set_town", "p_town_folk"
# [JUSTIFIED: a test-fixture size, not a game value -- 15 mouths want 30 grain and 15 salt a season at the shipped weights, sized so a 0.5 yield cannot cover them and a 1.0 yield can]
COHORT_WEIGHT = 15
# [JUSTIFIED: a test-fixture stock, not a game value -- exactly one season's want, so the first draw empties nothing early]
OPENING = {"grain": 30, "salt": 15}


def _town(table, seed: int = 0) -> World:
    w = World(seed, DEFAULT.sweep("season_factor_draw", table).sweep("subsistence_weight", SUBSISTENCE_X1))   # B12b.44: the town is sized at the x1 arm
    scale = w.fixtures.get("condition_scale")
    for rid, kind, stores in (("r_realm", "realm", None), ("terr_town", "territory", None),
                              (TOWN, "settlement", dict(OPENING))):
        w.rungs[rid] = Rung(rid, kind, stores=stores)
    w.add_tenure(Tenure("t_in_0", "terr_town", "r_realm", "contain", 0))
    w.add_tenure(Tenure("t_in_1", TOWN, "terr_town", "contain", 0))
    w.sites["s_town_harbour"] = Site("s_town_harbour", TOWN, "harbour", condition=scale)
    w.persons[COHORT] = Person(COHORT, "the town folk", weight=COHORT_WEIGHT)
    w.rungs[COHORT] = Rung(COHORT, "person")
    w.add_tenure(Tenure("t_folk_in", COHORT, TOWN, "contain", 0))
    w.add_tenure(Tenure("t_folk_home", COHORT, TOWN, world_q.RESIDE_KIND, 0))
    return w


def _seasons(w, n: int):
    """`n` MATTER barriers with the clock advanced between; returns (stores after each, the shortfall
    observations each emitted)."""
    stores, shorts = [], []
    for _ in range(n):
        evs = _matter(w)
        w.tick += 1
        stores.append(dict(w.rungs[TOWN].stores))
        shorts.append([(o.subject, o.predicate, o.value) for e in evs for o in e.observed
                       if str(o.predicate).partition(":")[0] == SHORTFALL_PREDICATE])
    return stores, shorts


