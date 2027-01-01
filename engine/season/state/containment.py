"""`season.state.containment` -- THE CONTAINMENT TREE, READ: one edge up, and the subtree down.

⚠ THE WALK LIVES IN `state/` AND NOT IN `queries/`, BY THE LAYERING. `04 §C.2`'s F3 clause puts
*"via is a Seat whose `revocation` basis reaches it"* INSIDE THE GATE, and ruling (3)'s rule
(`rung_above_same_faction`) asks for the seat's PARENT rung, while ruling (4)'s purview asks for a
seat's SUBTREE. The gate is in `state/`; `queries/` imports `state/` and never the reverse
(`state/__init__.py`, `world.py`'s own header). So a gate that calls `world_q.parent_of` is an
upward import, and a gate that re-derives the walk is `CLAUDE.md` §8's second copy. `world_q`
re-exports these two names, so `world_q.parent_of is containment.parent_of` and every caller
(`loop/predicates`, the probes, the tests) reaches the same function object.

⚠ PRECEDENT, NOT INVENTION: `World.contain_ascends` lives in `state/` for the same reason --
*"ONE OWNER, TWO POLARITIES"*, the store's writer needs the ladder rule, so the rule lives where the
writer can reach it and the loop calls it from there.

Both read `w.tenures` and nothing else, so this module imports no carrier and no store -- it takes
the `World` it is handed and asks it. `descendants` traces `TRACE.query`: a consolidated walk must
not change what the walk traces.
"""

from __future__ import annotations

import functools
import operator

from typing import Optional

from ..gaps import Forbidden
from ..trace_log import TRACE

# NO `World` IMPORT, even under `TYPE_CHECKING`: `world` imports `gate`, which imports this module,
# and the import-cycle instrument counts a guarded import as an edge. The type is named as a string.


#: The kinds `edges_of` and `edges_to` read off the view outside a parallel map: those asked inside loops (oaths, commitments and restraints beside seats and places).
VIEWED = ("hold", "contain", "oblige", "commit", "detain", "ban")


class _LiveEdges:
    """The barrier's view of the Tenures a hot reader asks by kind and one end: Tenure OBJECTS, in
    `w.tenures` order. Objects, not ids, because `seat_hold` returns the
    Tenure; so a reader re-asks `t.live` / `t.until` of the object it is handed, and a Tenure closed
    since the view was built reads as closed. What a held object cannot show is a Tenure ADDED or REMOVED, which
    `stamp` (`World.tenure_extent`) catches: `_view` rebuilds on a changed stamp.

    THE BOUND. The edges are filed by `(kind, subject)` (`by`), by `(kind, object)` (`to`), by `kind` (`all`) and by id (`ids`). Outside a
    parallel map only `edges_of` and `edges_to` a `VIEWED` kind, `edge_named` and `descendants`, read it; every other question scans the store there (`_frozen`). Any of these rewritten in place, or a list edited by hand, moves no stamp and is not seen until the next `discard_caches`.
    The game does neither outside the store's own writers, which all move it; a harness that rewrites an edge by hand must discard."""

    def __init__(self, stamp: tuple, tenures) -> None:
        self.stamp, self._tenures = stamp, tenures

    def _filed(self, key) -> dict:
        out: dict = {}
        for t in self._tenures:
            out.setdefault(key(t), []).append(t)
        return out

    # Each is filed when it is first asked for: a write that moves the stamp is mostly followed by a question from one end alone.
    by = functools.cached_property(lambda self: self._filed(operator.attrgetter("kind", "subject")))
    to = functools.cached_property(lambda self: self._filed(operator.attrgetter("kind", "object")))
    all = functools.cached_property(lambda self: self._filed(operator.attrgetter("kind")))
    ids = functools.cached_property(lambda self: {t.id: t for t in reversed(self._tenures)})      # the first of an id


