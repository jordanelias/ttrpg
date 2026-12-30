"""v19 SUPPLY: WHAT ONE SEASON ASKS OF A PLACE'S STORE. One owner: the stock report (`loop/matter.py`) tells it and a trade both sides gain by (`loop/effects_economy.py`) is judged by it."""
from __future__ import annotations

from ..queries import world_q
from ..seam.wrappers.mass_battle import provision_input
from ..state.containment import descendants


def stores_need(w: "World", rid: str, kind: str, draw=None) -> int:
    """v19 SUPPLY: what one season asks of `rid`'s store of `kind`. A town's is its residents' subsistence (`demanded`). A store above towns is asked for what the towns under it cannot
    cover from their own (they eat from above) and for the ration of the armies abroad that eat from it (`away`)."""
    if w.rungs[rid].kind in world_q.SETTLING_KINDS:      # a hearth, a community and a town are asked for what their own people eat
        return world_q.demanded(w, rid, draw).get(kind, 0)
    common = world_q.common_stores(w, world_q.home_of(w))
    need = sum(max(0, world_q.demanded(w, t, draw).get(kind, 0) - sum((w.rungs[r].stores or {}).get(kind, 0) for r in (t, *common.get(t, ())))) for t in descendants(w, rid)
               if t in w.rungs and w.rungs[t].kind == "settlement")
    units = sum(u for u, treasury in world_q.away(w).values() if treasury == rid)
    if units:
        need += units * dict(provision_input(w, units, rid, (), standing=True).ration).get(kind, 0)
    return need
