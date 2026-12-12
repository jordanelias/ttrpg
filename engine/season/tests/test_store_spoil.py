"""B12c.03 (CP-T08-03) -- STORES SPOIL: `rosters.yaml: store_spoil` (per-mille of a rung's stock lost per season, by matter kind; grain ships at 5, rounded up).

WHAT IS ASKED, on `harness/scarce.build` and the real MATTER barrier: a rung with 200 grain and no mouth, no Site and no yield, at 100 per-mille for grain
and 0 for salt, holds 180 grain and 200 salt after one MATTER. The loss is on the rung's `stores` (read from `Rung.stores`, and carried by the existing
`stores.changed` kind); the rung's `yield` is untouched. The planted mutation, the rate applied to `yield` instead of `stores`, leaves the grain at 200.
"""

from __future__ import annotations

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
    for kind, rate in rates.items():
        monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], kind, rate)
    w.tick += 1
    emitted = SeasonDriver(w).matter(mint_token(w, WriteClass.MATTER), [])
    return dict(w.rungs[LARDER].stores), emitted


def test_grain_at_100_per_mille_loses_a_tenth(monkeypatch):
    w, rates = _world()
    stores, emitted = _matter(w, monkeypatch, rates)
    assert stores["grain"] == 180
    # it went through the existing `stores` write: a `stores.changed` Event about the larder, and no yield written there
    assert w.last_emission_of("stores.changed", LARDER) is not None
    assert any(e.kind == "stores.changed" for e in emitted)
    assert not getattr(w.rungs[LARDER], "yield", None)


def test_a_zero_rate_kind_is_unchanged(monkeypatch):
    w, rates = _world(grain_rate=100, salt_rate=0)
    stores, _ = _matter(w, monkeypatch, rates)
    assert stores["salt"] == 200


def test_a_small_stock_still_spoils(monkeypatch):
    """Premise check: the loss rounds UP, so a nonzero stock of a spoiling kind always loses at least one and none is immune (9 grain at 10% once stalled at 9)."""
    for stock, rate, want in ((9, 100, 8), (1, 1, 0), (200, 100, 180)):
        w, rates = _world(grain_rate=rate)
        w.rungs[LARDER].stores["grain"] = stock
        stores, _ = _matter(w, monkeypatch, rates)
        assert stores["grain"] == want, (stock, rate, stores)
