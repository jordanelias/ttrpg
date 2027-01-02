"""`season.queries.trouble_q` -- EVERY TROUBLE OF THE REALM, read off the record when asked (the Chronicle, `proposals/2027-01-01-chronicle.md` section 5; strife decks S1).

A trouble is a hunger, an empty seat, dues refused, a war: what stands between people or over a place, from the Event that opened it to the one that ended it. The kinds, the strife each belongs to and
the line past which each plays its card are `states.yaml: troubles`; the reader of each kind is a row of `TROUBLE_READERS`. `world_q.troubles` reads those the era asks about, and this file reads
them all: `every_trouble`, then which grew from which (`trouble_over`, `strife_of`), which are past their line, and which one person knows of (`troubles_known`).
"""
from __future__ import annotations

from types import SimpleNamespace
from typing import Callable, NamedTuple, Optional

from ..data.requires import SHORTFALL_PREDICATE, STOCK_PREDICATE
from ..data import goals as _goals
from ..data.rosters import AXIS_SIDES, DECLARED, DRAWN, FACTION_BY_PROP, GROWN_KINDS, HUNGER_ENDED, INVESTED, LOST, SEASONS_OF_YEAR, WON, church_faction
from ..data.states import TROUBLE_KINDS
from ..data.tensions import CARD_KINDS, card_of
from ..data.verbs import DOCKETING_KINDS, DOCKET_PETITION, SCHEDULED_KIND, VERB_TABLE
from ..gaps import Unspecified
from ..state.attribution import anchor_of, causing_act
from ..state.carriers import Person, subject_of
from ..state.containment import ancestry
from ..state.gate import PERSON_DIED, TENURE_CLOSED, claim_titles, held_by_name, seat_faction, under_regency
from ..state.ids import H
from ..state.world import World, register_snapshot_type
from .person_q import COMPLIANCE_GIVEN, COMPLIANCE_WITHHELD, DETERMINED_KIND, PLEA_GRANTED, REFUSING_ANSWERS, RELEASE_KIND, TERMS_DECLINED, addressees_of, doubted, is_dearth_claim, content_kind, content_said, grievance_against
from .world_q import (
    CUT_OCCUPIER, CUT_OFF, CUT_SIEGE, DOCKET_VENUE, ERA_CONDITION_READERS, ERA_HUNGER, HUNGER_KIND, JUDGE_ASK, LEVY_TAKEN, PASSED_PLEA, PETITION_FILED,
    PETITION_RECORD_KIND, PLEA_PREDICATE, REFUSED_PLEA, ROSE_PREDICATE, SEAT_OPENING_KINDS, SEIZED_KIND, TOWN_REFUSED, Trouble, _SUCCESSION_REFUSED_KIND, _StrifeReading,
    _WAR_KINDS, _deaths, _docketing_ref, _first_ask, _governor_at, _lapse_pairs, _matters_of, _petition_terms, _petition_town, _recorded_cause, _rising_end, _risings,
    _rose, _ruled, _ties, _towns_of, _trouble_rows, age_of, away, besiegers, court_of, cut_off_by, docketed, enclosing_province, event_place, faction_of, governing_hold,
    harvest_tick, head, hold_force, holder_faction_of, home_settlement, is_offer, issuer_of, issuing_seat, petition_ignored_by, places_wanting, plea_closed, restraint_openers,
    settlement_at, short_of_a_years_food, troubles
)


#: A STRIFE'S CARD, as `loop/strife_cards.py` tells it: one Event of this kind at the trouble's place, showing `(place, "strife:<kind>:<its sides, joined by +>", StrifeTold)`.
STRIFE_TOLD, STRIFE_CONFIDED, STRIFE_STEM = "strife.told", "strife.confided", "strife"
STANDS, OVER, MOMENT = "stands", "over", "moment"


@register_snapshot_type
class StrifeTold(NamedTuple):
    """What a card says of the trouble its predicate names: whether it `stands`, is `over`, or was a `moment`; the season it opened; who holds the place, where they are no side of it; the last season to act in;
    and the season and day it was told, by which one card is later than another however late it is heard, and by whatever mouth."""
    state: str
    since: int
    lord: Optional[str]
    by: Optional[int]
    at: tuple


def card_subject(t) -> Optional[str]:
    """Who or what `t`'s card is told of: its place, or, for one told in private, the person it befell, the first of its sides."""
    return t.sides[0] if TROUBLE_KINDS[t.kind].private else t.place


def card_sides(t) -> tuple:
    """Whom `t`'s card names: its sides, or, told in private, nobody beside the person it is of, whatever posts they gain or lose meanwhile."""
    return () if TROUBLE_KINDS[t.kind].private else t.sides


def card_predicate(t) -> str:
    return f"{STRIFE_STEM}:{t.kind}:{'+'.join(card_sides(t))}"


def card_named(predicate) -> Optional[tuple]:
    """`(kind, sides)` a card's predicate names, or `None` for any other."""
    stem, _, rest = str(predicate).partition(":")
    kind, _, sides = rest.partition(":")
    return (kind, tuple(x for x in sides.split("+") if x)) if stem == STRIFE_STEM and kind in TROUBLE_KINDS else None


# --- Strife decks S1: every kind of trouble (`states.yaml: troubles`), of which `world_q.troubles` reads the era's own ---------------------------------
# Play reads what follows once a stretch, to tell the strife cards (`loop/strife_cards.py`). A reader takes the World, one reading's memo, the season `now` it is
# asked as of (`w.tick` inside a season; the season just closed, after one) and its row's `line`, and gives its `Trouble`s: those standing, and those of the log that have ended. A moment opens
# and closes with its one Event. None is major. A STATED LIMIT for all: the store is today's, so what a dead person held or swore is read only where an Event names it.
_FIELD_WON, _FIELD_LOST = (VERB_TABLE["march"].emits_at(b)[0] for b in (WON, LOST))
_MARCH_KIND = VERB_TABLE["march"].emits_at(DECLARED)[0]
_FIGHTING_KINDS = (_FIELD_WON, _FIELD_LOST, _MARCH_KIND, *(VERB_TABLE["march"].emits_at(b)[0] for b in (DRAWN, INVESTED)))
_LEVY_RESISTED = VERB_TABLE["requisition"].draw_kinds
_DISMISSED = VERB_TABLE["revoke"].emits[1]
_ORDER_KINDS = VERB_TABLE["issue"].emits      # heeded or not, the order was given
_BURNED_KIND = VERB_TABLE["destroy_record"].emits[0]
_CHAIR_EMPTIED = (TENURE_CLOSED, _DISMISSED, PERSON_DIED)


def _t(kind: str, place: Optional[str], sides, e, until=None, over: Optional[int] = None) -> Trouble:
    """The `Trouble` the Event `e` opened, standing, or closed by the Event `until`, in its season or in `over` where time alone ended it after."""
    return Trouble(kind, place, tuple(x for x in sides if x is not None), e.id, e.emitted_at, until and until.id, None if until is None else until.emitted_at if over is None else over, False)


