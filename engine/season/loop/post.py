"""`loop/post.py` -- WHEN A LETTER IS READ (v17 M.D2). WITNESS's own half, called by it alone: who may learn of an Event is settled there, by the channels and the deliveries as they stand;
this says on what day the one a letter was for learns of it.

What is written reaches its addressee at a rider's pace (`Fixtures days_per_leg_rider`), counted from where the writer stood on the day of writing to where the addressee stood then, or, for
one on a road, to where he is going. Until that day it is a `Letter` in `World.under_way`. What travels: an act done in writing (`Act.form`, `data/days.py::LETTERS`), to the person it was sent
to (`Act.sent_to`), to each person its document names, and to each a court's caller calls (M.D6); a proclaimed document (`witness.proclaimed`) and
whatever else is news of the realm (`rosters.yaml: witness_channels.event_reach`), to the people of each settlement (NEWS, v19); the answer to a writ, back to its giver, and a word on a paper of terms, back to who drew it. Whoever stood
in the room, the writer among them, learns of it that day, and every other channel keeps the reach it has. But what a letter comes to where it is read (a contested row's Event at a band) happens there, the day it gets there:
the news of it sets out from there, and its writer is one more reader of it, so he has it after the road there and back."""

from __future__ import annotations

from ..data.rosters import CAPTIVE_KINDS, PERSON_DIED, PLACE_NEWS_KINDS
from ..queries.person_q import DUEL_FOUGHT

from dataclasses import replace
from typing import Any, NamedTuple

from ..data.days import FIRST_DAY, LETTERS, day_after
from ..data.verbs import SCHEDULED_KIND, VERB_TABLE, WRIT_ANSWERS
from ..data.rosters import RECORD_CONTENT, WITNESS_CHANNELS, WRITTEN_TELLINGS
from ..epistemic import SERVICE_RUN_OUT, _public_edge_ends, _seat_place, announced, declared_on
from ..queries import world_q
from ..queries.person_q import addressees_of
from ..state.attribution import causing_act
from ..state.carriers import Letter, subject_of
from ..state.containment import ancestry
from ..state.gate import TENURE_CLOSED

IN_THE_ROOM = ("co_located", "surveil")      # the channels of one who was there, or watched the place himself
BY_NEWS = "reach"                            # the channel news travels a realm by
if not {*IN_THE_ROOM, BY_NEWS} <= set(WITNESS_CHANNELS):
    raise SystemExit(f"rosters.yaml: witness_channels no longer holds {sorted({*IN_THE_ROOM, BY_NEWS} - set(WITNESS_CHANNELS))}, which `loop/post.py` reads a letter's road by")


class Post(NamedTuple):
    """What one stretch's end delivers: `read`, `(person, the Event dated the day it reached him, channel)`, for what was sent to him by name; `news`, the same for the people of a place a
    proclaimed document, or news of the realm, has reached; `lapsed`, `(writer, Event, the dead addressee, day)`; and `taken`, `{(reader, Event id): Record id}` of those read by somebody who took them on the road."""
    read: list
    news: list
    lapsed: list
    taken: dict


def _keep(w, token, letters: list) -> None:
    """What is on its way is now `letters`: through the gate, under WITNESS's own token. A DEPARTURE FROM `04` §A.2, whose row for WITNESS
    gives it the ledgers alone, for the reason letters are WITNESS's at all: who learns of an Event is settled there and nowhere else (CONVENTION, named at the site)."""
    w.write("under_way", token, lambda: w.under_way.__setitem__(slice(None), letters), record_kind="Letter", fieldname="until", driver="Event")


def road_of(w, e, writer: str, reader: str) -> tuple:
    """`(from, to, the reader's journey or `None`)`: THE ROAD A LETTER OF `e` GOES BY: from where its writer stood that day to where its reader stood, or to where his road ends. Whoever has died since stood where he died."""
    places = w.places_on(e) or world_q.home_of(w)
    riding = w.roads_on(e).get(reader) if places.get(reader) is None else None
    return places.get(writer) or w.departed_from(writer, e.emitted_at), (places.get(reader) if riding is None else riding.to) or w.departed_from(reader, e.emitted_at), riding


