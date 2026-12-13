"""B12c.16 -- A PRICE READ OFF THE PLACE (CP-T08-05 items 1-3, AM-E-16): `world_q.price_of` and `exchange`'s return from the other side's prices.

WHAT IS ASKED, on `harness/scarce.build`'s two towns (`set_hungry`, a cohort of ten and a thin larder; `set_granary`, a full one), each stocked by hand so the
cause is the stock and nothing else: a town short of a kind prices it above a town that holds plenty; an `exchange` of salt for grain at the short town returns
less grain than the same offer at the full one; a swap that gives the short town grain lowers its price of grain. CONTROL: every `price_base` equal, `price_horizon` 0
and equal stocks of the two kinds at the other side return the amount offered (`a2 = a1`).

`price_horizon` is the need arm: with it above 0 a town's own mouths raise the price, with the stock held equal.
"""

from __future__ import annotations

import pytest

from ..data import rosters
from ..harness import scarce as S
from ..loop.effects_shared import EFFECTS
from ..queries import world_q
from ..seam.contest import Resolution
from ..state.carriers import Act
from ..state.gate import NO_CHANGE
from .test_demand_delivery import X1


@pytest.fixture(autouse=True)
def _no_spoilage(monkeypatch):
    """This file isolates a mechanic that expects the stock it set: grain does not spoil here (`rosters.yaml: store_spoil`'s control, rate 0)."""
    monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], "grain", 0)


def _towns(hungry, granary, **fx):
    """The scarce world with each town's stores set by hand; `fx` sweeps fixtures (`price_horizon`)."""
    f = X1.sweep("price_horizon", 0)                 # the stock arm and the control read `price_horizon` 0 (shipped 1: one season's want); a test sweeps it up
    for name, value in fx.items():
        f = f.sweep(name, value)
    w = S.build(seed=0, fixtures=f)
    w.rungs[S.HUNGRY].stores, w.rungs[S.GRANARY].stores = dict(hungry), dict(granary)
    return w


def _swap(w, at, give, offer, ask, band=None):
    """`exchange` of `offer` units of `give` for `ask`'s kind at the rung `at` (the other town gives from); the effect's change, applied; returns what the actor received."""
    frm = S.GRANARY if at == S.HUNGRY else S.HUNGRY
    ask_kind = "salt" if give == "grain" else "grain"
    act = Act(id="a_x", actor=S.STEWARD, verb="exchange",
              payload={"from": frm, "to": at, "kind": give, "amount": offer, "return_kind": ask_kind, "return_amount": ask})
    before = w.rungs[frm].stores.get(ask_kind, 0)
    ch = EFFECTS["exchange"](w, act, None if band is None else Resolution(band, {}))
    if ch is not NO_CHANGE:
        ch.apply()
    return w.rungs[frm].stores.get(ask_kind, 0) - before, ch


def test_a_short_town_prices_grain_higher():
    """Stock arm (`price_horizon` 0): 5 grain against 60 prices grain at 1000 // 6 against 1000 // 61. Need arm (`price_horizon` 1): with the SAME grain at both towns (20),
    the town with ten mouths under it prices grain above the town with none, and at `price_horizon` 0 the two are equal -- so the need is what moved it."""
    w = _towns({"grain": 5, "salt": 20}, {"grain": 60, "salt": 20})
    short, full = world_q.price_of(w, S.HUNGRY, "grain"), world_q.price_of(w, S.GRANARY, "grain")
    assert (short, full) == (1000 // 6, 1000 // 61) and short > full
    even = _towns({"grain": 20}, {"grain": 20})
    assert world_q.price_of(even, S.HUNGRY, "grain") == world_q.price_of(even, S.GRANARY, "grain")
    needy = _towns({"grain": 20}, {"grain": 20}, price_horizon=1)
    assert world_q.demanded(needy, S.HUNGRY).get("grain", 0) > 0 == world_q.demanded(needy, S.GRANARY).get("grain", 0), "premise: only the short town has mouths"
    assert world_q.price_of(needy, S.HUNGRY, "grain") > world_q.price_of(needy, S.GRANARY, "grain")


def test_the_same_offer_returns_less_where_grain_is_dear():
    """Salt for grain, ten salt offered, at each town in turn; both give grain from what they hold. MUTATION (run once): price at the actor's rung (`from`) instead of the
    counterparty's (`to`) and the two returns swap, so the strict inequality reds."""
    at_short = _swap(_towns({"grain": 5, "salt": 20}, {"grain": 60, "salt": 20}), S.HUNGRY, "salt", 10, 1)[0]
    at_full = _swap(_towns({"grain": 5, "salt": 20}, {"grain": 60, "salt": 20}), S.GRANARY, "salt", 10, 1)[0]
    assert (at_short, at_full) == (2, 29), (at_short, at_full)
    assert at_short < at_full


def test_a_swap_lowers_the_short_towns_price():
    """Grain for salt AT the short town: it receives grain, so its grain price falls (the actor gives, the town holds more); the salt it gave away is dearer. Matter is conserved per kind."""
    w = _towns({"grain": 5, "salt": 20}, {"grain": 60, "salt": 20})
    grain0, salt0 = world_q.price_of(w, S.HUNGRY, "grain"), world_q.price_of(w, S.HUNGRY, "salt")
    totals = {k: sum(r.stores.get(k, 0) for r in (w.rungs[S.HUNGRY], w.rungs[S.GRANARY])) for k in ("grain", "salt")}
    got, ch = _swap(w, S.HUNGRY, "grain", 4, 1)
    assert ch is not NO_CHANGE and got >= 1, "the swap did not happen: the price cannot be read after it"
    assert world_q.price_of(w, S.HUNGRY, "grain") < grain0 and world_q.price_of(w, S.HUNGRY, "salt") > salt0
    assert {k: sum(r.stores.get(k, 0) for r in (w.rungs[S.HUNGRY], w.rungs[S.GRANARY])) for k in totals} == totals


def test_zero_stock_does_not_divide_by_zero():
    """A town holding none of a kind prices it at its base (`stock + 1`, need 0), and an exchange that asks it for that kind is refused, not raised."""
    w = _towns({"salt": 20}, {"grain": 60, "salt": 20})
    assert world_q.price_of(w, S.HUNGRY, "grain") == rosters.roster_map("price_base", "bases")["grain"]
    got, ch = _swap(w, S.HUNGRY, "salt", 10, 1)
    assert ch is NO_CHANGE and got == 0 and w.rungs[S.GRANARY].stores == {"grain": 60, "salt": 20}


def test_equal_bases_and_horizon_zero_return_the_amount_offered():
    """THE ITEM'S CONTROL (every `price_base` equal, `price_horizon` 0 pinned here; the other side holds equal stocks of the two kinds, which is what makes two prices equal at horizon 0):
    `a2 = a1` with no band and at Success; and with the other side's stocks unequal it is NOT, which is the control observing the price."""
    assert _towns({}, {}).fixtures.get("price_horizon") == 0      # the helper pins it; the shipped default is 1
    bases = rosters.roster_map("price_base", "bases")
    assert len(set(bases.values())) == 1, bases
    for band in (None, "Success"):
        w = _towns({"grain": 20, "salt": 20}, {"grain": 9, "salt": 9})
        assert _swap(w, S.HUNGRY, "grain", 7, 1, band)[0] == 7, band
    skew = _towns({"grain": 20, "salt": 5}, {"grain": 9, "salt": 9})
    assert _swap(skew, S.HUNGRY, "grain", 7, 1)[0] != 7

