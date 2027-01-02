"""WHAT A POST OWED LAST SEASON, AND WHETHER IT WAS DONE (ED-IN-0645, ED-IN-0647): merit is duty done, by somebody in particular. `offices.yaml: posts` says which duties each post owes (`owes:`);
this reads them off what has already happened, stores nothing, and makes one Event for each that was done or left undone in the season just ended. The Event is told to whoever knew it was due
(`epistemic.told_of`) and to nobody else, and gives each of them one claim: of the holder, `duty_kept:<duty>` or `duty_neglected:<duty>`, with a `Duty` for its value.

A duty that only its holder knew of has no row here, and is never announced: it comes out, if it does, by whoever saw it.

MATTER asks it at the start of season `t`, of season `t - 1`, before anybody acts again."""
from __future__ import annotations

from typing import NamedTuple

from ..data.requires import Observation
from ..data.rosters import BAN_KIND, DETAIN_KIND, DUTY_KEPT, DUTY_NEGLECTED, owes, seat_rank
from ..queries import world_q
from ..queries.person_q import addressees_of
from ..state.attribution import actor_of, causing_act
from ..state.carriers import Event
from ..state.containment import edge_named
from ..state.gate import may_fill, seat_faction
from ..state.ids import H, ROOT

BADLY = "badly"


#: How an argument came out (`verb_table.yaml: argue`), the one that moved somebody first.
SERMON_KINDS = ("argument.won", "argument.held", "argument.lost")


class Duty(NamedTuple):
    """What a claim about a duty says: the post (a seat id), which duty, to whom it was owed (a person, a house's name, or a town) and `how`, `""` or `BADLY`: done, and to no effect, which is want of skill and no word broken."""
    post: str
    duty: str
    to: str
    how: str = ""


def _holders(w) -> dict:
    """`{seat: holder}`, of every seat somebody of name holds and whose post owes something."""
    return {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and owes(t.object) and t.subject in w.persons and not w.persons[t.subject].is_cohort}


def _pleas(w, seat: str, holder: str, last: int):
    """EACH PLEA PUT TO THE HOLDER ANSWERED BY THE END OF THE SEASON AFTER IT CAME, whatever the answer. Owed to whoever asked."""
    answered = {}
    for _, e in w.log.of_kinds((world_q.PLEA_GRANTED, world_q.TERMS_DECLINED)):
        for o in e.observed:
            answered.setdefault(o.subject, (e.emitted_at, e.id))
    for _, e in w.log.of_kinds((world_q.PETITION_FILED,)):
        asker = actor_of(w, e)
        for rid in {c.subject for c in e.changes if c.subject in w.records}:
            rec = w.records[rid]
            if rec.kind != world_q.PETITION_RECORD_KIND or holder not in addressees_of(rec.subject_matter) or asker not in w.persons or asker == holder:
                continue
            when = answered.get(rid)
            if when is not None and when[0] == last and last - e.emitted_at <= 1:      # one answered later was left undone, and that was told at the time
                yield asker, True, "", when[1]
            elif when is None and e.emitted_at == last - 1 and not world_q.plea_closed(w, rid):
                yield asker, False, "", e.id


def _posts(w, seat: str, holder: str, last: int):
    """SEEING TO THE POSTS OF THEIRS TO GIVE: kept where they filled any last season; neglected where they filled none and one stood empty all of it that somebody could have had. Owed to their house, once a season."""
    emptied, filled = {}, set()
    for _, e in w.log.of_kinds(("tenure.opened", "tenure.closed", "tenure.revoked")):
        for c in e.changes:
            t = edge_named(w, c.subject)
            if t is not None and t.kind == "hold" and t.object in w.offices:
                emptied[t.object] = (e.emitted_at, e.id)
                if e.kind == "tenure.opened" and e.emitted_at == last and actor_of(w, e) == holder:
                    filled.add((t.object, e.id))
    held = {t.object for t in w.tenures if t.kind == "hold" and t.live}
    empty = [o for o in sorted(w.offices) if o not in held and emptied.get(o, (-1, None))[0] < last and may_fill(w, holder, seat, w.offices[o])
             and any(world_q.of_the_parish(w, p, w.offices[o]) for p in w.persons)]
    house = seat_faction(w, seat)
    if house is None or not (empty or filled):
        return
    yield house, bool(filled), "", min(i for _, i in filled) if filled else next((i for o in empty if (i := emptied.get(o, (None, None))[1])), None)