def send(self, token, fan: list, papers: dict, channel: str, taken: dict = {}, forestalled: Any = (), owed: dict = {}) -> list:
    """`fan` with everything that is still on its way taken out of it and put in `World.under_way`. `papers`: `{Event id: [(document, is it proclaimed)]}`; `channel`: what a letter's reader
    learns of it by where no channel had admitted him. `taken`: `{(who took a letter on the road, Event id): the Record it is}`: it goes to him as it would have gone to whom it was for, and
    of him, `forestalled` (`(person, Event id)`), nothing is on its way."""
    w, sent, about, relayed, told = self.w, {}, {}, {}, set()      # `told`: LETTERS, the Events of what was told by letter
    admitted = {(pid, e.id) for pid, e, _ch in fan}
    for pid, e, _ch in fan:
        if e.id in about:
            continue
        act, docs = self.act_of.get(e.id), papers.get(e.id, ())
        realm = announced(w, e)
        answers = act is not None and act.verb in WRIT_ANSWERS and world_q.answers_a_writ(act.verb, e)
        offered = world_q.offers_answered(w, act, e)     # v19 DELIVERED: a word on a paper of terms goes back to who drew it
        served = world_q.warrant_issuers(w, act.actor, subject_of(act)) if act is not None and act.verb == "arrest" else ()     # v19 ARREST: word of an arrest goes back to the warrant's issuer
        if act is None or not (act.form in LETTERS or answers or served or any(p for _rec, p in docs)):     # a proclaimed paper goes to whom it names, news or no news
            about[e.id] = (act, set(), True, set(), None) if realm else None
            continue
        to = {aid for rec, _p in docs for aid in addressees_of(rec.subject_matter)} | {world_q.maker_of(w, subject_of(act)) if answers else act.sent_to}
        to |= offered | set(served)
        then = w.places_on(e) or {}                             # one who has died since was alive to be written to
        summons = {pid for c in e.changes if e.kind == SCHEDULED_KIND or not w.dates.get(c.subject, {}).get("motion") for pid in w.dates.get(c.subject, {}).get("called", ())}         # M.D6: a court's, one letter to everyone it calls
        to = to - {aid for aid, eid in forestalled if eid == e.id} | {who for who, eid in taken if eid == e.id}
        to = {aid for aid in to | summons if aid in w.persons or aid in then or w.departed_from(aid, e.emitted_at) is not None} - {act.actor}
        far = None                                              # NEWS (v19): where and when a letter's contest was had, `(place, (season, day))`
        if act.verb in WRITTEN_TELLINGS and act.form in LETTERS:      # LETTERS: what is told in writing is between the writer and its reader, and nothing of it waits on an answer
            told.add(e.id)
            realm = False
        # a paper the act made (a writ, a warrant) is made where it is written and is known there
        elif not docs and e.degree is not None and act.sent_to in to and VERB_TABLE[act.verb].contests:
            here_, there, riding = road_of(w, e, act.actor, act.sent_to)
            days = world_q.road_days(w, here_, there, "rider")
            if days or (days == 0 and riding is not None):      # one riding to the very town it is written in reads it when they arrive
                read_on = day_after(w.fixtures, (e.emitted_at, e.day or FIRST_DAY), days)
                far = there, max(read_on, riding.until) if riding is not None else read_on     # one on a road reads it when they arrive
                to |= {act.actor}
        about[e.id] = act, to, realm or any(p for _rec, p in docs), summons, far
    for eid, names in owed.items():                             # AFTERMATH (v19): whom it is owed to are written to, as a letter's reader is
        if eid in about:
            act, to, public, summons, far = about[eid] or (None, set(), False, set(), None)        # owed news is nobody's letter: it sets out from where it happened
            about[eid] = act, to | set(names), public, summons, far
    for eid, e in {e.id: e for _p, e, _c in fan}.items():       # NEWS (v19): a declaration of war goes to the head it is declared on by name, and from their seat to their own country
        if about.get(eid) is None or (enemy := declared_on(w, e)) is None or about[eid][0] is None:
            continue
        head, seat = enemy
        act, to, public, summons, far = about[eid]
        here_, _there, _riding = road_of(w, e, act.actor, head if head is not None else act.actor)
        if head is not None:
            to.add(head)
        if here_ is not None and ancestry(w, here_)[-1] != ancestry(w, seat)[-1] and (days := world_q.road_days(w, here_, seat, "rider")) is not None:
            relayed[eid] = head, seat, day_after(w.fixtures, (e.emitted_at, e.day or FIRST_DAY), days)
    for e in {e.id: e for _p, e, _c in fan}.values():           # whoever a proclaimed document names is served by name, wherever he is; and a letter is sent though its reader dies before it comes
        if about[e.id] is not None:
            _act, to, public, summons, far = about[e.id]
            fan = fan + [(aid, e, channel) for aid in sorted(to) if (aid, e.id) not in admitted and (public or aid in summons or aid not in w.persons or far or e.id in told)]
    here = []
    for pid, e, ch in fan:
        if about[e.id] is None:
            here.append((pid, e, ch))
            continue
        act, to, public, _summons, far = about[e.id]
        if e.id in told:
            if pid not in to:
                if pid == act.actor:
                    here.append((pid, e, ch))      # the writer knows at once that they wrote, and the room nothing
                continue
            ch = channel
        elif far is not None and ch in IN_THE_ROOM:           # who saw it written did not see it answered: they hear of it as the writer does, or as their town does
            if pid not in to and not public:
                continue
            ch = channel if pid in to else BY_NEWS
        elif ch in IN_THE_ROOM or (pid not in to and not (public and ch == BY_NEWS)):
            here.append((pid, e, ch))
            continue
        writer = None if act is None else act.actor
        if writer is None:                                      # nobody sent it: the news sets out from where it happened
            places = w.places_on(e) or world_q.home_of(w)
            start = world_q.event_place(w, e, homes=places) or _seat_place(w, e)
            riding = None
            where = places.get(pid) or w.departed_from(pid, e.emitted_at)
        else:
            start, where, riding = road_of(w, e, writer, pid)
        written = (e.emitted_at, e.day or FIRST_DAY)
        begun = written
        if far is not None:
            start, begun = far
        if (by := relayed.get(e.id)) is not None and pid != by[0] and where is not None and ancestry(w, where)[-1] == ancestry(w, by[1])[-1]:
            start, begun = by[1], by[2]
        name = pid if pid in to else world_q.gathered(w, where)
        if (e.id, name) not in sent:
            days = world_q.road_days(w, start, where, "rider")
            if days is None and pid not in to:
                continue                                        # no road takes the news there
            until = begun if days is None else day_after(w.fixtures, begun, days)
            if pid in to and riding is not None:
                until = max(until, riding.until)
            sent[e.id, name] = Letter(e.id, name, ch, written, until, place=pid not in to, lost=days is None, taken=taken.get((pid, e.id)))
        if sent[e.id, name].until == written and not sent[e.id, name].lost:
            here.append((pid, e, ch))
    if (off := [x for x in sent.values() if x.until != x.begun or x.lost]):
        _keep(w, token, w.under_way + off)
    return here


