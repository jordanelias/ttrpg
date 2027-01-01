"""THE READINGS OF THE LIST OF STATES (`states.yaml`; the Chronicle, `proposals/2027-01-01-chronicle.md` section 2): one function a figure, each read off the world by the function that already owns
it, and `season_reading`, the dated reading of them all that `SeasonDriver.season` keeps (`World.readings`). Nothing here writes, and nothing in play reads what is kept: a card or a choice is made from the
live world. STATED LIMIT: what is read is what IS; what somebody believes of it is theirs."""
from __future__ import annotations

from typing import Callable, Optional

from ..data.rosters import HEAD_SEATS, SEASONS_OF_YEAR
from ..data.states import FIGURES
from ..decision.options import hostility, standing_gap
from ..gaps import Unspecified
from ..state.world import World
from . import person_q, trouble_q, world_q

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


def realm_creed_shares(w: World) -> dict:
    """`world_q.creed_shares` over every townsperson of the realm, each town's shares weighed by its heads; `{}` where nobody is counted."""
    heads = {t: sum(p.weight for p in world_q.townspeople(w, t)) for t in _towns(w)}
    total, out = sum(heads.values()), {}
    for t, n in heads.items():
        for creed, share in world_q.creed_shares(w, t).items():
            out[creed] = out.get(creed, 0.0) + share * n
    return {creed: n / total for creed, n in out.items()}


def _hunger(w: World) -> dict:
    """`{town: (band, the share of the bread of its next meal its stores would leave wanting)}`."""
    draw, out = world_q.subsistence_draw(w), {}
    for t in _towns(w):
        band, _cover, unmet = world_q.hunger(w, t, draw)
        out[t] = band, unmet / sum(n for k, n in world_q.demanded(w, t, draw).items() if k in world_q.GROWN_KINDS) if unmet else 0
    return out


def _towns_hungry(w: World) -> dict:
    """Of the towns somebody lives in, as `loop/matter.py::_hardship_crossings` counts them."""
    bands = [band for band, _short in _hunger(w).values() if band != world_q.HUNGER_EMPTY]
    return {_realm(w): bands.count(world_q.HUNGER_STARVING) / len(bands)} if bands else {}


def _food_on_hand(w: World) -> dict:
    draw = world_q.subsistence_draw(w)
    return {t: float(cover) for t in _towns(w) if (cover := world_q.grown_cover(w, t, draw)) is not None}


def _food_within_reach(w: World) -> dict:
    reach = world_q.food_within_reach(w)
    return {t: float(reach[t]) for t in _towns(w) if t in reach}


def _quiet_seasons(w: World) -> int:
    great = [t for t in world_q.troubles(w) if t.major]
    return 0 if any(t.closed is None for t in great) else w.tick - max((t.closed_season for t in great), default=0)


def _towns_held(w: World) -> dict:
    held = [f for t in _towns(w) if (f := world_q.holder_faction_of(w, t)) is not None]
    return {f: held.count(f) for f in sorted({*held})}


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


def _wrongs_by_own_side(w: World) -> dict:
    """Of each officer, the heaviest grievance, by every part of it, against another officer of their own side (`person_q.officers_named`): what `decision/options.py::_betrays` weighs."""
    return {p.id: worst for p in _named(w)
            if (worst := max((person_q.grievance_against(p, h, w.fixtures, w.tick).total for h in person_q.officers_named(p, person_q.office_factions(p)) if h in w.persons), default=0)) > 0}


def _oath_age(w: World) -> dict:
    """By oath; `{}` while oaths run for no set term."""
    term = w.fixtures.get("oblige_term")
    return {t.id: term - (t.term.matures_at - w.tick) for t in w.tenures if t.sworn and t.live and t.term is not None} if term is not None else {}


def _bodily_wrong(w: World) -> dict:
    return {p.id: worst for p in _named(w)
            if (worst := max((person_q.worst_bodily_wrong(p, x, w.fixtures) for x in person_q.deed_doers(p.ledger, {"kinds": sorted(person_q.BODILY_HARM)}, p.id) if x in w.persons), default=0)) > 0}


def _hatred(w: World) -> dict:
    return {p.id: worst for p in _named(w) if (worst := min((hostility(p, r) for r in {row[0] for row in p.stance} if r in w.persons), default=0)) < 0}