def _view(w: "World") -> Optional["_LiveEdges"]:
    """The barrier's view, current for the store as it stands, or `None` where there is none to read.

    Outside a parallel map it is built or rebuilt on a moved `World.tenure_extent`. Inside one, `cache_at_barrier` refuses, so only a
    view already built AND still carrying the current stamp is read (`World.barrier_cache_get` builds nothing)."""
    stamp = w.tenure_extent()
    if w.in_parallel_map:
        kept = w.barrier_cache_get("live_edges")
        return kept[0] if kept is not None and kept[0].stamp == stamp else None
    kept = w.cache_at_barrier("live_edges", lambda: [None])
    if kept[0] is None or kept[0].stamp != stamp:
        kept[0] = _LiveEdges(stamp, list(w.tenures))      # a plain list: a world in play may be copied, and the store's own view refuses it
    return kept[0]


def file_edges(w: "World") -> None:
    """Every filing of the view made now, before a parallel map: nothing inside one builds anything."""
    view = _view(w)
    view.by, view.to, view.all, view.ids


def _frozen(w: "World") -> Optional["_LiveEdges"]:
    """`_view` inside a parallel map or a `World.reading()`, where nothing may write a tie, by hand or otherwise; elsewhere `None`, and the reader scans the store."""
    return _view(w) if w.in_parallel_map or w.kept is not None else None


def kept_while_reading(fn):
    """v19 PAGE: inside `World.reading()` (nothing is written there), `fn(w, *args)` is worked out once for each `args` and dropped when the reading ends;
    outside it, nothing is kept. A list is handed out as a copy. A repeat answered from what is kept writes no trace row, so a run's `QUERY` count falls."""
    @functools.wraps(fn)
    def ask(w, *args, **kw):
        kept = w.kept
        if kept is None:
            return fn(w, *args, **kw)
        key = (fn, *args, *sorted(kw.items()))
        if key not in kept:
            kept[key] = fn(w, *args, **kw)
        out = kept[key]
        return list(out) if type(out) is list else out
    return ask


def kept_of_event(read, w, e):
    """`read(w, e)`, worked out once for each Event inside `World.reading()` as `kept_while_reading` keeps a reading of ids: an Event is no key, so it is kept by which one it is, and held beside its answer."""
    if w.kept is None:
        return read(w, e)
    key = read, id(e)
    if key not in w.kept:
        w.kept[key] = e, read(w, e)
    return w.kept[key][1]


def edges_of(w: "World", kind: str, subject: Optional[str]) -> list:
    """Every `kind` Tenure of `subject` (live or closed), in `w.tenures` order; the caller filters, and writes into none of them.

    From the barrier's cache (`World.cache_at_barrier`, key `"live_edges"`, dropped by `discard_caches`
    like every barrier index) where a current one may be read (`_view`): `parent_of`, `seat_hold` and `_eligible` read this
    inside loops, and each asked `w.tenures`, which sorts and concatenates the whole store per call. Where
    none may be, the answer is the same scan of `w.tenures` those
    readers made, so the two routes agree.

    This lives in `state/` and not in `queries/cache.py` because `state/` may not import `queries/`
    (`gate.py` is a reader); the key and the shape have this one owner."""
    view = _view(w) if kind in VIEWED else _frozen(w)
    if view is not None:
        return view.by.get((kind, subject), [])
    return [t for t in w.tenures if t.kind == kind and t.subject == subject]


def edges_to(w: "World", kind: str, obj: Optional[str]) -> list:
    """`edges_of`, asked from the other end: every `kind` Tenure whose object is `obj`; the same view answers it for the same kinds."""
    view = _view(w) if kind in VIEWED else _frozen(w)
    if view is not None:
        return view.to.get((kind, obj), [])
    return [t for t in w.tenures if t.kind == kind and t.object == obj]


def edges_all(w: "World", kind: str) -> list:
    """`edges_of`, asked of everybody: every `kind` Tenure."""
    view = _frozen(w)
    return view.all.get(kind, []) if view is not None else [t for t in w.tenures if t.kind == kind]


