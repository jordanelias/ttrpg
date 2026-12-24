"""`loop/post.py` -- WHEN A LETTER IS READ (v17 M.D2). WITNESS's own half, called by it alone: who may learn of an Event is settled there, by the channels and the deliveries as they stand;
this says on what day the one a letter was for learns of it.

What is written reaches its addressee at a rider's pace (`Fixtures days_per_leg_rider`), counted from where the writer stood on the day of writing to where the addressee stood then, or, for
one on a road, to where he is going. Until that day it is a `Letter` in `World.under_way`. What travels: an act done in writing (`Act.form`, `data/days.py::LETTERS`), to the person it was sent
to (`Act.sent_to`) and to each person its document names; a proclaimed document (`witness.proclaimed`), to the people of each settlement; and the answer to a writ, back to its giver. Whoever stood
in the room, the writer among them, learns of it that day, and every other channel keeps the reach it has."""

from __future__ import annotations

from dataclasses import replace
from typing import NamedTuple

from ..data.days import FIRST_DAY, LETTERS, day_after
from ..data.verbs import WRIT_ANSWERS
from ..data.rosters import RECORD_CONTENT, WITNESS_CHANNELS
from ..epistemic import _public_edge_ends
from ..queries import world_q
from ..queries.person_q import addressees_of
from ..state.attribution import event_by_id
from ..state.carriers import Letter

IN_THE_ROOM = ("co_located", "surveil")      # the channels of one who was there, or watched the place himself
BY_NEWS = "reach"                            # the channel a proclaimed document's news travels a realm by
if not {*IN_THE_ROOM, BY_NEWS} <= set(WITNESS_CHANNELS):
    raise SystemExit(f"rosters.yaml: witness_channels no longer holds {sorted({*IN_THE_ROOM, BY_NEWS} - set(WITNESS_CHANNELS))}, which `loop/post.py` reads a letter's road by")


class Post(NamedTuple):
    """What one stretch's end delivers: `pairs`, `(person, the Event dated the day it reached him, channel)`, and `lapsed`, `(writer, Event, the dead addressee, day)`."""
    pairs: list
    lapsed: list


def _place(places: dict, w, pid):
    """Where a letter to `pid` is taken: where he stood, or where his road ends."""
    p = w.persons[pid]
    return p.under_way.to if pid not in places and p.under_way is not None else places.get(pid)


def _key(w, place):
    """What the people of a place are gathered under: their settlement, or the place itself where it is in none."""
    return world_q.settlement_at(w, place) or place


def send(self, fan: list, papers: dict, channel: str) -> list:
    """`fan` with everything that is still on its way taken out of it and put in `World.under_way`. `papers`: `{Event id: [(document, is it proclaimed)]}`; `channel`: what a letter's reader
    learns of it by where no channel had admitted him."""
    w, sent, about = self.w, {}, {}
    for pid, e, _ch in fan:
        if e.id in about:
            continue
        act, docs = self.act_of.get(e.id), papers.get(e.id, ())
        answers = act is not None and act.verb in WRIT_ANSWERS and e.degree is not None
        if act is None or not (act.form in LETTERS or answers):
            about[e.id] = None
            continue
        to = {aid for rec, _p in docs for aid in addressees_of(rec.subject_matter)} | {world_q.issuer_of(w, world_q.subject_of(act)) if answers else act.sent_to}
        about[e.id] = act, (to & w.persons.keys()) - {act.actor}, any(p for _rec, p in docs)
    admitted = {(pid, e.id) for pid, e, _ch in fan}
    for e in {e.id: e for _p, e, _c in fan}.values():           # whoever a proclaimed document names is served by name, wherever he is
        if about[e.id] is not None and about[e.id][2]:
            fan = fan + [(aid, e, channel) for aid in sorted(about[e.id][1]) if (aid, e.id) not in admitted]
    here = []
    for pid, e, ch in fan:
        if about[e.id] is None or ch in IN_THE_ROOM:
            here.append((pid, e, ch))
            continue
        act, to, public = about[e.id]
        if pid not in to and not (public and ch == BY_NEWS):
            here.append((pid, e, ch))
            continue
        places = w.places_on(e) or world_q.home_of(w)
        where = _place(places, w, pid)
        name = pid if pid in to else _key(w, where)
        if (e.id, name) not in sent:
            days = world_q.road_days(w, places.get(act.actor), where, "rider")
            begun = (e.emitted_at, e.day or FIRST_DAY)
            until = begun if days is None else day_after(w.fixtures, begun, days)
            if pid in to and w.persons[pid].under_way is not None and pid not in places:
                until = max(until, w.persons[pid].under_way.until)
            sent[e.id, name] = Letter(e.id, name, ch, begun, until, place=pid not in to, lost=days is None)
        if sent[e.id, name].until == sent[e.id, name].begun and not sent[e.id, name].lost:
            here.append((pid, e, ch))
    w.under_way.extend(x for x in sent.values() if x.until != x.begun or x.lost)
    return here


def deliver(self, last: int) -> Post:
    """Everything of `World.under_way` due by day `last` of this season, taken out of it. A letter waits for a reader on a road until the day he arrives. One whose reader has died comes back: its
    writer learns so after as many days again, and so at once of one no road could take."""
    w, waiting, got = self.w, [], Post([], [])
    queue, reached = list(w.under_way), set()
    for x in queue:                                             # a lapsed letter due back in the same stretch joins the end of it
        if x.until > (w.tick, last):
            waiting.append(x)
            continue
        e, due = event_by_id(w, x.event), x.until[1] if x.until[0] == w.tick else FIRST_DAY
        if x.place:
            there = w.places_at(due)
            for pid in sorted(there):
                if _key(w, there[pid]) == x.to and pid in w.persons and (pid, e.id) not in reached and not _has(w, w.persons[pid], e):
                    reached.add((pid, e.id))
                    got.pairs.append((pid, replace(e, day=due), x.channel))
            continue
        day = next((d for d in w.days_from(due) if x.to in w.places_at(d)), None)
        if day is None and x.to not in w.persons or x.lost:
            if x.about is None:
                back = x.until if x.lost else day_after(w.fixtures, x.until, _days(w, x))
                queue.append(Letter(x.event, world_q.causing_act(w, e).actor, x.channel, x.until, back, about=x.to))
            continue
        p = w.persons.get(x.to)
        if p is None:
            continue                                            # he had it before he died
        if day is None and p.under_way is not None:
            waiting.append(x)
            continue
        day = due if day is None else day                       # somebody in no place, on no road, is found where he is
        if x.about is not None:
            got.lapsed.append((x.to, e, x.about, day))
        else:
            got.pairs.append((x.to, replace(e, day=day), x.channel))
    w.under_way[:] = waiting
    return got


def _has(w, p, e) -> bool:
    """Does `p` hold already what a document `e` made says? He was told it, or read it in another town."""
    papers = {named for c in e.changes if c.subject for named in _public_edge_ends(w, c.subject) if named in w.records}
    return any(c.subject in papers and str(c.predicate).startswith(f"{RECORD_CONTENT.get('predicate')}:") for c in p.ledger)


def _days(w, x) -> int:
    """How many days `x` was on its way."""
    return (x.until[0] - x.begun[0]) * w.fixtures.get("season_days") + x.until[1] - x.begun[1]
