"""`harness.spans` -- THE SPAN REPORT: for any act, which era, regime, strife, arc and story it falls in.

A reader over a finished World. It stores nothing, no choice and no roll consults it, and it changes
nothing in play (`tests/test_span_report.py` observes the content hash). It is the first stage of
`proposals/2026-12-23-season-time-model_part12.md` §B3 and §B7 step 1 (reference only; R24 is the
ruling that it comes first).

A SPAN is its kind, what opened it, what closed it if anything, where, who is in it, and its name.
Each kind is read off an owner that already exists:

  * era     `world_q.flows_in(w).eras`, cut AS THE CODE CUTS THEM (a change at the head seat, or the
            first named condition rising or the last falling), not by the proposed peace rule;
  * regime  the faction at the realm's seat, over the log (`_regimes`); form of rule has no carrier;
  * strife  the strands the code links today (`world_q.flows_in(w).strands`), not the table of §B4;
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
from ..state.gate import PERSON_DIED
from . import arc as ARC
from . import chronicle as CH
from .corpus_run import refusal_sets
from .soak import _occasion_row

KINDS = ("era", "regime", "strife", "arc", "story")

#: Printed with every report: what each column is read from, and what it cannot read.
MARKS = (
    "eras are cut as the code cuts them today (head seat or named condition), not by the peace rule",
    "regimes follow the faction at the realm's seat; the form of rule is recorded nowhere",
    "strife is read from the strands the code links today (flows_in); going quiet closes none",
    "a person's arc closes only on a released commitment; an aim met is recorded nowhere, and the dead have no arc",
    "the story column is empty: acts do not yet record what prompted them",
)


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
    last: int                       # the last season played
    acts: tuple                     # the act ids placed (all that left an Event; under a focus, those he heard of)
    unplaced: int                   # acts that left no Event, or that he heard nothing of

    def of(self, kind: str) -> tuple:
        return tuple(s for s in self.spans if s.kind == kind)

    def falls_in(self, act_id: str) -> dict:
        """`{kind: (span names)}` for one act."""
        return {k: tuple(s.name for s in self.of(k) if act_id in s.acts) for k in KINDS}

    def size(self, kind: str) -> dict:
        """R17: how many spans of `kind`, how many still stand, and their length and number of people."""
        ss = self.of(kind)
        lengths, heads = [s.length(self.last) for s in ss], [len(s.people) for s in ss]
        return {"spans": len(ss), "standing": sum(1 for s in ss if s.closed is None),
                "seasons_mean": sum(lengths) / len(ss) if ss else 0.0, "seasons_max": max(lengths, default=0),
                "people_mean": sum(heads) / len(ss) if ss else 0.0, "people_max": max(heads, default=0),
                "acts": len({a for s in ss for a in s.acts})}


class _Acts:
    """The acts in view and, per act, its Events, season and persons (its actor, and its subject where that is a person)."""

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
        self.persons = frozenset(w.persons)

    def people(self, ids) -> frozenset:
        out: set = set()
        for i in ids:
            a = self.by_id[i]
            sub = a.payload.get("subject") if isinstance(a.payload, dict) else None
            out.add(a.actor)
            if sub in self.persons:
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
        members.setdefault(era_at(evs[0]).id, []).append(aid)
    out = []
    for era in flows.eras:
        opened = ticks.get(era.opened_by, 0)
        standing, holder = era.rule if era.rule else ("unknown", None)
        name = CH.era_name(t, standing, era.conditions, SHEET.REGARD_BANDS[1],
                           CH._name(w.persons, holder) if holder else "", opened // len(SEASONS_OF_YEAR))
        out.append(rd.span("era", name, opened, ticks.get(era.closed_by) if era.closed_by else None, _realm(w),
                           members.get(era.id, ())))
    return out


def _faction_name(w, pid: str) -> Optional[str]:
    """The faction `pid` belongs to, by its roster name (`world_q.faction_of` answers its Proposition), or `None`."""
    prop = world_q.faction_of(w, pid)
    return FACTION_BY_PROP.get(prop, prop)


def _regimes(w, rd: _Acts) -> list:
    """THE FACTION AT THE REALM'S SEAT, over the log: it starts as the faction holding the realm rung at the
    build, else `SOVEREIGN_FACTION`, and changes when a `hold` on the realm rung, or on the ruling faction's
    head seat, opens to a person of another faction. An empty seat does not end it. STATED LIMITS: the
    holder's faction is read as it stands at the reading, and a dead holder's tenures are gone, so a change
    of rule by someone since dead is missed."""
    realm = _realm(w)
    tenures = {t.id: t for t in w.tenures}
    opened = [(i, e.emitted_at, tenures[c.subject]) for i, e in enumerate(w.log) for c in e.changes
              if c.field == "since" and c.subject in tenures and tenures[c.subject].kind == "hold"]
    new = {t.id for _i, _k, t in opened}
    built = next((t for t in tenures.values() if t.kind == "hold" and t.object == realm and t.id not in new), None)
    faction = (_faction_name(w, built.subject) if built is not None else None) or SOVEREIGN_FACTION
    cuts = [(-1, 0, faction)]                                                  # (log position, season, faction)
    for i, tick, t in opened:
        if t.object != realm and t.object != HEAD_SEAT.get(faction):
            continue
        f = _faction_name(w, t.subject)
        if f is not None and f != faction:
            faction = f
            cuts.append((i, tick, f))
    out = []
    for n, (start, tick, f) in enumerate(cuts):
        end, closed = (cuts[n + 1][0], cuts[n + 1][1]) if n + 1 < len(cuts) else (len(w.log), None)
        ids = [a for a, p in rd.pos.items() if start <= p < end]
        out.append(rd.span("regime", f"the rule of {f}", tick, closed, realm, ids))
    return out


def _strife_span(w, rd: _Acts, t, strand, opened: int, closed: Optional[int], ids) -> Span:
    return rd.span("strife", CH._strand_name(w, t, strand), opened, closed, strand.rung, ids, strand.parties)


def _strifes(w, rd: _Acts, flows, t) -> list:
    ticks = {e.id: e.emitted_at for e in w.log}
    out = []
    for s in flows.strands:
        first = next((m.event for m in s.moves if m.opens), s.moves[0].event)
        ids = {rd.act_of[m.event].id for m in s.moves if m.event in rd.act_of}
        closed = ticks[s.moves[-1].event] if world_q.concluded(w, s) else None
        out.append(_strife_span(w, rd, t, s, min(ticks[first], ticks[s.moves[0].event]), closed, ids))
    return out


def _person_arcs(w, rd: _Acts) -> list:
    """One arc per person and aim `arc.read_arcs` finds. It opens at their first such act, takes in every
    unrefused act of theirs on that aim while it stands, and closes when the commitment is released."""
    def aims(world, p):
        return world_q.ambitions(world, p, ended=True)

    thrust = ARC.ambition_thrusts(w, aims)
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
            ids = [a for a in mine.get((pid, aim), found) if opened <= rd.tick[a] and (closed is None or rd.tick[a] <= closed)]
            out.append(rd.span("arc", f"{CH._name(w.persons, pid)}: {aim}", opened, closed, None, ids, {pid}))
    return out


def _place_arcs(w, rd: _Acts, strifes: list) -> list:
    """A place's arc: it opens with a strife there and closes when none is left standing there."""
    by_place: dict = {}
    for s in strifes:
        if s.place is not None:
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