def edge_named(w: "World", tid: str) -> Optional["Tenure"]:
    """The Tenure with this id (the first in `w.tenures` order), or `None`. `notice.py::notice` asks it once per change for each pair that reaches its last test
    (`ED-IN-0267`); `loop/witness.py`'s deposit trigger also reads every change of every Event through `epistemic._public_edge_ends`, and
    `hold_holder_news` makes the same lookup once more per change."""
    view = _view(w)           # an id is never rewritten, so what moves no stamp moves no answer here
    return view.ids.get(tid) if view is not None else next((t for t in w.tenures if t.id == tid), None)


def home_of_one(w: "World", pid: str) -> Optional[str]:
    """`home_of(w).get(pid)` for one PERSON, without building everyone's map: the object of his LAST live `contain` edge
    (`home_map`'s last-write-wins). Writes the trace row `home_of` writes."""
    TRACE.query("home_of", "resolver")
    for t in reversed(edges_of(w, "contain", pid)):
        if t.live:
            return t.object
    return None


def ground_of(w: "World", pid: str) -> Optional[str]:
    """v17 M.D1: THE GROUND `pid` ANSWERS TO: where he stands, or, on a road, where he set out from until he arrives. What asks where he IS asks `home_of`, which has him nowhere."""
    at = home_of_one(w, pid)
    p = w.persons.get(pid) if at is None else None
    return p.under_way.origin if p is not None and p.under_way is not None and p.under_way.place is None else at


def parent_of(w: "World", rung_id: str) -> Optional[str]:
    for t in edges_of(w, "contain", rung_id):
        if t.live:
            return t.object
    return None


@kept_while_reading
def descendants(w: "World", rung_id: str) -> list[str]:
    """S6.1 -- the CONTAINMENT TREE and only it. S38.1: ITERATIVE, with a visited set --
    the reference graph is cyclic ON PURPOSE and a tree walk hangs on the NORMAL case."""
    TRACE.query("descendants", "resolver")
    # Each object's `contain` edges are read in Tenure order. Liveness is read off the edge at the walk, so one closed since the view was built is out.
    view = _view(w)
    out, seen, stack = [], {rung_id}, [rung_id]
    while stack:
        cur = stack.pop()
        for t in view.to.get(("contain", cur), ()) if view is not None else edges_to(w, "contain", cur):
            if t.until is None and t.subject not in seen:
                seen.add(t.subject); out.append(t.subject); stack.append(t.subject)
    return out


# =================================================================================================
# ⚠ `ancestry` AND `home_of` ARE HERE FOR THE REASON `parent_of`/`descendants` ARE, AND BY THE SAME
# ROUTE. The write gate's `determination` basis (`state/gate.py::may_determine`) asks whether a
# judging seat's ground contains the PARTY's home -- the bench's containment test (`judging_set`'s,
# `H-32`), asked of the person a determination binds. The gate is in `state/`, which may not import
# `queries/`; a gate re-deriving either walk would be `CLAUDE.md` §8's second copy. `world_q`
# re-exports them: `world_q.ancestry is containment.ancestry`, `world_q.home_of is
# containment.home_of`. `home_of` traces `TRACE.query` and `ancestry` traces nothing -- a shared walk
# must not change what it traces (`ancestry`'s own docstring says why).
# =================================================================================================


def home_of(w: "World") -> dict:
    """`{person id: containing rung id}` for every person with a live `contain` edge.

    ⚠ **THE INVERSE OF `presence`.** `presence(w, rung)` answers *who is here*; this answers *where
    is everyone*, the question `harness/populated.py::census`, `tools/export_npc_roster.py` and
    `engine/season/tests/test_season_shape.py` each ask. That is load-bearing rather than cosmetic:
    `export_npc_roster.py --check` detects drift by comparing ITS notion of home against the
    builder's, and `census`'s `largest_building` is asserted in the suite. A change to what counts as
    home — a dead tenure, a person with two contain edges — lands in one place (§8, and the §0.1 pt 5
    pattern-defect signature).

    ⚠ LAST WRITE WINS on a person with more than one live `contain`, which `World.add_tenure`
    does not forbid. That is the behaviour every reader of this map relies on; it is deliberately
    not tightened here."""
    TRACE.query("home_of", "resolver")
    return home_map(w)