def _seat_side(w: World, a) -> Optional[str]:
    """The faction an act was done for: its seat's, or, through no seat, its doer's own today."""
    return seat_faction(w, a.via) or faction_of(w, a.actor)


def _many(kind: str, place: Optional[str], sides, hits: list, line: dict, now: int) -> list:
    """The spells in which `hits` (Events, in log order) came `many` times `within` so many seasons: each opened by the hit that made the number, over once those seasons hold fewer."""
    n, within, out, last = line["many"], line["within"], [], None
    for i in range(n - 1, len(hits)):
        first, e = hits[i + 1 - n], hits[i]
        if first.emitted_at <= e.emitted_at - within:
            continue
        if not out or e.emitted_at >= last:
            out.append(_t(kind, place, sides, e))
        last = first.emitted_at + within
        out[-1] = out[-1]._replace(closed=e.id, closed_season=last) if now >= last else out[-1]._replace(closed=None, closed_season=None)
    return out


def _lean_harvest(w, rd, now, line):
    if harvest_tick(w, now) != now:
        return
    short = {enclosing_province(w, r): r for r in sorted(short_of_a_years_food(w))}
    for land, town in short.items():
        e = w.log.by_id(w.last_emission_of("stores.changed", town) or "")
        if e is not None:
            yield _t("lean_harvest", land, (), e, e)._replace(opened_season=now, closed_season=now)


def _kept_from_food(w, rd, now, line):
    """A hunger war causes, and whose doing it is: each faction whose siege or army `cut_off_by` names. A field fought is nobody's, and enemy land between keeps nothing by an act."""
    for t in troubles(w):
        if t.kind == ERA_HUNGER and t.closed is None and _recorded_cause(w, t.place) == CUT_OFF and (cuts := cut_off_by(w, t.place)):
            yield t._replace(kind="kept_from_food", sides=tuple(sorted({c.who for c in cuts if c.how in (CUT_SIEGE, CUT_OCCUPIER) and c.who})))


def _fevers(kind: str, carried: bool) -> Callable:
    """A sickness card that fell on a town; `carried`, by a guest out of a sick one."""
    def read(w, rd, now, line):
        for _i, e in w.log.of_kinds(CARD_KINDS):
            for o in e.observed:
                card = card_of(o.predicate)
                if card is not None and card.family == "sickness" and (card.condition == "guest_from_a_sick_place") is carried:
                    yield _t(kind, settlement_at(w, o.subject), (), e, e)
    return read


def _body_after(w: World, e, who: str) -> tuple:
    """`(body, ceiling)` of `who` once `e` had written it, `None` for what the record does not say: off the write's own receipt, else what the Event showed of it. STATED LIMIT: an illness
    writes no figure, so only the floor it took them under is known (the crossing it caused), and one that crossed none reads as no change."""
    for c in e.changes:
        if c.subject == who and c.field == "body" and c.delta is not None and isinstance(c.delta[1][1], int):
            top = c.delta[1][2] if len(c.delta[1]) > 2 else None
            return c.delta[1][1], top if isinstance(top, int) else None
    shown = next((o.value for o in e.observed if o.subject == who and o.predicate == "body"), None)
    if shown is not None:
        return shown, None
    floors = w.fixtures.get("band_floors")["body"]
    under = [floor for verb, floor in floors.items() if w.log.by_id(H(w.world_seed, e.emitted_at, who, f"crossing:{verb}")) is not None]
    return (min(under) - 1 if under else None), None


def _failing_holder(w, rd, now, line):
    """One for each spell a holder's body stood below the line's part of its ceiling, for as long as they had a post: opened by the Event that took it there (or by the post's, where it came after), closed by
    the one that brought it back, by their death, or by the last of their posts going. The place is the first post's. STATED LIMIT: the dead keep their last posts without their dates, so those count as
    held throughout, and the spells of one who died with none are gone with them."""
    (part, of), posts = line["below"], {}
    for h in w.tenures:
        if h.kind == "hold" and h.object in w.offices:
            posts.setdefault(h.subject, []).append((h.since, h.until, h.object, h.id))
    for who, left in w.estates.items():
        if (seats := [(0, None, o, None) for o in left["objects"] if o in w.offices]):
            posts[who] = seats
    for who, held in posts.items():
        low, ceiling, spells = None, w.fixtures.get("condition_scale"), []
        for _i, e in w.log.naming({who}):
            if e.kind != PERSON_DIED:
                if not any(c.subject == who and c.field == "body" for c in e.changes):
                    continue
                body, top = _body_after(w, e, who)
                ceiling = top or ceiling
                if body is None or body * of < ceiling * part:
                    low = low or (e if body is not None else None)
                    continue
            if low is not None:
                spells.append((low, e))
                low = None
        spells += [(low, None)] if low is not None else []
        terms: list = []                              # the stretches with a post: [since, until, the posts, the tie that ended the last of them]
        for since, until, seat, tie in sorted(held, key=lambda x: (x[0], x[2])):
            if terms and (terms[-1][1] is None or since <= terms[-1][1]):
                terms[-1][2].append((since, seat, tie))
                if terms[-1][1] is not None and (until is None or until > terms[-1][1]):
                    terms[-1][1], terms[-1][3] = until, tie
            else:
                terms.append([since, until, [(since, seat, tie)], tie])
        for fell, mended in spells:
            for since, until, seats, last in terms:
                if until is not None and until < fell.emitted_at or mended is not None and since > mended.emitted_at:
                    continue
                opened, closed = fell, mended
                if since > fell.emitted_at:
                    opened = next((e for _i, e in w.log.naming({seats[0][2]}) if e.kind in SEAT_OPENING_KINDS), fell)
                if until is not None and (mended is None or until < mended.emitted_at):
                    closed = next((e for _i, e in w.log.naming({last}) if e.emitted_at == until and e.kind in _CHAIR_EMPTIED), mended)
                named = [seat for at, seat, _tie in seats if at <= opened.emitted_at] or [seats[0][1]]
                yield _t("failing_holder", w.offices[named[0]].rung, (who, *named), opened, closed)


def _empty_chair(w, rd, now, line):
    """A seat that had a holder and has none, from the Event that emptied it to the one that filled it. A conferral over a sitting holder empties nothing: its closing is of the act that opened."""
    empty: dict = {}
    filled: dict = {}
    for _i, e in w.log.of_kinds((*_CHAIR_EMPTIED, *SEAT_OPENING_KINDS)):
        for c in e.changes:
            h = rd.tenures.get(c.subject)
            seat = h.object if h is not None and h.kind == "hold" else c.subject
            if seat not in w.offices:
                continue
            if e.kind in SEAT_OPENING_KINDS:
                if h is not None and h.since == e.emitted_at:           # a claim lays down the title it was made by, too: that hold is the older
                    filled[seat] = e.causes[:1]
                    if seat in empty:
                        yield _t("empty_chair", w.offices[seat].rung, (seat,), empty.pop(seat), e)
            elif filled.get(seat) != e.causes[:1]:
                empty[seat] = e
    for seat, e in empty.items():
        if not held_by_name(w, seat):
            yield _t("empty_chair", w.offices[seat].rung, (seat,), e)


