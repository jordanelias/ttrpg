"""THE READINGS OF THE LIST OF STATES (`states.yaml`; the Chronicle, `proposals/2027-01-01-chronicle.md` section 2): one function a figure, each read off the world by the function that already owns
it, and `season_reading`, the dated reading of them all that `SeasonDriver.season` keeps (`World.readings`). Nothing here writes, and nothing in play reads what is kept: a card or a choice is made from the
live world. STATED LIMIT: what is read is what IS; what somebody believes of it is theirs."""
from __future__ import annotations

import math
from typing import Callable, Optional

from ..data.rosters import FACTION_BY_PROP
from ..data.states import FIGURES
from ..decision.options import standing_of
from ..gaps import Unspecified
from ..state.world import World
from . import person_q, world_q

COIN = "coin"


def _towns(w: World) -> list:
    """The realm's settlements."""
    return sorted(r for r, g in w.rungs.items() if g.kind == world_q.HUNGER_KIND and _realm(w) in world_q.ancestry(w, r))


def _realm(w: World) -> Optional[str]:
    """The realm, `None` in a world built without one, where the realm's figures are empty."""
    return min((r for r, g in w.rungs.items() if g.kind == world_q.REALM_KIND), default=None)


def _of_realm(read: Callable) -> Callable:
    return lambda w: {realm: read(w)} if (realm := _realm(w)) is not None else {}


def _named(w: World) -> list:
    return [p for _pid, p in sorted(w.persons.items()) if not p.is_cohort]


def _faith_divide_realm(w: World) -> dict:
    """`creed_divide`'s figure over every townsperson of the realm, each town's shares weighed by its heads."""
    heads = {t: sum(p.weight for p in world_q.townspeople(w, t)) for t in _towns(w)}
    shares = [world_q.creed_shares(w, t) for t in heads]
    total = sum(heads.values())
    creeds = {c for s in shares for c in s}
    return {_realm(w): 8 * math.prod(sum(s.get(c, 0.0) * n for s, n in zip(shares, heads.values())) / total for c in creeds)} if total and creeds else {}


def _fed(w: World) -> dict:
    """`{town: (seasons of its need in its own stores, the share of its need that reaches nobody)}` of the towns that have people to feed."""
    draw, out = world_q.subsistence_draw(w), {}
    for t in _towns(w):
        need = sum(world_q.demanded(w, t, draw).values())
        if need:
            _band, cover, unmet = world_q.hunger(w, t, draw)
            out[t] = float(cover), unmet / need
    return out


def _towns_hungry(w: World) -> dict:
    fed = _fed(w)
    return {_realm(w): sum(short > 0 for _cover, short in fed.values()) / len(fed)} if fed else {}


def _quiet_seasons(w: World) -> int:
    great = [t for t in world_q.troubles(w) if t.major]
    return 0 if any(t.closed is None for t in great) else w.tick - max((t.closed_season for t in great), default=0)


def _towns_held(w: World) -> dict:
    held = [f for t in _towns(w) if (f := world_q.holder_faction_of(w, t)) is not None]
    return {f: held.count(f) for f in FACTION_BY_PROP if f in held}


def _unpaid(w: World) -> dict:
    return {rid: max(owed.values()) for rid, rec in w.records.items() if rec.kind == "army" and (owed := world_q.unpaid_seasons(w, rid, w.tick))}


def _case_waiting(w: World) -> dict:
    return {item["matter"]: w.tick - w.log.by_id(ev).emitted_at for item, ev in world_q.lapsing_items(w, -1) if item.get("matter") is not None and w.log.by_id(ev) is not None}


def _wrongs(w: World) -> dict:
    """Of each named person, the heaviest grievance against anyone over the place they stand (`aggrieved_at`'s holders)."""
    out = {}
    for p in _named(w):
        here = world_q.containing_rung_of(p)
        worst = max((person_q.grievance_against(p, h, w.fixtures, w.tick).deeds for h in world_q._lords_named(w, p, here) if h != p.id), default=0) if here is not None else 0
        if worst > 0:
            out[p.id] = worst
    return out


