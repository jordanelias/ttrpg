"""`data/geography.py` -- THE GEOGRAPHY FILE, READ ONCE PER PROCESS, FOR THE BATTLE FIELD (and, since
v9 IN-35, its territory borders for the lattice coupling: `adjacent_territories`, below).

`files.GEOGRAPHY_YAML` (canon's world map) is a DATA INPUT of the `mass_battle` module: its terrain
lookup and river test (`modules/mass_battle/terrain.py`) read `areas:`, `terrain:` and `water:`.
The module may not read it itself -- AX-4 leaves it no state between calls, so it re-parsed 37 KB on
every fought field, and a file it opens by path is an input outside `modules/**` that the module's
port input set cannot see. So the HOST reads it, here, and hands it on: `seam/wrappers/mass_battle.py::
field_input` puts it on the record (`queries/inputs.py::MassBattleInput.geography`).

ONE READ PER PROCESS, `data/cast.py`'s idiom: the file is repository content that cannot change under a
running season (`manifest/registry.py`'s `_CONTRACTS_CACHE` states the same licence). AX-4 binds the
module, not the host. ⚠ THE MAPPING IS SHARED by every record built in the process: nothing may write
into it (the module only reads it). A test that needs the file re-read sets `_CACHE` back to `None`.
"""
from __future__ import annotations

import copy
import functools
import heapq
import math
from typing import Optional

from engine.dice_engine.fmath import ltr_sum
from .files import GEOGRAPHY_YAML, VENUES_YAML
from ..gaps import Unspecified
from .rosters import FOREIGN_CAST, MATERIAL_LEVELS, MATERIALS, REALM_RUNG, load_yaml, province_rung_id, settlement_rung_id, territory_rung_id

_CACHE: Optional[dict] = None


def geography() -> dict:
    """The parsed geography file, read on first use and kept (`data/rosters.load_yaml`, the package's
    one YAML reader, so a duplicated key raises rather than silently keeping the last)."""
    global _CACHE
    if _CACHE is None:
        _CACHE = load_yaml(GEOGRAPHY_YAML.read_text(encoding="utf-8")) or {}
    return _CACHE


def _read_once(read):
    """A reading of the map alone, made once for the map that stands and read by all (nobody writes into what it gives)."""
    kept: list = [None, None]

    @functools.wraps(read)
    def ask():
        if kept[0] is not geography():
            kept[:] = geography(), read()
        return kept[1]
    return ask


@_read_once
def material_levels() -> dict:
    """v19 MATERIALS: `{area code: {material: level}}`, the file's `wood` and `iron` per old area (`areas:`). A row lacking one, or naming a level `material_levels` does not
    hold, is refused: nothing about an area's wood or iron is defaulted."""
    out: dict = {}
    for code, row in (geography().get("areas") or {}).items():
        out[code] = {m: row.get(m) for m in MATERIALS}
        bad = {m: v for m, v in out[code].items() if v not in MATERIAL_LEVELS}
        if bad:
            raise Unspecified(f"area {code} gives {bad} -- every area states {list(MATERIALS)} as one of {list(MATERIAL_LEVELS)}", "valoria_geography_v30.yaml",
                              needs="a `wood:` and an `iron:` line under the area", law="ED-SE-0105")
    return out


def territories() -> tuple:
    """v19 PROVINCES part 3: `((territory code, area code, name), ...)`, the territory rungs the map's settlements stand in, area by area in file order. The chief town's
    territory carries its area's code and name; a town split off it reads its own name."""
    geo = geography()
    rows, out = geo["settlements"], {}
    for area, row in geo["areas"].items():
        for sid in row["settlements"]:
            code = rows[sid]["territory"]
            if code not in out and not rows[sid].get("place_of"):
                out[code] = (code, area, row["name"] if code == area else rows[sid]["name"])
    return tuple(out.values())


_TERRITORY_PREFIX = territory_rung_id("")


def area_of(rung_id: Optional[str]) -> Optional[str]:
    """WHICH OLD AREA A TERRITORY RUNG IS IN, the one owner: the `areas:` code (`'terr_T18'` -> `'T1'`). A territory the map does not hold (a foreign root, a hand-built one)
    answers its own code, which no area row backs; anything that is no territory rung (a province, a town, `None`) answers `None`."""
    s = str(rung_id or "")
    if not s.startswith(_TERRITORY_PREFIX):
        return None
    code, geo = s.removeprefix(_TERRITORY_PREFIX), geography()
    rows = geo["settlements"]
    return next((area for area, row in geo["areas"].items() if any(rows[sid]["territory"] == code for sid in row["settlements"])), code or None)