def _disputed_chair(w, rd, now, line):
    """A claim by one with a title to it, refused because the chair was taken; or a chair another came to hold while whoever was put out of it lives. `contested` reads the realm's own chair."""
    for _i, e in w.log.of_kinds((_SUCCESSION_REFUSED_KIND,)):
        a = causing_act(w, e)
        seat = subject_of(a) if a is not None else None
        held = hold_force(w, seat) if seat in w.offices else None
        if held is not None and held.since <= e.emitted_at and held.subject != a.actor and {t.object for t in w.seat_holds(a.actor)} & set(claim_titles(w, seat)):
            yield _t("disputed_chair", w.offices[seat].rung, (seat, held.subject, a.actor), e, e)
    for _i, e in w.log.of_kinds((_DISMISSED,)):
        for out in (rd.tenures.get(c.subject) for c in e.changes):
            if out is None or out.kind != "hold" or out.object not in w.offices or out.subject not in w.persons:
                continue
            after = [h for h in rd.tenures.values() if h.kind == "hold" and h.object == out.object and h.subject != out.subject and h.since >= e.emitted_at]
            seated = w.first_event_naming(min(after, key=lambda h: h.since).id) if after else None
            if seated is not None:
                yield _t("disputed_chair", w.offices[out.object].rung, (out.object, out.subject, min(after, key=lambda h: h.since).subject), seated, seated)


def _child_in_chair(w, rd, now, line):
    for h in w.tenures:
        if h.kind == "hold" and h.live and h.object in w.offices and age_of(w, h.subject) < w.fixtures.get("majority_years") * len(SEASONS_OF_YEAR) and not under_regency(w, h.subject):
            e = w.first_event_naming(h.id)
            if e is not None:                              # one who sat when the world was made is ground, not news
                yield _t("child_in_chair", w.offices[h.object].rung, (h.object, h.subject), e)


def _levies(w: World, *kinds) -> dict:
    """`{town: [(Event, whose levy)]}` of the levies of `kinds` on a town's own store, in log order."""
    out: dict = {}
    for _i, e in w.log.of_kinds(kinds):
        a = causing_act(w, e)
        town = settlement_at(w, subject_of(a)) if a is not None and subject_of(a) in w.rungs else None
        if town is not None:
            out.setdefault(town, []).append((e, _seat_side(w, a)))
    return out


def _uneven_levy(w, rd, now, line):
    """Taken from so often, while another town of the same holder was spared."""
    taken = _levies(w, *LEVY_TAKEN)
    lord = {r: h.subject for r, g in w.rungs.items() if g.kind == HUNGER_KIND and (h := governing_hold(w, r)) is not None}
    for town, hits in taken.items():
        for t in _many("uneven_levy", town, (hits[-1][1],), [e for e, _ in hits], line, now):
            seasons = range(t.opened_season - line["within"] + 1, t.opened_season + 1)
            if any(r != town and lord[r] == lord.get(town) and not any(e.emitted_at in seasons for e, _ in taken.get(r, ())) for r in lord):
                yield t


def _dues_refused(w, rd, now, line):
    """A levy the town resisted, from the first since it was last taken from to the next taking; or its own refusal, while it is risen."""
    taken, at = _levies(w, *LEVY_TAKEN), w.log.positions
    for town, hits in _levies(w, *_LEVY_RESISTED).items():
        since = None
        for e, whose in sorted((*((e, x) for e, x in hits), *((e, None) for e, _ in taken.get(town, ()))), key=lambda h: at[h[0].id]):
            if e.kind in LEVY_TAKEN and since is not None:
                yield _t("dues_refused", town, (since[1],), since[0], e)
                since = None
            elif e.kind not in LEVY_TAKEN and since is None:
                since = (e, whose)
        if since is not None:
            yield _t("dues_refused", town, (since[1],), since[0])
    for town in {o.subject for _i, e in w.log.of_kinds((TOWN_REFUSED,)) for o in e.observed if o.predicate == ROSE_PREDICATE}:
        for rose, ended, over in _rising_spells(w, town):
            if (refused := next((e for e in rose if e.kind == TOWN_REFUSED), None)) is not None:
                yield _t("dues_refused", town, (), refused, ended, over)


def _plea_end(w: World, rid: str, rec, deaf: str):
    """THE FIRST EVENT SINCE THE PETITION `rid` WAS MADE THAT ENDED IT (`plea_closed` and `_ruled`, each by its Event): refused, passed on, its own ask granted, heard or judged, its town fed again, or the
    death of whoever it was asked of or about. `None` where the record shows none."""
    first, town, made = _first_ask(rec), _petition_town(w, rec), w.log.positions[w.first_event_naming(rid).id]
    about = {deaf, _petition_terms(rec.subject_matter)}

    def ends(e) -> bool:
        if e.kind in (PLEA_GRANTED, TERMS_DECLINED, PETITION_FILED):
            return any(o.subject == rid and o.predicate == PLEA_PREDICATE and (first is None or o.value in (first, REFUSED_PLEA, PASSED_PLEA)) for o in e.observed)
        if e.kind in DOCKETING_KINDS:
            return first == JUDGE_ASK and _docketing_ref(w, e) == rid
        if e.kind == HUNGER_ENDED:
            return town is not None and e.observed[0].subject == town and bool((rec.subject_matter or {}).get("cause"))
        return any(c.subject == rid for c in e.changes) if e.kind in _CASE_ENDED else any(c.subject in about for c in e.changes)
    kinds = (PLEA_GRANTED, TERMS_DECLINED, PETITION_FILED, HUNGER_ENDED, PERSON_DIED, *DOCKETING_KINDS, *_CASE_ENDED)
    return next((e for i, e in w.log.of_kinds(kinds) if i > made and ends(e)), None)


def _burned(w: World) -> list:
    """`[(a petition since destroyed, as far as the act that filed it says, the Event that destroyed it)]`: whom it was sent to and what it was about. What it asked for is gone with it."""
    out = []
    for _i, e in w.log.of_kinds((_BURNED_KIND,)):
        for rid in {c.subject for c in e.changes} - set(w.records):
            made = w.first_event_naming(rid)
            a = causing_act(w, made) if made is not None else None
            if a is not None and a.verb == "petition":
                out.append((SimpleNamespace(id=rid, subject_matter={"terms": a.payload.get("subject"), "to": [a.payload.get("to")]}), e))
    return out