#: each figure of `states.yaml` and its reader, `w -> {whose: value}`; what stands at its ordinary value (a whole building, nobody's wrong) is left out of the answer where the row is long
READERS = {
    "faith_divide_realm": _faith_divide_realm,
    "church_influence": _of_realm(lambda w: world_q.clock(w, "church_influence", w.tick)),
    "towns_hungry": _towns_hungry,
    "quiet_seasons": _of_realm(_quiet_seasons),
    "towns_held": _towns_held,
    "coin": lambda w: {r: n for r, g in sorted(w.rungs.items()) if (n := (g.stores or {}).get(COIN)) is not None},
    "unpaid": _unpaid,
    "food_missing": lambda w: {t: short for t, (_cover, short) in _fed(w).items() if short > 0},
    "food_on_hand": lambda w: {t: cover for t, (cover, _short) in _fed(w).items()},
    "people": lambda w: {t: world_q.population(w, t) for t in _towns(w)},
    "faith_divide": lambda w: {t: world_q.creed_divide(w, t) for t in _towns(w) if world_q.creed_shares(w, t)},
    "holder": lambda w: {t: world_q.holder_faction_of(w, t) for t in _towns(w)},
    "building": lambda w: {s: x.condition for s, x in sorted(w.sites.items()) if x.condition < w.fixtures.get("condition_scale")},
    "post": lambda w: {o: (held.subject, w.persons[held.subject].name) if (held := world_q.hold_force(w, o)) is not None else None for o in sorted(w.offices)},
    "case_waiting": _case_waiting,
    "orders_ignored": lambda w: {p.id: n for p in _named(w) if (n := max(person_q.suspicions(p).values(), default=0)) > 0},
    "health": lambda w: {p.id: p.body for p in _named(w) if p.body < w.fixtures.get("condition_scale")},
    "scars": lambda w: {p.id: n for p in _named(w) if (n := max(p.scar.values(), default=0)) > 0},
    "wrongs": _wrongs,
    "standing": lambda w: {p.id: n for p in _named(w) if (n := standing_of(p, w.fixtures, w.tick)) > 0},
}
if (_odd := set(READERS) ^ set(FIGURES)):
    raise Unspecified(f"states {sorted(_odd)} have a row and no reader, or a reader and no row", "states.yaml -- figures", needs="one row and one reader each",
                      law="ED-WR-0132 -- a state nothing reads is none, and one nothing declares is in no list")


def season_reading(w: World) -> dict:
    """EVERY FIGURE AND EVERY TROUBLE THAT STANDS, as the world is now: `{"season", "figures": {state: {whose: value}}, "troubles": [(kind, place, sides, the Event that opened it, its season)]}`. Reads only."""
    return {"season": w.tick, "figures": {name: read(w) for name, read in READERS.items()},
            "troubles": [(t.kind, t.place, t.sides, t.opened, t.opened_season) for t in world_q.every_trouble(w) if t.closed_season is None]}


def crossings(w: World) -> list:
    """`[(season, state, whose, line, True where it was reached and False where it was left)]` between each two readings kept, for the figures whose row has a line."""
    out = []
    for before, after in zip(w.readings, w.readings[1:]):
        for name, fig in FIGURES.items():
            was, now = before["figures"].get(name, {}), after["figures"].get(name, {})
            for whose in sorted({*was, *now}):
                for line, at in fig.lines.items():
                    at = at[0] / at[1] if isinstance(at, tuple) else at
                    past = [(v >= at if fig.side == "up" else v <= at) if (v := r.get(whose)) is not None else False for r in (was, now)]
                    if past[0] != past[1]:
                        out.append((after["season"], name, whose, line, past[1]))
    return out