def _prisoners(w, seat: str, holder: str, last: int):
    """NOBODY HELD A WHOLE SEASON UNHEARD: whoever is in this post's custody by an arrest and not by a sentence. Owed to the prisoner."""
    sentenced = {t.subject for t in w.tenures if t.kind in (DETAIN_KIND, BAN_KIND) and (t.payload or t.degree)}
    for t in w.tenures:
        if t.kind == DETAIN_KIND and t.live and t.object == seat and t.since < last and t.subject not in sentenced and t.subject in w.persons:
            yield t.subject, False, "", w.last_emission_of("arrest.made", t.subject)


def _worship(w, seat: str, holder: str, last: int):
    """SPEAKING ON THE FAITH TO THE PEOPLE OF THEIR OWN TOWN, where a church stands: done where any sermon moved a crowd, done badly where none did, left undone by whoever held the post all season and gave none.
    Owed to the town."""
    crowds, town = set(world_q.flock(w, holder)), world_q.home_settlement(w, holder)
    if not crowds:
        return
    given = [e for _, e in w.log.of_kinds(SERMON_KINDS) if e.emitted_at == last and (a := causing_act(w, e)) is not None and a.actor == holder and (a.payload or {}).get("to") in crowds]
    if given:
        won = [e for e in given if e.kind == SERMON_KINDS[0]]
        yield town, True, "" if won else BADLY, (won or given)[0].id
    elif any(t.kind == "hold" and t.object == seat and t.live and t.since < last for t in w.persons[holder].tenures):
        yield town, False, "", None


def _commands(w, holder: str) -> list:
    """The armies in `holder`'s keeping, by id."""
    return [r.id for _, r in sorted(w.records.items()) if r.kind == "army" and (h := world_q.hold_force(w, r.id)) is not None and h.subject == holder]


def _drill(w, seat: str, holder: str, last: int):
    """A SEASON'S DRILL FOR THE MEN THEY COMMAND, where there is a unit it would do good (`world_q.armies_to_drill`: none once all are trained, or on the road, or at war). Owed to their house."""
    for rid in _commands(w, holder):
        done = next((e for _, e in w.log.of_kinds(("army.drilled",)) if e.emitted_at == last and actor_of(w, e) == holder and any(c.subject == rid for c in e.changes)), None)
        held = next(t for t in w.persons[holder].tenures if t.kind == "hold" and t.live and t.object == rid)
        if done is not None or held.since < last and rid in world_q.armies_to_drill(w, w.persons[holder]):
            yield w.records[rid].subject_matter["faction"], done is not None, "", None if done is None else done.id


def _pay(w, seat: str, holder: str, last: int):
    """THE HOUSE'S SOLDIERS PAID, as `loop/money.py` has just paid them for last season. Owed to each army's commander, whose men they are; an army nobody commands is owed to nobody."""
    house = seat_faction(w, seat)
    unpaid = {o.subject: e.id for _, e in w.log.of_kinds((world_q.ARMY_UNPAID,)) if e.emitted_at == w.tick for o in e.observed}
    for rid, rec in sorted(w.records.items()):
        if rec.kind == "army" and rec.subject_matter["faction"] == house and world_q.army_read(w, rec)[0]["units"] and (h := world_q.hold_force(w, rid)) is not None and h.subject not in (holder, None) and h.subject in w.persons:
            yield h.subject, rid not in unpaid, "", unpaid.get(rid) or w.last_emission_of("army.recruited", rid)


#: duty -> what reads it: each yields `(to whom, kept, how, the Event it rests on)`. `offices.yaml: posts` names these and no others.
DUTIES = {"pleas": _pleas, "posts": _posts, "prisoners": _prisoners, "worship": _worship, "drill": _drill, "pay": _pay}


def duty_news(w) -> list:
    """AN EVENT FOR EACH DUTY OF LAST SEASON DONE OR LEFT UNDONE, logged and returned to be witnessed. None as the first season opens: nothing was yet owed."""
    last, out = w.tick - 1, []
    if last < 0:
        return out
    told = set()      # somebody with two posts that owe a like duty owes it once, for the higher
    for seat, holder in sorted(_holders(w).items(), key=lambda x: (-seat_rank(x[0]), x[0])):
        for duty in owes(seat):
            for to, kept, how, cause in DUTIES[duty](w, seat, holder, last):
                if (holder, duty, to, cause) in told:
                    continue
                told.add((holder, duty, to, cause))
                kind = DUTY_KEPT if kept else DUTY_NEGLECTED
                out.append(Event(id=H(w.world_seed, w.tick, holder, f"{kind}:{seat}:{duty}:{to}:{cause}"), kind=kind, changes=[], causes=[cause or ROOT], emitted_at=w.tick,
                                 observed=(Observation(holder, f"{kind.replace('.', '_')}:{duty}", Duty(seat, duty, to, how)),)))
    for e in out:
        w.log.append(e)
    return out