def _pleas(rd: _StrifeReading, _key) -> list:
    """`[(petition, the Event that made it, asker, whom it was asked of, its town, the Event that ended it or `None` while it is unanswered)]`, in log order. One its lord
    has forgotten was never answered, and stands. One whose paper was destroyed ends with it, where it was not answered before: read by the lord who destroyed it, or a season old. STATED LIMIT: one taken for forged, or whose end the
    record does not show, is left out; and what a destroyed one asked is not known, so it is no plea of those held lower."""
    w, out = rd.w, []
    for rid, rec in w.records.items():
        if rec.kind != PETITION_RECORD_KIND or (made := w.first_event_naming(rid)) is None or (asker := w.persons.get(issuer_of(w, rid))) is None:
            continue
        deaf, ended = petition_ignored_by(w, rid), None
        if deaf is None and (deaf := next(iter(addressees_of(rec.subject_matter)), None)) is not None:
            ended = _plea_end(w, rid, rec, deaf)
            if ended is None and (not rec.matured or plea_closed(w, rid) or _ruled(w, rid) or deaf not in w.persons or rid in doubted(w.persons[deaf].ledger)):
                continue
        if deaf is None:
            continue
        out.append((rec, made, asker, deaf, _petition_town(w, rec) or home_settlement(w, asker.id), ended))
    for rec, gone in _burned(w):
        made, lord = w.first_event_naming(rec.id), rec.subject_matter["to"][0]
        if (asker := w.persons.get(issuer_of(w, rec.id))) is not None and (made.emitted_at < gone.emitted_at or getattr(causing_act(w, gone), "actor", None) == lord):
            ended = min((e for e in (_plea_end(w, rec.id, rec, lord), gone) if e is not None), key=lambda e: w.log.positions[e.id])
            out.append((rec, made, asker, lord, _petition_town(w, rec) or home_settlement(w, asker.id), ended))
    return sorted(out, key=lambda x: w.log.positions[x[1].id])


def _plea_kind(w: World, rec, asker: Person) -> str:
    """Which kind an unanswered plea is, each of one: ground the Church asks for; any other."""
    return "church_asks" if faction_of(w, asker.id) == church_faction() and _petition_town(w, rec) is not None and any(True for _ in w.seat_holds(asker.id)) else "plea_unanswered"


def _tries(rd: _StrifeReading, _key) -> dict:
    """`{petition: [the Events of each act done to answer it, whatever came of it]}`, in log order; a no is no try."""
    out: dict = {}
    for e in rd.w.log:
        a = causing_act(rd.w, e)
        rid = a.payload.get("plea") if a is not None and isinstance(a.payload, dict) and a.verb not in REFUSING_ANSWERS else None
        if rid is not None:
            out.setdefault(rid, []).append(e)
    return out


def _lower_plea(w, rd, now, line):
    """A town's crowd held lower by descent left waiting by a lord who is not of it and who granted others the very thing they ask: one a town and lord for each time. It stands beside the plea itself (`plea_unanswered`), from when
    both are so until the plea ends or the lord tries to answer it, barred or not. That a crowd of theirs asks for bread is no such thing by itself."""
    at, pleas, tries = w.log.positions, rd.once("pleas", None, _pleas), rd.once("tries", None, _tries)
    lower = {asker.id for _r, _m, asker, *_ in pleas if asker.heritage == line["asker"]}
    for (deaf, town) in dict.fromkeys((x[3], x[4]) for x in pleas if x[2].is_cohort and x[2].id in lower and getattr(w.persons.get(x[3]), "heritage", None) != line["asker"]):
        spells = []
        for rec, made, asker, lord, home, ended in pleas:
            if (lord, home) != (deaf, town) or asker.id not in lower or (ask := _first_ask(rec)) is None:
                continue
            granted = min((e for r, _m, other, x, *_ in pleas if x == deaf and other.id not in lower for e in tries.get(r.id, ()) if e.kind == PLEA_GRANTED and any(o.subject == r.id and o.value == ask for o in e.observed)),
                          key=lambda e: at[e.id], default=None)
            over = min((e for e in (ended, *tries.get(rec.id, ())) if e is not None), key=lambda e: at[e.id], default=None)
            opened = None if granted is None else max(made, granted, key=lambda e: at[e.id])
            if opened is not None and (over is None or at[over.id] > at[opened.id]):
                spells.append((opened, over))
        run = None
        for opened, over in sorted(spells, key=lambda x: at[x[0].id]):
            if run is not None and (run[1] is None or at[run[1].id] > at[opened.id]):
                run = run[0], None if run[1] is None or over is None else max(run[1], over, key=lambda e: at[e.id])
            else:
                if run is not None:
                    yield _t("lower_plea", town, (deaf,), *run)
                run = opened, over
        if run is not None:
            yield _t("lower_plea", town, (deaf,), *run)


def _plea_of(kind: str) -> Callable:
    def read(w, rd, now, line):
        """One a town (or, for a person of name, a matter) and holder for each time any plea of it waited, from the first unanswered to the last answered; of persons of name, only from the second who asks one holder the same."""
        at, spells = w.log.positions, {}
        for rec, made, asker, deaf, town, ended in rd.once("pleas", None, _pleas):
            if _plea_kind(w, rec, asker) != kind:
                continue
            key = (deaf, town) if asker.is_cohort or kind == "church_asks" else (deaf, _petition_terms(rec.subject_matter), "named")
            runs = spells.setdefault(key, [])
            if runs and (runs[-1][2] is None or at[runs[-1][2].id] > at[made.id]):
                run = runs[-1]
                run[2] = None if run[2] is None or ended is None else max(run[2], ended, key=lambda e: at[e.id])
            else:
                runs.append(run := [None, town, ended, set()])
            run[3].add(asker.id)
            if run[0] is None and (len(key) == 2 or len(run[3]) > 1):
                run[:2] = made, town
        for (deaf, *_), runs in spells.items():
            for made, town, ended, _askers in runs:
                if made is not None:
                    yield _t(kind, town, (deaf,), made, ended)
    return read


_CASE_ENDED = (DETERMINED_KIND, "matter.dismissed")


def _court_opened_at(w: World, e) -> Optional[str]:
    """The court a docketing Event put its matter before: its opener's seat's (`DOCKET_VENUE`)."""
    a = causing_act(w, e)
    return w.offices[a.via].rung if a is not None and a.via in w.offices else None


