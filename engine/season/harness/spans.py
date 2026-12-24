"""`harness.spans` -- THE SPAN REPORT: for any act, which era, regime, strife, arc and story it falls in.

A reader over a finished World. It stores nothing, no choice and no roll consults it, and it changes
nothing in play (`tests/test_span_report.py` observes the content hash).

A SPAN is its kind, what opened it, what closed it if anything, where, who is in it, and its name.
Each kind is read off an owner that already exists:

  * era     `world_q.flows_in(w).eras`, cut AS THE CODE CUTS THEM (a change at the head seat, or the
            first named condition rising or the last falling), not by any rule about peace;
  * regime  the faction at the realm's seat, over the log (`_regimes`); form of rule has no carrier;
  * strife  the strands the code links today (`world_q.flows_in(w).strands`), not a table of troubles by place;
  * arc     a person's: `arc.read_arcs` over `arc.ambition_thrusts`. A place's: the stretches in which
            any strife stands there;
  * story   none: acts do not record what prompted them.

`report(w, focus=pid)` builds each span from what `pid` has heard: the era and regime from their own
marker season by season (`decision/sheet.py::marker`), strifes from `world_q.flows_known`, acts from
the claims their ledger holds, and no person's aim but their own.

`python -m engine.season.harness.spans --seed 0 --seasons 3 [--as PID] [--acts | --act ID]`
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Optional

from ..data.rosters import FACTION_BY_PROP, HEAD_SEAT, SEASONS_OF_YEAR, SOVEREIGN_FACTION
from ..decision import sheet as SHEET
from ..queries import world_q
from ..state.carriers import subject_of
from . import arc as ARC
from . import chronicle as CH
from .corpus_run import refusal_sets
from .soak import _occasion_row

KINDS = ("era", "regime", "strife", "arc", "story")

#: Printed with every report: what each column is read from, and what it cannot read.
MARKS = (
    "eras are cut by the peace rule: a war that has stood long enough ends a peace, and quiet seasons with no major trouble open one",
    "regimes follow the faction at the realm's seat; the form of rule has no record of its own",
    "wars, contested seats and occupations are read from `troubles`, each opened and closed by its own Events; the rest of strife is read from the strands the code links today (flows_in); going quiet closes none",
    "a person's arc closes only on a released commitment; an aim met has no dated record, and the dead have no arc; a faction creed a member holds reads as an aim",
    "the story column is empty: acts do not yet record the act that prompted them",
)
#: Printed under `--as` besides.
FOCUS_MARKS = ("a ruler's faction is the one they held that season, whether or not this person had heard of a change",
               "under a focus strife is their strands alone: `troubles` has no reading of what one person has heard",
               "under a focus eras are cut off their own marker season by season, not by the peace rule")


@dataclass(frozen=True)
class Span:
    """One span. `opened` and `closed` are ticks (seasons); `closed` is `None` while it stands. `acts` are
    the ids of the acts it takes in; `people` the persons in it."""
    kind: str
    name: str
    opened: int
    closed: Optional[int]
    place: Optional[str]
    people: frozenset
    acts: frozenset

    def length(self, last: int) -> int:
        """Seasons it has lasted, both ends counted; a standing span runs to `last`, the last season played."""
        return (last if self.closed is None else self.closed) - self.opened + 1


@dataclass(frozen=True)
class SpanReport:
    spans: tuple
    focus: Optional[str]
    seasons: int                    # seasons played
    last: int                       # the last of them
    acts: tuple                     # the act ids placed (all that left an Event; under a focus, those he heard of)
    unplaced: int                   # acts that left no Event; under a focus 0 (how much they missed is not theirs to know)
    heard_as: dict                  # under a focus, act id -> (the doer where their claims of it name one, what they say happened)

    def of(self, kind: str) -> tuple:
        return tuple(s for s in self.spans if s.kind == kind)

    def falls_in(self, act_id: str) -> dict:
        """`{kind: (span names)}` for one act."""
        return {k: tuple(s.name for s in self.of(k) if act_id in s.acts) for k in KINDS}

    def size(self, kind: str) -> dict:
        """How many spans of `kind`, how many still stand, and their length and number of people."""
        ss = self.of(kind)
        lengths, heads = [s.length(self.last) for s in ss], [len(s.people) for s in ss]
        return {"spans": len(ss), "standing": sum(1 for s in ss if s.closed is None),
                "seasons_mean": sum(lengths) / len(ss) if ss else 0.0, "seasons_max": max(lengths, default=0),
                "people_mean": sum(heads) / len(ss) if ss else 0.0, "people_max": max(heads, default=0),
                "acts": len({a for s in ss for a in s.acts})}


class _Acts:
    """The acts in view and, per act, its Events, season and persons (its actor, and its subject where that is a person).
    `known`, set under a focus, is `{act id: the persons their claims of it name}`: who did it may be withheld from them."""

    def __init__(self, w):
        self.act_of = CH._act_of(w)
        self.events: dict = {}                                  # act id -> Event ids, log order
        self.tick: dict = {}
        self.pos: dict = {}
        for i, e in enumerate(w.log):
            a = self.act_of.get(e.id)
            if a is None:
                continue
            self.events.setdefault(a.id, []).append(e.id)
            self.tick.setdefault(a.id, e.emitted_at)
            self.pos.setdefault(a.id, i)
        self.by_id = {a.id: a for a in w.acts}
        self.persons = frozenset(w.persons) | {a.actor for a in self.by_id.values()}
        self.known: Optional[dict] = None
        self.heard_as: dict = {}                                # act id -> the predicates their claims of it carry

    def people(self, ids) -> frozenset:
        out: set = set()
        for i in ids:
            if self.known is not None:
                out |= self.known.get(i, set())
                continue
            a = self.by_id[i]
            out.add(a.actor)
            sub = subject_of(a)
            if isinstance(sub, str) and sub in self.persons:
                out.add(sub)
        return frozenset(out)

    def span(self, kind, name, opened, closed, place, ids, people=None) -> Span:
        return Span(kind, name, opened, closed, place, self.people(ids) if people is None else frozenset(people),
                    frozenset(ids))


def _realm(w) -> Optional[str]:
    return next(iter(sorted(r for r, g in w.rungs.items() if g.kind == world_q.REALM_KIND)), None)


# ---------------------------------------------------------------------------------------------
# THE WORLD'S SPANS
# ---------------------------------------------------------------------------------------------

def _eras(w, rd: _Acts, flows, t) -> list:
    era_at = CH.era_finder(flows, w.log)
    ticks = {e.id: e.emitted_at for e in w.log}
    members: dict = {}
    for aid, evs in rd.events.items():
        members.setdefault(era_at(evs[0]), []).append(aid)                # by the era, not its id: two can share an id
    out = []
    for era in flows.eras:
        opened = ticks.get(era.opened_by, 0)
        standing, holder = era.rule if era.rule else ("unknown", None)
        name = CH.era_name(t, standing, era.conditions, SHEET.REGARD_BANDS[1],
                           CH._name(w.persons, holder) if holder else "", opened // len(SEASONS_OF_YEAR), era.name)
        out.append(rd.span("era", name, opened, ticks.get(era.closed_by) if era.closed_by else None, _realm(w),
                           members.get(era, ())))
    return out


def _faction_name(w, pid: str, tick: int) -> Optional[str]:
    """The faction `pid` was committed to in season `tick`, by its roster name (`world_q._faction_at` answers its Proposition), or `None`."""
    prop = world_q._faction_at(w, pid, tick, world_q.faction_props(w))
    return FACTION_BY_PROP.get(prop, prop)


def _regimes(w, rd: _Acts) -> list:
    """THE FACTION AT THE REALM'S SEAT, over the log: the faction of whoever holds the sovereign faction's head
    seat, turn by turn (`world_q._rule_replay`, the eras' own replay), and, where someone holds the realm rung
    itself, that holder's faction from the hold's first mention. An empty seat does not end it. STATED LIMITS:
    a dead holder's tenures are gone (that turn is missed), and a realm hold since closed is not read."""
    realm = _realm(w)
    start, turns = world_q._rule_replay(w, world_q._StrifeReading(w), HEAD_SEAT.get(SOVEREIGN_FACTION))
    faction = (_faction_name(w, start[1], 0) if start[1] else None) or SOVEREIGN_FACTION
    cuts = [(-1, 0, faction)]                                                  # (log position, season, faction)
    for turn in turns:
        season = w.log[turn.index].emitted_at
        f = _faction_name(w, turn.after[1], season) if turn.after[1] else None
        if f is not None and f != cuts[-1][2]:
            cuts.append((turn.index, season, f))
    hold = world_q.governing_hold(w, realm) if realm else None
    at, tick = next(((i, e.emitted_at) for i, e in enumerate(w.log) for c in e.changes if hold is not None and c.subject == hold.id), (-1, 0))
    f = _faction_name(w, hold.subject, tick) if hold is not None else None
    if f is not None:
        cuts = [c for c in cuts if c[0] < at]
        if not cuts or cuts[-1][2] != f:
            cuts.append((at, tick, f))
    out = []
    for n, (begin, tick, f) in enumerate(cuts):
        end, closed = (cuts[n + 1][0], cuts[n + 1][1]) if n + 1 < len(cuts) else (len(w.log), None)
        ids = [a for a, p in rd.pos.items() if begin <= p < end]
        out.append(rd.span("regime", f"the rule of {f}", tick, closed, realm, ids))
    return out


def _strife_span(w, rd: _Acts, t, strand, opened: int, closed: Optional[int], ids) -> Span:
    return rd.span("strife", CH._strand_name(w, t, strand), opened, closed, strand.rung, ids, strand.parties | rd.people(ids))


def _strifes(w, rd: _Acts, flows, t) -> list:
    ticks = {e.id: e.emitted_at for e in w.log}
    out = []
    for s in flows.strands:
        ids = {rd.act_of[m.event].id for m in s.moves if m.event in rd.act_of}
        closed = world_q.strand_closing(w, s).emitted_at if world_q.concluded(w, s) else None
        out.append(_strife_span(w, rd, t, s, ticks[s.moves[0].event], closed, ids))
    return out + _troubles(w, rd)


def _troubles(w, rd: _Acts) -> list:
    """One span per `world_q.troubles` row, holding the acts that opened and closed it and naming its sides."""
    def side(x: str) -> str:
        return CH._name(w.persons, x) if x in w.persons else FACTION_BY_PROP.get(x, x)

    out = []
    for tr in world_q.troubles(w):
        ids = {rd.act_of[e].id for e in (tr.opened, tr.closed) if e in rd.act_of}
        name = f"{tr.kind.replace('_', ' ')}: {' and '.join(side(x) for x in tr.sides) or tr.place}"      # a hardship is between no one: named by its place
        out.append(rd.span("strife", name, tr.opened_season, tr.closed_season, tr.place, ids,
                           frozenset(x for x in tr.sides if x in rd.persons) | rd.people(ids)))
    return out


def _person_arcs(w, rd: _Acts) -> list:
    """One arc per person and aim `arc.read_arcs` finds. An act is read against the aims held in ITS season. The
    arc opens at their first such act, takes in every unrefused act of theirs on that aim while it stands, and
    closes when the commitment is released."""
    def thrust(act, occasion):
        if act.id not in rd.tick:
            return None
        return ARC.ambition_thrusts(w, lambda world, p: world_q.ambitions(world, p, at=rd.tick[act.id]))(act, occasion)

    shim = SimpleNamespace(w=w)                                                 # `read_arcs` reads a driver's `w` and no more
    reading = ARC.read_arcs(w, shim, thrust)
    refused = refusal_sets(w, w.tick)[0]
    mine: dict = {}
    for a in rd.by_id.values():
        if a.id in rd.tick and a.id not in refused:
            aim = thrust(a, _occasion_row(shim, a))
            if aim is not None:
                mine.setdefault((a.actor, aim), []).append(a.id)
    out = []
    for pid, by_aim in sorted(reading.arcs.items()):
        for aim, found in sorted(by_aim.items()):
            opened = min(rd.tick[a] for a in found)
            edges = [t for t in w.persons[pid].tenures if t.kind == "commit" and t.object == aim]
            closed = None if not edges or any(t.live for t in edges) else max(t.until for t in edges)
            ids = [a for a in mine.get((pid, aim), found) if rd.tick[a] >= opened]
            out.append(rd.span("arc", f"{CH._name(w.persons, pid)}: {aim}", opened, closed, None, ids, {pid}))
    return out


def _place_arcs(w, rd: _Acts, strifes: list) -> list:
    """A place's arc: it opens with a strife there and closes when none is left standing there."""
    by_place: dict = {}
    for s in strifes:
        if s.place is not None and (s.people or s.acts):            # a place's arc is someone's: a hardship, between no one, opens none
            by_place.setdefault(s.place, []).append(s)
    out = []
    for place, ss in sorted(by_place.items()):
        runs: list = []                                     # [opened, closed, strifes]
        for s in sorted(ss, key=lambda s: (s.opened, s.name)):
            if runs and (runs[-1][1] is None or s.opened <= runs[-1][1]):
                end = runs[-1][1]
                runs[-1][1] = None if end is None or s.closed is None else max(end, s.closed)
                runs[-1][2].append(s)
            else:
                runs.append([s.opened, s.closed, [s]])
        for opened, closed, inside in runs:
            out.append(rd.span("arc", f"the troubles of {place}", opened, closed, place,
                               {a for s in inside for a in s.acts}, {p for s in inside for p in s.people}))
    return out


# ---------------------------------------------------------------------------------------------
# ONE PERSON'S SPANS, from what they have heard
# ---------------------------------------------------------------------------------------------

def _marked(w, p) -> tuple:
    """`(eras, regimes)` as `p` holds them: their marker at each season played, over the claims they held by then.
    An era is cut where the head seat's standing or holder changes, or where the realm starts or stops being
    troubled (the code's own cut); a regime where the faction of the holder they know of changes."""
    eras: list = []                                         # [first season, last season, standing, holder, conditions, regard]
    regimes: list = []                                      # [first season, last season, faction]
    faction = None
    for tick in range(w.tick):
        _, me, v = CH._person_as_of(w, p, tick, lambda c: c.when <= tick)
        mk = SHEET.marker(me, v, w.fixtures)
        key = (mk.standing, mk.holder, bool(mk.conditions))
        if eras and (eras[-1][2], eras[-1][3], bool(eras[-1][4])) == key:
            eras[-1][1] = tick
            eras[-1][4] |= set(mk.conditions)
            eras[-1][5] = mk.regard
        else:
            eras.append([tick, tick, mk.standing, mk.holder, set(mk.conditions), mk.regard])
        if mk.holder:                                       # a dead holder's faction cannot be read: it cuts nothing, as in `_regimes`
            faction = _faction_name(w, mk.holder, tick) or faction or SOVEREIGN_FACTION
        if regimes and regimes[-1][2] == faction:
            regimes[-1][1] = tick
        else:
            regimes.append([tick, tick, faction])
    return eras, regimes


def _focused(w, rd: _Acts, t, pid: str) -> tuple:
    """`(spans, act ids)` from `pid`'s side."""
    p = w.persons[pid]
    held = {c.id: c for c in p.ledger}
    by_claim: dict = {}
    for cid, a in CH._deposited_from(w.log, rd.act_of, held):
        by_claim.setdefault(cid, set()).add(a.id)
    heard = {a for ids in by_claim.values() for a in ids if a in rd.tick}
    rd.known = {a: set() for a in heard}                                        # from here on, people come from claims
    for cid, ids in by_claim.items():
        c = held[cid]
        named = {x for x in (c.subject, c.value, getattr(c.value, "who", None)) if isinstance(x, str) and x in rd.persons}   # `who`: a sighting's doer
        for a in ids & heard:
            rd.known[a] |= named | ({pid} if rd.by_id[a].actor == pid else set())
            rd.heard_as.setdefault(a, set()).add(c.predicate)
    eras, regimes = _marked(w, p)
    spans = []
    for n, (first, last, standing, holder, conditions, regard) in enumerate(eras):
        ids = [a for a in heard if first <= rd.tick[a] <= last]
        order = tuple(c for c in world_q.ERA_CONDITIONS if c in conditions)
        name = CH.era_name(t, standing, order, regard, CH._name(w.persons, holder) if holder else "",
                           first // len(SEASONS_OF_YEAR))
        spans.append(rd.span("era", name, first, None if n == len(eras) - 1 else last + 1, _realm(w), ids))
    for n, (first, last, faction) in enumerate(regimes):
        ids = [a for a in heard if first <= rd.tick[a] <= last]
        name = f"the rule of {faction}" if faction else "a rule not yet heard of"
        spans.append(rd.span("regime", name, first, None if n == len(regimes) - 1 else last + 1, _realm(w), ids))
    facts = world_q._StrifeReading(w)
    strifes = []
    for s in world_q.flows_known(w, p, facts):
        claims = [held[m.event] for m in s.moves]
        ids = {a for m in s.moves for a in by_claim.get(m.event, ()) if a in rd.tick}
        closed = claims[-1].when if world_q.concluded_known(w, p, s, facts) else None
        strifes.append(_strife_span(w, rd, t, s, min(c.when for c in claims), closed, ids))
    spans += strifes
    for arc in _person_arcs(w, rd):                   # their own aims only: another's aim is not a thing heard
        ids = arc.acts & heard
        if arc.people == {pid} and ids:
            spans.append(rd.span("arc", arc.name, min(rd.tick[i] for i in ids), arc.closed, None, ids, {pid}))
    spans += _place_arcs(w, rd, strifes)
    return spans, heard


def report(w, focus: Optional[str] = None) -> SpanReport:
    """The spans of the world as it stands, or (`focus`, a living person's id) as that person has heard of them.
    Reads only."""
    if focus is not None and focus not in w.persons:
        raise ValueError(f"no living person {focus!r} to tell it from")
    rd, t = _Acts(w), CH.telling()
    if focus is None:
        flows = world_q.flows_in(w)
        strifes = _strifes(w, rd, flows, t)
        spans = _eras(w, rd, flows, t) + _regimes(w, rd) + strifes + _person_arcs(w, rd) + _place_arcs(w, rd, strifes)
        seen = set(rd.tick)
    else:
        spans, seen = _focused(w, rd, t, focus)
    return SpanReport(tuple(spans), focus, w.tick, max(w.tick - 1, 0), tuple(a for a in rd.by_id if a in seen),
                      0 if focus is not None else len(rd.by_id) - len(seen),
                      {a: (rd.by_id[a].actor if rd.by_id[a].actor in rd.known[a] else None, tuple(sorted(v))) for a, v in rd.heard_as.items()})


# ---------------------------------------------------------------------------------------------
# THE PRINTED REPORT
# ---------------------------------------------------------------------------------------------

def _when(tick: int) -> str:
    return f"y{tick // len(SEASONS_OF_YEAR)} {SEASONS_OF_YEAR[tick % len(SEASONS_OF_YEAR)]}"


def lines(r: SpanReport, top: int = 10) -> list:
    """The report as printed: the marks, the sizes, then each kind's spans (the `top` largest by people)."""
    out = [f"SPANS{f' as {r.focus} has heard of them' if r.focus else ''}: {r.seasons} season(s), {len(r.acts)} acts placed"
           + ("" if r.focus else f", {r.unplaced} not (no Event)")]
    out += [f"  note: {m}" for m in MARKS + (FOCUS_MARKS if r.focus else ())]
    out.append(f"  {'kind':<8}{'spans':>6}{'standing':>9}{'seasons mean/max':>18}{'people mean/max':>17}{'acts':>6}")
    for k in KINDS:
        s = r.size(k)
        out.append(f"  {k:<8}{s['spans']:>6}{s['standing']:>9}{s['seasons_mean']:>13.1f} / {s['seasons_max']:<3}"
                   f"{s['people_mean']:>11.1f} / {s['people_max']:<3}{s['acts']:>5}")
    for k in KINDS:
        timed = k in ("era", "regime")                      # listed in order of time and in full
        ss = list(r.of(k)) if timed else sorted(r.of(k), key=lambda s: (-len(s.people), -len(s.acts), s.name))
        shown = len(ss) if timed else top
        if not ss:
            out.append(f"  {k}: none")
            continue
        out.append(f"  {k}:")
        out += [f"    {s.name} [{_when(s.opened)} to {'now' if s.closed is None else _when(s.closed)}]"
                f"{f' at {s.place}' if s.place else ''}: {len(s.people)} people, {len(s.acts)} acts" for s in ss[:shown]]
        if len(ss) > shown:
            out.append(f"    ... and {len(ss) - shown} more")
    return out


def act_line(w, r: SpanReport, act_id: str) -> str:
    a = next(a for a in w.acts if a.id == act_id)
    where = r.falls_in(act_id)
    if r.focus is None:
        who, what = CH._name(w.persons, a.actor), a.verb
    else:                                                   # what they heard: the deed, and the doer only if theirs or named
        doer, said = r.heard_as.get(act_id, (None, ()))
        who, what = CH._name(w.persons, doer) if doer else "someone", ", ".join(said)
    return f"{act_id} {who} {what}: " + "  ".join(f"{k}={'; '.join(where[k]) or '-'}" for k in KINDS)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m engine.season.harness.spans", description=__doc__.split("\n\n")[0])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seasons", type=int, default=3)     # [JUSTIFIED: a run length for the printed report, not a game value: nothing in the model reads it]
    ap.add_argument("--cap", type=int, default=None, help="a smaller realm (`build_realm`'s cap)")
    ap.add_argument("--as", dest="focus", default=None, help="tell it from this person's side")
    ap.add_argument("--top", type=int, default=10, help="spans listed per kind")
    ap.add_argument("--acts", action="store_true", help="one line per act: which span of each kind it falls in")
    ap.add_argument("--act", default=None, help="that line for one act id")
    a = ap.parse_args(argv)
    from . import storybar                                     # the realm runner; the reader itself needs none
    w = storybar.drive(a.seed, a.seasons, "off", a.cap)[0]
    if a.focus is not None and a.focus not in w.persons:
        ap.error(f"no living person {a.focus!r}; some ids: {', '.join(sorted(w.persons)[:5])}")
    before = w.content_hash()
    r = report(w, a.focus)
    wanted = [a.act] if a.act else r.acts if a.acts else ()
    if a.act and a.act not in r.acts:
        ap.error(f"act {a.act!r} is not one this report places")
    print("\n".join(lines(r, a.top) + [act_line(w, r, i) for i in wanted]))
    print(f"  content hash before / after the report: {before} / {w.content_hash()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