@_read_once
def town_lands() -> dict:
    """`{territory rung id: settlement rung id}` for every territory that is ONE town and its land (ED-SE-0112): one peopled town, its places apart. The town is where an
    army marches; the territory is what is held."""
    towns: dict = {}
    for sid, row in geography()["settlements"].items():
        if not row.get("place_of") and not row.get("unpeopled"):
            towns.setdefault(row["territory"], []).append(sid)
    return {territory_rung_id(t): settlement_rung_id(s[0]) for t, s in towns.items() if len(s) == 1}


def provinces() -> dict:
    """`{province code: (name, (territory code, ...))}`, the fixed list, the chief town first. A province naming a place, a ruin or a town already in another is refused. Its towns may be held by
    two powers when the game begins (ED-SE-0119): it is then broken, as one is that loses a town in play."""
    geo = geography()
    rows = geo["settlements"]
    mapped = {sid for row in (geo.get("areas") or {}).values() for sid in row["settlements"]}
    out, seen = {}, set()
    for pid, row in (geo.get("provinces") or {}).items():
        towns = row["towns"]
        bad = [t for t in towns if t not in mapped or rows[t].get("place_of") or rows[t].get("unpeopled") or t in seen]
        if bad:
            raise Unspecified(f"province {pid} lists {bad}", "valoria_geography_v30.yaml -- provinces",
                              needs="peopled towns, each in no other province", law="ED-SE-0112")
        seen.update(towns)
        out[pid] = (row["name"], tuple(rows[t]["territory"] for t in towns))
    return out


def province_lands() -> dict:
    """`{province rung id: frozenset of the territory rung ids on its list}`: what must be held for it to be whole, wherever on the ladder each town's land hangs."""
    return {province_rung_id(p): frozenset(map(territory_rung_id, codes)) for p, (_name, codes) in provinces().items()}


def load() -> dict:
    """`data.load_all`'s handle on this loader: read the file now, refusing an area with no wood or iron level or a province list that does not hold. The same cache `geography()` fills."""
    material_levels()
    provinces()
    return geography()


def place_names() -> dict:
    """v19 WORDS: `{rung id: the place's name}` for every settlement, territory and province the file names, and the places beyond the border `rosters.yaml: foreign_cast` seats (the file
    names none of them, so they read as their faction's). Display only: nothing resolves on a name."""
    geo = geography()
    out = {settlement_rung_id(s): row["name"] for s, row in (geo.get("settlements") or {}).items() if row.get("name")}
    out.update({territory_rung_id(code): name for code, _area, name in territories()})
    out.update({province_rung_id(p): name for p, (name, _towns) in provinces().items()})
    for faction, place in FOREIGN_CAST.items():
        out[territory_rung_id(place["territory"]["code"])] = f"the lands of {faction}"
    return out


def altonian_passes() -> tuple:
    """`((pass town rung, its land's rung), ...)` of the file's `altonian_passes:` mountain passes (ED-IN-0609: the two ways an army enters from beyond the
    border). The file's `naval:` entry names no town and is not one."""
    rows = geography()["altonian_passes"]
    return tuple((settlement_rung_id(rows[k]["settlement"]), territory_rung_id(rows[k]["territory"])) for k in ("primary", "secondary"))


def capitals() -> dict:
    """v19 WORDS: `{rung id: the first sentence of its description}` for each settlement the file marks `capital: true`, where the ruler of a duchy sits: its fall reads larger than other events, and an army that
    crosses it without leave does its ruler a grave wrong (ED-SE-0127)."""
    return {settlement_rung_id(s): str(row.get("description") or "").split(". ")[0].rstrip(".")
            for s, row in (geography().get("settlements") or {}).items() if row.get("capital")}


def ruins() -> frozenset:
    """MAP-1: the codes of the settlements the file marks `unpeopled` (the Southernmost's ruins): a rung and its ground Site, with nobody to house, feed, tax or be
    ruled there. The one reading of the flag."""
    return frozenset(sid for sid, row in (geography().get("settlements") or {}).items() if row.get("unpeopled"))


def town_of(sid: str, geo: Optional[dict] = None) -> str:
    """v19 PROVINCES part 2: THE TOWN a settlement entry belongs to -- its `place_of:`, else itself. A PLACE (one with a `place_of`) is somewhere a scene happens, on its town's land: it keeps its
    id, buildings, sites and people, is built as a `community` under its town, and is no node on the roads, its town is."""
    return ((geography() if geo is None else geo)["settlements"].get(sid) or {}).get("place_of") or sid


def place_rungs(geo: Optional[dict] = None) -> frozenset:
    """The rung ids of the PLACES (`town_of`): the one reading of which rungs stand on a town's land. A quarter or a hearth is none of them."""
    geo = geography() if geo is None else geo
    return frozenset(settlement_rung_id(sid) for sid in geo["settlements"] if town_of(sid, geo) != sid)