def _case_waiting(w, rd, now, line):
    """One for each matter put before a court with no day set: from the Event that docketed it to the one that gave it a day, or decided it, dismissed it or let it lapse with none, whichever came first. One
    given its day at once never waited, and one no court could hear (`unheard`) was put before none."""
    at, ends, days = w.log.positions, {}, {}
    for lapse, put in _lapse_pairs(w):
        ends.setdefault(put and put.id, []).append(lapse)
    for _i, e in w.log.of_kinds(_CASE_ENDED):
        if (a := causing_act(w, e)) is not None:
            ends.setdefault(subject_of(a), []).append(e)
    for _i, e in w.log.of_kinds((SCHEDULED_KIND,)):                  # a called court draws its list into its days: each matter on it has its day from then
        for c in e.changes:
            date = w.dates.get(c.subject) or {}
            formed = next((x for i, x in w.log.of_kinds(("docket.formed",)) if i > at[e.id] and anchor_of(w, x) == date.get("venue")), None) if date.get("list") else None
            for matter in date["list"] if formed is not None else ():
                days.setdefault(matter, []).append(formed)
    for _i, e in w.log.of_kinds(DOCKETING_KINDS):
        ref, court = _docketing_ref(w, e), _court_opened_at(w, e)
        said, files = _matters_of(w, ref)
        matter, mine = next(iter(said - files), ref), {ref, *(c.subject for c in e.changes)}
        if any((getattr(w.records.get(x), "subject_matter", None) or {}).get("unheard") for x in mine):
            continue
        item = next((d for d in w.docket if (d.get("case") or d.get(DOCKET_PETITION)) in mine), {})
        dated = [x for x in days.get(matter, ()) if at[x.id] > at[e.id]]                 # a matter is before one court at a time
        if item.get("date") is not None and not dated:
            continue
        over = [*dated, *(x for key in (e.id, matter) for x in ends.get(key, ()) if at[x.id] > at[e.id])]
        ended = min(over, key=lambda x: at[x.id], default=None)
        if ended is not None or item.get("matter") is not None and item.get("date") is None:
            yield _t("case_waiting", court or item.get(DOCKET_VENUE) or court_of(w, matter), (matter,), e, ended)


def _seat_unobeyed(w, rd, now, line):
    """More of a seat's orders refused than obeyed over the seasons of `within`, and `least` refused."""
    answers: dict = {}
    for _i, e in w.log.of_kinds((COMPLIANCE_GIVEN, COMPLIANCE_WITHHELD)):
        a = causing_act(w, e)
        seat = rd.once("seat", subject_of(a), lambda rd, rid: None if is_offer(rd.w, rid) else issuing_seat(rd.w, rid)) if a is not None and subject_of(a) in w.records else None
        if seat is not None:
            answers.setdefault(seat, []).append(e)

    for seat, seen in answers.items():
        since = None
        for season in range(seen[0].emitted_at, now + 1):              # read as each season closes
            recent = [e for e in seen if season - line["within"] < e.emitted_at <= season]
            no = [e for e in recent if e.kind == COMPLIANCE_WITHHELD]
            holds = len(no) >= line["least"] and 2 * len(no) > len(recent)
            if holds and since is None:
                since = no[-1]
            elif not holds and since is not None:
                yield _t("seat_unobeyed", w.offices[seat].rung, (seat,), since)._replace(closed=(recent or seen)[-1].id, closed_season=season)
                since = None
        if since is not None:
            yield _t("seat_unobeyed", w.offices[seat].rung, (seat,), since)


def _oath_given_back(w, rd, now, line):
    """Service sworn to a seat laid down by one who holds land."""
    for _i, e in w.log.of_kinds((TENURE_CLOSED, RELEASE_KIND)):
        a = causing_act(w, e)
        if a is None or a.verb != "release":
            continue
        for x in (rd.tenures.get(c.subject) for c in e.changes):
            if x is not None and x.kind == "oblige" and x.subject == a.actor and x.object in w.offices:
                land = next((h.object for h in rd.tenures.values() if h.kind == "hold" and h.subject == a.actor and h.live and h.object in w.rungs and w.rungs[h.object].kind in (HUNGER_KIND, "territory")), None)
                if land is not None:
                    yield _t("oath_given_back", land, (a.actor, x.object), e, e)


def _blood(w, rd, now, line):
    """A person killed by one of another faction than their living kin's, until the killer is dead or has been before a court."""
    for who, (at, e) in _deaths(w).items():
        a = causing_act(w, e)
        kin = next((p for p in w.persons.values() if a is not None and p.id != a.actor and any(x.kind == "kin" and x.object == who for x in p.tenures)), None)
        if kin is not None and a.actor in w.persons and faction_of(w, kin.id) != faction_of(w, a.actor) and not docketed(w, a.actor):
            ruled = next((x for i, x in w.log.of_kinds((DETERMINED_KIND,)) if i > at and (y := causing_act(w, x)) is not None and subject_of(y) == a.actor), None)
            yield _t("blood", event_place(w, e), (a.actor, kin.id), e, ruled)


def _takings(kind: str) -> Callable:
    """A town or land taken by force: by the Church's seats (a moment), or by any other's, until it changes hands again."""
    def read(w, rd, now, line):
        for i, e in w.log.of_kinds((SEIZED_KIND,)):
            a = causing_act(w, e)
            taker, rung = (_seat_side(w, a), subject_of(a)) if a is not None else (None, None)
            lost = _governor_at(rd, rung, i - 1) if rung is not None else None
            if taker is None or lost == taker or (taker == church_faction()) is not (kind == "church_took"):
                continue
            after = next((w.log[j] for j, _ in rd.hold_moves.get(rung, ()) if j > i), None)
            if kind == "church_took":
                yield _t(kind, rung, (lost, taker), e, e)
            elif after is not None or (rung in w.rungs and holder_faction_of(w, rung) == taker):
                yield _t(kind, rung, (lost, taker), e, after)
    return read


def _fights(rd: _StrifeReading, _key) -> list:
    """`[(Event, who marched, who held what was marched on)]` of every field, siege and march, in log order."""
    out = []
    for i, e in rd.w.log.of_kinds(_FIGHTING_KINDS):
        a = causing_act(rd.w, e)
        if a is not None and a.verb == "march":
            out.append((e, _seat_side(rd.w, a), _governor_at(rd, subject_of(a), i - 1)))
    return out


def _fields_lost(w, rd, now, line):
    lost: dict = {}
    for e, marched, held in rd.once("fights", None, _fights):
        if e.kind in (_FIELD_WON, _FIELD_LOST) and None not in (marched, held) and marched != held:
            lost.setdefault((held, marched) if e.kind == _FIELD_WON else (marched, held), []).append(e)
    for (loser, winner), hits in lost.items():
        yield from _many("fields_lost", None, (loser, winner), hits, line, now)


def _war_gone_quiet(w, rd, now, line):
    """A war that stands and in which a field was fought or a siege pressed, from the last of its fighting or marching."""
    sieges = [{seat_faction(w, b.under_way.act.via), holder_faction_of(w, subject_of(b.under_way.act))} for b in besiegers(w)]
    for t in troubles(w):
        if t.kind in _WAR_KINDS and t.closed is None and set(t.sides) not in sieges:            # a siege that stands is not quiet
            theirs = [e for e, a, b in rd.once("fights", None, _fights) if {a, b} == set(t.sides) and e.emitted_at >= t.opened_season]
            if any(e.kind != _MARCH_KIND for e in theirs):
                yield _t("war_gone_quiet", None, t.sides, theirs[-1])


def _still_held(w, rd, now, line):
    """A war over but for the captives still held (`_trouble_over`)."""
    ended = {t.opened: t.closed for t in _trouble_rows(w, _WAR_KINDS) if t.closed is not None}
    for t in troubles(w):
        if t.kind in _WAR_KINDS and t.closed is None and t.opened in ended:
            yield _t("still_held", None, t.sides, w.log.by_id(ended[t.opened]))