def _marked(w, p, t) -> tuple:
    """`(eras, regimes)` as `p` holds them: their marker at each season played, over the claims they held by then.
    An era is cut where the head seat's standing or holder changes, or where the realm starts or stops being
    troubled (the code's own cut); a regime where the faction of the holder they know of changes."""
    eras: list = []                                         # [first season, last season, standing, holder, conditions]
    regimes: list = []                                      # [first season, last season, faction]
    faction = None
    for tick in range(w.tick):
        _, me, v = CH._person_as_of(w, p, tick, lambda c: c.when <= tick)
        mk = SHEET.marker(me, v, w.fixtures)
        key = (mk.standing, mk.holder, bool(mk.conditions))
        if eras and (eras[-1][2], eras[-1][3], bool(eras[-1][4])) == key:
            eras[-1][1] = tick
            eras[-1][4] |= set(mk.conditions)
        else:
            eras.append([tick, tick, mk.standing, mk.holder, set(mk.conditions)])
        faction = (_faction_name(w, mk.holder) if mk.holder else None) or faction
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
    eras, regimes = _marked(w, p, t)
    spans = []
    for n, (first, last, standing, holder, conditions) in enumerate(eras):
        ids = [a for a in heard if first <= rd.tick[a] <= last]
        order = tuple(c for c in world_q.ERA_CONDITIONS if c in conditions)
        name = CH.era_name(t, standing, order, SHEET.REGARD_BANDS[1], CH._name(w.persons, holder) if holder else "",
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
    spans += [a for a in _person_arcs(w, rd) if a.people == {pid}]     # their own aims only: another's aim is not a thing heard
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
    return SpanReport(tuple(spans), focus, max(w.tick - 1, 0), tuple(a for a in rd.by_id if a in seen),
                      len(rd.by_id) - len(seen))


# ---------------------------------------------------------------------------------------------
# THE PRINTED REPORT
# ---------------------------------------------------------------------------------------------

def _when(tick: int) -> str:
    return f"y{tick // len(SEASONS_OF_YEAR)} {SEASONS_OF_YEAR[tick % len(SEASONS_OF_YEAR)]}"


def lines(r: SpanReport, top: int = 10) -> list:
    """The report as printed: the marks, R17's sizes, then each kind's spans (the `top` largest by people)."""
    out = [f"SPANS{f' as {r.focus} has heard of them' if r.focus else ''}: {r.last + 1} season(s), {len(r.acts)} acts "
           f"placed, {r.unplaced} not ({'unheard' if r.focus else 'no Event'})"]
    out += [f"  note: {m}" for m in MARKS]
    out.append(f"  {'kind':<8}{'spans':>6}{'standing':>9}{'seasons mean/max':>18}{'people mean/max':>17}{'acts':>6}")
    for k in KINDS:
        s = r.size(k)
        out.append(f"  {k:<8}{s['spans']:>6}{s['standing']:>9}{s['seasons_mean']:>13.1f} / {s['seasons_max']:<3}"
                   f"{s['people_mean']:>11.1f} / {s['people_max']:<3}{s['acts']:>5}")
    for k in KINDS:
        ss = sorted(r.of(k), key=lambda s: (s.opened, s.name) if k in ("era", "regime") else (-len(s.people), -len(s.acts), s.name))
        if not ss:
            out.append(f"  {k}: none")
            continue
        out.append(f"  {k}:")
        out += [f"    {s.name} [{_when(s.opened)} to {'now' if s.closed is None else _when(s.closed)}]"
                f"{f' at {s.place}' if s.place else ''}: {len(s.people)} people, {len(s.acts)} acts" for s in ss[:top]]
        if len(ss) > top:
            out.append(f"    ... and {len(ss) - top} more")
    return out


def act_line(w, r: SpanReport, act_id: str) -> str:
    a = next(a for a in w.acts if a.id == act_id)
    where = r.falls_in(act_id)
    return f"{act_id} {CH._name(w.persons, a.actor)} {a.verb}: " + "  ".join(f"{k}={'; '.join(where[k]) or '-'}" for k in KINDS)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m engine.season.harness.spans", description=__doc__.split("\n\n")[0])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seasons", type=int, default=3)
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
