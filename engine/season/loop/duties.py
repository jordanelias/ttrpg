"""WHAT A POST OWED LAST SEASON, AND WHETHER IT WAS DONE (ED-IN-0645, ED-IN-0647): merit is duty done, by somebody in particular. `offices.yaml: posts` says which duties each post owes (`owes:`);
this reads them off what has already happened, stores nothing, and makes one Event for each that was done or left undone in the season just ended. The Event is told to whoever knew it was due
(`epistemic.told_of`) and to nobody else, and gives each of them one claim: of the holder, `duty_kept:<duty>` or `duty_neglected:<duty>`, with a `Duty` for its value.

A duty that only its holder knew of has no row here, and is never announced: it comes out, if it does, by whoever saw it.

MATTER asks it at the start of season `t`, of season `t - 1`, before anybody acts again."""
from __future__ import annotations

from typing import NamedTuple

from ..data.requires import Observation
from ..data.rosters import BAN_KIND, DETAIN_KIND, DUTY_KEPT, DUTY_NEGLECTED, is_warrant, owes, seat_rank
from ..epistemic import _seats_of
from ..queries import world_q
from ..queries.person_q import addressees_of
from ..state.attribution import actor_of, causing_act
from ..state.carriers import Event, subject_of
from ..state.gate import may_fill, seat_faction
from ..state.ids import H, ROOT
from ..state.world import register_snapshot_type
from .effects_information import FORCE_KEY

BADLY = "badly"


#: How an argument came out (`verb_table.yaml: argue`), the one that moved somebody first.
SERMON_KINDS = ("argument.won", "argument.held", "argument.lost")


@register_snapshot_type
class Duty(NamedTuple):
    """What a claim about a duty says: the post (a seat id), which duty, to whom it was owed (a person, a house's name, or a town) and `how`, `""` or `BADLY`: done, and to no effect, which is want of skill and no word broken."""
    post: str
    duty: str
    to: str
    how: str = ""


def _holders(w) -> dict:
    """`{seat: holder}`, of every seat somebody of name holds and whose post owes something."""
    return {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and owes(t.object) and t.subject in w.persons and not w.persons[t.subject].is_cohort}


def _all_season(w, holder: str, rung: str, last: int) -> bool:
    """Whether `holder` has held `rung` (a seat or an army) since before season `last` opened: nobody is blamed for what whoever was there before them left undone. What the game opens with was held from the start."""
    return any(t.kind == "hold" and t.object == rung and t.live and (t.since < last or w.first_event_naming(t.id) is None) for t in w.persons[holder].tenures)


def _first(w, name: str):
    """The id of the first Event that names `name`, or `None`."""
    e = w.first_event_naming(name)
    return None if e is None else e.id


def _pleas(w, seat: str, holder: str, last: int):
    """EACH PLEA PUT TO THE HOLDER ANSWERED BY THE END OF THE SEASON AFTER IT CAME, whatever the answer, sending it on to one above among them. Owed to whoever asked."""
    answered = {}
    for _, e in w.log.of_kinds((world_q.PLEA_GRANTED, world_q.TERMS_DECLINED, world_q.PETITION_FILED)):
        for o in (o for o in e.observed if o.predicate == world_q.PLEA_PREDICATE):
            answered.setdefault(o.subject, (e.emitted_at, e.id))
    for _, e in w.log.of_kinds((world_q.PETITION_FILED,)):
        asker = actor_of(w, e)
        for rid in sorted({c.subject for c in e.changes if c.subject in w.records}):
            rec = w.records[rid]
            if rec.kind != world_q.PETITION_RECORD_KIND or holder not in addressees_of(rec.subject_matter) or asker not in w.persons or asker == holder:
                continue
            when = answered.get(rid)
            if when is not None and when[0] == last and last - e.emitted_at <= 1:      # one answered later was left undone, and that was told at the time
                yield asker, True, "", when[1]
            elif when is None and e.emitted_at == last - 1 and not world_q.plea_closed(w, rid):
                yield asker, False, "", e.id


