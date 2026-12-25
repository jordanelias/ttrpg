"""B12c.02 (CP-T08-01 as AM-E-12 repairs it) -- HANDS MAKE THE YIELD: `world_q.labour`, `rosters.yaml: site_crew`, the fixture `labour_mode`.

WHAT IS ASKED, on `harness/scarce.build` and the real MATTER barrier: with `labour_mode` `on`, a rung's producing Sites yield by
`min(1, labour / the rung's summed crew)`, where `labour` is the weight times body, over the body scale, of the persons standing at the rung.
Each test reads the harbour's `yield` after one MATTER, and compares it with the same world one thing changed (the control it carries).

  (a) `test_halving_weight_halves_yield` -- crew above the cohort's weight: halving the cohort's weight halves the salt yield (to the truncation).
      CONTROL: the same two worlds at `labour_mode` `off`, whose yields are equal and full.
  (b) `test_half_body_yields_half` -- a cohort at body 500 yields as half its weight.
  (c) `test_a_person_arriving_raises_the_rungs_yield` -- a person standing onto the rung raises EVERY producing Site's yield there at the next MATTER
      (a second Site is minted so "every" is read), and standing off lowers it.
  (d) `test_arm_off_is_byte_identical` -- at `off` the yield is the Site's full condition-scaled base whatever the crew, and the world's content hash does not
      read the crew.

  (e) `test_the_built_realm_makes_the_salt_it_eats` -- not `scarce.build`: the built realm at seed 1, one barrier, the salt stock no lower after it.

The yield is read in SALT, which is not a `grown_kinds` member, so the season's weather factor does not enter it.
"""

from __future__ import annotations

import pytest

from ..data import tensions
from ..boot.realm import build_realm, place_person
from ..data import rosters
from ..data.fixtures import DEFAULT_FIXTURES, X1_FIXTURES
from ..data.matrix import WriteClass
from ..harness import scarce as S
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Site, Tenure

HERE = "p_hands"                    # the cohort that works the granary's harbour
SALT_BASE = rosters.table("site_yield")["harbour"]["salt"]


def _crew(monkeypatch, harbour: int) -> None:
    """Set the harbour's crew for one test, on the loaded roster (the one place the reading goes through)."""
    monkeypatch.setitem(rosters._ROSTERS["site_crew"]["hands"], "harbour", harbour)


def _world(arm: str, weight: int = 10, body: int | None = None):
    """`scarce.build` at the x1 ration, the granary stocked past any ration, the steward stood at the hungry town and one cohort of `weight` at the granary (where the harbour is)."""
    w = S.build(fixtures=X1_FIXTURES.sweep("labour_mode", arm))
    w.rungs[S.GRANARY].stores = {"grain": 10 ** 6, "salt": 10 ** 6}      # fed: a cohort that starves is dead before it works, and the yield reads who is left
    _stand(w, S.STEWARD, S.HUNGRY)
    place_person(w, HERE, "the hands", S.GRANARY, weight=weight)
    if body is not None:
        w.persons[HERE].body = body
    return w


def _stand(w, pid: str, rung: str) -> None:
    """Move `pid` to `rung` as `_relocate` writes it: the live `contain` legs close, a new one opens."""
    for t in w.tenures:
        if t.subject == pid and t.kind == "contain" and t.live:
            t.until = w.tick
    w.add_tenure(Tenure(f"t_{pid}_to_{rung}_{w.tick}", pid, rung, "contain", w.tick))
    w.discard_caches()


def _barrier(w) -> None:
    """One MATTER barrier, the next tick, over the whole world."""
    w.tick += 1
    with tensions.deck_replaced(()):      # labour alone: no card falls (v17 DEC-2)
        SeasonDriver(w).matter(mint_token(w, WriteClass.MATTER), [])


def _yielded(w, rung: str) -> int:
    """The salt `yield` the last MATTER wrote at `rung` (0 where nothing was written)."""
    return dict(getattr(w.rungs[rung], "yield", None) or {}).get("salt", 0)


def _salt(w, rung: str = S.GRANARY) -> int:
    """One MATTER barrier, then the salt yield at `rung`."""
    _barrier(w)
    return _yielded(w, rung)