def _rising_spells(w: World, town: str) -> list:
    """`[(the Events by which the town rose, the first the opening, the Event that ended it or `None`, the season it was over)]`: a town that rises again before its rising is over is in the one rising."""
    spells: list = []
    for at, e in _risings(w, town):
        if spells and (_rising_end(w, town, *spells[-1][-1]) or (None, e.emitted_at))[1] >= e.emitted_at:
            spells[-1].append((at, e))
        else:
            spells.append([(at, e)])
    return [([e for _at, e in rose], *(_rising_end(w, town, *rose[-1]) or (None, None))) for rose in spells]


def _risen_town(w, rd, now, line):
    for town in {place for _i, e, place in _rose(w)}:
        for rose, ended, over in _rising_spells(w, town):
            yield _t("risen", town, (_governor_at(rd, town, w.log.positions[rose[0].id]),), rose[0], ended, over)


def _fed_short_abroad(w, rd, now, line):
    """A store that feeds an army abroad ran short of bread, this season and each before it back to the first. STATED LIMIT: MATTER writes one shortage a store, so one that already failed its towns reads as failing the army too."""
    for store in sorted({s for _units, s in away(w).values()}):
        short = {e.emitted_at: e for _i, e in w.log.of_kinds(("stores.changed",)) if any(o.subject == store and is_dearth_claim(o) for o in e.observed)}
        since = now
        while since in short:
            since -= 1
        if since < now:
            yield _t("fed_short_abroad", store, (holder_faction_of(w, store),), short[since + 1])


def _sentenced(w, rd, now, line):
    """So many of one town's people banned or held by one court's judgment."""
    by: dict = {}
    for x, e in sorted(restraint_openers(w).values(), key=lambda r: w.log.positions[r[1].id]):
        a = causing_act(w, e)
        if a is not None and a.verb == "determine":
            by.setdefault((home_settlement(w, x.subject), a.via), []).append(e)
    for (town, court), hits in by.items():
        yield from _many("sentenced", town, (court,), hits, line, now)


def _contended(kind: str) -> Callable:
    def read(w, rd, now, line):
        """The realm at odds over `line["axis"]` (`rosters.yaml: political_axes`): powers on both sides of it gave orders, heeded or not, for their own side `within` so many seasons, from the order that made it both until one side has given none for
        so long. An order for a side its giver's house does not take says nothing of the quarrel and is left out. Its sides: who gave the order that opened it, and whoever last ordered the other way."""
        last, out, until = {}, [], None
        for _i, e in w.log.of_kinds(_ORDER_KINDS):
            a = causing_act(w, e)
            goal = _goals.goal(subject_of(a), w.fixtures) if a is not None else None
            if goal is None or goal.axis is None or goal.axis[0] != line["axis"]:
                continue
            side, power = goal.axis[1], seat_faction(w, a.via)
            if side not in AXIS_SIDES.get(FACTION_BY_PROP.get(power), {}).get(line["axis"], {}):
                continue
            last[side] = e, power
            other = max((x for s, x in last.items() if s != side), key=lambda x: w.log.positions[x[0].id], default=None)
            if other is None or other[0].emitted_at <= e.emitted_at - line["within"]:
                continue
            if until is None or e.emitted_at >= until:
                out.append(_t(kind, None, (power, other[1]), e))
            until = other[0].emitted_at + line["within"]
            out[-1] = out[-1]._replace(closed=e.id, closed_season=until) if now >= until else out[-1]._replace(closed=None, closed_season=None)
        yield from out
    return read


#: `{kind: its reader}`. The kinds of `ERA_CONDITION_READERS` are read by `troubles`; a kind whose line says `of` is counted over the lands of `over` (`_in_a_land`); `failing_place` over the rest.
TROUBLE_READERS = {
    "lean_harvest": _lean_harvest, "kept_from_food": _kept_from_food, "fever": _fevers("fever", False), "fever_carried": _fevers("fever_carried", True),
    "failing_holder": _failing_holder, "empty_chair": _empty_chair, "disputed_chair": _disputed_chair, "child_in_chair": _child_in_chair,
    "uneven_levy": _uneven_levy, "dues_refused": _dues_refused, "plea_unanswered": _plea_of("plea_unanswered"), "case_waiting": _case_waiting,
    "seat_unobeyed": _seat_unobeyed, "oath_given_back": _oath_given_back, "blood": _blood, "not_given_up": _takings("not_given_up"), "fields_lost": _fields_lost,
    "war_gone_quiet": _war_gone_quiet, "still_held": _still_held, "church_took": _takings("church_took"), "church_asks": _plea_of("church_asks"),
    "faith_contended": _contended("faith_contended"), "empire_contended": _contended("empire_contended"), "risen": _risen_town, "lower_plea": _lower_plea, "fed_short_abroad": _fed_short_abroad, "sentenced": _sentenced,
}
FAILING_PLACE = "failing_place"
KEPT_FROM_FOOD = "kept_from_food"
_HUNGERS = (ERA_HUNGER, KEPT_FROM_FOOD)
_COUNTED_KINDS = (FAILING_PLACE, *(k for k, r in TROUBLE_KINDS.items() if "of" in r.line))
if (_odd := {*TROUBLE_READERS, *ERA_CONDITION_READERS, *_COUNTED_KINDS} ^ set(TROUBLE_KINDS)):
    raise Unspecified(f"trouble kinds {sorted(_odd)} have a row and no reader, or a reader and no row", "states.yaml -- troubles", needs="one row and one reader each",
                      law="strife decks S1 -- a kind nothing reads would be counted as never happening")


def line_season(t: Trouble) -> int:
    """The season `t` passes its line: its opening, and the seasons its row says it must have stood."""
    return t.opened_season + TROUBLE_KINDS[t.kind].line.get("stood", 0)


def past_line(t: Trouble, now: int) -> bool:
    """HAS `t` PASSED ITS LINE as of the season `now` -- and did it stand that long, if it has ended?"""
    return line_season(t) <= (now if t.closed_season is None else min(now, t.closed_season))


def deadline_of(w: World, t: Trouble) -> Optional[int]:
    """The season `t`'s time to act runs out, by its row's `clock`; `None` where nothing does."""
    clock = TROUBLE_KINDS[t.kind].clock
    seasons = w.fixtures.get(clock) if isinstance(clock, str) else clock
    return None if seasons is None else t.opened_season + seasons