def _posts(w, seat: str, holder: str, last: int):
    """SEEING TO THE POSTS OF THEIRS TO GIVE: kept where they filled any last season; neglected where they filled none and one stood empty all of it that somebody could have had, themselves in the post all of it too. Owed to their house, once a season."""
    emptied, filled = {}, set()
    for _, e in w.log.of_kinds(("tenure.opened", "tenure.closed", "tenure.revoked")):
        for o in _seats_of(w, e):
            emptied[o] = (e.emitted_at, e.id)
            if e.kind == "tenure.opened" and e.emitted_at == last and actor_of(w, e) == holder:
                filled.add((o, e.id))
    held = {t.object for t in w.tenures if t.kind == "hold" and t.live}
    empty = [o for o in sorted(w.offices) if o not in held and emptied.get(o, (-1, None))[0] < last and may_fill(w, holder, seat, w.offices[o])
             and any(world_q.of_the_parish(w, p, w.offices[o]) for p in w.persons)]
    house = seat_faction(w, seat)
    if house is None or not (filled or empty and _all_season(w, holder, seat, last)):
        return
    yield house, bool(filled), "", min(i for _, i in filled) if filled else next((i for o in empty if (i := emptied.get(o, (None, None))[1])), None)


def _prisoners(w, seat: str, holder: str, last: int):
    """NOBODY HELD A WHOLE SEASON UNHEARD: whoever is in this post's custody by an arrest, and has had no judgment since, and was not taken on a judgment given in their absence. One taken in war waits on a ransom and not on a bench. Owed to the prisoner."""
    if not _all_season(w, holder, seat, last):
        return
    for t in w.tenures:
        if t.kind != DETAIN_KIND or not t.live or t.object != seat or t.since >= last or t.subject not in w.persons or (by := w.first_event_naming(t.id)) is None or by.kind != "arrest.made":
            continue
        judged = any(x.subject == t.subject and x.live and x.kind in (DETAIN_KIND, BAN_KIND) and (x.payload or x.degree) for x in w.tenures)
        heard = any(e.emitted_at >= t.since and (a := causing_act(w, e)) is not None and subject_of(a) == t.subject for _, e in w.log.of_kinds((world_q.DETERMINED_KIND,)))
        absent = any(is_warrant(r.kind, r.subject_matter) and r.subject_matter.get("terms") == t.subject and r.subject_matter.get(FORCE_KEY) for r in w.records.values())
        if not (judged or heard or absent):
            yield t.subject, False, "", by.id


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
    elif _all_season(w, holder, seat, last):
        yield town, False, "", None


def _commands(w, holder: str) -> list:
    """The armies in `holder`'s keeping, by id."""
    return [r.id for _, r in sorted(w.records.items()) if r.kind == "army" and (h := world_q.hold_force(w, r.id)) is not None and h.subject == holder]


def _drill(w, seat: str, holder: str, last: int):
    """A SEASON'S DRILL FOR THE MEN THEY COMMAND, where there is a unit it would do good (`world_q.armies_to_drill`: none once all are trained, or on the road, or at war). Owed to their house. The log keeps no record of which seasons gave cause to drill, so the cause is read as it stands now, and nobody is blamed for a
    season in which they marched or the army fought."""
    on_the_road = any(out[0] <= last <= up[0] for out, up in world_q.roads_marched(w, holder))
    for rid in _commands(w, holder):
        done = next((e for _, e in w.log.of_kinds(("army.drilled",)) if e.emitted_at == last and actor_of(w, e) == holder and any(c.subject == rid for c in e.changes)), None)
        fought = any((u.get("last_field") or (None,))[0] == last for u in w.records[rid].subject_matter["units"])
        if done is not None or not on_the_road and not fought and _all_season(w, holder, rid, last) and rid in world_q.armies_to_drill(w, w.persons[holder]):
            yield w.records[rid].subject_matter["faction"], done is not None, "", None if done is None else done.id


def _pay(w, seat: str, holder: str, last: int):
    """THE HOUSE'S SOLDIERS PAID, as `loop/money.py` has just paid them for last season. Owed to each army's commander, whose men they are; an army nobody commands is owed to nobody."""
    house = seat_faction(w, seat)
    unpaid = {o.subject: e.id for _, e in w.log.of_kinds((world_q.ARMY_UNPAID,)) if e.emitted_at == w.tick for o in e.observed}
    for rid, rec in sorted(w.records.items()):
        if rec.kind == "army" and rec.subject_matter["faction"] == house and (rid in unpaid or world_q.army_read(w, rec)[0]["units"]) and (h := world_q.hold_force(w, rid)) is not None and h.subject not in (holder, None) and h.subject in w.persons:
            yield h.subject, rid not in unpaid, "", unpaid.get(rid) or _first(w, rid)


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

