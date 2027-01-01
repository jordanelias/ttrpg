"""`loop/strife_cards.py` -- THE STRIFE CARDS, TOLD AS NEWS (the Chronicle; ED-WR-0126, ED-WR-0136; strife decks S3, its telling alone).

As each stretch of a season ends, and before WITNESS sends word of it round, the troubles are read as they stand (`trouble_q.every_trouble`). One past its line whose row in `states.yaml: troubles` has
words of its own (`says`) and that has not been told is told; one that was told and no longer stands is told as over. Nothing is drawn, capped, held back or hurried, and nobody is asked or made to do
anything: a card is one Event at the trouble's place, which goes by the riders' road that public news takes (`rosters.yaml: event_reach`).

WHICH TROUBLE A CARD IS OF is its kind, place and sides, never the Event that opened it: a run of pleas opens at another once its first asker dies. A moment (a fever, a chair that changed hands over one
who lives) opens and closes with one Event, so it is told once in its season, and never as over. Nothing is stored: what has been told is read off the log.
STATED LIMITS: a trouble whose place is gone, or that has none (a war gone quiet), is not told; of two alike between the same sides at one place, one card speaks."""
from __future__ import annotations

from ..data.matrix import Step
from ..data.requires import Observation
from ..data.states import TROUBLE_KINDS
from ..queries import trouble_q, world_q
from ..queries.trouble_q import MOMENT, OVER, STANDS, STRIFE_TOLD, StrifeTold, card_predicate


def tell_strife(self, token) -> list:
    """The cards of the stretch now ending, each an Event already logged; the driver hands them to WITNESS with the stretch's own."""
    w, out, last = self.w, [], {}                  # `last`: {(place, predicate): (the Event that last told of it, what it said)}
    for _, e in w.log.of_kinds((STRIFE_TOLD,)):
        last[e.observed[0].subject, e.observed[0].predicate] = e, e.observed[0].value
    w.discard_caches()
    standing, moments, at = {}, {}, (w.tick, self.day)
    for t in trouble_q.every_trouble(w):
        if TROUBLE_KINDS[t.kind].says is None or t.place not in w.rungs or not trouble_q.past_line(t, w.tick):
            continue
        key = t.place, card_predicate(t)
        if t.closed is None:
            standing.setdefault(key, t)
        elif t.closed == t.opened and t.closed_season == t.opened_season == w.tick:
            moments.setdefault(key, t)
    for key, t in standing.items():
        if key not in last or last[key][1].state != STANDS:
            out.append((key, _what(w, t, STANDS, at), [t.opened]))
    for key, t in moments.items():
        if key not in standing and (key not in last or last[key][1].since != w.tick):
            out.append((key, _what(w, t, MOMENT, at), [t.opened]))
    for key, (e, said) in last.items():
        if said.state == STANDS and key not in standing and key[0] in w.rungs:
            out.append((key, said._replace(state=OVER, at=at), [e.id]))
    if not out:
        return out
    w.step, mark = Step.CALENDAR, len(w.log)
    for (place, predicate), said, causes in out:
        w.write("strife", token, lambda: None, record_kind="Rung", fieldname="strife", driver="Event", emits=STRIFE_TOLD, subject=place, causes=causes,
                observed=(Observation(place, predicate, said),))
    w.discard_caches()
    return w.log[mark:]


def _what(w, t, state: str, at: tuple) -> StrifeTold:
    """What a card says beyond the kind, the place and the sides: who holds the place and is looked to, unless they are a side themselves, and the last season there is to act in."""
    held = world_q.governing_hold(w, t.place)
    return StrifeTold(state, t.opened_season, held.subject if held is not None and held.subject not in t.sides else None, trouble_q.deadline_of(w, t) if state == STANDS else None, at)