def test_halving_weight_halves_yield(monkeypatch):
    _crew(monkeypatch, 40)
    full, half = _salt(_world("on", weight=20)), _salt(_world("on", weight=10))
    assert full == SALT_BASE // 2 and half == full // 2 > 0       # 20 of 40 hands and 10 of 40: half the base and a quarter of it, truncated
    assert int(SALT_BASE * 10 / 40) == half
    # CONTROL: the arm off reads neither weight
    assert _salt(_world("off", weight=20)) == _salt(_world("off", weight=10)) == SALT_BASE


def test_half_body_yields_half(monkeypatch):
    _crew(monkeypatch, 20)
    scale = DEFAULT_FIXTURES.get("condition_scale")
    whole, half = _world("on", weight=10, body=scale), _world("on", weight=10, body=scale // 2)
    assert world_q.labour(whole, S.GRANARY) == 10 and world_q.labour(half, S.GRANARY) == 5
    assert _salt(whole) == SALT_BASE // 2 and _salt(half) == int(SALT_BASE * 5 / 20)
    # CONTROL: a cohort at half body and half weight, whose labour is the same 5, yields what the half body does
    assert _salt(_world("on", weight=5)) == int(SALT_BASE * 5 / 20) == _salt(_world("on", weight=10, body=scale // 2))


def test_a_person_arriving_raises_the_rungs_yield(monkeypatch):
    _crew(monkeypatch, 40)
    w = _world("on", weight=10)
    w.sites["s_granary_harbour_2"] = Site("s_granary_harbour_2", S.GRANARY, "harbour", condition=w.fixtures.get("condition_scale"))
    # two harbours want 80 hands; ten present give 10 / 80 of each Site's base
    before = _salt(w)
    assert before == 2 * int(SALT_BASE * 10 / 80)                   # two Sites, each truncated on its own
    place_person(w, "p_newcomer", "the newcomer", S.HUNGRY, weight=10)
    _stand(w, "p_newcomer", S.GRANARY)
    assert _salt(w) == 2 * int(SALT_BASE * 20 / 80) > before        # both Sites rise at once
    _stand(w, "p_newcomer", S.HUNGRY)
    assert _salt(w) == before                                       # standing off lowers it again
    # CONTROL: a person arriving at the OTHER rung moves the granary's yield not at all
    c = _world("on", weight=10)
    c.sites["s_granary_harbour_2"] = Site("s_granary_harbour_2", S.GRANARY, "harbour", condition=c.fixtures.get("condition_scale"))
    place_person(c, "p_newcomer", "the newcomer", S.HUNGRY, weight=10)
    assert _salt(c) == before


def test_arm_off_is_byte_identical(monkeypatch):
    """At `off` the yield is the Site's condition-scaled base, whatever the crew: the crew is read by nothing, so two worlds that differ only in it
    hash alike after a season, and the yield equals `int(base * condition / scale)`, which is what the rung wrote before the item."""
    runs = []
    for crew in (1, 10 ** 6):
        _crew(monkeypatch, crew)
        w = _world("off", weight=10)
        assert _salt(w) == int(SALT_BASE * 1.0)
        runs.append(w.content_hash())
    assert runs[0] == runs[1]
    # CONTROL: the same crew pair at `on` does move the world, so the equality above could have failed
    on = []
    for crew in (1, 10 ** 6):
        _crew(monkeypatch, crew)
        w = _world("on", weight=10)
        _salt(w)
        on.append(w.content_hash())
    assert on[0] != on[1]


def test_the_built_realm_makes_the_salt_it_eats():
    """v18 FOOD/1 (A2): the built realm, seed 1, no card falling, through one MATTER barrier -- every mouth is fed its salt and the realm's stock of
    salt is no lower after it than before. At harbour salt 30 it fell by about 150 of 550 eaten."""
    w = build_realm(1)
    held = lambda: sum((r.stores or {}).get("salt", 0) for r in w.rungs.values())
    before = held()
    _barrier(w)                           # a quiet season: no card falls
    made = sum(_yielded(w, rid) for rid in w.rungs)
    eaten = before + made - held()
    assert eaten > 0 and not any("salt" in kinds for kinds in w._subsistence_shortfall.values()), (eaten, "a short draw would leave the stock up by hunger")
    assert held() >= before, f"the realm made {made} salt and ate {eaten}: stock {before} -> {held()}"