def deliver(self, token, last: int) -> Post:
    """Everything of `World.under_way` due by day `last` of this season, taken out of it. A letter waits for a reader on a road until the day he arrives. One whose reader has died comes back: its
    writer learns so after as many days again, and so at once of one no road could take."""
    w, waiting, got = self.w, [], Post([], [], [], {})
    queue, reached, towns, papers = list(w.under_way), set(), {}, {}
    due_now = {x.event for x in queue if x.until <= (w.tick, last)}
    events = {e.id: e for e in w.log if e.id in due_now} if due_now else {}
    by_name = {(x.to, x.event) for x in queue if not x.place}   # served by name, and not again with his neighbours

    def townsfolk(day: int) -> dict:
        """`{place: who stood there on `day`}`, places as `_key` has them."""
        if day not in towns:
            there, keys, out = w.places_at(day), {}, {}
            for pid in sorted(there):
                at = there[pid]
                if at not in keys:
                    keys[at] = world_q.gathered(w, at)
                if at is not None and pid in w.persons:             # nobody hears a crier from a road
                    out.setdefault(keys[at], []).append(pid)
            towns[day] = out
        return towns[day]

    for x in queue:                                             # a lapsed letter due back in the same stretch joins the end of it
        if x.until > (w.tick, last):
            waiting.append(x)
            continue
        e, due = events[x.event], x.until[1] if x.until[0] == w.tick else FIRST_DAY
        if x.place:
            for pid in townsfolk(due).get(x.to, ()):
                if e.id not in papers:
                    papers[e.id] = _papers(w, e)
                if (pid, e.id) not in reached and (pid, e.id) not in by_name and not _has(w.persons[pid], e, *papers[e.id]):
                    reached.add((pid, e.id))
                    got.news.append((pid, replace(e, day=due), x.channel))
            continue
        day = next((d for d in w.days_from(due) if w.places_at(d).get(x.to) is not None), None)
        if day is None and x.to not in w.persons or x.lost:
            # nobody writes back to say that whoever took it is dead; and nobody WROTE the word of a death or a lost town (AFTERMATH), nor what no act caused
            if x.about is None and x.taken is None and e.kind not in (PERSON_DIED, DUEL_FOUGHT, SERVICE_RUN_OUT) and e.kind not in PLACE_NEWS_KINDS | CAPTIVE_KINDS and (act := causing_act(w, e)) is not None and (e.kind not in (TENURE_CLOSED, *world_q.SEAT_OPENING_KINDS, world_q.MEN_LEVIED) or x.to == act.sent_to):     # v19 JOINING: whoever gave up a post wrote to nobody who may fill it
                back = x.until if x.lost else day_after(w.fixtures, max(x.until, (w.tick, FIRST_DAY)), _days(w, x))
                queue.append(Letter(x.event, act.actor, x.channel, x.until, back, about=x.to))
            continue
        p = w.persons.get(x.to)
        if p is None:
            continue                                            # he had it before he died
        if day is None and p.under_way is not None and p.under_way.place is None:
            waiting.append(x)
            continue
        day = due if day is None else day                       # somebody in no place, on no road, is found where he is
        if x.about is None and (act := causing_act(w, e)) is not None and act.actor == x.to and e.observed:
            e = replace(e, observed=())                         # word come back to its writer: what they read the day they wrote is no news of today
        if x.about is not None:
            got.lapsed.append((x.to, e, x.about, day))
        else:
            got.read.append((x.to, replace(e, day=day), x.channel))
            if x.taken is not None:
                got.taken[x.to, x.event] = x.taken
    if queue:
        _keep(w, token, waiting)
    return got


def _papers(w, e) -> tuple:
    """`(made, moved)`: the documents `e` made and the older ones it only names, read once per Event: naming the ends of an edge reads the whole tenure store."""
    named = {n for c in e.changes if c.subject for n in _public_edge_ends(w, c.subject) if n in w.records}
    made = {r for r in named if (first := w.first_event_naming(r)) is not None and first.id == e.id}     # a paper the world was built with has no making
    return made, named - made


def _has(p, e, made: set, moved: set) -> bool:
    """Does `p` hold already what `e` says? For a document `e` made, that they were told it or read it in another town; for an older one, that this news of it has reached them by another road
    (having read the paper is no word of what has since been done with it)."""
    if not (made or moved):
        return False
    said = f"{RECORD_CONTENT.get('predicate')}:"
    return any((c.subject in made and str(c.predicate).startswith(said)) or (c.subject in moved and c.predicate == e.kind and c.when >= e.emitted_at) for c in p.ledger)


def _days(w, x) -> int:
    """How many days `x` was on its way."""
    return (x.until[0] - x.begun[0]) * w.fixtures.get("season_days") + x.until[1] - x.begun[1]