def _counted(w: World, kind: str, place: str, rows: list, need: int, now: int, pick: Callable) -> list:
    """THE SPELLS IN WHICH `need` OF THE TROUBLES `rows` STOOD PAST THEIR LINES TOGETHER, as `pick` counts those standing (in the order they passed them). Each is opened by the one that made the number, and closed by the last to
    end when it is no longer met: read over the whole log, so a spell that is over keeps both, and one of several ending moves neither."""
    at = w.log.positions
    rows = sorted((t for t in rows if line_season(t) <= now and (t.closed_season is None or line_season(t) < t.closed_season)), key=lambda t: (line_season(t), at[t.opened]))
    out = []
    for season in sorted({s for t in rows for s in (line_season(t), t.closed_season) if s is not None and s <= now}):
        got = pick([t for t in rows if line_season(t) <= season and (t.closed_season is None or t.closed_season > season)])
        standing = bool(out) and out[-1].closed is None
        if len(got) >= need and not standing:
            out.append(got[need - 1]._replace(kind=kind, place=place, sides=(), opened_season=line_season(got[need - 1]), closed=None, closed_season=None))
        elif len(got) < need and standing:
            out[-1] = out[-1]._replace(closed=max((t.closed for t in rows if t.closed_season == season), key=at.get), closed_season=season)
    return out