@functools.cache
def _ground(place: str) -> tuple:
    """`(the rung ids of `place`, what the ids of its sites begin with, the ids of the works planned there)`, read off the map: a town, its places and the province it stands in; a province and all its towns; or, for the realm, every town."""
    geo = geography()
    province = {settlement_rung_id(s): territory_rung_id(row["territory"]) for s, row in geo["settlements"].items()}
    town = settlement_by_rung(geo)
    if place in town:
        towns = {r for r, t in town.items() if t == town[place]}
    else:
        towns = {r for r, t in province.items() if place in (t, REALM_RUNG)}
    rungs = towns | {place} | (set(province.values()) if place == REALM_RUNG else set()) | ({province[place]} if place in province else set())
    works = load_yaml(VENUES_YAML.read_text(encoding="utf-8"))["planned_works"]
    return (frozenset(rungs), tuple(f"s_{r.removeprefix('set_')}_" for r in sorted(towns)),
            frozenset(w["id"] for w in works if settlement_rung_id(next(iter(w["rung"].values()))) in towns))


def on_ground(place: str, x: str) -> bool:
    """IS `x` (a rung, a site or a planned works) `place`, or on its ground? A deed at the province of a town is done to the town: its stores are the province's. The map's fact and the ids' spelling; no World."""
    rungs, sites, works = _ground(place)
    return x in rungs or x in works or x.startswith(sites)


def settlement_neighbours(geo: Optional[dict] = None) -> dict:
    """B12b.02 (CP-T10-01): `{settlement geography id: tuple of the ids it borders, sorted}`, read off the file's `settlement_adjacency:`
    edges (`from`/`to`) and made UNDIRECTED, as `adjacent_territories` does for the territories. The edge `type:` is not read: what an
    edge costs is the ground of the settlement it enters (`route_over`). Read each call, so a test that swaps `geography()`'s
    cache sees its own graph; 55 edges. `geo` `None` reads `geography()`."""
    out: dict = {}
    geo = geography() if geo is None else geo
    for e in geo.get("settlement_adjacency") or ():
        a, b = town_of(e["from"], geo), town_of(e["to"], geo)          # a place's roads are its town's
        if a != b:
            out.setdefault(a, set()).add(b)
            out.setdefault(b, set()).add(a)
    return {s: tuple(sorted(n)) for s, n in sorted(out.items())}


def shortest_path(a: str, b: str, price, geo: Optional[dict] = None) -> Optional[tuple]:
    """B12b.02: THE CHEAPEST PATH from settlement `a` to settlement `b` over `settlement_neighbours()`, as `(path, cost)` -- `path` the
    ids from `a` to `b` inclusive, `cost` the sum of `price(s)` over every settlement ENTERED (`a` itself is not entered). `price(s)` is
    a number, or `None` for a settlement that may not be entered; `None` is returned where `b` cannot be reached without one. A path
    from `a` to itself is `((a,), 0.0)`. DETERMINISTIC: among equal costs the path that sorts first by its ids wins (Dijkstra over
    `(cost, path)` pairs), so no tie breaks on dict order or on a hash. Pure: it reads the graph and `price`, nothing else.
    An id the graph does not hold is no node, and `None` comes back for it."""
    graph = settlement_neighbours(geo)
    if a not in graph or b not in graph:
        return None
    heap, done = [(0.0, (a,))], set()
    while heap:
        cost, path = heapq.heappop(heap)
        here = path[-1]
        if here in done:
            continue
        if here == b:
            return path, cost
        done.add(here)
        for n in graph[here]:
            if n in done:
                continue
            p = price(n)
            if p is not None:
                heapq.heappush(heap, (cost + p, path + (n,)))
    return None


#: The composition role of the one owner of terrain at a point (`modules/mass_battle/terrain.py::terrain_type_at`, B12b.02); `world_q.QUERY_ENTRIES` registers it.
TERRAIN_TYPE_AT = "mass_battle.terrain_type_at"


def settlement_by_rung(geo: dict) -> dict:
    """B12b.04: `{settlement Rung id: the geography id of its town}` over `geo`'s `settlements:` (a town's own id, a place's `place_of`), the inverse `rosters.settlement_rung_id` documents
    (read off the file, never off the spelling). The one table `world_q.route` resolves a rung by, through `ancestry`."""
    return {settlement_rung_id(s): town_of(s, geo) for s in geo.get("settlements") or ()}