def home_map(w: "World") -> dict:
    """`home_of`'s map WITHOUT its trace row: the one place the rule lives, read by `home_of` (which traces) and
    by `queries/cache.py::home_index` (the barrier-scoped copy, whose readers trace per read instead, so the
    row stream is the one `home_of` per call wrote). Same last-write-wins as `home_of`."""
    return {t.subject: t.object for t in edges_all(w, "contain") if t.live and t.subject in w.persons}


def ancestry(w: "World", rung_id: str) -> list[str]:
    """`[rung_id, its parent, ..., the root]` — the containment walk up from a rung.

    ⚠ **ONE OWNER OF THE CHAIN.** `parent_of` owns ONE EDGE; every caller that wants the CHAIN asks this
    loop -- step, guard with a visited set, stop at the root or on a revisit. §8: the walk is a rule,
    and a rule lives once.

    ⚠ **THE VISITED SET IS LOAD-BEARING, NOT DEFENSIVE.** `World.add_tenure` enforces strict
    ascent on a `contain` edge, so a well-formed world presents no cycle — but `contain_ascends`
    passes any edge whose endpoints are not both resolvable rungs, so a half-built world can.

    The start rung is INCLUDED, so `len(ancestry(w, r)) - 1` is its depth and a root returns
    `[root]`. An unknown id returns `[id]` — this reports the containment edges that exist and
    does not assert the rung does.

    ⚠ **IT DOES NOT `TRACE`.** A shared helper must be INVISIBLE to its callers: the moment it emits,
    consolidating copies becomes a behaviour change (`TRACE.txt` and `results.json` would move), and
    the callers own their query names."""
    out: list[str] = []
    seen: set[str] = set()
    cur: str | None = rung_id
    while cur is not None and cur not in seen:
        out.append(cur); seen.add(cur)
        cur = parent_of(w, cur)
    return out


# B21.59 -- THE RESIDENCE KIND AND THE ONE-PERSON READ MOVE HERE FROM `queries/world_q.py` (which imports them, and re-exports `RESIDE_KIND`: `world_q.RESIDE_KIND
# is containment.RESIDE_KIND`), for `parent_of`'s reason: `state/gate.py::may_levy` asks where a cohort LIVES, and the gate may not import
# `queries/`. The roster check on the kind stays with `world_q` (it imports the roster); `residence_of`, the aggregate, stays there too.
RESIDE_KIND = "reside"
TOWN_KIND = "settlement"      # [canonical: engine/season/rosters.yaml §rung_kinds]


def _refuse_two_residences(pid: str, first: str, second: str) -> None:
    """THE ONE OWNER OF *A PERSON LIVES IN ONE PLACE* (plan position `19c`): raised by `residence_of` (over the
    aggregate) and `lives_in` (over one person's own edges) alike, so the rule, its kind and its text live once."""
    raise Forbidden(
        f"{pid!r} has two live `{RESIDE_KIND}` edges ({first!r}, {second!r})", "S15",
        law="plan position `19c` -- a person lives in ONE place; `migrate` closes the old "
            "residence as it opens the new, so this world was built by hand")


def lives_in(p: "Person") -> Optional[str]:
    """THE RUNG ONE PERSON LIVES IN -- the object of his one live `reside` edge, read off his OWN edges
    (`p.tenures`), or `None` for a man of no fixed abode; two raise (`_refuse_two_residences`, `residence_of`'s
    rule). The per-person read `kit_of` takes; `residence_of` keeps its scan of the aggregate (it maps everyone,
    and an edge not yet re-homed onto its subject is in `w.tenures` and not in `p.tenures`)."""
    found = [t.object for t in p.tenures if t.kind == RESIDE_KIND and t.live]
    if len(found) > 1:
        _refuse_two_residences(p.id, found[0], found[1])
    return found[0] if found else None


def town_of(w: "World", rung_id: str) -> Optional[str]:
    """The town at or above a rung, or `None` for a place in none."""
    return next((r for r in ancestry(w, rung_id) if r in w.rungs and w.rungs[r].kind == TOWN_KIND), None)