def _ill_will(w: World) -> dict:
    """Of each side's head, toward whom they take to be the heads of the others (`world_q.war_ground`'s reading)."""
    out = {}
    for seat in HEAD_SEATS:
        held = world_q.hold_force(w, seat)
        p = w.persons.get(held.subject) if held is not None else None
        foes = {person_q.thought_to_hold(p, s) for s in HEAD_SEATS if s != seat} - {None, p.id} if p is not None else ()
        if (worst := min((person_q.regard(p, x, w.fixtures) for x in foes), default=0)) < 0:
            out[p.id] = worst
    return out


#: each figure of `states.yaml` and its reader, `w -> {whose: value}`; what stands at its ordinary value (a whole building, nobody's wrong) is left out of the answer where the row is long
READERS = {
    "faith_divide_realm": lambda w: {_realm(w): world_q.divide_of(shares)} if (shares := realm_creed_shares(w)) else {},
    "church_influence": _of_realm(lambda w: world_q.clock(w, "church_influence", w.tick)),
    "towns_hungry": _towns_hungry,
    "quiet_seasons": _of_realm(_quiet_seasons),
    "towns_held": _towns_held,
    "coin": lambda w: {r: n for r, g in sorted(w.rungs.items()) if (n := (g.stores or {}).get(COIN)) is not None},
    "unpaid": _unpaid,
    "food_missing": lambda w: {t: short for t, (_band, short) in _hunger(w).items() if short},
    "food_on_hand": _food_on_hand,
    "people": lambda w: {t: world_q.population(w, t) for t in _towns(w)},
    "faith_divide": lambda w: {t: world_q.creed_divide(w, t) for t in _towns(w) if world_q.creed_shares(w, t)},
    "holder": lambda w: {t: world_q.holder_faction_of(w, t) for t in _towns(w)},
    "building": lambda w: {s: x.condition for s, x in sorted(w.sites.items()) if x.condition < w.fixtures.get("condition_scale")},
    "post": lambda w: {o: (held.subject, w.persons[held.subject].name) if (held := world_q.hold_force(w, o)) is not None else None for o in sorted(w.offices)},
    "case_waiting": _case_waiting,
    "orders_ignored": lambda w: {p.id: n for p in _named(w) if (n := max(world_q.orders_ignored(w, p).values(), default=0)) > 0},
    "health": lambda w: {p.id: p.body for p in _named(w) if p.body < w.fixtures.get("condition_scale")},
    "scars": lambda w: {p.id: n for p in _named(w) if (n := max(p.scar.values(), default=0)) > 0},
    "wrongs": _wrongs,
    "wrongs_by_own_side": _wrongs_by_own_side,
    "bodily_wrong": _bodily_wrong,
    "hatred": _hatred,
    "ill_will": _ill_will,
    "war_standing": lambda w: {x.id: w.tick - x.when for x in w.propositions.values() if x.mood == world_q.WAR_MOOD and world_q._war_waged(w, x)},
    "age": lambda w: {p.id: world_q.age_of(w, p.id) // len(SEASONS_OF_YEAR) for p in _named(w)},
    "oath_age": _oath_age,
    "food_within_reach": _food_within_reach,
    "standing": lambda w: {p.id: n for p in _named(w) if (n := standing_gap(p, w.fixtures, w.tick))},
}
if (_odd := set(READERS) ^ set(FIGURES)):
    raise Unspecified(f"states {sorted(_odd)} have a row and no reader, or a reader and no row", "states.yaml -- figures", needs="one row and one reader each",
                      law="ED-WR-0132 -- a state nothing reads is none, and one nothing declares is in no list")


def season_reading(w: World) -> dict:
    """EVERY FIGURE AND EVERY TROUBLE THAT STANDS, as the world is now: `{"season", "figures": {state: {whose: value}}, "troubles": [(kind, place, sides, the Event that opened it, its season)]}`. Reads only."""
    return {"season": w.tick, "figures": {name: read(w) for name, read in READERS.items()},
            "troubles": [(t.kind, t.place, t.sides, t.opened, t.opened_season) for t in trouble_q.every_trouble(w) if t.closed_season is None]}
