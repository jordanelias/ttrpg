"""B12c.03 (CP-T08-03) -- STORES SPOIL: `rosters.yaml: store_spoil` (per-mille of a rung's stock lost per season, by matter kind; grain ships at 50 since B98.33, B12c shipped 5; rounded up).

WHAT IS ASKED, on `harness/scarce.build` and the real MATTER barrier: a rung with 200 grain and no mouth, no Site and no yield, at 100 per-mille for grain
and 0 for salt, holds 180 grain and 200 salt after one MATTER. The loss is on the rung's `stores` (read from `Rung.stores`, and carried by the existing
`stores.changed` kind); the rung's `yield` is untouched. The planted mutation, the rate applied to `yield` instead of `stores`, leaves the grain at 200.
"""

from __future__ import annotations

import pytest

from ..data import rosters
from ..data.matrix import WriteClass
from ..harness import scarce as S
from ..loop.driver import SeasonDriver, mint_token
from ..state.carriers import Rung, Tenure

LARDER = "set_larder"               # a settlement nobody lives at and nothing produces at: its stock moves by spoilage alone


def _world(grain_rate: int = 100, salt_rate: int = 0):
    """`scarce.build` plus an unpeopled, siteless larder holding 200 of each of grain and salt; the two rates set on the loaded roster."""
    w = S.build()
    w.rungs[LARDER] = Rung(LARDER, "settlement", stores={"grain": 200, "salt": 200})
    w.add_tenure(Tenure("t_in_larder", LARDER, "terr_march", "contain", 0))
    w.discard_caches()
    return w, {"grain": grain_rate, "salt": salt_rate}


def _matter(w, monkeypatch, rates: dict):
    from ..loop import matter
    monkeypatch.setattr(matter, "keeping", lambda _w: {})      # ED-FA-0158: the kinds' own rates, however the place was kept
    for kind, rate in rates.items():
        monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], kind, rate)
    w.tick += 1
    emitted = SeasonDriver(w).matter(mint_token(w, WriteClass.MATTER), [])
    return dict(w.rungs[LARDER].stores), emitted


def _check_grain_at_100_per_mille_loses_a_tenth(monkeypatch):
    w, rates = _world()
    stores, emitted = _matter(w, monkeypatch, rates)
    assert stores["grain"] == 180
    # it went through the existing `stores` write: a `stores.changed` Event about the larder, and no yield written there
    assert w.last_emission_of("stores.changed", LARDER) is not None
    assert any(e.kind == "stores.changed" for e in emitted)
    assert not getattr(w.rungs[LARDER], "yield", None)


def _check_a_zero_rate_kind_is_unchanged(monkeypatch):
    w, rates = _world(grain_rate=100, salt_rate=0)
    stores, _ = _matter(w, monkeypatch, rates)
    assert stores["salt"] == 200


def _check_a_small_stock_still_spoils(monkeypatch):
    """Premise check: the loss rounds UP, so a nonzero stock of a spoiling kind always loses at least one and none is immune (9 grain at 10% once stalled at 9)."""
    for stock, rate, want in ((9, 100, 8), (1, 1, 0), (200, 100, 180)):
        w, rates = _world(grain_rate=rate)
        w.rungs[LARDER].stores["grain"] = stock
        stores, _ = _matter(w, monkeypatch, rates)
        assert stores["grain"] == want, (stock, rate, stores)


def test_each_stock_spoils_by_its_kinds_rate_rounded_up(monkeypatch):
    failures = []
    for check in (_check_grain_at_100_per_mille_loses_a_tenth, _check_a_zero_rate_kind_is_unchanged, _check_a_small_stock_still_spoils):
        try:
            with monkeypatch.context() as m:
                check(m)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{check.__name__}: {e}")
    assert not failures, "\n".join(failures)


def test_every_stock_report_on_a_spoiling_rung_reads_the_level_it_ends_the_season_at(monkeypatch):
    """Terminal critique F1 (B12c close): the spoilage write attaches a `stores:grain` report of its own, and WITNESS keeps only one report per (rung, kind) by hash order, so a report
    on a write BEFORE the spoilage must already be net of it, or a seat reads the pre-spoilage level (measured on `build_realm(0)`, one season: 173 of 335 `stores:grain` claims
    one above the rung's stock at grain 5 per-mille, 0 of 335 at 0). The two reports for 200 grain at 100 per-mille agree at 180; at rate 0 they read what the write leaves."""
    from ..loop import matter
    w, rates = _world()
    for kind, rate in rates.items():
        monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], kind, rate)
    before = matter._stock_report(w, LARDER, {"grain": 200}, "season", {}, {})
    after = matter._stock_report(w, LARDER, {"grain": 180}, "season", {}, {}, spoiled=True)
    assert [before[0].value, after[0].value] == [180, 180], (before, after)
    monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], "grain", 0)
    assert matter._stock_report(w, LARDER, {"grain": 200}, "season", {}, {})[0].value == 200       # the control: no spoilage, the level the write leaves


def test_what_is_reported_of_a_stock_is_what_a_season_well_or_badly_kept_leaves(monkeypatch):
    """ED-FA-0158: the reports made before the spoiling foretell it at the rate the place was kept, so nobody over it holds a figure it does not have. A realm of fifteen, whose towns eat and then lose some to rot."""
    from ..boot.realm import build_realm
    from ..loop import matter
    from ..loop.keeping import keeping
    left = []
    for band in ("Overwhelming", "Failure"):
        w = build_realm(0, 15)
        monkeypatch.setattr(matter, "keeping", lambda w: {land: k._replace(band=band) for land, k in keeping(w).items()})
        said: dict = {}
        for e in SeasonDriver(w).matter(mint_token(w, WriteClass.MATTER), []):
            for o in e.observed or ():
                if o.predicate == "stores:grain":
                    said.setdefault(o.subject, []).append(o.value)
        assert max(map(len, said.values())) > 1, "no stock was reported both before and after the spoiling"
        assert all(set(values) == {w.rungs[r].stores["grain"]} for r, values in said.items())
        left.append(sum(values[-1] for values in said.values()))
    assert left[0] > left[1]
