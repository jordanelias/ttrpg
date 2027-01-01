"""THE SEASON'S ORDINARY WORK (ED-FA-0158): how well the lord of each town kept it this season. One draw a season for each lord's land (a territory and the town in it), on the one ladder, by whoever holds the
lord's seat; a town with no lord's seat, or an empty one, is kept as an ordinary person with no training would keep it. The band sets two things MATTER writes anyway: how much of what is stored there spoils
(`loop/matter.py`), and how much of the ruling house's share of its coin arrives (`loop/money.py`; what does not arrive is lost, as waste). The harvest is the weather's alone (ED-SE-0106) and a
building wears as it wears (ED-SE-0111). Work done very well or badly is news in the town and to whoever it answers to, and moves what they think of the lord's `management` (`loop/witness.py`).

`keeping(w)` writes nothing. MATTER asks it once, before its first write, so that a report of the stores and the spoiling it foretells read the same season's work."""
from __future__ import annotations

from typing import NamedTuple, Optional

from engine.dice_engine.dice_engine import DEGREE_LABEL, degree_from_net
from engine.dice_engine.sigma_leverage import net_boost, pool_of, roll_net_continuous

from ..data.requires import Observation
from ..data.rosters import KEEPING_BANDS, KEPT_BADLY, KEPT_WELL, capability_rows, require_use_site
from ..queries import world_q
from ..seam.wrappers.edge import site_net_sigma
from ..seam.wrappers.pool import pool_pair, skill_score, untrained
from ..state.carriers import Event
from ..state.gate import lord_seat
from ..state.ids import H, draw_factory

KEEPING_SITE = require_use_site("keeping")
#: The news a band makes, and the two between that make none.
NEWS = {"Overwhelming": KEPT_WELL, "Failure": KEPT_BADLY}


class Kept(NamedTuple):
    keeper: Optional[str]      # who holds the lord's seat, or None
    band: str


def keeping(w) -> dict:
    """`{territory rung: Kept}` for every territory with a town in it."""
    fx = w.fixtures
    ob, (add, floor) = fx.get("difficulty_ob")[fx.get("keeping_ob")], pool_pair(fx, KEEPING_SITE)
    skill = next(r.key for r in capability_rows(KEEPING_SITE) if r.role == "dice")
    seats = {o.rung: o.id for o in w.offices.values() if lord_seat(w, o)}
    draw = draw_factory(w.world_seed, lambda: w.tick)
    out: dict = {}
    for land in sorted({world_q.enclosing_territory(w, t) for t, g in w.rungs.items() if g.kind == world_q.HUNGER_KIND} - {None}):
        held = world_q.hold_force(w, seats[land]) if land in seats else None
        p = w.persons.get(held.subject) if held is not None else None
        score, edge = (untrained(fx), 0.0) if p is None else (skill_score(w, p, skill), site_net_sigma(w, p, KEEPING_SITE))
        pool = pool_of(score, 0, add, floor)
        net = roll_net_continuous(pool, rng=draw(land, KEEPING_SITE)) + net_boost(edge, pool)
        out[land] = Kept(None if p is None else p.id, DEGREE_LABEL[degree_from_net(net, ob)])
    return out


def share(w, kept: dict, rung: str, of: str) -> int:
    """PER CENT, of what `rosters.yaml: keeping_bands` names `of` (`rot`, of the usual spoiling; `dues`, of the house's share), at `rung`; 100 on ground no lord keeps (a duchy's or the realm's store)."""
    land = kept.get(world_q.enclosing_territory(w, rung))
    return 100 if land is None else KEEPING_BANDS[land.band][of]


def news(w, kept: dict) -> list:
    """AN EVENT FOR EACH TOWN KEPT VERY WELL OR BADLY BY SOMEBODY, naming them: logged and returned to be witnessed. Its cause is the town's last stores write, which is where it is known; a town whose stores never moved makes none."""
    out = []
    for town in sorted(t for t, g in w.rungs.items() if g.kind == world_q.HUNGER_KIND):
        land = kept.get(world_q.enclosing_territory(w, town))
        kind = NEWS.get(land.band) if land is not None and land.keeper in w.persons else None
        stores = w.last_emission_of("stores.changed", town) if kind else None
        if stores:
            ev = Event(id=H(w.world_seed, w.tick, town, kind), kind=kind, changes=[], causes=[stores], emitted_at=w.tick, degree=land.band, observed=(Observation(town, kind.partition(".")[2], land.keeper),))
            w.log.append(ev)
            out.append(ev)
    return out