def route_over(a: str, b: str, geo: Optional[dict] = None) -> Optional[tuple]:
    """B12b.02/.04 (CP-T10-01): THE ONE OWNER OF A JOURNEY'S PATH AND PRICE between two SETTLEMENT GEOGRAPHY IDS, `(path of ids, cost)` or `None`
    where it is blocked. Each step over a `settlement_adjacency` edge costs `terrain_cost_matrix[t]`, `t` the terrain at the coords of the settlement
    ENTERED (`mass_battle.terrain_type_at`, reached by its `query` role; `plains` where no polygon holds the point), summed by `shortest_path`. A
    settlement whose ground costs the matrix's `mountain` entry may not be entered. A function of the two ids and `geo`, nothing else: `world_q.route`
    (which finds each id by `ancestry`) and `days_between` call it. `geo` `None` reads `geography()`.
    Each pair's answer is kept (`_ROUTES`) beside a copy of the map it was read off, compared here at every ask, so another map or an edited one starts it afresh."""
    global _ROUTES
    geo = geography() if geo is None else geo
    if _ROUTES[0] != geo:
        _ROUTES = copy.deepcopy(geo), {}
    if (a, b) not in _ROUTES[1]:
        _ROUTES[1][a, b] = _route(a, b, geo)
    return _ROUTES[1][a, b]


_ROUTES: tuple = (None, {})


def _route(a: str, b: str, geo: dict) -> Optional[tuple]:
    """`route_over`'s one computation."""
    from engine.substrate import composition        # lazy, as `fixtures.py` does: the loader of the file does not need the module until a journey is priced
    matrix, locate = geo["terrain_cost_matrix"], composition.require(TERRAIN_TYPE_AT)
    impassable = matrix["mountain"]

    def price(sid: str) -> Optional[float]:
        cost = matrix[locate(geo["settlements"][sid]["coords"], geography=geo) or "plains"]
        return None if cost >= impassable else cost

    if b in geo["settlements"] and price(b) is None:
        return None
    back = shortest_path(b, a, price, geo) if b < a else None           # ONE ROAD BETWEEN TWO TOWNS, whichever way it is gone: of two that cost the same, both travellers take the one read from the lower id
    if back is None:
        return shortest_path(a, b, price, geo)
    path = back[0][::-1]
    return path, ltr_sum(price(s) for s in path[1:])


def leg_points_of(cost: float, leg_unit: float) -> int:
    """B12b.02/.04: THE LEGS of a route of `cost`, `max(1, ceil(cost / leg_unit))`: the floor is one."""
    return max(1, math.ceil(cost / leg_unit))


def days_between(a: str, b: str, kind: str, geo: Optional[dict] = None, *, fixtures) -> Optional[int]:
    """M.B3 (v17 DAYS-DATA/2): THE DAYS A JOURNEY FROM SETTLEMENT GEOGRAPHY ID `a` TO `b` TAKES, for `kind` `traveller`, `rider` (a letter too) or `army`:
    the route's legs (`leg_points_of` over `route_over`'s cost, `Fixtures leg_unit`) times `Fixtures days_per_leg_<kind>`. The same place is 0 and a
    blocked road `None`. Winter changes nothing. An unregistered `kind` raises at the fixture read. A caller finds the settlements by `ancestry`."""
    per_leg = fixtures.get(f"days_per_leg_{kind}")
    if a == b:
        return 0
    found = route_over(a, b, geo)
    return None if found is None else leg_points_of(found[1], fixtures.get("leg_unit")) * per_leg


_ADJACENT: Optional[dict] = None


def adjacent_territories() -> dict:
    """v9 IN-35: `{territory rung id: frozenset of the territory rung ids it borders}`, read off the
    file's `adjacency:` edges (`from`/`to`, geography codes) and made UNDIRECTED -- the file writes each
    border once. Rung ids, through `rosters.territory_rung_id`, the one owner of that spelling, so a
    caller holding a `Site`'s territory rung asks with what it holds. A territory with no edge is absent
    (the caller reads `.get(t, frozenset())`). The edge `type:` (road, gate, ...) is not read: the
    lattice coupling (`loop/matter.py`) couples across a border, whatever crosses it.

    One read per process, `geography()`'s licence; nothing may write into the mapping it returns.
    ⚠ THE FILE'S `radiation_bands:` IS NOT READ HERE, AND THAT IS THE POINT: a band there is *"node
    distance"* from Askeheim, i.e. a breadth-first reading of these same edges, so reading both would be
    two owners of one distance. The tests use it as the independent control (`test_in35_*.py`)."""
    global _ADJACENT
    if _ADJACENT is None:
        out: dict = {}
        for e in geography().get("adjacency") or ():
            a, b = territory_rung_id(e["from"]), territory_rung_id(e["to"])
            out.setdefault(a, set()).add(b)
            out.setdefault(b, set()).add(a)
        _ADJACENT = {t: frozenset(n) for t, n in sorted(out.items())}
    return _ADJACENT