def _in_a_land(w: World, kind: str, rows: list, now: int) -> list:
    """The kind counted over a land: `line["of"]` standing past its line in more than `share` of the land's towns (or, for seats, of its seats), and in `least` (`_counted`). STATED LIMIT: of the towns and seats there are today."""
    line = TROUBLE_KINDS[kind].line
    if line["of"] == "empty_chair":
        had = {t.sides[0] for t in rows if t.kind == "empty_chair"}      # a post nobody has filled yet counts for nothing
        parts, within = {o: x.rung for o, x in w.offices.items() if x.rung is not None and (o in had or hold_force(w, o) is not None)}, lambda t: t.sides[:1]
    else:
        parts, within = {r: r for r, g in w.rungs.items() if g.kind == HUNGER_KIND}, lambda t: _towns_of(w, t.place)
    lands: dict = {}
    for part, rung in parts.items():
        for land in ancestry(w, rung):
            if land in w.rungs and w.rungs[land].kind in line["over"]:
                lands.setdefault(land, set()).add(part)
    (over, of), out = line["share"], []
    hits = [(t, frozenset(within(t))) for t in rows if t.kind == line["of"]]

    def one_a_part(standing: list) -> list:
        """The first standing in each part of the land, a trouble once for each part it stands in."""
        first: dict = {}
        for t in standing:
            for part in reached[t]:
                first.setdefault(part, t)
        return sorted(first.values(), key=standing.index)
    for land, inside in lands.items():
        reached = {t: sorted(parts & inside) for t, parts in hits if parts & inside}
        out += _counted(w, kind, land, list(reached), max(line["least"], over * len(inside) // of + 1), now, one_a_part)
    return out


def _failing_places(w: World, rows: list, now: int) -> list:
    """The towns where `least` kinds of trouble stand past their lines at once, no two of one Event (`_counted`)."""
    def apart(standing: list) -> list:
        out: list = []
        for t in standing:
            if all(t.kind != x.kind and t.opened != x.opened for x in out):
                out.append(t)
        return out
    at: dict = {}
    for t in rows:
        if (town := settlement_at(w, t.place)) is not None:
            at.setdefault(town, []).append(t)
    return [t for town, ts in at.items() for t in _counted(w, FAILING_PLACE, town, ts, TROUBLE_KINDS[FAILING_PLACE].line["least"], now, apart)]


def every_trouble(w: World, now: Optional[int] = None) -> list:
    """EVERY KIND OF TROUBLE, in the log order of its opening: `troubles`' own, each reader's, and those counted over a land or a town. `now`: the season it is read as of, this one by default."""
    now, rd = w.tick if now is None else now, _StrifeReading(w)
    rows = troubles(w)
    for kind, read in TROUBLE_READERS.items():
        rows += read(w, rd, now, TROUBLE_KINDS[kind].line)
    rows += _failing_places(w, rows, now)
    for kind, row in TROUBLE_KINDS.items():
        if "of" in row.line:
            rows += _in_a_land(w, kind, rows, now)
    return sorted(rows, key=lambda t: w.log.positions[t.opened])


def _powers_between(w: World, t: Trouble) -> frozenset:
    """The powers a trouble is between: those its sides name (a power, or a seat's), or, naming none, the one that holds its place."""
    named = frozenset(f for x in t.sides if (f := x if x in FACTION_BY_PROP else seat_faction(w, x) if x in w.offices else None) is not None)
    held = holder_faction_of(w, t.place) if not named and t.place in w.rungs else None
    return named or (frozenset((held,)) if held is not None else named)


def trouble_over(w: World, t: Trouble, rows: list) -> Optional[Trouble]:
    """WHAT `t` IS OVER, of the `rows` that stood when it opened; `None`, a strife of its own. In this order: the war declared between the powers it is between, for a trouble of a war's own deck
    (a march does not record its war); the trouble nearest back along the causes the record keeps (an Event's `causes`, an act's `prompt`); the latest of the same deck between the same
    parties. So a deck is one strife between the same parties while any of its troubles stands, and strifes of different decks stand beside each other. A hungry town kept from food, and a
    kind counted over a land or a town, are over the row whose Event they share; any other two of one Event (a field lost, and its commander wounded) are not over each other by it."""
    at, deck, between = w.log.positions, TROUBLE_KINDS[t.kind].deck, _powers_between(w, t)
    beside = [r for r in rows if between and TROUBLE_KINDS[r.kind].deck == deck and at[r.opened] < at[t.opened] and (r.closed is None or at[r.closed] >= at[t.opened]) and _powers_between(w, r) == between]
    if t.kind not in _WAR_KINDS and (wars := [r for r in beside if r.kind in _WAR_KINDS]):
        return wars[-1]
    by: dict = {}
    for r in rows:
        if r.closed_season is None or r.closed_season >= t.opened_season:
            by.setdefault(r.opened, r)
    seen, near = {t.opened}, [t.opened]
    for x in near:                                   # breadth first: `near` grows as it is read
        if x in by and (x != t.opened or t.kind in (KEPT_FROM_FOOD, *_COUNTED_KINDS) and by[x].kind != t.kind):
            return by[x]
        e, a = w.log.by_id(x), w.acts.get(x)
        for up in (*(e.causes if e is not None else ()), *((a.prompt,) if a is not None and a.prompt else ())):
            if up not in seen:
                seen.add(up)
                near.append(up)
    return beside[-1] if beside else None


def strife_of(w: World, t: Trouble, rows: list) -> Trouble:
    """The trouble at the root of `t`'s strife: what it is over, and what that is over, to one that is over nothing. Its deck is the strife's."""
    while (over := trouble_over(w, t, rows)) is not None:
        t = over
    return t


def troubles_known(w: World, p: Person, rows: list, now: Optional[int] = None) -> list:
    """THE TROUBLES OF `rows` THAT `p` HAS HEARD OF, `[(Trouble, the season they heard)]`, from their own ledger alone: a claim, since it opened, that names what the opening Event was done to
    and says what the Event was or showed; for a thing that came so often, as many claims; for a hunger, that the place goes without. One counted over a land or a town is known only where
    enough of what it counts is. Or a strife's card told them (`card_named`), which names the trouble outright. One whose end they have not heard of is given as standing, whatever the world knows. STATED LIMIT: a claim that names only the doer is taken for this deed in the
    deed's own season and never after, since a later one may be of another."""
    now, said, cards = w.tick if now is None else now, {}, {}
    for c in p.ledger:
        said.setdefault((c.subject, c.predicate), []).append(c.when)
        if (named := card_named(c.predicate)) is not None:
            cards.setdefault((c.subject, *named), []).append(c)

    def card_of_it(t: Trouble) -> list:
        """The cards told of `t` since it opened that they have heard, the latest told last."""
        return sorted((c for c in cards.get((card_subject(t), t.kind, card_sides(t)), ()) if c.value.at[0] >= t.opened_season), key=lambda c: c.value.at)
    wanting, held = places_wanting(w, p, hungry=True), {t.id: t for t in w.tenures}

    def heard(event_id: str, t: Trouble, opening: bool) -> Optional[int]:
        e, line = w.log.by_id(event_id), TROUBLE_KINDS[t.kind].line
        a, done_to = causing_act(w, e), {t.place, *(held[c.subject].object if c.subject in held else c.subject for c in e.changes)}
        done_to |= {anchor_of(w, e)} if a is None else {subject_of(a)}
        done_to -= {None, a.actor if a is not None else None}
        often, first = (line.get("many", line.get("least", 1)), e.emitted_at - line["within"] + 1) if opening and "within" in line else (1, e.emitted_at)
        when = [at for x in done_to for at in said.get((x, e.kind), ()) if at >= first]
        when += [at for o in e.observed for at in said.get((o.subject, o.predicate), ()) if at >= first]
        when += [at for at in said.get((anchor_of(w, e), e.kind), ()) if a is not None and at == e.emitted_at]
        if opening and t.kind in _HUNGERS and t.place in wanting:
            when += [at for (x, what), ats in said.items() if x == t.place and str(what).partition(":")[0] in (SHORTFALL_PREDICATE, STOCK_PREDICATE) and str(what).partition(":")[2] in GROWN_KINDS for at in ats if at >= first]
        return sorted(when)[often - 1] if len(when) >= often else None
    out = []
    for t in rows:
        at = heard(t.opened, t, True) if t.kind not in _COUNTED_KINDS else None
        told = card_of_it(t)
        at = min((x for x in (at, *(c.when for c in told)) if x is not None), default=None)
        if at is not None:
            moment = t.closed == t.opened and t.closed_season == t.opened_season
            ended = t.closed is not None and not moment and not (told and told[-1].value.state == OVER) and (t.kind in _COUNTED_KINDS or t.closed == t.opened or heard(t.closed, t, False) is None)
            out.append((t._replace(closed=None, closed_season=None) if ended else t, at))
    known, wanted = [t for t, _ in out], {t[:2] for t in rows if t.kind in _COUNTED_KINDS}
    had = {(t.kind, t.place, t.opened) for t, _ in out}
    since = {t.opened: at for t, at in reversed(out)}
    counted = [*_failing_places(w, known, now), *(t for kind in _COUNTED_KINDS if kind != FAILING_PLACE for t in _in_a_land(w, kind, known, now))] if wanted else []
    return out + [(t, since[t.opened]) for t in counted if t[:2] in wanted and (t.kind, t.place, t.opened) not in had]


def cards_kept(w: World, p: Person) -> frozenset:
    """THE STRIFE CARDS `p` DOES NOT FORGET WHILE THE TROUBLE STANDS, as they have heard: of a place they hold, or of a trouble they, a seat of theirs or their own house if they head it are a side of. One told
    them as over, or that was over as it happened, is forgotten like anything else. Ids of claims, as `world_q.harms_kept` gives them."""
    newest: dict = {}
    for c in p.ledger:
        if card_named(c.predicate) is not None and c.value.at >= newest.get((c.subject, c.predicate), c).value.at:
            newest[c.subject, c.predicate] = c
    if not newest:
        return frozenset()
    mine = {p.id, *(h.object for h in w.seat_holds(p.id)), *(f for f in FACTION_BY_PROP if head(w, f) == p.id)}
    return frozenset(c.id for c in newest.values() if c.value.state == STANDS and c.subject in w.rungs
                     and (mine & set(card_named(c.predicate)[1]) or (held := governing_hold(w, c.subject)) is not None and held.subject == p.id))


def in_common(w: World, p: Person, place: Optional[str], sides: tuple, sits: Callable) -> tuple:
    """WHAT `p` SHARES WITH A STRIFE AT `place` BETWEEN `sides`: `((what, with whom), ...)`, where `what` is `kin`, `friend` or `sworn` (their tie to somebody in it), `wrong` (they hold something against that one, whoever it was done to), `plea` (a petition of theirs to that one
    has had no answer they have heard of) or `town` (it is where they live, with nobody). `()` where it is their own. All of it is `p`'s: their ties, their ledger and their home. STATED LIMIT: a tie to one who has died, or to a follower who has left them, is not said, whether or not they have heard. Whose seat is whose is the caller's, `sits(seat)`: what `p`
    believes, on their own page; who sits there, in the Chronicle. To be of one house is not counted, or every war would be everybody's. IT IS SHOWN AND NOT WEIGHED: put to people as a reason to act it moved them no more than it did those
    who shared nothing, and those who share something act on a strife twice as often without it (three worlds, 1 January 2027)."""
    people = tuple(dict.fromkeys(x for side in sides if (x := sits(side) if side in w.offices else side if side not in FACTION_BY_PROP else None) is not None))
    if p.id in people or any(h.object in sides for h in w.seat_holds(p.id)):
        return ()
    ties, mine = _ties(w, p), {h.object for h in w.seat_holds(p.id)}

    def oath(x: str) -> bool:
        """Sworn, by either to the other: a service a court laid on somebody is no oath."""
        return any(t.kind == "oblige" and t.live and t.sworn and (sits(t.object) == x if t.subject == p.id else t.object in mine) for t in (*p.tenures, *w.persons[x].tenures))
    answered = {c.subject for c in p.ledger if c.predicate in (PLEA_GRANTED, TERMS_DECLINED, PLEA_PREDICATE)}
    asked = {x for c in p.ledger if c.doer == p.id and content_kind(c) == PETITION_RECORD_KIND and c.subject not in answered for x in addressees_of(content_said(c))}
    out = [(ties[x], x) for x in people if x in ties and (ties[x] != "sworn" or oath(x))]
    out += [("wrong", x) for x in people if grievance_against(p, x, w.fixtures, w.tick).deeds > 0]
    out += [("plea", x) for x in people if x in asked]
    town = settlement_at(w, place) if place in w.rungs else None
    home = settlement_at(w, next((t.object for t in p.tenures if t.kind == "reside" and t.live), None))
    return (*out, ("town", None)) if town is not None and home == town else tuple(out)
